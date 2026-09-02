# scientific_world_model (`swm`)

Modular scientific world model and inverse-design system:

```
Scientific Perception (optional)
    -> Forward Simulation (mandatory core)
        -> Proposal / Inverse Design (optional, target-directed)
            -> Forward Validation (mandatory for every proposal)
```

**This repository is a skeleton.** Every module currently contains only a header
docstring describing its function, its place in the pipeline, its governing
section of `docs/TECHNICAL_IMPLEMENTATION.md` and the evidence tags that motivate
it. No implementation code has been written.

## Governing documents

| Document | Role |
|---|---|
| `docs/EXECUTIVE_PROJECT_PROPOSAL.md` | accepted framing, stage-gated plan, risks |
| `docs/MODEL_RESEARCH.md` | literature basis, model-family matrix, preregistered hypotheses |
| `docs/TECHNICAL_IMPLEMENTATION.md` | engineering specification (authoritative for this repo) |
| `docs/DATA_AUDIT.md` | Stage-0 output; **blocking** artifact, not yet produced |
| `docs/PREREGISTRATION.md` | horizon tolerances and hypotheses fixed before test evaluation |
| `docs/GATES.md` | Gate A-G evidence ledger |
| `docs/RESULTS.md` | results of record |

## Non-negotiable structural invariants

1. **Forward Simulation is the only mandatory learned service.** Perception is an
   optional adapter; it must never become an import-time dependency of
   `swm.simulation`.
2. **A forecast is not a proposal.** `SimulationOutput` and `ProposalCandidate`
   are distinct contracts. Proposal cannot reach a score without passing through
   Forward Simulation and Forward Validation.
3. **No model result is accepted before Stage 0 completes.** `docs/DATA_AUDIT.md`
   and frozen manifests under `data/manifests/` gate all training claims.
4. **Splits are grouped by parent simulation / source design**, never by frame or
   tile. If parent identity is unrecoverable, the official partition is preserved.
5. **Scientific metrics are first-class.** Pixel error alone never decides model
   selection or promotion.

## Layout

```
configs/       composed run configuration (data / perception / simulator / proposer / validator / training / experiments)
data/          raw archives, processed caches, frozen manifests (contents git-ignored)
src/swm/       the package
scripts/       numbered entry points, ordered by stage
tests/         unit, data-integrity, shape/smoke, long-rollout, regression
experiments/   per-run records and ablation definitions
docs/          specification and results of record
```

## Stage order

Stage 0 audit -> Stage 1 microstructure forward POC -> Stage 2 perception adapters
-> Stage 3 context-value ablation -> Stage 4 long-horizon/operator -> Stage 5
lithography forward simulation -> Stage 6 lithography proposal loop -> Stage 7
research-scale world model / UQ -> Stage 8 microstructure inverse design.

Each stage is gated. See `docs/GATES.md`.

## Getting started (once implemented)

```bash
pip install -e ".[dev]"
python scripts/00_audit_raw.py --config configs/data/micro_grain_growth.yaml
```
