"""
Kinetic/event state heads.

Spec: TECHNICAL_IMPLEMENTATION.md C.2 | Evidence: [M1, D1]

Predicts event or regime state where the audit establishes defensible labels.
Spatially localised events are supplied downstream as spatial masks/features
rather than only as a global FiLM vector - a global scalar cannot represent where
something happened. [ENG; C3]
"""
