# swm.data.adapters

One adapter per corpus. An adapter's only job is to translate a foreign layout
into the repository's manifest schema and `ScientificBatch` contract. Adapters
hold the corpus-specific knowledge so that no other module needs to.

| Adapter | Corpus | Notes |
|---|---|---|
| `microstructure.py` | Mendeley "RNN data" [D1] | four processes, differing packaging conventions |
| `lithobench.py` | LithoBench [L1, L2] | pinned external checkout; official metric definitions |
| `lithosim.py` | LithoSim [L3] | richer source/mask/process-window conditioning |
| `iccad.py` | ICCAD-2012 hotspot [L4] | perception only; highly imbalanced |

## Rule for benchmark adapters

Lithography metric keys, image scales and process-corner configuration are
**loaded from the pinned official implementation**, never hard-coded from memory.
A silently reimplemented metric produces numbers that look comparable to published
results and are not. Pin the commit in the data config. [ENG; L1, L2]
