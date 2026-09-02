"""
Typed interface contracts.

Spec: TECHNICAL_IMPLEMENTATION.md A.2

`ScientificBatch.parent_id` is required, so leakage stays checkable at batch level.
`SimulationOutput` and `ProposalCandidate` remain distinct types and neither is
constructible from the other by accident. `ValidationReport.accepted` is settable
only by a validator. [ENG; L1, L9]
"""
