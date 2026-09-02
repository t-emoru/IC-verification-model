"""
VRAM, throughput, wall-clock and NFE measurement.

Spec: TECHNICAL_IMPLEMENTATION.md L | Feeds: docs/COMPUTE_PROFILE.md

Compute figures are profiled in this repository rather than inherited from
unrelated papers. NFE is tracked separately so that accuracy bought with extra
forward passes (refinement models) is visible as a cost rather than absorbed
into a single accuracy number. [ENG; EST, N3]
"""
