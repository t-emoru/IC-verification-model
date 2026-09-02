"""
Multi-arm, multi-seed ablation driver. Stages 3 and 4.

Spec: TECHNICAL_IMPLEMENTATION.md I | Gates: D, E

Consumes an experiment file from `configs/experiments/` and expands it into
arms x seeds, holding backbone, budget and data fixed across arms. Aggregates to
mean +/- std and reports whether an arm's advantage exceeds seed variance -
which is the actual decision rule for Gates D and E, not the point estimate.

Implements the five-arm context experiment (no / oracle / predicted-soft /
shuffled / shared-latent-only). The shuffled arm is not decorative: it detects
whether an apparent context gain is really extra capacity or regularisation.
[ENG; C3, U2]
"""
