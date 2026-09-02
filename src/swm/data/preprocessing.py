"""
Process-aware normalisation, boundary handling and augmentation.

Spec: TECHNICAL_IMPLEMENTATION.md B.5

Scaling: global affine only, after Stage-0 verification of range and semantics.
A conserved composition field is never per-image standardised - the transform
would destroy the invariant the spinodal validator exists to measure.
[ENG; P1, M1]

Boundaries: padding and derivative stencils are selected per process from
verified metadata. Grain growth's source formulation uses periodic boundaries;
universal zero padding is not a safe default anywhere here. [M1, P1, P2]

Augmentation: paired across input/target and label-aware. Rotations/reflections
only where physical symmetry supports them; orientation and anisotropy targets
transform with the field rather than being carried along unchanged. [M1, P3]

Every cache records its preprocessing version, so a version bump invalidates
derived data instead of silently reusing it.
"""
