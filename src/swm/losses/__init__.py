"""
Composite objectives for simulation, perception and proposal.

Spec: TECHNICAL_IMPLEMENTATION.md G

Every loss term is unit-tested to be exactly zero at perfect prediction. A loss
with a nonzero floor silently rescales every comparison that uses it. [ENG; M.1]
"""
