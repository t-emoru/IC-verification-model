"""
Proposer protocol: (X, Y_goal, c) -> ProposalCandidate.

Spec: TECHNICAL_IMPLEMENTATION.md E, A.2

A `ProposalCandidate` carries `provenance` as a required field, so that the path
from goal to candidate is auditable after the fact. `proposal_score` is the
proposer's internal score and is explicitly NOT a success measure - only
`ValidationReport` can mark a candidate accepted. [ENG; L1, L9]
"""
