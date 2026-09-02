"""
Proposal objectives.

Spec: TECHNICAL_IMPLEMENTATION.md G.3 | Evidence: [L1, L9, M6]

Lithography: combines simulator-derived print and process-window terms following
benchmark conventions. Mask similarity may appear as an auxiliary term but cannot
constitute the objective. [L1, L9]

Microstructure: target scientific descriptors plus verified constraints, with
trusted-solver validation kept OUTSIDE the learned loss where available. Folding
the trusted check into the training objective would let the proposer optimise
against it. [ENG; M6]
"""
