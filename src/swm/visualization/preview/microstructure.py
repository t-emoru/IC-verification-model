"""
Previews for the phase-field deposit (RNN data).

Spec: TECHNICAL_IMPLEMENTATION.md B.2, F.2 | Evidence: [D1, M1, P1, P2, P3]

Renders a time strip from one sequence so that the physics is visible: a wave
propagating and decaying, grains coarsening, a composition field separating,
a dendrite branching. Every panel is annotated with its frame index and every
figure carries the file, key, shape, dtype and value range, so a preview can be
traced back to exactly what produced it.

Two behaviours matter more than the plotting:

1. Axis order is INFERRED and then stated in the caption rather than assumed.
   The deposit mixes (N, T, H, W) with (N, 1, H, W) for the grain-growth clips,
   and reading one as the other silently transposes sequences into frames.

2. Blank frames are DETECTED and labelled. The prediction arrays deliberately
   blank their input frames and expect you to fetch them from the ground-truth
   file. Unlabelled, they look like a model that predicted nothing.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from swm.data.readers import npz_stream as ns
from swm.visualization.preview import style

# Per-process physical context shown in captions.
PROCESS_CONTEXT = {
    "Plane_wave_propagation": (
        "Plane-wave propagation. Analytic ground truth: amplitude/phase/frequency/"
        "decay are recoverable, so this is the one process with an exact physical "
        "check rather than a descriptor approximation. [M1]"
    ),
    "Grain_growth": (
        "Grain growth. Multi-order-parameter phase field, periodic boundaries. "
        "Scientific target is the coarsening trend and grain-size distribution, "
        "not per-grain pixel agreement. [M1, P2]"
    ),
    "Spinodal_decomposition": (
        "Spinodal decomposition. Conserved Cahn-Hilliard-type dynamics: mean "
        "composition should be invariant, which makes mass drift a real physical "
        "check here and only here. [P1, M1]"
    ),
    "Dendrite_growth": (
        "Dendritic growth. Couples phase and thermal variables, so the visible "
        "field is a PARTIAL view of the state - the project's strongest "
        "partial-observability probe. [M1, P3]"
    ),
}


@dataclass
class AxisSpec:
    """Inferred meaning of each array axis."""

    layout: str  # e.g. "(N, T, H, W)"
    n_sequences: int
    n_frames: int
    height: int
    width: int
    confident: bool
    note: str = ""


def infer_axes(shape: tuple[int, ...]) -> AxisSpec:
    """
    Infer sequence/frame/spatial axes from an array shape.

    Deliberately conservative: it reports `confident=False` when the shape is
    ambiguous rather than picking silently, and the caller surfaces that in the
    caption. An unflagged wrong guess here corrupts every frame index downstream.
    """
    if len(shape) == 4:
        n, t, h, w = shape
        if h == w:
            note = ""
            if t == 1:
                note = "T=1: pre-cut clips stored one frame per item (grain-growth style)"
            return AxisSpec("(N, T, H, W)", n, t, h, w, True, note)
        return AxisSpec("(N, T, H, W)", n, t, h, w, False, "non-square frames; verify axis order")
    if len(shape) == 3:
        t, h, w = shape
        if h == w:
            return AxisSpec("(T, H, W)", 1, t, h, w, True, "single sequence")
        return AxisSpec("(T, H, W)", 1, t, h, w, False, "non-square frames; verify axis order")
    if len(shape) == 2:
        h, w = shape
        return AxisSpec("(H, W)", 1, 1, h, w, True, "single frame")
    return AxisSpec(str(shape), 0, 0, 0, 0, False, "unrecognised rank; specify axes manually")


def _pick_frames(n_frames: int, k: int) -> list[int]:
    """Evenly spaced frame indices, always including first and last."""
    if n_frames <= k:
        return list(range(n_frames))
    return sorted({int(round(i)) for i in np.linspace(0, n_frames - 1, k)})


def preview_trajectory(
    path: str | Path,
    out_path: str | Path,
    key: str | None = None,
    sequence: int = 0,
    n_frames: int = 8,
    field_type: str | None = None,
    process: str | None = None,
    per_frame_scale: bool = False,
) -> dict:
    """
    Render one sequence as a time strip.

    Reads only the requested sequence, so this is safe on the 26 GB members.
    Returns a dict of what was rendered, for the inventory/report.
    """
    path = Path(path)
    headers = ns.array_headers(path)
    if key is None:
        key = _default_key(headers, path)
    hdr = headers[key]
    axes = infer_axes(hdr.shape)

    process = process or _guess_process(path)
    field_type = field_type or style.PROCESS_CMAP.get(process or "", "phase")

    # Pull exactly one sequence.
    if len(hdr.shape) >= 4:
        block = ns.read_slice(path, key, start=sequence, count=1)[0]  # (T, H, W)
    elif len(hdr.shape) == 3:
        idx = _pick_frames(hdr.shape[0], n_frames)
        block = ns.read_slice(path, key, start=idx[0], count=idx[-1] - idx[0] + 1)
        block = block[[i - idx[0] for i in idx]]
    else:
        block = ns.read_slice(path, key, start=0, count=1)

    # The deposit stores float16. Upcast before percentile/statistics work:
    # np.percentile on float16 accumulates visible error, and the colour limits
    # it produces drive every frame in the strip.
    block = np.asarray(block, dtype=np.float32)
    block = np.atleast_3d(np.squeeze(block))
    if block.ndim == 2:
        block = block[None, ...]

    idx = _pick_frames(block.shape[0], n_frames)
    frames = block[idx]

    blank = [style.is_blank(f) for f in frames]
    vmin, vmax = style.shared_limits(frames[~np.array(blank)] if not all(blank) else frames)

    title = f"{process or path.stem} - {path.name} [{key}] - sequence {sequence}"
    fig, axs = style.new_grid(len(idx), ncols=min(8, len(idx)), title=title, caption=True)

    for ax, f, fi, is_b in zip(axs, frames, idx, blank):
        if per_frame_scale:
            lo, hi = style.shared_limits(f[None])
        else:
            lo, hi = vmin, vmax
        ax.imshow(f, cmap=style.cmap_for(field_type), vmin=lo, vmax=hi, interpolation="nearest")
        label = f"t={fi}" + ("  BLANK" if is_b else "")
        ax.set_title(label, fontsize=7, color="#b00020" if is_b else "#222222", pad=2)

    finite = frames[np.isfinite(frames)]
    caption = (
        f"file      : {path}\n"
        f"array     : {key}  shape={hdr.shape}  dtype={hdr.dtype}  "
        f"({ns.human_bytes(hdr.nbytes)} uncompressed)\n"
        f"axes      : {axes.layout}  N={axes.n_sequences} T={axes.n_frames} "
        f"H={axes.height} W={axes.width}"
        + ("" if axes.confident else "   [VERIFY: ambiguous shape]")
        + (f"   {axes.note}" if axes.note else "")
        + "\n"
        f"values    : min={finite.min():.4g} max={finite.max():.4g} "
        f"mean={finite.mean():.4g}  scale={'per-frame' if per_frame_scale else 'shared'}\n"
        f"frames    : {idx}"
        + (f"   blank={[i for i, b in zip(idx, blank) if b]}" if any(blank) else "")
        + "\n"
        f"context   : {PROCESS_CONTEXT.get(process or '', 'process context not registered')}"
    )
    style.add_caption(fig, caption)
    saved = style.save(fig, out_path)

    return {
        "output": saved,
        "file": str(path),
        "key": key,
        "shape": hdr.shape,
        "dtype": str(hdr.dtype),
        "axes": axes.layout,
        "axes_confident": axes.confident,
        "sequence": sequence,
        "frames": idx,
        "blank_frames": [i for i, b in zip(idx, blank) if b],
        "vmin": float(finite.min()),
        "vmax": float(finite.max()),
    }


def preview_gt_vs_pred(
    gt_path: str | Path,
    pred_path: str | Path,
    out_path: str | Path,
    sequence: int = 0,
    n_frames: int = 6,
    gt_key: str | None = None,
    pred_key: str | None = None,
    process: str | None = None,
) -> dict:
    """
    Three-row comparison: ground truth, deposited prediction, absolute error.

    This is the single most informative view of the deposit, because it shows the
    published model's own error growing with horizon - the phenomenon `H_pix` and
    `H_sci` are defined to measure. It also makes the blanked input frames
    obvious.

    Note the frame-count mismatch: prediction clips are 60 frames (10 input + 50
    output) while ground-truth sequences are 100 or 200 frames, so the two are
    NOT aligned by index. Alignment is reported, not assumed. [VERIFY; D1]
    """
    gt_path, pred_path = Path(gt_path), Path(pred_path)
    gt_h = ns.array_headers(gt_path)
    pd_h = ns.array_headers(pred_path)
    gt_key = gt_key or _default_key(gt_h, gt_path)
    pred_key = pred_key or _default_key(pd_h, pred_path)

    gt = np.squeeze(ns.read_slice(gt_path, gt_key, start=sequence, count=1)).astype(np.float32)
    pd = np.squeeze(ns.read_slice(pred_path, pred_key, start=sequence, count=1)).astype(np.float32)

    process = process or _guess_process(gt_path)
    field_type = style.PROCESS_CMAP.get(process or "", "phase")

    n_common = min(gt.shape[0], pd.shape[0])
    idx = _pick_frames(n_common, n_frames)
    g, p = gt[idx], pd[idx]
    err = np.abs(g - p)
    blank = [style.is_blank(f) for f in p]

    vmin, vmax = style.shared_limits(g)
    emax = float(err[np.isfinite(err)].max()) or 1.0

    title = f"{process or ''} - ground truth vs deposited prediction - sequence {sequence}"
    fig, axs = style.new_grid(3 * len(idx), ncols=len(idx), title=title, caption=True)

    for col, (gi, pi, ei, fi, is_b) in enumerate(zip(g, p, err, idx, blank)):
        a0, a1, a2 = axs[col], axs[len(idx) + col], axs[2 * len(idx) + col]
        a0.imshow(gi, cmap=style.cmap_for(field_type), vmin=vmin, vmax=vmax, interpolation="nearest")
        a0.set_title(f"t={fi}", fontsize=7, pad=2)
        a1.imshow(pi, cmap=style.cmap_for(field_type), vmin=vmin, vmax=vmax, interpolation="nearest")
        if is_b:
            a1.set_title("BLANK (input)", fontsize=6.5, color="#b00020", pad=2)
        a2.imshow(ei, cmap=style.cmap_for("error"), vmin=0, vmax=emax, interpolation="nearest")
        if col == 0:
            for ax, lab in ((a0, "truth"), (a1, "pred"), (a2, "|err|")):
                ax.set_ylabel(lab, fontsize=8)

    caption = (
        f"truth     : {gt_path.name} [{gt_key}] {gt_h[gt_key].shape}\n"
        f"prediction: {pred_path.name} [{pred_key}] {pd_h[pred_key].shape}\n"
        f"alignment : showing first {n_common} frames of each; clip lengths differ "
        f"(pred clips are 10 input + 50 output), so index alignment is NOT assumed "
        f"correct. [VERIFY; D1]\n"
        f"error     : |truth - pred|, shared scale 0..{emax:.4g}. Growth with t is the "
        f"phenomenon H_pix and H_sci quantify. [M1]\n"
        f"context   : {PROCESS_CONTEXT.get(process or '', '')}"
    )
    style.add_caption(fig, caption)
    saved = style.save(fig, out_path)
    return {"output": saved, "frames": idx, "max_abs_error": emax, "blank_frames": blank}


def preview_grain_growth_cases(
    zip_path: str | Path,
    out_path: str | Path,
    case: int | None = None,
    n_frames: int = 6,
) -> dict:
    """
    Preview one case from the packaged grain-growth test archives.

    `Test_200_frame_200615.zip` holds 1000 numbered subdirectories, each with
    `gt.npz` and `pd.npz`. Members are read straight out of the archive; the
    archive is never extracted.
    """
    zip_path = Path(zip_path)
    members = ns.list_nested(zip_path, suffix=".npz")
    if not members:
        raise FileNotFoundError(f"No .npz members inside {zip_path.name}")

    # Members are nested under a top-level directory named after the archive
    # (`Test_200_frame_200615/1/gt.npz`), and case numbering starts at 1, not 0.
    # Both were confirmed by the Stage-0 inventory and contradict the deposit
    # description's "listing from 0". Case ids are therefore discovered from the
    # archive rather than constructed from an assumed convention. [VERIFY; D1]
    case_ids = available_cases(zip_path, members)
    if case is None or case not in case_ids:
        chosen = case_ids[0] if case not in case_ids else case
        if case is not None and case not in case_ids:
            print(
                f"    note: case {case} not in {zip_path.name} "
                f"(ids run {case_ids[0]}..{case_ids[-1]}, n={len(case_ids)}); using {chosen}"
            )
        case = chosen

    gt_m = next((m for m in members if _case_of(m) == case and "gt" in Path(m).name), None)
    pd_m = next((m for m in members if _case_of(m) == case and "pd" in Path(m).name), None)
    if gt_m is None:
        raise FileNotFoundError(
            f"No gt.npz for case {case} in {zip_path.name}. Members: {members[:4]}"
        )

    gt = np.squeeze(ns.read_nested_npz(zip_path, gt_m)).astype(np.float32)
    pd = np.squeeze(ns.read_nested_npz(zip_path, pd_m)).astype(np.float32) if pd_m else None

    idx = _pick_frames(gt.shape[0], n_frames)
    rows = 1 if pd is None else 2
    fig, axs = style.new_grid(
        rows * len(idx),
        ncols=len(idx),
        title=f"Grain growth - {zip_path.name} - case {case}",
        caption=True,
    )
    vmin, vmax = style.shared_limits(gt[idx])
    for col, fi in enumerate(idx):
        axs[col].imshow(gt[fi], cmap=style.cmap_for("grain"), vmin=vmin, vmax=vmax,
                        interpolation="nearest")
        axs[col].set_title(f"t={fi}", fontsize=7, pad=2)
        if col == 0:
            axs[col].set_ylabel("gt", fontsize=8)
        if pd is not None and fi < pd.shape[0]:
            a = axs[len(idx) + col]
            a.imshow(pd[fi], cmap=style.cmap_for("grain"), vmin=vmin, vmax=vmax,
                     interpolation="nearest")
            if col == 0:
                a.set_ylabel("pd", fontsize=8)

    style.add_caption(
        fig,
        f"archive   : {zip_path}\n"
        f"members   : {len(members)} npz across {len(members)//2} cases "
        f"(ids {case_ids[0]}..{case_ids[-1]}); showing case {case}\n"
        f"gt shape  : {gt.shape}" + (f"   pd shape: {pd.shape}" if pd is not None else "") + "\n"
        f"context   : {PROCESS_CONTEXT['Grain_growth']}",
    )
    return {"output": style.save(fig, out_path), "case": case, "n_members": len(members)}


def _case_of(member: str) -> int | None:
    """Case id from a nested member path, tolerating a top-level archive folder."""
    for part in Path(member).parts[::-1]:
        if part.isdigit():
            return int(part)
    return None


def available_cases(zip_path: str | Path, members: list[str] | None = None) -> list[int]:
    """
    Sorted case ids actually present in a packaged test archive.

    Discovered, never assumed: the 256x256 archive holds 19 cases numbered from 1,
    where the deposit description states 20 numbered from 0. Recording the
    difference is Stage-0's job; silently indexing from 0 would raise on the
    first call and, worse, would quietly shift every case id by one if it did not.
    [VERIFY; D1]
    """
    members = members if members is not None else ns.list_nested(zip_path, suffix=".npz")
    return sorted({c for c in (_case_of(m) for m in members) if c is not None})


def _default_key(headers: dict, path: Path) -> str:
    """Choose an array when the caller did not name one."""
    if len(headers) == 1:
        return next(iter(headers))
    for candidate in ("arr_0", "data", "train", "valid", "test"):
        if candidate in headers:
            return candidate
    return max(headers, key=lambda k: headers[k].nbytes)


def _guess_process(path: Path) -> str | None:
    """Recover the process name from the directory the file sits in."""
    for part in path.parts[::-1]:
        if part in PROCESS_CONTEXT:
            return part
    return None
