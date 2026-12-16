# Challenge 2.9 Judging Summary — How Does Pulse Width Change Laser Heating in a TEM?

**Challenge:** MIC Hackathon 3 — Category 2.9 (Waviks, Inc.)  
**Repository:** `mic3-waviks-2.9` · **Reproducibility:** One command (`python -m mic3.cli --download-movies`) & Run-All notebook (`notebooks/reproduce.ipynb`)

---

## 1. Central Scientific Discovery

**Reducing laser pulse width 33-fold (from `10 ms` to `300 µs` at `9.2 mW` on $\mathrm{MoSe}_2$) retains ~74% (`[69–81%]`, 10–90% paired MC) of the peak temperature rise, cools the supporting $\mathrm{SiN}_x$ membrane by ~56 K, and leaves the suspended-film spatial temperature gradient nearly unchanged (~6 K reduction).**

This behavior emerges directly from **two competing thermal timescales** in the holey-$\mathrm{SiN}_x$ TEM specimen:
1. **Sub-microsecond film equilibration ($\tau_{\mathrm{hole}} \approx 0.03\;\mu\mathrm{s}$):** Inside the $2.5\;\mu\mathrm{m}$ suspended hole, lateral conduction equilibrates the center-to-film-edge drop $\Delta T_{\mathrm{film}} = T(0) - T(R^-)$ in $<1\;\mu\mathrm{s}$. By `300 µs`, the in-hole temperature profile is already quasi-steady relative to the rim.
2. **Multi-millisecond support diffusion ($\tau_{\mathrm{SiNx}} \sim 2\text{–}10\;\mathrm{ms}$):** The $5.2 \times 3.7\;\mu\mathrm{m}$ ($1/e^2$ radii, $40^\circ$ tilt) `785 nm` Gaussian beam extends far beyond the $2.5\;\mu\mathrm{m}$ hole ($f_{\mathrm{hole}} = 14.96\%$), warming the surrounding $200\;\mathrm{nm}$ porous $\mathrm{SiN}_x$ window ($500 \times 500\;\mu\mathrm{m}$). At `300 µs`, heat has diffused only $\sim 40\;\mu\mathrm{m}$ into the membrane, keeping the support rim `~56 K` cooler than at `10 ms`.

---

## 2. Physics Model, Mandatory Checks & Numerical Rigor

We built both a matched 1-temperature 0D heat balance ($C\,d\Delta T/dt = P_{\mathrm{abs}}(t) - G\,\Delta T$) and a **nonlinear 2D axisymmetric finite-volume PDE** ($r \in [0, 250\;\mu\mathrm{m}]$) incorporating:
- Exact azimuthal average of the elliptical Gaussian beam (`i0e`-stabilized), Beer–Lambert combined absorptances ($2.3\%$ graphene, $5\text{–}7\%$ $\mathrm{MoSe}_2$, $5\%$ $a\text{-WSe}_x$, $0.02\%$ $\mathrm{SiN}_x$),
- Literature-grounded temperature-dependent $\kappa(T)$ (Valency MCP provenance: Zhang et al. 2015, Cai et al. 2010, Koniakhin et al. 2017, Ftouni et al. 2015),
- Porous $\mathrm{SiN}_x$ Maxwell–Eucken conductance, explicit rim interfacial contact resistance $R_{\mathrm{contact}}(G_{\mathrm{int}})$, and two-sided Stefan–Boltzmann radiation.

**Verification & Mandatory Checks:**
- **Check 1 (Zero-power baseline):** Full production tridiagonal solver at `0 mW` holds `298.00 K` with **`0.00e+00 K`** drift.
- **Check 2 (CW EELS Calibration, Figure S10, 77 K mount, bare $\mathrm{MoSe}_2$):** O'Donnell–Chen inversion (Ross et al. 2013, $S = 1.93$, $\langle\hbar\omega\rangle = 11.6\;\mathrm{meV}$) yields **`16.65 K/mW`** (free fit `17.88 K/mW`) vs. the published `~17 K/mW`. Fitting a single effective CW calibration factor ($c_{\mathrm{cal}} = 0.122$, lumping unmeasured specimen-plane transmission, alignment, absorptance, and support conductance) gives **`16.68 K/mW`** (`RMSE = 23.5 K`, leave-one-power-out CV `RMSE = 31.0 K`). We explicitly treat this as a calibration fit rather than independent validation and report a `±20%` calibration-transfer stress test (`428–498 K` on `S2 300 µs`).
- **Numerical convergence & conservation:** Production analytical isothermal-rim disk error `0.021%`; mesh refinement (`50/110 → 200/440`) changes center temperature by `0.020 K`; `2×` time refinement changes it by `0.099 K`; integrated energy balance closes to `5.9e-15`.

---

## 3. Three Required Cases, Leveling-Off / Dwell Time, Paired Uncertainty & Stretch Goal

| Case (from `298 K`, fixed composition) | Nominal $T(0)$ | MC Median `[10–90%]` | % of CW Steady State | End $dT/dt$ | Dwell $\ge 450\;\text{K}$ | Film Drop $\Delta T_{\mathrm{film}}$ | Contact Jump $\Delta T_{\mathrm{contact}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **S1** Graphene · `9.2 mW`, `10 ms` | 407.7 K | **404 K** `[381–425]` | **94.5%** | 1.0 K/ms | 0 µs | **9.7 K** `[5.7–16.6]` | **1.1 K** `[0.8–1.6]` |
| **S2** $\mathrm{MoSe}_2$ · `9.2 mW`, `10 ms` | 532.9 K | **548 K** `[514–594]` | **94.8%** | 1.8 K/ms | 9.83 ms | **71.2 K** `[43.9–99.8]` | **27.6 K** `[15.4–49.5]` |
| **S2** $\mathrm{MoSe}_2$ · `9.2 mW`, `300 µs` | 462.5 K | **482 K** `[448–533]` | **66.4%** | **70.4 K/ms** | **139 µs** | **64.2 K** `[39.6–93.8]` | **26.4 K** `[14.5–47.3]` |
| **Paired `10 ms − 300 µs` (80/80 > 0)** | **−70.4 K** | **−64.4 K** `[48.7–76.8]` | — | — | **~70× shorter** | **−6.2 K** `[3.4–9.4]` | **−1.3 K** `[0.8–2.4]` |

- **How hot, for how long, and does temperature level off?** At `10 ms`, both substrates reach **~95% of CW steady state** (`dT/dt < 2 K/ms`). At `300 µs`, the center reaches only **66.4% of CW steady state** (`462.5 K` vs `545.7 K`) and is still actively climbing at **`70.4 K/ms`** at shutoff, cutting dwell time above `450 K` by **~70×** (`9.83 ms → 139 µs`). Thus `300 µs` cleanly tests whether crystallization initiates *while the film is still heating* before global grid equilibrium.

- **Why marginal intervals overlap yet the pulse-width effect is sharply constrained:** Marginal intervals for `S2 300 µs` (`448–533 K`) and `S2 10 ms` (`514–594 K`) overlap by `~19 K` due to specimen-to-specimen uncertainty in $\kappa_{\mathrm{SiNx}}$ and $A_{\mathrm{WSe}_x}$. Pairing identical parameter draws removes shared uncertainty and shows `300 µs` is strictly cooler in **80/80 draws** (`−64.4 K` center, `−56.5 K` support rim).
- **Stretch goal (film-side vs. contact drop):** Extrapolating $T(R^-)$ strictly on the suspended-film side separates the true in-film gradient **$\Delta T_{\mathrm{film}} = 64.2\;\mathrm{K}$** (`[39.6–93.8 K]`) from the rim contact jump **$\Delta T_{\mathrm{contact}} = 26.4\;\mathrm{K}$** (`[14.5–47.3 K]`). Because $\Delta T_{\mathrm{film}}$ drops by only `6.2 K` at `300 µs`, short pulses do *not* eliminate radial temperature gradients across a hole — post-pulse TEM comparisons must sample matched radial positions. (Order-of-magnitude constrained strain scale is `~0.035%`, though predicting buckling or defocus requires a mechanical plate model with film prestress.)
- **Exploratory kinetic sensitivity:** Across assumed barriers $E_a \in [0.5, 1.5]\;\mathrm{eV}$, shortening from `10 ms` to `300 µs` reduces the baseline-subtracted Arrhenius dose proxy by `~200–6000×` within $\mathrm{MoSe}_2$, while cross-substrate (`S2 300 µs` vs `S1 10 ms`) ratios remain highly uncertain (`0.37–39.6×` at `1 eV`) and cannot be treated as kinetic equivalence.

---

## 4. Registered TEM Movie Observations (Frames 76–80 at `9.2 mW`)

We downloaded Movies S1 & S2, auto-calibrated scale bars (`S1`: `0.0298 nm/px`; `S2`: `0.0592 nm/px`), aligned frames via FFT phase correlation, and evaluated untreated (`0 mW`, frame 0), preceding (`8.9 mW`, frame 75), and all five `9.2 mW` frames (`76–80`) with `±15 px` ROI-shift sensitivity:
- **Movie S1 (Graphene):** Clear emergence of local edge-on layered order (`SNR = 10.5` at `0 mW` → `48.2` at frame 80, `4.6×` over baseline; 5-frame median `4.9×`). The local strip line profile gives fringe spacings `[0.77, 0.69, 0.84] nm` (mean `0.77 nm`), while the broader-ROI FFT peak lies at `0.63 nm` (reflecting local ribbon curvature vs. finite-ROI FFT bin width $\Delta k = 0.25\;\mathrm{nm}^{-1}$).
- **Movie S2 ($\mathrm{MoSe}_2$):** Untreated frame 0 (`0 mW`) **already** displays a strong lattice FFT peak (`SNR = 1122`, `d = 0.258 nm`) from the crystalline $\mathrm{MoSe}_2$ substrate. At `9.2 mW` frame 80, registered SNR is `1550` (**`1.38×`** over frame 0; `±15 px` ROI shift spans `1071–2195`). Moreover, Liu et al. (*ACS Nano* 2021, 15, 8638–8652) measured progressive **selenium loss** across pulse batches driving transient nonstoichiometric $\mathrm{WSe}_x$ intermediates (Ostwald's law of stages). Because both movies are cumulative power staircases (`0.6 → 8.9 → 9.2 mW`) with unmeasured single-shot Se loss and pre-existing $\mathrm{MoSe}_2$ crystallinity at `0 mW`, our model holds composition fixed for the first pass and flags staircase movies as unable to isolate single-pulse kinetics.

---

## 5. Recommended Follow-Up Experiment, Decisive Measurement & Operating Design Map

- **Recommended experiment:** Test **`300 µs` at `9.2 mW` on $\mathrm{MoSe}_2$** as a controlled early-transformation study across **randomized, fresh suspended holes with identical exposure history**:
  - **4 arms (matched electron dose):** Sham (`0 mW`), Short (`9.2 mW`, `300 µs`), Intermediate (`9.2 mW`, `1 ms`), and Published control (`9.2 mW`, `10 ms`).
- **One decisive measurement:** **Blinded quantification of the change in newly ordered precursor area in registered pre- and post-exposure central-hole TEM images**, using a precursor-specific structural criterion separated from bare $\mathrm{MoSe}_2$ lattice periodicity (optionally paired with pre/post EELS/EDS Se:W stoichiometry checks to separate thermal nucleation from single-shot selenium loss).
  - *Decision rules:* (1) Reproducible new order above sham with reduced domain growth vs. `10 ms` → adopt `300 µs` for nucleation kinetics; (2) indistinguishable from sham while `10 ms` transforms → test `1 ms` or follow our iso-temperature recovery curve in `fig5_operating_design_map.png` (`~11–13 mW` at `300 µs`); (3) comparable transformation at both widths → test `<100 µs` pulses.
- **Waviks Design Tool (`fig5_operating_design_map.png`):** Maps peak temperature, support heating, film-side gradient, and iso-temperature power recovery across `1–20 mW` and `10 µs – 100 ms`.
