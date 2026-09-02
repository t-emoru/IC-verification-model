# RESULTS.md

> **STATUS: TEMPLATE.** Results of record. A number appears here only if it is
> reproducible from a committed config, a frozen manifest and a recorded run ID.

## Reporting rules

- Report **mean +/- std over >=3 seeds**. A single run is not a result. [ENG; T4]
- Always report persistence and linear extrapolation alongside learned models, so
  that short-horizon correlation cannot masquerade as skill. [E1, M1]
- Report `H_pix` and `H_sci` separately, against preregistered tolerances. [M1]
- Report the autoencoder reconstruction floor whenever a latent model is
  reported, so the decoder cannot hide simulator error. [M3, M4]
- Report wall-clock and NFE alongside accuracy for refinement and rollout modes. [N3]
- FID/LPIPS, if reported at all, are labelled **supplementary** and never decide
  model selection. [ENG; E2, E3]
- Lithography metrics come from the pinned official harness; state the commit. [L1, L2]

## Stage 1 - microstructure forward simulation

_(pending)_

## Stage 3 - context value

_(pending)_

## Stage 4 - long horizon and resolution transfer

_(pending)_

## Stage 5-6 - lithography simulation and proposal

_(pending)_

## Null results

Recorded with the same prominence as positive results. A null result on the
context experiment or on an advanced architecture is a project deliverable, not a
failure - it is what allows the simple architecture to be retained on evidence.
