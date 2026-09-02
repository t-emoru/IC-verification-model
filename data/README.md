# data/

Payloads are never committed; manifests are.

```
data/
├── raw/          untouched source archives, exactly as downloaded
├── processed/    derived caches (normalised arrays, downsampled litho tiers)
└── manifests/    FROZEN parquet manifests + their provenance records
```

## `raw/`

Read-only by convention. Nothing in the pipeline writes here. Expected contents:

- Mendeley "RNN data" deposit [D1] - plane wave, grain growth, spinodal, dendrite
- LithoBench tiles [L1] and, optionally, LithoSim pairs [L3]
- ICCAD-2012 hotspot benchmark [L4]

## `processed/`

Regenerable. Every cache records the preprocessing version that produced it; a
version bump invalidates the cache rather than silently reusing it.

Lithography may cache downsampled tiers for training, but **official evaluation
runs at benchmark resolution under benchmark protocol**. [L1, L2]

## `manifests/`

The frozen output of Stage 0, and the single source of truth for what any run
consumed. Three separate fields are preserved and never merged:

| field | meaning |
|---|---|
| `paper_parent_count` | what the publication protocol states |
| `deposit_shape` | what the deposit description states |
| `interpreted_parent_count` | what the actual downloaded archive contains |

The publication and deposit use different counting conventions in places, and no
source examined proves one universal explanation for every discrepancy
**[VERIFY]**. Collapsing these three fields into one destroys the only record of
that disagreement.

`parent_id` is mandatory for any newly constructed split. If flattened
grain-growth parent IDs cannot be reconstructed, set `parent_id_recoverable=false`
and use the official partition. **Never fabricate an independent frame split** -
staggered clips overlap and neighbouring frames are strongly correlated, so a
frame-level shuffle leaks the test set into training. [ENG; D1, M1]
