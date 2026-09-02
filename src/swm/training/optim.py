"""
Optimiser, scheduler and precision configuration.

Spec: TECHNICAL_IMPLEMENTATION.md H.1 | Evidence: [O1]

AdamW, because decoupled weight decay separates regularisation from the adaptive
gradient update. Warmup-cosine schedule, gradient clipping at 1.0, bf16/fp16
precision.

Note the mixed-precision caveat for complex-valued spectral layers in
`simulation/fno.py`. [ENG; L2]
"""
