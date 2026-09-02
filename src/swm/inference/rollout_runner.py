"""
Executes the long-horizon rollout modes at evaluation time.

Spec: TECHNICAL_IMPLEMENTATION.md D.5, I.3 | Evidence: [N3, N4, M10, M6]

Reports error-vs-horizon, `H_pix`, `H_sci`, stability class, conservation drift,
wall-clock and NFE for each mode.

Also runs the semigroup-consistency diagnostic - `F(F(X,t1),t2)` against
`F(X,t1+t2)` - whose failure distinguishes model inconsistency from hidden state,
which no plain error curve can. [ENG; N1, M1]
"""
