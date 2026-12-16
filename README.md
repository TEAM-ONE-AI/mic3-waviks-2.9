# Can We Shorten TEM Laser Pulses 33-Fold While Retaining Most of the Heating?

**Yes, according to our EELS-calibrated, nonlinear 2D axisymmetric thermal model.** At `9.2 mW` on suspended monolayer $\mathrm{MoSe}_2$ coated with amorphous $\mathrm{WSe}_x$, shortening the laser pulse **33×** from `10 ms` to `300 µs`:
- **Retains ~74% (`[69–81%]`, 10–90% paired MC) of the peak temperature rise**, reducing hole-center temperature by **~64 K (`[49–77 K]`)** across 80/80 matched specimen draws.
- **Substantially cools the supporting $\mathrm{SiN}_x$ membrane** by **~56 K (`[41–70 K]`)**, because the 200 nm porous $\mathrm{SiN}_x$ window diffuses heat on millisecond timescales.
- **Preserves nearly the full in-film spatial temperature gradient** ($\Delta T_{\mathrm{film}} = T(0) - T(R^-) \approx 64\;\mathrm{K}$ `[40–94 K]` at `300 µs`, only `~6 K` smaller than at `10 ms`), because the 2.5 µm suspended film equilibrates in sub-microsecond time ($\tau_{\mathrm{hole}} \approx 0.03\;\mu\mathrm{s}$).

**We recommend testing `300 µs` at `9.2 mW` on $\mathrm{MoSe}_2$ as a randomized, sham-controlled early-transformation experiment** on fresh holes with identical exposure history, using blinded measurement of newly ordered precursor area (separated from pre-existing $\mathrm{MoSe}_2$ lattice periodicity) as the decisive test.

![Challenge 2.9 Executive Summary](results/figures/fig0_hero_summary.png)

---

## Key Quantitative Results (Starting from 298 K, Fixed-Composition First Pass)

| Case | Nominal $T(0)$ | MC Median `[10–90%]` | % of CW Steady State | End $dT/dt$ | Dwell $\ge 450\;\text{K}$ | Film Drop $\Delta T_{\mathrm{film}}$ | Contact Jump $\Delta T_{\mathrm{contact}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **S1** Graphene (`9.2 mW`, `10 ms`) | 407.7 K | **404 K** `[381–425]` | **94.5%** *(414 K)* | 1.0 K/ms | 0 µs | **9.7 K** `[5.7–16.6]` | **1.1 K** `[0.8–1.6]` |
| **S2** $\mathrm{MoSe}_2$ (`9.2 mW`, `10 ms`) | 532.9 K | **548 K** `[514–594]` | **94.8%** *(546 K)* | 1.8 K/ms | 9.83 ms | **71.2 K** `[43.9–99.8]` | **27.6 K** `[15.4–49.5]` |
| **S2** $\mathrm{MoSe}_2$ (`9.2 mW`, `300 µs`) | 462.5 K | **482 K** `[448–533]` | **66.4%** *(546 K)* | **70.4 K/ms** | **139 µs** | **64.2 K** `[39.6–93.8]` | **26.4 K** `[14.5–47.3]` |
| **Paired (`10 ms − 300 µs`, 80/80 > 0)** | **−70.4 K** | **−64.4 K** `[48.7–76.8]` | — | — | **~70× shorter** | **−6.2 K** `[3.4–9.4]` | **−1.3 K** `[0.8–2.4]` |

- **Does temperature level off?** At `10 ms`, both substrates reach **~95% of CW steady state** (`dT/dt < 2 K/ms`). At `300 µs`, the film is still actively heating at **`70 K/ms`** (`66%` of CW steady state) and spends **~70× less time above `450 K`** (`139 µs` vs. `9.83 ms`), while the in-hole profile already equilibrated in `< 1 µs` — directly testing whether crystallization initiates *while heating* before full grid equilibrium.
- **Fixed-composition first pass & selenium loss (Liu et al., *ACS Nano* 2021, 15, 8638–8652):** Following the published protocol—where Se loss was measured after pulse batches and drives nonstoichiometric intermediates via Ostwald's law of stages—our thermal model holds composition fixed and treats cumulative Se loss (alongside bare $\mathrm{MoSe}_2$ crystallinity at `0 mW`) as a key confounder in staircase movies `S1`/`S2`, reinforcing single-pulse fresh-hole controls.
- **Mandatory Checks:** Zero-power baseline executes the full production PDE with **`0.00e+00 K`** drift. CW EELS bare-$\mathrm{MoSe}_2$ calibration (`figure-s10-cw-mose2-eels.csv`, 77 K mount) matches **`16.65 K/mW`** (published `~17 K/mW`) with model slope **`16.68 K/mW`** (`RMSE = 23.5 K`, leave-one-power-out CV `RMSE = 31.0 K`).
- **Numerical Rigor:** Production analytical isothermal-rim disk error `0.021%`, mesh convergence `50/110 → 200/440` `< 0.02 K`, time-step convergence `< 0.10 K`, integrated energy balance error `5.9e-15`.

---

## Quickstart (Fresh Clone — One Command)

Starter-kit CSVs (`figure-s10-cw-mose2-eels.csv`, `movie-frame-pulse-map.csv`, `published-exposure-metadata.csv`, `figure-s5-pulse-schedule.csv`) are bundled as package fallback data under `src/mic3/starter_data/`, so every command works immediately from a fresh clone without manual setup.

```bash
pip install -r requirements.txt
pip install -e ".[dev]"

# Full reproducible pipeline (fetches TEM Movies S1 & S2 from Figshare if absent):
python -m mic3.cli --download-movies

# Adjustable single-pulse explorer (power in mW, pulse width in microseconds, optional beam offset):
python -m mic3.cli --substrate MoSe2 --power-mw 12.0 --pulse-width-us 300 --beam-offset-um 0.0

# Run full physics, numerical-convergence, energy-conservation, and CLI test suite:
pytest -q
```

Or open and **Run All** in [`notebooks/reproduce.ipynb`](notebooks/reproduce.ipynb).

---

## Submission Deliverables & Artifacts
- **2-Page Judging Summary:** [`SUBMISSION_SUMMARY.md`](SUBMISSION_SUMMARY.md)
- **2-Minute Video Script & Storyboard:** [`docs/VIDEO_SCRIPT.md`](docs/VIDEO_SCRIPT.md)
- **Full Technical Report & JSON Data:** [`results/report.md`](results/report.md), [`results/summary.json`](results/summary.json)
- **Literature Provenance (Valency MCP):** [`provenance/PROVENANCE.md`](provenance/PROVENANCE.md)
- **Figures (`results/figures/`):**
  - `fig0_hero_summary.png` — 6-panel executive summary & operating map.
  - `fig1_cw_eels_calibration.png` — Check 1 (0 mW conservation) & Check 2 (CW EELS fit, LOO-CV & 7-point residuals).
  - `fig2_pulsed_heating_cooling.png` — Heating/cooling trajectories, marginal 10–90% ranges, and paired pulse-width differences.
  - `fig3_2d_spatial_profile_stretch.png` — Separated film-side $\Delta T_{\mathrm{film}}$ vs. contact $\Delta T_{\mathrm{contact}}$ radial profiles & OAT/transfer sensitivity.
  - `fig4_tem_movie_annotations.png` — Annotated `9.2 mW` TEM frames (S1 & S2), `~0.7 nm` fringe profile, and registered 5-frame controls (`±15 px` ROI sensitivity).
  - `fig5_operating_design_map.png` — Waviks pulse-width × power operating design map with iso-temperature recovery band.
