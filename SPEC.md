# Scientific Specification — Challenge 2.9: Laser Heating in a TEM (Waviks, Inc.)

- **Challenge ID & Title:** 2.9 — How does pulse width change laser heating in a TEM? (Ben Wolf, Waviks, Inc., $500 Award)
- **Starter Data (`./data/starter/`):**
  - `start-here.html`, `published-exposure-metadata.csv`, `figure-s5-pulse-schedule.csv`, `movie-frame-pulse-map.csv`, `figure-s10-cw-mose2-eels.csv`
  - Published ACS Nano Liu et al. collection (`https://acs.figshare.com/collections/Understanding_Substrate-Guided_Assembly_in_van_der_Waals_Epitaxy_by_i_in_Situ_i_Laser_Crystallization_within_a_Transmission_Electron_Microscope/5409492` — movies `S1`: `nn1c00571_si_002.mp4` graphene, `S2`: `nn1c00571_si_003.mp4` MoSe2).
- **Required Deliverables (per Challenge README):**
  1. Runnable notebook/script with adjustable laser power (`P`, mW) and pulse width (`tau`, ms/us).
  2. Transient heat-transfer model for laser-heated amorphous WSe_x on suspended CVD graphene vs. CVD MoSe2 over holey SiNx (`2.5 um` hole, `4.5 um` pitch, `200 nm` thickness, `40 deg` tilt, `5.2 x 3.7 um` elliptical Gaussian spot at `785 nm`, absorbed power from Gaussian overlap & absorptance estimates `2.3%` graphene, `5–7%` MoSe2, `5%` precursor, `0.02%` SiNx).
  3. Model `9.2 mW`, `10 ms` pulse on both substrates (graphene and MoSe2), then rerun MoSe2 at `9.2 mW`, `300 us` pulse.
  4. Show heating & cooling curves + estimated end-of-pulse temperature range (`T`, K) with physical parameter uncertainty propagation (`kappa`, boundary conductance / `T_mount`, absorptance range).
  5. Mandatory sanity checks: zero-power baseline (`0 mW`) and continuous-wave (`CW`) reference calibrated/checked against `figure-s10-cw-mose2-eels.csv` (exciton-A thermal shift on MoSe2 at `77 K`).
  6. Show one annotated frame/region from each TEM movie (`S1` graphene, `S2` MoSe2) at `9.2 mW`.
  7. Concrete follow-up experimental recommendation (whether `300 us` at `9.2 mW` is worth testing on MoSe2) + name **one specific measurement** that could falsify/change the recommendation.
  8. **Stretch goal:** 2D/axisymmetric spatial PDE (`r, t` or `x, y, t`) estimating center-to-edge temperature difference `Delta T` at the end of `300 us` pulse and explaining whether spatial gradient / thermal stress changes the recommendation.
