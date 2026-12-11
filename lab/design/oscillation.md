# The ten-year swing of the Open Moon's corrected run

The Open Moon's run `design_corrected` swings between its hemispheres with a period near ten model years and an
amplitude that halves in each cycle (`gap_series.md`, sections 31 and 32). This note reads the swing's memory,
clock, decay and links from the stored raw output and the model's code, with no model run, on 10 December 2026. The
plan was committed alone before any phase was computed (`lab/validation/oscillation_hunt_rules.json`, `d1812cf`),
the figures are in `lab/validation/oscillation_hunt.json`, and the readings of the polar wave, made after the phases
were seen, are marked as beyond the plan. Each run is one realization at T21 on fifteen levels; nothing here is
measured about the Moon. Tags: [code], [calc] arithmetic here, [int] interpretation, [prop] proposal.

## 1. The finding

**The swing is a beat of two polar winds** [calc; int]. Over each polar cap, between σ 0.12 and 0.32, the wind of
zonal wavenumber 1, a flow across the pole, has two parts. One follows the Sun and circles the ground once in
1,417.5 steps. The other is a free wave that circles once in 1,429 to 1,431 steps, within a step of the 1,430 in
which the dynamics count one turn of the planet, so that it keeps its place in the frame where the air's angular
momentum is conserved. The two pass each other once in 9.9 to 10.1 years by the fit, and the cells' difference
swings with 10.0 to 10.2 years.

**Two settings make the clock** [code; calc]. PlaSim steps its dynamics by `delt` = 2π/`ntspd`, one turn of the
planet in the model day's 1,430 steps, while the physics and the Sun advance 1,800 s a step (`NDYNSTEP` = 0, defect
A14). Patch 04's synodic clock (`NSUNCLOCK` = 2) moves the Sun round the ground in 708.74 hours, 1,417.47 steps. The
Sun therefore passes westward through the dynamics' frame once in 1/(1/1,417.47 − 1/1,430) = 161,800 steps, 9.43
model years. Under the physics' step (`NDYNSTEP` = 1) the planet turns in 1,311.44 steps and the Sun passes eastward
through that frame once in 1.022 model years, the orbit's year.

**The free wave is the memory, and the top friction damps it** [calc]. The free part starts at 11.7 m/s at 86° N and
16.3 m/s at 86° S (σ 0.119) and e-folds in 15 to 16 years. The two levels under the top friction of 1.53 and 7.64
model years hold a third of the polar eddies' kinetic energy, which implies 12 to 15 years for the wave; the fit of
the cells' swing gives 13.1 years (12.6 to 17.1 over three fits), 0.46 of the amplitude kept over a period. The
sea's mixed layer, the soil, the air's heat and the zonal-mean momentum under the friction hold no memory of the
swing.

## 2. The loop in words

At 86° N the Sun-following part (12.6 m/s) exceeds the free part, so their sum swings between 6 and 22 m/s and its
angle to the Sun between 90° and 172°; at 86° S the free part exceeds the Sun-following part (1.2 m/s), so the wind
keeps its size while its angle to the Sun turns through 360° in ten years [calc]. With that angle the eddies' fluxes
of heat and of momentum into each cap change. As the northern cap's upper air warms (0.5 K between the caps), the
northern cell and jet weaken, and the southern hemisphere runs half a period apart. Each cap's middle troposphere
dries about 0.65 years behind its hemisphere's cell, the clear sky's outgoing infrared then differs by 3.6 W/m²
between the hemispheres, and the stronger cell carries the 3.0 W/m² of contrast at the top across the equator
[calc]. The beat's period is kinematic, set by the two step counts, and the friction alone damps the free wave; each
swing of the cells is a response to the beat [int].

## 3. The stores and the links

| Store or link | What the code gives [code; calc] | What the output shows [calc] | Standing [int] |
|---|---|---|---|
| The sea's mixed layer | 50 m, 2.15 × 10⁸ J/m²/K; 4.3 W/m² for each kelvin of a ten-year swing; no horizontal diffusion, no deep layer | Its contrast swings by 0.053 K; its uptake is −0.4% of the swing in the energy carried across the equator, the top's flux 99.8% | Excluded |
| The air's heat and vapour | 74,860 kg/m², 7.6 × 10⁷ J/m²/K, as much as 17.5 m of sea | Storage 1.2% of that swing | Excluded |
| The soil's heat | 12.4 m in five layers; slowest mode 2.9 years; 0.32 W/m² per kelvin | Uptake −0.6%, 0.02 W/m² | Excluded |
| The soil's water | A bucket of 0.5 m; wetness limits evaporation below 0.2 m | Water and evaporation swing in phase between 30° N and 60° N, 0.5 years behind the rain; water over evaporation 0.18 years | Follower |
| Zonal-mean momentum of the top two levels | Friction of 1.53 and 7.64 years at σ 0.038 and 0.119 | 15% of the column's contrast, 0.00 years behind the levels below (predicted 1.0 to 2.5); it holds 0.03 years of the flux through it | No memory |
| The same friction on the wave | A third of the wave's energy on those levels | 12 to 15 years, beside 15 to 16 fitted | Sets the decay |
| Momentum below the friction | No linear damping of the zonal mean | Contrast 1.10 against 1.39 a year across the equator, 0.4 years of that flux; the hemispheres' mean shows no swing | Follower |
| Polar vapour and cloud | | Dryness 0.64 and 0.68 years behind the cell; clear-sky infrared 3.6 W/m²; the cloud's two effects show no swing | Link with a delay |
| The eddies | | The polar wave of wavenumber 1 | Memory and link |
| Geography | Land by band from 90° S: 0.74, 0.69, 0.59, 0.49, 0.58, 0.94; south 0.65, north 0.59 | One sign of the first excursion in three runs; Sun-following part 12.6 m/s at 86° N, 1.2 m/s at 86° S | Its part unread |

Vegetation, glaciers and carbon are switched off, and no record of any run holds snow or sea ice [code; calc].

## 4. The evidence table

The form a + bt + ct² + e^(−gt)(p cos ωt + q sin ωt) on running yearly means of the sixths gives 10.18 years and an
e-folding of 13.1 years on the reference; 161 of 403 indices swing, at twice their residual or more in year 9
[calc]. A positive lead is a peak before the reference's; for an index that runs opposite (−x) the lead is its
negative's.

| Index | Amplitude at year 9 | Over residual | Lead, years | Own period; e-folding, years |
|---|---|---|---|---|
| The cells' difference, north less south, 10⁹ kg/s (reference) | 30.6 | 5.8 | 0 | 10.2; 13.1 |
| Northern cell; southern cell (−x), 10⁹ kg/s | 16.2; 14.4 | 4.8; 4.2 | −0.1; +0.1 | 10.1; 14.4 and 10.3; 11.6 |
| Northern jet; southern jet (−x), m/s | 3.3; 3.4 | 4.3; 3.0 | +0.4; −0.5 | 10.2; 14.3 and 10.0; 15.5 |
| Angle of the northern polar wave to the Sun, degrees | 30 | 3.7 | −0.1 | 10.5; 13.4 |
| Size of the northern polar wave, m/s | 6.0 | 4.8 | −2.0 | 10.1; 14.5 |
| Southern polar wave in the Sun's frame, one component (−x), m/s | 10.1 | 4.6 | +0.9 | 9.9; 12.8 |
| Size of the southern polar wave, m/s | 0.9 | 0.5 | no swing | |
| Passing eddies' kinetic energy, north, J/kg | 1.71 | 6.9 | −2.2 | 10.1; 12.1 |
| Eddies' momentum flux convergence at the northern jet, m/s a year | 40 | 6.2 | +0.1 | 10.4; 15.7 |
| Caps' temperature at σ 0.21 to 0.44, north less south (−x), K | 0.52 | 4.5 | −0.1 | 10.2; 16.9 |
| Column's angular momentum, north less south, m/s | 1.10 | 5.0 | −0.3 | 10.0; 13.8 |
| The same on the top two levels, m/s by mass share | 0.17 | 3.2 | −0.2 | 9.8; 13.8 |
| Relative humidity at σ 0.437: 90° S to 60° S; 60° N to 90° N (−x) | 0.11; 0.12 | 3.4; 3.3 | −0.6; −0.8 | 10.2; 10.7 and 9.5; 11.9 |
| Clear sky's outgoing infrared, north less south, W/m² | 3.6 | 5.0 | −0.3 | 10.0; 10.9 |
| Net flux at the top, north less south (−x), W/m² | 3.0 | 3.9 | −0.1 | 9.8; 11.4 |
| Soil water, 30° N to 60° N (−x), m | 0.020 | 3.6 | −0.3 | 10.4; 16.5 |
| Sea surface temperature, north less south (−x), K | 0.053 | 2.2 | +0.4 | 10.0; 67 |
| Latitude of the rising branch (−x), degrees | 1.7 | 2.4 | +0.9 | 10.2; 12.3 |
| Global net flux at the top; global surface temperature; the sea's mean | | 0.5; 0.8; 0.6 | no swing | |

## 5. The budget tests

**Energy** [calc]. The transport across the equator implied by the hemispheres' budgets swings by 1.45 W/m² of a
hemisphere; the top's flux supplies 99.8% of it, the air's storage 1.2%, the sea −0.4% and the land −0.6%. The sea's
own budget closes within 0.12 W/m² by year, which confirms the fluxes' signs.

**Momentum** [calc]. On the top two levels the flux across the equator and the transport from below each swing by
2.9 a year in the table's unit and cancel, over 80 times the friction's torque. The column's budget keeps a
remainder as large as its terms, so its sources stay unread.

**The friction on the wave** [calc; beyond the plan]. Poleward of 68° the top level holds 6 to 8% of the eddies'
kinetic energy and the second 27 to 28% over years 1 to 15, which gives 12.9 years in the north and 11.7 in the
south (14.6 and 13.7 over years 4 to 6).

**The linear model** [calc]. None of the plan's five sets returns the swing (periods of 11 to 26 years), since their
indices stand within a year of one phase. The wave's two components in the Sun's frame return 10.0 to 10.3 years in
the north and 9.9 to 10.3 in the south; with the cells and the sea beside them, the swing stays when the cells or
the sea are removed and is lost when either component of the wave is removed. Two indices in quadrature return their
period by construction, so these fits measure the period; the evidence for its cause is the two lines and the run
under the physics' step.

## 6. The other runs

Years 1 to 10 of each run, fitted alike: the wave at 86° and σ 0.119 in the Sun's frame as a steady part plus a part
that drifts once in 9.43 years [calc; beyond the plan].

| Run | Dynamics' step; settings beyond the baseline | Drifting part at 86° N; 86° S, m/s | Range of the cells' difference, 10⁹ kg/s |
|---|---|---|---|
| `dyn` | Physics' step; none | 0.1; 0.2 | 7.1 |
| `fixed_dyn` (10 December 2026) | Physics' step; none, full light, fitted table | 0.1; 0.1 | 6.7 |
| `nofactors_dyn` (10 December 2026) | Physics' step; the three, full light, fitted table | 0.2; 0.2 | 12.7 |
| `damp_dyn` (10 December 2026) | Physics' step; the corrected damping alone, full light, fitted table | 0.1; 0.3 | 10.7 |
| `pbl_dyn` (10 December 2026) | Physics' step; the nonlocal boundary layer alone, full light, fitted table | 0.2; 0.2 | 7.5 |
| `damp10_dyn` (10 December 2026) | Physics' step; the corrected damping with the diffusion at ten times its stated times, full light, fitted table | 0.1; 0.1 | 5.8 |
| `both10_dyn` (10 December 2026) | Physics' step; the same with the nonlocal boundary layer | 0.1; 0.1 | 5.0 |
| `damp_friction` | PlaSim's; top friction acting over 20 and 100 days | 0.2; 0.4 | unread |
| `fixed` | PlaSim's; none, full light, fitted table | 1.2; 1.2 | 9.5 |
| `base` | PlaSim's; none | 1.9; 3.1 | 12.8 |
| `pbl_nonlocal` | PlaSim's; the nonlocal boundary layer | 2.1; 3.5 | 16.7 |
| `damp_diffusion` | PlaSim's; the corrected diffusion | 3.2; 5.3 | 22.6 |
| `design_corrected` | PlaSim's; the three settings | 8.5; 12.3 | 72.3 |
| `design` (with the cold cloud's factors); `nofactors` | PlaSim's; the three, full light, fitted table | 6.4; 7.6 and 6.0; 11.3 | 66; 140 |

Under the physics' step the drifting part falls to 0.1 and 0.2 m/s, and the wave's size has a line near 1.10 years
of 1.1 m/s at each pole where `base` has 0.3 and 0.8 m/s; ten years part 1.10 from 1.02 years by less than their
resolution. A friction 27 times stronger removes the drifting part as well. `base` over thirty years has both lines
(5.6 and 7.5 m/s following the Sun, 1.7 and 2.5 m/s free, drifting once in 8.7 to 9.0 years) and a weak swing of 8.7
to 9.1 years in its wave, eddies, cells and jets, at 1.1 to 2.4 times the residual; its cells' difference swings by
4 against 31, and its free wave is a quarter of that of `design_corrected` in year 9 [calc]. The baseline therefore
has the clock and the coupling and lacks most of the memory's excursion [int]. In `nofactors` the free wave is no
larger than in `design_corrected` and the cells' range is twice as large, so the cells of the colder state respond
more strongly to the same beat [calc; int]. By first departure from the baseline twin, the northern jet and the
northern wave lead within seven sixths in the three runs with the swing, the cells' difference follows at sixths 11,
11 and 28 and the sea's contrast at 40, at 52 or never; the plan's single order fails index by index [calc].

## 7. What stays open

- Whether the link to the cells runs through the wave's heat flux into the cap or its momentum flux on the jet: both
  follow the wave's angle to the Sun (correlations of −0.75 and −0.72 with the northern cell), and records of 71.5
  hours leave the jet's budget unclosed [calc].
- What in the corrected diffusion with the nonlocal boundary layer moves the Sun-following wave from 6 to 13 m/s at
  the north pole and from 8 to 1 m/s at the south, and so leaves a free wave four times the baseline's [calc].
- What keeps the free wave of `base` at 1.7 to 2.5 m/s through thirty years against a friction that would halve it
  in about ten [calc].
- Why the free wave circles in 1,429.2 to 1,429.4 steps in `design_corrected` and 1,430.5 to 1,431.1 in `base`.
- How the cells respond to the beat at the orbit's year under the physics' step with the three settings.

## 8. Experiments, described and waiting

Each waits on the author's word; ExoPlaSim's runs are paused and none is proposed as a next step [prop]. By the
run's own record ten model years take about 45 minutes on 4 processes and 2.9 GB, thirty take 2.1 hours and 8.6 GB.

| Experiment | Isolates | Predicted | Cost |
|---|---|---|---|
| `design_corrected` with `NDYNSTEP` = 1 | The clock, through the dynamics' step | The drifting part and the ten-year swing absent; the orbit's year alone in the cells | Ten or thirty years; the step also shortens the air's day by 8% (0.5 K on the baseline, A14) |
| `design_corrected` with `NSUNCLOCK` = 1 | The clock, through the Sun, with PlaSim's step kept | The Sun holds still in the dynamics' frame: no swing, one asymmetry that fades with the wave | Ten or thirty years; its Sun runs 0.9% slow |
| `design_corrected` with the top friction's times halved or doubled | The decay | E-folding near 6.5 or 26 years, period kept | Thirty years |
| Years 2 to 7 of `design_corrected` with records of 13 steps | The link from the wave to the cells | The jet's and the cap's budgets close | About 30 minutes and 8 GB |
| `design_corrected` over a sea held at its own means | The sea | The swing unchanged; the budget already excludes the sea | Ten years |

**The first experiment, made on 10 December 2026** [calc; int]. It was made on `nofactors`, which holds the same
three settings at full light under the fitted table and whose first swing broke its net flux in year 7: the run
`nofactors_dyn` repeats it with `NDYNSTEP` = 1 for ten model years, under rules fixed beforehand (`gap_series.md`,
section 34; `lab/validation/clock_test.json`). Five of its six predictions hold. The part of the polar wave that
drifts once in 9.43 years reads 0.16 and 0.18 m/s at 86° N and 86° S, where `nofactors` read 6.0 and 11.3; the
northern jet holds 17.4 to 20.8 m/s, the cells' difference ranges over 12.7 × 10⁹ kg/s against 140, the southern cap
stays moist and the net flux shows no break. The sixth fails: the run cools 0.6 to 0.8 K in every year and stands
3.9 K below `fixed` in year 10, with both cells stronger than the baseline's from the first year. The clock is
confirmed for this configuration, and the cooling under the three settings stands without it. On the fifth open
point of section 7, the wave holds 1.8 m/s fixed in the dynamics' frame at each pole, which meets the Sun once an
orbit, and the cells and the jets show no added swing at that period within the ten years.

**The baseline under the fix, 10 December 2026** [calc; int]. `fixed` was repeated with `NDYNSTEP` = 1 for ten model
years under rules fixed beforehand (`gap_series.md`, section 35; `lab/validation/baseline_clock.json`). The part of
the polar wave that drifts once in 9.43 years reads 0.13 and 0.13 m/s at 86° N and 86° S, where `fixed` held 1.22 and
1.20; the wave's size ranges over 1.07 and 1.00 m/s against 2.63 and 2.81, and the cells' difference over 6.72 × 10⁹
kg/s against 9.45. The baseline's own weak swing is therefore absent under the fix, as the drifting part of `dyn` had
shown under the earlier table. The run stands 0.56 K below `fixed` in year 10, the size of A14's effect on the
baseline, and the three settings' share under one clock, `nofactors_dyn` less `fixed_dyn`, is 3.30 K: the cooling
under the three settings belongs to them and stands without the clock. Since 10 December 2026 the Open Moon's own
configuration states the fix (`lab/studies/open-moon.toml`, `design_corrected`).

**The two decisions apart under the fix, 10 December 2026** [calc; int]. `damp_dyn` and `pbl_dyn` repeat `fixed_dyn`
with the corrected damping alone and with the nonlocal boundary layer alone, ten model years each under rules fixed
beforehand (`gap_series.md`, section 37; `lab/validation/settings_apart.json`). Both keep the common clock: the part
of the polar wave that drifts once in 9.43 years reads 0.06 and 0.26 m/s at 86° N and 86° S under the damping and 0.18
and 0.15 m/s under the layer, and the cells' difference ranges over 10.65 and 7.54 × 10⁹ kg/s, beside the 6.72 of
`fixed_dyn`. With the swing absent, the corrected damping alone strengthens both cells, to 67 and 67 × 10⁹ kg/s in
year 10 against the baseline's 47 and 51, dries the middle air and leaves the surface 1.85 K below the baseline's in
year 10, still cooling; the layer alone keeps the baseline's cells within 7% and leaves the surface 0.48 K below.
Under PlaSim's step the corrected diffusion enlarged the drifting part and the cells' range beyond those of `base`
(`damp_diffusion` in section 6's table: 3.2 and 5.3 m/s and 22.6 × 10⁹ kg/s against 1.9 and 3.1 m/s and 12.8); under
the fix the corrected damping cools the configuration with a drifting part of at most 0.26 m/s.

**The diffusion's times sized under the fix, 10 December 2026** [calc; int]. `damp10_dyn` and `both10_dyn` repeat
`damp_dyn` and `nofactors_dyn` with every time of the horizontal diffusion stated at ten times PlaSim's value, ten
model years each under rules fixed beforehand (`gap_series.md`, section 39; `lab/validation/diffusion_sized.json`).
Both keep the common clock: the part of the polar wave that drifts once in 9.43 years reads 0.10 and 0.15 m/s at 86° N
and 86° S without the layer and 0.14 and 0.07 m/s with it, and the cells' difference ranges over 5.84 and 5.01 × 10⁹
kg/s, below the 6.72 of `fixed_dyn` and the 7.54 of `pbl_dyn`. At these times the cells stand at 52 and 52 × 10⁹ kg/s
without the layer and at 56 and 58 with it in year 10, 3% to 10% above those under PlaSim's conversion, where the
stated times raise them to 67 and 67 and to 68 and 78; the passing eddies' energy in the north ranges over 0.13 and
0.17 J/kg against 0.50 and 0.71 at the stated times. The surface stands 0.18 and 0.28 K below the partners' under
PlaSim's conversion in year 10, where the stated times leave it 1.85 and 2.82 K below.

## 9. What follows for the lab

The ten-year period belongs to the pairing of PlaSim's dynamics step with the synodic clock, both in force in the
Open Moon's study and in every run read here but `dyn` and `both` [code]. Terluna's design case has the same clock
under PlaSim's own step (`models/exoplasim/README.md`), so the same beat is expected in its runs, whose output is
unread here [int]. The three settings of 30 November 2026 raise the free wave and the cells' response to it; they
set neither the clock nor the memory. The southern drying of sections 31 and 32 and the jet's collapse in
`nofactors` and `design` then read as responses to a beat that the physics' step would move to one year [int]. The
decisions on the three settings and on the dynamics' step for the design run are the author's [prop].

## Limits

One realization of each run, and three cycles of a fading swing on a state that warms 2.8 K. Records of 71.5 hours
miss the waves that pass in less, so each flux of the eddies is a lower bound. The wave's two parts are fitted with
a steady Sun-following part while the jets that shape it change, and the fit leaves 2.2 to 2.6 m/s on parts of 12 to
16 m/s. The run under the physics' step covers ten years on the baseline's settings. The record lists seven
departures from the plan.
