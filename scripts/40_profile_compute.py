"""
Measure VRAM, throughput and wall-clock per model family and resolution.

Spec: TECHNICAL_IMPLEMENTATION.md L | Feeds: docs/COMPUTE_PROFILE.md

Every figure in the compute table is a planning estimate until this script
replaces it with a measurement from this repository on this hardware. Resource
numbers are not inherited from unrelated papers. [ENG; EST]

Also reports NFE for refinement-based models, so that accuracy bought with extra
forward passes is visible as such. [N3]
"""
