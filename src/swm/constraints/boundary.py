"""
Process-aware boundary operators.

Spec: TECHNICAL_IMPLEMENTATION.md D.4, B.5 | Evidence: [M1, P1, P2]

Boundary conditions are enforced architecturally where verified. Grain growth's
source formulation uses periodic boundaries; the correct operator per process
comes from the audit, not from a default.

`configs/experiments/physics_ablation.yaml` deliberately compares the correct
operator against intentionally generic padding, as a diagnostic of how much the
boundary treatment actually matters for each process.
"""
