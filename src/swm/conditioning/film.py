"""
FiLM - feature-wise linear modulation at each residual block.

Spec: TECHNICAL_IMPLEMENTATION.md D.2 | Evidence: [C3]

Produces block-wise channel modulation from the conditioning vector.

FiLM is the default rather than cross-attention because the conditioning here is a
handful of scalars, and FiLM is both cheaper and purpose-designed for that case.
Cross-attention becomes appropriate when conditioning is itself a sequence or a
spatial map. Transformer/diffusion research models may use adaLN-style
conditioning, but the POC does not require it. [ENG; C3, G7]

Null-conditioning behaviour is unit-tested: with no conditioning signal, FiLM must
reduce to identity, or every conditioning ablation is confounded. [M.1]
"""
