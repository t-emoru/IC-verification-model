"""
Evaluation artifact writer.

Spec: TECHNICAL_IMPLEMENTATION.md P

    eval/<run_id>/
    |- metrics_summary.json
    |- predictions.parquet
    |- horizon_metrics.parquet
    |- scientific_metrics.parquet
    |- physics_violations.parquet
    |- qualitative_strips/
    |- spectral_diagnostics/
    |- uncertainty/
    `- report.md

Proposal evaluations additionally write candidate lineage, initial and refined
proposals, simulator outputs, objective decomposition, OOD flags and rejection
reasons. [ENG; M6, L9]

The bundle is fixed rather than per-experiment, so that any two runs are directly
comparable and a missing artifact is visible as a missing file.
"""
