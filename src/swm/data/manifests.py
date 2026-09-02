"""
Manifest schemas, construction, freezing and verification.

Spec: TECHNICAL_IMPLEMENTATION.md B.2, B.3 | Driver: scripts/01_build_manifests.py

Microstructure:
    sample_id, process, source_file, parent_id, clip_id, t_start, t_target,
    delta_frames, delta_physical, height, width, parameter_json, bc_type,
    split, fold, source_hash

Lithography:
    sample_id, source_design, spatial_block, layer_type, mask_path, target_path,
    aerial_path, resist_path, source_id, dose, defocus, corner, hotspot_label,
    split, fold, source_hash

LithoBench fields absent from the source remain null rather than being imputed;
LithoSim can populate richer source/process context. [L1, L3]

Once frozen, a manifest is part of the experimental record: its hash is written
into every run's provenance, and a silent edit invalidates every claim that cited
it.
"""
