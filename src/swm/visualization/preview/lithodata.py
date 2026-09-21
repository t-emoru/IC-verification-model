"""
Previews for the LithoBench payload (lithodata).

Spec: TECHNICAL_IMPLEMENTATION.md B.3, F.3 | Evidence: [L1, L2, L9]

One LithoBench case is spread across parallel folders that share a filename
stem. Rendering them side by side is what makes the domain legible, because the
pipeline stage each folder represents is the thing the project is modelling:

    target      what the designer wants printed        (proposal INPUT)
    glp / gds   source layout geometry
    litho       lithography simulation output
    printed     printed/aerial result
    resist      resist image                           (forward sim TARGET)
    pixelILT    reference mask, pixel-based ILT        (proposal REFERENCE)
    levelsetILT reference mask, level-set ILT          (proposal REFERENCE)

The mapping above is the working interpretation and is marked [VERIFY] until the
inventory confirms folder semantics against the pinned LithoBench
implementation. Folder names are suggestive, not authoritative.

The key thing a reader should take from these figures: target and mask are NOT
the same image, and the mask is not "the answer" - the mask is an intermediate
design whose printed consequence is the real objective. [ENG; L1, L9]
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from swm.data.readers import raster
from swm.visualization.preview import style

# Order matters: this is pipeline order, left to right.
CANONICAL_FOLDERS = (
    "target",
    "litho",
    "printed",
    "resist",
    "pixelILT",
    "levelsetILT",
)

FOLDER_ROLE = {
    "target": ("design intent - what should print", "mask"),
    "litho": ("lithography simulation output", "intensity"),
    "printed": ("printed image on wafer", "intensity"),
    "resist": ("resist image (forward-sim target)", "intensity"),
    "pixelILT": ("reference mask, pixel ILT", "mask"),
    "levelsetILT": ("reference mask, level-set ILT", "mask"),
    "gds": ("GDSII source geometry", "mask"),
    "glp": ("GLP source geometry", "mask"),
}


def discover_subsets(lithodata_root: str | Path) -> dict[str, list[str]]:
    """Map each subset (MetalSet, ViaSet, ...) to the folders it actually has."""
    root = Path(lithodata_root)
    out: dict[str, list[str]] = {}
    if not root.is_dir():
        return out
    for sub in sorted(p for p in root.iterdir() if p.is_dir()):
        out[sub.name] = sorted(p.name for p in sub.iterdir() if p.is_dir())
    return out


def preview_cases(
    subset_root: str | Path,
    out_path: str | Path,
    n_cases: int = 3,
    folders: tuple[str, ...] | None = None,
) -> dict:
    """
    Render N cases as rows, with one column per pipeline stage.

    Missing stages are drawn as an explicit "absent" panel rather than skipped,
    so a subset that lacks resist images looks different from one that has them -
    which is a data-availability finding, not a rendering detail.
    """
    subset_root = Path(subset_root)
    available = [f for f in (folders or CANONICAL_FOLDERS) if (subset_root / f).is_dir()]
    if not available:
        raise FileNotFoundError(
            f"No recognised image folders under {subset_root}. "
            f"Present: {[p.name for p in subset_root.iterdir() if p.is_dir()][:12]}"
        )

    cases = raster.find_pairs(subset_root, tuple(available), limit=n_cases)
    if not cases:
        raise FileNotFoundError(f"No readable tiles paired by stem under {subset_root}")

    ncols = len(available)
    fig, axs = style.new_grid(
        len(cases) * ncols,
        ncols=ncols,
        panel=1.9,
        title=f"LithoBench - {subset_root.name} - {len(cases)} case(s)",
        caption=True,
    )

    details: list[str] = []
    for r, case in enumerate(cases):
        for c, folder in enumerate(available):
            ax = axs[r * ncols + c]
            p = case.get(folder)
            if p is None:
                ax.text(0.5, 0.5, "absent", ha="center", va="center",
                        fontsize=8, color="#b00020", transform=ax.transAxes)
                ax.set_facecolor("#f5f5f5")
            else:
                try:
                    arr = raster.read_tile(p)
                    info = raster.describe_tile(arr)
                    ftype = "mask" if info["looks_binary"] else FOLDER_ROLE.get(
                        folder, ("", "intensity")
                    )[1]
                    ax.imshow(arr, cmap=style.cmap_for(ftype), interpolation="nearest")
                    if r == 0:
                        details.append(
                            f"{folder}: {info['shape'][0]}x{info['shape'][1]} "
                            f"range {info['min']:.3g}..{info['max']:.3g} "
                            f"{'binary' if info['looks_binary'] else 'continuous'}"
                        )
                except Exception as exc:  # noqa: BLE001
                    ax.text(0.5, 0.5, f"unreadable\n{type(exc).__name__}",
                            ha="center", va="center", fontsize=6, color="#b00020",
                            transform=ax.transAxes)
            if r == 0:
                role = FOLDER_ROLE.get(folder, ("", ""))[0]
                ax.set_title(f"{folder}\n{role}", fontsize=7, pad=3)
            if c == 0:
                ax.set_ylabel(case["stem"][:18], fontsize=7)

    style.add_caption(
        fig,
        f"subset    : {subset_root}\n"
        f"folders   : {available}\n"
        f"tiles     : {'; '.join(details) if details else 'n/a'}\n"
        f"semantics : folder->stage mapping is the working interpretation and is "
        f"[VERIFY] until confirmed against the pinned LithoBench implementation. "
        f"Metric definitions must come from that harness, never from this preview. "
        f"[L1, L2]\n"
        f"reading   : target is design intent; pixelILT/levelsetILT are REFERENCE "
        f"masks, i.e. the proposal stage's supervision. Mask similarity alone is "
        f"not the objective - printed consequence is. [ENG; L1, L9]",
    )
    return {
        "output": style.save(fig, out_path),
        "subset": subset_root.name,
        "folders": available,
        "cases": [c["stem"] for c in cases],
    }
