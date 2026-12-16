# Can We Shorten TEM Laser Pulses 33-Fold While Retaining Most of the Heating?

**TEAM ONE — MIC Hackathon 3, Challenge 2.9 (Waviks, Inc.)**

**Yes, according to our EELS-calibrated, nonlinear 2D axisymmetric thermal model.** At `9.2 mW` on suspended monolayer $\mathrm{MoSe}_2$ coated with amorphous $\mathrm{WSe}_x$, shortening the laser pulse **33×** from `10 ms` to `300 µs`:
- **Retains ~74% (`[69–81%]`, 10–90% paired MC) of the peak temperature rise**, reducing hole-center temperature by **~64 K (`[49–77 K]`)** across 80/80 matched specimen draws.
- **Substantially cools the supporting $\mathrm{SiN}_x$ membrane** by **~56 K (`[41–70 K]`)**, because the 200 nm porous $\mathrm{SiN}_x$ window diffuses heat on millisecond timescales.
- **Cuts dwell time above `450 K` by ~70×** (`9.83 ms → 139 µs`): while `10 ms` nearly levels off (**94.8%** of CW steady state, `dT/dt = 1.8 K/ms`), `300 µs` terminates at **66.4%** of CW while still climbing at **`70.4 K/ms`** — directly testing whether crystallization starts *while the film is still heating*.
- **Preserves nearly the full in-film spatial temperature gradient** ($\Delta T_{\mathrm{film}} = T(0) - T(R^-) \approx 64\;\mathrm{K}$ `[40–94 K]` at `300 µs`, only `~6 K` smaller than at `10 ms`), because the 2.5 µm suspended film equilibrates in sub-microsecond time ($\tau_{\mathrm{hole}} \approx 0.03\;\mu\mathrm{s}$).

**We recommend testing `300 µs` at `9.2 mW` on $\mathrm{MoSe}_2$ as a randomized, sham-controlled early-transformation experiment** on fresh holes with identical exposure history, using blinded measurement of newly ordered precursor area (separated from pre-existing $\mathrm{MoSe}_2$ lattice periodicity and cumulative Se loss) as the decisive test.

> **2-Page Project Summary (PDF & LaTeX):** [`report/summary.pdf`](report/summary.pdf) · [`report/summary.tex`](report/summary.tex)

![Challenge 2.9 Executive Summary](results/figures/fig0_hero_summary.png)

---

## Key Quantitative Results (Starting from 298 K, Fixed-Composition First Pass)

| Case | Nominal $T(0)$ | MC Median `[10–90%]` | % of CW Steady State | End $dT/dt$ | Dwell $\ge 450\;\text{K}$ | Film Drop $\Delta T_{\mathrm{film}}$ | Contact Jump $\Delta T_{\mathrm{contact}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| **S1** Graphene (`9.2 mW`, `10 ms`) | 407.7 K | **404 K** `[381–425]` | **94.5%** *(414 K)* | 1.0 K/ms | 0 µs | **9.7 K** `[5.7–16.6]` | **1.1 K** `[0.8–1.6]` |
| **S2** $\mathrm{MoSe}_2$ (`9.2 mW`, `10 ms`) | 532.9 K | **548 K** `[514–594]` | **94.8%** *(546 K)* | 1.8 K/ms | 9.83 ms | **71.2 K** `[43.9–99.8]` | **27.6 K** `[15.4–49.5]` |
| **S2** $\mathrm{MoSe}_2$ (`9.2 mW`, `300 µs`) | 462.5 K | **482 K** `[448–533]` | **66.4%** *(546 K)* | **70.4 K/ms** | **139 µs** | **64.2 K** `[39.6–93.8]` | **26.4 K** `[14.5–47.3]` |
| **Paired (`10 ms − 300 µs`, 80/80 > 0)** | **−70.4 K** | **−64.4 K** `[48.7–76.8]` | — | — | **~70× shorter** | **−6.2 K** `[3.4–9.4]` | **−1.3 K** `[0.8–2.4]` |

- **Fixed-composition first pass & selenium loss (Liu et al., *ACS Nano* 2021, 15, 8638–8652):** Following the published study—where Se loss was measured across pulse batches and drives transient nonstoichiometric $\mathrm{WSe}_x$ intermediates via Ostwald's law of stages—our first-pass thermal model holds composition fixed and flags cumulative Se loss (alongside bare $\mathrm{MoSe}_2$ crystallinity at `0 mW`) when interpreting cumulative staircase movies `S1`/`S2`.
- **Mandatory Checks:** Zero-power baseline executes the full production PDE with **`0.00e+00 K`** drift. CW EELS bare-$\mathrm{MoSe}_2$ calibration (`figure-s10-cw-mose2-eels.csv`, 77 K mount) matches **`16.65 K/mW`** (published `~17 K/mW`) with model slope **`16.68 K/mW`** (`RMSE = 23.5 K`, leave-one-power-out CV `RMSE = 31.0 K`).
- **Numerical Rigor:** Machine-precision energy conservation (`5.9e-15`), production analytical isothermal-rim disk error `0.021%`, mesh convergence `50/110 → 200/440` `< 0.02 K`, time-step convergence `< 0.10 K`.

---

## Quickstart & Reproducibility (Fresh Clone — One Command)

All four starter-kit CSVs (`figure-s10-cw-mose2-eels.csv`, `figure-s5-pulse-schedule.csv`, `movie-frame-pulse-map.csv`, `published-exposure-metadata.csv`) are bundled directly under `src/mic3/starter_data/`, so every simulation and test runs immediately from a fresh clone without committing `/data`. The ~47 MB published TEM movies (Movies S1 & S2 from ACS Nano / Figshare) are downloaded automatically into `./data/movies/` when `--download-movies` is passed.

```bash
pip install -r requirements.txt
pip install -e ".[dev]"

# Full reproducible pipeline (regenerates results/summary.json and all figures; fetches Movies S1 & S2 if absent):
python -m mic3.cli --download-movies

# Adjustable single-pulse explorer (power in mW, pulse width in microseconds, optional lateral beam offset):
python -m mic3.cli --substrate MoSe2 --power-mw 12.0 --pulse-width-us 300 --beam-offset-um 0.0

# Run full physics, numerical-convergence, energy-conservation, and CLI test suite:
pytest -q

# Rebuild the 2-page LaTeX project summary (requires pdflatex):
make report
```

---

## Repository Structure

- **`report/`** — 2-page LaTeX project summary ([`summary.pdf`](report/summary.pdf), [`summary.tex`](report/summary.tex)).
- **`src/mic3/`** — Core codebase:
  - [`thermal.py`](src/mic3/thermal.py) — Nonlinear 2D axisymmetric finite-volume PDE, matched 0D RC model, CW EELS O'Donnell–Chen calibration & LOO-CV, paired Monte Carlo ensemble, operating design map, and production-solver verification checks.
  - [`movies.py`](src/mic3/movies.py) — Figshare downloader, scale-bar calibration, FFT phase-correlation registration, multi-frame `9.2 mW` controls (`0 mW`, `8.9 mW`, frames `76–80`), `±15 px` ROI-shift sensitivity, and `~0.7 nm` fringe line profiling.
  - [`plotting.py`](src/mic3/plotting.py) — Publication figures (`fig0`–`fig5`).
  - [`cli.py`](src/mic3/cli.py) — Single-command reproducible pipeline and adjustable single-pulse CLI (`scripts/run_analysis.py` convenience entrypoint).
  - [`data.py`](src/mic3/data.py) & `starter_data/` — Portable starter-CSV resolution with bundled fallback CSVs.
  - [`provenance.py`](src/mic3/provenance.py) — Literature-to-parameter provenance logger.
- **`results/`** — Regenerable structured outputs ([`summary.json`](results/summary.json)) and figures (`results/figures/fig0`–`fig5`).
- **`provenance/`** — Literature-grounded parameter decision log ([`PROVENANCE.md`](provenance/PROVENANCE.md), [`provenance.jsonl`](provenance/provenance.jsonl)).
- **`tests/`** — Physics, conservation, convergence, CW leveling, movie control, and fresh-clone CLI tests ([`test_thermal_physics.py`](tests/test_thermal_physics.py)).
