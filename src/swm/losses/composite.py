"""
Weighted composition of loss terms.

Spec: TECHNICAL_IMPLEMENTATION.md G.1

    L = lambda_1 * L1
      + lambda_g * L_grad
      + lambda_s * L_spectral
      + lambda_phys * L_phys
      + lambda_aux * L_aux

Starting weights (l1 1.0, gradient 0.5, spectral 0.1) are engineering starting
points, not literature optima. [ENG; O1]

Logs each term separately so that `configs/experiments/physics_ablation.yaml` can
attribute a change to a specific term rather than to the aggregate.
"""
