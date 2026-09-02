"""
swm - modular scientific world model and inverse-design system.

    Scientific Perception (optional)
        -> Forward Simulation (mandatory core)
            -> Proposal / Inverse Design (optional, target-directed)
                -> Forward Validation (mandatory for every proposal)

Spec: TECHNICAL_IMPLEMENTATION.md A

The package standardises INTERFACES, not domain weights. One orchestration layer
supports microstructure simulation-only, perception-assisted simulation and
closed-loop lithography ILT without claiming that a single checkpoint solves
incompatible physics. [ENG; M1, L1, L3]

Subpackages:
    types           canonical typed contracts (A.2)
    orchestration   the three runtime modes (A.3)
    registry        name -> component resolution for config-driven runs
    data            audit, manifests, splits, preprocessing, adapters (B)
    perception      OPTIONAL adapters (C)
    simulation      the mandatory core service (D)
    proposal        target-directed design (E)
    conditioning    Fourier features, FiLM, context assembly (D.2)
    constraints     verified physical constraints (D.4)
    validation      scientific validators and dual horizons (F)
    losses          composite objectives (G)
    training        loops, curriculum, provenance, distribution (H)
    inference       rollout, ensembles, closed loop, artifact writing (P)
    visualization   qualitative and diagnostic figures
    utils           hashing, io, logging, profiling
"""
