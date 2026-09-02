"""
Mendeley "RNN data" deposit adapter - four phase-field processes. [D1, M1]

Deposit-described packaging (claimed values; reconciled against the actual
archive in Stage 0):

    plane wave     train (240, 200, 64, 64), val (30, 200, 64, 64)
    grain growth   test 1000 x 200 frames @ 64^2; 100 x 200 frames @ 256^2
    spinodal       train (640, 100, 64, 64), val (159, 100, 64, 64),
                   1-input and 10-input 200-frame tests, 256^2 tests
    dendrite       train (940, 100, 64, 64), val (60, 100, 64, 64),
                   10-input -> 50-output construction, parameter-range tests

Process-specific handling is required, not cosmetic. Grain growth comes from a
multi-order-parameter phase-field formulation with periodic boundaries; spinodal
from conserved Cahn-Hilliard-type dynamics, which is why conservation checks are
meaningful there and only there; dendrite from coupled phase and thermal
variables, which is why the visible phase field need not contain the full
thermodynamic state and why dendrite is the project's partial-observability
probe. [M1, P1, P2, P3]

Grain-growth flattened storage may not expose parent identity. Where it does not,
this adapter reports `parent_id_recoverable=false` and defers to the official
partition. [ENG; D1]
"""
