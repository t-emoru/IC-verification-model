# GATES.md

> **STATUS: TEMPLATE.** Evidence ledger for the stage gates. A gate is passed by
> committed artifacts, not by assertion. Record the commit SHA and the artifact
> path for every pass.

| Gate | Stage | Condition | Evidence required | Status |
|---|---|---|---|---|
| **A** | 0 | No training claim before split-leakage tests, hashes and field-semantics checks pass. | `docs/DATA_AUDIT.md`, frozen `data/manifests/*.parquet`, passing `tests/data/` | open |
| **B** | 1 | A learned model beats trivial baselines by a statistically and scientifically meaningful margin on held-out **parent** trajectories, preserving declared scientific trends. | Stage-1 baseline table, >=3 seeds, mean +/- std, scientific metrics | open |
| **C** | 2 | Perception has independent scientific/operational value **before** it is used for routing or context. | calibration/ECE report, OOD AUROC on a deliberately shifted set | open |
| **D** | 3 | Explicit semantic context stays in the simulator only if oracle gains exceed seed variance and shuffled controls reject capacity/regularisation confounds. | five-arm context ablation | open |
| **E** | 4 | An advanced model earns promotion only on a **preregistered** capability. | `docs/PREREGISTRATION.md` §3 + measured result | open |
| **F** | 5 | Forward simulator reaches a declared benchmark margin and design/OOD generalisation standard **before** proposal training. | LithoBench reproduction under official harness | open |
| **G** | 6 | Proposal success is simulator-validated improvement, never internal proposal loss. | proposal eval artifacts incl. candidate lineage and rejection reasons | open |

## Why gates rather than milestones

Each gate blocks a specific failure mode identified in the risk register: Gate A
blocks temporal/design leakage; Gate C blocks a perception stage that exists only
because the architecture diagram has a box for it; Gate D blocks context that
functions as extra capacity; Gate E blocks compute spent on fashion; Gate G blocks
a proposer that has learned to exploit surrogate error rather than to design.
