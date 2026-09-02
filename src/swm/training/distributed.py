"""
DDP and multi-GPU support.

Spec: TECHNICAL_IMPLEMENTATION.md H.4 | Evidence: [ENG; L1, L3, L2]

Used only when spatial resolution, ensemble throughput or model size justifies it.
64^2 POC sweeps usually benefit more from independent single-GPU jobs, since the
project's bottleneck is the number of seeds and arms rather than the speed of any
one run.

High-resolution lithography and large operator/diffusion models can require
multi-GPU memory and throughput. Respect implementation-specific limitations of
complex-valued and operator layers under DDP. [L2]
"""
