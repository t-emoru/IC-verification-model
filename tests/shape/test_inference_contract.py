"""
Inference contract conformance across model families.

Spec: TECHNICAL_IMPLEMENTATION.md M.3, A.2

Every simulator returns a well-formed `SimulationOutput`; every proposer returns a
well-formed `ProposalCandidate`; every validator returns a `ValidationReport`. The
orchestration layer depends on this being true of families it was not written
against.
"""
