"""
The ScientificValidator interface.

Spec: TECHNICAL_IMPLEMENTATION.md F.1

    class ScientificValidator(Protocol):
        def frame_metrics(self, pred, truth, meta) -> dict: ...
        def trajectory_metrics(self, pred_seq, truth_seq, meta) -> dict: ...
        def physics_checks(self, pred, meta) -> dict: ...
        def proposal_score(self, candidate, sim_output, goal, meta) -> dict: ...

`proposal_score` takes the SIMULATOR OUTPUT, not the candidate alone. A validator
is structurally unable to score a proposal that has not been simulated.
[ENG; L1, L9]
"""
