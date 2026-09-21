"""
Format reconnaissance over the raw data root.

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Stage: 0 (pre-audit)

This runs BEFORE `00_audit_raw.py` and answers a narrower question: what is
actually on disk? Extensions, counts, sizes, directory shapes, array headers,
and a sniffed sample of each distinct file type.

It exists because assuming a format is how a pipeline acquires a silent bug. The
audit records what the data MEANS; the probe records what it IS, and the second
has to come first. Everything here is read-only and reads headers rather than
payloads, so it is safe to run against terabytes.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from swm.data.readers.npz_stream import array_headers, human_bytes, list_nested

# Directories that are code or metadata rather than corpus content.
SKIP_DIRS = {".git", "__pycache__", ".ipynb_checkpoints", ".DS_Store", "node_modules"}


@dataclass
class DirProfile:
    """What one directory contains, without descending into siblings."""

    path: Path
    n_files: int = 0
    n_subdirs: int = 0
    total_bytes: int = 0
    ext_counts: Counter = field(default_factory=Counter)
    ext_bytes: Counter = field(default_factory=Counter)
    sample_files: list[str] = field(default_factory=list)
    subdir_names: list[str] = field(default_factory=list)


@dataclass
class FileProbe:
    """Detail for one representative file."""

    path: Path
    size: int
    kind: str
    detail: str = ""
    error: str = ""


def profile_dir(d: Path, sample: int = 5) -> DirProfile:
    """Immediate contents of a single directory."""
    prof = DirProfile(path=d)
    try:
        entries = sorted(d.iterdir())
    except (PermissionError, OSError) as exc:
        prof.sample_files.append(f"<unreadable: {exc}>")
        return prof

    for p in entries:
        if p.name in SKIP_DIRS:
            continue
        if p.is_dir():
            prof.n_subdirs += 1
            if len(prof.subdir_names) < 24:
                prof.subdir_names.append(p.name)
        elif p.is_file():
            try:
                size = p.stat().st_size
            except OSError:
                size = 0
            ext = p.suffix.lower() or "<none>"
            prof.n_files += 1
            prof.total_bytes += size
            prof.ext_counts[ext] += 1
            prof.ext_bytes[ext] += size
            if len(prof.sample_files) < sample:
                prof.sample_files.append(p.name)
    return prof


def walk_profiles(root: Path, max_depth: int = 4) -> list[DirProfile]:
    """Profile every directory under root, breadth-first, to a bounded depth."""
    out: list[DirProfile] = []
    queue: list[tuple[Path, int]] = [(root, 0)]
    while queue:
        d, depth = queue.pop(0)
        out.append(profile_dir(d))
        if depth >= max_depth:
            continue
        try:
            for p in sorted(d.iterdir()):
                if p.is_dir() and p.name not in SKIP_DIRS:
                    queue.append((p, depth + 1))
        except (PermissionError, OSError):
            continue
    return out


def probe_file(path: Path) -> FileProbe:
    """
    Inspect one file cheaply, dispatching on extension.

    Never reads a full payload: npz/npy report declared headers, zip reports its
    member list, rasters report their decoded shape (small), text reports its
    first lines.
    """
    try:
        size = path.stat().st_size
    except OSError:
        size = 0
    suffix = path.suffix.lower()
    probe = FileProbe(path=path, size=size, kind=suffix or "<none>")

    try:
        if suffix in {".npz", ".npy"}:
            headers = array_headers(path)
            probe.detail = " | ".join(h.human() for h in headers.values())

        elif suffix == ".zip":
            inner = list_nested(path, suffix="", limit=6)
            n = len(list_nested(path, suffix=""))
            probe.detail = f"{n} members; first: {inner}"

        elif suffix in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".pgm"}:
            from PIL import Image

            with Image.open(path) as im:
                probe.detail = f"{im.size[0]}x{im.size[1]} mode={im.mode} format={im.format}"

        elif suffix in {".glp", ".txt", ".csv", ".json", ".cfg", ".md"}:
            with path.open("r", errors="replace") as fh:
                head = [next(fh, "").rstrip() for _ in range(6)]
            probe.detail = " \\n ".join(h for h in head if h)[:400]

        elif suffix in {".gds", ".gds2", ".oas"}:
            with path.open("rb") as fh:
                magic = fh.read(16)
            probe.detail = f"binary layout, magic={magic[:8].hex()} (needs gdstk/klayout)"

        else:
            with path.open("rb") as fh:
                magic = fh.read(12)
            printable = all(32 <= b < 127 or b in (9, 10, 13) for b in magic)
            probe.detail = (
                f"text-like, starts {magic!r}" if printable else f"binary, magic={magic.hex()}"
            )
    except Exception as exc:  # noqa: BLE001 - a probe never aborts an inventory
        probe.error = f"{type(exc).__name__}: {exc}"

    return probe


def representative_files(root: Path, per_ext: int = 2, max_files: int = 400_000) -> list[Path]:
    """
    Pick a few files of each distinct extension found under root.

    Probing every file in a >120k-tile corpus would be slow and would tell you
    nothing the first two did not.
    """
    picked: dict[str, list[Path]] = defaultdict(list)
    seen = 0
    for p in root.rglob("*"):
        if seen >= max_files:
            break
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        seen += 1
        ext = p.suffix.lower() or "<none>"
        if len(picked[ext]) < per_ext:
            picked[ext].append(p)
    return [p for group in picked.values() for p in group]


def summarise_extensions(
    root: Path, max_files: int | None = None
) -> tuple[Counter, Counter, int, bool]:
    """
    (counts, bytes, files_scanned, truncated) by extension across the whole tree.

    Unbounded by default. An earlier 200k cap silently reported lithodata as
    6.9 GB / 101,678 png when it is 24.1 GB / ~796,000 png - a partial count that
    looks like a total is worse than a slow scan, because nothing downstream can
    tell the difference. When a cap is set, `truncated` says so and the caller
    must surface it.
    """
    counts: Counter = Counter()
    sizes: Counter = Counter()
    scanned = 0
    truncated = False
    for p in root.rglob("*"):
        if max_files is not None and scanned >= max_files:
            truncated = True
            break
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        scanned += 1
        ext = p.suffix.lower() or "<none>"
        counts[ext] += 1
        try:
            sizes[ext] += p.stat().st_size
        except OSError:
            pass
    return counts, sizes, scanned, truncated


__all__ = [
    "DirProfile",
    "FileProbe",
    "human_bytes",
    "probe_file",
    "profile_dir",
    "representative_files",
    "summarise_extensions",
    "walk_profiles",
]
