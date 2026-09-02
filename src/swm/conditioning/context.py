"""
Context vector assembly.

Spec: TECHNICAL_IMPLEMENTATION.md D.2 | Evidence: [C3, U2]

    ctx = concat(
        fourier(delta),
        fourier(time_abs) if available,
        normalized_process_scalars,
        optional_perception_probs_or_event_embedding,
    )
    condition = MLP(ctx)

This module is the ONLY channel by which perception output can reach the
simulator, and it is enabled only under an explicit ablation config. That is what
keeps `swm.simulation` free of any import of `swm.perception`, and what makes the
five-arm context experiment (no / oracle / predicted-soft / shuffled /
shared-latent-only) a configuration change rather than a rewrite. [ENG; C3, U2]

Spatially localised events are supplied as spatial masks or feature maps, not
folded into the global FiLM vector - a global scalar cannot express location.
[ENG; C3]
"""
