# tests/

Testing here is partly a correctness activity and partly a **gate mechanism**.
`tests/data/` is what Gate A actually checks, and a failing test there blocks
every training claim in the repository.

```
tests/
├── unit/         blocks, conditioning, losses, constraints, descriptors, boundaries
├── data/         integrity, split disjointness, field semantics  [GATE A]
├── shape/        parameterised shape and CPU smoke tests
├── rollout/      long-horizon numerical stability
└── regression/   golden metric ranges
```

## Markers

| marker | meaning |
|---|---|
| `slow` | long-rollout and multi-seed tests |
| `gpu` | requires CUDA |
| `requires_data` | requires a completed Stage-0 audit and frozen manifests |

`make smoke` runs everything unmarked, so the fast suite stays runnable without
the corpus present.

## Two tests that carry unusual weight

`tests/data/test_split_disjointness.py` is the leakage guard. Staggered clips
overlap and neighbouring frames are strongly correlated, so a split bug produces
excellent-looking results from a model that has learned nothing. It is the most
damaging failure available to this project and the least visible without this test.

`tests/unit/test_descriptors.py` validates the scientific descriptors against
synthetic fields with known answers. If a descriptor is wrong, then `H_sci`, every
scientific comparison and every promotion decision built on them are wrong too -
and nothing else in the pipeline would reveal it.
