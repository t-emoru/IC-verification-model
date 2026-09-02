"""
Wrapper around the pinned official LithoBench implementation.

Spec: TECHNICAL_IMPLEMENTATION.md F.3, O | Evidence: [L1, L2]

Metric keys, image scales and process-corner configuration are LOADED from the
pinned benchmark implementation, never hard-coded from memory. A quietly
reimplemented metric yields numbers that look comparable to published baselines
and are not, and the discrepancy is close to invisible in a results table.

The pinned commit is recorded in `configs/data/lithobench.yaml` and travels into
every run's provenance record.
"""
