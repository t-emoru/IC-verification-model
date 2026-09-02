# Ablation report: `<experiment_name>`

**Hypothesis tested:** `<H1..H6 from docs/PREREGISTRATION.md>`
**Decision rule (fixed in advance):**

## Arms

| arm | runs | seeds | held fixed |
|---|---|---|---|

## Result

| arm | metric | mean +/- std | vs. reference |
|---|---|---|---|

## Seed variance

Report the spread of the reference arm first. An arm advantage smaller than this
spread is not an effect.

## Confound controls

| control | purpose | outcome |
|---|---|---|
| shuffled context | detects capacity/regularisation confound | |
| matched parameter budget | detects capacity confound | |
| matched data/preprocessing | detects pipeline confound | |

## Decision

- [ ] Hypothesis supported
- [ ] Hypothesis not supported (null result - record with equal prominence)
- [ ] Inconclusive within seed variance

## Consequence for the architecture
