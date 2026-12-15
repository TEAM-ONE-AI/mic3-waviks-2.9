# Literature-Grounded Decision Log (Valency MCP)

Each entry links a scientific question to the cited paper, relevant passage, applicable experimental conditions, and the concrete code or test decision changed.

## 1. Room-temperature lateral thermal conductivity and interfacial thermal conductance of monolayer MoSe2
- **Citation:** Zhang, X. et al., ACS Appl. Mater. Interfaces 7, 25923-25929 (2015) / arXiv:1509.07100 (https://doi.org/10.1021/acsami.5b08580)
- **Applicable Conditions:** Suspended and supported 1L CVD/exfoliated MoSe2, refined optothermal Raman, 300 K
- **Evidence Passage:** > For 1L MoS2 and MoSe2, the room-temperature thermal conductivities are 84 +/- 17 and 59 +/- 18 W/(m*K), respectively... Crucially, the interfacial thermal conductance is found to be of order 0.1-1 MW/m^2K.
- **Decision Changed:** Set MaterialParams.k_mose2_300=59.0 W/(m*K) (uncertainty +/-18) and g_int_mose2=0.5 MW/(m^2*K) (range 0.1-1.0 MW/m^2K) for rim contact resistance in src/mic3/thermal.py.
- **Recorded:** `2026-12-15T19:23:24.791478+00:00`

## 2. Thermal conductivity and interfacial conductance of CVD monolayer graphene (suspended vs supported)
- **Citation:** Cai, W. et al., Nano Lett. 10, 1645-1651 (2010) (https://doi.org/10.1021/nl9041966)
- **Applicable Conditions:** CVD monolayer graphene suspended over holes and supported on substrate, micro-Raman laser heating
- **Evidence Passage:** > We obtain room-temperature thermal conductivity and interface conductance of (370 +650/-320) W/m K and (28 +16/-9.2) MW/m^2 K for the supported graphene. Suspended graphene exceeds 2500 W/m K near 350 K and becomes 1400 W/m K at 500 K.
- **Decision Changed:** Set MaterialParams.g_int_graphene=28.0 MW/(m^2*K) and grounded supported/coated graphene conductivity prior around 300-450 W/(m*K) in src/mic3/thermal.py.
- **Recorded:** `2026-12-15T19:23:24.791672+00:00`

## 3. Suppression of graphene thermal conductivity by amorphous contact damping flexural ZA phonons
- **Citation:** Koniakhin, S. et al., Phys. Rev. B 95, 045418 (2017) / arXiv:1608.08856; Sadeghi, Jo & Shi, PNAS 110, 16321 (2013) (https://doi.org/10.1103/PhysRevB.95.045418)
- **Applicable Conditions:** Monolayer graphene in contact with amorphous film/substrate (analogous to amorphous PLD WSe_x precursor on graphene)
- **Evidence Passage:** > Interaction with an amorphous substrate drastically reduces phonon lifetime and completely suppresses the contribution of ZA phonons to heat conductivity, reducing total thermal conductivity by several times.
- **Decision Changed:** Used ZA-damped graphene conductivity k_graphene_susp_300=450 W/(m*K) (prior 250-800 W/mK) rather than pristine bare-graphene ~2500 W/mK when coated with amorphous WSe_x.
- **Recorded:** `2026-12-15T19:23:24.791757+00:00`

## 4. In-plane thermal conductivity and temperature dependence of suspended amorphous/low-stress SiNx membranes
- **Citation:** Ftouni, H. et al., Phys. Rev. B 92, 125439 (2015) / arXiv:1506.01838; Sikora, A. et al., Rev. Sci. Instrum. 83, 054902 (2012) (https://doi.org/10.1103/PhysRevB.92.125439)
- **Applicable Conditions:** Suspended LPCVD SiN membranes, 10-300 K, 3-omega Volklein method (comparable to 200 nm holey SiNx TEM grid)
- **Evidence Passage:** > Suspended low-stress silicon nitride membranes (50-400 nm) exhibit glass-like, stress-independent thermal conductivity (~2-5 W/(m*K) at 300 K) that increases monotonically with temperature.
- **Decision Changed:** Set MaterialParams.k_sinx_300=3.5 W/(m*K) (prior 2.5-10 W/mK) with glass-like T^0.35 scaling and Maxwell-Eucken porosity factor in src/mic3/thermal.py.
- **Recorded:** `2026-12-15T19:23:24.791821+00:00`
