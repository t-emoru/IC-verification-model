"""
Scientific descriptors against synthetic fields with KNOWN answers.

Spec: TECHNICAL_IMPLEMENTATION.md M.1 | Evidence: [P1, P2, P3, M1]

Cases include: synthetic grain fields of known count and size distribution;
analytic plane waves of known amplitude, phase and frequency; composition fields
of known mean and structure factor; synthetic dendrite morphologies of known
branch and tip statistics.

This test underwrites `H_sci`. A wrong descriptor corrupts every scientific
comparison and every promotion decision downstream of it, and no other test in the
suite would catch that.
"""
