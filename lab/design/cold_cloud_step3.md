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
