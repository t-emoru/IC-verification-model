"""
Compact residual CNN backbone - the default perception encoder.

Spec: TECHNICAL_IMPLEMENTATION.md C.1 | Evidence: [C1, C5, L5]

    (B, k, H, W)
      -> Conv3x3 k->32
      -> 2x ResBlock(32)
      -> downsample 64  -> 2x ResBlock(64)
      -> downsample 128 -> 2x ResBlock(128)
      -> downsample 256
      -> GAP -> 256-d embedding
           |- class/risk head
           |- parameter regression head
           |- event head
           `- OOD feature/scorer

Residual learning is established and CNN hotspot detectors have direct
lithography precedent, which is why this is the default rather than something
more elaborate. [C1, L5]

GroupNorm is the starting normalisation because it does not depend on batch
statistics, and this project runs small and heterogeneous batches. [C5]
"""
