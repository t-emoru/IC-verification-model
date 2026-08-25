# EXECUTIVE_PROJECT_PROPOSAL.md
## Modular Scientific Perception → Forward Simulation → Proposal / Inverse Design → Forward Validation

**Version:** 4.0 — consolidated rewrite under the accepted project framing, 25 August 2026  
**Companion documents:** `MODEL_RESEARCH.md`, `TECHNICAL_IMPLEMENTATION.md`

> **Evidence convention.** Dataset/benchmark facts and published experimental statements cite primary references. Engineering choices are labelled **[ENG]** and cite the evidence motivating them. Unverified deposit details are labelled **[VERIFY]**; research hypotheses are labelled **[HYP]** or **[SPEC]**. No engineering estimate is presented as a published benchmark.

# 1. Executive conclusion

The project should be developed as **one modular scientific world-model and inverse-design system**, not as two unrelated domain projects and not as a compulsory classifier followed by a generator. The accepted architecture is **Scientific Perception (optional) → Forward Simulation (core) → Proposal / Inverse Design (optional, target-directed) → Forward Validation (mandatory for proposals)**. This abstraction matches the natural structure of learned microstructure surrogates, which map current physical fields and conditions to future fields, and computational lithography, which separates forward lithography simulation from inverse mask optimisation. **[ENG; M1,M3,M6,L1,L9,L10]**

The semantic separation is critical. **Forward Simulation predicts consequences**: “given state `X` and conditions `c`, what physical state follows?” **Proposal / Inverse Design generates or optimises a candidate intervention/design**: “given a goal, what mask, process parameter, intervention or candidate target-directed state should be tried?” A proposal is not accepted because it looks plausible; it must be passed back through a learned or trusted forward simulator and scored using scientific or manufacturing objectives. Lithography ILT is a direct established example of this closed loop; general microstructure inverse design is a later research extension because the Mendeley corpus primarily provides forward trajectories rather than broad intervention→target pairs. **[ENG; L1,L9,L10,M3,M6,D1]**

# 2. Unified system abstraction

\[
S=P_\psi(X,m),\qquad
\hat Y=F_\theta(X,\tau,p,S,A),\qquad
A^*=G_\phi(X,Y_{goal},c),\qquad
V(A^*)=\mathcal M(F(X,A^*),Y_{goal},\text{physics}).
\]

`Pψ` is optional Scientific Perception; `Fθ` is the mandatory Forward Simulator; `Gφ` is a Proposal/Inverse-Design model or optimiser; and `V` is Forward Validation. `τ` is a generalized progression/process variable such as elapsed time, target time, dose, focus or process corner; `p` contains known physical/process parameters; and `A` is an optional action/design variable. Neural operators, latent PDE surrogates and condition-aware computational lithography all support this “state + conditions → physical consequence” abstraction. **[ENG; N1,N2,N6,M3,M6,L1,L3,L7,L8]**

| Stage | Scientific role | Microstructure instantiation | Lithography instantiation | Evidence |
|---|---|---|---|---|
| Scientific Perception | infer class/risk/parameter/event/OOD/confidence | usually bypassed for basic propagation; optionally infer regime, `K`, event state, OOD | hotspot/risk detection and pattern context | [M1,L5,L6,U2] |
| Forward Simulation | predict physical consequence | `X_history + Δt + p → X_future` | `mask + source/focus/dose/corner → aerial/resist` | [M1,M3,M7,M10,L1,L3,L7,L8] |
| Proposal / Inverse Design | propose target-directed action/design | later parameter/intervention search for target morphology | `target → mask/OPC/ILT candidate` | [M3,M8,L1,L9,L10] |
| Forward Validation | determine physical success | scientific descriptors/invariants and trusted phase-field solver where available | official/trusted lithography simulation + print/process-window metrics | [M1,M6,L1,L2,L9] |

**[ENG]** The domains therefore share **system semantics, APIs, experiment logic and reusable blocks**, but should not be forced to share a checkpoint, a loss function or physical constraints. The unification claim is system-level rather than weight-level. **[M1,M3,M5,L1,L3,L8]**

# 3. Dataset findings that materially constrain the design

## 3.1 Mendeley microstructure corpus

The supplied Mendeley deposit describes four scientific processes—plane-wave propagation, grain growth, spinodal decomposition and dendritic growth—with 64×64 field sequences and dedicated long-horizon and/or resolution/parameter test files. Plane-wave training is packaged as `(240,200,64,64)` and validation as `(30,200,64,64)`; grain-growth testing includes 1000 sequences of 200 64×64 frames and 100 sequences of 200 256×256 frames; spinodal training/validation are `(640,100,64,64)` and `(159,100,64,64)` with 1-input and 10-input 200-frame tests and 256×256 tests; dendrite training/validation are `(940,100,64,64)` and `(60,100,64,64)` with 10-input→50-output prediction construction and dedicated parameter-range tests. **[D1]**

The publication and deposit use different counting conventions in some places, especially where physical parent simulations, staggered clips and flattened arrays are involved; no source examined proves one universal explanation for every discrepancy. **[VERIFY]** The engineering pipeline must preserve “paper protocol,” “deposit description” and “actual downloaded manifest” as separate fields until Stage 0 reconciles keys, shapes, dtypes, hashes, parent identities and metadata. **[D1,M1]**

The physics motivates process-specific model behavior. The source work models grain growth with a multi-order-parameter phase-field formulation and periodic boundaries, spinodal decomposition with conserved Cahn–Hilliard-type dynamics, and dendrite evolution with coupled phase and thermal variables; consequently, conservation checks are scientifically meaningful for spinodal, boundary handling must be process-aware, and dendrite history is a strong test of partial observability because the visible phase field need not contain the full thermodynamic state. **[M1,P1,P2,P3]**

Temporal leakage is a critical methodological risk because staggered clips overlap and neighboring frames are strongly correlated. **[ENG]** Parent simulation/seed/initial-condition identity must be assigned to a split before clip generation; if parent identity cannot be recovered for flattened grain-growth storage, preserve the official partition rather than inventing a frame-level random split. **[D1,M1]**

## 3.2 Computational lithography

LithoBench is a benchmark for **lithography simulation and mask optimisation**, not hotspot classification, and it contains more than 120,000 circuit-layout tiles drawn from real/synthesised designs. Its benchmark architecture and simulator make it a direct Forward-Simulation + Proposal/Validation domain. **[L1,L2]** LithoSim expands the forward-simulation setting to more than four million high-resolution pairs with richer optical-source, mask-topology and process-window variation, making it especially relevant to a general conditional world-model study. **[L3]**

Hotspot detection belongs in the optional Perception stage and should use ICCAD-style hotspot benchmarks or harder successors. The literature establishes highly imbalanced hotspot classification and also shows that strong ICCAD-2012 results can fail to generalise to harder unseen pattern distributions; therefore recall/detection, false alarms, PR-oriented or cost-sensitive operating points and a design/OOD split are more informative than raw accuracy alone. **[L4,L5,L6]**

# 4. Architectural conclusion from both investigations

## 4.1 Forward Simulation is the project’s core deliverable

The strongest research trend across microstructure forecasting is not “CNN versus transformer” but the progression from convolutional recurrence to recurrent-free spatiotemporal prediction, latent dynamics, neural operators, graph representations, hybrid numerical/learned solvers, resolution-invariant FNOs and whole-horizon operators. **[M1,M3,M4,M5,M6,M7,M9,M10,T3,T4,N1,N2]** **[ENG]** The project should therefore establish a trustworthy conditional Forward Simulator before spending significant effort on a generative proposer. **[M3,M6,L1,L9]**

## 4.2 Perception is optional and experimentally justified, not mandatory

A compact residual CNN is an appropriate POC perception backbone where labels exist, and CNN hotspot detectors have direct lithography precedent. **[C1,L5]** For microstructure, the scientifically valuable outputs are parameter estimates, event/kinetic state, OOD/confidence and interpretable descriptors rather than a trivial process-family label. **[ENG; M1,M5,M9]** Explicit semantic context remains an experiment: compare no context, oracle context, predicted soft context, shuffled context and shared-latent-only simulation. If oracle context does not beat the no-context arm, the semantic label carries no incremental forecasting information and should be removed from the critical path. **[ENG; C3,U2,M1]**

## 4.3 Proof-of-concept Forward Simulator

**[ENG]** The primary POC candidate is a **Conditional Residual U-Net (CR-UNet)**: a small residual encoder/decoder with skip connections, continuous `Δt`/process conditioning via Fourier features and FiLM, and residual field prediction when input/output coordinates align. U-Net preserves high-resolution paths; FiLM provides a low-cost way to inject scalar/context variables; residual parameterisation makes persistence a natural local baseline. **[C2,C3]**

The POC is incomplete without matched baselines: persistence/identity, linear extrapolation where meaningful, ConvLSTM, an E3D-LSTM-compatible historical reproduction, SimVP and FNO. ConvLSTM/E3D-LSTM test historical recurrence, SimVP tests recurrent-free spatiotemporal learning, and FNO tests operator/resolution inductive bias. **[T1,T2,T3,T4,N1,M1,M7]** No family is declared the winner until the same split, horizon and scientific metrics are used. **[ENG; T4]**

## 4.4 Intermediate and research architecture

The preferred intermediate step is a **Latent Neural Operator World Model**: convolutional autoencoder → latent FNO/DeepONet/compact temporal operator → decoder, with autoencoder reconstruction error reported separately as an irreducible representation floor. Latent/operator methods already have direct microstructure precedent and support cheaper long rollouts and inverse optimisation. **[M3,M4,N1,N2,N6]**

The research-scale path is a **latent/operator or graph world model plus refinement and uncertainty**, not an automatic jump to a large diffusion model. Relevant comparators are the 2025 resolution-invariant grain-growth FNO, 2025 CVAE latent interpolation for spinodal evolution, 2026 physics-informed GCN-LSTM, 2026 whole-horizon MHNO, and PDE-Refiner-style few-step correction. **[M7,M8,M9,M10,N3]** Full latent diffusion becomes justified only if held-out data demonstrate genuinely multimodal conditional futures/proposals that cheaper ensembles, cVAEs or refinement models do not represent adequately. **[ENG; G2,G5,G6,U1,N3]**

# 5. Proposal / inverse-design strategy

Lithography provides the first complete closed-loop Proposal experiment: target pattern → candidate mask → lithography simulator → nominal/process-corner prints → L2/PVB/EPE/manufacturability scoring → refinement/ranking. Neural-ILT/OpenILT and LithoBench directly motivate this formulation. **[L1,L9,L10]** A mask-image similarity objective by itself is not sufficient because the manufacturing consequence of the mask is the real objective. **[ENG; L1,L9]**

Microstructure Proposal should be staged more conservatively. **[SPEC]** The first defensible experiment is parameter/intervention search through a validated learned forward model—for example optimising a verified controllable parameter to match a target morphology descriptor—followed by trusted numerical re-simulation where feasible. A broad claim of “generate a processing recipe for any desired microstructure” is not supported by the current Mendeley forward-trajectory deposit and should not be a POC success criterion. **[D1,M3,M6,M8]**

# 6. Scientific evaluation hierarchy

A simulator is not scientifically successful merely because its fields look realistic. The source microstructure work demonstrates that long-horizon image correspondence and long-time microstructural statistics can diverge substantially, motivating separate pixel/structural and scientific metrics. **[M1]** **[ENG]** The project should report a **pixel predictability horizon `H_pix`** and a **scientific predictability horizon `H_sci`**; thresholds must be predeclared before test evaluation. **[M1]**

Microstructure evaluation should include MAE/RMSE/SSIM plus process-justified metrics: grain-size/count/area and topology/kinetic trends for grain growth; conserved mean, structure factor/correlation and morphology for spinodal; robust branch/tip/morphology descriptors for dendrites; and analytic parameter/phase/amplitude error for the wave dataset where ground truth supports it. **[M1,P1,P2,P3,E1]** Lithography simulation/proposal evaluation should follow official benchmark definitions for aerial/resist error, print agreement, L2, PVB, EPE, shot/manufacturability measures and runtime where provided. **[L1,L2,L3]**

FID and LPIPS were developed in natural-image feature/perceptual spaces and have no automatic scientific validity on phase fields or layout masks; if used at all, they are secondary diagnostics rather than success criteria. **[ENG; E2,E3]**

# 7. Uncertainty and long-horizon control

Deep ensembles are the strongest simple POC uncertainty baseline; temperature scaling supports calibrated classification confidence. **[U1,U2]** For microstructure, trajectory ensembles and distributions of scientific descriptors are more interpretable than a single pixel-variance heatmap because topological divergence can make multiple microscopic outcomes compatible with similar macroscopic statistics. **[ENG; M1,U1]** PDE-Refiner provides a research comparator explicitly designed around long-rollout frequency fidelity and predictive uncertainty. **[N3]**

Long-horizon forecasting should compare recursive one-step rollout, pushforward-style training, direct arbitrary-horizon prediction, anchor-jump + short rollout and whole-horizon operator prediction. Message-passing neural PDE work motivates pushforward exposure to model-generated states, PDE-Refiner addresses refinement/stability, and MHNO predicts full time evolution in one forward pass. **[N4,N3,M10]**

# 8. Compute strategy

**[ENG; ESTIMATE]** The 64×64 POC should be deliberately sized for 12–24 GB consumer GPUs so that multi-seed ablations are affordable; approximate project targets are 8–15M parameters for CR-UNet and 5–20M for a compact FNO, but actual VRAM, throughput and wall-clock numbers must be profiled in the repository rather than inherited from unrelated papers. **[C2,N1,T3]** Higher compute is justified only if it buys a measured capability: longer `H_sci`, better parameter/OOD generalisation, better resolution transfer, calibrated uncertainty, or better proposal success. **[ENG; M7,N3,L3]**

Lithography’s much higher spatial resolution makes activation memory a dominant cost; published LithoBench baselines and its official implementation provide the correct reference environment and should be reproduced before scaling to large operator/diffusion systems. **[L1,L2]**

# 9. Stage-gated project plan

| Stage | Objective | Required evidence/gate |
|---|---|---|
| 0 | Data/physics audit | exact files/keys/shapes/parent IDs/parameters/BCs/invariants documented; leakage-safe manifests frozen **[D1,M1]** |
| 1 | Microstructure Forward-Simulation POC | learned model beats persistence/linear controls on declared horizons and scientific metrics **[M1,T4]** |
| 2 | Optional Perception adapters | independently useful/calibrated parameter/event/OOD or hotspot outputs **[L5,L6,U2]** |
| 3 | Context-value ablation | no/oracle/predicted/shuffled/shared-latent experiment decides whether explicit semantics enter simulator **[ENG; C3]** |
| 4 | Long-horizon/operator study | recursive/pushforward/direct/FNO/MHNO/refinement comparisons with `H_pix/H_sci` **[N1,N3,N4,M10]** |
| 5 | Lithography Forward Simulation | official LithoBench reproduction; richer process conditioning via LithoSim if resources permit **[L1,L2,L3]** |
| 6 | Lithography Proposal loop | target→mask proposal improves simulator-validated L2/PVB/EPE/manufacturing objectives **[L1,L9,L10]** |
| 7 | Research-scale world model/UQ | latent/operator/graph/refiner earns complexity on predeclared scientific capabilities **[M5,M7,M9,M10,N3]** |
| 8 | Microstructure inverse-design research | only after controllable variables and trusted validation route are verified **[D1,M3,M6,M8]** |

# 10. Main risks

| Risk | Mitigation | Evidence |
|---|---|---|
| Temporal/clip leakage | parent-level splitting before clip creation; preserve official tests | [D1,M1] |
| Spatial/design leakage in lithography | official split + design/non-overlap/OOD split | [L1,L6] |
| Perception forced where unnecessary | optional API + oracle/predicted/shuffled ablation | [ENG; M1,C3] |
| Proposal exploits surrogate error | re-simulate candidates with trusted/alternative simulator; OOD reject | [M6,L1,L9] |
| Hidden state | history and latent-state ablations, especially dendrite | [M1,P3] |
| Long-horizon drift | direct/pushforward/whole-horizon/refinement controls | [N3,N4,M10] |
| Physically wrong but visually plausible field | scientific validator + verified hard constraints | [M1,P1,L1] |
| Benchmark overconfidence | OOD/generalisation split and cost-sensitive reporting | [L6] |
| Advanced model adds compute without capability | capability-gated promotion; retain simple architecture on null result | [ENG; T4,M7,N3] |

# 11. Expected research contributions

**[ENG]** The strongest near-term contributions are: a controlled study of when optional perception/context adds incremental value to scientific simulation; a matched recurrent vs. recurrent-free vs. neural-operator comparison on the deposited microstructure benchmarks; a formal pixel-vs-scientific predictability-horizon protocol; and a single modular Perception→Simulation→Proposal→Validation research framework demonstrated across phase-field evolution and computational lithography without unjustified weight sharing. **[M1,T4,N1,L1]**

**[SPEC]** Higher-risk contributions include event-aware uncertainty, verified conservation-constrained forecasting, whole-horizon operators, hybrid learned/numerical re-anchoring, and microstructure parameter/inverse-design search through a learned world model. **[P1,N3,M6,M10]**

# 12. Bottom-line recommendation

Build and validate the **Forward Simulator first**. Make Scientific Perception optional and scientifically meaningful; make Proposal target-directed rather than a synonym for future prediction; and require Forward Validation for every proposal. Use CR-UNet as the simplest arbitrary-horizon POC candidate but require ConvLSTM/E3D-LSTM, SimVP and FNO controls. Promote to latent/operator/graph/refinement models only when they improve a predeclared scientific capability, and use lithography ILT as the first mature closed-loop Proposal demonstration. **[ENG; C2,C3,T1,T2,T3,T4,N1,N3,M5,M7,M9,M10,L1,L9]**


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
