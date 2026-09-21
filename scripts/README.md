# scripts/

Numbered entry points. The numbering encodes stage order and the `0x` block is
blocking: `10_*` onwards refuse to run against manifests that have not been
frozen by `02_validate_data.py`.

| Script | Stage | Purpose |
|---|---|---|
| `00_audit_raw.py` | 0 | inspect every archive; emit `docs/DATA_AUDIT.md` + `raw_manifest.parquet` |
| `01_build_manifests.py` | 0 | build leakage-safe sample manifests with parent grouping |
| `02_validate_data.py` | 0 | integrity, disjointness and field-semantics checks; freeze manifests |
| `03_inventory_raw.py` | 0 | report actual formats/shapes on disk -> `docs/DATA_INVENTORY.md` |
| `04_preview_samples.py` | 0 | render sample figures per dataset -> `previews/` |
| `10_train_perception.py` | 2 | optional perception adapters |
| `11_train_simulator.py` | 1,4,5 | the core service |
| `12_train_proposer.py` | 6,8 | target-directed proposal |
| `20_evaluate_simulator.py` | 1,4,5 | scientific evaluation + dual horizons |
| `21_evaluate_proposals.py` | 6,8 | closed-loop evaluation with candidate lineage |
| `30_run_ablation.py` | 3,4 | multi-arm, multi-seed studies |
| `40_profile_compute.py` | any | measured VRAM/throughput for `docs/COMPUTE_PROFILE.md` |
