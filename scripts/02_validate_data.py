"""
Stage-0 verification and manifest freeze. Gate A's decisive check.

Spec: TECHNICAL_IMPLEMENTATION.md M.2 | Gate: A

Checks:
    - no NaN/Inf; per-process range and field-semantics checks [D1]
    - split disjointness by parent_id (microstructure) / source_design (litho) [D1, L1]
    - manifest row/index consistency against the raw manifest [ENG]
    - spinodal mean-conservation diagnostic, run BEFORE any constraint is
      enabled - the diagnostic is what licenses the constraint, not the reverse
      [P1, M1]
    - source hash stability against `raw_manifest.parquet` [ENG]

On success, freezes the manifests and records their hashes. `--freeze-check`
re-verifies frozen manifests without rewriting them (used by the pre-commit hook)
so that a silent edit to a split cannot pass review.
"""
