"""
Manifest row -> ScientificBatch.

The dataset layer is deliberately thin: it reads a frozen manifest and materialises
tensors. It performs no splitting and no augmentation policy decisions, so that
split integrity is decided in exactly one place (`splits.py`) and cannot be
quietly re-derived at load time.

`parent_id` is propagated into every batch so leakage remains checkable
downstream. [D1, M1]
"""
