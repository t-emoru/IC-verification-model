"""
Content hashing for reproducibility.

Spec: TECHNICAL_IMPLEMENTATION.md B.1, H.3

Provides sha256 for source archives, stable hashes for frozen manifests and
resolved configs, and checkpoint hashes. Frame-level hashing supports the
duplicate-frame detection used by the Stage-0 audit to find overlapping
staggered clips.
"""
