# docs/

| File | Status | Role |
|---|---|---|
| `EXECUTIVE_PROJECT_PROPOSAL.md` | delivered | accepted framing, stage plan, risk register |
| `MODEL_RESEARCH.md` | delivered | literature basis, model-family matrix, hypotheses |
| `TECHNICAL_IMPLEMENTATION.md` | delivered | engineering specification, authoritative for code |
| `DATA_LAYOUT.md` | delivered | where the four corpora live and why |
| `DATA_INVENTORY.md` | generated | what is actually on disk (`scripts/03_inventory_raw.py`) |
| `DATA_AUDIT.md` | **template - blocking** | Stage-0 output; gates all training claims |
| `PREREGISTRATION.md` | template | tolerances and hypotheses fixed before test evaluation |
| `GATES.md` | template | Gate A-G evidence ledger |
| `RESULTS.md` | template | results of record |
| `ARCHITECTURE.md` | template | how the code realises the four-stage contract |
| `EVALUATION_PROTOCOL.md` | template | metric definitions and reporting rules |
| `COMPUTE_PROFILE.md` | template | measured VRAM/throughput, replacing planning estimates |

## Evidence convention (inherited by all documents and code headers)

- Unmarked claims cite a primary reference by tag, e.g. `[M1]`, `[L9]`, `[N3]`.
- **[ENG]** marks a project engineering choice, cited to its motivating evidence.
- **[VERIFY]** marks a data-dependent assumption not yet confirmed.
- **[EST]** marks a resource or hyperparameter estimate.
- **[HYP]** / **[SPEC]** mark research hypotheses and speculative extensions.

No engineering estimate is ever presented as a published benchmark result.
