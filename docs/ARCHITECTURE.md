# ARCHITECTURE.md

> **STATUS: TEMPLATE.** How the package realises the four-stage contract.

## Unified abstraction

```
S      = P_psi(X, m)                        # optional  Scientific Perception
Y_hat  = F_theta(X, tau, p, S, A)           # mandatory Forward Simulation
A_star = G_phi(X, Y_goal, c)                # optional  Proposal / Inverse Design
V      = M(F(X, A_star), Y_goal, physics)   # mandatory Forward Validation of proposals
```

`tau` is a generalised progression/process variable - elapsed time, target time,
dose, focus or process corner. `p` holds known physical/process parameters. `A` is
an optional action/design variable.

## What is unified and what is not

Unified: **system semantics, typed interfaces, experiment logic and reusable
blocks**. Not unified: checkpoints, loss functions and physical constraints. The
claim is system-level, not weight-level - microstructure and lithography differ in
resolution, operators, observed fields, constraints and metrics, so one checkpoint
across both is explicitly rejected. [ENG; M1, L1, L3]

## Module ownership

| Contract | Module | Notes |
|---|---|---|
| `ScientificBatch` | `swm.types` | carries `parent_id`, so leakage is checkable at batch level |
| `PerceptionOutput` | `swm.perception` | optional; consumed only under explicit ablation config |
| `SimulationOutput` | `swm.simulation` | a forecast |
| `ProposalCandidate` | `swm.proposal` | a candidate intervention - deliberately a different type |
| `ValidationReport` | `swm.validation` | the only thing that can mark a proposal accepted |

The separation of `SimulationOutput` and `ProposalCandidate` is the enforcement
mechanism for the project's central semantic distinction: prediction is not
generation, and a plausible-looking future is not a design. [ENG; L1, L9]

## Import direction (enforced by `tests/unit/test_module_boundaries.py`)

```
swm.simulation  ->  MUST NOT import swm.perception
swm.proposal    ->  MUST import swm.simulation and swm.validation
swm.validation  ->  MUST NOT import swm.proposal
```

## Runtime modes

1. **Simulation only** - `X + conditions -> F -> Y`. Default for all four
   microstructure processes. [D1, M1]
2. **Perception-assisted** - `X -> P -> optional context/routing/OOD -> F`. Used
   for parameter estimation, event state, confidence, context ablations and
   lithography hotspot context. [M1, L5, L6, U2]
3. **Closed-loop proposal** - `goal + X -> G -> A -> F/trusted solver -> V ->
   rank/refine`. Default form for ILT and later microstructure inverse search.
   [L1, L9, L10, M6]
