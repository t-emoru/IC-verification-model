"""
Run provenance capture. The reproducibility record.

Spec: TECHNICAL_IMPLEMENTATION.md H.3 | Evidence: [ENG; T4]

Captures: seed, git SHA, dirty-tree flag, resolved config, package versions, GPU
model/driver, manifest hash, preprocessing version, checkpoint hash.

Writes `experiments/runs/<run_id>/` following
`experiments/templates/RUN_RECORD_TEMPLATE.md`.

A run recorded against a dirty tree is flagged as such and is not eligible to
support a gate - the code that produced it cannot be recovered.
"""
