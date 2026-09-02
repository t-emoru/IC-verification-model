"""
Canonical typed interfaces shared by every stage.

Spec: TECHNICAL_IMPLEMENTATION.md A.2

Defines (as dataclasses):

    ScientificBatch
        domain, x [B,T,C,H,W] or domain-packed state, target, history_mask,
        time_abs, delta, process_params, action, metadata, parent_id

    PerceptionOutput
        class_logits, probabilities, params, event_logits, ood_score,
        embedding, confidence

    SimulationOutput
        field, latent, samples, uncertainty, diagnostics

    ProposalCandidate
        action, target_state, proposal_score, provenance

    ValidationReport
        metrics, physics_flags, benchmark_flags, accepted

Two design decisions carry weight here.

`ScientificBatch.parent_id` is a required field rather than optional metadata,
so that leakage is checkable at the batch level and a split violation cannot
travel silently into training. [D1, M1]

`SimulationOutput` and `ProposalCandidate` are DELIBERATELY distinct types. A
forecast is not automatically a design proposal, and only `ValidationReport` may
set `accepted`. The type system is where the project's central semantic
distinction is enforced, because a convention would erode. [ENG; L1, L9]
"""
