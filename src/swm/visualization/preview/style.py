"""
Shared figure style for dataset previews.

Colormap choice is a scientific decision here, not decoration. A conserved
composition field, a multi-order-parameter grain field and a binary mask carry
different meaning, and rendering all three with the same map invites the reader
to compare things that are not comparable.

Rule: continuous physical fields get a perceptually uniform map with a shared
colour scale across frames, so apparent brightness change means real change.
Per-frame autoscaling is available but off by default, because it makes a
decaying wave look constant - which is exactly the artifact that would hide a
model failure.
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")  # headless; previews are written to disk
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# Field type -> colormap.
CMAPS = {
    "phase": "viridis",       # generic phase field
    "composition": "RdBu_r",  # conserved, signed about a mean -> diverging
    "grain": "turbo",         # multi-order-parameter / label-like
    "wave": "coolwarm",       # signed oscillatory
    "mask": "gray",           # binary layout / mask
    "intensity": "inferno",   # aerial / resist intensity
    "error": "magma",
}

PROCESS_CMAP = {
    "Plane_wave_propagation": "wave",
    "Spinodal_decomposition": "composition",
    "Grain_growth": "grain",
    "Dendrite_growth": "phase",
}

FIG_BG = "white"
CAPTION_SIZE = 7.5
TITLE_SIZE = 10


def cmap_for(field_type: str) -> str:
    return CMAPS.get(field_type, "viridis")


def shared_limits(frames: np.ndarray, robust: bool = True) -> tuple[float, float]:
    """
    One colour scale across a set of frames.

    `robust` clips to the 0.5/99.5 percentiles so a handful of outlier pixels
    cannot flatten the whole strip to a single tone.
    """
    finite = frames[np.isfinite(frames)]
    if finite.size == 0:
        return 0.0, 1.0
    if robust:
        lo, hi = np.percentile(finite, [0.5, 99.5])
        if hi - lo < 1e-12:
            lo, hi = float(finite.min()), float(finite.max())
    else:
        lo, hi = float(finite.min()), float(finite.max())
    if hi - lo < 1e-12:
        hi = lo + 1.0
    return float(lo), float(hi)


def is_blank(frame: np.ndarray, tol: float = 1e-9) -> bool:
    """
    Detect a deliberately blanked frame.

    The deposit's prediction arrays blank the input frames (frames 1-10 of each
    clip, or frame 1 for the 1-input tests) and expect you to take them from the
    ground-truth file. Flagging them in a preview prevents the reader from
    concluding the model predicted an empty field.
    """
    finite = frame[np.isfinite(frame)]
    if finite.size == 0:
        return True
    return bool(np.ptp(finite) <= tol)


def new_grid(
    n: int,
    ncols: int = 8,
    panel: float = 1.6,
    title: str | None = None,
    caption: str | None = None,
):
    """Grid of square image axes with room for a title and a caption block."""
    ncols = max(1, min(ncols, n))
    nrows = int(np.ceil(n / ncols))
    cap_pad = 0.9 if caption else 0.25
    fig, axes = plt.subplots(
        nrows,
        ncols,
        figsize=(panel * ncols, panel * nrows + cap_pad + 0.35),
        squeeze=False,
        facecolor=FIG_BG,
    )
    flat = [ax for row in axes for ax in row]
    for ax in flat:
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_linewidth(0.4)
            spine.set_color("#999999")
    for ax in flat[n:]:
        ax.set_visible(False)
    if title:
        fig.suptitle(title, fontsize=TITLE_SIZE, y=0.995)
    return fig, flat


def add_caption(fig, text: str) -> None:
    """
    Attach the provenance/context block beneath a figure.

    Lines are wrapped to the figure width rather than allowed to run off the
    edge. A caption that clips is worse than no caption: it looks complete while
    silently truncating the shape, dtype or [VERIFY] flag it exists to carry.
    """
    import textwrap

    fig_w_in = fig.get_size_inches()[0]
    # ~1.45 monospace chars per 0.1 inch at CAPTION_SIZE, measured empirically.
    width = max(60, int(fig_w_in * 14.5))

    wrapped: list[str] = []
    for line in text.splitlines():
        prefix = ""
        if ":" in line[:12]:
            prefix = " " * (line.index(":") + 2)
        chunks = textwrap.wrap(line, width=width, subsequent_indent=prefix) or [""]
        wrapped.extend(chunks)

    body = "\n".join(wrapped)
    # Reserve vertical room proportional to the wrapped line count.
    fig._swm_caption_lines = len(wrapped)  # type: ignore[attr-defined]
    fig.text(
        0.008,
        0.004,
        body,
        fontsize=CAPTION_SIZE,
        family="monospace",
        va="bottom",
        ha="left",
        color="#333333",
        linespacing=1.35,
    )


def save(fig, out_path, dpi: int = 130) -> str:
    """
    Write a figure and close it.

    The area reserved for the caption is computed from how many lines the caption
    actually wrapped to, so a long provenance block grows the figure instead of
    overlapping the images.
    """
    from pathlib import Path

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    n_lines = getattr(fig, "_swm_caption_lines", 0)
    if n_lines:
        line_in = CAPTION_SIZE * 1.35 / 72.0
        needed = n_lines * line_in + 0.18
        w, h = fig.get_size_inches()
        image_h = h - 0.9 - 0.35  # room originally reserved in new_grid
        fig.set_size_inches(w, image_h + needed + 0.45, forward=True)
        bottom = needed / fig.get_size_inches()[1]
    else:
        bottom = 0.02

    fig.tight_layout(rect=(0, bottom, 1, 0.975))
    fig.savefig(out_path, dpi=dpi, facecolor=FIG_BG)
    plt.close(fig)
    return str(out_path)
