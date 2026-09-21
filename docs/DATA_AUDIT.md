# DATA_AUDIT.md

> **STATUS: TEMPLATE. NOT YET PRODUCED.**
> This document is the output of `scripts/00_audit_raw.py`. **No model result is
> accepted before this artifact is committed.** [ENG; D1] Gate A depends on it.

## 1. Per-file record

Produced for every source file, alongside `data/manifests/raw_manifest.parquet`:

| field | notes |
|---|---|
| `path` | |
| `sha256` | |
| `container_keys` | |
| `shape` | |
| `dtype` | |
| `min/max/mean/std/quantiles` | |
| `nan_count` / `inf_count` | |
| `adjacent_frame_MAE_distribution` | detects staggering and duplicate clips |
| `duplicate_frame_hashes` | |
| `paper_parent_count` | claimed by publication protocol |
| `deposit_shape` | claimed by deposit description |
| `interpreted_parent_count` | observed in the actual archive |
| `parent_id_recoverable` | drives split strategy |
| `parameter_keys` | |
| `frame_dt_if_known` | |
| `boundary_condition_source` | |
| `notes` | |

## 1b. Findings from the first inventory run (2026-09-02)

Source: `scripts/03_inventory_raw.py` against `C:\Users\tonyp\Downloads\data`.
These are observations, not yet resolutions. Each stays `[VERIFY]` until checked.

### Resolved by observation

| Question | Answer |
|---|---|
| npz array key | `data` (not `arr_0`) in the files probed |
| npz dtype | **float16** - halves the size estimates and caps achievable precision |
| litho raster format | PNG, **2048x2048**, mode=L (8-bit grey) |
| hotspot raster format | PNG, **1200x1200**, mode=L |
| hotspot class encoding | subdirectories `train_hs`/`train_nhs`, `test_hs`/`test_nhs` |
| glp header | `BEGIN` + `/* GL1TOGULP ... */`, `EQUIV`\|**`EQUV`**, `CNAME`, `LEVEL`, `CELL ... PRIME` |

### Discrepancies to carry forward

| # | Finding | Consequence |
|---|---|---|
| F1 | `Test_200_frame_256_200624.zip` holds **19** cases numbered **from 1**; deposit says 20 from 0 | case ids must be discovered, not constructed |
| F2 | Both grain zips nest members under a top-level archive folder | flat `<case>/gt.npz` paths do not resolve |
| F3 | ICCAD-1 `test_nhs` = **4679** on disk; Report.pdf Fig.3 says **3869** | record paper/deposit/disk counts separately |
| F4 | `ViaSet/levelsetILT` has 111,958 of 116,414 (**4,456 missing**) | level-set ILT reference is incomplete |
| F5 | `MetalSet` litho/printed/resist short by 49-50 of 16,472 | ~50 incomplete cases |
| F6 | `ViaSet` litho/pixelILT/printed/resist short by 9 of 116,414 | 9 incomplete cases |
| F7 | Only `MetalSet` has `gds/`; only MetalSet+ViaSet have `levelsetILT/` | per-subset view availability differs |
| F8 | `lithobench_benchmark/StdContact` (165) matches `lithodata/StdContactTest` (165), not `lithodata/StdContact` (163) | do not join these by name |
| F9 | Extension totals were truncated by a 200k file cap (6.9 GB reported vs 24.1 GB actual) | fixed; rerun with `--npz-headers` |

### Still unanswered

- Shapes/keys for the other 24 `.npz` files - rerun with `--npz-headers`.
- Whether `printed` is a thresholded print and `litho` the aerial intensity
  (avg bytes/tile 11 KB vs 243 KB is consistent with binary vs continuous, but
  size is circumstantial evidence, not a definition).
- Whether grain-growth parent identity is recoverable.
- Whether the spinodal field is the conserved composition variable.
- Value range of the float16 fields (needed before any affine scaling).

## 2. Reconciliation of counting conventions

Record each discrepancy between publication protocol, deposit description and
downloaded archive. Where a discrepancy cannot be explained, say so and mark it
**[VERIFY]** - do not select the interpretation that is most convenient for
training.

## 3. Field-semantics verification

| question | process | blocks |
|---|---|---|
| Is the exported field the conserved composition variable? | spinodal | mass-conservation projection [P1, D1] |
| Does ground truth conserve its mean to numerical tolerance? | spinodal | same |
| Which boundary condition is verified? | all | architectural BC enforcement [M1, P2] |
| Is temperature exported, or is thermal state hidden? | dendrite | observability claims [M1, P3] |
| Are parameters (e.g. `K`) recoverable per trajectory? | dendrite, plane wave | parameter heads, stratified reporting |
| Which parameters are *controllable* rather than merely recorded? | all | Stage 8 feasibility [D1, M6, M8] |

## 4. Split integrity

- parent/seed/initial-condition identity assigned **before** clip generation
- official test partitions preserved
- disjointness proven by parent ID, not by index arithmetic
- lithography: benchmark split plus source-design / non-overlap held-out split

## 5. Unresolved metadata

An explicit list. Anything here is unavailable to the model until resolved;
inference of a missing value is permitted only where mathematically justified and
independently validated. [D1, M1]
