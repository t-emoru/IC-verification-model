"""
Semigroup consistency diagnostic.

Spec: MODEL_RESEARCH.md 9 | Evidence: [ENG; N1, M1, P3]

Compares `F(F(X, t1), t2)` against `F(X, t1 + t2)` where the observed state is
expected to be Markov-sufficient.

Failure is informative in two distinct directions: model inconsistency, or hidden
and unobserved state. Dendrite is the expected candidate for the latter, since
thermal dynamics can be hidden from the visible phase field - which makes this a
diagnostic rather than a pass/fail assertion, and it is reported rather than
enforced. [HYP; M1, P3]
"""
