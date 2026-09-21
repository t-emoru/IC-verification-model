#!/usr/bin/env python3
"""
Stage-0 preview: render sample figures for each dataset.

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Stage: 0 | Driver for swm.visualization.preview

Run `scripts/03_inventory_raw.py` first - it reports the real formats, and these
previews are more useful once you know what they are looking at.

    # everything it can find
    python scripts/04_preview_samples.py --all

    # one dataset
    python scripts/04_preview_samples.py --dataset rnn_data
    python scripts/04_preview_samples.py --dataset lithodata --n-cases 4

    # one specific file
    python scripts/04_preview_samples.py --file "/data/RNN data/Grain_growth/train_hybrid_thin.npz"

Figures land in `previews/` (git-ignored) with a provenance caption on each.
Failures are reported per item and never abort the run: a corpus where three of
four datasets render is more informative than a traceback.
"""

from __future__ import annotations

import argparse
import json
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from swm.data.paths import discover, repo_root, resolve_data_root  # noqa: E402
from swm.visualization.preview import hotspot, layout, lithodata, microstructure  # noqa: E402

RESULTS: list[dict] = []


def record(name: str, fn, *a, **kw) -> None:
    """Run one preview, recording success or failure without aborting."""
    try:
        out = fn(*a, **kw)
        path = out.get("output") if isinstance(out, dict) else None
        if path:
            print(f"  ok    {name}  ->  {path}")
            RESULTS.append({"name": name, "status": "ok", "output": path})
        else:
            reason = out.get("reason", "no output") if isinstance(out, dict) else "no output"
            print(f"  skip  {name}  ({reason})")
            RESULTS.append({"name": name, "status": "skipped", "reason": reason})
    except Exception as exc:  # noqa: BLE001
        print(f"  FAIL  {name}  {type(exc).__name__}: {exc}")
        RESULTS.append({
            "name": name, "status": "failed",
            "error": f"{type(exc).__name__}: {exc}",
            "traceback": traceback.format_exc(limit=3),
        })


# ---------------------------------------------------------------------------


def preview_rnn(root: Path, out: Path, n_frames: int) -> None:
    """Phase-field deposit: one trajectory per process, plus gt-vs-pred where paired."""
    print("\n[rnn_data] phase-field deposit")
    for proc_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        proc = proc_dir.name
        npzs = sorted(proc_dir.glob("*.npz"))
        zips = sorted(proc_dir.glob("*.zip"))

        # A training/validation file shows the raw physics without blanked frames.
        primary = next(
            (p for p in npzs if p.stem in ("train", "valid")),
            next((p for p in npzs if "train" in p.stem), npzs[0] if npzs else None),
        )
        if primary:
            record(
                f"{proc}/{primary.stem}",
                microstructure.preview_trajectory,
                primary,
                out / f"rnn_{proc}_{primary.stem}.png",
                n_frames=n_frames,
                process=proc,
            )

        # Ground-truth / prediction pairs show the published model's error growth.
        for gt in [p for p in npzs if "ground_truth" in p.stem]:
            pred = gt.parent / gt.name.replace("ground_truth", "prediction")
            if not pred.exists():  # deposit contains a known 'coonfig' typo
                alts = [p for p in npzs if "prediction" in p.stem
                        and p.stem.replace("prediction", "") == gt.stem.replace("ground_truth", "")]
                pred = alts[0] if alts else None
            if pred and pred.exists():
                record(
                    f"{proc}/{gt.stem} vs prediction",
                    microstructure.preview_gt_vs_pred,
                    gt, pred, out / f"rnn_{proc}_{gt.stem}_cmp.png",
                    n_frames=max(4, n_frames - 2), process=proc,
                )
            else:
                record(f"{proc}/{gt.stem} vs prediction",
                       lambda: {"reason": f"no prediction counterpart for {gt.name}"})

        for z in zips:
            record(
                f"{proc}/{z.stem} (case 0)",
                microstructure.preview_grain_growth_cases,
                z, out / f"rnn_{proc}_{z.stem}_case0.png", case=0, n_frames=n_frames,
            )


def preview_lithodata(root: Path, out: Path, n_cases: int) -> None:
    """LithoBench payload: one figure per subset."""
    print("\n[lithodata] LithoBench payload")
    subsets = lithodata.discover_subsets(root)
    if not subsets:
        print(f"  no subset directories under {root}")
        return
    for subset, folders in subsets.items():
        print(f"  {subset}: folders {folders}")
        record(
            f"lithodata/{subset}",
            lithodata.preview_cases,
            root / subset, out / f"lithodata_{subset}.png", n_cases=n_cases,
        )
        # Vector geometry, if the subset ships any.
        for vec in ("glp", "gds"):
            d = root / subset / vec
            if not d.is_dir():
                continue
            files = sorted(d.iterdir())[:4]
            if not files:
                continue
            if vec == "glp":
                record(f"lithodata/{subset}/glp", layout.preview_glp_files,
                       files, out / f"lithodata_{subset}_glp.png",
                       title=f"{subset} - GLP layouts")
            else:
                record(f"lithodata/{subset}/gds", layout.preview_gds,
                       files[0], out / f"lithodata_{subset}_gds.png")


def preview_hotspot(root: Path, out: Path, n_per_class: int) -> None:
    """ICCAD-12 hotspot benchmarks: one figure per benchmark/split."""
    print("\n[iccad12_hotspot] hotspot benchmark")
    for bench in sorted(p for p in root.iterdir() if p.is_dir()):
        for split in ("train", "test"):
            d = bench / split
            if not d.is_dir():
                continue
            info = hotspot.inspect_split(d)
            print(f"  {bench.name}/{split}: layout={info['layout']} classes={info['classes']}")
            record(
                f"hotspot/{bench.name}/{split}",
                hotspot.preview_split,
                d, out / f"hotspot_{bench.name}_{split}.png",
                n_per_class=n_per_class, benchmark=bench.name,
            )


def preview_benchmark_layouts(root: Path, out: Path) -> None:
    """Layout testcases shipped inside the LithoBench repository."""
    print("\n[lithobench_benchmark] layout testcases")
    for sub in sorted(p for p in root.iterdir() if p.is_dir()):
        files = [p for p in sorted(sub.rglob("*")) if p.suffix.lower() == ".glp"][:4]
        if files:
            record(f"benchmark/{sub.name}", layout.preview_glp_files,
                   files, out / f"benchmark_{sub.name}_glp.png",
                   title=f"LithoBench benchmark - {sub.name}")


# ---------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default=None, help="default: previews/")
    ap.add_argument("--dataset", choices=["rnn_data", "lithodata", "iccad12_hotspot",
                                          "lithobench_benchmark"], default=None)
    ap.add_argument("--all", action="store_true", help="preview every dataset found")
    ap.add_argument("--file", default=None, help="preview one specific file")
    ap.add_argument("--key", default=None, help="array key, for --file on a multi-array npz")
    ap.add_argument("--sequence", type=int, default=0, help="which sequence to show")
    ap.add_argument("--n-frames", type=int, default=8)
    ap.add_argument("--n-cases", type=int, default=3)
    ap.add_argument("--n-per-class", type=int, default=6)
    args = ap.parse_args()

    out = Path(args.out) if args.out else repo_root() / "previews"
    out.mkdir(parents=True, exist_ok=True)

    if args.file:
        p = Path(args.file)
        print(f"single file: {p}")
        if p.suffix == ".zip":
            record(p.name, microstructure.preview_grain_growth_cases, p,
                   out / f"{p.stem}_case{args.sequence}.png",
                   case=args.sequence, n_frames=args.n_frames)
        elif p.suffix in (".npz", ".npy"):
            record(p.name, microstructure.preview_trajectory, p, out / f"{p.stem}.png",
                   key=args.key, sequence=args.sequence, n_frames=args.n_frames)
        elif p.suffix.lower() == ".glp":
            record(p.name, layout.preview_glp_files, [p], out / f"{p.stem}.png")
        elif p.suffix.lower() in (".gds", ".oas"):
            record(p.name, layout.preview_gds, p, out / f"{p.stem}.png")
        else:
            print(f"  no preview handler for {p.suffix!r}")
        return _finish(out)

    if not (args.all or args.dataset):
        ap.error("pass --all, --dataset <name>, or --file <path>")

    root = resolve_data_root(args.data_root)
    found = discover(root)
    print(f"data root : {root}")

    wanted = [args.dataset] if args.dataset else list(found)
    handlers = {
        "rnn_data": lambda p: preview_rnn(p, out, args.n_frames),
        "lithodata": lambda p: preview_lithodata(p, out, args.n_cases),
        "iccad12_hotspot": lambda p: preview_hotspot(p, out, args.n_per_class),
        "lithobench_benchmark": lambda p: preview_benchmark_layouts(p, out),
    }
    for key in wanted:
        path = found.get(key)
        if path is None:
            print(f"\n[{key}] NOT FOUND under {root} - skipping")
            continue
        handlers[key](path)

    return _finish(out)


def _finish(out: Path) -> int:
    manifest = out / "preview_manifest.json"
    manifest.write_text(json.dumps({
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "results": RESULTS,
    }, indent=2))

    ok = sum(r["status"] == "ok" for r in RESULTS)
    skip = sum(r["status"] == "skipped" for r in RESULTS)
    fail = sum(r["status"] == "failed" for r in RESULTS)
    print(f"\n{ok} rendered, {skip} skipped, {fail} failed  ->  {out}")
    print(f"manifest: {manifest}")
    if fail:
        print("\nFailures (usually a format assumption that needs correcting):")
        for r in RESULTS:
            if r["status"] == "failed":
                print(f"  {r['name']}: {r['error']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
