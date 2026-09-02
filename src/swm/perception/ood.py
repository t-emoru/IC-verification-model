"""
Out-of-distribution scoring and confidence.

Spec: TECHNICAL_IMPLEMENTATION.md C.3 | Evidence: [U1, L6]

Starting points: Mahalanobis/feature-distance and ensemble disagreement.

No OOD method is declared adequate until it has been tested on deliberately
shifted parameter or design sets. In-distribution validation cannot evaluate an
OOD detector, which is the failure this requirement exists to prevent.
[ENG; U1, L6]

Also serves the proposal stage: candidates outside the forward model's validated
envelope are rejected rather than scored, because the surrogate's output there is
not evidence. [M6, L9]
"""
