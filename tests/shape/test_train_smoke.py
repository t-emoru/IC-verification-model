"""
Two-step CPU training smoke test for every model family.

Spec: TECHNICAL_IMPLEMENTATION.md M.3

Catches the class of breakage that only appears when a loss, a conditioning path
and an optimiser step are wired together. Runs on CPU so it stays part of the fast
suite.
"""
