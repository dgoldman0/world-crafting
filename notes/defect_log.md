# Defect log: ExoPlaSim, CM1 with WRF-ELEC, SWAN and SWASH

This log lists the defects found while carrying four Earth-built models to Terluna's breathable Moon, from
2026-09-24 on. The defects fall into three classes:

- **(a)** upstream defects that the adaptation exposed;
- **(b)** Earth constants, units, geometry and fitted forms written into upstream code;
- **(c)** defects in Terluna's own adaptation and analysis.

A fourth section, **(d)**, lists inconsistencies in Terluna's record that this pass found and that are not yet
corrected there. The companion note `verification_record.md` describes the checks cited below.

## Conventions

**References.**
- Repository paths are Terluna's at commit 186b294. `climate/gcm/exoplasim_run.py:212` means line 212 of that
  file at that commit. The checkout at `/home/kir/Documents/Projects/terluna` (f03b839) differs from 186b294 only in
  `research/integration/five-branches.md`, so its line numbers match. Entries and findings that Terluna recorded
  after 186b294 (A9, B29–B35, C19, C20 and the updates to B18, B22 and B28) cite the Terluna commit and branch that
  record them, and their paths are at that commit.
- Upstream line numbers are those of the pinned sources:
  - CM1 r22.0: `cm1r22.0.tar.gz`, sha256 `05f990bb…6226`.
  - WRF-ELEC: MicroTed/wrf4-elec at `e43041b`.
  - SWAN 41.51: sha256 `325c229f…26bb`, as cited in `climate/waves/audit.md`.
  - SWASH 12.01: sha256 `c8a2e149…397f`.
- ExoPlaSim 3.4.2 is installed from PyPI and its PlaSim source is patched in place, so no pristine line numbers are
  available locally. Its routines are cited by name.
- Run and build folders are on the research drive, `/media/projectspace/terluna-research/`: `gcm-runs/`,
  `crm-runs/` and `cm1/build/`.

**Source marks.**
- **R**: Terluna's documented record. This means a commit message, a README, the decisions register, a data
  product, or a run or build record written by the runners.
- **S**: a finding of the main session's review of 186b294, recorded in this repository's `paper/notes/ideation.md`
  or in the brief for this note. It is not in Terluna's record.
- **V**: found or checked in this pass on 2026-10-17 by reading run records, build records and pristine upstream
  source. No model was run.
- **P**: found or checked in the pass of 2026-11-09 by reading the PlaSim source that Terluna's runs import
  (`exoplasim-twilight` on the research drive), the design runs' namelists and output and the pinned CM1 source, with
  arithmetic here. No model was run.
- **L**: found in the lab's own builds and test cases of the pinned sources during its ports, from 2026-11-11, with
  the source read. The entry names the commit that records it.

**Other terms.**
- "Default" is the runner's default at 186b294.
- An effect is the size the record gives. "Not quantified" means the record gives none.
- Climate numbers are conditional model results: they hold for Terluna's scenario and the models' remaining
  Earth-tuned parts.

## Summary

| ID | Model | Defect | Found | Fix: switch (default) | Effect on results | Status | Src |
|---|---|---|---|---|---|---|---|
| A1 | ExoPlaSim | `solang` Sun clock sweeps 392.5° and skips back 32.5° each model day | 09-29, be50d8b | `NSUNCLOCK` via `sun_clock` (`'synodic'`), 74fed6c | With A2, 328 of 373 W/m² reached 0° E; −8.3% to +17% along the equator | Fixed; reported upstream as ExoPlaSim issue #69 (open) | R |
| A2 | ExoPlaSim | `fixedorbit` default replaces the configured orbit with Earth's for 1 AD (23.695°) | 09-29, be50d8b | `fixed_orbit` (1), 74fed6c | 149 against 29 W/m² at 86°; Earth's seasons carried rain to 60° | Fixed | R |
| A3 | ExoPlaSim | 360-day year of 17,280 steps is not a whole number of 1,430-step model days | 09-29, be50d8b | `whole_lunar_days` (1), 74fed6c | Output means slipped 120 steps a year against the Sun | Fixed | R |
| A4 | PlaSim | Lowest model level reads up to ~20 K too cold in 0.8% of 3-day windows | 09-25, 86bfb63 | None; screen in analyses | Lowest-level analyses only; surface fields unaffected | Open | R |
| A5 | SWAN 41.51 | `KTETA` read uninitialised when depth breaking is off | 10-02, 8785f7e | Always `BREAKING CONSTANT 1.0 0.73` | Repeated Earth runs differed by ~2.5% in Hs; outputs excluded | Avoided, not patched | R |
| A6 | CM1 r22.0 | Threaded runs part from one another: RRTMG's longwave driver sets the spacing of a column's layers above the model's top in three module variables that its threaded loop shares, and a column takes another's spacing; the shortwave driver and `calcksquick` share further variables | 10-04, b85eb5c; located 11-30 in the lab's build | The lab's series, patch 13: the loops' `private` lists name the variables; one thread repeats without it | Paired multithread runs were separate realizations; longwave heating wrong by up to tens of percent where columns' tops differ in pressure | Fixed in the lab's series; unpatched in Terluna's builds and upstream | R |
| A7 | WRF-ELEC | No conduction by default; ion charge persists for weeks in month-long runs | 10-05, e09aa30 | `leakage` (lunar 1), 4499e35 | ~20 kV/m at the ground over the whole box; lightning unchanged | Fixed for lunar runs | R |
| A8 | WRF-ELEC `lightmsz` | Channel reach marked only above threshold `scth` | 10-05, a5205d2 | Flash log takes reach from charge handed to ions | 13 flashes logged no reach | Fixed (logging) | R |
| A9 | CM1 r22.0 | Simple boundary layer (`ipbl = 2`) hands the solver its tendencies multiplied by the air's density | 10-21, Terluna `domain/climate` 13e7123 | `ipbl2_per_mass` (0): the lab's series, patch 01, from Terluna's build `moon_omp_rain_law_pbl` | Boundary layer took 1.32–1.35× the surface's evaporation and 1.46–1.51× its sensible heat; 51 of Terluna's 59 CM1 runs, every reported ring and box among them | Fixed in the lab's series, before any lab run; fixed in Terluna's new builds | R |
| A10 | ExoPlaSim, low-I/O output | `hus` in the mean output is the humidity held from the last output step, where every other field is a mean; the held field is absent from the restart, so each year file's first record holds about 2% of the vapour | 10-27, Terluna `domain/climate` 984606a5 | None in the model; a reader's rule (Terluna's `climate/gcm/year_files.py`, the lab's `python/climate/gcm/year_files.py` since 11-16) | Read as means, the records misplace the humidity by half an interval, and two windows in every 120 meet air about half as humid | Open in the model; read by rule in Terluna and in the lab; the true mean as a further output still to port | R, P |
| A11 | CM1 r22.0 | The MM5 surface layer (`sfcmodel = 2`) sets its roughness lengths for heat and moisture over water alone and copies them to the output at every point, so `z0t` and `z0q` over land hold unset memory | 11-11, `lab` 3174a0e | None; a reader takes both over water alone | Output and domain averages alone: NaN or 9.5 × 10²² m over land in the lab's test builds; the model reads neither back, and no analysis of Terluna's or the lab's reads either | Open | L |
| A12 | CM1 r22.0 | After a restart the large-scale nudging counts its windows again from the first, one a step, since the restart files keep no count (`lsnudge.F`, `solve1.F`) | 11-17, the lab's port of the damped gravity wave | `nudge_window_by_time` (0): the lab's series, patch 12, moves the count on at each step until the window holds the step's time; `gcm_site` writes it on for every forced case; the lab's job wrapper also writes each segment's windows from its start | Each one-day segment of Terluna's boxes after the first nudged its wind and held air toward earlier windows for as many steps as windows had passed: 35 steps, 47 minutes of model time, at the sea box's thirtieth; under a coupled wind, the damped gravity wave or the weak temperature gradient, the box's own ascent answers those windows too | Fixed in the lab's series; open upstream | L, R |
| A13 | CM1 r22.0 | The restart files keep none of the radiation's diagnostics, so a restarted run writes the fluxes at the top and the ground, the cloud's forcing and fraction and the Sun's angles unset until its next radiation call | 11-18, the lab's fix of A12 | None | The model's state and every output after the next radiation call agree with the run done whole; the field outputs and domain means a run writes between a restart and that call carry the unset values. Checked on 11-29: zero records behind Terluna's radiation readings fell inside the interval, while any restarted lunar run shares the path, so version 3 of the paper counts it among the fourteen released-code defects | Open; on the restarted path | L |
| A14 | ExoPlaSim 3.4.2 | Two clocks: the dynamics, and the physics' tendencies they carry, step `sidereal_day/ntspd` seconds (`delt` = 2π/`ntspd` in units of the rotation, `ww` = 2π/`sidereal_day`), while the physics' own clock, the surface, the slab sea and the Sun step `deltsec` = `day_24hr`/`mtspd` (plasim.f90) | 11-18, the lab's column driver | `NDYNSTEP` via `dynamics_step` (`plasim`): the lab's series, patch 22, steps the dynamics by the physics' step, `delt` = `ww` × `deltsec` | 0.27% on Earth's control; on the Moon the air advances 1,651 s a step against the ground's, the sea's and the Sun's 1,800 s, so that it lives a 27.3-day day under a 29.5-day Sun; on a 1.026-day Mars 0.50% more than the ground, where `ntspd` rounds the solar day's steps down. Each part balances its own rates, so the error falls on timing. Sized on 11-30 on the Open Moon: with the fix the lab's GCM ran 0.53 K cooler over years 6–10 of ten, with 5.7% less column vapour and its rain within the noise. At the shield's full light the run without the cold cloud's factors, repeated on the physics' step, shows no break of the net flux and keeps the southern middle troposphere moist through ten years, where PlaSim's step broke in year 7, and stands 3.9 K below the baseline's run by a steady cooling (12-10, `lab` section 34; by the winds the polar wave's drift at the old clock is gone, 0.2 m/s at each pole, and the northern jet holds 17 to 21 m/s). On the baseline at full light the fix costs 0.6 K in year 10, removes the baseline's own weak swing and leaves its net flux rising more slowly in the later years (12-10, `lab` section 35) | Fixed in the lab's series; the standard of the Open Moon's GCM runs since 12-10 (`design_corrected`), opt-in elsewhere; sized on the Open Moon; the model's default and the paper's count are the author's; open upstream | L |
| A15 | ExoPlaSim 3.4.2 | PlaSim turns each damping time τ into a rate of its scaled time with the 24-hour day, `day_24hr/(TWOPI*τ)`, while its scaled time runs on the sidereal day (`ww` = 2π/`sidereal_day`), so a stated τ acts over τ × `sidereal_day`/`day_24hr` of real time: the horizontal diffusion's four times, the Rayleigh friction `tfrc`, the Newtonian cooling `restim` and the top sponge `dampsp` (plasim.f90) | 11-29, the review of every use of the step for patch 22 | `NDAMPTIME` via `damping_times` (`plasim`): the lab's series, patch 23, converts each of the seven times with the sidereal day, `sidereal_day`/(2π τ) | 0.27% short on Earth's control and 2.6% long on Mars; 27.3 times long on the Moon, where the diffusion's 0.2, 1.1, 5.6 and 0.1 days at T21 act over about 5.5, 30, 153 and 2.7 days and Terluna's friction of 20 and 100 days over 546 and 2,732. Sized on 11-30 on the Open Moon: with the fix the lab's GCM ran 7.5 K cooler over years 6–10 and 10.5 K cooler once near level by year 30, with no frozen surface, the flow aloft nearly stopped and the sea site's rain moved into the night; three quarters of the cooling comes through the top levels' friction. Alone at the shield's full light under the fitted table and the physics' step, the conversion with the diffusion at its stated times and the friction at the lengths it acted over leaves the baseline 1.9 K colder in year 10 and still cooling, with a drier middle air and both cells stronger (12-10, `lab` section 37); with every time of the diffusion at ten times its statement the surface stands 0.2 K below the baseline's without the nonlocal layer and 0.3 K below with it in year 10, one tenth of the stated times' cooling, with the middle air, the cells and the response near those under PlaSim's conversion, and by the rules' grading the design run can take that form (12-10, `lab` section 39). On a grid twice as fine, T42, from a cold spin-up that still warms, the three forms part in another grouping: in year 10 the stated times stand 1.1 K and ten times 1.3 K below PlaSim's conversion, each form colder than each T21 form and drier in the middle air, and the stated times alone leave a tail free of marks (12-11, `lab` section 40) | Fixed in the lab's series, opt-in; sized on the Open Moon, with its parts, its settling and a sweep of the times; the Open Moon's study takes it with the diffusion at its stated times and the friction stated at the lengths it acted over, and the paper's version 2 counts it (30 November 2026); the model's default stays PlaSim's conversion; open upstream | L |
| A16 | PlaSim (`lwr`) | The surface's reflected infrared, (1 − ε) of the downward flux at the ground, enters the upward flux at each layer's top and stays out of the ground's own net flux, so the ground keeps what the lowest layer loses | 12-05, the lab's reading of the lunar longwave correction (section 22) | None; a refitted `lwcorr.dat` could give the ground a row | Over the Open Moon's sea (ε 0.98) 9.7 W/m², most of the sea's excess over land in B18's lowest row; on Earth about 6 W/m² over sea, its part in B50's 7.0 W/m² of uptake unread | Open; found by reading, with no run | L |
| A17 | PlaSim (`icemod.f90`) | Below the 0.10 m minimum ice thickness (`xmind`), `skintemp` assigns the full incoming atmospheric heat flux to melt (`xqmelt = xheat`) while `mkcflux` simultaneously copies the same flux into conduction (`xcflux = xheat`), and `subsnow` adds any unused balance of `xqmelt` to `xcflux`, counting the flux twice on thin bare sea ice | 12-13, the lab's sea-ice coupling checks (`models/exoplasim/check_ice.f90`, `lab/design/open_moon_seas.md`) | `thin_ice.fix` (or `ocean.mode`) via optional `models/exoplasim/patches/studies/sea-exchange.patch`, zeroing `xcflux` ahead of `subsnow` when `0 < xiced < xmind` | A 20 W/m² pulse on 5 cm sea ice drove 40 W/m² of melting or freezing before repair against 20 W/m² after, leaving a maximum pulse residual of 2.9 × 10⁻¹³ W/m²; on the 50 m freshwater Open Moon slab over years 61–70 the fix moved global mean surface temperature from 10.884 to 10.889 °C and raised peak ice thickness from 1.15 to 1.28 m | Fixed in the optional sea-exchange study patch; open in the standard series and upstream | L |
| B1 | CM1 | `g = 9.81` in dynamics, RRTMG, CAPE and Morrison; Morrison fall speeds and caps at Earth's g | 09-27, 16319e1 | `TERLUNA_G` build constant, which the namelist's `world_g` replaces in the lab's series (patch 06, default the build's value); fall speeds × (g/9.81)^((B+1)/3) | Required for any lunar run | Fixed | R |
| B2 | WRF-ELEC NSSL | `gr = 9.8` twice; fall-speed laws at Earth's g | 10-02 a21a615; 10-04 6027230 | `TERLUNA_G`, still compiled in beside the lab's patch 06; same scaling | Required | Fixed | R |
| B3 | WRF-ELEC NSSL | Rain and cloud-ice ventilation tied to Earth fall-speed coefficients | 10-06, 1fa7f41 | Scaled at 11 places; no switch | Lunar rain evaporated 1.3–1.5× too fast | Fixed | R |
| B4 | WRF-ELEC | Breakdown field capped at 180 kV/m | 10-04, bf2fa5e | `lightning` 4 (lunar 4), 62b4c1e | Cap active below ~36 km in lunar air (44% at the ground) | Fixed for lunar runs | R |
| B5 | WRF-ELEC | Ground strike when a channel reaches air warmer than −7 °C; stopping field 0.15 of breakdown | 10-05, 54ea2b2 | Rule kept as upper bound; leader crossing `var1` (lunar 1 kV/m), ac55dc2 | Ground strikes from none to a fifth of flashes | Bounded | R |
| B6 | WRF-ELEC | 0.75-s sub-step tuned to Earth's 500-m layers and fall speeds | 10-04, 13c839e | `substep_s` (lunar 6.8 s) | One 8-s sub-step per step in the boxes | Fixed | R |
| B7 | WRF-ELEC | Other Earth calibrations: 50 MV, 10 kV/m, 0.9/0.8 of breakdown, 200 V/m, NOx yield, Earth conductivity table, laboratory charging laws | 10-04 to 10-05 | Retained; Takahashi law tested | Polarity depends on the charging law | Open | R |
| B8 | CM1 RRTMG | Earth's trace gases, CO₂ by calendar year, ozone profile | 09-27, 16319e1 | Design CO₂ and O₂ compiled in, which the namelist's `world_co2` and `world_o2` replace in the lab's series (patch 06, defaults the build's values); others zero | Required | Fixed | R |
| B9 | CM1 RRTMG | Uses the Sun's own spectrum, not the shield-filtered one | 09-29, 36e29c4 | None | 5 W/m² of clear-air absorption at 0° E | Open | R |
| B10 | CM1 | Earth-day soil, solar day, damping time and PBL length; Earth's Ω and radius in the beta plane | 09-27, 16319e1; beta plane V | Soil 5–80 cm, its top layer from `soil_dz1` in the lab's series (patch 07, default 0.05 m); `var16`–`var19` Sun, its declination from `sun_decl` there (patch 08, default 0); scaled `rdalpha`, `l_inf`; beta plane bypassed | Required; beta plane reaches no result | Fixed or bypassed | R, V |
| B11 | PlaSim | Convective cover counts rain per model day (29.8 Earth days) | 09-25, 86bfb63 | `CONVDAY` via `convective_day_s` (86400) | +0.42 cover; Moon 1.6 K warmer when fixed | Fixed | R |
| B12 | PlaSim | CCM3 cloud water falls off with geometric height on an Earth scale | 09-25, 071f5ce | `CWGREF`, `CWSCALE` via `cloud_water` (`'earth_path'`) | High cloud waterless; Moon 2.5 K warmer when fixed | Fixed | R |
| B13 | PlaSim | Earth's horizon slant factor of 35 (Moon: 13.5 for water, 7.1 for air) | 10-14, 2ac4359 | `ZMLUNAR`, `ZMAIRLUNAR`, with `--twilight` (`full`) | Part of B14; not separated | Fixed | R |
| B14 | PlaSim | Flat, sunlit-only radiation columns | 10-14, 2ac4359 | `NTWILIGHT`, `NTWILW` (`--twilight full`), 55e5020; each layer's terms in the clear sky above it, `NTWLCLEAR` (b73fa08; the lab's patch 15, opt-in) | −0.65 K over 20 years (first ledger); the clear share about −1 K more on the 301 K ledger | Fixed | R |
| B15 | PlaSim | No CO₂ or O₂ in the shortwave bands | 10-14, 6a16d63 | `NGASBANDS` (`--gas-bands`, on), 55e5020 | With B14, 292.0 K (−2.9 K), 7.6% less rain | Fixed | R |
| B16 | PlaSim | Rayleigh coefficient normalised to a 5772 K blackbody that `solarini` lays on PlaSim's own wavelengths and integrates over the star file's: 0.274 for the unfiltered Sun, where PlaSim's Earth value is 1.0, and 0.214 for the Open Moon's filtered Sun; water continuum fitted on Earth | 09-25, 0a33f3c; the cause in the code 12-02, on the lab's Earth control | `RAYSCALE` (2.237), `TH2OC` (0.004): calibration; an Earth-like control states `RAYSCALE` as the reciprocal of the coded coefficient, 3.6522 for the lab's Sun | Uncalibrated run passed 310 K; the Earth control at `RAYSCALE` 1 held 5.0 K more over years 6–10 than at 3.6522 | Calibrated on the Open Moon; restored by the stated scale on the Earth control; a patch to `solarini` is proposed | R, L |
| B17 | PlaSim | Lacis–Hansen water absorptivity fitted to Earth's water paths | 09-29, be50d8b | `SWH2OSCALE` (1.292): calibration | Air absorbed 8 points too little; fix cut rain 18% | Calibrated | R |
| B18 | PlaSim | Sasamori longwave cools the low air too much and the high air too little | 10-17, a822183 | `NLWCORR` (`--longwave-correction`, off): calibration | With B19, 306.5 K (+11.5 K) | Opt-in; open; the lunar tables' reference reads the outgoing infrared about 15 W/m² low, and the table takes a refit (12-05, `lab` section 22); the lab's tool fitted two tables (12-05); under the one without the ground's term `base` settles 15.6 K colder, and the table leaves 10 W/m² at the top of that state (12-06, `lab` section 23); under it 300.3 K holds at a sunlight scale of 0.9925, where the table leaves 6 W/m² at the top, and a table fitted there asks for a scale near 1.03, beyond the shield's light (12-06, `lab` section 24); by arithmetic on the three states rows held fixed leave at most 1.9 W/m² at the top, where rows scaled with T⁴ leave 5.7 to 15.4 W/m², and neither form holds by layer (12-06, `lab` section 25); on the Earth control fixed rows leave at most 0.6 W/m² at the top where rows scaled with T⁴ leave 3.2 W/m², exponents up to 3 pass, and fixed rows leave 7 W/m² in the lowest layer of the southern polar band where scaled rows leave 4 W/m² (12-06, `lab` section 26); run at the shield's full light under a table fitted on the held state, the baseline configuration heads for 298.7 K with rows scaled with T⁴ and 298.2 K with rows held fixed, 1.6 and 2.1 K short of 300.3 K, each table holding on its run's state, and on Earth rows held fixed hold at the top and leave 7.5 W/m² in the lowest layer of the southern polar band (12-06, `lab` section 27); the design configuration with Terluna's cold-cloud factors, run at full light under the same fixed rows, stands at 291.1 K in its tenth year, 9.2 K short and still cooling, with 1.6 mm/day of rain, the table holding at the top of that state and leaving up to 6.9 W/m² in a layer (12-06, `lab` section 29); without the factors the three corrected settings alone stand at 294.1 K in year 10, 4.4 K below the baseline configuration's run and still cooling, after the middle troposphere south of 30° S dries from year 7, so that of the 7.5 K between the two runs the settings' share is 4.4 K and the factors' 3.1 K (run 12-06, read 12-10, `lab` section 31); repeated on the physics' step that run shows no break through ten years and stands at 294.7 K in year 10, 3.9 K below the baseline's run and cooling 0.6 K a year (12-10, `lab` section 34; by the winds the jets hold, the polar wave's drift at the old clock is gone and both cells run half again as strong as the baseline's by years 9 and 10); with the baseline repeated on the same step, the step's own share is 0.6 K and the three corrected settings' share 3.3 K in year 10 (12-10, `lab` section 35); apart under one clock, the corrected damping alone leaves the baseline 1.9 K colder in year 10 and the nonlocal boundary layer alone 0.5 K, 1.0 K less than both together (12-10, `lab` section 37); with the diffusion at ten times its stated times under patch 23's conversion the configuration with the nonlocal layer stands 0.3 K below its partner under PlaSim's conversion in year 10, and by the rules' grading the design run can take that form (12-10, `lab` section 39) | R, L |
| B19 | PlaSim | Liquid-water optics for all cloud | 10-17, 9e30a1f | `NICEOPT` (`--ice-optics`, off); for the cold cloud's water and crystals at the world's gravity, `ZICEWF` and `ZICERF` (1 on every level): the lab's series, patch 26, after Terluna's factors of 20 October 2026 (f9994921); `switches.cold_cloud`, off by default | High cloud's net warming 12.4 → 5.7 W/m² | Opt-in | R |
| B20 | PlaSim | Saturation over liquid at all temperatures; Earth's spacing of the top levels | 10-17, 9e30a1f | None | High cloud starts at 136–149% of ice saturation | Open | R |
| B21 | PlaSim, CM1 | Constant gravity and a thin shell in the dynamics | S | None | Not quantified; g is 5.4% lower at 48.6 km; the air over a square metre of ground exceeds p_s/g by about 12% | Open | S, V, P |
| B22 | CM1 RRTMG | Reference pressures stop at 1053.63 hPa; deeper layers extrapolated | S | None | Lowest ~7 km over the sea extrapolated; measured offline, 0.002–0.003 K a day in the lowest layers | Harmless for this air | S, V; R (6f7d7b0) |
| B23 | CM1 RRTMG | Ice optics end at 140 µm | 10-04, 0b9507d | Size passed to radiation capped at 140 µm and logged | Crash at day 6.45 avoided; capped ice 7% optically too thick in the main run | Mitigated | R |
| B24 | SWAN | AGROW knee fixed at 1 Hz | 10-02, 8785f7e | Patched knee at g/g_ref Hz | Similarity error 5.44% → 0.303% in Hs | Fixed | R |
| B25 | SWAN | Air density fixed at 1.28 kg/m³ | 10-02, 8785f7e | Patched to 1.40390 kg/m³ in the coupled build | Not quantified | Fixed in coupled build | R |
| B26 | SWAN | INIT 2-s period; ST6 and exact-XNL paths at Earth's g; Earth radius default | 10-02, 8785f7e | Bypassed or set by input | None in the selected configuration | Avoided | R |
| B27 | SWAN, SWASH | Earth-calibrated laws: Wu drag, Komen, AGROW coefficient, breaker index 0.73, SWASH breaking 0.6/0.3 | 10-02 to 10-03 | Retained | Not quantified | Open | R |
| B28 | CM1 Morrison | Rain's mean diameter capped at 2.8 mm and breakup begun at 0.3 mm, Earth's values | 10-17 | `brkup_gscale` (0), with `brkup_rhor` and `brkup_rhoexp`: the lab's series, patch 03, from Terluna's `RAIN_LIMITS_PATCHES` (dd89cef, 8b55847); patch 04 adds the solver's fall law and the world's self-collection rate (`rain_fall_law`, `rain_selfcoll`; 5a44e5e) | Lunar limits: rain at the ground 33 → 63 mm a lunar day, evaporated share 86% → 48%, air at 2 m +1.47 K | Scaled in the lab's series, off by default, before any lab run; scaled in Terluna's builds | S, V; R |
| B29 | PlaSim | Kuo-type deep convection rains a column's moisture supply wherever an undiluted surface parcel is buoyant | 10-21, Terluna `domain/climate` f07ad8d | `NPRC` (1): the lab's series, patches 18 to 20, the simplified Betts–Miller scheme of Terluna's design runs at 2 (`switches.convection`). In Terluna also the mass-flux scheme (`nprc` 3) | Near-side Sea rains 2.9 mm/day after midnight against CM1's 0.14–0.17; upper air within 1.3 K of the undiluted adiabat, where CM1's mixing updrafts hold theirs 3.0–6.3 K below | Open: the Betts–Miller scheme an option in the lab's series, Kuo's the default; no setting of either scheme has matched CM1 at both sites | R |
| B30 | PlaSim | Falling rain evaporates by one constant (`gamma` 0.01 in `rainmod.f90`), with no drop size or fall speed | 10-21, 05b1384 | `NEVAPPREC` 2 (PlaSim's own 1 the default), with the six `RDROP` entries and the table `lab_rain_law.txt`: the lab's series, patch 14, rain evaporated from its drops' sizes and fall speeds (Terluna's `rain_drops.py`, 8e805f60, f5f767fa). In Terluna also `--rain-evaporation`, which sets the constant | PlaSim evaporates 29% of its rain against 61% in CM1's boxes; matching takes 0.027 over the sea and about 0.046 over land. With the drops' sizes Terluna's column gives 0.96–1.05 of CM1's column evaporation on three boxes | Replaced in the lab's series, off by default until the Earth control's test; replaced in Terluna's design runs | R |
| B31 | PlaSim | Ten σ levels set for Earth: on the Moon the lowest layer spans 0–1.73 km and one layer 6.4–13.7 km | 10-26, 697ac36, a75fd47 | `levels` (10, the released model's own): a table of a scale height, the released half levels kept and the heights of those below generates a world's set, written as `NEQSIG` −1, `SIGH` and `TFRC`, with a conservative restart remap; no patch (`python/climate/gcm/levels.py`, from Terluna's `levels.py`). In Terluna: 14- and 15-level sets (`--levels`) | The lowest layer averages away 1.4–2.3 kJ/kg of surface-layer moist static energy; CM1's 6 km night boundary layer and 7–8 km cloud tops fall inside one layer | A set generated for the world in the lab, the released ten by default, before any lab run on one; fifteen levels in Terluna's design runs | R |
| B32 | PlaSim | Vertical diffusion's mixing lengths (160 m for momentum, 438 m for heat and vapour) and 1 m/s wind floor | 10-26, b182515; compared 10-27, 21d98fc; tested in the lab's column 11-30 | The lengths: none yet; the stretched lengths and a floor of 0.1 m/s in the diffusion, tested in the lab's column, miss the sea night's mark (`lab/validation/column_mixing.json`). A nonlocal boundary layer beneath the diffusion: `NPBL` (0), the lab's series, patch 24, Terluna's scheme of 6d0c707, which in the lab's column meets the mark at the sea site by night and mixes the day's lowest levels past CM1's (`lab/validation/column_nonlocal.json`), and in a GCM run of ten model years meets the night's mark with the global climate within the baseline's noise, the boundary layer deeper than CM1's in every quarter and the land site's afternoon rain halved (`lab/validation/gcm_nonlocal.json`). The floor in the surface transfer: `NGUST` (0), the lab's series, patch 12, Beljaars's gust with a least wind of 0.1 m/s | Over the sea after midnight CM1's October box mixes to 6.5 km and the GCM to 4.3 km, while Terluna's later sea boxes stand at 3.2–5.0 km; in every box the vapour falls less with height than in the GCM; through the day CM1 carries 28–112 W/m² of vapour through 5.2 km where PlaSim's median diffusivity is 0.1–0.3 m²/s | The lengths open; a nonlocal layer in the lab's series, off by default, tested in the column and in a GCM run, its place in the Open Moon's runs awaiting the author's decision; the floor in the surface transfer replaced by the gust in the lab's series and in Terluna's design runs, and kept in the vertical diffusion's wind shear; alone under the physics' step at the shield's full light under the fitted table the nonlocal layer leaves the baseline 0.5 K colder in year 10 through 0.02 more cloud cover, with the baseline's cells, middle air and response kept (12-10, `lab` section 37) | R |
| B33 | PlaSim | Free-convection constant over water, 0.0016 m s⁻¹ K⁻¹ᐟ³, from a tank law that scales as (g/p_s)^⅓ | 10-26, b182515 | `NGUST`, `NSIMW` (0, 0): the lab's series, patches 12 and 13, Beljaars's gust with similarity over ice-free water, which drop the term (Terluna's `surface_gust.py`, `surface_similarity.py`). In Terluna also `cfree`, `--free-convection lunar` (0.00083), which has no patch here | Near-side Sea's evaporation 3.82 → 3.62 mm/day at the lunar constant (CM1 2.98), global evaporation and rain 3% lower; with the gust the site's transfer coefficient for vapour falls to 0.67 of the baseline's | Replaced in the lab's series, off by default until the Earth control's test; replaced in Terluna's design runs | R |
| B34 | PlaSim | Shallow convection's tops capped at 700 hPa | 10-25, 1d05c3d | `NSHCAP_BM` (0): the lab's series, patch 20, the top within the simplified Betts–Miller scheme's depth test, a share of the surface pressure, above the cloud's base (Terluna's `--sbm-shallow-cap`, ea1b62f) | Near 28 km in the Moon's air, to which a column too dry to rain mixes; below 700 hPa of surface pressure every shallow top at the second-lowest level; in Terluna's two fourteen-level years the cap moved the global ground under 0.05 K | Repaired for the Betts–Miller scheme in the lab's series, on with it by default; Kuo's scheme keeps 700 hPa | R, L |
| B35 | CM1 r22.0 | The MM5 surface layer's gust over water, √Δθv m/s, has no gravity in it; over land the same scheme takes Beljaars's gust from the build's gravity | 10-28, Terluna `domain/climate` 238638f | `gust_over_water` (0): the lab's series, patch 02, from Terluna's `GUST_PATCH` | Raised the sea box's surface wind 1.6–1.8 times, where Beljaars's gust, computed from the box's own fluxes, raises it 1.1–1.2 times; every CM1 run over the seas behind the paper's first released draft | Fixed in the lab's series, before any lab run; fixed in Terluna's new builds | R |
| B36 | PlaSim | Horizontal diffusion's damping times at the truncation scale, 0.2–5.6 Earth days, Earth's for T21 | 11-09 | None | The Moon's smallest wave is 3.7 times shorter than Earth's and, under A15, damped 27.3 times more slowly than stated. By the lab's runs of 11-30 that leaves the kinetic energy and the humidity's variance high to the truncation; at the stated times the Moon's spectrum falls over the last five wavenumbers as the Earth control's does, and its smallest waves turn over in about the time Earth's do, so the evidence stands with the stated times, acting as stated. At T42 the Moon's run at the stated T42 times alone leaves a kinetic tail free of marks, as at T21 (12-11, `lab` section 40) | Open | P |
| B37 | PlaSim; CM1 set-up | A slab sea 50 m deep, Earth's seasonal mixed layer; CM1's sea boxes hold its mean temperature | 11-09 | `MLDEPTH` (50 m) | The sea site's surface swings 0.63 K through the lunar day; 2.5 to 5 times that in a layer of 10–20 m, by estimate; Terluna's calm column reaches 37.1 °C where the slab shows 30.9 °C | Open | P, R |
| B38 | CM1 Morrison | Cloud turns into rain at Earth's rates: Khairoutdinov and Kogan's autoconversion and accretion carry no gravity | Limit noted 10-17; sized 11-09 | `rain_autoconv_fac`, `rain_accr_fac` (1 each): the lab's series, patch 05, the lab's own | By scaling, rain forms about 6 and 3 times too readily in each passage through a lunar cloud; in one lunar box in radiative–convective equilibrium the factors give 9% more rain and a net cloud effect at the top 0.5 ± 0.5 W/m² lower (12-11) | A switch in the lab's series, off by default; measured in one box, unmeasured in the forced boxes | V, P, L |
| B39 | PlaSim, `NPRC` 2 | The simplified Betts–Miller scheme relaxes over 2 h, Frierson's value for Earth | 11-09, `lab/design/gap_series.md` | `TAU_BM` (7,200 s): the lab's series, patch 18; the writer's `relaxation_s` takes "similarity", the time scaled by rule 9 | Unmeasured; 12.25 h for the Open Moon at 295 K by similarity | Open: the similarity an option, 7,200 s by default; registry B39 warns | P, L |
| B40 | CM1 r22.0 | CAPE, CIN, LCL and LFC in the output are those of a parcel mixed over the lowest 500 m at every gravity | 11-11, `lab` 3174a0e | None | Terluna's box analyses read CM1's CAPE and inhibition; at the Moon's gravity 500 m is about a hundredth of the scale height, and a sounding whose second level stands above it gives the lowest level alone | Open | L |
| B41 | PlaSim | Roughness lengths set for Earth: Charnock's 0.018 with a floor of 1.5 × 10⁻⁵ m over the sea, 10⁻³ m over sea ice, 2 m over land | 11-16, the lab's port of the wind at 10 m | None; over ice-free water with `NSIMW` 1 (the lab's patch 13) the similarity's own roughness, which patch 17's wind at 10 m takes too | Unmeasured; they set PlaSim's neutral transfer coefficient and the log of the wind at 10 m, and at 2 m/s in neutral air over the sea PlaSim's roughness stands at 0.4–0.5 of the similarity's | Open | L |
| B42 | PlaSim, `NPRC` 2 | The simplified Betts–Miller scheme's reference humidity 0.7 and the depth test's 200 hPa, Frierson's and the IFS's values for Earth's convection | 11-17, the lab's port of the scheme | `RH_BM` (0.7); `DSIGDEEP_BM` (0), which the writer sets to 200/1013.25 of each column's surface pressure | Unmeasured as such; on CM1's sea column the scheme rained only at a reference humidity of 0.6 or less (Terluna) | Open | L |
| B43 | CM1 r22.0, `ipbl = 2` | The boundary layer's depth by the bulk Richardson number against a critical 0.125 (`sfcphys.F`, `gethpbl2`), a value fitted to Earth's layers | 11-17, the lab's port of the damped gravity wave; Terluna's audit of its wave's boxes | None | Unmeasured; the coupled wind's base (the lab's patches 10 and 11) and the table's cut take this depth, which on Terluna's land box swung from 0.06 to 8.4 km over the lunar day | Open | L, R |
| B44 | CM1 forcing (`gcm_site`), the weak temperature gradient | Its least stability, Edman and Romps's 0.01 K/km, a guard set in Earth's tropics, where the free troposphere holds about 3 K/km; Daleu et al. take 1 K/km, and both apply the coupling above a fixed height of Earth's boundary layer, 1 km or 850 hPa | 11-18, the lab's port of the weak temperature gradient | `lsw_stab_min` (0, read with `lsw_coupling` = 2; the lab's patch 11), which `gcm_site` writes at 0.01 K/km times the world's gravity over 9.81 m/s², 1.66 × 10⁻⁶ K/m on the Moon; the base the boundary layer's depth (B43) | Unmeasured in a run; on the sea box's first window the floor binds at none of 69 levels, and the GCM's near-neutral air at 0.4–2.35 km, 0.013–0.072 K/km, turns a departure of 0.1 K into 0.14–0.72 m/s where the base falls below it | Open: a setting, scaled by gravity by default | L |
| B45 | PlaSim | The equinox held at one place in the orbit: `solang` places the Sun from two constants of a run, the mean longitude at the equinox and the perihelion's longitude from it, as suits Earth, whose equinoxes regress once in about 26,000 years | 11-08, Terluna 39ac7f0c | `PRECYEARS` (0), `PRECSTEP0` via `equinox` (`held`): the lab's series, patch 25, turns the equinox once around the orbit in the world's stated period and carries the count's step in each restart | On the Moon, whose spin axis precesses with its orbit's node once in 18.6 years, one pole has the summers at perihelion throughout, where each pole has them for half of every 18.6 years. Five model years with the equinox regressing left the global surface temperature and the rain within the noise, −0.006 K and −0.7%; the poles' seasons are unread | Fixed in the lab's series, opt-in | R; L |
| B46 | PlaSim | The stratiform cloud's critical humidity laid on σ: `rainini` sets max(0.85, σ, 1 − σ), which near the ground reads 0.92–0.99 across 50 to 650 m of Earth's air and across 0.3 to 4.3 km of the Open Moon's | 12-02, `lab` 673aabc | None adopted; `RCRIT` is a namelist array, whose lowest entry the writer states (`surface_cloud_rcrit`) | With the rule laid by height the lunar run with an undiluted parcel held 0.036 of cover below 4.3 km against 0.020, absorbed 1.40 W/m² less sunlight and was 0.38 K colder over years 6–10; the cloud's answer to the parcel's mixing kept its sign and size | Open; PlaSim's values stay in the lunar runs | L |
| B47 | PlaSim, the Earth control | One layer for the low cloud on the released ten levels: one full level, σ 0.924, between those at σ 0.823 and 0.983 | 12-02, `lab` 673aabc | None adopted; the writer generates level sets (`levels`) | With the Betts–Miller parcel's mixing at 2.1 per e-folding the corrected control cooled by 6.0 K on ten levels and by 1.9 K on the Moon's fifteen, over years 6–10 of runs that still warmed by 0.4 K a year | Open; the fifteen-level runs' continuation is held | L |
| B48 | PlaSim, the simplified Betts–Miller scheme with the cloud rule | The cloud of a convecting column follows the gap between two Earth values: `mksbm` relaxes the column toward `RH_BM` of saturation, and `mkclouds` forms stratiform cover above `rcrit`, 0.85 or more | 12-03, `lab` ca6c3ed | None adopted; `RH_BM` is being fitted on Earth at 0.74 and 0.78, with and without the mixing | On ten levels the corrected control settles at 297.58 K at `RH_BM` 0.7 and at 282.32 K at 0.83, against Kuo's 291.88 K and an observed 288.0 K; 0.13 of reference humidity moves the surface by 15.3 K | Open; the fit is under way | L |
| B49 | PlaSim, sea ice | The ice's thickness built from its cover with constants keyed to Earth's hemispheres and calendar months: `make_ice_thickness` gives the north 0.25 to 3.0 m times a monthly factor of 0.876 to 1.175 and the south 0.25 to 0.5 m | 12-03, `lab` 2d83d1c | None; the registry holds no entry, and the writer has no setting for a prescribed sea | The nine fixed-sea Earth runs of 3 December took their ice's thickness from it; its part in their readings is unread | Open | L |
| B50 | PlaSim, the Earth control | The clear sky sends 13 to 15 W/m² too little infrared to space with the sea at its observed temperature: 253.1 to 255.0 W/m² across nine runs against CERES's 268.1 | 12-03, `lab` 42565d6 | None; the cause is divided in part: 2.2 to 3.3 W/m² the longwave scheme's at the top (B18), 10.0 to 11.2 W/m² the model's state, which a run under the corrected cooling leaves at 8.6 to 10.1 W/m² (12-05) | Under Kuo's scheme the sea takes 7.0 W/m² against an observed 0.71, and a reference humidity fitted to the sea's balance makes the cloud reflect 15 to 16 W/m² more sunlight than observed | Open | L |
| B51 | PlaSim under a star file, the Earth control and the Open Moon | Snow-free land reflects one value in each solar band everywhere: with a star file the shortwave reads the fields of codes 175 and 176, which a run the lab writes fills from `DGROUNDALB`, and Earth's albedo map (code 174) is read and left unused, so the Earth control's land stands at 0.203 and the Open Moon's at the scenario's 0.2 | 12-06, the scoping study of a land albedo map (`lab/design/land_albedo.md`) | None; a map as surface fields of codes 175 and 176 is sized there | On Earth a probe with the model's own map moved the control's global means by under 1 W/m² and 0.1 K and its land's bands of latitude by 4 to 10 W/m² with opposite signs (12-06); on the Open Moon each 0.01 of land albedo is worth 0.16 to 0.24 K by arithmetic on a held run, and class albedos put the land's mean between 0.13 and 0.24 | Open; on Earth a probe run of 12-06 with the model's own map in both bands moves the control's global means little (0.62 W/m² of absorbed sunlight, −0.02 K on land) and its land's bands by 3.7 to 7.4 W/m² of opposite signs | L |
| C1 | GCM runner | Solar spectrum beyond 2.73 µm held at its last value | 09-25, d73482c | Blackbody tail; band-split guard | 86% of sunlight in the near IR; >320 K | Fixed | R, V |
| C2 | CM1–GCM check | GCM's missing sunlight booked as reflection | 09-29, be50d8b retracts 36e29c4 | Each model's own arriving sunlight | A false "reflects too much" finding | Fixed | R |
| C3 | Twilight ledger | Sky model's channels overstate absorbed energy by 58%; ledger's first channels put near-IR sunlight too high | 10-14, 2ac4359 and 55e5020 | 10,697 channels keeping heights | First two 20-year GCM tests used the old terms | Fixed | R |
| C4 | CM1 set-up | Vapour held constant above the GCM's top level, 6–15× ice-saturated at 140–150 km | 10-17, 9e30a1f | `held_share_above` (new cases) | Persistent 1.1 g/m² of ice above 107 km | Fixed for new cases | R, V |
| C5 | CM1 terrain build | `box_highland` forcing placed by its corner column at 2.9 km | 10-02, 017a2cf | Rewritten in place, 80516a5 (`var13` 3) | Comfort below 1 km 134 → 82 hours | Fixed | R |
| C6 | CM1 box | First `box_0e` forcing lacked the day–night lifting and sinking | 09-28, 1679fd2 | Forcing includes it | Wrong diurnal rain; run stopped at day 47 | Fixed | R, V |
| C7 | CM1 land | Driest land class 0.05 is wetter than the GCM's ground | 09-30, 095e0c5 | Classes to 0.003 (new cases), 3527328 | Land evaporated 0.3–0.5 against 0.1–0.2 mm/day | Fixed for new cases | R |
| C8 | CM1 builds | `moon_omp` never rebuilt at `-O3`; 45° N twilight pair mixed builds | S | None | Twilight effect not separable from realization noise | Open | S, V |
| C9 | WRF-ELEC graft | First version discharged once per 6-s step | 10-04, 13c839e | Sub-steps (`var5`) | Field 3.2× breakdown; 150 C per discharge | Fixed | R, V |
| C10 | WRF-ELEC graft | Fall-speed scaling multiplied uninitialised memory | 10-04, 6027230 | Scaling only where a particle is present | Thread-count-dependent results | Fixed | R |
| C11 | WRF-ELEC graft | OpenMP directive made `infdo` private, so it was unset in threads | 10-04, 6027230 | `infdo` shared | Thread-count-dependent results | Fixed | R |
| C12 | WRF-ELEC graft | Lunar-gravity patch left ventilation at Earth speeds (B3) | 10-06, 1fa7f41 | See B3 | All NSSL runs before 10-06 affected | Fixed | R, V |
| C13 | WRF-ELEC graft | Lunar ground rule (channel within 5 km of the ground) could never strike | 10-05, 54ea2b2 | `ground_m` −1 (da3253f), then leader crossing | Zero ground strikes before 10-05 | Fixed | R |
| C14 | WRF-ELEC graft | Earth benchmarks passed ground height 0, switching ground strikes off | 10-05, 54ea2b2 | Default −1 | 0 against 1.1% negative ground strikes | Fixed | R |
| C15 | Conductivity column | Ion attachment lacked mobility scaling; continuum scaling applied at all heights | 10-05 f197ee3; 10-06 48b9af3 | Mobility scaling added; transition only bracketed | −12% at the ground, −22% at 34 km | Partly open | R |
| C16 | GCM runner | Yearly summary assumed 120 outputs per year | 10-17, 710df23 | `times_per_year` | None | Fixed | R |
| C17 | SWAN pilot | Exception-marked bottom nodes dropped adjacent water nodes | 10-02, f863b67 | Finite negative depths on dry ground; wet-node check | Smoke-run diagnostics rejected | Fixed | R |
| C18 | Records | Seven record errors corrected without code change | various | — | — | Corrected | R, V |
| C19 | CM1 set-up | Nudging toward the GCM from 8 km (full at 16 km), with the day–night table stopping at 16 km | 10-21, Terluna `domain/climate` 13e7123 | Site forcing through the column, each layer's total kept, air held only above the GCM's convection top (`gcm_site.py`; 2cc5179, 5a44e5e) | Sea box: the nudging supplied 89 of the 107 W/m² its radiation removed, rain 0.06 against the GCM's 2.72 mm/day; the interpolation dried the column 0.55 mm/day | Fixed in Terluna's site boxes; every earlier ring and box ran it | R |
| C20 | CM1 analyses | Stored radiative tendencies (`lwten`, `swten`, at constant volume under `eqtset = 2`) read as rates at constant pressure | 10-20, Terluna `domain/atmosphere` fe49ad9 | Conventions in `climate/crm/cm1_output.py`: × cvm/cp against another code, × cv/cp in a θ budget | Radiation overstated by 38–40%: the extra RRTMG cooling of 4.5–10.2 W/m² and the 45° N ring's heat budget | Fixed | R |
| C21 | PlaSim, curved-air patch (07) with `NDIAGCF` 1 | The twilight added below the horizon counted twice: the cloud-forcing diagnostic zeroes the shortwave once and calls `swr` twice, and `twilight_term` accumulates in each pass | 11-08, Terluna `domain/climate` 2762669e; checked here in the pinned `radmod.f90` and patch 07 | `NTWLZERO` (0): each sunlight pass from zero where the Sun is down, in Terluna's runner (2762669e); in the lab's series as patch 16, off by default (2026-11-16) | +2.70 W/m² absorbed in the global mean of the turned design case (1.5%), 10.9 at 80° and 17.7 at 86°, all on the night side; absorbed by the dimming (0.924 against about 0.938); every run with the twilight and the diagnostic, the paper's curved-air runs among them | Fixed in the lab's series, on by default; fixed in Terluna's runner | V; R |
| C22 | GCM and CM1 set-up | Sunlight taken at the Earth–Moon barycentre's distance: the Moon's monthly swing toward and away from the Sun left out | 11-09 | None | ±0.51% of the sunlight through each lunar day; the far side's noon 1.0% brighter than the near side's | An idealisation of the scenario, stated with it; an option in the lab | P |
| C23 | CM1 forcing from the GCM (`gcm_site`) | The fit by local time undoes a true mean's damping, sin(x)/x, on the humidity's means read by A10's rule, an average of each interval's two ends, which damps the n-th daily harmonic by cos(x) | 11-16, the lab's port of `gcm_site` | The lab's `gcm_site` undoes cos(x); Terluna's treatment kept as `humidity_filter` `'mean'` | Near-side Sea, design years: the humidity's third harmonic at the ground two thirds of its size, its fourth under half; the storage by local time up to 0.2 g/kg/day short of a 0.5–0.8 swing; the moistening by local time moves by up to 8% | Fixed in the lab's forcing; open in Terluna | L |
| C24 | CM1 forcing from the GCM (`gcm_site`, `cm1_run`) | The GCM's specific humidity written as CM1's mixing ratio in the box's air, its nudging and its moistening | 11-16, the lab's port of `gcm_site` | The lab converts, r = q/(1 − q), and the moistening by (1 + r) | Near-side Sea, design years: 14.12 g/kg at the ground where the mixing ratio is 14.32; the moistening 1.4% weak | Fixed in the lab's forcing; open in Terluna | L |
| C25 | CM1 build (`WIND_TAU_PATCH`) | The wind's own nudging time reaches the domain-mean wind's tendency alone; the base-state and geostrophic wind, from which the large-scale pressure gradient follows, keep relaxing on `lsnudge_tau` | 11-16, the lab's port of the patch | `wind_nudge_tau` (0) relaxes both on the wind's time: the lab's series, patch 09 | By estimate on the sea box's windows: the base-state wind lags its target 1.5 m/s on average, which at the site's f of 4.6 × 10⁻⁷ s⁻¹ turns the mean wind 0.005 m/s; at Earth's 45°, 0.9 m/s | Fixed in the lab's series; open in Terluna, where it is negligible | L |
| C26 | CM1 build (`DGW_PATCHES`) | The damped gravity wave's record loses the interval that ends each run segment and closes the others a step late; the first step of each restarted segment takes the wave's base at its floor; the wave stands silent without the inflow; and its base averages one process's columns | 11-17, the lab's port of the wave; the lost interval in Terluna's record (3d42c797) | `lsw_coupling` (0) and its entries: the lab's series, patch 10, writes every interval at the step that ends it and the run's last, reads the base from the depths a restart keeps, over every rank, and stops on settings it cannot take | 1 interval in 8 of Terluna's wave boxes' record, which its budget estimated from the neighbours (at most 0.05 mm/day of the boxes' own import); one step in each segment with the base at 316 m in place of 1.3–4.5 km at sea | Fixed in the lab's series; open in Terluna | L, R |
| C27 | Array core (`array_flexible`, `_elastic_modes`) | The retained modes are cut by count, so a count that ends inside a degenerate pair of squared frequencies keeps one vector of the pair, the one the eigensolver returns | 11-29, the lab's port of the array's core | None; proposed: whole clusters, or a refusal | Benchmark, 12-division mesh, 20 and 40 modes: probes 12.4 and 17.4 µm apart across two library builds, the 40-mode error 3.461 against 3.444 mm, no verdict changed | Open in the lab and in Terluna | L |
| C28 | Annulus films (`annulus_film`, `weighted`, `power`) | Half-open bands drop the grid's last sample, so the 0.1–2,500 nm shares end at 2,499.5 nm | 11-29, the lab's port of the array's core | None | The annulus film's absorptance 5.5 × 10⁻⁷ above glow's integral of the same film to 2,500 nm (by estimate 5.9 × 10⁻⁷), 2 × 10⁻⁵ of itself | Open in the lab and in Terluna | L |
| C29 | GCM cloud readings (the lab's) | The cloud's shortwave effect is formed as an interval mean less a record of one instant a day: PlaSim writes its clear-sky fluxes (codes 101 to 107) at the output step and its all-sky fluxes as means over the output interval | 12-03, `lab` 42565d6 | None; proposed: accumulate the clear-sky fluxes over the output interval, or read hourly records | Nine fixed-sea Earth runs: the records' clear sky reflects 47.6 W/m² where an estimate of the day's mean holds 51.9, so the shortwave effect reads 4.2 to 4.3 W/m² too strong; sections 11, 16 and 17 of the gap series share the definition | Open | L |
| C30 | The lab's reader of a run's state (`longwave_state.nearest_renewal`, `record_states`) | Where the renewal of the held humidity (A10) nearest a mean record's last step falls before that step, the reader took the record's own field as that renewal's. PlaSim adds the held field to a record's sum at every step ahead of the write, so a renewal `a` steps before the step fills `a` of the record's NSTPW − 1 steps and NSTPW − 1 − `a` of the record after's | 12-10, `lab-clear-sky-response` f7e99f8 | The record after on either side of the step; no switch | Open Moon records read with `within = 3`: the copy stood +0.61 and +0.65 W/m² from code 104 in years 1 and 10 of `nofactors_dyn`, +86 and +73 W/m² in each year's first record, where the record after gives −0.06 and −0.06 W/m²; the Earth control's readings took the record after already, and the lunar tables stand on own-step snapshots | Fixed in the lab | L |
| C31 | PlaSim, curved-air patch (07); CM1's twilight build | The curved air's longwave escape follows the column by each layer's own temperature to the fourth power, at the design column's absorbers and heights. On a cooled, drier column the ledger's own arithmetic moves the escape between layers: the upper layers lose it faster than their fourth powers and the low layers and the ground gain it | 12-10, `lab-curved-escape` 61265f5 | None; the sum keeps its fourth power by the reading's rules. A form by layer is an option: a second pair of rows or a row of exponents | `nofactors_dyn`, years 1 to 10, mean columns: the sum falls 3.01 W/m² by the ledger and 2.74 by the scaling; the three layers above σ 0.26 keep 1.12 W/m² more escape in the model than the ledger gives, the layers from σ 0.74 down with the ground 0.66 W/m² less | Open | L |
| C32 | CM1 r22.0, stock NSSL at the Moon's gravity (the lab's patch 15, `nssl_gscale = 1`) | A lunar box's heat budget stays open: the air's storage exceeds its radiative heating, the surface's sensible heat and the rain's latent heat by 14 to 24 W/m² in each 60-day window of 420 days, where the same box under Morrison and the Earth-gravity box under NSSL leave 2 to 3 W/m² | 12-11, the results of cold-cloud Step 3 (`lab/design/cold_cloud_step3.md`, section 12) | In a ten-day replay, settling returned 0.321 mm/day to vapor at unchanged temperature | The lunar NSSL run warmed 1.5 to 4.3 K above its twin and stood short of equilibrium at 420 days; NSSL's D in Step 3's verdict is taken from it | Open in the standard series. The joint transport and mixing trial passed all nine criteria at day 830. In the [additional tests](../lab/design/open_moon_columns.md#transport-across-grids-steps-and-temperatures), particle counts stayed positive at or above 10⁻⁸ kg/kg in the sampled cells. The ten-day heat excess after day 830 rose from 0.343 to 1.068 W/m² as the step ceiling fell from 120 to 30 s | L |

## (a) Upstream defects exposed by the adaptation

The paper's first released draft (tag `paper-v1`) classes these items as follows. A3 (the 360-day calendar) is a
limitation in units of time, avoided by configuration; A7 (WRF-ELEC's missing clear-air conduction) a simplification
that holds for runs of hours; A8 (the flash log's reach threshold) a constant on the lunar path. Its four defects in
the released codes are A1, A2 and B11 (ExoPlaSim's convective-cover unit, classed here under (b)), which produce
little or zero error at Earth's values, and A5, hidden by SWAN's usual configuration. A9, CM1's simple boundary layer,
makes a fifth on the lunar runs' path; the first draft predates it, and its error, which grows with the air's density,
reaches Earth's runs as well. The paper's second version (tag `paper-v2`) counts A10, ExoPlaSim's held humidity, as a
sixth (2026-11-11). Version 3 of the paper counts fourteen confirmed defects in the released codes on the lunar path,
adding eight defects identified in the lab's builds and checks: A11 (CM1's unset land roughness lengths `z0t` and `z0q`),
A12 (CM1's reset of large-scale nudging windows after restart), A13 (CM1's unset radiation diagnostics between a restart
and the next radiation call), A14 (ExoPlaSim's split dynamics and physics clocks), A15 (ExoPlaSim's damping times
converted by a 24-hour day while scaled time runs on the sidereal day), A16 (PlaSim's surface-reflected infrared omitted
from the ground net flux), A6 (located on 30 November 2026 in CM1 r22.0's RRTMG OpenMP loops, whose shared module
variables caused threaded runs to part), and A17 (PlaSim's double-counted atmospheric heat flux on sea ice thinner than
0.10 m). A4, PlaSim's cold lowest level, stays the lone fault of uncertain cause, while C32 (CM1 stock NSSL's scalar
transport and settling energy budget at lunar gravity) stays logged under (c) while its transport patches remain optional
study trials.

### A1. ExoPlaSim: `solang`'s Sun clock (R)

- **Defect.** PlaSim's `solang` (radmod.f90) turns the Sun at the planet's rotation rate and restarts its clock
  every model day. The rotation is one turn per 27.32 days and the model day is 29.8 days, so each model day the
  Sun sweeps 392.5° and then skips back 32.5°.
  - The skip is 1/(N − 1) of a turn for a planet whose rotations ExoPlaSim counts as N in a 360-day year: about 1°
    for N near 360 (Earth) and 33° for the Moon's 12.
  - Earth's parameters therefore hide it. It is in ExoPlaSim 3.4.2 and in its current source
    (`climate/gcm/README.md:182-200`).
- **Found** on 2026-09-29 (be50d8b), together with A2. The same commit reran the 0° E radiation check with the GCM's
  own arriving sunlight, 328 of the 373 W/m² due. `climate/gcm/sun_check.py` reproduces the run's longitude pattern
  from `solang`'s arithmetic alone, with correlation 1.0000 (`climate/results/gcm/sun_check_A28_dim5.json`).
- **Fix.** `SUN_EDITS` (`climate/gcm/exoplasim_run.py:248-267`) adds `NSUNCLOCK`:
  - 0, the patch's default, keeps PlaSim's clock;
  - 1 turns the Sun once per model day;
  - 2 is synodic and continuous in time.
  The runner's `sun_clock` defaults to `'synodic'` (`exoplasim_run.py:137`), from 74fed6c.
- **Verified.** In `A28_dim5_sun_test` (two years), sunlight along the equator varies only as 12.1 lunar days a
  year predict, 0.991–1.017 of the mean. Every latitude row gets the Moon's sunlight within 0.1 W/m² rms
  (`sun_check_A28_dim5_sun_test.json`). The arithmetic is unit-tested in `climate/tests/test_gcm_sun_check.py:24`.
  No run checked that `NSUNCLOCK` 0 repeats the unpatched model.
- **Effect.**
  - Along the equator, 270° E–57° E received 8.3% less sunlight and the far side near 164° E up to 17% more.
  - With A2, 0° E received 328 of the 373 W/m² due: about 30 W/m² lost to the sweep and 15 to the tilt
    (`climate/gcm/README.md:213-214`).
  - All runs before 2026-09-29 carry this, including the forcing of CM1 cases set up before that date
    (`research/status.json`, climate topic, unresolved list).
- **Remains.**
  - The runner's comment says "Reported upstream as a bug in solang (README)" (`exoplasim_run.py:251`). The README
    records no report, but one exists: the author opened ExoPlaSim issue #69 on 2026-09-29
    (github.com/alphaparrot/ExoPlaSim/issues/69), "solang: Sun skips back once per model day when rotationperiod ≠ 1",
    which states the condition as a non-synchronous run with `rotationperiod` ≠ 1 and `keplerian=False` and offers a
    fix. It was open with no reply on 2026-10-17 (checked by the main session; found by the literature pass).
  - The Sun's 29.53-day day runs 3.2° per day behind the 29.8-day model day, so day–night analyses sort by `czen`
    (`climate/gcm/README.md:179-181`).

### A2. ExoPlaSim: the `fixedorbit` default discards the configured orbit (R)

- **Defect.** ExoPlaSim uses the obliquity it is given only when `fixedorbit=True` (PlaSim `NFIXORB=1`). With the
  default, PlaSim replaces the namelist's orbit with Earth's orbit for its start year, 1 AD, from Berger's (1978)
  series: obliquity 23.695° and eccentricity 0.0175. It gives no warning, and on Earth the substitution is
  invisible (`climate/gcm/README.md:201-212`).
- **Found** on 2026-09-29 (be50d8b) in PlaSim's logs during the same investigation as A1. Every run's log,
  including the calibration runs', reported Earth's orbit.
- **Fix.** `fixed_orbit` = 1 (`exoplasim_run.py:141`, passed at `:1020`), from 74fed6c.
- **Verified.** The test run's log reports 1.5424° and 0.016715. Its latitude rows follow the Moon's orbit within
  0.1 W/m² rms (`climate/gcm/README.md:210-212`).
- **Effect.**
  - In `A28_dim5`, row-mean sunlight was 4% short at the equator, 6% over at 58° and 29% over at 69°, and
    149 W/m² at 86° against the Moon's 29.
  - Earth's seasons carried summer rain to 60°. With A1 and A2 corrected and the shortwave recalibrated (B17),
    `A28_dim5_moon` against `A28_dim5`:
    - surface 294.9 against 294.3 K;
    - rain 2.24 against 2.91 mm/day;
    - land under 0.5 mm/day 42% against 9%. The Sun and tilt alone, in two years, already gave 36%
      (`climate/gcm/README.md:626-680`).
  - The first radiation calibration (0a33f3c) was fitted on columns from runs with Earth's orbit.
- **Remains.** The CM1 cases set up before 2026-09-29 keep forcing from `A28_dim5` and were not rerun.

### A3. ExoPlaSim: a year that is not a whole number of model days (R)

- **Defect.** ExoPlaSim's year is 360 days, 17,280 half-hour steps. With a 1,430-step lunar model day, a year is not
  a whole number of model days, so the ten output means per model day slipped 120 steps against the Sun each year.
  The runner's first docstring also described the calendar wrongly, as a 357.5-day year (d63ce22; corrected in
  be50d8b).
- **Fix.** `whole_lunar_days` = 1 makes each year exactly 12 model days, 17,160 steps (`exoplasim_run.py:145`,
  `runsteps` at `:1023`), from 74fed6c.
- **Verified.** By the run calendar and the summary's check on output count (`exoplasim_run.py:1213`).
- **Effect.** Not quantified. Analyses that sort by the Sun's position (`czen`) are unaffected. Composites taken by
  output index would drift 2.5 days a year against the Sun (V: 120 half-hour steps).

### A4. PlaSim: a cold artefact at the lowest model level (R)

- **Defect.** In 0.8% of 3-day windows, the lowest model level in the output reads up to about 20 K colder than the
  air near the ground. It most likely comes from converting spectral temperatures to the grid over steep terrain
  (`climate/gcm/README.md:497-501`; 86bfb63, 2026-09-25).
- **Status.** Not fixed. Surface fields are unaffected, and analyses of the lowest level should screen it. It is not
  shown to be specific to the Moon.

### A5. SWAN 41.51: `KTETA` read uninitialised with breaking off (R)

- **Defect.** `SINTGRL` declares `KTETA` as an output (`swancom1.ftn:5706`) but assigns it, through `BRKPAR`, only
  when depth breaking is on (`5944–5949`). With breaking off it still calls `FRABRE` (`6001`), which divides by
  `sqrt(KTETA)` (`swancom2.ftn:1744`). The resulting breaking fraction controls the spectrum limiter
  (`swancom1.ftn:7990`) (`climate/waves/audit.md:68-83`).
- **Found** on 2026-10-02 (8785f7e). Initial runs with `OFF BREAKING` failed the repeatability check: identical
  executables and inputs gave different histories, and a repeated Earth control differed by about 2.5% in Hs at
  some locations. A debug build trapped the undefined read. A diagnostic with quadruplets off, which also disables
  the limiter, repeated exactly.
- **Not Moon-specific.** The Earth control showed it. SWAN's usual configuration keeps breaking on, which hides it.
- **Workaround.** Every run uses `BREAKING CONSTANT 1.0 0.73` (`climate/waves/model.py:103`). The diagnosed
  breaking fraction is checked to stay zero in deep water (`climate/waves/results/waves.json`, `checks`).
- **Verified.** Repeated Earth profiles then matched exactly, and stock and AGROW-patched Earth profiles matched
  (`audit.md:93-94`; `waves.json` `identical_input_repeatability`).
- **Effect.** The non-repeatable outputs were excluded. No reported result used them.
- **Remains.** SWAN itself is not patched for this; with breaking off it still reads the value uninitialised.

### A6. CM1 r22.0: results on several threads do not always repeat (R)

- **Defect.** On one thread a run repeats bit for bit. On four threads, `moon_omp` restarted from `box_0e`'s
  day-10.5 restart once matched and once parted about 85 steps in; the electrified build parted from itself about
  50 steps in (`climate/crm/README.md:80-95`; b85eb5c, 2026-10-04).
- **Search.** On 2026-10-06 (3e85df8, corrected in 0e9642f), runs parted at random 3,000–7,400 s in, always first in
  the domain's total vertical momentum. The plain Morrison box parts too, so at least one source of the parting lies outside the
  electrification. The search could not pin it to radiation or large-scale forcing: with about half the runs
  parting, three runs agree by chance about one time in eight (`README:96-110`).
- **Effect.** Paired runs that differ in one setting compare as realizations. For example, the uncapped rerun
  flashed first at day 10.842 against 10.919 (`README:1960-1963`).
- **In the lab's build.** The profiling round of 30 November 2026 on the compute machine
  (`lab/validation/compute_machine_profile.json`; gfortran 15.2.0, `-O3 -march=native` with OpenMP) ran the first
  model day of the coupling study's box `sea_imposed`, 32 × 32 columns on 111 levels under Morrison's scheme and
  RRTMG, six times from one case. The runs on 4 threads, on 8 and on 16 with each thread bound to a core
  (`OMP_PLACES=cores`, `OMP_PROC_BIND=close`) wrote the same bytes in all 33 files. Two runs on 16 unbound threads
  parted from those and from each other, one within the first 3 model hours and one between 3 and 6, and by the
  day's end the vertical wind of their restarts differed by about 2% in the median. A second run on 8 threads kept
  every byte of the state and differed in one record of the domain means, the clear-sky longwave tendency (`lwtenc`)
  at the top two of the 111 levels, by 3 and 6 units in the last place.
- **Cause** (located 2026-11-30 in the lab's build, and present in CM1 r22.0 as released). `RRTMG_LWRAD`
  (`module_ra_rrtmg_lw.F`) threads its loop over rows with `default(shared)`. For each column the loop sets
  `minpres`, `ptop` and `deltapnew`, the spacing in pressure of the layers it adds between the model's top and the
  top of the atmosphere, and the three are variables of the module that the loop's `private` list leaves out
  (lines 11482, 11930–11940 and 12326–12330 of the pinned source; the lines came with r22.0, under the comment "Bug
  fix from Julian Schima, Penn State, Sept 2025"). The loop compiled by gfortran stores `deltapnew` in the shared
  variable and loads it again three times while it builds the column's layers, so a thread subtracts another
  column's spacing whenever a second thread has stored its own in between. In a box the columns' tops stand at
  nearly one pressure, the borrowed spacing differs in its last bits, and the column's longwave heating near the
  top changes by as much; the difference then grows as any difference grows in convecting air. Terluna's search of
  2026-10-06 is consistent with it: its three runs with radiation off agreed, which three runs also do by chance
  about one time in eight where the fault strikes half of them.
- **Evidence.**
  - Six model hours of the box on 16 unbound threads parted from the run on 4 threads in 12 of 12 runs of the
    unchanged build, between 3,778 and 20,080 s, in 10 of them first in the artificial source of cloud ice among
    the statistics (`asqi`) and within a few steps in the winds and the pressure. With the three variables in the
    `private` list, 6 of 6 such runs wrote the 15 files of the 4-thread run to the byte.
  - A build that instead made private the loop's other shared variables (`dzsum`, `hgt`, `plwp`) also repeated in
    6 of 6: its object code keeps `deltapnew` in a register, where the unchanged build's loads it from the shared
    variable, because the stores to the shared `dzsum` and `hgt` no longer stand between its store and its use. The
    fault's effect therefore turns on the code the compiler makes, and its chance on how often two threads meet in
    the few instructions between the store and the last load: within hours on 16 unbound threads, and once, in a
    diagnostic, in the round's three model days on 4 and 8.
  - gfortran's thread sanitizer reports both accesses of each of these variables inside the one threaded loop, in
    the longwave driver, the shortwave driver and `calcksquick`.
  - A row of 96 columns whose tops stand at pressures from 1 to 0.6 of the first's, through both drivers
    (`python/climate/tests/test_cm1_threads.py`): on CM1's released sources under gfortran 13.3.0 on the laptop, of
    20 runs on 8 threads 15 returned other longwave heating rates and fluxes than the run on one thread and 5
    stopped on a segmentation fault under CM1's flags, and 16 and 4 under `-O3 -march=native`, the rates differing
    by tens of percent at the largest; on the lab's series before patch 13 all 40 differed or stopped; after it
    none of 40 did.
- **Fix.** Patch 13 of the lab's `models/cm1/series-lab` (2026-11-30) names the variables in the three `private`
  lists: the longwave driver's three with `dzsum`, `hgt`, `plwp`, `uflxcln` and `dflxcln`; the shortwave driver's
  `dzsum`, `hgt`, `qndrop1d`, `swuflxcln`, `swdflxcln` and `swdkdirc`; and `tem4` in the two loops of `calcksquick`
  that left it out, from which the adaptive step takes its diffusive limit. The patch has no switch. With it the
  box's first model day wrote the same 34 files on 4, 8 and twice on 16 unbound threads, and its 33 files of the
  profiling round's 4-thread day on the unchanged build to the byte (`models/cm1/README.md`, patch 13).
- **Effect on earlier runs.** Terluna's boxes and rings ran on r22.0 with RRTMG on several threads, so each is one
  realization among those the fault allows, as recorded. By the mechanism its size in them is a rounding in the
  longwave heating of the columns it struck, since a box's columns top out at nearly one pressure; this is an
  inference, and no run of Terluna's was tested for it.
- **Remains.** The fix is in the lab's series alone: Terluna's builds and CM1 as released keep the fault, and a
  draft report stands in `models/cm1/upstream-threaded-loops.md` for the author's decision. Four further places
  where a threaded loop sets a variable outside its lists were read in the source and lie off the lab's path
  (`turbsmag` under `tconfig = 2`, the surface loop of `sfcmodel = 7`, the YSU loop and a loop of `misclibs.F`
  that runs with terrain); the patch leaves them. The single-thread checks and the supercell restart check stand.

### A7. WRF-ELEC: no conduction by default (R)

- **Defect.** WRF-ELEC carries no leakage of charge through the air's conductivity unless asked. In hours-long
  Earth storms this matters little. In month-long lunar runs, the charge that evaporating cloud hands to the small
  ions stayed for weeks: 1.9–3.1 kC positive and 2.0–3.7 kC negative through the first lunar night (66a4e3b), and
  11.4 kC net at day 40.5. This held the field at the ground near 20 kV/m over the whole box
  (`climate/crm/README.md:2216-2222`; e09aa30, 2026-10-05).
- **Fix.** `leakage` 1 through stage 1's conductivity column (`var9`), made the lunar default (`LUNAR`,
  `climate/crm/cm1_elec.py:151`; 4499e35).
- **Verified.** Window reruns differing only in leakage:
  - the leftover charge went within the hour;
  - the field at the ground away from storms fell to a median 0.2–1.6 kV/m;
  - the lightning was unchanged: 161 flashes against 144–157.
- **Remains.** The conductivity column is itself uncertain (C15).

### A8. WRF-ELEC `lightmsz`: no reach logged for weak flashes in thin air (R)

- **Defect.** `lightmsz` marks channel points only where a flash takes more than its threshold `scth`. Weak flashes
  high in thin air never reached it: 13 of `box_0e_elec`'s flashes, of 5–72 C starting at 50–68 km, logged no reach
  (`climate/crm/README.md:1689-1693`).
- **Fix.** On 2026-10-05 (a5205d2), the flash log takes a flash's area and levels from where it hands charge to the
  small ions. This changes logging only; the physics is unchanged.

### A9. CM1 r22.0: the simple boundary layer's density-weighted tendencies (R)

- **Defect.** With `ipbl = 2`, `turb.F`'s block for the simple scheme calls `turbsz` for θ, qv, qc and qi and
  `turbuz` and `turbvz` for the wind. `turbsz` ends with `turbz(i,j,k) = rho(i,j,k)*(dumz(i,j,k)-s(i,j,k))*rdt`
  (`turbtend.F:686, 697`), and `turbuz` and `turbvz` with the mean of the neighbouring densities times the wind's
  change (`:1541, 2333`), while `solve1.F` adds the arrays as changes per second (`:1208, 1500`). YSU, MYNN and MYJ
  fill the same arrays with WRF's tendencies per second (`turb.F:2264, 2619, 2817`), so the fault is the simple
  scheme's alone.
- **Found** on 2026-10-21 by the closed heat and water budgets of Terluna's CM1 boxes (`domain/climate` 13e7123).
  The lines above were checked in pristine cm1r22.0 the same day; NCAR's main branch holds the same code.
- **Effect.** Under air near 1.4 kg/m³ at the ground, the boxes' boundary layer took 1.32–1.35 times the surface's
  evaporation and 1.46–1.51 times its sensible heat, with the drag inflated alike. Of Terluna's 59 CM1 runs, 51 used
  the scheme, every ring and box the paper reports among them. Boxes run with the fix and the corrected forcing
  (C19) stay 1.15 K over land and 0.23 K over the sea warmer than the GCM at 2 m, where the September rings ran
  2.4–4.7 °C warmer over land and 1.8–2.4 °C over the seas; the boxes also differ in site and forcing state, and
  Terluna reads most of the rings' warmth as this fault, which one corrected rerun of a reference ring or box, the
  step Terluna's plan recommends, would size. On
  Earth, where the boundary layer's air weighs 1.0–1.2 kg/m³, the code implies up to about 20%, untested on an
  Earth case.
- **Fix.** Divide the density out at the end of the `ipbl = 2` block, as Terluna's build `moon_omp_rain_law_pbl`
  does; its boundary layer passes on 0.995–1.000 of the evaporation. Patch 01 of the lab's `models/cm1/series-lab` makes the
  same fix, switched by `ipbl2_per_mass` (default 0, CM1's own scheme); its sources compile, and stage 3's CM1 builds
  will measure its effect in the lab's runs. `solve1.F` then averages `upten` and `vpten` as fields at scalar
  points, while this scheme fills them at u and v points, and the patch leaves that averaging as CM1 has it.
  `models/cm1/upstream-ipbl2-density.md` drafts the report to CM1's developer.

### A10. ExoPlaSim: the humidity in the mean output is a held value (R; code read P)

- **Defect.** In low-I/O mode (`nlowio`) ExoPlaSim adds each field to its output mean at every step. With spectral
  humidity (`nqspec = 1`) the field it adds for `hus` is recomputed only at output steps (`plasim.f90`, the test
  `mod(nstep,nafter)==0 .and. nqspec == 1` ahead of `sqout`), so each record holds the humidity at the end of the
  interval before it, where the temperature, pressure, winds and fluxes beside it are means (the gridpoint
  diagnostics are single steps by design). The held field is absent from the restart, so a call's first record lacks
  the steps before its first recompute: about 2% of the vapour remains in each year file's first record in Terluna's
  runs, whose calls start three steps before a write.
- **Found** in Terluna on 2026-10-27 (`domain/climate` 984606a5; `climate/gcm/README.md`, "The humidity in the year
  files"): the column's vapour from a record matches the average of that record's precipitable-water mean and the
  one before, within 7.6 kg/m² rms, better than its own, 10.4. The code was read here on 2026-11-11 in the copy
  Terluna's runs import (P).
- **Effect.** The model's state is untouched, and the fault lies in what a reader takes from the files. Read as
  means, the records misplace the humidity by half an interval, and two windows in every 120 meet air about half as
  humid. By the rule below, the layers' summed storage after midnight comes within 0.3 mm/day of the precipitable
  water's, against 0.5–1.0 with the records taken as means; Terluna's littoral forcing, corrected on 2026-11-10,
  moved its coldest hours by up to 0.36 K by cell (`research/decisions.md` line 871 at `59dcda1c`).
- **Rule and status.** Terluna's `climate/gcm/year_files.py` takes each interval's mean as the average of a record
  and the next and leaves out each year file's first and last records; `gcm_site`, the CM1 boxes' forcing, has read
  by it since 984606a5. The lab's `python/climate/gcm/year_files.py` holds the same rule since 2026-11-16 (from
  Terluna at `39c5ee04`), with a refusal of a file of fewer than three records, and CM1's forcing from a GCM site
  (`python/climate/crm/gcm_site.py`) reads by it; each further reader of `hus` takes it too. A fit by local time of
  the rule's means undoes the filter they carry, cos(x) for an average of an interval's two ends, where Terluna's
  forcing undoes a true mean's (C23).
  Terluna's runner writes the humidity's true mean as a further field behind a switch (`nhusmean`,
  `domain/climate` b93a046e), the fix still to port, and an open pull request upstream (ExoPlaSim #54, on #53)
  recomputes the field at every step in low-I/O mode. The paper counts the fault as the sixth defect in the released codes
  (the author's decision of 2026-11-11). Upstream already holds the report: pull requests #53 and #54, open since
  2026-08-19, state the fault and fix it, and the fix is unmerged, so the released model and `master` keep the
  fault. The lab's issue #71, posted on 2026-11-11, was closed by the maintainer the same day as redundant with
  them; `models/exoplasim/upstream-held-humidity.md` keeps its text.
- **In snapshot output** (L; `lab/validation/lunar_longwave_layout.json`, `copy_against_the_records`). With
  `NSNAPSHOT` on, code 133 is the same held field: it changes every `NSTPW` steps of the model's own step count and
  holds zeros until the first change, so in an hourly rerun on steps of 30 minutes one snapshot in 143 holds its own
  step's humidity. Two steps after a change an off-line copy of `lwr` already stands 1.8 W/m² root mean square from
  the run's clear-sky outgoing infrared, against 0.10 W/m² at the change itself.
- **In the lab's reader** (L). `python/climate/gcm/longwave_state.py` works the held field's age out from the
  restart's step count and each header's: it takes the snapshots renewed at their own step, checks on the file
  that the field changes there, and refuses a run that offers none; from the mean output it takes the renewal
  nearest a record's last step, within one step unless a caller widens it, and reads that renewal's field from the
  record after, which holds it at most of its steps (C30).
- **Checked on the paper's branch (2026-11-11).** The lines stand in the pinned ExoPlaSim 3.4.2: the test at `plasim.f90` 3218, the
  accumulation `aasqout = aasqout + sqout` at `outmod.f90` 2556, and the defaults `nlowio` 1 and `nqspec` 1 at
  `plasimmod.f90` 151 and 213. In year 30 of the corrected design run and of the turned run at the target, the first
  record's humidity is 0.021 of the second's, three steps of 143. The gridpoint diagnostics (codes 21–41) are single
  steps by design, so the fields beside `hus` that are means are the temperature, the surface pressure, the winds, the
  cloud, the precipitable water and the fluxes. Terluna's runner can write the humidity's true mean as a further
  field, `hus_mean`, code 233, behind `nhusmean` (`domain/climate` b93a046e, off by default); three diagnostic runs on
  the drive wrote it, and none of the paper's states. At `bdda5a07` the shortwave calibration's readers
  (`plasim_shortwave.py`, `radiation_check.py`) and the rings' (`cm1_run.py`) still take `hus` as recorded. The paper
  counts A10 as the sixth defect in the released codes, with the author's confirmation of that date.
- **The paper's numbers on records taken as written.** Products made before the rule, or by readers that take `hus`
  directly, rest on the records as they stand: the corrected-curved-air state's longwave fit and its residuals (the
  paper's claims H17 and R11, and the inventory's 10–12 W/m²), its check at 301 K (the 6.8 W/m² of R25), the
  longwave test that ran that fit (G05, G13), the forcing of the rings and of the boxes on the ten-level states
  (G09–G11, G15, the sea box of H39 and the Kuo-forced sea box of G25), and the shortwave calibration's fit and
  checks (H14, R09, V07). Terluna's README gives such readers long means 0.8% low in vapour and profiles by time
  of day half an interval late, and gives no size for the radiation's fits. The paper states these numbers at their
  values, with no condition for the reading in its text (the author's direction of 2026-11-11);
  `paper/notes/v2_realignment.md` holds them for the release.

### A11. CM1 r22.0: the MM5 surface layer writes its roughness lengths over land from unset memory (L)

- **Defect.** CM1's MM5 surface layer (`sfcmodel = 2`, `sfclay.F`) computes its roughness lengths for heat and
  moisture, the locals `Z0T` and `Z0Q`, over water alone, by Fairall's (2003) form, and copies both to the arrays
  `z0t` and `z0q` at every point (`sfclay.F` 788–789). Over land the arrays take what the locals last held: the
  previous water point's values, or unset memory in a row that begins with land.
- **Found** on 2026-11-11 in the lab's port of CM1's world values (`lab` 3174a0e), in an all-land test case. Under
  CM1's flags `z0t` read NaN in one build and 9.5 × 10²² m in the next, and `z0q` read zero in both; under
  `-O3 -march=native` both fields differed from build to build, while every other field agreed to the bit
  (`notes/cm1.md`, "The MM5 surface layer's roughness diagnostics over land").
- **Effect.** The model reads neither array back, so its state is untouched. `writeout.F` writes both fields in
  every run of the MM5 surface layer, and `domaindiag.F` averages `z0t` over the domain, so a run with land carries
  the unset values into its output and its domain means. Terluna's lunar CM1 cases run that surface layer, its rings
  and land boxes over land; no analysis of Terluna's or the lab's reads either field.
- **Status.** Open. A reader takes `z0t` and `z0q` over water alone. A fix sets the two locals over land, or writes
  a fill value there; `notes/cm1.md` lists a report to CM1's developer among its improvements.

### A12. CM1 r22.0: the nudging counts its windows from the first after each restart (L; R)

- **Defect.** CM1's large-scale nudging reads its windows (`lsnudge_NNNN.dat`) as a run starts and sets its count of
  them to one (`lsnudge.F`, after its reading loop); `solve1.F` then moves the count on by one window at a step whose
  time has passed the end of the window it holds. The restart files keep no count, so a restarted run starts again at
  the first window and climbs one window a step until it reaches the window of its time.
- **Found** on 2026-11-17 in the lab's port of the damped gravity wave, by reading the pinned source, and seen in
  Terluna's runs: the log of the thirtieth one-day segment of `box_near_side_sea_dgw` (research drive, `crm-runs/`,
  `cm1_segment_030.log`), which starts at 2,505,600 s, moves the count on 35 times in its first 35 steps of 80 s.
- **Effect.** For those steps the box's mean wind relaxes toward earlier windows' wind, on 2 hours in Terluna's later
  boxes, and its held air and the inflow's reference are those windows'. The count reaches its window in as many steps
  as windows have passed, at most 71 on a box of two lunar days in 72 windows, an hour and a half of model time at 80 s
  a step. Under the damped gravity wave the box's own ascent answers the earlier windows' air too, a tenth of a kelvin
  of which makes about 3 cm/s by Terluna's estimate, and under the weak temperature gradient (the lab's patch 11) about
  2 cm/s where the window's air holds 0.5 K/km at the sea box's time of 2.85 h. By the code, a box run in one-day
  segments on windows counted from its start meets the climb at each segment's start, as the sea box's log shows;
  Terluna's set-up wrote the windows of its run-on cases from their restart's time, which spares those cases the climb
  at their first segment.
- **Status.** Fixed in the lab's series by patch 12 (2026-11-18), behind `nudge_window_by_time` of `&param3`, whose
  default 0 keeps CM1's count: with 1 the count moves on at each step until the window holds the step's time, bounded by
  the windows read, and the restart files keep their layout, so a restart file of either build serves the other.
  `gcm_site` writes the entry on for every forced case, imposed, under the wave and under the weak temperature gradient,
  so the lab's case writer takes it by default. The lab's wave, weak temperature gradient and nudging read the window
  CM1 holds (`models/cm1/README.md`, "The nudging's window after a restart"). Open upstream; the paper counts it as the
  eighth defect in the released codes (2026-11-18). In single scratch runs a lunar box of two hours with windows
  re-timed to 600 s, restarted inside its seventh window, nudged θ toward windows 2 to 7 over its first six steps
  without the fix, and with it wrote the outputs, restart files and record of the run done whole from its next radiation
  call on, under each coupling.
  Since 18 November 2026 the lab's job wrapper also writes each segment's windows from the window that holds its start
  (`lab/worldlab/jobs.py`, `segment_windows`), so a lab box meets no climb even with the entry off: the imposed sea
  box's second test day held its own window from its first step (`notes/cm1.md`, "Forcing a slice of the GCM").

### A13. CM1 r22.0: a restarted run writes its radiation's diagnostics unset until the next radiation call (L; open)

- **Defect.** CM1's restart files keep the radiation's tendencies, which the model's state needs, and none of the
  diagnostics that the radiation sets for output: the fluxes at the top and at the ground, the cloud's forcing and
  fraction, and the Sun's angles. A restarted run writes those fields unset in every field output and domain mean
  that falls between the restart and its next radiation call.
- **Found** on 2026-11-18 in the restart checks of the lab's patch 12, single scratch runs: a lunar box restarted
  after one hour wrote the run done whole byte for byte from its next radiation call on, 1,800 s later, with or
  without patch 12, and alike in a control on the series before it with one nudging window. The checks of patches 10
  and 11 wrote no record inside that interval, so they met none of it.
- **Effect.** The model's state is untouched. A record written inside the interval misreports the radiation, and a
  domain mean over an interval that begins at a restart takes the unset values for the interval's first steps. CM1's
  field outputs and domain diagnostics hold those fields (`domaindiag.F` 51-54); its statistics hold none of them.
  The restart files keep the radiation's tendencies, its surface fields and the `rad2d` array (`restart_write.F`
  from 1119), and leave out the flux arrays, the cloud fraction and the Sun's angles that those records read.
- **Checked on 2026-11-29** on Terluna's runs, read only (research drive, `agents/a13_check/`). At a restart CM1
  counts each record's timer from the restart's time (`restart_reset_frqtim`, which every one of Terluna's 112
  segmented runs with radiation sets) and takes the next radiation call from the restart file, within `dtrad`,
  1,800 s, of the restart; within a step it calls the radiation before it writes any record (`cm1.F` 4032 against
  4211, 4295 and 4409). Of the timers CM1 printed at 3,709 restarts in 113 runs, 33 at 19 restarts put a record before
  the next call: field outputs and domain means of the three electrified boxes at 0° E
  (`box_0e_elec_corrected_storms_first` and `_second`, two outputs each; `box_0e_elec_fine`, an output and a domain
  mean after each of six restarts), whose readers take storms, charge, snow and moisture and no radiation field;
  statistics of seven grid-spacing sea boxes, which hold no radiation; and two pair runs that carried no radiation.
  The radiation readings themselves, the gap test's R8 among them, come from the design-years and turned-years boxes
  and the rings, whose first records after a restart fall 3,600 s or more after it. No lunar reading met the defect.
- **Status.** Open, upstream and in the lab. A reader of a segmented run can drop the records inside the interval
  after each restart, and a fix would have the restart files keep the diagnostics or call the radiation at a
  restart's first step. The lab's boxes meet none of it while every record kind that holds the radiation's fields
  comes at `dtrad` or longer, as the coupling test's do (`lab/studies/open-moon-couplings.toml`). Since no lunar
  reading met it, the paper leaves A13 out of its count of the released codes' defects, by the rule PLAN.md set
  for it.

### A14. ExoPlaSim 3.4.2: the dynamics' clock and the physics' (L; fixed in the lab's series, opt-in)

- **Defect.** PlaSim scales its spectral model's time by the rotation, `ww` = 2π/`sidereal_day` (`plasim.f90`, line
  1316), and steps it by `delt` = 2π/`ntspd` (line 588), so each step advances the dynamics, and the physics'
  tendencies that `gridpointd` hands them, by `sidereal_day/ntspd` seconds. The physics computes those tendencies, the
  surface modules integrate their fluxes and the Sun's clock turns over `deltsec` = `day_24hr`/`mtspd` (line 586), the
  solar day's share. ExoPlaSim's own comment asks that `mpstep` × 60 × `ntspd` equal `day_24hr` (line 1340), which ties
  the physics' step alone to the solar day.
- **Found** on 2026-11-18 by the lab's column driver (`python/climate/gcm/plasim_column.py`), whose test reads `ww`
  from Earth's dumps as 2π over 364/365 of 86,400 s (`lab/tests/test_plasim_column.py`), and checked in the pinned
  source.
- **Effect.** On Earth's control the clocks differ by 0.27%. On the Moon, whose 1,430 steps a model day span a solar
  day of 2,575,191 s against a sidereal day of 2,360,592 s, the air advances 1,651 s a step while the ground, the slab
  sea and the Sun advance 1,800 s, so that the air's dynamics and physics run through 27.3 days of their own time in
  each 29.5-day day of the Sun. Each part balances its own rates, so a settled climate's means keep their balance; the
  error falls on timing, the night as the air lives it running about 8% short, and on the exchange between the air and
  the ground at each step. Sized on one climate (below).
- **The departure's sign.** The dynamics' step is `sidereal_day/ntspd`, and `ntspd` counts the solar day's whole
  physics steps by integer division, so its rounding lengthens the dynamics' step by up to one step's share of the day.
  The sidereal day's shortfall, 1/N of ExoPlaSim's N days a year, outweighs it on Earth and the Moon; on a 1.026-day
  Mars the 49.39 steps of the solar day round down to 49 and the air advances 0.50% more than the ground, and at
  rotations of 1.5 and 2 days under 30-minute steps the two parts cancel (`lab/worldlab/derive.py`,
  `dynamics_step_departure`).
- **Status.** Fixed in the lab's series by patch 22 (2026-11-29), behind `NDYNSTEP` of `plasim_nl`, whose default 0
  keeps PlaSim's step: with 1, `master` sets `delt` = `ww` × `deltsec` before the run's loop and in each initial short
  step, so that the dynamics, the physics' tendencies they carry, the ground, the slab sea and the Sun advance the same
  seconds. The lab's writer sets it through `switches.dynamics_step`, `plasim` by default under the opt-in rule, and
  registry entry A14 warns where a run keeps PlaSim's step and that step departs more than 1% from the physics', a
  proposed threshold. The review of the step's dependents, the fix's verification and its limits are in
  `models/exoplasim/README.md`, "The dynamics on the physics' step (patch 22)": at its default the patch gave Earth's
  control and the Open Moon byte for byte; with the fix the model's own dump returned 1,800 s a step for the air on
  both and for the slab sea on Earth, where PlaSim's step returned 1,795.068 s and 1,650.763 s for the air; and the
  column of PlaSim's physics, reading the GCM's step from its namelist, still gives the GCM's physics bit for bit.
  Open upstream; any report is the author's decision. Patch 21's forcing of a column folds PlaSim's two steps into its
  dynamics' tendencies, so a column whose physics equals the GCM's retraces the GCM step by step under either step,
  and with the fix the forcing holds the dynamics' own tendencies.
- **Sized** on 2026-11-30 by four runs of the lab's GCM on the Open Moon, ten model years each from Terluna's state at
  year 49 of its turned design run: a baseline, each of the fixes of A14 and A15 alone, and both, on one build and 4
  processes, read under rules fixed beforehand (`lab/validation/twin_runs_a14_a15.json`). Over years 6 to 10 the run
  with patch 22's step stood 0.53 K below the baseline in the global surface temperature, where s, the standard
  deviation of the baseline's five yearly values, was 0.25 K; its column vapour was 5.7% lower, the sunlight it absorbed
  1.3 W/m² less and its largest zonal-mean wind 20.2 m/s against 22.9, while its rain, its net radiation at the top and
  its cloud cover stayed within twice s. At the turned sea site the surface stood 0.48 K cooler and the gap's measures
  moved within or near the noise, B_L by +0.46 K at night against an s of 0.24 K. No run had reached balance by year 10,
  the baseline still warming 0.15 K a year, so these are differences between runs still adjusting. The paper's count of
  A14, which waited on this effect (`PLAN.md`, 29 November 2026), and the fix's default are the author's decisions.
- **The clock test at the shield's full light** (L; `lab/design/gap_series.md`, section 34;
  `lab/validation/clock_test.json`). The oscillation study (`lab/design/oscillation.md`) reads this defect as the
  clock of a ten-year beat on the Open Moon: under PlaSim's step the Sun passes through the dynamics' frame once
  in 9.43 model years. One run repeated section 31's `nofactors` with the dynamics on the physics' step
  (`NDYNSTEP = 1`, patch 22) and nothing else changed, ten model years at the shield's full light under the table
  of rows held fixed (2026-12-10; rules `e36ccf7`). Each year's diagnostic output prints a dynamics step of
  1,800.000 s. By the yearly reductions the event of year 7 is absent: from year 4 on the net flux at the top
  changes by at most 0.73 W/m² from one year to the next, where `nofactors` broke by 4.06 W/m², and the relative
  humidity at σ 0.437 between 90° S and 60° S stays at 0.37 to 0.38 through years 5 to 10, where `nofactors` fell
  to 0.08. A steady cooling stands in its place: the surface falls 0.6 to 0.8 K in every year, and year 10 stands
  at 294.69 K, 3.86 K below `fixed` and 0.56 K above `nofactors`, with a net flux of −3.83 W/m², where the sum of
  the earlier readings of the three settings and of the step gave 1.24 to 1.73 K below `fixed`. The run's own line
  reads 0.38 W/m² per kelvin and a level of 284.6 K. Over years 9 and 10 it rains 1.99 mm/day under a cover of
  0.482, with 21.4 and −32.2 W/m² of the cloud's two effects. Of six predictions fixed beforehand, the two on the
  southern humidity and on the net flux's break hold and the one on year 10's surface fails; the three on the
  polar wave's drift, the northern jet and the cells' difference, read afterwards from the winds by the
  oscillation study's scripts, hold (0.16 and 0.18 m/s against 2.0; 17.4 m/s or more against 10; 12.7 × 10⁹ kg/s
  against 30), so the grading is the rules' second: the drift and the event are gone and the cooling remains. One
  realization, ten years, still cooling; the step's own share of the cooling is unseparated, and the table's test
  was outside the run's approval. The fix's default stays the author's decision; by the yearly reductions this run
  shows the fix removing the event of year 7 at full light.
- **The standard of the Open Moon's GCM runs** (L; `lab/studies/open-moon.toml`; `lab/design/gap_series.md`,
  section 34). From 10 December 2026 every GCM run of the Open Moon's own configuration steps the dynamics by the
  physics' step: the study's `design_corrected` states `switches.dynamics_step = "physics"` beside the corrected
  damping and the nonlocal boundary layer, and the registry's A14 falls silent for it. The ground is the clock
  test: with the fix the run without the cold cloud's factors lost the ten-year swing in five of its six readings,
  the drift of the polar wave at the old clock, the fall of the northern jet, the swing of the cells, the southern
  drying and the break of the net flux, while its steady cooling stayed. The scope is the Open Moon. The model's
  default stays PlaSim's step under the opt-in rule, the Earth control keeps it at its 0.27%, and `design` and
  `design_lw_ice` keep it as the chain that Terluna ran. The change gives `design_corrected` a new settings hash
  (d7246a2d…4f3d becomes 0f06ea3c…66c1); the store holds no case under either, and the thirty-year run of the
  configuration under PlaSim's step stays the record of the earlier setting
  (`lab/validation/open_moon_corrected.json`). The paper's count of A14 stays the author's decision.
- **The baseline under the common clock** (L; `lab/design/gap_series.md`, section 35;
  `lab/validation/baseline_clock.json`). One run repeated section 27's `fixed` with the dynamics on the physics'
  step (`NDYNSTEP = 1`) and nothing else changed, ten model years at the shield's full light under the table of
  rows held fixed (2026-12-10; rules `53eef89`), closing a square with `fixed`, `nofactors` and `nofactors_dyn`.
  The step's own share of the surface, `fixed_dyn` less `fixed`, is 0.56 K in year 10, the size of the sizing
  under the earlier table (0.53 K), and the three settings' share under one clock, `nofactors_dyn` less
  `fixed_dyn`, is 3.30 K. The part of the polar wave that drifts once in 9.43 years reads 0.13 and 0.13 m/s at the
  two poles where `fixed` held 1.22 and 1.20, so the baseline's own weak swing is absent under the fix; the
  northern jet holds 18.1 to 19.2 m/s, the cells' difference ranges over 6.7 × 10⁹ kg/s, and the net flux and the
  southern humidity show no break. Six of eight predictions hold. Two fail together: the baseline's own line of
  net flux on surface temperature over years 3 to 10 reads 1.06 W/m² per kelvin where `fixed` read 1.88 and the
  rules set 1.3 as the least, and the level it reads is 297.1 K against 298.2 K; between years 1 and 10 the two
  runs' net fluxes gain 1.61 and 1.79 W/m² per kelvin, so the difference lies in the later years. The clear sky's
  outgoing infrared falls 1.36 W/m² per kelvin of cooling against 1.55 in `fixed` and 1.00 in `nofactors_dyn`.
  Year 10 stands at 298.00 K, 2.31 K below 300.31 K, with a net flux of −1.18 W/m². One realization, ten years,
  all four runs still adjusting. `fixed_dyn` is the baseline of the Open Moon's GCM runs under the standard of 10
  December; whether the slower settling of the baseline under the fix lasts is open.

### A15. ExoPlaSim 3.4.2: the damping times count in rotations (L; fixed in the lab's series, opt-in)

- **Defect.** PlaSim converts each damping time τ, in seconds once `dayseccheck` has turned days into seconds of
  `day_24hr`, into a rate per unit of its scaled time, `day_24hr/(TWOPI*τ)` (`plasim.f90` 1432 for the top sponge
  `dampsp`, 1586 for the Newtonian cooling `restim`, 1592 for the Rayleigh friction `tfrc`, 1602-1617 for the
  horizontal diffusion's `tdissd`, `tdissz`, `tdisst` and `tdissq`), and applies the rate over `delt2` in that scaled
  time (the diffusion at 3920-3934). The scaled time's unit is 1/`ww`, `sidereal_day`/2π seconds (`ww` at 1318), while
  `day_24hr` keeps its 86,400 s (`plasimmod.f90` 689), which no namelist of PlaSim's sets, so the conversion holds as
  stated only where the sidereal day lasts 24 hours: a stated τ acts over τ × `sidereal_day`/`day_24hr` of real time,
  under PlaSim's step of the dynamics and under patch 22's alike.
- **Found** on 2026-11-29 by the review of every use of the step that patch 22 took, and checked the same day in the
  pinned source.
- **Effect.** On Earth's control each time acts 0.27% short and on Mars 2.6% long. On the Moon, whose sidereal day
  lasts 2,360,592 s, each acts 27.3 times its stated length: the horizontal diffusion at T21's truncation, stated 0.2,
  1.1, 5.6 and 0.1 days for divergence, vorticity, temperature and humidity (B36), damps over about 5.5, 30, 153 and
  2.7 days, and the Rayleigh friction that Terluna's runs state at the top two levels, 20 and 100 days, over 546 and
  2,732. B36's waves crossing the truncation 3.7 times faster than on Earth meet a damping 27 times slower besides.
  Sized on one climate (below).
- **Status.** Fixed in the lab's series by patch 23 (2026-11-30), behind `NDAMPTIME` of `plasim_nl`, whose default 0
  keeps PlaSim's conversion: with 1, `readnl` sets the conversion's day to the sidereal day and each of the seven
  conversions gives `sidereal_day`/(2π τ), so that each time acts over its stated length by the air's own clock. The
  lab's writer sets it through `switches.damping_times`, `plasim` by default under the opt-in rule, and registry entry
  A15 warns where a run keeps PlaSim's conversion and a time acts more than 10% from its statement, a proposed
  threshold that leaves Earth's control and Mars silent. The conversions the patch covers and those it leaves, its
  verification and its limits are in `models/exoplasim/README.md`, "The damping times at their stated lengths (patch
  23)": at its default the patch gave Earth's control and the Open Moon byte for byte; the model's own print of each
  converted rate returned the stated days with the fix, 0.2, 1.1, 5.6 and 0.1 for the diffusion and 20 and 100 for the
  friction, where PlaSim's conversion returned 5.46, 30.05, 153.0, 2.73, 546 and 2,732 on the Moon; and short runs
  from cold starts stayed stable with the fix, alone and with patch 22's step (`lab/validation/damping_times.json`).
  Under PlaSim's step of the dynamics a stated time still spans 9.0% more of the Sun's clock than its statement on the
  Moon, the air's clock running A14's departure behind, and with both fixes it spans its statement by every clock. A
  study on a series before the patch can state its times multiplied by `day_24hr`/`sidereal_day`, 0.0366 on the Moon.
  The nudging time of the top level's temperature (`tnudget`, miscmod.f90) counts its days as sidereal days by another
  form, 2π × `tnudget`/`ww` seconds, and stays as PlaSim has it: the lab's writer states no entry of miscmod's, and
  the `miscmod_namelist` of Terluna's turned design run is empty, so both run without the nudging. B36's run with the
  times multiplied by 0.27 takes the switch in place of a second factor. Whether the paper counts A15 among the
  released codes' defects is open with the author. Open upstream; any report is the author's decision.
- **Sized** on 2026-11-30 by the four runs of A14's entry, which share one baseline
  (`lab/validation/twin_runs_a14_a15.json`). On the Moon the fix strengthens the diffusion and the top levels' friction
  27.3 times at once, and the climate parted from the baseline's in the first year: over years 6 to 10 the run with
  patch 23's conversion stood 7.5 K below the baseline in the global surface temperature (s 0.25 K) and 8.8 K below in
  year 10, where it still cooled 0.44 K a year under a net loss of 2.9 W/m² at the top. Its column vapour was half the
  baseline's, 179 against 360 kg/m², its rain 19% less and its cloud cover 0.42 against 0.47. The flow aloft nearly
  stopped: the largest zonal-mean wind fell from 22.9 m/s at σ 0.12 to 7.0 m/s at σ 0.21, the root-mean-square wind on
  the top two levels from 5.8 and 18.9 m/s to 0.8 and 4.1, and the kinetic energy at σ 0.5 to 16% of the baseline's; the
  air cooled 13–16 K above σ 0.4 against 7.9 K at the lowest level, and the surface at 86° N stood 4.8 K below the
  tropics', where the baseline held it within 0.7 K. At the turned sea site the rain moved from the afternoon into the
  night, whose share rose from 0.17 to 0.79, B_L rose 3.7 K by night to −6.5 K, and the lowest level's θe excess over
  its boundary layer's mean fell from 5.9 to 2.7 K. With both fixes the run followed the damping's, 7.8 K below the
  baseline, the two adding within the noise in the surface temperature, the rain and the vapour. The largest wind of any
  output stayed at 58% of the advective limit with the fix, in the first year, and at 14–20 m/s afterwards, against the
  baseline's 66%. A follow-up of the same day took up what these runs left open (below).
- **The parts** (2026-11-30, `lab/validation/twin_runs_a15_followup.json`). Two more runs gave the fix to one part at a
  time, the other part's times stated 27.32 times longer so that it acted as in the baseline; the model's own print
  confirmed each damping's days before a run started. Over years 6 to 10 the friction alone, 20 and 100 days on the
  levels at σ 0.04 and 0.12, cooled the global surface by 5.66 K, 0.76 of the fix's 7.46 K, and carried about four
  fifths of the change in the net radiation at the top, the column vapour and the sea site's B_L and all of the fall of
  the winds aloft. The diffusion alone cooled the surface by 0.58 K, carried 0.73 of the fall in cloud cover and about
  half of the fall in rain, and raised the largest wind of any output to 34.7 m/s, 76% of the advective limit. The two
  add in the rain, the vapour, the cloud and the net radiation, and their sum falls 1.2 K short of the pair's cooling.
- **Where the runs settle.** Carried to year 30, the baseline levelled at 305.11 K over years 26 to 30 (standard
  deviation 0.05 K, +0.14 W/m² at the top), 4.2 K above Terluna's years 45 to 49. The run with the fix reached its
  lowest yearly mean, 294.16 K, in year 23 and rose to 294.70 K in year 30 under +0.59 W/m², so it stands 10.5 K below
  the baseline and still adjusts by tenths of a kelvin. No output of either run held a frozen surface, snow or sea ice;
  with the fix the coldest surface of any output was 278.3 K.
- **The heat check.** PlaSim returns the kinetic energy its damping removes: under `NDHEAT` 1, the model's default and
  these runs' setting, `mkdheat` adds the friction's loss as heat at each grid point and the loss by the diffusion of
  vorticity and divergence as heat spread over each level (`plasim.f90`, `spectrald` and `mkdheat`). Of the seven
  damping terms those three remove kinetic energy, the diffusion of temperature and of humidity removes none and keeps
  each level's mean, and the Newtonian cooling and the sponge are off. Sized from the output's interval means, a lower
  bound, the kinetic sink is 0.03 W/m² in the baseline and 0.12 to 0.17 W/m² with the fix; the diffusion of temperature
  and humidity on sigma surfaces, weighted by the surface pressure over the relief, changes the column's heat by −0.08
  and by +0.27 to +0.37 W/m² with the fix. Against a change of 6.0 W/m² in the net radiation and a feedback of 1.4 to
  1.7 W/m² per kelvin, energy dropped by the damping accounts for no real share of the cooling, which follows the
  circulation that the friction stops.
- **A sweep of the times.** Four runs with every stated time multiplied by 13.66, 6.83, 3.415 and 1.708 join the
  baseline (27.32) and the fix (1). Over years 6 to 10 the global surface temperature read 303.96, 303.54, 302.51,
  300.15, 297.90 and 296.50 K, every halving moving it, and the temperature, the rain, the vapour and the winds levelled
  off over no range of the factor; the cloud cover, the net radiation and the sea site's B_L levelled off from 3.4 times
  down, and the sea site's rain changed between 6.8 and 3.4 times from an afternoon rain (night share 0.12 to 0.22) to a
  night rain (0.74 to 0.84). The climate of the lab's Moon therefore follows this numerical setting through the whole
  range, most of it through a friction whose 20 and 100 days are PlaSim's preset for the top two of ten levels and which
  acts here on the level at σ 0.12, where the baseline's jet peaks. The spectra bound the diffusion alone (B36). The
  fix's default, the friction's levels and times, the diffusion's times and the paper's count are the author's
  decisions.
- **A candidate and an Earth control** (2026-11-30, `lab/validation/twin_runs_a15_candidate.json`). A run with the
  diffusion's times stated at 10 times their preset and the friction held as the baseline has it stood 0.06 K from the
  baseline over years 6 to 10, with 2.5% less rain, the sea site's rain still in the afternoon and a kinetic spectrum of
  one slope, and failed one of the four statements fixed for it beforehand, its humidity's variance still rising toward
  the truncation at σ 0.21. The Earth control's spectra then showed the model at home cutting its last five wavenumbers
  as the Moon's runs do at the stated times, and the smallest waves of the two worlds turning over in about the same
  time (B36). For the diffusion the evidence therefore stands with the stated times under the fix, which the run with
  the fix given to the diffusion alone holds: 0.58 K cooler than the baseline, cloud cover 0.435 against 0.473, 9% less
  rain, an afternoon rain at the sea site and a largest wind at 76% of the advective limit. The friction stays without
  an anchor, and every run that keeps the design climate near the baseline's holds it 27.3 times weaker than its
  statement. Under either setting the lab's GCM levels near 305 K under Terluna's calibrations, so the design climate is
  to be locked again once the damping and the physics the series still lacks are settled.
- **Decided** on 2026-11-30 (`PLAN.md`). The Open Moon's runs take the fix with the diffusion at its stated times and
  the top friction stated at 546.4 and 2,732 days, so that the friction acts as it did under PlaSim's conversion, on
  the condition, met in direction by the sources read, that Titan's observations concur. The lab's writer states the
  friction through `top_friction_days`, and the Open Moon's study holds the setting as `design_corrected`. The
  model's default stays PlaSim's conversion, the paper's version 2 counts A15, and the friction's want of an anchor
  on the Moon is stated wherever the rain's timing over the sea is read.
- **The configuration checked** on 2026-11-30 by one run of thirty model years with this damping and the nonlocal
  boundary layer of B32, written from the study's `design_corrected` (`lab/validation/open_moon_corrected.json`). It
  ended with no abort, short of level: 304.4 K over years 26 to 30, still rising 0.31 K across them under a net
  gain of 0.68 W/m², 0.71 K below the baseline's 305.1 K, with 7.7% less rain. By the twin runs' feedback it heads
  for about 304.8 K, which puts the sunlight scale for 301 K near 0.91, an estimate. Its largest wind rises to 82%
  of the advective limit by year 28, and its kinetic spectrum keeps the stated diffusion's cut, beside the Earth
  control's.
- **The corrected damping alone under the physics' step** (L; `lab/design/gap_series.md`, section 37;
  `lab/validation/settings_apart.json`). `damp_dyn` repeats `fixed_dyn`, the baseline on the physics' step at the
  shield's full light under the table of rows held fixed, with this conversion as its one change (`NDAMPTIME = 1`,
  the diffusion at its stated times, the top friction stated at the 546.4 and 2,732 days over which it acted), for
  ten model years (2026-12-10; rules `f39913a`). In year 10 it stands 1.85 K below the baseline and loses 3.59
  W/m²: from year 4 on the surface cools 0.38 to 0.58 K a year, and from year 6 on the net flux stays between
  −3.64 and −2.82 W/m². The relative humidity of the middle air at σ 0.437 falls from 0.47 to 0.39 in the global
  mean, both cells strengthen to 67 and 67 × 10⁹ kg/s against the baseline's 47 and 51, the net flux gains 0.58
  W/m² per kelvin of cooling against 1.61, and the clear sky's outgoing infrared falls 0.94 W/m² per kelvin
  against 1.36. The part of the polar wave that drifts once in 9.43 years reads 0.06 and 0.26 m/s at the two
  poles, so the run cools without the swing. Beside the nonlocal boundary layer the damping's effect is 2.82 K
  (`nofactors_dyn` less `pbl_dyn`; B32, B18). With the friction acting over the lengths it had before, the cooling
  read here belongs to the conversion and the diffusion at PlaSim's stated times. One realization, ten years,
  every run of the square still adjusting. Which form of the damping stands in the Open Moon's design run is open
  with the author.
- **The diffusion's times sized under the physics' step** (L; `lab/design/gap_series.md`, section 39;
  `lab/validation/diffusion_sized.json`). `damp10_dyn` and `both10_dyn` repeat `damp_dyn` and `nofactors_dyn`, the
  runs of section 37's square at the stated times, with every time of the horizontal diffusion stated at ten times
  PlaSim's value under this conversion (2, 11, 56 and 1 days, as the candidate of 30 November held them) and the
  top friction at 546.4 and 2,732 days, ten model years at the shield's full light under the table of rows held
  fixed and the physics' step (2026-12-10; rules `6252958`). All nine predictions fixed beforehand hold. In year
  10 the ten-fold times leave the surface 0.18 K below the baseline under PlaSim's conversion without the nonlocal
  layer and 0.28 K below with it, where the stated times leave it 1.85 and 2.82 K below: 0.098 and 0.098 of the
  stated times' cooling, nearest a line in the diffusion's rate (0.066) among the three scales set beforehand, a
  line in the logarithm of the time leaving 0.304 and a line in the time 0.658. The relative humidity of the
  middle air at σ 0.437 reads 0.475 and 0.483 against 0.491 and 0.501 under PlaSim's conversion and 0.392 and
  0.377 at the stated times; the cells stand 3% to 10% stronger than under PlaSim's conversion; the net flux gains
  1.42 and 1.30 W/m² per kelvin of cooling against 0.58 and 0.57 at the stated times; and the common clock holds.
  Over years 9 and 10 the ten-fold times hold 2.5% and 2.6% less rain and 0.011 and 0.009 less cloud cover than
  their partners, the residue the candidate left under the earlier table. By the rules' grading the design run can
  take this conversion with the diffusion at ten times its stated times beside the nonlocal layer, at 0.28 K; that
  form gives up the likeness to the Earth control's spectrum on which the stated times were chosen. One
  realization of each, ten years, all six runs still adjusting. Which form stands in the design run is open with
  the author.
- **The three forms on a grid twice as fine** (L; `lab/design/gap_series.md`, section 40;
  `lab/validation/finer_grid.json`). `t42_plasim`, `t42_ten` and `t42_stated` run the Open Moon at T42 on the same
  fifteen levels under the physics' step of 14.4 minutes, with the nonlocal layer at the shield's full light under
  the fitted table: PlaSim's conversion, this conversion with each T42 time of the diffusion at ten times PlaSim's
  value, and this conversion at the stated T42 times, ten model years each from one spin-up of 20 model years after
  a cold start (2026-12-11; rules `570ce4c`). Of nine predictions fixed beforehand five hold and four fail. In year
  10 the stated times stand 1.06 K and ten times 1.25 K below PlaSim's conversion, where at T21 they stand 2.82 K
  and 0.28 K below it: by the rules the outcome lies between agreement and the T21 dependence, the forms give no
  reference climate, and the grouping is the other one, PlaSim's conversion apart from the two forms under this
  conversion, which stand 0.19 K from each other. Every T42 form is colder than every T21 form (291.0 to 292.3 K
  against 294.7 to 297.5 K in year 10) and drier in the middle air (0.31 to 0.36 at σ 0.437 against 0.38 to 0.50),
  with cells of 73 to 89 × 10⁹ kg/s against 51 to 78, so each stands on the stated times' side of the thresholds
  the rules set for the comparison; the T42 run at the stated times stands on its T21 partner's own lines of middle
  air and cells extended to its surface temperature. Under PlaSim's conversion the T42 configuration heads for
  about 293 K, where the T21 run heads for 296.3 K. The spin-up ended at 291.13 K, still warming 0.20 K a year with
  its jets still gaining, the run at the stated times is read in the middle of a swing of 5.9 W/m² in its net flux,
  and the T42 runs stand 3.5 to 6.2 K colder than their T21 partners, so each difference is a difference of
  adjusting runs and the comparison of grids mixes the grid with the state. One realization of each. As that
  record reads it, the test speaks for the stated times among the three forms at T21 and removes the reason for ten
  times, their nearness to PlaSim's conversion, which holds at T21 alone. Which form stands in the design run is
  open with the author.

### A16. PlaSim: the surface's reflected infrared stays with the ground (L; open)

- **Defect.** At the end of `lwr` the block that corrects for a surface short of black takes (1 − ε) of the
  downward infrared at the ground and adds it, through the transmissivity to the surface, to the upward flux at the
  top of each layer, in a loop that stops above the ground (`radmod.f90` of the pinned source, lines 2441 to 2449).
  The ground's own net flux therefore counts the whole downward flux as absorbed, and the lowest layer loses the
  reflected share that the ground keeps.
- **Found** on 2026-12-05 in the reading of the lunar longwave correction (`lab/design/gap_series.md`, section 22;
  `lab/validation/lunar_longwave_layout.json`, `noticed`); the block was read again in the pinned source for this
  entry.
- **Effect.** Over the Open Moon's sea, at an emissivity of 0.98, the ground keeps 9.7 W/m² on the lab run's
  columns. Against the reference under the power lay-out the copy of `lwr` cools the lowest layer 12.1 W/m² too much
  over sea and 1.1 W/m² over land, and its ground takes 9.3 and 1.1 W/m² too much, so this term holds most of both
  contrasts and likewise of the 16 against 6 W/m² in B18's first numbers. The lunar fit leaves the ground's row at
  zero, sets the lowest sea row to −11.4 W/m² and the top sea row 8.2 W/m² above the land's, and so passes the
  sea's share to the top layer. On Earth 2% of the 310 W/m² of clear-sky infrared that reaches the ground is about
  6 W/m², beside the 7.0 W/m² that the fixed-sea Kuo run's sea takes (B50); that relation is unread. The table
  fitted on Earth (B18) holds +7.0 W/m² for the ground over sea and −13.5 W/m² for the lowest layer there, of
  which this term would supply about 6 W/m² each [int].
- **Fix and status.** None. A refit of `lwcorr.dat` could give the ground its row; a change to `lwr` itself would
  be a patch with its Earth control. Open, found by reading, with no run.
- **In the lab's fit** (L; `lab/validation/longwave_fit_tool.json`). The fit tool gives the ground its row or
  leaves the reflected share where `lwr` puts it (`python/climate/gcm/longwave_fit.py`, `ground`). On the 60
  snapshots of `base`'s hourly rerun the ground's row is +9.1 W/m² over sea and +0.9 W/m² over land, with −12.4
  and −0.8 W/m² in the lowest layer; without the row the lowest layer takes −3.2 and +0.06 W/m². The run of
  section 23 read the table without the row (B18); the table with it stays a calculation.

### A17. PlaSim (`icemod.f90`): thin sea ice counts incoming atmospheric heat twice (L; fixed in study patch)

- **Defect.** In pristine ExoPlaSim 3.4.2 (`plasim/src/icemod.f90`), when sea ice is thinner than the minimum skin
  thickness `xmind = 0.1` m (line 57), `skintemp` assigns the full incoming atmospheric heat flux to melt
  (`xqmelt(jhor) = xheat(jhor)`, line 1772), while `mkcflux` separately copies the same flux into the conductive flux
  (`xcflux(:) = xheat(:)`, lines 1392–1394). Afterwards `subsnow` deducts any snow melt from `zqmelt = xqmelt` and adds
  the remaining balance to `xcflux` (lines 1261–1278), so bare sea ice thinner than 0.10 m passes `2 * xheat` into
  `mkice`.
- **Found** on 2026-12-13 during the coupled-sea ice checks (`lab/design/open_moon_seas.md`, "Fixed depths and the ice
  calculation"; `models/exoplasim/check_ice.f90`), and verified against pristine `icemod.f90` in the pinned
  `exoplasim-3.4.2.tar.gz` archive.
- **Effect.** Driven by the standalone ice harness `models/exoplasim/check_ice.f90`, a ±20 W/m² atmospheric flux on
  5 cm of bare sea ice produced 40 W/m² of melting or freezing before repair against 20 W/m² after, leaving a maximum
  pulse residual of 2.9 × 10⁻¹³ W/m² across all six test conditions (including snow melt and open-water shortwave
  penetration). In the 50 m freshwater Open Moon slab run over years 61–70, activating the repair shifted global mean
  surface temperature from 10.884 to 10.889 °C and raised peak 71.5-hour mean ice thickness from 1.15 to 1.28 m
  (`lab/validation/open_moon_seas.json`). Because the error acts on bare sea ice thinner than 0.10 m at any gravity,
  any PlaSim run with interactive thin sea ice (`nseaice = 1`, `nice = 1`, `ntskin = 1`, `nsnow = 1`, `nfluko = 0`)
  hits it.
- **Fix and status.** Repaired in the optional study patch `models/exoplasim/patches/studies/sea-exchange.patch`
  (activated by `thin_ice.fix` or `ocean.mode`), which zeroes `xcflux` ahead of `subsnow` whenever `0 < xiced < xmind`
  and restricts penetrating shortwave to ice-free water above freezing. Open in the standard ExoPlaSim patch series and
  upstream.

## (b) Earth constants, units, geometry and fitted forms in upstream code

These were found mostly by reading source. Each fix is either a **general repair** (a parameter whose default
reproduces the original, a unit correction, or a scaling law) or a **calibration** (a multiplier or correction fitted
to a reference on the lunar design column), as `paper/notes/ideation.md` defines them.

### B1. CM1: gravity 9.81 in four places, and Morrison fall speeds (R)

- **Defect.** Pristine cm1r22.0 sets `g = 9.81` in four places:
  - `constants.F:113`, the default branch;
  - `module_ra_etc.F:412`, which RRTMG uses to convert pressure to layer mass;
  - `getcape.F:99`;
  - `morrison.F:460` (`G = 9.81`).
  Morrison's fall-speed laws V = A D^B and their caps (`UMR=MIN(UMR,9.1*dum)`, `morrison.F:2153` and four more
  sites; the 1.2 and 20 m/s caps likewise) hold Earth's gravity implicitly.
  - `constants.F` also sets 9.81 in the branches for test cases 4 and 5 (`:82`, `:93`), which Terluna's cases
    (`testcase` 0) do not use (V).
- **Fix** (16319e1, 2026-09-27; `climate/crm/cm1_run.py:715-730`):
  - the four values become the build constant `TERLUNA_G` (GM/R² = 1.6242 m/s² for `moon` builds, 9.81 for
    `earth_g`);
  - Morrison's coefficients and caps scale by (g/9.81)^((B+1)/3), because a regime's Reynolds number grows as the
    Best number, which is proportional to g (`cm1_run.py:62-75`).
- **Verified.** By code tests only: `climate/tests/test_cm1_run.py:145` checks the scaling, and `earth_g` builds keep
  9.81. The gravity-similarity pair meant to test the scaled microphysics never convected (see the verification
  record).
- **Effect.** Required for every lunar run. Cloud droplets fall 6× slower, raindrops 2.9× and graupel 2.3×
  (`climate/crm/README.md:31-36`).
- **In the lab's series** (patch 06 of `models/cm1/series-lab`, 2026-11-11). The gravity is the namelist's `world_g`,
  whose default is the build's `TERLUNA_G`, so that one build without the macro serves every world. `set_constants`
  gives CM1's `g` the entry, from which the dynamics and Morrison's scheme read it as before; RRTMG's two
  initialisations and the CAPE diagnostic take `g` as an argument, where each held a compile-time constant. In the
  suite the constants, the diagnostic, one column of RRTMG and one of Morrison's scheme, handed the Moon's gravity,
  return the bits of the same code with it compiled in, under both of the builds' flag sets
  (`python/climate/tests/test_cm1_world.py`). In single scratch runs of that day, three hours of Terluna's 45° N
  ring from a rainy restart agreed byte for byte, output and restart files alike, between a build with the Moon
  compiled in and one build told the Moon by its namelist, under both flag sets, and CM1's released supercell
  kept its output at the defaults. The MYNN and MYJ schemes keep the build's gravity and stop
  a run whose `world_g` differs from it, and the lab's adapter compiles the gravity in until the one-day segments
  and the timing of plan stage 3 pass (`models/cm1/README.md`, "The world from the namelist").

### B2. WRF-ELEC NSSL: gravity 9.8 and fall-speed laws (R)

- **Defect.** WRF-ELEC's NSSL module sets `gr = 9.8` as a parameter and again as an assignment
  (`module_mp_nssl_2mom_elec.F:942`, `:8431`). Its fitted fall-speed laws hold Earth's gravity.
- **Found** in the electricity plan (a21a615, 2026-10-02). **Fixed** in 6027230 (2026-10-04):
  - `gr` becomes the build's gravity;
  - each fitted law scales by (g/9.81)^((b+1)/3), only where the particle is present (`GRAVITY_TEXT` and
    `GRAVITY_PATCH`, `climate/crm/cm1_elec.py:437-487`).
- **Verified.** `test_cm1_elec.py:116`: the scaling acts only where the particle is present and not at Earth's
  gravity. The Earth supercell agrees with CM1's own NSSL twin (verification record).
- **In the lab's series.** Patch 03 of the electrified series still reads `TERLUNA_G`, so an electrified build
  compiles its gravity in while the lab's patch 06 reads the rest of the model's from the namelist (B1). A companion
  patch that hands NSSL's fall speeds and ventilation the namelist's gravity is still to write. CM1's own copy of
  the NSSL scheme, which the electrified build replaces, keeps `gr = 9.8` (`module_mp_nssl_2mom.F` 935, 6857), and
  the registry refuses it at another gravity since 2026-11-11 (`cm1-earth-g-schemes`).

### B3. WRF-ELEC NSSL: ventilation tied to Earth fall speeds (R)

- **Defect.** Rain's ventilation takes the fixed coefficients `ar` and `ax(lr)` instead of the scaled speeds: in
  `NUCOND`, where rain evaporates, and in the gather-scatter routine (pristine `Sqrt((ar*rhovt(mgs)))` at
  `module_mp_nssl_2mom_elec.F:15500`, `:15539`, `:24210` and more). Cloud ice's ventilation takes a Reynolds number
  fitted on Earth.
- **Found** on 2026-10-06 (1fa7f41) by a code review of the electrified build. The project's first gravity patch had
  missed it (C12).
- **Fix.** Both scale as the fall speeds do, at all 11 sites (`cm1_elec.py:482-487`). There is no switch, and
  nothing changes at Earth's gravity.
- **Verified.** `test_cm1_elec.py:116` asserts that no rain ventilation is left on Earth's coefficients.
- **Effect.** In every NSSL run before `box_0e_elec_corrected`'s restart from day 0:
  - lunar rain evaporated 1.3–1.5× too fast for its drop sizes;
  - the larger ice crystals deposited up to 15% too fast (`climate/crm/README.md:1607-1617`).
  Snow, graupel and hail, and the Morrison scheme, were right.

### B4. WRF-ELEC: the 180 kV/m cap on the breakdown field (R)

- **Defect.** The breakdown field is 284 kV/m × (ρ/1.225 kg/m³), held within 50–180 kV/m
  (`module_discharge_msz.F:674`; `climate/crm/fortran/terluna_lightning.F:28`).
  - On Earth the cap acts below about 4.5 km, beneath where flashes start.
  - In lunar air it acts below about 36 km. It lowers the field by 4% at 34 km, 10% at 30 km, 23% at 20 km and 44%
    at the ground (`climate/crm/README.md:1640-1651`).
- **Found** on 2026-10-04 (bf2fa5e). In `box_0e_elec`'s first lunar day, 84 of 162 flashes started at 32–34 km.
- **Fix.** `lightning` 4 (branched lightning without the cap) is the lunar default (`cm1_elec.py:151`; 62b4c1e). The
  50 kV/m floor stays; it applies above about 100 km.
- **Effect.** In the uncapped rerun, a third of flashes started below 34.8 km against half, with 123 flashes against
  162. The runs are separate realizations (A6).

### B5. WRF-ELEC: the −7 °C ground-strike level and the stopping field (R)

- **Defect.** A downward channel counts as a ground strike when it reaches air warmer than −7 °C in charge of the
  matching sign (`module_discharge_msz.F:2039`). This is about 5 km above Earth's ground but 27–34 km above the
  Moon's. WRF-ELEC's Earth-calibrated stopping field for ground flashes (`elgtfestopcg = 0.15` of breakdown,
  `module_discharge_msz.F:313`) halted every lunar downward channel 15–25 km up (`climate/crm/README.md:2016-2030`).
- **Fix.** 2026-10-05:
  - the −7 °C rule became the lunar default as an upper bound (da3253f);
  - a leader-crossing condition (`var1`, the channel's internal field at sea-level density) requires the leader to
    keep its streamer zone's potential down to the ground. 1 kV/m is the lunar default (f197ee3, ac55dc2).
- **Effect.**
  - Under the stopping field, no ground strikes (lower bound).
  - Under the −7 °C rule on days 40.5–42, 21 of 144 flashes (upper bound).
  - The leader crossing passes 82–100% of those at 1–3 kV/m and half at about 10 kV/m.
  - The main run had a fifth of its 530 flashes as negative ground strikes (94082be).
- **Remains.** The 1 kV/m value is the literature's central value for a thermalised leader, not a lunar measurement.

### B6. WRF-ELEC: the 0.75-s sub-step (R)

- **Defect.** The 0.75-s sub-step lets graupel settle through about 1% of WRF-ELEC's 500-m layers. In the boxes'
  charging zone (25–35 km) the layers are 2 km deep and graupel falls at 0.44 of Earth's speed.
- **Fix.** `substep_s` 6.8 s for lunar runs (`cm1_elec.py:151`; `terluna_elec.F:62` keeps WRF-ELEC's 0.75 s as the
  default), from 13c839e on 2026-10-04. The driver rounds to whole sub-steps, so the boxes run one 8-s sub-step per
  model step (`climate/crm/README.md:1623-1630`).

### B7. WRF-ELEC: Earth calibrations retained (R)

- **Retained as calibrated for Earth.**
  - The 50 MV and 10 kV/m conditions for a ground strike.
  - The 0.9 and 0.8 fractions of breakdown for starting and propagating a channel.
  - The 200 V/m internal field.
  - The NOx yield per metre times 0.1 (`climate/crm/README.md:1630-1633`).
  - The Earth conductivity table for screening option 1.
  - The laboratory charging laws.
- **Tested.** Takahashi's law (`isaund` 1) against Saunders and Peck (`isaund` 12, the default) on 2026-10-05
  (b5a797a). Flash rates and separated charge were alike, but Takahashi's law inverts the storms' polarity, with the
  main negative charge at 48–58 km.
- **Remains.** The deciding measurement, for fast rimed ice in little cloud water at −5 to −16 °C, is not available
  (0e9642f).

### B8. CM1 RRTMG: Earth's atmospheric composition (R)

- **Defect.** RRTMG sets CO₂ from the calendar year, `co2 = (280 + 90 exp(0.02 (yr − 2000))) × 10⁻⁶`. It also carries
  Earth's CH₄, N₂O and halocarbons, and an ozone profile.
- **Fix** (16319e1). CO₂ and O₂ are compiled in from the forcing GCM run (`TERLUNA_CO2`, `TERLUNA_O2`), and the other
  gases and ozone are set to zero (`cm1_run.py:746-763`). The setup checks the build's compiled air against the
  forcing run and refuses a mismatch (`cm1_run.py:2444-2449`).
- **In the lab's series** (patch 06, 2026-11-11). CO₂ and O₂ are the namelist's `world_co2` and `world_o2`, mole
  fractions whose defaults are the build's macros, and RRTMG's two drivers take them as arguments. In the suite one
  column of RRTMG, longwave and shortwave, handed the Open Moon's CO₂ and O₂ returns the bits of RRTMG with them
  compiled in, and twice the CO₂ lowers a clear column's outgoing longwave by 4.4 W/m². The gases set to zero stay
  so in every build: an Earth case of CM1 runs without Earth's ozone, methane and nitrous oxide
  (`models/cm1/README.md`, "The world from the namelist").

### B9. CM1 RRTMG: the unfiltered solar spectrum (R; open)

RRTMG takes the Sun's own spectrum, not the shield-filtered one. At 0° E this accounts for 5 W/m² of the
difference in clear-air absorbed sunlight between CM1 and the GCM (`climate/crm/README.md:927-931`; 36e29c4,
2026-09-29). It has not been fixed.

### B10. CM1: Earth-day settings, and Earth's rotation and radius in the beta plane (R; beta plane V)

- **Fixed in 16319e1:**
  - soil layers of 1–16 cm, sized for Earth's diurnal wave, become 5–80 cm (`cm1_run.py:768`);
  - the solar geometry becomes a lunar day of `var19` seconds at `var17` W/m², starting at hour angle `var18`, with
    the hour angle growing along a ring that wraps the Moon (`var16`) (`SUN_BLOCK`, `cm1_run.py:77-104`). CM1's
    Sun keeps a declination of zero, "equinox sunlight", which ignores the 1.54° tilt;
  - the Rayleigh damping time (300 s) and the PBL asymptotic length (75 m) scale by the gravity ratio
    (`cm1_run.py:2004-2005`).
- **In the lab's series** (patches 07 and 08, 2026-11-11). The soil's top layer is the namelist's `soil_dz1`, 0.05 m
  by default, from which the four layers below double, so that a case states the depth its world's day reaches:
  CM1's 1 cm times the square root of the solar day in Earth days, where 5 cm on every world leaves an Earth case
  with layers five times too thick. The Sun's declination is the namelist's `sun_decl`, in degrees north and 0 by
  default, and the zenith cosine takes its spherical form, sin(lat) sin(δ) + cos(lat) cos(δ) cos(hour angle). In the
  suite the lines that lay out the soil and the block that sets the Sun keep their bits at the defaults, the layers
  double from the top layer they are handed, and the Sun follows the formula to 2 parts in 10⁶ and stands on the
  horizon at the lab's sunrise hour angle. The effect of either entry on a run is unmeasured
  (`models/cm1/README.md`, "The world from the namelist").
- **Bypassed, not changed (V).** CM1's beta plane derives its latitude and gradient from Earth's rotation,
  `omega = 2π/86400` (`constants.F:25`), and Earth's radius, 6,370 km (`constants.F:119`). It does so as
  `phi = asin(fcor/2Ω)` and `beta0 = 2Ω cos(phi)/earth_radius` (`param.F:9715-9718`).
  - Terluna's tilted rings overwrite `f2d` after that block (`CORIOLIS_BLOCK`, `cm1_run.py:259-270`).
  - The boxes and latitude rings run on an f-plane (`betaplane` is 1 only for tilted rotating rings,
    `cm1_run.py:1997`).
  - So no Terluna result depends on it. A lunar run that enabled CM1's own beta plane would get Earth's beta.

### B11. PlaSim: convective cover counted per model day (R)

- **Defect.** Slingo's convective cover, 0.245 + 0.125 ln P with P in mm/day and capped at 0.8, divides rain by
  PlaSim's own solar day (`zrfac = solar_day * 1000.0`, rainmod.f90). On the Moon that day is 29.8 Earth days, so
  the formula reads rain about 30× too heavy and adds 0.42 to the cover, up to the cap
  (`climate/gcm/README.md:454-461`).
- **Found** on 2026-09-25 (86bfb63).
- **Fix.** `CONVDAY` (`CONVECTIVE_EDITS`, `exoplasim_run.py:238-247`). `convective_day_s` defaults to 86400; 0 keeps
  PlaSim's behaviour (`:121`).
- **Verified.** `regression_convday_off` and `regression_convday_on` (verification record).
- **Effect.** The Moon settled 1.6 K warmer, 298.0 → 299.6 K, with cover 22% → 20% and cloud effect −7.8 → −5.8 W/m²
  (`climate/gcm/README.md:467-490`).
- **Remains.** Slingo's fit itself remains Earth's. A test with the cover near its floor (`convective_day_s` 2400)
  warmed the Moon by 1.7 K and was not adopted (20ff260).
- **Class (V, 2026-10-17).** The paper's second draft classes B11 with the upstream defects of (a): ExoPlaSim's
  description says it replaced the solar day with 86,400 s in its unit conversions, and this one was left in
  place. Synchronous runs carry it too, since the rotation period still sets the model day there: +0.23 to the
  cover for TRAPPIST-1e's 6.1-day rotation, +0.31 for Proxima Centauri b's 11.2 days
  (`paper/tools/regime_calc.py`). Not yet reported upstream.

### B12. PlaSim: CCM3 cloud water with geometric height (R)

- **Defect.** PlaSim diagnoses the cloud water its radiation sees with CCM3's profile: 0.21 g/m³ at the ground,
  falling off with geometric height on a scale of 700 ln(1 + PW) m. Its heights are computed with the planet's
  gravity (rainmod.f90, `mkclouds`). At a sixth of Earth's gravity, pressure levels stand six times higher, so
  clouds above about 20 km, most of the cover, held almost no water (`climate/gcm/README.md:367-399`).
- **Found** on 2026-09-25 (071f5ce) from the layer-by-layer water paths of run A's final year
  (`climate/gcm/cloud_water.py`).
- **Fix.** `CWGREF` and `CWSCALE` (`RAINMOD_EDITS`, `exoplasim_run.py:221-235`) through `cloud_water`
  (`exoplasim_run.py:115`):
  - `'plasim'` is unmodified;
  - `'earth_path'`, the default, counts heights at Earth's gravity;
  - `'full_column'` is the upper bound.
- **Verified.** `A_patch_check` (verification record).
- **Effect.** The Moon settled about 2.5 K warmer, 295.5 → ~298 K. The cloud effect went from −10.7 to −7.8 W/m². The
  full-column bound settled near 292 K (`climate/gcm/README.md:414-452`).
- **For cold cloud.** `'earth_path'` gives each pressure Earth's in-cloud water. Under the ice optics, patch 26 of the
  lab's series scales that path to the world's gravity on the levels a calibration holds (B19).

### B13. PlaSim: Earth's horizon slant factor (R)

- **Defect.** PlaSim stretches the low Sun's water path by Earth's horizon magnification, 35/√(1 + 1224 μ²)
  (radmod.f90, `swr`). The Moon's factor is 13.5 for water and 7.1 for well-mixed air
  (`climate/gcm/README.md:1025-1027`).
- **Found** on 2026-10-14 (2ac4359).
- **Fix.** `ZMLUNAR` (`exoplasim_run.py:365-369`) is set whenever `--twilight` is not `none` (default `full`).
  For CO₂ and O₂, `ZMAIRLUNAR` (`GAS_EDITS`) is set with `--gas-bands` (on by default).
- **Effect.** Included in B14's numbers. The runner's `path` mode, which isolates it, was not run.

### B14. PlaSim: flat, sunlit-only radiation columns (R)

- **Defect.** PlaSim, like RRTMG in CM1, lights a column only while its Sun is above the horizon and treats each
  column as flat layers. In the Moon's tall air (mass-mean height 48.6 km), the curved geometry takes in 10.3 W/m²
  more sunlight and lets out 16.2 W/m² more infrared, 5.8 W/m² net. Twilight puts 1.4 W/m² on the ground with the
  Sun below the horizon (`research/decisions.md:369`).
- **Fix.** `twilight_term`, `twilight_lw` (`TWILIGHT_EDITS`, `exoplasim_run.py:316-441`) and, in CM1, the
  `moon_omp_twilight` hook (`var20`, `cm1_run.py:882-966`). This has been the GCM's default (`--twilight full`)
  since 55e5020. The patch lives only in a separate ExoPlaSim copy outside the repository
  (`exoplasim_run.py:747`).
- **Effect.**
  - 20 years with the first ledger's terms: 0.65 K cooler. The clouds gave back most of the geometry's loss.
  - A sunlight-only branch warmed 3.7 K in four years and was stopped (`climate/gcm/README.md:1042-1063`).
  - In CM1 the local effect is below detection (C8).
- **The clear share (Terluna `domain/climate` b73fa088, 2026-10-19).** The ledger's terms are clear-sky values, and
  the patch above adds each layer's sunlight and lets out its infrared in every column, cloudy or clear. Terluna's
  `TWILIGHT_CLEAR_EDITS` (`NTWLCLEAR`) take each layer's sunlight in the clear sky above it and its escape and the
  ground's through the cloud above at PlaSim's longwave transmissivity. A twin of the 301 K branch without them
  settled about 1 K warmer, 301.9 against 301.0 K, both runs carrying the double count of C21 (Terluna's
  `climate/gcm/README.md` at `39c5ee04`, "The design years (20 October)"). In the lab's series since 2026-11-16 as
  patch 15, off by default (`models/exoplasim/README.md`, "The twilight's clear share and its single count").

### B15. PlaSim: no CO₂ or O₂ in sunlight (R)

- **Defect.** PlaSim's two shortwave bands carry no CO₂ or O₂, so the sunlight their lines take high in the Moon's
  deep column went where the water is.
- **Found** on 2026-10-14 (6a16d63).
- **Fix.** `NGASBANDS` (`GAS_EDITS`, `exoplasim_run.py:471-513`), with fits in
  `climate/results/gcm/shortwave_gases.json`. On by default since 55e5020.
- **Effect.**
  - With B14, 20 years settled near 292.0 K, 2.9 K under the design case, with 7.6% less rain.
  - Holding the design temperature then needed a sunlight scale of 0.970 (3.0% dimming) instead of 0.95
    (`research/decisions.md:370-372`).
  - The layers' misplacement fell from 1.71 to 0.97 W/m² rms (`climate/gcm/README.md:1102`).

### B16. PlaSim: Rayleigh coefficient and water continuum (R, L; calibration)

- **Defect.** ExoPlaSim derives a Rayleigh coefficient from the spectrum, normalised to a 5772 K blackbody's
  ultraviolet. For the titania-filtered Sun this gives 0.214, too low (V: `MOST_DIAG.00000` of `A_uncalibrated`).
  PlaSim's water continuum `TH2OC` = 0.024 over-absorbs at lunar water paths.
- **Found** on 2026-09-25 (0a33f3c) against the line-by-line model on the GCM's own columns. When warm and moist, the
  clear-sky albedo was 0.203 against 0.248 and the longwave 12 W/m² too low (`climate/gcm/README.md:222-252`).
- **Cause in the code** (L, 2026-12-02, read on the lab's Earth control; `lab/validation/earth_control_warmth.json`).
  `solarini` (`exoplasim/plasim/src/radmod.f90` of the pinned ExoPlaSim 3.4.2, sha256 `eb8e9e1c…5261`, lines
  166–579) computes its 5772 K reference blackbody on PlaSim's own 2,048 wavelengths, which begin at 316 nm (lines
  197–217). Under a star file it replaces those wavelengths with the file's (lines 219–227), which begin at 200 nm in
  the Earth control's `sun_hr.dat`, and then integrates the blackbody's values over the file's wavelengths (lines
  278–298). Each blackbody value is thus weighted by λ⁻⁴ at a shorter wavelength than its own, so the reference
  cross-section `zchi` (line 301) comes out 3.40 times too large and the coefficient of line 302 as much too small.
  - For the unfiltered Sun (TSIS-1) the code returns 0.27380592547901, the value the Earth control prints (line 372),
    where PlaSim's Earth value is the 1.0 declared at line 118. With the blackbody evaluated on the file's
    wavelengths, the same formula returns 0.930.
  - A run without a star file and with `NSTARTEMP` 0 skips `solarini` (lines 801–855) and keeps 1.0.
  - The coefficient multiplies the scattering optical depth in `swr` (line 1916). At 0.274 PlaSim's direct-beam
    formula reflects 7.3 W/m² from the clear sky in the global mean, against 25.3 W/m² at 1.0.
- **What the Open Moon's calibration makes up.** The fitted `RAYSCALE` of 2.237 raises the coded 0.214 to 0.479.
  That fit, made against the line-by-line model on the GCM's columns, makes up the coded shortfall together with the
  titania filter's own change of the spectrum; the two parts are unseparated, since the coded value was left
  unrecomputed from the filtered spectrum's file (the lab's interpretation).
- **Fix.** Calibration, not a general repair:
  - `RAYSCALE` (`RADMOD_EDITS`, `exoplasim_run.py:206-217`): 1.8, then 2.215 (74fed6c), then 2.237 (55e5020);
  - `TH2OC` 0.004.
  - For Earth-like controls the rule was decided on 2 December 2026: a control states `RAYSCALE` as the reciprocal
    of the coefficient `solarini` computes for its star file, 3.6522 for the lab's Sun, whose coefficient is
    0.27380592547901383. The lab's Earth control states that scale in its scenario (`sunlight.rayleigh_scale` in
    `lab/worlds/earth/scenarios/control.toml`), and the lab's writer puts a scenario's stated scale in a first
    run's `RAYSCALE` and in the run's record (`exoplasim.rayleigh_scale`; `lab/tests/test_exoplasim_files.py`). A
    scenario that states none keeps 1, a later run takes its calibration's scale, and the Open Moon's 2.237 and
    the patch's default of 1.0 stay as they were.
  - Two further steps are proposals. A registry entry for B16 would warn where an Earth-like world runs under a
    star file at `RAYSCALE` 1: it needs the written scale among the quantities the registry reads for a GCM run,
    which the ExoPlaSim writer has yet to supply, and a threshold for an Earth-like world, proposed as the Sun's
    unfiltered light on a scenario whose first run states no scale. A patch to `solarini` behind a switch would
    evaluate the blackbody on the wavelengths it is integrated over, which gives 0.930 for the lab's Sun and
    requires a new fit of the Open Moon's `RAYSCALE`.
- **Effect.** The uncalibrated design case passed 310 K and was still warming (315.5 K at year 12 in
  `gcm-runs/A_uncalibrated/progress.json`, V). The calibrated run A settled at 295.5 K.
- **Size on Earth** (2026-12-02: three runs of the lab's Earth control at T21 on ten levels, ten model years from a
  cold start, one realization each; observed values are literature values).
  - Under identity calibrations, with `RAYSCALE` 1, the control held 295.85 K over years 6–10, 7.85 K above 288 K,
    while still warming by 0.41 K a year.
  - The same run at `RAYSCALE` 3.6522, which restores a coefficient of 1.000, held 290.81 K. It absorbed 8.5 W/m²
    less sunlight in year 1 and 10.7 W/m² less over years 6–10, and so removed 5.04 K, 64% of the control's excess.
  - A run without a star file, at 360 ppm of CO₂ and 1367 W/m², held 291.23 K, 0.42 K above the run at 3.6522.
  - The remaining 2.8 K belong to the infrared budget: read at 288.0 K, the run at 3.6522 emits 233.1 W/m² against
    the observed 240.1 W/m² while it absorbs 237.8 W/m² of sunlight against the observed 240.9 W/m². Its net flux,
    fitted on its surface temperature, crosses zero at 291.2–291.4 K, the estimate of its settled temperature.

### B17. PlaSim: Lacis–Hansen water absorptivity (R; calibration)

- **Defect.** PlaSim's near-infrared band absorbs through Lacis and Hansen's formula fitted to Earth's water paths.
  It levels off toward half the sunlight, so over the Moon's longer paths the air absorbed 7.7–8.2 points of the
  arriving sunlight too little on 11 columns (be50d8b, 2026-09-29).
- **Fix.** Calibration: `SWH2OSCALE` (`SHORTWAVE_EDITS`, `exoplasim_run.py:272-286`), 1.356 (74fed6c), then 1.292
  with the CO₂ and O₂ bands (55e5020).
- **Effect.** The corrected Sun plus this recalibration cut rain by a further 18% (`climate/gcm/README.md:659-666`).
- **Remains.** About 0.19 K of ground in the column's misplaced sunlight remains: water's lines just under the
  tropopause. A pressure exponent on the water path fitted worse at every value below 1 and was rejected
  (`climate/gcm/README.md:1103-1112`).

### B18. PlaSim: Sasamori longwave by height (R; calibration, opt-in)

- **Defect.** Against the correlated-k model on about 2,100 cloud-free 3-day means, PlaSim's broadband longwave is
  9.7–11.9 W/m² too cooling in the lowest two layers and up to 12 W/m² too little cooling aloft. Its own continuum
  and path exponents cannot move this (`climate/gcm/README.md:767-790`).
- **Found** on 2026-10-17 from the heating-by-process diagnostics (a822183).
- **Fix.** `NLWCORR`: an extra escape to space per layer, fitted over land and over sea and scaled with T⁴
  (`LW_CORRECTION_EDITS`, `exoplasim_run.py:518-571`). It is opt-in via `--longwave-correction` (`:1364`), from
  b6171de.
- **Verified.** In-model against its Python copy (verification record).
- **Effect.**
  - One year: the ground warmed 3.0 K and was still warming; the top two levels cooled 7–11 K; high cloud rose from
    20% to 46% of the sky.
  - Twenty years with B19 (`A28_corrected_970_lw_ice`): 306.5 K over years 10–19, 11.5 K above the design case
    (e790666).
- **Checked near 301 K** (Terluna `domain/climate` 6fb0958). The 295 K fit leaves layers up to 5.9 W/m² off over
  land and 6.8 over the sea at 301.2 K, and 4.2–7.6 W/m² in the worst layers at 302.5 K; a refit on 301 K columns
  holds within 0.3 W/m² there.
- **Remains.** Each fit holds near its own state, level set and convection scheme. On Terluna's settled 301 K design
  years the refit holds within 1.9–2.65 W/m² by layer (8641746); on the Betts–Miller scheme's climate it leaves
  3.38 W/m² (5578b55); carried onto 14 or 15 levels it leaves 6.4–8.8 W/m², so runs on those sets take a refit on
  their own columns (6c78965, 805691b, 00da68d, 3fd43d5).
- **On Earth** (L; `lab` bb88ddb; `lab/design/gap_series.md`, section 20;
  `lab/validation/earth_clear_sky_infrared.json`). The defect keeps its sign and its size on the Earth control with
  the sea at its files (ten levels, T21, 400 ppm of CO2, `NLWCORR = 0`). An off-line copy of `lwr`, which returns
  the run's clear-sky outgoing infrared within 0.01 W/m² in the global mean, was set against the correlated-k model
  on 737,280 columns of years 6 to 15 of the Kuo run: PlaSim cools the lowest two layers 11.1 and 7.6 W/m² too much
  and the four layers above σ 0.4 by 1.8 to 8.3 W/m² too little, 27 W/m² of cooling too much below σ 0.5 and
  24 W/m² too little above, with the lowest layer 13.8 W/m² too much over sea and 4.4 W/m² over land. At the top
  the scheme's outgoing infrared stands 2.2 to 3.3 W/m² below the reference's, by the lay-out of the humidity inside
  each reference layer (B50). The lunar tables of `NLWCORR` belong to lunar columns, so Earth takes a fit of its
  own.
- **The correction fitted on Earth** (L; `lab/design/gap_series.md`, section 21;
  `lab/validation/earth_longwave_fit.json`). A table for `NLWCORR` was fitted on 122,880 columns of the fixed-sea
  Kuo run against the correlated-k model under the power lay-out, with a term for the ground: from +9.0 W/m² at
  σ 0.211 to −13.5 W/m² in the lowest layer over sea, +8.4 to −8.7 W/m² over land, and −3.2 and +7.0 W/m² at the
  ground. The patch applies it as the off-line copy does, within 0.02 W/m² at the top over ten years. Under it, with
  the sea at the files, the three levels above σ 0.26 cool by 7 to 10 K, the cover above σ 0.4 rises from 0.22 to
  0.36 of the sky and the cloud's longwave effect from 21.3 to 28.0 W/m², CERES's value; the net flux at the top
  rises from 6.9 to 16.5 W/m² and the sea's uptake from 7.0 to 16.7 W/m². On the corrected state the table leaves
  2.7 W/m² at the top, its upper terms falling with temperature as the upper air cools, so on Earth as on the Moon
  a table holds near the state it was fitted on.
- **The lunar tables' reference reads low** (L; `lab/design/gap_series.md`, sections 20 and 22;
  `lab/validation/lunar_longwave_layout.json`). Every table of `NLWCORR` was fitted against the correlated-k model
  on a column laid out by Terluna's `gcm_column_levels`, which carries the humidity to the half levels along
  straight lines in ln p and gives each reference layer the mean of its two levels. On fifteen levels that column
  holds 1.3 to 3 times the state's vapour at σ 0.32 and 0.21 and 7 to 30 times in the two layers above, and on a
  finely layered lunar column it reads the outgoing infrared 6 to 26 W/m² low between 270 and 316 K, whereas a
  lay-out that keeps each layer's mean with the humidity as a power of pressure inside it stays within 1.2 W/m².
  The table in each of the lab's lunar runs comes from Terluna's refit on year 19 of its turned design run. On
  that fit's 1,447 columns, rebuilt within 0.0003 W/m² of the table's rows, the two lay-outs differ by 14.8 W/m²
  over land and 15.4 W/m² over sea at the top and by 4.0 to 10.2 W/m² in the four layers from σ 0.44 to 0.12;
  2,083 columns of the lab's own run give 16.4 and 16.9 W/m² and 4.9 to 11.1 W/m². Against the power lay-out
  PlaSim sends 1.9 to 4.0 W/m² too little infrared to space, where the fit read 10.8 to 11.4 W/m² too much, so the
  table takes about 11 W/m² from the outgoing infrared where a few W/m² more are asked for. By the reading's
  rules, set beforehand at Terluna's bound of 2.5 W/m² for a table, the lunar table takes a refit; the verdict is
  provisional by those rules, since the power lay-out strays 1.4 W/m² on the known column at 308 K where they
  allowed 1.0. What a refitted table does to the upper air, the cloud and the ground takes a GCM run. At that
  reading the lab's `python/climate/gcm/plasim_longwave.py` imported the lay-out and two further routines from a
  Terluna package that the lab lacks, so the lab's fit tool stopped at its imports until its rewrite of 2026-12-05
  (the next entry). On Earth's ten levels the same lay-out holds 3 to 10% more vapour than the state and reads the
  outgoing infrared 3.2 to 12.5 W/m² low between 260 and 300 K.
- **The lab's fit tool and two lunar tables under the power lay-out** (L;
  `lab/validation/longwave_fit_tool.json`). The fit runs in the lab since 2026-12-05
  (`python/climate/gcm/longwave_fit.py`, with the copy of `lwr`, the reader of a run's state and the reference
  column beside it); it returns the Earth table of section 21 within 0.0004 W/m² and the by-layer errors of
  section 22 within 0.005 W/m². On the 122,880 columns of the 60 snapshots of `base`'s hourly rerun that hold
  their own step's humidity (305.2 K), two tables were fitted on fifteen levels. Both run from +19.1 W/m² at σ
  0.211, with +12.6 at σ 0.119 and +4.6 in the top layer, to −12.8 and −12.1 W/m² at σ 0.686 and 0.768 over land
  and −13.7 and −13.9 W/m² over sea. The first gives the ground +0.9 W/m² over land and +9.1 W/m² over sea, with
  −0.8 and −12.4 W/m² in the lowest layer; the second joins the ground's error to the lowest layer's, +0.06 and
  −3.2 W/m², and leaves the surface with `lwr`'s own net flux. At the fixed state each adds 1.7 W/m² to the
  outgoing infrared where the present table takes 10.5 W/m² from it over land and 11.2 W/m² over sea, so the air
  sends 12.2 and 12.9 W/m² more to space than the runs now lose, where section 22 estimated about 15 W/m² from the
  two lay-outs' difference at the top. Each leaves at most 2.9 W/m² in a layer of a band of 30° and 0.09 W/m² on a
  held-out half; fitted on the 56,974 cloud-free columns alone its terms move by up to 2.2 W/m². Against the
  line-by-line model on six of the columns the reference stands 1.5 W/m² low at the ground in the mean, 0.04 W/m²
  beyond the bound set beforehand for the ground's term, so by that rule the table without the term is the one for
  the next run; in the layer at σ 0.211, where the term is 19 W/m², the reference's own error reaches 3.2 to 4.5
  W/m². At that fit no run had read either table; the next entry records the first run under the second.
- **The first run under a table of the power lay-out** (L; `lab/design/gap_series.md`, section 23;
  `lab/validation/lunar_refit_run.json`). The twin runs' `base` was repeated from its own start with the table
  without the ground's term as its one changed input (2026-12-06); the tool's copy returns the run's clear-sky
  records within 0.006 W/m² in the mean, so the model applied the table as the copy does. Over years 26 to 30 the
  run stands settled at 289.52 K, 15.59 K below `base`'s 305.11 K, where 12.5 W/m² over the twin runs' feedback of
  1.4 to 1.7 W/m² per kelvin predicted 7.3 to 8.9 K. The vapour column falls from 402 to 114 kg/m², the cloud's
  longwave effect by 8.0 W/m², of which 5.9 W/m² within the first year, its shortwave effect strengthens by 4.7
  W/m² and the clear sky absorbs 2.6 W/m² less sunlight; the four levels from σ 0.12 to 0.44 cool by 24 to 29 K.
  On that state the table leaves 10.3 W/m² at the top over land and 10.7 W/m² over sea, four times Terluna's
  bound, and up to 7.1 W/m² in a layer (σ 0.317): its rows, each scaled with its layer's T⁴, sum to −7.1 W/m²
  there and to +1.7 W/m² on `base`'s state, while the scheme's own shortfall against the reference grows from 1.7
  to 3.4 W/m². The table's form thus supplied 0.56 W/m² per kelvin of the run's clear-sky response of 1.76, where
  the reference's outgoing infrared changes by 0.64 W/m² per kelvin between the two states, and a table of this
  form holds within the bound over about 4 K. The run's 0.80 W/m² per kelvin is that 1.76 less 0.51 from the
  cloud's longwave effect and 0.46 from the absorbed sunlight, or 1.18 W/m² per kelvin where the first year's 5.9
  W/m² count with the table's 12.5 W/m²; with the reference's 0.64 in place of `lwr`'s 0.75 and the table's 0.56,
  at the same answers of cloud and sunlight, 0.1 or 0.5 W/m² per kelvin stays, so the table's scaling supplies
  about half to seven tenths of the lunar GCM's restoring response between the two states [int]. A table fitted on
  the new state (sha256 ffd1eb06…5b40) would send 10.4 W/m² more to space there, so at the sunlight scale of 0.938
  the loop of fit and run moves toward colder states; the scale that holds 301 K under the table in force is
  estimated between 0.98 and 1.03, and the scale for the 300.3 K of Terluna's design climate between 0.98 and
  1.02, where 1.00 bounds the direct beam through the shield in this search. The
  [energy from the array](../lab/design/array.md#energy-limits-for-the-array) also depends on the design. One
  realization at T21 on fifteen levels in the twin runs' baseline configuration, against a reference calculation;
  the sunlight search, held at or below 1.00, and the correction's form stay open with the author.
- **The sunlight scale that holds 300.3 K under that table** (L; `lab/design/gap_series.md`, section 24;
  `lab/validation/lunar_sunlight_sweep.json`). Three runs from one start, at sunlight scales of 0.938, 0.97 and
  1.00, lose 9.9 and 4.3 W/m² and gain 0.8 W/m² in their first year, at 300.3 to 301.1 K; carried to 300.31 K,
  their first two years place the scale of zero net flux at 0.9910 (0.9891 to 0.9923), with the net flux rising by
  181 W/m² per unit of scale (2026-12-06). A confirming run, whose scale a rule fixed beforehand corrected at each
  year's end, holds 300.25 and 300.24 K with −0.03 and −0.38 W/m² in its years 5 and 6 at a scale of 0.9925, 0.75%
  below the shield's full light; the scale each year implies rose from 0.990 to 0.995 across the six years, so the
  scale that holds is read as 0.9925 to 0.995. On that state (264 kg/m² of vapour) the table leaves 6.0 W/m² at
  the top over land and 6.3 W/m² over sea, 2.4 times Terluna's bound, and up to 5.7 and 6.3 W/m² in a layer: its
  rows sum to −2.8 W/m² there and to +1.7 W/m² on `base`'s state 4.9 K warmer, 0.91 W/m² per kelvin, where the
  reference's outgoing infrared changes by 0.20 W/m² per kelvin, so near the design state a table of this form
  reaches about 2 K. A table fitted on the held state (sha256 09562a5e…1c68) would send 6.1 W/m² more to space,
  which at 181 W/m² per unit of scale asks for a scale near 1.03, beyond the bound of 1.00, an estimate that no
  run has tested. One realization at T21 on fifteen levels in the twin runs' baseline configuration, two held
  years after four corrections, against a reference calculation; a second round under the fitted table and the
  correction's form stay open with the author.
- **The correction's form on three states** (L; `lab/design/gap_series.md`, section 25;
  `lab/validation/longwave_correction_form.json`). By arithmetic on the three lunar states that hold a reference
  pass (305.2, 300.2 and 289.5 K), with no run, a table was fitted on each state and applied to the other two with
  its rows scaled as (T/T_ref)ⁿ, n = 0 holding them fixed and n = 4 being patch 09's form (2026-12-06). The
  routine returns the fit tool's three tables by hash and the records' residuals of the table in force within
  0.0005 W/m². Against a criterion fixed beforehand, 2.5 W/m² in the mean at the top over land and over sea on
  each of the six pairs, rows held fixed pass with 0.02 to 1.91 W/m², n = 1 fails with 1.5 to 4.8 W/m² and the
  form in the model fails with 5.7 to 15.4 W/m²; each residual grows with the exponent from zero, and the bound
  holds up to n = 0.19. By layer neither form holds: fixed rows leave 5.8 to 8.7 W/m² in the worst layer of a pair
  and scaled rows 5.7 to 11.3 W/m². Fixed rows do worse in the three layers above σ 0.26 in every pair, by up to
  7.3 W/m² at σ 0.211, since the scheme's error there falls as the air cools (19.0, 17.0 and 11.5 W/m² at σ 0.211
  and 12.7, 8.2 and 4.2 W/m² at σ 0.119 on the three states), and they pass at the top through layers that offset
  one another. With fixed rows the table adds nothing to the clear sky's response, where the table in force adds
  0.91 W/m² per kelvin between 305.2 and 300.2 K; the scheme's own response then stays 0.33 W/m² per kelvin above
  the reference's there. A table fitted on the 300.2 K state adds 3.28 W/m² there under every form, so the
  estimate of a scale near 1.03 holds whatever the form, and the 305.2 K rows held fixed give 1.017. A selectable
  exponent, 4 by default, is sized as a patch 27 of about ten lines with the namelist entry `NLWCEXP`, about 45
  lines in the fit tool and the writer besides their tests, and about 9 minutes of machine time for its
  verification. A calculation on states that formed under the T⁴ form, against a reference calculation; no run has
  read rows held fixed, and the form stays open with the author.
- **The correction's form on the Earth control** (L; `lab/design/gap_series.md`, section 26;
  `lab/validation/longwave_correction_form_earth.json`). The lunar reading's arithmetic was made on the fixed-sea
  Earth runs that hold a reference pass, with no run (2026-12-06): under the power lay-out the Kuo run without a
  table and the same run under the Earth table, and beside them under the even lay-out the Betts–Miller run. The
  routine returns the Earth table by hash and the record's residuals on the corrected state within its two
  decimals. Rows held fixed leave 0.02 and −0.55 W/m² at the top of the corrected state over land and over sea,
  n = 1 to 3 pass as well (2.49 W/m² over land at n = 3), and the form in the model fails with 3.22 and 2.52 W/m²;
  the bound of 2.5 W/m² holds from n = 0 to 3.00, where on the Moon it held up to 0.19. By layer both forms hold
  within 2.5 W/m² on the other state (1.9 and 2.3 W/m²). Within a state the scaling does work on Earth that the
  Moon's states give it no room for: on its own sample a table of fixed rows leaves 7.2 to 7.7 W/m² in the lowest
  layer of the southern polar band where rows scaled with T⁴ leave 3.7 to 4.3 W/m², while at the top it leaves 2.6
  to 2.9 W/m² by column against 4.1 and 3.4 W/m². Beside the Moon, the error falls as the layer cools in the two
  top layers on both worlds, at σ 0.119 with an exponent of 8.4 to 8.6 on the layer's temperature, and grows at σ
  0.317 and 0.437 on both; at σ 0.211 it grows on Earth and falls on the Moon. The two Earth states differ by the
  table's own effect, with the sea at its files and under 1 K between them at the surface; a calculation against a
  reference calculation, and no run has read rows held fixed.
- **The exponent as a namelist entry** (L; `models/exoplasim/README.md`, "The longwave correction's exponent
  (patch 27)"; `lab/validation/longwave_exponent_patch.json`). Patch 27 of the series reads the power of each
  row's temperature ratio from `radmod_nl` as the integer `NLWCEXP`, 4 by default and 0 for rows held fixed, with
  patch 09 and `twilight_lw` as they were (2026-12-06). The off-line copy, the reader of a run's state and the fit
  tool take the exponent, 4 where unstated; a product's calibration states it, and the writer turns it into
  `NLWCEXP` where it differs from 4 and refuses it on a series before the patch, so that the files of every
  earlier run stay byte for byte. The routine compiled alone returns the earlier routine's fluxes digit for digit
  at the default and the copy's at each exponent from 0 to 4. On the compute machine the build of 27 patches gave
  the first year of the refit run and of Earth's control under its table byte for byte in output and restart,
  each stored from a build of 23 patches; a lunar year at `NLWCEXP = 0` from the refit run's start stands 0.0024
  W/m² from the copy at the top and 0.0010 W/m² at the ground in the mean on its 60 own-step snapshots, where the
  copy under the fourth power stands 4.61 W/m² away; and the fit tool at the exponents 0 to 4 returns the
  residuals of section 25's record on its 30 pairs to the third decimal. The reader of a run's state had read the
  correction's ground term in code 107 as a fourth power under any exponent, and now inverts it under the run's
  own. The patch changes how a table is applied: the year under rows held fixed was read for the copy's test
  alone, and the form for the design run stays open with the author.
- **The two forms run in the model** (L; `lab/design/gap_series.md`, section 27;
  `lab/validation/correction_form_runs.json`). Two lunar runs from the confirming run's start at the shield's full
  light, on the build of 27 patches, read a table fitted on the held state under each form (2026-12-06): rows
  scaled with T⁴ (09562a5e…1c68) and rows held fixed (2552a2e0…95e5, `NLWCEXP = 0`). The year-end rule asked for
  more sunlight in every year, and both runs stayed at a scale of 1.00 for ten model years. The tenth year stands
  at 299.00 K under T⁴ and at 298.55 K under fixed rows, 1.31 and 1.76 K below 300.31 K, with net fluxes of −0.46
  and −0.73 W/m², and each run's own line of net flux on surface temperature, 1.86 and 1.88 W/m² per kelvin, heads
  for 298.7 and 298.2 K, where the rules predicted 294.1 to 297.3 K and 282.0 to 296.0 K. Each table holds on the
  state its run produced: the T⁴ table leaves 0.92 and 1.04 W/m² at the top over land and over sea and the fixed
  rows 0.09 and 0.29 W/m², with at most 1.9 W/m² in a layer. Rows held fixed leave the levels from σ 0.04 to 0.44
  0.49 to 0.81 K colder than rows scaled with T⁴ where the surface is 0.41 K colder, with 7.6 kg/m² less vapour,
  0.011 more cover above σ 0.4 and 0.49 W/m² more of the cloud's longwave effect; beside the held state both runs
  lose cloud, whose two effects return about 1 W/m² of the 6.1 W/m² that each table sends to space beyond the
  table fitted at 305.2 K. On Earth the fixed-sea Kuo run under the table of its uncorrected state with rows held
  fixed (0397a57f…18d2) ran its fifteen years: on its own state the table leaves −0.02 and −0.60 W/m² at the top,
  where the Earth table's scaled rows leave 3.22 and 2.52 W/m² on theirs, and 7.50 W/m² in the lowest layer
  between 90° S and 60° S against 4.28 W/m², with the two lowest levels there 1.0 and 1.2 K warmer and the clear
  sky sending 3.3 W/m² more to space. One realization of each run; the lunar levels are estimates from eight years
  of runs still cooling in the twin runs' baseline configuration, against a reference calculation. Which design
  quantity moves at the shield's full light, and the form, stay open with the author.
- **A correction that follows the state** (L; `lab/design/gap_series.md`, section 28;
  `lab/validation/longwave_correction_by_state.json`). On the five states that hold a pass under the power
  lay-out, three lunar and two of Earth's control, the scheme's error by layer was set against each column's own
  layer temperature and vapour path, and five forms were fitted on two lunar states and tested on the third, under
  rules committed before a number was formed (2026-12-06; `5c954b0`). No form serves the criterion of 2.5 W/m² at
  the top and in every layer. Rows held fixed hold the top within 1.8 W/m² and leave 5.3 to 7.1 W/m² in their
  worst layer; rows scaled with T⁴ leave 8.1 to 10.7 W/m² at the top of the two outer states; and rows that follow
  the layer's temperature, a vapour path or both leave more at the top than rows held fixed, 1.4 to 14.0 W/m² for
  the temperature and up to 1,531 W/m² where a power of the vapour path is carried to the dry state. By layer a
  row with an exponent of its own holds the two top layers within 0.7 W/m² (exponent 8.15 to 8.52 at σ 0.119), the
  layer's own vapour path holds σ 0.211 and the path above holds σ 0.317, and from σ 0.437 down no form holds a
  layer that rows held fixed fail to hold. Followed in the three upper layers alone, the state leaves the top 13
  to 18 W/m² off at the outer states, since rows held fixed hold the top through layers that offset one another.
  Inside a lunar state the layer's own vapour path explains 0.65 to 0.71 of the error's variance at σ 0.119 and
  0.211 and the temperature next to none, yet between states the temperature's relation is the one that carries
  there. On Earth rows held fixed alone serve the pair, and no form fitted on one world holds on the other. A
  calculation on sixty snapshots or records a state under a clear sky, each state formed under a T⁴ table or under
  none; the reading supports a design run under a table fitted on its own state with rows held fixed and leaves a
  correction that follows the state to later work, from other information than a layer's own.
- **The design configuration at the shield's full light** (L; `lab/design/gap_series.md`, section 29;
  `lab/validation/design_at_bound.json`). One run from the start of section 27's `fixed`, under the same table of
  rows held fixed (2552a2e0…95e5, `NLWCEXP = 0`) at a sunlight scale of 1.00, took the settings of the study's
  `design_corrected` (patch 23's conversion of the damping times, the top friction at 546.4 and 2,732 days, the
  nonlocal boundary layer) and the cold cloud's factors of patch 26 as Terluna fitted them on its climate under
  the earlier table (2026-12-06; rules `90bc47e`). The year-end rule asked for more sunlight in every year and the
  run stayed at 1.00 for ten model years, cooling in each: the tenth year stands at 291.06 K, 9.25 K below 300.31
  K and 7.49 K below `fixed`, with a net flux of −5.94 W/m² that follows no line on the temperature, so the level
  is a range from borrowed feedbacks, 283.6 to 287.9 K. Over years 9 and 10 the rain is 1.62 mm/day (1.70 over
  land, 1.50 over sea) against 2.37 mm/day in `fixed`; the cover is 0.347 against 0.474, with 0.064 against 0.251
  at σ 0.119; and the cloud's longwave and shortwave effects are 33.7 and −49.8 W/m² against 22.6 and −28.0 W/m²,
  16.0 W/m² taken from the planet where `fixed` loses 5.4 W/m². On the run's own tenth year the table holds at the
  top, leaving −0.34 and −0.08 W/m² over land and over sea, and leaves up to 6.9 W/m² in a layer, 9.2 K below its
  fitted state. The first year came as the sum of the two earlier readings of the settings and of the factors;
  years 9 and 10 stand 2.2 to 3.4 K below what that sum predicted. One realization, ended still cooling by 1.0 K a
  year, the five settings changed together. The factors as they stand are a calibration of the earlier table's
  climate; their fit for the lab's own climate, and which design quantity moves, stay open with the author.
- **The design configuration without the cold cloud's factors** (L; `lab/design/gap_series.md`, section 31;
  `lab/validation/design_without_factors.json`). One run took the inputs of section 29's `design` with the six
  factors left out, so that the three settings of `design_corrected` are its one difference from `fixed` and the
  factors its one difference from `design` (run 2026-12-06, read 2026-12-10; rules `c382baa`). It stayed at a
  scale of 1.00 for ten model years and stands at 294.13 K in year 10, 4.42 K below `fixed` and 6.18 K below
  300.31 K, with a net flux of −6.90 W/m² and a cooling of 1.03 K a year, where the earlier reading of the three
  settings predicted 0.71 to 1.20 K below `fixed`. Of the 7.49 K between `design` and `fixed` in year 10 the three
  settings' share is 4.42 K and the factors' 3.07 K; over years 9 and 10 the shares of the rain are −0.30 and
  −0.44 mm/day, of the cloud's longwave effect −3.49 and +14.63 W/m², and of its shortwave effect −1.85 and −19.92
  W/m². The factors' share holds between 3.07 and 3.35 K from year 6 on, the size of their earlier reading; the
  settings' share stays within 0.86 K through year 6 and then grows by about 1 K a year. The growth follows a
  break of the net flux between years 6 and 7, from −3.33 to −7.38 W/m², which a reading of the stored yearly
  means, made after the output was opened, places in the longwave south of the equator: the clear sky sends 2.54
  W/m² more to space and the cloud's longwave effect falls by 2.21 W/m², as the relative humidity at σ 0.437
  between 90° S and 60° S falls from 0.42 in year 5 to 0.09 in year 7. `design` shows the same drying a year
  later, and `fixed` none. By the yearly means no level's crossing of `TICEOPT` marks the break, and no sea ice or
  snow formed; the reductions hold no wind, so what the circulation did is unread. The table's test was left out
  by the rules' condition, the tenth year standing more than 3 K from that of `fixed`. One realization, ended
  still cooling. Whether the corrected damping and the nonlocal boundary layer stand in the design run at full
  light stays open with the author, and further cold-cloud runs of the GCM are paused.
- **The clock test of the run without the factors** (L; `lab/design/gap_series.md`, section 34;
  `lab/validation/clock_test.json`). One run repeated section 31's `nofactors` with the dynamics on the physics'
  step (`NDYNSTEP = 1`, patch 22) and nothing else changed, ten model years at the shield's full light under the
  table of rows held fixed (2026-12-10; rules `e36ccf7`). Each year's diagnostic output prints a dynamics step of
  1,800.000 s. By the yearly reductions the event of year 7 is absent: from year 4 on the net flux at the top
  changes by at most 0.73 W/m² from one year to the next, where `nofactors` broke by 4.06 W/m², and the relative
  humidity at σ 0.437 between 90° S and 60° S stays at 0.37 to 0.38 through years 5 to 10, where `nofactors` fell
  to 0.08. A steady cooling stands in its place: the surface falls 0.6 to 0.8 K in every year, and year 10 stands
  at 294.69 K, 3.86 K below `fixed` and 0.56 K above `nofactors`, with a net flux of −3.83 W/m², where the sum of
  the earlier readings of the three settings and of the step gave 1.24 to 1.73 K below `fixed`. The run's own line
  reads 0.38 W/m² per kelvin and a level of 284.6 K. Over years 9 and 10 it rains 1.99 mm/day under a cover of
  0.482, with 21.4 and −32.2 W/m² of the cloud's two effects. Of six predictions fixed beforehand, the two on the
  southern humidity and on the net flux's break hold and the one on year 10's surface fails; the three on the
  polar wave's drift, the northern jet and the cells' difference, read afterwards from the winds by the
  oscillation study's scripts, hold (0.16 and 0.18 m/s against 2.0; 17.4 m/s or more against 10; 12.7 × 10⁹ kg/s
  against 30), so the grading is the rules' second: the drift and the event are gone and the cooling remains. One
  realization, ten years, still cooling; the step's own share of the cooling is unseparated, and the table's test
  was outside the run's approval. Whether the corrected damping and the nonlocal boundary layer stand in the
  design run at full light stays open with the author, now that their run cools without the break.
- **The baseline under the common clock** (L; `lab/design/gap_series.md`, section 35;
  `lab/validation/baseline_clock.json`). One run repeated section 27's `fixed` with the dynamics on the physics'
  step (`NDYNSTEP = 1`) and nothing else changed, ten model years at the shield's full light under the table of
  rows held fixed (2026-12-10; rules `53eef89`), closing a square with `fixed`, `nofactors` and `nofactors_dyn`.
  The step's own share of the surface, `fixed_dyn` less `fixed`, is 0.56 K in year 10, the size of the sizing
  under the earlier table (0.53 K), and the three settings' share under one clock, `nofactors_dyn` less
  `fixed_dyn`, is 3.30 K. The part of the polar wave that drifts once in 9.43 years reads 0.13 and 0.13 m/s at the
  two poles where `fixed` held 1.22 and 1.20, so the baseline's own weak swing is absent under the fix; the
  northern jet holds 18.1 to 19.2 m/s, the cells' difference ranges over 6.7 × 10⁹ kg/s, and the net flux and the
  southern humidity show no break. Six of eight predictions hold. Two fail together: the baseline's own line of
  net flux on surface temperature over years 3 to 10 reads 1.06 W/m² per kelvin where `fixed` read 1.88 and the
  rules set 1.3 as the least, and the level it reads is 297.1 K against 298.2 K; between years 1 and 10 the two
  runs' net fluxes gain 1.61 and 1.79 W/m² per kelvin, so the difference lies in the later years. The clear sky's
  outgoing infrared falls 1.36 W/m² per kelvin of cooling against 1.55 in `fixed` and 1.00 in `nofactors_dyn`.
  Year 10 stands at 298.00 K, 2.31 K below 300.31 K, with a net flux of −1.18 W/m². One realization, ten years,
  all four runs still adjusting. The cooling at full light under the fitted table therefore belongs to the
  corrected damping and the nonlocal boundary layer, and whether they stand in the design run stays open with the
  author.
- **The two decisions of 30 November apart under one clock** (L; `lab/design/gap_series.md`, section 37;
  `lab/validation/settings_apart.json`). `damp_dyn` and `pbl_dyn` repeat `fixed_dyn` with the corrected damping
  alone and with the nonlocal boundary layer alone, and with `nofactors_dyn` close a square of damping by boundary
  layer under the physics' step, the shield's full light and the table of rows held fixed (2026-12-10; rules
  `f39913a`). All nine predictions fixed beforehand hold. In year 10 the damping alone stands 1.85 K below the
  baseline and the layer alone 0.48 K, a sum of 2.33 K where both together hold 3.30 K, 0.97 K beyond the sum: the
  layer costs 1.45 K beside the damping, and the damping 2.82 K beside the layer. The drier middle air, the
  stronger cells, the weak response and the weak clear-sky rate of `nofactors_dyn` are the damping's (A15); the
  layer alone keeps the baseline's and cools through 0.020 more cloud cover (B32). By the rules' first grade the
  cooling is the damping's: the nonlocal boundary layer can stand in the design run at full light by this reading,
  and the form of the damping there is open with the author, among PlaSim's conversion, patch 23's with diffusion
  times longer than the stated ones, and the decision of 30 November as it stands. One realization of each, ten
  years, all four runs still adjusting; the table's test on these states waits on the author's word.
- **The damping's form sized for the design run** (L; `lab/design/gap_series.md`, section 39;
  `lab/validation/diffusion_sized.json`). Two runs sized the corrected damping's diffusion for the Open Moon's
  design run under one clock, at the shield's full light under the table of rows held fixed (2026-12-10; rules
  `6252958`; A15 holds the readings). With every time of the horizontal diffusion at ten times its stated value
  the configuration with the nonlocal layer, `both10_dyn`, stands at 297.24 K in year 10, 0.28 K below `pbl_dyn`
  and 0.76 K below the baseline `fixed_dyn`, where the stated times leave it at 294.69 K. Its own line of net flux
  on surface temperature reads 1.13 W/m² per kelvin and a level of 296.1 K, 4.3 K below 300.31 K, beside the 296.3
  K of `pbl_dyn` and the 297.1 K of `fixed_dyn`; its rain reads 2.28 mm/day against 2.34. By the rules' grading
  the design run can take patch 23's conversion with the ten-fold times; the choice among that form, PlaSim's
  rates and the stated times is open with the author. The table's test on this state waits on the author's word.

### B19. PlaSim: liquid-water optics for all cloud (R; opt-in)

- **Defect.** PlaSim gives every cloud liquid water's optics.
- **Fix.** For cloud colder than −38 °C, Ebert and Curry's ice optics through a PIFM two-stream, at Kristjánsson and
  Mitchell's radius for the layer's temperature (`ICE_OPTICS_EDITS`, `exoplasim_run.py:715-739`;
  `climate/gcm/plasim_ice_optics.py`). It is opt-in via `--ice-optics`, from 9e30a1f.
- **Effect.** In one year from the design case, ice halves the new high cloud's net warming, 12.4 → 5.7 W/m²
  (`climate/gcm/README.md:856-875`).
- **Remains.** Below 180 K the radius follows the table's trend, and below 190 K the optics run past the 10 µm that
  Ebert and Curry fitted. The high cloud's range, from its water and crystal size, has not been worked out.
- **The cold cloud at the world's gravity.** The ice optics take PlaSim's cloud water, Earth's in-cloud path at each
  pressure (B12), and Kristjánsson and Mitchell's radii, measured in Earth's cirrus. Terluna's slabs of rising air
  give the Moon's cold cloud 6, 37 and 42 times that path on the model's top three layers, with crystals 1.0, 1.7
  and 1.6 times as large (`climate/gcm/cold_cloud.py`, f9994921, 2026-10-20), and its design runs take them as
  factors by level. Patch 26 of the lab's series reads such factors (`ZICEWF`, `ZICERF`, 1 on every level by
  default; `switches.cold_cloud`, off by default), which reach the radiation alone, and the lab's writer lays a
  calibration's factors on the layers they were made for (`models/exoplasim/README.md`, "The cold cloud's factors
  (patch 26)"; registry `exoplasim-cold-cloud-earth`, `exoplasim-cold-cloud-factors`).
- **Evidence for the port.** On Earth's control with the ice optics on, the patch with its factors at 1 gives the
  output and the restart of the build before it byte for byte, and on the Open Moon a model year with the factors
  off gives those of the twin runs' baseline year; the patched longwave statement returns the emissivities of
  Terluna's product with and without its factors. Sized on one climate
  (`lab/validation/cold_cloud_factors.json`): from Terluna's year-49 state on the Open Moon, twenty model years with
  Terluna's factors levelled at 301.26 K over years 16 to 20, where the same run without them stood at 304.88 K and
  was still warming, with 22% less rain and the second level's cover at 14% of the sky against 30%; the run stands
  0.36 K above Terluna's years 45 to 49, so the factors carry 91% of the 4 K by which the lab's GCM ran warm under
  Terluna's calibrations.
- **Status of the factors.** In the lab's series and off by default until the Earth control's test (`PLAN.md`). The
  factors are Terluna's, for the Moon's gravity and air, three layers and the mean column of one run near 301 K;
  another world, level set, top or state takes its own, and the lab has yet to bring the slab model that makes them.
- **The cold cloud in a resolved box** (L; `lab/design/cold_cloud_step3.md`, section 12;
  `lab/validation/cold_cloud_rce.json`). Eight boxes of CM1 in radiative–convective equilibrium over a sea at
  300 K, read on 2026-12-11 under rules fixed beforehand, set the Open Moon's air under the Moon's gravity beside
  the same air under 9.81 m/s². The lunar cold layers hold 13.0 ± 0.8 times the twin's ice path under Morrison and
  25.1 ± 2.5 times under stock NSSL, 11 to 14 and 16 to 42 times on PlaSim's third to fifth layers, nearly all of
  it snow; the cloud ice path stands at 0.81 and 1.18 of the twin's. The cloud's net effect at the top fell by
  3.0 ± 1.0 and 6.8 ± 3.0 W/m², its longwave and shortwave effects both smaller on the lunar side, and the rule's
  verdict is undecided, 0.06 W/m² short of cooling under Morrison. One realization of each box on 32 × 32 columns;
  the lunar NSSL run stands short of equilibrium (C32). The factor for the design run stays open with the plan's
  Step 4.

### B20. PlaSim: saturation over liquid, and Earth's top levels (R; open)

- **Defect.** PlaSim reckons saturation over liquid at every temperature, so high cloud starts at 136–149% of ice
  saturation. Its top three σ levels are Earth's pressures. On the Moon the 81–107 km layer spans about 180–204 K, a
  55-fold change in ice saturation (`climate/gcm/README.md:811-822`; 9e30a1f).
- **Status.** Not changed.
- **Against a resolved box** (L; `lab/design/cold_cloud_step3.md`, section 12). In the boxes of cold-cloud Step 3,
  read on 2026-12-11, the lunar cold cloud stands at 0.95 to 1.02 of ice saturation in the two layers where
  PlaSim's onset stands at 148% to 150%, and the share of columns whose ice path exceeds 1 g/m² is 0.55 to 0.90 on
  PlaSim's third to fifth layers, where PlaSim's cover over the held state's tropical sea is 0.17, 0.08 and 0.03.
  Both conditions that the study's rules set for a change to the diagnosis hold, under Morrison and under NSSL;
  the change is unscheduled.

### B21. PlaSim and CM1: constant gravity and a thin shell (S; arithmetic V)

- **Defect.** Both models' dynamics use one gravity and a thin shell. The in-house reference models use g(z) = GM/r²
  (`atmosphere/radiative_convective/METHODS.md:43`).
- **Arithmetic (V).** With R = 1,737.4 km, g is 5.4% lower at the air's mass-mean height of 48.6 km
  (`climate/gcm/README.md:963`), 10.6% lower at 100 km, and 15.3% lower at CM1's 150 km top.
- **Arithmetic (P).** Integrated with g(r) and the shells' area through air at 250 K, whose mass-mean height is
  49 km, a straight column holds 5.5% more air than p_s/g_s, and the air over a square metre of ground 11.6%; at
  270–290 K the second figure is 12.7–13.8%. The paper already gave 11.5% for its 295 K column (claim S10). The
  models' p_s/g_s, 74.9 t/m², measures the pressure; the air the scenario needs, with the vapour and heat it holds
  over the ground, stands about 12% above it.
- **Status.** The radiative side of the shells' widening enters the GCM through the twilight `full` terms (B14). The
  dynamics are unchanged, and the effect is not quantified.
- **Checked on the paper's branch (2026-11-11).** `paper/tools/regime_calc.py` (`column_in_shells_isothermal`) sums the same
  isothermal column to 1,000 km: 5.5% and 11.8% at 250 K, and 12.9–14.0% over the ground at 270–290 K. The paper keeps
  the 295 K ledger column's 5.5% and 11.5%.

### B22. CM1 RRTMG: reference pressures stop at 1053.63 hPa (S; verified V)

- **Defect.** RRTMG's longwave and shortwave reference pressures begin at 1053.63 hPa (`module_ra_rrtmg_lw.F:3846`,
  `module_ra_rrtmg_sw.F:3026`). A layer at higher pressure gets index `jp` = 1 and a negative interpolation fraction
  `fp`, which extrapolates linearly in ln p (`module_ra_rrtmg_lw.F:3676-3683`, `module_ra_rrtmg_sw.F:2878-2885`).
- **Arithmetic (V).** At the water level the lunar air stands at 1,215.9 hPa. With a scale height near 51 km at
  290–295 K, the lowest ~7 km over the sea lie beyond the table; less over high ground.
- **Measured** offline (Terluna `domain/atmosphere` 6f7d7b0): the table's edge moves the lowest layers' cooling by
  0.002–0.003 K a day, and RRTMG's own optics come within 0.02 K a day of the correlated-k model, so the
  extrapolation is harmless for this air and needs no patch. The excess cooling on the 45° N ring (4.5 W/m² in the
  lowest 1.8 km, 8.5 W/m² at 1.8–6.5 km; 17fa76e) comes from reading CM1's stored tendencies at constant pressure
  (C20).

### B23. CM1 RRTMG: ice optics end at 140 µm (R)

- **Defect.** RRTMG's ice optics table ends at 140 µm. The NSSL sedimentation driver passed 157 µm and the
  electrified box stopped at day 6.45. Lunar ice falls slowly and grows larger (`climate/crm/README.md:1859-1867`;
  0b9507d, 2026-10-04).
- **Fix.** The size the radiation reads is capped at 140 µm, as CM1's Morrison scheme already caps it.
  `terluna_ice_optics.txt` logs the ice above the cap every ten steps (`fortran/terluna_elec.F`; test
  `test_cm1_elec.py:78`).
- **Effect.** The capped ice reaches the radiation optically thicker than its size gives. In the main electrified run
  the radiation's ice was cut at 140 µm in a third of its mass, at a mean radius of 150 µm above the cap, so the
  radiation saw that ice 7% optically thicker than its size gives (`climate/crm/README.md:2403-2406`; R, found in this
  repository's review after the history pass).

### B24. SWAN: the AGROW knee at 1 Hz (R)

- **Defect.** `SWIND0` reduces AGROW's linear wind source above 1 Hz by a factor in f³ (`swancom3.ftn:1800–1807`).
  The source comments call the knee "mostly arbitrary" (`1714–1723`). A fixed knee breaks gravity similarity when
  frequency bands are rescaled (`climate/waves/audit.md:45-60`).
- **Fix** (8785f7e, 2026-10-02). The frequency entering the reduction becomes f · g_ref/g, so the knee sits at
  g/g_ref Hz (`climate/waves/build.py:68-90`). At the reference gravity the stock behaviour is reproduced.
- **Verified.** The sixfold similarity pair and Earth outputs repeating exactly (verification record).
- **Effect.**
  - The similarity error fell from 5.44% to 0.303% in Hs and from 3.91% to 0.326% in mean period.
  - Lunar heights at the main endpoints changed by at most 0.11%; early growth changed more
    (`climate/waves/first_experiments.md:33-37, 54`).

### B25. SWAN: air density fixed at 1.28 kg/m³ (R)

- **Defect.** SWAN fixes air density at 1.28 kg/m³ (`swanmain.ftn:1740–1743`) and resets the air/water ratio from
  it after parsing (`6624–6627`). `SET RHO` sets only water density.
- **Fix.** In the coupled build, `PWIND(16)` = 1.40390 kg/m³: the mean moist surface density over CM1's equatorial
  water columns near Smythii–Marginis, range 1.38029–1.41668 (`climate/waves/build.py:117-131`;
  `first_experiments.md:84-90`). The strip experiments kept 1.28.
- **Effect.** Not quantified separately.
- **Remains.** The density comes from CM1's near-surface air, which runs warm against the GCM (C8 and the open
  problem in `verification_record.md`).

### B26. SWAN: other dimensional defaults (R)

- **INIT default.** The usual initial spectrum forces a 2-s period when the initial Hs is below 0.05 m
  (`swanmain.ftn:9411–9418`). Bypassed with `INIT ZERO`.
- **ST6 and exact-XNL paths.** The FAN and ECMWF drag paths (`SdsBabanin.ftn90:2305, 2466–2471`) and the finite-depth
  exact-XNL coupling (`mod_xnl4v5.ftn90:8540, 8563`) set Earth's gravity directly. The selected configuration
  bypasses them; they are not patched.
- **Earth radius default.** Spherical geometry defaults to Earth's size. The radius is supplied through
  `COORDINATES SPHERICAL` (`swanpre1.ftn:827–828`).
- **Record.** `climate/waves/audit.md:62-66, 135-140, 158-164`.

### B27. SWAN and SWASH: Earth-calibrated empirical laws (R; open)

- **Retained:**
  - Wu drag (`WINDP1`, `swancom3.ftn:1014–1024`);
  - Komen growth and whitecapping;
  - the AGROW coefficient;
  - the breaker index 0.73 (`swancom2.ftn:3120–3122`);
  - SWASH's breaking onset 0.6 and persistence 0.3 (`climate/waves/runup.md:147-158`).
- **Wu drag.** The GCM-forced runs invert the GCM's stress through Wu's law, so SWAN's friction velocity is the GCM's
  Charnock value at lunar gravity. Wu's Earth calibration therefore enters only the first strip experiment
  (`climate/waves/review.md:21-30`).
- **Remains.** Lunar calibration of these laws is open. `waves.json` records `empirical_validation: "Not
  established"`.

### B28. CM1 Morrison: rain's size limits and breakup (S, V; scaled in the lab's series, off by default)

- **Defect.** Morrison bounds each species' slope parameter (`morrison.F:486-503`, "SIZE LIMITS FOR LAMBDA"). For
  rain, `LAMMINR = 1/2800 µm` caps the mean diameter at 2.8 mm; snow and graupel are capped at 2 mm. Rain's
  self-collection turns to breakup above a mean diameter `D_b` (`morrison.F:2265-2276`), which defaults to 300 µm
  when the namelist's `brkup_db` is zero (`morrison.F:494-498`; `cm1.F:404`). Terluna's runner sets neither
  (V: no `brkup` in `climate/crm/` at 186b294), and the core patches scale fall speeds but leave these bounds.
- **Why it is Earth's.** The largest raindrop that survives its fall scales with the capillary length,
  (σ/(ρ_w g))^½, 2.46 times longer at lunar gravity (`paper/data/regime_calc.json`), and slower drops collide with
  less energy. Earth's caps keep lunar drops small, and small drops evaporate faster.
- **Found** on 2026-10-17 by this repository's main session, reading pristine cm1r22.0.
- **Effect** (Terluna `domain/atmosphere` dd89cef, 8b55847, read in 21529d2). Terluna's patch scales the limits
  from `&param3`, 0 giving stock CM1 bit for bit: breakup from 0.84 mm, a 6.88 mm cap on the mean diameter and a
  5.80 m/s cap on the mean fall speed at lunar gravity. Over the small box's second lunar day, against a spread of
  0.13 K between realizations, the lunar limits nearly doubled the rain at the ground (33 to 63 mm a lunar day), cut
  the share of falling water evaporated from 86% to 48% and the cloud cover from 47% to 36%, and warmed the air at
  2 m by 1.47 K.
- **Fix.** Patch 03 of the lab's `models/cm1/series-lab`, switched by `brkup_gscale` (default 0, CM1's own limits),
  scales the breakup's lengths and the two caps from the build's gravity and from the namelist's density ratio and
  exponent, which `python/atmosphere/rain` computes for a world; patch 04 gives rain the single-drop solver's fall
  law from a table and the world's self-collection rate (`rain_fall_law`, `rain_selfcoll`; defaults 0, CM1's own).
  In the suite, one column of the patched scheme keeps its bits at the defaults, takes the limits the Python
  computes and settles at their breakup balance (`python/climate/tests/test_cm1_rain.py`). The sources compile, and
  in a single scratch run on 11 November 2026 CM1's released supercell case kept its output byte for byte at the
  defaults. Stage 3's CM1 builds will repeat that identity on a lunar case and measure the effect in the lab's
  runs. The scaling is a similarity of the drops' collisions, which no measurement at another gravity tests, and
  the registry warns below 1.62 m/s² (`models/cm1/README.md`, "Rain's limits, fall law and self-collection").

### B29. PlaSim: Kuo-type deep convection (R; open)

- **Defect.** PlaSim's deep convection (`rainmod.f90`, `nprc` 1) is a Kuo scheme: wherever a parcel lifted
  undiluted from the surface is buoyant, it turns the column's moisture supply into rain, the surface's evaporation
  included. ExoPlaSim's namelist only switches the scheme on or off.
- **Found** on 2026-10-21 (Terluna `domain/climate` f07ad8d), when the corrected CM1 box over the Near-side Sea
  rained almost nothing after midnight while the GCM's circulation sank over the site.
- **Effect.** After midnight the sea there evaporates 3.4 mm/day and the scheme rains 2.9 of it, where CM1's box
  rains 0.14–0.17 mm/day. The scheme heats the upper air to within 1.3 K of the undiluted parcel's adiabat, where
  CM1's mixing updrafts hold theirs 3.0–6.3 K below (467a146).
- **Fixes under test in Terluna.** A simplified Betts–Miller scheme (Frierson 2007; `nprc` 2, 2542b57) with a
  cloud-depth test and mixing integrated within layers (91ab10d), and a bulk mass-flux scheme on Tiedtke's model
  with entrainment measured in CM1's clouds (`nprc` 3, 38c2371, 3fd43d5), each behind PlaSim's own switch with Kuo
  kept at 1. Settled, the Betts–Miller scheme runs 1.2–1.7 K warmer than Kuo's 298.4 K at the same sunlight
  (5578b55). In two-year tests each setting of either scheme so far misses CM1's rain by time of day at one site or
  both, and the mass-flux scheme's test parcel crosses PlaSim's stable layer below cloud base on too few columns,
  so convection's share of the rain falls from 86% to 42–45% (3fd43d5, b182515). In single columns on fifteen levels
  the mass-flux scheme goes deep on every step of the sea's night, its tops at 57–58 km where CM1's night cloud stops
  at 7–8 km, and the column loses CM1's night layer under that convection whichever boundary layer it has (6d0c707;
  B32).
- **In the lab.** Patches 18 to 20 of `models/exoplasim/patches/series` add the simplified Betts–Miller scheme as
  Terluna's design runs compiled and set it, behind `NPRC` 2 with Kuo's 1 the default, its depth test carried as a
  share of each column's surface pressure (`models/exoplasim/README.md`, "Simplified Betts–Miller convection"). The
  lab's writer sets it through `switches.convection`, Kuo's by default under the opt-in rule (`PLAN.md`); which
  scheme the Open Moon's runs take is block 3's decision. The mass-flux scheme, the CAPE trigger, the night switch and
  the closures stay in Terluna.

### B30. PlaSim: one constant for the evaporation of falling rain (R; replaced in the lab's series, off by default)

- **Defect.** `mkrain` (`rainmod.f90`) evaporates falling rain by one Earth-set constant, `gamma` (0.01): a share of
  each layer's saturation deficit per step, with no drop size or fall speed (Terluna `domain/climate` 05b1384).
- **Effect.** PlaSim evaporates 29% of its falling rain on the Moon, an ordinary share on Earth, where CM1's
  corrected boxes with lunar drops evaporate 61% over the sea and over land. At one constant PlaSim evaporates far
  more over the sea than over land (75.8% against 58.2% at 0.04), so it matches the sea box at 0.027 and the land box
  near 0.046, by extrapolation (2cc5179, 30e7f83). More evaporation moistens the lower air and grows PlaSim's low
  cloud: two years at 0.04 cooled the Moon 1.8 K, still cooling (05b1384).
- **Fix.** Rain evaporated from its drops' sizes and fall speeds. Each column's rain takes its drops' number flux
  down beside its mass flux, Morrison's ventilated evaporation and his self-collection with breakup act through each
  layer, the fall law comes from the single-drop solver in the world's air, and new rain enters by a rule and two
  sizes fitted on cloud-resolving boxes. Terluna's design runs take the scheme (`climate/gcm/rain_drops.py` at
  `39c5ee04`, commits 8e805f60 and f5f767fa): offline on the mean air of its three CM1 boxes, its share rule gave
  0.96–1.05 of CM1's column evaporation with CM1's own melted size, where every new drop at one size gave 1.15–1.31
  and rain joining whatever falls 0.64–0.80, and in PlaSim over one lunar day it evaporated 45% of the rain formed
  against `gamma`'s 20%. Patch 14 of the lab's `models/exoplasim/patches/series` adds the scheme to `rainmod.f90`
  behind `NEVAPPREC` 2, PlaSim's own 1 staying the default. The lab's patch reads the fall law from a table in the
  run's folder, the one CM1's patch 04 reads, takes the world's self-collection rate and density exponent from the
  namelist with Earth's as defaults, and stops a run whose birth sizes are unstated, where Terluna's patch states the
  Moon's table, rate, exponent and births as its constants and defaults.
  `python/climate/gcm/rain_drops.py` computes the entries and the table for a world.
- **Evidence for the port.** On Earth's control over 96 steps the patch at its default gives the output and the
  restart of the build before it byte for byte; `mkrain` from the patched source gives the Python copy's numbers
  to 10⁻¹⁰ at the Moon's gravity and Earth's; and from the Open Moon's air the copy gives the numbers of Terluna's
  module (`models/exoplasim/README.md`). No lab run has measured the scheme's effect on a climate.
- **Status.** Replaced in the lab's series and off by default until the Earth control's test (`PLAN.md`). The
  births are Terluna's calibration for the Open Moon on fifteen levels, from boxes that ran Earth's warm-rain rates
  (B38) and Earth-sized ice; another world or level set takes its own. The snow's sublimation keeps `gamma`.
  Terluna's runner also sets the constant itself (`--rain-evaporation`, recorded only when given).

### B31. PlaSim: Earth's σ levels near the ground (R; a set generated for the world in the lab, the released ten by default)

- **Defect.** PlaSim's ten σ levels are fractions of the surface pressure chosen for Earth's air. At the design
  air's 51 km scale height they stand near 0.9, 4.0, 9.9, 18.2, 29, 42, 59, 79, 108 and 166 km, the lowest layer
  spanning the ground to 1.73 km and one layer 6.4–13.7 km (Terluna `domain/climate` 697ac36).
- **Effect.** The lowest layer averages away the 1.4–2.3 kJ/kg of moist static energy that CM1's afternoon and
  evening updraughts draw from the surface layer, and CM1's 6 km night boundary layer over the sea, with its clouds' 7–8 km
  tops, falls inside one layer (03e7c41, 697ac36).
- **Fix in Terluna.** Sets of 14 levels (new levels near 2.4, 6, 8 and 13.5 km) and 15 levels (the lowest near
  0.3 km), placed by hand at the 51 km scale height, at about 1.5 times the ten-level run's cost, with a
  mass-conserving remap for restarts (697ac36, a75fd47). Terluna's design runs take the fifteen. The longwave
  correction takes a refit on each set's own columns (B18).
- **Fix in the lab.** A level set generated for each world, with no patch, since PlaSim reads its half levels from
  the namelist under `NEQSIG` −1. A study states a table in place of the run's count of levels: the scale height
  its heights are counted at, the count of the released model's highest half levels kept, and the heights of the
  half levels below them. `python/climate/gcm/levels.py`, from Terluna's module at `39c5ee04`, generates the set,
  and the lab's writer states it in `SIGH` with PlaSim's friction on its top two levels in `TFRC`. From Terluna's
  values for the Open Moon the rule returns its fifteen levels at the four places Terluna states them; in two of
  them the last bit is the compiled model's, where Terluna's module computes the released formula with numpy's
  powers. A restart goes onto another set by the conservative remap, and the writer reads a calibration by layer
  on the half levels it states. Registry B31 warns where a run's lowest full level stands above 345 m at the
  scenario's scale height, a provisional threshold of low confidence at 10% over the highest such height run so
  far (`PLAN.md`, "Decisions"), and `exoplasim-longwave-fit` asks for a refit where the correction leaves its
  envelope.
- **Evidence for the port.** With the released count the writer's files are unchanged. On Earth's control over
  96 steps the released ten stated as a generated set give the output and the restart of PlaSim's own formula byte
  for byte; on Earth's surface under the Moon's gravity the fifteen-level build runs two days from a cold start and
  from a ten-level restart carried onto the set; and the remap keeps each column's integrals of vorticity,
  divergence, temperature and vapour (`models/exoplasim/README.md`, "Level sets"). No lab run has measured a set's
  effect on a climate.
- **Status.** The released ten are the lab's default, and a study opts in with its world's heights. In Earth's air
  the ten already put the lowest level at 142 m, so the Earth control keeps them (`PLAN.md`); the Earth control's
  test of a generated set is ahead. Each set takes its own longwave correction, ledger terms and rain births.

### B32. PlaSim: Earth's mixing lengths and wind floor in the vertical diffusion (R; the lengths open)

- **Defect.** PlaSim's vertical diffusion converts its coefficient from heights to σ with g³, as the physics
  requires, but its mixing lengths, 160 m for momentum and 438 m for heat and vapour, and its 1 m/s wind floor are
  Earth's (Terluna `domain/climate` 21d98fc).
- **Effect.** Near the ground PlaSim carries heat at about CM1's rate. Higher up, over the Near-side Sea after
  midnight, CM1's mixed layer reaches 6.5 km against the GCM's 4.3 km; at every hour CM1 keeps its vapour nearly
  uniform to 6.2 km where the GCM's falls 2.7–4.7 g/kg, and it carries 28–112 W/m² of vapour up through 5.2 km,
  80–92% by resolved motion, where PlaSim's median diffusivity is 0.1–0.3 m²/s at Richardson numbers of 3–8. Stretched by the gravity
  ratio, to 966 m and 2.65 km, the lengths raise PlaSim's diffusivity over the sea 1.5–3 times at 0.6–1.8 km and 5–9
  times at 5.2 km; CM1's set-up assumes the same scaling for its own length, a scaling untested by any experiment
  here.
- **Tested in single columns** (Terluna `domain/climate` 6d0c707). A nonlocal boundary layer, Holtslag and
  Boville's K-profile as CAM3 implements it with YSU's explicit entrainment, run on fifteen levels under the CM1
  boxes' forcing, brings the land's afternoon mixed layer down from PlaSim's 6.86 km to 3.54 km, toward CM1's
  2.75 km, closing 81% of the depth's gap and 55% of the vapour drop's. Over the sea at night, with the stretched length, it leaves the mixed layer 4.41 km deep against
  PlaSim's own 4.87 km and CM1's 6.48 km and closes 35% of the vapour drop's gap, short of the half that a stop rule
  set beforehand required, so no GCM run followed. In those columns the mass-flux convection goes deep on every night
  step and holds an inversion near 3.1 km; started from CM1's own midnight air, every boundary layer keeps CM1's deep
  night layer through the quarter, so the column loses that layer in the evening under deep convection, whichever
  boundary layer it has. CM1's cloud-topped night layer carries 10–12 W/m² of heat down through 6–7 km, mostly by its
  subgrid mixing, which Terluna reads as entrainment driven from the cloud's top, a term PlaSim's schemes lack.
- **CM1's boxes read again** (30 November 2026; research drive, `agents/b32_mixing/`, Terluna's outputs read in
  place). By Terluna's depth rule, with one code for every box, the night's mixed layer in Terluna's four sea boxes
  stands on both sides of the GCM's: 6.5 km in the October box that the effect above quotes, 5.0 km in the design
  years' box under imposed ascent, 3.5 km under the DGW and 3.2 km in the turned box, against 4.3 km in the lab's GCM
  at the turned site. The vapour's fall from 0.3 to 6.3 km is smaller in every box, 0.2–3.6 g/kg against the GCM's
  5.7 g/kg, and so is the excess of the lowest level's θe over its boundary layer's mean, −0.7 to 3.0 K against
  5.5 K. The depth of CM1's night layer therefore follows the box's coupling and forcing climate as much as its
  mixing, which the coupling study's boxes test, and the vapour's fall and the excess are the measures on which
  every box parts from the GCM in one direction.
- **Tested in the lab's column** (30 November 2026; `lab/validation/column_mixing.json`, with the rules fixed
  beforehand). The column of PlaSim's physics ran the warm lunar day of its forcing run at the turned sea site six
  times under 2.5 h windows: as the GCM ran, which gave the replay's output to the byte, with the lengths halved,
  stretched by the square root of the gravity ratio (393 m and 1.08 km) and by the ratio (966 m and 2.65 km), with
  the least wind-speed difference of the diffusion at 0.1 m/s, and with the full stretch and that floor together.
  Measured against Terluna's turned sea box, no variant closes half of the gap in the night's mixed depth or in the
  vapour's fall, the mark for proposing a GCM run, which Terluna's stop rule set in October. The full stretch brings
  the depth after midnight from 4.64 to 4.39 km, 18% of the way to CM1's 3.24 km, and widens the vapour's fall from
  5.25 to 5.54 g/kg, away from CM1's 3.64 g/kg; the floor at 0.1 m/s widens it to 5.85 g/kg, and the halved
  lengths move the depth by 0.05 km. After midnight the column's lowest 2.5 km convect, and there vdiff's
  diffusivity changes little with the length: at 0.6 km its median runs from 116 m²/s with the lengths halved to
  261 m²/s with the full stretch, a factor of 2.2 over a factor of 12 in length. Above them the air is stable at
  Richardson numbers of 1–18: at 5.2–9.4 km the full stretch raises the median diffusivity from 0.03 m²/s to
  0.1–1.6 m²/s, the stability rising with it, beside an effective diffusivity for vapour of 2–3 m²/s in CM1's box,
  at which a layer of 2 km mixes in 15–23 days against a quarter's 7.4. The stretch carries vapour from the 6.3 km
  level into the layers at 8–11 km, which gain 0.8–1.0 g/kg over the run, so the fall to σ 0.85 narrows by
  0.97 g/kg while the fall to 6.3 km widens. It lowers the lowest level's excess by 0.4–0.7 K after midnight and by
  1.3–1.8 K in the morning, where two or three of the replay's tolerances break against the unchanged column, and
  the afternoon stays within all of them.
  The unchanged column's convective rain of the evening, 0.48 mm/day over the quarter, falls in two events, the
  first of which the GCM has too; under the middle and the full stretch, whose lowest levels stand 0.1 g/kg drier
  before the first, the scheme never fires, and the night's rain falls from 0.35 to 0.07 mm/day against 0.17 mm/day
  in CM1's box. The column keeps the GCM's dynamics whatever its mixing does, so these are one lunar day's effects
  at one site while the circulation stays as it was. A GCM run with the lengths changed would take a setting for
  `VDIFF_LAMM` in the lab's writer and about 30 minutes for ten model years on the compute machine; the tests
  give no ground for it, and it was set aside on 30 November 2026.
- **The nonlocal boundary layer in the lab's column** (30 November 2026; patch 24 of the lab's series, `NPBL`,
  off by default; `lab/validation/column_nonlocal.json`, with the rules fixed beforehand; `models/exoplasim/README.md`,
  "The nonlocal boundary layer (patch 24)"). Terluna's scheme of October, Holtslag and Boville's profile with the
  explicit entrainment of Hong, Noh and Dudhia, joined the series with two switches of its parts, and the column
  ran it over the same lunar day at the same site: whole, without its entrainment, without its countergradient
  flux, as its profile alone, and whole with gravity's lengths above it. The mark was set on the two measures that
  every box shares, the vapour's fall from 0.3 to 6.3 km and the lowest level's excess, against Terluna's turned
  sea box after midnight: a variant closes from one half to one and a half of the gap on both. Every variant meets
  it. The scheme whole brings the fall from 5.25 to 3.88 g/kg, 85% of the way to CM1's 3.64, and the excess from
  5.25 to 3.02 K, 90% of the way to 2.77; its vapour at the lowest four levels stands within 0.3 g/kg of the box's.
  The profile alone closes 59% and 84%, the entrainment adds 0.14 of the fall's gap, and gravity's lengths above
  the layer take 0.23 from the fall's share. Against the design years' box the whole scheme closes 67% and 98%;
  against the DGW and October boxes, whose night layers stand uniform past 6 km, above the scheme's median depth
  of 4.4 km, it closes 27–28% of the fall, as Terluna's October test found against the October box.
  By day the scheme carries the same two measures past the turned box's: in the morning the lowest level's vapour
  falls from 14.20 to 11.39 g/kg where CM1 holds 14.15, the excess from 7.43 K to −0.06 K against 5.38, and the
  fall from 5.73 to 2.11 g/kg against 4.30, and in the afternoon the excess goes from 4.51 to 0.75 K against 4.05.
  The scheme's depth, a median 2.8 and 2.6 km, stands above CM1's own 1.9 and 1.7 km, and the fifteen levels'
  interface at 1.8 km then joins the layer that reaches 3.3 km to the mixed layer. Against the unchanged column
  the whole scheme leaves seven of the replay check's fourteen day quantities outside their tolerances. The
  convection scheme fires in none of the variants' evenings, and the night's rain falls from 0.35 to 0.07 mm/day.
  The sea's surface is unstable at every step, the explicit step stays resolved, and the land site's unchanged
  column leaves the GCM beyond the replay's tolerances in the afternoon, so the land was left unread. The column
  keeps the GCM's dynamics, and these are one lunar day's effects at one site.
- **The nonlocal boundary layer in the GCM** (30 November 2026; `lab/validation/gcm_nonlocal.json`, with the rules
  fixed beforehand; research drive, `agents/nonlocal_gcm/`). The met mark sent the scheme to the GCM: ten model
  years with the scheme whole beside the twin runs' `base`, from Terluna's year-49 restart on one build of the
  series of 24 and four processes, under PlaSim's step and PlaSim's conversion of the damping times, read over
  years 6 to 10 against the baseline's year-to-year spread. A first year on that build with the scheme off gave
  `base`'s year 1 byte for byte. With the scheme the run ended with no abort, its largest wind at 63% of the
  advective limit, and its global climate within the baseline's noise: 303.80 K against 303.96 K at the surface,
  the cloud cover up from 0.473 to 0.489 and the rain up 1.2%. At the turned sea site the mark is met: after
  midnight the vapour's fall goes from 6.70 to 4.58 g/kg, 71% of the way to the turned box's 3.72, and the lowest
  level's excess from 6.96 to 4.30 K, 63% of the way to 2.77, differences of 8 and 20 times the noise; the
  scheme's vapour is uniform within 0.6 g/kg from 0.3 to 4.3 km as the box's is, 2.6 g/kg above it in a climate
  3.3 K warmer at the lowest level. The column's two day effects stay away by the rules' tests: the morning's
  lowest level dries by 0.51 g/kg, marginal, and stays above the box's, and the evening's convective rain, 0.54
  against 0.09 mm/day and lower in each of the five years, stays within the noise of a baseline whose years run
  from 0.17 to 1.34 mm/day. The cost in the coupled run is the layer's depth: the mixed layer deepens by 0.5 to
  1.2 km in every quarter and stands 1.0 to 2.1 km above the turned box's, the morning's vapour falls 0.9 g/kg
  from 0.3 to 2.6 km where the baseline's and the box's fall 2.6, and the afternoon's excess goes past the box's,
  3.31 K against 4.05, on a marginal difference. B_L moves by 0.9 K of a gap of 12 K, the scheme redistributing
  within a boundary layer whose mean θe stays. At the ground of Terluna's turned land box the afternoon's rain
  halves, 30.8 to 15.8 mm/day, with the mixed layer 1.3 km deeper. The scheme's own depth, from one further lunar
  day in which the column returned the GCM's physics bit for bit at eight rows, has medians of 2.9 to 3.9 km over
  the tropics' sea, whose surface is unstable throughout, and of 1.6 and 2.6 km by day and 0.4 to 0.5 km by night
  over their land. Neither run reached balance, the damping times are an open question (A15), and one restart
  with ten years gives the noise four degrees of freedom. By the decision of 30 November 2026 (`PLAN.md`) the
  scheme becomes a setting of the Open Moon's runs beside the corrected damping of A15, which the Open Moon's study
  states as `design_corrected`; a rule for the day's depth and levels below 3 km stay on its list of tests. In the
  run of thirty model years that checked that configuration (`lab/validation/open_moon_corrected.json`) the scheme
  with the corrected damping closes 104% and 73% of the night's gap in the vapour's fall and the excess over years
  6 to 10 and 44% and 47% over years 26 to 30, where the run is warmer and moister, short of one half in the later
  period; its mixed layer stands 0.4 to 1.4 km deeper than the baseline's in every quarter.
- **The nonlocal boundary layer alone under the physics' step** (L; `lab/design/gap_series.md`, section 37;
  `lab/validation/settings_apart.json`). `pbl_dyn` repeats `fixed_dyn`, the baseline on the physics' step at the
  shield's full light under the table of rows held fixed, with the scheme as its one change (`NPBL = 1` with
  `NPBLCG = 1` and `NPBLENT = 1`; PlaSim's conversion of the damping times kept), for ten model years (2026-12-10;
  rules `f39913a`). In year 10 it stands 0.48 K below the baseline, an effect of 0.45, 0.48 and 0.48 K in years 8
  to 10, with a net flux that rises in every year to −1.51 W/m². Over years 9 and 10 the run holds 0.020 more
  cloud cover and absorbs 2.59 W/m² less sunlight than the baseline while it sends 2.35 W/m² less infrared to
  space; its rain reads 2.34 mm/day against the baseline's 2.34, and its vapour column 8.7 kg/m² less. The
  relative humidity of the middle air at σ 0.437 reads 0.50 against 0.49, the cells 51 and 53 × 10⁹ kg/s against
  47 and 51, the net flux's gain 1.38 W/m² per kelvin of cooling against 1.61 and the clear sky's rate 1.34
  against 1.36; its own line over years 3 to 10 reads 1.06 W/m² per kelvin beside the baseline's 1.06, with a
  level of 296.3 K. Beside the corrected damping the scheme's cost is 1.45 K (`nofactors_dyn` less `damp_dyn`;
  A15, B18). By the rules' grading the scheme can stand in the Open Moon's design run at full light. One
  realization, ten years, every run of the square still adjusting.
- **The wind floor.** `zumin`, 1 m/s, floors the wind of `surflx`'s bulk formulas as well as the wind shear in
  `vdiff`. In the surface transfer, patch 12 of the lab's `models/exoplasim/patches/series` puts Beljaars's gust in
  its place with CM1's least wind of 0.1 m/s when a run sets `NGUST = 1` (default 0, PlaSim's floor), as Terluna's
  design runs have it; in the vertical diffusion the floor stays (B33; `notes/exoplasim.md`, "The gust and the
  similarity over water").

### B33. PlaSim: Earth's free-convection constant over water (R; replaced in the lab's series, off by default)

- **Defect.** `surflx` computes the transfer of heat and vapour over water with Miller, Beljaars and Palmer's
  (1992) free-convection constant, 0.0016 m s⁻¹ K⁻¹ᐟ³, the still-air limit of a tank law, 0.17 (g κ²/(θ_v ν))^⅓, that goes
  as (g/p_s)^⅓ once the diffusivities are written through the density (Terluna `domain/climate` b182515).
- **Effect.** The Moon's gravity and the design air's 1,215.9 hPa give 0.00083. Two years at that value lower the
  Near-side Sea's evaporation from 3.82 to 3.62 mm/day, a quarter of its excess over CM1's 2.98, dry the lowest
  0.6 km by 0.34 g/kg toward CM1's air, lower global evaporation and rain by 3% and move the imbalance at the top of
  the air 0.4 W/m² toward balance.
- **Evidence for the scaling, in Terluna (R).** A bounded study of 2026-11-10 examined whether the still-air laws
  carry to lunar gravity (`research/decisions.md` line 862 at `59dcda1c`; its report and sources on the research
  drive, `session-tools/agents/lunar_free_convection/`). Where the Rayleigh number or gravity itself was varied,
  the transfer followed the law: effective exponents of 0.28–0.333 in water (Funfschilling and others 2005), 0.27
  rising to a third and beyond in a centrifuge at 5–60 g (Jiang and others 2020), a heated plate at 0.05 g on
  parabolic flights matching the standard correlation in laminar flow (Lotto and others 2017), and large-eddy
  simulations at Mars's gravity reproducing measured boundary-layer depths (Spiga and others 2010). The study read
  Jiang and Spiga in full and the others at their abstracts, and it found no experiment on a turbulent horizontal or
  water surface at reduced gravity. Its bracket puts the lunar transfer by gravity alone at 0.41–0.61 of the Earth
  law against the cube root's 0.55, the low end from the gust law under a boundary layer no deeper than Earth's, in
  which gravity and the layer's depth enter as a product, and the high end from the lowest exponent. The bracket
  bears on the gust of B35 as well.
- **Fix.** Beljaars's gust with the similarity over ice-free water, which drop the term: over water as over land
  the transfer takes the wind √(|U|² + w*²), w* = (g/θ_v h B)^⅓ from the model's gravity, its boundary layer's depth
  and its buoyancy flux, and ice-free water then takes CM1's surface-layer similarity at the lowest level's height.
  Terluna's design runs take both (`climate/gcm/surface_gust.py`, `surface_similarity.py` at `39c5ee04`): in its
  four-year test the gust lowered the Near-side Sea site's transfer coefficient for vapour to 0.67 of the baseline's,
  against 0.78 at the lunar constant. Patches 12 and 13 of the lab's `models/exoplasim/patches/series` add both to
  `fluxmod.f90`, switched by `NGUST` and `NSIMW` (each 0 by default, PlaSim's own term), and derive the air's
  viscosity in each column, where Terluna's patch sets that of Earth's sea-level air.
- **Status.** At the series' defaults PlaSim keeps the Earth constant, and the lab's default keeps it until the Earth
  control's test decides whether the gust serves every world (`PLAN.md`). Each patch at its default gives the build
  before it byte for byte over two days of Earth's control, and the switches change that output
  (`lab/tests/test_builds.py`). Terluna's namelist variable for the constant (`fluxmod`'s `cfree`,
  `--free-convection lunar`) has no patch here.

### B34. PlaSim: shallow convection's tops at 700 hPa (R; repaired for the simplified Betts–Miller scheme)

- **Defect.** PlaSim's shallow convection (`mkshallow`) holds each cloud's top at or below the lowest level above
  `pdeepth`, 700 hPa, an Earth height in pressure, near 28 km in the Moon's air (Terluna `domain/climate` 1d05c3d,
  ea1b62f). Where the surface pressure lies below 700 hPa, as at 0.5 bar, every level stands above it, so that every
  shallow top is held at the second-lowest level (`mkshallow`'s loop over levels 2 to NLEM; the lab's port, 17
  November 2026).
- **Effect.** A column too dry to rain whose parcel is buoyant to tens of kilometres mixes as shallow convection up to
  that level. Terluna's record of its depth test (1d05c3d) bounds where a cloud the depth test hands over could meet
  the cap: only with its base above 900 hPa, and the lowest air of 1.0–1.4% of the cell means was still unsaturated
  there; the cap Terluna then built acts on the columns too dry to rain or held back. In Terluna's two fourteen-level
  years with that cap and without it the global ground differed by under 0.05 K and the upper air by under 0.15 K, and
  in year 1 the cap took the Near-side Sea's evening rain from 1.15 to 0.52 mm/day and the land's afternoon at 0° E
  from 16.9 to 13.1 mm/day (Terluna's `climate/gcm/README.md` at `39c5ee04`).
- **Fix.** Patch 20 of the lab's series (`NSHCAP_BM`, 0 by default) gives a column the simplified Betts–Miller scheme
  hands to the shallow scheme after its depth test a top within the test's share of the column's surface pressure
  above its condensation level, which `mkshallow` keeps in place of PlaSim's; the lab's writer turns it on with the
  scheme and refuses it without the depth test. Registry B34 warns where a run of the scheme leaves the cap off
  away from Earth's surface pressure (a proposed threshold of 10%).
- **Status.** Repaired for the Betts–Miller scheme; Kuo's scheme, the lab's default, keeps 700 hPa, which B29's
  registry entry is to cover in stage 6.

### B35. CM1 r22.0: the MM5 surface layer's gust over water (R)

- **Earth value.** CM1's MM5 surface layer (`sfclay.F`, `sfcmodel = 2`) adds a convective gust to the wind in its
  bulk formulas: over land Beljaars's form, vconvc (g/T_s h B)^⅓, from the build's gravity, and over water the old
  MM5 formula √Δθv m/s for Δθv in K, with no gravity in it. The comment on the branch reads "Use Beljaars over land,
  old MM5 (Wyngaard) formula over water".
- **Found** in Terluna's sea boxes and recorded on 2026-10-28 (`domain/climate` 238638f; `research/decisions.md`
  lines 560–561 at `bdda5a07`).
- **Effect.** Over the lunar sea, with the air 3–4 K below the sea in virtual temperature, the formula gave a gust
  of 1.6–2.1 m/s and raised the wind in the bulk formulas 1.6–1.8 times; Beljaars's form from the box's own fluxes
  raises it 1.1–1.2 times. Every CM1 run over the seas behind the paper's first released draft took the formula. At
  Earth's gravity the formula serves as fitted.
- **Fix.** Beljaars's form over water too, at the build's gravity: Terluna's build variants with `GUST_PATCH`, and
  patch 02 of the lab's `models/cm1/series-lab`, switched by `gust_over_water` (default 0, CM1's own formula). Its
  sources compile, and stage 3's CM1 builds will measure its effect in the lab's runs and on the Earth control.

### B36. PlaSim: Earth's damping times in the horizontal diffusion (P; open)

- **Earth value.** PlaSim's horizontal diffusion damps divergence, vorticity, temperature and humidity at the
  truncation wavenumber over 0.2, 1.1, 5.6 and 0.1 days at T21 (`plasimmod.f90`, `tdissd`, `tdissz`, `tdisst`,
  `tdissq`), on wavenumbers above 15 (`nhdiff`) with `ndel` 2. ExoPlaSim converts those days with the 24-hour day
  (`plasim.f90`, `day_24hr/(TWOPI*tdissd)` and alike) into rates of its scaled time, which runs on the sidereal
  day, so on the Moon each acts over 27.3 times its stated length (A15, corrected on 2026-11-29). The times suit
  Earth's T21, whose smallest wave spans 1,906 km.
- **On the Moon.** The same wavenumber spans 520 km, so a given wind crosses it 3.7 times faster while the damping
  keeps its stated time, which A15 stretches 27.3 times besides. The design run sets none of the four, and its log prints 5.6 days for temperature
  (`A28R_301k_design_l15_snow_s938_turned_refit_precession`, `MOST_DIAG`). Terluna's records hold no mention of the
  diffusion.
- **Evidence (P).** Zonal spectra of that run's last five years of output between 25° S and 25° N, from its
  71.5-hour means, fall smoothly to the truncation in the wind, the temperature and the surface pressure, while the
  vertical motion at σ 0.77 is flat from wavenumber 3 to 18. The Earth control's spectra, once the lab has them, are
  the comparison this reading lacks.
- **Checked on the paper's branch (2026-11-11).** The spectra were computed again from
  `A28R_301k_design_l15_snow_s938_turned_refit_precession` years 45–49 (`ua`, `va`, `ta`, `ps`, and `wap` at σ 0.77,
  between 25° S and 25° N), with the same reading.
- **Spectra and a sweep (2026-11-30;** `lab/validation/twin_runs_a15_followup.json`**).** The lab's runs from Terluna's
  state give the spectra by total wavenumber of the output's fields, means over 143 steps, for years 6 to 10. With the
  diffusion acting 27.3 times more slowly than stated, as in every lunar run before patch 23, the kinetic energy at
  wavenumbers 18 to 21 stands at 0.51, 0.63 and 0.82 of that at 8 to 12 at σ 0.21, 0.44 and 0.86, and the humidity's
  variance at 1.52, 1.08 and 0.89: too little diffusion on the Moon, as this entry supposed. At the stated times the
  kinetic spectrum falls with a slope of −5.4 to −6.1 over the diffusion's wavenumbers 17 to 21 and the humidity's tail
  stands at 0.05 to 0.19 of its middle. In a sweep of all the damping times between the two, by a rule fixed beforehand,
  the kinetic spectrum keeps one slope to the truncation at 13.7 times the stated times and, at two levels of three, at
  6.8 times, and the humidity's variance falls toward the truncation at every level from 6.8 times down. The radius
  ratio's 0.27 times the stated lies beyond the strong end of that range, where the stated times already cut the tail,
  so these spectra speak for diffusion times about 7 to 14 times the stated ones, 2 to 4 times shorter than the lunar
  runs have had, and against the factor 0.27. The reading still lacks the Earth control's spectra, and the sweep moved
  the top friction together with the diffusion.
- **The Earth control (2026-11-30;** `lab/validation/twin_runs_a15_candidate.json`**).** The comparison the readings
  above lacked: the lab's Earth control, ten model years from a cold start on PlaSim's own ten levels, read over years 6
  to 10 by the same numbers. Its kinetic spectrum falls with a slope of −5.4 to −6.5 over wavenumbers 17 to 21 against
  −1.7 to −3.7 over 8 to 16, with tail ratios of 0.06, 0.10 and 0.19 at σ 0.21, 0.44 and 0.82 and a humidity tail of
  0.02 to 0.07, steady from its second year. The model at home thus has the steep fall over the diffusion's wavenumbers
  that the Moon's runs show at the stated times (−4.9 to −6.1), so the rule of one slope, by which the sweep spoke for
  times 7 to 14 times the stated, asked for a shape this model lacks where its times were chosen; a run at 10 times the
  stated, the friction held as the baseline has it, kept a slope of −0.6 to −1.8 there and a humidity tail above 1 at σ
  0.21. The turnover time of the smallest wave over the time the diffusion of vorticity acts over reads 1.0 to 1.7 in
  the Earth control, 1.1 to 1.9 on the Moon at the stated times and 0.04 to 0.05 under PlaSim's conversion: the Moon's
  smallest wave is 3.7 times shorter than Earth's and its wind three to four times weaker, so the two turn over in about
  the same time. This entry's factor of 0.27 supposed equal winds.
- **A second resolution on the Moon (2026-12-11;** `lab/validation/finer_grid.json`**).** At T42 PlaSim damps
  divergence, vorticity, temperature and humidity at n = 42 over 0.06, 0.3, 0.76 and 0.1 days with `ndel` 4 on
  wavenumbers above 16. Three runs of the Open Moon there, ten model years each from a cold spin-up that still
  warms, give the spectra of years 6 to 10 on fields averaged over 71.5 hours. At the stated times the kinetic energy
  falls with slopes of −6.4, −6.1 and −6.6 over n = 34 to 42 at σ 0.21, 0.44 and 0.86, with no mark of piled energy
  and a humidity tail of 0.03 to 0.16 of its middle. At ten times the slopes read −2.0, −1.9 and −1.3, the last
  wavenumber holds 1.10 times the energy of the one before it at σ 0.86, and the humidity's variance is piled at σ
  0.21 (3.7). Under PlaSim's conversion the slopes read −0.7, −1.1 and −0.4, the last step reads 1.13 at σ 0.86,
  and the humidity's variance is piled at σ 0.21 and 0.44 (7.2 and 1.5). The turnover of the smallest wave, restated
  for T42 after the spectra were seen as a/(42 u) over n = 34 to 42, reads 7.7 to 8.0 of the diffusion's time at the
  stated times, 0.30 to 0.39 at ten times and 0.09 to 0.12 under PlaSim's conversion, so by that measure the Earth
  control's 1.0 to 1.7 lies between ten times and the stated times at T42, where at T21 the stated times hold it.
  The runs are unsettled, and the readings are in `lab/design/gap_series.md`, section 40.
- **Status.** Open, with the evidence now for the stated times as they stand, acting as stated under patch 23's
  `NDAMPTIME` 1, and against both PlaSim's conversion on the Moon and the factor 0.27. The Earth control read here is a
  cold start whose climate still warms, on ten levels, and the turnover number was defined after its first year had been
  seen; a settled control and a second resolution would firm the reading. The Moon's own run was read at a second
  resolution on 2026-12-11, unsettled, and the Earth control's second resolution stays unread. By the decision of 30
  November 2026 the Open Moon's runs take the stated times under the fix (A15), which answers `PLAN.md`'s block 4,
  step 4, for the Open Moon.

### B37. PlaSim and the CM1 set-up: a slab sea 50 m deep (P; Terluna's column R; open)

- **Earth value.** The GCM's sea is a slab 50 m deep without heat transport (`MLDEPTH`, the default of
  `oceanmod.f90` and of ExoPlaSim's `configure`), a depth of Earth's seasonal mixed layer. `exoplasim.md` lists it
  among the placeholders, and Terluna's records hold no run at another depth.
- **On the Moon.** The sea's forcing turns with the 29.5-day lunar day. In the turned run at the target
  (`A28R_301k_design_l15_snow_s924_turned_refit`, years 30–49, the Near-side Sea site's six cells, binned by the
  Sun's hour angle), the slab's surface swings 0.63 K, from 304.19 K before dawn to 304.82 K in the afternoon, as a
  net heating near 100 W/m² through the day gives for 50 m, while its evaporation falls from 4.2 mm/day by day to 2.4
  at midnight with the wind (P).
- **Estimate (P).** Under a wind of 2 m/s and 200 W/m² of heating the sea's Monin–Obukhov depth is one to two
  metres, so a fortnight of sunlight would stay within the 10–20 m that visible light reaches, and the swing would be
  2.5 to 5 times the slab's, 2.1 K for 15 m. No ocean model ran, and the estimate leaves out the sea's own
  convection at night.
- **Terluna's column (R).** Terluna's lake model, run offline at five sites of the corrected design climate, puts
  the surface of calm water at 37.1 °C in its hottest hundredth of hours at the 8° sea cell, where the GCM's slab
  shows 30.9 °C, and its seas' oxygen study implies a day's mixed layer of 3–6 m (`research/decisions.md` lines 860
  and 863 at `59dcda1c`; `domain/ecology` 910f09c8, 85746366). The column meets the GCM's light winds and returns
  nothing to the air, so it marks the calm end, and it puts the swing well above this entry's estimate.
- **CM1.** The sea boxes hold the site's mean, 304.57 K (`oceanmodel = 1`; `sea_surface_k` in `case.json`), leaving
  out the slab's ±0.3 K, about ±6% of the evaporation by the humidity difference between sea and air.
- **Status.** Open. The sea's rain by time of day, the largest difference between the GCM and CM1, depends on the
  swing. One GCM run at 15 m would size it, and a box that follows the GCM's sea temperature by local time, as it
  follows the wind, would carry the swing into CM1.
- **Checked on the paper's branch (2026-11-11).** Computed again from the same years and cells, binned by the Sun's hour
  angle in each 71.5-hour mean, the swing is 0.62–0.65 K by bin width, with the minimum of 304.18–304.21 K at or just
  after dawn and the maximum of 304.83–304.84 K in the afternoon. The same heating swings layers of 20–10 m by
  1.6–3.2 K, 2.5 to 5 times the slab's 0.63 K, revising the original two-to-four-times estimate to the 2.5 to 5 times
  now stated above; both give 2.1 K for 15 m (`paper/tools/regime_calc.py`, `slab_sea`). The turned sea box holds
  304.57 K (`reference.sea_surface_k`).

### B38. CM1 Morrison: cloud turned into rain at Earth's rates (V; sized P; a switch in the lab's series, measured in one box)

- **Earth value.** Morrison's scheme forms rain from cloud by Khairoutdinov and Kogan's (2000) fits, the
  autoconversion `1350 q_c^2.47 (N_c ρ)^−1.79` and the accretion `67 (q_c q_r)^1.15` (`morrison.F` 2106–2107 and
  2241 in r22.0), fitted to drop spectra computed at Earth's gravity. The gravity patch and the lunar rain
  patches leave both as they are, a limit `cm1.md` has recorded since 2026-10-17 ("Fall speeds").
- **Scaling (P).** Cloud droplets fall in the Stokes regime, so the speed at which one overtakes another, and the
  collision kernel with it, goes as g: 0.166 at lunar gravity, before any loss of collision efficiency. Rain sweeps
  up cloud at its fall speed, which goes as g^0.6: 0.34. A lunar cloud is six times deeper at the same updraught
  speed, so the air spends six times as long in it, and at Earth's rates the scheme forms rain about six times too
  readily by autoconversion, and three times by accretion, in each passage.
- **Effect.** Unmeasured. Low cloud's water and its drizzle depend most on the autoconversion, and the GCM's fits
  drawn from CM1's boxes, the new rain's size of 0.439 mm and the evaporated share among them, inherit both rates.
  The boxes take 100 droplets per cm³ (`ndcnst`), a number without a lunar basis, and the autoconversion goes as
  its −1.79 power.
- **Fix.** Patch 05 of the lab's `models/cm1/series-lab`, the lab's own, reads two factors from `&param3`,
  `rain_autoconv_fac` and `rain_accr_fac`, each 1 by default. Each multiplies CM1's rate once CM1 has computed it,
  above freezing and below, and the number tendencies follow by CM1's own statements;
  `python/atmosphere/rain/warm_rain.py` gives g/9.81 and (g/9.81)^0.6 for a world, 0.166 and 0.340 on the Moon. In
  the suite one column of the patched scheme keeps its bits at the defaults and scales each rate by its factor,
  against hand arithmetic (`python/climate/tests/test_cm1_rain.py`). In a single scratch run on 11 November 2026,
  under CM1's flags, CM1's released supercell case kept its output byte for byte at the defaults and read the two
  entries from its namelist (`models/cm1/README.md`, "Factors on autoconversion and accretion").
- **Measured in one box** (L; `lab/design/cold_cloud_step3.md`, section 12). A lunar box in radiative–convective
  equilibrium over a sea at 300 K ran 180 days with the factors at 0.166 and 0.340 beside the same box at 1
  (`moon_morrison_warm_rain` and `moon_morrison` of the study `cold-cloud-rce`, read on 2026-12-11). The scaled
  rates give 9% more rain (1.45 against 1.33 mm/day), 1.36 times the condensate below the cold layers (1,278
  against 943 g/m²), 1.40 ± 0.07 times the cold layers' ice path with 0.73 of their cloud ice, and a net cloud
  effect at the top 0.5 ± 0.5 W/m² lower. One realization on 32 × 32 columns; low cloud's water and its drizzle,
  the quantities the scaling was sized for, are unread in it.
- **Status.** A switch in the lab's series, off by default; its effect is measured in that one box and unmeasured
  in the forced boxes. A sea box of two lunar days with the factors at 0.166 and 0.340 would size it there
  (`PLAN.md`, block 4, step 2). The scaling omits the collision
  efficiency's own dependence on the closing speed and the collisions that turbulence drives.
- **Checked on the paper's branch (2026-11-11).** In the pinned source the autoconversion stands at lines 2106–2107 and the
  accretion at line 2241, under comments at 2102 and 2236 that name Khairoutdinov and Kogan (2000). With g at
  1.6242 m/s² against CM1's 9.81 the two factors are 0.166 and 0.340 (`paper/tools/regime_calc.py`,
  `rain_formation_at_lunar_gravity`).

### B39. PlaSim, Terluna's simplified Betts–Miller scheme: a relaxation time of 2 h (P; open)

- **Earth value.** The scheme relaxes temperature and vapour toward its references over `tau_bm`, 7,200 s, the value
  Frierson (2007) took for Earth, in the design case and the 68 runs that share its closure (`rainmod.f90`, `mksbm`;
  the design run's `rainmod_namelist`). The closures Terluna tried relaxed over 18 h (three runs) or 12 h (five),
  each with reference profiles of its own.
- **Scaling.** By the similarity under which CM1's lengths and times follow the scale height
  (`lab/design/world_spec.md`, rule 9), 2 h becomes 12 h on the Moon, within the 11–27 h over which CM1's boxes
  remove lunar instability (`lab/design/gap_series.md`).
- **Effect.** Unmeasured for the time alone, since the closures changed their reference profiles with it.
- **In the lab.** Patch 18 of the lab's series reads the time as `TAU_BM`, 7,200 s by default. The lab's writer keeps
  that default and offers the world's value as a stated option, `relaxation_s = "similarity"`: the reference's
  7,200 s times (H/c)/(H/c)_ref at the scenario's reference temperature, from Earth's gravity and the Earth control's
  air at 288 K, which gives 12.25 h for the Open Moon at 295 K, 12.4 h at 301 K and 10.4 h for the waterworld seed,
  and keeps 7,200 s for the Earth control (`lab/tests/test_exoplasim_files.py`). Registry B39 warns where a run of
  the scheme keeps 7,200 s off Earth's gravity.
- **Status.** Open. One GCM run of the design scheme at 36,000 s, 10 h, inside the grid's bound of about 11 h at T21
  (`lab/design/gap_series.md`, section 3), would size it (`PLAN.md`, block 4, step 3).
- **Checked on the paper's branch (2026-11-11).** Of the 76 GCM runs with the scheme on the research drive, 68 relax over
  7,200 s. The closure variants ran longer times: 64,800 s for closure (c) and the first refinement (three runs) and
  43,200 s for the second refinement and its variants (five runs), each with reference profiles of its own (Terluna
  `climate/gcm/README.md` lines 4597 and 4659–4665 at `bdda5a07`). The two hours therefore hold for the design
  scheme's own closure, and the effect of the time alone is unmeasured. In Frierson's (2007) aquaplanet Earth,
  relaxation times of 1–8 h left the equatorial precipitation within 5%, and 16 h put over 67% of it into large-scale
  condensation (his Sect. 4a).
- **Frierson's range, stretched.** In Frierson's (2007) aquaplanet Earth the equatorial rain stays within 5% across
  relaxation times of 1, 2, 4 and 8 h (Sect. 4a). By the dry dynamics' stretch that range becomes 6–48 h on the
  Moon, above the two hours of the design case.

### B40. CM1 r22.0: the CAPE diagnostic's mixed layer of 500 m (L; open)

- **Earth value.** CM1's output CAPE, CIN, LCL and LFC are those of a mixed-layer parcel: `domaindiag.F` and
  `writeout.F` call `getcape` with source 3, which averages the sounding's lowest 500 m (`ml_depth`, `getcape.F`) at
  every gravity.
- **On another world.** At the Moon's gravity 500 m spans a sixth of the pressure it spans on Earth, about a
  hundredth of the Open Moon's scale height, and on a sounding whose second level stands above 500 m the diagnostic
  takes the lowest level alone (`python/climate/tests/test_cm1_world.py`). The surface parcel and the most unstable
  parcel, sources 1 and 2, depend on no such length. By the similarity under which CM1's lengths follow the scale
  height (`lab/design/world_spec.md`, rule 9), the depth would be about 3 km on the Open Moon.
- **Effect.** Terluna's box analyses read CM1's CAPE and inhibition: by quarter of the lunar day
  (`climate/crm/box_days.py` at `39c5ee04`), at the onset of rain (`climate/crm/box_onset.py`) and across
  resolutions (`climate/crm/box_resolution.py`, which names the parcel as mixed over 0.5 km). Their values are those
  of the 500 m parcel. The paper gives no CAPE value.
- **Status.** Open. `notes/cm1.md` lists a patch that scales the depth with the world among its improvements.

### B41. PlaSim: roughness lengths set for Earth (L; open)

- **Earth values.** `seamod.f90` takes the open sea's roughness from the model's stress by Charnock's relation,
  0.018 u*²/g with the model's gravity, at least 1.5 × 10⁻⁵ m (`charnock`, `dz0sea`); sea ice takes 10⁻³ m (`dz0ice`),
  and land 2 m (`dz0land`, `landmod.f90`) where the surface files give no roughness. Charnock's constant is a fit to
  Earth's wind seas, and the floor stands near the smooth-flow roughness 0.11 ν/u* of Earth's sea-level air at a
  friction velocity of 0.1 m/s.
- **On another world.** Gravity enters Charnock's relation, so at a given friction velocity the sea's roughness goes
  as 1/g, six times Earth's on the Moon; the constant and the floor keep Earth's waves and air.
- **Effect.** Unmeasured on any climate. The roughness sets PlaSim's neutral transfer coefficient,
  (κ/ln(1 + z_L/z0))², and the log of the profile on which patch 17 brings the wind down to 10 m. Over ice-free water with `NSIMW` 1 the transfer
  takes the similarity's own roughness, with CM1's Earth values (`models/exoplasim/README.md`, patches 12 and 13), and
  so does the wind at 10 m. In light wind the two part: at 2 m/s in neutral air PlaSim's roughness stands at 0.51 of
  the similarity's on the Moon's fifteen levels and 0.40 on Earth's ten, and a wind at 10 m on it runs 5.4% and 6.8%
  stronger (`python/climate/tests/test_wind_10m.py`; the roughnesses from a scratch calculation of 16 November 2026).
- **Status.** Open. The sea's roughness from the ensemble's wave model at the world's gravity, which the notes list
  for the similarity (`notes/exoplasim.md`), would serve PlaSim's own transfer as well.

### B42. PlaSim, the simplified Betts–Miller scheme: Earth's reference humidity and depth (L; open)

- **Earth values.** Frierson (2007) relaxes the vapour toward 0.7 of saturation at the reference temperature, a
  value set for Earth's tropical convection, which `RH_BM` holds by default in the lab's patch 18 and Terluna's
  design runs kept. The depth test separates deep from shallow convection at the IFS's 200 hPa (documentation
  Cy36r1, Part IV, section 6.4), set for Earth's air; Terluna's runs state it in Pa, 16% of the Open Moon's 1,216 hPa
  and 40% at 0.5 bar, and the lab's patch 19 reads it as a share of each column's surface pressure, which the
  writer sets to 200/1013.25 by default, 240 hPa on the Open Moon.
- **Effect.** Unmeasured as such. On the Near-side Sea's mean column from the GCM the scheme rained only with a
  reference humidity of 0.6 or less, and Terluna's branch at 0.6 settled 0.5 K warmer than the one at 0.7
  (Terluna's `climate/gcm/README.md` at `39c5ee04`). The share keeps the test's place in the column at any surface
  pressure; it still assumes that a cloud deep enough to rain spans a fifth of the column, as on Earth.
- **Status.** Open. Both values are the scheme's settings; a fit on cloud-resolving boxes of the world would replace
  them, as Terluna intended for the humidity.

### B43. CM1, the simple boundary layer: the depth by Earth's critical Richardson number (L; R; open)

- **Value.** Under `ipbl = 2` CM1 finds the boundary layer's depth `hpbl` by the bulk Richardson number against a
  critical value of 0.125 (`sfcphys.F`, `gethpbl2`, `bric`), a value fitted to Earth's boundary layers. Terluna's
  audit of its damped-gravity-wave boxes lists it among the Earth-calibrated values the wave meets
  (`session-tools/agents/gap_boxes/yardstick/audit.md` on Terluna's research drive).
- **Where it acts.** The lab's patches 10 and 11 take the coupled layer's base from the domain mean of this depth, the
  damped gravity wave's and the weak temperature gradient's alike, and with `lsw_table_heat` = 1 the table heats below
  it alone. On Terluna's land box the depth swung from 0.06 to 8.4 km over the lunar day, and at sea from 1.3 to
  4.5 km.
- **Effect.** Unmeasured. The Richardson number carries gravity in its buoyancy, so the critical value stands as a
  similarity constant; whether air of another gravity, pressure or composition keeps Earth's value is untested.
- **Status.** Open; the lowest base, `lsw_base`, bounds the base from below under either coupling.

### B44. CM1 forcing, the weak temperature gradient: Edman and Romps's least stability, set on Earth (L; open)

- **Earth value.** Edman and Romps (2015; eq. 3.4 of Edman's 2017 thesis) divide the weak temperature gradient's
  departure by the reference's virtual stability held at 0.01 K/km or more, a guard against a neutral layer, set for a
  cloud-resolving model in Earth's tropics, where the free troposphere holds near 3 K/km; Daleu et al. (2015, section 3)
  hold it at 1 K/km. Both apply the coupling above a fixed height of Earth's boundary layer, Edman and Romps's 1 km and
  Daleu et al.'s 850 hPa, and taper it to the ground below.
- **The lab's form.** Patch 11 of the lab's CM1 series reads the floor as `lsw_stab_min` (K/m), and `gcm_site` writes
  it at 0.01 K/km times the world's gravity over 9.81 m/s², to three figures, unless a case states it: at a given
  temperature heights stretch as 1/g and a stability dθ/dz as g, so the floor keeps its share of the world's
  stability. On the Moon it comes to 1.66 × 10⁻⁶ K/m; the first mode's 40.5–40.8 m/s over the design years' 73 km
  column gives about 0.6 K/km on average by N = πc/H. The base is the box's boundary layer's depth no lower than
  `lsw_base`, as for the wave (B43), in place of a fixed height.
- **Effect.** Unmeasured in a run. On the Near-side Sea's first window, from Terluna's design years on the run's own
  constants, the reference's virtual stability between the lowest base, 317.6 m, and the lid falls to 1.35 × 10⁻⁵
  K/m, eight times the floor, which binds at none of its 69 levels. The GCM's air is near neutral in its lowest
  layers, 0.013–0.072 K/km from 0.4 to 2.35 km, and holds 0.28–0.91 K/km from 2.56 km to the lid. Where the box's
  boundary layer stands below 2.4 km the gradient divides by that weak layer, and a departure of 0.1 K there makes
  0.14–0.72 m/s at the sea's τ of 2.85 h, against 2 cm/s at 0.5 K/km; under the wave the sea box's base held
  2.8–3.2 km over three hours (patch 10's run), and Terluna's land box's boundary layer swung from 0.06 to 8.4 km over
  the lunar day.
- **Status.** Open. A case states a floor or a lowest base above the weak layer; a box run under the gradient will
  show whether its base enters that layer.

### B45. PlaSim: the equinox held at one place in the orbit (R; L; fixed in the lab's series, opt-in)

- **Limitation.** `solang` places the Sun from two constants of a run, the mean longitude at the vernal equinox,
  `lambm0`, and the perihelion's longitude from the equinox plus π, `mvelpp` (`radmod.f90`, with `orb_decl` and
  `gen_orb_decl`). The equinox therefore keeps one place in the orbit, and the tilt's seasons meet the same distance
  from the star in every year of a run. Earth's equinoxes regress once in about 26,000 years, so a run of decades
  holds them well. The Moon keeps Cassini's state 2: its spin axis precesses with its orbit's node once in 18.6
  years and carries the equinox around the orbit in that time, so the Sun's tilt seasons follow the eclipse year,
  346.6 days, and each pole has the summers nearer the Sun for half of every 18.6 years.
- **Found** on 2026-11-08 in Terluna (`domain/climate` 39ac7f0c), whose turned design run had its southern summers
  at perihelion every year; Terluna's first branch from a regressing run then showed the count's part, the equinox
  set back 189° where the count began again (43b14b38).
- **Repair.** Patch 25 of the lab's series, `PRECYEARS` and `PRECSTEP0` in `radmod_nl`, off by default
  (`models/exoplasim/README.md`, "The equinox's regression (patch 25)"; 2026-11-30). With a period other than 0 the
  two constants gain the angle the equinox has regressed by since a step, a whole turn in `PRECYEARS` orbital years,
  so the Sun's distance keeps the orbit's year while its declination gains a turn each period. The model writes the
  count's step into each restart of a run whose equinox regresses and reads it there, and a run from a state
  without a count states its step. The lab's writer sets the period from the world's
  `rotation.equinox_regression_days` through `switches.equinox`, and registry entry B45 warns where a world states
  a regression of under 100,000 days, a proposed threshold, and the run holds its equinox.
- **Effect.** With the orbit's eccentricity of 0.0167 the sunlight at the top of the air differs by 6.9% between
  perihelion and aphelion, a difference a held equinox leaves on one pole's summers. On the Open Moon, five model
  years with the equinox regressing from Terluna's count stood within the noise beside a run that held it: −0.006 K
  in the global surface temperature over years 2 to 5 against a year-to-year spread of 0.25 K, and −0.7% in the
  rain against 1% (`lab/validation/equinox_regression.json`). The poles' seasons, which the regression changes, are
  unread so far, and the five years span a quarter of one regression.
- **The Moon's period.** The Moon's file states 6,798.38 days, Terluna's value, which its design run took. It is
  the node's period against the moving equinox; PlaSim's sidereal year would call for the node's period against the
  stars, 6,793.48 days, with which the tilt's year comes to the eclipse year, 346.620 days, where the stated value
  gives 346.633 days. The difference, 0.26 days of the seasons' phase across a regression, was accepted on
  2026-11-30, so that the lab's Sun is the design run's.
- **Status.** Fixed in the lab's series, opt-in; the registry's threshold is a proposal.

### B46. PlaSim: the stratiform cloud's critical humidity laid on σ (L; open)

- **Earth form.** `rainini` sets the critical humidity of the stratiform cloud to max(0.85, σ, 1 − σ)
  (`rainmod.f90`, line 84 of the pinned source), above which `mkclouds` forms a cover of
  ((rh − rcrit)/(1 − rcrit))². The profile follows pressure as a share of the surface pressure. Near the ground it
  reads 0.92 to 0.99 across 50 to 650 m of Earth's air and across 0.3 to 4.3 km of the Open Moon's, where the four
  lowest layers of the fifteen-level set (σ 0.924 to 0.994) form stratiform cloud above 92% to 99% humidity alone.
- **Found** on 2026-12-02 in the lab's reading of the cloud's answer to the Betts–Miller parcel's mixing (`lab`
  635ea50 and 673aabc; `lab/design/gap_series.md`, sections 11 and 12).
- **Fix.** None adopted. `RCRIT` is a namelist array, whose lowest entry the lab's writer states through
  `switches.surface_cloud_rcrit`. The same rule at exp(−z / 8 km), z being the layer's height, gives the lunar low
  group 0.85 from σ 0.855 to 0.954, 0.857 at σ 0.977 and 0.961 at σ 0.994.
- **Effect.** With the profile by height the lunar run with an undiluted parcel held a cover of 0.036 below 4.3 km
  against 0.020, most of the gain over the sea, absorbed 1.40 W/m² less sunlight (3.7 yearly spreads) and was 0.38 K
  colder over years 6 to 10 of ten (`lab/validation/cloud_threshold_and_levels.json`). The cloud's answer to the
  parcel's mixing kept its sign and size, a cover lower by 0.043 under either profile. On Earth, Kuo's scheme on the
  Moon's fifteen levels under PlaSim's thresholds holds 294.33 K over years 21 to 30 of its thirty, 2.44 K above its
  ten-level state and 6.33 K above the observed surface, with a cover of 0.208 at σ ≥ 0.92 where the ten levels hold
  0.233 and a low group of 0.357 where they hold 0.296 (`lab/validation/earth_level_set_and_scheme.json`; one
  realization). The level set, these thresholds included, takes 0.29 of the 7.81 K by which the fifteen-level Earth
  under the undiluted Betts–Miller scheme exceeds the released configuration, and the scheme takes 0.71.
- **Status.** Open; PlaSim's values stay in the lunar runs (2026-12-02). Which profile a lunar column takes is
  undecided: CM1's five coupling boxes hold their lowest cloud at 5.3 km, on a 6 km grid that counts cloud only
  where a whole grid point holds it, and the rule's floor of 0.85 and its quadratic form stay PlaSim's. The
  thresholds' own part of the level set's 2.1 to 2.4 K on Earth is unmeasured (2026-12-03): Kuo's scheme on the
  fifteen levels with the profile by height is untried.

### B47. PlaSim, the Earth control: one layer for the low cloud on the released ten levels (L; open)

- **Earth form.** The released ten levels hold one full level, σ 0.924, between those at σ 0.823 and 0.983, so the
  low cloud of the Earth control forms in a single layer.
- **Found** on 2026-12-02 (`lab` 673aabc; `lab/design/gap_series.md`, section 12).
- **Fix.** None adopted. The lab's writer generates level sets (`levels`, `python/climate/gcm/levels.py`), and the
  Earth control keeps the released ten.
- **Effect.** On the ten levels the simplified Betts–Miller scheme's mixing at 2.1 per e-folding on four steps
  raised the low cover by 0.073, at σ 0.924, and cooled the corrected control by 6.0 K over years 6 to 10, under
  9.3 W/m² less absorbed sunlight. On the Moon's fifteen σ levels the same setting raised the low cover by 0.046,
  across σ 0.82 to 0.89, and cooled the control by 1.9 K, under 0.9 W/m² less absorbed sunlight
  (`lab/validation/cloud_threshold_and_levels.json`). Continued to year 30, the fifteen-level pair differs by 0.54 K
  over years 21 to 30 (299.69 K undiluted, settled; 299.15 K with the mixing, still warming by 0.04 K a year), which
  is 0.09 of the ten-level cooling, so by rules fixed beforehand that cooling belongs mostly to the level set, a
  provisional verdict while the mixing run drifts (`lab/validation/earth_fifteen_levels_settled.json`). The low
  cover still rises with the mixing, by 0.035, while the middle and high covers fall by 0.055 and 0.021 and the
  mixing run absorbs 2.7 W/m² more sunlight. The sign of the low cloud's answer therefore holds on both level sets,
  and the size of the cooling follows the level set. The plan's gate read the mixing on the ten-level control
  (`lab/design/gap_series.md`, sections 8 and 9), so the size of the cooling it weighed is the ten levels' own.
  The ten-level undiluted run, continued to year 30, holds 297.58 K over years 21 to 30 while it still warms by
  0.04 K a year, so the mixing's cooling on ten levels is 7.3 K and the fifteen-level pair keeps 0.07 of it, in the
  row "mostly" as before (`lab/validation/earth_level_set_and_scheme.json`). Kuo's scheme on the fifteen levels
  settles at 294.33 K, and the two-by-two table of Kuo's scheme and the undiluted Betts–Miller scheme on both level
  sets gives the scheme 0.71 and the level set 0.29 of the fifteen-level Earth's 7.81 K, the two adding to within
  0.33 K, a provisional verdict while the ten-level undiluted run drifts. The undiluted scheme warms Earth by 5.7 K
  on ten levels and by 5.4 K on fifteen; with the mixing the run stands 1.6 K below Kuo's on ten levels and 4.8 K
  above it on fifteen, so the Betts–Miller scheme's agreement with the Earth control on ten levels rests on this
  single layer's answer to the mixing.
- **Status.** Open. The settled reading of the fifteen-level pair is in (2026-12-02; `lab/design/gap_series.md`,
  section 12). Both of its runs hold a climate nearly free of sea ice, 11 K above the observed surface and 8 to 9 K
  above the settled ten-level runs, so the Moon's fifteen levels serve poorly as an Earth control and the reading
  joins the layers under the cloud with that warmer base climate. The ten-level undiluted run now holds thirty
  years and still drifts, and Kuo's scheme on the fifteen levels stands 6.3 K above the observed surface
  (2026-12-03; `lab/design/gap_series.md`, section 12); a level set made for Earth's own scale height is untried.

### B48. PlaSim's cloud rule under the simplified Betts–Miller scheme: the reference humidity against the stratiform threshold (L; open)

- **Earth form.** `mksbm` relaxes each layer of a convecting column, the lowest level included, toward `RH_BM` of
  saturation at the parcel's temperature, and `mkclouds` forms stratiform cover from a humidity above `rcrit`, 0.85
  or more. The cloud of a convecting column therefore follows the gap between two Earth values, the reference
  humidity (B42) and the critical humidity (B46): at `RH_BM` 0.7 the column stays under the threshold, and at 0.83
  it stands at or above it. Frierson wrote the scheme for an idealized model [lit, to verify: Frierson 2007], and
  its pairing with PlaSim's cloud rule is the lab's. The code leaves no cloud term out: `mksbm` sets every input of
  `mkclouds` that `kuo` sets.
- **Found** on 2026-12-03 (`lab` ca6c3ed; `lab/design/gap_series.md`, section 16;
  `lab/validation/earth_bm_cloud_loss.json`).
- **Fix.** None adopted. `RH_BM` is a namelist entry, and it is being fitted on Earth (the author's decision of
  2026-12-03): four runs on the ten levels at 0.74 and 0.78, each with the undiluted parcel and with the mixing at
  2.1 per e-folding. A fitted value is a calibration on Earth; the other reading of the same result, the reference
  humidity at the 0.83 that ERA5's raining layer holds with the cloud rule's threshold corrected, is untried.
- **Effect.** On the released ten levels the corrected Earth control settles at 291.88 K under Kuo's scheme, at
  297.58 K, still warming by 0.038 K a year, under the undiluted Betts–Miller scheme at `RH_BM` 0.7, and at 282.32 K
  at 0.83, against an observed 288.0 K; the cloud's shortwave effect reads −49.52, −43.54 and −63.61 W/m², and the
  loss at 0.7 lies between 30° S and 30° N, where the scheme's raining columns reach `rcrit` on 1 to 13% of their
  days and Kuo's on 22 to 78%. Across the two runs 0.13 of reference humidity moves the settled surface by 15.3 K.
  Each run is one realization.
- **Status.** Open. The same two values would set the cloud of a column that convects under lunar gravity, so the
  Open Moon's design run waits on the fit and on its check with the mixing on; the ten levels' single low layer
  (B47) answers the mixing too strongly, and a pass there needs confirming on a level set with more low layers.

### B49. PlaSim: the ice's thickness built from its cover with Earth's hemispheres and months (L; open)

- **Earth form.** Where a run's folder holds no thickness file, `make_ice_thickness` (`icemod.f90`, lines 1891 to
  1942 of the pinned source) builds the monthly thickness from the monthly cover, after the CCM3 report its comment
  cites. In the rows north of the equator a cover between 0.1 and 0.9 maps linearly onto 0.25 to 3.0 m, which a
  factor for each calendar month then scales, from 0.876 in November to 1.175 in June. In the southern rows the
  thickness is 0.5 m from a cover of 0.25 and, below that cover, 0.25 m plus the cover's own fraction, a sum of
  metres and a fraction. The routine tells the hemispheres apart by the row's index and the months by the cover
  file's fourteen fields.
- **Found** on 2026-12-03 while the runs under a prescribed sea were sized (`lab` 2d83d1c;
  `lab/design/gap_series.md`, section 18; `lab/validation/fixed_sea_sizing.json`), and read again in the pinned
  source for this entry.
- **Fix.** None. The registry of Earth assumptions holds no entry, and the lab's writer has no setting for a
  prescribed sea (`NOCEAN = 0`, `NICE = 0`); the entry belongs with that setting, once the writer gains it.
- **Effect.** Under `NICE = 0` the model sets the ice's thickness to these fields at each step (section 18), so
  the nine fixed-sea Earth runs of section 19 took their ice's thickness from the routine; what that thickness put
  into their readings is unread. A world whose hemispheres, months or ice differ from Earth's would receive
  Earth's thickness for its cover.
- **Status.** Open.

### B50. PlaSim on Earth: the clear sky's outgoing infrared under an observed sea (L; open)

- **Defect.** With the sea surface temperature and the sea ice held at the control's climatology files (ten levels,
  T21, 400 ppm of CO2, `NLWCORR = 0`), the model's clear sky sends 253.1 to 255.0 W/m² of infrared to space across
  nine runs, against 268.1 W/m² in CERES EBAF Ed4.0 for July 2005 to June 2015 (Loeb et al. 2018, Table 5), whose
  cloud-free scenes read 1.25 W/m² above a value taken in every column. The all-sky outgoing infrared stands at
  228.8 to 234.5 W/m² against 240.1.
- **Found** on 2026-12-03 in the nine fixed-sea Earth runs (`lab` 42565d6; `lab/design/gap_series.md`, section 19;
  `lab/validation/earth_fixed_sea.json`) and divided the same day against the correlated-k model on the Kuo run's
  own columns (`lab` bb88ddb; section 20; `lab/validation/earth_clear_sky_infrared.json`).
- **Cause, divided in part.** Of the 13.4 W/m² against the every-column value, the longwave scheme holds 2.2 to
  3.3 W/m² at the top (B18) and the model's state 10.0 to 11.2 W/m², the range following the lay-out of the humidity
  inside each reference layer; a Betts–Miller run reads 2.0 and 11.0 W/m². Inside the state's share the one step a
  day of the clear-sky records (C29) holds −0.55 W/m², the vapour column's excess of 2.1 kg/m² −1.54 W/m², the single
  layer above σ 0.076 −2.15 W/m², and the methane and nitrous oxide that both codes lack +4.88 W/m². The 10.6 to
  11.8 W/m² that remain belong to the model's temperature, to the distribution of its vapour and to both sides'
  own errors, undivided: no observed profile has stood beside the model's. Two candidates were named: the vapour
  of the layers above σ 0.4, which the model holds up to saturation over liquid (B20), still unread, and the upper
  air as it forms under the scheme's misplaced cooling (B18), tested on 5 December.
- **Effect.** Under Kuo's scheme the fixed sea takes 7.0 W/m² of the globe against an observed 0.71, the likely
  reason the slab control settles 3.9 K above the observed surface [int]. A reference humidity fitted to the sea's
  balance (B48) closes it with cloud that reflects 15 to 16 W/m² more sunlight than CERES's, so a convection
  setting fitted on Earth offsets this deficit.
- **The misplaced cooling tested** (2026-12-05; `lab/design/gap_series.md`, section 21;
  `lab/validation/earth_longwave_fit.json`). One fixed-sea Kuo run under a correction fitted on Earth (B18) sends
  255.6 W/m² to space under clear sky, 2.1 W/m² more, and the reference on its columns reads 1.0 to 1.4 W/m² more
  than on the uncorrected run's: the state's share stands at 8.6 to 10.1 W/m² where it stood at 10.0 to 11.1 W/m²
  on the same records, unmoved by the rules' 2.5 W/m² and provisional, since the table leaves 2.7 W/m² at the top of
  the corrected state. The misplaced cooling therefore holds about a tenth of the state's share. The upper air's
  vapour falls by a quarter to two thirds in the same run while its temperature falls 7 to 10 K, so the vapour
  aloft (B20) stays unseparated from the temperature. Under the corrected cooling the cloud's two effects stand 0.1
  and 3.3 W/m² from CERES's by the records (C29), the cloud's offset of the clear sky's excess falls from 14.3 to
  3.2 W/m², and the fixed sea takes 16.7 W/m²; a reference humidity fitted to the sea's balance (B48) under the
  uncorrected scheme stands for that scheme alone.
- **Fix.** None. Proposed, at the author's word: a reanalysis's zonal means of temperature and humidity passed
  through the same reference, which would divide the state's share between temperature and vapour and test the
  reference against the observed sky.
- **Status.** Open. Each run is one realization at T21 on the ten levels, and the reference is a calculation: on
  six columns it stands within 1.24 W/m² of its line-by-line model at the top.

### B51. PlaSim under a star file: snow-free land at one albedo in each band, Earth's map unused (L; open)

- **Defect.** Under a star file ExoPlaSim's shortwave reads two band albedos, below and above 0.75 µm, which over
  snow-free land are the fields of codes 175 and 176 (`radmod.f90`, 848–851 and 2046–2071; `landmod.f90`,
  306–325). A run the lab writes fills both from `DGROUNDALB`, so the Open Moon's land reflects the scenario's 0.2
  in both bands, a stated placeholder, and the Earth control's land the built-in ground's 0.203 everywhere: its
  diagnostic output reads Earth's albedo map (code 174), fills the two band fields internally, and the shortwave
  leaves the map unused.
- **Found** on 2026-12-06 by reading the pinned source and two runs' diagnostic output in the scoping study of a
  land albedo map (`lab/design/land_albedo.md`, section 2).
- **Effect.** On the Earth control, whose calibrations were fitted on the state this land produced, a probe run
  read the effect (below): the global means move little and the land's bands of latitude by several W/m² with
  opposite signs. On the Open Moon, by arithmetic on the confirming run's years 5 and 6 with no run made, each
  0.01 of land albedo is worth 0.30 to 0.46 W/m² of absorbed sunlight and 0.16 to 0.24 K, and class albedos from
  one published table put the land's mean between 0.13 and 0.24, so the settled surface stands between 1.6 K
  warmer and 0.9 K cooler than under 0.2.
- **State.** Open. A map enters as surface fields of codes 175 and 176 with a tool for restart files; a bracket of
  three runs at the shield's full light comes first, in the design configuration (`PLAN.md` on main). The Earth
  control keeps its uniform land (the author's decision of 6 December 2026, on the probe below), so its
  calibrations keep the state they were fitted on.
- **Probe** of 2026-12-06 (`lab/design/gap_series.md`, section 30; `lab/validation/earth_land_probe.json`, under rules
  committed first). One fixed-sea Kuo run of the Earth control ran fifteen model years with the model's own map of
  code 174 written into both band fields as fourteen monthly records, and was read over years 6 to 15 beside its twin
  under the uniform 0.203. The model read both files at its cold start, and the land outside the glaciers then holds
  0.170 in each band, darker over 84% of its area and brighter over the deserts between the equator and 30° N (0.37 to
  0.43). By the criterion fixed beforehand little moves: the globe absorbs 0.62 W/m² more sunlight and holds 0.32 W/m²
  more net flux at the top, the land's mean surface stands 0.02 K lower and the land's rain 1.7% higher, and no mark
  against measurement changes its band. Under those means the land's bands move with opposite signs: south of the
  equator the land absorbs 6.0 to 7.4 W/m² more and takes 11% more rain, and between the equator and 30° N it absorbs
  4.6 W/m² less, loses 0.038 of cloud cover and stands 0.67 K colder. The evidence is one run of one model at T21 on
  ten levels with the sea held, beside one twin, and the map is the model's own broadband field in both bands, which
  leaves the bands' difference unread. The control keeps its uniform land (decided 6 December 2026).

## (c) Defects in Terluna's own work

### C1. GCM runner: the solar spectrum's tail (R; evidence V)

- **Defect.** The TSIS-1 spectrum ends at 2.73 µm. The runner extended it to 100 µm at its last value, which invented
  an infrared tail.
- **Found** on 2026-09-25, within the first ten model years of run A, which warmed past 320 K with planetary albedo
  0.14 (d73482c).
  - V: `gcm-runs/A_invalid_ir_tail/model/MOST_DIAG.00000` reports 0.1398 of the sunlight below 0.75 µm, against
    0.5021 after the fix.
  - V: that run reached 322.5 K at year 9.
- **Fix.** The spectrum continues as the Sun's 5772 K blackbody (`filtered_spectrum`, `exoplasim_run.py:954`). The
  runner stops if the model's band split falls outside 0.3–0.7 (`:1318`). Tested in `test_exoplasim_run.py:172`.
- **Effect.** The ten invalid years were set aside (`A_invalid_ir_tail`) and run A restarted. No reported result uses
  them.

### C2. CM1–GCM radiation check: missing sunlight booked as reflection (R)

- **Defect.** On 2026-09-29 (36e29c4), the crossing check computed the GCM's reflected sunlight from CM1's arriving
  sunlight (373.5 W/m² over the lunar day). The GCM's own arriving sunlight was about 12% smaller because of A1 and
  A2. The check recorded that the GCM reflects 131 W/m² against line-by-line's 96.
- **Found** the same day (be50d8b) by rerunning with the GCM's own arriving sunlight.
- **Fix.** `arriving = (rst − rsut)` (`climate/crm/radiation_check.py:158`).
- **Corrected result.** The GCM reflects the right share. Its air took 23% against 31% (26 W/m² too little) and its
  ground 51% against 43%. That led to B17.

### C3. Twilight ledger: channel errors (R)

- **First defect.** The sky model's 114 production channels average optical depth over windows and opaque lines.
  With the Sun overhead they absorbed 104.5 W/m² above 500 nm against the fine grid's 66.2, 58% too much. This had
  made PlaSim look 8.7 W/m² short of its calibration (2ac4359; `climate/gcm/README.md:987-991`).
- **Second defect.** The ledger's first channels were bisected on the whole column only. They mixed line cores that
  go dark high up with wings that absorb low down. Above 1,250 nm, with the Sun overhead, they put 19.0 W/m² at
  66–85 km against the fine grid's 10.7, and 27.7 against 35.1 at 35–49 km (`README:993-998`).
- **Found** on 2026-10-14. The first defect was found by the ledger itself (2ac4359), the second by a test of the
  beam's loss above every layer (55e5020).
- **Fix.** 10,697 channels that keep the absorbed energy within 1% and the beam's loss above every layer. The rebuilt
  product agrees with the fine grid within 0.9 W/m² per layer.
- **Effect.**
  - The two 20-year GCM tests (`A28_dim5_moon_geometry`, `A28_dim5_moon_geometry_gases`) ran with the first terms
    and were not rerun. The design case `A28_corrected_970` and later runs use the corrected ledger.
  - The 45° twilight rings on the first terms (`ring_45{n,s}_lsw_twilight`) were paused at day 9 and superseded
    (`climate/crm/README.md:356-360`).
- **Remains (V).** `climate/results/gcm/twilight.json` records `channels.orders_converged: false`: the solve's
  scattering orders did not converge in every batch. The README does not mention it, and its effect is not
  quantified.

### C4. CM1 set-up: the sounding above the GCM's top (R; scope V)

- **Defect.** Above the GCM's top level (130 km), the starting sounding and the nudging reference kept the top's vapour
  while the temperature kept falling. The ring's 140–150 km began 6–15 times saturated over ice. Ice formed within
  three days and stayed at 1.1 g/m² above 107 km in every column through both lunar days
  (`climate/crm/README.md:1197-1209`).
- **Found** on 2026-10-17 (9e30a1f) while selecting cloud-free columns for the radiation check.
- **Fix.** `held_share_above` (`climate/crm/cm1_run.py:2405-2422`, used at `:2487`) keeps the top level's share of ice
  saturation above it. It applies to cases set up from 2026-10-17 and has no switch. Tested in
  `test_cm1_run.py:791`.
- **Effect.** The radiation check took only columns cloud-free below 25 km. The ice's radiative effect on the rings
  is not quantified.
- **Remains (V).** The constant-vapour construction dates from the first CM1 commit (`qv_at` in `cm1_run.py` at
  16319e1, line 532). Every case set up before 2026-10-17 used it. The record documents the supersaturation only for
  the 45° N rings; other cases were not checked.

### C5. CM1 terrain build: `box_highland`'s corner-column forcing (R)

- **Defect.** The first terrain build placed the held upper air, the day–night forcing and the vertical wind by the
  levels of the box's first column, a corner at 2.9 km. So the air was held from 5.3 km above every column's ground,
  and the ring's forcing in its lowest 2.9 km went unused (`climate/crm/README.md:1248-1258`).
- **Found** on 2026-10-02 while writing up the run (017a2cf).
- **Fix.** The terrain build was rewritten in place (80516a5): `TERRAIN_NUDGE`, `ADVECTION_COLUMNS` and `W3_BLOCK`
  (`cm1_run.py:384, 495, 559`), with `var13` 3. There is no switch, so the first run cannot be rebuilt from 186b294.
- **Verified.** The rerun's inputs are byte-identical to the first run's, and the model prints where each forcing
  lands (`README:1338-1350`).
- **Effect** (`README:1360-1380`):
  - air at 2 m within 0.4 °C of the first run's;
  - low ground more humid;
  - comfortable hours below 1 km 134 → 82;
  - the box's total 192 → 183 per lunar day.

### C6. CM1 box: the first day–night forcing (R; run folder V)

- **Defect.** `box_0e`'s first prescribed forcing carried only the advection along the rings. That run rained in the
  mornings, stayed clear and hot in the afternoons, and was stopped at day 47 (`climate/crm/README.md:830-832`).
- **Fix.** The forcing also carries the lifting and sinking of the rings' longest waves (1679fd2, 2026-09-28). The
  stopped run is `crm-runs/box_0e_sideways_only`, 47 segments (V).

### C7. CM1 land: the 0.05 wetness floor (R)

- **Defect.** Each land column takes the nearest of the land-use wetness classes, and the driest class was 0.05. The
  corrected GCM's ground poleward of 45° is drier almost everywhere (median 0.005–0.013), so there the rings' land
  evaporated 0.3–0.5 mm/day against the GCM's 0.1–0.2 (`climate/crm/README.md:742-756`).
- **Found** on 2026-09-30 (095e0c5).
- **Fix.** Classes 0.003, 0.01 and 0.02 in land-use rows 31–33 (3527328; `WETNESS_CLASSES`, `cm1_run.py:1270`). This
  applies to new cases. The three flat rings ran with the floor and were not rerun.

### C8. CM1 builds: `moon_omp` never rebuilt at `-O3`; mixed-build twilight pair (S; verified V)

- **Defect.** On 2026-09-30 (27cde9a) every OpenMP build was moved to `-O3 -march=native` (`OMP_DEFAULT`,
  `cm1_run.py:981`). The record says "every OpenMP build now compiles at `-O3 -march=native`"
  (`climate/crm/README.md:76-78`).
- **Evidence (V).**
  - `moon_omp` was not rebuilt. Its build record has no `optimization` key, its Makefile has `-O2`
    (`cm1/build/moon_omp/src/Makefile:81`), and its executable `e7b9a4a0706891b7` dates from 2026-09-28 09:38.
  - `climate/results/crm/build_check_ring_equator.json` lists `moon_omp` as `-O2`, `e7b9a4a0706891b7`.
  - The 45° N control `ring_45n_corrected` ran all 59 segments on `e7b9a4a0706891b7` (`-O2`), from 2026-10-15 04:39
    to 11:19.
  - Its twilight twin `ring_45n_corrected_twilight` ran on `moon_omp_twilight`, `f51a3ffac2ca09bc`
    (`-O3 -march=native`, built 2026-10-14 12:53), from 2026-10-14 22:37 to 2026-10-15 04:04.
  - The two builds' patched sources differ only in `radiation_driver.F` (the twilight hook) and the Makefile
    (`cm1/build/*/build.json`, `patched`).
  - The record describes the control as "the same rings on the build without the twilight hook" (`README:374`).
- **Effect.**
  - The build check found that the flag change behaves like a last-bit nudge: 0.28–0.32 °C rms in 2-m air after one
    model day, domain means within 0.04 °C (`README:66-70`). On several threads even one executable does not always repeat (A6).
  - The pair's reported twilight effect is 0.013–0.021 K in land 2-m air composites (`README:389-392`). That cannot
    be separated from realization noise, which was not measured. `paper/notes/ideation.md` already carries the
    twilight's local effect as "below detection, with no figure claimed".
  - `ring_45n_corrected_sideways` ran on the same `e7b9a4a0706891b7` as its control, so that comparison is not
    mixed.
- **Remains.** Rerun the control on `moon_omp_twilight` with `var20` 0 (the hook is skipped below 0.5), or measure
  the composite noise floor with nudged twins. Rebuild `moon_omp` or record its flags.

### C9. WRF-ELEC graft: discharge once per step (R; run folders V)

- **Defect.** The first electrified build discharged once per 6-s step, after the step's charging and all its
  sedimentation. WRF-ELEC instead sub-steps the sedimentation and discharges after each sub-step
  (`climate/crm/README.md:1653-1657`).
- **Evidence.** At a step's first discharge the field stood a median 3.2× breakdown, and each discharge removed a
  median 150 C. The first-version runs are `crm-runs/supercell_elec_before_substeps` (`f42c6a76528ab154`) and
  `crm-runs/box_0e_elec_before_substeps` (`ffa3ae3afb406503`, 4 segments) (V).
- **Fix.** Sub-steps (`var5`; WRF-ELEC's 0.75 s by default, 6.8 s lunar), 13c839e, 2026-10-04.
- **Verified.** At a sub-step's first flash the field stands a median 1.20× breakdown with branched lightning. With
  cylinders it stands 1.15×, and a call removes a median 32 C (`README:1798-1812`).

### C10. WRF-ELEC graft: scaling uninitialised memory (R)

- **Defect.** The fall-speed scaling ran wherever graupel might be, including where the scheme had set no graupel
  exponent, so it multiplied by whatever value was left in memory (`climate/crm/README.md:1658-1660`).
- **Found** before the first commit of the build (6027230, 2026-10-04): results changed with the number of threads. A
  build that fills unset reals with signalling NaNs and stops at the first invalid operation located it (`:1663-1665`).
- **Fix.** The scaling acts only where the particle is present (`cm1_elec.py:437-473`; `test_cm1_elec.py:116`).
- **Effect.** No committed result used the faulty build.

### C11. WRF-ELEC graft: the OpenMP directive privatised `infdo` (R)

- **Defect.** The directive made private the fall-speed moments that the driver sets before the loop (`infdo`), so
  each thread's copy was unset (`climate/crm/README.md:1660-1662`).
- **Found** with C10 (6027230).
- **Fix.** `infdo` stays shared (`cm1_elec.py:285-287`). `test_cm1_elec.py:78` keeps every private variable of both
  directives from being set before its loop.
- **Verified.** Restarted at 30 minutes on 4 threads and on 2, the supercell repeats its output fields at 35 and 40
  minutes and its 41 flashes bit for bit (`README:1664-1667`).

### C12. WRF-ELEC graft: ventilation left at Earth speeds (R; run folder V)

- **Defect.** This is the project's side of B3: the lunar-gravity patch of 6027230 scaled the NSSL fall speeds but not
  the ventilation tied to them.
- **Found** on 2026-10-06 (1fa7f41) by a review of 6027230, 13c839e, 0b9507d and 62b4c1e.
- **Effect.** Every NSSL run before that date is affected: `box_0e_elec`, the fine box, and the cap, corona, ground,
  Takahashi, leakage and leader windows. The main run `box_0e_elec_corrected` was restarted from day 0. Its first
  attempt's days 0–7 are kept as `crm-runs/box_0e_elec_corrected_before_ventilation_fix`
  (`906d23664302f2f7`, 7 segments) (V).

### C13. WRF-ELEC graft: a lunar ground rule that could not strike (R)

- **Defect.** The lunar boxes first counted a channel within 5 km of the ground as a strike (`ground_m` 5000;
  13c839e). They kept WRF-ELEC's demand that the channel end in charge of the matching sign, which the lunar storms
  do not hold 5 km up. No lunar flash struck the ground in any run before 2026-10-05 (`climate/crm/README.md:1628-1638,
  2016-2030`).
- **Fix.** `ground_m` −1 (da3253f), then the leader crossing (B5).

### C14. WRF-ELEC graft: Earth benchmarks with ground strikes off (R)

- **Defect.** `lightmsz` applies WRF-ELEC's ground rule only for a ground height below zero. The Earth settings
  passed 0, which leaves only a channel reaching the two lowest levels (`climate/crm/README.md:1528-1531`).
- **Fix.** Default `ground_m` −1 (`cm1_elec.py:131`; 54ea2b2, 2026-10-05). Earth benchmark cases that ran before
  the change keep `ground_m` 0 pinned (ac55dc2).
- **Effect.** The supercell's 7,134 flashes were all in cloud. With the rule there were 7,321 in cloud and 85 negative
  ground strikes (1.1%), the first at 36.8 min.

### C15. Conductivity column: ion attachment (R)

This column is the input to leakage and to the screening layers (`atmosphere/electricity/`).

- **First defect.** The aerosol attachment coefficient lacked mobility scaling at every height. f197ee3 (2026-10-05)
  added it with humidity growth of the aerosol, giving 12% less conductivity at the ground and 22% less at 34 km.
- **Second defect.** That scaling is the continuum regime's, valid only for particles much larger than the ions'
  mean free path, but it was applied at all heights.
- **Status.** 48b9af3 (2026-10-06) records the transition correction only as a bracket: +5–12% at 34 km, +12–25% at
  50 km, +23–45% at 70 km and −1–3% at the ground. The continuum values are kept until stage 3, by the author's
  decision (`research/decisions.md:69`).

### C16. GCM runner: the yearly summary's output count (R)

The yearly summary refused years with other than 120 outputs, which would have failed the 6.5-hourly eddy run. It now
takes the run's own count (`exoplasim_run.py:1203-1213`; 710df23, 2026-10-17). No result was affected.

### C17. SWAN pilot: exception-marked bottom nodes (R)

A geographic smoke run exposed roundoff in interpolating exception-marked bottom nodes, which excluded some adjacent
water nodes. Those diagnostics were rejected. The accepted inputs use finite negative depths on dry ground, and the
reader checks every wet node's depth against the atlas (`climate/waves/audit.md:186-192`; f863b67, 2026-10-02).

### C18. Record errors corrected without code change (R; one V)

| Record | Error | Correction |
|---|---|---|
| d63ce22 runner docstring | Calendar described as a 357.5-day year | be50d8b: 360-day year (A3) |
| c3fa72c | Run A's cloud effect inferred as −4 W/m² | 071f5ce: −10.7 W/m², measured with the clear-sky diagnostic (`climate/gcm/README.md:340-342`) |
| Early GCM README | Column mass | 86bfb63: 7.3× Earth's at 1.2 atm |
| GCM heat tables | `maxt`/`mint` listed as air temperature; they are ground temperature | a394eca (`climate/gcm/README.md:503-508`) |
| 41db634 | Whole warm offset at 45° N credited to the missing sideways transport | a04224f: about a third |
| a5205d2, b5a797a, e09aa30 | Hail charging account, Takahashi share, leftover-charge figures, thunder levels | 0e9642f, 66a4e3b |
| `climate/gcm/README.md:152-155` | Resumed year's "restart and output were byte-identical" | V: restart identical; netCDF output identical in every variable but differs in 12 bytes of HDF5 object-header metadata (verification record) |

### C19. CM1 set-up: nudging from 8 km, and a forcing table that stops at 16 km (R)

- **Defect.** The rings and boxes held their air to the GCM's from 8 km, fully from 16 km (`nudge` in each case
  kind, `climate/crm/cm1_run.py:1100, 1112, 1116` at 186b294), and a box's day–night table reached 16 km (`top_m`,
  `:1285, 1334, 1354`), its layers interpolated in height. Lunar convection reaches 55–80 km, so the hold
  covers most of the convecting column.
- **Found** on 2026-10-21 by the water and heat budgets of Terluna's box over the Near-side Sea, set against the
  GCM's own budget at the site (`domain/climate` 13e7123).
- **Effect.** Over that box's second lunar day the nudging supplied 89 of the 107 W/m² its radiation removed,
  standing in for the deep convection that forms the GCM's rain at 18–72 km, and the box rained 0.06 mm/day against
  the GCM's 2.72. The table's stop left out the 35.5 W/m² the GCM's circulation takes from the air above 16 km, and
  its interpolation dried the column by 0.55 mm/day. How far the hold restrained the rings' convection is unmeasured.
- **Fix.** For Terluna's site boxes, `climate/crm/gcm_site.py` takes the GCM's own budget at the site, lays each GCM
  layer's tendency on CM1's levels with its total kept, applies it through the whole column, holds temperature and
  vapour to the GCM's only above the top of the GCM's convection, from its next level up at 93 km, and nudges the
  mean wind toward the GCM's by local time (2cc5179, 5a44e5e, 13e7123). The rings keep the earlier forcing until they are rerun.
  Terluna's later boxes relax the wind on its own 2 hours from the GCM's lowest level up and draw the GCM's air in
  where the mean wind converges (238638f, 3dd0c96, 191d967). The lab's forcing (`python/climate/crm/gcm_site.py`) and
  patch 09 of its CM1 series carry the same form, the base-state and geostrophic wind relaxed on the wind's time too
  (C25).

### C20. CM1 analyses: radiative tendencies read at constant pressure (R)

- **Defect.** Under `eqtset = 2`, CM1 stores its radiative heating at constant volume (`lwten = hr*cp/cvm`, `swten`
  alike, cp/cvm 1.38–1.39 in the lunar air) and hands RRTMG the ground's temperature for the air at the ground.
  Terluna's readers (`ring_radiation.py`, `rrtmg_edge.py` and `ring_heat_budget.py` in `climate/crm`) took the
  stored tendencies as rates at constant pressure and extrapolated the air at the ground from the two lowest layers.
- **Found** on 2026-10-20, when RRTMG run offline on the ring's columns failed to reproduce CM1's written cooling
  (Terluna `domain/atmosphere` fe49ad9).
- **Effect.** Radiation overstated by 38–40%: the extra cooling of 4.5, 8.5 and 10.2 W/m² against the correlated-k
  model on the 45° N ring (the paper's claim V08, and B22's former attribution) and a heat budget of the ring that
  counted radiation 40% too large. Read correctly, CM1's longwave comes within 0.013 K a day of the correlated-k
  model in every layer (0.2–1.3 W/m²), and the GCM's longwave over-cooling is worth about 2.7 K of the 3.7 K gap near
  the ground at 45° N, where the paper's first released draft gives 1.5 K.
- **Fix.** One module of conventions, `climate/crm/cm1_output.py`: a stored tendency times cvm/cp against another
  radiation code, times cv/cp in a budget beside CM1's other θ tendencies (fe49ad9).

### C21. PlaSim's twilight with the cloud-forcing diagnostic: the night's twilight counted twice (V; R; fixed in the lab's series)

- **Defect.** With PlaSim's cloud-forcing diagnostic on (`NDIAGCF` 1), `radstep` sets the shortwave fluxes to zero
  once (`radmod.f90` lines 994–995 of the pinned ExoPlaSim 3.4.2) and calls `swr` twice, first without cloud and then
  with it (lines 1021–1046). `swr` writes the fluxes only where the Sun stands above the horizon, while patch 07's
  `twilight_term`, called at the end of `swr`, adds the curved air's sunlight to `dswfl` and `dfd` wherever the solar
  elevation lies in its table, down to 40° below the horizon. Below the horizon the all-sky pass therefore keeps the
  clear pass's twilight and adds its own: under cover c the ground takes T(2 − c) of the clear twilight T where
  T(1 − c) was meant, and each layer its clear term beside its term in the clear share. The diagnostic's own clear-sky
  fluxes stay right.
- **Found** on 2026-11-08 in Terluna's work on the polar sunlight and recorded with its fix in `domain/climate`
  2762669e (`climate/gcm/README.md`, "Each sunlight pass from zero where the Sun is down"); the two halves checked
  here in the pinned source and in `models/exoplasim/patches/07-curved-air.patch`.
- **Effect.** Every run with the twilight and the diagnostic, which includes every curved-air run behind the paper:
  the curved-air and gas-band states, the corrected-curved-air state and its longwave test, and the refined-physics,
  turned and design states. Over the turned design case's years 10–49 the double count adds 2.70 W/m² at the top of
  the air in the global mean, 1.5% of the 178.2 W/m² absorbed, 1.36 W/m² of it at the ground, rising from 1.7 W/m² at
  the equator to 10.9 at 80° and 17.7 at 86°, 15–26% of the polar columns' sunlight, all of it on the night side. The
  search for the design temperature took it into the sunlight scale: without it the target takes about 0.938 in place
  of 0.924 at first order. The paper's first version measured the curved air's effect (−0.65 K) with the double count
  in the curved-air run alone, so that cooling is too small.
- **Fix.** `NTWLZERO` 1 (Terluna 2762669e): `swr` sets the three fluxes to zero where the Sun is down before
  `twilight_term` adds, so each pass starts there from zero; sunlit columns are unchanged bit for bit, 0 leaves the
  model as it was, and a test of a stand-in `swr` through `radstep`'s two passes finds T(2 − c) with the switch off
  and T(1 − c) with it on. Terluna's runner sets it for every run with the twilight.
- **Ported (2026-11-16).** Patch 16 of the lab's series carries Terluna's statements after patch 07, which stays as
  Terluna deployed it: `NTWLZERO`, 0 by default, which the lab's writer sets from `switches.twilight_counted_once`,
  on by default since 2026-11-16, since the double count lets a diagnostic change the run's state (`PLAN.md`,
  "Decisions"; `models/exoplasim/README.md`, "The twilight's clear share and its single count"). On Earth's control with the Open Moon's ledger over two days, a run with the diagnostic and
  `NTWLZERO` 1 ends in the state of the run without the diagnostic byte for byte, where patch 07's passes end it
  elsewhere (`lab/tests/test_builds.py`); compiled alone under a stand-in for `radstep`, patch 07's passes give a
  cloudless night column exactly twice one pass's twilight and the ground T(2 − c) under cover c, and with
  `NTWLZERO` 1 the two passes print every digit of one (`python/climate/tests/test_twilight_patches.py`). The
  lab's defaults, the twilight with the diagnostic, keep the double count until a study switches the fix on.

### C22. GCM and CM1 set-up: sunlight at the barycentre's distance (P; open)

- **Defect.** Terluna's set-up gives the GCM the orbit of the "Earth-Moon barycentre about the Sun: 1 AU,
  Earth-orbit eccentricity" (`climate/gcm/boundary.py` 197 on `domain/climate`), and CM1's cases take the GCM's
  sunlight (`var17`). The Moon's own orbit, which carries it 379,700 km sunward of the barycentre at new Moon and as
  far beyond it at full Moon, is left out.
- **Arithmetic (P).** The sunlight swings ±0.51% through the month, ±5.9 W/m² of the design case's 1,159 W/m², in
  step with the lunar day: the near side's noon falls at full Moon and the far side's at new Moon, so the far side's
  noon receives 1.0% more sunlight than the near side's in every lunar day.
- **Effect.** Unmeasured: a steady contrast of a hundredth in sunlight between the two faces.
- **Status.** Open. A cosine of the subsolar longitude on the solar constant adds the swing to each model.
  Earthshine and Earth's infrared at full Earth, about 0.07 W/m² each, stay out.
- **Checked on the paper's branch (2026-11-11).** `paper/tools/regime_calc.py` (`sunlight_monthly_swing`) gives 379,729 km,
  ±0.508%, ±5.88 W/m² and 1.02%. The paper first counted the omission among the adaptation's defects that remain in
  reported runs.
- **Classed as an idealisation (2026-11-11).** Terluna's set-up states the choice, so the omission is a known
  simplification of the scenario: by the author's decision the paper states it with the scenario, outside its count
  of defects, and the lab offers the swing as an option that a study switches on or off (`PLAN.md`, "Decisions").

### C23. CM1 forcing from the GCM: the humidity's fit undoes the filter of a true mean (L; fixed in the lab)

- **Defect.** Terluna's `climate/crm/gcm_site.py` (at `39c5ee04`, `undamped`) fits each field's means by local time
  and divides each daily harmonic by sin(x)/x, x = n w/2 for means over w degrees of hour angle, the damping a true
  mean over the interval gives it. Since 984606a5 the humidity's means are read by the rule of A10, the average of the
  humidity at an interval's two ends, which damps the n-th harmonic by cos(x).
- **Effect.** On Terluna's design years at the Near-side Sea, with w of 36°, the fit left the humidity's third daily
  harmonic at the ground at two thirds of its size and its fourth under half, and the storage by local time up to
  0.2 g/kg/day short where it swings 0.5–0.8 g/kg/day. Undone as cos(x), the box's moistening by local time moves by
  up to 8% of its largest value.
- **Fix and status.** The lab's `python/climate/crm/gcm_site.py` undoes cos(x) for means read by the rule, which
  agrees with a fit of the held records as snapshots at their intervals' starts within 0.02 g/kg/day (a single
  scratch calculation of 2026-11-16), and keeps Terluna's treatment as `humidity_filter = 'mean'` for comparison.
  Open in Terluna's boxes forced since 984606a5.

### C24. CM1 forcing from the GCM: specific humidity written as CM1's mixing ratio (L; fixed in the lab)

- **Defect.** CM1 holds vapour as a mixing ratio, kg per kg of dry air, and reads its sounding and nudging files in
  it; PlaSim writes specific humidity, kg per kg of moist air. Terluna's set-up (`climate/crm/gcm_site.py` and
  `cm1_run.py` at `39c5ee04`) wrote the GCM's specific humidity into the box's air, its nudging windows and its table
  of moistening as CM1's mixing ratio.
- **Effect.** At the ground over the Near-side Sea on the design years the box's air held 14.12 g/kg where the mixing
  ratio is 14.32, and its moistening ran 1.4% weak. The gap, q²/(1 − q), grows with the vapour.
- **Fix and status.** The lab converts the air's vapour to r = q/(1 − q) and the moistening by (1 + r), so that CM1's
  dry mass gains the vapour the GCM's layer gains (`reference_air` and `to_cm1`). Open in Terluna.

### C25. CM1 build: the wind's own nudging time leaves the pressure gradient's wind on the held air's (L; fixed in the lab)

- **Defect.** CM1's large-scale nudging of the wind acts in two places: `solve1.F` relaxes the domain-mean wind
  toward its target, and `solve3.F` relaxes the base-state wind (`u0`, `v0`), from which the large-scale pressure
  gradient follows under `lspgrad = 1`, and the geostrophic wind (`ug`, `vg`, under `lspgrad = 2`) toward the same
  target, both on `lsnudge_tau`. Terluna's `WIND_TAU_PATCH` (`climate/crm/cm1_run.py` at `39c5ee04`, from 238638f)
  gives `solve1.F` the wind's own time, `var10`, and leaves `solve3.F` on `lsnudge_tau`, so its site boxes, which take
  `lspgrad = 1` and the site's Coriolis parameter, pull their mean wind on 2 hours while the pressure gradient's wind
  follows on 3 days, and the Coriolis force acts on the difference.
- **Effect,** by estimate. On the sea box's windows over its second lunar day (the lab's forcing of Terluna's design
  years at the Near-side Sea, 350 m), a base-state wind relaxed on 3 days lags its target by 1.46 m/s on average and
  3.8 m/s at most. In balance with a 2-hour pull, a lag Δ turns the mean wind off its target by f τ Δ/(1 + f²τ²)^½,
  which at the site's f of −4.6 × 10⁻⁷ s⁻¹ comes to 0.005 m/s on average, a third of a percent of the lag: negligible
  in Terluna's boxes. At Earth's 45°, f = 1.03 × 10⁻⁴ s⁻¹, the same lag would hold the wind 0.87 m/s off a target
  averaging 2.4 m/s. Relaxed on 2 hours, the base-state wind lags by 0.07 m/s on average.
- **Fix and status.** Patch 09 of the lab's CM1 series relaxes the base-state and geostrophic wind on
  `wind_nudge_tau` when it is positive, at every level, since the large-scale pressure gradient below the GCM's lowest
  level is that level's (`models/cm1/README.md`, "The wind's own nudging and the inflow"). Open in Terluna, where the
  Moon's slow rotation makes it negligible.

### C26. CM1 build: the damped gravity wave's record, its base after a restart and its silent state (L; fixed in the lab)

- **Defects.** Terluna's `DGW_PATCHES` (`climate/crm/cm1_run.py` at `29af5c16`, from c3898a7c) write the wave's
  means over each interval of the domain diagnostics at the first step whose start lies past the interval's end, so
  each run segment, which stops at an interval's end, loses its last interval, and the others close a step after the
  domain diagnostics, the table's heating of that step falling into the next interval. The base's mean depth comes from
  `turb.F` as the surface layer runs, which a restarted run skips at its first step, so each segment's first step takes
  the base at its floor and the restarted run parts from the run it continues. The wave runs only with the inflow,
  lsnudge's θ and vapour and moisture, and otherwise leaves the imposed wind in place unannounced. And the base
  averages one process's columns, so the wave serves OpenMP builds alone.
- **Effect.** Terluna recorded the lost interval, 1 in 8 with one-day segments and 3-hour intervals, and its budget
  estimated each from its neighbours, which moves the boxes' own moisture import by at most 0.05 mm/day
  (3d42c797). At sea the first step of each segment set the base at 316 m where the boundary layer stood 1.3–4.5 km
  deep, unmeasured in its effect.
- **Fix and status.** Patch 10 of the lab's CM1 series writes every interval at the step that ends it and the run's
  last at its last step, with each interval's start; reads the base from the depths a restart file keeps, summed over
  every rank, just before `solve1`; runs the wave with the inflow on or off; and stops on settings it cannot take
  (`models/cm1/README.md`, "The box's own large-scale vertical wind"). A restarted wave box in the lab's scratch runs
  returned the outputs, restart files and record of the box run whole, byte for byte. Open in Terluna.

### C27. Array core: the retained modes cut inside a degenerate pair (L; open)

- **Defect.** `model_from_support` (Terluna's `engineering/array_flexible.py` at `0800daaf`, `_elastic_modes`) keeps
  the lowest `retained_modes` elastic modes by count. The scalloped square tile is unchanged by a quarter turn, so many
  of its squared frequencies come in equal pairs, and where the count ends inside a pair the product keeps one vector
  of a two-dimensional eigenspace, the one the eigensolver returns. On the 12-division mesh of Terluna's benchmark the
  cuts at 20 and 40 modes fall inside pairs, at relative gaps of 2.0 × 10⁻¹⁴ and 1.7 × 10⁻¹⁵, and the cuts at 6, 12
  and 80 modes in gaps of 8.5%, 12% and 0.34%.
- **Effect.** The truncated product, and every result on it, depends on the linear-algebra build. With NumPy 2.5.3
  and SciPy 1.18.1 the lab's rebuild kept other vectors than Terluna's build (NumPy 2.3.3, SciPy 1.16.2), the sine of
  the largest principal angle between the two retained spaces 0.26 and 0.95. The benchmark's terminal probes moved by
  12.4 and 17.4 µm and its largest sampled slopes by 0.028% and 0.11%, and the 40-mode error against the complete
  basis came out 3.444 mm against the record's 3.461 mm; every verdict of the record's probe criterion held
  (`lab/validation/flexible_benchmark.json`). Run on Terluna's own products, both cases reproduce the record to the
  bit.
- **Fix and status.** Proposed: keep whole clusters, extending or trimming the count to a gap above a stated relative
  size, or refuse a count inside a cluster. Unfixed in the port (step 1 of `lab/design/array.md` logs faults and fixes
  none), and open in Terluna.

### C28. Annulus films: the 0.1–2,500 nm shares stop short of their last sample (L; open)

- **Defect.** `weighted` and `power` in Terluna's `protection/spectra/annulus_film.py` (at `0800daaf`) select the
  samples with lo ≤ w < hi, half-open bands that keep adjacent bands apart. `evaluate` calls them for the film's
  broadband shares (`bolometric`, 0.1–2,500 nm) up to the grid's last sample at 2,500 nm, which the selection drops,
  so each broadband integral ends at 2,499.5 nm.
- **Effect.** The annulus film's absorptance in `annulus_film.json`, 0.0302460, stands 5.5 × 10⁻⁷ above glow's
  integral of the same film over the same spectrum through 2,500 nm (`glow.json`, `within_0p1_2500_nm`, 0.0302455),
  2 × 10⁻⁵ of itself; the dropped half-nanometre carries 1.9 × 10⁻⁵ of the sunlight to 2,500 nm, which for a film that
  absorbs nothing there raises the absorptance by 5.9 × 10⁻⁷ (an estimate from the TSIS-1 spectrum). The film
  coefficients read by `protection/spectra/film_optics.py` carry it.
- **Fix and status.** Proposed: close the last band at its upper end. Unfixed in the port, and open in Terluna.

### C29. GCM cloud readings: the cloud's shortwave effect from clear-sky records of one instant a day (L; open)

- **Defect.** PlaSim sets its clear-sky fluxes (codes 101 to 107, `dclforc`) in `radmod.f90`, lines 1030 to 1065 of
  the pinned source, and `outmod.f90` writes them with no accumulation, as the values at the output step, whereas
  the all-sky fluxes (codes 176 to 179 and 203 to 205) are means over the output interval. The lab's cloud readings
  since section 11 of the gap series form the cloud's shortwave effect as code 178 less code 103. With one record a
  day on Earth the clear-sky record holds one instant, whose lit half is centred near 180° E, over the Pacific,
  where land holds 0.144 of the sunlight against 0.277 of the day's mean; that half moves west by 1.24° of
  longitude a year.
- **Found** on 2026-12-03 in the reading of the nine fixed-sea Earth runs (`lab` 42565d6;
  `lab/design/gap_series.md`, section 19; `lab/validation/earth_fixed_sea.json`, `clear_sky_years_6_to_15`); the
  two source passages were read again for this entry.
- **Effect.** In those runs the records' clear sky reflects 47.6 W/m² where an estimate of the day's mean holds
  51.9 W/m², so the shortwave effect reads 4.2 to 4.3 W/m² too strong, more than the gate's band of 3.0 W/m², and
  trends by +0.07 to +0.15 W/m² a year as the lit half moves. Sections 11, 16 and 17 share the definition: their
  differences between runs of the same years hold, and their distances from CERES's −45.8 W/m² carry the bias. The
  estimate takes each kind of surface as alike along a latitude row, and the lunar readings' case is unread. In
  the clear sky's outgoing infrared (code 104) the one step a day holds −0.45 W/m² in the global mean, −1.55 W/m²
  over land and −13.0 to +7.5 W/m² by column (section 20).
- **Fix and status.** Proposed: accumulate the clear-sky fluxes over the output interval, by a patch of a few
  lines, or read a year written every hour. Unfixed; open.

### C30. The lab's reader of a run's state: a mean record's own humidity taken for the renewal before its step (L; fixed in the lab)

- **Defect.** `nearest_renewal` in `python/climate/gcm/longwave_state.py` finds the renewal of the held humidity (A10)
  nearest a mean record's last step, to which the record's clear-sky codes belong, and `record_states` reads the
  humidity where the function places it. For a renewal after the step the function named the record after; for a
  renewal before the step it named the record itself, as though a record held the field of its last renewal. PlaSim
  adds the held field to the output's sum at every step. `gridpointd` recomputes `sqout` where the model's own step
  count divides by `nafter`, which low-I/O output sets to `NSTPW` (`plasim.f90` lines 3218 and 1356 of the pinned
  source); `outaccu` adds it after the step's physics (`outmod.f90` 2556); `outsp` writes the sum over `naccuout`
  ahead of its own step's `outaccu` (`plasim.f90` 635 to 658; `outmod.f90` 373); and `outreset` follows that step
  (`plasim.f90` 696). A record therefore holds the NSTPW − 1 steps before its header step. Where a record's step lies
  `a` steps past a renewal, the record holds that renewal's field at `a` of those steps and the renewal before it at
  the other NSTPW − 1 − `a`, and the record after holds it at NSTPW − 1 − `a` steps and the next renewal's at its last
  `a`. The field renewed nearest a record's step thus stands in the record after on either side of the step, and the
  reader's branch for a renewal before the step took a record that holds it at `a` steps alone.
- **Found** on 2026-12-10 in the reading of the clear sky's response on the Open Moon runs' own columns
  (`lab-clear-sky-response` f7e99f8; `lab/design/gap_series.md`, section 36; `lab/validation/clear_sky_response.json`,
  `closure`). Those runs' yearly segments start 4 steps past a multiple of 143, so a renewal falls 3 steps before each
  record's last step, the record holds it at 3 of its 142 steps and the record after at 139. The four source passages
  were read in the pinned archive for this entry, on the same day; the lab's patches leave them as they are.
- **Evidence.** The pairing is fixed by the closure of an off-line copy of `lwr` against the runs' own clear-sky
  outgoing infrared (code 104), over every column of a year's records. With each record's own field the copy stood
  +0.61 and +0.65 W/m² off in years 1 and 10 of `nofactors_dyn`, against the reading's bound of 0.3 W/m², and 0.60 to
  0.70 W/m² off in each of the forty years of the four runs read, with 10.6 to 11.2 W/m² root mean square by column.
  The whole offset lay in each year's first record, +86.3 and +73.1 W/m², whose humidity holds 6.2 kg/m² of vapour
  beside the 295.2 kg/m² of code 230, 3 parts in 142 (the share that A10 records for Terluna's runs), while the later
  records averaged −0.12 and +0.04 W/m². With the field of the record after the copy stands −0.06 and −0.06 W/m² off
  in those two years (1.76 and 1.72 W/m² root mean square), and between −0.09 and −0.04 W/m² in each of the forty
  years. The fixed reader returns those figures on the stored output with `within = 3`: −0.065 and −0.061 W/m² over
  119 records a year of `nofactors_dyn`, −0.061 and −0.044 W/m² for `fixed`, and −0.07 to +0.03 W/m² in the four first
  records.
- **Effect.** One reading took the faulty branch: the first form of section 36's states, read with `within = 3`, which
  that section sets aside for the record after. In the lab's code `record_states` is called by the fit tool alone
  (`python -m climate.gcm.longwave_fit RUN --records`, with `within = 1` unless `--within` widens it). The committed
  readings that take a state from a mean record are the Earth control's, each with the humidity of the record after
  under the default `within = 1`: sections 20 and 21 of the gap series by the scripts the module was written from, and
  through `record_states` the tool's acceptance (`lab/validation/longwave_fit_tool.json`), the gas tables'
  verification (`lab/validation/gas_tables.json`) and the Earth states of sections 26 and 27, which section 28 reads
  again. The Earth control's segments start on a multiple of 48, so a renewal falls one step after each record's step
  and the reader took the record after, which holds that field at each of its 47 steps; those readings stand as they
  are, and a test holds that pairing. The lunar readings of sections 22 to 25, 27 and 29 stand on own-step snapshots
  (`snapshot_states`), and the default `within = 1` refuses a lunar run's records, whose nearest renewal lies 3 steps
  away.
- **Fix and status.** `nearest_renewal` names the record after for each record it takes, and `record_states` reads the
  humidity there; both signatures and the states' keys stay, `humidity_from_next` being true throughout. The tests'
  mean output now holds the humidity as PlaSim adds it, the mean of the held field over the steps before each header
  step. A test of an Open Moon start with `within = 3` was written first and failed on the earlier reader, which took
  each record's own humidity; it now returns 139 parts in 142 of the field renewed 3 steps before the step. A test on
  the Earth control's start passes on the reader of either side of the fix. Fixed in the lab.

### C31. The curved air's longwave escape: the fall with the column laid on each layer's own fourth power (L; open)

- **Defect.** Patch 07 (`twilight_lw`) adds to PlaSim's flat longwave each layer's and the ground's share of the
  ledger's escape, the outgoing infrared through spherical shells less through flat layers on the design column, times
  the fourth power of the model's own temperature over the design's. CM1's twilight build scales each shell's escape
  with its level's temperature in the same way (`notes/reference_radiation.md`, section 2.6). The form holds the
  design column's absorbers and heights, and that note listed it among the ledger's open points (section 2, item 4).
  On a column that cools and dries, the escape moves between layers in a way the form leaves out: the infrared leaves
  from lower shells, which widen less above each square metre of ground, as cold air stands lower and as drier air
  uncovers the layers below it.
- **Found** on 2026-12-10 in the reading of the escape on the cooled column (`lab-curved-escape`, rules `61265f5`;
  `lab/design/gap_series.md`, section 38; `lab/validation/curved_escape.json`). The ledger's longwave part was run on
  the mean columns of years 1 and 10 of the Open Moon run `nofactors_dyn`, laid on the ledger's 100 shells, after the
  301 K design column rebuilt in the lab had returned the table's sixteen rows within 0.00002 W/m².
- **Effect.** In sum the form holds on that path: the escape falls 3.01 W/m² by the ledger and 2.74 by the scaling
  across 6.07 K of surface cooling, +0.27 W/m² apart, and +0.03 with the design column's upper air above the model's
  top level; the clear sky's response of the global mean stands within 0.04 W/m² per kelvin. By layer it misplaces the
  fall. The three layers above σ 0.26 lose 2.40 W/m² by the ledger and 1.27 by the scaling, with exponents of 7.6,
  10.8 and 7.3, and the layers from σ 0.74 down with the ground gain 0.58 W/m² where the scaling takes 0.08 from them.
  In year 10 the model's term stands 0.31, 0.67 and 0.30 W/m² above the ledger's at σ 0.119, 0.211 and 0.317 and 0.31
  W/m² below it at σ 0.437, so a reading of heating by level from the cooled runs carries that beside the longwave
  table's own layers (B18). The balance in the sum belongs to this run's path, a cooling that dries the middle air; a
  cooling at held relative humidity, a warming and CM1's boxes are unread.
- **Fix and status.** None made, and none asked for the response of the global mean, where the reading's rules keep
  the fourth power. A form by layer is an option that waits on a decision: the ledger's longwave part at a second
  state, about a minute of 6 processes for a column, and a patch that reads a second pair of rows or a row of
  exponents beside the present two. Open.

### C32. CM1, stock NSSL at the Moon's gravity: a box's heat budget left open (L; open)

- **Finding.** In `moon_nssl` of the study `cold-cloud-rce`, a box in radiative–convective equilibrium under the
  Moon's gravity with stock NSSL and `nssl_gscale = 1` (the lab's series, patch 15), the column's storage exceeds
  the sum of the levels' radiative heating, the surface's sensible heat and the latent heat of the accumulated rain
  by 16.6 W/m² over days 360 to 420, and by 13.8 to 24.2 W/m² in each 60-day window from day 60. The same box under
  Morrison leaves 1.9 to 2.5 W/m², the Earth-gravity box under NSSL 2.8 W/m², and the five other runs of the study
  0.8 to 3.1 W/m². CM1's own tendency of the microphysics, taken as a column's heating in one convention for the
  eight runs, stands at 0.93 of the rain's latent heat in `moon_nssl` and at 0.63 to 0.75 in the others. The
  water's residual, evaporation less rain, is 0.41 W/m², so a missed rain leaves the heat unexplained.
- **Found** on 2026-12-11 in the results of cold-cloud Step 3 (`lab/design/cold_cloud_step3.md`, section 12;
  `lab/validation/cold_cloud_rce.json`, `equilibrium.heat_budget`), by arithmetic on the committed reader's values
  and on CM1's domain means. The first estimate used the archived quantities alone.
- **Effect.** The run warmed 1.5 to 4.3 K above its twin at equal pressure from the sea to 300 hPa, where
  Morrison's pair agrees within 0.65 K, and stood short of equilibrium at its longest through the energy part
  alone. NSSL's D in Step 3's verdict is taken from it. In the same run the step fell below a quarter of its ceiling
  in 11 of 317,013 steps, and thin cloud reached the Rayleigh layer.
- **Follow-up, 11 December 2026.** Separating single-step potential-temperature and vapor tendencies from a time
  integral in the [stored tendencies and source reading](../lab/design/settled_climate.md#3-the-two-effects-of-cloud)
  under equation set 2 gave a diagnostic microphysical heating excess over vapor conversion of +7.91 W/m² in lunar
  NSSL (+4.89 W/m² between 258.15 and 273.15 K), against −1.74 W/m² in lunar Morrison and −0.64 W/m² in
  Earth-gravity NSSL; because fusion and sparse sampling contribute to that diagnostic, its value stays distinct from
  the 16.60 W/m² residual.
- **Direct tests, 11 December 2026.** Integrating heat and mass at every step in the
  [replays of days 410–420](../lab/design/open_moon_budgets.md#2-cloud-radiation-and-heat) yielded a ten-day heat
  excess beyond vapor conversion and fusion of 9.08 W/m² at the 120 s limit (with 0.05 W/m² from pressure updates)
  and 0.64 W/m² at a 60 s limit (0.10 W/m² from pressure updates). At 120 s, the mass-or-number check at line 8615
  of `module_mp_nssl_2mom.F` inside `ziegfall1d` (called from `sediment1d`) returned 0.321 mm/day of condensate to vapor at unchanged
  temperature—adding 8.79 W/m² of vaporization energy, 99.3% of it from rain and droplets whose mass stayed above
  threshold while their count triggered the cutoff—whereas shortening the step to 60 s cut that return to
  0.00953 mm/day (0.260 W/m² including frozen species) while altering cloud and rain.
- **Trial of 11 December 2026.** Across [paired continuations over days 410–470](../lab/design/open_moon_trials.md),
  an optional two-moment graupel patch retaining condensate mass and assigning a minimum particle count preserved the
  selected mass across all 301,185 recorded calls at or above 10⁻⁸ kg/kg; a second days 410–420 replay traced 4,998
  rain transfers (7.643 of the 8.786 W/m² in selected calls) to positive counts driven negative during scalar
  transport and then zeroed by positivity adjustment. Over 60 days the patch eliminated the original 11.67 W/m²
  settling vaporization transfer, cutting microphysical heat excess from 12.02 to 0.29 W/m², the original column
  diagnostic from +14.71 to +0.18 W/m², and the evaporation-weighted trend residual from +15.13 to +1.31 W/m², yet
  cooled the column below cloud top at −19.50 W/m² so eight of nine equilibrium tests exceeded their limits.
- **Transport trial of 12 December 2026.** Because [joint advection](../lab/design/open_moon_transport.md) of all
  five species and their counts still left droplet mass mixing separately from number in the boundary layer, applying
  the same implicit mixing operator to cloud mass and number with zero exterior cloud flux cut settling vaporization
  energy to 7.08e-07 W/m² over days 410–470 under CM1's standard settling rule, giving a microphysical excess of
  +0.288 W/m², a column residual of −0.950 W/m², and a trend residual of +1.229 W/m². That joint-mixing run passed
  all nine equilibrium criteria at day 830, while joint advection paired with the minimum-count rule passed all nine
  at day 710.
- **Fix and status.** Open for the standard series: these experiments test optional patches inside a single periodic
  box whose conservation checks follow their respective transport and mixing weights, leaving full dynamical water
  budgets, cloud boundary fluxes, and step/grid sensitivity to be verified while the original gravity comparison
  retains its recorded configuration.

## (d) Record inconsistencies found in this pass, not yet corrected in Terluna (V)

- **Upstream report claim.** `climate/gcm/exoplasim_run.py:251` says the `solang` bug was "Reported upstream". The
  claim holds (ExoPlaSim issue #69, opened by the author on 2026-09-29, open and unanswered on 2026-10-17), but
  Terluna's record does not cite the issue. The history pass missed it; the literature pass found it.
- **Stale forcing description.** `climate/crm/README.md:37-39` gives CM1's sunlight as the 5% dimmer shield's
  1,173.5 W/m² from `A28_dim5`. The runner's default forcing run is `A28_dim5_moon` (`cm1_run.py:1085`), and the
  corrected rings use 1,198 W/m² from `A28_corrected_970`.
- **Build flags.** `climate/crm/README.md:76-78` (every OpenMP build at `-O3`) does not match the `moon_omp`
  executable (C8).
- **The flexible benchmark's timings** (found in the lab's port of the array's core, 2026-11-29).
  `research/studies/solar_shield_array/flexible_coupling.md` (last changed in 46a04542, 14 October 2026) gives
  125.25 s for the ten structural products and 24 cases and a table of integration costs (0.578 s for the one-tile
  case, 58.412 s for the complete 16-division basis at a 0.5 s step), which belong to the record of 764b2a36. The
  record was regenerated on 17 October in 8e60aea9 and holds 80.73 s, 0.476 s and 34.634 s; every case's observables,
  diagnostics, samples and counts of right-hand sides are those of 764b2a36, and the hashes of three of its input
  records (`tile_design.json`, `support_comparison.json`, `flexible_models.json`) changed with their own
  regeneration. The lab's `lab/design/array.md` quotes the 125.25 s from the note.
- **The short-wave product's producer** (found the same day). `protection/spectra/stack_short_wave.json` (written in
  b02dc775, 25 September 2026) records `short_wave.py` as `48006f1c963c473f`, and the file's only committed version,
  from the same commit, hashes `c0b72e9b92e20c85`: the product came from a version of its code that no commit holds.
  `annulus_film.json` records the committed hash.
- **The constraints review's film figures** (found the same day). `research/studies/solar_shield_array/constraints_review.md`,
  finding 1, takes the window stack's 4.69% reflected and 4.49% absorbed from `annulus_film.json`, over 0.1–2,500 nm,
  and the annulus film's 5.79% and 3.03% from `glow.json`, over the whole solar spectrum. On one basis the annulus film
  reflects 5.42% and absorbs 3.02% (`annulus_film.json`) or the window 5.04% and 4.50% (`glow.json`), so its ratios of
  steering authority mix the two: the annulus film's 2R is 0.108 on the window's basis, against the review's 0.116.

## Items listed by the main session and checked afterwards

`paper/notes/ideation.md` also lists Earth-fitted drop size limits among the fits used outside their range. The
history pass did not check them; the main session did, and they are entry B28.
