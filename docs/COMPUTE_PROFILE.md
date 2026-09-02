# COMPUTE_PROFILE.md

> **STATUS: TEMPLATE.** Planning estimates until measured. The whole point of this
> file is to replace inherited numbers with profiled ones from this repository.
> **[ENG; EST]**

| Model | Approx scale | Working res | Expected tier | Measured VRAM | Measured s/epoch | Notes |
|---|---:|---:|---|---|---|---|
| perception ResNet | 1-4M | 64^2 / 256^2 | 8-12 GB | | | [C1, L5] + estimate |
| CR-UNet | 8-15M | 64^2 | 8-12 GB | | | [C2, C3] + estimate |
| SimVP | 10-20M config-dep. | 64^2 | 12-24 GB | | | [T3] + estimate |
| recurrent controls | config-dep. | sequence | 12-24 GB+ | | | [T1, T2, M1] |
| FNO | 5-20M config-dep. | 64^2 -> 256^2 | 12-24 GB | | | [N1, M7] + estimate |
| latent operator | 10-30M | latent | 16-24 GB | | | [M3, N2] + estimate |
| PDE-Refiner | backbone + k passes | field/latent | 24-40 GB useful | | | [N3] + estimate |
| lithography nets | tens of M | 512-1024^2+ | 24-80 GB | | | [L1, L2, L7, L8] + estimate |
| latent diffusion / DiT | tens-100M+ | latent/high-res | A100/H100 class | | | [G6, G7] + estimate |

## Sizing principle

The 64^2 POC is deliberately sized for 12-24 GB consumer GPUs so that multi-seed
ablations are affordable. Cheap seeds are worth more than one large model,
because almost every claim in this project is a comparison. [ENG; C2, N1, T3]

Higher compute is justified only when it buys a **measured capability**: longer
`H_sci`, better parameter/OOD generalisation, better resolution transfer,
calibrated uncertainty or better proposal success. Not because a model family is
fashionable. [ENG; M7, N3, L3]

## Distributed training

DDP only when spatial resolution, ensemble throughput or model size justifies it.
64^2 sweeps usually benefit more from independent single-GPU jobs than from
multi-GPU parallelism of a single job. Respect implementation-specific
limitations of complex-valued/operator layers, and pin the benchmark repository
commit. [ENG; L1, L2, L3]
