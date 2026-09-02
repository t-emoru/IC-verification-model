"""
Single-query inference: ScientificBatch -> SimulationOutput.

Implements the inference contract tested by the smoke tests: identical behaviour
across checkpoint save/reload, and support only for the batch sizes, history
lengths and resolutions a model declares. [M.3]
"""
