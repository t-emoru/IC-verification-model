"""
Manifest row and index consistency against the raw manifest, plus source hash
stability.

Spec: TECHNICAL_IMPLEMENTATION.md M.2 | Gate: A | Evidence: [ENG, D1]

A frozen manifest whose hash no longer matches invalidates every claim that cited
it, so this check also backs the `--freeze-check` pre-commit hook.
"""
