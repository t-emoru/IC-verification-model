# swm.validation - Forward Validation

Mandatory whenever a proposal is evaluated, and the arbiter of every simulator
claim.

## The governing observation

A simulator is not scientifically successful merely because its fields look
realistic. In the source microstructure work, long-horizon image correspondence
and long-time microstructural statistics diverge substantially - the pixels go
wrong while the statistics remain useful. Reporting one number conflates two
different scientific claims. [M1]

Hence two horizons:

    H_pix = max{h : pixel_metric(h)        <= eps_pix}
    H_sci = max{h : scientific_distance(h) <= eps_sci}

Both tolerances are **preregistered** in `docs/PREREGISTRATION.md` before test
evaluation. Choosing a threshold after seeing the curve is not a measurement.
[ENG; M1]

## Structure

```
validation/
├── protocol.py            the ScientificValidator interface
├── registry.py            domain/process -> validator
├── horizons.py            H_pix / H_sci
├── pixel_metrics.py       MAE, RMSE, PSNR, SSIM
├── perceptual_metrics.py  FID/LPIPS - SUPPLEMENTARY ONLY
├── uncertainty.py         ensembles, calibration, descriptor distributions
├── microstructure/        one validator per phase-field process
└── lithography/           official benchmark harness wrappers
```

The registry is domain-specific by construction, because physical correctness
differs by process and a shared validator would have to be either wrong or empty.
[ENG; M1, L1]

## Explicitly not success criteria

FID and LPIPS were defined in natural-image feature and perceptual spaces. They
have no automatic scientific validity on scalar phase fields or binary masks. If
used at all they are labelled supplementary and never determine model selection.
[ENG; E2, E3]

## Import boundary

`swm.validation` MUST NOT import `swm.proposal`. Validation cannot be allowed to
develop any knowledge of what produced a candidate.
