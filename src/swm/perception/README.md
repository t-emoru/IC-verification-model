# swm.perception - OPTIONAL

Perception is an adapter, not a prerequisite. Nothing in `swm.simulation` imports
this subpackage, and `tests/unit/test_module_boundaries.py` enforces that.

## Why optional

The core microstructure task requires no semantic class. A process-family label is
knowable from the file path, so a classifier that predicts it adds no information
to a forward model. The mandatory-classifier-then-generator cascade is explicitly
rejected as a universal architecture and retained only as an experiment.
[ENG; D1, M1]

What is scientifically valuable here is parameter estimates, event/kinetic state,
OOD/confidence and interpretable descriptors - outputs that mean something on
their own. [ENG; M1, M5, M9]

For lithography, hotspot detection has direct benchmark precedent and is the one
perception task with an established role. [L5]

## Gate C

Perception must demonstrate independent scientific or operational value **before**
it is used for routing or context. A head that is useful only as simulator
conditioning has not passed Gate C. [ENG; U2]

## Gate D

Even after Gate C, explicit semantic context enters the simulator only if the
five-arm context experiment says it should: oracle context must beat no-context
beyond seed variance, and the shuffled arm must reject the capacity/regularisation
explanation. [ENG; C3, U2]

## Calibration before use

Classification probabilities are calibrated before any downstream consumption -
temperature scaling on validation, with ECE and reliability reported. Treating raw
softmax output as probability is how classifier error propagates silently into a
simulator. [U2, C3]
