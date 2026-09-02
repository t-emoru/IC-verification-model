"""
Lithography target -> mask proposal network (Neural-ILT style).

Spec: TECHNICAL_IMPLEMENTATION.md E.1 | Gate: G | Evidence: [C2, L9, L10]

Amortised inverse network producing a candidate mask from a target layout. Every
candidate passes through the official/trusted lithography simulator and is scored
under print and process-window objectives before it is ranked.

Mask printability and complexity are co-optimised, following the Neural-ILT
formulation. [L9]
"""
