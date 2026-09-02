"""
Process -> constraint resolution, with verification gating.

Reads the Stage-0 verification record and refuses to construct a constraint whose
precondition is unverified. A config alone cannot enable a physics constraint;
that is the whole point of the gate. [VERIFY; D1]
"""
