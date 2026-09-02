"""
Fourier feature shapes, FiLM null-conditioning behaviour and context assembly.

Spec: TECHNICAL_IMPLEMENTATION.md M.1 | Evidence: [C3]

The decisive case is FiLM null conditioning: with no conditioning signal, FiLM
must reduce to identity. If it does not, the no-context arm of the five-arm
experiment is not actually a no-context arm, and Gate D is decided by an artifact
of the implementation rather than by the data. [ENG; C3]
"""
