"""
Perception losses.

Spec: TECHNICAL_IMPLEMENTATION.md G.2 | Evidence: [L5, U2, M1]

Classification: cross-entropy or focal loss depending on imbalance. Calibration is
evaluated POST-HOC rather than assumed from the training objective. [L5, U2]

Parameter regression: Huber/MAE with masks for unavailable targets, so partially
labelled data does not contribute phantom supervision. [ENG; M1]
"""
