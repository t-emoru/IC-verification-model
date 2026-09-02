"""
FID and LPIPS - SUPPLEMENTARY DIAGNOSTICS ONLY.

Spec: TECHNICAL_IMPLEMENTATION.md 11.4 | Evidence: [ENG; E2, E3]

Both were developed in natural-image feature and perceptual spaces and carry no
automatic scientific validity on scalar phase fields or binary layout masks.

Disabled by default in `configs/validator/microstructure.yaml`. If reported, they
are labelled supplementary and never used for model selection or promotion. This
module exists mainly so that the restriction is explicit rather than implicit.
"""
