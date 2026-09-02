"""
Config loading, composition, validation and freezing.

Spec: TECHNICAL_IMPLEMENTATION.md O

Composes one entry from configs/{data,simulator,training} plus optional
{perception,proposer,validator} entries into a single resolved config, which is
recorded verbatim in the run provenance. [H.3]

Two guards belong here rather than in the training loop, because by then the run
has already begun:

    - `pending_stage0`, `true_if_verified` and `ablate` sentinels REFUSE to
      resolve until the corresponding Stage-0 verification is recorded. A
      constraint cannot be enabled by editing a YAML file alone. [VERIFY; D1]
    - A run that consumes unfrozen manifests is refused outright (Gate A).
"""
