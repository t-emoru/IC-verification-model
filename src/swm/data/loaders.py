"""
Batching, collation and worker configuration.

Handles variable history length and mixed-resolution batches (64^2 training with
256^2 evaluation for the resolution-transfer study). Seeds worker RNGs from the
run seed so that data order is part of the reproducibility record. [H.3, M7]
"""
