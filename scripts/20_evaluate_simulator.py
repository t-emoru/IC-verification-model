"""
Scientific evaluation of a Forward Simulator.

Spec: TECHNICAL_IMPLEMENTATION.md F, P | Gates: B, E, F

Writes the standard evaluation bundle to `eval/<run_id>/`:

    metrics_summary.json
    predictions.parquet
    horizon_metrics.parquet
    scientific_metrics.parquet
    physics_violations.parquet
    qualitative_strips/
    spectral_diagnostics/
    uncertainty/
    report.md

Always reports persistence and linear extrapolation alongside the learned model,
because short horizons are strongly correlated and trivial skill is easily
mistaken for model skill. [E1, M1]

Computes `H_pix` and `H_sci` against tolerances read from
`docs/PREREGISTRATION.md`. If the tolerances are unset, the run is reported as
exploratory rather than confirmatory - the thresholds cannot be chosen after
seeing the curves. [ENG; M1]
"""
