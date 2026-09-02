# swm.simulation - the mandatory core

The Forward Simulator is the project's core deliverable. Everything else is
optional, staged behind it, or exists to validate it.

```
X, tau, p, [S], [A]  ->  F_theta  ->  predicted physical consequence
```

`tau` is a generalised progression variable: elapsed time, target time, dose,
focus or process corner. The same abstraction covers temporal phase-field
evolution and non-temporal process-conditioned lithography - retrained per domain,
never shared as one checkpoint. [ENG; M1, L1, L3]

## The baseline table is not optional

| ID | Model | Role | File |
|---|---|---|---|
| B0 | persistence, linear extrapolation | null skill | `baselines.py` |
| B1 | ConvLSTM | recurrent control [T1] | `convlstm.py` |
| B2 | E3D-LSTM-compatible | historical exact-problem comparator [T2, M1] | `e3dlstm_adapter.py` |
| B3 | SimVP | recurrent-free control [T3, T4] | `simvp.py` |
| B4 | CR-UNet | primary arbitrary-horizon POC [C2, C3] | `cr_unet.py` |
| B5 | FNO | operator / resolution control [N1, M7] | `fno.py` |

A POC without matched baselines is not a result. Short horizons are strongly
correlated, so persistence is often far stronger than it looks, and no family is
declared the winner until it wins under the same split, horizon and scientific
metrics as its controls. [ENG; T4]

## The ladder, not the fashion

POC (B0-B5) -> latent operator -> graph / whole-horizon / refinement ->
stochastic proposal. Promotion at each rung requires a preregistered capability
gain: `H_sci`, resolution transfer, OOD generalisation, calibrated uncertainty or
efficiency. On a null result the simpler architecture is retained. [ENG; T4, M7, N3]

Full latent diffusion is justified only if held-out data demonstrate genuinely
multimodal conditional futures that ensembles, cVAEs and refinement do not already
represent adequately. [ENG; G2, G5, G6, U1, N3]

## Import boundary

This subpackage MUST NOT import `swm.perception`. Perception context arrives, if
at all, as an already-computed vector through `swm.conditioning.context`.
