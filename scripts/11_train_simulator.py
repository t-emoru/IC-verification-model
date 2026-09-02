"""
Train a Forward Simulator - the project's mandatory core service. Stages 1, 4, 5.

Spec: TECHNICAL_IMPLEMENTATION.md D, G, H | Gates: B, E, F

Serves every model family behind one entry point (B0-B5 and beyond) precisely so
that architecture comparison is matched by construction: same manifest, same
input history, same target horizons, same preprocessing, same scientific metrics.
An unmatched comparison answers no question. [ENG; T4]

Supports the rollout modes of D.5 and the horizon curriculum of H.2. Pushforward
exposure is a separate arm, not a curriculum variant. [N4]

Records the full provenance block on every run: seed, git SHA, dirty-tree flag,
resolved config, package versions, GPU model/driver, manifest hash, preprocessing
version, checkpoint hash. [ENG; H.3]

Refuses to start if the manifests are not frozen (Gate A).
"""
