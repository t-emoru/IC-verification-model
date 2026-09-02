"""
Stage-7 stochastic proposers: cVAE and latent-diffusion candidates.

Spec: TECHNICAL_IMPLEMENTATION.md E.3 | Evidence: [G2, G6, M8]

Activated only once held-out data demonstrate conditional multimodality that
deep ensembles, cVAEs or refinement models do not already represent adequately.
Multimodality is a finding to be demonstrated, not an assumption that licenses a
larger model. [ENG; G5, G6, U1, N3]

Any generative proposer is downstream of a validator capable of rejecting
physically invalid or OOD candidates. [ENG; M6, L9]
"""
