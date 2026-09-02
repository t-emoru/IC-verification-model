"""
Deep ensembles and MC-dropout inference.

Spec: TECHNICAL_IMPLEMENTATION.md 10 | Evidence: [U1, U3, M1]

Produces ENSEMBLES OF TRAJECTORIES and distributions of scientific descriptors,
not only per-pixel variance. Topological divergence means several distinct
microscopic outcomes can be compatible with similar macroscopic statistics, so a
descriptor distribution says something a variance map does not. [ENG; M1, U1]

Ensemble disagreement also feeds OOD scoring in `swm.perception.ood`.
"""
