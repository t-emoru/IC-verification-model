"""
Golden metric ranges on fixed manifest subsets.

Spec: TECHNICAL_IMPLEMENTATION.md M.5

Stores expected metric RANGES rather than brittle exact GPU floats, which differ
across hardware and precision settings and would otherwise generate constant false
failures that train reviewers to ignore the suite.

A significant behaviour change requires an explicit baseline update with a stated
reason, so that silent drift in model quality cannot pass as noise.
"""
