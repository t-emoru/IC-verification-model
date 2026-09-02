"""
Spinodal mean-conservation diagnostic, run BEFORE any constraint is enabled.

Spec: TECHNICAL_IMPLEMENTATION.md M.2, D.4 | Gate: A | Evidence: [P1, M1]

Confirms that ground truth conserves its mean to numerical tolerance, and that the
exported field is the conserved composition variable.

The ordering is the point: the diagnostic licenses the constraint. A constraint
enabled first and justified afterwards is an assumption wearing a test's clothing.
[VERIFY; D1]
"""
