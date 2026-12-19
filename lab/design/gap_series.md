# The gap between ExoPlaSim and CM1: a series across three worlds

A study of 9 November 2026, by reading and arithmetic; no model ran. That day Terluna moved the work of closing the
gap between its GCM and CM1 to this project, carrying the gap as a range in its own studies meanwhile (Terluna's
`research/decisions.md` at `03da9585`, line 846). The study asks whether ExoPlaSim and CM1, run on the Moon, a
low-gravity waterworld and Earth, can separate the gap's causes without a third model, ROCKE-3D lying beyond the
machine's present resources, and whether MITgcm belongs in the lab. The decision of 9 November 2026 deferred MITgcm
on the grounds in section 2. On 13 December 2026 the lab used MITgcm as an ocean beneath ExoPlaSim
(sections 46–50). The [guide to ocean models](ocean_models.md) develops the method for other worlds.
[Section 51](#51-ocean-models-and-the-atmospheric-comparison) relates those results to the proposed
atmospheric tests in section 1. The [reassessment at the original sites](open_moon_agreement.md)
follows in section 52. The [Near-side Sea comparison](open_moon_matched.md)
in section 53 led to the [high ice study](open_moon_high_ice.md) in section 54
and the [water budget and ice turnover estimates](open_moon_ice_residence.md)
in section 55.
Further runs depend on the stages and ports named below and on the
author's direction (`PLAN.md`, "Decisions").

Tags: [read] a named source; [calc] arithmetic here; [lit] published work, "to verify" marking a figure unchecked
against its source; [int] interpretation; [prop] proposal. The paper is cited from its version 2 draft on
`paper/conclusion-development` at `b272157`. "The dilution report" is Terluna's
`session-tools/agents/gap_boxes/dilution_question/report.md`, on its research drive.

**Answers.** Comparing the two models on the Moon, a waterworld and Earth, the lab can separate four causes: the
GCM's convective closure, CM1's grid, the box's ascent and the microphysics [prop]. On Earth each model can be judged
against ERA5 and observed forcing, the evidence independent of the comparison that the paper's agreement test
requires [read: paper `results.tex`], and a waterworld can take nearly the Moon's gravity and its day with no land.
Where the cause lies outside gravity similarity, the Moon's true upper air stays unsettled. As the gap's third model
MITgcm adds little; as an ocean it would suit the lab later [prop].

## 1. The series

| | Moon | Twin: the flagship's anchor near the transition, all ocean | Earth control |
|---|---|---|---|
| g (m/s²); H (km) | 1.62; 53 [read] | 1.48; 58 at 301 K [read: `waterworlds.md`; calc] | 9.81; 8.4 [read] |
| Air per m² (t) | 74.9 [read] | 82 at 1.2 atm; the family at 1 bar, 40–83 [calc] | 10.3 [read] |
| Solar day; rotation | 29.5; 27.3 d [read] | 29.5; 27.3 d, the Moon's, set on 11 November 2026 with the Open Moon's air at 1.2 atm (`PLAN.md`, "Decisions") | 1; 1 d |
| T21 cell in scale heights | 3.2 [calc] | 4.5; the family 3.2–11.4 at 301 K [calc] | 74 [calc] |
| CM1 box of 32 × 32 columns, minutes per Earth day on 4 threads | 2.0 [read: Terluna `climate/crm/README.md`, 59 days in 2.0 h] | 1.9 [calc] | 12.3 [calc] |

Under rule 9, CM1's grid, top, hold and step follow H [read: `world_spec.md`], so under dry similarity a lunar box is
an Earth box stretched sixfold [read: paper `worlds.tex`]. The similarity breaks for radiation, since the lunar column
holds 7.25 times Earth's absorbing mass; for sedimentation, since rain falls at 0.34 of Earth's speed [read:
`worlds.tex`]; and for clocks set in seconds or days. Simplified Betts–Miller's Earth relaxation of 2 h scales to 12 h
on the Moon, inside the 11–27 h over which CM1 removes lunar instability, while the lunar runs keep 2 h [calc; read:
Terluna `research/decisions.md`, 2 November; `terluna_fixes.md`, row 12], and the lunar day scales to 4.9 Earth days
[calc]. An error within similarity shows on Earth as well, whereas an error outside it shows only off Earth and grows
with the departure from Earth's gravity, column mass or day [prop].

The table names one further cause. The Moon's T21 cell spans the equivalent of 27 km on Earth [calc], fine enough for
resolved ascent to take part of the convection scheme's place, as it does under the nearest closure tried, which
leaves 58–74% of the tropics' rain to large-scale condensation [read: `notes/exoplasim.md` on the paper's branch,
"The closures tried with simplified Betts–Miller convection"; prop]. A T21–T42 pair on the
Moon, about ×8 in cost, would test it [calc; prop].

| Cause | Comparison that separates it | Implicated if | Left unseparated |
|---|---|---|---|
| The GCM's closure: undiluted reference, humidity 0.7, 2 h, trigger | The Earth control against ERA5, by Palmer and Singh's zero-buoyancy diagnostic | ExoPlaSim's raining Earth tropics read near-zero effective entrainment, as the lunar design years do (−0.24 to 0.08 per e-folding of pressure), against ERA5's 0.15–0.4 per km [read: the dilution report, after Palmer and Singh 2025] | Which element errs, all of them tuned together |
| CM1's dilution and grid | CM1 on Earth at 1 km, the scaled twin of the lunar 6 km, and at 200 m | The 1 km run dilutes beyond ERA5's range and the 200 m run moves toward it; CM1's lunar band rates scale to 0.6–1.0 per km on Earth [calc] | The width of lunar plumes, whose cores fill one or two 6 km cells [read: the dilution report] |
| The box's ascent | Earth boxes, imposed and by the damped gravity wave (DGW); DGW against its own world's radiative–convective equilibrium, the test of Daleu et al. (2015) [lit] | Earth's imposed boxes rain within 10% of the forcing's rain, as 13 CRM runs did over TWP-ICE's active period [lit: Fridlind et al. 2012, to verify], where lunar ones rain 0.75–0.84 of it [read: paper `results.tex`]; or the lunar DGW leaves its reference while Earth's holds | Which method is right on the Moon |
| Microphysics at low gravity | The gravity pair under prescribed, scaled cooling [read: Terluna `climate/crm/README.md`, "The gravity pair"]; the family's gravities | The pair departs from similarity in dilution or in the rain evaporated (CM1 0.69, GCM 0.51 at sea [read: paper]), more as g falls | Morrison's Earth-calibrated ice at low gravity |
| Radiation | The pair, which removes it; the Moon at 1.0 against 1.2 atm, 17% less column [read: `lab/worlds/moon`; calc] | An excess survives the pair and grows with column mass | Errors in the reference spectroscopy that both models share |
| Surface exchange | One law over water in both already [read: paper `repairs.tex`]; the box's wind 0.72–0.81 of its target after midnight [read: Terluna `climate/crm/README.md`, branch `domain/climate`] | The twin repeats the shortfall | Little from the series; a lunar box nudged faster tests it [prop] |

**The steps, Earth first** [prop]. A GCM year costs 8.7 minutes on four threads [read: `terluna_fixes.md`], and the
boxes cost as in the first table.

| Step | Runs | 4-thread hours [calc] | Decision |
|---|---|---|---|
| 1. CM1's RCEMIP output at 300 K, at 1 km and 200 m [lit: Wing et al. 2020; the 200 m runs to verify], through the dilution report's zero-buoyancy inversion | None; a rights review first | <1 | Whether the Earth twin of the lunar grid dilutes as ERA5 does |
| 2. The Earth control with the Moon's GCM refinements, on the Moon's fifteen σ levels (lowest near 50 m [read: `terluna_fixes.md`, row 9]), beside Kuo | 2 × 10 y | 3 | Whether simplified Betts–Miller's warm band exists on Earth; if so, a closure refitted to ERA5 and scaled by H is admissible |
| 3. CM1 at 965 m under observed TWP-ICE forcing (period to verify) | 1 × 16 d | 3 | Whether the box machinery and the scaled grid reproduce observed rain and upper air |
| 4. Boxes forced by step 2 at a warm-pool sea and at tropical land, imposed and DGW | 4 × 12 d; 2 GCM y | 10 | Whether the pair passes the agreement test on Earth |
| 5. The gravity pair, each member then under DGW against its own radiative–convective equilibrium | Earth 60 d; Moon 360 d | 24 | The microphysics against similarity; the DGW's yardstick at lunar parameters |
| 6. The twin: ExoPlaSim, then sea boxes imposed and DGW | 1 × 10–20 y; 2 × 5 lunar days | 11–12 | Whether the sea's night-rain gap (GCM 50%, CM1 8.5–9.5% [read: paper `results.tex`]) needs land |
| 7. If step 5 departs: anchors at g 1.2 and 2.5 | 2 GCM; 4 boxes | 29 | Whether the departure grows as g falls |

The CM1 steps wait on stage 3, Terluna's DGW ported as patch 10 of the lab's CM1 series (17 November 2026;
`terluna_fixes.md`, row 13), with the weak temperature gradient beside it as patch 11 (18 November 2026), and steps 2, 4
and 6 on the GCM ports of `PLAN.md` step 2. Steps 1–6 take about 52 four-thread hours, three or four nights at the
eight-thread budget [calc].

**Checks ahead of the series** [prop]. A pass over the models on 9 November 2026 logged five entries that bear on
what the series would compare (`notes/defect_log.md`, B36–B39 and C22): the horizontal diffusion's Earth times, the
slab sea's 50 m, Morrison's warm rain at Earth's rates, the relaxation time of 2 h, and the Moon's monthly swing in
sunlight. One GCM run or one sea box of two lunar days sizes each of the first four: the mixed layer at 15 m, the
warm-rain factors at 0.166 and 0.34, the design scheme's relaxation time at 10 h, inside the grid's bound of about
11 h at T21 (section 3) and near the 12 h that gravity's similarity gives, a time Terluna ran only beside closures
with reference profiles of their own, and the diffusion times multiplied by 0.27. Since 29 November 2026 the
defect log also holds A15: PlaSim's conversion makes each damping time act over 27.3 times its stated length on the
Moon, the diffusion's 5.6 days for temperature over 153, so every lunar run on that conversion damped its smallest
scales and its top levels 27.3 times more slowly than its namelist states. Patch 23 of the lab's ExoPlaSim series (30 November
2026) converts the times with the sidereal day behind `damping_times`, off by default, and the diffusion's check then
runs with that switch on and the times multiplied by 0.27 (`models/exoplasim/README.md`, "The damping times at their
stated lengths (patch 23)"). The twin runs of 30 November 2026 sized the switch alone beside A14's fix, and its effect
is of the first order: 7.5 K of cooling within ten model years, the flow aloft nearly stopped and the sea site's rain
moved into the night (section 3, "The twin runs for A14 and A15"). Their follow-up separated the diffusion from the
top friction, which carries three quarters of that cooling, and an Earth control's spectra then placed the diffusion
at its stated times, acting as stated: the Moon's smallest waves turn over in about the time Earth's do, where the
factor 0.27 supposed equal winds on the two worlds (`notes/defect_log.md`, B36). The
sea's rain by time of day depends most directly on the mixed layer and the warm rain, so those two come first.
Terluna's records of 10 November add two facts about the sea's exchange [read: Terluna `research/decisions.md` at `59dcda1c`, lines
860–871]: its lake model puts a calm sea's surface at 37.1 °C in the hottest hours where the slab shows 30.9 °C, and
a year written every 6.5 hours shows the GCM's flow holding 1.13 times the speed of its 3-day mean vectors over
water, speed that a box nudged to the mean vector lacks in its surface exchange (`notes/cm1.md`, "The wind inside
the GCM's means").

**The series' limits.** If Earth passes and steps 5 and 6 implicate lunar physics, the lab learns which physics
matters, and with no observation of lunar convection it has no measure of which model represents it. Finer lunar grids
then remain, ×8 at 3 km and ×27 at 2 km [read: `terluna_fixes.md`]; GATE's cores, mostly under 2 km, translate to
under 12 km on the Moon [read: the dilution report], so several cells across a lunar core take about 1 km, ×216
[calc; prop]. Two limits hold whatever the outcome: errors common to both models stay invisible to their comparison,
and Earth's idealised benchmarks are wide, RCEMIP's models differing by up to 10 K at a height [lit: Wing et al. 2020,
to verify], so ERA5 and observed forcing give the sharp targets. Within the family, moreover, radius follows mass by
Sotin's relation, so g, H/R and the cell in scale heights change together [read: `waterworlds.md`; calc].

## 2. MITgcm, left out for now

This assessment dates from 9 November 2026. The later basin experiments used MITgcm for
the ocean while ExoPlaSim continued to compute the atmosphere.

| Package | Physics | Earth values compiled in checkpoint69s [read: Terluna's checkout, `ocean/src/MITgcm` on the research drive] | Convection independent of simplified Betts–Miller |
|---|---|---|---|
| atm_phys | Frierson's simplified Betts–Miller (2 h, humidity 0.8); gray radiation | GRAV 9.80, RADIUS, OMEGA (`constants_mod.F90`) | No: the family of Terluna's scheme [read] |
| aim_v23 | SPEEDY's mass flux, 6 h toward humidity 0.8; four bands; its level count from the grid (`NLEV = Nr`, `AIM_SIZE.h`), five in each of MITgcm's own set-ups (`verification/aim.5l_*`) | SOLC 342 W/m², hour constants; gravity from the core | In form; the Moon's 0.3 km layer needs more levels than those set-ups' five, and a retuning with them [read; int] |
| fizhi | Relaxed Arakawa–Schubert, Chou–Suarez radiation, Mellor–Yamada 2.5, Koster–Suarez land [read: MITgcm's documentation] | GRAV 9.81, S0 1,365, SDAY, YRLEN, CO2 355 ppm, SRFPRS 984.7 hPa (`getcon.F`) | Yes |

MITgcm's core reads gravity, radius, rotation, R and cp from namelists, and Terluna ran checkpoint69s unchanged on
the Moon's seas [read: Terluna `climate/ocean/README.md`]. No package resolves moist convection, so CM1 keeps its
place [read: `pkg/`]. The deep-atmosphere option runs in pressure coordinates, where a gravity profile is refused
("Variable gravity not yet implemented for P-coordinate", `model/src/config_check.F`) [read], so MITgcm could test the
shells' geometry in the paper's question of tall air, with gravity held constant [prop].

For the gap, atm_phys would relax its air toward the undiluted parcel as PlaSim's scheme does, aim_v23 would need more
levels and a retuning, and fizhi alone brings a full independent scheme, with the most Earth values to replace, a
port of weeks [prop]. Any third GCM sets its upper air by its own Earth-tuned convection, which the lab would audit as
it audited PlaSim's [prop], while PlaSim as Terluna patched it already switches among Kuo, simplified Betts–Miller
and a mass-flux scheme (`nprc`) [read: `plan.md`].

Terluna's tide run took 1.6 µs of core time per cell-step (3.6 h on four processes, 64,195 steps, 516,076 cells)
[read; calc]. At three to six times that, a 6 × 16 × 16 cubed sphere on 20 levels at 30-minute steps would take 10–20
minutes a model year on four cores, ExoPlaSim's order, as would aquaplanet and radiative–convective set-ups [calc;
untimed].

MITgcm's strengths for the lab lie in the ocean, where the ensemble has a 50 m slab [read]: sea ice; coupled
aquaplanets run for millennia and into multiple equilibria (Marshall et al. 2007; Ferreira, Marshall and Rose 2011)
[lit]; a non-hydrostatic ocean for the seas' night convection, on Terluna's list of next work [read]; tracer and
carbon packages [read]; and the cubed sphere. These would serve the ocean that carries heat sideways beneath a locked
world's day side, a possible later addition in `waterworlds.md` [read], once the forcing package's bulk formulas pass
the audit of Earth terms that Terluna names [read].

**When to weigh it again** [prop]. As the lab's ocean, when stage 12 or the seas need heat carried by water, with the
shells' geometry as a second use. For the gap, if steps 2–6 clear both convection schemes and leave PlaSim's core or
cell under suspicion, atm_phys on the cubed sphere, with simplified Betts–Miller held, becomes a test worth days of
porting. An independent scheme in a full GCM would set fizhi against Isca's relaxed Arakawa–Schubert with RRTM or
SOCRATES radiation [lit: Vallis et al. 2018], already in Terluna's table of candidates [read: Terluna
`climate/gcm/README.md`]. ROCKE-3D, whose SOCRATES radiation is validated for nitrogen–oxygen–water air at other
pressures [read: same], would come ahead of both once the machine's resources allow it.

## 3. The yardstick read again, 17 November 2026

Two studies on the lab's research drive read Terluna's existing output again, with no model run: a review of the
routes to closure (`agents/gap_alternatives/`, with the lead's corrections beside it) and four readings, each under
rules fixed before it was computed (`agents/gap_readings/`) [read]. They move the first step from the GCM's
convection to the coupling through which a CM1 box meets the GCM.

**The coupling sets the state CM1 works from.** By night the couplings hand the sea box air far apart, the GCM's
night beside them [calc: `gap_readings`, path 1]:

| Night means at the sea site | θe*_L (σ 0.85–0.50), K | θe_B (σ 1.0–0.85), K | B_L, K | Rain, mm/day |
|---|---|---|---|---|
| CM1 under the GCM's imposed ascent | 314.7 | 322.1 | +2.5 | 0.25 |
| CM1 carrying the GCM's weather | 316.6 | 322.6 | +1.1 | 0.55 |
| CM1 making its own ascent (DGW) | 327.8 | 328.1 | −3.4 | 1.68 |
| The GCM, written every 5.5 hours | 328.2 | 321.6 | −7.9 | 1.48 |

Under imposed ascent the box's free troposphere cools as the box spins up, by night 13.5 K below the GCM's in
saturation θe, and the box rains little under the imposed descent. Making its own ascent, the box keeps the GCM's free
troposphere, its boundary layer rises to that air's saturation θe, and it rains more after midnight than the GCM
[calc]. The night's dry box, the evening's dry air near the sea and the dilution study's target, a band about 3.5 K
below the fine undiluted parcel, all come from boxes under imposed ascent; under the DGW, CM1's raining band stands
0.15 K above its own parcel [calc; read: the dilution report]. The couplings' own consistency is therefore tested
before either model's convection changes again, as the review proposed in its path 2: the DGW measured against the
imposed box's own mean by local time, a weak-temperature-gradient coupling, and the DGW at the planet's scale [prop].
The second is patch 11 of the lab's CM1 series (18 November 2026), in the form Edman and Romps (2015) found
self-consistent, on the DGW's reference, time, lid and base [code; lit: Edman and Romps 2015, sections 3.1–3.4 read in
Edman's 2017 thesis].

**The GCM's convection starts at a buoyancy where neither CM1 nor Earth's tropics rain.** By B_L, the lower
troposphere's plume buoyancy of Ahmed and Neelin (2018) with its layers taken as shares of the surface pressure, the
GCM's rain picks up at −7.5 to −8.6 K at every site and in every run read, against CM1's −2.5 to +1.4 K and Earth's
pickup near nil [calc; lit: Ahmed and Neelin 2018, read in full]. Under the DGW, in the GCM's own free troposphere,
CM1's 72 outputs between −6.5 and −5.5 K rain 0.00–0.01 mm/day [calc]. The GCM's lowest level holds a θe 4.2 K above
its boundary layer's mean, where CM1's under the DGW stands within 0.5 K of its layer's, and the scheme lifts the
lowest level's air alone, so it fires on a moist surface layer beneath drier air; PlaSim's vertical mixing leaves the
vapour falling off through layers CM1 keeps uniform (defect log B32) [calc; int]. The GCM's candidates are a trigger
on the lower troposphere's buoyancy, with Earth's onset statistics as its evidence apart from the comparison, and the
boundary layer's mixing [prop].

**Ruled out or bounded** [calc]:
- **A downdraught** for the GCM's evening sub-cloud layer: its convection already removes 1.9–2.3 mm/day there, 25–55
  times CM1's resolved export, and the layer's state differs between the couplings.
- **Grid-point storms** behind the redesigns' large-scale condensation: the isolated cells ascend no faster than their
  neighbours.
- **The relaxation time:** the grid bounds it near 11 h at T21 (10.7 h from the year written every 6.5 hours), so the
  12 h that gravity's similarity gives lies just past the bound, and B39's run takes 10 h (`PLAN.md`, block 4,
  step 3).
- **The domain:** the radiative conditions under which small domains turn episodic (Seeley and Wordsworth 2021; Song,
  Abbot and Yang 2024, read in abstract) hold in the sea boxes, so a box of 192 km may be small for the night's rain,
  and a larger sea box comes before any verdict on the night [lit; prop].

Two of the review's claims fell to checks against the records (`agents/gap_alternatives/corrections.md`), and one of
Terluna's records counts the boundary layer's vapour twice in one row (`followups/report_subcloud.md`, its turbulence
row) [read; calc].

**After the readings, 18 November 2026.** Three pieces of work followed, and they leave the boundary layer's mixing
as the GCM's candidate. The trigger on the lower troposphere's buoyancy was studied offline, once a review of
Terluna's history had found that it repeats none of the efforts that failed there (`agents/trigger_study/`) [read;
calc]. Set at Earth's onset of rain, B_c = −0.52 K (Ahmed, Adames and Neelin 2020), the trigger shuts all of the
GCM's deep convection, the afternoon's with the night's, since the largest B_L in any record at the sea site is
−2.1 K, which is the failure of Terluna's closure (c). A threshold fitted to the GCM fails in the same way: its
convecting records stand at nearly the same B_L by day and by night, so a gate that stops the night's convection
stops the afternoon's [calc], and the trigger is set aside (`PLAN.md`, "Decisions"). A check of the layers
followed: taking the boundary layer by Terluna's sub-cloud rule, in place of the
readings' σ 1.0–0.85, moves θe_B and B_L by 0.5 K or less (`agents/subcloud_check/`), so the GCM's low buoyancy
belongs to its state, a lowest level 4–7 K above its boundary layer's mean θe beneath a warm free troposphere
[calc]. To test PlaSim's mixing under the forcing a CM1 box receives, the lab now holds a column that steps PlaSim's
own physics under the GCM's dynamics (`python/climate/gcm/plasim_column.py`, with patch 21 of the lab's ExoPlaSim
series writing the forcing). Given the GCM's state at each step, the column returns the GCM's physics bit for bit
(`lab/tests/test_plasim_column.py`). Run freely under the one-way forcing, it passed its rules over a lunar day of a
cold test run on the Moon and left the GCM at Earth's warm pool, its lowest level's vapour 0.5 g/kg off after 6–11
days with windows of 30 minutes to 6 hours (`lab/validation/column_replay.json`) [code; calc]. The mixing tests of
B32 therefore read a settled warm forcing run, which ran on 29 November 2026 (research drive,
`agents/column_forcing/`; `lab/validation/column_replay_warm.json`): three lunar days of the lab's GCM from Terluna's
year-49 state, two to adjust and one with patch 21's output on, on Terluna's turned surface and tilt, since the
lab's writer still gives the Moon today's orientation [code]. Under 2.5 h windows the column held that warm lunar
day at the turned sea site within every tolerance of its check, its night boundary layer 0.4 g/kg drier and its
boundary layer's θe after midnight 1.49 K below the GCM's against a tolerance of 1.5 K; joined to 25 h, the windows
broke five tolerances [calc]. From Terluna's state the lab's GCM, which lacks four parts of Terluna's physics,
warmed 0.15–0.25 K above Terluna's last lunar day and rained 15–22% more over the planet [calc].

**The mixing tests, 30 November 2026.** Under rules fixed beforehand, the column ran that lunar day six times at the
turned sea site: as the GCM ran, with PlaSim's mixing lengths halved, stretched by the square root of the gravity
ratio and by the ratio, with the diffusion's least wind-speed difference at 0.1 m/s, and with the full stretch and
that floor together (`lab/validation/column_mixing.json`; research drive, `agents/b32_mixing/`) [calc]. CM1's side
was read first, with one code for Terluna's four sea boxes [calc]:

| After midnight at the sea site | Mixed depth, km | Vapour's fall, 0.3 to 6.3 km, g/kg | Lowest level's excess over θe_B, K | Night's rain, mm/day |
|---|---|---|---|---|
| The lab's GCM, the forcing run | 4.26 | 5.73 | 5.52 | 0.35 |
| The column as the GCM ran | 4.64 | 5.25 | 5.25 | 0.35 |
| The column, lengths halved | 4.70 | 5.50 | 5.60 | 0.37 |
| The column, lengths × 2.46 | 4.42 | 5.66 | 4.84 | 0.07 |
| The column, lengths × 6.04 | 4.39 | 5.54 | 4.55 | 0.07 |
| The column, floor 0.1 m/s | 4.42 | 5.85 | 5.81 | 0.33 |
| The column, lengths × 6.04 and floor 0.1 m/s | 4.45 | 5.77 | 5.52 | 0.21 |
| CM1, the turned box (the tests' reference) | 3.24 | 3.64 | 2.77 | 0.17 |
| CM1, the design years' box, imposed ascent | 5.02 | 3.21 | 2.96 | 0.22 |
| CM1, the DGW box | 3.53 | 0.23 | −0.73 | 1.31 |
| CM1, the October box | 6.48 | 0.37 | 0.58 | 1.56 |

The night's mixed depth has no one sign across CM1's boxes, 3.2 to 6.5 km around the GCM's 4.3 km, so the depth that
defect B32 quotes belongs to the October box, and the measures on which every box parts from the GCM in one
direction are the vapour's fall and the lowest level's excess [calc]. Against the turned box, which stands at the
column's site under the turned climate one refit earlier, no variant closes half of the gap in the depth or in the
vapour's fall, the mark for proposing a GCM run: the full stretch closes 18% of the depth's gap and widens the
vapour's fall by 17% of its gap, and the lower floor widens it by 37% [calc]. The reason lies in where the lengths
act. After midnight the column's lowest 2.5 km convect, where the diffusivity changes by a factor of 2.2 over a
factor of 12 in length, and in the stable air above the full stretch raises the median diffusivity at 5–9 km from
0.03 to 0.1–1.6 m²/s, beside 2–3 m²/s of effective diffusivity for vapour in CM1's box, at either of which a layer
of 2 km takes longer to mix than the quarter lasts [calc]. The stretch does lower the lowest level's excess, by
0.4–0.7 K after midnight and 1.3–1.8 K in the morning, where it breaks two or three of the replay's tolerances
against the unchanged column while the afternoon keeps them all; and under the middle and the full stretch the
convection scheme, which fires in two events of the unchanged column's evening, never fires, the lowest levels
standing 0.1 g/kg drier before the first, so that the night's rain falls from 0.35 to 0.07 mm/day, past the turned
box's 0.17 mm/day [calc]. A column under one-way forcing keeps the GCM's dynamics, and the hours after midnight
fall 8 to 15 days after its start, so these are the mixing's effects over one lunar day at one site while the
circulation stays as it was [int]. PlaSim's own diffusion with gravity's lengths is therefore set aside, in the
column, as the way to CM1's night layer; the boundary layer's candidates that remained were a scheme that mixes
through the cloud-topped night layer, Terluna's nonlocal profile with entrainment among them, and the convection's
firing on the lowest level's air, which stopped in the stretched columns with 0.1 g/kg less vapour there
[int; prop]. The GCM run with the lengths changed was set aside on 30 November 2026, the tests giving no ground
for it.

**The nonlocal boundary layer, 30 November 2026.** Terluna's scheme joined the lab's ExoPlaSim series as patch 24,
off by default (`NPBL`; `models/exoplasim/README.md`, "The nonlocal boundary layer (patch 24)") [code], and the
column ran it over the same lunar day at the same site under rules fixed beforehand
(`lab/validation/column_nonlocal.json`; research drive, `agents/nonlocal_scheme/`). The mark took the two measures
on which every CM1 box parts from the GCM in one direction: a variant closes from one half to one and a half of the
gap to the turned box after midnight in the vapour's fall and in the lowest level's excess [calc]:

| After midnight at the sea site | Vapour's fall, 0.3 to 6.3 km, g/kg | Excess, K | Share of the gap closed: fall, excess |
|---|---|---|---|
| The column as the GCM ran | 5.25 | 5.25 | |
| The scheme whole | 3.88 | 3.02 | 0.85, 0.90 |
| Without the entrainment | 4.11 | 2.83 | 0.71, 0.98 |
| Without the countergradient flux | 3.80 | 3.11 | 0.90, 0.86 |
| The profile alone | 4.30 | 3.17 | 0.59, 0.84 |
| Whole, with gravity's lengths above the layer | 4.25 | 2.92 | 0.62, 0.94 |
| CM1, the turned box | 3.64 | 2.77 | |

Every variant meets the mark, and with the scheme whole the vapour of the lowest four levels stands within
0.3 g/kg of the turned box's [calc]. The scheme's depth after midnight, a median 4.4 km, reaches the top of the
layer whose vapour that box keeps uniform, so against it these measures call for no mixing driven from the cloud's
top; the DGW and October boxes, uniform past 6 km, stay 72–73% of the fall's gap away, the part that lies above a
surface-driven layer [int]. By day the same scheme carries both measures past the turned box's: the morning's
lowest level dries from 14.20 to 11.39 g/kg where CM1 holds 14.15, and the excess falls from 7.43 K to −0.06 K
against 5.38, the scheme's depth of 2.8 km standing above CM1's 1.9 km and the fifteen levels' interface at 1.8 km
joining the layer to 3.3 km to the mixed layer [calc]. The convection scheme fires in none of the variants'
evenings, the night's rain falling from 0.35 to 0.07 mm/day [calc]. The land site's unchanged column leaves the
GCM beyond the replay's tolerances in the afternoon, so the land was left unread [calc]. These are one lunar day's
effects at one site while the circulation stays the GCM's [int].

**The scheme in the GCM, 30 November 2026.** The met mark sent the scheme to the GCM: ten model years with the
scheme whole beside the twin runs' `base`, from one restart on one build and four processes, read over years 6 to
10 against the baseline's year-to-year spread (`lab/validation/gcm_nonlocal.json`; research drive,
`agents/nonlocal_gcm/`) [calc]. A first year on the build of 24 patches with the scheme off gave `base`'s year 1
byte for byte [code]. The global climate stays within the baseline's noise, 303.80 K against 303.96 K, with the
cloud cover up 0.016 and the rain up 1.2% [calc]. At the turned sea site the mark is met in the coupled run:

| The turned sea site, years 6 to 10 | Baseline | Scheme | CM1, the turned box | Share of the gap closed |
|---|---|---|---|---|
| After midnight: the vapour's fall, 0.3 to 6.3 km, g/kg | 6.70 | 4.58 | 3.72 | 0.71 |
| After midnight: the lowest level's excess, K | 6.96 | 4.30 | 2.77 | 0.63 |
| After midnight: B_L, K | −10.8 | −9.9 | +1.2 | 0.07 |
| After midnight: the mixed depth, km | 4.30 | 4.83 | 3.24 | −0.49 |
| Morning: the lowest level's vapour, g/kg | 16.77 | 16.25 | 14.15 | 0.20 |
| Afternoon: the lowest level's excess, K | 4.74 | 3.31 | 4.05 | 2.06 |
| Evening: the convective rain, mm/day | 0.54 | 0.09 | | |

The column's two day effects stay away by the rules' tests: the morning's lowest level dries by 0.51 g/kg,
marginal, where the column's dried by 2.8, and the evening's convective rain falls within the noise of a baseline
whose years run from 0.17 to 1.34 mm/day, though it is lower in each of the five years [calc]. The coupled run's
cost is the layer's depth: the mixed layer stands 1.0 to 2.1 km above the turned box's in every quarter, and at
the turned land box's ground the afternoon's rain halves, 30.8 to 15.8 mm/day [calc]. B_L, the measure in which the
gap's readings found the GCM's low buoyancy, moves by 0.9 K of 12 K: the scheme brings the lowest level's air to
its boundary layer's mean and leaves that mean as it was, with the free troposphere above it within a degree of
the baseline's, so the gap in buoyancy lies beyond the boundary layer's mixing [int]. Neither run reached balance, and the pair ran
under PlaSim's conversion of the damping times, an open question since the twin runs [calc]. Whether the scheme
becomes a setting of the Open Moon's runs, with what rule for the day's depth and under which damping, is the
author's decision [prop].

The coupling test itself stands ready as the study `open-moon-couplings` (`lab/studies/`): five sea boxes forced by
Terluna's present design climate, the imposed ascent, the DGW against the GCM's column, against the imposed box's
own mean and at the planet's scale, and the weak temperature gradient, at about 4.0 four-thread hours each on the
laptop and about 1.5 hours on 4 threads, or 1.0 on 8, on the compute machine by its first model day's timing
(`lab/validation/compute_machine_profile.json`). By the decision of 29 November 2026 the boxes write their
three-dimensional fields once a day and keep their newest two restarts, 2.6 GB a box by the lab's estimate
(`python -m worldlab plan open-moon-couplings`), and the domain means the test reads stay every 3 hours. The boxes
ran on 30 November 2026 (section 5).

**The twin runs for A14 and A15, 30 November 2026.** Four runs of the lab's GCM on the turned Open Moon, ten model years
each from Terluna's state at year 49, sized patch 22's step and patch 23's damping times from one baseline under rules
fixed beforehand (`lab/validation/twin_runs_a14_a15.json`; research drive, `agents/twin_runs/`) [code; calc]. They bear
on the gap in three ways. First, the baseline is the lab's GCM, which lacks four parts of Terluna's physics, and it left
Terluna's climate: by years 6 to 10 it stood 3.1 K above Terluna's years 45 to 49 with 30% more rain, still warming 0.15
K a year, so the GCM that the lab would set beside CM1 boxes forced from Terluna's climate is a warmer model than the
one that forced them [calc]. Second, A14's fix moved the gap's measures at the turned sea site within or near the noise
of a single grid point (B_L +0.46 K by night against an s of 0.24 K; the night's share of the rain 0.13 against the
baseline's 0.17, s 0.11) [calc]. Third, A15's fix moved every one of them: by night B_L rose from −10.2 to −6.5 K,
toward CM1's onset at −2.5 to +1.4 K, the lowest level's θe excess over its boundary layer's mean fell from 5.9 to 2.7
K, and the rain moved from the afternoon into the night, whose share rose to 0.79, in a climate 7.5 K colder than the
baseline's, still cooling, with half its column vapour and the flow aloft nearly stopped [calc]. The damping that every
lunar run so far stretched 27.3 times therefore ranks with the convection and the boundary layer among the GCM's
candidates [int]. The follow-up of the same day separated the fix's parts, carried the runs to year 30 and swept the
times (`lab/validation/twin_runs_a15_followup.json`): the top levels' friction carries about four fifths of the change
in B_L and all of the rain's move into the night, which sets in between 6.8 and 3.4 times the stated times, and by years
26 to 30 the run with the fix stands 10.5 K below the baseline with B_L at −5.7 K by night against −11.6 K [calc]. The
sea site's measures of the gap therefore hang on a top friction whose levels and times are PlaSim's preset for ten
levels. By the decision of 30 November 2026 the Open Moon's runs hold that friction at the lengths it acted over,
546.4 and 2,732 days under patch 23's conversion, with the diffusion at its stated times and the nonlocal boundary
layer on (`lab/studies/open-moon.toml`, `design_corrected`); the friction keeps its want of an anchor on the Moon,
and the rain's timing over the sea is read with that stated [int; prop]. One run of thirty model years checked
that configuration the same day (`lab/validation/open_moon_corrected.json`): at the sea site after midnight it
closes 104% and 73% of the gap to CM1's turned box in the vapour's fall and the lowest level's excess over years 6
to 10 and 44% and 47% over years 26 to 30, with a night share of the rain of 0.08 to 0.10 beside the baseline's
0.17 to 0.19 and the box's 0.08, a mixed layer 0.4 to 1.4 km deeper than the baseline's in every quarter, and a
global climate 0.71 K below the baseline's and still warming at year 30 [calc]. Beside these stand the readings of Terluna's turned run at the same grid point over years 45 to 49, by
the same definitions: B_L −8.9 K by night, an excess of 4.6 K, and a night share of the rain of 0.09 [calc].

## 4. The night's gap read indirectly, 30 November 2026

Three studies read the gap over the Near-side Sea at night without a model run, under rules fixed before their
numbers were read and two dated amendments (research drive, `agents/gap_indirect/`; reduced record
`lab/validation/gap_indirect.json`): its measures in pressure and in dimensionless form, the column's budgets of
energy and water, and the outside literature, each claim marked there as read, summarised or inferred. Their
sources are the forcing run's lunar day, the twin runs' years 6 to 10, the column's variants and Terluna's four
sea boxes, read in place.

**In pressure the depth dissolves and two measures survive.** Gravity makes a layer of one pressure ratio 6.04
times as deep as on Earth. After midnight the GCM's mixed depth of 4.3 km is 93 hPa, 7.6% of the surface
pressure and 0.70 km on Earth, inside the 0.54 to 1.07 km of CM1's four boxes, and the night's share of the rain,
16 to 36% in the GCM, lies inside the boxes' 8 to 58% [calc]. The vapour's fall between σ 0.994 and 0.889, which
stand at 0.05 and 1.0 km on Earth, and the lowest level's excess survive: 38% of the low value and 5.5 K in the
GCM against 1.5 to 26% and −0.7 to 3.0 K in the boxes [calc]. On the BOMEX trade-cumulus profile [lit: Siebesma
et al. 2003, its table read] the same two measures give 21% and 5.3 K, and a stratocumulus layer mixed to its
inversion gives a fall near nil, so Earth's marine layers span both models' nights [calc; int].

**The surface drives the models alike, and the mixing's efficiency parts them.** The convective velocity w* is
0.5 to 0.7 m/s and the turnover h/w* 1.8 to 2.5 h in every source, 18 to 25 minutes on Earth [calc]. Near a third
of the layer's depth K/(w* h) is 0.017 in PlaSim's diffusion, 0.019 with the lengths stretched, 0.075 in the
nonlocal scheme and 0.090 in CM1's reference box, where Holtslag and Boville's profile gives about 0.06, so
PlaSim's diffusion mixes at a quarter of similarity's strength and takes 6.6 turnover times to mix the lowest
third of its layer where CM1 takes 1.25 [calc; int]. CM1's boxes lose 11 to 22% of their rain flux below cloud in
the design climates' boxes, over a fall of 20 to 24 minutes that would take under 2 on Earth [calc].

**The night's rain is what radiation, the surface and the circulation leave.** Each column loses 140 to 190 W/m²
by radiation through the night and gains 4 to 16 W/m² from the surface, and the large-scale term, the residual
that closes the budget, carries every difference examined [calc]. The forcing run's circulation brings its night
column 175 W/m²; the reference box receives 109 W/m², cools at 42 W/m² and radiates 24 W/m² less [calc]. The three
boxes under imposed ascent stand 4 to 7 K below their own nudging target above the boundary layer and cool a
further 1.4 to 2.4 K each night at σ 0.5 to 0.2, where the DGW box holds its target within 0.2 K, rains
1.31 mm/day by night against their 0.2 and keeps its vapour uniform [calc]. A box's night therefore follows its
coupling by more than the GCM differs from the imposed boxes, as the intercomparison of coupled boxes and columns
found for rain under one forcing [lit: Daleu et al. 2015, abstract read], and the imposed boxes test the GCM's
night under air that has left the GCM's [int]. In the GCM the top levels' friction at its stated strength cuts
the night's import of heat by 53 W/m² and condensation rises by 42 W/m², rain from 0.41 to 1.86 mm/day: the rain's
move into the night under the friction is the column's answer to a weaker transport of heat from the day side
[calc; int].

**The literature bounds the question.** Huygens measured methane at one mole fraction from Titan's surface to
6.7 km [lit: Niemann et al. 2010, abstract read], while the mixed layers in its temperature profile are 0.3 to
2 km, the deepest a tenth of the scale height as on the Open Moon, under a thousandth of Earth's sunlight [lit:
Charnay and Lebonnois 2012, read; int]. Titan's and Venus's models reach the observed upper winds only with weak
dissipation, and one group names the damping layers near its model's top as a sink of angular momentum [lit: Lian
et al. 2025, read; Lebonnois et al. 2012, abstract read], which stands with the weak friction of the runs before
patch 23 and leaves the friction's value open [int]. Models with parameterised convection put the tropics' rain
ahead of its observed peak over land and sea, and large-eddy simulation reproduces the sea's night and
early-morning peak [lit: Mbengue et al. 2014, abstract read]; with the night's share of rain inside the boxes' own
range, that gives no verdict here [int]. Coarse grids and diffusive numerics over-mix across cloud-topped
inversions [lit: Stevens et al. 2005, by summary; an LES rerun of its case, read]; CM1's boxes run at 6 km with a
Louis-type boundary layer and a length stretched to 453 m, so their night layer is partly parameterised and its
eddies fall at the grid's limit [read: Terluna's case files; int].

**What follows.** On the mixing inside the boundary layer the evidence leans to CM1 and to patch 24, by
similarity; on the night's depth, rain and uniformity no verdict follows until the coupling is settled, which the
coupling study's five boxes test with one build and one forcing [int]. Three tests are the cheapest: the budget
and the box-less-target reading added to those five boxes, at no further machine time; CM1's own Earth cases,
`testcase = 4` (DYCOMS-II RF01) as shipped and with the boxes' set-up carried to Earth, and `testcase = 3`
(BOMEX), about 2 to 3 hours on 8 threads; and the reference box's quarter after midnight at a 2 km grid, about
2 hours [prop].

## 5. The coupling test's boxes, 30 November 2026

The five boxes of `open-moon-couplings` ran on the compute machine under the lab's runner, on the CM1 build with
patch 13, each for four solar days under Terluna's present design climate, and were read over solar days 2 to 4
under rules fixed before any box's output was read (`lab/validation/coupling_boxes.json`; research drive,
`agents/coupling_boxes/`) [code; calc]. The measures are the B32 tests' own, whose code returns that record's
numbers for Terluna's turned box with no difference, and two readings of section 4 joined by an amendment made
while the boxes ran: each box's budgets, and each box against its nudging target [calc].

| Solar days 2 to 4 | Rain, mm/day | Afternoon's rain | Night's rain | After midnight: mixed depth, km | Vapour's fall, 0.3 to 6.3 km, g/kg | Lowest level's excess, K | B_L, K |
|---|---|---|---|---|---|---|---|
| `sea_imposed`, the GCM's ascent imposed | 1.16 | 4.17 | 0.23 | 3.34 | 3.93 | 3.16 | +2.3 |
| `sea_dgw_self`, the wave against the imposed box's own mean | 0.12 | 0.49 | 0.00 | 2.68 | 3.32 | 3.64 | −2.4 |
| `sea_dgw`, the wave against the GCM's column | 0.15 | 0.23 | 0.17 | 4.34 | 2.10 | 2.71 | −13.3 |
| `sea_dgw_planet`, the wave at the planet's scale | 0.14 | 0.00 | 0.28 | 4.28 | 1.59 | 2.43 | −12.5 |
| `sea_wtg`, the weak temperature gradient | 0.00 | 0.00 | 0.00 | 4.15 | 3.99 | 3.95 | −14.2 |
| Terluna's turned box (section 3's reference) | 1.08 | 3.99 | 0.17 | 3.24 | 3.64 | 2.77 | +1.2 |
| The lab's GCM, the forcing run | | | 0.35 | 4.26 | 5.73 | 5.52 | |
| The lab's GCM, the twin runs' `base`, years 6 to 10 | 1.29 | | 0.41 | 4.30 | 6.70 | 6.96 | −10.8 |
| The forcing climate itself, Terluna's years 45 to 49 | 0.88 | | 0.12 | | | | −8.9 by night |

**The imposed box repeats Terluna's.** With the lab's writer, extraction and build, `sea_imposed` stands within
0.1 km, 0.3 g/kg and 0.4 K of Terluna's turned box in the three measures after midnight and within 0.2 mm/day in the
afternoon's rain [calc]. Its nighttime share approached the single global grid
point's share over years 45 to 49.
The atmospheric forcing for the imposed box used six sea cells over years 10 to 49.
Across those cells and years the nighttime share averaged 52.40% against 10.10% in CM1
on days three and four by the [original quarter test](open_moon_matched.md#rain-timing-amount-and-upper-air).

**The couplings part.** By the rules' three questions [calc]:

1. *Self-consistency fails.* The wave measured against the imposed box's own mean makes a descent of 3.1 mm/s
   between 0.5 and 10 km in the lunar day's mean, where the case imposes 1.1 mm/s, with a root-mean-square
   difference 2.35 times the imposed profile's own, and it rains 0.12 mm/day where the imposed box rains 1.16. The
   vapour's fall, the excess and the mixed depth after midnight agree within their tolerances or the boxes' own
   day-to-day spread; θe_B stands 4.7 K lower and B_L 4.8 K lower.
2. *The two forms of a box's own ascent part* in the ascent, 1.9 times the wave's own root mean square apart and
   of the other sign in the mean, with 10.5 mm/s of ascent in the afternoon under the weak temperature gradient
   against the wave's 4.1, and in the vapour's fall, 3.99 against 2.10 g/kg. Their rain agrees in being nearly
   nil.
3. *The length moves little.* At the planet's scale every reading stays within its tolerance of the footprint's,
   and the ascent's difference is 0.52 of the reference's root mean square against a mark of 0.5: the afternoon's
   ascent falls from 4.1 to 1.1 mm/s and the afternoon's rain goes.

**A box that makes its own ascent dries.** All four lose column vapour through the run, from 314 to 331 kg/m² at their
first output to 195 to 228 at their last, still falling in the last solar day, and their rain falls toward nil: by
solar day 0.38, 0.62, 0.29 and 0.00 mm/day under the wave, 0.11, 0.47, 0.24 and 0.04 at the planet's scale, 5.43,
0.18, 0.15 and 0.10 against the imposed box's mean, and under the weak temperature gradient no output of the 944 holds
more than 0.05 mm/day [calc]. Terluna's wave box of the design years rained 1.3 to 1.7 mm/day by night under an
earlier forcing climate and an earlier form of the wave, so the two results differ in forcing and in the coupling's
form together [read; int]. None of the four had settled in four solar days, and the last solar day of the two wave
boxes against the GCM's column holds a mixed layer 6.1 and 7.5 km deep, so the window's depth for those boxes averages
a drift [calc]. Coupled boxes are known to hold a dry state beside a raining one under one forcing (section 4's
reading of the intercomparisons), and these runs leave open whether the lab's boxes approach that state or a slower
balance [lit; int].

**The split of section 4 belongs to the coupling.** The imposed box stands 4.8 K below its nudging target at σ 0.85 to
0.5 and 6.3 K below at σ 0.5 to 0.2 by night, and cools a further 0.8 and 1.9 K through each night, as Terluna's three
boxes under imposed ascent do; each of the four boxes that make their own ascent holds its target in those two bands
within 0.4 K by night and by day [calc]. The reference of question 1 is therefore a state 5 to 6 K colder aloft than
the GCM's: `sea_dgw_self` holds that colder air, as a wave box holds any target, and still returns neither the imposed
box's ascent nor its rain, so the imposed box's state is one that its prescribed table maintains and that a wave
against the same air leaves [int].

**The budgets name the terms.** By night the imposed box loses 168 W/m² by radiation and cools at 51 W/m², and
the large-scale term brings 106 W/m², of which CM1 books −28 for the imposed ascent and −10 for the nudging, the
remaining 139 W/m² being the table's prescribed heating with the closure's errors. The boxes against the GCM's
column radiate 185 to 195 W/m², and their own descent returns 156 to 185 W/m², which CM1 books within 3 W/m² of the
residual; `sea_dgw_self` radiates 167 W/m², gains 88 W/m² from its descent and cools at 75 W/m², as its reference
does through the night. The large-scale term carries the night's difference between `sea_dgw` and `sea_imposed`,
+66 W/m², and the night's export of vapour is 6 to 7 mm/day in every box that makes its own ascent against 3.8 in
the imposed box. By day the imposed box condenses 60 W/m², 2.08 mm/day, against a large-scale cooling of
106 W/m², where the others condense 0 to 7 W/m²: the afternoon's rain of the imposed box is the answer to the
table's prescribed cooling and moistening, which no box that makes its own ascent reproduces [calc; int].

**What the test leaves standing.** After midnight every box, under every coupling, keeps a smaller vapour's fall,
1.6 to 4.0 g/kg, and a smaller excess of the lowest level, 2.4 to 4.0 K, than the lab's GCM, 5.7 to 6.7 g/kg and
5.5 to 7.0 K, so the two measures on which every one of Terluna's boxes parted from the GCM hold across the
couplings under one build and one forcing [calc]. The mixed depth, B_L and the rain follow the coupling: B_L runs
from +2.3 K under imposed ascent to −14.2 K under the weak temperature gradient, the GCM's −8.9 to −10.8 K between
them, and the night's rain from nil to 0.28 mm/day [calc]. A verdict on the night's rain, its timing or the depth
therefore waits on a coupling that holds both the GCM's air and its water, which none of the five does: the
imposed box keeps the GCM's rain under air 5 to 6 K too cold aloft, and the boxes that keep the GCM's air dry out
[int]. The boxes were forced by Terluna's present design climate, whose damping acts by PlaSim's conversion; the
twin runs of the same day found that the lab's GCM, its climate and the timing of its rain at this site follow
the friction on its top levels (defect A15), so the forcing itself carries that open setting, and nothing here is
a statement about the Moon's real climate [int].

## 6. The closure read on Earth, 1 December 2026

The first table's test of the GCM's closure ran on the compute machine in a first form. The twin runs' Earth control
(T21, ten levels, 4 processes, first-run calibrations, ten model years from a cold start, daily means) ran once more
with `switches.convection = "betts_miller"` at the lab's defaults: 2 h, a reference humidity of 0.7, an undiluted
parcel, the default depth share and the shallow cap. The pair shares its executable and, `rainmod_namelist` apart,
every input file's bytes, and the new run took 17.4 minutes of wall time [code; calc]. Both Earth runs and the twin
runs' lunar `base` were read over years 6 to 10 by the dilution report's form of Palmer and Singh's diagnostic, under
rules fixed before any output was read (`lab/validation/earth_convection.json`; research drive,
`agents/earth_convection/`). A column is a sea point within 20° of the equator whose interval mean, one day on Earth
and 2.98 days on the Moon, rains at least 5 mm/day, and the study's array code returns the report's own Python within
10⁻¹¹ on 200 columns of each run [calc]. ERA5's values are the ones the report read from Palmer and Singh (2025): at
850 to 500 hPa, 0.154 per km by their fit across columns and 0.15 to 0.4 per km around their histogram, 1.27 and 1.23
to 3.29 per e-folding of pressure [lit: read in the dilution report; no reanalysis data were handled].

| Years 6 to 10 | Columns (share of sea-point intervals) | Rain within 20°, mm/day (convective share) | 850–500 hPa, per km: median (quartiles); mean column | σ 0.85–0.5, per e-folding: median (quartiles); mean column |
|---|---|---|---|---|
| Earth, simplified Betts–Miller | 160,673 (0.23) | 6.17 (0.92) | −0.051 (−0.088, −0.014); −0.051 | −0.31 (−0.63, −0.04); −0.33 |
| Earth, Kuo | 226,425 (0.32) | 5.49 (0.95) | −0.007 (−0.034, 0.027); −0.005 | −0.02 (−0.24, 0.29); −0.00 |
| Open Moon, the twin runs' `base` | 21,090 (0.15) | 4.48 (0.86) | | −0.60 (−1.17, 0.16); −0.47 |
| Open Moon, Terluna's design years [read: the dilution report] | | | | −0.24 to 0.08 |
| ERA5 [lit] | | | 0.154; 0.15 to 0.4 | 1.27; 1.23 to 3.29 |

**By the rule the closure is implicated, and Kuo's scheme with it.** At 850 to 500 hPa the Betts–Miller run's median
and its mean column both read −0.051 per km, below the rules' mark of 0.075 per km, half of ERA5's lower end, and at σ
0.85 to 0.5 its −0.31 per e-folding lies between the −0.60 of the lab's `base` and the report's lunar −0.24 to 0.08
[calc; read]. The Kuo control reads −0.007 per km, and since the two medians differ by 0.044 per km, less than the
wider interquartile range of 0.074, the rules assign the reading to PlaSim's raining tropics at this resolution under
either scheme [calc]. Across columns the principal axis, the form of ERA5's fit, is −0.26 per km under Betts–Miller
and −0.03 under Kuo against ERA5's +0.154 [calc]. The near-zero rate of the lunar runs is therefore one the model
shows on Earth as well, where ERA5 gives the rate, and the error lies inside similarity [int].

| Mean column of the columns read; level, hPa | 830 | 705 | 571 | 440 | 319 | 212 |
|---|---|---|---|---|---|---|
| Betts–Miller: air less the undiluted parcel, K | −0.3 | +0.3 | +1.0 | +1.8 | +2.1 | +1.6 |
| Kuo: air less the undiluted parcel, K | −0.8 | −1.0 | −0.9 | −0.6 | +0.4 | +1.8 |
| Zero-buoyancy state at ERA5's fit less that parcel, at the Betts–Miller column's humidity, K | −0.2 | −0.9 | −2.1 | −4.0 | −6.3 | −10.1 |
| The same at 0.15 and at 0.4 per km, K | −0.2, −0.7 | −0.9, −2.4 | −2.1, −5.4 | −3.9, −9.5 | −6.1, −14.8 | −9.9, −22.1 |
| The scheme's one-step parcel less the finely integrated one, K | +0.5 | +1.6 | +2.0 | +3.4 | +4.0 | +4.0 |

**In kelvin the missing dilution has the size of the lunar gap.** The parcel of the table is the report's fine one,
lifted from the lowest level by PlaSim's thermodynamics in 16 steps a layer. Between 571 and 319 hPa the Betts–Miller
run's raining air stands 1.0 to 2.1 K above it, where the zero-buoyancy state at the column's own humidity (0.70 in
the layer, where the report derives about 0.83 for ERA5's columns) lies 2.1 to 6.3 K below it at ERA5's fit, so the
air is 3.1, 5.8 and 8.4 K warmer at 571, 440 and 319 hPa than the zero-buoyancy state at the fit, and 6.4 to 16.9 K
warmer than the state at the range's upper end [calc]. Read the same way, with the fit carried to the Moon per e-folding, the lunar `base`
stands 3.8, 5.3 and 6.3 K above its own zero-buoyancy state at σ 0.567, 0.437 and 0.317 [calc]. Those excesses are of
the size of the 5 to 9 K that separate the two models in the Open Moon's upper air where convection is active, the GCM
the warmer (section 5), so an undiluted closure alone can produce a warm excess as large as the gap; CM1's own
dilution at 6 km is still to be judged against ERA5 by the first table's second row [int].

**The one-step lift and the heat of sublimation add to the absent mixing.** The scheme lifts its parcel one
layer a step, and on ten levels that parcel is 2.0 to 4.0 K warmer than the finely integrated one between 571 and
212 hPa, 2.3 K over the three levels from 705 to 440 hPa against 1.3 K over the same band of σ on the Moon's fifteen
levels; the Betts–Miller air lies between the two parcels, and the Kuo control's lies 0.6 to 1.0 K below the fine one
up to 440 hPa [calc]. PlaSim's parcel also takes the latent heat of sublimation below 273.16 K, which the
diagnostic, written without fusion, reads as a negative rate [read: the dilution report; int]. A negative median
thus means air more stable than an undiluted adiabat of liquid water alone, and the test leaves unseparated which
element of the reference errs: the absent mixing, the one-step lift, the reference humidity or the 2 h [int].

**Limits.** Ten levels put three inside 850 to 500 hPa. Both Earth runs were still warming under first-run
calibrations, the global mean surface from 295.0 to 296.6 K under Kuo and from 299.1 to 300.6 K under Betts–Miller
across years 6 to 10, so the columns belong to an unsettled climate, read in one realization of each run [calc]. A
day's humidity is the mean of two instants (defect A10), a column is a T21 cell's mean, 5.6° wide, and ERA5's values
are literature values read from a report, applied above 500 hPa, beyond the layer they were fitted on, in the
zero-buoyancy profile. Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. The Earth control is the place to set the scheme's mixing before the lunar runs take it:
the same run with `parcel_mixing` at ERA5's 1.27 per e-folding and at the two ends of its range, with `mixing_steps`
above 1, and on fifteen levels, each of the order of this run's 17 minutes on 4 processes and each read by these
rules. Section 7 reads four of these runs: the fit on one and on four mixing steps, the histogram's mode and the
range's upper end.

## 7. A mixing parcel read on Earth, 1 December 2026

Section 6's Betts–Miller Earth run ran four more times on the compute machine with the scheme's parcel mixing, a
setting no earlier run had used: `EPS_BM` (the lab's `betts_miller.parcel_mixing`) at ERA5's fit of 1.27 per e-folding
of pressure, at the 2.1 of its histogram's mode and at the 3.29 of its range's upper end, each with the parcel crossing
a layer in four steps (`NSUB_BM`, the lab's `betts_miller.mixing_steps`), and at 1.27 once more in one step. Each run
holds the undiluted run's executable and input bytes, two entries of `rainmod_namelist` apart, and the four computed
side by side through all ten years in 22 minutes of wall time [code; calc]. They were read by section 6's columns,
layers, years and diagnostic under an addendum to its rules, fixed before any of their output was read
(`lab/validation/earth_convection_mixing.json`; research drive, `agents/earth_mixing/`). The addendum places a run
inside the measured range where its median and its mean column at 850 to 500 hPa both lie between 0.15 and 0.4 per km,
and it names as the cost each run's difference from the undiluted run over years 6 to 10.

| Years 6 to 10 | Columns (share of sea-point days) | 850–500 hPa, per km: median (quartiles); mean column | Per e-folding: median; mean column | Layer's relative humidity | By the rules |
|---|---|---|---|---|---|
| Kuo | 226,425 (0.32) | −0.007 (−0.034, 0.027); −0.005 | −0.06; −0.04 | 0.73 | near the undiluted reading |
| Betts–Miller, undiluted parcel | 160,673 (0.23) | −0.051 (−0.088, −0.014); −0.051 | −0.44; −0.44 | 0.70 | near the undiluted reading |
| 1.27 per e-folding, one step | 139,711 (0.20) | 0.107 (0.061, 0.146); 0.087 | 0.93; 0.76 | 0.69 | diluted below the range |
| 1.27 per e-folding, four steps | 108,103 (0.15) | 0.170 (0.080, 0.237); 0.135 | 1.46; 1.16 | 0.69 | split |
| 2.1 per e-folding, four steps | 95,058 (0.13) | 0.212 (0.091, 0.313); 0.173 | 1.81; 1.48 | 0.69 | inside the range |
| 3.29 per e-folding, four steps | 88,414 (0.12) | 0.273 (0.128, 0.408); 0.233 | 2.31; 1.98 | 0.70 | inside the range |
| ERA5 [lit] | | 0.154; 0.15 to 0.4 | 1.27; 1.23 to 3.29 | about 0.83 [read: section 6] | |

**By the rules the fit on four steps is split, and the runs at 2.1 and 3.29 per e-folding lie inside the range.** With
1.27 per e-folding on four steps the median reads 0.170 per km, inside ERA5's 0.15 to 0.4, while the mean column
reads 0.135 per km, under the lower end, so the rules draw no verdict for the fit; at 2.1 and at 3.29 per e-folding
both values lie inside the range [calc]. The reading rises with the setting, though by less than the setting does:
settings in the ratio 1 : 1.65 : 2.59 return medians of 1.46, 1.81 and 2.31 per e-folding and mean-column values of
1.16, 1.48 and 1.98, and a straight line between the first two runs puts the mean column at 0.15 per km near 1.6 per
e-folding [calc]. Across columns the principal axis, the form of ERA5's fit, stays negative, at −0.29 to −0.30 per km
on four steps beside the undiluted run's −0.26 and ERA5's +0.154, so the mixing raises the columns' rates together
and leaves the slope among them where it was [calc; int].

| Level, hPa | 830 | 705 | 571 | 440 | 319 | 212 |
|---|---|---|---|---|---|---|
| Mean column's air less the zero-buoyancy state at ERA5's fit, K: Kuo | −0.5 | 0.0 | +1.1 | +2.9 | +5.8 | +10.4 |
| Betts–Miller, undiluted parcel | 0.0 | +1.2 | +3.1 | +5.8 | +8.4 | +11.7 |
| 1.27 per e-folding, one step | 0.0 | +0.8 | +1.7 | +2.8 | +4.1 | +6.1 |
| 1.27 per e-folding, four steps | −0.2 | +0.2 | +0.9 | +1.2 | +2.0 | +3.6 |
| 2.1 per e-folding, four steps | −0.3 | −0.2 | +0.2 | +0.2 | +0.6 | +1.9 |
| 3.29 per e-folding, four steps | −0.3 | −0.4 | −0.7 | −1.0 | −0.8 | +0.6 |
| Columns' mean air less the fine undiluted parcel, K: Kuo | −0.8 | −0.9 | −0.8 | −0.5 | +0.5 | +1.9 |
| Betts–Miller, undiluted parcel | −0.2 | +0.4 | +1.1 | +1.9 | +2.3 | +1.9 |
| 1.27 per e-folding, one step | −0.2 | −0.2 | −0.6 | −1.2 | −2.0 | −3.9 |
| 1.27 per e-folding, four steps | −0.4 | −0.8 | −1.2 | −2.7 | −4.0 | −6.1 |
| 2.1 per e-folding, four steps | −0.5 | −1.0 | −1.9 | −3.5 | −5.2 | −7.3 |
| 3.29 per e-folding, four steps | −0.5 | −1.2 | −2.7 | −4.5 | −6.3 | −7.9 |

**In kelvin the warm excess falls from 3 to 8 K to 1 to 2 K at the fit on four steps, and below 1 K at 2.1 per
e-folding.** Between 571 and 319 hPa the undiluted run's mean column stands 3.1 to 8.4 K above the zero-buoyancy state
at ERA5's fit of 0.154 per km; with 1.27 per e-folding on four steps the excess is 0.9 to 2.0 K, with 2.1 it is 0.2
to 0.6 K, and with 3.29 the air lies 0.7 to 1.0 K below that state while it stays 2.4 to 7.1 K above the state at
0.4 per km [calc]. Each state is computed at its run's own humidity, and the layer's relative humidity holds at 0.69
to 0.70 in every Betts–Miller run, beside the scheme's reference humidity of 0.7, where the dilution report derives
about 0.83 for ERA5's columns [calc; read: section 6]. The mixing therefore brings the temperature profile to the
measured rate in air that stays drier than ERA5's [int].

**Four steps a layer change the reading by as much as a higher rate does.** At 1.27 per e-folding one step a layer
returns 0.107 per km in the median and 0.087 per km on the mean column, diluted below the range, and four steps add
0.063 and 0.047 per km. Since the wider interquartile range is 0.157 per km, the rules place the step's effect within
the spread across columns [calc]; the same four steps nonetheless move the run from one row of the rules to another,
cool the raining air by a further 0.7 to 2.1 K against the fine parcel between 571 and 212 hPa, and add more to the
median than the 0.042 per km gained from 1.27 to 2.1 per e-folding [calc]. Because the runs took one and four steps
alone, the count at which the reading settles is open, and a value of `parcel_mixing` has its meaning only together
with its `mixing_steps` [int].

| Years 6 to 10; in brackets, the difference from the undiluted run | Surface temperature, K | Rain, mm/day | Column vapour, kg/m² | Cloud cover | Net flux at the top, W/m² | Rain within 20°, mm/day (convective share) | Surface temperature in years 6 and 10, K |
|---|---|---|---|---|---|---|---|
| Kuo | 295.9 (−4.1) | 3.75 (−0.68) | 49.9 (−16.6) | 0.500 (+0.045) | +1.87 (0.00) | 5.49 (0.95) | 295.0, 296.6 |
| Betts–Miller, undiluted parcel | 299.9 | 4.43 | 66.5 | 0.455 | +1.86 | 6.17 (0.92) | 299.1, 300.6 |
| 1.27 per e-folding, one step | 299.5 (−0.5) | 4.41 (−0.01) | 61.1 (−5.5) | 0.438 (−0.017) | +3.52 (+1.65) | 6.19 (0.98) | 297.9, 300.9 |
| 1.27 per e-folding, four steps | 297.4 (−2.5) | 4.15 (−0.28) | 52.2 (−14.3) | 0.473 (+0.018) | +2.31 (+0.44) | 5.84 (0.97) | 296.4, 298.3 |
| 2.1 per e-folding, four steps | 295.5 (−4.4) | 4.04 (−0.39) | 46.1 (−20.5) | 0.493 (+0.038) | +1.77 (−0.09) | 5.66 (0.95) | 294.7, 296.3 |
| 3.29 per e-folding, four steps | 293.7 (−6.2) | 3.87 (−0.55) | 40.5 (−26.0) | 0.506 (+0.051) | +1.23 (−0.64) | 5.39 (0.93) | 293.1, 294.3 |

**The cost is a colder and drier model Earth, with less tropical rain that falls on fewer, heavier days.** The first
five columns are global means weighted by area, read from all six runs' raw output by one routine [calc]. Over years 6
to 10 the fit on four steps is 2.5 K colder at the surface than the undiluted run, holding 14.3 kg/m² less vapour of
66.5, raining 0.28 mm/day less of 4.43 and carrying 0.018 more cloud cover, and the differences grow with the rate to
6.2 K, 26.0 kg/m², 0.55 mm/day and 0.051 at 3.29 per e-folding [calc]. Within 20° of the equator the rain at the three
rates on four steps falls from the undiluted run's 6.17 mm/day to 5.84, 5.66 and 5.39 mm/day while its convective
share rises from 0.92 to 0.97, 0.95 and 0.93; the sea-point days that pass 5 mm/day fall to 0.67, 0.59 and 0.55 of the
undiluted run's count, and those days rain 37 to 38 mm/day against 26.6 [calc]. With the mixing the Betts–Miller run's
global means approach the Kuo control's: at 2.1 per e-folding the surface is 0.3 K colder than the Kuo control's 295.9
K and the vapour 3.8 kg/m² below its 49.9 [calc]. Whether the colder state is a loss depends on calibrations still to
be made, since every run here uses first-run calibrations and is still warming from its cold start. The fit on one
step warms fastest, by 3.0 K across years 6 to 10 under a net gain of 3.5 W/m² at the top, and ends year 10 warmer
than the undiluted run, so each difference in the table is one between two unsettled climates [calc; int].

**Limits.** Ten levels put three inside 850 to 500 hPa. Each run is one realization from a cold start under first-run
calibrations, still warming by 1.2 to 3.0 K across years 6 to 10, and a difference between two runs holds the scheme's
effect together with the runs' own variability [calc]. As the runs differ in climate, the columns read differ in place
and in count. ERA5's values are literature values read from a report, carried to `EPS_BM` at the 8.22 km per e-folding
of ERA5's layer; the scheme mixes from the lowest level upward and the diagnostic's parcel above the condensation
level; and each zero-buoyancy state is taken at the model's own humidity, with ERA5's rate applied above the layer it
was fitted on. The first study's check of the array code against the report's Python stands as it was made, the same
code having read these runs. Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. Before the lunar runs take a mixing rate, the Earth control can settle three things, each
run of the order of 22 minutes on 4 processes: the step count at which the reading stops moving, by 8 and 16 steps at
1.27 and at 2.1 per e-folding; the reference humidity, since `RH_BM` of 0.7 holds the layer drier than the 0.83
derived for ERA5 and the zero-buoyancy state follows the humidity; and a settled climate, by runs long enough to end
the warming, against which the calibrations are then set with the mixing on. The fifteen-level run of section 6 stays
open. Section 8 repeats this section's runs on the control whose Rayleigh coefficient is restored, and reads them
against the observed Earth.

## 8. The mixing parcel on the corrected control, read against the observed Earth, 2 December 2026

Sections 6 and 7 stood on a control that ran about 8 K warm, since under a star file `solarini` computes a Rayleigh
coefficient of 0.2738 for the unfiltered Sun where PlaSim's Earth value is 1.0; with `RAYSCALE` at the reciprocal,
3.6522, the control under Kuo's scheme holds 290.81 K over years 6 to 10 [read: defect log B16;
`lab/validation/earth_control_warmth.json`]. On that corrected control the simplified Betts–Miller scheme ran four
times on the compute machine at the lab's defaults: once with an undiluted parcel (`EPS_BM` 0, one step) and once
each with `EPS_BM` at 1.27, 2.1 and 3.29 per e-folding of pressure on four mixing steps. Each run holds the corrected
Kuo run's executable and input bytes, `rainmod_namelist` apart, each printed a Rayleigh coefficient of 0.999994 in a
two-step copy, and the four computed side by side through all ten years in 22 minutes of wall time [code; calc]. The
four runs and the corrected Kuo run were read by section 6's columns, layers, years and diagnostic and by section 7's
marks, under an addendum fixed before any output of the new runs was read
(`lab/validation/earth_convection_corrected.json`; research drive, `agents/earth_corrected/`). The addendum adds the
comparison the warm control had ruled out: nine global and tropical means of each run beside the observed Earth, with
the corrected Kuo run, the released model's own scheme, as the yardstick.

| Years 6 to 10 | Columns (share of sea-point days) | 850–500 hPa, per km: median (quartiles); mean column | Per e-folding: median (quartiles); mean column | Layer's relative humidity | By the rules | Less its twin on the uncorrected control, per km: median; mean column |
|---|---|---|---|---|---|---|
| Kuo, the corrected control | 214,044 (0.30) | −0.046 (−0.095, −0.008); −0.041 | −0.38 (−0.80, −0.06); −0.35 | 0.76 | near the undiluted reading | −0.038; −0.036 |
| Betts–Miller, undiluted parcel | 173,202 (0.24) | −0.058 (−0.095, −0.030); −0.070 | −0.50 (−0.81, −0.26); −0.60 | 0.69 | near the undiluted reading | −0.007; −0.019 |
| 1.27 per e-folding, four steps | 108,370 (0.15) | 0.168 (0.077, 0.228); 0.125 | 1.42 (0.65, 1.92); 1.05 | 0.69 | split | −0.002; −0.010 |
| 2.1 per e-folding, four steps | 98,016 (0.14) | 0.227 (0.108, 0.313); 0.176 | 1.91 (0.90, 2.63); 1.47 | 0.69 | inside the range | +0.016; +0.003 |
| 3.29 per e-folding, four steps | 91,159 (0.13) | 0.295 (0.139, 0.421); 0.240 | 2.45 (1.15, 3.51); 1.99 | 0.70 | inside the range | +0.022; +0.007 |
| ERA5 [lit] | | 0.154; 0.15 to 0.4 | 1.27; 1.23 to 3.29 | about 0.83 [read: section 6] | | |

**The correction leaves each Betts–Miller run in the row section 7 gave its twin.** On the corrected control the runs
at 2.1 and 3.29 per e-folding lie inside ERA5's 0.15 to 0.4 per km with both values, the fit of 1.27 per e-folding
stays split, its median of 0.168 per km inside the range and its mean column's 0.125 per km under the lower end, and
the undiluted run reads −0.058 and −0.070 per km [calc]. Although the corrected runs are 4.1 to 5.8 K colder at the
surface than their twins, their medians differ from the twins' by −0.007 to +0.022 per km and their mean columns by
−0.019 to +0.007 per km, so the reading at a given setting belongs to the scheme and its mixing far more than to the
climate it runs in [calc; int]. The Kuo run alone moved: its median fell from −0.007 to −0.046 per km while its
layer's relative humidity rose from 0.73 to 0.76, so that on the corrected control the released scheme reads below
zero beside the undiluted Betts–Miller parcel [calc]. Across columns the principal axis stays negative in every run, from −0.03 per km under
Kuo and −0.24 with the undiluted parcel to −0.31, −0.35 and −0.39 per km at the three rates, beside ERA5's +0.154
[calc].

| Level, hPa | 830 | 705 | 571 | 440 | 319 | 212 |
|---|---|---|---|---|---|---|
| Mean column's air less the zero-buoyancy state at ERA5's fit, K: Kuo, the corrected control | −0.4 | +0.1 | +1.0 | +3.2 | +5.7 | +9.7 |
| Betts–Miller, undiluted parcel | +0.2 | +2.0 | +3.8 | +6.2 | +8.5 | +11.7 |
| 1.27 per e-folding, four steps | 0.0 | +0.3 | +0.8 | +1.4 | +2.4 | +4.0 |
| 2.1 per e-folding, four steps | −0.2 | −0.2 | 0.0 | +0.1 | +0.8 | +2.3 |
| 3.29 per e-folding, four steps | −0.4 | −0.6 | −0.9 | −1.1 | −0.4 | +1.4 |
| Columns' mean air less the fine undiluted parcel, K: Kuo, the corrected control | −0.6 | −0.7 | −0.7 | +0.5 | +1.2 | +3.2 |
| Betts–Miller, undiluted parcel | 0.0 | +1.0 | +1.7 | +2.5 | +2.7 | +2.7 |
| 1.27 per e-folding, four steps | −0.2 | −0.6 | −1.2 | −2.0 | −3.0 | −4.1 |
| 2.1 per e-folding, four steps | −0.4 | −1.0 | −1.9 | −3.1 | −4.3 | −5.1 |
| 3.29 per e-folding, four steps | −0.5 | −1.4 | −2.6 | −4.1 | −5.1 | −5.2 |

**In kelvin the warm excess of 4 to 8 K falls to 1 to 2 K at the fit and under 1 K at 2.1 per e-folding, as on the
warm control.** Between 571 and 319 hPa the undiluted run's mean column stands 3.8 to 8.5 K above the zero-buoyancy
state at ERA5's fit of 0.154 per km and the corrected Kuo run's 1.0 to 5.7 K above it; with 1.27 per e-folding on
four steps the excess is 0.8 to 2.4 K, with 2.1 it is 0.0 to 0.8 K, and with 3.29 the air lies 0.4 to 1.1 K below
that state while it stays 2.0 to 6.3 K above the state at 0.4 per km [calc]. Each state is computed at its run's own
humidity, and the layer's relative humidity holds at 0.69 to 0.70 in every Betts–Miller run, beside the scheme's
reference humidity of 0.7 and the 0.76 of the Kuo run, where the dilution report derives about 0.83 for ERA5's
columns [calc; read: section 6]. The mixing thus brings the temperature profile to the measured rate in air that
stays drier than ERA5's, on the corrected control as on the warm one [int].

| Years 6 to 10; bold where the run lies nearer the observed value than the corrected Kuo run does; ° where the two distances differ by less than the years' range | Surface temperature, K | Column vapour, kg/m² | Rain, mm/day | Cloud cover | Absorbed sunlight, W/m² | Outgoing infrared, W/m² | Net at the top, W/m² | Sea ice, million km² | Surface of the sea points, 30° S–30° N, K | Nearer on |
|---|---|---|---|---|---|---|---|---|---|---|
| Observed Earth [lit; the last two read from PlaSim's climatology files] | 288 | 25 | 2.7 | 0.68 | 240.9 | 240.1 | +0.71 | 20.9 | 299.63 | |
| Kuo, the corrected control | 290.81 | 36.3 | 3.23 | 0.506 | 239.4 | 238.9 | +0.58 | 24.8 | 303.78 | the yardstick |
| Betts–Miller, undiluted parcel | 295.79 | 52.6 | 3.99 | 0.460 | 248.7 | 247.1 | +1.54° | 12.4 | 307.25 | 0 of 9 |
| 1.27 per e-folding, four steps | 291.52° | 37.0° | 3.52 | 0.484 | **242.3**° | 241.7° | **+0.60**° | **23.8**° | **303.58**° | 4 of 9 |
| 2.1 per e-folding, four steps | **289.75** | **32.6** | 3.42 | 0.493 | 239.4° | **239.3**° | +0.07° | 27.9 | **302.25** | 4 of 9 |
| 3.29 per e-folding, four steps | **288.14** | **29.4** | 3.31 | **0.508**° | 236.0 | 236.3 | −0.33 | 32.9 | **300.97** | 4 of 9 |

**Against the observed Earth the undiluted scheme is farther than Kuo's on every quantity, and the mixing brings the
surface temperature, the vapour and the tropical sea nearer while the rain stays farther.** The corrected Kuo run
lies 2.81 K, 11.3 kg/m² and 0.53 mm/day above the observed surface temperature, vapour and rain, and 4.15 K above
the tropical sea temperature of PlaSim's climatology [calc; lit]. With its undiluted parcel the Betts–Miller run is
7.79 K, 27.6 kg/m² and 1.29 mm/day above the same values and farther than the Kuo run on all nine quantities
[calc]. At ERA5's fit the run stands beside the Kuo run: 0.71 K warmer, with seven of its nine distances within the
years' range of the Kuo run's. At 2.1 per e-folding the surface is 1.75 K above 288 K and the vapour 7.6 kg/m²
above 25, each nearer than the Kuo run by more than the years' range, and the tropical sea points are 2.63 K above
their climatology against the Kuo run's 4.15 K; at 3.29 the same three distances are 0.14 K, 4.4 kg/m² and 1.34 K
[calc]. Every Betts–Miller run rains more than the Kuo run, by 0.08 to 0.76 mm/day, and so lies farther from the 2.7
mm/day observed; cloud cover stays 0.17 to 0.22 below the observed 0.68 under either scheme; and at 2.1 and 3.29 per
e-folding the sea ice stands 7.0 and 12.0 million km² above the climatology's 20.9, where the Kuo run stands 3.9
above [calc; lit]. The rules count the marks and weigh no quantity against another, so they name no nearest run.

| | Surface temperature in years 6 and 10, K | Trend across years 6 to 10, K a year | Estimated settled temperature, K | Surface of every point, 30° S–30° N, K |
|---|---|---|---|---|
| Kuo, the corrected control | 290.43, 291.17 | +0.18 | 291.2 to 291.4 | 304.05 |
| Betts–Miller, undiluted parcel | 294.98, 296.45 | +0.37 | 296.8 to 297.2 | 308.79 |
| 1.27 per e-folding, four steps | 291.16, 291.90 | +0.19 | 291.8 to 292.1 | 304.59 |
| 2.1 per e-folding, four steps | 289.66, 289.79 | +0.03 | 289.8 | 302.86 |
| 3.29 per e-folding, four steps | 288.19, 288.04 | −0.04 | none by the rules | 301.19 |

**The run nearest 288 K is the one that is losing heat and gaining ice.** The settled temperature is the crossing
of zero of the yearly net flux at the top fitted on the yearly surface temperature, over years 2 to 10 and 5 to 10
[calc]. By it the Kuo run is heading for 291.2 to 291.4 K, the undiluted Betts–Miller run for 296.8 to 297.2 K and
the fit of 1.27 per e-folding for 291.8 to 292.1 K, while the run at 2.1 per e-folding is nearly settled, at
289.8 K in both fits with a net of +0.07 W/m² and a trend of 0.03 K a year [calc]. The run at 3.29 per e-folding
cools by 0.04 K a year under a mean net of −0.33 W/m², and its sea ice grows from 32.4 to 33.5 million km² across
years 6 to 10; since its net flux rises with its temperature in both fits, the rules give it no settled estimate,
and its 288.14 K belongs to a climate that is still cooling [calc; int]. The ten years therefore place the settled
surface of the three diluted runs near 292 K, near 290 K and below 288 K, and leave open how far below [int].

**By the plan's gate each setting stays a switch that is off for Earth, as far as ten years show.** The gate keeps
a fix as one component for every world where the Earth control stays within 2σ of the released model's yearly means
with it on (`PLAN.md`, "Decisions"). With σ taken from the corrected Kuo run's five yearly means of years 6 to 10
about their line, 0.03 K in surface temperature, 0.11 kg/m² in vapour and 0.008 mm/day in rain, each of the four
settings leaves the range on eight or nine of the nine quantities: the fit of 1.27 per e-folding by 22σ in surface
temperature and 38σ in rain, the run at 2.1 by −33σ and +24σ [calc]. These runs leave three things undecided: the
gate's σ, which belongs to a settled released model and which five detrended years of one realization estimate
weakly; the settled differences, since each difference of means here holds a difference in the pace of warming
together with a difference of climate; and a case for which the gate has no clause, a setting that leaves the
released model's range toward the observed Earth, as the runs at 2.1 and 3.29 per e-folding do in surface
temperature, vapour and tropical sea temperature, which is the author's to decide [prop].

**Limits.** Ten levels put three inside 850 to 500 hPa. Each run is one realization of ten model years from a cold
start on a 50 m slab sea without heat transport, four of the five still warming across years 6 to 10 and one
cooling, so each comparison is one between unsettled climates [calc]. The observed values are literature values, the
fluxes as an earlier reading recalled them, and the sea ice and the tropical sea temperature come from PlaSim's own
climatology files, the second a sea temperature set beside the model's surface temperature over sea points. ERA5's
values are literature values read from a report, carried to `EPS_BM` at the 8.22 km per e-folding of ERA5's layer;
each zero-buoyancy state is taken at the model's own humidity, with ERA5's rate applied above the layer it was
fitted on; and as the runs differ in climate, the columns read differ in place and in count. A search and a
retrieval located no published mean tropical sounding with its values in a citable form, so the runs' tropical
temperature profile stands beside no sounding here. Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. Three questions can be settled on the corrected control before the lunar runs take a
mixing rate. Runs of thirty model years under Kuo and at 2.1 and 3.29 per e-folding, about 66 minutes each on 4
processes and side by side in little more than an hour of the compute machine, would show where the run at 3.29
ends its cooling, give each run a settled climate and give the gate a σ from a settled released model. The step
count and the reference humidity of section 7 stay open and are now best taken on this control, each run of the
order of 22 minutes: 8 and 16 steps at 2.1 per e-folding, and `RH_BM` nearer the 0.83 derived for ERA5, which bears
on the rain and the vapour as well as on the zero-buoyancy state. The gate's missing clause, a setting that departs
from the released model toward the observed Earth, waits for the author's decision before any setting becomes the
Earth control's. Section 9 reads the thirty-year runs, under the clause the plan has since added to its gate.

## 9. The settled Earth runs and the gate's two clauses, 2 December 2026

Section 8 read ten years from a cold start, across which the corrected Kuo run still warmed by 0.18 K a year and the
run at 3.29 per e-folding still cooled. Three of its runs were therefore carried on the compute machine from the end
of year 10 to the end of year 30, each from its own restart with its settings unchanged: the corrected Kuo run, and
the simplified Betts–Miller runs with `EPS_BM` at 2.1 and at 3.29 per e-folding of pressure on four mixing steps. They
computed side by side on 4 processes each, beside the lunar twin of section 10, and finished their twenty years 43.8
minutes after the common start [code; calc]. The rules were fixed before any output of the continued years was read
(`lab/validation/earth_convection_settled.json`; research drive, `agents/mixing_settled/`). They take the mean of
years 21 to 30 as a run's settled state, take σ for each quantity from the Kuo run's ten yearly means of those years
about their line, and apply the plan's gate in both of its clauses, quantity by quantity: a quantity stays inside
where the run's mean lies within 2σ of the Kuo run's, and a quantity that leaves that range has moved toward the
observed Earth where the run's distance from the observed value is the smaller of the two, and away where it is the
larger (`PLAN.md`, "Decisions", as amended on 2 December 2026).

**Each continuation repeats the operation that made the first ten years.** Those years are a chain of yearly
segments, each started from the restart of the year before, so the continuation's exactness was tested on one
segment: year 10 of each run, computed once more from `MOST_REST.00009` in a folder holding the 33 input files alone,
returned the kept year's output, restart, ice and ocean files byte for byte [calc]. A segment therefore follows from
the input files and the restart alone. In year 11 each run printed its settings unchanged with a Rayleigh coefficient
of 0.999994, and years 1 to 10, reduced again through the continuation's folder, return section 8's reductions with
no difference [calc]. From the last day of year 10 to the first of year 11 the global-mean surface temperature
changes by −0.03, −0.01 and +0.03 K in the three runs, inside the largest day-to-day change of the neighbouring
thirty days, 0.10 to 0.21 K; the join is read from the temperatures because the raw output numbers its records anew
in each segment (the rules' amendment) [calc].

| Five-year means | Years 1–5 | 6–10 | 11–15 | 16–20 | 21–25 | 26–30 |
|---|---|---|---|---|---|---|
| Surface temperature, K: Kuo, the corrected control | 289.20 | 290.81 | 291.44 | 291.72 | 291.88 | 291.89 |
| 2.1 per e-folding, four steps | 288.99 | 289.75 | 290.10 | 290.26 | 290.23 | 290.27 |
| 3.29 per e-folding, four steps | 288.18 | 288.14 | 288.07 | 288.20 | 288.21 | 288.13 |
| Net at the top, W/m²: Kuo | +3.40 | +0.58 | −0.04 | −0.16 | −0.18 | −0.46 |
| 2.1 per e-folding | +2.48 | +0.07 | −0.04 | −0.56 | −0.51 | −0.28 |
| 3.29 per e-folding | +1.38 | −0.33 | −0.35 | −0.39 | −0.45 | −0.59 |
| Sea ice, million km²: Kuo | 25.3 | 24.8 | 22.3 | 20.5 | 20.0 | 20.9 |
| 2.1 per e-folding | 26.3 | 27.9 | 26.7 | 27.0 | 26.6 | 26.1 |
| 3.29 per e-folding | 28.1 | 32.9 | 33.6 | 32.5 | 32.3 | 32.8 |

**From year 21 each run holds its surface temperature, while its sea ice still moves by half a million km² or more
between the two halves of the decade.** Over years 21 to 30 the surface temperature's trend is +0.002 K a year under
Kuo, +0.010 at 2.1 per e-folding and −0.017 at 3.29, with standard errors of 0.008 to 0.009 K a year, and the means
of years 21 to 25 and 26 to 30 differ by 0.00, +0.04 and −0.09 K, inside the rules' marks of 0.02 K a year and 0.1 K
[calc]. Between the same two means the sea ice moves by +0.84, −0.52 and +0.52 million km² against a mark of 0.5, so
by the rules each run counts as drifting, in sea ice alone; since the Kuo run's yearly spread of 0.57 million km²
gives the difference of two five-year means a standard error of 0.36 million km², the three movements are 2.3, 1.4
and 1.4 of that error [calc; int]. The ten-year reading had caught the runs at different distances from these states:
the means of years 6 to 10 lay 1.07 K below the settled mean under Kuo, 0.49 K below it at 2.1 per e-folding and
0.03 K below it at 3.29, and section 8's estimates of the settled temperature, 291.2 to 291.4 K and 289.8 K, fell 0.5
to 0.6 K and 0.5 K short [calc]. The run at 3.29, which cooled across years 6 to 10, kept its yearly surface
temperature between 288.0 and 288.4 K from year 2 to year 30. Each run holds its temperature under a net loss of 0.3
to 0.5 W/m² at the top, which points to a residual of that size in the model's energy budget or to a slower store
that is still adjusting [calc; int].

| Years 21 to 30 | Observed Earth [lit; the last two read from PlaSim's climatology files] | Kuo, the corrected control | σ of the Kuo run's yearly means | 2.1 per e-folding | Less Kuo, in σ | By the gate | 3.29 per e-folding | Less Kuo, in σ | By the gate |
|---|---|---|---|---|---|---|---|---|---|
| Surface temperature, K | 288 | 291.88 | 0.069 | 290.25 | −23.7 | toward | 288.17 | −53.9 | toward |
| Column vapour, kg/m² | 25 | 38.6 | 0.16 | 33.6 | −31.5 | toward | 29.4 | −57.5 | toward |
| Rain, mm/day | 2.7 | 3.31 | 0.0055 | 3.47 | +28.8 | away | 3.32 | +1.7 | inside |
| Cloud cover | 0.68 | 0.506 | 0.0015 | 0.490 | −10.7 | away | 0.506 | −0.5 | inside |
| Absorbed sunlight, W/m² | 240.9 | 240.2 | 0.15 | 240.0 | −1.6 | inside | 236.2 | −27.8 | away |
| Outgoing infrared, W/m² | 240.1 | 240.5 | 0.11 | 240.4 | −1.4 | inside | 236.7 | −34.2 | away |
| Net at the top, W/m² | +0.71 | −0.32 | 0.15 | −0.40 | −0.5 | inside | −0.52 | −1.3 | inside |
| Sea ice, million km² | 20.9 | 20.5 | 0.57 | 26.3 | +10.2 | away | 32.6 | +21.1 | away |
| Surface of the sea points, 30° S–30° N, K | 299.63 | 304.49 | 0.049 | 302.50 | −40.8 | toward | 300.95 | −72.7 | toward |
| Tropical rate at 850–500 hPa, years 26 to 30, per km: median; mean column | 0.154; 0.15 to 0.4 [lit: ERA5] | −0.033; −0.031 | | 0.226; 0.176 | | | 0.295; 0.239 | | |

**Settled, the Kuo run stands farther from the observed Earth than its ten years showed.** It lies 3.88 K, 13.6 kg/m²
and 0.61 mm/day above the observed surface temperature, vapour and rain and 4.86 K above the tropical sea temperature
of PlaSim's climatology, where years 6 to 10 gave 2.81 K, 11.3 kg/m², 0.53 mm/day and 4.15 K, and its sea ice, 20.5
million km², lies 0.45 below the climatology's 20.9 after standing 3.9 above it [calc; lit]. The distance of each
Betts–Miller run from the Kuo run grew with that warming, to 1.64 K at 2.1 per e-folding and 3.71 K at 3.29.

**By the gate's first clause neither setting stays inside, and by its second each moves three quantities toward the
observed Earth and three away.** With σ from the settled Kuo run, the run at 2.1 per e-folding keeps three of the nine
quantities within 2σ, the absorbed sunlight, the outgoing infrared and the net at the top, and the run at 3.29 keeps
the rain, the cloud cover and the net at the top [calc]. Both leave the range toward the observed Earth in the
surface temperature, the vapour and the tropical sea temperature: the run at 2.1 stands 2.25 K, 8.6 kg/m² and 2.87 K
above the observed values and the run at 3.29 stands 0.17 K, 4.4 kg/m² and 1.32 K above them, against the Kuo run's
3.88 K, 13.6 kg/m² and 4.86 K [calc; lit]. Each also leaves it away from the observed Earth in three quantities. At
2.1 per e-folding these are the rain, 0.77 mm/day above the observed 2.7 against the Kuo run's 0.61, the cloud cover,
0.190 below the observed 0.68 against 0.174, and the sea ice, 5.4 million km² above the climatology; at 3.29 they are
the absorbed sunlight, 4.75 W/m² below the observed 240.9 against the Kuo run's 0.70, the outgoing infrared, 3.43 W/m²
below the observed 240.1 where the Kuo run lies 0.42 above it, and the sea ice, 11.7 million km² above the climatology
[calc; lit]. A setting that moves quantities both ways is the case whose acceptance the plan leaves to the author, so
the record lists the quantities and draws no verdict [prop].

**The ice that the mixing adds lies in the north.** Under Kuo the sea ice falls from 27.7 million km² in year 3 to
19.4 in year 24 and holds 20.0 and 20.9 million km² over the two halves of the last decade. At 2.1 per e-folding it
holds 26.6 and 26.1 million km², with a trend of −0.14 million km² a year over years 21 to 30, and at 3.29 it peaks
at 34.2 million km² in year 12 and holds 32.3 and 32.8, so the growth that section 8 saw across years 6 to 10 ended
two years later [calc]. Over years 21 to 30 the northern ice covers 19.0 and 22.1 million km² in the two
Betts–Miller runs against the Kuo run's 13.1, while the southern ice covers 7.3 and 10.5 million km² against 7.4
[calc]. At 3.29 the cloud cover equals the Kuo run's, so the 4.0 W/m² by which the run absorbs less sunlight is of
the kind a larger cover of ice and snow produces, and the sea ice is the one quantity that both settings move away
from the observed Earth [int].

| Years 26 to 30 | Columns (share of sea-point days) | 850–500 hPa, per km: median (quartiles); mean column | Per e-folding: median (quartiles); mean column | Layer's relative humidity | By the rules | Less its reading of years 6 to 10, per km: median; mean column |
|---|---|---|---|---|---|---|
| Kuo, the corrected control | 215,263 (0.30) | −0.033 (−0.076, 0.003); −0.031 | −0.28 (−0.64, 0.02); −0.26 | 0.75 | near the undiluted reading | +0.012; +0.011 |
| 2.1 per e-folding, four steps | 97,880 (0.14) | 0.226 (0.105, 0.312); 0.176 | 1.90 (0.88, 2.62); 1.48 | 0.69 | inside the range | −0.002; 0.000 |
| 3.29 per e-folding, four steps | 93,830 (0.13) | 0.295 (0.138, 0.419); 0.239 | 2.45 (1.14, 3.49); 1.99 | 0.70 | inside the range | 0.000; −0.001 |
| ERA5 [lit] | | 0.154; 0.15 to 0.4 | 1.27; 1.23 to 3.29 | about 0.83 [read: section 6] | | |

| Level, hPa | 830 | 705 | 571 | 440 | 319 | 212 |
|---|---|---|---|---|---|---|
| Mean column's air less the zero-buoyancy state at ERA5's fit, K: Kuo, the corrected control | −0.4 | +0.1 | +1.0 | +3.1 | +5.6 | +9.7 |
| 2.1 per e-folding, four steps | −0.2 | −0.1 | 0.0 | +0.1 | +0.9 | +2.3 |
| 3.29 per e-folding, four steps | −0.4 | −0.6 | −0.9 | −1.2 | −0.4 | +1.4 |
| Columns' mean air less the fine undiluted parcel, K: Kuo, the corrected control | −0.6 | −0.7 | −0.7 | +0.3 | +1.0 | +2.9 |
| 2.1 per e-folding, four steps | −0.4 | −1.0 | −1.9 | −3.1 | −4.3 | −5.2 |
| 3.29 per e-folding, four steps | −0.5 | −1.4 | −2.6 | −4.1 | −5.1 | −5.2 |

**The diagnostic holds its reading on the settled climates.** Over years 26 to 30 the runs at 2.1 and 3.29 per
e-folding lie inside ERA5's 0.15 to 0.4 per km with both values, as over years 6 to 10, their medians having moved by
−0.002 and 0.000 per km and their mean columns by 0.000 and −0.001 per km, and the Kuo run stays near the undiluted
reading, at −0.033 and −0.031 per km after −0.046 and −0.041 [calc]. Between 571 and 319 hPa the Kuo run's mean
column stands 1.0 to 5.6 K above the zero-buoyancy state at ERA5's fit; with 2.1 per e-folding the excess is 0.0 to
0.9 K, and with 3.29 the air lies 0.4 to 1.2 K below that state while it stays 2.0 to 6.2 K above the state at 0.4
per km [calc]. The layer's relative humidity holds at 0.69 and 0.70 in the Betts–Miller runs and 0.75 under Kuo,
beside the 0.83 derived for ERA5, and across columns the principal axis stays negative, at −0.03, −0.34 and −0.37
per km [calc; read: section 6].

**Limits.** Ten levels put three inside 850 to 500 hPa. Each run is one realization of thirty model years from a cold
start on a 50 m slab sea without heat transport, whose sea ice still moves by the rules' mark; σ comes from ten
years of one realization of the Kuo run, and a difference between two runs holds the scheme's effect together with
the runs' own variability [calc]. The observed values are literature values, the fluxes as an earlier reading
recalled them, and the sea ice and the tropical sea temperature come from PlaSim's own climatology files, the second
a sea temperature set beside the model's surface temperature over sea points. ERA5's values are literature values
read from a report, each zero-buoyancy state is taken at the model's own humidity, and as the runs differ in climate,
the columns read differ in place and in count. The runs took four mixing steps alone. Nothing here is a statement
about the Moon's real climate.

**What follows** [prop]. The acceptance of either setting under the gate's second clause is the author's, with the
quantities above as its record: the surface temperature, the vapour and the tropical sea toward the observed Earth
at both rates, the sea ice away at both, the rain and the cloud cover away at 2.1, the absorbed sunlight and the
outgoing infrared away at 3.29. Two questions of section 8 stay open and bear on the quantities moved away, each run
of thirty years about 66 minutes side by side on 4 processes: the step count at which the reading settles, by 8 and
16 steps at 2.1 per e-folding, and a reference humidity nearer the 0.83 derived for ERA5, which bears on the rain and
the vapour. A second realization of the Kuo run would test the σ of ten years, and a rate between 2.1 and 3.29 would
place the surface temperature and the sea ice between the two runs' values. Section 10 reads the lunar run with the
mixing on.

## 10. The lunar twin with the parcel's mixing, 2 December 2026

The coupling boxes of section 5 took their forcing and their reference column from Terluna's turned design run
(`A28R_301k_design_l15_snow_s938_turned_refit_precession`, years 10 to 49), which Terluna's executable made on another
machine and kept as burned netCDF, and of which the compute machine holds read-only copies with its restarts. A twin
of that run would be a new run of Terluna's GCM, and its difference from the baseline would hold the machine and the
read path together with the setting, so the twin was made of the twin runs' `base` instead: the lab's own executable
continuing that run from its state of year 49, on fifteen levels and 4 processes with an undiluted parcel, with its
raw output at hand [code]. The twin, `moon_bm_210_n4`, holds the base's executable, its start file and 22 of its 23
input files byte for byte, its `rainmod_namelist` differing in `EPS_BM` (0 to 2.1 per e-folding of pressure) and
`NSUB_BM` (1 to 4) alone, and it ran its ten model years in 34.9 minutes beside section 9's three runs, with no abort
[code; calc]. Since the base's preparation had rewritten four input files after the lab's writer recorded their
hashes, a check tied the copied bytes to the base's run: the base's year 1, computed once more from the same start
file, returned the base's own output, restart, ice and ocean files byte for byte [calc]. Both runs were read over
years 6 to 10 under rules fixed before any output of the twin was read (`lab/validation/moon_parcel_mixing.json`;
research drive, `agents/mixing_settled/`). The rules state two marks beforehand. Summed over the levels between 20 and
70 km, the gap to CM1's raining box counts as closed where the mixing removes 0.75 to 1.25 of it, as closed in part
from 0.25, and as left open below, in absolute temperature and with each profile taken relative to its own lowest
level. And the lunar run tests the mechanism and sets no design climate: the base already stands apart from the
climate that forced the boxes, under calibrations that Terluna fitted with an undiluted parcel.

| The sea site's raining outputs; σ | Height in the base, km | Base, K | Twin, K | Twin less base, K | Raining box, K | The box's target, K | Base less box, K | Twin less box, K | Relative to the lowest level: base less box, K | Base less twin, K | Twin less box, K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.119 | 96 | 198.6 | 198.3 | −0.3 | 194.1 | 195.6 | +4.5 | +4.3 | +0.9 | +3.9 | −3.0 |
| 0.211 | 75 | 231.1 | 229.4 | −1.7 | 221.3 | 224.2 | +9.7 | +8.1 | +6.1 | +5.3 | +0.8 |
| 0.317 | 57 | 254.2 | 252.5 | −1.7 | 240.7 | 247.7 | +13.5 | +11.8 | +9.9 | +5.4 | +4.5 |
| 0.437 | 42 | 270.3 | 269.4 | −0.9 | 257.9 | 264.6 | +12.4 | +11.5 | +8.8 | +4.6 | +4.2 |
| 0.567 | 30 | 280.5 | 281.4 | +0.9 | 270.3 | 276.3 | +10.1 | +11.1 | +6.5 | +2.7 | +3.8 |
| 0.686 | 20 | 287.3 | 289.5 | +2.2 | 279.6 | 283.8 | +7.7 | +9.9 | +4.1 | +1.5 | +2.6 |
| 0.768 | 14 | 291.1 | 294.1 | +3.0 | 286.2 | 288.3 | +4.8 | +7.9 | +1.2 | +0.6 | +0.6 |
| 0.818 | 11 | 294.2 | 297.7 | +3.5 | 290.2 | 291.2 | +4.0 | +7.4 | +0.4 | +0.2 | +0.1 |
| 0.994 | 0.3 | 305.7 | 309.4 | +3.7 | 302.1 | 302.1 | +3.6 | +7.3 | 0.0 | 0.0 | 0.0 |

| Raining sea points within 20° of the equator; σ | Height in the base, km | Base, K | Twin, K | Twin less base, K | Raining box, K | The box's target, K | Base less box, K | Twin less box, K | Relative to the lowest level: base less box, K | Base less twin, K | Twin less box, K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.119 | 95 | 195.6 | 195.4 | −0.1 | 194.1 | 195.6 | +1.5 | +1.4 | +1.8 | +3.7 | −1.9 |
| 0.211 | 74 | 227.4 | 225.9 | −1.5 | 221.3 | 224.2 | +6.0 | +4.5 | +6.4 | +5.1 | +1.3 |
| 0.317 | 57 | 250.9 | 249.2 | −1.7 | 240.7 | 247.7 | +10.2 | +8.5 | +10.5 | +5.3 | +5.2 |
| 0.437 | 42 | 267.4 | 266.4 | −0.9 | 257.9 | 264.6 | +9.5 | +8.6 | +9.8 | +4.5 | +5.3 |
| 0.567 | 29 | 278.3 | 278.7 | +0.4 | 270.3 | 276.3 | +8.0 | +8.3 | +8.3 | +3.2 | +5.1 |
| 0.686 | 20 | 285.1 | 286.9 | +1.9 | 279.6 | 283.8 | +5.5 | +7.3 | +5.8 | +1.7 | +4.1 |
| 0.768 | 14 | 289.1 | 291.6 | +2.5 | 286.2 | 288.3 | +2.8 | +5.3 | +3.1 | +1.1 | +2.1 |
| 0.818 | 11 | 291.5 | 294.4 | +2.9 | 290.2 | 291.2 | +1.2 | +4.2 | +1.6 | +0.7 | +0.9 |
| 0.994 | 0.3 | 301.8 | 305.3 | +3.6 | 302.1 | 302.1 | −0.3 | +3.2 | 0.0 | 0.0 | 0.0 |

The first table takes the outputs at the turned Near-side Sea site whose interval rains at least 1 mm/day, 99 of the
base's 590 and 93 of the twin's; the second takes the diagnostic's columns, 21,090 and 18,621. The box is
`sea_imposed` over its read window, at the 75 of its 472 outputs that rain at least 1 mm/day, 69 of them in the
afternoon, and its target is the forcing run's column at the same outputs; both are carried to the GCM's levels in
the logarithm of σ [calc].

**In absolute temperature the mixing leaves the gap aloft open; relative to each profile's lowest level it closes
about half.** Three of the fifteen levels lie between 20 and 70 km, at σ 0.567, 0.437 and 0.317, near 30, 42 and 57
km. There the base stands 10.1 to 13.5 K above the raining box at the site's raining outputs and 8.0 to 10.2 K above
it over the raining tropical sea, of which 6.0 to 7.0 K is the box below its own nudging target, inside the 5 to 9 K
of the earlier readings, and the rest the base above that target [calc]. The twin is 1.7 and 0.9 K colder than the
base at 57 and 42 km and, at 30 km, 0.9 K warmer at the site and 0.4 K warmer over the tropical sea. Summed over the
three levels the mixing therefore removes 1.7 K of 36.0 K at the site and 2.2 K of 27.6 K over the tropical sea,
shares of 0.05 and 0.08, which the rules mark as left open [calc]. Taken relative to each profile's own lowest
level, the base's excess over the box is 6.5 to 9.9 K at the site and 8.3 to 10.5 K over the tropical sea, and the
twin's air is 2.7 to 5.4 K and 3.2 to 5.3 K colder against its lowest level than the base's, shares of 0.51 and
0.45, which the rules mark as closed in part [calc]. Because the two forms fall in different rows, the rules draw
no single verdict. Against the 6.0 to 7.0 K by which the box lies below its own target, the same cooling is 0.08 and
0.11 of the sum in absolute temperature and 0.65 and 0.66 of it relative to the lowest level, and every output at
the site beside the box's whole window gives 0.03 and 0.40 of the gap [calc]. With the neighbouring levels at 19.9
and 74.8 km counted as well, the site's shares are 0.02 and 0.55, in the same rows [calc].

**The two forms part because the twin's lower air warms.** The twin's lowest level stands 3.7 K above the base's at
the site's raining outputs and 3.6 K above it over the raining tropical sea, and the difference falls with height
through zero between 30 and 42 km. The mixing thus steepens the fall of temperature from the lowest level to 57 km
by 5.4 and 5.3 K, as it steepens the Earth control's raining tropics, and the twin's warmer surface takes back all
but 1.7 K of that cooling at 57 km and the whole of it at 30 km [calc; int].

| Years 6 to 10 | Columns (share of sea-point intervals) | Rain within 20°, mm/day (convective share) | σ 0.85–0.5, per e-folding: median (quartiles); mean column | Layer's relative humidity | By the Earth marks, carried per e-folding |
|---|---|---|---|---|---|
| The twin runs' `base`, undiluted parcel | 21,090 (0.15) | 4.48 (0.86) | −0.60 (−1.17, 0.16); −0.47 | 0.72 | near the undiluted reading |
| The twin, 2.1 per e-folding on four steps | 18,621 (0.13) | 4.93 (0.91) | 1.76 (1.38, 2.15); 1.80 | 0.64 | inside the range |
| ERA5, carried from Earth per e-folding [lit] | | | 1.27; 1.23 to 3.29 | about 0.83 [read: section 6] | |

| σ | 0.818 | 0.768 | 0.686 | 0.567 | 0.437 | 0.317 | 0.211 |
|---|---|---|---|---|---|---|---|
| Mean column's air less the zero-buoyancy state at ERA5's fit, K: `base` | +1.0 | +1.2 | +2.0 | +3.8 | +5.3 | +6.3 | +7.5 |
| The twin | +0.9 | +0.7 | +0.7 | +0.8 | +0.8 | +0.5 | +1.5 |
| Columns' mean air less the fine undiluted parcel, K: `base` | +0.6 | +0.6 | +0.9 | +1.9 | +2.3 | +1.9 | +2.3 |
| The twin | +0.4 | −0.1 | −0.7 | −1.7 | −3.4 | −6.1 | −7.0 |

**The diagnostic moves from the undiluted reading into the range carried from ERA5.** At σ 0.85 to 0.5 the base
reads −0.60 per e-folding in the median and −0.47 on the mean column, the reduction made again here returning
section 6's reading with no difference, and the twin reads 1.76 and 1.80, inside the 1.23 to 3.29 that ERA5's range
gives when it is carried from Earth per e-folding [calc; lit]. In kelvin the base's mean column stands 3.8, 5.3 and
6.3 K above its zero-buoyancy state at ERA5's fit at σ 0.567, 0.437 and 0.317, and the twin's stands 0.8, 0.8 and
0.5 K above its own [calc]. The twin's upper air is also the drier: the layer's relative humidity falls from 0.72 to
0.64, and the mean column's at σ 0.437 and 0.317 from 0.68 to 0.49 and 0.48, while the columns read, 0.88 as many
as the base's, rain 20.8 mm/day against 15.6 [calc].

| The sea site, years 6 to 10 | Vapour's fall by night, g/kg | Lowest level's excess by night, K | θe_B by night, K | B_L by night, K | Rain, mm/day | Night's rain, mm/day | Night's share of the rain |
|---|---|---|---|---|---|---|---|
| The twin runs' `base` | 6.30 | 5.91 | 331.6 | −10.2 | 1.29 | 0.41 | 0.17 |
| The twin | 8.50 | 8.35 | 344.5 | −11.4 | 1.56 | 0.65 | 0.20 |
| Twin less base; the base's yearly spread | +2.20; 0.11 | +2.44; 0.13 | +12.9; 1.1 | −1.2; 0.24 | +0.27; 0.47 | +0.24; 0.27 | +0.04; 0.11 |
| By the twin runs' noise rule | an effect | an effect | an effect | an effect | within the noise | within the noise | within the noise |
| The forcing climate, Terluna's years 45 to 49 [read: section 5's record] | 5.09 | 4.56 | 321.7 | −8.9 | 0.88 | 0.12 | 0.09 |
| `sea_imposed`: evening; after midnight [read: section 5's record] | 3.92; 5.23 | 2.21; 3.16 | 322.7; 323.0 | +2.0; +2.3 | 1.16 | 0.23 | 0.10 |

**By night the two measures of the low air move away from the boxes.** The vapour's fall from the lowest level to
σ 0.85 grows from 6.30 to 8.50 g/kg and the lowest level's excess from 5.91 to 8.35 K, each eighteen to twenty times
the base's yearly spread, where the imposed box holds 3.9 to 5.2 g/kg and 2.2 to 3.2 K through the night and the forcing
climate 5.09 g/kg and 4.56 K; θe_B rises by 12.9 K with the warmer and moister surface air [calc; read]. The night's
rain, 0.65 against 0.41 mm/day, and its share of the lunar day's rain, 0.20 against 0.17, differ by less than the
base's own yearly spread, 0.27 mm/day and 0.11, so these years separate no effect of the mixing on the night's rain
[calc].

| Years 6 to 10 | Surface temperature, K | Its trend, K a year | Column vapour, kg/m² | Rain, mm/day (convective share) | Cloud cover | Absorbed sunlight, W/m² | Outgoing infrared, W/m² | Net at the top, W/m² | Sea ice and snow | Largest wind, share of the advective limit |
|---|---|---|---|---|---|---|---|---|---|---|
| The twin runs' `base` | 303.96 | +0.16 | 360.5 | 2.53 (0.84) | 0.473 | 203.6 | 201.7 | +1.89 | none | 0.66 |
| The twin | 307.22 | +0.32 | 360.1 | 2.88 (0.90) | 0.430 | 210.3 | 207.1 | +3.26 | none | 0.72 |
| Twin less base (in the base's yearly spread) | +3.26 (13) | | −0.4 (0.04) | +0.35 (14) | −0.043 (9) | +6.7 (18) | +5.3 (5.9) | +1.37 (2.4) | | |

**The mixing that cools the Earth control warms the lunar run.** Over years 6 to 10 the twin is 3.26 K warmer at the
surface than the base and warms twice as fast, by 0.32 against 0.16 K a year, under a net gain of 3.26 against 1.89
W/m² at the top; from year 1 to year 10 it rises from 303.10 to 307.83 K where the base rises from 301.52 to 304.25
K [calc]. It absorbs 6.7 W/m² more sunlight under 0.043 less cloud cover, rains 0.35 mm/day more with a convective
share of 0.90 against 0.84, and holds 360.1 kg/m² of column vapour against the base's 360.5 although its surface is
the warmer, its upper air being the drier [calc]. On Earth the same setting, set against the undiluted Betts–Miller run
of section 8, cooled the surface by 6.0 K with 0.033 more cloud cover and 9.3 W/m² less absorbed sunlight, so the
cloud cover answers the mixing with opposite signs on the two worlds; these runs leave open whether the lunar sign
belongs to the Moon's deep troposphere and long day or to Terluna's calibrations, which were fitted with an
undiluted parcel [calc; int]. Neither lunar run holds sea ice or snow, every value is finite, and the largest wind
of any record reaches 0.72 of the advective limit in the twin against 0.66 in the base [calc].

**Limits.** Fifteen levels put three between 20 and 70 km. Each run is one realization of ten years from Terluna's
year 49, read over five, and both still warm, the twin at twice the base's rate, so the twin's absolute temperatures
belong to an unsettled state farther from the 301 K of the design than the base's [calc]. The base itself stands 4.2
to 6.5 K above the box's nudging target between 20 and 70 km and 3.6 K above it at the lowest level, the lab's lunar
GCM having left the climate that forced the boxes. CM1's box is a comparison and no measurement: one realization of
32 × 32 columns at 6 km under imposed ascent, read over two solar days, raining in the afternoon, and standing below
its own target aloft. The GCM's raining outputs are means over 71.5 hours selected by rain alone, the box and the
GCM meet on σ with heights that differ by 0.7 to 2.1 km at the three levels counted, and the share relative to the
lowest level holds the difference of the two runs' lowest-level temperatures. ERA5's range is carried from Earth
per e-folding of pressure. Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. The twin gives the mechanism's reading: a parcel that mixes at a rate inside ERA5's range
steepens the lunar profile by about half of what separates the base from the raining box, and a warmer surface takes
most of that cooling back in absolute temperature. A comparison aloft in absolute temperature therefore needs the two
models on one surface climate: a lunar run with the mixing on whose calibrations are refitted toward the design
temperature, a pass of the plan's fixpoint at about three hours for 20 years on fifteen levels, and boxes forced from
that run. Both wait on section 9's question, since the lunar runs take the rate that the Earth control accepts.
Section 11 reads the cloud's answer to the mixing on both worlds.

## 11. The cloud's answer to the parcel's mixing on the two worlds, 2 December 2026

Section 10 left open why cloud cover falls with the mixing on the Moon where it rises on Earth. Both pairs were read
again from their raw output, with no new run: the twin runs' `base` beside section 10's twin, and section 8's
undiluted Betts–Miller run beside its run at 2.1 per e-folding on four steps, over year 1 and years 6 to 10. Rules
fixed before any reading by level, latitude, hour or record state the windows and the marks, and three amendments made
after the first readings are marked as such (`lab/validation/moon_mixing_cloud.json`; research drive,
`agents/mixing_cloud/`). The fast response is a pair's difference while its surfaces agree within 0.5 K, and a level
group, a band, a side of the day or a class carries a change where it holds more than half of it. Since the lunar
surfaces part by 0.5 K at the fifth record, the lunar fast response is read over the first lunar day, across which the
surface warms by 0.75 K in the mean, and over the four leading records, 286 hours, within 0.49 K [calc]. The groups
follow the code's thresholds: high above σ 0.4 (57 km and above on the Moon), middle, and low below σ 0.8 (11 km and
below). A cell and record counts as convecting where its convective rain reaches 0.1 mm/day and as quiet below.

| The Moon; σ | 0.038 | 0.119 | 0.211 | 0.317 | 0.437 | 0.567 | 0.686 | 0.768 | 0.818 | 0.855 | 0.889 | 0.924 | 0.954 | 0.977 | 0.994 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Height in the base, km [read: section 10's record] | 132.5 | 96.5 | 74.8 | 57.3 | 42.3 | 29.5 | 19.9 | 14.1 | 10.8 | 8.4 | 6.4 | 4.3 | 2.6 | 1.2 | 0.3 |
| Critical humidity of the stratiform rule [code] | 0.962 | 0.881 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.855 | 0.889 | 0.924 | 0.954 | 0.977 | 0.994 |
| Cloud fraction in the base, years 6 to 10 | 0.084 | 0.310 | 0.098 | 0.033 | 0.003 | 0.002 | 0.002 | 0.013 | 0.032 | 0.027 | 0.017 | 0.013 | 0.004 | 0.002 | 0.002 |
| Twin less base, years 6 to 10 | −0.002 | −0.013 | −0.019 | −0.018 | −0.002 | 0.000 | +0.001 | −0.003 | −0.017 | −0.016 | −0.009 | −0.004 | −0.001 | 0.000 | 0.000 |
| Twin less base, the first lunar day | +0.003 | −0.016 | −0.004 | −0.012 | −0.003 | +0.001 | +0.004 | −0.002 | −0.017 | −0.019 | −0.010 | −0.006 | −0.001 | +0.001 | 0.000 |
| Relative humidity in the base, years 6 to 10 | 0.37 | 0.67 | 0.51 | 0.54 | 0.56 | 0.61 | 0.64 | 0.66 | 0.68 | 0.66 | 0.64 | 0.65 | 0.66 | 0.65 | 0.67 |
| Twin less base, years 6 to 10 | −0.013 | −0.021 | −0.025 | −0.111 | −0.137 | −0.116 | −0.092 | −0.100 | −0.105 | −0.101 | −0.090 | −0.073 | −0.057 | −0.039 | −0.015 |
| Twin less base, the first lunar day | +0.011 | −0.032 | −0.009 | +0.006 | +0.021 | −0.009 | −0.044 | −0.084 | −0.100 | −0.107 | −0.101 | −0.075 | −0.046 | −0.021 | −0.004 |

| The Moon, twin less base | Surface, K | Cloud cover | High, middle and low cover | Absorbed sunlight, W/m² | Cloud's effect in sunlight, W/m² | Outgoing infrared, W/m² | Cloud's effect in infrared, W/m² | Net at the top, W/m² | Cloud's net effect, W/m² | Convecting share, base to twin |
|---|---|---|---|---|---|---|---|---|---|---|
| The four leading records | +0.28 | −0.006 | −0.009, +0.013, −0.020 | +1.80 | +1.83 | +0.56 | −0.34 | +1.24 | +1.50 | 0.199 to 0.085 |
| The first lunar day | +0.75 | −0.029 | −0.017, −0.001, −0.041 | +5.29 | +5.38 | +1.30 | −1.11 | +3.99 | +4.27 | 0.189 to 0.086 |
| Years 6 to 10 (in the base's yearly spread) | +3.26 (13) | −0.043 (9) | −0.029, −0.003, −0.036 | +6.72 (18) | +6.71 (19) | +5.34 (5.9) | −0.71 (2.8) | +1.37 (2.4) | +6.00 (40) | 0.208 to 0.165 |

| Parts of the Moon's global change | Within 30° | 30° to 60° | 60° to 90° | Day side | Night side | Morning | Afternoon | Evening | After midnight |
|---|---|---|---|---|---|---|---|---|---|
| Cloud cover, years 6 to 10 | −0.021 | −0.017 | −0.005 | −0.031 | −0.012 | −0.006 | −0.024 | −0.008 | −0.004 |
| Cloud cover, the first lunar day | −0.017 | −0.013 | +0.001 | −0.023 | −0.006 | +0.001 | −0.024 | −0.005 | −0.001 |
| Absorbed sunlight, W/m², years 6 to 10 | +4.06 | +2.39 | +0.26 | +6.60 | +0.12 | +2.24 | +4.36 | +0.11 | +0.01 |
| Absorbed sunlight, W/m², the first lunar day | +2.99 | +2.15 | +0.15 | +5.27 | +0.02 | +0.82 | +4.43 | +0.05 | −0.02 |

**The lunar cover falls in two layers by day, and the cloud's effect in sunlight supplies the whole gain.** Over years
6 to 10 the cover falls by 0.043: at σ 0.12 to 0.32, 57 to 97 km up, by 0.013 to 0.019 a level, and at σ 0.82 to
0.89, 6 to 11 km up, by 0.009 to 0.017 [calc]. Substituting one group's cover from the other run gives the high group
−0.025 and the low group −0.020, with a remainder of +0.004, so the high group carries the fall by the mark and the
low group stands just under half. The day side holds −0.031, the afternoon quarter alone −0.024, and the bands within
30° and from 30° to 60° hold −0.021 and −0.017. Of the 6.72 W/m² that the twin absorbs beyond the base, the cloud's
effect in sunlight supplies 6.71 and the clear sky 0.01; the afternoon holds 4.36 W/m² and the band within 30° 4.06.
A fit of the albedo's change on the groups' covers across the sunlit cells gives the low group 3.05 W/m², the high
group 1.90, the middle 0.43 and its constant 1.19 (r² 0.94), so the low group holds the largest part of the gain and
no group more than half [calc; int].

**Two thirds of the fall in cover and four fifths of the gain in sunlight stand in the first lunar day,** which holds
−0.029 of cover and +5.29 W/m², with the low group's whole fall; the warming surface then adds −0.012 in the high
group and +1.43 W/m² [calc]. The four leading records already gain 1.80 W/m² under a cover 0.006 smaller, while the
scheme's adjustment rains 0.89 mm/day more. The cloud's net effect gains 4.27 W/m² in the first lunar day against
3.99 W/m² of net flux at the top, 1.50 against 1.24 in the leading records, and 6.00 against 1.37 over years 6 to 10,
when the clear sky sheds 4.63 W/m² more from a surface 3.26 K warmer: by each measure the gain that warms the twin
comes through cloud [calc].

**The stratiform rule turns a fall in relative humidity into the fall in cover.** `mkclouds` gives each layer the cover
((rh − rcrit)/(1 − rcrit))² above rcrit = max(0.85, σ, 1 − σ), PlaSim's profile, which the lab leaves in place.
Convective cover enters the layers where the scheme removes vapour, as 0.245 + 0.125 ln of the convective rain per
`CONVDAY`, with a cirrus term at a top above σ 0.4, and the cloud's water follows the vapour path and the column's
temperature and pressure, with no term from the convection scheme [code]. A mixing parcel is colder aloft, so the scheme
relaxes the vapour toward `RH_BM` of a lower saturation, ends at a lower top and passes the depth test in fewer columns.
The relative humidity computed from the means falls by 0.09 to 0.14 from σ 0.32 to 0.89, under thresholds of 0.85 to
0.89, and the convecting share falls from 0.208 to 0.165 [code; calc]. Changes inside the two classes make −0.036 of the
fall in cover, −0.028 of it in the quiet class, to which the code gives stratiform cloud alone. With the vapour path at
360 kg/m² in both runs, the water inside a cloud stays as it was by that rule, and each layer's mean cloud water falls
in step with its cover, to 0.45 to 0.55 of the base's at σ 0.82 to 0.89, where the cover falls to 0.41 to 0.50 of the
base's: the cover carries the change [code; calc].

| Earth, mixing less undiluted; σ | 0.119 | 0.211 | 0.317 | 0.437 | 0.567 | 0.699 | 0.823 | 0.924 | 0.983 | Cloud cover | High, middle and low cover | Absorbed sunlight, W/m² | Cloud's effect in sunlight, W/m² | Net at the top, W/m² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cloud fraction, the first thirty days | +0.003 | −0.007 | −0.005 | −0.006 | −0.004 | −0.005 | −0.011 | +0.030 | +0.005 | +0.009 | −0.007, −0.010, +0.021 | −1.75 | −1.78 | −3.48 |
| Cloud fraction, years 6 to 10 | −0.038 | −0.016 | +0.003 | −0.005 | −0.003 | −0.007 | +0.003 | +0.071 | +0.002 | +0.032 | −0.040, −0.012, +0.073 | −9.30 | −5.32 | −1.47 |
| Relative humidity, the first thirty days | +0.003 | −0.018 | −0.031 | −0.019 | −0.018 | −0.037 | −0.018 | +0.016 | +0.017 | | | | | |
| Relative humidity, years 6 to 10 | −0.066 | −0.080 | −0.040 | −0.036 | −0.053 | −0.063 | −0.020 | +0.025 | +0.031 | | | | | |

**Earth's rise is low cloud in the quiet tropics, present in the first thirty days and absent over the ice.** Over
years 6 to 10 Earth's cover rises by 0.032 as the low group gains 0.073 and the high and middle groups lose 0.040 and
0.012. One level holds the gain, σ 0.924 with +0.071 and +0.120 within 30° of the equator; the band within 30° holds
+0.034 and the quiet class +0.054 [calc]. The cells whose sea ice grows by 0.1 or more, 8.2% of the globe, lose 0.074
of cover and hold −0.006 of the global change, −0.009 with the cells that touch them. Across the first thirty days,
with the surfaces within 0.17 K, the cover is already 0.009 larger, the absorbed sunlight 1.75 W/m² smaller and the
net flux at the top 3.48 W/m² smaller, the cloud's net effect making 2.28 of it [calc].

**The worlds part in the low cloud, before their surfaces move.** On both the mixing dries the air above the lowest
layers and lowers the high cover, by 0.029 on the Moon and 0.040 on Earth. Earth's low cloud rises at σ 0.924, one of
the two lowest of its ten levels, where the relative humidity rises by 0.025 under a threshold of 0.924. The Moon's low
cloud stands at σ 0.82 to 0.89, in air that the mixing dries by 0.09 to 0.105, and the lunar levels whose humidity
rises within 30° in the leading records, by 0.02 at σ 0.977 and 0.994, within 1.2 km of the surface, lie under
thresholds of 0.977 and 0.994 and hold a cover of 0.002 [calc; code]. By the rules neither verdict is reached: the
fast responses differ in sign, so the sign belongs to each world's column, and the two cover rules hold PlaSim's
constants and `CONVDAY`, a value chosen by rule, with no value fitted on a run with an undiluted parcel. The base
carries Earth's cloud-water path (`CWGREF`, `CWSCALE`) and the ice optics with the lab's band shares, and its build
ends at patch 23, ahead of the cold cloud's factors. Terluna's fitted calibrations, the shortwave multipliers, the
water continuum, the gas bands, the longwave correction and the sunlight scale, act on the clear sky, whose absorbed
sunlight changes by 0.01 W/m², and on the base climate [read: `defaults.toml`; the runs' namelists; section 10]. The
lunar sign therefore reads as the scheme's drying of the free air, which Earth shares, acting on a column whose low
cloud lies above its moist layer. Two Earth-shaped values in that path stay untested: the critical humidity laid on
σ, 0.954 to 0.994 through the lowest 2.6 km of the lunar air, and the level sets, Earth's ten with one level between
σ 0.87 and 0.95 and the Moon's fifteen [int].

**Limits.** Each run is one realization of ten years, both lunar runs still warming and the Earth pair unsettled. The
Moon's records are means over 71.5 hours, ten positions of the Sun in a lunar day, and Earth's daily means leave the
hour of day out. The clear-sky fields are snapshots of each interval's last step, on Earth all at one hour of the
day, so the Earth pair's clear-sky values serve as differences alone. Relative humidity is computed from interval
means, and the group covers are random overlaps of those means: the substitution leaves 0.09 of the change on the
Moon, 0.21 on Earth and 0.27 in the first lunar day, whose groups the rules leave unranked. That day's surface is up
to 1.49 K warmer already, and Earth's thirty days are the first month of a cold start. The mechanism is read from the
code and from what varies together in the output; no run here varies a threshold, a level set or a calibration.
Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. Two pairs of runs, each side by side on 4 processes a run, would separate the threshold and
the level set from the worlds. The lunar pair once more, with `RCRIT` of the seven lowest layers taken at each
layer's height on Earth's scale height of 8 km in place of its σ (0.96, 0.86 and 0.85 above), a namelist entry: two
runs of ten lunar years, about 35 minutes. A low cover that rises with the mixing, or a fall in cover under half of
0.043, gives the lunar sign to the threshold's profile; a fall that persists gives it to the dry free air. And the
Earth pair on the Moon's fifteen levels: two runs of ten years, about 35 minutes by the ten-level runs' 22 minutes
scaled with the level count. A rise in low cloud that persists clears the level set, and one that vanishes gives
Earth's sign to its ten levels. Both wait on the author's word. Section 12 reports both pairs.

## 12. The critical humidity by height and the Earth pair on fifteen levels, 2 December 2026

Section 11's two pairs ran side by side on the compute machine, ten model years each on 4 processes in 45 to 49
minutes without an abort, under rules fixed before any of the four existed
(`lab/validation/cloud_threshold_and_levels.json`; research drive, `agents/cloud_threshold/`) [code; calc]. The lunar
pair repeats the twin runs' `base` and section 10's twin from the same start with six entries of `RCRIT` added: each
level of the low group takes PlaSim's rule at exp(−z / 8 km) in place of σ, z being the layer's height in the base's
global-mean column, and each run's printed namelist holds the fifteen values [code]. The Earth pair repeats section
8's undiluted run and its run at 2.1 per e-folding on four steps on the Moon's fifteen σ levels, written through
`NEQSIG`, `SIGH` and `TFRC` with the lunar runs' executable (build `61b9513fa4fc3c43`, whose manifest holds the
ten-level build's archive, 23 patches, flags and precision) and with every other entry kept [code]. CM1's five
coupling boxes were read beside them for cloud by height. The marks are section 11's, with three more fixed
beforehand: a second layer stands where the cover below σ 0.92 reaches 0.02 and exceeds its partner's by 0.01; the
base climate is changed where the undiluted run by height departs from `base` by more than twice the base's yearly
spread s in surface temperature or absorbed sunlight; and CM1 forms low cloud where its raining box holds a cloud
fraction of 0.01 below 3 km in a tenth of its outputs.

| The Moon's low group; σ | 0.818 | 0.855 | 0.889 | 0.924 | 0.954 | 0.977 | 0.994 |
|---|---|---|---|---|---|---|---|
| Height in the base's global mean, km [calc] | 10.7 | 8.4 | 6.3 | 4.3 | 2.6 | 1.2 | 0.3 |
| Critical humidity on σ; by height [code; calc] | 0.85; 0.85 | 0.855; 0.85 | 0.889; 0.85 | 0.924; 0.85 | 0.954; 0.85 | 0.977; 0.857 | 0.994; 0.961 |
| Cloud fraction, undiluted, years 6 to 10: on σ; by height | 0.032; 0.032 | 0.027; 0.030 | 0.017; 0.023 | 0.013; 0.022 | 0.004; 0.011 | 0.002; 0.005 | 0.002; 0.002 |
| Twin less base: on σ; by height | −0.017; −0.017 | −0.016; −0.019 | −0.009; −0.012 | −0.004; −0.008 | −0.001; −0.003 | 0.000; −0.001 | 0.000; 0.000 |
| Relative humidity by height: undiluted; twin less base | 0.68; −0.108 | 0.66; −0.106 | 0.65; −0.095 | 0.65; −0.076 | 0.66; −0.058 | 0.65; −0.041 | 0.67; −0.016 |

| Years 6 to 10 | Surface, K | Cloud cover | High, middle and low cover | Low group: σ 0.8 to 0.92; σ ≥ 0.92 | Absorbed sunlight, W/m² | Cloud's effect in sunlight, W/m² | Net at the top, W/m² |
|---|---|---|---|---|---|---|---|
| Moon, twin less base, on σ (section 11) | +3.26 | −0.043 | −0.029, −0.003, −0.036 | −0.034; −0.005 | +6.72 | +6.71 | +1.37 |
| Moon, twin less base, by height (in s) | +3.52 (13) | −0.043 (9) | −0.027, −0.003, −0.042 | −0.038; −0.010 | +7.42 (24) | +7.36 | +1.64 |
| Moon, undiluted by height less `base` (in the base's s) | −0.38 (1.5) | +0.012 (2.6) | +0.005, 0.000, +0.017 | +0.006; +0.016 | −1.40 (3.7) | −1.35 | −0.01 |
| Earth, mixing less undiluted, ten levels (section 11) | −6.03 | +0.032 | −0.040, −0.012, +0.073 | +0.003; +0.074 | −9.30 | −5.32 | −1.47 |
| Earth, mixing less undiluted, fifteen levels (in s) | −1.86 (2.9) | +0.013 (3.8) | −0.020, −0.033, +0.046 | +0.038; +0.009 | −0.92 (1.7) | −0.04 | +0.29 |

**The lunar sign is the dry free air's.** Under the thresholds by height the mixing lowers the lunar cover by 0.043,
as on PlaSim's thresholds, and the low group by 0.042 against 0.036, 33 times the undiluted run's yearly spread.
Neither alternative of section 11's mark is met, since the low cover falls and the total falls by twice the 0.0215
of the mark [calc]. The twin absorbs 7.42 W/m² more sunlight, 7.36 of it through the cloud's effect, and is 3.52 K
warmer, each a little above the earlier pair's 6.72 W/m² and 3.26 K. As in section 11, the day side holds −0.032 of
the cover and the afternoon −0.027, the first lunar day holds −0.024, and the relative humidity falls by 0.08 to 0.11
from σ 0.818 to 0.924, under thresholds of 0.85 at each of those levels [calc].

**The lower thresholds add cloud between 1.2 and 6.3 km and cool the base, and the lowest level stays below its
threshold.** In the undiluted run the cover gains 0.006, 0.009, 0.007 and 0.003 at σ 0.889 to 0.977, so the cover
below σ 0.92 is 0.036 against 0.020: 0.058 against 0.029 over the sea and 0.022 against 0.015 over the land, larger in
every quarter of the lunar day and largest in the afternoon, at 0.058 [calc]. By the mark a second layer stands; in
the global mean the cover still falls at every step from σ 0.818 to the ground, so the gain deepens the present
layer downward, and the lowest level keeps 0.002 at a relative humidity of 0.67 under its threshold of 0.961 [calc;
int]. This cloud answers the mixing as the layer above it does, with a fall of 0.010 (12 s), where Earth's low cloud
rises; in the three leading records, with the surfaces within 0.5 K, it is 0.004 larger with the mixing [calc]. The
undiluted run by height absorbs 1.40 W/m² less sunlight than `base` (3.7 s) under 0.012 more cover and is 0.38 K
colder (1.5 s), so the mark counts the base climate as changed, through the sunlight; over years 6 to 10 it warms by
0.17 K a year where `base` warms by 0.16 [calc].

**On fifteen levels Earth's low cloud still rises, and the cooling is a third of the ten-level pair's.** The low
group gains 0.046 with the mixing, 8.3 s and 0.63 of the ten-level pair's 0.073, so the mark clears the level set of
the sign of Earth's low cloud [calc]. The rise lies at σ 0.82 to 0.89 (+0.013, +0.020, +0.013), with the relative
humidity rising from σ 0.855 down, and the cover below σ 0.92 gains 0.009, where the ten levels gained 0.071 on their
one level at σ 0.924. The quantities set beside the mark follow the level set: the total cover rises by 0.013 against
0.032, the cloud's effect in sunlight changes by −0.04 against −5.32 W/m², the absorbed sunlight by −0.92 against
−9.30 W/m² and the surface by −1.86 against −6.03 K, and across the first thirty days the cover falls by 0.015 where
it rose by 0.009 [calc]. A fit of the albedo's change on the groups' covers gives the low group's rise 3.7 W/m² of
reflected sunlight on fifteen levels and 6.9 on ten, and gives the falls of the middle and high cover 3.5 W/m²
returned against 1.6 (r² 0.89 and 0.73) [calc; int]. The pair convects as the ten-level one does: the zero-buoyancy
diagnostic at 850 to 500 hPa reads −0.069 per km in the median and on the mean column with an undiluted parcel
(172,123 columns) and 0.226 and 0.180 with the mixing (86,769), beside −0.058 and −0.070 (173,202) and 0.227 and
0.176 (98,016) on ten levels, in the same rows of the marks [calc]. Over years 6 to 10 the undiluted run on fifteen
levels is 1.94 K warmer than its ten-level partner, and the two fifteen-level runs still warm by 0.41 and 0.46 K a
year [calc].

| CM1 box (rain over solar days 2 to 4, mm/day) | `sea_imposed` (1.16) | `sea_dgw_self` (0.12) | `sea_dgw` (0.15) | `sea_dgw_planet` (0.14) | `sea_wtg` (0.00) |
|---|---|---|---|---|---|
| Outputs of 472 with cloud below 3 km | 0 | 0 | 0 | 0 | 0 |
| Lowest level with a cloud fraction of 0.01, km (outputs; their median, km) | 10.0 (70; 11.8) | 12.7 (20; 13.8) | 5.3 (139; 7.3) | 5.7 (168; 7.3) | 9.3 (29; 9.3) |
| Relative humidity of the mean state below 3 km | 0.68 | 0.62 | 0.71 | 0.71 | 0.66 |

**CM1's boxes hold their lowest cloud at 5.3 km.** In each box, at each of the 472 three-hourly outputs of solar
days 2 to 4 and each of the 22 levels below 3 km, CM1 counts no grid point with 10⁻⁶ kg/kg of cloud water or cloud
ice [calc; code]. The box that rained holds cloud from 10.0 km upward, in the afternoon, and two of the four that
dried hold it from 5.3 and 5.7 km upward, by evening and night. Over the sea site the GCM's cover at σ 0.954, 0.977
and 0.994 is 0.006, 0.004 and 0.002 in `base`, 0.009, 0.002 and 0.001 in the twin, 0.018, 0.005 and 0.002 in the
undiluted run by height, and 0.035, 0.004 and 0.002 in its twin, which holds 0.101 at σ 0.954 after midnight; the
relative humidity there is 0.66 to 0.74 in the four runs. CM1 therefore lies nearest the runs on PlaSim's thresholds:
the mark's distance over the three lowest layers and the four quarters is 0.004 for each of them, 0.009 for the
undiluted run by height, a margin inside the 0.005 that the rules leave undecided, and 0.014 for its twin [calc].

**Limits.** Each run is one realization of ten years, read over five. The lunar runs still warm, and the fifteen-level
Earth runs are unsettled after a cold start, on a level set made for another world whose lowest layer is about 100 m
deep on Earth, under the ten-level pair's depth test and friction, and on a base climate 1.9 K warmer than the
ten-level pair's. The thresholds by height take one height for each layer and an Earth scale height of 8 km, and the
eight levels above the low group keep PlaSim's values. The lunar records are means over 71.5 hours, relative humidity
is computed from interval means, and group covers are random overlaps of those means. CM1's boxes are comparisons
under imposed couplings and no measurement: one realization each of 32 × 32 columns at 6 km, read over two solar days
and forced by Terluna's design climate, with cloud counted where the mean of a 6 km grid point holds it, so narrower
cloud escapes the count. Nothing here is a statement about the Moon's real climate.

**What follows** [prop]. The lunar sign of section 10 stands under either profile, so the lunar fixpoint with the
mixing on keeps its place, and PlaSim's thresholds on σ stay in the lunar runs until a resolved reference holds low
cloud. Two entries are proposed for the defect log, their text in the record: the critical humidity laid on σ, which
moves the lunar base by 1.4 W/m² of absorbed sunlight, and the ten levels' single layer for the low cloud, on which
the Earth control cools by 6.0 K with the mixing where fifteen levels give 1.9 K. Since the plan's gate read that
cooling on ten levels (section 9), the fifteen-level Earth pair continued to year 30, about 90 minutes side by side,
would give the gate a second level set. Each waits on the author's word.

**Afterwards, the same day.** The two entries entered the defect log as B46 and B47 (`notes/defect_log.md`), and the
continuation of the fifteen-level Earth pair is held (the author's decisions). The cross-check's mark at 3 km lies
below the level at which the boxes' surface air saturates on lifting: a parcel raised dry-adiabatically from 300 to
304 K at 1,216 hPa under the Moon's gravity saturates at 4.4 to 4.5 km from a relative humidity of 0.71, at 4.9 to
5.1 km from 0.68 and at 6.0 to 6.2 km from 0.62, where Earth's gravity gives 0.7 to 1.0 km [calc]. The absence of
cloud below 3 km is therefore the lifting's own and reads little about the thresholds, and the lowest cloud of the
two boxes at 0.71, 5.3 and 5.7 km, stands within 1.3 km of that level [int]. The box that rained holds its lowest
cloud at 9.3 km, about 4 km above the level at which its surface air would saturate, and the base of its mean cloud
water stands at 22.7 to 25.8 km in the middle half of the 316 outputs that hold any (the record's `cm1`,
`sea_imposed`): whether cloud is absent between 5 and 9 km in such a column, or a 6 km grid fails to lift surface
air into it, is untested. The next machine time is meant for a CM1 box
on a finer grid, provided the results in hand favour one (the author's direction); its sizing is ahead. Section 13
reports that box, on a 2 km grid over its first lunar daytime.

**The Earth pair continued to year 30, 2 December 2026.** The held continuation ran that evening: each fifteen-level
run went on from its restart of year 10 to year 30, its input files and executable matching their recorded sha256,
side by side on the compute machine in 77 and 81 minutes without an abort, under rules fixed beforehand
(`lab/validation/earth_fifteen_levels_settled.json`) [code; calc]. To section 9's settled marks the rules add the
share R of the ten-level pair's cooling of 6.03 K that the settled fifteen-level difference keeps: below 0.25 the
cooling belongs mostly to the level set, up to 0.75 partly, above it little.

| Years 21 to 30 | Surface, K (trend, K a year) | Vapour, kg/m² | Rain, mm/day | Tropical sea, K | Sea ice, million km² | Cloud cover; low group | Absorbed sunlight; outgoing infrared, W/m² | Diagnostic at 850 to 500 hPa, years 26 to 30, per km: median; mean column |
|---|---|---|---|---|---|---|---|---|
| Fifteen levels, undiluted | 299.69 (+0.004) | 58.8 | 4.27 | 308.88 | 0.6 | 0.464; 0.230 | 251.47; 251.72 | −0.063; −0.059 |
| Fifteen levels, mixing 2.1 | 299.15 (+0.044) | 52.1 | 4.30 | 307.70 | 0.7 | 0.459; 0.265 | 254.21; 254.14 | 0.215; 0.174 |
| Ten levels, Kuo (section 9) | 291.88 (+0.002) | 38.6 | 3.31 | 304.49 | 20.4 | 0.506; 0.296 | 240.20; 240.52 | −0.033; −0.031 |
| Ten levels, mixing 2.1 | 290.25 (+0.010) | 33.6 | 3.47 | 302.50 | 26.3 | 0.490; 0.343 | 239.97; 240.36 | 0.226; 0.176 |
| Ten levels, mixing 3.29 | 288.17 (−0.017) | 29.4 | 3.32 | 300.95 | 32.6 | 0.506; 0.365 | 236.15; 236.67 | 0.295; 0.239 |
| Observed | 288.0 | 25 | 2.7 | 299.6 | 20.9 | 0.68 | 240.9; 240.1 | 0.15 to 0.4 (ERA5) |

**By the rules the ten-level cooling belongs mostly to the level set, provisionally.** The undiluted run passes the
three settled marks, whereas the run with the mixing still warms by 0.044 ± 0.005 K a year (298.68 K in year 20,
299.18 K in year 25, 299.32 K in year 30) and counts as drifting [calc]. As it closes on its partner, the mixing run
less the undiluted run shrinks from −1.86 K over years 6 to 10 to −0.63 and −0.45 K over years 21 to 25 and 26 to
30; over years 21 to 30 it is −0.54 K, so R is 0.09, in the row "mostly", and the verdict stays provisional while
the difference shrinks by 0.040 ± 0.009 K a year, away from the row's bound at 1.51 K [calc]. The low cover still
rises with the mixing, by 0.035 at σ 0.82 to 0.92 (0.48 of the ten-level pair's 0.073), while the middle and high
covers fall by 0.055 and 0.021, so the mixing run absorbs 2.74 W/m² more sunlight where the ten-level pair absorbed
9.30 W/m² less [calc]; its remaining coolness goes with 6.7 kg/m² less vapour and 1.74 W/m² more clear-sky outgoing
infrared [int]. The diagnostic holds its ten-level rows on fifteen levels.

**Both fifteen-level runs stand 11 K above the observed surface.** They hold 0.6 and 0.7 million km² of sea ice
against the climatology's 20.9, with a cover of 0.13 and 0.14 at σ ≥ 0.92 where the settled ten-level runs hold 0.23
to 0.27, under critical humidities of 0.954 to 0.994 on the Moon's three lowest levels (B46) [calc; code]. Within
the pair the gate's second clause marks the surface temperature, the vapour and the tropical sea temperature as moved
toward the observed Earth and rain, cloud cover, absorbed sunlight and outgoing infrared as moved away, so the record
draws no verdict; beside the settled ten-level Kuo run each fifteen-level run lies farther from the observed value in
eight of the nine quantities, the net flux at the top excepted [calc].

**Limits.** Each run is one realization of thirty years from a cold start on a 50 m slab sea, and the mixing run
still drifts. The reference of 6.03 K is a value of years 6 to 10, the ten-level undiluted run having ended at year
10 while it warmed by 0.37 K a year. The Moon's fifteen levels carry the control into a climate nearly free of sea
ice, so R joins the layers under the cloud with a base climate 8 to 9 K warmer; clause 1 of the gate is unread there.

**What the pair says of the mixing's rate.** The size of the ten-level cooling is the ten levels' own, and the Moon's
fifteen levels serve poorly as an Earth control, so on neither level set does Earth's surface temperature choose a
rate: the ten levels' gate stays mixed (section 9), and the fifteen levels answer the mixing with 0.5 K. The
diagnostic's reading holds on both level sets, 0.215 and 0.226 per km at 2.1 per e-folding and inside ERA5's range, so
the choice rests on the dilution observed on Earth [int]. The report of years 6 to 10 above gave the pair's difference
and left its state unsaid: in year 10 the undiluted run and the mixing run already stood at 298.56 and 296.72 K, 9 to
11 K above the observed surface [calc].

**What follows** [prop]. Two steps would firm the reading: the ten-level undiluted run continued to year 30 (about
45 minutes, 10 GB), and Kuo's
scheme, the undiluted parcel and the mixing on a level set made for Earth with several layers below σ 0.8 (three
thirty-year runs, about 90 minutes and 35 GB). Each waits on the author's word, and B47 holds the settled result.

**The level set and the scheme separated on Earth, 3 December 2026.** Two runs filled the open corners of the table of
Kuo's scheme and the undiluted Betts–Miller scheme on ten and on fifteen levels, under rules fixed beforehand
(`lab/validation/earth_level_set_and_scheme.json`): Kuo's scheme for thirty years from a cold start on the fifteen
levels, in a folder that differs from the fifteen-level undiluted run's in `NPRC` and the seven Betts–Miller entries
alone and from the ten-level Kuo control's in `NEQSIG`, `SIGH` and `TFRC` alone, and the ten-level undiluted run
continued from its restart of year 10, in 96 and 40 minutes side by side without an abort [code]. With W the 7.81 K of
the fifteen-level undiluted run over the ten-level Kuo run, the rules give the level set the share λ = 0.5 + (K₁₅ −
B₁₀)/2W of the two new runs' settled temperatures: the warmth belongs to the level set from 0.75, to the scheme up to
0.25 and to both between.

| Years 21 to 30 | Surface, K (trend, K a year) | Vapour, kg/m² | Rain, mm/day | Tropical sea, K | Sea ice, million km² | Cloud cover; at σ ≥ 0.92; low group | Absorbed sunlight; outgoing infrared, W/m² | Diagnostic at 850 to 500 hPa, years 26 to 30, per km: median; mean column |
|---|---|---|---|---|---|---|---|---|
| Fifteen levels, Kuo (new) | 294.33 (+0.012) | 40.6 | 3.42 | 305.87 | 9.9 | 0.540; 0.208; 0.357 | 241.82; 242.04 | −0.006; −0.007 |
| Ten levels, undiluted (new) | 297.58 (+0.038) | 57.2 | 4.15 | 308.19 | 7.0 | 0.453; 0.175; 0.267 | 249.75; 250.09 | −0.058; −0.066 |
| Fifteen levels, undiluted | 299.69 (+0.004) | 58.8 | 4.27 | 308.88 | 0.6 | 0.464; 0.130; 0.230 | 251.47; 251.72 | −0.063; −0.059 |
| Fifteen levels, mixing 2.1 | 299.15 (+0.044) | 52.1 | 4.30 | 307.70 | 0.7 | 0.459; 0.136; 0.265 | 254.21; 254.14 | 0.215; 0.174 |
| Ten levels, Kuo | 291.88 (+0.002) | 38.6 | 3.31 | 304.49 | 20.4 | 0.506; 0.233; 0.296 | 240.20; 240.52 | −0.033; −0.031 |
| Ten levels, mixing 2.1 | 290.25 (+0.010) | 33.6 | 3.47 | 302.50 | 26.3 | 0.490; 0.260; 0.343 | 239.97; 240.36 | 0.226; 0.176 |
| Observed | 288.0 | 25 | 2.7 | 299.6 | 20.9 | 0.68 | 240.9; 240.1 | 0.15 to 0.4 (ERA5) |

**By the rules the warmth belongs to both, 0.29 of it to the level set and 0.71 to the scheme, provisionally.** The
level set warms Earth by 2.44 K under Kuo's scheme and by 2.11 K under the undiluted Betts–Miller scheme, while the
scheme warms Earth by 5.70 K on ten levels and by 5.37 K on fifteen, the two adding to within −0.33 K [calc]. K₁₅ −
B₁₀ is −3.25 K, 0.65 K from the scheme's row at −3.91 K. The fifteen-level Kuo run passes the three settled marks
(288.37 K in year 1, 293.46 K in year 10, 294.22 K in year 20, 294.32 K in year 30), whereas the ten-level undiluted
run still warms by 0.038 ± 0.006 K a year (296.45 K in year 10, 297.42 K in year 20, 297.74 K in year 30) and counts
as drifting, so the verdict stays provisional: at the present −0.026 ± 0.008 K a year the difference reaches the
scheme's row in about 26 years [calc].

**Both new runs stand above the observed surface**, Kuo's scheme on the fifteen levels by 6.33 K and the ten-level
undiluted run by 9.58 K. Taken as the gate's fix, the undiluted Betts–Miller scheme keeps the net flux at the top
within 2σ of Kuo's run on each level set and moves the other eight quantities away from the observed Earth, its cloud
reflecting 6.0 and 6.7 W/m² less sunlight than the cloud under Kuo's scheme on ten and on fifteen levels [calc]. Under
Kuo's scheme the fifteen levels hold a low group of 0.357 where the ten hold 0.296, under the critical humidities of
B46, and their 2.44 K goes with 10.5 million km² less sea ice. Against the ten-level undiluted run's 297.58 K the
mixing at 2.1 per e-folding cools the ten-level control by 7.33 K, of which the fifteen-level pair's 0.54 K is 0.07,
in the row "mostly" as before [calc].

**Limits.** Each run is one realization; the ten-level undiluted run still drifts, and by the rules' formula the
scheme's share grows as it warms. The fifteen levels are the Moon's, so the level set's 2.1 to 2.4 K joins the layers'
depths with B46's thresholds. Why the Betts–Miller scheme's cloud reflects less sunlight is unread.

**What follows for the Open Moon's design run** [int; prop]. On the fifteen levels, whose low group holds seven layers
where the ten levels hold three, the Betts–Miller scheme warms the Earth control over Kuo's scheme by 5.4 K with the
undiluted parcel and by 4.8 K with the mixing at 2.1 per e-folding, so its ten-level agreement with Kuo's run rests on
the single low layer's answer to the mixing (B47). By this record the scheme as it stands fails the Earth gate apart
from that layer, and a design run that uses it would carry a scheme that warms Earth by about 5 K; the acceptance and
the decision are the author's. Three steps would firm the reading: the ten-level undiluted run continued for thirty
further years (about 60 minutes, 14 GB), a reading of where the Betts–Miller runs lose the cloud that Kuo's runs hold
(no model run), and Kuo's scheme on the fifteen levels with B46's profile by height (about 96 minutes, 16 GB). Each
waits on the author's word.

## 13. The raining sea box on a 2 km grid, 2 December 2026

Section 12 left one reading untested: that a 6 km grid fails to lift the raining box's surface air to the level at
which it saturates. The study `open-moon-fine-grid` extends the coupling study by one case, `sea_imposed_2km`, the
imposed box on 96 × 96 columns of 2,000 m over the same 192 km square, with a step entry of 40/3 s and every other
setting kept. The lab's writer gives it 42 of the imposed box's 43 input files byte for byte and a namelist that
differs in `nx`, `ny`, `dx`, `dy` and `dtl`, and it runs the 6 km run's executable [code]. The box ran on the
compute machine under the lab's runner from its start at sunrise through 15 model days, 5.6 hours past the first
sunset. Its first day took 545 s on 16 threads, which projected 2.3 hours against a gate of 5, and the 15 days took
2.52 hours with no abort, CM1 stepping at 26.5 s where the 6 km box steps at 80 s [calc]. The partner is the 6 km
run of 30 November as it stands, since the present writer returns that run's case byte for byte [code]. Rules fixed
while the first day was being computed, before any output of the 2 km box was read, state the windows, the
quantities and five marks (`lab/validation/fine_grid_box.json`; research drive, `agents/fine_grid/`).

The saturation level z_s of an output is the height at which a parcel lifted dry-adiabatically from the lowest
level's domain-mean air saturates, by Bolton's saturation pressure and the box's own pressure profile, and an output
holds cloud at the saturation level where a cloud fraction of 0.01 lies within 1.5 km of z_s. Each mark is drawn in
the whole daytime, 118 three-hourly outputs and 14 daily fields, and from noon to sunset, 59 and 7. A mark that
compares window means takes as its yardstick σ, the 6 km box's standard deviation across the window's outputs; the
6 km box's cloud counts are zero at every output, so the cloud marks take the counts' own least steps.

| | Daytime, 6 km | Daytime, 2 km | Noon to sunset, 6 km | Noon to sunset, 2 km |
|---|---|---|---|---|
| Saturation level of the lowest level's air, km (its range) | 4.83 (4.15 to 5.43) | 5.33 (4.60 to 6.01) | 4.75 (4.15 to 5.32) | 5.10 (4.60 to 5.47) |
| Outputs with cloud within 1.5 km of it | 0 of 118 | 0 of 118 | 0 of 59 | 0 of 59 |
| Outputs with any cloud below 12 km | 0 | 0 | 0 | 0 |
| Lowest cloud, km: the median of the outputs that hold cloud; the least | 65.8; 12.7 | 65.8; 12.7 | 65.8; 12.7 | 65.8; 12.7 |
| Largest time-mean cloud fraction: below 12 km; 12 to 40 km; above 40 km | 0; 0.091; 0.53 | 0; 0.080; 0.53 | 0; 0.182; 1.00 | 0; 0.159; 1.00 |
| Largest ascent below 12 km, m/s | 0.35 | 0.86 | 0.35 | 0.86 |
| Weakest link of the ascent from 1 km to z_s, m/s, at its largest | 0.086 | 0.20 | 0.074 | 0.20 |
| Vapour flux at 1 km, W/m²: resolved; parameterised | 20.3; 29.8 | 44.3; 12.2 | 29.6; 18.7 | 41.5; 7.6 |
| Vapour flux at 3 km, W/m²: resolved; parameterised | −0.32; −7.6 | −0.33; −5.7 | −0.31; −12.1 | −0.30; −10.3 |
| Vapour flux at 5 km, W/m²: resolved; parameterised | −0.19; +1.4 | +0.14; +1.9 | −0.29; −1.6 | +0.05; −1.4 |
| Evaporation, W/m² | 84.7 | 91.4 | 76.3 | 81.0 |
| Boundary layer, km: CM1's depth; the mixed layer's top | 1.76; 1.62 | 1.71; 1.49 | 1.54; 1.46 | 1.48; 1.33 |
| CAPE of CM1's parcel, J/kg | 264 | 173 | 440 | 313 |
| Rain, mm/day (the first output at 0.1 mm/day: 267 h in both boxes) | 0.138 | 0.138 | 0.276 | 0.276 |

| Height, km | 0.05 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 5 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| The 6 km box from noon to sunset: vapour, g/kg; relative humidity | 15.75; 0.69 | 15.01; 0.69 | 14.33; 0.68 | 12.20; 0.57 | 10.15; 0.46 | 9.69; 0.43 | 10.32; 0.46 | 12.58; 0.62 | 11.58; 0.82 |
| 2 km less 6 km from noon to sunset: vapour, g/kg; relative humidity; temperature, K | −0.37; −0.019; +0.06 | −0.20; −0.013; +0.09 | +0.14; +0.004; +0.06 | +0.46; +0.021; 0.00 | +0.49; +0.022; +0.01 | +0.41; +0.017; +0.03 | +0.24; +0.010; +0.04 | −0.03; −0.003; +0.06 | +0.17; +0.015; −0.06 |
| 2 km less 6 km in the daytime: vapour, g/kg; relative humidity; temperature, K | −0.52; −0.027; +0.08 | −0.34; −0.021; +0.12 | +0.01; −0.003; +0.09 | +0.40; +0.018; +0.01 | +0.51; +0.025; −0.03 | +0.45; +0.022; −0.03 | +0.28; +0.014; −0.02 | −0.01; −0.001; +0.02 | +0.09; +0.008; −0.03 |

**Neither grid forms cloud at the saturation level.** In both windows the 2 km box holds cloud within 1.5 km of z_s
at none of its outputs and no cloud of any count below 12 km, as the 6 km box does, and the daily fields of the 2 km
box hold no cloudy point below 12 km whether counted on its own columns or on their means over blocks of 6 km
[calc]. The two boxes form their first cloud at the same output, 168 h, near 82 km; through the afternoon their
lowest cloud descends from 72 km to 22 km at 6 km and to 20 km at 2 km, and it stands at 12.7 km in the last
output before sunset. By the rules the first mark reads no change beyond the margin: a grid of 2 km leaves the air
at the saturation level as clear as a grid of 6 km does, which clears the 6 km grid's width as the cause across
this stretch and leaves the column and its forcing. The second mark reads no change in cloud amount below 12 km
[calc]. Between 22 and 30 km the time-mean fraction reaches 0.18 at 6 km and 0.16 at 2 km from noon to sunset.

**The fine grid resolves the boundary layer's overturning and lifts no air through the dry layer above it.** At 1 km
the 2 km box carries 44 W/m² of vapour upward on its resolved motion in the daytime where the 6 km box carries 20, and
its boundary-layer scheme carries 12 where the coarse box's carries 30, so the sum rises from 50 to 57 W/m² [calc]. In
the daily fields 8.7% of its points at 0.95 km rise faster than 0.1 m/s against 0.13%, and the means of its fields
over blocks of 6 km hold 15.5 of the 50.5 W/m² of its resolved flux there, the remainder being carried by eddies
narrower than a 6 km column [calc]. Above the mixed layer the two boxes agree: the resolved flux at 3 km is −0.33 and
−0.32 W/m², the largest ascent in the daily fields between 2.2 and 2.9 km is 0.15 m/s at 2 km and 0.04 m/s at 6 km,
and no daytime output of either box holds an ascent of 0.5 m/s at every level from 1 km to z_s, the weakest link
reaching 0.20 and 0.086 m/s [calc]. Below 7 km the largest relative humidity that a daily field holds is 0.80, at the
mixed layer's top near 1.2 km, in both boxes, and between 2.2 and 2.9 km it is 0.48 to 0.53 from noon to sunset, over
window means of 0.43 to 0.48. The third mark therefore reads no change: the weakest link stays under 0.36 m/s, the
6 km box's largest ascent at any level below 12 km, and the resolved fluxes at 3 and 5 km lie within σ of the 6 km
box's [calc].

**The rain is the same and falls from layer cloud aloft.** Both boxes rain 0.138 mm/day in the daytime and
0.276 mm/day from noon to sunset, from the same first output at 0.1 mm/day, 267 h, while neither holds cloud below
20 km before the last output of the daytime, so the fourth mark reads unchanged [calc]. The two outputs after
sunset are readings alone: both boxes then hold their lowest cloud at 12.7 km, 7.3 to 7.6 km above z_s, with a
share of 0.07 of the points cloudy at that level in the field of day 15, and they rain 0.36 and 10.0 mm/day at 6 km
and 0.35 and 3.8 mm/day at 2 km, under ascents that reach 2.2 and 3.1 m/s below 12 km. At 360 h the weakest link
from 1 km to z_s is 0.56 m/s at 6 km and 1.65 m/s at 2 km while the band about z_s stays clear, the case the rules
name: ascent that reaches the saturation level of the surface air and forms no cloud there [calc].

**The mean state stays within its yardsticks from noon to sunset, and the saturation level stands higher on the fine
grid.** The 2 km box's lowest half kilometre is 0.2 to 0.5 g/kg drier than the 6 km box's and its air from 1.5 to
2.5 km is 0.4 to 0.5 g/kg moister, under an evaporation 4.7 to 6.7 W/m² larger, and its temperature stays within
0.12 K of the 6 km box's at every height to 12 km [calc]. The resolved overturning, which carries the added flux at
1 km, accounts for the exchange [int]. With the lowest level at a relative humidity of 0.67 against 0.70, z_s stands
0.49 km higher in the daytime and 0.35 km higher from noon to sunset, and CAPE is lower by about a third [calc]. The
fifth mark reads changed in the daytime, through z_s alone at 1.3 yardsticks, and undecided from noon to sunset, where
the largest difference, the vapour at 2 km, reaches 0.97 of its yardstick; since the windows differ, the rules let the
afternoon decide and the mark stands undecided [calc]. By section 10's measure the two boxes agree: relative to the
lowest level the mean temperature between 20 and 70 km is −44.9 K at 6 km and −45.0 K at 2 km from noon to sunset, and
the five heights from 20 to 70 km agree within 0.2 K [calc].

**What the stretch tests.** Through the first daytime the mixed layer is 1.1 to 2.2 km deep in both boxes and z_s
lies 4.1 to 6.0 km up, across a layer whose relative humidity falls to 0.43 near 2.5 km, and CM1's own level of free
convection stands at 7.3 to 14.0 km from noon to sunset [calc]. A grid three times finer raises the vertical
wind's standard deviation at 1 km from 0.015 to 0.058 m/s in the daytime and leaves the air from 4 to 12 km within
0.2 g/kg and 0.1 K of the coarse box's, so in these hours the surface air stays some 3 km short of its saturation
level on either grid, held there by the column's dry layer and its stability [int]. Neither box convects from its
lower air before sunset, and the deep convection that opens after sunset starts with its cloud at 12.7 km on both
grids. The reading of section 12 that a coarse grid under-lifts is thus unsupported where it could be tested here,
and the afternoons of the settled days, in which the 6 km box rains from cloud at 9.3 km upward, lie outside the
stretch [int].

**Limits.** Each box is one realization, and CM1 seeds the start's perturbations by grid point. Both boxes are in
their first lunar daytime from the same start, so the comparison shows what the grid changes in the same early stretch
and makes no statement about settled states or about the Moon's real climate. The comparison holds two widths, 6 km
and 2 km, and grids finer than 2 km are untested. The forcing, the nudging and the boundary-layer scheme with its
length are the 6 km box's on both grids, and at 2 km the grid resolves part of the overturning beside the scheme that
stands for it. A cloud fraction counts grid points of each box's own width, bridged by the share of one 6 km column
and by the daily fields' block means. The fields in three dimensions exist once a day, and the domain diagnostics are
instants 3 hours apart. The saturation level is that of the lowest level's mean air: in the 14 daytime fields the
moistest point of the lowest level saturates 0.1 to 1.0 km lower at 6 km and 0.5 to 0.9 km lower at 2 km, inside the
band. The 6 km box ran on 4 threads and the 2 km box on 16, and patch 13's identity across thread counts was tested on
the 6 km box alone. The reading scripts were hashed after the readings, so their file times alone place them before
the first reading of the 2 km box.

**What follows** [prop]. The 2 km box stands paused at day 15 and can resume. Continued to day 45, 30 model days
and about 5.0 hours on 16 threads at this run's 605 s a model day, it would reach the sunset of its second daytime,
an afternoon in which the 6 km box rains 2.6 mm/day and holds cloud below 12 km in 14 of its 59 outputs, from
11.8 km upward, with none within 1.5 km of its z_s of 4.6 km [calc]; the same rules would then read a stretch in
which the coarse box convects. The first afternoon of the coupling test's own read window ends at day 74, about
9.9 hours from the pause. Without machine time, the 6 km box's solar days 2 to 4 can be read for the level its
convection starts from: the saturation levels of the surface parcel and of a parcel taken from the moist air above
8 km, each set against the base of the afternoon's cloud at 9.3 km, would identify the air that cloud condenses
from. Each waits on the author's word. Section 14 takes that reading of solar days 2 to 4 and finds the cloud
condensing from the moist air aloft.

## 14. The air the raining box's cloud condenses from, 2 December 2026

Section 13 left the settled afternoons unread, in which the 6 km box convects under a lowest cloud near 9 km while its
surface air saturates near 5 km. This section reads the existing run of `sea_imposed` over solar days 2 to 4, 89 daily
fields and 708 three-hourly diagnostics, for the air that cloud condenses from; each [calc] is a calculation on that
run's output, and no model ran. Rules fixed before those outputs were read (`lab/validation/cloud_origin_box.json`;
research drive, `agents/cloud_origin/`) call a column convective where a point holds 1e-5 kg/kg of cloud water plus ice
and rises at 0.5 m/s, take the lowest such point as its updraught base and the foot of the unbroken cloud around it as
its cloud base, and separate the low base, under 15 km, from the main mass, from 15 to 40 km. Three marks are read in
each class, and the verdict rests on the afternoons: of 23 fields 19 hold a convective column, 12 the low class (4, 3
and 5 in the three afternoons) and 13 the main class, while no morning field holds one and 27 of the 45 night fields
hold the main class and none the low [calc].

| Afternoons of solar days 2 to 4 | Low base: 12 fields, 238 columns | Main mass: 13 fields, 371 columns |
|---|---|---|
| Mark 1: lowest cloud base of a field, km (its range); its height above the saturation level of the lowest level's air (4.7 km), km | 10.9 (10.0 to 12.7); 6.5 (5.1 to 7.8) | 16.1 (16.1 to 39.8), the median base 22.1; 12.0 (11.2 to 35.7) |
| Mark 1: levels whose box-mean air, lifted dry-adiabatically, saturates within 1.5 km of the base, km; fields that read aloft | 2.9 to 10.9; 12 of 12 | 13.8 to 15.5, and 18.9 to 22.1 for the median base; 12 of 13 |
| Mark 2: θ_e, K, and total water, g/kg: updraught bases; mixed layer (below 1 km); the 3 km under the bases | 323.8, 11.67; 326.4, 14.4; 322.1, 11.1 | 315.5, 5.48; 326.3, 14.4; 314.3, 5.7 |
| Mark 2: share of mixed-layer air between those two, in yardsticks of 1 K and 0.5 g/kg (its quartiles); from total water alone; from θ_e alone | 0.20 (0.10 to 0.36); 0.15; 0.50 | 0.03 (0.00 to 0.08); 0.00; 0.11 |
| Mark 2: nearest level of the mean column, km; its distance, yardsticks | 9.3; 0.36 | 23.9; 1.46 |
| Mark 3: root of the ascent (0.05 m/s) with a moist anomaly under the base, km (its quartiles); its depth under the base, km; columns rooted in the mixed layer | 7.9 (6.2 to 10.9); 3.9; 7 of 238 | 22.1 (17.4 to 27.8); 1.8; 0 of 371 |
| Mark 3: the columns' mean vertical wind at 1, 2.5, 5 and 8 km; under the base, m/s | −0.03, −0.05, −0.04, +0.07; +0.62 | −0.09, −0.21, −0.42, −0.50; +0.37 |

**The cloud of both classes condenses from moist air aloft.** Each mark reads aloft in each class, at ascents of 0.1,
0.5 and 1.0 m/s and at cloud counts of 1e-5 and 1e-6 kg/kg, so by the rules the verdict is moist air aloft [calc]. The
low base stands 6.5 km above the saturation level of the lowest level's air and 3.0 to 5.6 km above that of every level
of the mixed layer, and its updraught bases hold 11.67 g/kg of total water where the mixed layer holds 14.4. By marks 1
and 2 the origin may lie anywhere from 1.9 to 10.9 km, a layer whose box-mean air stays within 2 yardsticks of the
updraught bases' and saturates within 1.5 km of the base from 2.9 km upward; the roots of mark 3 and the inhibition
below narrow it to the upper part, from about 6 km to the base. The main mass condenses from the air within about 3 km
under its own bases, between about 14 and 24 km, at a θ_e 11 K below the mixed layer's [calc]. In the three-hourly
diagnostics 118 of the 177 afternoon outputs hold their lowest cloud below 15 km, at 11.8 km in the median and 9.3 km
at the least, and in them the box rains 5.2 mm/day, against 0.75 mm/day in the 36 whose lowest cloud lies from 15 to
40 km [calc].

**The surface air lies under 63 to 79 J/kg of inhibition and the air aloft under 2 to 7 J/kg.** In the afternoon
fields' mean column under lunar gravity, a pseudo-adiabatic parcel from the lowest level holds a CAPE of 1,882 J/kg
under an inhibition of 63 J/kg, with free convection from 9.3 km, 4.7 km above its saturation level, and the mixed
layer's parcel 1,523 J/kg under 79 J/kg (CM1's own parcel: 1,579 and 73 J/kg), while parcels from 7.9 and 10.0 km hold
1,066 and 980 J/kg under 6.6 and 2.0 J/kg [calc]. An inhibition of 2 J/kg equals the kinetic energy of the largest
ascent the fields hold at those heights, 2.0 m/s, whereas 63 to 79 J/kg equals that of 11 to 13 m/s where the largest
ascent below 5 km is 1.85 m/s, so the box's ascents can lift the air aloft to free convection and fall far short of it
for the mixed layer's air [int]. In the mornings, when no field convects, the parcels from 7.9 and 10.0 km stand under
24 and 15 J/kg [calc].

**The imposed advection moistens the layer the low cloud condenses from.** From the mornings to the afternoons the
vapour of the layer from 8 to 12 km rises from 9.0 to 11.1 g/kg and its relative humidity at 10 km from 0.64 to 0.85.
Through the mornings the layer gains 0.24 g/kg per Earth day, of which the advection by local time that patch 17
imposes (`terluna_lsadv.txt`) supplies 0.18, the box's resolved motion 0.06 and the boundary-layer scheme 0.05; in the
afternoons the imposed advection adds 0.27 while the resolved motion removes 0.30 and the microphysics returns 0.13,
the terms summing to within 0.03 g/kg per day of the observed change [calc; read: the run's input file]. Through the
daytime the same file dries the air at 1 km by 1.5 to 2.1 g/kg per day [read], so the low cloud's base follows the
humidity that the GCM's circulation, as imposed, gives the air between 5 and 12 km [int].

**Limits.** The run is one realization of one box on a 6 km grid, and its fields are instants one Earth day apart, 12
and 13 of them under the two verdicts, so each cloud is caught at one stage and a root cut off behind a risen parcel
reads as shallow. Mark 2's share is a projection on two end members: 96 of the 238 low-class bases exceed 0.25, none
reaches 0.75 and θ_e alone gives 0.50, so a minor share of mixed-layer air in the low cloud stays open. The main mass's
updraught bases hold 0.53 g/kg of precipitating water, so their reading rests on θ_e. The parcel is pseudo-adiabatic
and liquid and rises through box means, the budget's terms are instants 3 hours apart with patch 17's term taken from
the input file, and the readings beside the marks were chosen after the marks were read. The budget's sum leaves out
the three terms CM1 writes as turbulent transport (`qvb_vturbr`, `qvb_vturbs`, `qvb_vturbd`), which the later record
lists beside it: in each part of the day, at 1 km and from 8 to 12 km, they equal the sum of the resolved motion, the
implicit diffusion and the boundary-layer scheme within 0.13 g/kg per day, as a second count of the same transport
would [calc; int]. Each reading is an observation of this run under its imposed forcing and makes no statement about
the Moon's real climate.

**The other four sea boxes.** The same rules and readers, unchanged, read the study's other boxes
(`lab/validation/cloud_origin_other_boxes.json`) and return this section's readings for `sea_imposed` byte for byte.
Each coupled box makes its own large-scale ascent under a table of patch 17 that moistens every level [read: the runs'
namelists].

| Afternoons of solar days 2 to 4 | `sea_imposed` | `sea_dgw_self` | `sea_dgw` | `sea_dgw_planet` | `sea_wtg` |
|---|---|---|---|---|---|
| Large-scale ascent [read] | the GCM's mean wind, imposed | damped gravity wave against the imposed box's own mean | damped gravity wave against the GCM's air, at the site's footprint | the same wave at the Moon's radius | weak temperature gradient against the GCM's air |
| Rain over solar days 2 to 4, mm/day | 1.03 | 0.14 | 0.30 | 0.25 | 0.0001 |
| Fields and columns: low class; main class | 12, 238; 13, 371 | 5, 84; 4, 55 | 6, 144; 3, 11 | 3, 39; 1, 3 | none; none |
| Mark 1, low class: base, km; its height above the lowest level's saturation level, km; reading | 10.9; 6.5; aloft | 12.7; 7.2; aloft | 7.9; 3.4; undecided (3 fields surface, 3 aloft) | 7.3; 3.3; surface (2 of 3 fields) | |
| Mark 2, low class: total water at the updraught bases, in the mixed layer and in the 3 km under the bases, g/kg; share; reading | 11.7, 14.4, 11.1; 0.20; aloft | 10.2, 13.4, 10.5; −0.08; aloft | 13.9, 15.0, 14.7; −0.06; aloft | 15.4, 15.6, 15.9; −0.03; aloft | |
| Mark 3, low class: root, km; columns rooted in the mixed layer; reading | 7.9; 7 of 238; aloft | 10.9; 0 of 84; aloft | 7.9; 0 of 144; aloft | 6.7; 0 of 39; aloft | |
| Verdict by the rules | moist air aloft | moist air aloft | moist air aloft | undecided | undecided |
| Lowest cloud of the three-hourly outputs: outputs of 177 that hold it below 15 km; its height, km | 118; 11.8 | 36; 12.7 | 47; 7.3 | 21; 7.9 | 58; 9.3 |
| Level of least lift to saturation between 2 and 15 km, km; that lift, km | 11.8; 1.7 | 11.8; 3.1 | 6.2; 1.8 | 5.7; 1.4 | 8.6; 0.5 |
| CAPE and inhibition of the lowest level's parcel; CAPE of parcels from 7.9 and 10.0 km, J/kg | 1,882, 63; 1,066, 980 | 1,882, 62; 535, 579 | 433, 21; 15, 0 | 546, 24; 0, 0 | 75, 15; 17, 0 |
| Vapour from 8 to 12 km, g/kg; the table's and the ascent's terms there; the same terms at 0.95 km, g/kg per day | 11.1; +0.27, −0.04; −1.46, +0.36 | 10.0; +0.30, +0.15; −1.26, +0.05 | 10.9; +0.30, +0.34; −1.26, +0.07 | 10.2; +0.30, +0.14; −1.26, +0.03 | 11.5; +0.30, +0.07; −1.26, +0.14 |

**`sea_dgw_self` and `sea_dgw` read moist air aloft; `sea_dgw_planet` and `sea_wtg` are undecided.** `sea_dgw_self`
repeats the imposed box's reading at each pair of thresholds. In `sea_dgw` the low base stands 1.7 km above the mixed
layer's highest saturation level, against mark 1's band of 1.5 km, and at an ascent of 0.1 m/s mark 1 reads surface,
which leaves the low class undecided, as it is in `sea_dgw_planet`, whose 39 columns fall in one afternoon. At night,
which decides nothing, these two boxes hold cloud 1.1 and 1.4 km above the surface air's saturation level in 246 and
318 of 354 outputs, convective in 19 and 34 of 45 fields, where mark 1 reads surface, mark 2 mixed and mark 3 aloft:
none of 83 columns and 17 of 171 are rooted in the mixed layer. `sea_wtg` holds layer cloud at 9.3 km, in up to 599 of
1,024 columns, none of whose 1,603 cloudy points rises at 0.5 m/s [calc].

**Each box's lowest cloud follows the humid layer aloft, whose height the coupling sets.** In the afternoons the lowest
cloud stands at, or up to 2.2 km above, the level of least lift, while the lowest level's air saturates between 4.2 and
5.6 km in all five boxes [calc]. The table moistens the layer from 8 to 12 km alike, and each coupling's ascent
moistens a different layer: the wave run against the GCM's air adds 0.33 to 0.40 g/kg per day at 6.7 to 7.9 km in the
afternoons of `sea_dgw`, whereas `sea_dgw_self` holds the imposed box's dry layer (relative humidity 0.53 to 0.64 from
2.5 to 8 km) and its high base [calc]. Where the humid layer lies 1 to 3 km above the surface air's saturation level,
the two origins differ by 2.3 to 4.3 yardsticks and mark 3 alone separates them [int].

**Limits of the four readings.** The verdicts rest on 5 and 4 afternoon fields in `sea_dgw_self`, 6 and 3 in `sea_dgw`
and 3 and 1 in `sea_dgw_planet`, under classes fixed for `sea_imposed`; the level of least lift was chosen after the
marks were read, and the term that keeps the air from 4.8 to 6.7 km humid through the nights is unread. Each reading is
an observation of its run under its coupling and makes no statement about the Moon's real climate.

**What follows** [prop]. Reading the coupled boxes' table by height and the vapour budget from 4 to 8 km, minutes
without a run, would split the humid layer's moistening between the table and the wave. A repeat of `sea_dgw_planet` to
its second sunrise (59 model days, about 0.8 hours alone on 4 threads at the imposed box's rate) with a passive tracer
released in the mixed layer and fields every 3 hours through one night would measure the mixed-layer share of the cloud
near the surface air's saturation level, and the same tracer in the imposed box to its second sunset (45 model days,
about 0.6 hours) would measure it for the high base. A repeat of the imposed box with patch 17's vapour tendency
removed above 3 km (118 model days, about 1.5 hours alone on 4 threads) would test whether the imposed moistening sets
the level the convection starts from. Each run waits on the author's word.

**Where this line of readings stops, 2 December 2026.** Sections 12 to 14 give the lab three facts about its coupling
boxes. Under lunar gravity the boxes' surface air saturates on lifting between about 4 and 6 km, so the absence of
cloud below that level reads the gravity and the air's humidity [calc]. Above it, each box's lowest cloud follows the
humid layer aloft, which the table of patch 17 and the coupling's ascent build, and each of the five boxes takes that
table from the GCM's run, so a box's cloud base tests the GCM's low cloud only as far as its forcing is independent of
the GCM [read; int]. A 2 km grid leaves the first daytime's cloud and rain as the 6 km grid has them [calc]. An
investigation earns its machine time by moving the lab along (the author's direction of 2 December 2026), and the
readings and repeats proposed above explain the boxes further while settling no step of `PLAN.md` as it stands [int];
each therefore stays a noted candidate, and the work returns to the plan's first simulations. One observation goes
with them for whoever next relies on a box's vapour budget: in the coupled boxes the term CM1 writes as implicit
vertical diffusion (`qvb_vidiff`) tracks the ascent's term (`qvb_lsw`), and the vertical advection (`qvb_vadv`) tracks
its negative, to within 0.03 g/kg per day in the night sums, so the budget code that fills those two labels needs a
reading before either is interpreted [calc; prop].

## 15. CM1's published Earth runs of equilibrium read for dilution, 2 December 2026

This section takes step 1 of the first steps by a rights review and a reading, with no model run. The runs are CM1
release 19.6's entries in the Radiative–Convective Equilibrium Model Intercomparison Project (RCEMIP; Wing et al. 2018,
2020 [lit]), made by G. H. Bryan (NCAR) over a sea surface at 300 K and hosted by the German Climate Computing Centre
(DKRZ): the small domain, 108 km square, at 1 km on 74 and on 146 levels and at 200 m on 146 levels, and the large
domain at 3 km [read: the files' attributes]. The project's README of 2 September 2020 names no licence; it declares
the output publicly available, encourages its use in research, and asks for citation of the two papers, an
acknowledgement of DKRZ and a notice of the use through a form, which is left to the author [read, 2 December 2026].
Access took no account, and because the README leaves redistribution unaddressed, the 55 files taken (96 MB) stay
outside Git, with their URLs and hashes in `lab/validation/cm1_rcemip_dilution.json`. Under rules fixed before any
profile was read, section 6's inversion code, unchanged, reads between 850 and 500 hPa each run's hourly domain-mean
temperature, specific humidity and pressure, averaged over the project's window (days 75 to 100; days 25 to 50 of the
200 m run's 50), and a difference between two runs counts where it exceeds the yardstick, the larger of their ranges
across five blocks of five days.

| At 850 to 500 hPa | Per km (range of five blocks) | Per e-folding | Layer's relative humidity | Rain, mm/day |
|---|---|---|---|---|
| CM1, 1 km, 74 levels [calc] | 0.497 (0.004) | 3.99 | 0.81 | 2.75 |
| CM1, 1 km, 146 levels [calc] | 0.450 (0.004) | 3.61 | 0.78 | 2.73 |
| CM1, 200 m, 146 levels [calc] | 0.519 (0.010) | 4.17 | 0.82 | 2.78 |
| CM1, 3 km, 74 levels: the large domain, outside the verdict [calc] | 0.215 (0.097) | 1.73 | 0.54 | 3.35 |
| ERA5 [lit: section 6] | 0.15 to 0.4 | 1.23 to 3.29 | | |
| The lab's GCM on Earth at a mixing of 2.1 and of 3.29 per e-folding, years 26 to 30: median; mean column [read: section 9] | 0.226, 0.295; 0.176, 0.239 | | | |
| CM1's lunar boxes, scaled to Earth [calc: the first table] | 0.6 to 1.0 | | | |

**By the rules CM1 at 1 km dilutes beyond ERA5's range, and the finer grid moves it farther from the range.** The 1 km
run reads 0.497 per km against the range's upper end of 0.4, and on the same 146 levels the 200 m run reads 0.069 per
km above the 1 km run, seven times the yardstick, whereas doubling the levels at 1 km lowers the reading by 0.047
[calc]. The first table's row for CM1's grid is therefore unmet: a grid five times finer raises CM1's rate. Through the
same inversion the project's time-mean profiles of the 17 other cloud-resolving entries of the 1 km experiment read
0.08 to 0.43 per km, median 0.22, each below CM1's and spread across a factor of 5.6 [calc]. Since the lunar 0.6 to 1.0
per km stands 0.1 to 0.5 above its Earth twin, CM1 shows on Earth 0.05 to 0.12 per km of the lunar figure's excess over
ERA5's upper end, and the rest belongs to what separates the lunar boxes from an equilibrium box: forced ascent, the
lunar day, the heavier column's radiation and the slower rain [int]. In choosing the GCM's mixing, the lab can
accordingly take the lunar figure as an upper bound [int].

**Limits.** With the layer's base at 900 or 800 hPa, or its top at 600 or 450 hPa, the 1 km run reads 0.39 to 0.65 per
km, the 0.39 with the base at 800 hPa lying inside ERA5's range, while in each of the five layers the 200 m run reads
0.07 to 0.10 per km above the 1 km run on 146 levels. Taking CM1's relative humidity in place of its specific humidity
raises the small-domain readings by 0.03 to 0.04 per km, and the window's choices, the protocol's constants and CM1's
own heights change them by 0.006 or less [calc]. One time-mean, domain-mean column of a box raining 2.7 to 2.8 mm/day
stands beside ERA5's daily columns that rain at least 5 mm/day, under PlaSim's thermodynamics, and ERA5's range and the
lunar figure come from records of other work. The reading is a calculation on output published by CM1's developer and
RCEMIP's authors and states nothing about the Moon's real climate.

**What follows** [prop]. Reading the lunar boxes' own time-mean columns through the same script at the layer of equal
σ, minutes without a run, would put the lunar figure and its Earth twin on one method. Forming the column from CM1's
raining points, as ERA5's are selected, takes the 1 km run's six-hourly 3D fields (4.9 GB, or about 1 GB for every
fifth) and waits on the author's word.

## 16. Where the Betts–Miller scheme loses cloud on Earth, 3 December 2026

This section takes the second of the three steps that close section 12: where the undiluted Betts–Miller runs lose the
cloud that Kuo's runs hold, read without a model run from years 21 to 30 of section 12's four Earth runs by level and
latitude band, from the daily records of years 26 to 30 on ten levels, and from the build's `rainmod.f90`. One new run,
under rules fixed before its output was read (`lab/validation/earth_bm_cloud_loss.json`), repeats the ten-level
undiluted run with the reference humidity `RH_BM` at 0.83, section 6's figure for ERA5's raining layer, in place of 0.7
(B42); its 33 input files differ in that entry alone, and its thirty years took 68 minutes [code].

**On ten levels the loss lies between 30°S and 30°N.** The cloud's shortwave effect at the top, absorbed sunlight less
clear-sky absorbed sunlight, reads −49.52 W/m² under Kuo's scheme and −43.54 W/m² under the Betts–Miller scheme at 0.7;
of the 5.98 W/m² between them the bands from 30°S to 30°N contribute 7.35 W/m², 5.86 W/m² of it from 15°S to 15°N, while
poleward of 30° the cloud over the retreating ice reflects 1.37 W/m² more [calc]. Of the 9.55 W/m² more sunlight that
the Betts–Miller run absorbs, the clear sky poleward of 30°, where sea ice falls from 20.4 to 7.0 million km², takes in
3.35 W/m², so ice and snow account for at most 0.35 of the change [calc]. On fifteen levels the 6.70 W/m² divides into
3.86 W/m² between 30°S and 30°N and 3.74 W/m² between 60°S and 30°S, in the low group [calc].

| 15°S to 15°N, years 21 to 30: cover; humidity | σ 0.12 (`rcrit` 0.88) | 0.21 (0.85) | 0.32 (0.85) | 0.44 (0.85) | 0.57 (0.85) | 0.70 (0.85) | 0.82 (0.85) | 0.92 (0.92) | 0.98 (0.98) |
|---|---|---|---|---|---|---|---|---|---|
| Kuo | 0.171; 0.52 | 0.167; 0.61 | 0.085; 0.59 | 0.050; 0.54 | 0.057; 0.59 | 0.067; 0.62 | 0.089; 0.67 | 0.155; 0.87 | 0.011; 0.80 |
| Betts–Miller, `RH_BM` 0.7 | 0.173; 0.51 | 0.114; 0.62 | 0.042; 0.53 | 0.019; 0.51 | 0.022; 0.55 | 0.049; 0.66 | 0.108; 0.73 | 0.063; 0.74 | 0.006; 0.65 |
| Betts–Miller, `RH_BM` 0.83 (new) | 0.069; 0.46 | 0.195; 0.56 | 0.133; 0.56 | 0.087; 0.58 | 0.053; 0.52 | 0.117; 0.71 | 0.345; 0.85 | 0.101; 0.83 | 0.005; 0.72 |

**Both terms of the cloud rule lose cover, and the code leaves neither out.** `mkclouds` spreads a convective cover that
grows with the logarithm of the scheme's rain over the layers the scheme flags and adds the stratiform term above
`rcrit`; `kuo` and `mksbm` both set the rain, the flags and the layer count it takes (lines 1291 to 1314 and 1707 to
1711 of the build's file) [code]. The humidity they hand over differs: `mksbm` relaxes each layer of a convecting
column, the lowest included, toward `RH_BM` of saturation at the parcel's temperature (line 1674), so between 20°S and
20°N its columns raining 5 mm/day or more hold 0.63 to 0.77 of saturation from σ 0.32 to 0.92 and reach `rcrit` on 0.01
to 0.13 of their days, where Kuo's hold 0.68 to 0.95 and reach it on 0.22 to 0.78 [calc]. The Betts–Miller scheme also
rains on 0.32 of the tropics' cell-days, at 17.6 mm/day, where Kuo's rains on 0.76 at 6.1 mm/day, so the convective
cover of the days' rain averages 0.16 against 0.28 [calc].

| Years 21 to 30, ten levels | Surface, K (trend, K a year) | Cloud's shortwave effect, W/m²: globe; 15°S to 15°N | Cloud cover | Absorbed sunlight; outgoing infrared, W/m² | Sea ice, million km² | Vapour, kg/m² | Rain, mm/day | Tropical sea, K |
|---|---|---|---|---|---|---|---|---|
| Kuo | 291.88 (+0.002) | −49.52; −65.70 | 0.506 | 240.20; 240.52 | 20.4 | 38.6 | 3.31 | 304.49 |
| Betts–Miller, `RH_BM` 0.7 | 297.58 (+0.038) | −43.54; −45.22 | 0.453 | 249.75; 250.09 | 7.0 | 57.2 | 4.15 | 308.19 |
| Betts–Miller, `RH_BM` 0.83 (new) | 282.32 (−0.003) | −63.61; −89.60 | 0.574 | 218.58; 218.97 | 55.1 | 22.4 | 2.62 | 297.16 |
| Observed | 288.0 | | 0.68 | 240.9; 240.1 | 20.9 | 25 | 2.7 | 299.6 |

**By the rules the humidity target is the cause, and at 0.83 it passes Kuo's cloud; the verdict is provisional.** The
new run settles at 282.32 K, 5.68 K below the observed surface, where Kuo's run stands 3.88 K and the run at 0.7 9.58 K
above it. Its cloud returns 3.35 times the 5.98 W/m² lost and 2.17 times the loss of the ice-free band from 15°S to
15°N, and its surface falls 2.68 times the 5.70 K between the existing runs; the run at 0.7 still warms by 0.038 K a
year, which leaves the verdict provisional [calc]. The cover returns through the stratiform term, the raining columns
reaching `rcrit` on 0.51 to 0.88 of their days from σ 0.32 to 0.82 and the layer at σ 0.82 holding a cover of 0.345,
while the scheme rains on 0.15 of the tropics' cell-days and the layer at σ 0.92 stays under Kuo's [calc].

**Limits.** Each run is one realization at T21, and with a single new value of `RH_BM` the response between 0.7 and
0.83 is unread. The model writes one cover for each layer, so the stratiform term is an upper estimate from each day's
mean humidity and each layer's share of the shortwave effect is unread; the new run's ice feeds back on its temperature,
and the fifteen levels were read at 0.7 alone. Frierson wrote the scheme for an idealized model [lit, to verify]; its
pairing with PlaSim's cloud rule is the lab's.

**What follows for the Open Moon's design run** [int; prop]. The scheme warms Earth through its cloud, and the gap
between two Earth values, the reference humidity (B42) and the critical humidity (B46), sets that cloud: 0.13 of
reference humidity moves the cloud's shortwave effect by 20.07 W/m² and the settled surface by 15.26 K. A straight line
through the two runs places Kuo's cloud effect near 0.74 and the observed surface near 0.78, across a threshold; a
ten-level run at 0.76 (about 40 minutes alone, 14 GB) would show whether the scheme then holds the observed Earth as
nearly as Kuo's does. On the Moon the same two Earth values would set the cloud of a column that convects under lunar
gravity. The record proposes a defect-log entry, which waits with each run on the author's word.

## 17. The reference humidity fitted on Earth with the mixing off and on, 3 December 2026

This section follows section 16 and the decision of 3 December 2026 to fit the reference humidity `RH_BM`. Four
ten-level runs of the corrected Earth control, under rules fixed before their output was read
(`lab/validation/earth_bm_humidity_fit.json`), set `RH_BM` to 0.74 and 0.78 with the undiluted parcel and with the
mixing at 2.1 per e-folding on four steps, the Open Moon's design configuration. Each run's 33 input files differ from
its partner's at 0.7 in `RH_BM` alone, and the four ran thirty years from a cold start side by side in 80 to 85 minutes
without an abort [code].

| Years 21 to 30, ten levels | Surface, K (trend, K a year); less observed | Cloud's shortwave effect, W/m²: globe; 15°S to 15°N | Cloud cover | Absorbed sunlight; outgoing infrared, W/m² | Sea ice, million km² | Vapour, kg/m² | Rain, mm/day | Tropical sea, K | Cover at σ 0.82; 0.92, 15°S to 15°N | Diagnostic, years 26 to 30, per km: median; mean column (raining layer's humidity) |
|---|---|---|---|---|---|---|---|---|---|---|
| Kuo | 291.88 (+0.002); +3.88 | −49.52; −65.70 | 0.506 | 240.20; 240.52 | 20.4 | 38.6 | 3.31 | 304.49 | 0.088; 0.155 | −0.033; −0.031 (0.75) |
| Undiluted, `RH_BM` 0.70 | 297.58 (+0.038); +9.58 | −43.54; −45.22 | 0.453 | 249.75; 250.09 | 7.0 | 57.2 | 4.15 | 308.19 | 0.108; 0.063 | −0.058; −0.066 (0.69) |
| Undiluted, 0.74 (new) | 294.24 (+0.015); +6.24 | −49.03; −59.54 | 0.493 | 242.01; 242.39 | 16.7 | 47.0 | 3.71 | 305.85 | 0.180; 0.070 | −0.064; −0.070 (0.73) |
| Undiluted, 0.78 (new) | 288.69 (+0.007); +0.69 | −55.51; −74.96 | 0.523 | 231.87; 232.32 | 32.5 | 33.1 | 3.15 | 301.88 | 0.264; 0.082 | −0.096; −0.079 (0.78) |
| Undiluted, 0.83 | 282.32 (−0.003); −5.68 | −63.61; −89.60 | 0.574 | 218.58; 218.97 | 55.1 | 22.4 | 2.62 | 297.16 | 0.345; 0.101 | −0.223; −0.124 (0.87) |
| Mixing 2.1, 0.70 | 290.25 (+0.010); +2.25 | −48.54; −57.54 | 0.490 | 239.97; 240.36 | 26.3 | 33.6 | 3.47 | 302.50 | 0.068; 0.214 | 0.226; 0.176 (0.69) |
| Mixing 2.1, 0.74 (new) | 289.71 (+0.002); +1.71 | −50.44; −60.06 | 0.501 | 237.81; 238.30 | 28.3 | 33.0 | 3.37 | 302.14 | 0.081; 0.212 | 0.232; 0.173 (0.73) |
| Mixing 2.1, 0.78 (new) | 288.67 (+0.000); +0.67 | −52.48; −63.48 | 0.515 | 234.80; 235.31 | 31.7 | 31.6 | 3.23 | 301.52 | 0.100; 0.202 | 0.235; 0.167 (0.77) |
| Mixing 3.29, 0.70 | 288.17 (−0.017); +0.17 | −50.81; −63.72 | 0.506 | 236.15; 236.67 | 32.6 | 29.4 | 3.32 | 300.95 | 0.081; 0.246 | 0.295; 0.239 (0.70) |
| Observed | 288.0 | | 0.68 | 240.9; 240.1 | 20.9 | 25 | 2.7 | 299.6 | | 0.15 to 0.4 (0.83), ERA5 |

**By the rules no run passes Earth.** Each of the eight Betts–Miller runs moves at least three of the nine quantities
away from the observed Earth, so the gate leaves each acceptance to the author [calc]. The two runs at 0.78 stand 0.69
and 0.67 K above the observed surface, where Kuo's run stands 3.88 K above it, and move the surface, the vapour, the
rain, the cloud cover and the tropical sea toward the observed values while their sea ice and both fluxes move away.
Across the nine runs the sea ice follows the settled surface at −3.1 million km² per K and the absorbed sunlight at 1.9
W/m² per K, lines that place 34.6 million km² and 232.6 W/m² at 288.0 K, so on these ten levels a setting that holds the
observed surface keeps those failures [calc; int]. The runs at 0.74 pass the settled marks; those at 0.78 fail the
sea-ice mark alone.

| For each 0.01 of `RH_BM` | 0.70 to 0.74 | 0.74 to 0.78 | 0.78 to 0.83 | `RH_BM` that holds 288.0 K, a calibration on Earth |
|---|---|---|---|---|
| Undiluted: surface, K; cloud's shortwave effect, W/m² | −0.84; −1.37 | −1.39; −1.62 | −1.27; −1.62 | 0.785, between the runs at 0.78 and 0.83 |
| Mixing 2.1: surface, K; cloud's shortwave effect, W/m² | −0.13; −0.48 | −0.26; −0.51 | unread | 0.806, the line through 0.74 and 0.78 extended by 0.026 |

**The fitted values are calibrations on Earth's ten levels.** With the undiluted parcel the three slopes agree within
the rules' factor of 2 and the parabola through 0.74, 0.78 and 0.83 crosses within 0.001 of 0.785, a value left
provisional by the sea-ice mark of the run at 0.78 [calc]. With the mixing the surface answers `RH_BM` a fifth to a
sixth as strongly and each run stands above 288.0 K, so 0.806 is an extrapolation along a slope that nearly doubles
between the two intervals [calc]. The cloud's shortwave effect equals Kuo's at 0.743 and 0.721, near section 16's 0.74.

**The two settings interact, and the mixing's added cloud lies in the single low layer.** The mixing cools the control
by 7.33 K at 0.70, by 4.52 K at 0.74 and by 0.02 K at 0.78, the last within twice the yearly spread of 0.18 K; there the
mixing run's cloud reflects 3.03 W/m² less sunlight and its outgoing infrared stands 2.99 W/m² higher [calc]. Between
15°S and 15°N the mixing raises the cover at σ 0.92 by 0.152, 0.142 and 0.120 and lowers the cover at σ 0.82, where the
undiluted runs gain theirs with `RH_BM`, by 0.040, 0.099 and 0.164. Of the summed rise in cover that the mixing brings,
the layer at σ 0.92 holds 0.59, 0.72 and 0.98 in that band and 0.88, 0.93 and 0.94 over the globe (B47) [calc]. The
diagnostic keeps the mixing runs at 0.23 per km, inside ERA5's range.

**Limits.** Each run is one realization at T21 on the ten levels, and six of the nine fail the sea-ice mark. The share
at σ 0.92 is a share of cover, the model writing one cover for each layer, so that layer's share of the cooling stays an
inference; the fit calibrates one Earth value (B42) against another (B46), and the fifteen levels were read at 0.7
alone.

**What follows for the Open Moon's design run** [int; prop]. With the mixing at 2.1 per e-folding a reference humidity
of 0.78 holds the ten-level Earth control 0.67 K above the observed surface, 3.21 K nearer it than Kuo's run, and the
two states of the mixing meet there. No setting passes the gate: near the observed surface each run holds about 32
million km² of sea ice against 20.9 and absorbs 232 to 236 W/m² against 240.9, and the acceptance on those terms is the
author's. The mixing run's fit rests on the single low layer, and the fifteen levels, where the mixing cooled Earth by
0.54 K at 0.7, are unread at these values. Two steps would firm it: mixing runs at 0.80 and 0.82 on ten levels, to
bracket 288.0 K (about 85 minutes side by side, 14 GB each), and the fifteen-level Earth pair at 0.78, mixing off and on
(about 100 minutes, 16 GB each). Each waits on the author's word.

## 18. The scheme fitted under an observed sea: a proposal and its sizing, 3 December 2026

Section 17's fit was made on runs whose slab sea holds about 32 million km² of ice near 288.0 K against the files' 21,
so its `RH_BM` offsets part of the sea's fault with the scheme's cloud [int]. Runs with the sea surface temperature and
the ice held at the control's climatology files leave the air and the land free; this section sizes them
(`lab/validation/fixed_sea_sizing.json`), and the runs wait on the author's word.

**Neither project holds such a run** [read; code]. Terluna and the lab run a 50 m slab sea with ice and no ocean heat
transport, the lab's writer accepts a slab alone (`lab/worldlab/exoplasim.py`, line 787), and a flux correction appears
in neither. In the pinned source `NOCEAN = 0` stores the heat that returns the slab to the file's temperature and then
sets that temperature (`oceanmod.f90`, lines 467 to 487), and `NICE = 0` sets the ice's thickness and cover to the
file's, a cell counting as ice from a cover of 0.5 (`icemod.f90`, lines 607 to 620 and 731 to 735), both along straight
lines in time between mid-month values. With no thickness file in the control's folder, `make_ice_thickness` builds one
from the cover with constants keyed to Earth's hemispheres and months (lines 1891 to 1942), which the registry has yet
to hold; the ice's albedo still answers its computed skin temperature (`seamod.f90`, lines 146 to 151).

**The test follows the files** [code; calc]. The ten-level Kuo control with `NOCEAN = 0` and `NICE = 0`, its other 31
input files identical by hash, ran one model year from a cold start in 104 s on 4 processes, with no change to lab code
or to the model. Across 548 records the sea's temperature lies within 1.5 × 10⁻⁵ K of the file's field at that step and
the ice mask agrees in every cell; the ice covers 21.28 million km² in the year's mean against the file's 21.22 weighted
by cover, the earlier records' 20.9 matching the mean of the file's fourteen fields, 20.89, which counts December and
January twice. The air fills with vapour within sixty days, whereas the land starts with every soil layer at 273.16 K:
in the slab control's first ten years the deepest layer closes on the top layer from 9.1 K to 1.0 K, with an e-folding
time near 3.8 years, and the soil water settles by year 5. Each proposed run therefore takes 15 years from a cold start,
with years 6 to 15 read, and the nine make 135 model years: about 1.5 hours in two batches of five and four runs side by
side, 16 to 20 process-hours and 64 GB, the batch of five being an unmeasured estimate.

| Proposed runs [prop], 15 years each | Entries beside `NOCEAN = 0` and `NICE = 0` |
|---|---|
| Kuo | `NPRC = 1` |
| Undiluted Betts–Miller at `RH_BM` 0.70, 0.74, 0.78 and 0.83 | `NPRC = 2` |
| Mixing 2.1 per e-folding on four steps at `RH_BM` 0.70, 0.74, 0.78 and 0.83 | `NPRC = 2`, `EPS_BM = 2.1`, `NSUB_BM = 4` |

| Mark over years 6 to 15 [prop] | Observed | Source and state, each [lit, to verify] but the last | Band |
|---|---|---|---|
| Net flux at the top; the sea's heat uptake, W/m² | 0.71 | CERES EBAF Ed4.0 (Loeb et al. 2018); a web search's summary, the paper unread | 1.0 |
| Absorbed sunlight; outgoing infrared, W/m² | 240.9; 240.1 | the same; recalled | 2.5 |
| Cloud's shortwave; longwave effect, W/m² | −45.8; 28.0 | the same; recalled, their sum near the abstract's −18 | 3.0 |
| Column vapour, kg/m²; rain, mm/day; cloud cover | 25; 2.7; 0.68 | the earlier records' values; recalled | 1.5; 0.15; 0.03 |
| Land's surface temperature, K | 281.8 | Berkeley Earth's land average, 1951 to 1980; recalled, the weakest value | 2.0 |
| Diagnostic's entrainment, per km; raining layer's humidity | 0.15 to 0.4; 0.83 | ERA5, as section 6 holds it [read] | the range; 0.05 |

**Passing and the fit** [prop]. A setting passes where the sea's heat uptake lies inside its band and each other
quantity lies inside its band or nearer the observed value than the fixed-sea Kuo run's; a quantity that moves away is
named, and the acceptance is then the author's. For each state of the mixing the fitted `RH_BM` is the value at which
the sea's heat uptake crosses 0.71 W/m², interpolated between the two runs that bracket it; its distance from section
17's 0.785 and 0.806 measures what the slab's ice put into that fit.

**The sea's heat** [calc; prop]. The output holds, at each cell, the heat that returns the slab to the file (code 903)
and the ice's share (code 709); in the test code 903 mirrors the heat the sea receives (code 901) with a correlation of
−0.99998. Summed from the south pole over settled years it gives the transport a real sea would carry, to set beside
published estimates near 2 PW in the northern tropics [lit, to verify]; written by month into two surface files and read
with `NFLUKO = 1`, it becomes the slab's flux correction, a path untested here that takes a script of about 80 lines and
one slab run of thirty years (70 to 85 minutes, 14 GB).

**Limits and what follows** [int; prop]. A fixed sea leaves the surface's own response and the ice's feedback unread, on
one realization at T21 and ten levels whose single low layer (B47) still answers the mixing. Before the Open Moon's
design run takes a fitted value, the nine runs are read under rules fixed beforehand, a slab run under the flux
correction shows whether the free sea holds 288.0 K and the files' ice, and the fit's pair is repeated on a level set
with more low layers; the Moon's slab takes no correction, so the value enters as a calibration from Earth.

## 19. The nine runs under an observed sea, 3 December 2026

Section 18's nine runs were made and read under rules committed before their output was opened
(`lab/validation/earth_fixed_sea_rules.json`, commit `8d32144`; the readings in `lab/validation/earth_fixed_sea.json`).
The observed values were first verified from their sources: five stand as recalled and four changed inside their bands,
the cloud's longwave effect to 27.9 W/m², the vapour to 24.9 kg/m², the rain to 2.69 mm/day and the land's surface to
281.74 K, while Ganachaud and Wunsch (2000) stays unread and is known through Trenberth and Caron (2001) [lit]. Each
run's folder differs from its slab partner's in `NOCEAN = 0` and `NICE = 0` alone, the mixing run at 0.83 taking the
mixing run's files at 0.78 with `RH_BM` rewritten, and the nine ran fifteen years from a cold start in two batches of
48.6 and 46.2 minutes, 28.0 process-hours and 66.3 GB, without an abort [code]. In each run every record of years 1 to
15 holds the sea's temperature within 1.5 × 10⁻⁵ K of the file's field and the ice mask in every cell, on the model's
own calendar, which keeps leap years where section 18 stated 365 days [code].

| Years 6 to 15, ten levels, sea and ice at the files | Net flux at the top; the sea's uptake, W/m² | Absorbed sunlight; outgoing infrared, W/m² | Cloud's shortwave; longwave effect, W/m² | Vapour, kg/m² | Rain, mm/day | Cloud cover | Land's surface; globe's, K | Diagnostic, years 11 to 15, per km: median; mean column (raining layer's humidity) | Of eleven quantities, moved away |
|---|---|---|---|---|---|---|---|---|---|
| Kuo | 6.92; 7.01 | 239.12; 232.19 | −53.51; 21.27 | 27.0 | 2.85 | 0.500 | 282.63; 287.86 | −0.064; −0.066 (0.74) | 9 outside their bands |
| Undiluted, `RH_BM` 0.70 | 14.68; 14.87 | 248.11; 233.43 | −44.59; 21.19 | 28.6 | 3.02 | 0.447 | 284.75; 288.52 | −0.063; −0.083 (0.69) | 8 |
| Undiluted, 0.74 | 11.91; 12.10 | 244.10; 232.19 | −48.62; 21.96 | 28.9 | 2.98 | 0.470 | 284.75; 288.52 | −0.082; −0.103 (0.73) | 9 |
| Undiluted, 0.78 | 4.34; 4.50 | 234.99; 230.65 | −57.69; 23.11 | 28.8 | 2.94 | 0.517 | 284.44; 288.42 | −0.104; −0.112 (0.77) | 7 |
| Undiluted, 0.83 | −6.96; −6.81 | 221.83; 228.79 | −70.90; 24.34 | 28.9 | 2.95 | 0.579 | 283.56; 288.16 | −0.105; 0.100 (0.87) | 7 |
| Mixing 2.1, 0.70 | 6.46; 6.68 | 241.00; 234.54 | −51.60; 20.49 | 27.1 | 3.13 | 0.485 | 283.59; 288.16 | 0.202; 0.147 (0.68) | 5 |
| Mixing 2.1, 0.74 | 5.58; 5.79 | 239.09; 233.51 | −53.51; 21.09 | 27.4 | 3.08 | 0.497 | 283.66; 288.18 | 0.204; 0.147 (0.72) | 5 |
| Mixing 2.1, 0.78 | 4.07; 4.27 | 236.77; 232.70 | −55.89; 21.74 | 27.9 | 3.03 | 0.511 | 283.99; 288.29 | 0.203; 0.139 (0.75) | 5 |
| Mixing 2.1, 0.83 | 0.41; 0.62 | 231.50; 231.09 | −61.17; 22.80 | 28.4 | 2.98 | 0.543 | 283.91; 288.26 | 0.195; 0.127 (0.81) | 6 |
| Observed (band) | 0.71; 0.71 (1.0) | 240.9; 240.1 (2.5) | −45.8; 27.9 (3.0) | 24.9 (1.5) | 2.69 (0.15) | 0.68 (0.03) | 281.74 (2.0) | 0.15 to 0.4 (0.83, within 0.05), ERA5 | |

**By the rules no setting passes** [calc]. The mixing run at 0.83 alone holds the sea's uptake inside its band, at 0.62
W/m², with the net flux, the diagnostic's entrainment and the raining layer's humidity inside theirs and the cloud's
longwave effect and the cloud cover nearer than Kuo's. It moves six quantities away, the absorbed sunlight, the outgoing
infrared, the cloud's shortwave effect, the vapour, the rain and the land's surface, so its acceptance is the author's.
Each Betts–Miller run moves the vapour and the rain away, and under Kuo's scheme the sea takes 7.01 W/m² while nine of
the other eleven quantities lie outside their bands. Of each run's net flux the land takes 0.30 to 0.36 W/m², all but
0.02 to 0.03 of it spent melting snow, and a residual of −0.38 to −0.56 W/m² remains, the net flux at which the slab
runs of section 17 settle.

| Fit to the sea's uptake | Uptake at `RH_BM` 0.70; 0.74; 0.78; 0.83, W/m² | For each 0.01 of `RH_BM`, W/m² | `RH_BM` at 0.71 W/m² | Less the slab fit | At that value: cloud's shortwave effect; absorbed sunlight; outgoing infrared, W/m² |
|---|---|---|---|---|---|
| Undiluted | 14.87; 12.10; 4.50; −6.81 | −0.69; −1.90; −2.26 | 0.797, between 0.78 and 0.83; parabola 0.798 | +0.012 | −62.1; 230.6; 230.0 |
| Mixing 2.1 | 6.68; 5.79; 4.27; 0.62 | −0.22; −0.38; −0.73 | 0.829, between 0.78 and 0.83; parabola 0.829 | +0.023 | −61.0; 231.6; 231.1 |

**Both fitted values are bracketed, and the cloud's value lies apart from each** [calc]. Twice the yearly spread moves
the crossings by 0.004 and 0.008. The first two undiluted slopes differ by a factor of 2.75, beyond the rule's 2, and
the two about the crossing by 1.19; with the mixing adjacent slopes differ by 1.72 and 1.91. The cloud's shortwave
effect equals the observed −45.8 W/m² at 0.712 with the undiluted parcel, 0.085 below the balance's value, and with the
mixing each run reads beyond it; it equals Kuo's at 0.762 and 0.740. The rule's firm fit, the two values within 0.02,
therefore holds in neither state.

**The fitted cloud offsets the clear sky's infrared deficit** [calc; int]. At the fitted values both states absorb 230.6
to 231.6 W/m² and emit 230.0 to 231.1, close to the 232.6 W/m² that section 17 placed at 288.0 K, now under the files'
21.3 million km² of ice: the deficit of both fluxes belongs to the air, whereas the cause of the slab's excess ice stays
untested. In each of the nine runs the clear sky sends 253.1 to 255.0 W/m² to space where CERES holds 268.1 [lit], and
the outgoing infrared stands 5.6 to 11.3 W/m² below the observed 240.1; under Kuo's scheme that deficit is 7.9 W/m² and
the sea takes 7.0. The fitted cloud closes the balance by reflecting 15 to 16 W/m² more sunlight than observed. The
slab's excess ice had lowered each slab fit, by 0.012 and, against an extrapolated value, 0.023, since with the files'
ice the cloud reflects what that ice reflected.

**The clear-sky records behind the cloud's shortwave mark hold one instant a day** [code; calc]. The model writes its
clear-sky fluxes as the values at each record's step and its all-sky fluxes as interval means (`radmod.f90`, lines 1030
to 1065). With one record a day the clear-sky record's lit half is centred between 180°E and 169°E, where land holds
0.144 of the sunlight against 0.277 of the day's mean, and it moves west by 1.24° a year. An estimate of the day's mean
clear-sky reflection, added after the output was read, weakens each run's shortwave effect by 4.2 to 4.3 W/m², more than
the mark's band: Kuo's becomes −49.3 W/m² and the fitted values' −57.9 and −56.8 W/m². Sections 11, 16 and 17 share the
definition, so their distances from CERES carry the bias while their differences between runs of the same years hold.

**The sea's heat** [calc]. Summed from the south pole with its mean removed, the correction implies under Kuo's scheme a
northward transport of 1.80 PW at 17°N and 1.54 PW at 24°N, with −0.66 PW at 30°S, once a uniform 9.86 W/m² of sea is
removed; published estimates hold 1.5 to 2.0 PW at 24°N and −0.6 to −0.9 PW at 30°S, with a largest value near 2.1 PW
between 15° and 20°N read by eye from a figure (Trenberth and Caron 2001) [lit]. The mixing run at 0.83, 0.001 below the
fitted value, implies 1.54 PW at 11°N and 1.36 PW at 24°N with a mean of −0.88 W/m² of sea, and 0.02 PW at 30°S; the
undiluted runs at 0.78 and 0.83 give 1.58 and 0.95 PW at 24°N and −0.25 and +1.17 PW at 30°S. A flux correction written
from the mixing run at 0.83 would therefore stand for a sea in the north and, south of the equator, for the air's error
as much as for a sea [int]. The correction changes with the scheme's setting, and its files and the slab run under
`NFLUKO = 1` wait on a decision.

**Limits.** Each run is one realization at T21 on the ten levels (B47), with the surface of 0.71 of the globe and the
ice's feedback held out. The clear-sky records hold one instant a day, and the estimate of the day's mean takes each
kind of surface as alike along a latitude row. The land mark stays the weakest, the model's land air at 2 m standing 1.4
to 1.6 K above its land surface. The rules mark a trend in the cloud's shortwave effect of each run, through the moving
lit half, and in the land's surface of three runs at 0.03 to 0.04 K a year of either sign.

**What follows for the Open Moon's design run** [int; prop]. With the mixing at 2.1 per e-folding the sea's balance on
Earth calls for `RH_BM` 0.829, bracketed, where the slab runs' extrapolation gave 0.806, and the run at 0.83 stands on
it. No setting passes the gate, and the fitted cloud offsets the clear sky's infrared deficit, so a design run at that
value would take the pairing to the Moon; the acceptance is the author's. Three steps would firm the fit before it is
taken: a reading of the clear sky's outgoing infrared by latitude and against defect B18, with no run; the clear-sky
codes as interval means, by a patch of a few lines or one year written every hour; and section 18's flux-corrected slab
run, from the mixing run at 0.83 (70 to 85 minutes, 14 GB). Each waits on the author's word.

## 20. The clear sky's infrared on Earth against the reference model, 3 December 2026

Section 19's clear-sky shortfall is read here from existing output, with no GCM run, under rules committed before the
output was opened (`0dada7f`; the readings in `lab/validation/earth_clear_sky_infrared.json`). The scheme's share is
PlaSim's clear-sky outgoing infrared less the in-house correlated-k model's on the same columns at the same steps; the
state's share is that reference less CERES's 268.1 W/m² reduced by the 1.25 W/m² of its cloud-free sampling [lit]. The
sample holds every column of 360 records of the fixed-sea Kuo run's years 6 to 15, with the Betts–Miller run at mixing
2.1 and `RH_BM` 0.83 as a check, in 46 minutes of machine time; Terluna's such comparisons stand on the Moon [read].

**The column at a record's step** [code; calc]. The clear-sky codes hold one step, the temperature is a day's mean and
each record holds the humidity of the step after the previous record's (A10), so the surface temperature comes from
code 107, the humidity from the next record and the air temperature from the 48 hours about the step. On that state a
copy of `lwr` with ozone returns code 104 within 0.01 W/m² in the global mean and 1.26 W/m² root mean square by column.
Run again with the day's mean surface, the copy shows what the one step a day puts into code 104: −0.45 W/m² in the
global mean, −1.55 W/m² over land, whose larger part is read at night, and −13.0 to +7.5 W/m² by column. The reference
holds each layer's vapour and ozone, the model's surface emissivity and its single layer above σ 0.076; Earth's columns
lie inside its table, and on six of them it stands within 1.24 W/m² of its line-by-line model at the top.

| Kuo, years 6 to 15, W/m² | Globe | 90°S–60°S | 60°S–30°S | 30°S–0° | 0°–30°N | 30°N–60°N | 60°N–90°N |
|---|---|---|---|---|---|---|---|
| Clear sky by the records (code 104); all sky (179) | 253.46; 232.19 | 189.63; 178.11 | 247.60; 223.47 | 273.32; 252.67 | 272.51; 246.92 | 250.28; 231.27 | 202.97; 187.56 |
| Vapour, kg/m²; surface, K | 26.97; 287.86 | 4.68; 251.64 | 16.82; 285.03 | 38.40; 298.50 | 42.99; 300.01 | 18.48; 284.80 | 8.48; 259.08 |
| Reference: humidity even inside each layer; as a power of pressure | 255.69; 256.86 | 188.50; 188.86 | 250.07; 250.83 | 275.95; 277.57 | 275.67; 277.44 | 252.38; 253.25 | 203.20; 203.69 |
| Scheme's share under the two lay-outs; the one step a day in code 104 | −2.16; −3.33; −0.45 | +0.66; +0.30; −0.31 | −2.50; −3.26; −0.11 | −2.60; −4.22; −0.24 | −3.16; −4.93; −0.62 | −1.80; −2.67; −1.01 | +0.25; −0.24; −0.01 |

**The state holds three quarters or more of the shortfall** [calc; int]. Of the 14.64 W/m² against CERES, 1.25 belong to
the cloud-free scenes, 0.06 to the sample, 2.16 to the scheme and 11.16 to the state, so by the rules the shortfall is
the state's. With the humidity inside each layer as a power of pressure, a lay-out that returns a finely layered column
within 0.64 W/m² where the even one reads 0.7 to 4.0 W/m² low, the shares are 3.33 and 9.99 W/m², both beyond the rules'
2.5; the Betts–Miller run gives 2.01 and 10.95 W/m². Inside the state's share the one step a day holds −0.55 W/m², the
vapour column's excess −1.54, the single top layer −2.15 and the methane and nitrous oxide that both codes lack +4.88,
which under the power lay-out leaves 10.6 W/m², and 11.8 under the even one, for the model's temperature, its vapour's
distribution and both sides' own errors.

**By height the scheme errs as B18 found on the Moon** [calc]. From the ground upward PlaSim cools its layers 11.1,
7.6, 4.4, 3.2 and 0.8 W/m² more than the reference and then 2.9, 6.5, 8.3, 4.9 and 1.8 W/m² less: 27 W/m² of cooling
too much below σ 0.5 and 24 W/m² too little above, the lowest layer 13.8 W/m² too much over sea and 4.4 W/m² over land,
where the Moon gave 16 and 6. Under the Betts–Miller scheme the lowest two layers cool 11.8 and 8.3 W/m² too much.

**Limits.** One realization of each run at T21 on ten levels. The reference is a calculation whose lay-out of a layer
moves the shares by 1.2 W/m²; the observed value spans 2.7 W/m² between the product's editions, no zonal mean of it
entered, and the state's share stays undivided between temperature and vapour. The by-layer terms rest on the copy.
The lunar comparison behind B18 laid its reference out by a routine that reads 3.2 to 12.5 W/m² low on a known column.

**What follows for the Open Moon's design run** [int; prop]. The deficit that the fitted cloud offsets lies mostly in
the model's state, so a repair of the scheme's outgoing flux alone would leave 10 to 11 W/m². B18's signature holds on
Earth at the Moon's size, however, and the upper air's temperature and vapour form under that misplaced cooling, as
each convection setting was fitted under it. One run would test the order of the two repairs: a correction by height
fitted on this sample and the fixed-sea Kuo run with `NLWCORR = 1` (the fit about 42 minutes on 16 processes, the run
26 minutes alone, 7.4 GB), read for the upper air, the clear sky and the sea's 7.0 W/m² of uptake. Each waits on the
author's word, and the record proposes defect-log texts and three further steps.

## 21. The longwave correction fitted on Earth and the fixed-sea run under it, 5 December 2026

Section 20's test of the order of the two repairs was made under rules committed in the run's second year, before its
output was opened (`5081ac5`; the readings in `lab/validation/earth_longwave_fit.json`): a table for patch 09 fitted on
the fixed-sea Kuo run's columns, the patch set beside the off-line copy, and that run repeated with `NLWCORR = 1`. Lab
code and model code are unchanged, since the control's executable holds the patch.

**The table and the patch** [calc; code]. On the 60 records of section 20's checks, whose halves agree within 0.11 W/m²
by layer, each term is the mean of the copy's flux converging in a layer, or of its net flux at the ground, less the
reference's under the power lay-out, over land and over sea, divided by the mean of (T/T_ref)⁴. From the top the layers
take +1.7, +4.2, +8.4, +7.1, +3.9, +0.6, −1.9, −4.7, −8.7 and −4.6 W/m² over land and +1.9, +5.5, +9.0, +6.9, +2.7,
−1.3, −3.6, −4.0, −7.0 and −13.5 W/m² over sea, the ground −3.2 and +7.0 W/m², and their sum raises the outgoing
infrared by 3.3 W/m². The fit departs from Terluna's routine chiefly in the ground's own term and in the reference's
lay-out; two rows scaled with temperature leave up to 3.7 W/m² in a layer of a band of 30°. The patch applies the table
as the copy does: in cold starts of four steps the ground's term enters the model's net flux within 0.01 W/m², sea ice
taking the sea's row, and over the run's years 6 to 15 the records' clear-sky outgoing infrared stands 0.02 W/m² from
the copy with the table. The sea and the ice follow the files in every record of the fifteen years.

| Years 6 to 15, Kuo, sea and ice at the files | Net flux at the top; the sea's uptake, W/m² | Absorbed sunlight; outgoing infrared; clear-sky outgoing, W/m² | Cloud's shortwave; longwave effect, W/m² | Vapour, kg/m² | Rain, mm/day | Cloud cover; above σ 0.4 | Land's surface, K | Temperature at σ 0.04; 0.12; 0.21; 0.32; 0.92, K |
|---|---|---|---|---|---|---|---|---|
| Uncorrected (section 19) | 6.92; 7.01 | 239.12; 232.19; 253.46 | −53.51; 21.27 | 27.0 | 2.85 | 0.500; 0.222 | 282.63 | 215.3; 209.4; 223.3; 238.7; 282.7 |
| `NLWCORR = 1`, the Earth table | 16.46; 16.66 | 244.01; 227.55; 255.58 | −49.12; 28.02 | 25.9 | 2.84 | 0.536; 0.358 | 285.18 | 207.3; 199.2; 216.0; 235.9; 284.4 |
| Observed (band) | 0.71; 0.71 (1.0) | 240.9; 240.1 (2.5); 268.1 | −45.8; 27.9 (3.0) | 24.9 (1.5) | 2.69 (0.15) | 0.68 (0.03) | 281.74 (2.0) | |

**The upper air cools and high cloud forms, as on the Moon** [calc]. The three levels above σ 0.26 cool by 7.9, 10.1 and
7.4 K and the levels below σ 0.63 warm by 0.7 to 1.8 K; the vapour of the four levels above σ 0.4 falls by a quarter to
two thirds, their cover rises from 0.22 to 0.36 of the sky, and the cloud's longwave effect rises by 6.8 W/m² to CERES's
value while its shortwave effect weakens by 4.4 W/m². The net flux and the sea's uptake therefore rise by 9.5 and 9.7
W/m², although the ground's term takes 5.2 W/m² from the sea, and five of the ten marks move away.

**The state's share is unmoved, provisionally** [calc; int]. On 60 records the reference reads 258.26 W/m² under the
power lay-out where it read 256.90 W/m² on the uncorrected run's: the state's share is −8.59 against −9.95 W/m², and
−10.08 against −11.13 W/m² under the even lay-out, a change of 1.0 to 1.4 W/m² inside the rules' 2.5 W/m². The verdict
is provisional because the table, fitted on the uncorrected state, leaves −2.70 W/m² at the top of the corrected one,
its upper terms falling with temperature as the upper air cools; each layer stays within 2.1 W/m² over land and over
sea. Set against CERES term by term, a reading added afterwards, the cloud's two effects offset 14.3 of a clear-sky
excess of 20.6 W/m² in the uncorrected run and 3.2 of 19.0 W/m² in the corrected one; each split carries the 4.2 W/m² of
the clear-sky records' one step a day (C29), which belong to the cloud's side, while each sum holds.

**Limits.** One realization under Kuo's scheme at T21 on ten levels, with the sea at its files. The reference's
correlated-k scheme reads 2.6 to 5.4 W/m² low at the ground of moist columns beside its line-by-line model, the size of
the ground's term over sea; the upper air's cooling and drying stay unseparated inside the state's share. Section 22
finds that `lwr` leaves the surface's reflected infrared with the ground (A16), about 6 W/m² over Earth's sea at an
emissivity of 0.98, which would supply most of the ground's +7.0 W/m² there [int].

**What follows for the Open Moon's design run** [int; prop]. The misplaced cooling holds about a tenth of the state's
share, so B50's undivided remainder stands at 9.2 to 10.7 W/m² and forms elsewhere. The order of the repairs follows
from the cloud: the correction moves the sea's uptake, on which sections 17 and 19 fitted the reference humidity, by 9.7
W/m², 0.13 of `RH_BM` at section 19's slope with the mixing should the Betts–Miller scheme's cloud respond alike, so a
setting fitted before the longwave repair stands for the uncorrected scheme alone. Under the correction alone Earth's
net flux stands at 16.5 W/m², the cloud's offset having fallen away, so both repairs wait on the clear sky's excess
being placed. Proposed, at the author's word: first section 20's reanalysis profiles through the same reference (a
download, no run), then a refit with a second run (40 minutes) or the mixing run at 0.83 under the table (30 minutes).

## 22. The lunar longwave correction against two lay-outs of its reference column, 5 December 2026

Section 20 left unread what the reference column's lay-out moves in the lunar tables of `NLWCORR`. It is read here
with no GCM run and no refit, under rules committed beforehand (`de783b3`; the readings in
`lab/validation/lunar_longwave_layout.json`). Each of the 32 lunar run folders on the compute machine holds one
`lwcorr.dat`, from Terluna's refit on year 19 of its turned design run: 1,447 cloud-free 3-day means, a copy of `lwr`
differenced by layer against the correlated-k model on a column laid out by `gcm_column_levels` [read; code].

**A known lunar column** [calc]. On the reference tool's column under the Open Moon's gravity and air, reduced to
fifteen levels, that lay-out reads the outgoing infrared 6.1 to 26.0 W/m² low from 270 to 316 K; the lay-out that
keeps each layer's mean, the humidity a power of pressure inside it, stays within 1.4 W/m² at every half level. On the
two samples below the fit's column holds 1.3 to 3 times the state's vapour at σ 0.32 and 0.21 and 7 to 30 times above.

**The run's own columns** [code; calc]. On the 60 hourly snapshots of `base` (year 30, 305.1 K) that hold their own
step's humidity, a copy of `lwr` with the curved air's escape and the correction returns the run's clear-sky net
infrared within 0.003 W/m² in the mean. Copy less reference on 2,083 of their columns and on the fit's own, W/m²:

| Layer from the ground, σ | Run, land: fit's lay-out; power; table's row | Run, sea | Fit's columns, land: fit's; power | Fit's columns, sea |
|---|---|---|---|---|
| 1, 0.994 | −1.0; −1.1; −0.7 | −12.2; −12.1; −11.4 | −0.7; −0.7 | −11.5; −11.5 |
| 11, 0.437 | −5.9; −0.6; −6.5 | −5.3; −0.4; −6.6 | −6.6; −0.5 | −6.9; −0.9 |
| 12, 0.317 | −3.3; +7.8; +0.6 | −3.9; +6.9; −0.7 | +0.5; +10.0 | −0.8; +9.4 |
| 13, 0.211 | +9.9; +18.8; +12.8 | +8.7; +19.0; +12.6 | +12.6; +17.3 | +12.7; +17.3 |
| 14, 0.119 | +18.4; +12.5; +15.0 | +19.0; +13.1; +15.3 | +14.9; +10.5 | +15.4; +11.4 |
| Outgoing; the rows' sum as applied | +14.6; −1.9; −10.5 | +15.0; −1.9; −11.2 | +10.8; −4.0; −10.8 | +11.4; −4.0; −11.3 |

**The verdict by the rules, and its limits** [calc; int]. The bound was 2.5 W/m² between the lay-outs in a layer's
mean or in the outgoing infrared, Terluna's bound for a table, against which B18's 1.9 to 2.65 W/m² were judged. On
both samples the lay-outs differ by more in the eleventh to the fourteenth layers, by up to 9.5 to 11.1 W/m² at
σ 0.32, and by 14.8 to 16.9 W/m² in the outgoing infrared, so a refit is called for: the table takes 10.5 to 11.3 W/m²
from the outgoing infrared where the power lay-out asks for 1.9 to 4.0 W/m² more. The verdict carries the rules'
provisional mark: on the known column at 308 K the power lay-out strays 1.4 W/m², where the rules allowed 1.0, a tenth
of the difference found. One year of one run was read, 3.8 K warmer than the fit's columns, against a calculation.

**What follows for the Open Moon's design run** [int; prop]. The design run would take a table fitted under the power
lay-out on cloud-free columns of its own settled years. The lab's fit tool stops at three imports from Terluna's
`climate/crm`; this reading's scripts return the table's rows within 0.0003 W/m² and would enter the lab as code with
tests. At a fixed state such a table sends about 15 W/m² more infrared to space, so the sunlight search runs again:
two to four runs of 20 to 30 model years, 1.4 to 2.1 hours each. A refit could give the ground a row, since `lwr`
leaves the sea's reflected infrared, 9.7 W/m², with the ground. Each waits on the author's word.

## 23. The lunar baseline run under the table of the power lay-out, 6 December 2026

Section 22's refit was tried in one run of the GCM, under rules committed in the run's third year, before its output
was opened (`1462e62`; the readings in `lab/validation/lunar_refit_run.json`): the twin runs' `base` repeated from its
own start with `lwcorr.dat` alone replaced by the fit tool's table without the ground's term, which at `base`'s state
sends 12.5 W/m² more infrared to space. Lab code and model code are unchanged.

**The run and its integrity** [code; calc]. The two folders agree by hash in 23 of 24 input files and name one
executable (build `61b9513f`); the table alone differs, with the hash fixed beforehand (b91b1c39…0fa5). Thirty yearly
segments ran alone on 4 processes in 86 minutes, each with exit status 0 and every field finite, and year 30 wrote
hourly snapshots inside the run, since the hourly rerun of `base` had returned its mean output byte for byte. On the
60 snapshots that hold their own step's humidity the tool's copy with the run's table returns codes 104 and 102 within
0.006 W/m² in each of twelve means, against a bound of 0.01, and stands 8.6 W/m² away under `base`'s table, so the
model applied the table as the copy does.

| Years 26 to 30 | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain; evaporation, mm/day | Ground's net infrared; sea's net heat, W/m² | Temperature at σ 0.04; 0.12; 0.21; 0.99, K | Humidity at σ 0.04; 0.12; 0.21, mg/kg |
|---|---|---|---|---|---|---|---|---|---|
| `base` | 305.11; 303.93; 307.00 | 0.14; 205.63; 205.49 | 234.10; 28.61; −24.72 | 0.452; 0.422 | 402.1 | 2.56; 2.57 | −8.69; 0.14 | 168.5; 199.9; 231.4; 304.1 | 0.04; 7.9; 202 |
| `refit` | 289.52; 286.94; 293.65 | −0.02; 198.41; 198.43 | 219.06; 20.63; −29.39 | 0.584; 0.500 | 113.5 | 1.64; 1.64 | −35.83; 0.09 | 152.6; 175.6; 202.6; 288.2 | 0.00; 0.09; 6.1 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.04 | 0.10; 0.27 | 0.20; 0.11; 0.10; 0.11 | 0.002; 0.13; 1.7 |

**The run settles 15.6 K colder, twice the prediction** [calc; int]. By the twin runs' criterion the run is
settled: the line of its surface temperature falls 0.05 K across years 26 to 30 under a net flux of −0.02 W/m².
The rules predicted 7.3 to 8.9 K of cooling, 12.5 W/m² over the twin runs' 1.4 to 1.7 W/m² per kelvin; the run
cooled by 15.59 K, which implies 0.80 W/m² per kelvin, and every reading of the list moved beyond twice `base`'s
spread except the globe's net flux at the top and the surface's net heat, which balance in both runs. By the
readings the cloud and the absorbed sunlight account for the cooling beyond the prediction (the clear-sky codes
are single steps, C29). The clear sky's outgoing infrared fell by 15.0 W/m² against a table that adds 12.5 W/m²,
so the cooler state lowered it by 27.5 W/m², 1.76 W/m² per kelvin, while the cloud's longwave effect fell by 8.0
W/m², its shortwave effect strengthened by 4.7 W/m² and the clear sky absorbed 2.6 W/m² less sunlight, 15.2 W/m²
that the prediction held at zero. Of the 8.0 W/m², 5.9 stood in the first year, when the run at 300.3 K lost 9.9
W/m², 18.2 W/m² below `base`'s line of net flux on temperature. The four levels from σ 0.12 to 0.44 cooled by 24
to 29 K; cover fell from 0.090 to 0.018 of the sky at the top level and rose from 0.088 to 0.261 at σ 0.21, and
the relative humidity, reckoned over liquid (B20), fell from 0.39 to 0.19 at the top level. The polar bands cooled
by 19 to 20 K and the tropical ones by 14 to 15 K; no output held snow or sea ice, and the coldest surface of any
read 274.2 K.

**The table on the new state** [calc; int]. On the 122,880 columns of year 30's own-step snapshots (289.5 K, 113
kg/m² of vapour) the table in force leaves 10.3 W/m² at the top over land and 10.7 W/m² over sea, the run sending
that much too little to space, and up to 6.8 and 7.1 W/m² in a layer, at σ 0.317. The rules' bound is 2.5 W/m² at
the top, so a second round is called for. The residual follows from the table's form: each row scales with its own
layer's T⁴, and the upper levels cooled nearly twice as much as the lower, so the rows that sum to +1.7 W/m² on
`base`'s state sum to −7.1 W/m² on the new one, while the scheme's own shortfall against the reference grew from
1.7 to 3.4 W/m². That scaling supplied 0.56 W/m² per kelvin of the run's clear-sky 1.76, beside 0.45 from the
curved air's escape, which scales likewise, and 0.75 from `lwr` itself, whereas the reference's outgoing infrared
changes by 0.64 W/m² per kelvin between the two states. Over the two states the run's 0.80 W/m² per kelvin is the
clear sky's 1.76 less 0.51 from the cloud's longwave effect and 0.46 from the absorbed sunlight, or 1.18 W/m² per
kelvin where the 5.9 W/m² that the cloud's longwave effect lost within the first year count with the table's 12.5
W/m². With the reference's 0.64 in place of `lwr`'s 0.75 and the table's 0.56, and with the cloud and the sunlight
answering as they did here, 0.1 or 0.5 W/m² per kelvin stays, so the table's scaling supplies about half to seven
tenths of the lunar GCM's restoring response between 289 and 305 K [int]. A table fitted on the new state
(ffd1eb06…5b40, with +11.4 and +11.5 W/m² at σ 0.21 and 0.32 over land) would send 10.4 W/m² more to space there,
so at one sunlight each round of fit and run would settle colder than the last.

**Limits.** One realization at T21 on fifteen levels in the twin runs' baseline configuration, with PlaSim's own
conversion of the damping and without the cold cloud's factors and the nonlocal boundary layer. The account of the
difference divides two settled states and one transient year, and the cause of the cloud's early change is
unseparated. The reference is a calculation, unread against its line-by-line model on the cold state, and the reach of
a table, about 4 K of surface temperature for a residual of 2.5 W/m², takes the residual as growing evenly between two
states.

**What follows for the Open Moon's design run** [int; prop]. Under a table of the power lay-out the baseline
configuration at the sunlight scale of 0.938 stands at 289.5 K, and a table that held there would leave it colder, so
the design temperature takes more sunlight. By the rules' method the scale for 301 K is 1.01 to 1.03 with the twin
runs' feedback and 0.98 with this run's 0.80 W/m² per kelvin, and the first year's loss puts it near 0.99, each an
estimate. For 300.3 K, where Terluna's design climate has stood since 17 November 2026 and which the lab's design
temperature follows from 6 December 2026 (`PLAN.md`), the same method gives 1.01 to 1.02, 0.98 and 0.98 [calc]. A
scale of 1.00 gives 1,236 W/m² through the Open Moon's shield from 1,361 W/m² of incident sunlight.
This search varied the direct beam alone. The [array's other contributions](array.md#energy-limits-for-the-array)
require a separate comparison. Under these estimates the baseline configuration reaches 300.3 K with
at most about 2% dimming or falls short even at full filtered sunlight, whereas
Terluna's design climate holds 300.3 K at scales of 0.930 to 0.936 under a table fitted with Terluna's lay-out. An
earlier wording of this paragraph proposed a search up to a scale of 1.03, beyond the bound, and is withdrawn.
Proposed, at the author's word: two runs side by side at scales of 0.97 and 1.00 under the table in force (1 to 1.9
hours on 8 processes, 11 to 16 GB), which tell whether the configuration reaches 300.3 K within the bound and at what
scale, then the table's test on the one nearer 300.3 K (11 minutes, 16 GB) and, past 2.5 W/m², a table fitted there
with one more run (1 to 1.5 hours). The correction's form is a decision before a design run, since rows scaled with T⁴
add a feedback of their own to every sensitivity read from the lunar GCM; another form would be a change of patch 09
with its Earth control. A second round at 0.938 under the new state's table (1.6 hours) would cool the run toward
surfaces that freeze, and the proposal leaves it out.

## 24. The sunlight scale that holds 300.3 K under the table of the power lay-out, 6 December 2026

Section 23's search for the sunlight scale was made under rules committed before the output of its runs was opened
(`5b4efdc`; the readings in `lab/validation/lunar_sunlight_sweep.json`), on a leaner course than the one proposed. The
two runs at scales of 0.97 and 1.00 were started as thirty-year runs, paused after two model years and ended there:
the three runs share a start whose surface stands near 300.8 K, half a kelvin from the design temperature of 300.31 K,
so each run's net flux of its first years states the imbalance of its scale close to that temperature, and one run
steered at each year's end then confirmed the scale. Lab code and model code are unchanged.

**The first two years of three runs** [code; calc]. Each new folder is the refit run's with `GSOL0` alone changed, to
the Open Moon's 1,236.12 W/m² times the scale, and agrees with it by hash in 23 of 24 input files and in the
executable (build `61b9513f`); in each year read the model's echo of `GSOL0` equals the value written. The paused
drivers left year 2 complete under the model's own file names, where it meets the marks the rules set: a timing file
without a failed status, the bytes and the 120 records of a year, and finite fields.

| Scale | Year 1: surface, K; net flux at the top; absorbed sunlight, W/m² | Year 2 | Net flux carried to 300.31 K, both years, W/m² |
|---|---|---|---|
| 0.938 (`refit`) | 300.27; −9.93; 202.17 | 299.18; −8.23; 200.42 | −9.75 |
| 0.97 | 300.68; −4.32; 209.21 | 300.25; −3.64; 207.80 | −3.80 |
| 1.00 | 301.07; +0.80; 215.69 | 301.19; +0.56; 214.82 | +1.62 |

**The scale of zero net flux** [calc]. Carried to 300.31 K along the refit run's early feedback of 1.14 W/m² per
kelvin, the two years' net flux crosses zero at a scale of 0.9910 on the line between the upper two runs. Year 1 alone
and year 2 alone give 0.9910 and 0.9911, while the feedback's bounds of 0.80 and 1.7 W/m² per kelvin move the crossing
between 0.9923 and 0.9892, since the run at 1.00 stands 0.8 K above the design temperature; the nine values span
0.9891 to 0.9923. Between 0.97 and 1.00 the net flux rises by 181 W/m² per unit of scale, 0.84 of the 215 W/m² that an
absorbed sunlight proportional to the scale gives, because the outgoing infrared rises with the sunlight within the
first years. Read with that proportionality, the refit run alone had predicted 0.981 to 0.986, and the prediction
fails.

**The confirming run** [code; calc]. A run from the same start at 0.9910 was corrected at each year's end by a rule
fixed beforehand and applied by its driver. A year whose surface temperature T lies within 0.15 K of 300.31 K and
whose net flux N lies within 0.5 W/m² of zero keeps its scale, and two such years at one scale count as holding; after
any other year the scale changes by −(N + 5.19 (T − 300.31 K))/G, with G the 181 W/m² above, within 0.01 a step and at
or below 1.00. The factor of 5.19 W/m² per kelvin joins the feedback of 1.14 to the heat capacity of 8.1 W yr/m² per
kelvin over two years, so that a run standing warm is cooled to the design temperature in about two years.

| Year | Scale | Surface, K | Net flux at the top, W/m² | The rule's step | Scale the year implies for zero net flux at 300.31 K |
|---|---|---|---|---|---|
| 1 | 0.9910 | 300.95 | −0.51 | −0.0100, where it asked for −0.0155 | 0.9898 |
| 2 | 0.9810 | 300.83 | −2.05 | −0.0035 | 0.9891 |
| 3 | 0.9775 | 300.54 | −2.83 | +0.0090 | 0.9917 |
| 4 | 0.9865 | 300.31 | −1.07 | +0.0060 | 0.9924 |
| 5 | 0.9925 | 300.25 | −0.03 | kept | 0.9931 |
| 6 | 0.9925 | 300.24 | −0.38 | holds | 0.9951 |

The run holds the design temperature after its sixth year, at a scale of 0.9925, 0.75% below the shield's full light,
in 17 minutes of machine time. Standing 0.64 K warm in its first year, it was cooled by two lowered scales and reached
300.31 K in year 4, after which two raised scales brought the net flux to −0.03 and −0.38 W/m²; the rules' prediction
that it would hold within ten years held, and the scale it holds at lies 0.0002 above the first years' range. The
scale that each year implies, its own less (N + 1.14 (T − 300.31 K))/G, rose by 0.005 across the six years, nearly
five times the 0.001 of scale by which `base`'s yearly net flux varies, while the vapour column fell from 284 to 264
kg/m² and the cloud's shortwave effect strengthened from −29.0 to −30.7 W/m². The scale that holds 300.31 K under the
table in force is therefore read as 0.9925 to 0.995, and whether the implied scale levels there is unread [int].

**The held state** [calc]. Years 5 and 6 stand 4.9 K below `base` and 10.7 K above the refit run at the surface, with
the four levels from σ 0.12 to 0.44 8.5 to 11.4 K below `base`'s. No cell holds snow or sea ice in any yearly mean of
the three new runs, and the coldest surface of any output of the confirming run reads 290.4 K. A mean of two steered
years stands here beside means of five years at fixed sunlight.

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain; evaporation, mm/day | Ground's net infrared, W/m² | Temperature at σ 0.04; 0.12; 0.21; 0.99, K | Humidity at σ 0.04; 0.12; 0.21, mg/kg |
|---|---|---|---|---|---|---|---|---|---|
| `base`, 26 to 30 | 305.11; 303.93; 307.00 | 0.14; 205.63; 205.49 | 234.10; 28.61; −24.72 | 0.452; 0.422 | 402.1 | 2.56; 2.57 | −8.69 | 168.5; 199.9; 231.4; 304.1 | 0.04; 7.9; 202 |
| `refit`, 26 to 30 | 289.52; 286.94; 293.65 | −0.02; 198.41; 198.43 | 219.06; 20.63; −29.39 | 0.584; 0.500 | 113.5 | 1.64; 1.64 | −35.83 | 152.6; 175.6; 202.6; 288.2 | 0.00; 0.09; 6.1 |
| Confirming run, 5 and 6 | 300.24; 298.67; 302.75 | −0.21; 212.25; 212.46 | 236.56; 24.10; −30.61 | 0.488; 0.420 | 264.0 | 2.37; 2.37 | −14.75 | 164.2; 190.2; 220.0; 298.6 | 0.01; 1.6; 55 |

**The table on the held state** [calc; int]. Year 6 was run again with hourly snapshots for the full year, since the
sixty snapshots that hold their own step's humidity lie 286 steps apart across it and `NSTPS = 2` is the widest
spacing that writes them all; the rerun returned the year's mean output and end restart byte for byte, and the tool's
copy returns the clear-sky records within 0.005 W/m² in each of twelve means. On those 122,880 columns (300.24 K) the
table in force leaves 6.0 W/m² at the top over land and 6.3 W/m² over sea, 2.4 times the bound of 2.5 W/m², and up to
5.7 W/m² in a layer over land (σ 0.889) and 6.3 W/m² over sea (σ 0.768). The rules had predicted 3.3 W/m² from even
growth between the two earlier states, and the prediction fails, since the residual grows fastest near the fitted
state: between `base`'s state at 305.16 K and this one the table's rows, each scaled with its layer's T⁴, fall from
+1.7 to −2.8 W/m² in their sum, 0.91 W/m² per kelvin, where the reference's outgoing infrared changes by 0.20 W/m² per
kelvin and the scheme's own by 0.53. Near the design state a table of this form thus stays within the bound over about
2 K, and its scaling changes the clear sky's outgoing infrared more than the scheme itself does. A table fitted on the
held state (09562a5e…1c68, with +16.9 W/m² at σ 0.211) would send 6.1 W/m² more to space there; with the cloud held,
181 W/m² per unit of scale turns that into a scale near 1.03, beyond the bound of 1.00, an estimate that no run has
tested.

**What the year-end rule showed about steering** [int]. Two model years at three scales from a start near the target,
6 minutes on 8 processes, placed the scale within 0.0015 of the one the steered run held, and the measured 181 W/m²
per unit of scale replaced a proportional 215 that would have shortened each step by 16%. The term in the temperature
did the cooling: a rule on the net flux alone answers year 1's loss of 0.5 W/m² with +0.003 of scale and leaves the
0.6 K of warmth to the run's own relaxation over five to ten years, whereas this rule stepped −0.0100 and −0.0035,
reached the design temperature in year 4 and returned in two steps, with the temperature inside the band from then on
and the step limit binding once. A year is the shortest reading such a rule can take, since the net flux swings by
about 13 W/m² within one. The scale that holds moved as the run aged, by 0.003 to 0.006 between the first two years
and the last two, and the band of 0.5 W/m², 0.003 of scale, bounds what two held years can state, so a design run's
scale would follow the implied scale over more years at one scale, five by the twin runs' criterion. Under a
correction whose rows follow the state, the scale that holds belongs to its table: the table fitted on the held state
moves it by about 0.03.

**Limits.** One realization of each run at T21 on fifteen levels in the twin runs' baseline configuration, with
PlaSim's own conversion of the damping and without the cold cloud's factors and the nonlocal boundary layer. The held
state is two years inside the band after four corrections, short of the twin runs' five settled years, with its
implied scale still rising. The first years' scale takes a feedback from the refit run to carry each net flux to
300.31 K. The reference is a calculation, unread against its line-by-line model on the held state, and the scale under
a fitted table holds the cloud fixed, where the refit run's cloud answered a change of table within a year.

**What follows for the Open Moon's design run** [int; prop]. Under the table in force the baseline configuration holds
300.3 K within the shield's light, at 0.9925 to 0.995 of it, where Terluna's design climate holds 300.3 K at 0.930 to
0.936 under a table fitted with Terluna's lay-out. That table stands 6 W/m² from the reference on the state it
produces, and by the estimate above a table that holds there leaves the configuration below 300.3 K with the array
removing nothing. Proposed, at the author's word: the table fitted on the held state in a run from the same start at a
scale of 1.00, the bound, under the same year-end rule (ten model years at most, 29 minutes on 4 processes, 3 GB),
then the table's test on its last year (11 minutes, 16 GB). It tells whether a table that holds on its own state
leaves 300.3 K within the bound, and where the world stands at 1.00 if it falls short; the lab decision it settles is
whether the design run can take a correction of this form at the design temperature. The form itself stays a decision
before a design run, now with its size near the design state: rows scaled with T⁴ add 0.91 W/m² per kelvin to the
clear sky's response between 305 and 300 K, where the reference changes by 0.20. Should the second round place 300.3 K
beyond the bound, which quantity of the design then moves, the design temperature, the air, the shield or the
configuration, is the author's decision.

## 25. Rows held fixed beside rows scaled with temperature in the lunar longwave table, 6 December 2026

Sections 23 and 24 left the correction's form as a decision before a design run, with nothing computed by layer. The
form is read here by arithmetic on the three lunar states that hold a reference pass, with no model run and no new
pass, against a criterion fixed in the work's brief before any number was formed (the readings in
`lab/validation/longwave_correction_form.json`): a form passes where a table fitted on one state leaves at most 2.5
W/m² in the mean at the top, over land and over sea, on each of the other two. The states are `base`'s year 30 (305.2
K), on which the table in force was fitted, the confirming run's year 6 (300.2 K) and the refit run's year 30 (289.5
K), each on the 122,880 columns of its sixty own-step snapshots. A form scales each row with its layer's temperature
as (T/T_ref)ⁿ, n = 0 holding the rows fixed and n = 4 being the form patch 09 applies. Columns, weights and
conventions are those of the two records, with the ground's error joined to the lowest layer's. Lab code and model
code are unchanged.

**Integrity** [calc]. At n = 4 the routine returns the fit tool's rows, applied terms and residuals on every column of
the three states with a difference of zero, and the three tables it fits carry the hashes of the stored ones
(b91b1c39…0fa5, 09562a5e…1c68, ffd1eb06…5b40). The table in force leaves 5.9616 and 6.2803 W/m² at the top of the
300.2 K state over land and over sea and 10.2564 and 10.7229 W/m² on the 289.5 K state, where the records state 5.962,
6.280, 10.256 and 10.723; by layer and by band the largest difference from the records is 0.0005 W/m², half a unit of
their last decimal.

**Six pairs under five forms** [calc]. Each cell of the five forms holds the mean residual at the top over land and
over sea, W/m², positive where the scheme with its table sends too little to space.

| Fitted on; applied to | n = 0 | n = 1 | n = 2 | n = 3 | n = 4 | Largest in a layer, n = 0: land; sea (σ) | The same, n = 4 | Largest at the top of a band, n = 0; n = 4 |
|---|---|---|---|---|---|---|---|---|
| 305.2 K; 300.2 K | 1.51; 1.75 | 2.7; 3.0 | 3.9; 4.2 | 5.0; 5.3 | 6.0; 6.3 | 5.8 (0.768); 7.1 (0.768) | −5.7 (0.889); 6.3 (0.768) | 2.6; 7.1 |
| 305.2 K; 289.5 K | 1.53; 1.91 | 4.4; 4.8 | 6.7; 7.2 | 8.7; 9.1 | 10.3; 10.7 | −8.4 (0.119); −8.7 (0.119) | 6.8 (0.317); 7.1 (0.317) | 1.8; 10.6 |
| 300.2 K; 305.2 K | −1.51; −1.75 | −2.7; −2.9 | −3.9; −4.2 | −5.2; −5.5 | −6.6; −7.0 | −5.8 (0.768); −7.1 (0.768) | 6.2 (0.889); −6.7 (0.768) | −2.0; −7.2 |
| 300.2 K; 289.5 K | 0.02; 0.16 | 1.7; 1.8 | 3.2; 3.4 | 4.5; 4.7 | 5.7; 5.9 | −6.9 (0.994); −6.3 (0.994) | −6.4 (0.994); −6.3 (0.994) | −0.2; 5.9 |
| 289.5 K; 305.2 K | −1.53; −1.91 | −4.1; −4.5 | −7.0; −7.6 | −10.5; −11.2 | −14.6; −15.4 | 8.4 (0.119); 8.7 (0.119) | −10.8 (0.317); −11.3 (0.317) | −2.1; −15.5 |
| 289.5 K; 300.2 K | −0.02; −0.16 | −1.5; −1.7 | −3.2; −3.4 | −5.0; −5.3 | −7.1; −7.4 | 6.9 (0.994); 6.3 (0.994) | 7.4 (0.994); 7.2 (0.994) | 1.0; −7.8 |
| Pairs within 2.5 W/m² over land and over sea | passes, 6 of 6 | fails, 2 of 6 | fails, 0 of 6 | fails, 0 of 6 | fails, 0 of 6 | | | |

Rows held fixed pass on all six pairs, with at most 1.91 W/m² at the top. At n = 1 the two pairs of the cooler states
pass and the four with the 305.2 K state fail; from n = 2 every pair fails, and the form in the model leaves 5.7 to
15.4 W/m². At n = 0 a pair's residual is the difference between the scheme's own shortfall on its two states, 1.68,
3.28 and 3.35 W/m² from the warmest, so a pair and its reverse differ in sign alone and nearly the whole residual of
fixed rows forms between 305.2 and 300.2 K. By band of 30° fixed rows leave at most 2.56 W/m² at the top (60° to 90°
N, the 305.2 K table on the 300.2 K state), the one reading of 36 beyond 2.5 W/m².

**The exponent** [calc]. Each of the twelve residuals at the top grows in size with n from zero, by 1.1 to 3.4 W/m²
per unit of exponent, and none crosses zero between 0 and 4. The largest is therefore smallest at the range's edge,
1.91 W/m² at n = 0, and stays within the bound up to n = 0.19, reaching 2.68 W/m² at 0.25, 4.78 at 1 and 15.4 at 4:
one exponent serves all pairs, and it is zero. Below the range asked the largest would fall to 1.08 W/m² near n =
−0.6, with rows that grow as the air cools, because the scheme's shortfall grows from the warmest state to the cooler
two; the figure describes the range's edge.

**What each form adds per kelvin** [calc]. The change of the clear sky's outgoing infrared between two states over the
change of their mean surface temperature, positive where the outgoing infrared falls as the state cools:

| W/m² per kelvin of surface temperature | 305.2 to 300.2 K | 300.2 to 289.5 K | 305.2 to 289.5 K |
|---|---|---|---|
| The reference's outgoing infrared | 0.20 | 0.85 | 0.64 |
| The scheme's own, without a table | 0.53 | 0.85 | 0.75 |
| What a table that held on both states would add | −0.33 | −0.01 | −0.11 |
| The 305.2 K table's sum, rows held fixed (n = 0) | 0 | 0 | 0 |
| n = 1 | 0.25 | 0.15 | 0.18 |
| n = 2 | 0.49 | 0.26 | 0.33 |
| n = 3 | 0.71 | 0.34 | 0.46 |
| n = 4, the table in force | 0.91 | 0.40 | 0.56 |
| The scheme with the table in force | 1.44 | 1.25 | 1.31 |

Tables fitted on the two cooler states add 0.14 to 1.24 W/m² per kelvin at n = 1 to 4. With rows held fixed the
model's clear sky keeps the scheme's own response, which stands 0.33 W/m² per kelvin above the reference's between the
two warm states and within 0.01 of it below 300 K. A table that held from 305 to 300 K would thus need a sum that
grows as the state cools, and every positive exponent shrinks it: under the table in force the scheme with its table
changes by 1.44 W/m² per kelvin where the reference changes by 0.20.

**By layer** [calc; int]. By layer neither form holds within 2.5 W/m² on another state: fixed rows leave 5.8 to 8.7
W/m² in the worst layer of a pair and rows scaled with T⁴ 5.7 to 11.3 W/m², with root mean squares over the fifteen
layers of 3.4 to 4.5 and 3.0 to 4.5 W/m². Fixed rows do worse in the three layers above σ 0.26 in every pair, because
the scheme's error there falls as the air cools, from 19.0 to 17.0 and 11.5 W/m² at σ 0.211 and from 12.7 to 8.2 and
4.2 W/m² at σ 0.119 across the three states, a fall that T⁴ follows in part. On the 300.2 K state the 305.2 K rows
held fixed leave −4.4 and −4.6 W/m² at σ 0.119 over land and over sea where scaled rows leave −2.1 and −2.2; on the
289.5 K state they leave −8.4 and −8.7 W/m² there against −3.3 and −3.4, and −7.6 W/m² at σ 0.211 against +0.3 and
+0.4, worse by 7.3 and 7.2 W/m², the largest of any layer and pair. In the pairs with the 305.2 K state they also do
worse at σ 0.686 to 0.818, by 0.2 to 2.9 W/m². Scaled rows do worse at σ 0.317, where the scheme's error grows as the
state cools (7.2, 10.4 and 11.4 W/m²): 6.8 and 7.1 W/m² on the 289.5 K state against 4.0 and 4.5 under fixed rows, and
−10.8 and −11.3 W/m² in the reverse pair against −4.0 and −4.5. Below σ 0.5 the errors change between the states
without a common trend (−12.8, −6.5 and −6.7 W/m² at σ 0.768; +1.3, −4.4 and +0.3 W/m² at σ 0.889), which no single
exponent on the layer's temperature follows. Fixed rows therefore pass at the top through layers that offset one
another: on the 289.5 K state the 305.2 K rows take 18.7 W/m² too much from the three upper layers over land and 20.2
W/m² too little from the twelve below.

**The table of the held state and the sunlight scale** [calc]. Under every form the table fitted on the 300.2 K state
adds 3.28 W/m² to the outgoing infrared there (3.16 over land, 3.47 over sea), since each fit removes the mean error
over land and over sea; its rows as written sum to 3.16 and 3.47 W/m² at n = 0 and to 3.25 and 3.33 W/m² at n = 4. It
sends 6.08 W/m² more to space than the table in force, so section 24's estimate, a scale of 1.026 from the held 0.9925
at 181 W/m² per unit of scale, is the same under every form. The forms differ on the other states, where that table
adds 3.28 W/m² at n = 0 and, at n = 4, 8.4 W/m² on the 305.2 K state and −2.4 W/m² on the 289.5 K state. The rows of
the table in force held fixed would add 1.68 W/m² on the held state, 4.48 W/m² more than the table in force adds, a
scale of 1.017 by the same estimate. Both scales lie beyond the shield's full light, with the state and the cloud
held, and no run has tested either.

**A selectable exponent, sized** [read; prop]. No code changes here. In the model the exponent would enter as a patch
27 at the series' end, as patches 11 and 26 add an entry to `radmod_nl`, so that patch 09 stays as it is and each
build of the first 26 patches keeps its sources: a declaration (`integer :: nlwcexp = 4`), a namelist statement, a
broadcast, a check in `radini` that stops a run outside 0 to 4, and the two statements of `lw_correction` restated
with `**nlwcexp`, about ten lines added and two restated, `twilight_lw` keeping its fourth power. The entry, `NLWCEXP`
as a proposed name, is an integer of `radmod_namelist`, 4 by default and read with `NLWCORR = 1`. An integer keeps the
default a power by squaring, and whether the build returns the present bits is what the patch's first test tells. Its
verification follows patch 26's: the series' digest in `expected-series.sha256`, the build of 27 at the default
against the build of 26 byte for byte on runs with the correction on, and the model at `NLWCEXP = 0` against the
off-line copy within 0.01 W/m² on a year's own-step snapshots. Of the tests that pin the table's application, those of
the copy and the fit (`python/climate/tests/test_plasim_longwave.py`, `test_longwave_fit.py`) gain the exponent, 4
where unstated; `lab/tests/test_longwave_calibration.py` takes it as a field of the product's calibration,
`lwcorr.dat` keeping its three rows; the writer's tests against Terluna's namelists hold where the writer leaves the
entry out at 4; and the column's test beside the GCM stays as it is. The fit tool takes the exponent in `escape`,
`Settings`, `clear_sky`, `fit`, `applied`, `residual` and `product`, about 30 lines, and the writer in `Longwave` and
`namelists`, about 15, refusing it on a series before patch 27. On the compute machine the patch's verification takes
two builds (15 to 29 s each), year 1 of the refit run and year 1 of the Earth control under its table again (172 s and
104 s on 4 processes), and one lunar year with snapshots at `NLWCEXP = 0` with its copy test (181 s, 15 GB): about 9
minutes besides the check suite.

**Limits.** The three states belong to one configuration at T21 on fifteen levels, one year's sixty snapshots each
under a clear sky, and each formed in a run under a table of the T⁴ form; the states the model reaches under rows held
fixed are unread, and such rows keep the upper air's extra cooling at its fitted size while that air cools. The
criterion reads the mean at the top over land and over sea, beside which both forms leave 5.7 W/m² or more in a layer.
The reference is a calculation: beside its line-by-line model on six columns of the 305.2 K state it reads the
outgoing infrared 0.8 to 1.5 W/m² high, the size of what fixed rows leave at the top, and on the two cooler states it
is unread against that model. The scales hold the state and the cloud fixed. The sizing was read from the source with
nothing compiled, so its line counts and the default's bits are estimates.

**What follows for the Open Moon's design run** [int; prop]. At the top rows held fixed pass the criterion on three
states that span 15.7 K, where the form in the model fails on every pair, and they remove from the model's clear-sky
response the 0.4 to 1.2 W/m² per kelvin that rows scaled with T⁴ add. By layer neither form holds, and what fixed rows
do to the upper air and its cloud in a run is unread. The estimate that a table which holds on the design state places
300.3 K beyond the shield's light stands under every form. Proposed, at the author's word, in three steps. First, the
same arithmetic on the Earth control's two states that hold a reference pass (under five minutes on the compute
machine, no run), which settles whether the verdict at the top holds on the control that a change of patch 09 runs
with. Second, the selectable exponent as sized (about 9 minutes of machine time for its verification), which lets one
build run either form and leaves every earlier run's files as they are. Third, section 24's second round as a pair
from the same start at a scale of 1.00 under the year-end rule, one run under the held state's table as the model
applies it and one under the same state's rows held fixed: ten model years at most each, about 32 minutes side by side
on 8 processes and 3 GB each, then each last year's table test, 11 minutes and 16 GB each, with the Earth control's
fifteen years under its table's rows held fixed beside them (26 minutes on 4 processes and a pass of 6 minutes). The
lab decision the pair settles is the form of the correction for the design run, by what each form does to the upper
air, the cloud and the temperature reached at the shield's full light.

## 26. The correction's form read on the Earth control, 6 December 2026

Section 25 proposed as its first step the same arithmetic on the Earth control, with which a change of patch 09 runs.
It is made here on the fixed-sea runs that hold a reference pass, with no model run and no new pass, against the lunar
criterion, named before any number was formed (the readings in `lab/validation/longwave_correction_form_earth.json`):
a form passes where a table fitted on one state leaves at most 2.5 W/m² in the mean at the top, over land and over
sea, on the other. Rows are scaled as (T/T_ref)ⁿ, the ground keeping the term the Earth table gives it. Lab code and
model code are unchanged.

**The states** [read; calc]. Three runs of sections 20 and 21 hold a pass, each over years 6 to 15 at T21 on ten
levels with the sea at its files:

| State | Run and sample | Formed under | Surface, K: globe; land; sea | Vapour, kg/m² | Outgoing infrared, W/m²: the scheme's own; the reference under the power lay-out; under the even one |
|---|---|---|---|---|---|
| A | the fixed-sea Kuo run, years 6 to 15: the 60 records of the Earth fit | no table | 287.534; 281.526; 289.969 | 26.963 | 253.58; 256.90; 255.72 |
| B | the same run under the Earth table: 60 records, the same record numbers | the Earth table (82f54a27…1887), fitted on A with a term for the ground, rows scaled with T⁴ | 288.440; 284.024; 290.230 | 25.918 | 255.33; 258.26; 256.77 |
| C | the fixed-sea Betts–Miller run with mixing 2.1 and `RH_BM` 0.83: 120 records | no table | 287.905; 282.722; 290.006 | 28.412 | 253.89; no pass; 255.90 |

A and B hold the power lay-out, the lay-out of the Earth table and of the lunar tables, so the verdict is read on
their two pairs. Under the even lay-out, which reads the outgoing infrared 1.17 and 1.49 W/m² lower on A and B and
moves a layer's error by up to 0.85 W/m², C joins them in six pairs, read beside the verdict. With the sea at its
files the states lie within 0.9 K of one another at the surface. A and B differ by what the table did: on B the three
top layers stand 7.9, 10.2 and 7.4 K cooler and the four layers below σ 0.63 0.7 to 1.8 K warmer, so the pair tests a
form against the change the table itself makes.

**Integrity** [calc]. At n = 4 the routine returns the fit tool's rows, applied terms and residuals on every column
with a difference of zero, and fitted on A it returns the Earth table that the corrected run read, by hash
(82f54a27…1887). The record's errors on A return within 0.0005 W/m², and its table's residual there by band and by
column to its three decimals. On B the table in force leaves 3.2156 and 2.5172 W/m² at the top over land and over sea,
where the record states 3.22 and 2.52, and by layer, at the ground and by band the largest difference is 0.0049 W/m²
under either lay-out, inside the record's two decimals. The lab's copy of `lwr` on the stored states stands within 2.4
× 10⁻⁶ W/m² in the mean of the stored copy whose fluxes the record takes, one column of each Kuo sample differing by
0.7 W/m².

**Pairs under five forms** [calc]. Each cell of the five forms holds the mean residual at the top over land and over
sea, W/m², positive where the scheme with its table sends too little to space.

| Lay-out | Fitted on; applied to | n = 0 | n = 1 | n = 2 | n = 3 | n = 4 | Largest in a layer, n = 0: land; sea (σ) | The same, n = 4 |
|---|---|---|---|---|---|---|---|---|
| power | A; B | 0.023; −0.550 | 0.904; 0.281 | 1.725; 1.066 | 2.494; 1.811 | 3.216; 2.517 | −1.6 (0.038); −1.9 (0.119) | 1.9 (0.317); 2.1 (0.211) |
| power | B; A | −0.023; 0.550 | −0.846; −0.205 | −1.652; −0.956 | −2.446; −1.704 | −3.229; −2.451 | 1.6 (0.038); 1.9 (0.119) | −2.0 (0.317); −2.3 (0.211) |
| power | Pairs within 2.5 W/m² over land and over sea | passes, 2 of 2 | passes, 2 of 2 | passes, 2 of 2 | passes, 2 of 2 | fails, 0 of 2 | | |
| even | A; B | −0.267; −0.880 | 0.570; −0.091 | 1.352; 0.656 | 2.083; 1.364 | 2.770; 2.035 | −1.6 (0.038); −1.8 (0.119) | 1.7 (0.317); 1.7 (0.317) |
| even | A; C | 0.287; −0.301 | 0.449; −0.147 | 0.618; 0.012 | 0.795; 0.175 | 0.978; 0.343 | 0.7 (0.437); 0.9 (0.317) | 0.8 (0.437); 1.0 (0.317) |
| even | B; A | 0.267; 0.880 | −0.509; 0.170 | −1.269; −0.537 | −2.016; −1.241 | −2.754; −1.943 | 1.6 (0.038); 1.8 (0.119) | −1.8 (0.317); −2.0 (0.211) |
| even | B; C | 0.553; 0.579 | −0.043; 0.028 | −0.611; −0.509 | −1.153; −1.031 | −1.673; −1.542 | 1.4 (0.038); 1.5 (0.119) | −1.7 (0.211); −2.0 (0.211) |
| even | C; A | −0.287; 0.301 | −0.453; 0.142 | −0.628; −0.022 | −0.811; −0.194 | −1.002; −0.370 | −0.7 (0.437); −0.9 (0.317) | −0.8 (0.437); −1.0 (0.317) |
| even | C; B | −0.553; −0.579 | 0.094; 0.037 | 0.682; 0.611 | 1.218; 1.145 | 1.705; 1.643 | −1.4 (0.038); −1.5 (0.119) | 1.5 (0.211); 1.9 (0.211) |
| even | Pairs within 2.5 W/m² over land and over sea | passes, 6 of 6 | passes, 6 of 6 | passes, 6 of 6 | passes, 6 of 6 | fails, 4 of 6 | | |

Under the power lay-out rows held fixed leave 0.02 W/m² over land and −0.55 W/m² over sea, and the residual grows by
0.80 and 0.77 W/m² per unit of exponent. Forms n = 1 to 3 therefore pass as well, n = 3 by 0.006 W/m² over land, and
the form in the model fails with 3.22 and 2.52 W/m², 3.23 W/m² over land in the reverse pair. The largest residual is
smallest at n = 0.32, 0.31 W/m², and the bound holds from n = 0 to 3.00, where on the Moon it held up to 0.19. Under
the even lay-out the two Kuo pairs keep that order and fail at n = 4 over land alone (2.77 W/m²), while the four pairs
with the Betts–Miller run stay within 1.7 W/m² under every form: the table of A holds on the other scheme's state
within 1.0 W/m² at the top, the two schemes' upper air standing within 1.4 K.

**Between the two Kuo states** [calc]. The surface differs by 0.91 K in the mean, held there by the sea's files, so
the changes are stated in W/m² and no response per kelvin is formed. From A to B the reference's outgoing infrared
rises by 1.37 W/m² and the scheme's own by 1.75 W/m², so a table that held on both would add 0.385 W/m² less on B. The
table of A adds the same on both with its rows held fixed, and 0.845, 1.641, 2.393 and 3.104 W/m² less at n = 1 to 4:
under the form in the model its sum falls from 3.32 to 0.21 W/m², eight times the fall asked for, as its upper rows
shrink with the upper air's cooling.

**By layer and by latitude** [calc; int]. On the other state both forms hold within 2.5 W/m² in every layer over land
and over sea, fixed rows within 1.92 W/m² and scaled rows within 2.34 W/m², where each lunar pair held a layer at 5.7
W/m² or more. Fixed rows do worse in the top two layers, whose error falls as they cool: −1.4 and −1.9 W/m² at σ 0.119
over land and over sea against −0.6 and −0.9, the largest difference. Scaled rows do worse at σ 0.211 and 0.317, where
the error grows (1.5 and 2.1 W/m² at σ 0.211 against 0.4 and 1.1), and at the top. Within a state the form matters on
Earth, whose surface runs from about 250 to 300 K between the bands. On its own sample a table of fixed rows leaves
7.2 and 7.7 W/m² in the lowest layer between 90° S and 60° S, for A and for B, where scaled rows leave 3.7 and 4.3
W/m²: that layer's error runs from −14.7 W/m² within 30° of the equator to −3.2 and −3.0 W/m² in the polar bands, and
T⁴ follows about half of it. At the top the order turns, fixed rows leaving 2.6 and 2.9 W/m² by column where scaled
rows leave 4.1 and 3.4 W/m². The pairs' residuals by band carry this pattern of the fitted sample, 7.5 W/m² in a layer
of a band with fixed rows and 5.2 W/m² with scaled ones for the table of A on B.

**Beside the Moon** [calc; int]. The six upper layers of the two level sets share their bounds. The rows below set
Earth's one step, which the correction's table made, beside the Moon's two steps of climate, each cell giving the
layer's change of temperature and the scheme's mean error before and after:

| Layer, σ | Earth, A to B: the layer's change, K; the scheme's error, W/m² | The Moon, 305.2 to 300.2 K | The Moon, 300.2 to 289.5 K |
|---|---|---|---|
| 0.038 | −7.9; 1.8 to 0.2 | −4.4; 4.6 to 3.2 | −11.5; 3.2 to 1.8 |
| 0.119 | −10.2; 5.2 to 3.4 | −9.8; 12.7 to 8.2 | −14.6; 8.2 to 4.2 |
| 0.211 | −7.4; 8.9 to 9.8 | −11.5; 19.0 to 17.0 | −17.4; 17.0 to 11.5 |
| 0.317 | −2.8; 7.0 to 8.6 | −10.3; 7.2 to 10.4 | −17.7; 10.4 to 11.4 |
| 0.437 | −1.2; 3.1 to 4.0 | −8.5; −0.6 to 0.1 | −16.1; 0.1 to 5.5 |
| 0.567 | 0.0; −0.8 to 0.1 | −6.5; −4.2 to −4.5 | −13.4; −4.5 to −3.8 |
| Below σ 0.63, with the ground | +0.65 to +1.81; −21.87 to −23.07 | −5.95 to −4.59; −37.06 to −31.05 | −11.15 to −9.13; −31.05 to −27.24 |
| The top, their sum | 3.32 to 2.93 | 1.68 to 3.28 | 3.28 to 3.35 |

In the two top layers the error falls as the layer cools on both worlds, faster than T⁴: at σ 0.119 to 0.66 of its
size for 10.2 K on Earth and to 0.65 and 0.51 for 9.8 and 14.6 K on the Moon, where T⁴ gives 0.82, 0.82 and 0.73,
three steps that give exponents of 8.4, 8.6 and 8.5 on the layer's temperature. At σ 0.317 and 0.437 the error grows
on both worlds as the upper air cools. At σ 0.211 the worlds differ, the error growing by 0.87 W/m² on Earth and
falling by 2.09 and 5.48 W/m² on the Moon. Below σ 0.63 the comparison is left unmade, since Earth's states differ
there by 0.7 to 1.8 K and by 0.65 W/m² at most in a layer, where the Moon's errors change by up to 6.7 W/m² in a layer
with no common trend. At the top the worlds therefore move apart: the scheme's shortfall falls on Earth, where the
upper air alone changed, and grows on the Moon, where the low air's errors shrink by 6.0 and 3.8 W/m² in their sum as
the whole column cools. Within a state, the Moon's own samples leave fixed and scaled rows within 0.35 W/m² of one
another by band and 0.07 W/m² by column, so the exponent acts between states on the Moon and chiefly between latitudes
on Earth.

**Limits.** Under the tables' lay-out Earth gives one pair of states of one configuration, sixty records each, which
differ by the table's own effect and by under 1 K at the surface, and B formed under the T⁴ form; the state under rows
held fixed is unread. The Betts–Miller run holds the even lay-out alone. The reference is a calculation, within 1.24
W/m² of its line-by-line model at the top on six columns of A and unread against it on B and C, and the states are
estimates at a record's step. The Earth table holds a term for the ground where the lunar tables hold none, and the
comparison sets ten levels beside fifteen at another gravity, with 27 kg/m² of vapour beside 114 to 402 kg/m².

**What follows for the Open Moon's design run** [int; prop]. The Earth control agrees with the Moon at the top: rows
held fixed pass and the form in the model fails. Alone it would leave the exponent open from 0 to 3, so the Moon's
three states are what narrow it to zero, and it adds that the scaling does work inside an Earth state, halving the
lowest layer's residual at the pole, which rows held fixed give up. Section 25's third step keeps its place with that
reading added: the fixed-sea Kuo run under the Earth table's rows held fixed (fifteen model years, 26 minutes on 4
processes, and a pass of 6 minutes), read at the top and in the lowest layer by latitude, settles whether the Earth
control can run the form chosen for the Moon. A form that follows the state would rest on the layers' behaviour, which
the two worlds share at σ 0.119, 0.317 and 0.437 and which differs at σ 0.211. Proposed beside it, at the author's
word: the errors by layer set against each column's own layer temperature and vapour path, within and across the five
states that hold a pass under the power lay-out (arithmetic on stored states, under ten minutes on the compute
machine, no run), which settles which quantity such a form would take in each layer, and with it whether the form is
designed before the design run or after it.

## 27. The longwave table's two forms run in the model, 6 December 2026

Sections 24 to 26 left three questions to runs: whether a table that holds on its own state leaves 300.31 K within the
shield's light, what each form of the table does to the upper air and the cloud, and whether the Earth control can run
rows held fixed. Three runs read them under rules committed before their output was opened (`32da58d`; the readings in
`lab/validation/correction_form_runs.json`). A lunar pair started from the confirming run's start at a sunlight scale
of 1.00 on the build of 27 patches: `t4` under the table fitted on the held state with its rows scaled with T⁴
(09562a5e…1c68), and `fixed` under the table that the fit tool gives on the same columns with rows held fixed
(2552a2e0…95e5), read with `NLWCEXP = 0`. Both took section 24's year-end rule, with the scale held between 0.80 and
1.00, for ten model years at most. Beside them the fixed-sea Kuo run of the Earth control ran fifteen years under a
table of state A with rows held fixed and the ground's own term (0397a57f…18d2). Lab code and model code are
unchanged.

**Integrity** [code; calc]. At the exponent 4 the fit tool returns the two earlier tables byte for byte from the
stored columns on which the three new tables were fitted. Each folder differs from its earlier run's inputs in the
stated lines alone, each year's diagnostic output echoes the sunlight and the exponent written, and the thirty-five
yearly segments ended with exit status 0 and finite fields. Each lunar run's year 10, run again with hourly snapshots,
returned its mean output and end restart byte for byte. Under each run's own exponent the copy returns the clear-sky
records within 0.0042 W/m² on the Moon's snapshots and within 0.001 W/m² in the global mean at the top of Earth's 60
records, whose states are estimates at a record's step, while under the other exponent it stands 0.8 to 3.5 W/m² away.

**The lunar pair at the shield's full light** [code; calc]. In every year of both runs the rule asked for a higher
scale, by 0.014 to 0.052, and the bound held both at 1.00 for the ten years:

| Year | `t4`: surface, K; net flux at the top, W/m² | `fixed`: surface, K; net flux at the top, W/m² | `fixed` less `t4`, K |
|---|---|---|---|
| 1 | 300.68; −4.87 | 300.72; −4.61 | +0.05 |
| 2 | 300.23; −3.06 | 300.22; −3.81 | −0.01 |
| 3 | 299.92; −2.21 | 299.80; −3.09 | −0.11 |
| 4 | 299.69; −1.72 | 299.46; −2.07 | −0.23 |
| 5 | 299.51; −1.50 | 299.23; −2.00 | −0.28 |
| 6 | 299.34; −1.07 | 299.03; −1.30 | −0.31 |
| 7 | 299.22; −0.93 | 298.87; −1.04 | −0.34 |
| 8 | 299.08; −0.71 | 298.76; −0.91 | −0.32 |
| 9 | 299.03; −0.52 | 298.66; −0.85 | −0.37 |
| 10 | 299.00; −0.46 | 298.55; −0.73 | −0.45 |

Neither form reaches the design temperature. The tenth year of `t4` stands 1.31 K below 300.31 K, still losing 0.46
W/m², and the tenth year of `fixed` 1.76 K below, losing 0.73 W/m². Over years 3 to 10 each run's net flux follows its
surface temperature along a line of 1.86 and 1.88 W/m² per kelvin (correlations −0.997 and −0.982), which reads zero
net flux at 298.7 K for `t4` and 298.2 K for `fixed`: 1.6 and 2.1 K short, as estimates from eight years of runs that
are still cooling. At each run's own feedback the tenth year implies a scale of 1.016 and 1.022 for 300.31 K, beyond
the bound, where section 24's estimate with the cloud held was 1.026. The rules had predicted lower levels, 294.1 to
297.3 K and 282.0 to 296.0 K, from feedbacks of 0.80 to 1.7 W/m² per kelvin and, for rows held fixed, 0.53 less; the
first year's net flux came as predicted (−4.87 and −4.61 against −4.94 W/m²), and the prediction fails on the
feedback, which stands at 1.9 W/m² per kelvin under both forms. The forms therefore differ by a level and share the
feedback of these years: on its own tenth year the T⁴ table's sum has fallen from 3.28 to 2.44 W/m², 0.84 W/m² less to
space than the fixed rows send [calc; int]. No cell holds snow or sea ice, and the coldest surface of any output reads
287.8 K.

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day | Temperature at σ 0.04; 0.12; 0.21; 0.32; 0.44, K | Humidity at σ 0.12; 0.21; 0.32; 0.44, mg/kg |
|---|---|---|---|---|---|---|---|---|
| The held state: the confirming run's 5 and 6, at 0.9925 under the table in force | 300.24; 298.67; 302.75 | −0.21; 212.25; 212.46 | 236.56; 24.10; −30.61 | 0.488; 0.420 | 264.0 | 2.37 | 164.2; 190.2; 220.0; 244.1; 262.1 | 1.6; 55; 420; 1,594 |
| `t4`, 9 and 10, at 1.00 | 299.02; 297.21; 301.92 | −0.49; 216.76; 217.25 | 239.36; 22.11; −27.61 | 0.463; 0.412 | 235.1 | 2.39 | 164.4; 188.9; 217.2; 241.2; 259.6 | 1.2; 40; 331; 1,336 |
| `fixed`, 9 and 10, at 1.00 | 298.61; 296.73; 301.61 | −0.79; 216.29; 217.07 | 239.68; 22.60; −28.02 | 0.474; 0.423 | 227.5 | 2.37 | 163.9; 188.2; 216.4; 240.4; 259.0 | 1.0; 37; 306; 1,263 |
| `fixed` less `t4` | −0.41; −0.47; −0.31 | −0.30; −0.48; −0.18 | +0.32; +0.49; −0.41 | +0.011; +0.011 | −7.6 | −0.02 | −0.49; −0.74; −0.81; −0.75; −0.64 | −0.13; −3.3; −24; −73 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03 | 0.20; 0.11; 0.10; 0.08; 0.06 | 0.13; 1.7; 26; 45 |

**What each form does to the upper air and the cloud** [calc; int]. Beside the held state both runs cool the levels
from σ 0.21 to 0.44 about twice as much as the surface, by 2.4 to 2.9 K in `t4` and 3.1 to 3.6 K in `fixed` where the
surface cools by 1.22 and 1.64 K. Both hold less vapour, less cloud and a weaker shortwave effect of the cloud, so
they absorb 4.5 and 4.0 W/m² more sunlight where the scale alone adds 1.6 W/m², while the cloud's longwave effect
falls by 2.0 and 1.5 W/m²: the cloud's two effects together return about 1 W/m² of the 6.1 W/m² that each table sends
to space beyond the table in force. Between the forms, rows held fixed leave the five upper levels 0.49 to 0.81 K
colder where the surface is 0.41 K colder, as the rules predicted from the upper rows' cooling staying at its fitted
size, with 7.6 kg/m² less vapour, 0.011 more cover above σ 0.4, where the cover at σ 0.12 and 0.21 rises by 0.006 and
0.009, and 0.49 W/m² more of the cloud's longwave effect. Each of these differences passes twice `base`'s year-to-year
spread; the temperature's and the vapour's grew from year 3 on and the cloud's from year 4, while the net flux, the
outgoing infrared and the rain differ by less than that spread.

**Each table on the state its run produced** [calc]. On the 122,880 columns of each run's own-step snapshots of year
10 both tables hold. The T⁴ table leaves 0.92 W/m² at the top over land and 1.04 W/m² over sea on its state at 299.00
K, the run sending that much too little to space, and at most 1.56 and 1.90 W/m² in a layer (σ 0.954 over land, σ
0.924 over sea); the fixed rows leave 0.09 and 0.29 W/m² at 298.55 K, and at most 1.73 and 1.94 W/m² in the same
layers. Even growth below the fitted state had predicted 0.66 and 0.01 W/m², and both predictions hold. By band the
largest residual in a layer is 3.1 and 3.0 W/m², between 90° S and 60° S at σ 0.954. Each state lies 1.2 and 1.7 K
below the fitted one and formed under the table it is tested with, inside the 2 K that section 24 found for a T⁴ table
near 305 K. Tables fitted on the two end states (8341f8d0…e906 and 69a4720c…a05f) would send 0.96 and 0.17 W/m² more
to space there, a calculation that no run has read.

**The Earth control under rows held fixed** [calc; int]. The fifteen years ran to their end. Read on the 60 records of
state B's sample, through one reference pass, beside the same run without a table and under the Earth table:

| Years 6 to 15 | Net flux at the top; absorbed sunlight; outgoing infrared; clear-sky outgoing, W/m² | Cloud's longwave; shortwave effect, W/m² | Vapour, kg/m² | Rain, mm/day | Cloud cover; above σ 0.4 | Land's surface, K | Temperature at σ 0.04; 0.12; 0.21; 0.32, K | 90° S to 60° S: surface; over land; lowest level, K | The table on the run's own sample: at the top over land; over sea, W/m² | In the lowest layer, 90° S to 60° S; 60° N to 90° N, W/m² |
|---|---|---|---|---|---|---|---|---|---|---|
| No table | 6.92; 239.12; 232.19; 253.46 | 21.27; −53.51 | 26.97 | 2.85 | 0.500; 0.222 | 282.63 | 215.3; 209.4; 223.3; 238.7 | 251.64; 232.40; 254.38 | | |
| The Earth table, rows scaled with T⁴ (state B) | 16.46; 244.01; 227.55; 255.58 | 28.02; −49.12 | 25.91 | 2.84 | 0.536; 0.358 | 285.18 | 207.3; 199.2; 216.0; 235.9 | 253.91; 236.37; 257.77 | 3.22; 2.52 | 4.28; 3.75 |
| The table of state A, rows held fixed | 14.33; 244.44; 230.11; 258.83 | 28.72; −48.75 | 25.64 | 2.91 | 0.553; 0.390 | 285.37 | 205.9; 197.4; 215.1; 235.5 | 254.62; 237.68; 258.97 | −0.02; −0.60 | 7.50; 6.08 |

At the top the control runs rows held fixed: on its own state the table leaves −0.02 W/m² over land and −0.60 W/m²
over sea, inside the bound of 2.5 W/m² and within 0.06 W/m² of what section 26 found for the same rows on state B,
where the Earth table's scaled rows fail with 3.22 and 2.52 W/m²; by layer it leaves at most 1.81 and 2.25 W/m² over
land and over sea. The fixed rows keep sending the table's 3.3 W/m² to space where the scaled rows' sum falls to 0.2
W/m², so the clear sky sends 3.3 W/m² more than under the Earth table, the net flux at the top stands 2.1 W/m² lower,
the three top levels 1.4, 1.8 and 0.9 K colder, and the cover above σ 0.4 0.032 higher, the direction the lunar pair
shows. At the pole the run returns what section 26 computed: in the lowest layer between 90° S and 60° S the fixed
rows leave 7.50 W/m², three times the bound and 3.2 W/m² beyond state B's 4.28 W/m², as predicted (6.2 to 8.5 W/m²),
with 6.08 against 3.75 W/m² between 60° N and 90° N. The low air warms with it: the two lowest levels of the southern
band stand 1.0 and 1.2 K above the run under the Earth table and the band's surface 0.7 K above, each beyond twice the
yearly spread, and the northern band's surface 1.0 K above. Over the southern band's land the surface reads 1.30 K
above, 0.008 K inside twice its spread of 1.31 K, so the prediction that land and low air would both pass it fails by
that margin.

**Limits.** One realization of each run. The lunar pair ran the twin runs' baseline configuration and ended its ten
years still cooling, so each level is an estimate from the run's own eight years, where the refit run's line read its
level 0.9 K low; its yardstick is `base`'s spread under another table. Each table passed its test 1.2 to 1.7 K from
the state it was fitted on, against a reference calculation that is unread beside its line-by-line model on these
states. The Earth run holds the sea and its ice at their files, its states are estimates at a record's step, and its
cloud effects are read over the globe alone, since its clear-sky codes hold each day's last step. During the last
reference pass another session's job started on the compute machine, and the load read 29.1 against a ceiling of 28
for some minutes.

**What follows for the Open Moon's design run** [int; prop]. With a table that holds on the state its run produces,
the baseline configuration stands 1.6 to 2.1 K below the design temperature at the shield's full light, and which
quantity of the design then moves, the design temperature, the air, the shield or the configuration, is the author's
decision. The form is a decision with both forms now run: at the top both hold on the states their runs produced, rows
held fixed passed section 25's criterion across 15.7 K where T⁴ failed, and on Earth they pass at the top where T⁴
fails, with 3.2 W/m² more left in the polar lowest layer and the polar low air about 1 K warmer; a form with rows by
latitude or by the layer's state would be a change of patch 09 with its tests and its Earth control. Proposed, at the
author's word, once the form is chosen: the design configuration from the same start at a scale of 1.00 under the
chosen form's table and the year-end rule (ten model years at most, about 30 minutes on 4 processes and 2.7 GB, then
its table's test, 11 minutes and 16 GB; the set-up of that configuration on the build of 27 patches is unsized here).
It settles whether the cold cloud's factors and the nonlocal boundary layer close the 1.6 to 2.1 K, the lab decision
being whether the design run can hold 300.3 K within the bound or takes a changed design quantity.

## 28. The longwave error by layer against the layer's own temperature and vapour path, 6 December 2026

Section 26 proposed to set the scheme's error by layer against each column's own layer temperature and vapour path,
the reading on which a correction that follows the state would rest. It is made here on the five states that hold a
pass under the power lay-out, the Moon's 305.2, 300.2 and 289.5 K states and Earth's A and B, with no model run and no
new pass. The record was committed with its rules alone before a number was formed (`5c954b0`; the readings in
`lab/validation/longwave_correction_by_state.json`). The rules fix the criterion: a candidate form serves where,
fitted on two of the Moon's states, it leaves at most 2.5 W/m² in the mean at the top over land and over sea, and at
most 2.5 W/m² in the mean of every layer, on the third, under each of the three choices, with Earth's pair and the two
worlds read beside it. They fix the forms as well: rows held fixed and rows scaled with T⁴ as the two baselines; T,
each row times (T/T_ref)ⁿ with an exponent of its own; V, each row times a power of a vapour path, the layer's own or
the one above it by the larger share of variance on the fitted states; and TV, both. Each is fitted by column with the
fitted sample's mean error removed, and T and V are fitted to the two states' means beside it. Lab code and model code
are unchanged.

**Integrity** [calc]. The new extract's errors and temperatures equal those of sections 25 and 26 column by column,
and the two baselines fitted on one state return those sections' residuals at exponents 0 and 4 within 0.0005 W/m².
The lunar vapour columns return the records' 402.829, 263.775 and 113.492 kg/m², and an independent solver returns a
regression of each world within 10⁻¹⁵.

**Within a state** [calc]. For each layer and surface the error was regressed on the layer's temperature, on the
logarithm of its own vapour path, on that of the path above it, and on the temperature with each path. The shares are
means over the world's states:

| The Moon: layer, σ | Share of the variance within a state, land; sea: the temperature | Its own vapour path | The path above | The temperature with the better path | Cases where the relation of one state removes half of the change to another: temperature; own path; path above |
|---|---|---|---|---|---|
| 0.038 | 0.04; 0.29 | 0.13; 0.13 | none; none | 0.17; 0.41 | 5; 0; 0 of 12 |
| 0.119 | 0.05; 0.15 | 0.71; 0.67 | 0.01; 0.00 | 0.77; 0.81 | 10; 0; 0 of 12 |
| 0.211 | 0.00; 0.02 | 0.68; 0.65 | 0.22; 0.22 | 0.68; 0.66 | 10; 9; 0 of 12 |
| 0.317 | 0.06; 0.12 | 0.18; 0.17 | 0.51; 0.52 | 0.53; 0.55 | 4; 0; 6 of 10 |
| 0.437 | 0.07; 0.17 | 0.16; 0.15 | 0.18; 0.20 | 0.25; 0.35 | 6; 0; 2 of 8 |
| 0.567 | 0.04; 0.13 | 0.24; 0.20 | 0.15; 0.19 | 0.29; 0.32 | none counted |
| 0.686 | 0.07; 0.12 | 0.20; 0.19 | 0.28; 0.32 | 0.29; 0.32 | 2; 2; 1 of 12 |
| 0.768 | 0.12; 0.26 | 0.16; 0.23 | 0.40; 0.44 | 0.41; 0.46 | 4; 2; 2 of 8 |
| 0.818 | 0.07; 0.10 | 0.12; 0.16 | 0.19; 0.27 | 0.24; 0.34 | 5; 2; 1 of 12 |
| 0.855 | 0.12; 0.25 | 0.29; 0.30 | 0.46; 0.43 | 0.48; 0.48 | 2; 3; 0 of 8 |
| 0.889 | 0.06; 0.14 | 0.30; 0.23 | 0.22; 0.12 | 0.38; 0.35 | 4; 4; 3 of 10 |
| 0.924 | 0.08; 0.08 | 0.05; 0.11 | 0.07; 0.16 | 0.16; 0.24 | 3; 2; 2 of 10 |
| 0.954 | 0.16; 0.28 | 0.10; 0.08 | 0.20; 0.24 | 0.27; 0.36 | 0; 1; 0 of 2 |
| 0.977 | 0.07; 0.21 | 0.07; 0.08 | 0.09; 0.22 | 0.14; 0.28 | none counted |
| 0.994 | 0.38; 0.08 | 0.07; 0.09 | 0.19; 0.18 | 0.40; 0.24 | 2; 4; 4 of 12 |

| Earth: layer, σ | Share of the variance within a state, land; sea: the temperature | Its own vapour path | The path above | The temperature with the better path |
|---|---|---|---|---|
| 0.038 | 0.04; 0.07 | 0.24; 0.55 | none; none | 0.28; 0.58 |
| 0.119 | 0.03; 0.03 | 0.53; 0.51 | 0.21; 0.08 | 0.54; 0.53 |
| 0.211 | 0.53; 0.55 | 0.54; 0.52 | 0.06; 0.00 | 0.72; 0.73 |
| 0.317 | 0.18; 0.11 | 0.41; 0.27 | 0.03; 0.03 | 0.43; 0.34 |
| 0.437 | 0.10; 0.40 | 0.00; 0.02 | 0.20; 0.50 | 0.21; 0.52 |
| 0.567 | 0.11; 0.39 | 0.03; 0.11 | 0.24; 0.48 | 0.25; 0.50 |
| 0.699 | 0.03; 0.21 | 0.05; 0.10 | 0.16; 0.20 | 0.23; 0.23 |
| 0.823 | 0.09; 0.00 | 0.08; 0.03 | 0.14; 0.04 | 0.14; 0.07 |
| 0.924 | 0.55; 0.17 | 0.26; 0.10 | 0.41; 0.32 | 0.56; 0.33 |
| 0.983 | 0.55; 0.75 | 0.28; 0.45 | 0.47; 0.62 | 0.57; 0.76 |
| ground | 0.42; 0.56 | none; none | none; none | none; none |

Inside a lunar state a layer's temperature varies by 0.3 to 3.0 K from column to column and explains little. The
layer's own vapour path explains 0.65 to 0.71 of the variance at σ 0.119 and 0.211, the path above about half at σ
0.317, and from σ 0.437 down no single quantity explains half. The top two lunar layers hold humidities at zero in
17.5 to 36.1% of their columns, so the own path's share at σ 0.119 is in part the difference between columns with
vapour and without. On Earth, where a layer's temperature varies by 3.65 to 20.5 K inside a state, it explains 0.53
and 0.55 of the variance at σ 0.211 over land and over sea, and 0.55 and 0.75 in the lowest layer.

**Between states** [calc; int]. The relation that carries between lunar states is another than the one that explains
the variance inside them. At σ 0.119 the temperature's relation of one state removes half or more of the change to
another in 10 of 12 cases and the own path's in none; at σ 0.211 both carry, in 10 and 9 of 12; at σ 0.317 the path
above carries in 6 of 10. From σ 0.567 down the temperature's relation carries in 22 of 74 cases and each path's in
fewer, the slopes within the states changing sign from one state to the next. Applied whole, no regression of one
state stays within the bound on another in any of the 12 lunar cases. On the 300.2 K state, moreover, the mean errors
at σ 0.855 over sea, at σ 0.889 and 0.924 and in the lowest layer lie 2.6 to 5.0 W/m² outside the span of their values
on the two other states, so that a row which takes a value between its two fitted states leaves that much there,
whatever it follows.

**The forms on the Moon** [calc]. Each cell gives the mean residual at the top over land and over sea and the largest
in a layer over land and over sea, W/m²:

| Form; fitted numbers | Tested on 305.2 K: top, land; sea; largest layer, land; sea (σ) | Tested on 300.2 K | Tested on 289.5 K | Layers within 2.5 W/m² under the three, of 15 | Serves |
|---|---|---|---|---|---|
| Rows held fixed; 30 | −1.5; −1.8; 6.4 (0.119); −7.1 (0.768) | 0.7; 0.8; −5.1 (0.889); −5.3 (0.889) | 0.8; 1.0; −6.5 (0.211); −6.6 (0.211) | 4 | no |
| Rows scaled with T⁴; 30 | −10.2; −10.7; −7.4 (0.317); −7.8 (0.317) | 0.6; 0.7; −5.2 (0.889); −5.3 (0.889) | 8.1; 8.4; 5.7 (0.437); 5.7 (0.437) | 5 | no |
| T: (T/T_ref)ⁿ; 60 | 3.9; −1.4; 9.5 (0.924); 7.7 (0.889) | 3.5; 3.8; −5.0 (0.889); −5.1 (0.889) | −8.9; −14.0; −8.0 (0.317); −9.2 (0.317) | 5 | no |
| V: (v/v_ref)ᵐ; 60 | 12.6; 10.5; 8.7 (0.889); 15.5 (0.855) | 1.5; 1.8; −5.1 (0.889); −5.2 (0.889) | 88.2; 40.2; 52.8 (0.924); 32.1 (0.924) | 4 | no |
| TV: both; 90 | 17.6; 15.2; 15.3 (0.889); 20.2 (0.855) | 2.9; 3.7; −4.7 (0.924); −4.8 (0.889) | 1,530.7; 51.2; 1,442.7 (0.567); 36.6 (0.924) | 4 | no |
| T, fitted to the means; 60 | −14.8; −15.0; −6.0 (0.768); −7.1 (0.768) | 2.2; 2.3; −5.1 (0.889); −5.3 (0.889) | −0.5; −12.2; −8.0 (0.317); −10.1 (0.317) | 4 | no |
| V, fitted to the means; 60 | 5.4; 4.6; 14.7 (0.924); 13.9 (0.855) | 2.3; 1.6; −5.1 (0.889); −5.4 (0.889) | −2.8; −21.2; 10.7 (0.954); −11.8 (0.317) | 4 | no |

No form serves under any choice. Rows held fixed hold the top under each and fail by layer, with 5.3 to 7.1 W/m² in
the worst; rows scaled with T⁴ fail at the top where the state tested lies outside the two fitted. The forms that
follow the state do worse at the top than rows held fixed: T leaves 1.4 to 14.0 W/m², and V and TV leave 88 and 1,531
W/m² over land on the 289.5 K state, where a power of the vapour path fitted on the spread of two moist states is
carried to a dry one. Of the 30 rows, 5 to 12 end on a bound of the temperature's exponent under T, each below σ 0.4.

**By layer** [calc; int]. The largest mean residual of each layer over the three tests, over land and over sea, W/m²,
with the exponents on the three states pooled:

| Layer, σ | Rows held fixed | T⁴ | T | V | TV | T to the means | V to the means | T's exponent on the three states pooled, land; sea | V's path and exponent, land; sea |
|---|---|---|---|---|---|---|---|---|---|
| 0.038 | 2.2 | 1.5 | 0.7 | 1.5 | 0.7 | 0.8 | 0.4 | 9.37; 9.90 | own 0.12; own 0.13 |
| 0.119 | 6.6 | 4.0 | 0.2 | 3.9 | 0.4 | 0.1 | 0.5 | 8.38; 8.49 | own 0.17; own 0.17 |
| 0.211 | 6.6 | 1.3 | 2.7 | 1.3 | 2.4 | 2.7 | 2.4 | 3.68; 3.59 | own 0.10; own 0.10 |
| 0.317 | 3.9 | 7.8 | 9.2 | 2.2 | 9.0 | 10.1 | 11.8 | −3.09; −3.48 | above −0.07; above −0.08 |
| 0.437 | 5.8 | 5.7 | 5.5 | 5.7 | 5.5 | 5.8 | 5.7 | −20.00; −20.00 | above −0.25; above −0.27 |
| 0.567 | 0.8 | 1.2 | 2.2 | 11.6 | 1,442.7 | 3.1 | 3.1 | 1.50; 3.38 | own 0.04; own 0.09 |
| 0.686 | 5.6 | 4.2 | 6.6 | 6.7 | 6.7 | 6.7 | 6.8 | 5.69; 8.55 | above 0.17; above 0.26 |
| 0.768 | 7.1 | 6.2 | 6.7 | 6.5 | 6.5 | 7.1 | 7.1 | 13.40; 18.07 | above 0.41; above 0.54 |
| 0.818 | 5.0 | 4.6 | 3.5 | 3.0 | 3.0 | 3.8 | 3.7 | 27.00; 17.46 | above 0.79; above 0.52 |
| 0.855 | 3.8 | 3.8 | 7.4 | 15.5 | 20.2 | 4.1 | 13.9 | 11.76; −5.50 | above 0.39; above −0.05 |
| 0.889 | 5.3 | 5.3 | 8.8 | 28.1 | 28.5 | 5.3 | 5.4 | −3.86; 0.92 | own −0.13; own 0.14 |
| 0.924 | 4.6 | 4.6 | 9.5 | 52.8 | 57.5 | 4.6 | 14.7 | 0.33; −5.32 | above 0.04; above −0.24 |
| 0.954 | 1.0 | 1.3 | 2.1 | 52.5 | 66.0 | 1.8 | 10.7 | −4.74; −19.14 | above −0.21; above −0.65 |
| 0.977 | 0.4 | 0.8 | 1.1 | 0.4 | 0.4 | 0.9 | 1.0 | −2.37; 0.93 | above −0.10; above 0.12 |
| 0.994 | 5.2 | 5.1 | 7.7 | 46.6 | 51.3 | 5.2 | 5.2 | −20.00; −20.00 | above −3.00; above −1.11 |

The forms divide near σ 0.3. In the top two layers T holds within 0.7 and 0.2 W/m² where rows held fixed leave 2.2 and
6.6, and at σ 0.119 its exponent stays between 8.15 and 8.52 under the three choices, the exponent that the states'
means gave in section 26. At σ 0.211 V on the layer's own path and the fourth power hold within 1.32 and 1.35 W/m²,
and at σ 0.317 V on the path above holds within 2.2 W/m², alone among the forms. From σ 0.437 down no form holds a
layer that rows held fixed fail to hold, and every form leaves 3.0 W/m² or more in each of those. Two combinations
were formed after the results were read, each a sum of the tests' own rows. With every layer given the form that
suited it best, a choice made with the tests in hand, the column still leaves 5.3 to 6.2 W/m² in a layer. And where
the three layers above σ 0.26 take TV and the layers below stay numbers, the top stands −16.7 and −17.6 W/m² off on
the 305.2 K state and 14.1 and 14.7 W/m² off on the 289.5 K state: rows held fixed hold the top because what they
leave in the upper layers, 2.1, 6.4 and 4.8 W/m² over land on the 305.2 K state, offsets what they leave below, and a
form that removes the first alone leaves the second whole.

**Earth's pair and the two worlds** [calc].

| Form | Earth, fitted on A, tested on B: top, land; sea; largest layer, land; sea (σ) | Fitted on B, tested on A | Serves on Earth | The Moon's fit on A and on B, six shared layers: their largest sum; the largest layer | Earth's fit on the Moon's three states: the same |
|---|---|---|---|---|---|
| Rows held fixed | 0.02; −0.55; −1.6 (0.038); −1.9 (0.119) | −0.02; 0.55; 1.6 (0.038); 1.9 (0.119) | yes | 9.5; 7.6 | 13.2; 10.6 |
| Rows scaled with T⁴ | 3.22; 2.52; 1.9 (0.317); 2.1 (0.211) | −3.23; −2.45; −2.0 (0.317); −2.3 (0.211) | no | 22.2; 8.6 | 12.8; 9.3 |
| T: (T/T_ref)ⁿ | 3.49; 1.39; 2.9 (0.211); 3.5 (0.211) | −5.94; −4.22; −4.3 (0.211); −4.75 (0.211) | no | 75.2; 53.0 | 13.5; 9.3 |
| V: (v/v_ref)ᵐ | 3.58; 3.48; 2.0 (0.211); 2.9 (0.211) | −5.43; −5.79; −2.45 (0.211); −3.4 (0.211) | no | 16.3; 6.4 | 13.3; 11.6 |
| TV: both | 4.17; 3.86; 2.5 (0.211); 3.5 (0.211) | −4.73; −4.75; −3.2 (0.211); −4.2 (0.211) | no | 62.6; 43.1 | 13.3; 7.3 |

On Earth rows held fixed are the one form that serves the pair. T, V and TV, fitted on one state by column, take their
exponents from the spread by latitude and leave 3.4 to 4.75 W/m² at σ 0.211, where the error grows from A to B while
the layer cools. Across the worlds no form fitted on one world stays within the bound on the other in the six shared
layers, whose sum stands 9.5 to 75 W/m² off: at σ 0.119 the error follows the temperature with one exponent on both
worlds, yet the row itself differs, 12.7 W/m² at 200 K on the Moon and 5.2 W/m² at 209 K on Earth.

**What a form would ask of the model** [read; int]. `lw_correction` reads the land share `dls` and each layer's
temperature `dt`, with the three rows of `lwcorr.dat` and the one exponent `NLWCEXP`. A row with an exponent of its
own would read the same fields and take a real exponent for each row from the table in place of the one integer, 60
numbers for the lunar column where the table holds 30. A row that follows a vapour path would read `dq`, `dp` and
`dsigma` with `ga` as well, each a field `lwr` already holds, sum the path downward in its loop over the levels, and
take an exponent and a reference path for each row, with a floor for the humidities at zero. Of the 30 to 90 numbers
tried, no count serves the column.

**Limits.** Each state formed under a T⁴ table or under none, and the fits use each state's sixty snapshots or records
under a clear sky. The fit by column weighs the spread inside the fitted states, 0.3 to 3.0 K of temperature in a
lunar layer, and carries its exponents beyond that spread. The forms are local, a row seeing its own layer and the
vapour above it, and a row times a power keeps its sign. The 300.2 K state is two held years of a steered run beside
two settled states. Earth's two states differ by the table's own effect, mostly in the upper air. The reference is a
calculation, and the two combinations by row were formed after the results were read.

**What follows for the Open Moon's design run** [int]. A correction that follows the state as a row times a power of
its layer's own temperature and vapour path lies beyond what these five states support: one or another of the forms
holds each of the four upper layers, every form fails from σ 0.437 down, and followed in the upper layers alone the
state leaves the top worse than rows held fixed. At the state a table is fitted on, every form is the same table. The
design run can therefore take a table fitted on its own state with its rows held fixed (`NLWCEXP = 0`), the one form
that has held the top in every test of sections 25 and 26 and of this one, and a form that follows the state comes
after it, from other information than a layer's own. Away from the fitted state such a run carries 5.8 to 7.1 W/m² in
its worst layer at 5 K and up to 8.7 W/m² at 16 K (section 25), which bounds by layer the sensitivities read from the
lunar GCM. No further reading is proposed here: what the low layers' error follows is unknown, and a repair inside
`lwr`'s own absorptivities or another longwave scheme is a line of its own, outside the design run's path. The form
remains the author's decision.

## 29. The Open Moon's design configuration at the shield's full light, 6 December 2026

Section 27 ran the twin runs' baseline configuration at the shield's full light and proposed the same run for the
design configuration. It is made here: one run with the settings of the study's `design_corrected` and the cold
cloud's factors, from the start of section 27's `fixed`, on the same build of 27 patches, under the same table (rows
held fixed, fitted on the held state, 2552a2e0…95e5, `NLWCEXP = 0`) and the same year-end rule from a sunlight scale
of 1.00, for ten model years, followed by the table's test on its last year. The rules were committed alone before the
run started (`90bc47e`; the readings in `lab/validation/design_at_bound.json`). Lab code and model code are unchanged.

**The settings that differ from `fixed`** [read; code]. Three namelists differ, in these entries alone:

| File | Entry | `fixed` | This run | Source |
|---|---|---|---|---|
| `plasim_namelist` | `NDAMPTIME` | 0 | 1: patch 23's conversion, under which each damping time acts over its stated length | The study's `design_corrected` (`switches.damping_times = "stated"`); the namelist that run read (08bf2caa…b022) |
| `plasim_namelist` | `TFRC` on the two top levels | 1,728,000 and 8,640,000 s, PlaSim's 20 and 100 days | 47,208,960 and 236,044,800 s, 546.4 and 2,732 days, the lengths over which the friction acted in `fixed` | The study (`top_friction_days = [546.4, 2732.0]`); the same namelist |
| `fluxmod_namelist` | `NPBL` | absent; the model echoes 0 | 1, the nonlocal boundary layer of patch 24; `NPBLCG = 1` and `NPBLENT = 1` stand beside it at the model's defaults | The study (`switches.boundary_layer = "nonlocal"`); the namelist that run read (0f4e5760…795f) |
| `radmod_namelist` | `ZICEWF(1)` to `(3)` | absent; 1 on every level | 6.088986, 36.612346 and 42.066985, the factors on the ice optics' water path at σ 0.038, 0.119 and 0.211 | Port 8's run `p8_factors` (its namelist, 555cbe72…316d); Terluna's `cold_cloud_A28R_301k_s0897.json` (db8132c9…e6f3) |
| `radmod_namelist` | `ZICERF(1)` to `(3)` | absent; 1 on every level | 1.000651, 1.680425 and 1.604935, the factors on the crystals' radius on the same levels | The same six lines and the same product |

The cold cloud's factors were fitted in Terluna, on Terluna's climate under the earlier longwave table: they are its
central values for the mean column of one ten-level run near 301 K. This run applies them unchanged, on fifteen
levels, at full light and under the table of rows held fixed. Every other input equals that of `fixed` by hash, so the
comparison takes the five settings together and separates none of them.

**Integrity** [code; calc]. Each of the three namelists differs from that of `fixed` in the stated lines alone, and in
each of the ten years the diagnostic output echoes every changed entry, the exponent and the sunlight as written; the
model on the build of 27 patches took the five settings together without a message. The ten segments ended with exit
status 0 and finite fields, and no yearly mean of a cell holds snow or sea ice. Year 10, run again with hourly
snapshots, returned its mean output and end restart byte for byte, and on its 60 own-step snapshots the copy returns
the clear-sky records within 0.0028 W/m² under the exponent 0, where it stands 4.09 W/m² away under the exponent 4.

**The course** [code; calc]. In each of years 1 to 9 the rule asked for a higher scale, by 0.064 to 0.282, and the
bound held the run at 1.00:

| Year | Design: surface, K; net flux at the top, W/m² | `fixed`: surface, K; net flux at the top, W/m² | Design less `fixed`, K | Rain, mm/day: design; `fixed` | Design: the cloud's longwave; shortwave effect, W/m² | Design: cover; cover at σ 0.119 | Design: vapour, kg/m² |
|---|---|---|---|---|---|---|---|
| 1 | 300.24; −11.19 | 300.72; −4.61 | −0.48 | 2.24; 2.54 | 31.8; −46.6 | 0.322; 0.078 | 269 |
| 2 | 298.90; −11.18 | 300.22; −3.81 | −1.32 | 2.13; 2.51 | 31.9; −48.0 | 0.327; 0.074 | 239 |
| 3 | 297.55; −9.34 | 299.80; −3.09 | −2.25 | 2.02; 2.48 | 33.1; −48.3 | 0.333; 0.073 | 215 |
| 4 | 296.43; −7.50 | 299.46; −2.07 | −3.03 | 1.92; 2.46 | 34.6; −48.7 | 0.346; 0.074 | 195 |
| 5 | 295.55; −5.70 | 299.23; −2.00 | −3.68 | 1.82; 2.42 | 35.4; −48.7 | 0.348; 0.074 | 183 |
| 6 | 294.81; −5.01 | 299.03; −1.30 | −4.21 | 1.76; 2.40 | 35.6; −48.8 | 0.348; 0.073 | 173 |
| 7 | 294.09; −5.01 | 298.87; −1.04 | −4.78 | 1.74; 2.39 | 34.9; −48.6 | 0.346; 0.071 | 165 |
| 8 | 293.24; −7.48 | 298.76; −0.91 | −5.52 | 1.71; 2.38 | 33.5; −49.1 | 0.337; 0.066 | 153 |
| 9 | 292.07; −8.25 | 298.66; −0.85 | −6.59 | 1.66; 2.37 | 33.1; −49.6 | 0.340; 0.063 | 138 |
| 10 | 291.06; −5.94 | 298.55; −0.73 | −7.49 | 1.59; 2.37 | 34.4; −49.9 | 0.354; 0.065 | 128 |

The design configuration stands at 291.06 K in its tenth year, 9.25 K below 300.31 K and 7.49 K below `fixed`, and it
is still cooling, by 1.01 K in the last year with a net flux of −5.94 W/m². The net flux rises from −11.19 W/m² to
−5.01 W/m² in year 7 and falls back to −8.25 W/m² in year 9, while the cover on the two top levels thins and the
cloud's longwave effect falls by 1.8 W/m², so that across years 3 to 10 it follows no line on the surface temperature
(correlation −0.27, where `fixed` gave −0.98). By the rules the level then stands as the range of the tenth year's
temperature plus its net flux over 0.80 to 1.88 W/m² per kelvin: 283.6 to 287.9 K, 12.4 to 16.7 K below the design
temperature and 10.3 to 14.6 K below the 298.2 K that `fixed` heads for. For 300.31 K the tenth year implies a scale
of 1.07 to 1.12, beyond the shield's light [calc]. The coldest surface of any output falls from 290.0 K to 275.9 K,
and what the model does once cells freeze lies beyond these ten years.

**Years 9 and 10 beside `fixed`** [calc]. The window is two years of a run in adjustment; every reading differs from
`fixed` by more than twice `base`'s year-to-year spread:

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| The held state: the confirming run's 5 and 6, at 0.9925 under the table in force | 300.24; 298.67; 302.75 | −0.21; 212.25; 212.46 | 236.56; 24.10; −30.61 | 0.488; 0.420 | 264.0 | 2.37; 2.62; 1.96 | 2.37; 1.80; 3.28 |
| `fixed`, 9 and 10, at 1.00 | 298.61; 296.73; 301.61 | −0.79; 216.29; 217.07 | 239.68; 22.60; −28.02 | 0.474; 0.423 | 227.5 | 2.37; 2.59; 2.02 | 2.36; 1.81; 3.25 |
| The design configuration, 9 and 10, at 1.00 | 291.57; 289.13; 295.48 | −7.10; 193.30; 200.39 | 234.14; 33.75; −49.79 | 0.347; 0.253 | 132.8 | 1.62; 1.70; 1.50 | 1.59; 1.18; 2.26 |
| Design less `fixed` | −7.04; −7.60; −6.14 | −6.31; −22.99; −16.68 | −5.54; +11.14; −21.77 | −0.127; −0.170 | −94.7 | −0.74; −0.89; −0.51 | −0.77; −0.64; −0.99 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

The rows are formed from unrounded means. Section 27's table first printed 22.61 W/m² and 0.473 for the longwave
effect and the cover of `fixed`, each a rounding of an already rounded value, and was corrected to these rows' 22.60
W/m² and 0.474 on 10 December 2026.

**Rain** [calc]. Over years 9 and 10 the design configuration rains 1.62 mm/day over the globe, 1.70 over land and
1.50 over sea, 31%, 34% and 25% less than the 2.37, 2.59 and 2.02 mm/day of `fixed`, and evaporation falls with it, to
1.18 mm/day over land and 2.26 over sea. The rain falls in every year, from 2.24 to 1.59 mm/day, as the vapour column
falls from 269 to 128 kg/m². The loss lies between 30° S and 30° N, 2.71 and 2.76 mm/day against 4.17 and 4.03, and
between 60° S and 30° S, 0.57 against 1.05; between 30° N and 60° N the rain is unchanged at 1.14 mm/day.

**Cloud** [calc]. The total cover falls to 0.347 from 0.474 and the cover above σ 0.4 to 0.253 from 0.423. By level
the loss lies at σ 0.119, the level whose water path takes the factor 36.6, where the cover is 0.064 against 0.251; it
stood at 0.078 in the first year. From σ 0.317 to 0.954 each level holds more cover than in `fixed`, and the lowest
level 0.017 against 0.004. With less cover the cloud's two effects are larger: its longwave effect is 33.7 W/m²
against 22.6 W/m² (31.9 over land, 36.7 over sea) and its shortwave effect −49.8 W/m² against −28.0 W/m² (−44.6 over
land, −58.1 over sea), so that together they take 16.0 W/m² from the planet where they take 5.4 W/m² in `fixed`. Both
stand near these sizes from the first year. Between 30° S and 30° N the shortwave effect doubles, to −67.9 and −76.0
W/m², and poleward of 60° it weakens. The upper air cools more than the surface: the levels at σ 0.211, 0.317 and
0.437 stand 11.6, 12.2 and 10.9 K below `fixed` where the surface stands 7.04 K below.

| Level, σ | Cloud cover: held state; `fixed`; design | Temperature, K: `fixed`; design | Left by the table on year 10 of the design run, W/m²: land; sea |
|---|---|---|---|
| 0.038 | 0.024; 0.017; 0.015 | 163.9; 160.5 | −1.2; −1.2 |
| 0.119 | 0.286; 0.251; 0.064 | 188.2; 182.5 | −3.3; −3.2 |
| 0.211 | 0.142; 0.177; 0.157 | 216.4; 204.8 | −5.4; −5.7 |
| 0.317 | 0.046; 0.059; 0.072 | 240.4; 228.2 | 0.5; 0.7 |
| 0.437 | 0.013; 0.016; 0.025 | 259.0; 248.1 | 5.2; 5.5 |
| 0.567 | 0.002; 0.002; 0.005 | 272.1; 262.9 | 0.4; 0.0 |
| 0.686 | 0.002; 0.002; 0.003 | 280.0; 272.2 | −1.5; −1.1 |
| 0.768 | 0.011; 0.013; 0.024 | 284.6; 277.3 | 0.2; 0.6 |
| 0.818 | 0.035; 0.028; 0.040 | 287.4; 280.4 | 1.8; 2.1 |
| 0.855 | 0.045; 0.028; 0.033 | 289.6; 282.8 | 2.6; 3.0 |
| 0.889 | 0.039; 0.022; 0.030 | 291.5; 284.9 | 4.1; 4.7 |
| 0.924 | 0.028; 0.020; 0.037 | 293.3; 286.7 | 3.8; 2.5 |
| 0.954 | 0.016; 0.011; 0.011 | 294.8; 288.3 | 0.3; −1.1 |
| 0.977 | 0.005; 0.005; 0.003 | 296.1; 289.5 | −0.8; −0.9 |
| 0.994 | 0.002; 0.004; 0.017 | 296.7; 289.9 | −6.9; −5.9 |
| At the top | | | −0.34; −0.08 |

**The table on this configuration's own state** [calc]. On the 122,880 columns of year 10's own-step snapshots, at
291.06 K, the table holds at the top: it leaves −0.34 W/m² over land and −0.08 W/m² over sea against the bound of 2.5
W/m², the run sending that much too much to space, and at most 1.15 W/m² at the top of a band of 30°. By layer the
rows leave up to 6.9 W/m² over land and 5.9 W/m² over sea, in the lowest layer, and 4 to 6 W/m² at σ 0.211, 0.437 and
0.889, where the end state of `fixed` left at most 1.9 W/m²: the state lies 9.2 K below the one the table was fitted
on, with the levels at σ 0.211 and 0.317 16 and 17 K colder, and the residuals have the size section 25 found for rows
held fixed that far from their fitted state. The same rows under T⁴ would leave 3.85 W/m² at the top. A table fitted
on this state (04a1e7a4…ddd1) would send 0.24 W/m² less to space, a calculation that no run has read.

**The predictions** [calc; int]. The rules added two earlier readings under the earlier table to `fixed`: the three
settings of `design_corrected` beside `base` (0.71 to 1.20 K colder, 7.7 to 10.6% less rain) and the factors beside
`base` (2.9 to 3.6 K colder, 22% less rain). Four of thirteen predictions hold: the scale stays at 1.00; the first
year comes as the sum, −11.19 W/m² and 300.24 K against −12.17 W/m² and 300.26 K; the rain is lower than in `fixed`
over land and over sea alike; and the table holds at the top. Nine fail. The window's surface stands at 291.57 K
against a predicted 293.8 to 295.0 K, and the level's range lies 5.5 to 11.0 K below the predicted 293.4 to 294.6 K.
The rain is 1.62 against 1.66 to 1.71 mm/day, the cloud's longwave effect 33.7 against 41.2 to 44.2 W/m², its
shortwave effect −49.8 against −57.2 to −54.2 W/m², and the cover at σ 0.119 0.064 against 0.118; the absorbed
sunlight, the outgoing infrared and the total cover fail with them. By `open_moon_corrected.json` alone the three
settings would have placed the level at 297.1 to 297.5 K and the rain at 2.12 to 2.19 mm/day. The two readings
therefore add in the first year and fail to carry over. The earlier run with the factors came to balance 3.6 K below
`base`; here the cloud's longwave effect gains 11.1 W/m² beside `fixed` where that run's gain is estimated at 18.7
W/m², its cover at σ 0.119 having stood at 0.141, and across the 7.0 K the clear sky's outgoing infrared falls by 5.5
W/m², 0.79 W/m² per kelvin against the 1.63 of `fixed`'s own years, so the cooling returns less to the balance than
the earlier runs' did.

**Limits.** One realization of ten model years, ended still cooling by 1.0 K a year: its level is a range from
feedbacks borrowed from other runs, and the readings of years 9 and 10 are readings of an adjustment, against `base`'s
spread under another table. The five settings change together, and the earlier readings alone assign most of the
difference to the factors. The factors act 10 K below the climate near 301 K that they were fitted on. The table's
test is a calibration against a reference calculation on clear-sky columns, and by layer the table leaves up to 6.9
W/m² on this state. The hourly rerun's folder was checked against the rules after the form runs' preparation script
stopped on a check of the baseline's namelist, and the reference pass ran on 12 processes beside another session's
job, the load reading 23.0 to 26.8 at five readings.

**What follows for the Open Moon's design run** [int; prop]. With a table that holds at the top of its own state, the
design configuration with Terluna's factors stands 9.2 K below the design temperature at the shield's full light after
ten years and is still cooling, where the baseline configuration heads for 2.1 K below. The factors were fitted to
Terluna's climate under the earlier table, under which the baseline configuration settled near 305 K at a scale of
0.938 and the factors brought it to 301.3 K; under a table fitted on the baseline's held state the configuration with
the same factors stands a further 7.5 K below the baseline after ten years. As they stand they are a calibration of
the earlier table's climate, and the design run takes a fit of its own, which PLAN.md places in stage 5; until then
the design configuration's temperature, rain and cloud at full light are this run's: a climate 9 K below the design
temperature with a third less rain than the baseline configuration's. Which design quantity moves, and whether the
factors are refitted first, are the author's decisions. Proposed, at the author's word: the three settings of
`design_corrected` without the factors, from the same start at a scale of 1.00 under the same table and rule (ten
model years at most, about 30 minutes on 4 processes and 2.7 GB; its table's test, 17 minutes and 16 GB, where it
nears a level). It settles whether the distance from 300.3 K at full light lies with the factors, a calibration the
lab refits, or with the corrected damping and boundary layer, the decision of 30 November, for which the earlier
reading predicts 0.7 to 1.2 K below `fixed`. A continuation of this run is left unproposed: it names no lab decision
while the factors stand to be refitted.

## 30. The model's own map of Earth's albedo in the Earth control's two band fields, 6 December 2026

The scoping study of a land albedo map left one decision open: whether the Earth control, whose snow-free land reflects
0.203 everywhere under its star file (B51), takes Earth's albedo (`lab/design/land_albedo.md`, section 8). One run
reads what a map does to that control, under rules committed before its output was opened (`076f643`; the readings in
`lab/validation/earth_land_probe.json`): the fixed-sea Kuo run under the Earth table, state B of section 26, for
fifteen model years from its own cold start, with the model's own map of Earth's albedo, the surface file of code 174,
written into both band fields that the shortwave reads (codes 175 and 176), read over years 6 to 15 beside its twin.
The rules fix the criterion: little moves where the two runs' ten-year means differ by less than 1 W/m² in the globe's
absorbed sunlight and in the net flux at the top, by less than 0.3 K in the land's mean surface temperature and by
less than 3% in the land's rain, each read beside twice the twin's year-to-year spread. Lab code and model code are
unchanged.

**The two files and what the model read** [read; code]. The pinned source reads codes 175 and 176 as it reads code
174: `get_surf_array` takes a header of eight integers, whose values it leaves unused, and 2,048 values from the
north, for up to fourteen records, the months 0 to 13; it expands twelve records cyclically and copies a single record
to all fourteen (`surfmod.f90`, 91–186; `landmod.f90`, 306–325). The file of code 174 holds fourteen records, so each
band file is that file with the code of its fourteen headers changed and every other byte kept (sha256 844a47d7…bd19
and 96c078d3…ccad). The map thereby keeps its months, where a single record of the year's mean would have dropped a
cycle of up to 0.067 in a land cell. The folder's other 34 inputs and the executable, the build of the first 23
patches, equal the twin's by sha256. At the cold start the diagnostic output prints `Read dalbcl1
<N032_surf_0175.sra>` and `Read dalbcl2 <N032_surf_0176.sra>`, where the twin's prints `Init dalbcl1 [code = 175]
internally` and the same for code 176, and over the 193 land cells that hold no snow the output's albedo in each band
(codes 174 and 184) equals the map's year mean within 0.00005 through years 6 to 15.

**Integrity** [code; calc]. The fifteen segments ended with exit status 0 and finite fields, the inputs carry their
hashes after the run, and this work's reduction returns the form runs' reduction of the twin in each of the 34 fields
both hold. The sea's temperature, the ice mask and the ice thickness equal the twin's record for record over years 6
to 15, and the surface temperature is equal in every record over the 924 sea cells that hold no ice. The rules' own
check of the held sea failed through its definition: it took open sea from the output's ice cover, which marks a cell
from a cover of 0.5 on, while PlaSim builds ice wherever the file's cover exceeds zero (B49), so 136 of its cells hold
ice whose computed surface differs by up to 2.4 K in a year's mean. The record states both checks.

**The land's albedo** [calc]. Glacier cells take the glacier's albedo in both runs, so the map acts on the land
outside them, 0.260 of the globe, and both bands hold the same field. There the map's year mean is 0.170 against the
twin's 0.203, darker over 84% of the area and brighter between the equator and 30° N alone:

| Land outside the glaciers | 60° S–30° S | 30° S–0° | 0°–30° N | 30° N–60° N | 60° N–90° N | All |
|---|---|---|---|---|---|---|
| Share of that land | 0.05 | 0.20 | 0.25 | 0.39 | 0.11 | 1 |
| The map's year mean, in each band | 0.156 | 0.149 | 0.213 | 0.167 | 0.124 | 0.170 |
| As the shortwave read it, with snow: twin; probe | 0.203; 0.156 | 0.203; 0.149 | 0.203; 0.213 | 0.243; 0.212 | 0.392; 0.338 | 0.239; 0.210 |
| Under the light that fell at the ground: twin; probe | 0.203; 0.160 | 0.203; 0.151 | 0.203; 0.228 | 0.221; 0.202 | 0.289; 0.224 | 0.214; 0.197 |

Thirty-six cells of the Sahara, Arabia and their margins stand more than 0.05 above the uniform value, the brightest
at 0.37 to 0.43, and the darkest cells, at 0.09, lie in the boreal forest. Weighted by the light at the ground the
bright cells count for more, since they lie under clear sky: over the land that holds no snow the albedo falls from
0.203 to 0.191 by area and from 0.2034 to 0.2008 under the light that fell.

| Years 6 to 15 | Twin | Probe | Probe less twin | Twice the twin's spread |
|---|---|---|---|---|
| Absorbed sunlight, W/m²: globe; land | 244.01; 218.81 | 244.63; 220.94 | +0.62; +2.14 | 0.31; 0.62 |
| Net flux at the top, W/m²: globe; land | 16.46; −6.29 | 16.78; −5.11 | +0.32; +1.18 | 0.29; 0.41 |
| Outgoing infrared, W/m²: globe; land | 227.55; 225.10 | 227.86; 226.05 | +0.30; +0.95 | 0.25; 0.77 |
| Surface temperature, K: land; land without snow; glacier land | 285.18; 299.24; 240.06 | 285.17; 298.71; 240.31 | −0.02; −0.53; +0.25 | 0.23; 0.39; 1.03 |
| Rain, mm/day: globe; land; sea | 2.840; 2.719; 2.890 | 2.842; 2.765; 2.874 | +0.002; +0.046; −0.016 | 0.018; 0.065; 0.019 |
| Evaporation, mm/day: land; sea | 2.011; 3.177 | 2.056; 3.161 | +0.045; −0.016 | 0.053; 0.010 |
| Cloud cover: globe; land; above σ 0.4, globe | 0.536; 0.513; 0.358 | 0.532; 0.503; 0.354 | −0.004; −0.010; −0.004 | 0.002; 0.006; 0.002 |
| Vapour, kg/m²: globe; land | 25.91; 21.42 | 25.77; 21.02 | −0.14; −0.40 | 0.21; 0.33 |
| The clear sky's reflected sunlight, single steps, W/m²: globe | 47.17 | 45.51 | −1.66 | 0.60 |
| The cloud's shortwave; longwave effect, W/m²: globe | −49.12; 28.02 | −50.15; 27.85 | −1.04; −0.17 | 0.55; 0.12 |

**By the criterion, little moves** [calc]. The probe absorbs 0.62 W/m² more sunlight over the globe, in each of the
ten years, and holds 0.32 W/m² more net flux at the top, both below the bound of 1 W/m² and both beyond twice the
twin's spread. The land's mean surface stands 0.02 K lower against a bound of 0.3 K, and the land's rain 1.7% higher
against 3%, both inside twice the spread (0.23 K and 2.4%). All of the added sunlight arises over land, which absorbs
2.14 W/m² more at the top and 2.97 W/m² more at the ground, while the sea's differs by 0.01 W/m². The land's mean
surface is unmoved because its parts move apart: the land that holds no snow cools by 0.53 K, in each of the ten
years, and the cold land warms inside its spread.

**The bands move under the verdict** [calc; int]. The means are small because bands of opposite sign cancel in them:

| Over each band's land, probe less twin (twice the twin's spread) | 60° S–30° S | 30° S–0° | 0°–30° N | 30° N–60° N | 60° N–90° N |
|---|---|---|---|---|---|
| Absorbed sunlight, W/m² | +7.4 (1.6) | +6.0 (2.9) | −4.6 (1.2) | +3.7 (1.0) | +3.8 (1.8) |
| Net flux at the top, W/m² | +8.6 (1.2) | +10.3 (1.2) | −9.8 (1.3) | +2.2 (0.6) | +3.4 (0.7) |
| Surface temperature, K | +0.25 (0.53) | −0.09 (0.87) | −0.67 (0.23) | +0.14 (0.40) | +0.61 (1.08) |
| Rain, % of the twin's | +10.9 (8.4) | +10.6 (8.3) | −4.4 (5.5) | −1.3 (2.4) | +4.1 (5.5) |
| Cloud cover | +0.009 (0.020) | +0.025 (0.023) | −0.038 (0.016) | −0.018 (0.009) | 0.000 (0.012) |
| Vapour, kg/m² | +0.73 (0.80) | +1.22 (0.80) | −2.85 (0.84) | −0.14 (0.37) | +0.22 (0.29) |

South of the equator the darkened land absorbs 6.0 to 7.4 W/m² more, evaporates 11 to 13% more and takes 11% more
rain, in each of the ten years. Between the equator and 30° N the brightened land dries: it absorbs 4.6 W/m² less,
loses 0.038 of cloud cover, 2.9 kg/m² of vapour and 7% of its evaporation, and sends 5.2 W/m² more infrared to space,
so that its net flux at the top falls by 9.8 W/m², twice the fall of its absorbed sunlight, and its surface stands
0.67 K colder, about three times twice its spread. The cloud answers the pattern. In a split of the reflected sunlight
by Donohoe and Battisti's single-layer model, added after the output was read, the light returned from the ground
falls by 0.27 W/m² over the globe and the light the air returns by 0.35 W/m², the two making the probe's 0.62 W/m².
Between 30° S and the equator the air returns 3.0 W/m² more against the ground's 9.0 W/m² less, between the equator
and 30° N 4.0 W/m² less against the ground's 8.7 W/m² more, and between 30° N and 60° N the air's 2.3 W/m² less
exceeds the ground's 1.4 W/m². The clear-sky codes leave that split unchecked: they hold each day's last step (C29),
whose sunlight is centred at 179° E to 168° E, and none of the 36 brightened cells lies in its lit span, so the fall
of the clear sky's reflected sunlight and the stronger shortwave effect of the cloud in the table are values of a
sample that holds the darkened land alone.

**Beside measurement** [calc]. No mark of section 19 changes its band: the cloud's longwave effect and the vapour lie
inside theirs in both runs and the other eight outside. The probe stands farther from measurement in the net flux at
the top, the sea's uptake, the absorbed sunlight (244.63 against 240.9 W/m², the twin 244.01), the cloud's shortwave
effect as sampled, the rain and the cloud cover, and nearer in the outgoing infrared, the clear sky's, the cloud's
longwave effect, the vapour and the land's surface (285.17 against 281.74 K, the twin 285.18). The absorbed sunlight's
shift of 0.6 W/m² is a fifth of that mark's distance from measurement.

**The prediction** [calc]. Formed from the map and the twin's fluxes with the cloud held, it gave 0.41 to 0.55 W/m²
more absorbed sunlight, 0.20 to 0.53 W/m² more net flux, a land surface 0.07 to 0.28 K warmer, 0.9 to 1.7% more rain
over land, a verdict of little movement, and bands of opposite sign. The verdict, the net flux, the land's rain and
each band's sign hold. The globe's absorbed sunlight fails by 0.07 W/m², each band's size fails, the tropical bands
moving less and the bands north of 30° N more than predicted, and the land's surface fails in sign, since one
coefficient stood for land that cooled where it brightened and warmed where it holds snow.

**Limits.** One realization beside one twin at T21 on ten levels, with the sea and its ice held, so the sea's answer
to 0.3 W/m² more net flux is held out. The map is the model's own broadband field in both bands, which leaves the
bands' difference unread, and it is the field ExoPlaSim ships for code 174, whose origin this work left unread. The
clear sky's reflected sunlight and the cloud's shortwave effect are sample values, and the split is a single-layer
model's reading of two all-sky fluxes. The run took 34.7 minutes on 4 processes beside other sessions' work, against
about 26 approved, and 6.9 GB.

**What follows for the Earth control** [int; prop]. By the criterion fixed beforehand the control moves little under
the model's own map, and by the rule set for the probe it keeps its uniform land and the open decision of
land_albedo.md closes. Under that verdict the bands move: the land's absorbed sunlight changes by 3.7 to 7.4 W/m² in
each band from 60° S to 90° N, with opposite signs, the northern tropics' land cools by 0.67 K and dries, and the
southern land takes 11% more rain. Whether a control whose global marks hold while its land's bands move by this much
counts as closed is the author's decision. Those changes would enter a gate that reads the control by latitude or by
land region, and measured albedo in two bands would then follow as land_albedo.md sizes it: 1 to 2 days with a reader,
a download whose terms are reviewed first, and this run again (about 26 minutes on 4 processes, 6.9 GB). For the Open
Moon the probe gives one size: under a map of bright dry land and dark wet land the cloud offset a third to a half of
the ground's change in the tropical bands, which the bracket's uniform runs leave unread [int].

## 31. The design configuration without the cold cloud's factors at the shield's full light, run 6 December and read 10 December 2026

Section 29 left the 7.5 K between `fixed` and `design` undivided among five settings and proposed the run that divides
it. It is made here: the inputs of `design` with the six entries of the cold cloud's factors left out of
`radmod_namelist`, so that the model takes its default of 1 on every level. The run, `nofactors`, stands between the
two earlier ones: the three settings of the study's `design_corrected` (`NDAMPTIME = 1`, the top friction's 546.4 and
2,732 days, `NPBL = 1`) are its one difference from `fixed`, and the factors its one difference from `design`. The
start, the build of 27 patches, the table (rows held fixed, 2552a2e0…95e5, `NLWCEXP = 0`), the sunlight scale of 1.00
and the year-end rule are those of both. The rules were committed alone before the run started (`c382baa`; the
readings in `lab/validation/design_without_factors.json`). The run was made on 6 December and read on 10 December
2026. Lab code and model code are unchanged.

**Integrity** [code; calc]. The folder differs from that of `design` in `radmod_namelist`, by the six lines of the
factors alone, and from that of `fixed` in `plasim_namelist` and `fluxmod_namelist`, by the lines of the three
settings alone; its `radmod_namelist` carries the hash of `fixed`. In each of the ten years the diagnostic output
echoes the three settings, `ZICEWF` and `ZICERF` at 1 on every level, the exponent and the sunlight as written. The
ten segments ended with exit status 0 and finite fields, and no yearly mean of a cell holds snow or sea ice.

**The course** [code; calc]. The table sets the run between the two earlier ones, with the two shares of the surface
as differences of runs: the three settings', this run less `fixed`, and the factors', `design` less this run.

| Year | `fixed`: surface, K; net flux at the top, W/m² | This run: surface, K; net flux, W/m² | `design`: surface, K; net flux, W/m² | The three settings' share of the surface, K | The factors' share, K | This run: rain, mm/day | This run: clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | This run: vapour, kg/m² |
|---|---|---|---|---|---|---|---|---|
| 1 | 300.72; −4.61 | 300.89; −6.56 | 300.24; −11.19 | +0.17 | −0.65 | 2.46 | 242.53; 19.70; −28.57 | 272 |
| 2 | 300.22; −3.81 | 300.29; −5.57 | 298.90; −11.18 | +0.07 | −1.39 | 2.41 | 241.75; 21.08; −29.56 | 254 |
| 3 | 299.80; −3.09 | 299.63; −5.18 | 297.55; −9.34 | −0.17 | −2.08 | 2.36 | 241.15; 21.16; −29.70 | 241 |
| 4 | 299.46; −2.07 | 299.02; −4.38 | 296.43; −7.50 | −0.45 | −2.59 | 2.32 | 240.23; 21.63; −30.16 | 230 |
| 5 | 299.23; −2.00 | 298.57; −3.14 | 295.55; −5.70 | −0.66 | −3.02 | 2.24 | 239.41; 21.97; −29.98 | 221 |
| 6 | 299.03; −1.30 | 298.17; −3.33 | 294.81; −5.01 | −0.86 | −3.35 | 2.22 | 239.36; 21.72; −29.89 | 215 |
| 7 | 298.87; −1.04 | 297.44; −7.38 | 294.09; −5.01 | −1.44 | −3.35 | 2.27 | 241.90; 19.50; −29.03 | 201 |
| 8 | 298.76; −0.91 | 296.32; −8.19 | 293.24; −7.48 | −2.45 | −3.07 | 2.17 | 242.30; 18.90; −28.58 | 179 |
| 9 | 298.66; −0.85 | 295.17; −8.14 | 292.07; −8.25 | −3.49 | −3.10 | 2.10 | 241.26; 18.83; −29.29 | 163 |
| 10 | 298.55; −0.73 | 294.13; −6.90 | 291.06; −5.94 | −4.42 | −3.07 | 2.04 | 239.27; 19.40; −30.44 | 152 |

For six years the run stays within 0.86 K of `fixed`: its surface stands 0.17 K above it in year 1 and 0.86 K below it
in year 6, its net flux rising from −6.56 to −3.33 W/m² as that of `fixed` rises from −4.61 to −1.30 W/m². Between
years 6 and 7 the net flux breaks, from −3.33 to −7.38 W/m², and stays between −8.19 and −6.90 W/m² through year 10
while the surface cools 1.12, 1.15 and 1.03 K a year. The absorbed sunlight moves little across the break (214.32 to
215.01 W/m²), and the outgoing infrared rises from 217.64 to 222.40 W/m² as the surface cools. For 300.31 K the tenth
year implies a scale of 1.07 to 1.10 at feedbacks of 0.80 to 1.7 W/m² per kelvin, a calculation beyond the shield's
light.

**Where the run stands or heads beside 300.31 K** [calc; int]. It stands at 294.13 K in year 10 (294.65 K over years 9
and 10), 6.18 K below 300.31 K, between the 298.55 K of `fixed` and the 291.06 K of `design`, with a net flux of −6.90
W/m² and a cooling of 1.03 K in the last year. The year-end rule asked for a higher scale in every year, by 0.020 to
0.193, and the bound held the scale at 1.00. Its own line is unformed: over years 3 to 10 the net flux falls as the
surface cools, by 0.76 W/m² per kelvin of cooling (correlation +0.71), the sign of an unstable balance. By the rules
the level then stands as the range of the tenth year's temperature plus its net flux over 0.80 to 1.88 W/m² per
kelvin, 285.5 to 290.5 K, 9.8 to 14.8 K below the design temperature; a net flux that grew more negative through three
years of cooling gives that range little support. The table's test was left out by the rules' condition, so whether
the table holds on this state is unread.

**The two shares of the difference between `design` and `fixed`** [calc]. Each row splits `design` less `fixed` into
this run less `fixed` and `design` less this run, beside what the rules predicted from the earlier reading of the
three settings under the earlier table (0.71 to 1.20 K colder, 7.7 to 10.6% less rain):

| Reading | `design` less `fixed` | The three settings: this run less `fixed` | Predicted | The factors: `design` less this run | Predicted |
|---|---|---|---|---|---|
| Surface in year 10, K | −7.49 | −4.42 | −1.20 to −0.71 | −3.07 | −6.78 to −6.30 |
| Surface over land in year 10, K | −8.08 | −4.97 |  | −3.10 |  |
| Surface over sea in year 10, K | −6.56 | −3.53 |  | −3.03 |  |
| Surface over years 9 and 10, K | −7.04 | −3.95 |  | −3.09 |  |
| Rain over years 9 and 10, mm/day | −0.74 | −0.30 | −0.25 to −0.18 | −0.44 | −0.56 to −0.49 |
| Rain over land, mm/day | −0.89 | −0.34 |  | −0.55 |  |
| Rain over sea, mm/day | −0.51 | −0.25 |  | −0.27 |  |
| Evaporation, mm/day | −0.77 | −0.34 |  | −0.43 |  |
| The cloud's longwave effect, W/m² | +11.14 | −3.49 | +0.57 to +2.87 | +14.63 | +8.28 to +10.57 |
| The cloud's shortwave effect, W/m² | −21.77 | −1.85 | −3.29 to −3.14 | −19.92 | −18.63 to −18.48 |
| Absorbed sunlight, W/m² | −22.99 | −2.65 |  | −20.34 |  |
| Outgoing infrared, W/m² | −16.68 | +4.08 |  | −20.76 |  |
| The clear sky's outgoing infrared, W/m² | −5.54 | +0.59 |  | −6.12 |  |
| Net flux at the top, W/m² | −6.31 | −6.73 |  | +0.42 |  |
| Cloud cover | −0.127 | −0.034 |  | −0.093 |  |
| Cloud cover above σ 0.4 | −0.170 | −0.049 |  | −0.121 |  |
| Vapour column, kg/m² | −94.7 | −69.8 |  | −24.9 |  |

In year 10, of the 7.49 K between `design` and `fixed` at the surface: the three settings (this run less `fixed`) 4.42
K, the factors (`design` less this run) 3.07 K, 59% and 41%; over land 4.97 and 3.10 K, over sea 3.53 and 3.03 K. Over
years 9 and 10: the surface 3.95 and 3.09 K of 7.04 K; the rain −0.302 and −0.442 mm/day of −0.744 over the globe (41%
and 59%), −0.336 and −0.551 over land, −0.247 and −0.266 over sea; the cloud's longwave effect −3.49 and +14.63 W/m²
of +11.14, the two shares of opposite sign; its shortwave effect −1.85 and −19.92 W/m² of −21.77. Each share passes
twice the yearly spread. The cloud's two effects together change by −5.34 W/m² under the settings and by −5.29 W/m²
under the factors. By year the settings' share of the surface runs +0.17, +0.07, −0.17, −0.45, −0.66, −0.86, −1.44,
−2.45, −3.49, −4.42 K and the factors' −0.65, −1.39, −2.08, −2.59, −3.02, −3.35, −3.35, −3.07, −3.10, −3.07 K. The two
shares differ in their course. The factors' share of the surface grows through six years, to −3.35 K, and then holds
between −3.35 and −3.07 K, with +14.6 W/m² of the cloud's longwave effect and −19.9 W/m² of its shortwave effect over
years 9 and 10; under the earlier table the factors' own reading was 2.9 to 3.6 K. The settings' share stays within
0.86 K through year 6 and then grows by 0.58, 1.01, 1.04 and 0.93 K a year. Their share of the net flux at the top
runs −1.9, −1.8, −2.1, −2.3, −1.1, −2.0, −6.3, −7.3, −7.3, −6.2 W/m² by year, and their share of the cloud's longwave
effect falls from −0.64 W/m² in year 6 to −2.97 W/m² in year 7. `design` holds the same three settings and breaks a
year later, between its years 7 and 8, so the factors' share in years 7 to 10 is a difference of two runs past their
breaks.

**Whether the three settings alone keep the configuration near the baseline** [calc; int]. For six years they do: the
run stands 0.86 K below `fixed` in year 6, inside the 0.71 to 1.20 K of the earlier reading. From year 7 they carry it
away: 1.44, 2.45, 3.49 and 4.42 K below `fixed` in years 7 to 10, beyond the 3 K of the rules' grading in the tenth
year and growing by about 1 K a year, with 2.07 mm/day of rain over years 9 and 10 against a predicted 2.12 to 2.19.
The own line is unformed, so the grading is stated for the tenth year alone.

**Years 9 and 10 of the three runs** [calc].

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| The held state: the confirming run's 5 and 6, at 0.9925 under the table in force | 300.24; 298.67; 302.75 | −0.21; 212.25; 212.46 | 236.56; 24.10; −30.61 | 0.488; 0.420 | 264.0 | 2.37; 2.62; 1.96 | 2.37; 1.80; 3.28 |
| `fixed`, 9 and 10, at 1.00 | 298.61; 296.73; 301.61 | −0.79; 216.29; 217.07 | 239.68; 22.60; −28.02 | 0.474; 0.423 | 227.5 | 2.37; 2.59; 2.02 | 2.36; 1.81; 3.25 |
| This run, 9 and 10, at 1.00 | 294.65; 292.27; 298.48 | −7.52; 213.63; 221.15 | 240.26; 19.11; −29.87 | 0.440; 0.374 | 157.7 | 2.07; 2.25; 1.77 | 2.02; 1.46; 2.92 |
| `design`, 9 and 10, at 1.00 | 291.57; 289.13; 295.48 | −7.10; 193.30; 200.39 | 234.14; 33.75; −49.79 | 0.347; 0.253 | 132.8 | 1.62; 1.70; 1.50 | 1.59; 1.18; 2.26 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

Every reading of the list differs from `fixed` by more than twice the yearly spread. Beside `fixed` the run is 3.95 K
colder at the surface (4.46 K over land, 3.14 K over sea) and 8.4, 8.0 and 6.8 K colder at σ 0.211, 0.317 and 0.437;
it holds 158 kg/m² of vapour against 228, sends 4.08 W/m² more infrared to space while colder, and absorbs 2.65 W/m²
less sunlight. Its cover is 0.440 against 0.474, with 0.222 against 0.251 at σ 0.119 and more cover than `fixed` on
each level from σ 0.768 to 0.924. The factors then take the cover at σ 0.119 from 0.222 to 0.064 and leave the levels
below it within 0.013 of this run. By band the rain of years 9 and 10 falls beside `fixed` between 60° S and the
equator (0.58 against 1.05 and 3.35 against 4.17 mm/day) and rises between 30° N and 60° N (1.39 against 1.13).

| Level, σ | Cloud cover: `fixed`; this run; `design` | The three settings' share; the factors' share | Temperature, K: `fixed`; this run; `design` |
|---|---|---|---|
| 0.038 | 0.017; 0.012; 0.015 | −0.005; +0.002 | 163.9; 157.3; 160.5 |
| 0.119 | 0.251; 0.222; 0.064 | −0.029; −0.157 | 188.2; 180.9; 182.5 |
| 0.211 | 0.177; 0.169; 0.157 | −0.008; −0.012 | 216.4; 207.9; 204.8 |
| 0.317 | 0.059; 0.060; 0.072 | +0.001; +0.012 | 240.4; 232.4; 228.2 |
| 0.437 | 0.016; 0.020; 0.025 | +0.004; +0.006 | 259.0; 252.2; 248.1 |
| 0.567 | 0.002; 0.004; 0.005 | +0.002; +0.002 | 272.1; 266.3; 262.9 |
| 0.686 | 0.002; 0.003; 0.003 | +0.001; 0.000 | 280.0; 275.1; 272.2 |
| 0.768 | 0.013; 0.029; 0.024 | +0.017; −0.005 | 284.6; 280.0; 277.3 |
| 0.818 | 0.028; 0.044; 0.040 | +0.017; −0.005 | 287.4; 283.1; 280.4 |
| 0.855 | 0.028; 0.037; 0.033 | +0.009; −0.004 | 289.6; 285.4; 282.8 |
| 0.889 | 0.022; 0.032; 0.030 | +0.010; −0.003 | 291.5; 287.4; 284.9 |
| 0.924 | 0.020; 0.032; 0.037 | +0.011; +0.006 | 293.3; 289.3; 286.7 |
| 0.954 | 0.011; 0.007; 0.011 | −0.004; +0.005 | 294.8; 290.9; 288.3 |
| 0.977 | 0.005; 0.002; 0.003 | −0.003; +0.001 | 296.1; 292.2; 289.5 |
| 0.994 | 0.004; 0.008; 0.017 | +0.004; +0.008 | 296.7; 292.7; 289.9 |

**The table's test** [calc]. By the rules the table's test is made where the last year stands within 3 K of the tenth
year of `fixed` (298.553 K), at or above 295.553 K. Year 10 stands at 294.135 K, 4.42 K below, so the test is left
out: no rerun with snapshots and no reference pass were made. The table's standing on this run's state is unread. The
same rows left 0.09 and 0.29 W/m² at the top of the end state of `fixed` and −0.34 and −0.08 W/m² at the top of that
of `design`, with up to 6.9 W/m² in a layer there; this run's state lies between the two at the surface, and its
southern drying stands in the end state of `design` as well.

**The predictions** [calc; int]. Of 14 predictions 3 hold: the scale stays at 1.00 and the run ends below the band;
the first year comes as predicted, −6.56 W/m² and 300.89 K against −7.39 W/m² and 300.87 K; and the rain is lower than
in `fixed` over land and over sea alike. The other 11 fail: the tenth year stands 4.42 K below `fixed` against 0.71 to
1.20 K; the level's range is 285.5 to 290.5 K against 297.1 to 297.5 K; over years 9 and 10 the surface is 294.65 K
against 297.4 to 297.9 K, the rain 2.07 against 2.12 to 2.19 mm/day, the cloud's longwave effect 19.1 against 23.2 to
25.5 W/m² and its shortwave effect −29.9 against −31.3 to −31.2 W/m²; the absorbed sunlight, the outgoing infrared and
the cover fail with them, as do the eight predicted shares of the table above and the prediction that the table's test
would be made. The earlier reading of the three settings carries over for six years: the first year comes as predicted
and year 6 stands 0.86 K below `fixed`. The break between years 6 and 7 ends that, and by year 10 the settings' share
of the surface is 3.7 to 6.2 times the predicted one. The factors' share then comes out at 3.07 K where `design` less
the predicted run gave 6.30 to 6.78 K, and stands at the size of the factors' own earlier reading. Section 29 read the
distance of `design` from the predicted sum of the two readings, 2.2 to 3.4 K over years 9 and 10, as the factors'
reading failing to carry over to this table; by this run that distance lies with the three settings, whose share
exceeds its prediction by 2.8 to 3.2 K over those years.

**The break between years 6 and 7** [calc; int]. This reading lies beyond the rules: it was made on 10 December 2026,
after the run's output was opened, from the stored yearly reductions alone and without a model run. The net flux is
the sum of four terms, the clear sky's absorbed sunlight plus the cloud's shortwave effect less the clear sky's
outgoing infrared plus the cloud's longwave effect:

| Year | Net flux at the top, W/m² | Clear-sky absorbed sunlight; cloud's shortwave effect, W/m² | Clear-sky outgoing infrared; cloud's longwave effect, W/m² | 90° S to 60° S: relative humidity at σ 0.317; 0.437; 0.567 | 60° S to 30° S: the same | Vapour, kg/m²: 90° S to 60° S; 60° N to 90° N | Rain, mm/day: 30° S to 0°; 30° N to 60° N | σ 0.317: temperature, K; share of the area colder than `TICEOPT` by the yearly mean | Cover at σ 0.317 between 90° S and 60° S |
|---|---|---|---|---|---|---|---|---|---|
| 1 | −6.56 | 244.84; −28.57 | 242.53; 19.70 | 0.37; 0.42; 0.51 | 0.34; 0.44; 0.56 | 247; 251 | 4.24; 1.14 | 243.77; 0.00 | 0.013 |
| 2 | −5.57 | 244.66; −29.56 | 241.75; 21.08 | 0.36; 0.41; 0.49 | 0.33; 0.43; 0.54 | 230; 233 | 4.11; 1.22 | 242.09; 0.00 | 0.014 |
| 3 | −5.18 | 244.51; −29.70 | 241.15; 21.16 | 0.39; 0.44; 0.50 | 0.33; 0.44; 0.55 | 220; 219 | 3.98; 1.20 | 240.80; 0.01 | 0.023 |
| 4 | −4.38 | 244.38; −30.16 | 240.23; 21.63 | 0.43; 0.46; 0.50 | 0.32; 0.43; 0.55 | 210; 206 | 3.47; 1.47 | 239.64; 0.04 | 0.033 |
| 5 | −3.14 | 244.29; −29.98 | 239.41; 21.97 | 0.40; 0.42; 0.46 | 0.27; 0.39; 0.51 | 195; 206 | 3.22; 1.64 | 238.75; 0.07 | 0.025 |
| 6 | −3.33 | 244.21; −29.89 | 239.36; 21.72 | 0.29; 0.30; 0.42 | 0.20; 0.32; 0.47 | 179; 209 | 3.05; 1.71 | 238.10; 0.10 | 0.009 |
| 7 | −7.38 | 244.04; −29.03 | 241.90; 19.50 | 0.11; 0.09; 0.18 | 0.11; 0.17; 0.32 | 150; 203 | 2.98; 2.01 | 237.08; 0.17 | 0.000 |
| 8 | −8.19 | 243.79; −28.58 | 242.30; 18.90 | 0.16; 0.08; 0.12 | 0.14; 0.15; 0.24 | 123; 191 | 3.17; 1.93 | 235.35; 0.37 | 0.000 |
| 9 | −8.14 | 243.58; −29.29 | 241.26; 18.83 | 0.18; 0.09; 0.14 | 0.15; 0.15; 0.25 | 117; 171 | 3.38; 1.52 | 233.36; 0.75 | 0.000 |
| 10 | −6.90 | 243.41; −30.44 | 239.27; 19.40 | 0.22; 0.12; 0.17 | 0.16; 0.17; 0.28 | 117; 148 | 3.32; 1.25 | 231.44; 1.00 | 0.001 |

**By term and by band.** Between years 6 and 7 the net flux at the top falls by 4.06 W/m² while the surface cools 0.73
K. By term: the clear sky sends 2.54 W/m² more infrared to space, the cloud's longwave effect falls by 2.21 W/m², its
shortwave effect returns 0.86 W/m² and the clear sky absorbs 0.17 W/m² less sunlight: 4.75 W/m² of longwave against
0.70 W/m² of shortwave. Over land the four read 2.90, −2.01, 0.99 and −0.23 W/m², over sea 1.96, −2.53, 0.66 and −0.06
W/m². In `fixed` no year's net flux changes by more than 1.01 W/m² from the year before after year 3. The break lies
south of the equator. The net flux falls by 15.1 W/m² between 90° S and 60° S, where the clear sky sends 12.8 W/m²
more to space, by 7.3 W/m² between 60° S and 30° S (7.2 W/m² more from the clear sky) and by 4.3 W/m² between 30° S
and the equator, against 1.1, 1.4 and 1.2 W/m² in the three northern bands; weighted by area the three southern bands
hold 3.44 of the 4.06 W/m². By sixth of a year the global net flux of year 6 ends at 0.71 W/m² beside year 5's 1.01,
and the six sixths of year 7 stand 1.8, 3.5, 5.1, 5.6, 4.4, 3.9 W/m² below those of year 6: the break sets in during
the first third of year 7 and holds from there.

**In the column.** The middle troposphere of the south dries. Between 90° S and 60° S the relative humidity at σ
0.317, 0.437 and 0.567 falls from 0.40, 0.42 and 0.46 in year 5 to 0.11, 0.09 and 0.18 in year 7, and between 60° S
and 30° S from 0.27, 0.39 and 0.51 to 0.11, 0.17 and 0.32; in years 8 to 10 the southern polar value at σ 0.437 stays
at 0.08 to 0.12. The southern polar band's vapour column falls from 195 to 150 kg/m² across the two years where the
northern polar band's reads 206 and 203 kg/m², its cover at σ 0.211 falls from 0.113 to 0.014 and its cover above σ
0.4 from 0.323 to 0.234. The drying begins at the southern pole in year 6 (0.30 at σ 0.437). At the same time the
north moistens: between 30° N and 60° N the rain rises from 1.47 mm/day in year 4 to 2.01 in year 7 and the relative
humidity at σ 0.317 from 0.33 to 0.49 in year 6, while the rain between 30° S and the equator falls from 4.24 mm/day
in year 1 to 2.98 in year 7. `design`, which holds the same three settings, shows the same event a year later and
smaller in the global mean: between its years 7 and 8 its net flux falls by 2.48 W/m², by 7.1 W/m² between 90° S and
60° S with 7.2 W/m² more from the clear sky, and the relative humidity at σ 0.437 there falls from 0.46 in year 5 to
0.12 in year 8; its level at σ 0.317 lay wholly below the threshold from year 7. In `fixed` the same humidity stays
between 0.44 and 0.48 through the ten years.

**The ice optics' threshold, ice and snow.** The level at σ 0.317 crosses `TICEOPT`, 235.15 K, gradually: its global
mean reads 238.10 K in year 6 and 237.08 K in year 7, and the share of its area in cells whose yearly mean is colder
than the threshold runs 0.00, 0.00, 0.01, 0.04, 0.07, 0.10, 0.17, 0.37, 0.75, 1.00 through the ten years, the share of
its cover in those cells 0.00, 0.00, 0.04, 0.09, 0.15, 0.21, 0.32, 0.49, 0.75, 1.00. No step stands at year 7. In the
southern polar band, where the break is largest, the level's cover is 0.009 in year 6 and 0.000 from year 7 on, with
9% and 14% of the band colder than the threshold in the two years: the cloud of that level had gone from the band
before the level crossed. At σ 0.437 no cell's yearly mean lies below the threshold in any year (the global mean reads
251.35 K in year 10), and from σ 0.211 up every cell lies below it in every year. No yearly mean of a cell holds sea
ice or snow in any of the ten years, and the coldest surface of any output reads 279.6 K, in year 10.

**What the break is, and what the stored means settle** [int]. The break is a drying of the middle troposphere south
of 30° S, which raises the clear sky's outgoing infrared and thins the upper cloud there. It stands in both runs that
hold the three settings and is absent from `fixed`, so it belongs to the corrected damping, the nonlocal boundary
layer or the two together on this state. By the yearly means no level's crossing of the ice optics' threshold marks
it, and no ice or snow formed. The stored means settle the terms of the net flux by year, by region and by band, the
levels' temperature, humidity and cover by band, the year of the break and, for the global surface temperature and net
flux, the sixth of the year, the absence of sea ice and snow, and the years over which a level's yearly means pass the
threshold. They leave the rest open: the reductions hold no wind and no vertical motion, so whether the overturning
moved northward, as the rain's shift and the southern drying suggest, is unread; each run's raw output on the compute
machine holds the vorticity and the divergence by record (codes 138 and 155), from which both follow. The model
applies the threshold to each column at each radiation step, where a cell's yearly mean places it on one side for the
whole year, so a part of the ice optics in setting the drying off is neither shown nor excluded. Which of the three
settings the event belongs to is unread, since they change together. Whether the dry state lasts beyond year 10 is
unread: the southern polar cover above σ 0.4 returns from 0.234 to 0.324 by year 10 while the humidity at σ 0.437
stays near 0.09.

**Limits.** One realization of the run, ten model years from one start; the yardstick is `base`'s spread under another
table. The run ended still cooling by 1.0 K a year with a net flux of −6.9 W/m² and an unformed line of the wrong
sign, so its level is a range from feedbacks borrowed from other runs, and the shares of year 10 are shares of an
adjustment in which the settings' share is still growing. A share is the effect of one group of settings with the
other group in one state: the factors' share is read with the three settings in force, and what the factors do on the
baseline configuration at full light under this table is unread. The three settings change together between `fixed`
and this run; no part of their share or of the break is assigned to the damping or to the boundary layer. The table's
test was left out by the rules' condition, so the table's standing on this run's state is unread; on the end state of
`design` the same rows left up to 6.9 W/m² in a layer. The reading of the break was made after the output was opened
and uses yearly means; the reductions hold no wind and no vertical motion. The clear-sky codes hold one step in 143
(C29), the humidity is a held field (A10) and the relative humidity is reckoned over liquid at every temperature
(B20).

**What follows for the Open Moon's design run** [int; prop]. The drop of section 29 has two parts of unlike kind. The
factors cool the configuration by 3.1 K at full light under the fitted table, a share that settled by year 6 and
matches their effect under the earlier table. The three settings cool it by 0.9 K for six years, as their earlier
reading gave, and by about 1 K a year more once the southern middle troposphere dries. Under the earlier table at a
scale of 0.938 the same settings ran thirty years and ended 0.71 K below `base`, with a net flux that formed no line
on the temperature there either (correlation 0.06 over years 3 to 30, `lab/validation/open_moon_corrected.json`); that
run's bands are unread here. By year 10 the larger part of the design configuration's distance below `fixed` belongs
to the settings' event, and it is the part still growing. Whether the settings of 30 November stand in the design run
at full light under the fitted table is therefore a decision for the author, beside the two that sections 27 and 29
left open: which design quantity moves, and the fit of the cold cloud's factors. Further cold-cloud runs of the GCM
are paused, and no run is proposed as the next step; each run named here waits on the author's word. Three runs would
each settle a part:

- The two settings apart at full light under this table, the corrected damping alone and the nonlocal boundary layer
  alone: two runs of ten model years, each about 30 minutes on 4 processes and 2.7 GB. They would settle which setting
  the southern drying belongs to, for the decision whether the settings of 30 November stand in the design run.
- The factors on the baseline configuration at full light, the fourth corner beside the three runs: ten model years,
  about 30 minutes on 4 processes and 2.7 GB. It would settle whether the factors' 3.1 K holds without the three
  settings.
- A continuation of this run beyond year 10, about 3 minutes a model year: it would show whether the southern drying
  lasts and where the run settles.

One reading takes no run. The raw output of years 5 to 8 of this run, stored on the compute machine, holds the
vorticity and the divergence by record, from which the winds and the vertical motion follow. Reading the zonal-mean
overturning and the meridional transport of vapour from it takes a reading script and minutes of one process, with no
model run and no further disk. It would settle whether the break is a northward shift of the overturning, for the lab
decision whether the corrected damping and the nonlocal boundary layer stand in the design run at full light; it too
waits on the author's word.

## 32. Overturning circulation, jets and meridional vapour transport across the year-7 southern drying, 10 December 2026

Section 31 placed the year-7 net-flux break of `nofactors` in a mid-tropospheric drying south of 30° S that repeats a
year later in `design`, stays absent from `fixed`, and leaves Open Decision #1 open: whether the three settings of 30
November 2026 (`NDAMPTIME = 1`, `TFRC = 546.4` and `2,732` days, `NPBL = 1`) stay in the Open Moon design configuration
at full shield light (sunlight scale `1.00`, `1,236.12 W/m²`) under the fitted longwave table (`NLWCEXP = 0`). The
reading proposed at the close of section 31 is made here from stored raw `MOST` outputs alone, with zero model runs and
unchanged lab and model code. Before any script read physical wind, vorticity, divergence, vertical velocity,
overturning, or band-humidity values, the inputs, SHA-256 hashes, integrity checks, diagnostics, and decision criteria
were committed alone in `lab/validation/nofactors_circulation_rules.json` (`d048156`; full readings and tables in
`lab/validation/nofactors_circulation.json`). The primary reading covers years 5 to 8 of `nofactors`, years 5 to 8 of
`fixed`, and years 5 to 9 of `design` (13 files), paired with a 30-year southern-hemisphere check on `design_corrected`
(years 1 to 30) and `base` (years 26 to 30) under the earlier longwave table at sunlight scale `0.938` (35 files).

**Integrity** [code; calc]. Every one of the 48 `MOST` files matches its pre-registered SHA-256 hash, holds 120
143-step records on the T21 15-level grid (`32 × 64`), and synthesizes to finite fields. Horizontal winds `(u, v)`
synthesized in double precision from spectral vorticity (code 138) and divergence (code 155) pass exact
Gaussian-quadrature round-trip inversion within `1.9e-14` to `4.5e-14` relative root-mean-square error across all 13
primary years, match ExoPlaSim's `pyburn` and `pyfft` transform on `nofactors` year 5 within `5.75e-6 m/s` in `u` and
`7.61e-6 m/s` in `v` (after one post-rules one-line fix in `read_circulation.py` changing `['ua', 'va']` to `['ta',
'ua', 'va']` to avoid an `UnboundLocalError` inside `pyburn.py` line 2155, applied before any physical output was
printed), and reproduce the stored `reduce_year.py` scalar means within `1e-4` in every quantity's unit. Global-mean
divergence stays at or below `9.8e-21 s⁻¹` across all 48 years with zero `n = 0` spectral mode. The raw mass-weighted
meridional streamfunction `Ψ_raw(φ, σ)` closes at the ground within `0.22%` to `0.76%` of peak overturning across the
13 primary years (`0.93%` across the 35 earlier-table files), well inside the `5%` bound; vertical mass flux implied by
`Ψ_bal` correlates above `0.99` (`0.9907` to `0.9951`) with independently computed `[p_s σ̇]` on 12 of 13 primary years
and narrowly misses `0.99` on `design` year 5 (`0.9882`) where second-order finite differences across 32 Gaussian rows
smooth sharp meridional gradients beside spectral divergence. Defect `A10` holds across all 13 primary years: record-0
column vapour stands at `0.021` to `0.023` of records 1 to 119, `year_files.interval_means` halves cell-by-record RMS
error against precipitable water (code 230) from `7.2–12.0` to `3.7–6.1 kg/m²` with global mean bias within `0.02
kg/m²` (`< 0.01%`), and the four-term vapour flux decomposition closes within `1e-14` relative error.

**Overturning, jets and eddy activity** [code; calc]. The table sets annual overturning peaks, ascending-branch
position `φ_{Ψ=0}` (mid-tropospheric `σ_half = 0.374–0.738`), hemispheric westerly jet maxima, global superrotation
index `S = M_rel / M_Ω` (with equatorial rotation speed `Ωa = 4.62 m/s`), zonal-mean and southern transient eddy
kinetic energy (`ZKE`, `SH TEKE`), and southern mid-tropospheric `ω` (`Pa/s`, positive downward) beside `90° S–60° S`
relative humidity at `σ 0.437`.

| Run, year | `Ψ_NH`; `Ψ_SH` peak (`10⁹ kg/s`) | `φ_{Ψ=0}` mid (`°`) | NH jet; SH jet (`m/s` at lat) | `S`; `ZKE`; `SH TEKE` (`J/kg`) | `ω` at `σ 0.437`: `90° S–60° S`; `60° S–30° S` (`10⁻³ Pa/s`) | `ω` at `σ 0.567`: `90° S–60° S`; `60° S–30° S` (`10⁻³ Pa/s`) | `RH` at `σ 0.437`, `90° S–60° S` |
|---|---|---|---|---|---|---|---|
| `fixed`, y5 | +41.5; −51.8 | +0.40 | 17.05 (+63.7°); 19.33 (−63.7°) | 1.26; 29.4; 2.9 | +8.18; +4.40 | +5.02; +1.86 | 0.466 |
| `fixed`, y6 | +43.7; −51.7 | +0.10 | 17.25 (+63.7°); 18.96 (−63.7°) | 1.28; 29.6; 2.9 | +8.21; +4.45 | +4.92; +2.00 | 0.459 |
| `fixed`, y7 | +43.8; −50.8 | +0.14 | 17.67 (+63.7°); 18.91 (−63.7°) | 1.29; 30.0; 2.9 | +8.51; +4.26 | +4.98; +1.87 | 0.453 |
| `fixed`, y8 | +45.5; −50.3 | +0.01 | 17.80 (+63.7°); 18.82 (−63.7°) | 1.30; 30.7; 2.9 | +8.36; +4.26 | +5.12; +1.83 | 0.456 |
| `nofactors`, y5 | +56.8; −82.9 | +10.39 | 16.38 (+58.1°); 19.29 (−69.2°) | 1.22; 23.4; 4.2 | +4.99; +6.20 | +6.13; +2.29 | 0.415 |
| `nofactors`, y6 | +50.1; −115.6 | +10.95 | 12.75 (+52.6°); 20.80 (−69.2°) | 1.24; 23.3; 5.6 | +6.07; +6.26 | +6.18; +2.89 | 0.299 |
| `nofactors`, y7 | +44.2; −153.2 | +15.50 | 8.31 (+2.8°); 16.66 (−63.7°) | 1.15; 17.2; 8.4 | +2.57; +6.56 | +5.98; +4.18 | 0.088 |
| `nofactors`, y8 | +43.6; −126.4 | +10.17 | 6.36 (+2.8°); 12.95 (−58.1°) | 0.84; 9.5; 8.3 | +0.05; +8.35 | +4.00; +3.64 | 0.080 |
| `design`, y5 | +29.6; −60.3 | +6.08 | 16.09 (+63.7°); 17.89 (−63.7°) | 1.23; 22.9; 3.1 | +4.71; +5.32 | +5.37; +2.46 | 0.458 |
| `design`, y6 | +34.2; −76.3 | +6.74 | 13.03 (+58.1°); 20.09 (−69.2°) | 1.24; 22.8; 3.2 | +6.53; +5.00 | +5.90; +2.64 | 0.394 |
| `design`, y7 | +31.4; −90.0 | +6.09 | 11.65 (+58.1°); 19.72 (−69.2°) | 1.23; 21.5; 3.8 | +8.19; +4.29 | +5.76; +3.15 | 0.266 |
| `design`, y8 | +29.4; −82.2 | +8.68 | 7.63 (+2.8°); 15.90 (−63.7°) | 1.10; 15.5; 5.7 | +3.58; +5.56 | +5.17; +3.68 | 0.123 |
| `design`, y9 | +38.1; −50.6 | +4.95 | 5.58 (+2.8°); 11.62 (−63.7°) | 0.84; 8.4; 4.9 | +4.55; +5.36 | +2.67; +3.74 | 0.105 |

Over years 5 to 8, `fixed` holds a symmetric, superrotating slow-rotator circulation: two nearly matched planetary-scale
Hadley cells (`+41.5` to `+45.5` against `−50.3` to `−51.8 × 10⁹ kg/s`, extending poleward to `±75°` with zero Ferrel
reversal) ascend at the equator (`φ_{Ψ=0} = +0.01°` to `+0.40°`), flanked by symmetric high-latitude westerly jets
(`17.05–17.80 m/s` at `+63.7° N` and `18.82–19.33 m/s` at `−63.7° S`), steady equatorial upper-level superrotation
(`+11.5` to `+12.4 m/s` at `σ 0.119–0.211`, `S = 1.26–1.30`, `ZKE = 29.4–30.7 J/kg`), and weak transient eddies
(`TEKE = 2.6–2.7 J/kg`). By contrast, `nofactors` stands already shifted northward in year 5 (`φ_{Ψ=0} = +10.39° N`,
tropical rain centroid `+3.23° N` against `−0.49° S` in `fixed`, `|Ψ_SH| = 82.9 × 10⁹ kg/s`, global `TEKE = 6.3 J/kg`,
and negative northern transient eddy momentum flux `−5.67 m²/s²` at `σ 0.211` decelerating the northern jet). Across
years 6 and 7 the circulation undergoes a full structural breakdown: the cross-equatorial southern cell triples relative
to `fixed` to `−153.2 × 10⁹ kg/s` at `σ_half = 0.260` (`−125.7 × 10⁹ kg/s` directly over the equator at `−2.8° S`,
paired with a counter-rotating low-level cell below `σ 0.77` peaking at `+32.9` to `+38.7 × 10⁹ kg/s`), `φ_{Ψ=0}` jumps
to `+15.50° N` (`+22.20° N` in sixth 2 of year 7), the northern high-latitude westerly jet collapses completely (zonal
wind at `+63.7° N, σ 0.211` falling from `+16.04 m/s` in year 5 to `+3.41 m/s` in year 7 and `+0.84 m/s` in year 8,
leaving the northern maximum at `+2.8° N`), global superrotation drops from `1.24` to `0.84` as `ZKE` falls `60%` (`23.4`
to `9.5 J/kg`), and southern-hemisphere `TEKE` doubles (`4.2` to `8.4 J/kg`).

The sub-annual sixths resolve why polar and midlatitude `ω` move in opposite directions across the break. In `nofactors`
year 6, `90° S–60° S` subsidence at `σ 0.437` ramps up from `+4.60 × 10⁻³ Pa/s` (sixth 1) to `+8.47 × 10⁻³ Pa/s`
(sixth 6), driving `90° S–60° S` relative humidity down from `0.395` to `0.175` before year 7 starts; once the polar
middle troposphere dries in year 7 (`RH = 0.058–0.095`), the southern cell's poleward edge contracts equatorward from
`−76.4°` (year 6) to `−72.8°` (year 7) and `−69.0°` (year 8), and a shallow reverse polar cell grows over the
south pole (`ω` at `90° S–60° S, σ 0.437` falling to `+0.05 × 10⁻³ Pa/s` in year 8 and flipping to `−4.11 × 10⁻³ Pa/s`
in sixth 2) while subsidence across `60° S–30° S` intensifies to `+8.35 × 10⁻³ Pa/s` at `σ 0.437` and `+4.18 × 10⁻³
Pa/s` at `σ 0.567` (nearly double `fixed`). `design` repeats every element of that dynamical sequence one year later:
`90° S–60° S` subsidence peaks in year 7 sixth 5 (`+9.65 × 10⁻³ Pa/s`) alongside peak `|Ψ_SH|` (`90.0 × 10⁹ kg/s`),
followed in year 8 by `φ_{Ψ=0}` peaking at `+8.68° N` (`+14.65° N` in sixth 3), complete collapse of the northern
high-latitude westerly jet (`11.65 m/s` at `+58.1° N` in year 7 to `3.06 m/s` at `+63.7° N` in year 9), superrotation
falling from `1.23` to `0.84` (`ZKE` from `21.5` to `8.4 J/kg`), southern `TEKE` jumping from `3.8` to `5.7 J/kg`,
`90° S–60° S` `ω` dropping (`+8.19` to `+3.58 × 10⁻³ Pa/s`), and `60° S–30° S` subsidence intensifying (`+4.29` to
`+5.56 × 10⁻³ Pa/s`).

**Meridional vapour transport and the southern moisture budget** [calc]. On the 118 `A10`-aligned intervals per year,
column-integrated northward vapour transport `F_q(φ)` splits into mean meridional circulation (`MMC`), stationary
eddies, transient zonal eddies, and zonal-mean transient covariance, while `-F_q(φ_edge) / A_cap` gives the
Gauss-theorem moisture flux convergence (`MFC`, `mm/day`) into the `90° S–30° S` Gaussian cap (`φ_edge = −27.70°`).

| Run, year | `F_q(30° S)`: total; MMC; eddy (`10⁸ kg/s`) | `F_q(0°)`: total; MMC; transient eddy (`10⁸ kg/s`) | `F_q(30° N)`: total; MMC; eddy (`10⁸ kg/s`) | `90° S–30° S` `MFC`: total; MMC; eddy (`mm/day`) | `90° S–30° S` `P − E + dQ/dt` (`mm/day`) |
|---|---|---|---|---|---|
| `fixed`, y5–8 mean | +1.18; +1.18; −0.00 | −0.05; +0.09; −0.11 | −1.10; −1.36; +0.26 | −1.01; −0.96; −0.05 | −0.61 |
| `nofactors`, y5 | +1.05; +0.90; +0.15 | +0.78; +0.06; +0.76 | −0.63; −1.47; +0.84 | −0.96; −0.75; −0.20 | −0.72 |
| `nofactors`, y6 | +1.13; +1.00; +0.14 | +0.92; +0.06; +0.99 | −0.54; −1.62; +1.09 | −1.03; −0.81; −0.21 | −0.74 |
| `nofactors`, y7 | +1.30; +1.04; +0.25 | +1.23; +0.14; +1.31 | −0.26; −1.17; +0.90 | −1.17; −0.82; −0.35 | −0.80 |
| `nofactors`, y8 | +1.15; +0.73; +0.42 | +0.93; −0.10; +1.11 | −0.24; −1.27; +1.03 | −1.03; −0.51; −0.51 | −0.70 |
| `design`, y5 | +0.87; +0.86; +0.01 | +0.53; +0.06; +0.49 | −0.65; −1.21; +0.55 | −0.77; −0.70; −0.07 | −0.59 |
| `design`, y6 | +0.85; +0.78; +0.08 | +0.55; +0.03; +0.60 | −0.59; −1.17; +0.58 | −0.77; −0.63; −0.15 | −0.57 |
| `design`, y7 | +0.89; +0.79; +0.10 | +0.41; −0.18; +0.69 | −0.47; −0.96; +0.49 | −0.78; −0.62; −0.17 | −0.55 |
| `design`, y8 | +0.98; +0.71; +0.27 | +0.56; −0.20; +0.86 | −0.37; −0.83; +0.47 | −0.87; −0.52; −0.35 | −0.59 |
| `design`, y9 | +0.87; +0.64; +0.22 | +0.42; −0.21; +0.72 | −0.31; −0.90; +0.59 | −0.76; −0.49; −0.27 | −0.53 |

In `fixed`, meridional vapour transport stays hemispherically balanced (`F_q(0°) = −0.05 × 10⁸ kg/s`) and
mean-circulation driven (`90° S–30° S` eddy export `−0.05 mm/day`, `5%` of total divergence). Under the three settings
in `nofactors`, transient zonal eddies drive large northward cross-equatorial vapour export that already stands at
`+0.76 × 10⁸ kg/s` in year 5 and surges to `+1.31 × 10⁸ kg/s` in year 7 (total `F_q(0°) = +1.23 × 10⁸ kg/s`), while
eddy moisture export out of `90° S–30° S` more than doubles from `−0.20 mm/day` (year 5) to `−0.35` (year 7) and
`−0.51 mm/day` (year 8). At the same time, mean-circulation moisture export out of `90° S–30° S` weakens from `−0.81`
(year 6) to `−0.51 mm/day` (year 8) as southern subtropical humidity drops, so total `90° S–30° S` export peaks in year
7 (`−1.17 mm/day`, matching the year-7 drop of `P − E + dQ/dt` to `−0.80 mm/day`, with `dQ/dt = −0.101 mm/day` in
`90° S–30° S` and `−0.154 mm/day` in `90° S–60° S`). `design` follows the same split: eddy moisture export out of
`90° S–30° S` doubles from `−0.17 mm/day` (year 7) to `−0.35 mm/day` (year 8) while mean-circulation export weakens
from `−0.62` to `−0.52 mm/day` and transient-eddy equatorial transport rises to `+0.86 × 10⁸ kg/s`. Across all three
runs, Gauss-theorem cap `MFC` and spectral `−∇·Q` agree within `0.06 mm/day` (`global mean −∇·Q <= 1.6e-15 mm/day`)
while reading `0.18–0.42 mm/day` more negative than `P − E + dQ/dt` in `90° S–30° S` and `0.40–1.26 mm/day` more
negative in both polar caps, quantifying the poleward moisture supply missed by 143-step interval averaging and handled
by spectral hyperdiffusion (`TDISSQ`) and PlaSim's humidity fixer (`miscstep`).

**Thirty years of `design_corrected` under the earlier table** [code; calc; int]. Reading all 30 years of
`design_corrected` (`lab/validation/open_moon_corrected.json`, sunlight scale `0.938`, earlier longwave table) beside
years 26 to 30 of `base` confirms that the same southern-hemisphere drying event occurred there in years 6 to 9 and then
recovered completely:

| `design_corrected` year (beside `base` y26–30) | `90° S–60° S` `RH` at `σ 0.437` | `90° S–60° S` clear-sky OLR (`W/m²`) | `90° S–60° S` vapour (`kg/m²`) | `Ψ_NH`; `|Ψ_SH|` (`10⁹ kg/s`) | `φ_{Ψ=0}` mid (`°`) | `90° S–30° S` `MFC`: total; eddy (`mm/day`) | NH jet; SH jet (`m/s`, beyond rules) |
|---|---|---|---|---|---|---|---|
| y3 | 0.495 | 227.82 | 281.8 | 64.2; 41.5 | +1.46 | −0.82; +0.17 | 21.60; 16.33 |
| y5 | 0.492 | 227.81 | 281.5 | 49.1; 45.6 | +4.51 | −0.89; +0.17 | 18.63; 17.06 |
| y6 | 0.463 | 228.58 | 279.0 | 36.4; 53.0 | +5.10 | −0.98; +0.05 | 17.67; 19.98 |
| y7 | 0.377 | 230.94 | 276.3 | 27.6; 66.1 | +5.76 | −1.08; +0.02 | 15.74; 22.96 |
| y8 | 0.258 | 235.29 | 264.9 | 27.8; 75.1 | +6.64 | −1.16; −0.12 | 13.69; 24.09 |
| y9 | 0.206 | 237.71 | 261.2 | 26.1; 69.5 | +4.88 | −1.05; +0.13 | 13.50; 23.96 |
| y10 | 0.282 | 234.45 | 272.6 | 31.3; 55.5 | +2.49 | −0.93; +0.30 | 16.75; 23.08 |
| y11 | 0.414 | 230.56 | 290.4 | 42.0; 40.3 | +1.92 | −0.80; +0.37 | 20.22; 21.66 |
| y12 | 0.495 | 229.14 | 297.7 | 54.4; 34.7 | +1.75 | −0.85; +0.31 | 22.47; 19.73 |
| y26–30 mean | 0.520 | 231.00 | 333.1 | 28.8; 38.0 | +1.82 | −0.93; +0.36 | 23.23; 28.52 |
| `base` y26–30 mean | 0.553 | 235.15 | 374.8 | 25.3; 30.3 | +2.55 | −1.20; −0.19 | 23.87; 24.87 |

Across years 6 to 9, `90° S–60° S` relative humidity at `σ 0.437` drops from `0.492` (year 5) to `0.206` (year 9;
two-year drop `0.205` across years 6 to 8), `90° S–60° S` clear-sky outgoing infrared jumps `+6.77 W/m²` across years 7
to 9 (`+9.13 W/m²` from year 6), `|Ψ_SH|` swells from `45.6` to `75.1 × 10⁹ kg/s` while `Ψ_NH` drops from `64.2` to
`26.1 × 10⁹ kg/s`, `φ_{Ψ=0}` pushes north to `+6.64° N`, and `90° S–30° S` eddy moisture flux flips from poleward
import (`+0.17 mm/day`) to equatorward export (`−0.12 mm/day`). Between years 10 and 12 every indicator reverses:
relative humidity returns to `0.495` in year 12 and stays `0.442–0.541` through year 30 (`0.520` mean over years 26 to
30 beside `base`'s `0.553 ± 0.008`), `|Ψ_SH|` relaxes to `32.5–38.8 × 10⁹ kg/s`, and `90° S–30° S` eddy transport
returns to poleward import (`+0.23` to `+0.41 mm/day`). That transient excursion explains two earlier findings of
`open_moon_corrected.json`: the lack of a linear global feedback relation over years 3 to 30 (`r = 0.06`, with global
net flux dipping from `+1.84 W/m²` in year 7 to `+0.27 W/m²` in year 9 and `−0.41 W/m²` in year 14) and the larger
cooling below `base` in years 6 to 10 (`−1.20 K`) than in years 26 to 30 (`−0.71 K`). In an extra reading beyond the
pre-registered rules on the stored `open_moon_config/reduced` files (last column above), the northern westerly jet of
`design_corrected` weakens from `21.80 m/s` (year 2) to `13.50 m/s` (year 9) and stays above `13 m/s`, rebuilding to
`22.47 m/s` by year 12; under the cooler fitted table (`nofactors` and `design`), the same excursion crosses the
threshold of complete northern-jet collapse (`< 2 m/s` at `+63.7° N`, `S = 0.84`) and holds dry conditions through
year 10.

**Verdicts against the pre-registered criteria** [calc; int]. Evaluated strictly as written in `d048156`:

- **Criterion 1 (`nofactors` years 5–6 to 7–8): PARTIAL** on the four-part step gate, while recording a full
  structural transition from `fixed` through years 5–6 into years 7–8. Part 1b passes decisively (asymmetry `|Ψ_SH| −
  Ψ_NH` rising `+50.08 × 10⁹ kg/s`, `+65.6%` of pre-break mean cell strength, `11×` `2 s_fixed`). Part 1a misses the
  `+3.0°` y5–6 to y7–8 threshold at `+2.16°` (`> 2 s_fixed = 0.33°`, with a `+4.55°` jump from year 6 to year 7 alone)
  because `nofactors` already stood `+10.5°` north of `fixed` in years 5–6. Part 1c passes at `σ 0.567` in `90° S–30° S`
  (`+21.4%`) and intensifies in `60° S–30° S` at both levels (`+20%` and `+51%`) while reversing in `90° S–60° S`
  (`−4.22 × 10⁻³ Pa/s` at `σ 0.437`) once polar drying triggers cell contraction. Part 1d narrowly misses `−0.15 mm/day`
  on total `90° S–30° S` `MFC` (`−0.108 mm/day`, `2.7×` `2 s_fixed`, `−0.146 mm/day` from year 6 to year 7) while eddy
  moisture export doubles (`−0.225 mm/day`, `+108%`).
- **Criterion 2 (`fixed` steadiness and `design` year-8 replication): PASS on `fixed`, PARTIAL on `design`'s
  window-averaged gate.** `fixed` passes all three sub-checks (`φ_{Ψ=0}` range `0.39° < 2.0°`, `90° S–60° S` `RH`
  `0.453–0.466 >= 0.40`, steady jets, superrotation, and `TEKE`). On the pre-registered y5–7 vs y8–9 window averages,
  `design` matches `nofactors` in sign on `φ_{Ψ=0}` (`+0.51°`), `90° S–30° S` `ω` at `σ 0.567` (`+0.35 × 10⁻³ Pa/s`),
  `90° S–60° S` `ω` drop (`−2.4 × 10⁻³ Pa/s`), and `90° S–30° S` total and eddy `MFC` (`−0.040` and `−0.185 mm/day`),
  while missing on `|Ψ_SH|` asymmetry because `|Ψ_SH|` peaked in year 7 (`90.0`) and relaxed in year 9 (`50.6`); year by
  year, `design` replicates the northern-jet collapse, superrotation breakdown, southern `TEKE` jump, and eddy moisture
  export surge one year later in year 8.
- **Criterion 3 (`design_corrected` years 1–30): PRESENT and reversible.** Both pre-registered drying thresholds pass
  (`90° S–60° S` `RH` dropping to `0.206 < 0.25`, two-year drop `0.205 >= 0.15`, clear-sky OLR jump `+6.77 >= +5 W/m²`),
  followed by full recovery in years 10 to 12.

**Limits.** Stored `MOST` files hold 143-step (`71.5 h`, `1/10` lunar solar day) interval means of spectral vorticity,
divergence, temperature, and log surface pressure, resolving the diurnal tide and multi-day planetary waves while
omitting sub-`71.5 h` transient covariances and producing a `0.18–0.42 mm/day` moisture-budget offset in `90° S–30° S`
(`0.40–1.26 mm/day` in the polar caps) alongside spectral hyperdiffusion and PlaSim's humidity fixer. Specific humidity
is a held field (`A10`), omitting the first and last record of each year (`118` of `120` intervals); relative humidity
is evaluated over liquid at every temperature (`B20`); clear-sky fluxes hold each record's last step (`C29`). Years 1
to 4 and 9 to 10 of `nofactors` and years 1 to 4 of `design` were left unread in this pass, so the onset of the
pre-year-5 northward shift and post-year-8 persistence remain unread from raw winds. Because `NDAMPTIME = 1`, `TFRC`,
and `NPBL = 1` changed together between `fixed` and `nofactors`, this reading isolates the circulation mechanism while
leaving attribution between horizontal diffusion and the nonlocal boundary layer open. One realization of each run at
T21 on fifteen levels; nothing measured about the Moon.

**What follows for Open Decision #1** [int; prop]. The year-7 drying in `nofactors` and year-8 drying in `design` are a
dynamical instability of the slow-rotating circulation introduced by the three settings of 30 November 2026 — an
asymmetric overturning, northern-jet collapse, superrotation breakdown, and transient-eddy moisture export event that
appears as a milder, reversible oscillation under the earlier table (`design_corrected`) and crosses into full jet
collapse under the cooler fitted table (`nofactors` and `design`), while staying absent from `fixed`. Before deciding
whether `NDAMPTIME = 1` and `NPBL = 1` stand in the Open Moon design configuration at full shield light, three steps
each settle one remaining part, and each waits on the author's word:

- Read the stored raw `MOST` outputs of the earlier-table single-setting runs `damp_diffusion` (years 6 to 10) and
  `pbl_nonlocal` (years 1 to 10) on the compute machine (zero model runs, minutes on one process, zero new run disk):
  this checks which setting weakened the northern jet, elevated `TEKE`, and drove hemispheric overturning asymmetry
  under the earlier table.
- Run the two single-setting 10-year runs under the fitted table at full light named in section 31 (`NDAMPTIME = 1`
  with `TFRC` alone, and `NPBL = 1` alone; about 30 minutes on 4 processes and `2.7 GB` each) to settle whether
  horizontal hyperdiffusion on Earth timescales (`27.3×` faster than in `fixed`), the nonlocal boundary layer, or their
  combination triggers the jet-collapsing transition at full light.
- Continue `nofactors` past year 10 (about 3 minutes per model year on 4 processes) to settle whether the collapsed-jet
  dry state recovers after year 10 as `design_corrected` did in years 10 to 12 or remains locked.

## 33. Single-setting circulation attribution on stored earlier-table runs, 10 December 2026

Section 32 traced the year-7 southern drying of `nofactors` and the year-8 drying of `design` to a slow-rotator
dynamical instability introduced by the three settings of 30 November 2026 (`NDAMPTIME = 1`, weak top friction `TFRC =
546.4` and `2,732` days, and `NPBL = 1`), and found the same excursion in milder, reversible form across years 6 to 9 of
`design_corrected` under the earlier longwave table at sunlight scale `0.938` (`1,159.48 W/m²`). The zero-compute
attribution read proposed at the close of section 32 is carried out here on stored raw `MOST` outputs from five runs
sharing that exact earlier-table configuration, identical `planet_namelist` (`b950609e…`), identical non-namelist inputs
and surface files, and identical Terluna year-49 restart (`MOST_REST.00049`, `2754bb66…`): baseline `base` (years 1 to
10, `NDAMPTIME = 0`, `NPBL = 0`; year 1 bridged byte for byte to `pbl_base` under the 24-patch build), `damp_diffusion`
(years 1 to 10, `NDAMPTIME = 1` with stated Earth diffusion times `0.2, 1.1, 5.6, 0.1` days — `27.32×` faster than
`base` — weak `TFRC = 546.43` and `2,732.17` days, and `NPBL = 0`), `pbl_nonlocal` (years 1 to 10, `NDAMPTIME = 0` and
`NPBL = 1, NPBLCG = 1, NPBLENT = 1`), `design_corrected` (years 1 to 12, combining `NDAMPTIME = 1`, weak `TFRC = 546.4`
and `2,732.0` days, and `NPBL = 1`), and the diffusion dose-response run `cand` (`lab/validation/twin_runs_a15_candidate.json`,
years 1 to 10, `NDAMPTIME = 1` with weak `TFRC`, `NPBL = 0`, and diffusion times `10×` longer than `damp_diffusion` at
`2.0, 11.0, 56.0, 1.0` days — `2.73×` faster than `base`). Before any script opened physical fields from `base` (years 1
to 10), `damp_diffusion`, `pbl_nonlocal`, `pbl_base`, or `cand`, the inputs, 53 SHA-256 hashes, integrity checks,
diagnostics, and four-outcome attribution criteria were committed alone in
`lab/validation/single_setting_circulation_rules.json` (`ab7ed05`; full readings in
`lab/validation/single_setting_circulation.json`). Zero model runs were performed; `spectral_circ.py` ran unchanged at
its section 32 SHA-256 (`7e6bc2cc…`).

**Integrity** [code; calc]. Every one of the 52 read `MOST` files matches its pre-registered SHA-256 hash, holds 120
143-step records on the T21 15-level Gaussian grid (`32 × 64`), and synthesizes to finite fields; `pbl_base.MOST.00001`
matches `base.MOST.00001` byte for byte (`0412e81f…`), confirming identical default behaviour between the 23-patch build
(`base`, `damp_diffusion`, `cand`) and the 24-patch build (`pbl_nonlocal`, `design_corrected`). Exact spectral
round-trip inversion passes on all 52 files within `1.6e-14` to `4.1e-14` relative root-mean-square error in divergence
and `1.9e-14` to `2.6e-14` in vorticity; global-mean divergence stays at or below `8.95e-21 s⁻¹` with exact `0.0`
`n = 0` mode. Raw meridional streamfunction bottom closure spans `0.30%` to `0.92%` of peak overturning across all 52
files (well below `5%`), while vertical mass-flux correlation between `-(g / (2πa²)) dΨ_bal/dμ` and `[p_s σ̇]` exceeds
`0.99` on 51 of 52 files (`0.9901` to `0.9956`) and reads `0.9892` on `pbl_nonlocal` year 10 (mirroring section 32's
finite-difference rounding on `design` year 5 at `0.9882`). Defect `A10` holds across all 52 files (record-0 column
vapour ratio `0.0208` to `0.0217`, `year_files.interval_means` cutting cell-by-record RMS against precipitable water
from `10.8–14.1` down to `5.3–7.6 kg/m²` with global mean bias `<= 0.037 kg/m²` or `< 0.012%`), and four-term vapour
flux closure holds within `2.03e-15` relative error. All 12 years of `design_corrected` reproduce section 32's stored
`design_corrected_30yr.json` with `0.0` maximum absolute difference across all seven compared metrics, while years 6 to
10 global means of `ts`, `prw`, `rain`, and `evap` match `twin_runs_a15_followup.json` and `gcm_nonlocal.json` within
`4.8e-7 K`, `3.4e-7 kg/m²`, and `3.6e-9 mm/day`.

**Five-year comparison and additive decomposition (years 6 to 10)** [code; calc]. The table compares five-year means
over years 6 to 10 across all five earlier-table runs, placing the additive sum of the two single-setting shifts
`(damp_diffusion − base) + (pbl_nonlocal − base)` beside the actual combined shift `(design_corrected − base)`.

| Quantity (years 6 to 10 mean) | `base` | `damp_diffusion` | `pbl_nonlocal` | `cand` (`10×` diff.) | `design_corrected` | Sum `(dd − b) + (pb − b)` | Actual `(dc − b)` |
|---|---|---|---|---|---|---|---|
| `90° S–60° S` `RH` at `σ 0.437` | 0.508 | 0.375 | 0.522 | 0.518 | 0.317 | −0.119 | −0.191 |
| `60° S–30° S` `RH` at `σ 0.437` | 0.514 | 0.426 | 0.535 | 0.514 | 0.421 | −0.067 | −0.093 |
| `90° S–60° S` clear-sky OLR (`W/m²`) | 232.92 | 233.46 | 231.48 | 232.06 | 233.39 | −0.89 | +0.48 |
| `Ψ_NH`; `|Ψ_SH|` (`10⁹ kg/s`) | 27.8; 35.5 | 37.0; 59.5 | 24.9; 31.0 | 33.7; 36.0 | 29.9; 63.8 | +6.3; +19.5 | +2.1; +28.3 |
| Asymmetry `|Ψ_SH| − Ψ_NH` (`10⁹ kg/s`) | +7.7 | +22.5 | +6.0 | +2.3 | +34.0 | +13.1 | +26.3 |
| `φ_{Ψ=0}` mid (`°`) | +1.69 | +2.81 | +1.34 | +1.90 | +4.97 | +0.78 | +3.28 |
| NH; SH high-lat. jet (`m/s`) | 20.2; 22.9 | 19.0; 24.5 | 19.0; 21.7 | 21.8; 23.4 | 15.5; 22.8 | −2.5; +0.5 | −4.7; −0.0 |
| Jet asymmetry `SH − NH` (`m/s`) | +2.64 | +5.54 | +2.75 | +1.66 | +7.34 | +3.00 | +4.70 |
| Superrotation `S`; `ZKE` (`J/kg`) | 1.42; 38.8 | 1.31; 34.0 | 1.33; 34.6 | 1.45; 40.1 | 1.26; 27.0 | −0.20; −9.0 | −0.16; −11.8 |
| `NH TEKE`; `SH TEKE` (`J/kg`) | 2.21; 2.39 | 3.30; 3.25 | 2.02; 2.43 | 2.26; 2.29 | 4.43; 3.47 | +0.89; +0.90 | +2.22; +1.09 |
| NH `[u*' v*']` at `σ 0.211` (`m²/s²`) | −1.07 | −2.33 | −0.87 | −1.09 | −2.78 | −1.07 | −1.71 |
| `90° S–30° S` `MFC`: total; eddy (`mm/day`) | −1.20; −0.28 | −1.07; −0.08 | −1.06; −0.09 | −1.14; −0.22 | −1.04; +0.08 | +0.27; +0.38 | +0.16; +0.35 |
| `F_q(0°)`: total; transient eddy (`10⁸ kg/s`) | +0.23; +0.15 | +0.36; +0.33 | +0.24; +0.05 | +0.22; +0.07 | +0.70; +0.75 | +0.14; +0.08 | +0.47; +0.59 |

Across the two single-setting runs, the two switches alter different parts of the circulation. In `base`, the circulation settles
smoothly across years 1 to 10 as the model adjusts from Terluna's restart (`90° S–60° S` `RH` rising monotonically from
`0.425` in year 1 to `0.523` in year 10, `|Ψ_SH|` easing from `39.0` to `29.9 × 10⁹ kg/s`, asymmetry falling to `+0.5`,
symmetric high-latitude jets at `21.2` and `22.9 m/s`, `S = 1.46`, `ZKE = 40.2 J/kg`, and low `SH TEKE = 2.49 J/kg`).
Turning on Earth-timescale horizontal hyperdiffusion alone in `damp_diffusion` (`27.32×` faster than `base`, with
unchanged weak top friction and local boundary layer) shifts kinetic energy out of the zonal-mean flow (`ZKE` down `−12%`
to `34.0 J/kg`, `rot_n1_5` down `40.3` to `36.1 J/kg`, `S` down `1.42` to `1.31`) and into transient eddies (`NH TEKE`
up `+49%` to `3.30 J/kg` and peaking at `3.89 J/kg` in year 5; `SH TEKE` up `+36%` to `3.25 J/kg`, peaking at `3.58 J/kg`
in year 10 and `+46%` above `base` in year 8) and divergent overturning (`ke_div` up `+41%` from `0.73` to `1.03 J/kg`,
`|Ψ_SH|` up `+68%` from `35.5` to `59.5 × 10⁹ kg/s`, peaking at `62.7` with asymmetry `+26.1` in year 8). That eddy surge
more than doubles negative northern transient-eddy momentum flux at `σ 0.211` (`−1.07` to `−2.33 m²/s²`, peaking at
`−2.77` in year 6), widens high-latitude jet asymmetry (`+2.64` to `+5.54 m/s`, peaking at `+7.1 m/s` in year 7), doubles
transient-eddy northward vapour transport at the equator (`+0.15` to `+0.33 × 10⁸ kg/s`), and depresses mid-tropospheric
relative humidity throughout years 5 to 10 (`90° S–60° S` `RH` `−0.133` below `base` at `0.375`, minimum `0.356` in year
9 and `0.318` in year 7 sixth 1; `60° S–30° S` `RH` `−0.088` below `base` at `0.426`).

By contrast, enabling the nonlocal boundary layer alone in `pbl_nonlocal` (`NPBL = 1`, `NDAMPTIME = 0`) leaves southern
mid-tropospheric humidity wetter than `base` (`90° S–60° S` `RH = 0.522`, `60° S–30° S` `RH = 0.535`, clear-sky OLR
`−1.43 W/m²` lower), weakens southern overturning (`|Ψ_SH| = 31.0 × 10⁹ kg/s`, declining to `25.8` with asymmetry `+0.3`
and `φ_{Ψ=0} = +0.35°` by year 10), and holds transient eddy energy flat or lower (`SH TEKE = 2.43` against `2.39 J/kg`,
`NH TEKE = 2.02` against `2.21 J/kg`, `ke_div = 0.65` against `0.73 J/kg`, and equatorial transient-eddy vapour flux
three times smaller at `+0.05` against `+0.15 × 10⁸ kg/s`). Its sole dynamical overlap with `damp_diffusion` is a modest,
hemispherically symmetric slowing of the zonal-mean circulation (`ZKE` down `−11%` to `34.6 J/kg`, `S` down `−0.086` to
`1.334`, and both jets slower by `~1.2 m/s`, leaving jet asymmetry unchanged at `+2.75` against `+2.64 m/s`). When the
two settings combine in `design_corrected`, those two `ZKE` reductions stack nonlinearly (`ZKE` drops `−30%` to `27.0
J/kg`, below the additive `−9.0 J/kg` sum), allowing northern transient eddies to erupt across years 3 to 6 (`NH TEKE`
climbing from `2.31` in year 1 to `6.84` in year 5 and `6.95 J/kg` in year 6; northern `[u*' v*']` peaking at `−3.65
m²/s²` in year 7), which cuts the northern jet to `13.5 m/s` in year 9 (`12.1 m/s` in sixth 3), doubles the additive
overturning asymmetry (`+26.3` against `+13.1 × 10⁹ kg/s`, peaking at `+47.3` in year 8 and `+55.3` in sixth 3), boosts
equatorial transient-eddy vapour export nearly eight times past the additive sum (`+0.59` against `+0.08 × 10⁸ kg/s`,
peaking at `+0.90` in year 8), and drives `90° S–60° S` `RH` down to `0.206` (`0.181` in year 9 sixth 3) before the
oscillation relaxes in years 10 to 12.

Slowing horizontal hyperdiffusion tenfold in `cand` (`2.0, 11.0, 56.0, 1.0` days under `NDAMPTIME = 1` with the same weak
top friction and `NPBL = 0`) removes every single dynamical shift of `damp_diffusion`: `90° S–60° S` `RH` holds `0.518`
(`0.533` in year 10), `|Ψ_SH|` holds `36.0 × 10⁹ kg/s` (asymmetry `+2.3`, turning `−1.8` in year 10), jets strengthen
symmetrically to `21.8` and `23.4 m/s` (`23.1` and `23.9` in year 10), superrotation rises to `1.45` (`ZKE = 40.1 J/kg`),
and `SH TEKE` stays `2.29 J/kg` (`NH [u*' v*'] = −1.09 m²/s²`). That contrast pins the instability threshold cleanly
between `2.73×` (`cand`) and `27.32×` (`damp_diffusion`) faster horizontal diffusion relative to `base`, separating the
diffusion rate from `NDAMPTIME = 1` bookkeeping and weak top friction.

**Yearly evolution across the excursion window** [code; calc]. The table tracks years 5 to 10 of the single-setting runs
beside `base` and years 5 to 12 of `design_corrected`.

| Run, year | `90° S–60° S` `RH` (`σ 0.437`) | `Ψ_NH`; `|Ψ_SH|` (`10⁹ kg/s`) | `φ_{Ψ=0}` (`°`) | NH; SH high-lat. jet (`m/s`) | `S`; `ZKE` (`J/kg`) | `NH`; `SH TEKE` (`J/kg`) | `F_q(0°)` tot; tr. eddy (`10⁸ kg/s`) |
|---|---|---|---|---|---|---|---|
| `base`, y5 / y8 / y10 | 0.495 / 0.509 / 0.523 | 27.5; 38.6 / 25.8; 35.6 / 29.4; 29.9 | +2.52 / +2.30 / +0.60 | 19.6; 21.7 / 20.3; 22.8 / 21.2; 22.9 | 1.34; 35.5 / 1.42; 39.2 / 1.46; 40.2 | 2.37; 2.16 / 2.24; 2.34 / 2.08; 2.49 | +0.31; +0.15 / +0.22; +0.18 / +0.14; −0.01 |
| `damp_diffusion`, y5 | 0.376 | 37.0; 58.0 | +4.35 | 19.2; 23.7 | 1.27; 32.5 | 3.89; 2.85 | +0.36; +0.42 |
| `damp_diffusion`, y7 | 0.359 | 35.7; 61.6 | +3.12 | 18.1; 25.2 | 1.31; 33.9 | 3.32; 3.00 | +0.38; +0.41 |
| `damp_diffusion`, y8 | 0.364 | 36.7; 62.7 | +3.10 | 19.0; 24.7 | 1.32; 34.5 | 3.14; 3.43 | +0.42; +0.33 |
| `damp_diffusion`, y9 | 0.356 | 37.6; 59.1 | +2.44 | 19.6; 24.8 | 1.31; 34.3 | 3.18; 3.31 | +0.36; +0.29 |
| `damp_diffusion`, y10 | 0.401 | 39.7; 53.5 | +3.03 | 19.3; 23.4 | 1.31; 34.6 | 3.13; 3.58 | +0.26; +0.23 |
| `pbl_nonlocal`, y5 | 0.489 | 24.1; 41.5 | +3.22 | 17.3; 21.6 | 1.32; 32.5 | 2.42; 2.08 | +0.42; +0.31 |
| `pbl_nonlocal`, y7 | 0.517 | 24.8; 34.8 | +2.39 | 18.4; 21.5 | 1.32; 33.4 | 2.09; 2.48 | +0.29; +0.10 |
| `pbl_nonlocal`, y9 | 0.532 | 25.2; 27.1 | −0.12 | 20.0; 21.7 | 1.34; 35.5 | 1.93; 2.44 | +0.20; −0.03 |
| `pbl_nonlocal`, y10 | 0.529 | 25.6; 25.8 | +0.35 | 20.4; 21.5 | 1.36; 36.3 | 1.82; 2.36 | +0.13; −0.07 |
| `cand`, y5 / y8 / y10 | 0.486 / 0.522 / 0.533 | 32.1; 44.4 / 33.9; 34.2 / 35.4; 33.5 | +2.62 / +1.95 / +1.59 | 19.6; 22.0 / 21.7; 23.2 / 23.1; 23.9 | 1.35; 35.2 / 1.45; 40.3 / 1.50; 42.2 | 2.38; 2.22 / 2.19; 2.39 / 2.21; 2.15 | +0.17; +0.12 / +0.26; +0.10 / +0.10; −0.01 |
| `design_corrected`, y5 | 0.492 | 49.1; 45.6 | +4.51 | 18.6; 17.1 | 1.19; 23.9 | 6.84; 3.27 | +0.39; +0.48 |
| `design_corrected`, y6 | 0.463 | 36.4; 53.0 | +5.10 | 17.7; 20.0 | 1.22; 25.5 | 6.95; 3.76 | +0.70; +0.78 |
| `design_corrected`, y8 | 0.258 | 27.8; 75.1 | +6.64 | 13.7; 24.1 | 1.28; 27.6 | 4.03; 3.43 | +0.90; +0.90 |
| `design_corrected`, y9 | 0.206 | 26.1; 69.5 | +4.88 | 13.5; 24.0 | 1.28; 27.1 | 3.22; 3.26 | +0.66; +0.72 |
| `design_corrected`, y12 | 0.495 | 54.4; 34.7 | +1.75 | 22.5; 19.7 | 1.30; 29.8 | 2.83; 2.87 | +0.18; +0.16 |

**Verdicts against the pre-registered criteria** [calc; int]. Evaluated strictly as committed in `ab7ed05` against the
`base` years 5 to 10 control yardstick (`s_base`, five degrees of freedom):

- **Baseline steadiness (`base` years 2 to 10): PASS.** Minimum `90° S–60° S` `RH` reads `0.447` (`>= 0.35`), maximum
  two-year drop reads `−0.001` (`< 0.10`, rising smoothly), and maximum overturning asymmetry reads `+12.1 × 10⁹ kg/s`
  (`< 20`).
- **Combined reference (`design_corrected` years 1 to 10): FULL on 4 of 4 indicators** (`D1`: `RH` minimum `0.206 < 0.30`,
  two-year drop `0.205`, clear-sky OLR jump `+6.77 W/m²`; `D2`: asymmetry `+47.3`, `+37.4` above `base`, `φ_{Ψ=0} =
  +6.64°`; `D3`: NH jet `−7.36 m/s` below `base`, `ZKE −32.6%`, `SH TEKE +67.5%`; `D4`: two-year `MFC_eddy` drop
  `0.164 mm/day`, `F_q(0°)` `+0.68 × 10⁸ kg/s` above `base`).
- **`damp_diffusion` (`NDAMPTIME = 1` fast diffusion alone, years 1 to 10): 1 FULL (`D2`) + 3 PARTIAL (`D1`, `D3`, `D4`),
  0 ABSENT.** `D2` passes `full` (asymmetry `+26.1 >= +25` in year 8, `+16.3 >= +15` above `base`, `> 2 s_base = 8.66`).
  `D1` scores `partial` (`RH` minimum `0.356`, deficit `−0.159` below `base` in year 9 = `6.7×` `2 s_base`, while global
  `−0.58 K` cooling holds clear-sky OLR excess to `+1.12 W/m²`). `D3` scores `partial` (`SH TEKE +46.4%` above `base`,
  jet asymmetry `+3.53 m/s` above `base`, `S −0.146`, `ZKE −14.0%`). `D4` scores `partial` (`F_q(0°)` `+0.20 × 10⁸ kg/s`
  above `base` in year 8).
- **`pbl_nonlocal` (`NPBL = 1` alone, years 1 to 10): 2 ABSENT (`D1`, `D2`) + 2 PARTIAL (`D3`, `D4`), 0 FULL.** `D1` and
  `D2` stay absent (`RH` stays above `0.474`, maximum deficit `0.006`; maximum asymmetry difference `+6.2 × 10⁹ kg/s`).
  `D3` triggers `partial` solely through a transient year-5 NH jet drop (`−2.34 m/s` below `base`, before recovering to
  `20.4 m/s` in year 10, with `SH TEKE` unchanged at `+7.7%` peak and `+1.8%` y6–10 mean), and `D4` triggers `partial`
  solely through early spin-up drift of `MFC_eddy` from `−0.115` (year 2) to `−0.247 mm/day` (year 4, still above
  `base`'s `−0.274`), before trending positive to `+0.08 mm/day` in years 9 and 10.
- **Secondary dose-response (`cand`, `10×` slower diffusion, years 1 to 10): ABSENT on 4 of 4 indicators** (`0 full`,
  `0 partial`, `4 absent`).
- **Pre-registered attribution outcome: Outcome C (asymmetric nonlinear combination).** Fast Earth-timescale horizontal
  hyperdiffusion (`NDAMPTIME = 1` at `0.2, 1.1, 5.6, 0.1` days) supplies the primary dynamical destabilizer, while
  `NPBL = 1` stays free of drying and eddy growth on its own yet weakens the zonal-mean flow enough to amplify the
  combined run nonlinearly into the year 6 to 9 excursion.

**Limits.** All five runs ran under the earlier longwave table at sunlight scale `0.938` (`~5 K` warmer than `nofactors`
under the fitted table at scale `1.00`), where `design_corrected` stayed above complete northern-jet collapse (`NH` jet
minimum `13.5 m/s`) whereas `nofactors` and `design` collapsed completely (`NH` high-latitude jet `< 2 m/s`, `S = 0.84`).
All five runs adjust together from Terluna's year-49 restart (`base` warming `+2.7 K` over years 1 to 10); comparing
same-year values against `base` removes the shared baseline drift while leaving single-realization chaotic spread.
`damp_diffusion`, `pbl_nonlocal`, and `cand` stop at year 10, leaving any later single-setting transition unseen. Raw
`MOST` outputs hold 143-step (`71.5 h`) interval means, held specific humidity (`A10`, `118` of `120` intervals), liquid
`RH` (`B20`), and end-of-interval clear-sky fluxes (`C29`). One realization each at T21 on fifteen levels; zero measured
facts about the Moon.

**What follows for Open Decision #1** [int; prop]. This zero-compute attribution narrows the mechanism sharply while
confirming that the two 30-minute single-setting runs at full shield light (`1.00`, `1,236.12 W/m²`) under the fitted
longwave table (`NLWCEXP = 0`) remain necessary to close Open Decision #1 cleanly, because Outcome C shows nonlinear
amplification between the two settings and the fitted-table control `fixed` runs `~5 K` cooler with `~9 J/kg` lower
baseline `ZKE` (`29.4–30.7` against `base`'s `38.8 J/kg`). The concrete runs awaiting the author's word stand in order:

- Run `NPBL = 1` alone (`NDAMPTIME = 0`, about `30 min` on 4 processes and `2.7 GB`) at full light under the fitted
  table: highest-priority confirmation run testing whether keeping patch 24 under PlaSim's slow-rotator damping stays
  completely free of northern-jet collapse and southern drying at full light.
- Run `NDAMPTIME = 1` with weak `TFRC` alone (`NPBL = 0`, about `30 min` on 4 processes and `2.7 GB`) at full light
  under the fitted table: tests whether `27.32×` faster horizontal diffusion triggers full northern-jet collapse on its
  own in the cooler fitted-table state or requires `NPBL = 1` to cross the collapse threshold.
- Optional follow-on surfaced by `cand` (`4/4 absent`): if `NPBL = 1` alone stays steady while fast Earth-timescale
  diffusion destabilizes the circulation, testing `cand`-speed diffusion (`2.0, 11.0, 56.0, 1.0` days, `NDAMPTIME = 1`,
  weak `TFRC`) paired with `NPBL = 1` at full light (about `30 min` and `2.7 GB`) checks whether an intermediate
  diffusion rate preserves both patch 23 and patch 24 while avoiding dynamical breakdown (alongside continuing `nofactors` past
  year 10 at `~3 min` per model year to test recovery).

## 34. The clock test: the run without the cold cloud's factors on the physics' step, 10 December 2026

The oscillation study (`lab/design/oscillation.md`) reads the event of year 7 in section 31's run `nofactors` as the
first swing of a beat whose clock is PlaSim's dynamics step beside the Sun's clock: under that step the Sun passes
through the dynamics' frame once in 9.43 model years, and under the physics' step once in 1.022. One run tests the
reading: the inputs of `nofactors` with `NDYNSTEP = 1` (patch 22, the fix of defect A14) and nothing else changed, the
same start, build of 27 patches, three settings of `design_corrected`, table (rows held fixed, 2552a2e0…95e5,
`NLWCEXP = 0`), sunlight scale of 1.00 and year-end rule, for ten model years. The run is `nofactors_dyn`. Its rules
were committed alone before it started (`e36ccf7`; the readings in `lab/validation/clock_test.json`). This section
holds the run, its integrity and every reading that the yearly reductions give; the three predictions that need the
winds were read afterwards from the run's raw output by the oscillation study's scripts and stand below. Lab code and
model code are unchanged.

**Integrity** [code; calc]. The folder differs from that of `nofactors` in `plasim_namelist` alone, by the one line of
`NDYNSTEP`. In each of the ten years the diagnostic output echoes `NDYNSTEP = 1` with the three settings, the factors
at 1, the exponent and the sunlight as written, and prints a dynamics step of 1,800.000 s, where `nofactors` printed
1,650.763 s. The ten segments ended with exit status 0 and finite fields, and no yearly mean of a cell holds snow or
sea ice.

**The course** [code; calc]. The rule asked for a higher scale in every year and the bound held the run at 1.00. The
two differences of the surface are differences of runs: this run less `fixed`, and this run less `nofactors`.

| Year | `fixed`: surface, K; net flux at the top, W/m² | `nofactors`: surface, K; net flux, W/m² | This run: surface, K; net flux, W/m² | This run less `fixed`, K | This run less `nofactors`, K | Relative humidity at σ 0.437, 90° S to 60° S: `fixed`; `nofactors`; this run | This run: rain, mm/day | This run: cloud's longwave; shortwave effect, W/m² | This run: cover | This run: vapour, kg/m² |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 300.72; −4.61 | 300.89; −6.56 | 300.76; −7.32 | +0.04 | −0.13 | 0.45; 0.42; 0.42 | 2.47 | 19.65; −29.24 | 0.412 | 269 |
| 2 | 300.22; −3.81 | 300.29; −5.57 | 300.03; −6.20 | −0.19 | −0.26 | 0.44; 0.41; 0.36 | 2.41 | 21.15; −30.21 | 0.432 | 247 |
| 3 | 299.80; −3.09 | 299.63; −5.18 | 299.28; −5.82 | −0.53 | −0.35 | 0.45; 0.44; 0.38 | 2.32 | 21.55; −30.91 | 0.441 | 232 |
| 4 | 299.46; −2.07 | 299.02; −4.38 | 298.54; −5.10 | −0.92 | −0.47 | 0.46; 0.46; 0.36 | 2.25 | 21.73; −30.86 | 0.446 | 218 |
| 5 | 299.23; −2.00 | 298.57; −3.14 | 297.85; −4.93 | −1.38 | −0.73 | 0.46; 0.42; 0.37 | 2.20 | 21.85; −31.44 | 0.454 | 206 |
| 6 | 299.03; −1.30 | 298.17; −3.33 | 297.19; −4.46 | −1.83 | −0.97 | 0.46; 0.30; 0.38 | 2.16 | 21.81; −31.29 | 0.459 | 196 |
| 7 | 298.87; −1.04 | 297.44; −7.38 | 296.53; −4.71 | −2.34 | −0.91 | 0.47; 0.09; 0.38 | 2.11 | 21.70; −31.93 | 0.468 | 186 |
| 8 | 298.76; −0.91 | 296.32; −8.19 | 295.87; −4.25 | −2.89 | −0.45 | 0.48; 0.08; 0.38 | 2.05 | 21.61; −31.95 | 0.473 | 177 |
| 9 | 298.66; −0.85 | 295.17; −8.14 | 295.27; −4.09 | −3.39 | +0.10 | 0.48; 0.09; 0.38 | 2.00 | 21.43; −32.02 | 0.478 | 169 |
| 10 | 298.55; −0.73 | 294.13; −6.90 | 294.69; −3.83 | −3.86 | +0.56 | 0.48; 0.12; 0.37 | 1.98 | 21.44; −32.31 | 0.487 | 161 |

The run cools evenly: 0.73, 0.76, 0.73, 0.70, 0.65, 0.66, 0.66, 0.60, 0.58 K from each year to the next, with a net
flux that rises from −7.32 to −3.83 W/m² and never falls by more than 0.25 W/m² in a year. Across the ten years the
surface cools 6.07 K and the net flux gains 3.48 W/m²: the clear sky's outgoing infrared falls by 6.05 W/m² and the
cloud's longwave effect gains 1.78 W/m², while the cloud's shortwave effect strengthens by 3.06 W/m² as the cover
grows from 0.412 to 0.487, and the clear sky absorbs 1.28 W/m² less. The vapour column falls from 269 to 161 kg/m².
Both runs that hold the three settings end the ten years far below `fixed`, by different courses. Under PlaSim's step
the distance stayed within 0.86 K for six years, growing by about 0.2 K a year, and then grew by about 1 K a year
after the break; under the physics' step it grows from the second year on, by 0.34 to 0.55 K a year, to 1.83 K in year
6 and 3.86 K in year 10, with no break. By year 10 the two runs stand 0.56 K apart. Section 31 gave the growth of the
settings' share to the event of year 7; without the event this run reaches 87% of that distance by a steady course, in
which the step's own share is unseparated.

**The predictions** [calc]. Six were fixed with their thresholds before the run; three are read from the yearly
reductions and three from the winds.

| Prediction | Predicted | Found | Outcome |
|---|---|---|---|
| 1. No drift at the old clock: the part of the polar wave (86° N and 86° S, σ 0.119) that drifts once in 9.43 years | At or below 2.0 m/s at each pole (`nofactors` 6.0 and 11.3; `fixed` 1.2 and 1.2) | 0.16 and 0.18 m/s | Holds |
| 2. The northern jet holds (`jet.north`, years 7 to 10) | At or above 10 m/s in each year (`nofactors` 4.2 to 6.7; `fixed` 17.8 to 18.2) | 18.4; 18.2; 18.3; 17.4 m/s | Holds |
| 3. The south stays moist: relative humidity at σ 0.437, 90° S to 60° S, years 5 to 10 | At or above 0.35 in each year | 0.37; 0.38; 0.38; 0.38; 0.38; 0.37 | Holds |
| 4. No break of the net flux: its change from the year before, years 4 to 10 | At most 1.5 W/m² in each year | +0.73; +0.16; +0.47; −0.25; +0.46; +0.16; +0.26 W/m² | Holds |
| 5. Year 10's surface near `fixed` | Within 2.0 K of 298.553 K; expected 296.82 to 297.31 K | 294.69 K, 3.86 K below | Fails |
| 6. The cells' difference keeps a small range (`cell.diff`, years 1 to 10) | Below 30 × 10⁹ kg/s (`nofactors` 140; `fixed` 9.5) | 12.7 × 10⁹ kg/s | Holds |

**Whether the event of year 7 returns** [calc]. By the yearly reductions it stays away through ten years. Prediction 4
holds: the yearly changes of the net flux from year 4 on read +0.73, +0.16, +0.47, −0.25, +0.46, +0.16, +0.26 W/m²,
against a bound of 1.5 W/m² and the −4.06 W/m² of `nofactors`. Prediction 3 holds: the relative humidity at σ 0.437
between 90° S and 60° S reads 0.37, 0.38, 0.38, 0.38, 0.38, 0.37 in years 5 to 10, against a bound of 0.35, the 0.42,
0.30, 0.09, 0.08, 0.09, 0.12 of `nofactors` and the 0.46 to 0.48 of `fixed`; it fell from 0.42 to 0.36 between years 1
and 2 and held from there. Between 60° S and 30° S the same level falls slowly, from 0.45 to 0.32, with no year's fall
beyond 0.05. By band no year's net flux moves by more than 2.1 W/m² from year 4 on, where the southern polar band of
`nofactors` moved by 15.1 W/m². Predictions 1, 2 and 6, on the polar wave, the northern jet and the cells' difference,
hold by the winds (below). No band shows the drying of `nofactors`. Between 90° S and 60° S the relative humidity at σ
0.317, 0.437 and 0.567 reads 0.39, 0.38 and 0.42 in year 7, where `nofactors` read 0.11, 0.09 and 0.18; the rain
between 30° S and the equator and between the equator and 30° N falls together, from 4.23 and 4.38 mm/day in year 1 to
3.56 and 3.43 in year 10, where the two parted in `nofactors` (2.98 and 4.30 in its year 7). The two polar bands cool
alike, to 291.9 and 291.1 K. The level at σ 0.317 passes the ice optics' threshold over years 3 to 10 by its yearly
means, as in `nofactors`, with no step in any reading.

**The wind readings** [calc]. They were made on 10 December 2026 from the run's raw output by the oscillation study's
scripts at the hashes the rules name: `reduce_records.py`, `reduce_waves.py`, `build_indices.py` and `wave_indices.py`
ran unchanged, and the ten-year fit and the range, which the study formed inside other passages, stand in a new script
that repeats the study's figures for its runs within 0.0005 m/s. Prediction 1 holds. In the frame that follows the Sun
the wave of zonal wavenumber 1 at σ 0.119 is a steady 11.1 m/s at 86° N and 10.3 m/s at 86° S, and its part that
drifts once in 9.43 years reads 0.16 and 0.18 m/s, against a bound of 2.0, the 6.0 and 11.3 m/s of `nofactors` and the
1.2 m/s of `fixed`; the yearly wave keeps its angle to the Sun within a span of 9° at each pole, where that of
`nofactors` swung through 66° in the north and turned through 227° in the south. Prediction 2 holds. The northern jet,
read as the rules' index `jet.north`, stands at 20.8, 20.0, 20.2, 19.6, 18.9, 19.0, 18.4, 18.2, 18.3 and 17.4 m/s by
year, at or above 17.4 m/s in years 7 to 10 against a bound of 10; section 32's reading, the zonal wind at 63.7° N and
σ 0.211, gives 18.2, 18.0, 17.9 and 17.4 m/s in those years, where `nofactors` gave 3.4, 0.8, 2.7 and 4.4 m/s.
Prediction 6 holds. The running yearly mean of the cells' difference ranges over 12.7 × 10⁹ kg/s, against a bound of
30, the 9.5 of `fixed` and the 140 of `nofactors`.

**Where the run stands beside `fixed` and `nofactors`** [calc; int]. Year 10 stands at 294.69 K, 5.62 K below 300.31
K, 3.86 K below `fixed` and 0.56 K above `nofactors`, with a net flux of −3.83 W/m² and a cooling of 0.58 K in the
last year. Prediction 5 fails: the run stands beyond 2 K from `fixed`, where 1.24 to 1.73 K was expected. Beside
`fixed` it runs +0.04, −0.19, −0.53, −0.92, −1.38, −1.83, −2.34, −2.89, −3.39, −3.86 K by year, a distance that grows
by 0.3 to 0.6 K in every year from the second; `nofactors` ran +0.17, +0.07, −0.17, −0.45, −0.66, −0.86, −1.44, −2.45,
−3.49, −4.42 K. The step's difference, this run less `nofactors`, reaches −0.97 K in year 6 and turns to +0.56 K in
year 10, as `nofactors` cools faster after its break. The year-end rule asked for a higher scale in every year, by
0.028 to 0.167, and the bound held the scale at 1.00. The own line is formed over years 3 to 10 at 0.38 W/m² per
kelvin (correlation −0.96) and reads zero net flux at 284.6 K, 15.7 K below the design temperature; the borrowed
feedbacks of 0.80 to 1.88 W/m² per kelvin give 289.9 to 292.7 K. A slope that low carries a level far from the years
it was fitted on, so the level is an estimate of a run still 10 K above it by its own line.

**Years 9 and 10 of the three runs** [calc].

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| `fixed`, 9 and 10, at 1.00 | 298.61; 296.73; 301.61 | −0.79; 216.29; 217.07 | 239.68; 22.60; −28.02 | 0.474; 0.423 | 227.5 | 2.37; 2.59; 2.02 | 2.36; 1.81; 3.25 |
| `nofactors`, 9 and 10, at 1.00 | 294.65; 292.27; 298.48 | −7.52; 213.63; 221.15 | 240.26; 19.11; −29.87 | 0.440; 0.374 | 157.7 | 2.07; 2.25; 1.77 | 2.02; 1.46; 2.92 |
| This run, 9 and 10, at 1.00 | 294.98; 292.71; 298.63 | −3.96; 211.43; 215.39 | 236.82; 21.43; −32.17 | 0.482; 0.417 | 165.1 | 1.99; 2.12; 1.79 | 1.97; 1.41; 2.88 |
| This run less `nofactors` | +0.33; +0.44; +0.16 | +3.56; −2.20; −5.76 | −3.44; +2.32; −2.30 | +0.043; +0.042 | +7.4 | −0.07; −0.13; +0.02 | −0.05; −0.05; −0.05 |
| This run less `fixed` | −3.62; −4.03; −2.98 | −3.17; −4.86; −1.68 | −2.86; −1.17; −4.15 | +0.009; −0.007 | −62.4 | −0.37; −0.47; −0.22 | −0.39; −0.40; −0.37 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

Over years 9 and 10 the run rains 1.99 mm/day (2.12 over land, 1.79 over sea), against 2.37 in `fixed` and 2.07 in
`nofactors`: −0.37 mm/day beside `fixed` and −0.07 beside `nofactors`, the latter over land alone (−0.13; over sea
+0.02, inside twice the yearly spread). Its cover is 0.482 against 0.474 and 0.440, and its cover above σ 0.4 0.417
against 0.423 and 0.374: the upper cloud that `nofactors` lost in its break stands here. The cloud's longwave effect
is 21.43 W/m² against 22.60 and 19.11, and its shortwave effect −32.17 W/m² against −28.02 and −29.87. The vapour
column is 165 kg/m² against 228 and 158. Beside `nofactors` the run is 0.33 K warmer over years 9 and 10 and its net
flux 3.56 W/m² higher: it sends 5.76 W/m² less infrared to space, with 2.32 W/m² more of the cloud's longwave effect,
and absorbs 2.20 W/m² less sunlight under 0.043 more cover. Beside `fixed` it is 3.62 K colder (4.03 K over land, 2.98
K over sea), absorbs 4.86 W/m² less sunlight and sends 1.68 W/m² less infrared, with a cloud's shortwave effect 4.15
W/m² stronger and 62 kg/m² less vapour. By level its cover exceeds that of `fixed` from σ 0.211 to 0.924 (0.195
against 0.177 at σ 0.211, 0.036 against 0.013 at σ 0.768) and falls short at σ 0.119 (0.233 against 0.251).

| Level, σ | Cloud cover: `fixed`; `nofactors`; this run | Temperature, K: `fixed`; `nofactors`; this run |
|---|---|---|
| 0.038 | 0.017; 0.012; 0.018 | 163.9; 157.3; 159.2 |
| 0.119 | 0.251; 0.222; 0.233 | 188.2; 180.9; 181.4 |
| 0.211 | 0.177; 0.169; 0.195 | 216.4; 207.9; 208.4 |
| 0.317 | 0.059; 0.060; 0.070 | 240.4; 232.4; 232.7 |
| 0.437 | 0.016; 0.020; 0.020 | 259.0; 252.2; 252.3 |
| 0.567 | 0.002; 0.004; 0.004 | 272.1; 266.3; 266.6 |
| 0.686 | 0.002; 0.003; 0.003 | 280.0; 275.1; 275.5 |
| 0.768 | 0.013; 0.029; 0.036 | 284.6; 280.0; 280.3 |
| 0.818 | 0.028; 0.044; 0.049 | 287.4; 283.1; 283.3 |
| 0.855 | 0.028; 0.037; 0.039 | 289.6; 285.4; 285.6 |
| 0.889 | 0.022; 0.032; 0.032 | 291.5; 287.4; 287.7 |
| 0.924 | 0.020; 0.032; 0.033 | 293.3; 289.3; 289.6 |
| 0.954 | 0.011; 0.007; 0.007 | 294.8; 290.9; 291.2 |
| 0.977 | 0.005; 0.002; 0.002 | 296.1; 292.2; 292.5 |
| 0.994 | 0.004; 0.008; 0.006 | 296.7; 292.7; 293.1 |

**Beyond the rules: the circulation beside `fixed` and `nofactors`** [calc; int]. Two further readings are made from
the same reductions: whether a swing at the orbit's year shows in the cells or the jets, and what in the circulation
differs between this run and `fixed`. Each cell of the table gives years 1 and 2; 5 and 6; 9 and 10.

| Index | `fixed` | `nofactors` | This run |
|---|---|---|---|
| Northern cell, 10⁹ kg/s | 40; 44; 45 | 59; 54; 51 | 46; 62; 68 |
| Southern cell, 10⁹ kg/s | 45; 52; 50 | 52; 101; 118 | 62; 74; 77 |
| Cells' difference, north less the size of the south, 10⁹ kg/s | −5; −9; −5 | +7; −46; −68 | −16; −12; −9 |
| Rising branch, ° N | 0.7; 0.4; 0.2 | 1.2; 10.6; 6.7 | 0.9; −0.6; −0.1 |
| Northern jet, m/s | 18.1; 17.3; 18.2 | 22.0; 14.6; 6.0 | 20.4; 18.9; 17.8 |
| Southern jet, m/s | 18.5; 19.2; 18.7 | 20.0; 20.1; 13.8 | 21.7; 19.8; 18.2 |
| Equatorial wind at σ 0.119 and 0.211, m/s | 11.5; 11.7; 11.9 | 9.3; 9.0; 4.7 | 9.7; 8.9; 8.6 |
| Column's relative angular momentum, as a wind, m/s | 3.70; 3.91; 3.99 | 3.82; 3.79; 2.30 | 3.82; 3.64; 3.56 |
| Passing eddies' kinetic energy, north, J/kg | 2.3; 2.3; 2.1 | 2.6; 8.0; 6.0 | 2.8; 3.1; 3.4 |
| Passing eddies' kinetic energy, south, J/kg | 2.4; 2.8; 2.7 | 3.2; 4.8; 4.3 | 2.5; 2.8; 3.1 |
| Polar wave's size at 86° N, σ 0.119, m/s | 6.7; 6.5; 5.4 | 8.8; 16.9; 9.2 | 11.8; 11.1; 11.1 |
| Polar wave's size at 86° S, m/s | 8.4; 10.5; 10.3 | 13.1; 14.0; 7.3 | 9.9; 10.5; 10.3 |
| Energy carried across the equator, northward, W/m² of a hemisphere | −0.2; −0.9; −0.8 | +0.5; −2.7; −5.2 | −0.2; −0.6; 0.0 |
| Relative humidity at σ 0.437, 60° N to 90° N | 0.45; 0.45; 0.48 | 0.45; 0.41; 0.23 | 0.47; 0.41; 0.38 |

The polar wave's parts over years 1 to 10, fitted on the sixths themselves, at 86° N and 86° S:

| Part of the wave in the Sun's frame, m/s | `fixed` | `nofactors` | This run |
|---|---|---|---|
| Steady | 6.3; 9.6 | 11.4; 3.1 | 11.2; 10.2 |
| Drifting once in 9.43 years | 1.3; 1.3 | 5.7; 11.0 | 0.2; 0.3 |
| Drifting once in 1.022 years as a wave fixed in the frame of the physics' step | 0.3; 0.2 | 0.5; 0.6 | 1.8; 1.8 |
| Drifting once in 1.022 years the other way | 0.4; 0.3 | 0.3; 0.5 | 0.1; 0.4 |

No swing at the orbit's year stands out in the cells or the jets. Every run holds a line at 1.022 years from the orbit
itself: the net flux's contrast between the hemispheres swings by 11.3 to 12.5 W/m² in the three runs, and the cells'
difference of `fixed` by 13 × 10⁹ kg/s. In this run the polar wave holds 1.8 m/s fixed in the dynamics' frame at each
pole, a part that meets the Sun once an orbit, and the wave's size swings yearly by 1.0 and 0.4 m/s over years 1 to 5
and by 2.3 and 2.5 m/s over years 6 to 10. The cells' yearly line shrinks meanwhile, to 11.2 against the 13.6 of
`fixed` over years 1 to 5 and to 0.6 against 13.2 over years 6 to 10, and over those five years the jets' yearly lines
keep a like size (0.6 and 0.4 m/s against 0.8 and 0.9) with their phase turned by 145° and 175° from that of `fixed`.
The indices leave two readings of this open: the wave fixed in the frame works against the orbit's own yearly line, or
the colder state responds more weakly to the orbit. They leave open as well whether that part of the wave is a
remainder of the start or is raised by the orbit's yearly cycle, one half of which holds still in that frame under the
physics' step.

Beside `fixed` the circulation keeps its symmetry and runs stronger. In year 1, at one surface temperature (300.76
against 300.72 K), the two cells read 44 and 58 × 10⁹ kg/s against 40 and 43, the jets 20.8 and 22.2 m/s against 18.2
and 18.4, the northern polar wave 12.5 m/s against 6.6 and the standing eddies' energy 0.49 and 0.43 J/kg against
0.32, and the net flux at the top stands 2.7 W/m² lower. Through the ten years the cells grow to 68 and 77, half again
those of `fixed`, and the northern passing eddies' energy to 3.4 J/kg against 2.15, while the jets slow to 17.8 and
18.2 m/s, the equatorial wind aloft falls from 9.7 to 8.6 m/s and the column's relative angular momentum from 3.82 to
3.56 m/s, where `fixed` rises from 3.70 to 3.99. The rising branch stays within 1.2° of the equator, the cells'
difference between −18 and −7 × 10⁹ kg/s and the energy carried across the equator within 1.0 W/m², as in `fixed`, and
both caps are drier at σ 0.437 (0.36 to 0.38 in the south from year 2, and 0.48 falling to 0.37 in the north, against
0.44 to 0.48). `nofactors` held stronger cells in its first two years as well, so the stronger overturning comes with
the three settings under either step. The indices settle that the steady cooling runs with a symmetric and stronger
overturning, drier caps and a weaker wind aloft at the equator from the first year. They leave open whether the
stronger cells and the drier caps make the loss at the top or follow from it, and which of the two settings
strengthens the cells.

**The grading and its reading** [int]. Five of the six predictions hold and prediction 5 fails, so the outcome is the
rules' second grade, prediction 1 holding and another failing, in this form: the drift at the old clock, the jet's
fall, the cells' swing, the southern drying and the break of the net flux are gone, and the cooling remains, so the
three settings cool the configuration without the clock. By these readings the break of `nofactors` belongs to
PlaSim's dynamics step: with that step replaced and nothing else changed, the net flux and the southern humidity run
without it for ten years. A steady cooling stands in its place: the distance below `fixed` grows in every year from
the second, where `nofactors` before its break grew by about 0.2 K a year, and passes the sum of the two earlier
readings, the settings' 0.71 to 1.20 K and the step's 0.53 K, in year 6 (1.83 K). Both earlier readings were made
under the earlier table, and their sum fails to carry over to the fitted table at full light; which of the two exceeds
its reading here, the three settings' or the step's own, is unseparated.

**Limits.** One realization of the run, ten model years from one start; the yardstick is `base`'s spread under another
table. The winds are read from records that are means over 71.5 hours, and the fit parts a steady wave from a drifting
one over a single turn of the old beat. Ten model years hold one period of the old beat; later years are unread, and a
break that came later would be missed. The step changes the air's day as well as the clock; its own effect on the
baseline, 0.53 K under the earlier table, is unseparated from the settings' here. The run ended still cooling by 0.6 K
a year, so its level is an estimate from a line of low slope, and the differences of year 10 are differences of runs
in adjustment. The three settings change together between `fixed` and both other runs. The table's test is outside the
approval, so the table's standing on this run's state is unread. The clear-sky codes hold one step in 143 (C29), the
humidity is a held field (A10) and the relative humidity is reckoned over liquid at every temperature (B20).

**What follows for the Open Moon's design run** [int; prop]. Two things that section 31 read as one come apart here.
The break of year 7 is absent under the physics' step, and with it the polar wave's drift at the old clock, the jet's
fall and the cells' swing, which supports the oscillation study's reading of the clock. A steady cooling takes its
place: with the clock removed the configuration stands 3.9 K below the baseline's run in year 10 and cools 0.6 K a
year, with a feedback of 0.38 W/m² per kelvin by its own line where `fixed` showed 1.88. The fix of A14 therefore
removes the event and leaves the larger question standing: at the shield's full light under the fitted table the
corrected damping and the nonlocal boundary layer, here with the physics' step, take the configuration away from the
baseline by a steady loss, in which the cover grows and the cloud's shortwave effect strengthens as the surface cools.
How much of that loss is the step's own is unread. The wind readings are made, and nothing further is owed to this
record. The table's test lies outside this run's approval and is left out; it waits on the author's word. Year 10
stands 3.86 K from that of `fixed`, beyond the 3 K within which section 31's rules made the test. No run is proposed
as the next step; each run named here waits on the author's word. Three would each settle a part:

- The baseline configuration on the physics' step at full light under this table (`fixed` with `NDYNSTEP = 1`): ten
  model years, about 30 minutes on 4 processes and 2.7 GB. It would separate the step's own share from the three
  settings' in this run's distance from `fixed`.
- The two settings apart under the physics' step, the corrected damping alone and the nonlocal boundary layer alone:
  two runs of the same cost. They would settle which setting the steady cooling belongs to.
- A continuation of this run, about 3 minutes a model year: it would show whether the run stays without a break beyond
  one period of the old beat, and where it settles.

## 35. The baseline under the common clock: `fixed` on the physics' step, 10 December 2026

From 10 December 2026 every GCM run of the Open Moon's own configuration steps its dynamics by the physics' step
(`lab/studies/open-moon.toml`; defect A14), and section 34 left two things joined: the step's own share of the cooling
and the three settings' share under one clock. One run separates them and gives the later runs their baseline: section
27's `fixed` with `NDYNSTEP = 1` and nothing else changed, the same start, build of 27 patches, table (rows held
fixed, 2552a2e0…95e5, `NLWCEXP = 0`), sunlight scale of 1.00 and year-end rule, for ten model years. The run is
`fixed_dyn`. With `fixed`, `nofactors` (section 31) and `nofactors_dyn` (section 34) it closes a square of two steps
by two sets of settings. Its rules were committed alone before it started (`53eef89`; the readings in
`lab/validation/baseline_clock.json`). Lab code and model code are unchanged.

**Integrity** [code; calc]. The folder differs from that of `fixed` in `plasim_namelist` alone, by the one line of
`NDYNSTEP`. In each of the ten years the diagnostic output echoes `NDYNSTEP = 1`, NDAMPTIME = 0, TFRC = 1728000 and
8640000 on the two top levels and 0 below, NPBL = 0, NPBLCG = 1, NPBLENT = 1, ZICEWF = 1 and ZICERF = 1 on each of the
fifteen levels, NLWCORR = 1, NLWCEXP = 0 and GSOL0 = 1236.1201775833852, and prints a dynamics step of 1800.000 s
beside a timestep of 30.000 minutes (integrity.py; out/fixed_dyn_integrity.json); `fixed` printed 1650.763 s. The ten
segments ended with exit status 0 and no Abort_Message, and every field read is finite. No yearly mean of a cell holds
snow or sea ice. The coldest surface of any output falls from 290.2 K in year 1 to 286.6 K in year 10. The oscillation
study's seven scripts stand in agents/baseline_clock/hunt/scripts at the hashes of its record; its reductions read the
ten raw files, 120 records each, with every field finite and no sea ice or snow, and their global yearly means agree
with this work's yearly reductions within 5e-7 K, 5e-7 W/m² and 0.0005 of relative humidity.

**The course** [code; calc]. The rule asked for a higher scale in every year and the bound held the run at 1.00. The
three differences of the surface are differences of runs: the step on the baseline, this run less `fixed`; the three
settings under the physics' step, `nofactors_dyn` less this run; and the three settings under PlaSim's step,
`nofactors` less `fixed`.

| Year | `fixed`: surface, K; net flux at the top, W/m² | This run: surface, K; net flux, W/m² | `nofactors`: surface, K; net flux, W/m² | `nofactors_dyn`: surface, K; net flux, W/m² | The step on the baseline, K | The three settings under the physics' step, K | The three settings under PlaSim's step, K | Relative humidity at σ 0.437, 90° S to 60° S: `fixed`; this run | This run: rain, mm/day; vapour, kg/m² |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 300.72; −4.61 | 300.59; −5.35 | 300.89; −6.56 | 300.76; −7.32 | −0.13 | +0.17 | +0.17 | 0.45; 0.47 | 2.54; 268 |
| 2 | 300.22; −3.81 | 300.00; −3.87 | 300.29; −5.57 | 300.03; −6.20 | −0.22 | +0.04 | +0.07 | 0.44; 0.46 | 2.50; 253 |
| 3 | 299.80; −3.09 | 299.57; −3.00 | 299.63; −5.18 | 299.28; −5.82 | −0.23 | −0.29 | −0.17 | 0.45; 0.47 | 2.46; 244 |
| 4 | 299.46; −2.07 | 299.18; −2.27 | 299.02; −4.38 | 298.54; −5.10 | −0.28 | −0.64 | −0.45 | 0.46; 0.48 | 2.44; 238 |
| 5 | 299.23; −2.00 | 298.91; −1.66 | 298.57; −3.14 | 297.85; −4.93 | −0.32 | −1.06 | −0.66 | 0.46; 0.48 | 2.43; 234 |
| 6 | 299.03; −1.30 | 298.72; −1.45 | 298.17; −3.33 | 297.19; −4.46 | −0.31 | −1.53 | −0.86 | 0.46; 0.48 | 2.39; 230 |
| 7 | 298.87; −1.04 | 298.57; −1.29 | 297.44; −7.38 | 296.53; −4.71 | −0.30 | −2.04 | −1.44 | 0.47; 0.47 | 2.37; 226 |
| 8 | 298.76; −0.91 | 298.41; −1.45 | 296.32; −8.19 | 295.87; −4.25 | −0.36 | −2.54 | −2.45 | 0.48; 0.47 | 2.34; 222 |
| 9 | 298.66; −0.85 | 298.19; −1.46 | 295.17; −8.14 | 295.27; −4.09 | −0.47 | −2.92 | −3.49 | 0.48; 0.45 | 2.33; 219 |
| 10 | 298.55; −0.73 | 298.00; −1.18 | 294.13; −6.90 | 294.69; −3.83 | −0.56 | −3.30 | −4.42 | 0.48; 0.47 | 2.35; 216 |

The run follows `fixed` from below: −0.13, −0.22, −0.23, −0.28, −0.32, −0.31, −0.30, −0.36, −0.47, −0.56 K by year.
Its surface cools 0.60, 0.43, 0.39, 0.28, 0.19, 0.15, 0.17, 0.22, 0.19 K from each year to the next, where `fixed`
cooled 0.50, 0.42, 0.34, 0.23, 0.20, 0.15, 0.11, 0.10, 0.11 K; its net flux rises from −5.35 to −1.45 W/m² by year 6
and then stays between −1.46 and −1.18 W/m². No year shows a break. The square separates what section 34 left joined.
The step's own share of the surface is small and grows slowly, −0.13 K in year 1 and −0.56 K in year 10. The three
settings' share is large under either step: −3.30 K under the physics' step in year 10 and −4.42 K under PlaSim's, the
difference being the break that the old clock set off in year 7. Under PlaSim's step the settings' share stayed within
0.86 K for six years; under the physics' step it reads −1.53 K in year 6, so the steady cooling of the three settings
starts earlier under the common clock and runs without the swing.

**The predictions** [calc]. Eight were fixed with their thresholds before the run; six hold and two fail.

| Prediction | Predicted; expected | Found | Outcome |
|---|---|---|---|
| 1. The step's own share: year 10 below `fixed` | 0.2 to 1.0 K; 0.53 to 0.57 K from A14's sizing | 0.56 K (298.00 K) | Holds |
| 2. The baseline's response: its own line over years 3 to 10 | 1.3 to 2.5 W/m² per kelvin; 1.6 to 2.1 | 1.06 W/m² per kelvin (correlation −0.90) | Fails |
| 3. The three settings under one clock: `nofactors_dyn` below this run in year 10 | At or beyond 2.5 K; 3.29 to 3.33 K | 3.30 K | Holds |
| 4. No break and a moist south: the net flux's yearly change, years 4 to 10; relative humidity at σ 0.437, 90° S to 60° S, years 5 to 10 | At most 1.5 W/m²; at or above 0.40 | +0.73; +0.61; +0.21; +0.16; −0.15; −0.02; +0.28 W/m²; 0.48; 0.48; 0.47; 0.47; 0.45; 0.47 | Holds |
| 5. No drift at the old clock: the part of the polar wave drifting once in 9.43 years, 86° N and 86° S | At or below 0.6 m/s; 0.1 to 0.3 m/s | 0.13 and 0.13 m/s (`fixed` 1.22 and 1.20) | Holds: the baseline's own swing is absent |
| 6. The jet and the cells: `jet.north` in years 1 to 10; the range of `cell.diff` | At or above 15 m/s; below 15 × 10⁹ kg/s | 18.1 to 19.2 m/s; 6.7 × 10⁹ kg/s | Holds |
| 7. The clear sky's rate: its outgoing infrared per kelvin of cooling, years 1 to 10 | 1.2 to 1.9 W/m² per kelvin; 1.4 to 1.7 | 1.36 W/m² per kelvin | Holds |
| 8. The baseline at full light: the rule and the band; the level by its own line | A higher scale asked each year, the scale at 1.00, the run below the band; 297.2 to 298.2 K | As predicted; 297.07 K | Holds in the rule and the band; fails in the level |

**The two shares** [calc]. The step's own share, this run less `fixed`, runs −0.13, −0.22, −0.23, −0.28, −0.32, −0.31,
−0.30, −0.36, −0.47, −0.56 K by year and reads −0.56 K in year 10; prediction 1 holds, inside 0.2 to 1.0 K and at the
0.53 to 0.57 K expected. The three settings' share under the physics' step, `nofactors_dyn` less this run, runs +0.17,
+0.04, −0.29, −0.64, −1.06, −1.53, −2.04, −2.54, −2.92, −3.30 K and reads −3.30 K in year 10; prediction 3 holds,
beyond 2.5 K and at the expected 3.29 to 3.33 K. The two add to the −3.86 K of section 34. Under PlaSim's step the
three settings' share ran +0.17, +0.07, −0.17, −0.45, −0.66, −0.86, −1.44, −2.45, −3.49, −4.42 K: there the break
added 1.12 K to it by year 10, and without the break the share grows from the third year on, by 0.35 to 0.51 K a year.
Over years 9 and 10 the step's share of the rain is −0.027 mm/day, inside twice the yearly spread, and the settings'
−0.348 mm/day; of the cloud's shortwave effect −0.43 and −3.71 W/m²; of its longwave effect −0.17 and −1.01 W/m²; of
the vapour column −9.9 and −52.5 kg/m².

**The response and the clear sky** [calc; int]. Prediction 2 fails. The baseline's own line over years 3 to 10 is
formed at 1.06 W/m² per kelvin (correlation −0.90), below the 1.3 that the rules set and beside the 1.88 of `fixed`
(correlation −0.98) and the 0.38 of `nofactors_dyn`. The line of `fixed` bends less: between years 1 and 10 the net
flux gains 1.61 W/m² per kelvin of cooling in this run and 1.79 in `fixed`, so the two baselines part in their later
years, where this run's net flux reads −1.45, −1.29, −1.45, −1.46, −1.18 W/m² over years 6 to 10 while `fixed` rose
from −1.30 to −0.73 W/m². By the rules' grading the step itself weakens the baseline's response, a cost of the
standard on the baseline: 0.82 W/m² per kelvin by the lines, 1.18 K in the level they read. Of the distance between
the 1.88 of `fixed` and the 0.38 of `nofactors_dyn`, the lines give 0.82 W/m² per kelvin to the step and 0.68 to the
three settings; by the gains between years 1 and 10, 1.79, 1.61 and 0.57 W/m² per kelvin in the three runs, the step
holds 0.18 and the settings 1.03. The weak response therefore belongs to both, in parts that the two readings divide
unlike. Prediction 7 holds: the clear sky's outgoing infrared falls 3.53 W/m² over 2.59 K, 1.36 W/m² per kelvin,
inside 1.2 to 1.9 and a little under the 1.4 to 1.7 expected; `fixed` reads 3.37 W/m² over 2.17 K, 1.55, and
`nofactors_dyn` 6.05 W/m² over 6.07 K, 1.00. The clear sky's outgoing infrared between years 1 and 10: `fixed` 242.95
to 239.58 W/m², 3.37 W/m² over 2.17 K of surface cooling, 1.55 W/m² per kelvin; this run 242.95 to 239.42 W/m², 3.53
W/m² over 2.59 K, 1.36 W/m² per kelvin; `nofactors_dyn` 6.05 W/m² over 6.07 K, 1.00; `nofactors` 3.26 W/m² over 6.76
K, 0.48, across its break. By the least-squares line over years 3 to 10 the four read 1.63, 1.25, 0.95 and −0.02 W/m²
per kelvin. The all-sky outgoing infrared falls 2.75, 2.34 and 1.29 W/m² per kelvin in `fixed`, this run and
`nofactors_dyn`. The clear sky of the baseline keeps most of its rate under the physics' step, and the rate near 1.0
belongs to the three settings.

| Run | Own line over years 3 to 10, W/m² per kelvin; correlation; its level, K | Net flux's gain per kelvin, years 1 to 10, W/m² | Clear-sky outgoing infrared: years 1; 10, W/m²; fall over the surface's cooling | Per kelvin: between years 1 and 10; by the line over years 3 to 10 | All-sky outgoing infrared per kelvin |
|---|---|---|---|---|---|
| `fixed` | 1.88; −0.98; 298.25 | 1.79 | 242.95; 239.58; 3.37 W/m² over 2.17 K | 1.55; 1.63 | 2.75 |
| `fixed_dyn` | 1.06; −0.90; 297.07 | 1.61 | 242.95; 239.42; 3.53 W/m² over 2.59 K | 1.36; 1.25 | 2.34 |
| `nofactors` | unformed | −0.05 | 242.53; 239.27; 3.26 W/m² over 6.76 K | 0.48; −0.02 | 0.44 |
| `nofactors_dyn` | 0.38; −0.96; 284.63 | 0.57 | 242.55; 236.50; 6.05 W/m² over 6.07 K | 1.00; 0.95 | 1.29 |

**Years 9 and 10 of the four runs** [calc].

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| `fixed`, 9 and 10, at 1.00 | 298.61; 296.73; 301.61 | −0.79; 216.29; 217.07 | 239.68; 22.60; −28.02 | 0.474; 0.423 | 227.5 | 2.37; 2.59; 2.02 | 2.36; 1.81; 3.25 |
| This run, 9 and 10, at 1.00 | 298.09; 296.15; 301.21 | −1.32; 215.77; 217.09 | 239.53; 22.44; −28.45 | 0.478; 0.425 | 217.6 | 2.34; 2.60; 1.93 | 2.33; 1.79; 3.20 |
| `nofactors`, 9 and 10, at 1.00 | 294.65; 292.27; 298.48 | −7.52; 213.63; 221.15 | 240.26; 19.11; −29.87 | 0.440; 0.374 | 157.7 | 2.07; 2.25; 1.77 | 2.02; 1.46; 2.92 |
| `nofactors_dyn`, 9 and 10, at 1.00 | 294.98; 292.71; 298.63 | −3.96; 211.43; 215.39 | 236.82; 21.43; −32.17 | 0.482; 0.417 | 165.1 | 1.99; 2.12; 1.79 | 1.97; 1.41; 2.88 |
| The step on the baseline: this run less `fixed` | −0.51; −0.58; −0.40 | −0.53; −0.52; +0.02 | −0.15; −0.17; −0.43 | +0.004; +0.002 | −9.9 | −0.03; +0.01; −0.09 | −0.03; −0.02; −0.05 |
| The three settings under the physics' step: `nofactors_dyn` less this run | −3.11; −3.44; −2.57 | −2.64; −4.34; −1.70 | −2.70; −1.01; −3.71 | +0.005; −0.009 | −52.5 | −0.35; −0.48; −0.14 | −0.36; −0.38; −0.32 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

Beside `fixed` this run is 0.51 K colder over years 9 and 10 (0.58 K over land, 0.40 K over sea) and its net flux 0.53
W/m² lower: it absorbs 0.52 W/m² less sunlight, with a cloud's shortwave effect 0.43 W/m² stronger, and sends the same
infrared to space (+0.02 W/m²) from a surface half a kelvin colder. It holds 9.9 kg/m² less vapour, and its rain
differs by −0.027 mm/day over the globe, inside twice the yearly spread, with −0.088 mm/day over sea. The cover by
level stays within 0.005 of `fixed` on every level. Beside this run `nofactors_dyn` is 3.11 K colder, absorbs 4.34
W/m² less sunlight under a shortwave effect 3.71 W/m² stronger, rains 0.35 mm/day less and holds 53 kg/m² less vapour.
The relative humidity at σ 0.437 between 90° S and 60° S stays between 0.45 and 0.48 through the ten years, as in
`fixed` (0.44 to 0.48), and no band's net flux moves by more than 1.4 W/m² from one year to the next from year 4 on.
No yearly mean of a cell holds sea ice or snow.

| Level, σ | Cloud cover: `fixed`; this run; `nofactors_dyn` | Temperature, K: `fixed`; this run; `nofactors_dyn` |
|---|---|---|
| 0.038 | 0.017; 0.017; 0.018 | 163.9; 163.3; 159.2 |
| 0.119 | 0.251; 0.249; 0.233 | 188.2; 187.5; 181.4 |
| 0.211 | 0.177; 0.181; 0.195 | 216.4; 215.5; 208.4 |
| 0.317 | 0.059; 0.059; 0.070 | 240.4; 239.6; 232.7 |
| 0.437 | 0.016; 0.017; 0.020 | 259.0; 258.3; 252.3 |
| 0.567 | 0.002; 0.002; 0.004 | 272.1; 271.6; 266.6 |
| 0.686 | 0.002; 0.003; 0.003 | 280.0; 279.5; 275.5 |
| 0.768 | 0.013; 0.012; 0.036 | 284.6; 284.1; 280.3 |
| 0.818 | 0.028; 0.028; 0.049 | 287.4; 287.0; 283.3 |
| 0.855 | 0.028; 0.029; 0.039 | 289.6; 289.2; 285.6 |
| 0.889 | 0.022; 0.023; 0.032 | 291.5; 291.1; 287.7 |
| 0.924 | 0.020; 0.022; 0.033 | 293.3; 292.9; 289.6 |
| 0.954 | 0.011; 0.012; 0.007 | 294.8; 294.4; 291.2 |
| 0.977 | 0.005; 0.005; 0.002 | 296.1; 295.6; 292.5 |
| 0.994 | 0.004; 0.005; 0.006 | 296.7; 296.2; 293.1 |

**The winds** [calc]. The oscillation study's reduction scripts, copied unchanged and held to their recorded hashes,
read this run's raw output; the earlier runs' figures are the study's own.

| Run | Polar wave at σ 0.119, 86° N; 86° S: the part drifting once in 9.43 years, m/s | Its steady part, m/s | Range of the wave's size, m/s | Northern jet, `jet.north`, years 1 to 10, m/s | Range of the cells' difference, 10⁹ kg/s | Northern; southern cell in year 10, 10⁹ kg/s |
|---|---|---|---|---|---|---|
| `fixed` | 1.22; 1.20 | 6.3; 9.7 | 2.63; 2.81 | 17.1 to 18.2 | 9.45 | 45; 51 |
| `fixed_dyn` | 0.13; 0.13 | 7.9; 8.3 | 1.07; 1.00 | 18.1 to 19.2 | 6.72 | 47; 51 |
| `nofactors` | 6.00; 11.26 | 11.2; 2.7 | 14.96; 9.01 | 4.2 to 22.1 | 139.72 | 54; 117 |
| `nofactors_dyn` | 0.16; 0.17 | 11.1; 10.3 | 2.16; 2.04 | 17.4 to 20.8 | 12.74 | 68; 78 |

Prediction 5 holds: the part of the polar wave that drifts once in 9.426 years reads 0.131 m/s at 86° N and 0.128 m/s
at 86° S, against a bound of 0.6 m/s, the 1.22 and 1.20 of `fixed` and the 0.13 and 0.20 of the baseline under the
physics' step and the earlier table; with a third part at the orbit's year the fit gives 0.132 and 0.128 m/s. By the
rules the baseline's own weak swing is absent under the fix. The ranges of the running yearly mean agree: the wave's
size ranges over 1.07 and 1.00 m/s at the two poles where `fixed` ranged over 2.63 and 2.81, the cells' difference
over 6.72 × 10⁹ kg/s against 9.45, and the passing eddies' energy in the north over 0.15 J/kg against 0.40; the jets
range over 1.34 and 1.00 m/s, as in `fixed` (1.20 and 1.06). On the sixths themselves the wave holds 0.96 and 1.02 m/s
fixed in the dynamics' frame under the physics' step, a part that meets the Sun once an orbit, beside a steady part of
7.88 and 8.26 m/s. Prediction 6 holds: the northern jet reads 18.1 to 19.2 m/s through the ten years, where `fixed`
read 17.1 to 18.2. The two cells of the baseline keep their size under the fix, 47 and 51 × 10⁹ kg/s in year 10
against 45 and 51, where the three settings hold 68 and 78.

**The baseline at full light, and for later runs** [calc; int]. The year-end rule asked for a higher scale in every
year, by 0.022 to 0.069, and the bound held the scale at 1.00; year 10 stands 2.31 K below 300.31 K, outside the band.
Those two parts of prediction 8 hold; its third fails: the level by the run's own line is 297.07 K, 3.24 K below the
design temperature, where 297.2 to 298.2 K was predicted, and the borrowed feedbacks of 0.80 to 1.88 W/m² per kelvin
give 296.5 to 297.4 K. For 300.31 K the tenth year implies a scale of 1.017 to 1.028, beyond the shield's light, a
calculation. Under the common clock the baseline therefore stands and heads about half a kelvin to a kelvin further
from the design temperature than `fixed`, which headed for 298.25 K. `fixed_dyn` is the baseline of the Open Moon's
GCM runs under the common clock at full light and under the fitted table: 298.00 K in year 10 (298.09 K over years 9
and 10), 2.34 mm/day of rain (2.60 over land, 1.93 over sea), a cover of 0.478, 22.44 and −28.45 W/m² of the cloud's
two effects and 218 kg/m² of vapour. It runs without a break (prediction 4 holds: yearly changes of the net flux of
+0.73, +0.61, +0.21, +0.16, −0.15, −0.02, +0.28 W/m² from year 4 on; relative humidity at σ 0.437 between 90° S and
60° S of 0.48, 0.48, 0.47, 0.47, 0.45, 0.47 in years 5 to 10), and it keeps its jet and its cells (prediction 6 holds:
the northern jet at 18.1 to 19.2 m/s, the cells' difference ranging over 6.7 × 10⁹ kg/s). It is a baseline in
adjustment: it cools 0.19 K in its last year where `fixed` cooled 0.11 K.

**The grading and its reading** [int]. By the rules: predictions 1, 3 and 7 hold and prediction 2 fails, so the grade
is the second, prediction 2 or 7 failing, in its part on the response: the step itself weakens the baseline's response
as its own line reads it, a cost of the standard on the baseline, handed back with its size (1.88 to 1.06 W/m² per
kelvin; a level 1.18 K lower). The other statements of the first grade stand: the step's own share is small (0.56 K),
the cooling belongs to the three settings (3.30 K under one clock), and the clear sky keeps its rate. Prediction 5
holds, so no drift at the old clock remains. Predictions 4 and 6 hold; prediction 8 holds in its rule and its band and
fails in its level, with prediction 2. The common clock costs the baseline about half a kelvin in ten years and leaves
it settling more slowly: its net flux stops rising after year 6 while it still cools about 0.2 K a year, and the line
that follows reads a level about a kelvin below that of `fixed`. Between the first and the last year the two
baselines' net fluxes gain 1.61 and 1.79 W/m² per kelvin, so the difference lies in the later years, and ten years
leave it an estimate. Whether a part of the difference in the later years is the swing of `fixed` itself, whose
drifting wave of 1.2 m/s is absent here, is unread.

**Limits.** One realization of the run, ten model years from one start; the yardstick is `base`'s spread under another
table. All four runs are still adjusting in year 10, so each share is a difference of adjusting runs, and each line
over years 3 to 10 an estimate; the refit run's line read its level 0.9 K low. Ten model years hold one period of the
old beat; later years are unread. The three settings change together between the two baselines and the two other runs.
The table's test is outside the approval, so the table's standing on this run's state is unread. The clear-sky codes
hold one step in 143 (C29), the humidity is a held field (A10) and the relative humidity is reckoned over liquid at
every temperature (B20).

**What follows for the Open Moon's design run** [int; prop]. The square assigns the readings of section 34. The
cooling of the configuration at full light under the fitted table belongs to the three settings: 3.3 K in year 10
under one clock, growing 0.3 to 0.5 K a year. The weak response belongs to both: by the lines the step lowers the
baseline's from 1.88 to 1.06 W/m² per kelvin and the three settings lower it further to 0.38, while between years 1
and 10 the step's part is 0.18 and the settings' 1.03 W/m² per kelvin. The step's own share of the surface is the half
kelvin that A14's sizing gave. `fixed_dyn` is the baseline for later Open Moon GCM runs under the standard of 10
December; beside 300.31 K it stands 2.3 K low in year 10 and heads for about 297 K by its own line, where `fixed`
headed for 298.2 K. Two matters go to the author:

- The standard's cost on the baseline: under the physics' step the baseline's own line reads 1.06 W/m² per kelvin
  against 1.88 and a level 1.2 K lower, where the gains between years 1 and 10 differ by 0.18 W/m² per kelvin alone.
  The options: keep the standard, with `fixed_dyn` as the baseline and this cost stated (no machine cost); or read the
  level more firmly first by a continuation of `fixed_dyn` to year 20, about 31 minutes on 4 processes and 2.7 GB,
  which would settle whether the slower settling lasts.
- Whether the corrected damping and the nonlocal boundary layer stand in the design run at full light, now that their
  cooling of 3.3 K stands under one clock: the question of sections 31 and 34, with the same options.

The table's test lies outside this run's approval and is left out; it waits on the author's word. The same rows held
at the top of the end state of `fixed`, half a kelvin warmer. No run is proposed as the next step; each run named here
waits on the author's word. Three would each settle a part:

- A continuation of `fixed_dyn` to year 20: about 31 minutes on 4 processes and 2.7 GB.
- The two settings apart under the physics' step, the corrected damping alone and the nonlocal boundary layer alone:
  two runs of ten model years, about 31 minutes and 2.7 GB each.
- The table's test on this run's state: about 3.5 minutes and 15.7 GB for the rerun with snapshots and 8 to 14 minutes
  for the reference pass.

## 36. The clear sky's weak response on the runs' own columns, 10 December 2026

Section 34's run `nofactors_dyn` cools 6.07 K in ten years while its clear-sky outgoing infrared falls 6.05 W/m², 1.0
W/m² per kelvin, where the reference gives 1.75 to 1.79 W/m² per kelvin on the known column between 270 and 300 K.
That weakness belongs either to the columns, as the model produced them, or to the scheme with its table, whose error
against the reference would then move as the columns leave the state the table was fitted on. This section passes the
runs' own columns through the off-line copy of PlaSim's longwave and through the reference radiation model, at years 1
and 10 of four runs under the table of rows held fixed: `nofactors_dyn`, `fixed`, `nofactors` and `fixed_dyn`, the
baseline on the physics' step, whose ten years ended while this reading ran. The rules were committed alone before any
column was computed (`130a4d0`; `lab/validation/clear_sky_response_rules.json`, with the readings in
`clear_sky_response.json`). No model ran. The lab gains one module, `python/climate/gcm/longwave_response.py`, which
forms the mixed columns and the parts of a change, with its tests.

**The rules** [read]. For a run and a year, M is the model's own clear-sky outgoing infrared (code 104); C the copy
with the curved air's escape and the run's table; S the copy with the table and without the escape; A = C − S, the
curved air's escape; R the reference, the correlated-k model under the power lay-out on eight sublayers; and E = R −
S, positive where the scheme with its table sends too little to space. The verdict rests on D = E(year 10) − E(year 1)
in `nofactors_dyn`, the fall of S less the fall of R. Where D stays within 1.0 W/m², twice the 0.5 W/m² taken as the
reference's uncertainty of a change, the weak response is the columns' and the table stands; where it reaches 2.5
W/m², the lab's bound for a table at the top, the response is the scheme's and the table is refitted or extended
before a further run is read for the design temperature; between the two, or where the closure C − M over every column
passes 0.3 W/m² or the standard error of D passes 0.3 W/m², the verdict is undecided. M, C and S are formed on every
column of a year; the reference is passed on a sample of 2,048 columns, each cell of the grid once over 17 records
spread through the year, with the same cells and records in both years.

**The states and the closure** [calc; int]. A record's clear-sky codes belong to its last step, so the state at that
step is an estimate: the surface temperature from code 107, the air temperature and the surface pressure as the mean
of the record and the next, and the humidity renewed 3 steps before the step. The rules placed that humidity in the
record's own field, as the lab's reader does, and on those states the closure failed: C − M read +0.61 and +0.65 W/m²
in years 1 and 10 of `nofactors_dyn` and 0.60 to 0.70 W/m² in the forty years of the four runs, with 10.6 to 11.2 W/m²
root mean square by column. By record the whole offset lay in the first record of each yearly segment, +86.3 and +73.1
W/m², whose humidity gives a vapour column of 6.2 kg/m² beside the 295.2 of code 230; the records after it averaged
−0.12 and +0.04 W/m². Defect A10 records the cause: the mean output adds the held humidity at every step and the
restart leaves it out, so that with a renewal 3 steps before each record's last step a record holds 139 parts in 142
of the field renewed 146 steps before its last step, and a segment's first record 3 parts in 142 of its vapour. The
field the rules name therefore fills the record after. The states were formed again with it, 118 a year on the same
sample of records and cells, and the sixteen passes were repeated. On this second form C − M reads −0.06 and −0.06
W/m² (1.76 and 1.72 by column), the falls of C and M agree within 0.004 W/m², and the forty years of the four runs
close between −0.09 and −0.04 W/m². The closure holds, and the verdict is read on the second form. Two readings stand
beside it: the first form's, and that of the state at each year's last step, rebuilt from the year's restart with the
last record's codes, one step of 2,048 columns on which C − M reads −0.04 and −0.09 W/m² (0.65 and 1.13 by column).
The reader's branch that took a record's own field (`longwave_state.nearest_renewal`) was a defect of the lab's code,
found here and fixed in the commit that follows the reading (defect log C30). Its default refuses a lunar run, the
lunar readings of sections 22 to 25, 27 and 29 stand on own-step snapshots, and the Earth control's readings took the
record after already, so the first form here is the one use of that branch. With `within = 3` the fixed reader returns
−0.06 and −0.06 W/m² on the stored output of the two years.

**The verdict** [calc]. Falls are year 1 less year 10, W/m²; D is the fall of S less the fall of R on the paired
sample.

| Run | Every column: surface cooling, K; fall of M; fall of C less fall of M | Fall of S; of A | The sample: fall of S; of R | D ± its standard error; over land; over sea | Fall of R per kelvin; of S | Year-end states: cooling, K; fall of S; of R | D ± its standard error | First form: D ± its standard error |
|---|---|---|---|---|---|---|---|---|
| `nofactors_dyn` | 6.07; 6.05; −0.004 | 3.30; 2.75 | 3.31; 3.09 | +0.22 ± 0.08; −0.01; +0.59 | 0.51; 0.55 | 6.14; 3.13; 3.11 | +0.02 ± 0.18 | +0.22 ± 0.06 |
| `fixed` | 2.175; 3.38; −0.017 | 2.25; 1.11 | 2.17; 1.85 | +0.32 ± 0.06; +0.32; +0.32 | 0.86; 1.01 | 1.97; 1.70; 1.47 | +0.23 ± 0.14 | +0.30 ± 0.07 |
| `nofactors` | 6.76; 3.26; +0.018 | 0.25; 3.03 | 0.17; 0.72 | −0.55 ± 0.06; −0.66; −0.38 | 0.11; 0.03 | 7.16; 0.18; 0.73 | −0.55 ± 0.22 | −0.37 ± 0.05 |
| `fixed_dyn` | 2.59; 3.54; −0.005 | 2.23; 1.30 | 2.39; 2.05 | +0.34 ± 0.07; +0.26; +0.46 | 0.79; 0.92 | 2.42; 1.39; 1.24 | +0.15 ± 0.17 | +0.42 ± 0.05 |

By the rules the verdict is the columns'. In `nofactors_dyn` D reads +0.22 W/m² with a standard error of 0.08 (−0.01
over land, +0.59 over sea; +0.36 and +0.10 on two halves of the records): the scheme with its table falls 0.22 W/m²
more than the reference across 6.05 K of surface cooling. The reference itself falls 3.09 W/m² on those columns, 0.51
W/m² per kelvin, and the scheme 3.31, 0.55 per kelvin. The first form gives +0.22 ± 0.06 and the year-end states +0.02
± 0.18, so that the three readings of the run agree within 0.20 W/m². The three other runs give +0.32, −0.55 and +0.34
W/m², each within the lower threshold, across coolings of 2.0 to 7.2 K; over the eight readings of the four runs D
ranges from −0.55 to +0.34 W/m². In `nofactors`, which holds its break of year 7 between the two years, the reference
falls 0.72 W/m² over 6.75 K and the scheme 0.17: there the drying returns nearly all that the cooling takes (+8.56
against −8.73 W/m² in the scheme's parts).

**The table on the sixteen states** [calc]. Each state holds 2,048 columns and a pass of the reference; W/m².

| Run and state | Surface, K | M | S | R | E at the top: every column; land; sea | Largest E in a layer: land; sea (σ) | Layers beyond 2.5 W/m², land or sea |
|---|---|---|---|---|---|---|---|
| `nofactors_dyn`, year 1, the sample | 300.78 | 242.45 | 224.765 | 224.61 | −0.15; −0.11; −0.22 | −0.6 (0.889); −0.7 (0.889) | 0 |
| `nofactors_dyn`, year 10, the sample | 294.73 | 236.365 | 221.46 | 221.52 | +0.07; −0.12; +0.37 | −5.0 (0.994); +4.2 (0.437) | 8 |
| `nofactors_dyn`, end of year 1 | 300.335 | 241.63 | 224.18 | 224.41 | +0.23; +0.11; +0.42 | −1.0 (0.924); −0.8 (0.889) | 0 |
| `nofactors_dyn`, end of year 10 | 294.20 | 236.02 | 221.06 | 221.30 | +0.25; −0.07; +0.75 | −5.3 (0.994); +4.1 (0.437) | 9 |
| `fixed`, year 1, the sample | 300.73 | 242.94 | 224.93 | 224.85 | −0.07; −0.08; −0.06 | +0.5 (0.119); +0.8 (0.119) | 0 |
| `fixed`, year 10, the sample | 298.57 | 239.64 | 222.76 | 223.00 | +0.25; +0.24; +0.26 | −1.8 (0.954); −2.0 (0.924) | 0 |
| `fixed`, end of year 1 | 300.37 | 242.32 | 224.34 | 224.73 | +0.38; +0.38; +0.39 | +1.2 (0.994); −0.7 (0.889) | 0 |
| `fixed`, end of year 10 | 298.40 | 239.67 | 222.65 | 223.26 | +0.61; +0.52; +0.77 | −1.9 (0.954); −2.2 (0.924) | 0 |
| `nofactors`, year 1, the sample | 300.92 | 242.46 | 224.68 | 224.58 | −0.10; −0.16; −0.01 | −0.8 (0.889); −0.6 (0.889) | 0 |
| `nofactors`, year 10, the sample | 294.17 | 239.23 | 224.51 | 223.86 | −0.65; −0.82; −0.39 | −5.8 (0.994); +4.8 (0.437) | 7 |
| `nofactors`, end of year 1 | 300.54 | 241.72 | 224.17 | 224.35 | +0.18; +0.09; +0.32 | −1.0 (0.924); −0.8 (0.889) | 0 |
| `nofactors`, end of year 10 | 293.39 | 238.62 | 223.99 | 223.62 | −0.37; −0.67; +0.11 | −6.1 (0.994); +4.5 (0.437) | 7 |
| `fixed_dyn`, year 1, the sample | 300.61 | 242.96 | 225.03 | 224.98 | −0.04; −0.03; −0.06 | +0.5 (0.119); −0.5 (0.855) | 0 |
| `fixed_dyn`, year 10, the sample | 298.02 | 239.37 | 222.64 | 222.93 | +0.29; +0.23; +0.40 | −1.9 (0.954); −2.6 (0.954) | 1 |
| `fixed_dyn`, end of year 1 | 300.20 | 241.92 | 224.02 | 224.47 | +0.44; +0.43; +0.47 | +1.2 (0.994); +0.7 (0.119) | 0 |
| `fixed_dyn`, end of year 10 | 297.78 | 239.40 | 222.63 | 223.23 | +0.59; +0.47; +0.79 | +2.0 (0.889); −2.6 (0.954) | 1 |

At the top the table holds on each of the sixteen states: E stays between −0.82 and +0.79 W/m² over every column, over
land and over sea, against the lab's bound of 2.5. On year 10 of `fixed` the sample of the records reads +0.25 W/m²
(+0.24 over land, +0.26 over sea) where section 27's test on the 122,880 columns of the own-step snapshots read +0.17
(+0.09; +0.29), and a like sample drawn from those snapshots reads +0.17: the estimate of the state and the sample
together move E by 0.08 W/m². A year-end state, one step of a year, reads +0.61 W/m² there. By layer the table strays
as the state leaves the fitted one. In year 1, within 0.7 K of the 300.2 K of the held state the table was fitted on,
the largest mean residual of a layer is 0.8 W/m² in the four runs. In year 10 of `nofactors_dyn` it reaches −5.0 W/m²
at σ 0.994 over land and +4.2 at σ 0.437 over sea, with 8 of the fifteen layers beyond 2.5 W/m² over land or sea;
`nofactors` reads −5.8 and +4.8 in the same layers, and the two baselines, 2.2 and 2.6 K below their first year, −1.8
and −2.0, and −1.9 and −2.6. Section 25 found 5.8 to 7.1 W/m² in the worst layer 5 K from the fitted state; the two
cooled runs stand near it, with residuals of both signs that sum to the small E at the top.

**The parts of the change** [calc; int]. In `nofactors_dyn`, on the paired columns of the sample; negative where the
outgoing infrared falls. A layer whose temperature is exchanged keeps its relative humidity over liquid, and a layer
whose relative humidity is exchanged keeps its temperature.

| Part of the change of the outgoing infrared, W/m² | The reference: every column of the sample | Land | Sea | The scheme with its table: the sample | Every column of the records |
|---|---|---|---|---|---|
| The change, year 1 to year 10 | −3.09 | −3.37 | −2.64 | −3.31 | −3.30 |
| Temperature at held relative humidity: the surface, the fifteen layers and the surface pressure (two-sided) | −7.18 | −7.72 | −6.31 | −7.70 | −7.72 |
| Relative humidity of the fifteen layers (two-sided) | +4.09 | +4.36 | +3.66 | +4.39 | +4.42 |
| Alone, from year 1: the surface temperature | −0.76 | −0.90 | −0.54 | −0.03 | −0.03 |
| Alone: the fourteen layers below the top one, with the surface pressure, at held relative humidity | −4.27 | −4.44 | −3.99 | −5.62 | −5.64 |
| Alone: the top layer, the air above the tropopause | −0.74 | −0.76 | −0.71 | −0.95 | −0.95 |
| The interaction of the temperature's three parts | −1.11 | −1.265 | −0.86 | −0.96 | −0.96 |
| Alone: relative humidity of the three layers above σ 0.26 | −0.17 | +0.02 | −0.48 | +0.06 | +0.07 |
| Alone: relative humidity of the three layers from σ 0.26 to 0.63 | +3.36 | +3.36 | +3.35 | +3.62 | +3.59 |
| Alone: relative humidity of the nine layers below σ 0.63 | +1.12 | +1.23 | +0.95 | +0.81 | +0.82 |
| The interaction of the humidity's three parts | +0.08 | +0.10 | +0.05 | +0.05 | +0.08 |

| Layer, σ | Cooling, K | Relative humidity: year 1; year 10 | The scheme's change from the layer's temperature alone, W/m² | From its relative humidity alone |
|---|---|---|---|---|
| 0.038 | 7.9 | 0.28; 0.24 | −0.95 | 0.00 |
| 0.119 | 9.5 | 0.54; 0.56 | +0.04 | +0.05 |
| 0.211 | 11.3 | 0.52; 0.57 | +1.12 | +0.085 |
| 0.317 | 11.3 | 0.42; 0.40 | −0.77 | +0.85 |
| 0.437 | 9.8 | 0.50; 0.38 | −1.79 | +1.62 |
| 0.567 | 7.9 | 0.59; 0.48 | −0.81 | +1.00 |
| 0.686 | 6.6 | 0.63; 0.54 | −0.58 | +0.455 |
| 0.768 | 6.0 | 0.67; 0.62 | −0.48 | +0.15 |
| 0.818 | 5.7 | 0.69; 0.64 | −0.45 | +0.07 |
| 0.855 | 5.5 | 0.69; 0.64 | −0.46 | +0.045 |
| 0.889 | 5.4 | 0.69; 0.66 | −0.48 | +0.02 |
| 0.924 | 5.5 | 0.70; 0.70 | −0.35 | +0.005 |
| 0.954 | 5.8 | 0.69; 0.71 | −0.18 | 0.00 |
| 0.977 | 6.0 | 0.67; 0.70 | −0.07 | 0.00 |
| 0.994 | 6.3 | 0.68; 0.71 | −0.02 | 0.00 |

The reference's change of −3.09 W/m² is a fall of 7.18 W/m² from the temperature at held relative humidity, 1.19 W/m²
per kelvin of the surface, of which the relative humidity returns 4.09, 57%. The two parts read −6.88 and +4.39 from
year 1's columns and −7.47 and +3.80 from year 10's. The return is the middle air's: the three layers from σ 0.26 to
0.63 give +3.36 W/m² and the nine below +1.12, as the relative humidity falls from 0.50 to 0.38 at σ 0.437, from 0.59
to 0.48 at σ 0.567 and from 0.63 to 0.54 at σ 0.686, while it rises by 0.02 to 0.03 in the three lowest layers. The
vapour column falls from 269 to 162 kg/m²; at held relative humidity it would stand at 174, so the cooling at held
relative humidity removes 88% of the vapour lost and the change of relative humidity 12%, and that smaller part,
placed in the middle air, returns 57% of the temperature's fall. Of the temperature's parts the surface gives −0.76
W/m², the fourteen layers below the top one −4.27, the top layer −0.74 and their interaction −1.11: the air cools more
than the surface, by 11.3 K at σ 0.317 against 6.1 K. The top layer stands for the air above the tropopause, the lapse
first falling below half the dry adiabat between σ 0.038 and 0.119 in 99.8% and 100.0% of the columns of years 1 and
10. On the year-end states the reference's change of −3.11 W/m² divides into −6.95 and +3.84. The scheme with its
table divides its −3.31 W/m² into −7.70 and +4.39, close to the reference in each, by another route: it passes −0.03
W/m² of the surface's cooling to space where the reference passes −0.76, and gives the air below the top layer −5.62
where the reference gives −4.27.

**The curved air's escape** [calc; int]. Over every column of the records the model's own figure falls 6.05 W/m²
across 6.07 K, 1.00 W/m² per kelvin. The scheme with its table gives 3.30 of it, 0.54 per kelvin, and the curved air's
escape 2.75, 0.45 per kelvin and 45% of the fall: A falls from 17.65 to 14.90 W/m², by 15.6%, as patch 07 scales each
layer's share of the ledger with its temperature to the fourth power. In the three other runs it gives 1.11, 3.03 and
1.30 W/m², 0.51, 0.45 and 0.50 per kelvin. The reference is plane-parallel and holds no such term, so this part of the
response is sized here and judged by nothing. The ledger was computed on the design column, and
`notes/reference_radiation.md` (section 2, item 4) lists the scaling among its open points: it holds the escaping
spectrum and the absorber amounts fixed, while the Planck function's own sensitivity runs from about 2 in water's
rotation band to about 5 in the CO2 band and the window. The run's own line of 0.38 W/m² per kelvin (section 34) holds
this term. With it the clear sky that the model gives `nofactors_dyn` responds 2.0 times as strongly as the
reference's on the same columns.

**Limits.** The records' states are estimates at a record's last step: the air temperature and the surface pressure
are means of two intervals of 71.5 hours about the step, and the humidity holds 3 parts in 142 of the next renewal.
The closure sizes that at 1.76 W/m² root mean square by column. A year-end state is one step of 2,048 columns, one
step of tendencies later than the state its codes belong to. The clear-sky codes hold one step in 143 (C29), so 118
steps stand for a year. The reference is a calculation, plane-parallel, unread against its line-by-line model on
states cooler than 305 K, and it holds one temperature from the top full level up to 1 Pa. Its uncertainty for a
change across 6 K is taken as 0.5 W/m², an estimate. The curved air's escape lies outside the reference. The mixed
columns pair one year's weather with another's at the same cell and record; the two-sided split halves that bias and
the one-at-a-time parts carry it, with an interaction of −1.11 W/m² among the temperature's parts. The top layer
stands for the air above the tropopause; the fifteen levels hold no temperature minimum. The runs are in adjustment:
years 1 and 10 are two states of a cooling run. `nofactors` holds its break of year 7 between them. The verdict
concerns the top of the air in the global mean. By layer the table strays on the cooled states.

**What follows for the Open Moon's design run** [int; prop]. The weak fall of the clear sky is the columns'. On the
columns the model produced the reference falls 0.51 W/m² per kelvin, and the table follows it within 0.55 W/m² across
each of the four coolings. By the rules' decision the table therefore stands, no refit is asked before a further Open
Moon run of the GCM is read for the design temperature, and the next step is the attribution of the settings, to which
the drying of the middle air now belongs: what lowers the relative humidity between σ 0.26 and 0.63 as the
configuration cools returns 57% of the fall that the temperature gives at held relative humidity. Two matters wait on
the author's word, and neither is started here:

- The curved air's escape. It supplies 45% of the model's clear-sky response by a scaling that is unread away from the
  design column. A ledger of the longwave escape on the mean column of year 10 would show whether the escape falls as
  the scaling makes it; by the note's record a whole ledger costs about 37 minutes on 6 threads for its solve and 523
  s for its ledger step, and the longwave part alone less, unmeasured here.
- The table's layers. On the cooled states the table leaves up to 6.1 W/m² in a layer while it holds the top, so a
  reading of heating by level from those runs carries that error; a table fitted on the design run's own settled
  state, which section 28 supports, would remove it there.

## 37. The two decisions of 30 November apart under the physics' step, 10 December 2026

Section 35 read the three settings' share of the cooling under one clock at 3.30 K in year 10 and left it undivided
between the two decisions of 30 November: the corrected damping and the nonlocal boundary layer. Two runs divide it.
Each takes the inputs of `fixed_dyn` with one of the two as its one change: `damp_dyn` the corrected damping alone
(`NDAMPTIME = 1`, the top friction stated at 546.4 and 2,732 days), `pbl_dyn` the nonlocal boundary layer alone
(`NPBL = 1`). With `fixed_dyn`, which holds neither, and `nofactors_dyn`, which holds both, they close a square of
damping by boundary layer: the same start, build of 27 patches, table (rows held fixed, 2552a2e0…95e5, `NLWCEXP = 0`),
dynamics on the physics' step, sunlight scale of 1.00 and year-end rule, ten model years each. Their rules were
committed alone before either started (`f39913a`; the readings in `lab/validation/settings_apart.json`). Lab code and
model code are unchanged.

**Integrity** [code; calc]. Each folder differs from `fixed_dyn` in one file and from `nofactors_dyn` in the other, by
the stated lines alone:

| Run | File changed from `fixed_dyn` | Lines in `fixed_dyn` | Lines in the run | File differing from `nofactors_dyn` |
|---|---|---|---|---|
| `damp_dyn` | `plasim_namelist` | `NDAMPTIME = 0`; `TFRC = 1728000.0,8640000.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0` | `NDAMPTIME = 1`; `TFRC = 47208960.0,236044800.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0` | `fluxmod_namelist`, by the three lines of the boundary layer |
| `pbl_dyn` | `fluxmod_namelist` | the three lines absent | `NPBL = 1`; `NPBLCG = 1`; `NPBLENT = 1` | `plasim_namelist`, by the lines of `NDAMPTIME` and `TFRC` |

In each of the ten years both runs echo `NDYNSTEP = 1`, `NPBLCG = 1`, `NPBLENT = 1`, ZICEWF = 1 and ZICERF = 1 on each
of the fifteen levels, `NLWCORR = 1`, `NLWCEXP = 0` and GSOL0 = 1236.1201775833852, and print a dynamics step of
1800.000 s beside a timestep of 30.000 minutes. `damp_dyn` echoes `NDAMPTIME = 1`, TFRC = 47208960 and 236044800 on
the two top levels and `NPBL = 0`; `pbl_dyn` echoes `NDAMPTIME = 0`, TFRC = 1728000 and 8640000 and `NPBL = 1`
(integrity.py; out/damp_dyn_integrity.json, out/pbl_dyn_integrity.json). The twenty segments ended with exit status 0
and no Abort_Message, and every field read is finite. No yearly mean of a cell holds snow or sea ice. The coldest
surface of any output reads 283.0 K in `damp_dyn` and 285.7 K in `pbl_dyn`. The oscillation study's seven scripts
stand in agents/settings_apart/hunt/scripts at the hashes of its record; its reductions read the ten raw files of each
run, 120 records each, with every field finite and no sea ice or snow, and their global yearly means agree with this
work's yearly reductions within 1e-6 K, 1e-6 W/m² and 0.001 of relative humidity.

**The course** [code; calc]. The rule asked for a higher scale in every year of both runs and the bound held them at
1.00. The effects of the surface are differences of runs: the damping alone, `damp_dyn` less `fixed_dyn`; the layer
alone, `pbl_dyn` less `fixed_dyn`; both, `nofactors_dyn` less `fixed_dyn`.

| Year | `fixed_dyn`: surface, K; net flux at the top, W/m² | `damp_dyn`: surface, K; net flux, W/m² | `pbl_dyn`: surface, K; net flux, W/m² | `nofactors_dyn`: surface, K; net flux, W/m² | The damping alone, K | The layer alone, K | Their sum, K | Both, K | Both beyond the sum, K |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 300.59; −5.35 | 300.76; −6.27 | 300.60; −5.76 | 300.76; −7.32 | +0.17 | +0.01 | +0.18 | +0.17 | −0.01 |
| 2 | 300.00; −3.87 | 300.10; −4.94 | 300.02; −4.20 | 300.03; −6.20 | +0.10 | +0.02 | +0.12 | +0.04 | −0.08 |
| 3 | 299.57; −3.00 | 299.49; −4.71 | 299.54; −3.63 | 299.28; −5.82 | −0.08 | −0.03 | −0.11 | −0.29 | −0.18 |
| 4 | 299.18; −2.27 | 298.91; −4.20 | 299.07; −2.93 | 298.54; −5.10 | −0.28 | −0.11 | −0.39 | −0.64 | −0.25 |
| 5 | 298.91; −1.66 | 298.41; −3.30 | 298.72; −2.47 | 297.85; −4.93 | −0.50 | −0.19 | −0.69 | −1.06 | −0.37 |
| 6 | 298.72; −1.45 | 298.03; −2.99 | 298.42; −1.99 | 297.19; −4.46 | −0.69 | −0.30 | −0.99 | −1.53 | −0.54 |
| 7 | 298.57; −1.29 | 297.58; −3.50 | 298.17; −1.81 | 296.53; −4.71 | −1.00 | −0.40 | −1.40 | −2.04 | −0.64 |
| 8 | 298.41; −1.45 | 297.12; −2.82 | 297.95; −1.66 | 295.87; −4.25 | −1.29 | −0.45 | −1.74 | −2.54 | −0.80 |
| 9 | 298.19; −1.46 | 296.66; −3.64 | 297.71; −1.63 | 295.27; −4.09 | −1.52 | −0.48 | −2.01 | −2.92 | −0.91 |
| 10 | 298.00; −1.18 | 296.14; −3.59 | 297.52; −1.51 | 294.69; −3.83 | −1.85 | −0.48 | −2.33 | −3.30 | −0.97 |

`pbl_dyn` follows `fixed_dyn` from a little below, −0.48 K in year 10, with a net flux that rises in every year, from
−5.76 to −1.51 W/m². `damp_dyn` parts from the baseline from year 3 on and cools 0.38 to 0.58 K a year through year
10, while its net flux rises to −2.99 W/m² by year 6 and then stays between −3.64 and −2.82 W/m². No run shows a
break: from year 4 on the largest yearly change of the net flux is 0.90 W/m² in `damp_dyn` and 0.70 in `pbl_dyn`. The
damping's effect grows by 0.19 to 0.33 K a year from year 3 on and shows no slowing; the layer's grows to 0.45 K by
year 8 and holds there (−0.45, −0.48, −0.48 K in years 8 to 10). What both hold beyond the sum grows with the
damping's effect, 0.37 K in year 5 and 0.97 K in year 10, 29% of both. Under the earlier table and the old clock the
same reading gave the damping 0.58 K, the layer 0.15 K and both 1.20 K over years 6 to 10, 0.46 K beyond the sum: the
three stand in the same order in year 10 here, the two single effects at about three times those sizes and the part
beyond the sum at about twice.

**The predictions** [calc]. Nine were fixed with their thresholds before the runs; all nine hold.

| Prediction | Predicted; expected | Found | Outcome |
|---|---|---|---|
| 1. The damping alone, year 10 below `fixed_dyn` | 1.2 to 3.3 K; 1.6 to 2.4 K | 1.85 K (296.14 K) | Holds |
| 2. The layer alone, year 10 beside `fixed_dyn` | Within 1.0 K; 0.1 to 0.6 K below | 0.48 K below (297.52 K) | Holds |
| 3. The damping the larger: `damp_dyn` below `pbl_dyn` | At least 1.0 K; 1.2 to 2.2 K | 1.37 K | Holds |
| 4. Both beyond the sum of the two | 0.3 to 2.0 K; 0.5 to 1.3 K | 0.97 K (3.30 K against 2.33 K) | Holds |
| 5. Relative humidity at σ 0.437, global mean, year 10 | `damp_dyn` at or below 0.45; `pbl_dyn` at or above 0.46 | 0.392; 0.501 | Holds |
| 6. The cells in year 10, 10⁹ kg/s | `damp_dyn` at least 15% above `fixed_dyn`'s 47.5 and 50.7; `pbl_dyn` within 15% | 66.9 and 67.5; 50.9 and 52.6 | Holds |
| 7. Net flux's gain per kelvin, years 1 to 10 | `damp_dyn` at or below 1.2 W/m²; `pbl_dyn` at or above 1.2 | 0.58; 1.38 | Holds |
| 8. Clear-sky outgoing infrared per kelvin, years 1 to 10 | `damp_dyn` at or below 1.2 W/m²; `pbl_dyn` at or above 1.2 | 0.94; 1.34 | Holds |
| 9. The common clock: drifting part at each pole; `jet.north`; range of `cell.diff` | At or below 0.6 m/s; at or above 15 m/s; below 30 × 10⁹ kg/s | `damp_dyn` 0.06 and 0.26 m/s, 18.6 to 21.7 m/s, 10.7; `pbl_dyn` 0.18 and 0.15 m/s, 17.9 to 18.6 m/s, 7.5 | Holds |

Each found value lies inside its threshold, and five lie outside the narrower range expected: the damping's middle air
reads 0.392 at σ 0.437 against an expected 0.40 to 0.44, its gain 0.58 against 0.6 to 1.0, its clear-sky rate 0.94
against 0.95 to 1.15 and its drifting part at 86° N 0.06 m/s against 0.1 to 0.3, and the layer's northern cell reads
50.9 × 10⁹ kg/s against 42 to 50.

**Which decision cools, and whether the two add** [calc]. The corrected damping. In year 10 `damp_dyn` stands at
296.14 K, 1.85 K below the 298.00 K of `fixed_dyn` (prediction 1 holds: 1.2 to 3.3 K, expected 1.6 to 2.4), and
`pbl_dyn` at 297.52 K, 0.48 K below (prediction 2 holds: within 1.0 K, expected 0.1 to 0.6); `damp_dyn` is the colder
of the two by 1.37 K (prediction 3 holds: at least 1.0 K). By year the damping's effect runs +0.17, +0.10, −0.08,
−0.28, −0.50, −0.69, −1.00, −1.29, −1.52, −1.85 K and the layer's +0.01, +0.02, −0.03, −0.11, −0.19, −0.30, −0.40,
−0.45, −0.48, −0.48 K. The damping's run cools 0.38, 0.45, 0.46, 0.46, 0.52 K a year over years 5 to 10 with a net
flux of −3.30, −2.99, −3.50, −2.82, −3.64, −3.59 W/m² from year 5 on, where the layer's run cools 0.30, 0.24, 0.22,
0.25, 0.19 K a year as its net flux rises from −2.47 to −1.51 W/m². They pass their sum. The two single coolings sum
to 2.33 K in year 10, and both together hold 3.30 K: 0.97 K beyond the sum, a part that grows in every year (−0.01,
−0.08, −0.18, −0.25, −0.37, −0.54, −0.64, −0.80, −0.91, −0.97 K). Prediction 4 holds (0.3 to 2.0 K, expected 0.5 to
1.3). Read as the layer's effect in each state of the damping, the layer adds 0.48 K on the baseline and 1.45 K beside
the corrected damping; read as the damping's, 1.85 K alone and 2.82 K beside the layer. Over years 9 and 10 the sum
and both read −2.17 and −3.11 K at the surface, −0.26 and −0.35 mm/day of rain, −44 and −53 kg/m² of vapour and −3.23
and −4.34 W/m² of absorbed sunlight.

**The middle air and the cells** [calc]. The damping dries the middle air and strengthens the cells; the layer does
neither. Global mean relative humidity at σ 0.317, 0.437 and 0.567, year 1 and year 10: `fixed_dyn` 0.47, 0.50, 0.56
and 0.46, 0.49, 0.53; `damp_dyn` 0.41, 0.47, 0.56 and 0.38, 0.39, 0.47; `pbl_dyn` 0.47, 0.52, 0.58 and 0.46, 0.50,
0.53; `nofactors_dyn` 0.42, 0.50, 0.58 and 0.39, 0.38, 0.48. Prediction 5 holds: at σ 0.437 in year 10 `damp_dyn`
reads 0.392, at or below 0.45, and `pbl_dyn` 0.501, at or above 0.46 and above the baseline's 0.491. Between 90° S and
60° S the same level reads 0.36 in `damp_dyn` and 0.47 in `pbl_dyn` in year 10, beside the 0.47 of `fixed_dyn` and the
0.37 of `nofactors_dyn`; by band from 90° S to 90° N the level reads 0.42, 0.42, 0.52, 0.52, 0.44, 0.45 in year 1 of
`damp_dyn` and 0.36, 0.33, 0.42, 0.44, 0.37, 0.40 in year 10, a fall in each of the six bands, and 0.49, 0.49, 0.57,
0.57, 0.48, 0.47 and 0.47, 0.46, 0.55, 0.55, 0.46, 0.47 in `pbl_dyn`. The northern and the southern cell, year 1 and
year 10, in 10⁹ kg/s: `fixed_dyn` 42 and 42, then 47 and 51; `damp_dyn` 45 and 51, then 67 and 67; `pbl_dyn` 40 and
43, then 51 and 53; `nofactors_dyn` 44 and 58, then 68 and 78. Prediction 6 holds: under the damping both cells stand
41% and 33% above the baseline's in year 10, and under the layer 7% and 4%.

| Run | Relative humidity at σ 0.317; 0.437; 0.567, global mean: year 1 | Year 10 | At σ 0.437 by band, 90° S to 90° N, year 10 | Northern; southern cell, 10⁹ kg/s: year 1 | Year 10 |
|---|---|---|---|---|---|
| `fixed_dyn` | 0.47; 0.50; 0.56 | 0.46; 0.49; 0.53 | 0.47; 0.45; 0.53; 0.54; 0.45; 0.44 | 42; 42 | 47; 51 |
| `damp_dyn` | 0.41; 0.47; 0.56 | 0.38; 0.39; 0.47 | 0.36; 0.33; 0.42; 0.44; 0.37; 0.40 | 45; 51 | 67; 67 |
| `pbl_dyn` | 0.47; 0.52; 0.58 | 0.46; 0.50; 0.53 | 0.47; 0.46; 0.55; 0.55; 0.46; 0.47 | 40; 43 | 51; 53 |
| `nofactors_dyn` | 0.42; 0.50; 0.58 | 0.39; 0.38; 0.48 | 0.37; 0.32; 0.41; 0.43; 0.34; 0.37 | 44; 58 | 68; 78 |

**The response and the clear sky** [calc; int]. The weak response is the damping's. The net flux gains, per kelvin of
surface cooling between years 1 and 10, 1.61 W/m² in `fixed_dyn`, 1.38 in `pbl_dyn`, 0.58 in `damp_dyn` and 0.57 in
`nofactors_dyn`; prediction 7 holds (`damp_dyn` at or below 1.2, `pbl_dyn` at or above). By their own lines over years
3 to 10 `fixed_dyn` reads 1.06 W/m² per kelvin, `pbl_dyn` 1.06 (correlation −0.97, a level of 296.3 K) and
`nofactors_dyn` 0.38; the line of `damp_dyn` is unformed (slope 0.30, correlation −0.56), its net flux standing still
while it cools. The clear sky's outgoing infrared falls 1.36 W/m² per kelvin in `fixed_dyn`, 1.34 in `pbl_dyn` (4.14
W/m² over 3.09 K), 0.94 in `damp_dyn` (4.32 W/m² over 4.62 K) and 1.00 in `nofactors_dyn`; prediction 8 holds. The
damping's run therefore holds the weak clear-sky rate that section 36 read as the drying of the middle air, and the
layer's run keeps the baseline's. The clear sky's outgoing infrared between years 1 and 10: `fixed_dyn` 3.53 W/m² over
2.59 K, 1.36 W/m² per kelvin; `pbl_dyn` 4.14 over 3.09 K, 1.34; `damp_dyn` 4.32 over 4.62 K, 0.94; `nofactors_dyn`
6.05 over 6.07 K, 1.00. By the least-squares line over years 3 to 10 the four read 1.25, 1.20, 0.83 and 0.95 W/m² per
kelvin, and the all-sky outgoing infrared falls 2.34, 2.28, 1.26 and 1.29 W/m² per kelvin.

| Run | Own line over years 3 to 10, W/m² per kelvin; correlation; its level, K | Net flux's gain per kelvin, years 1 to 10, W/m² | Clear-sky outgoing infrared: years 1; 10, W/m²; fall over the surface's cooling | Per kelvin: between years 1 and 10; by the line over years 3 to 10 | All-sky outgoing infrared per kelvin |
|---|---|---|---|---|---|
| `fixed_dyn` | 1.06; −0.90; 297.07 | 1.61 | 242.95; 239.42; 3.53 W/m² over 2.59 K | 1.36; 1.25 | 2.34 |
| `damp_dyn` | unformed (0.30; −0.56) | 0.58 | 243.81; 239.48; 4.32 W/m² over 4.62 K | 0.94; 0.83 | 1.26 |
| `pbl_dyn` | 1.06; −0.97; 296.30 | 1.38 | 241.95; 237.82; 4.14 W/m² over 3.09 K | 1.34; 1.20 | 2.28 |
| `nofactors_dyn` | 0.38; −0.96; 284.63 | 0.57 | 242.55; 236.50; 6.05 W/m² over 6.07 K | 1.00; 0.95 | 1.29 |

**Years 9 and 10 of the four runs** [calc].

| Years | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| `fixed_dyn`, 9 and 10, at 1.00 | 298.09; 296.15; 301.21 | −1.32; 215.77; 217.09 | 239.53; 22.44; −28.45 | 0.478; 0.425 | 217.6 | 2.34; 2.60; 1.93 | 2.33; 1.79; 3.20 |
| `damp_dyn`, 9 and 10, at 1.00 | 296.40; 294.31; 299.76 | −3.62; 215.13; 218.75 | 239.81; 21.06; −28.73 | 0.457; 0.404 | 182.7 | 2.08; 2.31; 1.72 | 2.06; 1.44; 3.06 |
| `pbl_dyn`, 9 and 10, at 1.00 | 297.61; 295.52; 300.97 | −1.57; 213.18; 214.74 | 237.92; 23.18; −30.92 | 0.498; 0.434 | 208.9 | 2.34; 2.56; 1.99 | 2.33; 1.87; 3.07 |
| `nofactors_dyn`, 9 and 10, at 1.00 | 294.98; 292.71; 298.63 | −3.96; 211.43; 215.39 | 236.82; 21.43; −32.17 | 0.482; 0.417 | 165.1 | 1.99; 2.12; 1.79 | 1.97; 1.41; 2.88 |
| The damping alone: `damp_dyn` less `fixed_dyn` | −1.69; −1.84; −1.45 | −2.29; −0.64; +1.66 | +0.28; −1.37; −0.28 | −0.021; −0.021 | −34.9 | −0.26; −0.29; −0.20 | −0.27; −0.35; −0.14 |
| The layer alone: `pbl_dyn` less `fixed_dyn` | −0.48; −0.63; −0.24 | −0.24; −2.59; −2.35 | −1.60; +0.74; −2.47 | +0.020; +0.009 | −8.7 | +0.00; −0.03; +0.06 | +0.00; +0.08; −0.13 |
| Both: `nofactors_dyn` less `fixed_dyn` | −3.11; −3.44; −2.57 | −2.64; −4.34; −1.70 | −2.70; −1.01; −3.71 | +0.005; −0.009 | −52.5 | −0.35; −0.48; −0.14 | −0.36; −0.38; −0.32 |
| Both beyond the sum of the two | −0.94; −0.98; −0.88 | −0.10; −1.11; −1.01 | −1.38; −0.37; −0.97 | +0.005; +0.003 | −8.9 | −0.09; −0.15; +0.01 | −0.09; −0.11; −0.05 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

The two decisions cool by unlike means. Beside `fixed_dyn` the damping's run is 1.69 K colder over years 9 and 10 and
sends 1.66 W/m² more infrared to space from that colder surface, with 35 kg/m² less vapour, 1.37 W/m² less of the
cloud's longwave effect and 0.021 less cover; its absorbed sunlight differs by −0.64 W/m² and its rain by −0.26
mm/day. The layer's run is 0.48 K colder and absorbs 2.59 W/m² less sunlight under 0.020 more cover and a shortwave
effect 2.47 W/m² stronger, while it sends 2.35 W/m² less infrared to space; its rain stands at the baseline's (+0.002
mm/day) and its vapour 9 kg/m² lower. Together the two losses stand side by side: `nofactors_dyn` absorbs 4.34 W/m²
less sunlight than the baseline, and from a surface 3.11 K colder sends 1.70 W/m² less infrared, where the baseline's
own rate over that cooling would give 7.3 W/m² less. The relative humidity at σ 0.437 in the global mean by year:
`damp_dyn` 0.47, 0.45, 0.44, 0.43, 0.44, 0.43, 0.41, 0.41, 0.38, 0.39; `pbl_dyn` 0.52, 0.52, 0.52, 0.52, 0.52, 0.51,
0.51, 0.51, 0.50, 0.50. No band of either run moves its net flux by more than 2.1 W/m² from one year to the next from
year 4 on, and no yearly mean of a cell holds sea ice or snow.

| Level, σ | Cloud cover: `fixed_dyn`; `damp_dyn`; `pbl_dyn`; `nofactors_dyn` | Temperature, K: `fixed_dyn`; `damp_dyn`; `pbl_dyn`; `nofactors_dyn` |
|---|---|---|
| 0.038 | 0.017; 0.017; 0.018; 0.018 | 163.3; 160.8; 162.7; 159.2 |
| 0.119 | 0.249; 0.242; 0.240; 0.233 | 187.5; 183.8; 186.2; 181.4 |
| 0.211 | 0.181; 0.174; 0.199; 0.195 | 215.5; 211.5; 213.8; 208.4 |
| 0.317 | 0.059; 0.062; 0.063; 0.070 | 239.6; 235.9; 238.0; 232.7 |
| 0.437 | 0.017; 0.017; 0.019; 0.020 | 258.3; 255.2; 256.8; 252.3 |
| 0.567 | 0.002; 0.002; 0.002; 0.004 | 271.6; 268.9; 270.4; 266.6 |
| 0.686 | 0.003; 0.003; 0.003; 0.003 | 279.5; 277.3; 278.6; 275.5 |
| 0.768 | 0.012; 0.020; 0.020; 0.036 | 284.1; 282.1; 283.2; 280.3 |
| 0.818 | 0.028; 0.034; 0.040; 0.049 | 287.0; 285.2; 286.0; 283.3 |
| 0.855 | 0.029; 0.028; 0.040; 0.039 | 289.2; 287.4; 288.2; 285.6 |
| 0.889 | 0.023; 0.021; 0.034; 0.032 | 291.1; 289.5; 290.1; 287.7 |
| 0.924 | 0.022; 0.025; 0.029; 0.033 | 292.9; 291.3; 292.0; 289.6 |
| 0.954 | 0.012; 0.015; 0.008; 0.007 | 294.4; 292.7; 293.6; 291.2 |
| 0.977 | 0.005; 0.004; 0.002; 0.002 | 295.6; 293.9; 295.0; 292.5 |
| 0.994 | 0.005; 0.006; 0.005; 0.006 | 296.2; 294.5; 295.7; 293.1 |

**The winds** [calc]. The oscillation study's reduction scripts, copied unchanged and held to their recorded hashes,
read the two runs' raw output.

| Run | Polar wave at σ 0.119, 86° N; 86° S: the part drifting once in 9.43 years, m/s | Its steady part, m/s | Range of the wave's size, m/s | Northern jet, `jet.north`, years 1 to 10, m/s | Range of the cells' difference, 10⁹ kg/s | Range of the passing eddies' energy, north, J/kg |
|---|---|---|---|---|---|---|
| `fixed_dyn` | 0.13; 0.13 | 7.9; 8.3 | 1.07; 1.00 | 18.1 to 19.2 | 6.72 | 0.15 |
| `damp_dyn` | 0.06; 0.26 | 11.3; 11.3 | 1.67; 1.55 | 18.6 to 21.7 | 10.65 | 0.50 |
| `pbl_dyn` | 0.18; 0.15 | 8.1; 8.0 | 1.30; 1.40 | 17.9 to 18.6 | 7.54 | 0.21 |
| `nofactors_dyn` | 0.16; 0.17 | 11.1; 10.3 | 2.16; 2.04 | 17.4 to 20.8 | 12.74 | 0.71 |

Prediction 9 holds in both runs. The part of the polar wave that drifts once in 9.426 years reads 0.06 and 0.26 m/s at
86° N and 86° S in `damp_dyn` and 0.18 and 0.15 m/s in `pbl_dyn`, against a bound of 0.6 m/s and the 0.13 to 0.17 m/s
of the two runs that bound the square: the common clock holds. The northern jet reads 18.6 to 21.7 m/s in `damp_dyn`,
falling by 2.3 m/s across the ten years, and 17.9 to 18.6 m/s in `pbl_dyn`. The cells' difference ranges over 10.7 ×
10⁹ kg/s in `damp_dyn` and 7.5 in `pbl_dyn`, beside the 6.7 of `fixed_dyn` and the 12.7 of `nofactors_dyn`; the
passing eddies' energy in the north ranges over 0.50 and 0.21 J/kg, beside 0.15 and 0.71 in those two. The damping's
run holds the stronger cells and the larger eddies of `nofactors_dyn` without a swing, and the layer's run the
baseline's circulation.

**The grading and its reading** [int]. The rules' first grade, the damping carries it: predictions 1, 2 and 3 hold.
Predictions 5 to 9 hold as well: the damping dries the middle air, strengthens both cells and holds the weak response
and the weak clear-sky rate, the layer keeps the baseline's, and the common clock holds in both runs. Prediction 4
holds: the two together pass their sum, so the grade of both adding is excluded. Scaled to the 3.30 K of both, the
earlier table's single effects placed each run's year 10 within its expected range, where section 34's prediction from
the earlier sizes of the pair failed. Under one clock the two decisions keep their order, the damping's effect near
four times the layer's in both readings (1.85 against 0.48 K here, 0.58 against 0.15 K there); the damping's effect is
56% of both, the layer's 15% and the part beyond their sum 29%. The damping's run is the one whose net flux stands
still while it cools, as that of `nofactors_dyn` does in section 35; the layer alone cools through its cloud's
shortwave effect, and its own line reads 1.06 W/m² per kelvin beside the baseline's 1.06.

**Limits.** One realization of each run, ten model years from one start; the yardstick is `base`'s spread under
another table. All four runs are still adjusting in year 10, so each effect is a difference of adjusting runs; the
damping's effect and the part beyond the sum are still growing, and their sizes hold for year 10 and for the window
alone. The corrected damping joins the conversion, the diffusion's times and the top friction's stated lengths;
`damp_dyn` reads them together, and the reading of the diffusion as the active part rests on section 33's runs under
the earlier table and the old clock. The nonlocal boundary layer's constants were fitted on Earth and are carried to
lunar gravity by the decision of 30 November 2026. The table's test is outside the approval, so the table's standing
on these runs' states is unread. The clear-sky codes hold one step in 143 (C29), the humidity is a held field (A10)
and the relative humidity is reckoned over liquid at every temperature (B20).

**What follows for the Open Moon's design run** [int; prop]. Under one clock at full light under the fitted table, the
corrected damping is what takes the configuration away from the baseline: 1.9 K alone in year 10 and still cooling 0.5
K a year under a net flux of −3.6 W/m², with a drier middle air, stronger cells and the weak response. The nonlocal
boundary layer alone costs 0.5 K, through 0.02 more cover, and leaves the circulation, the middle air and the response
of the baseline in place; beside the damping its cost is 1.5 K. Section 33 read the fast diffusion as the primary
destabilizer of the flow under the old clock, and the nonlocal layer as free of drying on its own while it enlarged
the pair's excursion; under one clock, where the swing is absent, the run with that diffusion cools steadily and the
layer's cost beside it is 3.0 times its cost alone. Section 33 named the run with `NPBL = 1` alone as the test of
whether patch 24 under PlaSim's damping stays free of the northern jet's collapse and the southern drying at full
light: through the ten years of `pbl_dyn` the northern jet holds 17.9 to 18.6 m/s and the relative humidity at σ 0.437
between 90° S and 60° S 0.47 to 0.50. By the rules' grading the damping carries it (predictions 1, 2 and 3 hold). The
nonlocal boundary layer can stand in the design run at full light by this reading: alone it leaves the baseline within
0.5 K in year 10, with its middle air, its cells and its response kept, and with 2.34 mm/day of rain against the
baseline's 2.34. The corrected damping as it is stated takes the configuration away from the design temperature: 1.9 K
alone and 2.8 K beside the layer in year 10, still losing 3.6 W/m². Its diffusion times become the open decision, for
which section 33's run with times ten times longer is the evidence in hand, under the earlier table and the old clock.
Three matters go to the author:

- The nonlocal boundary layer in the design run at full light: by this reading it can stand, at a cost of 0.5 K on the
  baseline in year 10 and no change of rain. Standing with PlaSim's damping it gives the configuration of `pbl_dyn`,
  whose own line reads a level of 296.3 K, 4.0 K below 300.31 K.
- The corrected damping in the design run: as it is stated it cools the configuration 1.9 to 2.8 K in ten years
  without settling. The options: keep PlaSim's conversion for the design run, with defect A15 standing in it (no
  machine cost); or keep patch 23's conversion with diffusion times longer than PlaSim's stated ones, which takes a
  run to size, since section 33's evidence for times ten times longer was read under the earlier table and the old
  clock; or keep the decision of 30 November as it is and accept the cooling.
- The top friction's part: `damp_dyn` holds the friction at the lengths over which it acted in the baseline, so the
  cooling read here belongs to the conversion and the diffusion; A15's sizing gave three quarters of the earlier
  cooling to the friction at its stated 20 and 100 days, a setting that no run of this square holds.

The table's test lies outside these runs' approval and is left out; it waits on the author's word. No run is proposed
as the next step; each run named here waits on the author's word. Three would each settle a part:

- The corrected damping with diffusion times ten times longer, alone and with the nonlocal layer, under the physics'
  step at full light: two runs of ten model years, about 35 minutes on 4 processes and 2.7 GB each. They would settle
  whether the longer times remove the cooling under one clock, as the four indicators of section 33 stayed absent
  under them.
- A continuation of `pbl_dyn` and `fixed_dyn` to year 20, about 35 minutes and 2.7 GB each: it would read the level of
  the configuration that the first decision above leaves.
- The table's test on the state of `pbl_dyn`: about 3.5 minutes and 15.7 GB for the rerun with snapshots and 8 to 14
  minutes for the reference pass.

## 38. The curved air's escape on the cooled column, 10 December 2026

Section 36 left one part of the clear sky's response unjudged. Patch 07 adds to PlaSim's flat longwave the infrared
that the Moon's tall, curved air sends to space beyond a flat column, and scales each layer's share of the design
column's ledger with the fourth power of the layer's own temperature. In `nofactors_dyn` that term falls from 17.65 to
14.90 W/m² as the surface cools 6.07 K, and supplies 2.75 of the 6.05 W/m² by which the model's clear-sky outgoing
infrared falls, while the plane-parallel reference holds no such term. This section computes the escape by the
ledger's own arithmetic on the run's mean columns of years 1 and 10 and sets it beside the scaled value on the same
columns. The rules were committed alone before any optical depth or flux was computed (`61265f5`;
`lab/validation/curved_escape_rules.json`, with the readings in `curved_escape.json`). No model ran. The lab gains one
module, `python/climate/gcm/curved_escape.py`, which lays a column of the model on the ledger's shells and forms the
scaled term, with its tests.

**The table and its ledger** [read]. The runs read `twilight.dat` (a74f3d64…6646), whose two longwave rows hold the
escape of fifteen layers and the ground at the design column's temperatures, 19.851 W/m² in sum. The rows are
Terluna's ledger of 19 October 2026 on its design column at 301.0 K (`climate/results/gcm/twilight_301k.json` at
33652197 on `domain/climate`), laid on the fifteen levels: each row is the outgoing infrared through spherical shells
less through flat layers, the shells' widening above each square metre of ground and the escape past the limb
together, 259.695 less 239.843 W/m² on that column. The ledger in the lab's tree is the earlier one, at 294.9 K on ten
levels, so the stored case of the middle atmosphere at 308 K and Terluna's two products were read from its checkout
for this work.

**The rules** [read]. L is the escape that the ledger's arithmetic gives a column: line-by-line optical depths of 100
shells from 1 to 3,000 cm⁻¹, the outgoing infrared traced through flat layers and through the same layers as spherical
shells, each layer isothermal over a black ground, and the difference laid on the fifteen layers by the shells'
overlap in σ. S is patch 07's value on the same column, each row times (T/T_design)⁴. D is the fall of L from year 1
to year 10 less the fall of S. Where D stays within 0.3 W/m², half a unit of the exponent on these temperatures and
0.05 W/m² per kelvin, the escape keeps its fourth power; from 0.65 W/m², a whole unit and more than a quarter of the
run's own line of 0.38 W/m² per kelvin, it takes another form, an exponent of its own where one whole number serves
every layer and a ledger at more than one state otherwise; between the two the verdict is undecided. A year's 243,712
columns are beyond the cost, so the verdict is read on the whole globe's mean column, with the means over land, over
sea and over three belts of equal area as sub-columns. A mean column is laid on the ledger's 100 shells with its
temperature along straight lines in ln p between the full levels and each layer's vapour kept. The model's top layer
spans σ 0 to 0.0766, and 76 of the shells lie above its full level at σ 0.038: the primary rule holds the top level's
temperature through them, and the whole globe's columns are formed again with the design column's own upper air in
both years.

**The method's checks** [calc]. Each could fail before a column of the run was read. The 301 K design column, rebuilt
in the lab from the stored cases at 298 and 308 K with its optical depths computed anew, returns the table's sixteen
rows within 0.00002 W/m² a term, against a bound of 0.02, and 19.85123 against 19.85121 W/m² in sum; its flat outgoing
infrared reads 239.8433 W/m² beside the ledger's 239.843. The same column reduced to its fifteen layers' means and
laid on the shells by the rule gives 20.03 W/m² where its own shells give 19.85, +0.18 against a bound of 2.0: the
held top gives the top layer 0.33 W/m² more than the design's own upper air, and the layer at σ 0.317 0.21 less.

| Layer, σ | The table's temperature, K | The table's row, W/m² | The design column rebuilt, less the row | The design column's fifteen layers laid on the shells by the rule, W/m² |
|---|---|---|---|---|
| 0.038 | 166.3 | 1.108 | 0.00000 | 1.438 |
| 0.119 | 195.3 | 1.749 | −0.00002 | 1.765 |
| 0.211 | 229.4 | 4.932 | −0.00001 | 4.997 |
| 0.317 | 252.8 | 4.637 | −0.00001 | 4.424 |
| 0.437 | 268.5 | 2.853 | +0.00002 | 2.860 |
| 0.567 | 279.6 | 2.205 | −0.00001 | 2.220 |
| 0.686 | 286.9 | 1.296 | +0.00001 | 1.287 |
| 0.768 | 291.8 | 0.442 | +0.00001 | 0.431 |
| 0.818 | 293.4 | 0.227 | −0.00001 | 0.218 |
| 0.855 | 293.8 | 0.178 | +0.00002 | 0.172 |
| 0.889 | 298.5 | 0.053 | 0.00000 | 0.053 |
| 0.924 | 298.5 | 0.053 | 0.00000 | 0.052 |
| 0.954 | 298.5 | 0.039 | 0.00000 | 0.039 |
| 0.977 | 298.5 | 0.033 | 0.00000 | 0.033 |
| 0.994 | 298.5 | 0.018 | 0.00000 | 0.018 |
| ground | 301.0 | 0.026 | 0.00000 | 0.026 |
| Sum | | 19.851 | +0.00001 | 20.032 |

**The verdict** [calc]. By the rules the escape keeps its fourth power. On the whole globe's mean column L falls from
17.68 to 14.67 W/m², by 3.01 W/m² and 17.0%, where S falls from 17.64 to 14.89, by 2.74 W/m² and 15.6%. D reads +0.27
W/m², +0.04 W/m² per kelvin, and the exponent that carries the escape of year 1 to the sum of year 10 is 4.4. The
margin is thin under the primary rule, 0.03 W/m², and wide under the design's upper air, where D reads +0.03: the two
rules differ in the top layer, whose escape falls 0.42 W/m² under the held top and 0.17 under the design's upper air,
beside the scaling's 0.20. Land and sea together give +0.27 W/m² and the three belts +0.27, the class of the whole
globe's column, with +0.33 in the belt of high latitudes alone. The area-weighted escape of the sub-columns stands
within 0.003 W/m² of the mean column's in each year, so the mean column stands for these means. In year 1 the ledger's
escape on the run's own column and the scaled rows agree within 0.04 W/m², on a column that holds 273 kg/m² of vapour
where the design column holds 331; S on the mean column stands within 0.01 W/m² of the model's own term over every
column, 17.65 and 14.90 W/m².

| Columns | Share of the globe | Surface cooling, K | L, W/m²: year 1; year 10 | Fall of L | S: year 1; year 10 | Fall of S | D | The exponent of the sum | By the thresholds |
|---|---|---|---|---|---|---|---|---|---|
| The whole globe's mean column | 1 | 6.07 | 17.681; 14.668 | +3.013 | 17.639; 14.8945 | +2.744 | +0.269 | 4.4 | keeps its fourth power |
| Land | 0.616 | 6.76 | 17.606; 14.588 | +3.018 | 17.574; 14.838 | +2.7365 | +0.281 | 4.5 | keeps its fourth power |
| Sea | 0.384 | 4.95 | 17.800; 14.793 | +3.007 | 17.7425; 14.986 | +2.756 | +0.250 | 4.4 | keeps its fourth power |
| Land and sea, by area | 1 | | 17.681; 14.667 | +3.014 | 17.639; 14.895 | +2.744 | +0.2695 | | keeps its fourth power |
| Sine of latitude below 1/3 | 0.377 | 5.31 | 17.592; 14.606 | +2.9855 | 17.576; 14.826 | +2.750 | +0.236 | 4.4 | keeps its fourth power |
| From 1/3 to 2/3 | 0.3215 | 5.73 | 17.750; 14.729 | +3.021 | 17.706; 14.947 | +2.759 | +0.262 | 4.4 | keeps its fourth power |
| Above 2/3 | 0.301 | 7.37 | 17.719; 14.670 | +3.049 | 17.647; 14.925 | +2.722 | +0.327 | 4.6 | undecided |
| The three belts, by area | 1 | | 17.681; 14.665 | +3.016 | 17.639; 14.895 | +2.744 | +0.272 | | keeps its fourth power |
| The whole globe's column under the design's upper air | 1 | 6.07 | 17.385; 14.6115 | +2.774 | 17.639; 14.8945 | +2.744 | +0.030 | 4.1 | keeps its fourth power |

**By layer** [calc; int]. The sum holds by a balance between layers. In the three layers above σ 0.26 L falls 2.40
W/m² where S falls 1.27, with exponents of 7.6, 10.8 and 7.3; from σ 0.74 down, the ground included, L rises by 0.58
W/m² where S falls 0.08, as the drier air above uncovers the low layers. Under the fourth power the largest difference
in a layer that holds a twentieth of the term is 0.47 W/m², at σ 0.211, and no whole exponent from 0 to 4 returns each
such layer within 0.15 W/m². In year 10 the model's term therefore stands 0.31, 0.67 and 0.30 W/m² above the ledger's
at σ 0.119, 0.211 and 0.317, and 0.31 W/m² below it at σ 0.437, where the lay-out leaves 0.02, 0.06, 0.21 and 0.01
W/m² on the design column.

| Layer, σ | Temperature, K: year 1; year 10 | The ledger on the column, L, W/m²: year 1; year 10 | Its fall | Patch 07's value, S: year 1; year 10 | Its fall | D, the fall of L less the fall of S | The exponent the layer follows |
|---|---|---|---|---|---|---|---|
| 0.038 | 166.7; 158.9 | 1.357; 0.939 | +0.417 | 1.118; 0.9215 | +0.197 | +0.221 | 7.6 |
| 0.119 | 190.6; 181.1 | 1.715; 0.983 | +0.731 | 1.586; 1.292 | +0.295 | +0.437 | 10.8 |
| 0.211 | 219.2; 207.95 | 3.907; 2.657 | +1.250 | 4.112; 3.328 | +0.783 | +0.467 | 7.3 |
| 0.317 | 243.6; 232.3 | 3.667; 3.009 | +0.658 | 3.997; 3.305 | +0.692 | −0.034 | 4.2 |
| 0.437 | 261.7; 251.9 | 2.7385; 2.522 | +0.216 | 2.575; 2.209 | +0.366 | −0.1495 | 2.1 |
| 0.567 | 274.1; 266.2 | 1.991; 1.733 | +0.258 | 2.038; 1.813 | +0.225 | +0.0325 | 4.7 |
| 0.686 | 281.7; 275.2 | 1.135; 1.069 | +0.0665 | 1.2055; 1.097 | +0.108 | −0.042 | 2.6 |
| 0.768 | 286.0; 280.0 | 0.423; 0.508 | −0.085 | 0.408; 0.375 | +0.033 | −0.119 | −8.7 |
| 0.818 | 288.75; 283.1 | 0.2295; 0.313 | −0.084 | 0.213; 0.196 | +0.016 | −0.100 | −15.6 |
| 0.855 | 290.8; 285.3 | 0.184; 0.254 | −0.070 | 0.171; 0.159 | +0.013 | −0.082 | −16.7 |
| 0.889 | 292.8; 287.4 | 0.075; 0.144 | −0.069 | 0.049; 0.046 | +0.0035 | −0.073 | −35.5 |
| 0.924 | 294.8; 289.3 | 0.074; 0.142 | −0.068 | 0.050; 0.046 | +0.004 | −0.072 | −34.8 |
| 0.954 | 296.7; 290.9 | 0.055; 0.106 | −0.051 | 0.038; 0.035 | +0.003 | −0.054 | −33.2 |
| 0.977 | 298.3; 292.3 | 0.0465; 0.090 | −0.043 | 0.033; 0.0305 | +0.003 | −0.046 | −32.1 |
| 0.994 | 299.1; 292.8 | 0.025; 0.048 | −0.023 | 0.018; 0.017 | +0.0015 | −0.025 | −30.8 |
| ground | 300.8; 294.7 | 0.060; 0.150 | −0.091 | 0.026; 0.024 | +0.002 | −0.093 | −45.4 |
| Sum | | 17.681; 14.668 | +3.013 | 17.639; 14.8945 | +2.744 | +0.269 | 4.4 |

**By band and by height** [calc; int]. The flat outgoing infrared of the mean column falls 1.1%, from 221.00 to 218.59
W/m², while the escape falls 17.0%: the escape is 8.0% of the flat column's infrared in year 1 and 6.7% in year 10.
The shells' widening gives 12.00 and 9.31 W/m² in the two years and the escape past the limb 5.68 and 5.36, so the
widening holds 2.69 of the fall. The escape weighs the outgoing infrared by the height it leaves from, and the cooled
column sends it from lower shells for two reasons. Colder air stands lower: the half level at σ 0.0766 lies at 115.0
km in year 1 and 110.1 km in year 10, and that at σ 0.2601 at 66.5 and 64.2 km. And the drier air uncovers lower
layers: in the window the flat outgoing infrared rises by 0.58 W/m² while the escape falls 21.8%, its emission moving
from the layers at σ 0.437 and 0.567 to the low layers and the ground, whose shells widen least; in water's rotation
band the escape falls 12.6% as the emission leaves the layers above σ 0.26 for the one at σ 0.437. The fourth power
follows neither effect: it lowers each layer's emission in place, by 7% to 19%, where the flat column's infrared falls
1.1%. On this run's path the two come to nearly the same sum.

| Band | Flat outgoing infrared, W/m²: year 1; year 10 | The escape, L: year 1; year 10 | Its fall | L over the flat outgoing infrared: year 1; year 10 |
|---|---|---|---|---|
| Below 500 cm⁻¹, water's rotation band | 64.88; 64.16 | 6.9585; 6.082 | +0.876 | 10.7%; 9.5% |
| 500 to 800 cm⁻¹, the CO2 band | 49.96; 47.98 | 5.071; 4.124 | +0.947 | 10.2%; 8.6% |
| 800 to 1,250 cm⁻¹, the window | 94.40; 94.97 | 4.755; 3.7165 | +1.039 | 5.0%; 3.9% |
| Above 1,250 cm⁻¹ | 11.76; 11.48 | 0.896; 0.745 | +0.151 | 7.6%; 6.5% |
| Whole spectrum | 221.00; 218.59 | 17.681; 14.668 | +3.013 | 8.0%; 6.7% |

**The clear sky's response** [calc; int]. Section 36 read the model's clear-sky outgoing infrared falling 6.05 W/m²
across 6.07 K, 1.00 W/m² per kelvin, 0.45 of it from the escape. With the ledger's fall in the place of the scaling's
the response reads 1.04 W/m² per kelvin under the held top and 1.00 under the design's upper air. Both parts of the
model's response are now read against a reference on the run's own columns: the scheme with its table within 0.22 W/m²
of the correlated-k model across the cooling (section 36), and the escape within 0.27 W/m² of the ledger.

**The prediction** [int]. The rules predicted another form, with L falling by 0.5 to 1.4 W/m² and an exponent between
0.7 and 2. L falls by 3.01 W/m² and the exponent is 4.4: the prediction failed. It took the escape to follow what the
flat column sends to space, and left out that the escape follows the height of the emission, which the cooling and the
drying both lower.

**Limits.** A mean column stands for a year's 243,712 columns. The sub-columns of land, sea and three belts return its
escape within 0.003 W/m², which sizes the means' part alone; the spread of single columns about their means is unread.
Two years of one run in adjustment, on a path that dries the middle air. The sum holds by a balance between the upper
layers and the low ones, which another path, a cooling at held relative humidity or a warming, may strike otherwise.
The air above the top full level is the rule's: the held top and the design's upper air give D = +0.27 and +0.03 W/m²,
and the top layer's own fall reads 0.42 and 0.17 W/m² beside the scaling's 0.20. Isothermal shells in local
thermodynamic equilibrium over a black ground, a clear sky, no refraction; water, CO2 and the collision-induced
absorption alone; a grid of 0.01 cm⁻¹ that leaves the highest shells' Doppler cores unresolved. The lay-out of fifteen
levels on 100 shells stands +0.18 W/m² from the design column's own escape in sum and up to 0.33 W/m² in a layer; the
lowest shell spans five of the model's layers. Gravity falls with height in the shells where the model holds one
value. The sunlight side of patch 07 and the cloud's part in the escape (patch 15) are outside this reading.

**What follows for the Open Moon's design run** [int; prop]. Patch 07 keeps its fourth power: no other form of the
escape is asked before a further Open Moon run of the GCM is read for the design temperature, and the clear sky's
response of 1.00 W/m² per kelvin in `nofactors_dyn` stands, with 0.00 to 0.04 W/m² per kelvin more by the ledger. The
form holds for the sum on this run's path. By layer it misplaces the fall: across the cooling the three layers above σ
0.26 keep 1.12 W/m² more escape in the model than the ledger gives them, and the layers from σ 0.74 down with the
ground 0.66 W/m² less, which a reading of heating by level from the cooled runs carries beside the longwave table's
own layers. Three options wait on the author's word, and none is started here:

- Leave patch 07 as it is, the verdict's course, at no cost.
- A form by layer, should heating by level in cooled states be read: a ledger's longwave part at a second state, about
  a minute of 6 processes, and a patch that reads a second pair of rows or a row of exponents beside the present two,
  with a verification of about the size of patch 27's, 8 minutes of machine time and up to 16 GB where a year is
  written hourly.
- The ledger's builder brought into the lab, the stored case at 308 K with the column by ground temperature and the
  laying on level sets, so that the lab can rebuild its runs' own table: a port of a few functions with their tests,
  no machine time beyond the suite.

## 39. The diffusion's times sized under the physics' step, at ten times their statement, 10 December 2026

Section 37 read the corrected damping at PlaSim's stated times as the decision that cools the configuration under one
clock, 1.85 K alone and 2.82 K beside the nonlocal layer in year 10. Two decisions of 10 December 2026 followed: the
nonlocal boundary layer stays in the Open Moon's design run at full light, at its cost of 0.5 K on the baseline, and
the damping's form is sized before it is chosen. Two runs size it. Each takes the inputs of a run of section 37's
square at the stated times and states every time of the horizontal diffusion at ten times PlaSim's value, in the form
section 33's run `cand` held them (2, 11, 56 and 1 days for divergence, vorticity, temperature and humidity):
`damp10_dyn` from `damp_dyn`, with PlaSim's boundary layer, and `both10_dyn` from `nofactors_dyn`, with the nonlocal
layer. With the square they give three sizes of the diffusion's time at each state of the layer: PlaSim's conversion,
under which each time acts over 27.32 times its statement (`fixed_dyn`, `pbl_dyn`); ten times the statement; and the
stated times (`damp_dyn`, `nofactors_dyn`). The start, the build of 27 patches, the table (rows held fixed,
2552a2e0…95e5, `NLWCEXP = 0`), the physics' step, the top friction at 546.4 and 2,732 days, the sunlight scale of 1.00
and the year-end rule are the square's, for ten model years each. Their rules were committed alone before either
started (`6252958`; the readings in `lab/validation/diffusion_sized.json`). Lab code and model code are unchanged.

**Integrity** [code; calc]. Made at 2026-12-10T21:16Z, before either run started (prepare.py; out/prepare.json): the
five comparisons passed. `damp10_dyn` differs from `damp_dyn` and `both10_dyn` from `nofactors_dyn` in plasim_namelist
alone, by the four added lines of TDISSD, TDISSZ, TDISST and TDISSQ; each plasim_namelist differs from that of `cand`
in NDYNSTEP (1 where `cand` holds 0) and in TFRC (47208960 and 236044800 s where `cand` holds 47211830.208 and
236059151.04 s, the friction's 546.4 and 2,732 days as the square states them); and the two new folders differ in
fluxmod_namelist alone, by `NPBL = 1`, `NPBLCG = 1` and `NPBLENT = 1`.

| Run | Inputs taken from | Lines added to `plasim_namelist` after the line of `TFRC` | Days stated; PlaSim's | Boundary layer |
|---|---|---|---|---|
| `damp10_dyn` | `damp_dyn` | `TDISSD = 172800.0`; `TDISSZ = 950400.0000000001`; `TDISST = 4838399.999999999`; `TDISSQ = 86400.0`, each value on every one of the fifteen levels | 2, 11, 56 and 1; 0.2, 1.1, 5.6 and 0.1 | PlaSim's (`NPBL = 0`) |
| `both10_dyn` | `nofactors_dyn` | the same four lines | 2, 11, 56 and 1; 0.2, 1.1, 5.6 and 0.1 | nonlocal (`NPBL = 1`, `NPBLCG = 1`, `NPBLENT = 1`) |

In each of the ten years both runs echo `NDYNSTEP = 1`, `NDAMPTIME = 1`, TFRC = 47208960 and 236044800 on the two top
levels, TDISSD = 172800, TDISSZ = 950400.0000000001, TDISST = 4838399.999999999 and TDISSQ = 86400 on each of the
fifteen levels, `NPBLCG = 1`, `NPBLENT = 1`, ZICEWF = 1 and ZICERF = 1 on each level, `NLWCORR = 1`, `NLWCEXP = 0` and
GSOL0 = 1236.1201775833852, and print a dynamics step of 1800.000 s beside a timestep of 30.000 minutes. Under
`Damping times converted by the sidereal day` the model prints 2, 11, 56 and 1 days for the four times of the
diffusion and 546.4 and 2,732 days for the friction. `damp10_dyn` echoes `NPBL = 0` and `both10_dyn` `NPBL = 1`
(integrity.py; out/damp10_dyn_integrity.json, out/both10_dyn_integrity.json). The twenty segments ended with exit
status 0 and no Abort_Message, and every field read is finite. No yearly mean of a cell holds snow or sea ice. The
coldest surface of any output reads 286.1 K in `damp10_dyn` and 285.5 K in `both10_dyn`. The oscillation study's seven
scripts stand in agents/diffusion_sized/hunt/scripts at the hashes of its record; its reductions read the ten raw
files of each run, 120 records each, with every field finite and no sea ice or snow, and their global yearly means
agree with this work's yearly reductions within 1e-6 K, 1e-6 W/m² and 0.001 of relative humidity.

**The course** [code; calc]. The year-end rule of the earlier runs from a scale of 1.00 within 0.80 to 1.00: in each
of years 1 to 9 it asked for a higher scale, by 0.021 to 0.074 in `damp10_dyn` and by 0.023 to 0.091 in `both10_dyn`,
and the bound held both at 1.00; year 10 is the cap. Each effect is a difference of runs from the partner under
PlaSim's conversion: without the layer `damp10_dyn` and `damp_dyn` less `fixed_dyn`, with it `both10_dyn` and
`nofactors_dyn` less `pbl_dyn`.

| Year | `fixed_dyn` (27.32): surface, K; net flux at the top, W/m² | `damp10_dyn` (10) | `damp_dyn` (1) | `pbl_dyn` (27.32) | `both10_dyn` (10) | `nofactors_dyn` (1) | Without the layer: ten times; stated, K | With the layer: ten times; stated, K | The layer beside PlaSim's; ten times; stated, K |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 300.59; −5.35 | 300.63; −5.48 | 300.76; −6.27 | 300.60; −5.76 | 300.67; −6.08 | 300.76; −7.32 | +0.04; +0.17 | +0.07; +0.16 | +0.01; +0.04; +0.00 |
| 2 | 300.00; −3.87 | 300.05; −4.14 | 300.10; −4.94 | 300.02; −4.20 | 300.05; −4.79 | 300.03; −6.20 | +0.05; +0.10 | +0.03; +0.02 | +0.02; 0.00; −0.06 |
| 3 | 299.57; −3.00 | 299.59; −3.24 | 299.49; −4.71 | 299.54; −3.63 | 299.46; −4.00 | 299.28; −5.82 | +0.02; −0.08 | −0.07; −0.26 | −0.03; −0.12; −0.21 |
| 4 | 299.18; −2.27 | 299.22; −2.61 | 298.91; −4.20 | 299.07; −2.93 | 298.96; −3.24 | 298.54; −5.10 | +0.03; −0.28 | −0.11; −0.53 | −0.11; −0.26; −0.36 |
| 5 | 298.91; −1.66 | 298.88; −2.13 | 298.41; −3.30 | 298.72; −2.47 | 298.55; −2.74 | 297.85; −4.93 | −0.03; −0.50 | −0.16; −0.87 | −0.19; −0.33; −0.56 |
| 6 | 298.72; −1.45 | 298.63; −1.68 | 298.03; −2.99 | 298.42; −1.99 | 298.21; −2.53 | 297.19; −4.46 | −0.09; −0.69 | −0.21; −1.23 | −0.30; −0.42; −0.84 |
| 7 | 298.57; −1.29 | 298.42; −1.51 | 297.58; −3.50 | 298.17; −1.81 | 297.93; −1.89 | 296.53; −4.71 | −0.15; −1.00 | −0.24; −1.64 | −0.40; −0.49; −1.04 |
| 8 | 298.41; −1.45 | 298.20; −1.45 | 297.12; −2.82 | 297.95; −1.66 | 297.69; −1.66 | 295.87; −4.25 | −0.20; −1.29 | −0.26; −2.08 | −0.45; −0.51; −1.25 |
| 9 | 298.19; −1.46 | 298.03; −1.48 | 296.66; −3.64 | 297.71; −1.63 | 297.45; −1.61 | 295.27; −4.09 | −0.16; −1.52 | −0.26; −2.44 | −0.48; −0.58; −1.39 |
| 10 | 298.00; −1.18 | 297.82; −1.48 | 296.14; −3.59 | 297.52; −1.51 | 297.24; −1.61 | 294.69; −3.83 | −0.18; −1.85 | −0.28; −2.82 | −0.48; −0.58; −1.45 |

`damp10_dyn` follows `fixed_dyn` within 0.20 K in every year and `both10_dyn` follows `pbl_dyn` within 0.28 K. Their
net fluxes rise in every year through year 8, from −5.48 to −1.45 W/m² and from −6.08 to −1.66 W/m², and read −1.48
and −1.61 W/m² in year 10, where the runs at the stated times still lose 3.59 and 3.83 W/m². No run shows a break:
from year 4 on the largest yearly change of the net flux is 0.64 W/m² in `damp10_dyn` and 0.76 in `both10_dyn`. The
ten-fold times' effect stays within 0.05 K of zero through year 4 without the layer and within 0.11 K with it; from
year 7 on it reads −0.15, −0.20, −0.16, −0.18 K without the layer and −0.24, −0.26, −0.26, −0.28 K with it, while the
stated times' effect grows in every year from year 3 on, to −1.85 and −2.82 K. The layer's effect beside the ten-fold
times reads −0.49, −0.51, −0.58, −0.58 K in years 7 to 10, beside −0.40, −0.45, −0.48, −0.48 K under PlaSim's
conversion and −1.04, −1.25, −1.39, −1.45 K beside the stated times.

**The predictions** [calc]. Nine were fixed with their thresholds before the runs; all nine hold.

| Prediction | Predicted; expected | Found | Outcome |
|---|---|---|---|
| 1. `damp10_dyn` beside `fixed_dyn`, year 10 | Within 0.6 K; 0.0 to 0.35 K below | −0.18 K (297.82 K) | Holds |
| 2. `both10_dyn` beside `pbl_dyn`, year 10 | Within 0.9 K; 0.1 to 0.6 K below | −0.28 K (297.24 K) | Holds |
| 3. The share of the stated times' cooling kept, without; with the layer | Below 0.481 at both; below 0.185 | 0.098; 0.098 | Holds |
| 4. Relative humidity at σ 0.437, global mean, year 10: `damp10_dyn`; `both10_dyn` | At or above 0.46 in both; 0.47 to 0.51 | 0.475; 0.483 | Holds |
| 5. The cells in year 10, 10⁹ kg/s | Each within 15% of the partner's under PlaSim's conversion; within 10% | `damp10_dyn` 52.4 and 52.4 beside 47.5 and 50.7; `both10_dyn` 55.8 and 57.7 beside 50.9 and 52.6 | Holds |
| 6. Net flux's gain per kelvin, years 1 to 10, W/m² | At or above 1.2 in both; 1.3 to 1.7 | 1.42; 1.30 | Holds |
| 7. Clear-sky outgoing infrared per kelvin, years 1 to 10, W/m² | At or above 1.2 in both; 1.25 to 1.45 | 1.34; 1.29 | Holds |
| 8. The layer's cost beside the ten-fold times, year 10 | 0.2 to 0.97 K; 0.4 to 0.8 K | 0.58 K | Holds |
| 9. The common clock: drifting part at each pole; `jet.north`; range of `cell.diff` | At or below 0.6 m/s; at or above 15 m/s; below 30 × 10⁹ kg/s | `damp10_dyn` 0.10 and 0.15 m/s, 18.5 to 19.3 m/s, 5.8; `both10_dyn` 0.14 and 0.07 m/s, 18.2 to 18.8 m/s, 5.0 | Holds |

Each found value lies inside its threshold, and one lies outside the narrower range expected: the northern cell of
`damp10_dyn` stands 10.4% above that of `fixed_dyn`, where a strength within 10% was expected.

**The three sizes side by side** [calc]. Ten times the stated times remove 90% of the stated times' cooling without
the layer and 90% with it. Year 10 at the three sizes of the time, 27.32, 10 and 1 times the statement: the surface
reads 298.00, 297.82 and 296.14 K without the layer and 297.52, 297.24 and 294.69 with it, so that the ten-fold times
stand 0.18 K below `fixed_dyn` (prediction 1 holds: within 0.6 K) and 0.28 K below `pbl_dyn` (prediction 2 holds:
within 0.9 K), where the stated times stand 1.85 and 2.82 K below. By year the ten-fold times' effect runs +0.04,
+0.05, +0.02, +0.03, −0.03, −0.09, −0.15, −0.20, −0.16, −0.18 K without the layer and +0.07, +0.03, −0.07, −0.11,
−0.16, −0.21, −0.24, −0.26, −0.26, −0.28 K with it. In year 10 the net flux reads −1.48 W/m² in `damp10_dyn` and −1.61
in `both10_dyn`, beside −1.18 and −1.51 under PlaSim's conversion and −3.59 and −3.83 at the stated times. Over years
9 and 10 the vapour column reads 218, 213 and 183 kg/m² without the layer and 209, 204 and 165 with it, and the rain
2.34, 2.28 and 2.08 mm/day without the layer and 2.34, 2.28 and 1.99 with it.

| Reading | Without the layer: `fixed_dyn` (27.32) | `damp10_dyn` (10) | `damp_dyn` (1) | Share kept at ten times | With the layer: `pbl_dyn` (27.32) | `both10_dyn` (10) | `nofactors_dyn` (1) | Share kept at ten times |
|---|---|---|---|---|---|---|---|---|
| Surface, year 10, K | 298.00 | 297.82 | 296.14 | 0.10 | 297.52 | 297.24 | 294.69 | 0.10 |
| Surface, years 9 and 10, K | 298.09 | 297.92 | 296.40 | 0.10 | 297.61 | 297.34 | 294.98 | 0.10 |
| Net flux at the top, year 10, W/m² | −1.18 | −1.48 | −3.59 |  | −1.51 | −1.61 | −3.83 |  |
| Relative humidity at σ 0.437, year 10 | 0.491 | 0.475 | 0.392 | 0.16 | 0.501 | 0.483 | 0.377 | 0.14 |
| Northern cell, year 10, 10⁹ kg/s | 47.5 | 52.4 | 66.9 | 0.25 | 50.9 | 55.8 | 67.5 | 0.30 |
| Southern cell, year 10, 10⁹ kg/s | 50.7 | 52.4 | 67.5 | 0.10 | 52.6 | 57.7 | 78.4 | 0.20 |
| Vapour column, years 9 and 10, kg/m² | 217.6 | 213.4 | 182.7 | 0.12 | 208.9 | 203.8 | 165.1 | 0.12 |
| Rain, years 9 and 10, mm/day | 2.34 | 2.28 | 2.08 | 0.23 | 2.34 | 2.28 | 1.99 | 0.18 |
| Cloud cover, years 9 and 10 | 0.478 | 0.467 | 0.457 |  | 0.498 | 0.489 | 0.482 |  |
| Absorbed sunlight, years 9 and 10, W/m² | 215.77 | 215.92 | 215.13 |  | 213.18 | 213.21 | 211.43 |  |
| Outgoing infrared, years 9 and 10, W/m² | 217.09 | 217.40 | 218.75 |  | 214.74 | 214.82 | 215.39 |  |
| Net flux's gain per kelvin, years 1 to 10, W/m² | 1.61 | 1.42 | 0.58 | 0.18 | 1.38 | 1.30 | 0.57 | 0.09 |
| Clear-sky outgoing infrared per kelvin, years 1 to 10, W/m² | 1.36 | 1.34 | 0.94 | 0.06 | 1.34 | 1.29 | 1.00 | 0.15 |

**The scale of the time** [calc; int]. In units of the stated time the three sizes are 27.32, 10 and 1. Of the stated
times' cooling of year 10 the ten-fold times keep 0.098 without the layer and 0.098 with it (0.100 and 0.102 over
years 9 and 10), where a line in the time leaves 0.658, a line in its logarithm 0.304 and a line in the rate 0.066: by
the rules' edges (0.185 and 0.481) the share lies nearest the line in the rate without the layer and nearest the line
in the rate with it. Prediction 3 holds (below 0.481 at both). By year from year 4 the share runs −0.11, 0.06, 0.13,
0.15, 0.16, 0.10, 0.10 without the layer and 0.21, 0.19, 0.17, 0.15, 0.13, 0.11, 0.10 with it. Of the stated times'
change of the middle air's relative humidity the ten-fold times keep 0.16 and 0.14, of the northern cell's 0.25 and
0.30, of the southern cell's 0.10 and 0.20, of the vapour column's 0.12 and 0.12 and of the rain's 0.23 and 0.18. Both
shares lie between the rate's line and the logarithm's, at 1.5 times the rate's: the surface's cooling follows the
strength of the diffusion more nearly than its time. The middle air and the cells keep larger shares of their change
than the surface keeps of its cooling. One point between two ends leaves open whether the effect follows the rate
throughout or sets in at a threshold between ten times and the stated times.

**The middle air and the cells** [calc]. The middle air stays moist and the cells stay near their partners' strength:
the relative humidity at σ 0.437 reads 0.016 and 0.018 below the partners' under PlaSim's conversion, and each cell
stands 3% to 10% above its partner's. Global mean relative humidity at σ 0.437 in year 10: 0.491, 0.475 and 0.392
without the layer and 0.501, 0.483 and 0.377 with it; prediction 4 holds (at or above 0.46 in both new runs). In year
1 the six read 0.50, 0.50 and 0.47 without the layer and 0.52, 0.52 and 0.50 with it. By band from 90° S to 90° N the
level reads 0.45, 0.43, 0.52, 0.52, 0.42, 0.44 in year 10 of `damp10_dyn`, beside 0.47, 0.45, 0.53, 0.54, 0.45, 0.44
in `fixed_dyn`, and 0.46, 0.44, 0.53, 0.53, 0.43, 0.46 in `both10_dyn`, beside 0.47, 0.46, 0.55, 0.55, 0.46, 0.47 in
`pbl_dyn`. The northern and the southern cell in year 10, in 10⁹ kg/s: 47.5 and 50.7, 52.4 and 52.4, and 66.9 and 67.5
without the layer; 50.9 and 52.6, 55.8 and 57.7, and 67.5 and 78.4 with it. Prediction 5 holds: `damp10_dyn` stands
+10% and +3% from `fixed_dyn` and `both10_dyn` +10% and +10% from `pbl_dyn`, against a bound of 15%.

| Run (size of the time) | Relative humidity at σ 0.317; 0.437; 0.567, global mean: year 1 | Year 10 | At σ 0.437 by band, 90° S to 90° N, year 10 | Northern; southern cell, 10⁹ kg/s: year 1 | Year 10 |
|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.47; 0.50; 0.56 | 0.46; 0.49; 0.53 | 0.47; 0.45; 0.53; 0.54; 0.45; 0.44 | 42; 42 | 47; 51 |
| `damp10_dyn` (10) | 0.45; 0.50; 0.56 | 0.44; 0.47; 0.52 | 0.45; 0.43; 0.52; 0.52; 0.42; 0.44 | 46; 46 | 52; 52 |
| `damp_dyn` (1) | 0.41; 0.47; 0.56 | 0.38; 0.39; 0.47 | 0.36; 0.33; 0.42; 0.44; 0.37; 0.40 | 45; 51 | 67; 67 |
| `pbl_dyn` (27.32) | 0.47; 0.52; 0.58 | 0.46; 0.50; 0.53 | 0.47; 0.46; 0.55; 0.55; 0.46; 0.47 | 40; 43 | 51; 53 |
| `both10_dyn` (10) | 0.45; 0.52; 0.58 | 0.44; 0.48; 0.53 | 0.46; 0.44; 0.53; 0.53; 0.43; 0.46 | 42; 47 | 56; 58 |
| `nofactors_dyn` (1) | 0.42; 0.50; 0.58 | 0.39; 0.38; 0.48 | 0.37; 0.32; 0.41; 0.43; 0.34; 0.37 | 44; 58 | 68; 78 |

**The response and the clear sky** [calc; int]. The response and the clear-sky rate stay near the partners' under
PlaSim's conversion, at both states of the layer. The net flux gains, per kelvin of surface cooling between years 1
and 10, 1.61, 1.42 and 0.58 W/m² without the layer and 1.38, 1.30 and 0.57 with it; prediction 6 holds (at or above
1.2 in both new runs). By its own line over years 3 to 10 `damp10_dyn` reads 1.03 (correlation −0.94, a level of 296.7
K) and `both10_dyn` 1.13 (correlation −0.98, a level of 296.1 K), beside the 1.06 of `fixed_dyn` and the 1.06 of
`pbl_dyn`. The clear sky's outgoing infrared falls 1.36, 1.34 and 0.94 W/m² per kelvin without the layer and 1.34,
1.29 and 1.00 with it; prediction 7 holds (at or above 1.2): `damp10_dyn` loses 3.76 W/m² over 2.82 K and `both10_dyn`
4.42 W/m² over 3.43 K.

| Run (size of the time) | Own line over years 3 to 10, W/m² per kelvin; correlation; its level, K | Net flux's gain per kelvin, years 1 to 10, W/m² | Clear-sky outgoing infrared: years 1; 10, W/m²; fall over the surface's cooling | Per kelvin: between years 1 and 10; by the line over years 3 to 10 | All-sky outgoing infrared per kelvin |
|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 1.06; −0.90; 297.07 | 1.61 | 242.95; 239.42; 3.53 W/m² over 2.59 K | 1.36; 1.25 | 2.34 |
| `damp10_dyn` (10) | 1.03; −0.94; 296.71 | 1.42 | 243.11; 239.35; 3.76 W/m² over 2.82 K | 1.34; 1.24 | 2.25 |
| `damp_dyn` (1) | unformed (0.30; −0.56) | 0.58 | 243.81; 239.48; 4.32 W/m² over 4.62 K | 0.94; 0.83 | 1.26 |
| `pbl_dyn` (27.32) | 1.06; −0.97; 296.30 | 1.38 | 241.95; 237.82; 4.14 W/m² over 3.09 K | 1.34; 1.20 | 2.28 |
| `both10_dyn` (10) | 1.13; −0.98; 296.05 | 1.30 | 241.96; 237.53; 4.42 W/m² over 3.43 K | 1.29; 1.28 | 2.16 |
| `nofactors_dyn` (1) | 0.38; −0.96; 284.63 | 0.57 | 242.55; 236.50; 6.05 W/m² over 6.07 K | 1.00; 0.95 | 1.29 |

**Years 9 and 10 of the six runs** [calc].

| Years 9 and 10, at 1.00 | Surface, K: globe; land; sea | Net flux at the top; absorbed sunlight; outgoing infrared, W/m² | Clear-sky outgoing; cloud's longwave; shortwave effect, W/m² | Cloud cover; above σ 0.4 | Vapour, kg/m² | Rain, mm/day: globe; land; sea | Evaporation, mm/day: globe; land; sea |
|---|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 298.09; 296.15; 301.21 | −1.32; 215.77; 217.09 | 239.53; 22.44; −28.45 | 0.478; 0.425 | 217.6 | 2.34; 2.60; 1.93 | 2.33; 1.79; 3.20 |
| `damp10_dyn` (10) | 297.92; 295.98; 301.04 | −1.48; 215.92; 217.40 | 239.47; 22.07; −28.26 | 0.467; 0.416 | 213.4 | 2.28; 2.54; 1.87 | 2.27; 1.70; 3.19 |
| `damp_dyn` (1) | 296.40; 294.31; 299.76 | −3.62; 215.13; 218.75 | 239.81; 21.06; −28.73 | 0.457; 0.404 | 182.7 | 2.08; 2.31; 1.72 | 2.06; 1.44; 3.06 |
| `pbl_dyn` (27.32) | 297.61; 295.52; 300.97 | −1.57; 213.18; 214.74 | 237.92; 23.18; −30.92 | 0.498; 0.434 | 208.9 | 2.34; 2.56; 1.99 | 2.33; 1.87; 3.07 |
| `both10_dyn` (10) | 297.34; 295.24; 300.72 | −1.61; 213.21; 214.82 | 237.60; 22.78; −30.84 | 0.489; 0.425 | 203.8 | 2.28; 2.49; 1.94 | 2.27; 1.78; 3.06 |
| `nofactors_dyn` (1) | 294.98; 292.71; 298.63 | −3.96; 211.43; 215.39 | 236.82; 21.43; −32.17 | 0.482; 0.417 | 165.1 | 1.99; 2.12; 1.79 | 1.97; 1.41; 2.88 |
| Ten times without the layer: `damp10_dyn` less `fixed_dyn` | −0.17; −0.17; −0.17 | −0.16; +0.15; +0.31 | −0.06; −0.37; +0.19 | −0.011; −0.009 | −4.2 | −0.06; −0.06; −0.06 | −0.06; −0.09; −0.01 |
| Stated times without the layer: `damp_dyn` less `fixed_dyn` | −1.69; −1.84; −1.45 | −2.29; −0.64; +1.66 | +0.28; −1.37; −0.28 | −0.021; −0.021 | −34.9 | −0.26; −0.29; −0.20 | −0.27; −0.35; −0.14 |
| Ten times with the layer: `both10_dyn` less `pbl_dyn` | −0.27; −0.28; −0.24 | −0.05; +0.03; +0.08 | −0.32; −0.40; +0.08 | −0.009; −0.009 | −5.1 | −0.06; −0.07; −0.05 | −0.06; −0.09; −0.01 |
| Stated times with the layer: `nofactors_dyn` less `pbl_dyn` | −2.63; −2.81; −2.33 | −2.40; −1.75; +0.65 | −1.10; −1.75; −1.25 | −0.015; −0.018 | −43.8 | −0.35; −0.45; −0.20 | −0.36; −0.46; −0.19 |
| The layer beside ten times: `both10_dyn` less `damp10_dyn` | −0.58; −0.75; −0.32 | −0.13; −2.71; −2.58 | −1.86; +0.71; −2.57 | +0.022; +0.009 | −9.6 | 0.00; −0.05; +0.07 | 0.00; +0.08; −0.13 |
| Twice `base`'s spread | 0.10; 0.15; 0.04 | 0.41; 0.28; 0.26 | 0.16; 0.15; 0.33 | 0.001; 0.001 | 2.2 | 0.03; 0.08; 0.07 | 0.04; 0.07; 0.02 |

Over years 9 and 10 the ten-fold times leave the surface 0.17 K colder than under PlaSim's conversion without the
layer and 0.27 K colder with it, with 4.2 and 5.1 kg/m² less vapour, 0.058 and 0.061 mm/day less rain (2.5% and 2.6%),
0.011 and 0.009 less cloud cover and 0.37 and 0.40 W/m² less of the cloud's longwave effect, each beyond twice
`base`'s spread. The absorbed sunlight (+0.15 and +0.03 W/m²), the cloud's shortwave effect (+0.19 and +0.08 W/m²) and
the net flux at the top (−0.16 and −0.05 W/m²) stay within it. At the stated times the same readings stand 1.69 and
2.63 K colder, with 35 and 44 kg/m² less vapour and 0.26 and 0.35 mm/day less rain. Under the earlier table and the
old clock the run `cand` stood 2.5% below its baseline in rain and 0.010 below it in cloud cover
(lab/validation/twin_runs_a15_candidate.json), the residue these runs hold. The relative humidity at σ 0.437 in the
global mean by year: `damp10_dyn` 0.50, 0.49, 0.48, 0.49, 0.48, 0.49, 0.48, 0.48, 0.48, 0.47; `both10_dyn` 0.52, 0.51,
0.50, 0.50, 0.50, 0.49, 0.49, 0.49, 0.49, 0.48. No band of either run moves its net flux by more than 1.3 W/m² from
one year to the next from year 4 on, and no yearly mean of a cell holds sea ice or snow.

| Level, σ | Cloud cover: `fixed_dyn`; `damp10_dyn`; `damp_dyn`; `pbl_dyn`; `both10_dyn`; `nofactors_dyn` | Temperature, K, in the same order |
|---|---|---|
| 0.038 | 0.017; 0.017; 0.017; 0.018; 0.018; 0.018 | 163.3; 162.9; 160.8; 162.7; 162.1; 159.2 |
| 0.119 | 0.249; 0.246; 0.242; 0.240; 0.236; 0.233 | 187.5; 186.9; 183.8; 186.2; 185.4; 181.4 |
| 0.211 | 0.181; 0.176; 0.174; 0.199; 0.195; 0.195 | 215.5; 214.8; 211.5; 213.8; 213.0; 208.4 |
| 0.317 | 0.059; 0.057; 0.062; 0.063; 0.062; 0.070 | 239.6; 239.0; 235.9; 238.0; 237.2; 232.7 |
| 0.437 | 0.017; 0.016; 0.017; 0.019; 0.018; 0.020 | 258.3; 257.8; 255.2; 256.8; 256.2; 252.3 |
| 0.567 | 0.002; 0.002; 0.002; 0.002; 0.002; 0.004 | 271.6; 271.2; 268.9; 270.4; 269.9; 266.6 |
| 0.686 | 0.003; 0.002; 0.003; 0.003; 0.002; 0.003 | 279.5; 279.2; 277.3; 278.6; 278.2; 275.5 |
| 0.768 | 0.012; 0.013; 0.020; 0.020; 0.022; 0.036 | 284.1; 283.8; 282.1; 283.2; 282.8; 280.3 |
| 0.818 | 0.028; 0.029; 0.034; 0.040; 0.043; 0.049 | 287.0; 286.7; 285.2; 286.0; 285.7; 283.3 |
| 0.855 | 0.029; 0.029; 0.028; 0.040; 0.042; 0.039 | 289.2; 288.9; 287.4; 288.2; 287.8; 285.6 |
| 0.889 | 0.023; 0.022; 0.021; 0.034; 0.033; 0.032 | 291.1; 290.9; 289.5; 290.1; 289.8; 287.7 |
| 0.924 | 0.022; 0.022; 0.025; 0.029; 0.029; 0.033 | 292.9; 292.6; 291.3; 292.0; 291.7; 289.6 |
| 0.954 | 0.012; 0.011; 0.015; 0.008; 0.007; 0.007 | 294.4; 294.1; 292.7; 293.6; 293.3; 291.2 |
| 0.977 | 0.005; 0.004; 0.004; 0.002; 0.002; 0.002 | 295.6; 295.4; 293.9; 295.0; 294.7; 292.5 |
| 0.994 | 0.005; 0.005; 0.006; 0.005; 0.004; 0.006 | 296.2; 296.0; 294.5; 295.7; 295.4; 293.1 |

**The layer's cost at each size** [calc]. Beside the ten-fold times the layer costs 0.10 K more than under PlaSim's
conversion, where beside the stated times it costs 0.97 K more. In year 10 the layer costs 0.48 K under PlaSim's
conversion (`pbl_dyn` less `fixed_dyn`), 0.58 K beside the ten-fold times (`both10_dyn` less `damp10_dyn`) and 1.45 K
beside the stated times (`nofactors_dyn` less `damp_dyn`); prediction 8 holds (0.2 to 0.97 K). By year the layer's
effect beside the ten-fold times runs +0.04, 0.00, −0.12, −0.26, −0.33, −0.42, −0.49, −0.51, −0.58, −0.58 K. Over
years 9 and 10, beside the ten-fold times, that effect is +0.022 in cloud cover, −2.71 W/m² in absorbed sunlight and
−0.001 mm/day in rain, where under PlaSim's conversion it is +0.020, −2.59 W/m² and +0.002 mm/day.

**The winds** [calc]. The oscillation study's reduction scripts, copied unchanged and held to their recorded hashes,
read the two runs' raw output.

| Run (size of the time) | Polar wave at σ 0.119, 86° N; 86° S: the part drifting once in 9.43 years, m/s | Its steady part, m/s | Range of the wave's size, m/s | Northern jet, `jet.north`, years 1 to 10, m/s | Range of the cells' difference, 10⁹ kg/s | Range of the passing eddies' energy, north, J/kg |
|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.13; 0.13 | 7.9; 8.3 | 1.07; 1.00 | 18.1 to 19.2 | 6.72 | 0.15 |
| `damp10_dyn` (10) | 0.10; 0.15 | 8.5; 9.3 | 0.94; 1.40 | 18.5 to 19.3 | 5.84 | 0.13 |
| `damp_dyn` (1) | 0.06; 0.26 | 11.3; 11.3 | 1.67; 1.55 | 18.6 to 21.7 | 10.65 | 0.50 |
| `pbl_dyn` (27.32) | 0.18; 0.15 | 8.1; 8.0 | 1.30; 1.40 | 17.9 to 18.6 | 7.54 | 0.21 |
| `both10_dyn` (10) | 0.14; 0.07 | 9.0; 8.9 | 1.35; 0.80 | 18.2 to 18.8 | 5.01 | 0.17 |
| `nofactors_dyn` (1) | 0.16; 0.17 | 11.1; 10.3 | 2.16; 2.04 | 17.4 to 20.8 | 12.74 | 0.71 |

Prediction 9 holds. The part of the polar wave that drifts once in 9.426 years reads 0.10 and 0.15 m/s at 86° N and
86° S in `damp10_dyn` and 0.14 and 0.07 m/s in `both10_dyn`, against a bound of 0.6 m/s and the 0.06 to 0.26 m/s of
the four runs of the square. The northern jet reads 18.5 to 19.3 m/s in `damp10_dyn` and 18.2 to 18.8 m/s in
`both10_dyn`. The cells' difference ranges over 5.8 × 10⁹ kg/s in `damp10_dyn`, beside the 6.7 of `fixed_dyn` and the
10.7 of `damp_dyn`, and over 5.0 in `both10_dyn`, beside the 7.5 of `pbl_dyn` and the 12.7 of `nofactors_dyn`; the
passing eddies' energy in the north ranges over 0.13 and 0.17 J/kg, beside 0.15 and 0.21 under PlaSim's conversion and
0.50 and 0.71 at the stated times. The common clock holds in both runs; the cells' difference ranges less widely than
in the partners under PlaSim's conversion, and the passing eddies' energy stays at theirs, away from the larger eddies
of the runs at the stated times.

**The grading and its reading** [int]. The rules' first grade, the ten-fold times can stand: predictions 2, 4, 5 and 6
hold for `both10_dyn`, which stands 0.28 K below `pbl_dyn` in year 10 with its middle air at 0.483, its cells 9.7% and
9.8% stronger and its gain at 1.30 W/m² per kelvin. Prediction 1 holds as well, so the damping's own effect is removed
alike without the layer. Predictions 3 and 7 to 9 hold: the share kept lies nearest a line in the rate, the clear
sky's rate stays at the partners', the layer's cost returns toward its own and the common clock holds in both runs.
The expectations from `cand`, read under the earlier table and the old clock, held under one clock at full light:
there the ten-fold times stood within the noise of the baseline with 2.5% less rain and 0.010 less cloud cover, and
here they stand 0.18 K below it without the layer, with 2.5% less rain and 0.011 less cover. What section 37 read as
the pair holding 0.97 K beyond the sum of its two effects falls to 0.10 K at the ten-fold times, so the layer's larger
cost beside the stated times belonged to the fast diffusion. The cooling, the drying of the middle air, the cells'
strengthening, the weak response and the weak clear-sky rate of section 37 are therefore one effect of the diffusion
at its stated times, removed in its greater part by times ten times longer.

**The readings behind the decision of 30 November** [read; int]. From the records in hand, with no further run. The
Earth control's reading of the diffusion: it depends on the diffusion's times directly
(lab/validation/twin_runs_a15_candidate.json; notes/defect_log.md, A15 and B36). The decision took the stated times
because the Earth control, at home with those times, cuts its last five wavenumbers and the Moon's run at the stated
times does the same: the kinetic energy's tail ratio at σ 0.21, 0.44 and 0.86 reads 0.055, 0.097 and 0.187 in the
Earth control and 0.093, 0.188 and 0.261 at the stated times, and the smallest wave turns over in 1.0 to 1.7 and in
1.5 to 1.9 of the diffusion's time. At ten times the stated times the tail ratio reads 0.399, 0.518 and 0.717, beside
the baseline's 0.509, 0.629 and 0.822, the kinetic spectrum keeps one slope where the Earth control's steepens over
its last five wavenumbers, and the turnover reads 0.11 to 0.14 of the diffusion's time; of the four statements fixed
for `cand` one failed, its humidity's tail ratio reading 1.14 at σ 0.21 where the statement asked for less than 1. A
design run with the ten-fold times therefore gives up the likeness to the Earth control's spectrum on which the stated
times were chosen, whatever the present runs read. The sea site's night gaps: they belong to the nonlocal layer and
were first met under PlaSim's conversion (lab/validation/gcm_nonlocal.json and open_moon_corrected.json, `sea_site`;
notes/defect_log.md, B32). After midnight at the turned sea site over years 6 to 10, the layer under PlaSim's
conversion closes 71% of the gap in the vapour's fall and 63% of the gap in the lowest level's excess; the diffusion
at the stated times alone closes 12% and 5%, each marginal; and the two together 104% and 73%, falling to 44% and 47%
over years 26 to 30. Without the layer the ten-fold times leave the site's night measures inside the noise (`cand`:
B_L −0.25 K, the excess +0.05 K), where the stated times move them by +0.51 and −0.47 K. No record reads the site with
the layer at the ten-fold times, and the yearly reductions of the present runs hold no reading by local time. The
meeting of the mark therefore stands apart from the diffusion's times, and the size of the closing beside the layer
moved with them by 9 to 33 points of the gap.

**Limits.** One realization of each run, ten model years from one start; the yardstick is `base`'s spread under
another table. All six runs are still adjusting in year 10, so each effect is a difference of adjusting runs; the
stated times' effect still grows in year 10, so each share holds for its year or its window alone. Three sizes of the
time give one point between two ends, so the scale on which the effect lies is read from one share at each state of
the layer. The four times of the diffusion move together by one factor and the top friction keeps its lengths; which
of the four times holds the effect is unread. The nonlocal boundary layer's constants were fitted on Earth and are
carried to lunar gravity by the decision of 30 November 2026. The yearly reductions hold no reading by local time, so
the sea site's night gaps under the ten-fold times are unread, and no spectrum of these runs was formed. The table's
test is outside the approval, so the table's standing on these runs' states is unread. The clear-sky codes hold one
step in 143 (C29), the humidity is a held field (A10) and the relative humidity is reckoned over liquid at every
temperature (B20).

**What follows for the Open Moon's design run** [int; prop]. Under one clock at full light under the fitted table, the
cooling that section 37 gave to the corrected damping belongs to the diffusion at its stated times and follows its
strength: at ten times those times one tenth of it stays, 0.18 K alone and 0.28 K beside the layer in year 10, the
middle air stays within 0.02 of the partners' relative humidity, each cell stands 3% to 10% stronger, and the response
and the clear-sky rate are the partners'. The layer's cost beside this damping is 0.58 K, 0.10 K above its cost under
PlaSim's conversion. By the rules' grading the ten-fold times can stand (predictions 2, 4, 5 and 6 hold for
`both10_dyn`). The design run can take patch 23's conversion with each time of the horizontal diffusion stated at ten
times PlaSim's value, beside the nonlocal layer and the top friction at 546.4 and 2,732 days: the configuration of
`both10_dyn`. Its cost beside `pbl_dyn` is 0.28 K in year 10, with 0.061 mm/day less rain (2.6%), 5 kg/m² less vapour,
0.009 less cloud cover and the two cells 9.7% and 9.8% stronger; with the layer's own cost it stands 0.76 K below the
baseline `fixed_dyn`. Its own line reads a level of 296.1 K, 4.3 K below 300.31 K, where that of `pbl_dyn` reads 296.3
K and that of `fixed_dyn` 297.1 K. A15 then stands corrected in the design run, and the likeness to the Earth
control's spectrum, on which the stated times were chosen, is given up. Two matters go to the author:

- The damping's form in the design run. By the grading patch 23's conversion with the diffusion at ten times its
  stated times can stand, at 0.28 K beside the layer in year 10 and 2.6% less rain, with A15 corrected and the
  likeness to the Earth control's spectrum given up. The other forms: PlaSim's rates for the diffusion, without that
  cost, either by PlaSim's conversion with A15 standing (`pbl_dyn`) or by patch 23's conversion with each time stated
  at 27.32 times PlaSim's value, which gives the same rates by the conversion's arithmetic and which none of the six
  runs holds; or the stated times of the decision of 30 November, at 2.82 K beside the layer with the drier middle air
  and the stronger cells. The choice itself costs no machine time; a run of the form at 27.32 times beside `pbl_dyn`
  would take about 35 minutes and 2.7 GB.
- The ground for the size. Ten times is the size the candidate of 30 November held, with no anchor of its own: the
  Earth control's reading anchors the stated times, and under the earlier table the smallest wave turned over in 0.11
  to 0.14 of the diffusion's time at ten times, where the Earth control reads 1.0 to 1.7 and the baseline under
  PlaSim's conversion 0.04 to 0.05. Whether the design run states its diffusion by such a measure, and what the
  paper's version 2 says of A15 under the form chosen, are the author's to settle.

The table's test lies outside these runs' approval and is left out; it waits on the author's word. No run is proposed
as the next step; each run and reading named here waits on the author's word. Three would each settle a part:

- A continuation of `both10_dyn`, `pbl_dyn` and `fixed_dyn` to year 20, about 35 minutes and 2.7 GB each: it would
  read the level each configuration settles at and whether the ten-fold times' 0.28 K holds.
- The sea site's night measures and the spectra of `both10_dyn` from its stored raw output, by the scripts of the
  earlier records where they read this output as they read the earlier runs': a reading on one process, with no run.
  It would say what the ten-fold times leave of the night gaps' closing beside the layer and where their spectrum
  stands beside the Earth control's.
- The table's test on the state of `both10_dyn`: about 3.5 minutes and 15.7 GB for the rerun with snapshots and 8 to
  14 minutes for the reference pass.

**Addendum, 10 December 2026: the spectra and the sea site's night at the three sizes** [read; calc; int]. The
decision of 30 November kept the diffusion at its stated times on the ground of the Earth control's kinetic tail, and
the choice now lies among the stated times, ten times and 27.32 times. The same reading was made on the six runs of
the table above, from their stored output of years 6 to 10, with no model run. What counts as piled energy was fixed
beforehand and committed alone (`98183dd`, `lab/validation/diffusion_sized_spectra_rules.json`): the rule of 30
November (a slope over n = 17 to 21 flatter than that over n = 8 to 16 by 1 or more), a level or rising tail (that
slope at or above zero, or more energy at n = 21 than at n = 20), or a tail ratio at or above 1. The readings are in
`lab/validation/diffusion_sized_spectra.json`. The tail ratio is the mean kinetic energy at total wavenumbers 18 to 21
over the mean at 8 to 12, on the spectrum of fields averaged over 143 steps (71.5 hours), as the mean of the yearly
spectra of years 6 to 10; beside it stand the slopes of log E on log n over n = 8 to 16 and over n = 17 to 21. On the
lab's Earth control the ratio reads 0.055, 0.097 and 0.187 at σ 0.21, 0.44 and 0.82 from means over 3 days. The lab's
records hold no spectrum of Earth's observed winds: a spectrum falling as n⁻³ would read 0.122 by arithmetic, the
slope's attribution to analyses of the observed troposphere being cited from memory and unread in this work, and that
figure holds for instantaneous fields. No lunar value has an observed counterpart.

| Run (size of the time) | Tail ratio at σ 0.21; 0.44; 0.86 | Slope over n = 8 to 16 | Slope over n = 17 to 21 | E(21)/E(20) | Marks of piled energy | Humidity's tail ratio | Turnover over the diffusion's time |
|---|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.583; 0.666; 0.749 | −1.11; −0.60; −0.51 | −0.06; −0.94; −0.33 | 1.002; 0.939; 1.017 | the rule of 30 November and a level or rising tail; none; a level or rising tail | 2.39; 1.16; 0.79 | 0.04; 0.04; 0.04 |
| `damp10_dyn` (10) | 0.458; 0.568; 0.640 | −1.36; −0.64; −0.60 | −0.83; −1.65; −0.97 | 0.928; 0.909; 0.985 | none; none; none | 1.82; 0.78; 0.51 | 0.12; 0.12; 0.12 |
| `damp_dyn` (1) | 0.121; 0.226; 0.242 | −2.45; −1.38; −1.05 | −5.58; −5.27; −5.33 | 0.666; 0.727; 0.739 | none; none; none | 0.31; 0.12; 0.07 | 1.5; 1.5; 1.6 |
| `pbl_dyn` (27.32) | 0.631; 0.669; 0.828 | −0.93; −0.54; −0.29 | 0.07; −1.00; −0.04 | 0.991; 0.924; 1.075 | a level or rising tail; none; a level or rising tail | 2.69; 1.16; 0.84 | 0.04; 0.04; 0.04 |
| `both10_dyn` (10) | 0.496; 0.570; 0.716 | −1.18; −0.69; −0.41 | −0.61; −1.57; −0.53 | 0.930; 0.938; 1.016 | none; none; a level or rising tail | 2.07; 0.78; 0.56 | 0.11; 0.12; 0.11 |
| `nofactors_dyn` (1) | 0.136; 0.223; 0.312 | −2.15; −1.32; −0.81 | −5.57; −5.48; −4.57 | 0.678; 0.738; 0.741 | none; none; none | 0.33; 0.13; 0.08 | 1.4; 1.5; 1.5 |
| The Earth control, means over 3 days (σ 0.21; 0.44; 0.82) | 0.055; 0.097; 0.187 | −3.66; −2.52; −1.67 | −6.32; −6.51; −5.36 | 0.776; 0.653; 0.646 | none; none; none | 0.07; 0.03; 0.02 | 1.5; 1.4; 1.7 |

The spectrum by total wavenumber, each energy over the mean energy at n = 8 to 12 of its own spectrum, so that the
tail ratio is the mean of the last four columns:

| σ 0.21 | n = 13 | n = 14 | n = 15 | n = 16 | n = 17 | n = 18 | n = 19 | n = 20 | n = 21 |
|---|---|---|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.680 | 0.661 | 0.642 | 0.627 | 0.607 | 0.579 | 0.570 | 0.591 | 0.592 |
| `damp10_dyn` (10) | 0.637 | 0.602 | 0.577 | 0.544 | 0.516 | 0.492 | 0.451 | 0.462 | 0.428 |
| `damp_dyn` (1) | 0.455 | 0.391 | 0.355 | 0.299 | 0.239 | 0.176 | 0.130 | 0.106 | 0.071 |
| `pbl_dyn` (27.32) | 0.733 | 0.723 | 0.698 | 0.664 | 0.651 | 0.622 | 0.599 | 0.654 | 0.648 |
| `both10_dyn` (10) | 0.688 | 0.652 | 0.613 | 0.584 | 0.548 | 0.522 | 0.481 | 0.509 | 0.473 |
| `nofactors_dyn` (1) | 0.508 | 0.450 | 0.402 | 0.346 | 0.273 | 0.198 | 0.146 | 0.119 | 0.081 |
| The Earth control | 0.324 | 0.231 | 0.197 | 0.150 | 0.115 | 0.087 | 0.063 | 0.041 | 0.032 |

| σ 0.44 | n = 13 | n = 14 | n = 15 | n = 16 | n = 17 | n = 18 | n = 19 | n = 20 | n = 21 |
|---|---|---|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.858 | 0.803 | 0.765 | 0.752 | 0.730 | 0.717 | 0.706 | 0.641 | 0.601 |
| `damp10_dyn` (10) | 0.843 | 0.794 | 0.767 | 0.726 | 0.676 | 0.646 | 0.617 | 0.529 | 0.481 |
| `damp_dyn` (1) | 0.678 | 0.605 | 0.564 | 0.502 | 0.409 | 0.322 | 0.263 | 0.184 | 0.134 |
| `pbl_dyn` (27.32) | 0.861 | 0.820 | 0.794 | 0.771 | 0.745 | 0.727 | 0.694 | 0.653 | 0.603 |
| `both10_dyn` (10) | 0.836 | 0.788 | 0.733 | 0.717 | 0.680 | 0.645 | 0.611 | 0.528 | 0.496 |
| `nofactors_dyn` (1) | 0.695 | 0.627 | 0.579 | 0.518 | 0.413 | 0.323 | 0.259 | 0.177 | 0.131 |
| The Earth control | 0.446 | 0.382 | 0.326 | 0.270 | 0.201 | 0.154 | 0.104 | 0.077 | 0.051 |

| σ 0.86 | n = 13 | n = 14 | n = 15 | n = 16 | n = 17 | n = 18 | n = 19 | n = 20 | n = 21 |
|---|---|---|---|---|---|---|---|---|---|
| `fixed_dyn` (27.32) | 0.869 | 0.851 | 0.823 | 0.795 | 0.781 | 0.769 | 0.763 | 0.725 | 0.738 |
| `damp10_dyn` (10) | 0.845 | 0.823 | 0.789 | 0.738 | 0.721 | 0.697 | 0.657 | 0.607 | 0.598 |
| `damp_dyn` (1) | 0.756 | 0.688 | 0.639 | 0.589 | 0.470 | 0.349 | 0.264 | 0.203 | 0.150 |
| `pbl_dyn` (27.32) | 0.925 | 0.915 | 0.891 | 0.860 | 0.854 | 0.826 | 0.825 | 0.801 | 0.861 |
| `both10_dyn` (10) | 0.908 | 0.898 | 0.850 | 0.805 | 0.796 | 0.732 | 0.724 | 0.699 | 0.710 |
| `nofactors_dyn` (1) | 0.795 | 0.739 | 0.732 | 0.658 | 0.537 | 0.427 | 0.349 | 0.271 | 0.201 |
| The Earth control | 0.606 | 0.518 | 0.505 | 0.442 | 0.331 | 0.274 | 0.210 | 0.161 | 0.104 |

At 27.32 times the statement both runs hold marks of piled energy at σ 0.21 and at σ 0.86. At σ 0.21 the slope over n
= 17 to 21 reads −0.06 in `fixed_dyn`, flatter than its −1.11 over n = 8 to 16 by 1 or more, and +0.07 in `pbl_dyn`, a
level tail; at σ 0.86 the last wavenumber holds 1.02 and 1.08 times the energy of the one before it. At ten times
`damp10_dyn` holds no mark: its slopes over n = 17 to 21 read −0.83, −1.65 and −0.97 and its last step falls at every
level. `both10_dyn` clears the pile at σ 0.21, where its slope over n = 17 to 21 reads −0.61 against the +0.07 of
`pbl_dyn`, and keeps one mark at σ 0.86: its last wavenumber holds 1.02 times the energy of the one before it, while
its slope over n = 17 to 21 reads −0.53 against −0.04. At the stated times both runs fall off early at every level,
with slopes of −5.6 to −4.6 over n = 17 to 21, where the Earth control reads −6.5 to −5.4. The tail ratios read 0.583,
0.666 and 0.749 and 0.631, 0.669 and 0.828 at 27.32 times, 0.458, 0.568 and 0.640 and 0.496, 0.570 and 0.716 at ten
times and 0.121, 0.226 and 0.242 and 0.136, 0.223 and 0.312 at the stated times. The humidity's variance is piled at σ
0.21 at 27.32 times and at ten times alike (tail ratios of 2.39 and 2.69, and of 1.82 and 2.07), at σ 0.44 at 27.32
times alone (1.16 and 1.16 against 0.78 and 0.78), and at no level at the stated times. The smallest wave turns over
in 0.04 of the diffusion's time at 27.32 times, 0.11 to 0.12 at ten times and 1.4 to 1.6 at the stated times, where
the Earth control reads 1.4 to 1.7 from its means over 3 days. By the addendum's grading the outcome is stated level
by level, between two of its cases. Without the layer ten times clears what 27.32 times leaves: `fixed_dyn` holds
marks at two levels and `damp10_dyn` at none. With the layer ten times clears the pile at σ 0.21 and keeps the weakest
mark at σ 0.86, a last step rising by 2% on a tail that falls. The kinetic spectra therefore speak for ten times over
the rates as they have acted, most plainly at σ 0.21, and the humidity's variance stays piled there at both. The Earth
control's early fall is reached at the stated times alone.

| After midnight at the turned sea site, years 6 to 10 | Vapour's fall from 0.3 to 6.3 km, g/kg; from `fixed_dyn` | Lowest level's excess, K; from `fixed_dyn` | B_L, K | Night's share of the site's rain |
|---|---|---|---|---|
| `fixed_dyn` (27.32), the baseline; its spread s | 2.91; s 0.37 | 2.77; s 0.40 | −6.50 | 0.43 |
| `damp10_dyn` (10) | 3.05; +0.14 (within the noise) | 2.95; +0.18 (within the noise) | −6.40 | 0.35 |
| `damp_dyn` (1) | 3.81; +0.90 (an effect) | 3.65; +0.88 (an effect) | −6.34 | 0.20 |
| `pbl_dyn` (27.32) | 1.75; −1.15 (an effect) | 1.90; −0.88 (an effect) | −6.20 | 0.43 |
| `both10_dyn` (10) | 1.86; −1.05 (an effect) | 2.15; −0.62 (marginal) | −6.17 | 0.39 |
| `nofactors_dyn` (1) | 1.85; −1.06 (an effect) | 2.12; −0.65 (marginal) | −5.54 | 0.44 |
| CM1's turned box, at the baseline's heights | 3.58 | 2.77 | 1.24 | 0.08 |

The shares of the two gaps cannot be formed on these runs, because the baseline holds no gap to close: after midnight
`fixed_dyn` reads 2.91 g/kg in the vapour's fall from 0.3 to 6.3 km where CM1's turned box reads 3.58 at the same
heights, and 2.77 K in the lowest level's excess where the box reads 2.77 K. Under the earlier table the baseline read
6.70 g/kg and 6.96 K against the box's 3.72 and 2.77: at full light under the fitted table the cooler, drier baseline
already stands at the box's excess and below its fall. The measures themselves separate the layer from the diffusion.
With the layer the vapour's fall reads 1.75, 1.86 and 1.85 g/kg and the excess 1.90, 2.15 and 2.12 K at 27.32, ten and
one times the statement, alike within the baseline's spread (0.37 g/kg and 0.40 K), each below the baseline's and
below the box's. Without the layer ten times leaves both within the noise (3.05 g/kg and 2.95 K) and the stated times
raise them to 3.81 g/kg and 3.65 K. The night's share of the site's rain reads 0.43 in `fixed_dyn`, 0.35 in
`damp10_dyn` and 0.20 in `damp_dyn`, and 0.43, 0.39 and 0.44 with the layer, where the box reads 0.08. The layer's
night reading therefore stands apart from the diffusion's times in this climate too, and the box, formed for Terluna's
turned climate near 301 K, is no measure of a gap for runs near 298 K.

**The choice among the three forms, as this record sees it** [int]. The spectra add to section 39's grading a reason
for ten times over 27.32 times, and they leave the stated times as the only form with the Earth control's tail.
Between ten times and the stated times the choice is 2.5 K of cooling with a changed circulation against the likeness
to the Earth control's spectrum; no reading in hand sets a size between them.

- The stated times: they alone give the Earth control's fall at the truncation (slopes of −5.6 to −4.6 over n = 17 to
  21 beside the layer, tail ratios of 0.14, 0.22 and 0.31, a turnover of 1.4 to 1.5 of the diffusion's time) and clear
  the humidity's variance at every level, with A15 corrected. They give up 2.82 K beside the layer in year 10 with a
  net loss of 3.8 W/m² still standing, a middle air drier by 0.12 in relative humidity, cells a third to a half
  stronger and the weak response.
- Ten times: they keep nine tenths of that cooling away (0.28 K beside the layer), with the middle air, the cells and
  the response near the baseline's and A15 corrected, and they clear the kinetic pile at σ 0.21 that 27.32 times
  leaves. They give up the Earth control's fall (tail ratios of 0.50, 0.57 and 0.72, a turnover of 0.11 to 0.12), keep
  a last step rising by 2% at σ 0.86 beside the layer and the humidity's variance piled at σ 0.21 (2.07), and have no
  anchor of their own for the size.
- 27.32 times, the rates as they have acted: no cooling beyond the layer's 0.48 K, and the diffusion of every lunar
  run made before patch 23. They give up the most at the truncation: kinetic energy piled at σ 0.21 and 0.86 by the
  marks, the humidity's variance piled at σ 0.21 and 0.44 (2.69 and 1.16) and a turnover of 0.04 of the diffusion's
  time; and either A15 stands in the design run or the form under patch 23 at 27.32 times, which none of the runs
  holds, is taken on the conversion's arithmetic.

**Limits and cost of the addendum.** One realization of each run; years 6 to 10 of runs that still adjust. Each
spectrum is formed on fields averaged over 71.5 hours, so passing motion is averaged out, and the last step's rise at
σ 0.86 is 2% to 8% of one wavenumber's energy. The marks were committed with a trial on the earlier runs' stored
spectra already seen, as the rules addendum states. CM1's turned box belongs to another climate, and the site's
records sample the local time once in 71.5 hours; s comes from five years of a baseline that still cools. The lab's
readers were taken from this branch's worktree, the nonlocal work's own being gone; the trial returned the committed
numbers. Stored output only, no model run: the reductions took 101 s on 4 processes at nice 10 on the compute machine
(30 year files for the site's columns and 30 for the spectra, 5.3 MB written), and the readings ran on the laptop in
seconds.

## 40. The damping's three forms on a grid twice as fine, T42, read 11 December 2026

Section 39 and its addendum left the choice among three forms of the horizontal diffusion with the author: at T21,
beside the nonlocal layer, the stated times stand 2.82 K below the run under PlaSim's conversion in year 10, ten times
the stated times stand 0.28 K below it, and the stated times alone give the Earth control's tail. The finer-grid test
asks whether that dependence belongs to the coarse grid (`lab/design/gcm_finer_grid.md`). It runs the Open Moon at T42,
64 rows, on the same fifteen levels, at the shield's full light under the fitted table, with the nonlocal boundary layer
and the dynamics on the physics' step of 14.4 minutes, in three forms: `t42_plasim` under PlaSim's conversion, where
each time of the diffusion acts over 27.32 times its statement; `t42_ten` under patch 23's conversion with each T42 time
stated at ten times PlaSim's value; and `t42_stated` under patch 23's conversion at PlaSim's stated T42 times. The three
branch from the last restart of one spin-up, `spinup`, 20 model years from a cold start under PlaSim's conversion, and
run ten model years each. One driver ran the whole unattended on the compute machine as a chain of four stages
(`lab/tools/finer_grid_chain.py` at `a01e6df`, sha256 d2f7e64d…60dc, from the lab's code at `570ce4c`), and the chain
ended with code 0 after 12.9 hours. The rules, with nine predictions and the meaning of agreement among the forms, were
committed before the chain started (`570ce4c`; `lab/validation/finer_grid_rules.json`, sha256 bffa66b3…9b3f), and the
readings are in `lab/validation/finer_grid.json`. Lab code and model code are unchanged. Each number below is a
sensitivity of one model on fifteen levels and states nothing measured about the Moon.

**Integrity** [code; calc]. Read after the chain ended (integrity.py; out/integrity.json): each run's `plasim_namelist`
differs from that of the T21 run `pbl_dyn` in the lines the rules name and in no other, each of the 20 other input files
in each of the seven folders stands at the hash `pbl_dyn` recorded, the two surface files stand at the driver's record
(land over 0.6160 of the globe at T21 and 0.6158 at T42), and the restart from which each form starts is the spin-up's
`MOST_REST.00020` (sha256 6dae4c6f…1607).

| Run | Start | Lines of `plasim_namelist` that differ from those of `pbl_dyn` | The model's print: the day of the conversion; days over which divergence, vorticity, temperature and humidity are damped at n = 42; the top friction's days |
|---|---|---|---|
| `spinup`, and the three timing runs of one model day | cold | `MPSTEP = 14.4`; `NSTPW = 298`; `N_RUN_STEPS = 35760` (2,980 in the timing runs) | the 24-hour day; 1.6393, 8.1965, 20.7645 and 2.73217; 546.433 and 2,732.17 |
| `t42_plasim` | the spin-up's last restart | the same three lines | the 24-hour day; 1.6393, 8.1965, 20.7645 and 2.73217; 546.433 and 2,732.17 |
| `t42_ten` | the same restart | the three lines; `NDAMPTIME = 1`; `TFRC = 47208960.0,236044800.0` on the two top levels; `TDISSD = 51840.0`, `TDISSZ = 259200.0`, `TDISST = 656640.0` and `TDISSQ = 86400.0`, each on every one of the fifteen levels | the sidereal day; 0.6, 3.0, 7.6 and 1.0; 546.4 and 2,732 |
| `t42_stated` | the same restart | the three lines; `NDAMPTIME = 1`; `TFRC = 47208960.0,236044800.0` on the two top levels | the sidereal day; 0.06, 0.3, 0.76 and 0.1; 546.4 and 2,732 |

In each of the 53 segments (three timing runs, 20 years of the spin-up and ten years of each form) the model prints a
truncation of 42, 15 levels and 64 latitudes, a timestep of 14.400 minutes beside a dynamics step of 864.000 s, 2,980
steps a day and 298 a write, and echoes `NDYNSTEP = 1`, `NDEL = 4` on each level with `NHDIFF = 16`, `NPBL = 1`, `NPBLCG
= 1`, `NPBLENT = 1`, ZICEWF = 1 and ZICERF = 1 on each level, `NLWCORR = 1`, `NLWCEXP = 0`, `NEVAPPREC = 2`, GAMMA =
0.01 and GSOL0 = 1236.1201775833852, with the run's own `NDAMPTIME`, TFRC and four times of the diffusion (5,184,
25,920, 65,664 and 8,640 s under PlaSim's preset in `spinup`, `t42_plasim` and `t42_stated`; ten times those in
`t42_ten`). Every segment ended with exit status 0 and no Abort_Message, no stage failed, no folder was set aside and
the step stayed at 14.4 minutes. Each year's output holds 120 records, and every field read is finite. The largest
71.5-hour mean wind of a segment, as a share of the advective limit of 47.9 m/s, reads 0.25 to 0.40 in the spin-up, 0.40
to 0.43 in `t42_plasim`, 0.46 to 0.49 in `t42_ten` and 0.62 to 0.72 in `t42_stated`, against a gate of 0.90 (prediction
6 holds: no abort, code 0 at 14.4 minutes; the largest share lies inside the 0.60 to 0.85 expected).

The cold start froze 68% of the sea in the mean of year 1, with ice on the rows poleward of 26.5° N and of 40.5° S in
that year's last record, and laid snow deeper than 0.01 m on 23% of the land. The ice covers 24%, 8% and 2.3% of the sea
in years 2, 3 and 5 and 0.3% in year 10; the last of it lies poleward of 85° N in year 12, where the most iced cell
holds it through 91% of the year. The snow covers 5% of the land in year 2 and under 0.1% from year 7 on. From year 13
on no yearly mean of a cell holds sea ice or snow. At the branch, in the spin-up's year 20, the sea and the land are
free of both and the coldest surface of any output reads 276.2 K. In each of the ten years of each form no cell holds
sea ice or snow; the coldest surface of an output in year 10 reads 277.8 K in `t42_plasim`, 276.2 K in `t42_ten` and
274.9 K in `t42_stated`, whose coldest of the ten years is 273.5 K in year 4.

**The chain and its cost** [code]. The timing test ran one model day of 2,980 steps from the cold start in 159.1, 108.0
and 80.5 s on 4, 8 and 16 processes: 31.8, 21.6 and 16.1 minutes a model year with a run alone. The spin-up ran on 16
processes at 910 to 996 s a model year (15.2 to 16.6 minutes), 5.27 hours of run time for its 20 years. The load left
room for 4 processes to each form, and side by side the three took 2,487 to 2,553 s a model year over years 1 to 9 (41.5
to 42.5 minutes) and 2,132 s in year 10, 6.91 hours of run time for the ten years. With the driver's reading of each
segment's winds the spin-up's stage lasted 5.51 hours, the forms' two stages 7.25 hours and the chain 12.87 hours, from
2026-12-10T22:49:56Z to 2026-12-11T11:42:22Z. A model year fills 1.79 GB of a run's folder (0.51 GB of output, 0.88 GB
of the ice module's, 0.37 GB of the sea's and a restart of 0.03 GB): 35.8 GB for the spin-up, 17.9 GB for each form and
90.1 GB for the seven runs, which `du` prints as 84 GB in units of 2³⁰ bytes. The sizing note had estimated 34 minutes a
model year on 4 processes alone (25 to 49), 40 minutes side by side and 1.1 GB a model year. Prediction 9 holds: 31.8
minutes a model year on 4 processes within 17 to 68, and the whole within 20 hours; the spin-up's 5.3 hours and the
forms' 6.9 stand above the 4.7 and the 3.8 to 6.7 expected.

**The spin-up** [code; calc].

| Year of `spinup` | Surface, K | Net flux at the top, W/m² | Sea ice, share of the sea | Vapour, kg/m² | Relative humidity at σ 0.437 | Northern; southern cell, 10⁹ kg/s | Northern jet, m/s |
|---|---|---|---|---|---|---|---|
| 1 | 257.92 | +13.51 | 0.678 | 8 | 0.531 | 75; 77 | 2.4 |
| 2 | 269.03 | +20.12 | 0.240 | 16 | 0.486 | 86; 83 | 2.5 |
| 3 | 273.96 | +18.22 | 0.079 | 24 | 0.463 | 87; 94 | 3.0 |
| 5 | 280.14 | +12.71 | 0.023 | 46 | 0.401 | 88; 102 | 4.0 |
| 8 | 284.98 | +7.40 | 0.005 | 73 | 0.339 | 93; 106 | 5.4 |
| 10 | 286.91 | +5.39 | 0.003 | 87 | 0.319 | 93; 105 | 6.6 |
| 12 | 288.31 | +4.18 | 0.001 | 97 | 0.318 | 90; 101 | 7.8 |
| 15 | 289.71 | +2.73 | 0.000 | 109 | 0.328 | 91; 91 | 9.0 |
| 18 | 290.71 | +1.91 | 0.000 | 117 | 0.338 | 92; 84 | 9.7 |
| 19 | 290.94 | +1.64 | 0.000 | 120 | 0.336 | 89; 85 | 9.8 |
| 20 | 291.13 | +1.61 | 0.000 | 122 | 0.340 | 89; 83 | 10.1 |

The spin-up warms in every year, from 257.92 K in year 1 to 291.13 K in year 20, where it still gains 0.20 K a year
under a net flux of +1.61 W/m². Prediction 7 fails: the rules asked for 294 to 300 K in year 20, and the driver's own
figure reads 291.13 K, 1.13 K above the 290 K at which the chain would have ended. The rules took an e-folding time of
about 5 years from Terluna's lunar cold start at T21, which leaves about 1 W/m² after 20 years; an exponential approach
fitted to years 11 to 20 gives 7.4 years and a level of 292.6 K, and the spin-up's own line of net flux on surface
temperature over those years reads 0.90 W/m² per kelvin (correlation −0.99) and a level of 292.8 K. `t42_plasim`
continues the spin-up's form, so its ten years serve as years 21 to 30 of one course: over years 21 to 30 the line reads
0.84 W/m² per kelvin and 293.0 K, and the approach fitted to years 16 to 30 gives 292.8 K with 8.3 years. Under PlaSim's
conversion the T42 configuration therefore heads for about 293 K at the shield's full light, where `pbl_dyn` at T21
heads for 296.3 K by its own line and the design temperature is 300.31 K. The winds are further from level than the
surface: the northern jet's yearly mean rises in each year of the spin-up, from 2.4 to 10.1 m/s, by 0.05 to 0.39 m/s a
year over its last five years, and reads 11.3 m/s in year 10 of `t42_plasim`, where `pbl_dyn` holds 17.9 to 18.6 m/s.
The southern cell weakens from 108 × 10⁹ kg/s in year 6 to 83 in year 20 while the northern keeps 89 to 93 from year 10
on, and the relative humidity at σ 0.437 falls to 0.317 by year 11 and reads 0.340 in year 20.

**The course of the three forms** [code; calc]. Each effect is a difference of runs from the partner under PlaSim's
conversion, `t42_ten` and `t42_stated` less `t42_plasim` at T42 and `both10_dyn` and `nofactors_dyn` less `pbl_dyn` at
T21. The T42 years count from the branch, after the 20 years of the spin-up; the T21 years count from the settled warm
start of section 37's square.

| Year | `t42_plasim` (27.32): surface, K; net flux at the top, W/m² | `t42_ten` (10) | `t42_stated` (1) | At T42: ten times; stated, K | `pbl_dyn` (27.32) | `both10_dyn` (10) | `nofactors_dyn` (1) | At T21: ten times; stated, K |
|---|---|---|---|---|---|---|---|---|
| 1 | 291.33; +1.46 | 291.13; −1.04 | 290.89; −3.96 | −0.20; −0.43 | 300.60; −5.76 | 300.67; −6.08 | 300.76; −7.32 | +0.07; +0.16 |
| 2 | 291.49; +1.27 | 290.97; −0.44 | 290.44; −1.93 | −0.52; −1.06 | 300.02; −4.20 | 300.05; −4.79 | 300.03; −6.20 | +0.03; +0.02 |
| 3 | 291.63; +1.13 | 290.89; −0.07 | 290.28; −0.27 | −0.74; −1.35 | 299.54; −3.63 | 299.46; −4.00 | 299.28; −5.82 | −0.07; −0.26 |
| 4 | 291.76; +1.03 | 290.87; +0.14 | 290.31; +0.87 | −0.89; −1.45 | 299.07; −2.93 | 298.96; −3.24 | 298.54; −5.10 | −0.11; −0.53 |
| 5 | 291.89; +0.93 | 290.89; +0.38 | 290.49; +1.34 | −1.00; −1.39 | 298.72; −2.47 | 298.55; −2.74 | 297.85; −4.93 | −0.16; −0.87 |
| 6 | 291.99; +0.81 | 290.91; +0.21 | 290.70; +1.91 | −1.07; −1.29 | 298.42; −1.99 | 298.21; −2.53 | 297.19; −4.46 | −0.21; −1.23 |
| 7 | 292.09; +0.76 | 290.93; +0.30 | 290.95; +1.40 | −1.16; −1.14 | 298.17; −1.81 | 297.93; −1.89 | 296.53; −4.71 | −0.24; −1.64 |
| 8 | 292.17; +0.83 | 290.96; +0.42 | 291.13; +1.32 | −1.21; −1.04 | 297.95; −1.66 | 297.69; −1.66 | 295.87; −4.25 | −0.26; −2.08 |
| 9 | 292.24; +0.59 | 290.99; +0.48 | 291.24; +0.48 | −1.24; −1.00 | 297.71; −1.63 | 297.45; −1.61 | 295.27; −4.09 | −0.26; −2.44 |
| 10 | 292.29; +0.62 | 291.04; +0.55 | 291.23; +0.12 | −1.25; −1.06 | 297.52; −1.51 | 297.24; −1.61 | 294.69; −3.83 | −0.28; −2.82 |

From the common restart the three forms part within the first year. `t42_plasim` keeps the spin-up's course: its surface
rises in every year, from 291.33 to 292.29 K, by 0.17 K in year 2 and 0.06 K in year 10, while its net flux falls from
+1.46 to +0.62 W/m². `t42_ten` loses 1.04 W/m² in year 1, cools to 290.87 K by year 4 and regains 0.16 K by year 10, its
net flux positive from year 4 on and +0.55 W/m² in year 10. `t42_stated` loses 3.96 W/m² in year 1 and cools to 290.28 K
by year 3; its net flux then rises to +1.91 W/m² in year 6 and returns to +0.12 W/m² in year 10, a swing of 5.9 W/m²
within the ten years, while its surface warms to 291.24 K in year 9. The ten-fold times' effect grows through year 9 and
reads −1.16, −1.21, −1.24, −1.25 K in years 7 to 10. The stated times' effect reaches −1.45 K in year 4, returns to
−1.00 K in year 9 and reads −1.06 K in year 10. From year 7 on the two forms under patch 23's conversion stand within
0.25 K of each other (+0.03, +0.17, +0.25, +0.19 K, `t42_stated` less `t42_ten`), and both stand 1.00 to 1.25 K below
PlaSim's conversion. At T21 the grouping is the other one: there the ten-fold form follows PlaSim's conversion within
0.28 K and the stated times' effect grows in every year from year 3, to −2.82 K.

**The predictions** [calc]. Nine were fixed with their thresholds before the chain started; five hold and four fail.

| Prediction | Predicted; expected | Found | Outcome |
|---|---|---|---|
| 1. The spread shrinks: `t42_plasim` less `t42_stated`, surface of year 10 | Below 1.41 K, half the T21 difference; 0.7 K or less | 1.06 K | Holds; above the expected |
| 2. Ten times stays with PlaSim's conversion: `t42_plasim` less `t42_ten`, surface of year 10 | Within 0.3 K; within 0.2 K | 1.25 K | Fails |
| 3. The middle air: relative humidity at σ 0.437, year 10, `t42_plasim` less `t42_stated` | Below 0.06; 0.03 or less | 0.047 | Holds; above the expected |
| 4. The cells: each cell of `t42_stated` over that of `t42_plasim`, year 10 | Within 20%; within 10% | northern −6.3%; southern +21.9% | Fails, by the southern cell |
| 5. The net flux at the top, year 10, `t42_stated` less `t42_plasim` | Within 1.2 W/m²; within 0.6 | −0.51 W/m² | Holds |
| 6. The step holds | No segment above 90% of the limit, code 0 or 1 at 14.4 minutes; largest winds of 60% to 85% | Largest 72%, in `t42_stated`; code 0 at 14.4 minutes | Holds |
| 7. The spin-up's surface in year 20, as the driver reads it | 294 to 300 K; 296 to 299 K | 291.13 K | Fails |
| 8. The finer runs side with the weaker pair: the three forms' mean of year 10 | Middle air at or above 0.45 and each cell below 60 × 10⁹ kg/s; middle air 0.47 to 0.52 | 0.326; 85.2 and 80.1 | Fails |
| 9. The cost | 17 to 68 minutes a model year on 4 processes and the whole within 20 hours; about 34 minutes | 31.8 minutes; 12.9 hours | Holds |

Predictions 1, 3, 5, 6 and 9 hold, the first and the third above the narrower values expected. Predictions 2, 4, 7 and 8
fail: the ten-fold form leaves PlaSim's conversion by four times the bound, the southern cell of `t42_stated` stands
21.9% above that of `t42_plasim`, the spin-up ends 2.9 K below its lower bound, and the three forms' middle air and
cells stand on the far side of both thresholds of prediction 8.

**The outcome by the rules** [calc]. The forms agree where `t42_stated` and `t42_plasim` stand within 0.5 K of each
other in the surface of year 10, within 0.03 in the relative humidity at σ 0.437 and within 15% in each cell. They stand
1.06 K apart, 0.047 apart in the middle air, and 6.3% and 21.9% apart in the northern and the southern cell: the surface
and the middle air exceed their bounds, the cells exceed theirs in the southern cell, and the forms part. They still
part as at T21 where they stand more than 1.41 K apart in year 10, half the T21 difference, and 1.06 K lies below that.
The outcome is the rules' grade `between`: prediction 1 holds and the bounds of agreement fail, so the finer grid
reduces the dependence on the diffusion's times and keeps a part of it, and the rules name the fourth run of the sizing
note's risk 4 as the reading that would separate the grid from the diffusion. Between the stated times and PlaSim's
conversion the difference of year 10 falls from 2.82 K at T21 to 1.06 K, 38% of it, and the middle air's from 0.124 to
0.047. Between ten times and PlaSim's conversion it rises from 0.28 K to 1.25 K, so that at T42 the ten-fold times hold
1.18 of the stated times' cooling of year 10, where at T21 they hold 0.10. With the forms apart, the three T42 runs give
no reference climate, and the rule by which the finer run sides with a T21 form, written for forms that agree, gives no
siding; its readings are stated below beside that limit. The grade belongs to year 10. In year 7, the rules' window for
a chain that ends early, the two forms stand 1.14 K apart against a bound of 0.82 K, so a chain ended there would have
read the forms as parting as at T21: the T42 difference reaches its largest value, 1.45 K, in year 4, while the T21
difference grows through year 10.

**The three forms side by side, with the T21 forms** [calc].

| Reading | `t42_plasim` (27.32) | `t42_ten` (10) | `t42_stated` (1) | `pbl_dyn` (27.32) | `both10_dyn` (10) | `nofactors_dyn` (1) |
|---|---|---|---|---|---|---|
| Surface, year 10, K | 292.29 | 291.04 | 291.23 | 297.52 | 297.24 | 294.69 |
| Surface, years 9 and 10, K: globe; land; sea | 292.26; 289.58; 296.56 | 291.02; 288.21; 295.52 | 291.24; 288.50; 295.62 | 297.61; 295.52; 300.97 | 297.34; 295.24; 300.72 | 294.98; 292.71; 298.63 |
| Net flux at the top, year 10, W/m² | +0.62 | +0.55 | +0.12 | −1.51 | −1.61 | −3.83 |
| Relative humidity at σ 0.317; 0.437; 0.567, year 10 | 0.426; 0.356; 0.430 | 0.385; 0.314; 0.425 | 0.354; 0.309; 0.460 | 0.458; 0.501; 0.532 | 0.442; 0.483; 0.528 | 0.390; 0.377; 0.477 |
| Northern; southern cell, year 10, 10⁹ kg/s | 86.3; 73.1 | 88.5; 78.1 | 80.9; 89.1 | 50.9; 52.6 | 55.8; 57.7 | 67.5; 78.4 |
| Vapour column, years 9 and 10, kg/m² | 133.4 | 121.5 | 124.0 | 208.9 | 203.8 | 165.1 |
| Rain, years 9 and 10, mm/day: globe; land; sea | 1.99; 2.02; 1.95 | 1.91; 1.90; 1.93 | 1.79; 1.82; 1.75 | 2.34; 2.56; 1.99 | 2.28; 2.49; 1.94 | 1.99; 2.12; 1.79 |
| Share of the rain outside the convection scheme, years 9 and 10 | 0.33 | 0.33 | 0.27 | 0.23 | 0.22 | 0.24 |
| Cloud cover; above σ 0.4, years 9 and 10 | 0.506; 0.441 | 0.496; 0.433 | 0.478; 0.423 | 0.498; 0.434 | 0.489; 0.425 | 0.482; 0.417 |
| Absorbed sunlight; outgoing infrared, years 9 and 10, W/m² | 215.48; 214.87 | 214.97; 214.46 | 214.13; 213.83 | 213.18; 214.74 | 213.21; 214.82 | 211.43; 215.39 |
| Clear-sky outgoing infrared; the cloud's longwave; shortwave effect, years 9 and 10, W/m² | 234.08; 19.20; −27.93 | 233.40; 18.95; −28.24 | 233.88; 20.05; −29.11 | 237.92; 23.18; −30.92 | 237.60; 22.78; −30.84 | 236.82; 21.43; −32.17 |
| Surface by the year-10 state and 1.06 W/m² per kelvin, K | 292.9 | 291.6 | 291.3 | 296.1 | 295.7 | 291.1 |

Over years 9 and 10 `t42_ten` stands 1.25 K and `t42_stated` 1.03 K below `t42_plasim`, with 11.9 and 9.4 kg/m² less
vapour, 4.3% and 10.0% less rain and 0.011 and 0.028 less cloud cover. `t42_stated` absorbs 1.35 W/m² less sunlight than
`t42_plasim` through a cloud's shortwave effect 1.17 W/m² stronger, and `t42_ten` 0.51 W/m² less. Beside the T21 forms
every T42 form is colder and drier: the T42 surfaces of year 10 read 291.04 to 292.29 K where the T21 forms read 294.69
to 297.52 K, the vapour columns 121 to 133 kg/m² where T21 holds 165 to 209, and the rain 1.79 to 1.99 mm/day where T21
holds 1.99 to 2.34. `t42_plasim` sends out as much infrared as `pbl_dyn` (214.87 beside 214.74 W/m²) from a surface 5.35
K colder, with a cloud's longwave effect 3.97 W/m² weaker, and absorbs 2.30 W/m² more sunlight. The share of the rain
that falls outside the convection scheme reads 0.33, 0.33 and 0.27 at T42 and 0.23, 0.22 and 0.24 at T21.

**The middle air and the cells, beside the T21 forms** [calc; int].

| Run (size of the time) | Relative humidity at σ 0.317; 0.437; 0.567, global mean: year 1 | Year 10 | At σ 0.437 by band, 90° S to 90° N, year 10 | Northern; southern cell, 10⁹ kg/s: year 1 | Year 10 |
|---|---|---|---|---|---|
| `t42_plasim` (27.32) | 0.43; 0.34; 0.42 | 0.43; 0.36; 0.43 | 0.30; 0.32; 0.42; 0.41; 0.28; 0.24 | 91; 78 | 86; 73 |
| `t42_ten` (10) | 0.37; 0.29; 0.41 | 0.39; 0.31; 0.43 | 0.32; 0.27; 0.37; 0.37; 0.23; 0.20 | 86; 76 | 89; 78 |
| `t42_stated` (1) | 0.33; 0.27; 0.42 | 0.35; 0.31; 0.46 | 0.28; 0.23; 0.35; 0.37; 0.26; 0.30 | 62; 81 | 81; 89 |
| `pbl_dyn` (27.32) | 0.47; 0.52; 0.58 | 0.46; 0.50; 0.53 | 0.47; 0.46; 0.55; 0.55; 0.46; 0.47 | 40; 43 | 51; 53 |
| `both10_dyn` (10) | 0.45; 0.52; 0.58 | 0.44; 0.48; 0.53 | 0.46; 0.44; 0.53; 0.53; 0.43; 0.46 | 42; 47 | 56; 58 |
| `nofactors_dyn` (1) | 0.42; 0.50; 0.58 | 0.39; 0.38; 0.48 | 0.37; 0.32; 0.41; 0.43; 0.34; 0.37 | 44; 58 | 68; 78 |

At T42 the middle air of year 10 reads 0.356, 0.314 and 0.309 at 27.32, ten and one times the statement, so the two
forms under patch 23's conversion stand 0.005 apart and 0.042 and 0.047 below PlaSim's conversion; prediction 3 holds
(below 0.06). The cells read 86.3 and 73.1, 88.5 and 78.1, and 80.9 and 89.1 × 10⁹ kg/s. Those of `t42_ten` stand 2.6%
and 6.8% above those of `t42_plasim`. Those of `t42_stated` still move: its northern cell grows from 62 in year 1 to 81
in year 10, passing 84 in year 8, and its southern from 73 in year 3 to 89, so that prediction 4 fails by the southern
cell (+21.9% against a bound of 20%) in a year in which that cell gains 2.5 × 10⁹ kg/s.

By the thresholds of the siding rule each T42 form taken alone stands on the stated times' side: its middle air reads
below 0.43 (0.356, 0.314, 0.309) and each of its cells above 60 × 10⁹ kg/s (73.1 to 89.1). The three forms' mean, 0.326
with cells of 85.2 and 80.1, lies beyond the T21 form at the stated times (0.377; 67.5 and 78.4) and far from the weaker
pair (0.501 and 0.483; 50.9 to 57.7). Prediction 8 fails. It expected the finer runs beside the weaker pair on the
ground that a diffusion which leaves T21's scales nearly free stands nearest T21's weakest damping; all three T42 forms
damp the vorticity at wavenumber 21 over 219 days or longer, and all three hold the dry middle air and the strong cells
that set the stated times apart at T21. With each T42 surface 2.4 to 6.5 K below each T21 form's, the T42 state stands
away from all three T21 forms, the outcome the rules' last clause names: colder than each, and past the stated times'
form in the middle air and the cells.

The colder state limits that comparison, and the T21 runs size the limit. Within each T21 run the cells strengthen and
the middle air dries as the surface cools through its ten years. Each run's least-squares line of a reading on its
yearly surface temperature, extended to the year-10 surface of its T42 partner, gives:

| T42 form | Its surface in year 10, K | T21 partner; kelvin beyond that run's coldest year | Relative humidity at σ 0.437: the T21 line extended; found at T42 | Northern cell, 10⁹ kg/s: extended; found | Southern cell: extended; found |
|---|---|---|---|---|---|
| `t42_plasim` | 292.29 | `pbl_dyn`; 5.2 | 0.471; 0.356 | 72.7; 86.3 | 67.4; 73.1 |
| `t42_ten` | 291.04 | `both10_dyn`; 6.2 | 0.423; 0.314 | 78.3; 88.5 | 77.9; 78.1 |
| `t42_stated` | 291.23 | `nofactors_dyn`; 3.5 | 0.313; 0.309 | 83.8; 80.9 | 89.2; 89.1 |

At the stated times the T42 run stands on its T21 partner's lines: 0.309 beside 0.313 in the middle air, and 80.9 and
89.1 beside 83.8 and 89.2 in the cells. Under PlaSim's conversion and at ten times the T42 cells stand 6 to 14 × 10⁹
kg/s and 0 to 10 above the partners' lines, and the middle air 0.12 and 0.11 below them. By this sizing the colder state
accounts for the greater part of the cells' strength at T42 in each form, and for the middle air at the stated times
alone: under the two slower dampings the T42 middle air is drier than the colder surface gives by the T21 lines, by
about the 0.12 that parts the stated times from PlaSim's conversion at T21. The lines are extended 3.5 to 6.2 K beyond
the years they were drawn from, on runs in which the years and the cooling move together, so the sizing ranks the
readings and fixes no number.

**The response and the clear sky** [calc; int]. Only `t42_plasim` forms a response among the T42 runs. Between years 1
and 10 its surface warms 0.97 K while its net flux falls 0.83 W/m², 0.86 W/m² per kelvin, and its own line over years 3
to 10 reads 0.75 W/m² per kelvin (correlation −0.95) with a level of 293.1 K; its clear sky's outgoing infrared rises
1.18 W/m² per kelvin. `pbl_dyn` reads 1.38 W/m² per kelvin between its years 1 and 10, 1.06 by its own line with a level
of 296.3 K, and 1.34 in the clear sky. In `t42_ten` and `t42_stated` the net flux moves by +1.59 and +4.07 W/m² between
years 1 and 10 while the surface moves by −0.09 and +0.34 K: each run is adjusting to its changed diffusion, its own
line stays unformed (correlations of +0.79 and +0.04), and the weak response that marks the stated times at T21 (0.57
W/m² per kelvin) is left unread at T42. By each run's state of year 10 and the 1.06 W/m² per kelvin of the T21 line, the
three T42 forms head for 292.9, 291.6 and 291.3 K, 1.3 and 1.5 K apart from PlaSim's conversion, where the same
arithmetic puts the T21 forms at 296.1, 295.7 and 291.1 K, 0.4 and 5.0 K apart.

**The winds** [calc]. The oscillation study's reduction scripts, copied unchanged and held to their recorded hashes,
read the T42 runs' raw output; the polar wave is read on rows 2 and 63 of 64, at 85.1°, with a record of 298 steps of
864 s, as the rules restate it.

| Run (size of the time) | Polar wave at σ 0.119, north; south: its steady part, m/s | The part fitted at 9.43 years, m/s | The fit's residual, m/s | Range of the wave's size, m/s | Northern jet, `jet.north`, years 1 to 10, m/s | Range of the cells' difference, 10⁹ kg/s | Passing eddies' energy, north, J/kg: year 10; its range |
|---|---|---|---|---|---|---|---|
| `t42_plasim` (27.32) | 7.6; 7.2 | 0.26; 0.14 | 0.26; 0.31 | 1.29; 1.44 | 10.4 to 11.3 | 5.9 | 2.63; 0.18 |
| `t42_ten` (10) | 11.3; 10.2 | 0.20; 0.08 | 0.52; 0.48 | 2.24; 1.91 | 12.1 to 13.0 | 10.3 | 3.26; 0.27 |
| `t42_stated` (1) | 8.7; 9.5 | 2.45; 1.38 | 2.66; 1.42 | 3.34; 3.29 | 15.4 to 20.1 | 25.9 | 5.88; 1.99 |
| `pbl_dyn` (27.32) | 8.1; 8.0 | 0.18; 0.15 | 0.42; 0.42 | 1.30; 1.40 | 17.9 to 18.6 | 7.5 | 2.22; 0.21 |
| `both10_dyn` (10) | 9.0; 8.9 | 0.14; 0.07 | 0.38; 0.28 | 1.35; 0.80 | 18.2 to 18.9 | 5.0 | 2.25; 0.17 |
| `nofactors_dyn` (1) | 11.1; 10.3 | 0.16; 0.17 | 0.59; 0.51 | 2.16; 2.04 | 17.4 to 20.8 | 12.7 | 3.46; 0.71 |

`t42_plasim` and `t42_ten` hold the wave as the T21 runs do, with a part at 9.43 years of 0.08 to 0.26 m/s beside steady
parts of 7.2 to 11.3 m/s. In `t42_stated` the fit puts 2.45 and 1.38 m/s at that period and leaves a residual of 2.66
and 1.42 m/s: the wave changes through the run's ten years of adjustment, and a record of ten years leaves a drift at
one period inseparable from that change. The jets follow the form more strongly than at T21: the northern jet reads 10.4
to 11.3 m/s in `t42_plasim`, 12.1 to 13.0 in `t42_ten` and 15.4 to 20.1 in `t42_stated`, where the three T21 forms hold
17.4 to 20.8 m/s, and the passing eddies' energy in the north reads 2.63, 3.26 and 5.88 J/kg in year 10 beside 2.22,
2.25 and 3.46 at T21. In `t42_plasim` the jet still gains 1.0 m/s across the ten years; in `t42_stated` it rises 4.8 m/s
by year 6 and falls 2.8 m/s by year 10, and the cells' difference ranges over 25.9 × 10⁹ kg/s, where `t42_plasim` and
`t42_ten` range over 5.9 and 10.3.

**The spectra** [calc]. The kinetic energy by total wavenumber n = 1 to 42 at σ 0.21, 0.44 and 0.86, on fields averaged
over 298 steps (71.5 hours, T21's interval), as the mean of the yearly spectra of years 6 to 10. The tail ratio on T21's
wavenumbers is the mean energy at n = 18 to 21 over the mean at n = 8 to 12; the T42 tail ratio takes n = 38 to 42 over
the same middle; and the three marks of piled energy of `lab/validation/diffusion_sized_spectra_rules.json` are applied
at n = 42 (a slope over n = 34 to 42 flatter than that over n = 8 to 16 by 1 or more; that slope at or above zero, or
more energy at n = 42 than at n = 41; a T42 tail ratio at or above 1). The last column lies beyond the rules and was
formed after the spectra were seen: the turnover time of the smallest wave, a/(42 u) with u the root-mean-square wind
held in n = 34 to 42, over the time the diffusion of vorticity acts over at n = 42 (0.3 days times the form's factor),
set beside T21's a/(21 u) over n = 16 to 21.

| Run (size of the time) | Tail ratio on n = 18 to 21, at σ 0.21; 0.44; 0.86 | T42 tail ratio, n = 38 to 42 | Slope over n = 8 to 16 | Slope over n = 17 to 21 | Slope over n = 34 to 42 | E(42)/E(41) | Marks of piled energy | Humidity's tail ratio, n = 38 to 42 | Turnover over the diffusion's time |
|---|---|---|---|---|---|---|---|---|---|
| `t42_plasim` (27.32) | 0.587; 0.777; 0.532 | 0.453; 0.573; 0.389 | −1.30; −0.47; −1.13 | −0.15; −0.21; −0.55 | −0.71; −1.09; −0.36 | 0.990; 0.969; 1.129 | none; none; a level or rising tail | 7.23; 1.50; 0.59 | 0.09; 0.10; 0.12 |
| `t42_ten` (10) | 0.364; 0.628; 0.492 | 0.167; 0.308; 0.257 | −2.16; −0.81; −1.26 | −0.46; −0.47; −0.66 | −2.00; −1.92; −1.30 | 0.934; 0.941; 1.099 | none; none; a level or rising tail | 3.66; 0.83; 0.32 | 0.30; 0.33; 0.39 |
| `t42_stated` (1) | 0.153; 0.264; 0.406 | 0.007; 0.018; 0.037 | −2.99; −2.22; −1.45 | −1.94; −1.54; −1.04 | −6.43; −6.06; −6.60 | 0.762; 0.807; 0.854 | none; none; none | 0.16; 0.05; 0.03 | 7.95; 7.84; 7.74 |
| `spinup`, years 16 to 20 (27.32) | 0.720; 0.846; 0.545 | 0.577; 0.653; 0.402 | −0.86; −0.36; −1.10 | −0.04; −0.14; −0.58 | −0.78; −1.06; −0.35 | 1.016; 0.988; 1.123 | a level or rising tail; none; a level or rising tail | 7.67; 1.53; 0.59 | 0.08; 0.10; 0.12 |
| `pbl_dyn` (27.32), T21 | 0.631; 0.669; 0.828 | | −0.93; −0.54; −0.29 | 0.07; −1.00; −0.04 | | 0.991; 0.924; 1.075 at n = 21 | a level or rising tail; none; a level or rising tail at n = 21 | 2.69; 1.16; 0.84 at n = 18 to 21 | 0.04; 0.04; 0.04 |
| `both10_dyn` (10), T21 | 0.496; 0.570; 0.716 | | −1.18; −0.69; −0.41 | −0.61; −1.57; −0.53 | | 0.930; 0.938; 1.016 at n = 21 | none; none; a level or rising tail at n = 21 | 2.07; 0.78; 0.56 at n = 18 to 21 | 0.11; 0.12; 0.11 |
| `nofactors_dyn` (1), T21 | 0.136; 0.223; 0.312 | | −2.15; −1.32; −0.81 | −5.57; −5.48; −4.57 | | 0.678; 0.738; 0.741 at n = 21 | none; none; none at n = 21 | 0.33; 0.13; 0.08 at n = 18 to 21 | 1.44; 1.46; 1.52 |

At T42 the stated times alone leave a tail free of marks, as at T21. `t42_stated` falls with slopes of −6.43, −6.06 and
−6.60 over n = 34 to 42 against −2.99, −2.22 and −1.45 over n = 8 to 16, each last wavenumber holding 0.76, 0.81 and
0.85 of the energy of the one before it, where the Earth control at home falls with −6.5 to −5.4 over its last five
wavenumbers. `t42_ten` falls with −2.00, −1.92 and −1.30 and holds one mark, at σ 0.86, where its last wavenumber holds
1.10 times the energy of the one before it. `t42_plasim` falls with −0.71, −1.09 and −0.36 and holds the same mark, a
last step of 1.13; the spin-up's years 16 to 20 under the same form hold it too (1.12), with a second mark at σ 0.21, a
last step of 1.016. The humidity's variance is piled at σ 0.21 in `t42_plasim` (7.23) and in `t42_ten` (3.66), at σ 0.44
in `t42_plasim` (1.50), and at no level in `t42_stated` (0.16, 0.05 and 0.03). On T21's wavenumbers each T42 form's tail
ratio follows its form as the T21 partner's does: 0.587, 0.777 and 0.532 beside 0.631, 0.669 and 0.828 at 27.32 times,
0.364, 0.628 and 0.492 beside 0.496, 0.570 and 0.716 at ten times, and 0.153, 0.264 and 0.406 beside 0.136, 0.223 and
0.312 at the stated times, although every T42 form damps the vorticity at n = 21 over 219 days or longer [calc]. The
energy of the middle wavenumbers moves with the form: at σ 0.21 the mean over n = 8 to 12 reads 0.051, 0.082 and 0.220
J/kg at 27.32, ten and one times the statement (T21: 0.089, 0.098 and 0.156), so the tail ratios follow the middle as
well as the tail. The turnover reads 0.09 to 0.12 of the diffusion's time in `t42_plasim`, 0.30 to 0.39 in `t42_ten` and
7.7 to 8.0 in `t42_stated`, where the Earth control reads 1.0 to 1.7 and the T21 forms 0.04, 0.11 to 0.12 and 1.4 to
1.5: by this restated measure the Earth control's ratio lies between ten times and the stated times at T42, where at T21
the stated times hold it.

**Limits.** The start comes first: the three forms branch from a state that still warms 0.20 K a year under +1.61 W/m²,
with jets that still gain 0.05 to 0.39 m/s a year. `t42_plasim` rises 1.16 K from the spin-up's year 20 to its own year
10, as much as the forms differ (1.06 and 1.25 K), so each difference is a difference of three approaches to three
levels. `t42_stated` is read in the middle of a swing: its net flux ranges over 5.9 W/m², its difference from
`t42_plasim` runs from −1.45 to −1.00 K over years 4 to 10, and its cells still gain; the grade `between` holds in year
10 and would have read otherwise in year 7. The T42 runs stand 3.5 to 6.2 K colder than their T21 partners and come from
a cold start where those come from a settled warm one, so the comparison of grids mixes the grid with the state; the T21
runs' own lines size that and settle none of it. One realization of each form. The model's own diffusion at T42 is of
fourth order from wavenumber 17 where T21 holds second order from wavenumber 16, and the four times move together by one
factor with the top friction at its lengths. The surface is T21's carried to the finer grid, so the finer relief and
coasts stay out of the test. `lwcorr.dat` was fitted on a T21 state and its standing on the colder T42 states is unread;
from a cold start the common offset by which risk 3 of the sizing note would show is unreadable. The step, the share of
the rain outside the convection scheme (0.33 at T42 beside 0.23 under PlaSim's conversion) and the boundary layer's
constants change or stay with the grid apart from the diffusion. The turnover at T42 was restated after the spectra were
seen, and each spectrum is formed on fields averaged over 71.5 hours. The clear-sky codes hold one step in 298 (C29),
the humidity is a held field (A10) and the relative humidity is reckoned over liquid at every temperature (B20).

**What the test says for the held choice** [int]. The test was sized to tell whether the stated times' cooling and
drying at T21 are the coarse grid's. Its forms part, so it names no reference. It shows two things. All three T42 forms
are colder than any T21 form and drier in the middle air, with cells of 73 to 89 × 10⁹ kg/s where the T21 forms hold 51
to 78. And the dependence on the diffusion breaks between other forms: at T21 the stated times stand alone, 2.82 K below
a pair 0.28 K apart, and at T42 PlaSim's conversion stands alone, 1.06 and 1.25 K above a pair 0.19 K apart. In the days
over which the vorticity is damped at the truncation, the break lies between 8.2 and 3.0 days at T42 and between 11 and
1.1 days at T21, under diffusions of different order. For the three forms at T21, as this record sees it:

- The stated times gain the most. The readings that set them apart at T21, a middle air near 0.38 and cells of 68 and 78
  × 10⁹ kg/s, are met or passed by every T42 form (0.31 to 0.36; 73 to 89), the form under PlaSim's conversion included,
  and the T42 run at the stated times stands on its T21 partner's own lines. Their cost beside PlaSim's conversion falls
  from 2.82 K to 1.06 K in year 10, and they alone keep a tail free of marks on both grids. They give up what they gave
  up before, 2.82 K at T21 with a net loss of 3.8 W/m² still standing, and at T42 their turnover reads 7.7 to 8.0 of the
  diffusion's time, past the Earth control's 1.0 to 1.7 by a measure restated after the fact.
- Ten times lose their reason. By section 39's grading they could stand because they held the T21 climate within 0.28 K
  of PlaSim's conversion; at T42 they stand 1.25 K below it and 0.19 K from the stated times, with the middle air 0.042
  drier, while they keep a rising last wavenumber at σ 0.86 and the humidity's variance piled at σ 0.21 (3.66). Their
  nearness to the baseline is therefore a property of the T21 grid, and the size has no anchor on either grid. They keep
  A15 corrected.
- 27.32 times, the rates as they have acted, give up the most. At T21 they hold the moistest middle air and the weakest
  cells, furthest from every T42 form; at T42 they stand apart from both forms under patch 23's conversion and keep
  marks of piled energy (a last step of 1.13 at σ 0.86; the humidity's variance at 7.23 and 1.50 at σ 0.21 and 0.44).
  They keep the warmest climate of the three on both grids, and A15 stands with them.

The limits above bound this reading: the T42 runs are unsettled and 3.5 to 6.2 K colder than their T21 partners, and the
choice stays the author's.

**What would firm it** [prop]. Nothing is started; each step waits on the author's word. Costs are for the compute
machine, from the times and sizes measured here.

- A continuation of the three T42 forms from year 10 to year 20, side by side on 4 processes each at the measured 42
  minutes a model year: 7.0 hours of run time (7.4 with the driver's readings) and 54 GB, with 574 GB free now. It would
  say whether the swing of `t42_stated` ends, whether the two forms under patch 23's conversion stay together, and what
  level each form heads for. With the machine otherwise free and 8 processes to each form, a rate unmeasured side by
  side, the time falls toward the 3.6 hours of a run alone on 8 processes.
- The same protocol at T21: a cold start, a spin-up of 20 years under PlaSim's conversion with the layer, and the three
  forms for ten years from its last restart. About one hour (the spin-up in 25 minutes on 16 processes at the profile's
  74.5 s a model year, the forms in 35 minutes side by side) and 14 GB, after the driver takes its truncation, step and
  surface as arguments, with their tests. It would give each T42 form a T21 partner from a cold start, read in the same
  years, and so separate the grid from the start: the first limit of this record.
- The fourth run of the sizing note's risk 4: T42 with T21's damping on the shared scales (`NDEL` 2 and `NHDIFF` as
  namelist entries), ten years from the spin-up's last restart, 2.7 hours alone on 16 processes or 5.3 on 4, and 18 GB,
  with its rules fixed first. It would separate the grid from the diffusion on the scales the two grids share.

Three matters go to the author: the damping's form at T21, on which this record reads the test as speaking for the
stated times within the limits stated; which of the three steps, if any, comes first; and what the lab takes from a T42
configuration that heads for about 293 K at the sunlight scale's bound of 1.00, 7 K below the design temperature, where
the T21 configuration under the same form heads for 296.3 K.

**Cost of the reading.** Stored output only, no model run and no build. On the compute machine, at a one-minute load of
0.23 beforehand: the yearly, spectral and wind reductions of the 50 year files in 49 s on 8 processes at nice 10 (0.9 GB
written under agents/finer_grid), with trials of 4 s on one process beforehand, among them the restated spectra script
on year 10 of `pbl_dyn`, which returned the stored T21 spectrum exactly; the integrity and the reading scripts in under
a minute on one process. The T21 values of this section were formed again from the T21 runs' stored reductions by the
routines that formed the T42 values, and return the rules' own T21 figures. The record was formed on the laptop in
seconds. The scripts lie outside the Git tree, in agents/finer_grid/scripts on the compute machine, at the hashes that
`lab/validation/finer_grid.json` records.

## 41. The design climate at full light, 11 December 2026

Although the design run reached year 160 averaging 288.59 K over years 31–160 with zero 20-year windows satisfying
both trend bounds, the paired continuation with the six ice factors on satisfied both bounds in years 49–68 at
288.42 K while lowering absorbed sunlight by 18.24 W/m², outgoing infrared by 17.96 W/m², and rain by 16% at equal
age. Under the pre-registered rules, four of sixteen predictions passed, five missed numerically, and seven required
the design run's settled sample.

The [analysis of the two continuations](settled_climate.md) and its [numerical record](../validation/settled_climate.json)
report that verdict alongside three diagnostic calculations. Northern circulation and humidity shifted together
several years ahead of surface temperature, and two opposite-trend periods at nearly equal temperature differed in
northern infrared loss by 2.36 W/m², of which stored columns accounted for 2.22 W/m² through vapor and cloud while
leaving moisture transport open. Over a 300 K tropical sea, warmer clouds alone in sampled design columns reduced
absorbed sunlight by more than CM1's entire cloud field, and lunar NSSL's heat budget warranted a per-step check of
freezing and melting tendencies (C32). In the later design air, the central ground-cover map cut global solar
absorption by 1.05 W/m² whereas darker exposed soils reversed the sign, leaving coupled temperature responses open.

## 42. Polar water, cloud phase and land cover at full light, 11 December 2026

Following section 41 with unit ice factors, the [process study](open_moon_budgets.md) and its
[numerical record](../validation/open_moon_budgets.json) verified that polar water budgets match storage at every
output interval in years 71 and 118, with wind transport supplying 95% of the second-half difference and replacing
sampled-field export estimates for those two years.

On paired cloud columns, applying ice optics to liquid-free frozen layers narrowed both solar and infrared gaps
between ExoPlaSim and CM1, while in the final ten days of lunar NSSL particle settling returned condensate to vapor
at unchanged temperature worth 8.79 W/m², leaving C32 open over longer windows. In the land tests, switching soils
under identical initial plants shifted the global mean by 2.03 K over years 6–10 while all four dynamic maps
continued drifting at year 40, measuring climate sensitivity to surface assumptions while leaving surface design open.

## 43. Retaining condensate, predicting phase and testing the proposed soils, 11 December 2026

In the [new comparisons](open_moon_trials.md), original NSSL settling returned 0.426 mm/day of condensate to vapor at
unchanged air temperature, whereas an optional count-retention repair cut the microphysical heat excess from 12.02 to
0.29 W/m² over days 410–470 after a days 410–420 replay traced most of that vaporization energy to rain transfers
following negative particle counts produced by the final scalar update. Over those 60 days the repaired atmosphere cooled and exceeded eight of nine equilibrium limits. In parallel, a
gradual phase change was tested on paired columns: although it improved cloud radiation on both Morrison and NSSL
samples, ExoPlaSim still overstated cloud solar cooling by 48.55 W/m² and infrared trapping by 75.60 W/m² on the
repaired 120 s sample until CM1's paths, phase, masks, and particle sizes were supplied, cutting the gaps to 9.88
and 4.26 W/m².

Holding vegetation and soils fixed, darkening biological crust warmed the global surface by 1.21 and 1.54 K relative
to pale crust over years 6–10 from restarts at years 70 and 117 respectively, and by 0.79 and 0.50 K against uniform
0.20 land reflectance across those two ten-year adjustments from one simulation. All comparisons used 400 ppm carbon
dioxide and unit ice factors under the original 20-year settling criteria, with paired tests and input identities
stored in [validation/open_moon_trials.json](../validation/open_moon_trials.json).

## 44. Joint transport and cloud particle areas, 12 December 2026

Because [the lunar box](open_moon_transport.md) with joint advection of mass, number, and graupel volume still lost
droplet counts during boundary-layer mixing, applying the same implicit boundary-layer operator to both cloud moments
with closed exterior faces cut settling transfer to 7.08e-07 W/m² over days 410–470 under the ordinary settling
routine and lowered the column residual from +14.715 to −0.950 W/m². That joint-mixing run passed all nine criteria
at day 830, while the comparison pairing joint advection with the earlier retention rule passed all nine at day 710.

Predicting separate optical areas for cloud ice and falling snow lowered paired solar and infrared mean absolute
errors from 32.40 and 50.95 W/m² to 21.70 and 24.93 W/m² over days 770–830 of the joint-mixing run while keeping the
mixed-phase law and interpolated CM1 cloud fraction, and supplying CM1 masks and total paths alongside predicted phase and sizes lowered them to 9.92 and 8.10 W/m²,
whereas predicting amount and occurrence from neighbouring thermodynamic profiles transferred poorly across
microphysics schemes. Under unit ice multipliers, 400 ppm carbon dioxide, and the global settling criteria, the
[record](../validation/open_moon_transport.json) covers the 300 K prescribed sea and offline radiation.

## 45. Cloud water and the full-light climate, 12 December 2026

On [paired marine columns](open_moon_columns.md) over days 770–830, a saturated-ascent condensate estimate with
fitted retention cut summed absolute layer biases from 40.28 to 19.80 g/m² while remaining 18.17 g/m² below CM1's
62.31 g/m²; paired with revised cloud phase and sizes, adding that water estimate improved each band separately yet
raised mean absolute net error from 10.84 to 12.58 W/m², and eleven of twelve fresh condensate-bearing intervals
likewise favoured phase and size alone.

Across 4–8 km spacing, 30–120 s step limits, and 288–306 K seas, joint transport and mixing preserved positive
particle counts across 439,711,103 sampled cell-species combinations at or above 10⁻⁸ kg/kg even though rain stayed
sensitive to grid and step, and at a 30 s limit in developed weather temperature and vapor additions plus pressure
updates accounted for 0.991 W/m² of the 1.068 W/m² microphysical heat excess.

In the [global continuations](open_moon_columns.md#climate-with-an-adjusting-sea) at full shield light, unit ice
factors, 400 ppm carbon dioxide, and 0.20 bare land reflectance, revised phase and size first satisfied both trend
bounds in years 28–47 at 284.08 K (years 31–160 mean 284.06 K), while adding the cloud-water estimate satisfied them
in years 31–50 at 285.85 K (years 31–160 mean 285.86 K), against 288.59 K in the original run whose two bounds
passed only in separate windows; local temperatures, snow distributions, and residual net fluxes are archived in
[validation/open_moon_columns.json](../validation/open_moon_columns.json).

## 46. Coupled basin circulation, salinity, and early deep heat storage, 13 December 2026

Reopening the November ocean assessment on the basin geometry, the [paired two-year sea study](open_moon_seas.md)
and its [numerical record](../validation/open_moon_seas.json) coupled ExoPlaSim to MITgcm (15 levels, 4 m surface
layer, JMD95Z equation of state, GGL90 turbulence closure, thin-ice heat fix) from year 60 of the revised-phase
full-light run with practical salinity 35 in South Pole–Aitken and fresh water elsewhere. In year 62, circulation
narrowed the local water temperature range from 4.31 to 2.88 K while widening the local land range from 16.83 to
18.53 K and cooling the global surface from 284.09 to 281.81 K. At the same time, water below 243 m gained
+36.44 W/m² per unit wet area (64.3% in the large near-side basin and 20.7% in South Pole–Aitken) from cold initial
deep water (277.65 K mean), showing that early cooling blends circulation effects with deep-profile adjustment.

Seawater in South Pole–Aitken left that basin 0.82 K warmer (285.16 against 284.34 K) and raised the global mean by
0.12 K relative to the circulating freshwater control. Three one-year perturbations run in year 62 from the coupled
year-61 state moved global surface temperature to 282.276 K under the revised cloud-water estimate, 281.880 K under
dark biological crust, and 281.636 K under pale crust, leaving equilibrium temperature and multidecadal cycles open.
Section 47 tests the sensitivity to the deep initial temperature.

## 47. Initial deep temperature and surface heat exchange, 13 December 2026

In the [paired test of the initial profile](open_moon_deep_water.md), halving the initial temperature
contrast below 243 m with the layer centred at 198 m in the large near-side basin reduced its second-year
deep heat uptake with currents from 57.58 to 46.29 W/m² of basin area. Relative to isolated columns,
currents cooled the global surface by 2.28 K at the original start and 2.24 K at the warmer start.
Over the whole water area the extra net heat supplied to liquid water fell from 24.98 to 22.94 W/m²,
with lower evaporative heat loss and greater absorption of sunlight contributing most at both starts.

Currents deepened the mixed layer by day and night and narrowed the local temperature range over water
in both comparisons. In year 62 the two starts agreed on the sign of the circulation effect on net
surface heating over 97.2% of water area, compared with 70.7% of land for precipitation. The
[numerical record](../validation/open_moon_deep_water.json) separates surface heat exchange from storage
by depth and local redistribution. The two years measure adjustment to circulation and the chosen profile,
leaving coupled equilibrium and sensitivity to other initial states open.

## 48. Cloud water and basin circulation, 13 December 2026

With the same atmosphere and the warmer deep profile from section 47, the
[paired comparison of cloud water estimates](open_moon_cloud_seas.md) changed only the
water amount supplied to radiation. In year 62 the ascent estimate raised the global
surface mean by 1.03 K in each ocean mode, to 285.16 K over isolated columns and 282.92 K
with currents. The difference of 2.24 K between ocean modes includes 1.24 K from cooling
on land, where daily lows declined more than highs. Over water, highs declined more and
the daily range narrowed under both cloud treatments.

With currents, the upper 243 m lost 8.57 W/m² under the reference treatment and 0.67 W/m²
under the ascent estimate. Deeper water gained 32.22 and 30.21 W/m² respectively. The
[numerical record](../validation/open_moon_cloud_seas.json) separates these two years of
adjustment from an earlier all-freshwater pair in which the surface contrast narrowed
from 3.24 K in year six to 2.16 K in year eighteen. The eventual contrast with seawater
in South Pole–Aitken remains open.

## 49. Freshwater ice growth and melt, 13 December 2026

Across both cloud treatments in section 48, [ice in Rozhdestvenskiy](open_moon_freshwater_ice.md)
persisted through the second year of circulation in the same eight of eleven cells.
The same cells retained ice at every observation from year 2 through year 20 in the
earlier all-freshwater control. Over its final five years the northern basin lost an
average of 0.028 m of ice per year as gains fell to 0.502 m against losses of 0.530 m.

The [annual observations](../validation/open_moon_freshwater_ice.json) distinguish local
thickening from an increase in total volume. From the end of year 16 to the end of year 20,
the thickest cell grew by 0.660 m while ice volume across all basins declined by 7.6%.
Because the ocean continued to warm at depth, the eventual thickness and extent with
seawater in South Pole–Aitken remain open.

## 50. Regional warmth during ocean adjustment, 13 December 2026

In the [twenty-year freshwater control](open_moon_regional_warmth.md), low-latitude
water exported heat in every year as the ocean gained heat at depth. Between years
4–8 and 16–20, the highest five-year land air mean rose by 0.58 K and shifted to the
Near-side Sea. The [regional map](../validation/open_moon_regional_warmth.svg)
locates the largest local increase, 2.04 K, at 36° N.

Across the shorter pairs with seawater, warming only the deep Near-side Sea at the
start changed the second-year land air mean with currents by +0.002 K, compared with
+1.10 K from estimating cloud water from ascent at the warmer start. The
[numerical record](../validation/open_moon_regional_warmth.json) separates these
comparisons from the long freshwater adjustment. The thermal distribution after the
coupled ocean settles remains open.

## 51. Ocean models and the atmospheric comparison

On 13 December 2026 the lab concluded the Open Moon ocean series in sections 46–50.
In the global model at full light, [reducing slab depth](ocean_models.md) from 50 m to
15 m at the original freezing threshold more than tripled the mean local temperature
range over water in years 71–80. The mean nighttime rain rate over water rose by only
0.023 mm per 24 hours. Because these averages span the whole ocean, testing agreement
with Cloud Model 1 (CM1) still requires sampling the same locations under comparable
atmospheric forcing and sea temperatures.

### Proposed Earth test

The lab has examined dilution in published CM1 simulations (section 15) and compared
the global model's convection schemes on Earth, including runs on fifteen levels
(section 12) and runs with observed sea temperatures (section 19). The open question in
step 3 of section 1 is how well CM1 reproduces rain and upper-air temperatures when
observations constrain the large-scale atmospheric forcing.

Before a run, check the available period and forcing fields from the Tropical Warm Pool
International Cloud Experiment (TWP-ICE). Identify which rain and upper-air observations
contributed to constructing the forcing, so that the comparison distinguishes independent
measurements from quantities already constrained by the inputs. The proposed Earth
boxes in step 4 would then compare prescribed ascent with ascent responding to the
simulated atmosphere. The gravity pair and the rotating waterworld follow in steps 5 and 6.

## 52. Rain and upper air at the original sites

The [comparison of saved weather at the November sites](open_moon_agreement.md) on
13 December 2026 used the historical Near-side Sea storm as a fixed reference. In
years 31–160 at full light with a 50 m slab, revising cloud phase and particle sizes
reduced the share of rain that would need to change quarters to match that storm
from 23.19% to 10.91%. The revised run met the original 15% timing tolerance in all
thirteen decades, even as the mean rain rate rose from 3.331 to 3.526 mm per 24 hours.
After midnight the revised rate still exceeded the historical storm rate elevenfold.

During the early intervals when all three slab runs shared sea temperatures near
300 K, the nighttime share changed from 40.8% to 41.5%. The later shift toward
afternoon rain developed as the climates adjusted. Against a separate 300 K storm
experiment with steady sunlight, both original and revised upper-air temperatures
differed by less than 3 K at 40 and 60 km. The revised global model had about a
third less column vapour than that storm experiment.

The [numerical record](../validation/open_moon_agreement.json) identifies four
atmospheric fields missing from the 458 full-light year files. Replaying years
157–160 with the fields saved supplied the daily forcing for the following test.

## 53. Storms under the updated climate

The [comparison over the same six sea cells](open_moon_matched.md) used the
lab's imposed ascent and Morrison microphysics with a 293.175 K sea under full
sunlight. Compared with the 30 November lab pair, the fraction of rain that would
need to change quarters declined from 42.92% to 12.20% and the absolute temperature
differences at 40 and 60 km fell from over 8 K to under 1.4 K. CM1 produced 3.238
against 3.612 mm of rain per 24 hours, with only 7.35% falling at night against
19.17% in ExoPlaSim. After midnight on day three the low wind reached 84.2% of
its target against an 85% minimum.

The sea absorbed 196–197 W/m² of sunlight in both clear-sky calculations. With
clouds included it absorbed 104 W/m² in CM1 and 178 W/m² in ExoPlaSim. CM1
produced far more suspended ice in the upper air. The [numerical
record](../validation/open_moon_matched.json) distinguishes adjustment under
the original executable from measurement after a negative gas absorption
calculation interrupted CM1. A separate trial limited absorption to zero
where it became negative. The large solar difference preceded that change.

The [17 December replay of falling rain and snow](falling_water.md) traced
water through the same six columns. Snow crossed atmospheric layers and
sublimated in all 767 intervals with a dry surface. Across the full sample
73.2% of newly formed precipitation reached the sea. Excluding direct snow
sublimation, evaporation accounted for 22.68% of evaporation plus surface
precipitation in ExoPlaSim and 37.42% in CM1. The latter includes water
evaporated from melting snow and graupel. Evaporation at the sea surface
is a separate term in the water budget.

## 54. High ice and radiation at the Near-side Sea

In the [radiation calculations on saved columns](open_moon_high_ice.md),
omitting suspended ice above about 59 km in CM1 increased sunlight absorbed
by the sea by 37.35 W/m² and infrared escape by 112.27 W/m². These changes
closed 51% and 78% of the differences in section 53. Giving the upper three
layers of ExoPlaSim the storm's ice mass per cloudy area, cover and particle
sizes reduced solar absorption from 178.95 to 107.29 W/m². The lower clouds
already shaded the water more strongly in CM1, reducing the effect of
additional ice on the sunlight reaching the water.

The prescribed circulation supplied vapour to CM1's upper air in the
afternoon, largely because condensation removed water there in ExoPlaSim.
ExoPlaSim assigns radiation an ice amount from a separate height profile.
Determining how much ice remains aloft therefore requires tracing the fate
of that afternoon condensate. The numerical correction in CM1 added most of
its vapour in the morning and after midnight, with a possible influence on
later weather. The [water budget](../../notes/cm1.md#water-conservation-on-unequal-layers)
identifies a source of error on layers of unequal thickness.

## 55. Vapour conservation and high ice turnover

In the [reconstruction from saved fields](open_moon_ice_residence.md),
weighting the vapour correction by layer thickness restored the original
column budget by removing 95.9% of the compensating water below 20 km.
Limiting the prescribed drying locally left 0.241 mm per 24 hours of
unmet demand, which requires a separate entry in the forcing budget.
The sampled air near 85 km had positive or zero vapour before correction
throughout, and the immediate difference in ice growth between the two
treatments was small. Changes to subsequent convection remain open.

Above 58.79 km the estimated turnover time of suspended ice was 35 Earth
hours. With continuing growth and transport the mass took 99–102 hours
to fall to half its afternoon peak. Using the earlier measurement day's
growth, transport and cover in the two layers near 67 and 85 km reduced
the next day's differences in sunlight absorbed by the sea and infrared
escape by 75% and 94%. With the same storm estimates of loss time, the
prescribed vapour supply, estimated growth fractions and ExoPlaSim's own
cloud cover, the reductions were 37% and 32%.

The comparison favours more persistent upper ice in ExoPlaSim at this
site, especially near 85 km. Both days used the same circulation and a
prescribed sea temperature of 293.175 K. The local comparison can pause
with both ice factors at one. Independent tests of cloud growth and area,
the response of the coupled climate and the Earth comparison in section
51 remain open.

## First steps, at the author's word [prop]

The original November proposal below records the initial priorities. Sections 9, 12, 15
and 19 report the subsequent Earth comparisons, and section 51 describes the remaining
test under observed atmospheric forcing.

1. After a rights review, read CM1's RCEMIP output at 300 K, at 1 km and, if CM1 ran it, at 200 m, through the
   dilution report's zero-buoyancy inversion: no runs, and it settles whether CM1 at the lunar grid's scaled spacing
   dilutes as ERA5 does. Section 15 takes this step: CM1 reads 0.45 to 0.52 per km across those grids, beyond ERA5's
   range, and the finer grid raises the rate.
2. With the GCM ports of `PLAN.md` step 2 in place (simplified Betts–Miller, the fifteen-level set, the gust and the
   evaporation from drop sizes), run the Earth control beside Kuo (about 3 hours) and read Palmer and Singh's
   diagnostic on its raining tropics.
3. With stage 3 built and the DGW ported (patch 10 of the lab's CM1 series), run the gravity pair under prescribed
   cooling, each member then under DGW against its own radiative–convective equilibrium (about 24 hours).
