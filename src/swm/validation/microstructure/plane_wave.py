"""
PlaneWaveValidator.

Spec: TECHNICAL_IMPLEMENTATION.md F.2 | Evidence: [M1, E1]

Pixel and SSIM metrics, plus analytic amplitude / phase / frequency / decay fits
where parameter ground truth is available.

The analytically tractable process, and therefore the one place where "is the
prediction physically right" has an exact answer rather than a descriptor
approximation - which makes it a useful sanity check on the whole evaluation
stack.
"""
