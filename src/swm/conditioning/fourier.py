"""
Fourier/sinusoidal features for continuous conditioning variables.

Spec: TECHNICAL_IMPLEMENTATION.md D.2 | Evidence: [C3]

Encodes `delta` and, where available, absolute time, so that arbitrary target-time
queries are representable at continuous resolution rather than as a fixed set of
learned horizon embeddings.
"""
