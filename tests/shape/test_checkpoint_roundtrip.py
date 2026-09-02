"""
Checkpoint save and reload equivalence.

Spec: TECHNICAL_IMPLEMENTATION.md M.3

A reloaded checkpoint must reproduce identical inference outputs. Checkpoint hashes
enter the provenance record, and a run that cannot be reproduced from its
checkpoint cannot support a gate.
"""
