# TECHNICAL_IMPLEMENTATION.md
## Engineering specification for the Modular Scientific Perception → Forward Simulation → Proposal / Inverse Design → Forward Validation System

**Version:** 4.0 — consolidated implementation specification, 25 August 2026

> **Evidence rule.** Every factual or comparative prescription cites the evidence that motivates it. **[ENG]** marks project design choices; **[VERIFY]** marks data-dependent assumptions; **[EST]** marks resource/hyperparameter estimates. Starting hyperparameters are not represented as literature optima.

# A. System architecture

## A.1 Core principle

The **Forward Simulator is the mandatory core service**. Scientific Perception and Proposal are optional services; Forward Validation is mandatory whenever Proposal is evaluated. This mirrors forward surrogate learning in microstructure and forward-simulation/inverse-mask-optimisation in computational lithography. **[ENG; M1,M3,L1,L9]**

```text
Observation / current state
          │
          ├──────────── optional ──────────────┐
          ▼                                     │
Scientific Perception                           │
(class/risk/params/event/OOD/confidence)        │
          │                                     │
          └──────────────────┬──────────────────┘
                             ▼
                    Forward Simulator
           state + time/process + params/action
                             │
                             ▼
                    predicted consequence
                     │                 │
                     │                 ▼
                     │       Proposal / Inverse Design
                     │                 │
                     │                 ▼
                     │         candidate action/design
                     │                 │
                     └────────► Forward Validation
                                       │
                               score/refine/reject
                                       └── feedback loop
```
**[ENG; M6,L1,L9]**

## A.2 Canonical typed interfaces

The software standardises interfaces rather than domain weights so one orchestration layer can support microstructure simulation-only, perception-assisted simulation and closed-loop lithography ILT without claiming that one checkpoint solves incompatible physics. **[ENG; M1,L1,L3]**

```python
@dataclass
class ScientificBatch:
    domain: str
    x: Tensor                      # [B,T,C,H,W] or domain-specific packed state
    target: Tensor | dict | None
    history_mask: Tensor | None
    time_abs: Tensor | None
    delta: Tensor | None
    process_params: dict[str, Tensor]
    action: Tensor | dict | None
    metadata: dict
    parent_id: list[str]

@dataclass
class PerceptionOutput:
    class_logits: Tensor | None
    probabilities: Tensor | None
    params: dict[str, Tensor]
    event_logits: Tensor | None
    ood_score: Tensor | None
    embedding: Tensor | None
    confidence: dict

@dataclass
class SimulationOutput:
    field: Tensor | dict[str, Tensor]
    latent: Tensor | None
    samples: Tensor | None
    uncertainty: Tensor | dict | None
    diagnostics: dict

@dataclass
class ProposalCandidate:
    action: Tensor | dict
    target_state: Tensor | dict | None
    proposal_score: Tensor | None
    provenance: dict

@dataclass
class ValidationReport:
    metrics: dict
    physics_flags: dict
    benchmark_flags: dict
    accepted: bool
```

The separation of `SimulationOutput` and `ProposalCandidate` enforces the accepted semantic distinction: a forecast is not automatically a design proposal. **[ENG; L1,L9]**

## A.3 Runtime modes

**Mode 1 — Simulation only.** `X + conditions → ForwardSimulator → Y`; default for plane-wave, grain-growth, spinodal and dendrite propagation. **[D1,M1]**

**Mode 2 — Perception-assisted simulation.** `X → Perception → optional context/routing/OOD → ForwardSimulator`; used for parameter estimation, event state, confidence or context ablations and for lithography hotspot/risk context. **[M1,L5,L6,U2]**

**Mode 3 — Closed-loop proposal.** `goal + X → Proposer → candidate A → ForwardSimulator/trusted solver → Validator → rank/refine`; default conceptual form for ILT and later microstructure inverse search. **[L1,L9,L10,M6]**

# B. Data pipeline

## B.1 Stage-0 data/physics audit is blocking

Before training, `scripts/00_audit_raw.py` inspects every file and produces `docs/DATA_AUDIT.md` plus `data/raw_manifest.parquet`. The audit is required because the publication and deposit use different counting/packaging conventions and some parent/parameter metadata remain uncertain. **[D1,M1]**

Required fields per source file:

```text
path
sha256
container_keys
shape
dtype
min/max/mean/std/quantiles
nan_count/inf_count
adjacent_frame_MAE_distribution
duplicate_frame_hashes
paper_parent_count
deposit_shape
interpreted_parent_count
parent_id_recoverable
parameter_keys
frame_dt_if_known
boundary_condition_source
notes
```

No model result is accepted before this artifact is committed. **[ENG; D1]**

## B.2 Microstructure manifest

```text
sample_id
process
source_file
parent_id
clip_id
t_start
t_target
delta_frames
delta_physical
height
width
parameter_json
bc_type
split
fold
source_hash
```

`parent_id` is mandatory for new leakage-safe splits. If flattened grain-growth parent IDs cannot be reconstructed, use the official partition and set `parent_id_recoverable=false`; never fabricate an independent frame split. **[ENG; D1,M1]**

## B.3 Lithography manifest

```text
sample_id
source_design
spatial_block
layer_type
mask_path
target_path
aerial_path
resist_path
source_id
dose
defocus
corner
hotspot_label
split
fold
source_hash
```

LithoBench fields absent from the source remain null; LithoSim can populate richer source/process context. **[L1,L3]**

## B.4 Split rules

Microstructure: preserve official tests; group by parent simulation/seed/initial condition before creating new clips; construct parameter interpolation/extrapolation folds only when metadata/test files explicitly support them. **[D1,M1]**

Lithography: report benchmark-standard splits for comparability and add source-design/non-overlap-held-out splits for generalisation. **[ENG; L1,L6]**

Hotspot detection: retain benchmark splits for literature comparison and add a harder design/OOD probe because ICCAD-2012 alone can overstate unseen-pattern generalisation. **[L6]**

## B.5 Preprocessing

Microstructure scalar fields preserve absolute levels. **[ENG]** Default to a global affine transform such as `[0,1]→[-1,1]` only after Stage 0 verifies range and semantics; do not per-image standardise a conserved composition field. **[P1,M1]**

Boundary padding/derivative stencils are process-aware and driven by verified metadata/physics; do not use universal zero padding. **[M1,P1,P2]**

Augmentation is paired across input/target and label-aware. Rotations/reflections are used only when physical symmetry supports them; orientation/anisotropy targets transform with the field. **[M1,P3]**

Lithography preprocessing preserves geometry and benchmark coordinate conventions; cached downsampled tiers are acceptable for training but official evaluation follows benchmark resolution/protocol. **[L1,L2]**

## B.6 Sequence sampler

```yaml
history_frames: 1        # ablate 1,2,4,10
mode: random_horizon     # one_step | random_horizon | multi_horizon | whole_horizon
delta_min: 1
delta_max: 50
sampling: log_uniform_or_curriculum
```

**[ENG]** Random-horizon training supports arbitrary target-time queries; one-step training remains a baseline. The exact horizon curriculum is tuned on validation and not treated as a published optimum. **[M1,N4]**

# C. Scientific Perception module

## C.1 POC architecture

A compact residual CNN is the default because residual learning is established and hotspot CNNs have direct benchmark precedent. **[C1,L5]**

```text
(B,k,H,W)
 → Conv3×3 k→32
 → 2×ResBlock(32)
 → downsample 64
 → 2×ResBlock(64)
 → downsample 128
 → 2×ResBlock(128)
 → downsample 256
 → GAP → 256-d embedding
      ├─ class/risk head
      ├─ parameter regression head
      ├─ event head
      └─ OOD feature/scorer
```

GroupNorm is preferred as a starting normalization for small/heterogeneous batches because it does not depend on batch statistics. **[C5]**

## C.2 Outputs by domain

Microstructure outputs are created only when justified by metadata/validated derivation: process-family sanity label, physical parameters, kinetic/event labels, and OOD/confidence. **[D1,M1]**

Lithography outputs include hotspot probability and optional pattern/risk embedding. **[L5,L6]**

## C.3 Calibration and OOD

Apply temperature scaling to classification logits on validation data and report ECE/reliability. **[U2]** OOD scoring can begin with Mahalanobis/feature-distance or ensemble disagreement; no OOD method is declared adequate until deliberately shifted parameter/design sets are tested. **[ENG; U1,L6]**

The simulator consumes soft probabilities or embeddings only under explicit ablation configs; Perception is not hard-wired into `ForwardSimulator`. **[ENG; C3,U2]**

# D. Forward Simulation module

## D.1 POC — Conditional Residual U-Net (CR-UNet)

U-Net provides multi-resolution skip paths and FiLM provides efficient context modulation. **[C2,C3]**

Reference 64² architecture:

```text
Input: [B,k,H,W]
Stem: 3×3 conv → 32
Encoder: 32 → 64 → 128 → 256, 2 ResBlocks/stage
Bottleneck: 2 ResBlocks(256) + optional attention at low spatial resolution
Decoder: 256 → 128 → 64 → 32 with skip concatenation
Output: ΔX if input/output coordinates align; otherwise absolute output field
Condition: FiLM at each residual block
```

**[ENG]** Zero-initialising the final residual projection makes the initial mapping close to persistence; this is an implementation prior to be ablated, not a literature-proven optimum for this deposit. **[C2]**

## D.2 Context encoder

```python
ctx = concat(
    fourier(delta),
    fourier(time_abs) if available,
    normalized_process_scalars,
    optional_perception_probs_or_event_embedding,
)
condition = MLP(ctx)
```

FiLM produces block-wise channel modulation from this vector. **[C3]** Transformer/diffusion research models can use adaLN-style conditioning, but this is not required for the POC. **[G7]**

## D.3 Mandatory simulator baselines

1. Persistence/identity and linear extrapolation where two frames permit it. **[ENG; M1]**
2. ConvLSTM. **[T1]**
3. E3D-LSTM-compatible historical reproduction where feasible. **[T2,M1]**
4. SimVP. **[T3,T4]**
5. FNO. **[N1,M7]**
6. AE+DeepONet/FNO only after POC as the latent bridge. **[M3,N2]**

Matched manifests, input histories, target horizons, preprocessing and scientific metrics are required for architecture comparison. **[ENG; T4]**

## D.4 Process-specific constraints

Spinodal mean-conservation projection is enabled only after the audit confirms the exported field is the conserved composition variable and ground truth conserves its mean to numerical tolerance. **[VERIFY; P1,M1,D1]**

Boundary conditions are enforced architecturally where verified. Other physics losses are optional ablations and are never switched on merely because the source data came from a PDE solver. **[ENG; M1,P1,P2,P3]**

## D.5 Long-horizon modes

```text
recursive_one_step
pushforward_dense
arbitrary_horizon_direct
anchor_plus_short_rollout
whole_horizon_operator
refinement_rollout
```

Pushforward-style exposure is motivated by neural PDE rollout training; PDE-Refiner supplies iterative correction/UQ; MHNO supplies a whole-horizon comparator. **[N4,N3,M10]**

## D.6 Intermediate latent simulator

```text
X_history → convolutional AE → z
z + time/process/params → FNO/DeepONet/compact temporal operator → z_future
z_future → decoder → X_hat
```

This architecture is directly motivated by latent/operator microstructure work and latent PDE acceleration. **[M3,M4,N6]** Store and report AE-only reconstruction metrics as a hard representation floor. **[ENG; M3]**

## D.7 Research simulator

Candidate families: latent FNO/DeepONet, graph/GNN dynamics, physics-informed GCN-LSTM, MHNO and PDE-Refiner-style correction. **[N1,N2,M5,M9,M10,N3]** Full latent diffusion is secondary and only activated after data demonstrate unresolved conditional multimodality. **[ENG; G6,N3]**

# E. Proposal / Inverse Design module

## E.1 Lithography POC proposer

Implement target→mask with a U-Net/Neural-ILT-style proposal network; every candidate passes through the official/trusted lithography simulator and is scored under print/process-window objectives. **[C2,L1,L9,L10]**

```text
target layout
   → proposal network
   → candidate mask
   → lithography simulator
   → nominal / process-corner resist
   → L2/PVB/EPE/manufacturability/runtime metrics
   → optional differentiable refinement
   → accepted/ranked proposal
```

Mask similarity alone cannot define success because the mask is an intermediate design whose printed consequence is the physical/manufacturing objective. **[ENG; L1,L9]**

## E.2 Microstructure proposal — staged research feature

First supported form:

```text
current state + target descriptors
  → optimizer/proposer over verified controllable p
  → ForwardSimulator(X,p,Δt)
  → descriptor + constraint objective
  → candidate p*
  → trusted numerical re-simulation where feasible
```

This is consistent with latent/operator surrogate and inverse-optimisation literature but remains **[SPEC]** for the Mendeley corpus until controllable parameter metadata and forward OOD validity are confirmed. **[M3,M6,M8,N6,D1]**

Do not label a free-form “future image generator” as inverse design unless its output maps to an interpretable action/design/process space; otherwise it is a candidate target-state generator and must be described as such. **[ENG; L9,M6]**

## E.3 Research proposer

Compare: differentiable optimisation through the world model, amortised inverse networks, cVAE/latent proposal, diffusion proposal, and sampling+ranking. **[N6,G2,G6,L9]** Any generative proposal model is downstream of a validator capable of rejecting physically invalid or OOD candidates. **[ENG; M6,L9]**

# F. Forward Validation module

## F.1 Interface

```python
class ScientificValidator(Protocol):
    def frame_metrics(self, pred, truth, meta) -> dict: ...
    def trajectory_metrics(self, pred_seq, truth_seq, meta) -> dict: ...
    def physics_checks(self, pred, meta) -> dict: ...
    def proposal_score(self, candidate, sim_output, goal, meta) -> dict: ...
```

The registry is domain-specific because physical correctness differs by process. **[ENG; M1,L1]**

## F.2 Microstructure validators

`PlaneWaveValidator`: pixel/SSIM plus analytic amplitude/phase/frequency/decay fits when parameter truth is available. **[M1,E1]**

`GrainGrowthValidator`: grain count/area/size distributions, coarsening behavior, robust topology/event diagnostics, pixel/SSIM/spectral curves. **[M1,P2,E1]**

`SpinodalValidator`: mean-composition drift, structure factor/two-point correlation, interface/particle/morphology descriptors, pixel/SSIM. **[P1,M1,E1]**

`DendriteValidator`: branch/tip/morphology descriptors and performance stratified by verified `K`/OOD regime; do not claim complete thermodynamic validity from the phase field if temperature is unobserved. **[M1,P3,D1]**

## F.3 Lithography validators

Use official LithoBench/LithoSim definitions/harness whenever available rather than silently reimplementing incompatible metrics. **[L1,L2,L3]** Hotspot Perception reports detection/recall, false alarms/cost-sensitive curves and PR-oriented metrics with the ICCAD benchmark limitation documented. **[L5,L6]**

## F.4 Dual horizons

```python
H_pix = max(h for h in horizons if pixel_metric(h) <= eps_pix)
H_sci = max(h for h in horizons if scientific_distance(h) <= eps_sci)
```

Thresholds are preregistered before final test evaluation. The distinction is motivated by the source microstructure observation that long-time statistics can remain useful despite degrading pixel correspondence. **[ENG; M1]**

# G. Losses

## G.1 Forward simulation

Starting deterministic objective:

\[
L=\lambda_1L_1+\lambda_gL_{grad}+\lambda_sL_{spectral}+\lambda_{phys}L_{phys}+\lambda_{aux}L_{aux}.
\]

`L1` is a standard robust pointwise baseline; gradient/spectral terms are **[ENG]** additions intended to protect interfaces/high-frequency components, motivated by scientific morphology and PDE-Refiner’s frequency analysis. **[M1,N3]** Physics terms are process-gated and ablated one at a time. **[P1,M1]**

## G.2 Perception

Classification: cross-entropy/focal loss depending on imbalance; calibration is post-hoc evaluated rather than assumed. **[L5,U2]** Parameter regression: Huber/MAE with masks for unavailable targets. **[ENG; M1]**

## G.3 Proposal

Lithography Proposal objective combines simulator-derived print/process-window terms following benchmark conventions. **[L1,L9]** Microstructure Proposal objective uses target scientific descriptors and verified constraints, with trusted-solver validation outside the learned loss where available. **[ENG; M6]**

# H. Training

## H.1 POC starting configuration

The following is a project starting point, not a claimed optimum. **[ENG; O1]**

```yaml
optimizer: adamw
lr: 3.0e-4
weight_decay: 1.0e-2
precision: bf16_or_fp16
grad_clip: 1.0
scheduler: warmup_cosine
batch_size_64sq: 32_to_128_profiled
max_epochs: 100_to_200_with_early_stopping
```

AdamW decouples weight decay from the adaptive-gradient update. **[O1]** Actual batch/LR/epoch settings are selected by validation and profiling. **[ENG]**

## H.2 Horizon curriculum

```text
phase 1: Δ=1 / short horizon
phase 2: mixed short+medium horizons
phase 3: log-uniform or balanced horizon sampling over declared training range
```

This curriculum is **[ENG]**; compare it against uniform/direct training rather than presenting it as established. Pushforward exposure is a separate arm. **[N4]**

## H.3 Reproducibility

Every run records seed, git SHA, dirty-tree flag, resolved config, package versions, GPU model/driver, manifest hash, preprocessing version and checkpoint hash. **[ENG]** Use ≥3 seeds for architecture/ablation claims where compute permits and report mean±std rather than a single lucky run. **[ENG; T4]**

## H.4 Distributed training

Use DDP only when spatial resolution, ensemble throughput or model size justifies it. 64² POC sweeps usually benefit more from independent single-GPU jobs; high-resolution lithography/operator/diffusion can require multi-GPU memory/throughput. **[ENG; L1,L3]** Respect implementation-specific limitations of complex-valued/operator layers and pin the benchmark repository commit. **[L2]**

# I. Experiments and ablations

## I.1 Core baseline table

| ID | Experiment | Purpose | Evidence |
|---|---|---|---|
| B0 | persistence + linear extrapolation | null skill | [ENG; M1] |
| B1 | ConvLSTM | recurrent baseline | [T1] |
| B2 | E3D-LSTM-compatible | historical exact-problem comparator | [T2,M1] |
| B3 | SimVP | recurrent-free control | [T3,T4] |
| B4 | CR-UNet | primary arbitrary-horizon POC | [C2,C3] |
| B5 | FNO | operator/resolution control | [N1,M7] |

## I.2 Context-value experiment

Run identical forward backbone/budget/seeds under:

1. `X + conditions`;
2. `+ oracle/ground-truth context`;
3. `+ predicted calibrated soft context`;
4. `+ shuffled context`;
5. `shared latent only`.

**[ENG]** If arm 2 does not beat arm 1 beyond seed variance, explicit semantic context cannot be justified as necessary for that forward task. Arm 4 detects regularisation/capacity confounds; arm 5 tests whether continuous learned state is sufficient. **[C3,U2]**

## I.3 Long-horizon experiment

Compare recursive, pushforward, direct-horizon, anchor-hybrid, MHNO and PDE-Refiner-style rollout. Report error-vs-horizon, `H_pix`, `H_sci`, stability class, conservation drift and wall-clock/NFE. **[N3,N4,M10]**

## I.4 History/observability

Compare `k={1,2,4,10}` per process. **[HYP]** The strongest history gain is expected for dendrite because coupled thermal dynamics can be hidden from the visible phase field; this expectation is tested, not assumed. **[M1,P3]**

## I.5 Physics ablations

- spinodal mass projection on/off **only after verification**; **[P1,M1]**
- correct BC operator versus intentionally generic padding as a diagnostic; **[M1,P1,P2]**
- pixel-only versus +gradient versus +spectral versus verified physics terms; **[M1,N3]**
- scientific selection criterion versus pixel-only checkpoint selection. **[ENG; M1]**

## I.6 Proposal experiments

Lithography: proposal-only inverse network versus simulator-refined/ranked proposal, using identical initial proposals and official print/process metrics. **[L1,L9,L10]**

Microstructure research: parameter optimisation inside validated support versus extrapolative proposal; trusted solver determines whether the surrogate is exploited. **[SPEC; M6,M8]**

# J. Repository structure

```text
scientific_world_model/
├── configs/
│   ├── data/
│   ├── perception/
│   ├── simulator/
│   ├── proposer/
│   ├── validator/
│   └── experiments/
├── data/
│   ├── raw/
│   ├── processed/
│   └── manifests/
├── src/swm/
│   ├── data/
│   │   ├── audit.py
│   │   ├── manifests.py
│   │   ├── splits.py
│   │   └── adapters/{microstructure,lithobench,lithosim,iccad}.py
│   ├── perception/
│   │   ├── resnet_small.py
│   │   ├── hotspot.py
│   │   ├── parameter_heads.py
│   │   └── calibration.py
│   ├── simulation/
│   │   ├── cr_unet.py
│   │   ├── simvp.py
│   │   ├── convlstm.py
│   │   ├── e3dlstm_adapter.py
│   │   ├── fno.py
│   │   ├── latent_operator.py
│   │   ├── graph_model.py
│   │   ├── mhno_adapter.py
│   │   ├── pde_refiner.py
│   │   └── hybrid_solver.py
│   ├── proposal/
│   │   ├── inverse_unet.py
│   │   ├── optimizer.py
│   │   ├── latent_proposer.py
│   │   └── ranking.py
│   ├── conditioning/
│   │   ├── fourier.py
│   │   ├── film.py
│   │   └── context.py
│   ├── constraints/
│   ├── validation/
│   │   ├── microstructure/
│   │   ├── lithography/
│   │   └── uncertainty.py
│   ├── losses/
│   ├── training/
│   ├── inference/
│   └── visualization/
├── scripts/
│   ├── 00_audit_raw.py
│   ├── 01_build_manifests.py
│   ├── 02_validate_data.py
│   ├── 10_train_perception.py
│   ├── 11_train_simulator.py
│   ├── 12_train_proposer.py
│   ├── 20_evaluate_simulator.py
│   ├── 21_evaluate_proposals.py
│   └── 30_run_ablation.py
├── tests/
├── experiments/
└── docs/
    ├── EXECUTIVE_PROJECT_PROPOSAL.md
    ├── MODEL_RESEARCH.md
    ├── TECHNICAL_IMPLEMENTATION.md
    ├── DATA_AUDIT.md
    └── RESULTS.md
```

The repository mirrors semantic boundaries so Proposal cannot silently bypass simulation/validation and Perception is not a mandatory dependency of Forward Simulation. **[ENG; M1,L1,L9]**

# K. Implementation stages and gates

## Stage 0 — Data and physics audit

**Objective:** establish file/field/split truth. Tasks: audit every archive; reconcile publication vs deposit counts; freeze manifests; verify BC/conservation assumptions; document unresolved metadata. **[D1,M1,L1]**

**Gate A:** no model training claim before split leakage tests, hashes and field-semantics checks pass. **[ENG]**

## Stage 1 — Core microstructure Forward Simulator POC

Implement B0–B5, scientific validators and horizon reporting. **[M1,T1,T2,T3,T4,N1]**

**Gate B:** at least one learned model must beat trivial baselines by a statistically/scientifically meaningful margin on held-out parent trajectories and preserve declared scientific trends. **[ENG; M1]**

## Stage 2 — Perception adapters

Implement microstructure parameter/event/OOD heads only where labels are verified; implement ICCAD hotspot baseline/calibration. **[M1,L5,L6,U2]**

**Gate C:** Perception must have independent scientific/operational value before it is used for routing/context. **[ENG; U2]**

## Stage 3 — Context-value integration

Run five-arm context experiment. **[ENG; C3]**

**Gate D:** explicit semantic context remains in the simulator only if gains exceed seed variance and shuffled controls reject capacity/regularisation confounds. **[ENG]**

## Stage 4 — Long-horizon and operator research

Implement direct/pushforward/anchor/FNO/MHNO/refinement modes, 64²→256² transfer and dual horizons. **[N1,N3,N4,M7,M10]**

**Gate E:** advanced model earns promotion only on a preregistered capability: `H_sci`, resolution transfer, OOD, uncertainty or efficiency. **[ENG]**

## Stage 5 — Lithography Forward Simulation

Reproduce LithoBench baseline protocol with an in-repository adapter; then test richer source/process conditioning on LithoSim if feasible. **[L1,L2,L3,L7,L8]**

**Gate F:** Forward Simulator reaches a declared benchmark margin and design/OOD generalisation standard before Proposal training. **[ENG]**

## Stage 6 — Lithography Proposal / ILT loop

Train target→mask proposer; simulate every candidate; refine/rank under official metrics. **[L1,L9,L10]**

**Gate G:** proposal success is simulator-validated improvement, not internal proposal loss. **[ENG; L1]**

## Stage 7 — Research-scale world model / uncertainty

Add latent operator, graph/GCN-LSTM, MHNO, PDE-Refiner and only then latent diffusion if justified. **[M3,M5,M9,M10,N3,G6]**

## Stage 8 — Microstructure inverse-design study

Only after verified control parameters and trusted-solver/forward-validation support. **[SPEC; D1,M6,M8]**

# L. Compute and deployment

The values below are planning estimates until profiled. **[ENG; EST]**

| Model | Approx scale | Working res | Expected tier | Notes/evidence |
|---|---:|---:|---|---|
| perception ResNet | 1–4M | 64²/256² | 8–12 GB | [C1,L5] + estimate |
| CR-UNet | 8–15M | 64² | 8–12 GB | [C2,C3] + estimate |
| SimVP | 10–20M config-dependent | 64² | 12–24 GB | [T3] + estimate |
| recurrent controls | config-dependent | sequence | 12–24 GB+ | [T1,T2,M1] |
| FNO | 5–20M config-dependent | 64²→256² | 12–24 GB | [N1,M7] + estimate |
| latent operator | 10–30M | latent | 16–24 GB | [M3,N2] + estimate |
| PDE-Refiner | backbone + k passes | field/latent | 24–40 GB useful | [N3] + estimate |
| lithography simulator nets | tens of M | 512–1024²+ | 24–80 GB | [L1,L2,L7,L8] + estimate |
| latent diffusion/DiT | tens–100M+ | latent/high-res | A100/H100 class | [G6,G7] + estimate |

Local/consumer GPU is sufficient for core 64² research in principle; high-resolution lithography and large probabilistic models may require lab/HPC resources. **[ENG; L1,L3]**

# M. Testing

## M.1 Unit tests

Test residual blocks, FiLM null-conditioning behavior, Fourier-feature shapes, padding operators, constraint projection, every loss at perfect prediction and synthetic scientific descriptors with known answers. **[ENG; C2,C3,P1]**

## M.2 Data integrity tests

- no NaN/Inf; range/semantics checks per process; **[D1]**
- split disjointness by parent/design ID; **[D1,L1]**
- manifest row/index consistency; **[ENG]**
- spinodal mean-conservation diagnostic before enabling constraint; **[P1,M1]**
- source hash stability; **[ENG]**

## M.3 Shape/smoke tests

Parameterise `B={1,7}`, history `{1,2,4,10}` and resolution `{64,128,256}` where the model claims support. Run CPU two-step train smoke, checkpoint save/reload and inference contract tests. **[ENG]**

## M.4 Long-rollout numerical tests

Run a fixed 200-step/declared-horizon stability test: finite outputs, bounded ranges where physically applicable, no exploding gradients and conservation tolerance when the verified hard constraint is active. **[ENG; P1,N3]**

## M.5 Regression tests

Golden manifest subsets store expected metric ranges rather than brittle exact GPU floats; significant behavior changes require an explicit baseline update. **[ENG]**

# N. Risk register

| Risk | Mitigation | Evidence |
|---|---|---|
| deposit/paper mismatch | audit actual archive and retain paper/deposit/actual manifests | [D1,M1] |
| temporal leakage | parent split before clips | [D1,M1] |
| missing physical metadata | mark unavailable; infer only when mathematically justified and validate | [D1,M1] |
| Perception redundancy | optional module + five-arm context ablation | [ENG; C3] |
| classifier error propagation | soft context, calibration, dropout/bypass | [C3,U2] |
| long-horizon drift | pushforward/direct/whole-horizon/refinement/hybrid tests | [N3,N4,M10] |
| physically wrong visual output | scientific validators + verified constraints + trusted simulator | [M1,L1] |
| hotspot benchmark overconfidence | OOD/design set + PR/cost-sensitive reporting | [L6] |
| Proposal exploits surrogate | trusted/alternative re-simulation + OOD rejection | [M6,L9] |
| latent decoder hides error | report reconstruction floor | [M3,M4] |
| advanced model adds compute without capability | capability-gated promotion | [ENG; T4,M7,N3] |

# O. Starter configurations

These are engineering starting points, not literature optima. **[ENG; O1]**

```yaml
# simulator_micro_crunet.yaml
model:
  name: cr_unet
  base_width: 32
  history_frames: 1
  residual_output: true
conditioning:
  delta: fourier
  absolute_time: ablate
  process_params: true_if_verified
  perception_context: false
train:
  optimizer: adamw
  lr: 3.0e-4
  weight_decay: 1.0e-2
  precision: bf16_or_fp16
  grad_clip: 1.0
loss:
  l1: 1.0
  gradient: 0.5
  spectral: 0.1
```

```yaml
# context_ablation.yaml
arms:
  - no_context
  - oracle_context
  - predicted_soft_context
  - shuffled_context
  - shared_latent_only
seeds: [11, 23, 47]
```

```yaml
# litho_closed_loop.yaml
perception:
  hotspot: optional
simulation:
  benchmark: lithobench
proposal:
  model: inverse_unet
validation:
  official_simulator: true
  metrics_from_benchmark: true
```

The exact lithography metric keys, image scales and process-corner configuration are loaded from the pinned official benchmark implementation rather than hard-coded from memory. **[L1,L2]**

# P. Evaluation artifacts

Every simulator evaluation writes:

```text
eval/<run_id>/
├── metrics_summary.json
├── predictions.parquet
├── horizon_metrics.parquet
├── scientific_metrics.parquet
├── physics_violations.parquet
├── qualitative_strips/
├── spectral_diagnostics/
├── uncertainty/
└── report.md
```

Every Proposal evaluation additionally writes candidate lineage, initial/refined proposal, simulator outputs, objective decomposition, OOD flags and rejection reasons so surrogate exploitation can be audited. **[ENG; M6,L9]**

# Q. Final engineering recommendation

Implement **one repository and one orchestration contract** around optional Perception, mandatory Forward Simulation, optional Proposal and mandatory Forward Validation for proposals. Keep domain-specific weights, validators, physical constraints and benchmark adapters. Establish the 64² microstructure simulator scientifically first; then reproduce lithography simulation; then close the Proposal loop; then scale only when advanced methods earn their compute through measurable scientific capability. **[ENG; M1,L1,M6,N3]**


# References

The same reference identifiers are used across the three project documents so that architectural, scientific and engineering claims can be traced consistently.

## Dataset and source documentation

**[D1]** Yang, K.; Cao, Y.; Zhang, Y.; Fan, S.; Tang, M.; Åberg, D.; Sadigh, B.; Zhou, F. *RNN data*. Mendeley Data, Version 1 (2021). DOI: https://doi.org/10.17632/xdnjy9p5zn.1. The project-supplied `data_description.pdf` is treated as the authoritative deposit-level description of packaged array shapes and benchmark files.

**[M1]** Yang, K. et al. (2021). “Self-supervised learning and prediction of microstructure evolution with convolutional recurrent neural networks.” *Patterns* 2(5), 100243. DOI: https://doi.org/10.1016/j.patter.2021.100243.

## Core computer-vision, temporal and conditioning methods

**[C1]** He, K.; Zhang, X.; Ren, S.; Sun, J. (2016). “Deep Residual Learning for Image Recognition.” *CVPR 2016*. DOI: https://doi.org/10.1109/CVPR.2016.90.

**[C2]** Ronneberger, O.; Fischer, P.; Brox, T. (2015). “U-Net: Convolutional Networks for Biomedical Image Segmentation.” *MICCAI 2015*. DOI: https://doi.org/10.1007/978-3-319-24574-4_28.

**[C3]** Perez, E.; Strub, F.; de Vries, H.; Dumoulin, V.; Courville, A. (2018). “FiLM: Visual Reasoning with a General Conditioning Layer.” *AAAI 2018*. DOI: https://doi.org/10.1609/aaai.v32i1.11671.

**[C4]** He, K. et al. (2022). “Masked Autoencoders Are Scalable Vision Learners.” *CVPR 2022*. DOI: https://doi.org/10.1109/CVPR52688.2022.01553.

**[C5]** Wu, Y.; He, K. (2018). “Group Normalization.” *ECCV 2018*. DOI: https://doi.org/10.1007/978-3-030-01261-8_1.

**[T1]** Shi, X. et al. (2015). “Convolutional LSTM Network: A Machine Learning Approach for Precipitation Nowcasting.” *NeurIPS 2015*.

**[T2]** Wang, Y. et al. (2019). “Eidetic 3D LSTM: A Model for Video Prediction and Beyond.” *ICLR 2019*. https://openreview.net/forum?id=B1lKS2AqtX.

**[T3]** Gao, Z.; Tan, C.; Wu, L.; Li, S. Z. (2022). “SimVP: Simpler Yet Better Video Prediction.” *CVPR 2022*. DOI: https://doi.org/10.1109/CVPR52688.2022.00320.

**[T4]** Tan, C. et al. (2023). “OpenSTL: A Comprehensive Benchmark of Spatio-Temporal Predictive Learning.” *NeurIPS 2023 Datasets and Benchmarks*. https://proceedings.neurips.cc/paper_files/paper/2023/file/dcbff44d11130e75d09d3930411c23e1-Paper-Datasets_and_Benchmarks.pdf.

**[T5]** Wang, Y.; Long, M.; Wang, J.; Gao, Z.; Yu, P. S. (2017). “PredRNN: Recurrent Neural Networks for Predictive Learning Using Spatiotemporal LSTMs.” *NeurIPS 2017*.

## Neural operators, scientific ML and physics-aware simulation

**[N1]** Li, Z. et al. (2021). “Fourier Neural Operator for Parametric Partial Differential Equations.” *ICLR 2021*. https://openreview.net/forum?id=c8P9NQVtmnO.

**[N2]** Lu, L.; Jin, P.; Pang, G.; Zhang, Z.; Karniadakis, G. E. (2021). “Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators.” *Nature Machine Intelligence* 3, 218–229. DOI: https://doi.org/10.1038/s42256-021-00302-5.

**[N3]** Lippe, P.; Veeling, B. S.; Perdikaris, P.; Turner, R. E.; Brandstetter, J. (2023). “PDE-Refiner: Achieving Accurate Long Rollouts with Neural PDE Solvers.” *NeurIPS 2023*. DOI: https://doi.org/10.52202/075280-2946.

**[N4]** Brandstetter, J.; Worrall, D.; Welling, M. (2022). “Message Passing Neural PDE Solvers.” *ICLR 2022*. https://openreview.net/forum?id=vSix3HPYKSU.

**[N5]** Raissi, M.; Perdikaris, P.; Karniadakis, G. E. (2019). “Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations.” *Journal of Computational Physics* 378, 686–707. DOI: https://doi.org/10.1016/j.jcp.2018.10.045.

**[N6]** Wu, T.; Maruyama, T.; Leskovec, J. (2022). “Learning to Accelerate Partial Differential Equations via Latent Global Evolution.” *NeurIPS 2022*. DOI: https://doi.org/10.52202/068431-0163.

## Microstructure-surrogate literature

**[M2]** Montes de Oca Zapiain, D.; Stewart, J. A.; Dingreville, R. (2021). “Accelerating phase-field-based microstructure evolution predictions via surrogate models trained by machine learning methods.” *npj Computational Materials* 7, 3. DOI: https://doi.org/10.1038/s41524-020-00471-8.

**[M3]** Oommen, V.; Shukla, K.; Goswami, S.; Dingreville, R.; Karniadakis, G. E. (2022). “Learning two-phase microstructure evolution using neural operators and autoencoder architectures.” *npj Computational Materials* 8, 190. DOI: https://doi.org/10.1038/s41524-022-00876-7.

**[M4]** Hu, C.; Martin, S.; Dingreville, R. (2022). “Accelerating phase-field predictions via recurrent neural networks learning the microstructure evolution in latent space.” *Computer Methods in Applied Mechanics and Engineering* 397, 115128. DOI: https://doi.org/10.1016/j.cma.2022.115128.

**[M5]** Fan, S.; Hitt, A. L.; Tang, M.; Sadigh, B.; Zhou, F. (2024). “Accelerate microstructure evolution simulation using graph neural networks with adaptive spatiotemporal resolution.” *Machine Learning: Science and Technology* 5, 025027. DOI: https://doi.org/10.1088/2632-2153/ad3e4b.

**[M6]** Oommen, V.; Shukla, K.; Desai, S.; Dingreville, R.; Karniadakis, G. E. (2024). “Rethinking materials simulations: Blending direct numerical simulations with neural operators.” *npj Computational Materials* 10. DOI: https://doi.org/10.1038/s41524-024-01319-1.

**[M7]** Peivaste, I.; Makradi, A.; Belouettar, S. (2025). “Teaching artificial intelligence to perform rapid, resolution-invariant grain growth modeling via Fourier Neural Operator.” *Computer Methods in Applied Mechanics and Engineering* 440, 117945. DOI: https://doi.org/10.1016/j.cma.2025.117945.

**[M8]** Gaikwad, S.; Kasilingam, T.; Ahmad, O.; Mukherjee, R.; Bhowmick, S. (2025). “Deep learning-driven prediction of microstructure evolution via latent space interpolation.” *Physical Review Materials* 9, 103804. DOI: https://doi.org/10.1103/5ngk-4v9j.

**[M9]** Razavi, H.; Moelans, N. (2026). “Physics-informed GCN-LSTM framework for long-term forecasting of 2D and 3D microstructure evolution.” *npj Computational Materials* 12, 190. DOI: https://doi.org/10.1038/s41524-026-01999-x.

**[M10]** Eshaghi, M. S.; Valizadeh, N.; Anitescu, C.; Wang, Y.; Zhuang, X.; Rabczuk, T. (2026). “Multi-head neural operator for modeling interfacial dynamics.” *International Journal of Mechanical Sciences* 317, 111363. DOI: https://doi.org/10.1016/j.ijmecsci.2026.111363.

## Phase-field and microstructure physics

**[P1]** Cahn, J. W.; Hilliard, J. E. (1958). “Free Energy of a Nonuniform System. I. Interfacial Free Energy.” *Journal of Chemical Physics* 28, 258–267. DOI: https://doi.org/10.1063/1.1744102.

**[P2]** Moelans, N.; Blanpain, B.; Wollants, P. (2008). “Quantitative analysis of grain-boundary properties in a generalized phase-field model for grain growth in anisotropic systems.” *Physical Review B* 78, 024113. DOI: https://doi.org/10.1103/PhysRevB.78.024113.

**[P3]** Kobayashi, R. (1993). “Modeling and numerical simulations of dendritic crystal growth.” *Physica D* 63, 410–423. DOI: https://doi.org/10.1016/0167-2789(93)90120-P.

## Computational lithography and hotspot detection

**[L1]** Zheng, S.; Yang, H.; Zhu, B.; Yu, B.; Wong, M. D. F. (2023). “LithoBench: Benchmarking AI Computational Lithography for Semiconductor Manufacturing.” *NeurIPS 2023 Datasets and Benchmarks*. DOI: https://doi.org/10.52202/075280-1315.

**[L2]** LithoBench official implementation. https://github.com/shelljane/lithobench. Repository used for benchmark data interfaces, simulator wrappers and evaluation conventions; pin the exact commit used in experiments.

**[L3]** He, H.; Wang, Z.; Wang, J.; Wu, T.; He, X.; Yu, B.; Yu, J.; Geng, H. (2025). “LithoSim: A Large, Holistic Lithography Simulation Benchmark for AI-Driven Semiconductor Manufacturing.” *NeurIPS 2025 Datasets and Benchmarks*. https://proceedings.neurips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html.

**[L4]** Torres, J. A. (2012). “ICCAD-2012 CAD contest in fuzzy pattern matching for physical verification and benchmark suite.” *ICCAD 2012*, 349–350. DOI: https://doi.org/10.1145/2429384.2429457.

**[L5]** Yang, H.; Su, J.; Zou, Y.; Yu, B.; Young, E. F. Y. (2017). “Layout Hotspot Detection with Feature Tensor Generation and Deep Biased Learning.” *DAC 2017*. DOI: https://doi.org/10.1145/3061639.3062264.

**[L6]** Reddy, G. R. et al. (2019). “Machine Learning-Based Hotspot Detection: Fallacies, Pitfalls and Marching Orders.” *ICCAD 2019*. DOI: https://doi.org/10.1109/ICCAD45719.2019.8942088.

**[L7]** Yang, H. et al. (2022). “Generic Lithography Modeling with Dual-band Optics-inspired Neural Networks.” *DAC 2022*, 973–978. DOI: https://doi.org/10.1145/3489517.3530589.

**[L8]** Yang, H.; Ren, H. (2023). “Enabling Scalable AI Computational Lithography with Physics-Inspired Models.” *ASP-DAC 2023*, 715–720. DOI: https://doi.org/10.1145/3566097.3568351.

**[L9]** Jiang, B. et al. (2020). “Neural-ILT: Migrating ILT to Neural Networks for Mask Printability and Complexity Co-optimization.” *ICCAD 2020*. DOI: https://doi.org/10.1145/3400302.3415670.

**[L10]** Zheng, S.; Yu, B.; Wong, M. (2023). “OpenILT: An Open Source Inverse Lithography Technique Framework.” *ASICON 2023*. Repository/paper: https://github.com/OpenOPC/OpenILT.

## Generative modelling and uncertainty

**[G1]** Kingma, D. P.; Welling, M. (2014). “Auto-Encoding Variational Bayes.” *ICLR 2014*. https://arxiv.org/abs/1312.6114.

**[G2]** Sohn, K.; Lee, H.; Yan, X. (2015). “Learning Structured Output Representation using Deep Conditional Generative Models.” *NeurIPS 2015*.

**[G3]** Goodfellow, I. et al. (2014). “Generative Adversarial Nets.” *NeurIPS 2014*.

**[G4]** Isola, P.; Zhu, J.-Y.; Zhou, T.; Efros, A. A. (2017). “Image-to-Image Translation with Conditional Adversarial Networks.” *CVPR 2017*. DOI: https://doi.org/10.1109/CVPR.2017.632.

**[G5]** Ho, J.; Jain, A.; Abbeel, P. (2020). “Denoising Diffusion Probabilistic Models.” *NeurIPS 2020*.

**[G6]** Rombach, R. et al. (2022). “High-Resolution Image Synthesis with Latent Diffusion Models.” *CVPR 2022*. DOI: https://doi.org/10.1109/CVPR52688.2022.01042.

**[G7]** Peebles, W.; Xie, S. (2023). “Scalable Diffusion Models with Transformers.” *ICCV 2023*. DOI: https://doi.org/10.1109/ICCV51070.2023.00387.

**[U1]** Lakshminarayanan, B.; Pritzel, A.; Blundell, C. (2017). “Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles.” *NeurIPS 2017*.

**[U2]** Guo, C.; Pleiss, G.; Sun, Y.; Weinberger, K. Q. (2017). “On Calibration of Modern Neural Networks.” *ICML 2017*.

**[U3]** Gal, Y.; Ghahramani, Z. (2016). “Dropout as a Bayesian Approximation: Representing Model Uncertainty in Deep Learning.” *ICML 2016*.

## Metrics and optimization

**[E1]** Wang, Z.; Bovik, A. C.; Sheikh, H. R.; Simoncelli, E. P. (2004). “Image Quality Assessment: From Error Visibility to Structural Similarity.” *IEEE Transactions on Image Processing* 13(4), 600–612. DOI: https://doi.org/10.1109/TIP.2003.819861.

**[E2]** Heusel, M. et al. (2017). “GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium.” *NeurIPS 2017* (introduces FID).

**[E3]** Zhang, R. et al. (2018). “The Unreasonable Effectiveness of Deep Features as a Perceptual Metric.” *CVPR 2018* (LPIPS). DOI: https://doi.org/10.1109/CVPR.2018.00068.

**[O1]** Loshchilov, I.; Hutter, F. (2019). “Decoupled Weight Decay Regularization.” *ICLR 2019*. https://openreview.net/forum?id=Bkg6RiCqY7.
