# PREREGISTRATION.md

> **STATUS: TEMPLATE.** Complete and freeze each entry **before** the
> corresponding test-set evaluation. An entry filled in afterwards is not a
> preregistration and the result must be reported as exploratory.

## 1. Horizon tolerances

`H_pix(eps_pix)` and `H_sci(eps_sci)` are only meaningful if their thresholds are
fixed in advance. [ENG; M1]

| process | metric for eps_pix | eps_pix | scientific distance for eps_sci | eps_sci | frozen on | commit |
|---|---|---|---|---|---|---|
| plane_wave | | | | | | |
| grain_growth | | | | | | |
| spinodal | | | | | | |
| dendrite | | | | | | |

## 2. Hypotheses

| ID | Statement | Decision rule | Outcome |
|---|---|---|---|
| H1 | Perception context is optional. | If oracle context does not beat no-context beyond seed variance, explicit semantics leave the simulator critical path. [C3, U2, M1] | |
| H2 | Direct/whole-horizon models reduce accumulation for sparse long horizons. | Compare recursive/pushforward/direct/anchor/MHNO on both `H_pix` and `H_sci`. [N3, N4, M10] | |
| H3 | History matters most under partial observability. | Compare k = 1/2/4/10; dendrite is the strongest candidate. [M1, P3] | |
| H4 | Verified hard constraints improve physical validity, not necessarily pixel error. | Ablate conservation and boundary handling independently. [P1, M1] | |
| H5 | Simulator-validated proposal beats proposal-only learning. | Identical initial proposals; official print/process-window metrics. [L1, L9, L10] | |
| H6 | Microstructure inverse search is credible only inside forward-generalisation support. | No proposed parameter outside the validated OOD envelope is accepted without trusted-solver confirmation. [M6, M8] | |

## 3. Promotion capabilities (Gate E)

An advanced model earns its compute only against a capability named here in
advance: `H_sci`, resolution transfer, OOD generalisation, calibrated uncertainty,
proposal success or efficiency. A model that improves none of these is not
promoted, and the simple architecture is retained on a null result. [ENG; T4, M7, N3]
