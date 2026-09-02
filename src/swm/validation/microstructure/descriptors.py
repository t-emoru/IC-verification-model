"""
Shared scientific descriptor implementations.

Grain segmentation and counting, size/area distributions, two-point correlation
and structure factor, interface and particle statistics, branch/tip morphology,
spectral energy distribution.

Descriptors are unit-tested against SYNTHETIC FIELDS WITH KNOWN ANSWERS. A
descriptor that is itself wrong will silently corrupt `H_sci`, every scientific
comparison and every promotion decision that depends on them. [ENG; M.1]

Robustness matters more than sharpness here: descriptors are applied to imperfect
predicted fields, so a measure that degrades gracefully under noise is worth more
than one that is exact on clean data and unstable otherwise. [M1]
"""
