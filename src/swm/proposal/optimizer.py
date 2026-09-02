"""
Differentiable and search-based optimisation through the forward model.

Spec: TECHNICAL_IMPLEMENTATION.md E.2, E.3 | Evidence: [L9, L10, N6, M6]

Serves lithography refinement (optional differentiable refinement of an initial
proposal) and the Stage-8 microstructure parameter search:

    current state + target descriptors
      -> optimiser over VERIFIED controllable p
      -> ForwardSimulator(X, p, delta)
      -> descriptor + constraint objective
      -> candidate p*
      -> trusted numerical re-simulation where feasible

The word "verified" is load-bearing. A parameter that is merely recorded in
metadata is not necessarily controllable, and optimising over it produces a
recommendation nobody can act on. [SPEC; D1, M3, M6, M8]

Optimisation is confined to the forward model's validated support. A candidate
outside the OOD envelope is not accepted without trusted-solver confirmation.
[HYP: H6; M6, M8]
"""
