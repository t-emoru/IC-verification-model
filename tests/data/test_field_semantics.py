"""
Per-process field semantics from the Stage-0 audit record.

Spec: TECHNICAL_IMPLEMENTATION.md M.2 | Gate: A | Evidence: [D1, M1, P1, P2, P3]

Checks that each process's verified properties - boundary condition, field
identity, parameter availability, observability of coupled variables - are
recorded and that anything unverified remains marked `[VERIFY]` and unavailable to
the model rather than quietly assumed.
"""
