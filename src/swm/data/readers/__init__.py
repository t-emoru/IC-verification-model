"""
Raw-format readers: bytes on disk -> numpy arrays.

Spec: TECHNICAL_IMPLEMENTATION.md B | Stage: 0

Distinct from `swm.data.adapters`, and the split matters:

    readers/   understand FILE FORMATS  (npz members, png tiles, glp geometry)
    adapters/  understand CORPUS MEANING (manifest rows, splits, ScientificBatch)

Stage-0 inspection needs the first without the second. You must be able to open
a file before you know what it means, which is the whole point of an audit.
"""

from swm.data.readers import glp, npz_stream, raster

__all__ = ["npz_stream", "raster", "glp"]
