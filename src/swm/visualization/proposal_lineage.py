"""
Proposal lineage visualisation.

Target -> initial proposal -> refinement trace -> simulated print -> score
decomposition -> accept/reject with reason.

Built for auditing surrogate exploitation: a candidate that scores well because
the surrogate is wrong looks fine in a metric and suspicious in a lineage, which
is the only place the difference is visible. [ENG; M6, L9]
"""
