"""
B5 - Fourier Neural Operator.

Spec: TECHNICAL_IMPLEMENTATION.md D.3 | Evidence: [N1, M7]

The repository's operator inductive-bias and resolution-transfer control: trained
at 64^2 and evaluated at 256^2 against the deposit's dedicated high-resolution
test files, which is the concrete form of the resolution-invariance claim.
[N1, M7, D1]

Complex-valued spectral layers have implementation-specific limitations under
mixed precision and DDP; respect them rather than assuming parity with
convolutional stacks. [ENG; L2]
"""
