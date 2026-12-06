# Real-world checks beyond Earth: Titan and Mars

A reading study of 6 December 2026, made at the author's direction: whether Titan, Mars or both can serve the lab as
checks against measured climate beyond Earth, and as what kind of check. It rests on the lab's notes and code,
Terluna's records and published sources as read that day (section 7), with arithmetic on the lab's timings. The lab
ran no model and handled no dataset for it, and each run named here waits on the author's word.

**Verdict.** Neither world can test the ensemble's climate as the Earth control does. On each, the measured
temperatures, winds and pressure follow from physics that the Gaean class excludes and the lab's models lack: on
Titan methane as the condensable, with haze and collision-induced absorption at 70 to 94 K; on Mars dust, carbon
dioxide frost and a column a sixtieth of Earth's. The lab's design has the registry refuse both airs for the
three-dimensional models. Each world can test one component. On Titan Huygens measured a wind profile in the Open
Moon's regime of rotation, gravity and column mass, and a run of the GCM's dry dynamics beside it would test the
damping aloft, which the Open Moon's runs keep without an anchor; that check takes a forcing patch and 17 to 29
hours of machine time a run. Mars's record includes gridded reanalyses under open licences, and a Mars year costs
minutes, for dynamics in Earth's own regime of rotation, which the Earth control already tests. Recommended: the
Earth control stays the lab's one gate against measurement, Titan's dry-dynamics check is held as an option tied to
the damping, and Mars stays the illustration its seed was written for (section 8).

Tags: [read] a named source, at the reading level section 7 states for it; [calc] arithmetic here; [exp] an
expectation that no run has tested; [prop] a proposal.

## 1. Four worlds side by side

| Quantity | Earth | Open Moon | Titan | Mars |
|---|---|---|---|---|
| Gravity, m/s²; radius, km | 9.81; 6,371 | 1.62; 1,737 | 1.35; 2,575 | 3.72; 3,390 |
| Solar day, days; the equator's speed ΩR, m/s | 1; 465 | 29.5; 4.6 | 15.9; 11.7 | 1.03; 240 |
| Surface pressure; temperature, K | 1.013 bar; 288 | 1.216 bar; 295 | 1.467 bar; 93.7 | 636 Pa; 210 |
| Scale height, km; over the radius | 8.4; 0.0013 | 52.4; 0.030 | 20.6; 0.0080 | 10.7; 0.0032 |
| Column mass p/g, Earth = 1 | 1 | 7.2 | 10.5 | 0.017 |
| Radiative time c_p p / (4 g σ T³) | 22 d | 150 d | 19 yr | 0.8 d |
| Sunlight at the top, W/m² | 1,361 | 1,236 at most | 15 | 586 |
| Principal condensable | water | water | methane | CO2 as frost; water in traces |

Values: the Open Moon's from [world_spec.md](world_spec.md); Titan's from `paper/data/worlds.json` (Huygens's surface
values); Mars's from `lab/worlds/mars/world.toml` and from ExoPlaSim's Mars module, which sets 636 Pa, 210 K and a
gas constant of 188.9 J/kg/K; Titan's sunlight from Saturn's 9.58 AU; the derived rows [calc], the radiative time at
the surface temperature with heat capacities of 1,004, 1,005, 1,040 and 831 J/kg/K.

Titan and the Open Moon turn slowly, their equators moving at 12 and 5 m/s where Earth's moves at 465, under columns
ten and seven times Earth's. Mars turns as Earth does, under a column 60 times thinner than Earth's and 440 times
thinner than the Open Moon's. The radiative times differ most: Titan's air takes about 19 years to shed its heat,
two thirds of its year of 29.5 Earth years, where the Open Moon's 150 days span five of its solar days and Mars's
air follows the Sun within a day.

## 2. The lab's side

The lab's design already places both airs outside the adapted models: it excludes scenarios "whose air is dominated
by CO2 or CH4" or "whose condensables are other than water", and "the registry refuses each of these for the
three-dimensional models until one that handles it is adapted" [read: [architecture.md](architecture.md), "What the
lab is for"]. The registry's seed of thirty-one entries holds none on the air's majority gas or its condensable so
far [read: `lab/registry/earth_assumptions.toml`], and a scenario states its air as O2, CO2 in ppm, Ar and N2 [read:
world_spec.md], so Titan's methane has no field. In the table each component is sorted by what a run on each world
would take: **A**, as it stands; **S**, a small change within the lab's patch practice; **N**, new physics.

| Component | Titan | Mars | The lab's sources |
|---|---|---|---|
| GCM dynamics: gravity, radius, rotation, shallow air | **A.** The world file's values. H/R is 0.008 against the Moon's 0.030, so constant gravity and the thin shell misstate less than on the Open Moon [calc]. The ten levels end near the tropopause, their top layer spanning 0 to 109 hPa, above about 54 km [calc]; a generated level set adds the stratosphere without a patch | **A/S.** ExoPlaSim 3.4.2 ships a Mars module and surface files at T21 to T85 (`p_mars.f90`, `dat/T21_mars`); the lab's builds pass `mars=False` | `notes/exoplasim.md`, "Levels for a world", "What stays Earth's"; the pinned archive; `lab/worldlab/builds.py`, line 109 |
| GCM clock and damping | **A** with patches 22 and 23, as on the Moon: PlaSim's conversion stretches each damping time 15.9 times at Titan's rotation [calc] | **A.** The registry's entries stay silent at Mars's 2.6%, and the synodic clock repairs a slip of 1° a model day | `lab/registry/earth_assumptions.toml`, A14, A15; [regeneration.md](regeneration.md), example (c) |
| GCM radiation | **N.** One longwave band of water, CO2 and cloud, two shortwave bands of water, ozone and Rayleigh scattering; methane, the collision-induced pairs and haze are absent. The source holds a transported aerosol with two-band shortwave optics (`l_aerorad`), untested in the lab | **A, outside its fit; N for dust.** The scheme takes CO2 as a path, and ExoPlaSim's authors withhold any claim that it predicts real climates in CO2-dominated air | Paradise et al. 2022; `notes/exoplasim.md`, "Calibrations"; `radmod.f90`, lines 29 and 900 |
| Reference radiation and gas tables | **S** for the line-by-line column, **N** below 100 K and for haze. The pressure lies inside the tables; 70 to 94 K lies below their 100 K floor, where they clamp without warning. Methane is in the line-by-line model alone, which reads N2–N2 among Titan's pairs and lacks N2–CH4, CH4–CH4 and N2–H2 | **N.** Pressure and temperature lie inside; the note finds the model unfit for CO2-rich air until it gains CO2 self-broadening, CO2–CO2 absorption and sub-Lorentzian wings | `notes/reference_radiation.md`, 1.1 and 1.5 |
| Condensable, cloud, convection, rain | **N.** One tracer, water; TAM computes methane's saturation over a CH4–N2 liquid or over ice | **N** for CO2 frost. **A** for water as ice: `p_mars.f90` sets the saturation over ice that Planet Simulator Mars used | Paradise et al. 2022; Lora et al. 2015; Stenzel et al. 2007 |
| Surface and sea | **A** for dry ground; **N** for methane's seas and damp ground | **A** with the module's dry regolith (`wsmax` 0); relief from MOLA waits for a reader | `landmod.f90`, line 172; `notes/geography.md` |
| CM1 dynamics | **A** for a dry boundary layer: gravity comes from the namelist, and CM1's gas constant and heat capacity stand within 7% of those of Titan's surface air [calc] | **S.** CO2's 188.9 J/kg/K takes the namelist patch and registry entry the note asks for | `notes/cm1.md`, "What a build still holds"; [terrain.md](terrain.md) |
| CM1 radiation and microphysics | **N.** RRTMG's tables run from 1,053.63 hPa down and hold Earth's gases; the microphysics is water's | **N**, as for Titan; radiation heats Mars's daytime boundary layer, so a dry box needs it too | `notes/cm1.md`, "Radiation inputs and range"; Spiga et al. 2010 |
| Wave model | **S** to run: gravity and the liquid's density are inputs, the air's density a compiled value. Its coefficients are fits to Earth's seas, and the lab's wave stage is unbuilt | No sea | `notes/waves.md`; `lab/README.md` |

**The Mars seed.** `lab/worlds/mars/` holds Mars as a body and one scenario, `breathable-1bar`: Earth-like air at 1
bar under the Open Moon's recipe, the "Mars at 1 bar" of the paper's map of reach, marked illustrative with its
surface, seas, ozone and droplets unchosen. The design lists it among possible later additions after the
waterworlds, "a new column and ledger inside RRTMG's range" [read: architecture.md, "Decisions"], and
regeneration.md works through what the reach report raises for it. The seed was written for a crafted Mars, and the
documents read plan no run of Mars as observed.

**Terluna.** A search of Terluna's records for Titan, Huygens, Mars and Martian, on `main` at `0800daaf` and on
`domain/climate` at `33652197`, finds neither world in `climate/gcm/README.md` (4,920 lines),
`climate/crm/README.md` (4,470 lines) or `climate/README.md`, and on `main` four lines on Titan and two on Mars in
`research/decisions.md`. Both worlds enter there as analogues inside single arguments: Titan's measured eddy mixing
in the estimate of oxygen's escape (`atmosphere/loss_response/README.md`), and Mars's boundary layer under 0.38 g,
reproduced by large-eddy simulation, in the study of 10 November 2026 on the exchange laws over calm water. The
search found no run of either world. In the lab, Titan enters once: the Open Moon's top friction stays as weak as it
has acted "on the condition that Titan's observations concur", a condition met in direction through other groups'
models [read: `PLAN.md`, decision of 30 November 2026; [gap_series.md](gap_series.md), section 4].

## 3. The data

| World | Record | What it holds | Kind | Archive | Terms as stated at the source |
|---|---|---|---|---|---|
| Titan | Huygens HASI | Temperature and pressure along one descent to the surface, January 2005 | Measurement | ESA PSA, `HP-SSA-HASI-2-3-4-MISSION-V1.1`; a copy at the PDS Atmospheres Node | ESA: CC BY-NC 3.0 IGO for "data hosted in the ESA Space Science Archives", with the credit "ESA, NASA, ASI, M. Fulchignoni"; whether the page covers the PSA is left unstated |
| Titan | Huygens DWE | The zonal wind along the same descent, to better than 1 m/s: prograde, near zero between 60 and 100 km, about 1 m/s in the lowest 5 km | Measurement | ESA PSA, `HP-SSA-DWE-2-3-DESCENT-V1.0` | As above, credit M. Bird |
| Titan | Huygens GCMS | Methane's mole fraction, 0.0565 near the surface | Measurement | ESA PSA; PDS | As above, credit H. Niemann |
| Titan | Cassini radio occultations | Temperature against pressure down to the surface: ten profiles from six flybys, 2006 to 2009, 74° S to 80° N; ten more soundings reported in 2020 | Retrieval | PDS Atmospheres, DOI 10.17189/1518960 | The page states a citation and no licence; "Data sets archived in the PDS are in the public domain" (PDS Geosciences Node, of the whole PDS) |
| Titan | Cassini CIRS | Surface brightness temperature by latitude over 13 years, near 93.5 K at the equator and 91 K at the poles at equinox; stratospheric temperatures | Retrieval | Papers; spectra at PDS | PDS, as above |
| Titan | Cassini ISS and VIMS | Where and when tropospheric clouds formed over 13 years; rain rates are absent | Observation census | Papers; images at PDS | PDS, as above |
| Titan | Cassini RADAR over the seas | Root-mean-square surface heights of 1.5 to 2.5 mm on Kraken and Ligeia in early northern summer | Retrieval | Paper | Open-access paper, CC BY-NC-ND |
| Titan | TitanWRF's year 76 | One Titan year of a GCM's output, 5.6° by 5°, 54 layers | Model output | NASA's Titan climate modelling portal | None stated |
| Mars | MRO MCS, MGS TES | Profiles of temperature, dust and water ice; TES's nadir temperatures and dust opacity for Mars years 24 to 27 | Retrieval | PDS Atmospheres, MCS derived records 6.2 | PDS, as above |
| Mars | Viking Landers; Pathfinder, Phoenix, Curiosity, InSight, Perseverance | Surface pressure, temperature and wind; Viking's pressure over four Mars years, with a seasonal swing near 30% | Measurement | PDS Atmospheres | PDS, as above |
| Mars | MACDA 1.0 | Temperature, wind, surface pressure, CO2 ice and dust, May 1999 to August 2004 | Reanalysis: a GCM holding TES's retrievals | CEDA | Open Government Licence 3, open access |
| Mars | OpenMARS, Mars years 28 to 35 | Temperature, wind and column dust every 2 hours; 73 GB in files of 407 MB | Reanalysis: a GCM holding MCS's retrievals | The Open University's repository, DOI 10.21954/ou.rd.24573205.v3 | CC BY 4.0 |
| Mars | EMARS 1.0 | Hourly fields, Mars years 24 to 33 | Reanalysis: a GCM holding TES and MCS | Penn State Data Commons, DOI 10.18113/D3W375 | None stated on its landing page |
| Mars | Mars Climate Database 6.2 | A GCM's output averaged over twelve times of year | Model output | LMD | Registration; commercial use only with "specific authorization"; redistribution unaddressed |

A reanalysis is a model's state held to retrievals, so its winds, which no instrument measured, remain the model's.
Under the lab's manifest practice the public-domain, OGL and CC BY records could be pinned with source, hash and
credit, while a record under a non-commercial licence or with no stated terms would stay in the store, outside Git,
as the solar spectrum and HITEMP do [read: `lab/data/manifest.toml`].

Titan's tropospheric record is therefore one descent at one site, some twenty occultation soundings of which ten are
archived as profiles, thirteen years of surface temperatures and a census of clouds; the authors of the 2019
intercomparison state that "information on the variability of the atmosphere on diurnal and synoptic time scales is
still lacking" [read: Lora et al. 2019, p. 114]. Mars's record from orbit runs from 1999, through TES to 2004 and
MCS from Mars year 28, and Viking Lander 2 recorded travelling waves of 2 to 10 sols at zonal wavenumbers 1 to 4
[read: Barnes 1980, through a later citation].

## 4. What each world would test, and what lies beyond it

**Titan.** A check there would test what only a slow rotator can: a circulation with a global overturning cell and
superrotation, under low gravity and a column deeper than the Open Moon's, beside a measured wind profile and
measured contrasts of 2 to 3 K between equator and poles at the surface. Three of the lab's open matters have a
counterpart there: the damping aloft, the levels near a tall tropopause, and N2–N2 absorption, which lowers the Open
Moon's outgoing longwave by 2.6 W/m², six times its effect on Earth [read: `notes/reference_radiation.md`]. A fourth
is the boundary layer's depth under weak heating, for which Huygens's profile holds mixed layers of 0.3 to 2 km
under a scale height of 20 km [read: gap_series.md, section 4]. For a Gaean world Titan tests none of water's part:
its saturation curve, latent heat, ice and drop physics, vapour's absorption and continuum, or the clouds' radiative
effect, which the Titan model read leaves out of its radiation [read: Lora et al. 2015]. Its temperatures lie below
the tables, and a hundredth of Earth's sunlight arrives through a haze whose optics that model takes from Huygens's
radiometer. Under a radiative time of 19 years the seasons are muted [read: Lora et al. 2019, p. 115] and the
column's daily swing falls to hundredths of a kelvin [calc], whereas the Open Moon's sea, soil and rain are read
through those swings.

**Mars.** A check there would test the adapters and the calendar on a second found body with steep relief, a tilt of
25.19° and an eccentricity of 0.0935; a strong daily cycle over dry ground; CO2's 15 µm band at 6 hPa; and travelling
waves and tides against daily records. Of these the waves belong to Earth's regime of rotation, which the Earth
control covers, and the others exercise the pipeline more than the physics a Gaean climate depends on. Mars tests
nothing moist, and its column of 0.017 of Earth's lies on the far side of Earth from the lab's two worlds so far,
whose columns stand at one and seven times Earth's [calc]. Dust and frost set what its instruments record: Planet
Simulator Mars ran with a clear sky and warmed in test runs with dust [read: Stenzel et al. 2007, p. 6], Mars GCMs
long failed to produce realistic temperatures from the observed dust properties and opacity together [read:
Madeleine et al. 2011], and the frost's cycle moves about 30% of the air [read: a review, by search summary], where
ExoPlaSim has no CO2 condensation [read: Paradise et al. 2022].

## 5. Candidate checks, their cost and their marks

Costs scale from the lab's timings on 4 processes at T21: 10.0 ms a step on fifteen levels (a lunar year of 17,160
half-hour steps in 172 s) and 5.9 ms on ten (the Earth control's year in 104 s), with 16 processes taking 0.43 of the
time [read: [target_stage.md](target_stage.md), sections 1 and 7; calc]. A Titan year of 29.5 Earth years holds
517,000 half-hour steps, 0.85 hours on ten levels and 1.44 on fifteen; a Mars year at a 15-minute step, inside T21's
advective limit of 18 minutes for an assumed wind of 150 m/s, holds 66,000 steps, 6.5 and 11 minutes [calc]. Beyond
fifteen levels the cost is taken as linear in the count [exp].

| Check | Set-up | Compared with | Work; machine time | Pass; failure |
|---|---|---|---|---|
| T0. The onset of superrotation | The GCM's dry dynamics under an axisymmetric relaxation of temperature, at Titan's radius and rotation, physics off: a new switch with an identity default | A published model: equatorial westerlies arise as the thermal Rossby number grows (Mitchell and Vallis 2010) | 2 to 3 days for the patch, its tests and a Titan seed; 14 minutes for 3,000 days on ten levels, an hour for four runs [calc] | Westerlies over the equator; easterlies there would point at the core's damping [prop] |
| T1. Titan's troposphere beside Huygens's winds | T0's forcing relaxed toward HASI's profile with the occultations' contrast by latitude; ten to fifteen levels; two runs of 20 Titan years, the top friction as PlaSim converts it (15.9 times its stated times) and as stated | DWE's zonal wind from 10 to 50 km | 1 day beyond T0; 17 to 29 hours a run, 7 to 12 on 16 processes [calc] | Prograde winds within a factor of two of the profile; winds under 10 m/s at every level fail, as one published GCM does [prop] |
| T2. Titan with its own physics | Methane as a second condensable, radiation with methane, the pairs and haze to 70 K, thirty or more levels | HASI, DWE, the occultations, CIRS, the clouds | Months; from rest about 70 Titan years: 60 to 100 hours on ten to fifteen levels, about 16 days on 32 levels at 15-minute steps [calc] | Outside the Gaean class |
| T3. The N2–N2 pair on HASI's column | The line-by-line model at 70 to 94 K with three more pairs read from HITRAN | Titan's far-infrared emission as published | 2 to 4 days; minutes | One absorber's test, with haze as the confounder [exp] |
| M1. ExoPlaSim's released Mars | The `mars` build through the lab's adapters, clear sky, five Mars years | Zonal means of OpenMARS or MACDA; Viking's pressure | 1 to 2 days with a reanalysis reader; 33 to 55 minutes [calc] | Expected to fail the pressure cycle by construction and the temperatures aloft for want of dust [exp]; a test of the pipeline |
| M2. Mars's travelling waves | T0's forcing relaxed toward a reanalysis's zonal-mean temperature | Viking Lander 2's pressure spectra | 1 day beyond T0; 6.5 to 11 minutes a Mars year | Periods of 2 to 10 sols at wavenumbers 1 to 4 in northern autumn and winter [prop] |

T1 and T2 meet the difficulties that published models report. Started from rest, the Titan Atmospheric Model (TAM)
"stabilized after about 70 Titan years" at T21 on 32 levels with 15-minute steps, and its 50-level run took 6-minute
steps [read: Lora et al. 2015, section 2.2]; TitanWRF is "fully spun-up by year ~70" [read: NASA's portal page].
TitanWRF produced the observed superrotation only once its horizontal diffusion of momentum was removed [read: Newman
et al. 2011, abstract by search summary], and TAM's authors exchanged a core whose numerical torques nearly
cancelled the frictional ones for a spectral core, the kind PlaSim has [read: Lora et al. 2015, section 3.4]. Of
the three GCMs compared in 2019, one keeps its winds under 10 m/s at every level, which the paper calls "an
important deficiency", and one alone matches the measured winds above the boundary layer in magnitude; none of
TAM's runs holds the still layer between 70 and 80 km [read: Lora et al. 2019, abstract and pp. 115–116; Lora et
al. 2015]. PlaSim's own core, as PUMA under relaxation toward a prescribed temperature, gave
Titan prograde tropospheric winds of up to about 14 m/s in 2004 [read: Grieger et al. 2004, abstract by search
summary]. Under T1's relaxation the temperatures are imposed, so the winds alone are tested, and the relaxation
time and the surface drag are free values that each result would state.

## 6. The case for and against

**For Titan.** It is the one world beside the Open Moon in the regime table, and Huygens's descent gives it a
measured wind profile for a slow rotator under low gravity and a deep column. T1 would bring the lab's own core to a
condition the plan now meets through other groups' models, and its two runs differ in the one setting that the Open
Moon's runs keep without an anchor. The core is spectral, as is the core TAM's authors chose for its
angular-momentum budget.

**Against Titan.** T1 tests the part of the GCM that PlaSim's developers built and that the lab's patches touch in
two places, the step and the damping times, under a forcing with two free values: a pass is modest evidence, a
failure has three candidate causes, the forcing, the damping and the levels, and one full GCM among the three
compared in 2019 fails the same mark. The data are a single descent. None of the lab's calibrated physics takes
part, the superrotation proper lies above the levels at about 16 days of machine time, and nothing in the plan's
next steps waits on the result.

**For Mars.** Its record is the richest beyond Earth among those read, two of its reanalyses come under open
licences, ExoPlaSim ships its set-up, and a Mars year costs minutes. M1 would exercise relief, an eccentric orbit
and the calendar on a found body, where a fault in an adapter would appear within an hour.

**Against Mars.** Its column lies 60 times below Earth's while the lab's worlds lie at or above it, its water is a
trace, and dust and frost set the temperatures and pressure that the instruments record. A failure of M1 would be
read as dust or frost and a pass as chance, so neither outcome would move a decision on Gaean physics, and its waves
repeat a regime the Earth control already tests.

The starting view held that Titan is the most Earth-like world with a decent body of climate data, and that Mars's
air is too thin and its weather too sparse. By the reading the first holds for the dynamics' regime and needs a
qualification for the data, which fix Titan's mean state at a few places and little of its weather. The thin air is
Mars's decisive fault. Mars's weather is sparse in water alone: its waves, tides and dust storms are recorded daily
and gridded by three reanalyses. The plan's statement that the observed Earth "is nearly the whole of the climate
record these models can be tested against" therefore stands [read: `PLAN.md`, decision of 2 December 2026].

Titan would become a check of the ensemble's climate once the lab held T2's physics, the extension beyond the Gaean
class that `AGENTS.md` keeps prospective; Mars would take dust, frost and CO2-rich spectroscopy, for a column that
none of the lab's worlds shares.

## 7. What was read, and the limits

Reading levels: **full**, the whole text, through a fetching tool's answers to stated questions; **pages**, those
pages read as printed; **abstract**; **summary**, a search engine's summary of an abstract or record, the weakest
level; **page**, an archive's or a repository's own web page. No paper or dataset entered the repository.

| Source | Level | Taken from it |
|---|---|---|
| Lora, Lunine and Russell 2015, "GCM simulations of Titan's middle and lower atmosphere and comparison to observations", Icarus 250 (arXiv:1412.7995) | Full | TAM's grid, spin-up, radiation, methane scheme, the observations it is set beside, its winds |
| Lora, Tokano, Vatant d'Ollone, Lebonnois and Lorenz 2019, "A model intercomparison of Titan's climate and low-latitude environment", Icarus 333 | Pages 113–116 of 113–126 | The three GCMs, their winds, the state of the data |
| Paradise, Macdonald, Menou, Lee and Fan 2022, "ExoPlaSim: Extending the Planet Simulator for exoplanets", MNRAS 511 (arXiv:2107.07685) | Full, less its last tenth | Bands, tested pressures, limitations |
| Stenzel, Grieger, Keller, Greve, Fraedrich, Kirk and Lunkeit 2007, "Coupling Planet Simulator Mars, a general circulation model of the Martian atmosphere, to the ice sheet model SICOPOLIS", Planet. Space Sci. 55 | Pages 2–7 of the authors' copy of 21 | Planet Simulator Mars: T21, a clear sky, water over ice, MOLA's relief |
| Grima and others 2017, "Surface roughness of Titan's hydrocarbon seas", Earth Planet. Sci. Lett. 474 | Page 1 | The seas' roughness |
| Bird and others 2005, "The vertical profile of winds on Titan", Nature 438 | Abstract | The wind profile's features |
| Lian, Leung, Newman and Tamppari 2025, "The role of planetary-scale waves on the stratospheric superrotation in Titan's atmosphere" (arXiv:2503.15728) | Abstract; read in full for gap_series.md | TitanWRF's transfer events |
| Newman, Lee, Lian, Richardson and Toigo 2011, "Stratospheric superrotation in the TitanWRF model", Icarus 213 | Summary; the portal's page | Diffusion and superrotation; the spin-up |
| Mitchell and Vallis 2010, "The transition to superrotation in terrestrial atmospheres", J. Geophys. Res. 115 | Summary | The transition with the thermal Rossby number |
| Grieger and others 2004, "Simulating Titan's tropospheric circulation with the Portable University Model of the Atmosphere", Adv. Space Res. 34 | Summary | PUMA's Titan winds |
| Schinder and others 2011, 2012, 2020, "The structure of Titan's atmosphere from Cassini radio occultations", Icarus 215, 221, 345 | The PDS page for the profiles; summary for 2020 | Counts, dates and latitudes |
| Jennings and others 2019, "Titan surface temperatures during the Cassini mission", Astrophys. J. Lett. 877, with the group's abstracts of 2011 | Summary | Thirteen years; equator and poles |
| Turtle and others 2018, "Titan's meteorology over the Cassini mission: evidence for extensive subsurface methane reservoirs", Geophys. Res. Lett. 45 | Summary | The cloud record's span |
| Madeleine, Forget, Millour, Montabone and Wolff 2011, "Revisiting the radiative impact of dust on Mars using the LMD Global Climate Model", J. Geophys. Res. 116 | Summary | Dust and Mars GCMs' temperatures |
| McCleese and others 2010, "Structure and dynamics of the Martian lower and middle atmosphere as observed by the Mars Climate Sounder", J. Geophys. Res. 115 | Summary | What MCS retrieves |
| Barnes 1980, "Time spectral analysis of midlatitude disturbances in the Martian atmosphere", J. Atmos. Sci. 37 | Summary of a later citation | Wave periods and wavenumbers |
| Hess, Ryan, Tillman, Henry and Leovy 1980, "The annual cycle of pressure on Mars measured by Viking Landers 1 and 2", Geophys. Res. Lett. 7; the 30% from a review of 1992 | Summary | The pressure cycle |
| Spiga, Forget, Lewis and Hinson 2010, "Structure and dynamics of the convective boundary layer on Mars as inferred from large-eddy simulations and remote-sensing measurements", Q. J. R. Meteorol. Soc. 136 | Summary; read in full for Terluna's study | Radiation as the main driver of the daytime boundary layer |
| PDS Atmospheres (Huygens, Cassini, Titan occultation profiles, two Mars pages); PDS Geosciences FAQ; ESA PSA's Huygens page; ESA's terms for its space science archives; CEDA's MACDA record; EMARS's landing page; OpenMARS's record through the repository's interface; the Mars Climate Database's access page; NASA's Titan portal | Page | Section 3 |
| Fulchignoni and others 2005; Niemann and others 2010; Charnay and Lebonnois 2012 | Through `paper/notes/literature.md`, Lora et al. 2019 and gap_series.md | Surface values; methane; mixed layers |

In the lab the study read `lab/README.md` and target_stage.md whole; architecture.md's purpose, principles and
decisions; world_spec.md's scenario fields and derived quantities; the Mars seed; regeneration.md's example (c);
the sections of the four notes named in section 2; and, in the pinned ExoPlaSim archive, `p_mars.f90` and the lines
cited. It left unread the plan's stage table, gap_series.md beyond section 4's passage, the defect log and the
notes on the sky solver, the waterworlds and the array.

Limits. A server refused three requests for Grieger et al. 2004, and the repository's page for OpenMARS refused its
request, so the licence was read through the repository's interface. The wind speeds between 10 and 50 km in T1's
mark are the archive's profile, which the study left unopened. Whether ESA's licence covers the PSA's Huygens data,
and what terms EMARS and the TitanWRF output come under, remain to be asked at the source before any of them is
pinned. The costs are arithmetic on two timings, T0's and T1's forcing is unwritten, and their marks are proposals.
Venus, a third found world that turns slowly, was left unweighed: `paper/data/worlds.json` holds it at 92 bar and
737 K, outside the tables' ranges.

## 8. Decisions open for the author

1. **Whether the lab's validation takes a real-data check beyond Earth beside the Earth control.** The Earth control
   is the lab's one test against measurement, and the question is whether Titan or Mars adds a second. Options: (a)
   none, with a registry entry on the air's majority gas and condensable, which the seed lacks, at the cost of one
   entry and its test; (b) Titan's dry dynamics as an optional check, T0 as its gate and T1 after it, at 2 to 4 days
   of work, about an hour for T0 and 34 to 58 hours on 4 processes, or 15 to 25 on 16, for T1's two runs; (c)
   option (b) with M1 added, at 1 to 2 further days and about an hour. Recommended: (a) as the standing rule, with
   (b) held ready for the day the Open Moon's damping is reopened or the gap series closes, since T1 tests that one
   setting and nothing in the plan's next steps waits on it. Under (b) the relaxation switch would also give any
   world a dry-dynamics run that separates the core from the physics [prop].
2. **Whether Mars as observed joins the seeds.** The seed holds a crafted Mars at 1 bar. Options: leave it so; or
   add `mars/observed` for M1 and M2, which the design's refusal would admit under an override alone, at 1 to 2
   days and about an hour of machine time. Recommended: leave it, and weigh M1 again when the MOLA reader is written
   for the 1 bar illustration, since the reanalysis reader is then its whole added cost.
3. **Whether the reference radiation is extended toward Titan (T3).** Options: leave the tables' floor at 100 K; or
   read N2–CH4, CH4–CH4 and N2–H2 into the line-by-line model and run HASI's column, at 2 to 4 days. Recommended:
   leave it, the pair at stake being worth 2.6 W/m² on the Open Moon and the comparison confounded by haze.
