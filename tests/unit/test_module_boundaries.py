"""
Architectural boundary enforcement.

Spec: docs/ARCHITECTURE.md

    swm.simulation  MUST NOT import swm.perception
    swm.validation  MUST NOT import swm.proposal
    swm.proposal    MUST     import swm.simulation and swm.validation

These are the structural expression of the project's core commitments: perception
is optional, validation is independent of what produced a candidate, and a
proposal cannot reach a score without being simulated and validated.

Conventions erode under deadline pressure; an import test does not. [ENG; M1, L1, L9]
"""
