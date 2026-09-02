"""
Hybrid learned/numerical simulation and re-anchoring.

Spec: TECHNICAL_IMPLEMENTATION.md D.5 | Evidence: [M6]

Anchor-plus-short-rollout: periodically re-anchor a learned rollout to a trusted
numerical solver. Blending direct numerical simulation with neural operators is
an established response to drift.

Also the mechanism behind an open research question: how often must learned
exploration re-anchor to trusted simulation? The answer is a measured quantity
here, not an assumption. [HYP; M6]
"""
