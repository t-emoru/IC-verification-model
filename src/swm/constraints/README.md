# swm.constraints

Hard physical constraints, enabled only after direct verification.

## The rule

A constraint is switched on because the Stage-0 audit VERIFIED the property it
enforces - never because the source data happened to come from a PDE solver.
[ENG; M1, P1, P2, P3]

| Constraint | Process | Unblocked by |
|---|---|---|
| mean-composition projection | spinodal only | audit confirms the exported field is the conserved composition variable AND ground truth conserves its mean to numerical tolerance [VERIFY; P1, M1, D1] |
| boundary operator | per process | audit records the verified boundary condition [M1, P2] |

Constraints are architectural where verified. Other physics terms remain optional
ablation losses in `swm.losses.physics`, ablated one at a time. [ENG; M1]

## Expected effect

H4 predicts that verified hard constraints improve physical validity **without
being guaranteed to improve pixel error**. Constraints are therefore evaluated on
physics checks and scientific descriptors, and a flat or slightly worse pixel
metric is not evidence against them. [HYP; P1, M1]
