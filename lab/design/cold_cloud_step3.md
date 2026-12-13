# Cold-cloud Step 3: the Moon's gravity against Earth's in radiative–convective equilibrium

The specification of 10 December 2026 for Step 3 of the cold-cloud plan, written on branch `lab-cold-cloud-step3`
before any of its runs. It follows the Step 1 audit ([cold_cloud_step1.md](cold_cloud_step1.md)) and the two patches
of Step 2 (`models/cm1/README.md`, patches 14 and 15). The study is
[`lab/studies/cold-cloud-rce.toml`](../studies/cold-cloud-rce.toml), its rules are
[cold_cloud_rce_rules.json](../validation/cold_cloud_rce_rules.json), and the timing tests that size it are
[cold_cloud_rce_timing.json](../validation/cold_cloud_rce_timing.json). Each run starts at the author's word.

**Amended on 10 December 2026 (section 11),** after the first Earth run and before any lunar run: the test of
equilibrium's energy part, the reading of the rain and the Earth sides' length. Sections 1 to 10 stand as first
written, and section 11 states each change beside the text it replaces.

**Read on 11 December 2026 (section 12).** The seven runs and the Earth-air control are complete and read by the
committed reader. The rule's verdict is undecided: low gravity lowered the cloud's net effect at the top by
3.0 ± 1.0 W/m² under Morrison and by 6.8 ± 3.0 W/m² under NSSL, and Morrison's D + u stands 0.06 W/m² inside the
threshold. [cold_cloud_rce.json](../validation/cold_cloud_rce.json) holds the results.

**The plan in brief.** Seven runs of CM1 in radiative–convective equilibrium (RCE) take the Open Moon's air over a
sea held at 300 K under a Sun that stands still: the air under the Moon's gravity beside the same air under CM1's
Earth gravity, once with Morrison's microphysics and once with stock NSSL's, and three lunar runs that change
Morrison's ice or rain. Each pair shares its air, its surface pressure, its sea and its Sun, and its grids stand in
the ratio of the two gravities, so that gravity is the one difference [code]. The readings take the Moon's ice path
in the layers colder than 235.15 K over the twin's, the cloud's cover by layer and the cloud's longwave and
shortwave effects, and the rules state beforehand what counts as warming, cooling or undecided [prop]. At the
measured rates the seven runs take 7.5 hours of the compute machine on 8 threads and 8.4 GB, and 10.3 hours where
every run goes to its longest, inside the approved 8 to 16 hours and 10 to 15 GB [calc].

**What the preparation changed in the plan's wording.** Four numbers moved once they were tested (section 5). The
grid holds 61 levels, the intercomparison's vertical spacing at Earth-equivalent heights, where the wording had 74
to 80. A lunar run starts from its Earth twin's settled air at equal pressure, since a lunar box started from an
analytic sounding spent its first 23 days without convection. The twin runs 50 days, the count of steps of the
Moon's 300, where the wording had 80 to 100 days at a third of the cost. And a run costs 1.2 to 1.5 hours, where
the wording had 2.5 to 4 for the Moon. Stock NSSL is a core pair, so the sensitivity runs are three changes to
Morrison's lunar run.

Tags: [read] a named source; [code] source code, a written case or a timing test; [calc] arithmetic here; [int]
interpretation; [prop] a proposal.

## 1. The question and the decision it serves

The Open Moon's design run of the GCM takes PlaSim's ice path as Earth's fits give it, with the cold cloud at the
world's gravity stated as an open defect (`cold_cloud.md`). Three estimates of the factor that the Moon's gravity
puts on that path stand apart: 1.5 to 3.5 where Terluna's 45° N ring made ice in air held to the GCM's vapour, 6.04
where the mixing ratio stays and the air over each pascal is six times Earth's, and 6.1, 36.6 and 42.1 on PlaSim's
three top layers from Terluna's slab model [read]. Under the last the GCM cooled 3.1 to 3.4 K, and the Step 1
audit traced that sign to PlaSim's cover, which fell to 0.37 of its value as the layer warmed [read]. Step 3
therefore asks two things of a model that resolves the convection and carries its ice: by what factor low gravity
raises the cold layers' ice, and whether the cloud that results warms or cools, and by how much.

Its answers serve two decisions of the lab [prop]. The first is the design run's treatment of cold cloud: no
factor, the gravity ratio, Terluna's factors, or a factor by layer read from these runs. The second is whether
PlaSim's diagnosis of cold cloud cover warrants a change, for which the runs give the cover by PlaSim layer and
the relative humidity over ice at which the cold cloud stands.

## 2. What Terluna's two attempts teach

Terluna's gravity pair ran without radiation, on the argument that radiative transfer stretches with neither
gravity, and failed to convect: the still sea warmed the air to its own temperature and nothing cooled or lifted
it [read: `climate/crm/README.md`, "The gravity pair"]. These boxes therefore keep RRTMG on, and the radiation is
part of what the pair compares: at equal pressure the lunar air holds six times the vapour and the carbon dioxide
over each pascal, so its clear sky sent 222.5 W/m² to space at the start of a timing test where its twin sent
275.6, and returned 100.6 W/m² of the sunlight where its twin returned 49.0 [code]. The ring's ice above 107 km
came from its start, whose vapour was held while the temperature fell, and its ice at 63 to 107 km formed in air
nudged to the GCM's mean vapour [read: lines 1286 to 1300]. These boxes therefore nudge nothing, leave the vapour
free at every level, and start dry above the tropopause: the sounding holds 10⁻¹⁴ kg/kg there, which CM1 reads as
a relative humidity of 0.01% [code].

## 3. The pair

**One air, two gravities.** Both sides take the scenario `moon/open-moon`: nitrogen with 17.5% oxygen and 400 ppm
of carbon dioxide at 1,215.9 hPa on the sea, with no ozone, methane or nitrous oxide, as the lab's CM1 series has
it. The Earth side is that air under CM1's 9.81 m/s². It is a twin in the lab's sense: the writer scales the
defaults to the Moon by rule 9 and then multiplies each length and time of the grid by g_moon / 9.81 = 0.16557, so
that the columns (6,000 m and 993 m), the levels (450 m growing by a tenth a level to 3,000 m, and 74.5 m to
497 m), the top (150 km and 24.8 km), the boundary layer's length (453 m and 75 m), the first time step (60 s and
9.93 s) and the damping time (1,812 s and 300 s) keep their ratios to the scale height [code]. The dry dynamics of
the two boxes are then one flow in scaled coordinates, and what the pair measures is what gravity leaves
unscaled: the fall of ice, snow and rain, the collisions that make them, and the radiation of six times the air.

**The Sun.** Both sides take the intercomparison's Sun, 551.58 W/m² at a zenith angle of 42.05°, which CM1's own
radiative–convective option holds at every column and step: 409.6 W/m² on the top of the air, with no day and no
night [code]. The insolation, its angle and its steadiness are thus common to the pair. Under the Moon's day of
29.53 days the same mean sunlight would arrive in 14.8 days of light and 14.8 of dark, the cloud's shortwave
effect would act by day alone while its longwave effect acts throughout, and the net would follow the hours at
which the cold cloud stands [int]. No run of this plan tests it. A lunar run under that day at the same mean flux
is open to the author (section 9).

**The start.** The Earth side starts from the intercomparison's analytic sounding over the scenario's surface
pressure, at its surface relative humidity of 0.849 (15.53 g/kg at 1,215.9 hPa) [code]. The writer holds the air
against the Earth-equivalent height z g / 9.81, at which CM1's hydrostatic balance gives both gravities one
pressure, and at Earth's own pressure and humidity its sounding gives the first record of CM1's published
intercomparison run to that record's digits in temperature and humidity [calc]. Each lunar run starts from the
domain-mean potential temperature and vapour of the run before it, over that run's window of readings, placed at
equal pressure. The moist adiabat holds no gravity, so the Earth side's settled troposphere is the lunar side's
first guess, and the drift from it is the effect sought. This order came from a timing test: from the analytic
sounding rain first fell at day 1.58 on the twin and at day 22.9 on the Moon, 2.4 times later than the gravities'
ratio alone gives [code].

**The physics.** Each side runs the lab's standing lunar configuration at its own gravity: RRTMG, every 1,800 s on
the Moon and 300 s on the twin; the MM5 surface layer with Beljaars's gust over water; CM1's simple boundary
layer with its tendencies per unit mass; under Morrison the capillary limits on raindrops and the single-drop
fall law, with the warm rain's rates left at Earth's, which the registry's B38 warns of on the Moon and the third
sensitivity changes. Under stock NSSL both sides set `nssl_gscale = 1`, and NSSL's base count of condensation
nuclei takes the scenario's 100 cloud droplets per cm³, the count Morrison holds fixed [prop]. The builds are the
Moon's and the twin's, compiled from one source with the gravity as their one differing constant [code].

## 4. The runs

| Run | Gravity | Scheme and switches | Starts from | Planned (longest) | Hours | GB |
|---|---|---|---|---|---|---|
| `earth_morrison` | 9.81 m/s² | Morrison, CM1's own ice | the sounding | 50 (70) days | 1.16 | 1.4 |
| `moon_morrison` | 1.6242 m/s² | Morrison, CM1's own ice; fall speeds by the sphere's exponents, 0.667 and 0.470 | `earth_morrison`, days 40–50 | 300 (420) days | 1.15 | 1.4 |
| `earth_nssl` | 9.81 m/s² | stock NSSL with graupel (`ptype` 26), `nssl_gscale = 1` | the sounding | 50 (70) days | 1.54 | 1.5 |
| `moon_nssl` | 1.6242 m/s² | stock NSSL, `nssl_gscale = 1`; exponents 0.517 and 0.473 | `earth_nssl`, days 40–50 | 300 (420) days | 1.53 | 1.5 |
| `moon_morrison_habit` | 1.6242 m/s² | `ice_fall_gexp = 1.0`, `snow_fall_gexp = 0.67` | `moon_morrison`, days 240–300 | 180 (240) days | 0.69 | 0.85 |
| `moon_morrison_open` | 1.6242 m/s² | `ice_nmax_cm3 = 10`, `ice_instant_snow_dump = 0` | `moon_morrison`, days 240–300 | 180 (240) days | 0.69 | 0.85 |
| `moon_morrison_warm_rain` | 1.6242 m/s² | `rain_autoconv_fac = 0.166`, `rain_accr_fac = 0.340` | `moon_morrison`, days 240–300 | 180 (240) days | 0.69 | 0.85 |

Every run holds 32 × 32 periodic columns on 61 levels, a sea at 300 K, the Sun and the air of section 3, and runs
on 8 threads at nice 10 under the lab's job wrapper, one at a time [code]. The first four are the core, two pairs;
the last three are sensitivities of the lunar side under Morrison. The habit run takes the slow end of the
crystals' fall, plates and aggregates, 6.04 and 3.34 times slower than on Earth where the spheres give 3.32 and
2.33. The open run lifts Morrison's two limits on anvil ice, the ceiling of 0.3 crystals per cm³ and the transfer
of all cloud ice to snow at 250 µm, which stock NSSL lacks. The warm-rain run scales the collisions that make
rain by gravity, which leaves more cloud water to rise and freeze. The plan's "clean homogeneous freezing against
dusty Cooper nucleation" has no switch in Morrison's scheme, whose nucleation is Cooper's alone; the lifted
ceiling is the part of it that the build can run, and NSSL's four nucleation options could serve a further run.

**Order and gates [prop]; lengths amended in section 11.** The runs go in the table's order. The Earth side under
Morrison is read for
equilibrium and checked against the intercomparison run before any lunar run is written (section 6). Each lunar
run is written once the run it starts from counts as in equilibrium over the window it names. A run goes on past
its planned end, 6 segments at a time to its longest, only where it is short of equilibrium; 6 segments cost 0.23
hours under Morrison and 0.31 under NSSL. Where a window moves, the study's days move with it in a commit before
the dependent run is written.

**Outputs [code].** The domain means, every 3 hours on the Moon and every 30 minutes on the twin, hold the
readings: the fluxes at the top and the surface under the whole sky and the clear sky, each hydrometeor by level,
the cloudy shares, RRTMG's cloud fraction, the radiative tendencies under both skies, temperature, pressure, the
relative humidity over ice, the effective radii, rain and the surface's fluxes. The fields in three dimensions,
every 2 days and every 8 hours, serve the shares of columns by ice path and the measure of aggregation. A run
keeps its newest two restart sets.

## 5. Timing tests

Five short runs measured the cost on 8 threads [code: `cold_cloud_rce_timing.json`]; they took 26 minutes and
433 MB, with 242 s more for the two compiles.

| Test | Grid | Length | A step of CM1's | A model day | Rain from |
|---|---|---|---|---|---|
| Moon, Morrison | the defaults': 111 levels, a ceiling of 80 s | 10 days | 30.6–36.8 ms | 33–40 s | none in 10 days |
| Moon, Morrison | the study's: 61 levels, a ceiling of 120 s | 24 days | 14.9–18.4 ms | 10.7–13.3 s | day 22.9 |
| Twin, Morrison | the study's, a ceiling of 19.9 s | 6 days | 14.7 ms, then 19.2 ms | 64 s, then 84 s | day 1.58 |
| Twin, NSSL | the study's | 3.33 days | 17–20 ms, then 25.5 ms | 76–88 s, then 111 s | day 1.60 |
| Moon, NSSL | the study's | 4 days | 16.0 ms | 11.5 s | none in 4 days |

CM1 held its step at the ceiling, twice the case's first step, in every segment on the study's grid, so a pair
takes nearly one count of steps: 2,880 to 4 lunar days and 2,912 to the twin's 16 hours. With convection under way
a step
cost 19.2 ms under Morrison and 25.5 ms under NSSL for 62,464 cells, which gives 13.8 and 18.3 s to a lunar day
and the hours of section 4 [calc]. Three limits bound these rates. The lunar tests ended at the onset of rain, so
the lunar cost with convection is the twin's cost of a step at the lunar count of steps. The twin's convection
was 1.7 to 4.4 days old, and a settled box may cost more: a third more a step brings the plan to 9.9 hours. And
each configuration was timed once, on a machine that other work shares.

The defaults' grid of 111 levels would cost 2.4 times as much a lunar day or more at its ceiling of 80 s, 33 s
before any convection against 13.8 s with it, and put the seven runs near 18 hours. The study's grid takes the
intercomparison's spacing in the cloud, 497 m in the twin's metres, with its coarser spacing near the sea, 74.5 m
where the defaults give 16.6 m, and keeps the defaults' top and damping [prop].

## 6. Equilibrium, and the Earth side's check

**The window [prop].** Every reading is a mean over the last 10 days a twin reached and the last 60 days a lunar
run reached, 480 records of domain means on either side, in two halves and five blocks; a reading's standard
error is the spread of its five block means over √5.

**Equilibrium [prop]; its energy part and its rain amended in section 11.** A run counts as in equilibrium where
three conditions hold over its window. The
atmosphere's energy residual, its net radiative heating plus the surface's sensible heat plus the latent heat of
the rain, lies within 3 W/m² of zero. The latent heat of evaporation less rain lies within 3 W/m², 0.10 mm/day.
And between the window's halves the precipitable water stays within 1%, the mass-weighted mean temperature below
the Rayleigh layer within 0.15 K, the temperature at the cold cloud's peak within 0.5 K, the longwave and the
shortwave cloud effect at the top each within 2 W/m², the cold layers' ice path within 10% and their peak cloudy
share within 0.05. On the Moon's 74,860 kg/m² of air 3 W/m² is 0.2 K in 60 days [calc]. The air above the cloud
holds no ozone and cools toward a cold radiative state through a run; its drift is reported and stays outside the
criterion. A run at its longest and still short of equilibrium is read over its window with each reading's
difference between the halves stated as its drift, the drift enters the uncertainty of every comparison, and a
verdict that changes sign within it is reported as undecided for want of equilibrium.

**The check against the intercomparison [read, prop].** `earth_morrison` is held to CM1 r19.6's run
`CM1_RCE_small300` (days 75 to 100; the Step 1 audit's values) in six quantities, each with a range that allows
for the differences listed in the rules: a fifth more air, no ozone, a square of 31.8 km against about 100 km, a
lower top, CM1 r22.0 with the lab's series, and a window of 10 days.

| Quantity | The published run (its family of three small domains) | Passes within |
|---|---|---|
| Peak cloudy share of the cold layers, by the intercomparison's threshold | 0.568 (0.471–0.568) | 0.35–0.75 |
| Temperature at that peak | 209.9 K (209.9–215.9) | 203–220 K |
| Ice path of the layers colder than 235.15 K | 24.7 g/m² (24.1–31.0) | 15–45 g/m² |
| Longwave cloud effect at the top | +27.4 W/m² (26.4–27.4) | +18 to +37 W/m² |
| Shortwave cloud effect at the top | −21.8 W/m² (−22.5 to −21.4) | −32 to −13 W/m² |
| Rain | 2.75 mm/day | 2.1–3.4 mm/day |

The outgoing infrared, the clear sky's reflection, the precipitable water and the surface's fluxes are reported
beside the published 243.0 W/m², 38.8 W/m², 42.6 kg/m² and 75.1 with 7.9 W/m², with no mark, since the thicker air
moves them by amounts no run has yet given. A miss among the six holds the lunar runs until it is read against
the listed differences. `earth_nssl` has no published CM1 run beside it, and its six values are reported beside
the spread of the intercomparison's explicit models.

## 7. The readings and the verdict

The rules fix the readings [prop]; the reader is written, tested on the timing tests' output and hashed before
any run of the study is opened. It is `lab/worldlab/cm1_rce_read.py`, whose arithmetic
`lab/tests/test_cm1_rce_read.py` pins on a run made for the tests.

- **Ice in the cold layers.** Cloud ice, snow with graupel, and their sum over the levels colder than 235.15 K,
  in g/m²; the Moon's over the twin's, with the ratio of the mean mixing ratios; and the same by PlaSim's five
  upper layers, against the gravity ratio and Terluna's 6.1, 36.6 and 42.1.
- **Cloud by layer.** CM1's cloudy shares at 10⁻⁶ kg/kg, RRTMG's own cloud fraction, the share of columns whose
  ice path in a PlaSim layer exceeds 0.1, 1 and 10 g/m², the peak with its pressure and temperature, the cloud's
  top, and the relative humidity over ice by level.
- **The cloud's effects.** Longwave, shortwave and net at the top, at the surface and for the atmosphere, each
  with its standard error.
- **Radiative heating by layer.** The tendencies under the whole sky and the clear sky, and the cloud's share,
  in K/day and by PlaSim layer in W/m². CM1 writes them at constant volume (the Step 1 audit's finding on the
  archive), so the reader converts with the heat capacity at constant volume and holds the column's sum to the
  flux differences within 1 W/m².
- **Water and state.** Rain, evaporation, precipitable water, the surface's fluxes, temperature and humidity
  against pressure, the effective radii of ice and snow, Morrison's mean fall speeds against the printed gravity
  factors, and the spread of precipitable water across columns as the measure of aggregation.

**The verdict [prop].** D is the net cloud effect at the top of the lunar side less the Earth side's, and u is
twice the root of the two squared standard errors, with each side's drift where a side is short of equilibrium.
Low gravity *warms through cold cloud* where D − u exceeds +2 W/m² under Morrison and under NSSL, and *cools*
where D + u lies below −2 W/m² under both. Every other outcome is *undecided*, stated by its cause: a size within
2 W/m² and u of zero, two schemes of opposite sign, or a side short of equilibrium. The size is D under each
scheme with the bracket of the three sensitivities, beside the same at the surface and for the atmosphere. The
threshold of 2 W/m² is the response of 1.1 to 3.5 K by the two feedbacks the GCM's runs gave [calc]. The verdict
speaks of cold cloud where the warm layers' cloud differs little between the sides, their condensate path within
25% and their peak share within 0.05, and of the whole cloud otherwise, since CM1 writes no flux with the cold
cloud alone taken out.

**The three estimates.** R, the cold layers' ice path on the Moon over the twin's, is nearest the ring's 1.5 to
3.5 below 4.6, nearest the gravity ratio from 4.6 to 15 and toward the slab's 37 to 42 from 15, the bounds being
the geometric means of the neighbouring estimates [prop]. The same bins by PlaSim layer name the factor the
design run would take. For the cover, the box's share of columns above 1 g/m² by PlaSim layer is held against
PlaSim's cover over its tropical sea columns on the held state, read from the stored years without a run: a
change to PlaSim's diagnosis is warranted where the two differ beyond a factor of 2 in a layer that holds 0.05 or
more in either, or where the box holds its cold cloud below 120% of ice saturation in layers whose PlaSim onset
stands at 148% [prop].

## 8. Predictions, written before the runs

1. `earth_morrison` counts as in equilibrium by day 50 and passes four or more of the six. Its outgoing infrared
   lies 5 to 25 W/m² below the published 243, and its clear sky returns 45 to 52 W/m² of sunlight [int].
2. Below 300 hPa the two sides' temperatures agree within 2 K at equal pressure, on one moist adiabat. The lunar
   cloud's peak stands 8 to 15 K colder and at a lower pressure, since six times the vapour over each pascal keeps
   the clear air cooling to a lower temperature [int].
3. Lunar rain is 0.4 to 0.9 of the Earth side's in mm/day: the anvil warms the lunar troposphere by tens of W/m²,
   and the convection answers to the cooling that is left [int].
4. R is 6 to 15 under Morrison, central 9, a mean mixing ratio 1 to 2.5 times the twin's, and 8 to 25 under NSSL.
   Each sensitivity raises it: the habit by 1.2 to 1.8 times, the lifted limits by 1.2 to 2, the warm rain by 1.1
   to 1.5. No run gives 37 or more [int].
5. The peak cloudy share of the lunar cold layers is 0.8 or more by each measure, where the Earth side holds 0.4
   to 0.7 [int].
6. The longwave cloud effect at the top rises to +40 to +90 W/m² and the shortwave to −50 to −120 W/m². D lies
   between −30 and +35 W/m², central −5, and the two schemes may differ in its sign: the infrared saturates near
   a black cloud while the reflection grows with the path, and the larger crystals of a longer life pull the
   reflection back [int].
7. At the surface the lunar cloud's net effect is more negative than the Earth side's by 30 W/m² or more, and the
   atmosphere's more positive by as much [int].
8. The lunar cold cloud stands at 95% to 125% of ice saturation at its peak, far below the 148% at which PlaSim's
   diagnostic starts cloud at 190 K [int].

The sixth is the open one: the sign of D rests on a difference of two effects that each grow severalfold, and the
reasoning above gives it either sign.

## 9. Limits known beforehand, and choices open to the author

**Limits.** Neither scheme holds the homogeneous freezing of haze below 235 K, the process of Terluna's slab
model; droplets carried up freeze at 233 to 235 K in both, and the open run alone lets their number through. The
square of 192 km, 31.8 km in the twin's metres, holds one or two convective cells and suppresses aggregation,
which in CM1's intercomparison runs halved the anvil cover and turned the net cloud effect from +5.6 to
−2.9 W/m² [read]. The sea is held at one temperature, so the verdict is a change in the flux at the top, a forcing
whose response the GCM gives. The Sun stands still. The fall speeds scale with gravity by the similarity law of
Earth's fits, which no measurement at low gravity tests. Gravity is constant through 150 km of air on a world of
1,737 km radius (registry B21), and the surface pressure lies beyond RRTMG's reference pressures over the lowest
air (B22), alike on both sides. The vertical spacing in the cloud is the intercomparison's, where doubling the
levels moved CM1's cold cloud ice by 30% [read]. The cloud effect at the top is the whole cloud's. The rules list
these with the rest.

**Choices [prop], each with its cost at the measured rates.**

1. *The Earth side's air.* The plan takes the Open Moon's air under Earth's gravity, so that gravity alone
   differs; its check against the published run then crosses a fifth more air and a missing ozone layer. An
   Earth-air control at 1,014.8 hPa would sharpen that check: one more run of 1.2 hours under a scenario of
   Earth's air, with a build of its own that the store's test must name. Recommended: run the pair as specified
   and add the control only where the check misses.
2. *The third sensitivity.* The warm rain's scaling (0.7 hours) is specified. The alternatives are a lunar run
   under the 29.53-day Sun at the same mean flux, about 8 lunar days (0.9 hours, with a few lines in the writer
   for the Sun's clock); a run on 64 × 64 columns for aggregation (4.6 hours for 300 days); and stock NSSL with
   Cooper's nucleation (0.9 hours). Recommended: the warm rain first, the day's cycle next where the verdict
   stands near zero.
3. *The tolerances.* The six ranges of the check and the 2 W/m² of the verdict are proposals of this
   specification.
4. *Side by side.* In the profile of 30 November a box alone took 45.8 s a model day on 4 threads and 29.9 s on
   8, so two runs side by side on 4 threads each would end up to a quarter sooner than the two in turn, less what
   they cost each other. The plan runs one at a time on 8 threads, as timed.
5. *One build for both sides.* With the world told by the namelist one executable would serve both gravities;
   the registry's B1 requires a compiled gravity until stage 3's timing passes, so the plan compiles two builds
   that differ in that constant, and an override of B1 stays the author's.

## 10. What was built and checked for this specification

The lab's case writer gained the kind `rce` (`lab/worldlab/cm1_rce.py`), the settings' table `ice` with
`physics.nssl_gravity` for the switches of patches 14 and 15 (`cm1.ice_entries`), and the registry's entry
`cm1-nssl-gravity`, which requires `nssl_gscale = 1` wherever stock NSSL runs off Earth's gravity in place of the
refusal held until then. A case that states none of the new settings writes the namelist it wrote before [code].
`lab/tests/test_cm1_rce.py` pins the sounding, the twin's scaling, the start from another run, the entries, the
refusals, the registry's checks and this study's pairs.

Checks performed on 10 December 2026: the build of the fifteen-patch series with the Moon's gravity compiled into
the store (`builds/cm1-2ac70fa9e6dab1d4`, 129.8 s) and the twin's (`builds/cm1-57aa43fab8cc9116`, 111.8 s); with
the first in the store, `test_cm1.py`, `test_cm1_ridge.py` and `test_cm1_builds.py` ran whole on the compute
machine, 68 passed and none skipped; a small box of each scheme at the Moon's gravity ran two segments from the
writer's files on that build and held the 42 quantities the readings take; the five timing tests; and the
sounding against the published run's first record. One independent review read the code's diff, found no fault
in the code, and its eight findings on records, tests and wording are folded in. Left for the session: the full
suite on the compute machine at this branch's head. Left unread: `gap_series.md`, the bodies of the two patches,
and Wing et al. (2018, 2020) themselves.

## 11. Amendment of 10 December 2026

The first run of the study, `earth_morrison`, ran its 70 days, and the chain stopped on its gate: by the rules
above it stood short of equilibrium through the energy residual alone, and its check missed in one of six
quantities. [cold_cloud_rce_earth_stop.json](../validation/cold_cloud_rce_earth_stop.json) reads both from the
run's output. The project amended the rules on that reading, with the Earth run's cloud readings in hand and
before any lunar run was written; the amendment's evidence is the atmosphere's energy budget, whose terms stand
apart from the verdict's quantity. The rules' record keeps each first text beside its amended text
(`amendments`), and the verdict's quantity, its standard errors and its threshold of 2 W/m² are untouched.

**The energy part.** Section 6 bounded the residual of the atmosphere's energy by the fluxes: the net radiative
heating from the fluxes at the top and the surface, plus the sensible heat, plus the latent heat of the rain. In
three windows whose drifts all held, that residual read −5.36, −5.77 and −5.85 W/m², and the output gave its terms
[calc]. The layers RRTMG adds above the model's top take 1.6 to 1.8 W/m² that the model's air never loses. The air
above the cloud's top, which holds no ozone and which section 6 already keeps outside the criterion, stores −2.1 to
−3.1 W/m² as it cools. And the latent heat's bookkeeping against CM1's own handling of falling water, whose energy
fallout term the namelist leaves off, leaves about −2 W/m², which the output closes within 1 W/m². At zero storage
the residual would stand near its own bound in this box. The amended part therefore reads the storage it was meant
to bound: the trend over the window of the mean temperature of the air from the sea to the cloud's top, weighted
by heat capacity, times that heat capacity, plus the latent heat of the precipitable water's trend, within the
same 3 W/m². The residual by the fluxes stays a reported value with its terms.

**The rain.** The window's rain is CM1's accumulated rain, differenced over the window, where section 6 took the
mean of 480 sampled rates; the two differed by −1.7 to +1.1 W/m² of latent heat in the three windows. The water's
residual and the check's rain take it, and the sampled mean stays reported.

| Window of `earth_morrison` ending at day | 40 | 50 | 60 | 70 |
|---|---|---|---|---|
| Energy by the first text (the fluxes' residual), W/m² | −8.25 | −5.36 | −5.77 | −5.85 |
| Energy as amended (storage under the cloud's top), W/m² | −4.26 | −1.74 | −0.41 | −0.09 |
| Water by the first text (sampled rain), W/m² | −3.59 | −3.33 | −0.82 | −1.04 |
| Water as amended (accumulated rain), W/m² | −2.72 | −1.61 | −1.87 | −1.33 |
| Counts as in equilibrium, as amended | short | yes | yes | yes |

**The Earth sides' length.** The two Earth sides run their 70 days whole and are read over days 60 to 70, and each
lunar side starts from those days, where section 4 planned 50 days and a start from days 40 to 50. The first Earth
run stood at day 70 as the amendment was made, its last window is its most settled, and the two schemes' Earth
sides are then read at one age of the ozone-free air above the cloud. The lunar sides and the sensitivities keep
their planned and longest lengths. [cold_cloud_rce_chain.json](../validation/cold_cloud_rce_chain.json) holds the
plan and the decisions that the chain's driver, `lab/tools/rce_chain.py`, honours: a case is written only where its
start days are the window its source run was read over.

**The check.** Its rule stands as written. The miss, a temperature of 201.4 K at the cold cloud's peak against
203.0 to 220.0 K at days 60 and 70, is read against the known differences as the rule asks: the cloudy share is a
plateau whose largest value passed between two levels 4.4 K apart on a difference within one standard error, the
peak stands at the published run's height, 12.0 km, and the air there is 8.4 K colder as the thicker air's
steeper moist adiabat gives, 6.1 K of it by the surface pressure alone in a calculation of two pseudo-adiabats
[calc]. The reading's statement is that the pair goes on. The share-weighted mean temperature of the cold layers,
208.6 to 210.0 K against 211.4 K in the published run, is reported beside the single-level value and carries no
mark. The Earth-air control of section 9 follows the chain, to day 70, under rules of its own.

**Cost [calc].** The timing tests and the first Earth run took 2.1 hours and 2.5 GB. The six runs left plan 6.9
hours and the control 1.7, which brings the study to 10.7 hours and 12.2 GB as planned, and to 12.5 hours and
14.2 GB with the lunar runs at their longest, inside the approved 8 to 16 hours and 10 to 15 GB.

## 12. Results of 11 December 2026

The seven runs and the control are complete. The committed reader (`lab/worldlab/cm1_rce_read.py`, sha256
37199ef0…3434, unchanged since the amendment) read each run over its rule-given window, the last 480 records it
reached, and [cold_cloud_rce.json](../validation/cold_cloud_rce.json) holds the readings, the verdict, each
prediction's outcome, the costs and the hashes that this section states. Each run is one realization on 32 × 32
columns over a sea at 300 K, so the readings are two schemes' answers in one box and validate no cloud of the Moon
[code].

**The verdict [calc, by the rule of section 7].** Low gravity lowered the cloud's net effect at the top under both
schemes, by 3.0 W/m² under Morrison and by 6.8 W/m² under NSSL, and the rule's outcome is *undecided*: cooling
takes D + u below −2 W/m² under both schemes, and Morrison's D + u stands at −1.94 W/m², 0.06 W/m² inside the
threshold.

| W/m² | Morrison | NSSL |
|---|---|---|
| Net cloud effect at the top, lunar side, with its standard error | +8.46 ± 0.22 | +7.50 ± 0.40; drift −1.37 |
| The same on the Earth side | +11.44 ± 0.47 | +14.31 ± 0.72 |
| D | −2.98 | −6.82 |
| u | 1.04 | 3.01: 1.64 with the lunar side's drift |
| D + u | −1.94 | −3.80 |
| By the scheme alone | within the threshold | cools |

`moon_nssl` ran to its longest, 420 days, and stands short of equilibrium through the energy part alone, with
3.47 W/m² stored under its cloud's top against a bound of 3, so its drift enters u as section 6 says. The rule's
text admits two further places for that drift, both sides' drifts added or the drift inside the doubling, and they
give D + u of −3.73 and −2.43 W/m², so NSSL's outcome holds under each. The six other runs of the study and the
control count as in equilibrium over their windows. The verdict speaks of the whole cloud, since the lunar warm
layers hold 9.0 and 13.1 times the twin's condensate path, nearly all of it snow falling through them. With each
sensitivity's difference from `moon_morrison` added, Morrison's D spans −3.5 to +0.1 W/m². At the surface D reads
+0.4 ± 0.7 W/m² under Morrison and +5.0 ± 4.2 W/m² under NSSL, and for the atmosphere −3.4 ± 1.8 and
−11.8 ± 4.6 W/m², each with its u.

**The cloud's effects, run by run [calc].** Each value stands with its standard error from five blocks, in W/m²;
the last two columns give the whole sky with the clear sky in brackets.

| Run | Days read | Longwave, top | Shortwave, top | Net, top | Net, surface | Atmosphere | Outgoing infrared | Reflected sunlight |
|---|---|---|---|---|---|---|---|---|
| `earth_morrison` | 60–70 | +29.55 ± 0.89 | −18.11 ± 0.42 | +11.44 ± 0.47 | −13.19 ± 0.31 | +24.63 ± 0.79 | 238.5 (268.1) | 67.8 (49.7) |
| `moon_morrison` | 240–300 | +24.91 ± 0.50 | −16.45 ± 0.28 | +8.46 ± 0.22 | −12.75 ± 0.19 | +21.21 ± 0.41 | 183.7 (208.6) | 118.2 (101.7) |
| `earth_nssl` | 60–70 | +52.07 ± 1.75 | −37.76 ± 1.04 | +14.31 ± 0.72 | −29.08 ± 0.85 | +43.39 ± 1.56 | 214.5 (266.5) | 87.3 (49.6) |
| `moon_nssl` | 360–420 | +41.64 ± 2.15 | −34.15 ± 1.94 | +7.50 ± 0.40 | −24.13 ± 1.26 | +31.62 ± 1.49 | 165.4 (207.1) | 135.3 (101.1) |
| `moon_morrison_habit` | 120–180 | +31.35 ± 0.79 | −19.79 ± 0.47 | +11.57 ± 0.32 | −15.03 ± 0.33 | +26.60 ± 0.64 | 176.7 (208.0) | 121.5 (101.7) |
| `moon_morrison_open` | 120–180 | +27.66 ± 1.06 | −17.96 ± 0.59 | +9.69 ± 0.47 | −13.82 ± 0.41 | +23.51 ± 0.88 | 180.8 (208.4) | 119.7 (101.7) |
| `moon_morrison_warm_rain` | 120–180 | +22.39 ± 0.31 | −14.42 ± 0.18 | +7.97 ± 0.15 | −11.10 ± 0.12 | +19.07 ± 0.25 | 185.7 (208.0) | 116.1 (101.7) |
| `earth_air_morrison` | 60–70 | +29.48 ± 0.40 | −18.25 ± 0.20 | +11.23 ± 0.21 | −13.37 ± 0.15 | +24.60 ± 0.36 | 243.4 (272.9) | 64.9 (46.6) |

Both of the cloud's effects shrank from the Earth side to the lunar side, the longwave by 4.6 and 10.4 W/m² and
the shortwave by 1.7 and 3.6 W/m², where the sixth prediction had each grow severalfold. Six times the air over
each pascal changes the clear sky's fluxes by far more than the cloud's: the lunar clear sky sends 59.5 W/m² less
infrared to space than the twin's under both schemes and returns 52 W/m² more sunlight, so a cloud at one top
pressure adds less to either on the lunar side [int]. The atmosphere's radiative cooling fell with it, from 76.8
to 49.1 W/m² under Morrison and from 60.9 to 39.2 W/m² under NSSL, and the rain fell to 0.62 and 0.44 of the
twin's.

**Ice in the cold layers [calc].** Paths in g/m² with their standard errors; R is the path over the twin's.

| Run | Cloud ice | Snow with graupel | Ice path | Mean mixing ratio, mg/kg | R | Nearest estimate, by the rule's bins |
|---|---|---|---|---|---|---|
| `earth_morrison` | 10.81 ± 0.41 | 17.74 ± 0.98 | 28.55 ± 1.36 | 7.90 | | |
| `moon_morrison` | 8.71 ± 0.17 | 361.7 ± 12.7 | 370.5 ± 12.8 | 16.73 | 13.0 ± 0.8 | the gravity ratio |
| `earth_nssl` | 16.20 ± 0.65 | 5.26 ± 0.19 | 21.46 ± 0.83 | 5.91 | | |
| `moon_nssl` | 19.16 ± 1.51 | 519.5 ± 47.8 | 538.7 ± 49.0 | 26.10 | 25.1 ± 2.5 | toward the slab's 37 to 42 |
| `moon_morrison_habit` | 12.21 ± 0.38 | 376.0 ± 11.4 | 388.2 ± 11.8 | 17.48 | 13.6 ± 0.8 | the gravity ratio |
| `moon_morrison_open` | 10.46 ± 0.42 | 300.1 ± 14.9 | 310.6 ± 15.1 | 13.99 | 10.9 ± 0.7 | the gravity ratio |
| `moon_morrison_warm_rain` | 6.37 ± 0.08 | 511.7 ± 18.5 | 518.1 ± 18.6 | 23.31 | 18.2 ± 1.1 | toward the slab's 37 to 42 |
| `earth_air_morrison` | 9.94 ± 0.20 | 13.13 ± 0.50 | 23.08 ± 0.69 | 8.30 | | |

The added ice is snow. Of Morrison's 370 g/m² on the lunar side 362 are snow, 20 times the twin's, and of NSSL's
539 g/m² 520 are snow with graupel, 99 times the twin's, while the cloud ice path stands at 0.81 and 1.18 of the
twin's. The mean mixing ratio of the cold layers' ice is 2.1 and 4.4 times the twin's. The lunar snow is also
larger: its mass-weighted effective radius over the cold layers reads 428 µm under Morrison and 314 µm under NSSL
against the twin's 146 and 178 µm, from domain means that average cloudy and clear columns alike. Morrison's mean
fall speeds there stand at 0.35 (cloud ice) and 0.58 (snow) of the twin's, beside the 0.30 and 0.43 that CM1
printed for the two fall laws, the difference being the larger snow [calc].

By PlaSim's five upper layers, each pair the lunar side over the Earth side in g/m², the layers taken between 0,
0.0766, 0.1616, 0.2601, 0.3752 and 0.5008 of each run's surface pressure:

| Layer, at 1,215.9 hPa | Morrison: ice path | Ratio (cloud ice alone) | NSSL: ice path | Ratio (cloud ice alone) | The three sensitivities' ratios | Terluna's factor |
|---|---|---|---|---|---|---|
| 1, to 93 hPa | 0.002 / 0.000 | none | 0.18 / 0.000 | none | none | 6.1 |
| 2, 93–196 hPa | 0.58 / 0.053 | 10.9 (8.3) | 42.1 / 0.066 | 636 (46) | 16.9, 10.9, 29.1 | 36.6 |
| 3, 196–316 hPa | 84.4 / 7.71 | 10.9 (1.43) | 264.0 / 6.27 | 42.1 (2.08) | 10.1, 8.3, 17.9 | 42.1 |
| 4, 316–456 hPa | 380.9 / 27.5 | 13.8 (0.35) | 401.1 / 20.2 | 19.9 (0.59) | 15.1, 12.1, 18.3 | |
| 5, 456–609 hPa | 425.7 / 31.7 | 13.4 (0.28) | 290.1 / 18.2 | 16.0 (0.73) | 14.9, 12.4, 17.7 | |

By the rule's bins the ice path names the gravity ratio on layers 2 to 5 under Morrison and the slab's factors
under NSSL, and the sensitivities cross the bins' bound of 14.95, so the two schemes name different factors for
the design run and the bracket spans both. Layer 1 holds too little ice on either side for a ratio.

**Cloud by layer [calc].** CM1's share counts columns with cloud water and cloud ice above 10⁻⁶ kg/kg, the
intercomparison's share counts those above the lesser of 10⁻⁵ kg/kg and 1% of saturation over liquid water, and
the last share counts columns whose ice path in the cold layers, snow included, exceeds 1 g/m².

| Run | CM1's share: peak, where | Intercomparison's share: peak, where | RRTMG's fraction, peak | Columns over 1 g/m² | Cloud's top | Humidity over ice at the two peaks |
|---|---|---|---|---|---|---|
| `earth_morrison` | 0.52 at 219.4 K, 322 hPa | 0.65 at 201.4 K, 233 hPa | 0.99 | 0.64 | 180 hPa, 192.1 K | 0.85, 0.98 |
| `moon_morrison` | 0.43 at 210.3 K, 277 hPa | 0.995 at 188.3 K, 166 hPa | 0.88 | 0.95 | 181 hPa, 191.1 K | 0.96, 1.00 |
| `earth_nssl` | 0.56 at 224.7 K, 348 hPa | 0.53 at 215.5 K, 299 hPa | 0.99 | 0.75 | 180 hPa, 190.2 K | 0.87, 0.87 |
| `moon_nssl` | 0.58 at 235.1 K, 385 hPa | 0.52 at 191.3 K, 173 hPa | 0.90 | 0.89 | 99 hPa, 175.8 K | 0.96, 1.00 |
| `moon_morrison_habit` | 0.58 at 211.1 K, 278 hPa | 1.00 at 186.0 K, 152 hPa | 0.92 | 0.98 | 182 hPa, 191.7 K | 0.96, 1.00 |
| `moon_morrison_open` | 0.46 at 210.8 K, 278 hPa | 0.98 at 188.1 K, 166 hPa | 0.88 | 0.94 | 182 hPa, 191.1 K | 0.95, 1.00 |
| `moon_morrison_warm_rain` | 0.36 at 208.0 K, 258 hPa | 1.00 at 186.6 K, 153 hPa | 0.85 | 0.95 | 168 hPa, 189.3 K | 0.97, 1.00 |
| `earth_air_morrison` | 0.53 at 218.0 K, 251 hPa | 0.64 at 204.6 K, 197 hPa | 0.97 | 0.63 | 140 hPa, 191.4 K | 0.86, 0.96 |

The measures of cover differ most on the lunar side. Under Morrison CM1's share peaks at 0.43 where the twin
holds 0.52, while the intercomparison's share reaches 0.995 at 188 K, where 1% of saturation is about
2 × 10⁻⁸ kg/kg and thin ice in nearly every column counts. The lunar cloud's top stands at the twin's pressure
under Morrison and at 99 hPa under NSSL, and the lunar cold cloud stands at ice saturation under both schemes.

**The predictions of section 8 [calc].**

| | Reading | Outcome |
|---|---|---|
| 1 | `earth_morrison` counts as in equilibrium at day 50 by the amended test and stood short there by the first text; its check passed six of six at day 50 and five of six at days 60 and 70; its outgoing infrared lies 4.5 W/m² below the published 243; its clear sky returns 49.7 W/m² | Three parts hold; the outgoing infrared misses 5 to 25 by 0.5 W/m² |
| 2 | Under Morrison the sides agree within 0.65 K at equal pressure from the sea to 300 hPa, and the lunar peak stands 9.1 K colder by CM1's share and 13.1 K colder by the intercomparison's, at a lower pressure. Under NSSL the lunar side stands 1.5 to 4.3 K warmer through that air, and its peak 10.3 K warmer by CM1's share and 24.2 K colder by the intercomparison's | Holds under Morrison; fails under NSSL |
| 3 | Lunar rain is 0.62 (1.33 against 2.15 mm/day) and 0.44 (0.71 against 1.63) of the twin's; the cloud's heating of the atmosphere fell, so the smaller cooling is the clear sky's | The ratio holds under both; its stated cause fails |
| 4 | R is 13.0 ± 0.8 under Morrison at 2.12 times the mixing ratio, and 25.1 ± 2.5 under NSSL; the habit raises Morrison's path 1.05 ± 0.05 times, the lifted limits lower it to 0.84 ± 0.05, the warm rain raises it 1.40 ± 0.07 times; the largest R is 25.1 | Morrison's range, the warm rain's and the ceiling of 37 hold; the habit's and the lifted limits' fail; NSSL stands 0.1 above 8 to 25 |
| 5 | The lunar peak is 0.43 and 0.58 by CM1's share, 0.995 and 0.52 by the intercomparison's, 0.88 and 0.90 by RRTMG's fraction | Fails |
| 6 | The longwave effect reads +24.9 and +41.6 W/m² and the shortwave −16.5 and −34.2 W/m², each below its Earth side's; D is −3.0 and −6.8 W/m², of one sign | The rise of the two effects fails; D's range and its central −5 hold |
| 7 | At the surface the lunar cloud's net effect is less negative by 0.4 and 5.0 W/m², and the atmosphere's less positive by 3.4 and 11.8 W/m² | Fails in both parts |
| 8 | The humidity over ice reads 0.96 at the peak of CM1's share and 1.00 at the peak of the intercomparison's, under both schemes | Holds |

Predictions 5, 6 and 7 fail for one reason in the readings: they took the cloud's cover and its two effects to
grow with the ice path, and the path grew 13 to 25 times as snow while both effects shrank.

**The three sensitivities beside `moon_morrison` [calc].** Differences in W/m² with their u, twice the root of the
two squared standard errors; all four runs count as in equilibrium.

| Run | Net, top | Longwave | Shortwave | Net, surface | Atmosphere | Ice path, times | Cloud ice, times | Morrison's D with it |
|---|---|---|---|---|---|---|---|---|
| `moon_morrison_habit` | +3.11 ± 0.77 | +6.44 ± 1.86 | −3.33 ± 1.10 | −2.29 ± 0.76 | +5.39 ± 1.52 | 1.05 ± 0.05 | 1.40 | +0.13 |
| `moon_morrison_open` | +1.24 ± 1.04 | +2.75 ± 2.34 | −1.51 ± 1.31 | −1.07 ± 0.90 | +2.30 ± 1.94 | 0.84 ± 0.05 | 1.20 | −1.74 |
| `moon_morrison_warm_rain` | −0.49 ± 0.53 | −2.52 ± 1.17 | +2.03 ± 0.67 | +1.65 ± 0.46 | −2.14 ± 0.96 | 1.40 ± 0.07 | 0.73 | −3.47 |

Across the three runs the net effect rose where the cloud ice rose and fell where it fell, while the ice path
moved the other way in two of them: the habit's slower crystals hold 1.40 times the cloud ice and warm by
3.1 W/m², the lifted limits hold 1.20 times the cloud ice under a smaller path, and the warm rain scaled by
gravity holds 1.40 times the path with 0.73 of the cloud ice, 9% more rain and a net effect 0.5 W/m² lower.

**The control by its own rules [calc; read: the published values through the stop's record].**
`earth_air_morrison` counts as in equilibrium, and all six quantities lie inside the check's ranges and inside
the narrower ranges its sixth prediction gave.

| Quantity | Control | `earth_morrison` | Published run | Passes within |
|---|---|---|---|---|
| Peak share by the intercomparison's threshold | 0.644 | 0.652 | 0.568 | 0.35–0.75 |
| Temperature at that peak | 204.6 K | 201.4 K | 209.9 K | 203–220 K |
| Ice path of the cold layers | 23.1 g/m² | 28.5 g/m² | 24.7 g/m² | 15–45 g/m² |
| Longwave cloud effect at the top | +29.5 W/m² | +29.5 W/m² | +27.4 W/m² | +18 to +37 W/m² |
| Shortwave cloud effect at the top | −18.3 W/m² | −18.1 W/m² | −21.8 W/m² | −32 to −13 W/m² |
| Rain | 2.33 mm/day | 2.15 mm/day | 2.75 mm/day | 2.1–3.4 mm/day |
| Share-weighted temperature of the cold layers | 208.1 K | 208.6 K | 211.4 K | no mark |
| Temperature of the lowest level, 37 m | 295.86 K | 296.08 K | 297.59 K | no mark |
| Outgoing infrared; the clear sky's reflected sunlight | 243.4; 46.6 W/m² | 238.5; 49.7 W/m² | 243.0; 38.8 W/m² | no mark |

| Height | Control | `earth_morrison` | Published run | D_air, the thicker air's part | D_rest |
|---|---|---|---|---|---|
| 9 km | 231.30 K | 228.42 K | 236.10 K | 2.88 K | 4.80 K |
| 10 km | 222.49 K | 219.41 K | 227.48 K | 3.08 K | 4.99 K |
| 11 km | 213.52 K | 210.31 K | 218.62 K | 3.21 K | 5.10 K |
| 12 km | 204.61 K | 201.42 K | 209.86 K | 3.19 K | 5.25 K |
| 13 km | 196.76 K | 194.39 K | 202.23 K | 2.37 K | 5.47 K |

The thicker air gives 3.2 K of the 8.4 K by which `earth_morrison` is colder than the published run at 12 km, a
share of 0.38, where the control's second prediction gave 6.1 K within 5.0 to 8.4 K. By the control's own rule a
D_air under 5 K assigns the larger part to what the control shares with `earth_morrison`: the box, its surface
layer, CM1's version with the lab's series, the missing ozone and the lower top, which stay joined at about 5 K
from 9 to 13 km. The air under the cloud base follows the box as well, since the control's lowest level is 0.23 K
colder than `earth_morrison`'s where a warming toward the published 297.59 K was predicted. Of the control's seven
predictions the first, fourth and sixth hold (equilibrium; the largest share at 11.97 km and 204.6 K; the six
quantities) and the second, third, fifth and seventh fail (D_air; the lowest level; the share-weighted
temperature, 208.1 K against 210 to 214 K; the outgoing infrared, 243.4 W/m² against 245 to 262, with the clear
sky's 46.6 W/m² against 39 to 43). The control's largest share ties with the level above it, at 200.4 K, within
one standard error. The reading that let the pair go on (section 11) gave the thicker air 6.1 K by two
pseudo-adiabats; the run gives it half of that, and the pair's verdict takes nothing from either.

**Equilibrium, the heat budget and the runs' integrity [calc; code].** Seven runs count as in equilibrium by the
amended test. In them the column's storage exceeds the sum of the levels' radiative heating, the surface's
sensible heat and the latent heat of the accumulated rain by 0.8 to 3.1 W/m², the size the stop's reading gave to
the handling of falling water. `moon_nssl` leaves 16.6 W/m²:

| W/m² | Storage | Radiative heating | Sensible heat | Rain's latent heat | Left | Microphysics' heating over the rain's |
|---|---|---|---|---|---|---|
| `earth_morrison` | −2.36 | −75.18 | 9.08 | 62.14 | 1.60 | 0.69 |
| `moon_morrison` | −1.27 | −46.72 | 4.35 | 38.62 | 2.48 | 0.63 |
| `earth_nssl` | −1.91 | −59.30 | 7.27 | 47.30 | 2.81 | 0.72 |
| `moon_nssl` | +2.68 | −36.92 | 2.35 | 20.64 | 16.60 | 0.93 |
| `moon_morrison_habit` | +0.79 | −41.51 | 3.76 | 35.47 | 3.06 | 0.74 |
| `moon_morrison_open` | −0.87 | −44.70 | 4.10 | 37.74 | 1.99 | 0.75 |
| `moon_morrison_warm_rain` | +1.40 | −48.08 | 4.56 | 42.06 | 2.86 | 0.64 |
| `earth_air_morrison` | −1.68 | −79.16 | 9.09 | 67.55 | 0.84 | 0.67 |

The lunar NSSL run's air warms while its radiation, sensible heat and rain together cool it by 13.9 W/m², and
what the three leave reads 13.8 to 24.2 W/m² in each of its earlier 60-day windows from day 60, against 1.9 to
2.5 W/m² in `moon_morrison`'s. The last column takes CM1's own tendency of the microphysics as a column's
heating, in one convention for the eight runs, over the rain's latent heat. The water's residual in `moon_nssl`
is 0.41 W/m², so a missed rain leaves the heat unexplained. The cause is unread: no source of NSSL's was opened
for it and no run tests it. The run's troposphere stands 1.5 to 4.3 K above its twin's at equal pressure, and
NSSL's D is taken from it.

Two events that the rules' integrity clause asks to be reported occurred in `moon_nssl` alone. Its step fell
below a quarter of the ceiling in 11 of 317,013 steps, in segments 9, 23 and 41 (21.4 s at the least against
30 s), the last inside the window. And its thinnest cloud reaches the Rayleigh layer: the intercomparison's share
reads 0.023 at the highest level under the base and 0.01 or more to 117.3 km, 1.8 km inside the layer, while its
cloud's top by the reader's 0.01 of CM1's share stands at 102.3 km. In the four lunar runs under Morrison the
intercomparison's share ends one or two levels under the base. The window-mean surface pressure reads 1,206.4 hPa
on the two Earth sides and 1,214.7 to 1,216.1 hPa on the lunar runs, so an Earth side holds 0.8% less air than its
lunar side.

**The column's sum [code; calc].** The reader's band `column` is every level of the model, 61 from the sea to the
model's top with the Rayleigh layer's 11, and its heating is each level's dry mass times the heat capacity at
constant volume times CM1's radiative tendency. The fluxes it is held against are RRTMG's at the surface and at
the top of RRTMG's own column, whose layers above the model's top lie outside the sum. The earlier note is
corrected in its sizes: the whole sky's infrared sum stands 2.5 to 2.6 W/m² above the fluxes' difference on the
three Earth-gravity runs and 4.5 to 4.6 W/m² on the five lunar runs, where the timing tests' spin-up states gave 5
to 9, and the shortwave sum stands 1.0 and 2.1 to 2.2 W/m² below, so those layers lose 1.5 to 1.6 and 2.3 to
2.4 W/m² net. The cloud's sum closes within 0.11 W/m² in the infrared and 0.05 W/m² in the shortwave in every run,
a tenth of the rule's 1 W/m².

**For the design run [calc; int].** The rules' test of PlaSim's cover is met in both of its conditions. PlaSim's
cover over the held state's 293 sea columns within 30° of the equator, read from the stored years 5 and 6 without a
run, is 0.03, 0.29, 0.17, 0.08 and 0.03 on its five upper layers; the rules leave the latitude open, and the
columns within 15° read within 0.014 of these. The box's share of columns over 1 g/m² is 0.00, 0.04, 0.90, 0.62
and 0.55 under Morrison and 0.01, 0.33, 0.71, 0.87 and 0.83 under NSSL, beyond a factor of 2 from PlaSim's in
layers 3 to 5 under both schemes and in layer 2 under Morrison. And the box holds its cold cloud at 0.95 to 1.02 of
ice saturation in layers 2 and 3, where PlaSim's onset at σ 0.119 stands at 148% to 150% [read: the Step 1 audit].
By the rules a change to PlaSim's diagnosis of cold cloud cover is warranted. The box's share counts snow; by
CM1's cloudy share, which leaves snow out, the box still holds 0.43 to 0.49 at its largest level in layer 3 and
0.39 to 0.68 in layers 4 and 5, beyond twice PlaSim's cover [int].

On the factors the ice path and the radiation give different answers [int]. The lunar cold layers hold 13 to 25
times the twin's ice, yet both of the cloud's effects at the top fell, where Terluna's factors raised the two by
12.1 and 18.0 W/m² in the GCM's first year [read: `cold_cloud.md`]. Two readings bear on the difference. The added
ice is snow at 2.9 and 1.8 times the twin's effective radius, and CM1's RRTMG scales snow's mass by the square of
130 µm over its radius above 130 µm [read: the Step 1 audit, section 2.1], which by the mean radii leaves 0.09 and
0.17 of the lunar snow in the optics and 0.79 and 0.53 of the twin's, an estimate from domain means that the
fields could test. And the lunar clear sky already traps and returns more, as stated above. The box's two sides
differ in that clear sky, which the GCM's runs with and without factors share, so the box tests the direction of
the factors' effect, and their size remains for Step 4.

**Cost [code; calc].** The eight runs took 17.3 hours on 8 threads and the timing tests 0.43: 17.7 hours against
an approval of 8 to 16 and a plan of 10.7, 1.7 hours past the approval's upper bound. `moon_nssl` ran its 420 days
in 4.10 hours against 2.14 planned for them, the control took 3.16 hours against 1.7, and the three sensitivities
4.18 against 2.07; from midnight UTC the runs shared the machine with other approved work. The run folders hold
11.5 GB and the timing tests 0.45 GB, 11.9 GB against the approved 10 to 15. The readings took under a minute of
one process at nice 10.

**Limits.** Each run is one realization in a box that suppresses aggregation. The rule's outcome is decided by
0.06 W/m², a twentieth of Morrison's u, while D's size stands within that u. NSSL's D comes from a run short of
equilibrium whose heat budget is open. `earth_nssl`'s cloud effects and rain lie outside the ranges of the
Morrison check, which the rules report for it with no mark. The sea is held, the Sun stands still, and the
cloud's effect at the top is the whole cloud's, with warm layers that differ 9 and 13 times in condensate. The
radii and fall speeds are domain means over cloudy and clear columns. The Earth side's troposphere stands about
5 K below the published run's at equal height in one air, from causes no run separates. The arithmetic beyond
the committed reader is four scripts kept outside Git (`agents/cold_cloud_step3/results`, hashed in the record),
each run once with no review. The record lists these with the rest.

**What follows for Step 4 [prop].** The box's forcing and its factor disagree: the net effect at the top is lower
by 3.0 ± 1.0 and 6.8 ± 3.0 W/m², with both of the cloud's effects smaller on the lunar side, while the ice path is
11 to 14 times the twin's by layer under Morrison and 16 to 42 and more under NSSL; and the cover's test warrants a
change to PlaSim's diagnosis. Nothing is started, and each run waits on the author's word.

1. *A reading on stored output, with no run.* Lay PlaSim's cold cloud over the tropical sea columns of the stored
   states, the held state and the runs without and with the factors, beside the box's lunar side: the cloud's two
   effects at the top, the cover by layer, and the factor on the path, with its radius factor, at which the lab's
   copy of PlaSim's ice optics returns the box's effects at the box's cover and at PlaSim's own. Half a day to a
   day of work and no time on the compute machine. It settles whether the box supports any factor above 1 once
   the snow's radius and the lunar clear sky are counted.
2. *The bracket's middle run of the GCM.* Ten model years of the design configuration at the shield's full light
   with the gravity ratio, 6.04, on the water path of levels 1 to 5 and 1 on the radius (`cold_cloud.md`, decision
   1): the bin Morrison's ice path names, between the stored runs without factors and with Terluna's, the bin
   NSSL's names. 30 minutes of the compute machine on 4 processes and 2.7 GB, with 17 minutes and 16 GB more
   where its tenth year calls for the table's test. It reads the gravity ratio on PlaSim's own cover and repeats
   the cover's retreat without testing it.
3. *The cover first.* The change to PlaSim's diagnosis that the rules warrant: saturation over ice below 235.15 K
   in `mkclouds` and `mklsp` together, tested on the Earth control as the Step 1 audit requires, with the box's
   cover and humidity over ice by layer as the lunar reference. 3 to 5 days of work, the Earth control's test,
   whose machine time is unread here, and one lunar run of ten years at 30 minutes and 2.7 GB.
4. *More of the box before the GCM.* (a) A diagnosis of `moon_nssl`'s heat budget by reading NSSL's source beside
   CM1's budget output: half a day, and 0.1 to 0.6 hours of the compute machine for each short test it names.
   (b) More of Morrison's pair, since 0.06 W/m² decides the rule's outcome; the Earth sides stand at their longest
   length, so it takes an amendment: 0.25 hours for 10 more days of a twin and 0.3 to 0.5 hours for 60 more lunar
   days. (c) The lunar run under the 29.53-day Sun: 0.9 hours as planned and 1.2 to 1.8 at the measured lunar
   rates. (d) 64 × 64 columns for aggregation: 4.6 hours as planned and 6 to 9 at the measured rates. Step 3 has
   spent 17.7 of its approved 8 to 16 hours, so each takes a new approval.

Recommended: option 1 first, since it costs no machine time and decides whether option 2's run has a factor worth
laying on; the design run meanwhile without factors, as `cold_cloud.md` recommends; option 4(a) before stock NSSL
runs again at lunar gravity; and option 3 as a piece of its own, since the warrant holds under both schemes and
the Step 1 audit traced the GCM's sign to the cover.

**Open for the author.** Whether the verdict stands as undecided by 0.06 W/m², as recommended, or more of
Morrison's pair is bought; the 1.7 hours past the approval; whether `moon_nssl`'s heat budget is diagnosed before
NSSL's side is cited; the control's finding that about 5 K at equal height separate the lab's box from the
published run in one air; when the change to PlaSim's cover is scheduled; and the order of Step 4's options.

**Checks performed on 11 December 2026.** The eight readings by the committed reader, whose hash on the compute
machine equals this branch's; the readings' script reproduces the reader's mean share by level in every run; each
run's equilibrium as the chains' gates recorded it; the time steps of every segment's log; and the sums of hours
and bytes. Left: the full suite on the compute machine at this branch's head, a review of the four scripts, the
fields' own radii and the snow RRTMG counted, NSSL's source for the heat budget, and the Earth control's cost for
option 3.

## 13. Step 4 on stored columns, 11 December 2026

Following options 1 and 4(a) of section 12, the [paired radiation calculations](settled_climate.md#3-the-two-effects-of-cloud)
evaluate tropical-sea columns at 300 ± 1 K under the box's illumination, where the design start's cloud at 235.15 K
and warmer alone reduced absorbed sunlight by 41.06 W/m² against clear sky, compared with 16.45 W/m² for Morrison's
whole cloud and 34.15 W/m² for NSSL's. Because that solar mismatch persisted across the path, radius, and cover
choices tested while clear-sky fluxes also differed, the comparison leaves both ice factors at one as the reference
and calls for matching individual cloudy and clear columns before any fit.

In lunar NSSL, the archived tendencies single out the mixed-phase region for a step-integrated heat and mass budget
(defect C32); this reading leaves the original verdict intact and leads directly to the replays in section 14.

## 14. The same cloud columns and the energy of settling, 11 December 2026

Comparing cloud paths and overlap on CM1's 61 levels in the [paired columns and heat integrals](open_moon_budgets.md#2-cloud-radiation-and-heat)
showed that applying ice optics to liquid-free frozen material even above 235.15 K cut the solar-cooling difference
from 27.67 to 2.20 W/m² in NSSL and from 8.59 to 4.35 W/m² in Morrison while shrinking both infrared differences,
although substantial errors of opposite sign remained on the 15-level climate grid and the ice factors stayed at one.

During days 410–420 of lunar NSSL, microphysical heating exceeded the vapor and fusion terms by 9.08 W/m² on average,
with particle settling alone returning 0.321 mm/day to vapor at unchanged temperature (8.79 W/m² of vaporization
energy). Lowering the time-step ceiling from 120 s to 60 s reduced that ten-day excess to 0.64 W/m² while altering
the weather, motivating the paired 60-day test in section 15.

## 15. Retaining condensate and predicting cloud phase, 11 December 2026

Across two [continuations from day 410](open_moon_trials.md), retaining condensate and estimating missing particle
counts reduced the C32 storage discrepancy from +14.71 to +0.18 W/m² over 60 days, and from +15.13 to +1.31 W/m²
when surface evaporation supplied the latent energy under common temporal weighting for heating and storage. Because
the repaired atmosphere cooled and dried with a storage rate below cloud top of −19.50 W/m² against the ±3 W/m²
limit, the equilibrium test still rejects the window and the [C32 record](../../notes/defect_log.md) remains open.

Testing a gradual phase change on 2,560 paired columns per sample with unit ice factors on CM1's 61 levels at fixed
total path lowered the mean absolute error in frozen path to 2.03 g/m² for Morrison, 2.98 g/m² for NSSL, and
1.04 g/m² for repaired NSSL at the original time-step ceiling. On the 15 global levels, diagnosing cloud water still
produced large errors in both solar and infrared cloud effects, and the size comparisons implicate the radii of both
cloud ice and falling snow in proportions that vary with the microphysics.

## 16. Transport and the optical areas of the frozen species, 12 December 2026

Separating final advection of the five condensate populations from simple boundary-layer exchange of cloud liquid and
ice in the [joint transport study](open_moon_transport.md) showed that acting on mass and number in both operations,
with closed exterior fluxes for the two cloud species under joint mixing, cut the original settling rule's return to
vapor over days 410–470 to 2.43e-08 mm/day. That joint-mixing run passed all nine criteria at day 830, while the
comparison pairing the same advection and standard boundary-layer exchange with the earlier retention rule passed all
nine criteria at day 710; the archived gravity comparison in section 12 retains the original transport.

Predicting separate inverse-radius moments of cloud ice and snow on fresh columns at a supplied total path left mean
absolute errors of 9.92 W/m² in solar cloud effect and 8.10 W/m² in infrared cloud effect on 15 layers during
days 770–830 of the joint-mixing run when CM1 paths and masks were supplied alongside predicted phase and sizes.
Replacing CM1 paths, masks, and the revised phase law with the global water estimate, the earlier mixed-phase law,
and cloud fraction interpolated from CM1 widened those errors to 21.70 and 24.93 W/m²; both ice factors remain one.
