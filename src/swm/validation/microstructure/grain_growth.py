"""
GrainGrowthValidator.

Spec: TECHNICAL_IMPLEMENTATION.md F.2 | Evidence: [M1, P2, E1]

Grain count, grain area and size distributions, coarsening behaviour, robust
topology and event diagnostics, plus pixel/SSIM/spectral curves.

Source formulation: multi-order-parameter phase field with periodic boundaries.
Coarsening trend is the headline scientific quantity - a model that tracks
individual grains poorly while reproducing the coarsening law is a different
(and often more useful) object than one that does the reverse, which is exactly
the distinction `H_pix` versus `H_sci` is built to expose. [M1, P2]
"""
