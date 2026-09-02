"""
Candidate ranking, refinement scheduling and rejection.

Spec: TECHNICAL_IMPLEMENTATION.md E.1, E.3 | Gate: G | Evidence: [L1, L9, M6]

Ranks candidates by SIMULATOR-VALIDATED objectives, never by proposal loss.
Records rejection reasons - OOD flag, physics violation, benchmark constraint -
so that the eventual evaluation bundle shows what was discarded and why.

Gate G is decided here in practice: an improvement in the proposer's internal
objective that does not survive simulation is not an improvement. [ENG; L1]
"""
