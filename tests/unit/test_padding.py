"""
Boundary padding and derivative stencils per process.

Spec: TECHNICAL_IMPLEMENTATION.md M.1 | Evidence: [M1, P1, P2]

Periodic handling where the source formulation uses periodic boundaries; the
verified operator per process elsewhere. Universal zero padding must not be
reachable as a silent default - only as the explicit diagnostic arm of the physics
ablation.
"""
