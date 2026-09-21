"""
Reader for 2-D raster tiles: the lithography target/mask/aerial/resist images.

Spec: TECHNICAL_IMPLEMENTATION.md B.5 | Stage: 0

The on-disk format of the LithoBench image folders (litho/, printed/, resist/,
target/, pixelILT/, levelsetILT/) is NOT assumed here. [VERIFY] Run
`scripts/03_inventory_raw.py` first; it reports what is actually present, and
this module handles whichever of png/tif/npy/npz turns up.

Everything is returned as float32 in native value range, with normalisation left
to the caller. Lithography targets and masks are typically binary while aerial
and resist images are continuous, and silently rescaling them to [0,1] on load
would erase exactly the distinction a preview is meant to show.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

RASTER_SUFFIXES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".pgm"}
ARRAY_SUFFIXES = {".npy", ".npz"}
READABLE_SUFFIXES = RASTER_SUFFIXES | ARRAY_SUFFIXES


def is_readable(path: str | Path) -> bool:
    return Path(path).suffix.lower() in READABLE_SUFFIXES


def read_tile(path: str | Path, key: str | None = None) -> np.ndarray:
    """
    Load one 2-D tile as float32.

    Multi-channel images are reduced to luminance, since layout tiles are
    single-channel content that some tools happen to save as RGB.
    """
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix in ARRAY_SUFFIXES:
        if suffix == ".npy":
            arr = np.load(path, allow_pickle=False)
        else:
            with np.load(path, allow_pickle=False) as data:
                k = key or list(data.keys())[0]
                arr = data[k]
        arr = np.asarray(arr)
    elif suffix in RASTER_SUFFIXES:
        try:
            from PIL import Image
        except ImportError as exc:  # pragma: no cover
            raise ImportError("Pillow is required to read raster tiles: pip install pillow") from exc
        with Image.open(path) as im:
            arr = np.asarray(im)
    else:
        raise ValueError(f"Unsupported raster format {suffix!r} for {path.name}")

    arr = np.squeeze(arr)
    if arr.ndim == 3:
        # RGB(A) -> luminance, dropping any alpha channel.
        arr = arr[..., :3].mean(axis=-1)
    if arr.ndim != 2:
        raise ValueError(f"{path.name} produced a {arr.ndim}-D array; expected a 2-D tile")

    return arr.astype(np.float32)


def describe_tile(arr: np.ndarray) -> dict:
    """Summary used in preview captions and in the inventory."""
    finite = np.isfinite(arr)
    vals = arr[finite]
    uniq = np.unique(vals[:: max(1, vals.size // 10000)]) if vals.size else np.array([])
    return {
        "shape": tuple(arr.shape),
        "dtype": str(arr.dtype),
        "min": float(vals.min()) if vals.size else float("nan"),
        "max": float(vals.max()) if vals.size else float("nan"),
        "mean": float(vals.mean()) if vals.size else float("nan"),
        "n_unique_sampled": int(uniq.size),
        # A tile with two levels is a mask/target; many levels means an intensity
        # field such as an aerial or resist image. This drives colormap choice.
        "looks_binary": bool(uniq.size <= 2),
        "nonfinite": int((~finite).sum()),
    }


def find_pairs(
    subset_root: str | Path,
    folders: tuple[str, ...],
    limit: int | None = None,
) -> list[dict[str, Path]]:
    """
    Match tiles across parallel folders by filename stem.

    LithoBench stores one logical case as the same stem repeated across
    target/, litho/, printed/, resist/, pixelILT/ and levelsetILT/. Pairing by
    stem is what turns six directories into one viewable case, and a stem that is
    missing from a folder is reported rather than silently dropped, since a
    partial case is a data-integrity finding.
    """
    subset_root = Path(subset_root)
    present = {f: subset_root / f for f in folders if (subset_root / f).is_dir()}
    if not present:
        return []

    index: dict[str, dict[str, Path]] = {}
    for folder, d in present.items():
        for p in sorted(d.iterdir()):
            if p.is_file() and is_readable(p):
                index.setdefault(p.stem, {})[folder] = p

    stems = sorted(index)
    if limit:
        # Prefer complete cases so a preview shows the full pipeline.
        stems.sort(key=lambda s: (-len(index[s]), s))
        stems = stems[:limit]
    return [{"stem": s, **index[s]} for s in stems]  # type: ignore[dict-item]
