# swm.training

## Reproducibility is a hard requirement, not a nicety

Every run records: seed, git SHA, dirty-tree flag, resolved config, package
versions, GPU model and driver, manifest hash, preprocessing version and
checkpoint hash. [ENG; H.3]

**>=3 seeds** for any architecture or ablation claim, reported as mean +/- std.
Almost every claim in this project is a comparison, and a single run cannot
distinguish an architectural effect from seed noise. [ENG; T4]

## Starting configuration - not a claimed optimum

    optimizer: adamw          # decoupled weight decay [O1]
    lr: 3.0e-4
    weight_decay: 1.0e-2
    precision: bf16_or_fp16
    grad_clip: 1.0
    scheduler: warmup_cosine
    batch_size_64sq: 32_to_128_profiled
    max_epochs: 100_to_200_with_early_stopping

Actual batch size, learning rate and epoch count are selected by validation and
profiling in this repository. [ENG]

## Curriculum and pushforward are separate arms

The horizon curriculum (delta=1 -> mixed -> log-uniform) is an [ENG] choice
compared against uniform and direct training, not presented as established.
Pushforward exposure to model-generated states is a SEPARATE arm, not a
curriculum variant - they address different things and conflating them makes both
uninterpretable. [N4]

## Checkpoint selection

Selection by scientific criterion versus pixel-only criterion is itself an
ablation (I.5). The default is scientific, since pixel-optimal checkpoints can
diverge from physically useful ones - which is the same divergence that motivates
`H_pix` versus `H_sci`. [ENG; M1]

## Distributed training

DDP only when spatial resolution, ensemble throughput or model size justifies it.
64^2 sweeps usually benefit more from independent single-GPU jobs than from
multi-GPU parallelism of one job. [ENG; L1, L3]
