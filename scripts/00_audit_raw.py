"""
Stage-0 raw data audit. **BLOCKING - no model result is accepted before this
script's output is committed.** [ENG; D1]

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Gate: A

Walks every file in `data/raw/`, opens each container, and records per file:
path, sha256, container keys, shape, dtype, min/max/mean/std/quantiles,
nan/inf counts, adjacent-frame MAE distribution, duplicate frame hashes,
paper_parent_count, deposit_shape, interpreted_parent_count,
parent_id_recoverable, parameter keys, frame dt if known, boundary-condition
source, and free-text notes.

Emits:
    docs/DATA_AUDIT.md                    human-readable audit of record
    data/manifests/raw_manifest.parquet   machine-readable per-file record

The three count fields are kept SEPARATE by design. The publication and the
deposit use different counting conventions in places, and no examined source
proves one universal explanation for every discrepancy [VERIFY]. This script
records the disagreement; it does not resolve it by choosing the convenient
reading.

Adjacent-frame MAE distribution and duplicate frame hashes exist to detect
staggered/overlapping clips before they can leak across a split.
"""
