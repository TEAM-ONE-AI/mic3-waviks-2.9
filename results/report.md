# Challenge 2.9: Technical Report — How Does Pulse Width Change Laser Heating in a TEM?

## Executive Summary (Headline Finding)
- **Paired Monte Carlo pulse-width effect (80 specimen-matched draws, $\mathrm{MoSe}_2$ at 9.2 mW):** Reducing pulse width **33×** from `10 ms` to `300 us` retains **`74.2%`** (`10–90%`: `68.7–80.9%`) of the modeled peak temperature rise, lowering hole-center temperature by **`64.4 K`** (`[48.7–76.8] K`, positive in `100%` of draws) and support-rim temperature by **`56.5 K`** (`[40.9–69.7] K`), while decreasing the suspended-film center-to-edge drop $\Delta T_{\mathrm{film}}$ by only **`6.2 K`** (`[3.4–9.4] K`).
- **Physical origin:** Two competing thermal timescales govern the specimen — sub-microsecond equilibration inside the $2.5\,\mu\mathrm{m}$ suspended hole ($\tau_{\mathrm{hole}} \approx 0.03\,\mu\mathrm{s}$) versus multi-millisecond radial diffusion across the $200\,\mathrm{nm}$ porous $\mathrm{SiN}_x$ membrane ($500\times 500\,\mu\mathrm{m}$ window).

## 1. Mandatory Checks, Calibration, and Numerical Verification
- **Check 1 (Zero-power baseline):** Running the full production tridiagonal PDE at `0 mW` keeps the film flat at `298.00 K` (`max drift = 0.00e+00 K` in both 0D RC and 2D PDE).
- **Check 2 (CW EELS Calibration, Figure S10, 77 K mount, bare $\mathrm{MoSe}_2$):** Inverting Exciton-A shifts via Ross et al. (2013) O'Donnell-Chen ($S = 1.93$, $\langle\hbar\omega\rangle = 11.6\,\mathrm{meV}$) yields `16.65 K/mW` (free fit `17.88 K/mW`) vs. the published `~17 K/mW`. Fitting a single effective CW calibration factor `c_cal = 0.122` gives `16.68 K/mW` (`in-sample RMSE = 23.5 K`, **leave-one-power-out CV RMSE = `31.0 K`**).
- **Important calibration-transfer caveat:** `c_cal = 0.122` is an *effective calibration factor* fitted to cryogenic CW bare $\mathrm{MoSe}_2$ data (`1.12 mW` effective incident power at nominal `9.2 mW`, `120.4 uW` total absorbed, `18.0 uW` inside the hole); it absorbs unmeasured specimen-plane optical coupling, beam alignment, absorptance, and support conductance simultaneously. It is a calibration fit rather than independent validation. A `±20%` stress test on transferred `c_cal` shifts nominal `S2 300 us` from `427.9 K` to `498.0 K` (table below).

### EELS Residuals (All 7 Figure S10 Points)

| Reported CW Power (mW) | Exciton-A (eV) | EELS Inferred T (K) | Calibrated Model T (K) | Residual (K) | LOO-CV Pred T (K) |
|---:|---:|---:|---:|---:|---:|
| 0.0 | 1.560 | 77.0 | 77.0 | +0.0 | 77.0 |
| 5.4 | 1.541 | 142.3 | 166.5 | +24.1 | 166.8 |
| 9.2 | 1.513 | 230.5 | 228.3 | -2.2 | 228.2 |
| 13.5 | 1.505 | 255.1 | 299.2 | +44.0 | 303.5 |
| 16.1 | 1.484 | 319.4 | 342.6 | +23.2 | 346.1 |
| 23.5 | 1.429 | 486.4 | 469.2 | -17.2 | 461.9 |
| 27.5 | 1.404 | 562.0 | 539.7 | -22.3 | 523.1 |

### Production-Solver Numerical Verification & Physics Ablations (`S2 9.2 mW 300 us`)
- **Production analytical isothermal-rim disk limit:** relative error = `0.0213%` (`max abs error = 0.0044 K`).
- **Spatial mesh convergence:** `50/110` (`462.509 K`) $\to$ `100/220` (`462.495 K`) $\to$ `200/440` (`462.489 K`); total shift = **`0.0197 K`**.
- **Temporal step convergence (`1×` vs `2×`):** shift = **`0.0994 K`**.
- **Integrated energy conservation:** absorbed `36.128 nJ` = stored `35.138 nJ` + dissipated `0.990 nJ` (**relative error = `5.86e-15`**).
- **Physics ablations:** Rim thermal contact resistance adds `+18.0 K`; nonlinear $\kappa(T)$ adds `+10.8 K`.
- **Lateral beam-offset sensitivity:** `0 um` $\to$ `462.5 K`; `1.0 um` $\to$ `456.2 K`; `2.0 um` $\to$ `439.8 K`.

## 2. Three Required Pulsed Cases (Starting from $T_0 = 298\,\mathrm{K}$)

Nominal deterministic values and 80-draw constrained Monte Carlo medians `[10–90%]` are reported separately below. The 0D RC model derives $G_{\mathrm{0D}}$ from the 2D steady-state thermal resistance and $C_{\mathrm{0D}}$ from the $2.5 w_{\mathrm{eff}}$ beam control volume (a model-reduction comparison, not an independent validation).

| Case | Nominal Center $T(0)$ (K) | MC Median `[10–90%]` (K) | Matched 0D RC (K) | Nominal $T(R^-)$ / $T(R^+)$ (K) | Film Drop $\Delta T_{\mathrm{film}}$ MC `[10–90%]` (K) | Contact Jump $\Delta T_{\mathrm{contact}}$ MC `[10–90%]` (K) |
|---|---:|---:|---:|---:|---:|---:|
| S1 Graphene (9.2 mW, 10 ms) | 407.7 | **404** [381–425] | 414.2 | 399.9 / 399.0 | **9.7** [5.7–16.6] | **1.1** [0.8–1.6] |
| S2 $\mathrm{MoSe}_2$ (9.2 mW, 10 ms) | 532.9 | **548** [514–594] | 545.6 | 478.2 / 460.5 | **71.2** [43.9–99.8] | **27.6** [15.4–49.5] |
| S2 $\mathrm{MoSe}_2$ (9.2 mW, 300 $\mu$s) | 462.5 | **482** [448–533] | 469.7 | 413.4 / 396.7 | **64.2** [39.6–93.8] | **26.4** [14.5–47.3] |

### Thermal Leveling-Off & Time-at-Temperature (`9.2 mW`, Fixed-Composition First Pass)

Comparing each pulse against the modeled CW steady state directly answers whether temperature levels off during a single shot and how long the film spends at elevated temperature:

| Case (`9.2 mW`) | Nominal $T(0)$ (K) | % of CW Steady State | End-of-Pulse $dT/dt$ (K/ms) | Dwell $\ge 400\,\mathrm{K}$ | Dwell $\ge 450\,\mathrm{K}$ |
|---|---:|---:|---:|---:|---:|
| S1 Graphene (`10 ms`) | 407.7 | **94.5%** *(of 414.1 K)* | 1.0 | 5128 $\mu$s | 0 $\mu$s |
| S2 $\mathrm{MoSe}_2$ (`10 ms`) | 532.9 | **94.8%** *(of 545.6 K)* | 1.8 | 10036 $\mu$s | 9829 $\mu$s |
| S2 $\mathrm{MoSe}_2$ (`300 us`) | 462.5 | **66.4%** *(of 545.6 K)* | **70.4** | 286 $\mu$s | **138 $\mu$s** |

- **Key insight:** At `10 ms`, both substrates nearly level off (`~95%` of CW steady state, $dT/dt < 2\,\mathrm{K/ms}$). At `300 us`, the center reaches only `~66%` of CW steady state and is still climbing at `~70 K/ms` at shutoff while cutting dwell above `450 K` by **~70×** (`9.83 ms -> 139 us`) — directly testing whether crystallization begins *while the film is still heating* rather than requiring full grid equilibrium.
- **Fixed-composition first pass & selenium loss (Liu et al., *ACS Nano* 2021, 15, 8638–8652):** Following the experimental record—where Se loss was measured after batches of pulses and drives transient nonstoichiometric $\mathrm{WSe}_x$ intermediates via Ostwald's law of stages—our first-pass thermal model holds film optical and thermal composition fixed. Progressive Se depletion across prior pulses is a second physical confounder when interpreting step-to-step changes in the cumulative staircase movies (`S1`, `S2`), further motivating single-pulse exposures on fresh holes.

### Calibration-Transfer Stress Test (`±20%` on Transferred `c_cal`)

| Perturbation | S1 Graphene 10 ms (K) | S2 $\mathrm{MoSe}_2$ 10 ms (K) | S2 $\mathrm{MoSe}_2$ 300 $\mu$s (K) |
|---|---:|---:|---:|
| -20% | 386.0 | 484.2 | 427.9 |
| Nominal | 407.7 | 532.9 | 462.5 |
| +20% | 429.3 | 582.4 | 498.0 |

## 3. Stretch Goal: Separated Film-Side vs. Rim-Contact Spatial Drops
- Explicitly separating the extrapolated suspended-film edge $T(R^-)$ from the supported $\mathrm{SiN}_x$ membrane $T(R^+)$ resolves where thermal resistance lives at the end of the `300 us` $\mathrm{MoSe}_2$ pulse:
  - **In-film spatial drop** $\Delta T_{\mathrm{film}} = T(0) - T(R^-) = 64.2\,\mathrm{K}$ (`10–90%`: `39.6–93.8 K`; nominal `49.1 K`).
  - **Interfacial contact jump** $\Delta T_{\mathrm{contact}} = T(R^-) - T(R^+) = 26.4\,\mathrm{K}$ (`10–90%`: `14.5–47.3 K`; nominal `16.7 K`).
  - **Combined center-to-support drop** $T(0) - T(R^+) = 93.5\,\mathrm{K}$ (`10–90%`: `56.4–138.5 K`).
- **Mechanical scale caveat:** Using the in-film $\Delta T_{\mathrm{film}}$ gives an order-of-magnitude constrained thermal strain scale of `~0.035%` (`~0.12 GPa` biaxial scale), which is a rough scale estimate only and cannot predict membrane buckling, fracture safety, or TEM defocus without a nonlinear mechanical plate model and measured film prestress.
- **Impact on recommendation:** Because $\Delta T_{\mathrm{film}}$ drops by only `~6.2 K` when shortening from `10 ms` to `300 us`, short pulses reduce support heating substantially (`~56.5 K`) without eliminating spatial temperature variation inside a single hole — so post-pulse imaging must always compare matched radial coordinates (e.g., hole centers).

## 4. Exploratory Arrhenius Kinetic Sensitivity (Qualified)
Because solid-state crystallization barriers ($E_a$) and substrate-dependent kinetic prefactors are unknown for $a\text{-WSe}_x$, the baseline-subtracted Arrhenius dose proxy $D(E_a) = \int_0^{30\,\mathrm{ms}} [\exp(-E_a/k_B T) - \exp(-E_a/k_B T_0)]\,dt$ is presented strictly as an **exploratory sensitivity** (not a crystallization prediction). Across the 80-draw ensemble at $E_a = 1.0\,\mathrm{eV}$, the `S2 300 us / S1 10 ms` dose ratio spans a wide `10–90%` range of **`0.37×` to `39.56×`** (median `2.38×`), showing that cross-substrate kinetic equivalence cannot be assumed. However, within $\mathrm{MoSe}_2$ alone, shortening from `10 ms` to `300 us` consistently lowers the thermally activated dose by two to three orders of magnitude across $E_a \in [0.5, 1.5]\,\mathrm{eV}$:

| Assumed $E_a$ (eV) | Nominal `S2 300 us / S1 10 ms` | Nominal `S2 10 ms / S2 300 us` |
|---:|---:|---:|
| 0.5 | 0.14× | 193× |
| 0.8 | 0.37× | 553× |
| 1.0 | 0.72× | 1096× |
| 1.2 | 1.38× | 2165× |
| 1.5 | 3.72× | 5979× |

## 5. Registered Multi-Frame TEM Analysis at 9.2 mW (With Controls & Caveats)
- **Movie S1 (Graphene, `0.02976 nm/px`):** Registered FFT in the edge-on layered ROI increases from `SNR = 10.5` at `0 mW` (frame 0) to `SNR = 41.5` at the preceding `8.9 mW` step (frame 75) and `48.2` at `9.2 mW` frame 80 (`4.61×` over frame 0; 5-frame `9.2 mW` median `4.90×`). The local 4-fringe strip line profile yields spacings `[0.766, 0.688, 0.844]` nm (mean **`0.77 nm`**), while the broader-ROI 2D FFT peak lies at **`0.629 nm`**; this difference reflects local curvature across 4 nascent stacked layers versus the finite-ROI FFT bin width ($\Delta k = 0.25\,\mathrm{nm}^{-1}$).
- **Movie S2 ($\mathrm{MoSe}_2$, `0.05917 nm/px`):** In the registered upper-right lattice ROI, untreated frame 0 (`0 mW`) **already** exhibits a strong crystalline FFT peak (`SNR = 1122`, `d = 0.258 nm`) originating from the monolayer $\mathrm{MoSe}_2$ substrate. Across all five `9.2 mW` frames (`76–80`), registered SNR spans `1096–2394` (frame 80 = `1550`, **`1.38×`** over frame 0; `±15 px` ROI shift at frame 80 spans `1071–2195`). Because the substrate lattice is present at `0 mW` and both movies come from a cumulative power staircase (`0.6 -> 8.9 -> 9.2 mW`), this FFT peak alone cannot uniquely separate newly crystallized $\mathrm{WSe}_2$ from $\mathrm{MoSe}_2$ or prove what a single isolated `9.2 mW` pulse would do.

## 6. Recommended Follow-Up Experiment & Decisive Measurement
- **Recommendation:** **Test `300 us` at `9.2 mW` on $\mathrm{MoSe}_2$ as a controlled early-transformation experiment on fresh, matched suspended holes with identical exposure history.**
  - Randomize independent fresh holes across four arms with matched electron dose: **(1) Sham control (`0 mW`)**, **(2) Short pulse (`9.2 mW`, `300 us`)**, **(3) Intermediate pulse (`9.2 mW`, `1 ms`)**, and **(4) Published-width control (`9.2 mW`, `10 ms`)**.
- **One decisive measurement that could change this recommendation:** **Measure the change in newly ordered precursor area within registered pre- and post-exposure central-hole TEM images using a precursor-specific structural criterion (e.g., W-specific Z-contrast / dark-field / moiré / layered-edge signature separated from bare $\mathrm{MoSe}_2$ periodicity) under blinded analysis.** (Optionally pair with pre/post EELS or EDS Se:W stoichiometry checks to separate thermal nucleation from single-shot selenium loss.)
  - *Decision rules:* (a) If `300 us` yields reproducible new precursor order above the `0 mW` sham while limiting domain coarsening relative to `10 ms`, adopt short-pulse protocols for early-stage kinetics; (b) if `300 us` is indistinguishable from sham while `10 ms` transforms cleanly, shift focus to intermediate (`1 ms`) pulses or use our operating design map (`fig5`) to step power; (c) if `300 us` and `10 ms` yield comparable transformation, push to `<100 us` pulses.
