"""
LithoBench adapter - lithography simulation and mask optimisation. [L1, L2]

More than 120,000 circuit-layout tiles from real and synthesised designs. This is
a forward-simulation and proposal/validation benchmark, NOT a hotspot
classification benchmark; hotspot work belongs in `iccad.py` and the perception
stage.

Wraps the official implementation as a pinned external checkout for data
interfaces, simulator wrappers and evaluation conventions. Record the exact commit
in `configs/data/lithobench.yaml` - metric definitions that drift between commits
silently break comparability with published baselines. [L1, L2]
"""
