"""
Convolutional autoencoder for the latent world model.

Spec: TECHNICAL_IMPLEMENTATION.md D.6 | Evidence: [M3, M4]

Reconstruction error is measured and reported SEPARATELY as an irreducible
representation floor. Without it, a latent simulator's error and its decoder's
error are indistinguishable, and the decoder can flatter a poor dynamics model.
[ENG; M3, M4]
"""
