# experiments/

The experimental record. `configs/experiments/` declares what *will* be run;
this directory records what *was* run.

```
experiments/
├── templates/     run-record and ablation-report templates
└── runs/          one directory per run_id (git-ignored; the index is committed)
```

## Run record

Every run directory contains the provenance block required by
`TECHNICAL_IMPLEMENTATION.md` H.3:

    seed, git SHA, dirty-tree flag, resolved config, package versions,
    GPU model/driver, manifest hash, preprocessing version, checkpoint hash

A run with a dirty tree is recorded as such and is not eligible to support a gate.

## Claims

An architecture or ablation claim requires **>=3 seeds** and is reported as
mean +/- std. Where an advantage does not exceed seed variance, that is the
finding, and it is recorded as such rather than being resolved by adding runs
until the ordering is favourable. [ENG; T4]
