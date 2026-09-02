"""
Projection operators that map a predicted field onto the constrained manifold.

Unit-tested for idempotence and for exactness at perfect prediction: projecting a
already-valid field must not perturb it. Constraint drift is monitored over long
rollouts by `tests/rollout/`. [ENG; P1, N3]
"""
