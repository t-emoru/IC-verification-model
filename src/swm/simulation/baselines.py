"""
B0 - persistence/identity and linear extrapolation. Null-skill controls.

Spec: TECHNICAL_IMPLEMENTATION.md D.3 | Evidence: [ENG; M1]

Trivial, mandatory, and reported on every horizon. Neighbouring frames are
strongly correlated, so at short horizons persistence is a genuinely strong
predictor; a learned model that does not clearly beat it has demonstrated
nothing, and omitting the control is how that goes unnoticed.

Linear extrapolation applies where two frames of history permit it.
"""
