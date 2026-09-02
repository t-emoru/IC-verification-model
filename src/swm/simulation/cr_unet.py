"""
B4 - Conditional Residual U-Net. The primary arbitrary-horizon POC simulator.

Spec: TECHNICAL_IMPLEMENTATION.md D.1 | Evidence: [C2, C3, C5]

Reference 64^2 architecture:

    Input      [B, k, H, W]
    Stem       3x3 conv -> 32
    Encoder    32 -> 64 -> 128 -> 256, 2 ResBlocks per stage
    Bottleneck 2 ResBlocks(256) + optional attention at low spatial resolution
    Decoder    256 -> 128 -> 64 -> 32 with skip concatenation
    Output     Delta X where input/output coordinates align, else absolute field
    Condition  FiLM at each residual block

U-Net supplies multi-resolution skip paths that preserve high-frequency detail;
FiLM supplies low-cost scalar/context modulation; residual parameterisation makes
persistence the natural local behaviour rather than something the model must
learn. [C2, C3]

Zero-initialising the final residual projection starts the model close to
persistence. This is an implementation prior TO BE ABLATED, not a literature-proven
optimum for this deposit. [ENG; C2]
"""
