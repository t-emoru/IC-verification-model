"""
Leakage-safe split construction.

Spec: TECHNICAL_IMPLEMENTATION.md B.4 | Gate: A

Microstructure:
    - preserve official test partitions
    - group by parent simulation / seed / initial condition BEFORE clip creation
    - build parameter interpolation/extrapolation folds only where metadata or
      dedicated test files explicitly support them [D1, M1]

Lithography:
    - report benchmark-standard splits for comparability
    - add source-design / non-overlap held-out splits for generalisation [ENG; L1, L6]

Hotspot detection:
    - retain benchmark splits for literature comparison
    - add a harder design/OOD probe, because strong ICCAD-2012 results are known
      to fail to generalise to harder unseen pattern distributions, and a split
      that cannot show this will not show it [L6]

Disjointness is proven by parent/design identity, never by index arithmetic.
"""
