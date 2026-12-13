# The Open Moon at full light, 11 December 2026

At full light, the design climate cooled to a mean of **288.59 K** over years 31–160, with its multidecadal swings preserved when averaged by complete orbits. Because the two ice treatments produced mean temperatures only 0.65 K apart in years 49–68 while rain differed by 16%, choosing between them on temperature alone would overlook a large change in the water cycle.

Three calculations on stored states follow the original test. The first locates the extra infrared loss
during cooling in the northern air, while the second compares the global climate model (ExoPlaSim) with
Cloud Model 1 (CM1) over tropical water of the same temperature. The third replaces uniform land reflectance
in the radiation calculation with soil and plant reflectances in both solar bands. Because the distribution
of moisture classes depends on the climate used to infer it, the central cover rule increased solar
absorption relative to uniform land at the warm start while decreasing it in the cooler climate.

With the ice path and radius factors remaining at one, the
[subsequent replays and surface runs](open_moon_budgets.md) measured polar transport at each step, compared
radiation on individual cloud columns, traced a return of condensate to vapor during particle settling, and
tested the land maps over four decades.

In the [later trials](open_moon_trials.md), retaining condensate reduced the 60-day excess heating from
microphysics to 0.29 W/m² while the repaired atmosphere continued to cool, and predicting the frozen share
improved cloud radiation under both schemes.

Under identical fixed vegetation and soils, darkening the crust warmed the global surface by 1.21 and 1.54 K
relative to pale crust over years 6–10 after restarts at years 70 and 117 respectively. Against uniform land
reflectance of 0.20, the darker map produced 0.79 and 0.50 K of warming across these ten-year comparisons,
which sample adjustment from two states of one simulation.

Restarting from the same year 10 state, the
[subsequent full-light cloud study](open_moon_columns.md#climate-with-an-adjusting-sea) found that revising
cloud phase and particle size lowered the mean surface temperature over years 31–160 to 284.06 K, whereas
adding a new cloud water prediction yielded 285.86 K. Both treatments satisfied the original trend limits
with the two ice multipliers at one and bare land reflectance at 0.20.

Retaining that cloud phase and size treatment while placing seawater in South Pole–Aitken, the
[circulation experiment](open_moon_seas.md) found that currents in its second year reduced the mean local
temperature range over water from 4.31 to 2.88 K compared with isolated water columns. With a
[warmer initial profile](open_moon_deep_water.md) below 243 m in the large near-side basin, the
corresponding range fell from 4.33 to 2.83 K. Both circulating oceans continued to absorb heat at
depth, so the longer temperature means above apply to the prescribed 50 m mixed layer.

The [paired cloud water comparison](open_moon_cloud_seas.md) began with this same warmer
deep profile and the atmosphere from the end of year 60, when the global surface had averaged
284.03 K. In year 62 the surface averaged 284.13 K in isolated columns and 281.89 K with
currents under reference cloud water. Estimating that water from ascent warmed both by 1.03 K,
to 285.16 and 282.92 K respectively. The 2.24 K difference between ocean modes therefore
persisted across the cloud treatments, even as the upper 243 m with currents lost 8.57 W/m²
of water area under reference clouds and only 0.67 W/m² under the ascent estimate. The
corresponding coupled equilibrium temperatures remain open.

In both circulating runs, [freshwater ice](open_moon_freshwater_ice.md) persisted at every
observation in eight of eleven cells of the northern Rozhdestvenskiy basin through year 62.
In the older twenty-year experiment with fresh water everywhere, total ice volume across
the basins declined by 7.6% over the last four years while the thickest cell kept growing.

In that earlier experiment, [air temperatures near the ground](open_moon_regional_warmth.md)
rose by an average of 0.59 K over land between years 4–8 and 16–20. A land cell surrounded by the
Near-side Sea warmed by 2.04 K while the highest five-year land mean rose by 0.58 K.
In year 62 with southern seawater, currents and cloud water from ascent, the highest
annual land air mean was 286.09 K. Even the warmest complete 715-hour model day over
land averaged 286.66 K.

The [guide to choosing an ocean model](ocean_models.md) compares the daily cycle, surface
exchange and heat storage across these ocean treatments. It describes how to test whether
a simpler ocean resolves the quantity of interest on another world.

[Rules fixed before the continuations](../validation/settled_climate_rules.json) ·
[Numerical results and hashes](../validation/settled_climate.json) ·
[Earlier clock test, section 34](gap_series.md)

## 1. The original settling test

Both runs started from the design configuration's year 10 restart at 294.69 K, using T21 resolution (64 × 32
cells), 15 atmospheric levels, a 50 m mixed layer, the common 1,800 s step, corrected damping at the stated
times, the nonlocal boundary layer, fixed infrared corrections and the shield's full light at 400 ppm carbon
dioxide. After year 10, both switched from four processes to eight; the two single-realization
configurations differed strictly in levels 1–3 from the top, where the ice path and radius factors remained
at one in `nofactors_dyn` and only those six factors changed in `factors_dyn`.

From year 11 onward, the driver tested the absolute slopes of global surface temperature and
top-of-atmosphere net gain over each 20-year window against limits of 0.005 K and 0.02 W/m² per model year.
Across 131 windows, the design run satisfied the temperature bound in 6 windows and the flux bound in 21
with zero overlap. It ended at the year 160 ceiling with exit 1 after its final window (years 141–160)
averaged 288.775 K while warming at 0.08654 K per model year and averaged +0.448 W/m² in net gain while
declining at 0.02465 W/m² per model year. Although the other run satisfied both bounds in its 39th window and ended with exit 0, the chain returned 1
(reflecting the design run's ceiling exit), and both runs wrote through their final years. Verification checks
recorded with the readings confirmed agreement across the 23 inputs per run, executable and restart hashes,
printed steps and settings, annual reductions and chain log.

| Global mean | Design, years 49–68 | With factors, years 49–68 | With factors less design |
|---|---:|---:|---:|
| Surface temperature, K | 289.072 | 288.425 | −0.647 |
| Absorbed sunlight, W/m² | 210.77 | 192.53 | −18.24 |
| Outgoing infrared, W/m² | 210.58 | 192.63 | −17.96 |
| Net gain, W/m² | +0.190 | −0.093 | −0.283 |
| Rain, mm/day | 1.692 | 1.417 | −0.276 |

Only the right-hand run supplied a settled sample, finishing with slopes of +0.00254 K and +0.01292 W/m² per
model year. Under those factors, rain fell below the design value in all 58 paired years—including the 12
years with a warmer surface—while the mean excess of rain over evaporation on land declined from 0.486 to
0.392 mm/day in years 49–68. Regressing net flux on surface temperature from year 11 yielded a slope of
−0.572 W/m²/K and correlation −0.733 in the design run, compared with −0.946 W/m²/K and −0.911 in the run
with factors, though both transient regressions incorporate the evolving circulation.

Among the predeclared checks, predictions 4, 10, 14 and 16 passed, whereas predictions 1, 3, 5–8 and 15
failed under the rules because they required a settled design sample. Five further checks missed
numerically: the design settling year (2), flux correlation (9), first-year flux change under the factors
(11), tenth-year cooling (12) and the settled temperature with factors (13). In prediction 13, the
temperature itself exceeded the interval, while a comparison of two settled states remains unavailable.
Throughout the analysis below, positive signs denote gains at the top of the atmosphere unless a quantity is
explicitly outgoing.

## 2. The temperature swings

**Clocks.** Because a model year lasts 357.5 days of 86,400 s while one orbit lasts 1.0217 model years, the
two calendars return to nearly the same phase every 47.1 model years, near the spacing of some extrema.
Averaging the 120 records per model year over whole orbits—splitting boundary records in proportion to their
duration—across four starting phases a quarter of an orbit apart yielded standard deviations of 0.467–0.472
K against 0.472 K for the original annual means in years 31–160. After fitting a trend and the first three
harmonics of the orbit and solar day to the individual records, the annual contribution of those harmonics
had a standard deviation of only 0.004 K in temperature, whereas the flux contribution was larger at 0.113
W/m² against 0.588 W/m².

In the meridional wind at 85.76° north and south at σ = 0.119, the wavenumber-one wave following the Sun had
amplitudes of 7.78 and 8.56 m/s over years 11–160, yet fitting both directions of drift at 9.426 and 1.022
years to the running annual mean in the Sun's frame yielded at most 0.21 m/s at the old 9.426-year period.
Because both the calendar beat and the old step error explain little of the temperature variation, other
numerical sources—including the resolution and the treatment of moisture—remain possible.

**Timing.** Over years 31–160, northern jet speed and relative humidity over liquid at σ = 0.437 north of
60° varied together (annual r = 0.95). Both peaked in correlation with global temperature five years later
(r = 0.89 and 0.85), with the jet leading temperature by six years in the first 65 years and three in the
second. As the jet weakened, overturning strengthened, while humidity and northern infrared loss reached
their strongest anticorrelation in the same year (r = −0.90) across a lag search covering ten years either
way. Because the series contains few reversals alongside serial correlation, the timing inference remains
limited and annual sampling leaves the order of circulation and humidity changes within a year unresolved.

| Quantity | Years 41–60, warming | Years 61–80, cooling |
|---|---:|---:|
| Global surface temperature, K | 288.626 | 288.644 |
| Northern jet speed, m/s | 15.17 | 12.93 |
| Northern overturning, billion kg/s | 75.95 | 83.14 |
| Relative humidity at σ = 0.437, 60–90° N | 32.6% | 24.3% |
| Specific humidity there, g/kg | 0.187 | 0.145 |
| Northern outgoing infrared, W/m² | 208.24 | 210.60 |
| Northern net gain, W/m² | +1.25 | −0.38 |
| Global net gain, W/m² | +0.460 | −0.436 |
| Global rate of heat storage in the sea, W/m² | +0.137 | −0.155 |
| Global rate of heat storage in air and vapor, W/m² | +0.212 | −0.242 |

Although those periods were selected after inspection, a second comparison of the 20 warming and 14 cooling
years within 0.3 K of 288.6 K whose centred rate exceeded 0.05 K per model year in magnitude yielded the
same contrast: 33.7% against 23.5% relative humidity, and northern infrared losses of 207.8 against 210.8
W/m². Computed from centred differences of annual means—enthalpy plus latent energy for the air and heat
content of the 50 m slab for the sea—the summed storage rate tracked global net flux (r = 0.96). Land
storage, differencing and model budget errors contribute to the remainder.

**Infrared calculation.** Accounting for 91% of the global net-flux shift between the two periods, the
Northern Hemisphere experienced a 2.36 W/m² rise in infrared loss against a 1.10 W/m² decline in archived
infrared loss over the southern half. On the two sets of mean columns, ExoPlaSim's longwave routine
reproduced 2.22 W/m² of that northern increase. Averaging each field's increment over all orders of
replacement across the 32 combinations of the two periods' fields allocated 0.79 W/m² to vapor, 0.84 to the
diagnosed in-cloud condensate mixing ratio, 0.43 to cover, 0.16 to temperature including the surface and
below 0.001 W/m² to pressure. Because the model diagnoses condensate from vapor and temperature, these
contributions separate radiative effects of correlated fields while leaving the cause of the initial drying
open.

**Water budget.** North of 60°, combining rain minus evaporation with the change in stored vapor—evaluated
from the first and last 71.5-hour means in each model year—implies horizontal exports of 0.021 and 0.022
mm/day in the two periods. By contrast, multiplying saved winds by humidity across 60° N implies exports of
0.53 and 0.49 mm/day respectively. Because those sampled products omit transport within an output interval,
use humidity aligned across records for defect A10 and interpolate the latitude boundary, the discrepancy
precludes attributing the drying to increased horizontal export from archived fields.

**Follow-up.** The
[direct polar water budget](open_moon_budgets.md#1-how-the-northern-air-dried-after-a-moist-first-half)
recovered storage directly in years 71 and 118. Although the two northern caps contained nearly equal vapor
at midyear, the wind exported 32.84 kg/m² more in year 71 during the second half, accounting for 95% of the
difference in storage changes. While that replay resolves transport in those two years, the longer swings
require a separate test of the circulation and the correction for negative humidity.

For a future comparison of mean climates, predeclaring a precision and a test on long blocks alongside the
existing trend test will distinguish multidecadal swings from drift. Across years 31–160, the range of
moving means narrowed from 1.10 K over 20 years to 0.24 K over 60. The two successive 65-year blocks
averaged 288.53 and 288.65 K with net gains of −0.028 and +0.151 W/m², values that size a future test while
preserving the original verdict.

## 3. The two effects of cloud

The lunar boxes in [the third cold-cloud study](cold_cloud_step3.md) prescribed a 300 K sea, 551.58 W/m²
normal irradiance and a zenith angle of 42.05°. To compare at that illumination, area-weighted water columns
within 30° of the equator and 1 K of 300 K were selected from two sampled records per cell per year,
supplying 126 columns from the design start in years 1–2 and 156 from the earlier warm confirmation in years
5–6. Because water in that latitude band averaged 294.70 and 293.53 K over years 49–68 in the cooler
continuations, their separate comparison uses 294 ± 1 K; all fluxes below are all-sky less clear-sky net
gains at the top, in W/m².

| Column or box | Infrared | Solar |
|---|---:|---:|
| CM1, Morrison microphysics | +24.91 | −16.45 |
| CM1, National Severe Storms Laboratory (NSSL) scheme | +41.64 | −34.15 |
| Design start, cloud at 235.15 K and warmer only | +8.92 | −41.06 |
| Design start, native cover and ice factors at one | +23.46 | −48.08 |
| Same columns, cold path ×6.04 in the first five levels | +47.24 | −61.71 |
| Same columns, the six Terluna factors | +51.04 | −77.86 |
| Warm confirmation, native cover and factors at one | +30.0 | −49.2 |

At the design start, the warmer clouds alone reduce absorbed sunlight by 41.06 W/m² relative to clear sky,
raising upward solar flux by 41.86 W/m² while the curvature correction adds an extra 0.80 W/m² of incoming
light. Clear skies differ as well, with design columns emitting 237.8 W/m² of infrared and reflecting 82.8
W/m² of sunlight against 208.6 and 101.7 W/m² in Morrison's box. Matching sea temperature and sunlight still
leaves distinct profiles, cloud overlap, radiative transfer and sampling across only part of the tropical
ocean. At 294 ± 1 K in the later runs, the unscaled effects on each run's own cover shifted to +24.9 and
−26.2 W/m² for the design run and +15.1 and −21.4 W/m² for the other, so the two temperature regimes call
for separate comparisons.

**Cover and optics.** With cover fixed, varying the path multiplier across 15 values from 0.01 to 40 at
radius factors of 1, 1.6 and 2.5 on the cold portions of levels 1–5 yielded a smallest solar cooling of
44.52 W/m² on the design start. Replacing cover on those levels for each scheme with CM1's share of columns
exceeding 1 g/m² of ice, the peak cloud fraction excluding snow or the mean radiative cloud fraction
likewise left solar cooling above both box values across the grid. Although all 630 comparisons on the two
warm samples missed the solar component, those three cover definitions measure different properties and the
grid retains finite ice paths and cloud fractions even at the smallest multiplier.

To test the profile difference, interpolating each box's temperature, vapor and radiative cloud fraction to
ExoPlaSim's levels with the model's diagnosed condensate and factors of one yielded +59.3 and −49.5 W/m² for
Morrison and +80.4 and −75.0 W/m² for NSSL. Replacing that diagnosed path on mass-weighted layer cover with
CM1's cloud water, cloud ice and a snow estimate reduced solar cooling from 118.9 to 88.4 W/m² for Morrison
and from 189.3 to 164.7 W/m² for NSSL after scaling precipitating ice mass by the smaller of one and (130 µm
/ mean snow radius)². That estimate treats graupel as snow, uses domain means and omits rain, so none of
these substitutions preserves the joint distribution of condensate, radius and cover in the box. The next
radiative test should therefore evaluate identical individual columns in both codes across clear sky, warmer
clouds alone, cold clouds alone and the full profile with snow and its radius retained separately, while
these results leave zero basis for choosing a larger ice factor.

**Individual columns.** Each lunar box saved 30 sets of three-dimensional fields at two-day intervals over
its final 60 days, from which temperature, vapor and radiative cloud cover were interpolated in log pressure
to 15 levels. At each time, all 1,024 columns were passed separately through ExoPlaSim with diagnosed
condensate and factors at one before repeating the calculation on the horizontal mean of those remapped
profiles. The comparison below pairs those outputs against each box's own radiation diagnostics at those
same 30 times, which differ from its three-hourly means over the 60 days.

| Cloud effect, W/m² | Morrison infrared | Morrison solar | NSSL infrared | NSSL solar |
|---|---:|---:|---:|---:|
| CM1 at the field times | +25.02 | −16.28 | +39.97 | −32.25 |
| ExoPlaSim on the horizontal means | +58.87 | −48.70 | +82.25 | −80.35 |
| ExoPlaSim on individual columns | +56.90 | −46.11 | +82.98 | −82.36 |

Evaluating individual columns reduced the solar discrepancy by 2.59 W/m² for Morrison while increasing it by
2.01 W/m² for NSSL. Because the excess solar cooling persisted across each of five successive 12-day blocks
and under pressure-averaged layer cover, horizontal averaging accounts for little of the difference under
this condensate diagnosis. Since the saved fields lack radiative particle radii for individual columns, the
[paired column replays](open_moon_budgets.md#2-cloud-radiation-and-heat) supplied the missing radii, paths
and overlap, weighting cloud masks by frequency to preserve their sampled distribution while losing the
association between a given mask and a particular wavelength. The samples and the identities of the fields
and calculations are recorded in the research archive supplement
`agents/settled_climate_reading_20261211/paired/individual.json` (SHA-256
`e1186c7875edc3ca0e6e36d9beb5310b2b32cd8493029e5d66b5d1f79799f54a`).

**The lunar NSSL budget (defect C32).** Reproducing the earlier stored tendency sums for lunar NSSL, lunar
Morrison and Earth-gravity NSSL confirmed a lunar NSSL residual of +16.60 W/m² over days 360–420 after
subtracting level radiative heating, sensible heat and the latent heat of rain from column storage. In CM1
r22.0, `mp_driver.F` lines 183–195 and 1694–1719 record a single step's change in potential temperature and
vapor per second, while lines 958–975 recompute pressure at fixed dry density under equation set 2. Inside
`module_mp_nssl_2mom.F`, lines 26733–26815 separate freezing, deposition and liquid phase changes ahead of
later melting and freezing adjustments, rates that the lab's gravity patch can alter indirectly through
changed fall speeds and ventilation.

Differentiating the equation of state at fixed dry density recovered the temperature tendency from the two
archived tendencies. Multiplying by the constant-volume heat capacity including hydrometeors and adding the
vapor tendency times the internal energy of vaporization—using NSSL's temperature dependence at lines
15302–15345 as a common yardstick—yielded an excess over vapor conversion that includes fusion and sampling
error. That excess averaged **+7.91 W/m²** for lunar NSSL, with +4.89 W/m² coming from levels at
258.15–273.15 K, against full-column averages of −1.74 W/m² for lunar Morrison and −0.64 W/m² for
Earth-gravity NSSL. Its sign persisted across five consecutive blocks of each case, and an independent
conversion of the radiation tendency agreed with level heating within 0.04 W/m² in all three boxes.

Because the lunar diagnostics sample one step every three hours and a product of domain means omits spatial
covariance, the 7.91 W/m² figure serves as a separate clue about the region and processes to inspect
alongside the 16.60 W/m² residual. A
[ten-day replay at two time-step ceilings](open_moon_budgets.md#2-cloud-radiation-and-heat) located 8.79
W/m² of vaporization energy during particle settling under the original ceiling with air temperature
unchanged, while the earlier 60-day residual remains open.

## 4. Cover, rock and the two solar bands

For each climate, the ratio of rainfall to Priestley–Taylor demand—evaluated from archived 2 m air
temperature, surface pressure and net radiation—assigned each land cell to one of the
[six moisture classes](land_albedo.md). Combining those class cover fractions and two-band plant
reflectances with mare boundaries mapped by the Lunar Reconnaissance Orbiter Camera team (Nelson et al.,
2014) and iron and titanium oxides from Lunar Prospector produced rock fields at four pixels per degree.
Those fields use Terluna's soil-color interpolation, titanium darkening and the orientation of the original
climate, excluding water before averaging onto the Gaussian grid so that the T21 land mask agreed at all
2,048 cells with the source climate and mapped mare covered 6.1% of model land. While actual geography
constrains the parent rock, soil development, wetness and future vegetation remain scenarios, and the class
values split at 0.70 µm are applied to the model's split at 0.75 µm.

Two 71.5-hour records per cell were sampled in each of twelve design years from 41 to 160, using each column's
recorded mean positive solar cosine with moisture classes fixed from years 31–160. Under those fixed classes, the
central map assigned plant cover to 63.8% of the land. Excluding the separate broadband curvature correction, the short
band supplied 61.0% of the two-band light reaching land against 67.1% at the start. Relative to 0.20 in both
bands, the table below lists changes in **global** absorbed solar flux at the top in W/m².

| Surface assumption | Warm start, years 1–2 | Later design climate |
|---|---:|---:|
| Central plants, highland soil throughout | +0.33 | −1.34 |
| Central plants and soil with local oxides | +0.54 | −1.05 |
| Same plants, darker exposed soil and the dark case's wetness | +1.66 | +0.93 |
| Darker exposed soil and darker plants | +2.19 | +1.57 |
| Central materials with 80% of the central plant cover | +0.41 | −1.19 |
| Brighter plants, thinner cover, lighter wetness assumptions and local oxides | −0.13 | −1.83 |
| Change just the short band of the central map, leave the long band at 0.20 | +2.21 | +1.90 |

In the later climate, the two driest classes occupied 32.5% of land and reduced global absorption by 2.13
W/m² on the central map, whereas wet land offset 1.01 W/m² of that loss through greater absorption and the
long band's reflectance reversed the sign obtained from the short band alone. With plant cover fixed,
changing the exposed soil assumptions moved global absorption by **1.98 W/m²**, compared with −0.14 W/m²
when plant cover fell by a fifth under the same materials, making the optical properties of the exposed
soils the dominant surface lever. Applying the warm map to the later air yielded −0.36 W/m², and
reclassifying cover under that climate lowered absorption by another 0.69 W/m².

Across the twelve sampled years, the central map spanned −1.30 to −0.82 W/m² and the dark case +1.34 to
+1.69 W/m². Using surface temperature for demand yielded −0.98 W/m² on the central map, and integrating
period-mean columns over solar angle gave −0.97 W/m² at both eight and sixteen quadrature points despite
overestimating absolute ground absorption by 9 W/m². On the sampled reference columns, offline absorption
closely matched archived fluxes—106.66 against 106.83 W/m² at the ground over land and 195.67 against 194.36
W/m² at the top—with each two-band perturbation evaluated under a fixed atmosphere within its pair.

Scaled conditionally at 1.9 W/m²/K, the response magnitude used in the earlier land study on a warmer
climate, the 1.98 W/m² soil contrast amounts to 1.04 K, the 3.40 W/m² dark-to-bright span to 1.79 K and the
central estimate against the current surface to −0.55 K. In the
[coupled runs](open_moon_budgets.md#3-ground-cover-under-full-light), identical initial plants on darker
soil already averaged 2.03 K warmer than on the central soil in years 6–10. By years 31–40, climates and
plant cover had diverged to a 3.19 K temperature difference while all four mapped cases continued adjusting
through the last decade.

## 5. Reproduction and limits

The driver at `266e247` followed the rules at `d276f71`, placing the original status, logs, runs and
reductions in `agents/settled_climate` on the compute machine while the local research store archives the
follow-up calculations in `agents/settled_climate_reading_20261211/follow`. Inside that archive,
`inventory.json` identifies the annual inputs, scripts, calibrations, CM1 readings, rock sources and
compiled model inputs by SHA-256, and the committed numerical record identifies both that inventory and the
result files. While the annual profiles rely on the original clock study's regional reader and retain the
original conventions for defect A10 (humidity) and C29 (clear-sky sampling), the solar and infrared cloud
effects in section 3 use paired radiation calls on identical profiles in place of subtracting differently
sampled archive fields.

Calling the lab build's shortwave and longwave routines on batches of 512 columns, the offline driver
reconstructs cloud water as in `rainmod.f90` lines 2292–2319 with 9.80665 m/s² for diagnostic heights and a
scale of 0.1656234. It reads the archived gas, ice, curvature and longwave tables, while a diagnostic copy
records downward short-band irradiance before the broadband curvature term. Because humidity, cloud fraction
and temperature average over different parts of the output interval, each replay approximates a column at
the output cadence while leaving the model states, inputs, criteria and climate runs unchanged. Numerical
checks covered cloud-free identity under the factors, column ordering, ground flux including curvature, map
sums, both angular quadratures and all 170 settling windows; the original analysis relied on the archived
runs, whereas the subsequent [process study](open_moon_budgets.md) records the additional simulations.
