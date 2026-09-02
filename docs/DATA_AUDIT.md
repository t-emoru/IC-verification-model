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
