"""
Constraint projection operators.

Spec: TECHNICAL_IMPLEMENTATION.md M.1 | Evidence: [P1]

Projection is idempotent, and exact at perfect prediction - projecting an
already-valid field must not perturb it.

Also verifies the verification gate itself: a constraint whose Stage-0
precondition is unrecorded must REFUSE to construct. Config alone cannot enable
a physics constraint. [VERIFY; D1]
"""
