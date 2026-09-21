"""
Previews for vector layout files (.glp, .gds, .oas).

Spec: TECHNICAL_IMPLEMENTATION.md B.3 | Evidence: [L1, L2, L4]

Covers the LithoBench repository's benchmark/ testcases and any layout-format
tiles found elsewhere. GDSII/OASIS need an external reader (gdstk or klayout);
when it is absent this module says so plainly rather than failing obscurely.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from swm.data.readers import glp as glp_reader
from swm.visualization.preview import style


def preview_glp_files(
    paths: list[str | Path],
    out_path: str | Path,
    size: int = 512,
    title: str = "GLP layouts",
) -> dict:
    """
    Rasterise and render a set of .glp files.

    Files whose geometry could not be recovered show their first header lines
    instead of a blank panel, which is what tells you the grammar assumption in
    `readers/glp.py` needs tightening.
    """
    paths = [Path(p) for p in paths]
    fig, axs = style.new_grid(len(paths), ncols=min(4, len(paths)), panel=2.2,
                              title=title, caption=True)
    lines: list[str] = []
    total_unparsed = 0

    for ax, p in zip(axs, paths):
        try:
            layout = glp_reader.parse(p)
            total_unparsed += len(layout.unparsed)
            img = glp_reader.rasterize(layout, size=size)
            if img is None:
                head = "\n".join(layout.header_lines[:5])[:180]
                ax.text(0.02, 0.98, f"no geometry recovered\n\n{head}", fontsize=5.5,
                        va="top", ha="left", family="monospace", color="#b00020",
                        transform=ax.transAxes)
                ax.set_facecolor("#f7f7f7")
            else:
                ax.imshow(img, cmap=style.cmap_for("mask"), interpolation="nearest")
            ax.set_title(p.name[:22], fontsize=7, pad=2)
            lines.append(layout.summary())
        except Exception as exc:  # noqa: BLE001
            ax.text(0.5, 0.5, f"{type(exc).__name__}", ha="center", va="center",
                    fontsize=7, color="#b00020", transform=ax.transAxes)
            lines.append(f"{p.name}: FAILED {exc}")

    style.add_caption(
        fig,
        "\n".join(f"file      : {ln}" for ln in lines)
        + f"\nparser    : tolerant preview parser, grammar [VERIFY]. "
        f"{total_unparsed} line(s) not interpreted across these files - a nonzero "
        f"count means readers/glp.py should be tightened against the real grammar "
        f"before any geometry from it is trusted.\n"
        "authority : geometry that feeds a metric must go through the pinned "
        "LithoBench implementation, not this preview. [L1, L2]",
    )
    return {"output": style.save(fig, out_path), "summaries": lines,
            "unparsed_lines": total_unparsed}


def preview_gds(path: str | Path, out_path: str | Path, layer: int | None = None) -> dict:
    """
    Render a GDSII/OASIS file, if a reader is installed.

    gdstk is an optional dependency: only two files in the corpus are known to
    need it (rule_cell.oas and the gds/ folders), so it is not worth making it a
    hard requirement of the whole project.
    """
    path = Path(path)
    try:
        import gdstk
    except ImportError:
        return {
            "output": None,
            "skipped": True,
            "reason": (
                f"gdstk not installed, so {path.name} cannot be rendered. "
                "Install with `pip install gdstk` (optional extra: .[layout]). "
                "Everything else in the preview suite works without it."
            ),
        }

    lib = gdstk.read_gds(str(path)) if path.suffix.lower() != ".oas" else gdstk.read_oas(str(path))
    cells = lib.cells
    if not cells:
        return {"output": None, "skipped": True, "reason": f"{path.name} contains no cells"}

    fig, axs = style.new_grid(min(4, len(cells)), ncols=min(4, len(cells)), panel=2.4,
                              title=f"{path.name} - {len(cells)} cell(s)", caption=True)
    notes = []
    for ax, cell in zip(axs, cells[:4]):
        polys = cell.get_polygons(layer=layer) if layer is not None else cell.get_polygons()
        for poly in polys[:4000]:
            ax.fill(poly[:, 0], poly[:, 1], color="#222222", linewidth=0)
        ax.set_aspect("equal")
        ax.set_title(cell.name[:22], fontsize=7, pad=2)
        notes.append(f"{cell.name}: {len(polys)} polygons")

    style.add_caption(fig, f"file      : {path}\ncells     : " + "; ".join(notes))
    return {"output": style.save(fig, out_path), "cells": notes}
