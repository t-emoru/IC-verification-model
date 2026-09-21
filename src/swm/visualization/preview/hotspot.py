"""
Previews for the ICCAD-12 hotspot benchmark (currently the `Litho_Model` folder).

Spec: TECHNICAL_IMPLEMENTATION.md C.2, F.3 | Evidence: [L4, L5, L6]

The on-disk structure of the five sub-benchmarks is NOT assumed. `inspect_split`
reports what it finds - class subdirectories, a flat directory, a label file -
and the preview adapts. [VERIFY]

Beyond showing tiles, these previews report CLASS BALANCE, because imbalance is
the single most important property of this benchmark and the reason accuracy is
a misleading metric on it. Published statistics for the training splits run from
roughly 26 hotspot / 2716 non-hotspot (ICCAD-5) to 909 / 4643 (ICCAD-3), so a
classifier that predicts "non-hotspot" always can score above 95% while being
useless. That is why the project reports recall, false alarms and
PR/cost-sensitive operating points instead. [L5, L6]
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from swm.data.readers import raster
from swm.visualization.preview import style

# Class-directory naming. The delivered corpus uses `train_hs` / `train_nhs` and
# `test_hs` / `test_nhs`, so prefix matching is not enough - the discriminating
# token sits at the END of the name. Confirmed by the Stage-0 inventory.
#
# ORDER MATTERS: "nhs" contains "hs", so the negative patterns must be tested
# first or every non-hotspot directory is labelled hotspot - a silent label flip
# that would invert the minority class this benchmark is entirely about.
NONHOTSPOT_TOKENS = ("nhs", "non-hotspot", "nonhotspot", "non_hotspot", "negative", "neg")
HOTSPOT_TOKENS = ("hs", "hotspot", "positive", "pos", "defect")


def inspect_split(split_root: str | Path) -> dict:
    """
    Report the actual structure of one benchmark split.

    Returns the detected layout ('class_subdirs' | 'flat' | 'unknown'), the class
    directories found, per-class file counts and the extensions present. This is
    what turns "I assume it's PNGs in class folders" into a fact.
    """
    root = Path(split_root)
    info: dict = {"root": str(root), "layout": "unknown", "classes": {}, "extensions": {}}
    if not root.is_dir():
        info["error"] = "not a directory"
        return info

    subdirs = [p for p in sorted(root.iterdir()) if p.is_dir()]
    files = [p for p in sorted(root.iterdir()) if p.is_file()]

    for p in files:
        ext = p.suffix.lower() or "<none>"
        info["extensions"][ext] = info["extensions"].get(ext, 0) + 1

    if subdirs:
        info["layout"] = "class_subdirs"
        for d in subdirs:
            members = [p for p in d.rglob("*") if p.is_file()]
            info["classes"][d.name] = len(members)
            for p in members[:2000]:
                ext = p.suffix.lower() or "<none>"
                info["extensions"][ext] = info["extensions"].get(ext, 0) + 1
    elif files:
        info["layout"] = "flat"
        info["classes"]["<unlabelled>"] = len(files)

    info["class_label_guess"] = {
        d: _guess_label(d) for d in info["classes"]
    }
    counts = list(info["classes"].values())
    if len(counts) == 2 and min(counts) > 0:
        info["imbalance_ratio"] = round(max(counts) / min(counts), 1)
    labels = info["class_label_guess"]
    hs = sum(v for k, v in info["classes"].items() if labels.get(k) == "hotspot")
    nhs = sum(v for k, v in info["classes"].items() if labels.get(k) == "non-hotspot")
    if hs and nhs:
        info["n_hotspot"], info["n_non_hotspot"] = hs, nhs
        info["hotspot_fraction"] = round(hs / (hs + nhs), 5)
        # A constant "non-hotspot" predictor scores this. It is the number any
        # reported accuracy must be compared against, and it is usually >95%.
        info["majority_baseline_accuracy"] = round(nhs / (hs + nhs), 4)
    if info["classes"] and all(v == "unknown" for v in labels.values()):
        info["label_warning"] = (
            "class directories present but unlabelled - confirm which is hotspot "
            "before training. [VERIFY]"
        )
    return info


def _guess_label(name: str) -> str:
    """
    Map a class-directory name to hotspot / non-hotspot.

    Matches on the trailing token after stripping a leading split prefix, so
    `train_nhs`, `test_hs`, `hotspot` and `NHS` all resolve. Negatives are tested
    first because "nhs" contains "hs".
    """
    n = name.strip().lower().replace(" ", "").replace("-", "_")
    for prefix in ("train_", "test_", "valid_", "val_"):
        if n.startswith(prefix):
            n = n[len(prefix):]
            break
    if any(n == tok or n.endswith("_" + tok) or n == tok.replace("-", "_")
           for tok in (t.replace("-", "_") for t in NONHOTSPOT_TOKENS)):
        return "non-hotspot"
    if any(n == tok or n.endswith("_" + tok)
           for tok in (t.replace("-", "_") for t in HOTSPOT_TOKENS)):
        return "hotspot"
    return "unknown"


def preview_split(
    split_root: str | Path,
    out_path: str | Path,
    n_per_class: int = 6,
    benchmark: str = "",
) -> dict:
    """
    Grid of sample tiles, one row per detected class.

    Falls back to an unlabelled grid when no class structure is found, rather
    than inventing labels.
    """
    root = Path(split_root)
    info = inspect_split(root)
    if info["layout"] == "unknown":
        raise FileNotFoundError(f"Nothing readable under {root}: {info.get('error', '')}")

    if info["layout"] == "class_subdirs":
        groups = {
            d: [p for p in sorted((root / d).rglob("*")) if p.is_file() and raster.is_readable(p)]
            for d in info["classes"]
        }
    else:
        groups = {
            "<unlabelled>": [
                p for p in sorted(root.iterdir()) if p.is_file() and raster.is_readable(p)
            ]
        }
    groups = {k: v for k, v in groups.items() if v}
    if not groups:
        exts = info["extensions"]
        raise FileNotFoundError(
            f"No readable image tiles under {root}. Extensions present: {exts}. "
            "If the tiles are stored in a layout format (e.g. .glp) rather than "
            "rasters, use the layout preview instead."
        )

    ncols = n_per_class
    fig, axs = style.new_grid(
        len(groups) * ncols,
        ncols=ncols,
        panel=1.6,
        title=f"ICCAD-12 hotspot - {benchmark or root.parent.name} / {root.name}",
        caption=True,
    )

    for r, (cls, files) in enumerate(groups.items()):
        picks = files[:: max(1, len(files) // ncols)][:ncols]
        for c in range(ncols):
            ax = axs[r * ncols + c]
            if c >= len(picks):
                ax.set_visible(False)
                continue
            try:
                arr = raster.read_tile(picks[c])
                ax.imshow(arr, cmap=style.cmap_for("mask"), interpolation="nearest")
                ax.set_title(picks[c].name[:16], fontsize=6, pad=2)
            except Exception as exc:  # noqa: BLE001
                ax.text(0.5, 0.5, type(exc).__name__, ha="center", va="center",
                        fontsize=6, color="#b00020", transform=ax.transAxes)
            if c == 0:
                label = info["class_label_guess"].get(cls, "unknown")
                ax.set_ylabel(f"{cls}\n({label}, n={len(files)})", fontsize=7)

    counts = info["classes"]
    ratio = info.get("imbalance_ratio")
    style.add_caption(
        fig,
        f"split     : {root}\n"
        f"layout    : {info['layout']}   classes={counts}   extensions={info['extensions']}\n"
        f"balance   : "
        + (
            f"majority:minority = {ratio}:1"
            + (
                f"; a constant non-hotspot predictor already scores "
                f"{info['majority_baseline_accuracy']:.2%} accuracy here, so accuracy is "
                f"not a usable metric - report recall, false alarms and PR / "
                f"cost-sensitive operating points. [L5, L6]"
                if "majority_baseline_accuracy" in info
                else " - labels unresolved. [VERIFY]"
            )
            if ratio
            else "class balance undetermined; confirm labels before training. [VERIFY]"
        )
        + "\n"
        f"role      : OPTIONAL perception stage only. Gate C requires this to show "
        f"independent operational value before it may condition the simulator; it is "
        f"never a dependency of forward simulation. [ENG; U2]\n"
        f"caution   : strong ICCAD-2012 numbers are documented to overstate "
        f"generalisation to harder unseen pattern distributions, so a design/OOD probe "
        f"split is added alongside the benchmark split. [L6]",
    )
    return {"output": style.save(fig, out_path), **info}
