# swm.data

Stage 0 lives here, and Stage 0 is blocking. Nothing downstream is permitted to
run against manifests this subpackage has not frozen.

```
data/
├── audit.py          per-file inspection -> docs/DATA_AUDIT.md + raw_manifest
├── manifests.py      typed manifest schemas and freeze/verify logic
├── splits.py         parent-grouped splitting; official partitions preserved
├── preprocessing.py  process-aware scaling, padding, augmentation
├── samplers.py       history/horizon sampling (B.6)
├── datasets.py       manifest row -> ScientificBatch
├── loaders.py        batching, collation, worker/determinism handling
└── adapters/         one adapter per corpus
```

## The ordering that matters

Split assignment happens at the level of the parent simulation, seed or initial
condition, and it happens **before** clips are generated. Staggered clips overlap
and neighbouring frames are strongly correlated, so a frame-level shuffle places
near-duplicates of test frames into training and produces a model that appears
excellent and has learned nothing transferable. This is the single most damaging
and least visible failure mode available to this project. [ENG; D1, M1]

Where parent identity cannot be recovered - flattened grain-growth storage is the
known candidate - the official partition is preserved and
`parent_id_recoverable=false` is recorded. An invented split is worse than a
constrained one.

## Preprocessing is process-aware, not uniform

- Scalar fields preserve absolute levels. A global affine map (e.g. `[0,1] ->
  [-1,1]`) is applied only after Stage 0 verifies range and semantics, and a
  conserved composition field is **never** per-image standardised - doing so
  destroys the very quantity the spinodal validator checks. [ENG; P1, M1]
- Boundary padding and derivative stencils follow verified metadata and physics.
  Universal zero padding is a bug, not a default. [M1, P1, P2]
- Augmentation is paired across input/target and label-aware. Rotations and
  reflections are used only where physical symmetry supports them, and
  orientation/anisotropy targets transform with the field. [M1, P3]
- Lithography preprocessing preserves geometry and benchmark coordinate
  conventions. Downsampled tiers may be cached for training, but official
  evaluation runs at benchmark resolution under benchmark protocol. [L1, L2]
