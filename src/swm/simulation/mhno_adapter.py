"""
Multi-head neural operator - whole-horizon comparator.

Spec: TECHNICAL_IMPLEMENTATION.md D.5, D.7 | Evidence: [M10]

Time-specific projection heads with explicit temporal connections predict the
full time evolution in one forward pass, on phase-field problems.

This is one of the project's two structurally distinct answers to error
accumulation: predict the whole horizon simultaneously, rather than correcting
iteratively as PDE-Refiner does. Comparing them directly is the point of the
Stage-4 study. [ENG; N3, M10]
"""
