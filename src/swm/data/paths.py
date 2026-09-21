"""
Data root resolution and the canonical dataset registry.

Spec: TECHNICAL_IMPLEMENTATION.md B | Stage: 0

No absolute path is ever hard-coded in a config or a script. Every consumer asks
this module where the data is, and this module answers from (in priority order):

    1. an explicit --data-root argument
    2. the SWM_DATA_ROOT environment variable
    3. the repo-local `data/raw` symlink
    4. ./data

The registry below deliberately accepts BOTH the canonical directory names and
the vendor names the archives arrive with. That means the tooling runs against
the folders as they exist today and keeps running after a reorganisation, so
nothing is blocked on the rename happening first.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Dataset registry
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DatasetSpec:
    """One source corpus and where it sits in the project."""

    key: str
    domain: str  # microstructure | lithography
    stage_role: str  # which pipeline stage consumes it
    canonical: str  # canonical path relative to DATA_ROOT
    aliases: tuple[str, ...]  # directory names accepted when searching
    evidence: str  # reference tag from docs/
    note: str
    subsets: tuple[str, ...] = field(default=())


DATASETS: dict[str, DatasetSpec] = {
    "rnn_data": DatasetSpec(
        key="rnn_data",
        domain="microstructure",
        stage_role="forward_simulation",
        canonical="microstructure/rnn_data",
        aliases=("rnn_data", "rnn data", "RNN data", "RNN_data", "rnndata"),
        evidence="[D1, M1]",
        note=(
            "Mendeley phase-field deposit. Four processes, 64x64 field sequences "
            "plus dedicated long-horizon and 256x256 resolution tests. This is the "
            "corpus the Stage-1 forward simulator is built on."
        ),
        subsets=(
            "Plane_wave_propagation",
            "Grain_growth",
            "Spinodal_decomposition",
            "Dendrite_growth",
        ),
    ),
    "lithodata": DatasetSpec(
        key="lithodata",
        domain="lithography",
        stage_role="forward_simulation + proposal",
        canonical="lithography/lithodata",
        aliases=("lithodata", "litho_data", "LithoBench_data"),
        evidence="[L1, L2]",
        note=(
            "LithoBench payload: >120k layout tiles with target/mask/aerial/resist "
            "and reference ILT solutions. Drives Stage 5 (forward litho simulation) "
            "and Stage 6 (target -> mask proposal)."
        ),
        subsets=("MetalSet", "ViaSet", "StdMetal", "StdContact", "StdContactTest"),
    ),
    "iccad12_hotspot": DatasetSpec(
        key="iccad12_hotspot",
        domain="lithography",
        stage_role="perception (optional)",
        canonical="lithography/iccad12_hotspot",
        aliases=("iccad12_hotspot", "litho_model", "Litho_Model", "LithoModel", "iccad12"),
        evidence="[L4, L5, L6]",
        note=(
            "ICCAD-2012 hotspot benchmark, five sub-benchmarks with train/test. "
            "Heavily imbalanced. Feeds the OPTIONAL perception stage only - it is "
            "never a dependency of the forward simulator."
        ),
        subsets=("iccad1", "iccad2", "iccad3", "iccad4", "iccad5"),
    ),
    "lithobench_benchmark": DatasetSpec(
        key="lithobench_benchmark",
        domain="lithography",
        stage_role="evaluation testcases",
        canonical="lithography/lithobench_benchmark",
        aliases=("benchmark", "lithobench_benchmark"),
        evidence="[L1, L2]",
        note=(
            "Layout testcases shipped inside the LithoBench repository "
            "(ICCAD2013, OpenROAD, StdMetal, StdContact). These are DATA and belong "
            "under the data root; the surrounding python package is CODE and belongs "
            "in third_party/."
        ),
        subsets=("ICCAD2013", "OpenROAD", "StdMetal", "StdContact"),
    ),
}


# ---------------------------------------------------------------------------
# Root resolution
# ---------------------------------------------------------------------------


def repo_root() -> Path:
    """Repository root, derived from this file's location."""
    return Path(__file__).resolve().parents[3]


def resolve_data_root(explicit: str | os.PathLike[str] | None = None) -> Path:
    """Resolve DATA_ROOT by the documented priority order."""
    candidates: list[Path] = []
    if explicit:
        candidates.append(Path(explicit))
    env = os.environ.get("SWM_DATA_ROOT")
    if env:
        candidates.append(Path(env))
    candidates.append(repo_root() / "data" / "raw")
    candidates.append(Path("data"))

    for c in candidates:
        c = c.expanduser()
        if c.exists():
            return c.resolve()

    tried = "\n  ".join(str(c) for c in candidates)
    raise FileNotFoundError(
        "Could not locate the data root. Tried:\n  "
        + tried
        + "\n\nSet it with:  export SWM_DATA_ROOT=/path/to/data\n"
        "or pass --data-root /path/to/data"
    )


def find_dataset(data_root: Path, key: str, max_depth: int = 3) -> Path | None:
    """
    Locate one dataset under `data_root`.

    Checks the canonical path first, then searches for any accepted alias down to
    `max_depth`. Matching is case- and separator-insensitive, because these
    archives arrive with inconsistent capitalisation and spacing ("RNN data" vs
    "rnn_data").
    """
    spec = DATASETS[key]

    canonical = data_root / spec.canonical
    if canonical.is_dir():
        return canonical

    wanted = {_normalise(a) for a in spec.aliases}

    def walk(d: Path, depth: int):
        if depth > max_depth:
            return None
        try:
            entries = sorted(p for p in d.iterdir() if p.is_dir())
        except (PermissionError, OSError):
            return None
        for p in entries:
            if _normalise(p.name) in wanted:
                return p
        for p in entries:
            hit = walk(p, depth + 1)
            if hit is not None:
                return hit
        return None

    return walk(data_root, 1)


def discover(data_root: Path) -> dict[str, Path | None]:
    """Locate every registered dataset. Missing datasets map to None."""
    return {key: find_dataset(data_root, key) for key in DATASETS}


def _normalise(name: str) -> str:
    return name.strip().lower().replace(" ", "_").replace("-", "_")
