"""
Parameterised shape tests across every model family.

Spec: TECHNICAL_IMPLEMENTATION.md M.3

    B          in {1, 7}          (7 catches batch-dimension assumptions)
    history k  in {1, 2, 4, 10}
    resolution in {64, 128, 256}  where the model CLAIMS support

Resolution cases run only against declared support, so that an operator model's
resolution-transfer claim is tested and a convolutional model is not failed for a
claim it never made.
"""
