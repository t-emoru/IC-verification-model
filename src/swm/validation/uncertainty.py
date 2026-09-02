"""
Uncertainty quantification and calibration reporting.

Spec: TECHNICAL_IMPLEMENTATION.md F, 10 | Evidence: [U1, U2, U3, M1, N3]

Deep ensembles are the strongest simple baseline; MC dropout is a cheaper
approximate-Bayesian comparator; temperature scaling supports calibrated
classification confidence. [U1, U3, U2]

For microstructure, report ENSEMBLES OF TRAJECTORIES and DISTRIBUTIONS OF
SCIENTIFIC DESCRIPTORS, not only a per-pixel variance heatmap. Topological
divergence means several distinct microscopic outcomes can be compatible with
similar macroscopic statistics, and a pixel-variance map represents that badly -
it reports high uncertainty everywhere the structure moved, without saying whether
the physics disagreed. [ENG; M1, U1]

For lithography, uncertainty includes process-corner, source, dose and focus
sensitivity, and proposal robustness. [L1, L3, U1]
"""
