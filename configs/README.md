# configs/

Configuration is composed, not monolithic. A run resolves one entry from each of
`data/`, `simulator/` and `training/`, plus optional `perception/`, `proposer/`
and `validator/` entries. `experiments/` files sit above this layer and declare
a *set* of runs (arms x seeds) rather than a single run.

```
configs/
├── config.yaml       top-level composition defaults
├── data/             one file per corpus/process; owns split rules and manifest paths
├── perception/       optional adapters (never a simulator dependency)
├── simulator/        one file per model family in the B0-B5 baseline table and beyond
├── proposer/         target-directed proposal models and optimizers
├── validator/        domain validator selection and preregistered tolerances
├── training/         optimizer, schedule, curriculum, rollout mode
└── experiments/      multi-arm studies and ablations
```

## Rules

- Every numeric hyperparameter here is an **engineering starting point [ENG/EST]**,
  not a literature optimum. Do not cite a config value as a published result.
- Values marked `true_if_verified` or `ablate` are **blocked on Stage 0**. They
  stay disabled until `docs/DATA_AUDIT.md` records the verification.
- The resolved config is written verbatim into the run record by
  `swm.training.provenance`. Configs are therefore part of the experimental
  record and must not be edited in place after a run.
- Lithography metric keys, image scales and process-corner settings are **loaded
  from the pinned benchmark implementation**, never hard-coded here [L1, L2].
