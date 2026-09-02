"""
Residual blocks, downsample/upsample paths and skip concatenation.

Spec: TECHNICAL_IMPLEMENTATION.md M.1 | Evidence: [C2, C5]

Includes the zero-initialised final residual projection: at initialisation the
CR-UNet's mapping must be close to persistence, which is the implementation prior
being ablated. If the initialisation is wrong, the ablation compares something
other than what it claims. [ENG; C2]
"""
