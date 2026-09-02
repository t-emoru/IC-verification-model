"""
Split disjointness by parent simulation (microstructure) and source design
(lithography). **The leakage guard.**

Spec: TECHNICAL_IMPLEMENTATION.md M.2, B.4 | Gate: A | Evidence: [D1, L1, M1]

Verifies that no parent_id appears in more than one split, and that clips were
generated AFTER split assignment rather than before.

Why this test matters more than its size suggests: staggered clips overlap and
neighbouring frames are strongly correlated. A frame-level split places
near-duplicates of test frames into training, and the resulting model reports
excellent metrics while having learned nothing that transfers. Every other number
in the repository is downstream of this being right.

Also verifies that `parent_id_recoverable=false` forces the official partition
rather than a constructed one.
"""
