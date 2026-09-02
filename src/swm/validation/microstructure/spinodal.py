"""
SpinodalValidator.

Spec: TECHNICAL_IMPLEMENTATION.md F.2 | Evidence: [P1, M1, E1]

Mean-composition drift, structure factor and two-point correlation, interface /
particle / morphology descriptors, plus pixel and SSIM.

Conserved Cahn-Hilliard-type source dynamics make mean-composition drift a
genuinely meaningful physical check HERE and not elsewhere. It is reported whether
or not the conservation constraint is enabled, since the diagnostic is what
licenses the constraint in the first place. [P1, M1, D1]
"""
