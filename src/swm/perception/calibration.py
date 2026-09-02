"""
Post-hoc calibration.

Spec: TECHNICAL_IMPLEMENTATION.md C.3 | Evidence: [U2]

Temperature scaling fitted on validation logits; ECE and reliability diagrams
reported.

The simulator consumes soft probabilities or embeddings ONLY under an explicit
ablation config. Perception is not hard-wired into `ForwardSimulator`, and
uncalibrated probabilities are not treated as probabilities by default.
[ENG; C3, U2]
"""
