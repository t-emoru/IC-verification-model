"""
Train an optional Scientific Perception adapter. Stage 2.

Spec: TECHNICAL_IMPLEMENTATION.md C | Gate: C

Trains only heads whose labels are verified by the Stage-0 audit. For
microstructure the scientifically valuable outputs are parameter estimates,
event/kinetic state, OOD/confidence and interpretable descriptors - NOT a trivial
process-family label, which is knowable from the file path and therefore teaches
the model nothing. [ENG; M1, M5, M9]

For lithography this trains the hotspot detector, the one perception task with
direct benchmark precedent. [L5]

Applies temperature scaling on validation and reports ECE/reliability. [U2]

Gate C: perception must demonstrate INDEPENDENT scientific or operational value
before any downstream use for routing or context. A head that is useful only as
simulator conditioning has not passed. [ENG; U2]
"""
