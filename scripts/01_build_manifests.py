"""
Stage-0 manifest construction: raw archives -> leakage-safe sample manifests.

Spec: TECHNICAL_IMPLEMENTATION.md B.2, B.3, B.4 | Gate: A

Microstructure manifest columns:
    sample_id, process, source_file, parent_id, clip_id, t_start, t_target,
    delta_frames, delta_physical, height, width, parameter_json, bc_type,
    split, fold, source_hash

Lithography manifest columns:
    sample_id, source_design, spatial_block, layer_type, mask_path, target_path,
    aerial_path, resist_path, source_id, dose, defocus, corner, hotspot_label,
    split, fold, source_hash

Ordering constraint: parent simulation / seed / initial-condition identity is
assigned to a split BEFORE clips are generated. Clip-then-split is the leakage
bug this entire ordering exists to prevent. [ENG; D1, M1]

If flattened grain-growth parent IDs cannot be reconstructed, the script sets
parent_id_recoverable=false and falls back to the official partition. It never
fabricates an independent frame-level split.

Parameter interpolation/extrapolation folds are constructed only where metadata
or dedicated test files explicitly support them. [D1, M1]
"""
