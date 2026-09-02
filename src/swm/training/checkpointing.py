"""
Checkpoint save, load and selection.

Spec: TECHNICAL_IMPLEMENTATION.md H.3, I.5

Selection criterion is configurable and itself ablated: scientific versus
pixel-only. The default is scientific, because a pixel-optimal checkpoint can
diverge from a physically useful one. [ENG; M1]

Checkpoint hashes enter the provenance record; save/reload round-trip equivalence
is covered by the smoke tests. [M.3]
"""
