"""
Spectral loss.

Spec: TECHNICAL_IMPLEMENTATION.md G.1 | Evidence: [ENG; M1, N3]

Protects high-frequency components. Motivated by PDE-Refiner's finding that
neglected non-dominant and high-frequency components drive long-rollout failure -
so a term that a short-horizon metric barely notices may matter considerably for
`H_sci`. [N3]

Ablated one at a time against pixel-only and gradient-only arms.
"""
