"""
Component registry: resolves config names to perception, simulation, proposal,
validator, loss and constraint implementations.

Spec: TECHNICAL_IMPLEMENTATION.md O (config-driven composition)

Exists so that an experiment can swap B0-B5 by name while everything else is
held fixed - matched comparison is a structural property of the runner rather
than the discipline of whoever launched the sweep. [ENG; T4]

Registries are namespaced per stage; validators are additionally namespaced per
domain, since physical correctness differs by process. [ENG; M1, L1]
"""
