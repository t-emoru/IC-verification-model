"""
Long-horizon rollout modes.

Spec: TECHNICAL_IMPLEMENTATION.md D.5, I.3 | Evidence: [N3, N4, M10, M6]

    recursive_one_step         naive autoregression; the distribution-shift control
    pushforward_dense          training exposure to model-generated states [N4]
    arbitrary_horizon_direct   single query at the target time
    anchor_plus_short_rollout  hybrid re-anchoring to a trusted solver [M6]
    whole_horizon_operator     full trajectory in one pass [M10]
    refinement_rollout         iterative correction plus UQ [N3]

Autoregressive rollout introduces distribution shift, because the model is
eventually conditioned on its own imperfect outputs. Each mode above is a
different response to that fact; the Stage-4 study measures which one this data
rewards. [N4, N3]

Also hosts the semigroup-consistency diagnostic: compare `F(F(X, t1), t2)` with
`F(X, t1 + t2)` where the observed state is expected to be Markov-sufficient.
Failure indicates model inconsistency OR hidden/unobserved state - which makes it
a genuinely diagnostic quantity rather than another error metric. [ENG; N1, M1, HYP: P3]
"""
