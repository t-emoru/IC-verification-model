"""
Fixed 200-step (or declared-horizon) stability test.

Spec: TECHNICAL_IMPLEMENTATION.md M.4 | Evidence: [ENG; P1, N3]

Asserts: finite outputs throughout; bounded ranges where physically applicable; no
exploding gradients; conservation within tolerance when a VERIFIED hard constraint
is active.

This is a numerical-stability test, not an accuracy test. A model may be
inaccurate at step 200 and still must not produce NaN, and the two failures need
different responses.
"""
