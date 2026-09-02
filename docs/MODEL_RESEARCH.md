# MODEL_RESEARCH.md
## Scientific Perception → Forward Simulation → Proposal / Inverse Design → Forward Validation

**Version:** 4.0 — complete consolidated literature investigation and architectural synthesis, 25 August 2026

> **Evidence discipline.** Every substantive empirical, dataset, architecture, benchmark or physics statement is accompanied by references. **[DOC]** = documented dataset/benchmark fact; **[PUB]** = published result; **[ENG]** = evidence-informed engineering recommendation; **[THEORY]** = established theoretical reasoning; **[HYP]** = preregistered project hypothesis; **[SPEC]** = research direction not yet supported by this project’s data; **[VERIFY]** = must be resolved by direct data inspection or experiment.

# 1. Research objective and accepted framing

The objective is to develop a **modular scientific world-model system** that can: (1) optionally perceive/characterise an observed scientific state, (2) simulate physical consequences under time/process conditions, (3) propose target-directed designs/actions/conditions, and (4) validate those proposals by learned or trusted forward physics. This system-level architecture synthesises established surrogate-evolution work in microstructure modelling with the explicit forward-simulation/inverse-mask-optimisation decomposition used in computational lithography. **[ENG; M1,M3,M6,L1,L9,L10]**

The project is therefore **not** framed as “classification + artistic image generation.” A future-state forecast is a **Forward Simulation** problem; a generated mask, process setting or target-directed intervention is a **Proposal / Inverse Design** problem. Forward Validation is mandatory whenever Proposal is active, because the scientific objective is the physical consequence of the proposal rather than its visual realism. **[ENG; L1,L9,M6]**

# 2. Formal decomposition

## 2.1 Scientific Perception — optional

\[
S=P_\psi(X_{t-k:t},m),
\]

where `S` can include class probabilities, hotspot risk, physical-parameter estimates, event/kinetic state, calibrated confidence, an OOD score and/or a learned embedding. Residual CNNs provide a robust compact baseline, while temperature scaling is a standard post-hoc calibration method for classification confidence. **[C1,U2]**

**[ENG]** Perception is not assumed to improve a forward simulator. In microstructure propagation the process is often known externally; if a semantic label is deterministically recoverable from the same field already encoded by the simulator, it may be informationally redundant. The correct experiment is incremental-value testing, not architectural faith. **[M1,C3]**

## 2.2 Forward Simulation — core

\[
\hat Y=F_\theta(X_{t-k:t},\tau,p,S,A),
\]

where `τ` is elapsed/target time or another process coordinate, `p` contains physical/process parameters, `S` is optional inferred context and `A` is an optional proposed action. Neural operators explicitly learn function-to-function mappings, and both phase-field surrogate studies and computational-lithography models provide domain-specific examples of learned forward operators. **[N1,N2,M1,M3,M7,L1,L3,L7,L8]**

Microstructure:
\[
F_{micro}(X_{t-k:t},\Delta t,p)\rightarrow \hat X_{t+\Delta t}.
\]
**[D1,M1]**

Lithography:
\[
F_{litho}(M,\text{source},\text{focus},\text{dose},\text{corner})\rightarrow (I_{aerial},Z_{resist}).
\]
**[L1,L3]**

## 2.3 Proposal / Inverse Design — target-directed

\[
A^*=G_\phi(X,Y_{goal},c),
\quad\text{or}\quad
A^*=\arg\min_A\mathcal J(F(X,A),Y_{goal})+\lambda\mathcal R(A).
\]

Lithography ILT is a mature example: target print → candidate mask → simulation → print/process-window objective. **[L1,L9,L10]** Microstructure inverse design is plausible through latent/operator surrogates, but the current Mendeley corpus is principally forward trajectory data rather than a broad action-labelled inverse-design dataset. **[M3,M6,M8,D1]**

## 2.4 Forward Validation — closes the loop

\[
V(A)=\mathcal M(F(X,A),Y_{goal},\text{invariants},\text{trusted physics}).
\]

Hybrid numerical/learned microstructure simulation provides precedent for combining fast learned operators with direct numerical simulation, while lithography frameworks already provide simulator-in-loop validation. **[M6,L1,L2,L9]**

# 3. Dataset investigation

## 3.1 Mendeley “RNN data”

**[DOC]** The Mendeley deposit `10.17632/xdnjy9p5zn.1` is the companion dataset to Yang et al. and contains data for plane-wave propagation, grain growth, spinodal decomposition and dendritic growth together with a `data_description.pdf`. **[D1,M1]**

### 3.1.1 Deposit-level packaged data

The project-supplied deposit description reports the following array/protocol facts; they are the engineering starting point and must be rechecked against the actual downloaded archive before training. **[D1]**

| Process | Deposit-level packaged information | Natural project role | Evidence |
|---|---|---|---|
| Plane wave | train `(240,200,64,64)`, valid `(30,200,64,64)`, test GT `(100,200,64,64)`; staggered 20-frame clips; 10 input + 50 output prediction clips | Forward Simulation; optional parameter inference | [D1] |
| Grain growth | flattened `train_hybrid_thin.npz` `(30400,1,64,64)` built from 20-frame clips; 380 validation clips; test `(1000,200,64,64)`; 256² test `(100,200,256,256)` | long-horizon Forward Simulation; resolution transfer; topology metrics | [D1] |
| Spinodal | train `(640,100,64,64)`, valid `(159,100,64,64)`; 1-input→200 and 10-input→200 tests; artificial initial states; 256² tests | conserved-field Forward Simulation; operator/constraint study | [D1] |
| Dendrite | train `(940,100,64,64)`, valid `(60,100,64,64)`; 10-input→50 construction; dedicated `K`-range tests | partially observed Forward Simulation; history/OOD/parameter study | [D1] |

The source paper reports parent-simulation counts/protocols that do not always numerically match deposited sequence/clip counts. **[VERIFY]** The project must not silently substitute one counting concept for another; `DATA_AUDIT.md` must keep `paper_parent_count`, `deposit_array_shape`, `interpreted_parent_count`, `window_length`, `parent_id_recoverable` and `actual_file_hash` separately. **[D1,M1]**

### 3.1.2 Physics and observability

The source study models grain growth with multiple order parameters and periodic boundaries, spinodal decomposition with conserved Cahn–Hilliard-type dynamics, and dendritic growth with coupled phase-field and thermal dynamics. **[M1,P1,P2,P3]** The stored/visible state can therefore be incomplete for dendrites, and 64² grain-growth fields are a coarse representation of a higher-resolution phase-field evolution. **[M1]**

**[HYP]** Multi-frame history will add the largest marginal value for partially observed dynamics such as dendrite growth; this must be tested with `k∈{1,2,4,10}` rather than assumed. **[M1,P3]**

### 3.1.3 Leakage and split integrity

Staggered windows overlap and adjacent physical frames are autocorrelated. **[ENG]** Random frame/clip splitting would permit near-identical states from one physical evolution to cross train/test boundaries, so parent simulation/seed/initial condition must be grouped before clip construction. **[D1,M1]** For grain-growth flattened storage, if the parent mapping cannot be recovered, the official partition should be retained and the limitation reported. **[VERIFY; D1]**

### 3.1.4 Normalisation and augmentation

Because absolute field values can encode physical quantities such as composition, per-image standardisation can destroy meaningful information. **[ENG]** A global documented range transform is the default, with train-set-only statistics used only where the field semantics justify them. **[P1,M1]** Rotations/reflections are allowed only when the governing symmetry and associated labels transform consistently; orientation-sensitive dendrite labels must rotate with the field. **[M1,P3]**

Boundary handling is part of the physics. Grain-growth periodicity and spinodal no-flux/conserved behavior motivate process-specific padding/derivative operators rather than global zero padding, subject to Stage-0 verification on the deposited arrays. **[M1,P1,P2]**

## 3.2 LithoBench

**[DOC]** LithoBench is a NeurIPS 2023 benchmark for deep-learning-based lithography simulation and mask optimisation with more than 120k circuit layout tiles. **[L1]** The official implementation supplies model/data interfaces and lithography-simulation wrappers; the exact commit must be pinned for reproducibility. **[L2]**

The benchmark’s task decomposition naturally maps to the accepted architecture: mask→aerial/resist is Forward Simulation; target→mask is Proposal/Inverse Design; the simulator and benchmark metrics provide Forward Validation. **[ENG; L1,L2,L9]**

Random tile splits provide benchmark comparability, but generalisation claims should also consider design-level/non-overlap splits because spatially related tiles can be unusually similar. **[ENG; L1]**

## 3.3 LithoSim

**[DOC]** LithoSim (NeurIPS 2025) contains more than four million high-resolution input-output pairs and explicitly incorporates optical-source, mask-topology/OPC and fab-realistic process-window variation. **[L3]** It is therefore a stronger research-scale benchmark for conditional Forward Simulation under source/dose/defocus variation than a fixed-condition study alone. **[ENG; L3]**

## 3.4 ICCAD hotspot detection

ICCAD-style hotspot data represent a separate Perception problem rather than a LithoBench label. **[L4,L5]** The hotspot literature uses deep classification and biased/cost-sensitive decision strategies, while Reddy et al. show that ICCAD-2012 can overstate generalisation to harder unseen patterns. **[L5,L6]** **[ENG]** Report recall/detection, false-alarm counts/rates, PR-oriented or cost-sensitive operating points and an OOD/design-held-out probe; raw accuracy is insufficient under severe imbalance. **[L5,L6]**

# 4. Scientific Perception literature

## 4.1 CNN/residual encoders

ResNet introduced identity-skip residual learning as a robust way to optimise deep convolutional feature extractors. **[C1]** **[ENG]** For 64² single-channel scientific fields, a compact residual CNN trained on domain data is a better first experiment than an ImageNet-scale classifier because the task is small and texture/field-driven; this is an engineering prior, not a published benchmark result on this exact deposit. **[C1,M1]**

## 4.2 Self-supervised perception

Masked autoencoding is an established self-supervised image-representation method. **[C4]** **[ENG]** It belongs in the research track for larger unlabeled scientific corpora or low-label auxiliary tasks, but it is not a prerequisite for the 64² POC because patch masking may discard thin interfaces and its benefit must be measured. **[C4,M1]**

## 4.3 Graph representations

Graph-based microstructure surrogates with adaptive spatiotemporal resolution demonstrate that topological/grain-network representations can outperform purely raster-centric representations for appropriate microstructure tasks. **[M5]** **[ENG]** Graph perception/event features are therefore a research branch for topology-aware reasoning, not a mandatory front end for all images. **[M5]**

# 5. Forward-Simulation architecture literature

## 5.1 Convolutional recurrence

ConvLSTM replaces dense recurrent transitions with convolutions, preserving spatial structure through time. **[T1]** E3D-LSTM introduces eidetic memory and 3D convolutional structure, and Yang et al. use convolutional recurrent modelling on the source microstructure problem. **[T2,M1]** These models are mandatory historical baselines because they test the original inductive bias rather than because recurrence is assumed optimal. **[ENG; M1,T1,T2]**

## 5.2 Recurrent-free spatiotemporal prediction

SimVP uses an encoder–translator–decoder design without recurrent state. **[T3]** OpenSTL systematically compares recurrent and recurrent-free spatiotemporal predictive models and reports a favorable efficiency/performance balance for recurrent-free approaches across its benchmark suite. **[T4]** **[ENG]** This makes recurrence an empirical question for microstructure rather than an architectural default. **[T4,M1]**

## 5.3 Conditional residual U-Net

U-Net’s skip connections preserve multi-resolution local detail while FiLM provides feature-wise conditioning by scalar/vector context. **[C2,C3]** **[ENG]** A residual field predictor `X_hat = X_current + ΔX` is a strong POC for coordinate-aligned scientific evolution because near-term states often share large low-frequency structure; the exact benefit must be measured against direct absolute prediction and persistence. **[C2,M1]**

## 5.4 Neural operators

FNO learns mappings between functions using Fourier-domain integral-operator parameterisation, while DeepONet learns nonlinear operators through branch/trunk networks. **[N1,N2]** Autoencoder+operator microstructure work, resolution-invariant grain-growth FNO results and whole-horizon MHNO results directly support operator models as major research comparators. **[M3,M7,M10]**

**[ENG]** Operators are especially attractive for the accepted Forward-Simulation abstraction because they naturally condition on fields/parameters and offer paths to resolution/time generalisation, but their value relative to CR-UNet at 64² must be established experimentally. **[N1,M7]**

## 5.5 Latent dynamics

Latent-space microstructure evolution has been demonstrated with recurrent models and neural operators, while LE-PDE shows latent global evolution can accelerate both forward PDE simulation and inverse optimisation in other PDE systems. **[M3,M4,N6]** The reconstruction floor of the encoder/decoder must be reported separately; a latent model cannot be credited for errors that already exist before dynamics. **[ENG; M3,M4]**

## 5.6 Graph and hybrid simulators

Adaptive graph microstructure surrogates and physics-informed GCN-LSTM models show that graph/latent approaches remain scientifically competitive, including in long-horizon and 3D settings. **[M5,M9]** Hybrid numerical/neural-operator work explicitly combines learned and direct simulation. **[M6]** **[ENG]** These methods are strongest when topology, adaptive resolution or trusted-solver re-anchoring is central to the research question. **[M5,M6,M9]**

# 6. Proposal / inverse-design literature

## 6.1 Lithography proposal

LithoBench evaluates mask optimisation alongside simulation, while Neural-ILT and OpenILT provide direct inverse-lithography workflows. **[L1,L9,L10]** **[ENG]** The candidate mask is an intermediate action, so Proposal quality must be measured after simulation through print/process objectives rather than by mask-image similarity alone. **[L1,L9]**

## 6.2 Microstructure proposal

Autoencoder/operator and latent-interpolation work explicitly motivates accelerated parameter studies, interpolation and materials-design workflows. **[M3,M8,N6]** However, the Mendeley corpus does not itself constitute a comprehensive action-labelled process-design dataset. **[D1]** **[SPEC]** A first inverse-design study should therefore optimise only verified controllable parameters or initial-condition variables through a validated world model and then use trusted simulation for confirmation. **[M3,M6,M8]**

## 6.3 Generative models as proposal mechanisms

VAEs and cVAEs provide stochastic latent representations; the 2025 spinodal study specifically demonstrates CVAE-based latent interpolation across composition/time. **[G1,G2,M8]** GANs and pix2pix are established generative/image-to-image approaches, but adversarial realism is not a scientific validity criterion. **[G3,G4]** Diffusion and latent diffusion provide flexible multimodal sampling, while DiT supplies a scalable transformer diffusion backbone. **[G5,G6,G7]** **[ENG]** Use these as Proposal/uncertainty tools only after forward validation is credible; a powerful generator without a trustworthy validator can optimise surrogate loopholes. **[L9,M6]**

# 7. Forward Validation and physics

## 7.1 Microstructure constraints

Cahn–Hilliard dynamics conserve the spatial integral/mean of composition under suitable closed/no-flux conditions, making mean-composition drift a principled spinodal diagnostic if the deposited field is confirmed to represent the conserved composition. **[P1,M1]** **[VERIFY]** An exact zero-mean residual projection must only be enabled after Stage 0 confirms field semantics and numerical conservation in ground truth. **[D1,M1]**

Grain growth and dendrite physics differ in boundary conditions and observed variables; therefore a universal PDE residual or universal padding mode is not scientifically justified. **[M1,P2,P3]** **[ENG]** Exact constraints are preferred when verified; soft physics losses are ablated independently and can be rejected if they hurt relevant scientific behavior. **[P1,M1]**

## 7.2 Lithography validation

Lithography is especially suitable for closed-loop validation because benchmark/tooling provides forward lithography simulation and process-aware mask-optimisation metrics. **[L1,L2,L9]** **[ENG]** Every learned mask proposal should be re-simulated with the trusted benchmark/reference simulator before being accepted or ranked. **[L1,L9]**

## 7.3 Hybrid validation

Hybrid direct-numerical-simulation/neural-operator work motivates periodic or terminal trusted-solver re-anchoring when a learned surrogate is used for fast exploration. **[M6]** **[ENG]** This is also the main mitigation against inverse-design “surrogate exploitation,” where an optimiser discovers actions that fool the learned forward model but not the real physics. **[M6,L9]**

# 8. Conditioning architecture

Time/process variables should be represented explicitly rather than inferred unnecessarily from pixels. **[ENG; C3,M1,L3]** A POC conditioning vector can concatenate Fourier/sinusoidal features of `Δt`/absolute time, normalized physical/process scalars, optional event embeddings and optional soft Perception probabilities, then inject the result using FiLM. **[C3]**

**[ENG]** Cross-attention is not the default for a handful of scalars because FiLM is cheaper and directly designed for feature-wise conditioning; cross-attention becomes appropriate when conditioning is itself a sequence/spatial map. **[C3]** Spatially localized events should be supplied as spatial masks/features rather than only global FiLM vectors. **[ENG; C3]**

# 9. Long-horizon simulation

Autoregressive rollout introduces distribution shift because the model is eventually conditioned on its own imperfect outputs. **[N4,N3]** Compare six modes: recursive one-step, pushforward-trained dense rollout, direct arbitrary-horizon prediction, anchor + short rollout, whole-horizon operator and refinement rollout. **[ENG; N3,N4,M10]**

PDE-Refiner’s analysis identifies neglected non-dominant/high-frequency components as a major long-rollout failure mode and introduces multistep refinement with uncertainty estimation. **[N3]** MHNO introduces time-specific projection heads and explicit temporal connections that predict the full time evolution in one forward pass on phase-field problems. **[M10]** These provide two distinct research responses to error accumulation: iterative correction versus simultaneous horizon prediction. **[ENG; N3,M10]**

A semigroup-consistency diagnostic should compare `F(F(X,t1),t2)` with `F(X,t1+t2)` when the observed state is expected to be Markov-sufficient. **[ENG; N1,M1]** Failure of this diagnostic can indicate model inconsistency or hidden/unobserved state rather than merely pixel error. **[HYP; M1,P3]**

# 10. Uncertainty

Deep ensembles are a strong practical epistemic-uncertainty baseline; MC dropout provides a lower-cost approximate Bayesian baseline; classification probabilities should be calibrated rather than treated as probabilities by default. **[U1,U3,U2]**

The microstructure source work documents topological/bifurcation-driven divergence, while PDE-Refiner explicitly estimates predictive uncertainty. **[M1,N3]** **[ENG]** Report ensembles of trajectories and distributions of scientific descriptors, not only per-pixel variance. For lithography, uncertainty should include process-corner/source/dose/focus sensitivity and proposal robustness. **[L1,L3,U1]**

# 11. Evaluation methodology

## 11.1 Perception

Microstructure auxiliary perception: balanced accuracy, per-class F1, parameter MAE/R², ECE/reliability and OOD AUROC where labels are defensible. **[U2]** Hotspot Perception: detection/recall, false alarms, PR-oriented/cost-sensitive operating curves and OOD/design generalisation. **[L5,L6]**

## 11.2 Forward Simulation

Pixel/structural metrics include MAE, RMSE, PSNR and SSIM; persistence and linear extrapolation must be reported so highly correlated short horizons do not masquerade as model skill. **[E1,M1]**

Scientific metrics are process-specific. Grain growth: grain count, area/size distribution, coarsening trends and robust topological/event diagnostics. Spinodal: mean-composition drift, structure factor/two-point correlation and morphology/particle/interface statistics. Dendrite: robust branch/tip/morphology descriptors and performance stratified by verified parameter/OOD range. Plane wave: analytic phase/amplitude/frequency/decay error where parameters can be recovered. **[M1,P1,P2,P3]**

Lithography simulation should use the official benchmark’s aerial/resist and print-agreement definitions; Proposal should use mask-optimisation/manufacturing metrics such as L2, PVB and EPE where provided by the benchmark. **[L1,L2,L3]**

## 11.3 Pixel versus scientific horizon

**[ENG]** Define `H_pix(ε)` as the largest horizon where pixel/structural error remains below a preregistered tolerance and `H_sci(δ)` as the largest horizon where scientific descriptors/invariants remain within a preregistered tolerance. Yang et al. motivate this split by showing that long-time statistics can remain useful even after exact image correspondence degrades. **[M1]**

## 11.4 Generic perceptual metrics

FID and LPIPS were defined using natural-image feature/perceptual spaces. **[E2,E3]** **[ENG]** They have no automatic scientific validity on scalar phase fields or binary masks and should not determine model selection; if used, label them supplementary. **[E2,E3]**

# 12. Model-family comparison matrix

| Family | Perception | Forward Simulation | Proposal | Long-horizon role | POC fit | Research fit | Evidence |
|---|---:|---:|---:|---|---:|---:|---|
| Small ResNet | ★★★ | ★ | ★ | n/a | ★★★ | ★★ | [C1,L5] |
| ConvLSTM | ★ | ★★★ | ✗ | recurrent baseline | ★★★ baseline | ★★ | [T1] |
| E3D-LSTM | ★ | ★★★ | ✗ | historical exact-dataset comparator | ★★ baseline | ★★ | [T2,M1] |
| SimVP | ✗ | ★★★ | ✗ | recurrent-free baseline | ★★★ | ★★ | [T3,T4] |
| CR-UNet + FiLM | ★★ shared features | ★★★ | ★★ inverse-U-Net variant | arbitrary-horizon candidate | ★★★ | ★★ | [C2,C3] |
| FNO | ✗ | ★★★ | via optimization | resolution/operator comparator | ★★ | ★★★ | [N1,M7] |
| AE + DeepONet/FNO | ★★ | ★★★ | latent optimization | cheap latent rollout | ★★ | ★★★ | [M3,N2] |
| Graph/GNN surrogate | ★★ | ★★★ | ★★ | topology/adaptive resolution | ★ | ★★★ | [M5,M9] |
| MHNO | ✗ | ★★★ | ✗ | full trajectory one-pass | ★ | ★★★ | [M10] |
| PDE-Refiner | ✗ | ★★★ refinement | ★★ sampling/refine | long-rollout correction/UQ | ★ | ★★★ | [N3] |
| cVAE latent | ★★ | ★★ | ★★ | stochastic latent/interpolation | ★★ | ★★ | [G2,M8] |
| GAN/pix2pix | ★ | ★★ | ★★ | perceptual sharpening | ★ ablation | ★ | [G3,G4] |
| Latent diffusion/DiT | ★★ | ★★ stochastic | ★★★ | multimodal proposal/UQ | ✗ | ★★★ | [G5,G6,G7] |
| Trusted numerical simulator | n/a | reference | validation/optimizer | ground-truth re-anchor | domain-dependent | ★★★★ | [M6,L1,L2] |

**[ENG]** The defensible architecture strategy is a ladder rather than a fashionable winner: POC CR-UNet/SimVP/recurrent/FNO comparison → latent operator → graph/whole-horizon/refinement → stochastic Proposal only when forward validity and conditional multimodality justify it. **[T4,N1,N3,M5,M10]**

# 13. Compute and scaling interpretation

Resource figures below are **project estimates until profiled**, not paper claims. **[ENG; C2,T3,N1,M3,L1]**

| Model | Approximate project scale | Resolution | Expected hardware tier | Primary role | Evidence/status |
|---|---:|---:|---|---|---|
| Small perception ResNet | ~1–4M | 64²/256² | 8–12 GB | state/hotspot baseline | [C1,L5]; estimate |
| CR-UNet | ~8–15M | 64² | 8–12 GB | POC simulator | [C2,C3]; estimate |
| SimVP | ~10–20M config-dependent | 64² | 12–24 GB | recurrent-free control | [T3]; estimate |
| ConvLSTM/E3D-LSTM | config-dependent | sequences | 12–24 GB+ | historical control | [T1,T2,M1] |
| FNO2d | ~5–20M config-dependent | 64²→256² | 12–24 GB | operator/resolution | [N1,M7]; estimate |
| AE+operator | ~10–30M | latent | 16–24 GB | intermediate world model | [M3,N2]; estimate |
| GNN/GCN-LSTM | graph-dependent | 2D/3D graph | lab/HPC varies | topology/3D | [M5,M9] |
| PDE-Refiner | backbone + refinement calls | field/latent | 24–40 GB useful | rollout/UQ | [N3]; estimate |
| MHNO | config-dependent | field + horizon heads | lab GPU | whole-horizon | [M10] |
| Litho operator/U-Net | tens of M, activation-heavy | 512–1024²+ | 24–80 GB | litho simulation | [L1,L7,L8]; estimate |
| Latent diffusion/DiT | tens–100M+ | latent/high-res | A100/H100 desirable | multimodal proposal | [G6,G7]; estimate |

**[ENG]** Multi-GPU compute earns promotion only for a measured capability—resolution, ensemble throughput, scientific horizon, OOD generalisation or proposal quality—not because a model family is fashionable. **[M7,N3,L3]**

# 14. Final architecture recommendations

## 14.1 Architecture A — POC modular world-model loop

**Forward Simulator:** CR-UNet, widths approximately `32→64→128→256`, skip connections, GroupNorm/SiLU, optional low-resolution attention, residual output where coordinates align. **[ENG; C2,C5]**

**Conditioning:** Fourier/sinusoidal `Δt` and optional absolute `t`, known physical/process scalars, and optional Perception output → MLP → FiLM at residual blocks. **[ENG; C3]**

**Perception:** compact ResNet-like encoder/head only where outputs have independent scientific meaning. Hotspot/classification probabilities are calibrated before downstream use. **[C1,U2,L5]**

**Mandatory controls:** persistence, linear extrapolation, ConvLSTM, E3D-LSTM-compatible historical reproduction, SimVP and FNO. **[M1,T1,T2,T3,T4,N1]**

**Physics:** hard constraints only after direct verification; scientific metrics are first-class. **[P1,M1]**

## 14.2 Intermediate — Latent Neural Operator World Model

Convolutional autoencoder → latent FNO/DeepONet/compact temporal model → decoder. Report reconstruction error separately, then test 64²→256² transfer, arbitrary target time and latent-space long-rollout cost. **[M3,M4,M7,N1,N2]**

## 14.3 Architecture B — Scientific World Model + Inverse Design

Domain/self-supervised encoder → latent neural operator / graph model / MHNO comparator → PDE-Refiner-style correction or calibrated stochastic residual → Proposal module → trusted or learned Forward Validation. **[C4,M5,M9,M10,N3,M6]**

For lithography, this architecture includes source/dose/focus-aware Forward Simulation and target-to-mask Proposal. **[L3,L9]** For microstructure, a Proposal module is restricted to verified controllable variables until a broader action-labelled dataset/trusted validation path exists. **[D1,M6,M8]**

# 15. Decisive ablations / preregistered hypotheses

**H1 — Perception context is optional.** Compare `X+conditions`, `+oracle context`, `+predicted soft context`, `+shuffled context`, and `shared latent only`. If oracle does not beat no-context beyond seed variance, explicit semantics leave the simulator critical path. **[HYP; C3,U2,M1]**

**H2 — Direct/whole-horizon models reduce accumulation for sparse long horizons.** Compare recursive, pushforward, direct-horizon, anchor hybrid and MHNO on both `H_pix` and `H_sci`. **[HYP; N3,N4,M10]**

**H3 — History matters most under partial observability.** Compare 1/2/4/10-frame histories; dendrite is the strongest candidate due to hidden thermal state. **[HYP; M1,P3]**

**H4 — Verified hard constraints improve physical validity without being guaranteed to improve pixel error.** Ablate conservation and boundary handling independently. **[HYP; P1,M1]**

**H5 — Simulator-validated Proposal outperforms proposal-only learning.** In lithography, compare initial inverse network output against simulator-refined/ranked candidates under print/process-window metrics. **[HYP; L1,L9,L10]**

**H6 — Microstructure inverse search is credible only inside forward-generalisation support.** Do not accept a proposed parameter outside the world model’s validated OOD envelope without trusted solver confirmation. **[HYP; M6,M8]**

# 16. Rejected or deferred framings

**Mandatory classifier→generator cascade:** rejected as the universal architecture because the core microstructure task requires no semantic class and classifier context may be redundant. Retain only as an experiment. **[ENG; D1,M1]**

**Prediction == generation:** rejected. Forecasting is Forward Simulation; target-directed design/intervention is Proposal. **[ENG; L1,L9]**

**One checkpoint across microstructure and lithography:** rejected because their resolutions, operators, observed fields, constraints and metrics differ despite a shared system abstraction. **[ENG; M1,L1,L3]**

**GAN-first scientific prediction:** deferred because adversarial realism is not a physical success metric and is unnecessary before deterministic simulator quality is established. **[ENG; G3,G4,L1]**

**Full pixel-space diffusion as the first advanced model:** deferred behind latent/operator and PDE-Refiner comparators because of compute and because the project must first demonstrate conditional multimodality. **[ENG; G5,G6,N3]**

**PINN as the universal raster forecaster:** rejected as the default because this project has dense field trajectories and seeks a reusable operator across initial conditions; PINN-style residuals can still serve as auxiliary constraints where exported variables support them. **[ENG; N5,N1,N2]**

# 17. Research gaps created by the accepted framing

1. **Incremental Perception value:** what state/parameter/event information adds information beyond the learned simulator state? **[HYP; M1]**
2. **World-model abstraction:** can the same conditional-operator API support temporal phase-field evolution and non-temporal process-conditioned lithography when retrained per domain? **[HYP; N1,L1]**
3. **Proposal exploitability:** when does inverse optimisation exploit surrogate error rather than discover a physically valid design? **[HYP; M6,L9]**
4. **Validation frequency:** how often must learned exploration re-anchor to trusted simulation? **[HYP; M6]**
5. **Partial observability:** how much history is required when hidden fields influence evolution? **[HYP; M1,P3]**
6. **Whole-horizon versus arbitrary-horizon:** does simultaneous trajectory prediction improve scientific consistency/cost over repeated direct queries? **[HYP; M10]**
7. **Uncertainty semantics:** are event/descriptor distributions better calibrated/useful than pixel variance? **[HYP; M1,N3,U1]**
8. **Closed-loop microstructure design:** can a world model support validated parameter search without leaving its generalisation envelope? **[SPEC; M6,M8]**

# 18. Answers to the original research questions under the accepted framing

**1. Is a separate classifier necessary?** No as a universal prerequisite. Use Perception only where its outputs are independently meaningful or empirically improve/risk-gate the simulator. **[ENG; M1,C3]**

**2. Best POC?** CR-UNet with continuous conditioning, compared against recurrence, SimVP, FNO and trivial baselines. **[ENG; C2,C3,T1,T2,T3,N1]**

**3. Highest research potential?** Latent/operator/graph world model plus whole-horizon/refinement uncertainty and a closed-loop proposer/validator. **[ENG; M5,M7,M9,M10,N3,M6]**

**4. Are CNN/RNN approaches competitive?** CNNs/recurrent models remain essential baselines; OpenSTL and recent microstructure work mean recurrence cannot be presumed superior. **[T4,M1,M7,M10]**

**5. How should time be represented?** Explicit continuous features of `Δt`/target time, tested with absolute time and injected through FiLM or operator conditioning. **[ENG; C3]**

**6. How should discrete events condition prediction?** Soft/global embeddings through FiLM; localized events through spatial channels/masks. **[ENG; C3]**

**7. Pixel or latent space?** Pixel space for POC debugging at 64²; latent/operator space for scaling and inverse search, with reconstruction floor reported. **[ENG; M3,M4,N6]**

**8. Multiple plausible futures?** Trajectory ensembles/cVAE/refinement/diffusion only when the conditional data demonstrate ambiguity; validate descriptor distributions, not just sample appearance. **[U1,M8,N3,G6]**

**9. Long-horizon control?** Compare recursive, pushforward, direct, anchor hybrid, whole-horizon and refinement approaches. **[N3,N4,M10]**

**10. What makes a scientific prediction correct?** Process-specific invariants, morphology/statistics and benchmark physics in addition to pixel/SSIM. **[M1,P1,L1,E1]**

**11. Same backbone for both domains?** Same system abstraction and reusable blocks may transfer; weights/constraints/heads remain domain-specific unless experiments show otherwise. **[ENG; M1,L1]**

**12. Minimum context experiment?** Five-arm no/oracle/predicted/shuffled/shared-latent ablation with matched budget and multiple seeds. **[ENG; C3]**

**13. Engineering versus research?** Data manifests, baselines, conditioning and evaluation infrastructure are established engineering; incremental context value, dual horizons, whole-horizon/operator comparison, calibrated event uncertainty and closed-loop proposal validation are research questions. **[ENG; T4,M10,N3,L9]**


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
