"""
Pushforward-style training: exposure to model-generated states.

Spec: TECHNICAL_IMPLEMENTATION.md H.2, D.5 | Evidence: [N4]

Addresses the distribution shift created by autoregressive rollout, where the
model is eventually conditioned on its own imperfect outputs. Motivated by
message-passing neural PDE solver work.

A SEPARATE ARM from the horizon curriculum. Running both and reporting one number
would make neither interpretable.
"""
