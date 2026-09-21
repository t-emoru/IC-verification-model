"""
Dataset preview rendering.

Spec: TECHNICAL_IMPLEMENTATION.md B.1 | Stage: 0 | Driver: scripts/04_preview_samples.py

These previews are Stage-0 reconnaissance, not results. They exist to make the
four corpora legible before any modelling decision is made - what the fields look
like, what the value ranges are, which frames are deliberately blank, how
imbalanced the hotspot classes are, and where the folder semantics are still
unverified.

Every figure carries a provenance caption (file, array key, shape, dtype, value
range, frame indices) so it can be traced back to exactly what produced it. A
figure without that block is a picture; with it, it is evidence.
"""

from swm.visualization.preview import hotspot, layout, lithodata, microstructure, style

__all__ = ["style", "microstructure", "lithodata", "hotspot", "layout"]
