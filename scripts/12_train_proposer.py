"""
Train a Proposal / Inverse-Design model. Stages 6 and 8.

Spec: TECHNICAL_IMPLEMENTATION.md E, G.3 | Gate: G

Lithography (Stage 6): target -> mask proposal network, with every candidate
passed through the official/trusted simulator and scored on printed consequence.
Mask similarity alone cannot define success, because the mask is an intermediate
design whose PRINTED result is the physical and manufacturing objective.
[ENG; L1, L9]

Microstructure (Stage 8): BLOCKED until controllable parameter metadata and a
trusted validation route are verified. [SPEC; D1, M6, M8]

A free-form "future image generator" is NOT inverse design unless its output maps
to an interpretable action/design/process space. If it does not, it is a candidate
target-state generator and this script will label it as such. [ENG; L9, M6]
"""
