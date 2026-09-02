"""
Closed-loop evaluation of proposals. Stages 6 and 8.

Spec: TECHNICAL_IMPLEMENTATION.md E, P | Gate: G

Beyond the standard simulator bundle, every proposal evaluation writes:

    candidate lineage (initial -> refined, with the optimiser trace)
    simulator outputs for every candidate
    objective decomposition per term
    OOD flags
    rejection reasons

This exists so that surrogate exploitation can be AUDITED rather than assumed
absent. A proposer that scores well by finding a region where the learned forward
model is wrong will look identical to a successful proposer in a summary metric;
it is distinguishable only in the lineage and the trusted re-simulation.
[ENG; M6, L9]

Gate G: success is simulator-validated improvement, never internal proposal loss.
"""
