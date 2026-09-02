"""
DendriteValidator.

Spec: TECHNICAL_IMPLEMENTATION.md F.2 | Evidence: [M1, P3, D1]

Robust branch / tip / morphology descriptors, with performance stratified by
verified `K` and OOD regime.

Standing caveat, enforced in the report text: do NOT claim complete thermodynamic
validity from the phase field when temperature is unobserved. Dendrite evolution
couples phase and thermal variables, so the visible field is a partial view of the
state - which is precisely why dendrite is the project's strongest
partial-observability probe and why history ablations matter most here.
[M1, P3, HYP: H3]
"""
