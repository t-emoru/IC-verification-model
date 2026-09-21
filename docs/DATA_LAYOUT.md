# DATA_LAYOUT.md

Where the four corpora live, and why.

## Principles

**1. Raw data is external, read-only and never copied into the repo.** The
corpora are large; the repo stays small and clonable. `data/raw` is a symlink,
and `data/raw/**` is git-ignored.

**2. Code is not data.** `litho_bench` as delivered is the LithoBench *python
package* - `train.py`, `lithobench/`, `pyilt/`, `pylitho/`, `config/`. That is
the pinned reference implementation the spec calls for [L2], and it belongs in
`third_party/`, version-pinned. The one part of it that *is* data is
`benchmark/` (ICCAD2013, OpenROAD, StdMetal, StdContact layout testcases), which
moves under the data root.

Keeping them together would mean either committing a code dependency as data or
git-ignoring a dependency the project must pin by commit. Neither is acceptable:
the spec requires the exact commit be recorded because metric definitions drift
between commits.

**3. Directories are named by role in the pipeline, not by provenance.** The
delivered name `Litho_Model` describes neither its content (ICCAD-12 hotspot
layout tiles) nor its role (optional perception). Renaming it
`iccad12_hotspot` means the folder announces which stage consumes it.

**4. Vendor names survive one level down.** `microstructure/rnn_data/` keeps the
deposit's own `Plane_wave_propagation/`, `Grain_growth/` etc. untouched, so any
file can still be matched against the published `data_description.pdf`.

**5. Nothing is blocked on the rename.** `swm.data.paths` accepts both canonical
and vendor names (`RNN data`, `Litho_Model`, `litho_bench/benchmark`), so the
tooling runs today and keeps running after reorganisation.

## Target layout

```
$SWM_DATA_ROOT/                        external, read-only
├── microstructure/
│   └── rnn_data/                      [D1, M1]  Stage 1 forward simulation
│       ├── Plane_wave_propagation/    train/valid/test_ground_truth/test_prediction
│       ├── Grain_growth/              train_hybrid_thin, 200-frame tests, 256^2 tests, zips
│       ├── Spinodal_decomposition/    1-input / 10-input / 256^2 / artificial-config tests
│       ├── Dendrite_growth/           train/valid + K-range parameter tests
│       └── data_description.pdf       the deposit's own description [D1]
│
├── lithography/
│   ├── lithodata/                     [L1, L2]  Stage 5 simulation + Stage 6 proposal
│   │   ├── MetalSet/                  gds glp levelsetILT litho pixelILT printed resist target
│   │   ├── ViaSet/
│   │   ├── StdMetal/  StdContact/  StdContactTest/
│   │   └── rule_cell.oas
│   │
│   ├── iccad12_hotspot/               [L4, L5, L6]  Stage 2 perception (OPTIONAL)
│   │   ├── iccad1/{train,test}/ ... iccad5/{train,test}/
│   │   └── Report.pdf
│   │
│   └── lithobench_benchmark/          [L1]  evaluation testcases from the repo
│       ├── ICCAD2013/  OpenROAD/  StdMetal/  StdContact/
│
└── _docs/                             README.md, Report.pdf, data_description.pdf
```

And, separately, inside the repository:

```
third_party/
└── lithobench/                        pinned checkout, commit recorded in
                                       configs/data/lithobench.yaml
```

## Mapping: source → stage → module

| Delivered as | Canonical | Domain | Stage | Consumed by | Gate |
|---|---|---|---|---|---|
| `RNN data` | `microstructure/rnn_data` | microstructure | 1, 3, 4, 8 | `adapters/microstructure.py` | B, D, E |
| `lithodata` | `lithography/lithodata` | lithography | 5, 6 | `adapters/lithobench.py` | F, G |
| `Litho_Model` | `lithography/iccad12_hotspot` | lithography | 2 | `adapters/iccad.py` | C |
| `litho_bench/benchmark` | `lithography/lithobench_benchmark` | lithography | 5, 6 eval | `validation/lithography/` | F, G |
| `litho_bench` (rest) | `third_party/lithobench` | — | 5, 6 | pinned harness | F, G |

## Setup

```bash
# 1. point the repo at the data (no copying)
export SWM_DATA_ROOT=/absolute/path/to/data          # add to ~/.bashrc
ln -s "$SWM_DATA_ROOT" data/raw

# 2. protect it - nothing in the pipeline should ever write here
chmod -R a-w "$SWM_DATA_ROOT"
```

The symlink means `data/raw/...` paths in documentation resolve for everyone
while the payload stays wherever each machine keeps it. `SWM_DATA_ROOT` takes
priority, so a second machine with a different mount point needs no code change.

## Reorganising from the delivered layout

Optional - the tooling works either way. `git mv` semantics, adapted:

```bash
cd "$SWM_DATA_ROOT"
mkdir -p microstructure lithography
mv "RNN data"              microstructure/rnn_data
mv lithodata               lithography/
mv Litho_Model             lithography/iccad12_hotspot
mv litho_bench/benchmark   lithography/lithobench_benchmark
# the remainder of litho_bench is code:
mv litho_bench /path/to/repo/third_party/lithobench
```

Re-run `scripts/03_inventory_raw.py` afterwards and confirm every dataset still
resolves.

## What is deliberately NOT decided here

Split construction. Nothing above assigns a single sample to train or test.
That happens in `swm.data.splits` under Stage 0, grouped by parent simulation
(microstructure) or source design (lithography), and only after the audit
establishes whether parent identity is recoverable. Directory layout is
storage; splits are an experimental commitment, and conflating the two is how
leakage gets in. [ENG; D1, M1]
