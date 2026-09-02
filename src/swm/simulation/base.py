"""
Forward simulator protocol: ScientificBatch -> SimulationOutput.

Spec: TECHNICAL_IMPLEMENTATION.md D, A.2

Every model family in this subpackage implements the same call signature so that
`scripts/11_train_simulator.py` can swap architectures with everything else held
fixed. Matched comparison is a property of the interface, not of operator
discipline. [ENG; T4]

Declares its own supported resolutions and history lengths, so shape/smoke tests
can parameterise only over what a model actually claims to support. [M.3]
"""
