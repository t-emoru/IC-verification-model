"""
Perception protocol: ScientificBatch -> PerceptionOutput.

Spec: TECHNICAL_IMPLEMENTATION.md C, A.2

The output carries `confidence` and `ood_score` as first-class fields rather than
optional extras, because the operational purpose of this stage is as much
risk-gating as prediction.
"""
