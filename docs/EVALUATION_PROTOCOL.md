# EVALUATION_PROTOCOL.md

> **STATUS: TEMPLATE.** Metric definitions and reporting rules.

## Hierarchy

A simulator is **not** scientifically successful because its fields look
realistic. Long-horizon image correspondence and long-time microstructural
statistics can diverge substantially, which is precisely why pixel and scientific
metrics are reported separately rather than blended into one score. [M1]

## Tier 1 - controls

Persistence and linear extrapolation, on every horizon reported. [ENG; M1]

## Tier 2 - pixel/structural

MAE, RMSE, PSNR, SSIM. [E1]

## Tier 3 - scientific, per process

| process | descriptors |
|---|---|
| plane wave | analytic amplitude / phase / frequency / decay error where parameters are recoverable [M1] |
| grain growth | grain count, area and size distributions, coarsening trend, robust topology/event diagnostics [M1, P2] |
| spinodal | mean-composition drift, structure factor / two-point correlation, interface and particle morphology [P1, M1] |
| dendrite | robust branch/tip/morphology descriptors, stratified by verified `K` and OOD regime [M1, P3] |

## Tier 4 - dual horizons

`H_pix` and `H_sci` against preregistered tolerances. See `docs/PREREGISTRATION.md`.

## Lithography

Official benchmark definitions for aerial/resist error, print agreement, L2, PVB,
EPE, shot/manufacturability measures and runtime. Loaded from the pinned harness -
not reimplemented from memory. [L1, L2, L3]

Hotspot perception reports detection/recall, false alarms, cost-sensitive curves
and PR-oriented metrics, with the ICCAD benchmark's generalisation limitation
documented alongside. [L5, L6]

## Explicitly not success criteria

FID and LPIPS were developed in natural-image feature and perceptual spaces and
carry no automatic scientific validity on scalar phase fields or binary masks.
Supplementary diagnostics at most. [ENG; E2, E3]
