"""
Per-file inspection of raw archives. The blocking Stage-0 artifact.

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Gate: A | Driver: scripts/00_audit_raw.py

Records per source file: path, sha256, container_keys, shape, dtype,
min/max/mean/std/quantiles, nan_count/inf_count, adjacent_frame_MAE_distribution,
duplicate_frame_hashes, paper_parent_count, deposit_shape,
interpreted_parent_count, parent_id_recoverable, parameter_keys,
frame_dt_if_known, boundary_condition_source, notes.

`paper_parent_count`, `deposit_shape` and `interpreted_parent_count` are three
separate fields and are never reconciled into one. Publication and deposit use
different counting conventions where physical parent simulations, staggered clips
and flattened arrays are involved, and no examined source proves one universal
explanation. Preserving the disagreement is the audit's job. [VERIFY; D1, M1]
"""
