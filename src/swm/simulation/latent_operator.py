"""
Intermediate architecture - Latent Neural Operator World Model.

Spec: TECHNICAL_IMPLEMENTATION.md D.6 | Evidence: [M3, M4, N1, N2, N6]

    X_history -> conv AE -> z
    z + time/process/params -> FNO / DeepONet / compact temporal operator -> z_future
    z_future -> decoder -> X_hat

Directly motivated by latent and operator microstructure work and by latent PDE
acceleration. Supports cheaper long rollouts and makes inverse optimisation
tractable, since search happens in the latent space rather than the field.

Always reported alongside the autoencoder reconstruction floor. [ENG; M3]
"""
