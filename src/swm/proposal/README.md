# swm.proposal - target-directed design

## The distinction this subpackage exists to enforce

**Forward Simulation predicts consequences.** Given state `X` and conditions `c`,
what physical state follows?

**Proposal generates or optimises a candidate intervention.** Given a goal, what
mask, process parameter, intervention or candidate target-directed state should be
tried?

A proposal is never accepted because it looks plausible. It must be passed back
through a learned or trusted forward simulator and scored on scientific or
manufacturing objectives. [ENG; L1, L9, L10]

## Naming discipline

Do not label a free-form "future image generator" as inverse design unless its
output maps to an interpretable action, design or process space. If it does not,
it is a candidate target-state generator and must be described as such.
[ENG; L9, M6]

## Lithography first (Stage 6)

Lithography provides the first complete closed loop:

    target pattern -> candidate mask -> lithography simulator
      -> nominal / process-corner prints -> L2 / PVB / EPE / manufacturability
      -> refinement / ranking -> accepted proposal

Mask-image similarity alone cannot define success, because the mask is an
intermediate design whose PRINTED consequence is the real objective. [ENG; L1, L9]

## Microstructure later (Stage 8)

Staged conservatively. The first defensible experiment is parameter/intervention
search through a validated forward model, followed by trusted numerical
re-simulation where feasible. A broad claim of "generate a processing recipe for
any desired microstructure" is not supported by a forward-trajectory deposit and is
not a POC success criterion. [SPEC; D1, M3, M6, M8]

## The exploitation problem

Inverse optimisation through a surrogate has a standing failure mode: the
optimiser finds the region where the surrogate is WRONG rather than the region
where the design is good. In a summary metric this is indistinguishable from
success. It is distinguishable only through OOD rejection, trusted re-simulation
and the candidate lineage written by `scripts/21_evaluate_proposals.py`.
[ENG; M6, L9]
