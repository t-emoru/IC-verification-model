"""
Header inspection and partial reads for .npy / .npz without loading whole arrays.

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Stage: 0

WHY THIS EXISTS
---------------
Several arrays in the phase-field deposit are far too large to load casually:

    test_ground_truth_256x256.npz   (510, 201, 256, 256)  float32  ~26 GB
    test_hybrid_thin_200_frame...   (1000, 200, 64, 64)   float32  ~3.3 GB

`np.load(path)["key"]` decompresses the ENTIRE member even if you only wanted
eight frames for a figure. On a 26 GB array that is not a slow operation, it is
an impossible one on most machines.

A .npz is a zip of .npy members, and each .npy stores its data C-contiguous
after a short header. Sequence index is axis 0, so the first sequence's bytes are
the *first* bytes of the member. That means a preview can stream the member
through the decompressor and stop as soon as it has enough bytes - O(frames)
memory instead of O(array).

`array_headers` goes further and reads only the .npy header, giving shape and
dtype for the Stage-0 audit at essentially zero cost.
"""

from __future__ import annotations

import io
import zipfile
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from numpy.lib import format as npformat

# Refuse eager whole-array loads above this size unless explicitly overridden.
MAX_EAGER_BYTES = 2 * 1024**3  # 2 GiB


@dataclass
class ArrayHeader:
    """What an .npy member declares about itself, read without touching the data."""

    key: str
    shape: tuple[int, ...]
    dtype: np.dtype
    fortran_order: bool
    compressed: bool
    stored_bytes: int  # bytes on disk (post-compression)

    @property
    def nbytes(self) -> int:
        """Uncompressed size in bytes."""
        return int(np.prod(self.shape)) * self.dtype.itemsize if self.shape else 0

    @property
    def compression_ratio(self) -> float:
        return self.nbytes / self.stored_bytes if self.stored_bytes else 0.0

    def human(self) -> str:
        return (
            f"{self.key}: shape={self.shape} dtype={self.dtype} "
            f"uncompressed={_human_bytes(self.nbytes)} "
            f"on_disk={_human_bytes(self.stored_bytes)}"
        )


# ---------------------------------------------------------------------------
# Header reading
# ---------------------------------------------------------------------------


def _read_npy_header(fh) -> tuple[tuple[int, ...], bool, np.dtype]:
    """Read an .npy header from an open binary stream, leaving it at the data."""
    version = npformat.read_magic(fh)
    if version == (1, 0):
        shape, fortran_order, dtype = npformat.read_array_header_1_0(fh)
    elif version == (2, 0):
        shape, fortran_order, dtype = npformat.read_array_header_2_0(fh)
    else:
        # 3.0 introduced utf8 field names; the public reader handles 1.0/2.0 only.
        raise ValueError(f"Unsupported .npy format version {version}")
    return tuple(shape), bool(fortran_order), np.dtype(dtype)


def array_headers(path: str | Path) -> dict[str, ArrayHeader]:
    """
    Shape/dtype for every array in an .npz (or the single array in an .npy).

    Reads only headers. Safe to call on a 26 GB member.
    """
    path = Path(path)

    if path.suffix == ".npy":
        with path.open("rb") as fh:
            shape, fortran, dtype = _read_npy_header(fh)
        return {
            path.stem: ArrayHeader(
                key=path.stem,
                shape=shape,
                dtype=dtype,
                fortran_order=fortran,
                compressed=False,
                stored_bytes=path.stat().st_size,
            )
        }

    out: dict[str, ArrayHeader] = {}
    with zipfile.ZipFile(path) as zf:
        for info in zf.infolist():
            if not info.filename.endswith(".npy"):
                continue
            key = info.filename[: -len(".npy")]
            with zf.open(info) as fh:
                try:
                    shape, fortran, dtype = _read_npy_header(fh)
                except Exception as exc:  # noqa: BLE001 - report, never abort an audit
                    out[key] = ArrayHeader(key, (), np.dtype("V"), False, True, info.compress_size)
                    out[key].error = str(exc)  # type: ignore[attr-defined]
                    continue
            out[key] = ArrayHeader(
                key=key,
                shape=shape,
                dtype=dtype,
                fortran_order=fortran,
                compressed=info.compress_type != zipfile.ZIP_STORED,
                stored_bytes=info.compress_size,
            )
    return out


def keys(path: str | Path) -> list[str]:
    """Array names inside an .npz."""
    return list(array_headers(path).keys())


# ---------------------------------------------------------------------------
# Partial reads
# ---------------------------------------------------------------------------


def read_slice(
    path: str | Path,
    key: str | None = None,
    start: int = 0,
    count: int = 1,
) -> np.ndarray:
    """
    Read `count` items along axis 0, starting at `start`, without loading the rest.

    Memory is O(count * item), not O(array).

    Time is O(start + count) because deflate must be decompressed sequentially -
    there is no random seek into a compressed member. Previewing sequence 0 is
    instant; previewing sequence 500 of a 26 GB array has to stream past the first
    500. That is a real cost and it is the reason preview tooling defaults to
    early indices.
    """
    path = Path(path)
    if start < 0 or count <= 0:
        raise ValueError("start must be >= 0 and count must be > 0")

    if path.suffix == ".npy":
        fh = path.open("rb")
        closer = fh
        member = fh
    else:
        zf = zipfile.ZipFile(path)
        key = _resolve_key(zf, key, path)
        closer = zf
        member = zf.open(key + ".npy")

    try:
        shape, fortran, dtype = _read_npy_header(member)

        if fortran:
            raise NotImplementedError(
                f"{path.name}:{key} is Fortran-ordered; axis-0 prefix reads assume "
                "C order. Load it eagerly with read_full() instead."
            )
        if not shape:
            raise ValueError(f"{path.name}:{key} is a scalar; nothing to slice")

        n_items = shape[0]
        if start >= n_items:
            raise IndexError(f"start={start} is out of range for axis 0 of length {n_items}")
        count = min(count, n_items - start)

        item_shape = shape[1:]
        item_elems = int(np.prod(item_shape)) if item_shape else 1
        item_bytes = item_elems * dtype.itemsize

        # Discard the prefix in bounded chunks rather than materialising it.
        _skip(member, start * item_bytes)

        buf = _read_exact(member, count * item_bytes)
        arr = np.frombuffer(buf, dtype=dtype, count=count * item_elems)
        return arr.reshape((count, *item_shape)).copy()
    finally:
        if path.suffix != ".npy":
            member.close()
        closer.close()


def read_full(path: str | Path, key: str | None = None, allow_large: bool = False) -> np.ndarray:
    """
    Load a whole array, with a size guard.

    The guard exists because the difference between a 3 MB member and a 26 GB one
    is invisible at the call site, and discovering it by exhausting system memory
    is an expensive way to find out.
    """
    path = Path(path)
    headers = array_headers(path)
    key = key or _sole_key(headers, path)
    hdr = headers[key]

    if hdr.nbytes > MAX_EAGER_BYTES and not allow_large:
        raise MemoryError(
            f"{path.name}:{key} is {_human_bytes(hdr.nbytes)} uncompressed, above the "
            f"{_human_bytes(MAX_EAGER_BYTES)} guard.\n"
            "Use read_slice(...) for a preview, or pass allow_large=True if you really "
            "have the memory."
        )

    with np.load(path, allow_pickle=False) as data:
        return data[key] if path.suffix == ".npz" else np.asarray(data)


def read_nested_npz(zip_path: str | Path, member: str, key: str | None = None) -> np.ndarray:
    """
    Read an .npz stored *inside* another zip.

    Needed for the grain-growth test archives, which package per-case results as
    `Test_200_frame_200615.zip -> <case>/gt.npz` and `<case>/pd.npz`. Individual
    cases are small, so an eager read of one member is fine; extracting the whole
    outer archive is not.
    """
    with zipfile.ZipFile(zip_path) as zf:
        raw = zf.read(member)
    with np.load(io.BytesIO(raw), allow_pickle=False) as data:
        k = key or list(data.keys())[0]
        return data[k]


def list_nested(zip_path: str | Path, suffix: str = ".npz", limit: int | None = None) -> list[str]:
    """Member names inside an outer zip, without extracting anything."""
    with zipfile.ZipFile(zip_path) as zf:
        names = [n for n in zf.namelist() if n.endswith(suffix)]
    names.sort()
    return names[:limit] if limit else names


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _resolve_key(zf: zipfile.ZipFile, key: str | None, path: Path) -> str:
    available = [n[: -len(".npy")] for n in zf.namelist() if n.endswith(".npy")]
    if key is None:
        if len(available) != 1:
            raise ValueError(
                f"{path.name} holds {len(available)} arrays {available}; specify key="
            )
        return available[0]
    if key not in available:
        raise KeyError(f"{key!r} not in {path.name}; available: {available}")
    return key


def _sole_key(headers: dict[str, ArrayHeader], path: Path) -> str:
    if len(headers) != 1:
        raise ValueError(f"{path.name} holds {list(headers)}; specify key=")
    return next(iter(headers))


def _skip(fh, nbytes: int, chunk: int = 8 << 20) -> None:
    """Advance a stream by nbytes without holding it all in memory."""
    while nbytes > 0:
        got = fh.read(min(chunk, nbytes))
        if not got:
            raise EOFError("Unexpected end of stream while skipping")
        nbytes -= len(got)


def _read_exact(fh, nbytes: int) -> bytes:
    """Read exactly nbytes; ZipExtFile.read can return short reads."""
    chunks: list[bytes] = []
    remaining = nbytes
    while remaining > 0:
        got = fh.read(remaining)
        if not got:
            raise EOFError(f"Stream ended {remaining} bytes early")
        chunks.append(got)
        remaining -= len(got)
    return b"".join(chunks)


def _human_bytes(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


human_bytes = _human_bytes
