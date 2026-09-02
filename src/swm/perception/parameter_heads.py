"""
Physical/process parameter regression heads.

Spec: TECHNICAL_IMPLEMENTATION.md C.2, G.2 | Evidence: [M1, D1]

Instantiated only where the Stage-0 audit verifies that the label exists and its
derivation is valid. Huber/MAE with masks for unavailable targets, so partially
labelled corpora do not silently contribute zero-filled supervision.

Reported as parameter MAE and R^2 - independently meaningful quantities, which is
what Gate C requires. [U2]
"""
