"""
Optional physics-residual and invariant losses.

Spec: TECHNICAL_IMPLEMENTATION.md G.1, D.4 | Evidence: [P1, M1, N5]

Process-gated and ablated one at a time. Never switched on merely because the
source data came from a PDE solver. [ENG; M1, P1, P2, P3]

PINN-style residuals appear here as AUXILIARY CONSTRAINTS only. PINN as the
universal raster forecaster is rejected as a default for this project, which has
dense field trajectories and seeks a reusable operator across initial conditions -
a different problem from the one PINNs solve well. [ENG; N5, N1, N2]

Verified hard constraints belong in `swm.constraints`, not here. This module is
for soft terms.
"""
