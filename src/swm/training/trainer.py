"""
The training loop, shared by perception, simulation and proposal.

Spec: TECHNICAL_IMPLEMENTATION.md H

One loop serves all three stages so that budget, precision, scheduling and logging
are identical across arms by construction rather than by care. [ENG; T4]

Refuses to start when manifests are unfrozen (Gate A) or when a config sentinel
(`pending_stage0`, `true_if_verified`) is unresolved.
"""
