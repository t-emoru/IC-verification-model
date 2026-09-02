"""
Closed-loop proposal execution (Mode 3).

Spec: TECHNICAL_IMPLEMENTATION.md A.3, E | Gate: G

    goal + X -> Proposer -> candidate A -> ForwardSimulator / trusted solver
             -> Validator -> rank / refine / reject

Structurally there is NO path from proposer to accepted candidate that bypasses
simulation and validation. Every candidate is simulated; every acceptance comes
from a `ValidationReport`. [ENG; L1, L9, M6]

Records the full lineage - initial proposal, refinement trace, simulator outputs,
objective decomposition, OOD flags, rejection reasons - so surrogate exploitation
can be audited rather than presumed absent.
"""
