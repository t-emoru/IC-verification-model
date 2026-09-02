"""
Mean-composition conservation for conserved dynamics.

Spec: TECHNICAL_IMPLEMENTATION.md D.4 | Evidence: [P1, M1, D1]

Applies to spinodal decomposition, whose source dynamics are conserved
Cahn-Hilliard-type. It does NOT apply to the other three processes, and applying
it there would enforce an invariant the physics does not have.

BLOCKED until the audit confirms (a) the exported field is the conserved
composition variable and (b) ground truth conserves its mean to numerical
tolerance. The diagnostic licenses the constraint; the constraint never
retroactively justifies the assumption. [VERIFY; P1, M1, D1]
"""
