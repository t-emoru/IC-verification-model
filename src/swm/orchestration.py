"""
The three runtime modes and the contract that binds them.

Spec: TECHNICAL_IMPLEMENTATION.md A.1, A.3

    Mode 1  simulation_only
        X + conditions -> ForwardSimulator -> Y
        Default for plane wave, grain growth, spinodal, dendrite. [D1, M1]

    Mode 2  perception_assisted
        X -> Perception -> optional context/routing/OOD -> ForwardSimulator
        Parameter estimation, event state, confidence, context ablations,
        lithography hotspot context. [M1, L5, L6, U2]

    Mode 3  closed_loop_proposal
        goal + X -> Proposer -> candidate A -> ForwardSimulator/trusted solver
                 -> Validator -> rank/refine
        ILT, and later microstructure inverse search. [L1, L9, L10, M6]

Invariants enforced here rather than left to convention:
    - Forward Simulation is mandatory in all three modes.
    - Perception is optional and is never constructed unless the mode asks for it.
    - A ProposalCandidate cannot be marked accepted without a ValidationReport.
      Mode 3 has no path from proposer to score that bypasses simulation.
"""
