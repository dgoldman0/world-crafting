# The Open Moon at full light, 11 December 2026

At full light the design climate cooled to a mean of **288.59 K** over years 31–160. Averaging by
complete orbits preserved the multidecadal swings. In years 49–68, the two ice treatments gave mean
temperatures 0.65 K apart while the rain differed by 16%. A choice between them on temperature alone
would overlook a large change in the water cycle.

Three calculations on stored states follow the original test. The first locates the extra infrared loss during
cooling in the northern air. The second compares the global climate model (ExoPlaSim) with Cloud Model 1 (CM1)
over tropical water of the same temperature. The third replaces the uniform land reflectance in the radiation
calculation with soil and plant reflectances in both solar bands. The distribution of moisture classes depends on
the climate used to infer it. Relative to uniform land, the central cover rule increased absorption at the warm start
and decreased it in the cooler climate.

The [subsequent replays and surface runs](open_moon_budgets.md) measured the polar transport at
each step, compared radiation on individual cloud columns, traced a return of condensate to vapor during
particle settling and tested the land maps over four decades. The ice path and radius factors stayed at one.

In the [later trials](open_moon_trials.md) retaining condensate reduced the 60-day excess heating from
microphysics to 0.29 W/m², while the repaired atmosphere still cooled. Predicting the frozen share
improved cloud radiation under both schemes.

With the same fixed vegetation and soils, darkening the crust warmed the global surface by 1.21 and
1.54 K relative to pale crust over years 6–10 after restarts at years 70 and 117 respectively. Against
uniform land reflectance of 0.20 the darker map gave 0.79 and 0.50 K of warming. These ten-year
comparisons sample adjustment from two states of one simulation.

The [subsequent full-light cloud study](open_moon_columns.md#climate-with-an-adjusting-sea)
restarted from the same year 10 state. Over years 31–160, revising cloud phase
and particle size lowered the mean surface temperature to 10.91 °C. Using a
new cloud water prediction as well gave 12.71 °C. Both treatments met the
original trend limits with the two ice multipliers at one and bare land
reflectance at 0.20.

The [circulation experiment](open_moon_seas.md) retains the cloud phase
and size treatment and puts seawater in South Pole–Aitken. In its second
year, currents reduced the mean local temperature range over water from
4.31 to 2.88 K compared with isolated water columns. The deep ocean was
still absorbing heat, so the longer temperature means above apply to
the prescribed 50 m mixed layer.

[Rules fixed before the continuations](../validation/settled_climate_rules.json) ·
[Numerical results and hashes](../validation/settled_climate.json) ·
[Earlier clock test, section 34](gap_series.md)

## 1. The original settling test

The two runs started from the design configuration's year 10 restart at 294.69 K. Both used T21 (64 × 32 cells),
15 atmospheric levels, a 50 m mixed layer, the common 1,800 s step, corrected damping at the stated times, the
nonlocal boundary layer, fixed infrared corrections and the shield's full light at 400 ppm carbon dioxide. After
year 10 both used eight processes in place of four. In `nofactors_dyn` the ice path and radius factors stayed at
one. In `factors_dyn` only the six factors changed, in levels 1–3 from the top. Each configuration has one realization.

The driver tested the absolute slopes of global surface temperature and net gain at the top of the atmosphere over
each 20-year window from year 11, against 0.005 K and 0.02 W/m² per model year. The design run met the two bounds
in 6 and 21 windows respectively, with no overlap among 131 windows. In the final window,
years 141–160, the surface averaged 288.775 K and warmed by 0.08654 K per model year while net gain averaged
+0.448 W/m² and declined by 0.02465 W/m² per model year. Exit 1 records the ceiling at year 160.
The other run met both in its 39th window and ended with exit 0. The chain returned 1. Both runs wrote through
their final years. The 23 inputs per run, executable and restart hashes, printed steps and settings, the annual
reductions and the chain log agreed in the checks recorded with the readings.

| Global mean | Design, years 49–68 | With factors, years 49–68 | With factors less design |
|---|---:|---:|---:|
| Surface temperature, K | 289.072 | 288.425 | −0.647 |
| Absorbed sunlight, W/m² | 210.77 | 192.53 | −18.24 |
| Outgoing infrared, W/m² | 210.58 | 192.63 | −17.96 |
| Net gain, W/m² | +0.190 | −0.093 | −0.283 |
| Rain, mm/day | 1.692 | 1.417 | −0.276 |

Only the right-hand run supplied a settled sample. Its slopes were +0.00254 K and +0.01292 W/m² per model year.
Rain was lower under the factors in all 58 paired years, including the 12 in which the surface was warmer.
The mean excess of rain over evaporation on land fell from 0.486 to 0.392 mm/day in years 49–68. The net flux
regressed on surface temperature from year 11 had slope −0.572 W/m²/K and correlation −0.733 in the design run,
−0.946 W/m²/K and −0.911 in the other. These transient regressions incorporate the evolving circulation.

Predictions 4, 10, 14 and 16 passed. The five numerical misses were the design's settling year (2), flux
correlation (9), first-year flux change under the factors (11), tenth-year cooling (12) and temperature of
the settled run with factors (13). Predictions 1, 3, 5–8 and 15 required a settled design sample and therefore
failed under the rules. For 13 the temperature itself exceeded the interval, while the comparison of two settled
states remains unavailable. All signs below refer to gains at the top unless the quantity is explicitly outgoing.

## 2. The temperature swings

**Clocks.** A model year lasts 357.5 days of 86,400 s. One orbit lasts 1.0217 model years. The two calendars
return to nearly the same phase every 47.1 model years, near the spacing of some extrema. I averaged the 120
records per model year over whole orbits, splitting boundary records in proportion to their duration. Four
starting phases a quarter of an orbit apart gave standard deviations of 0.467–0.472 K against 0.472 K for the
original annual means in years 31–160. After fitting a trend and the first three harmonics of the orbit and
solar day to the individual records, the annual contribution of the harmonics had a standard deviation of
0.004 K. The flux contribution was larger, 0.113 W/m² against 0.588 W/m².

In the meridional wind at 85.76° north and south at σ = 0.119, the wavenumber-one wave following the Sun had
amplitudes 7.78 and 8.56 m/s over years 11–160. Fitting both directions of drift at 9.426 and 1.022 years to the
running annual mean in the Sun's frame gave at most 0.21 m/s at the old 9.426-year period. The calendar
and the old step error therefore explain little of the temperature variation. Other numerical sources remain
possible, including the resolution and the treatment of moisture.

**Timing.** Over years 31–160 the northern jet speed and relative humidity over liquid at σ = 0.437 north of
60° varied together (annual r = 0.95). Both peaked in correlation with global temperature five years later
(r = 0.89 and 0.85). The jet led temperature by six years in the first 65 years and three in the second.
Overturning strengthened when the jet weakened. Humidity and northern infrared loss had their strongest
anticorrelation in the same year (r = −0.90). The lag search covered ten years either way. The few reversals
and serial correlation limit the timing inference. The sampling leaves the order of the circulation and humidity
changes within a year unresolved.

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

The periods were selected after inspection. In a second comparison the 20 warming and 14 cooling years within
0.3 K of 288.6 K with a centred rate above 0.05 K per model year in magnitude gave 33.7% and 23.5% relative
humidity and northern infrared loss of 207.8 and 210.8 W/m². The air's storage uses enthalpy and latent energy,
the sea's the 50 m slab, with centred differences of annual means. Their sum tracked the global net flux
(r = 0.96). Land storage, the differencing and model budget errors contribute to the remainder.

**Infrared calculation.** The Northern Hemisphere accounted for 91% of the change in global net flux between
the two periods. ExoPlaSim's longwave routine on the two sets of mean columns reproduced 2.22 of the 2.36 W/m²
increase in northern infrared loss. Across the 32 combinations of the two periods' fields, averaging each
field's increment over all orders of replacement allocated 0.79 W/m² to vapor, 0.84 to the diagnosed in-cloud
condensate mixing ratio, 0.43 to cover and 0.16 to temperature including the surface. The pressure contribution
was below 0.001 W/m². Over the southern half the archived infrared loss fell by 1.10 W/m². Because the model
diagnoses condensate from vapor and temperature, these contributions separate radiative effects of correlated
fields. They leave the cause of the initial drying open.

**Water budget.** North of 60°, rain minus evaporation plus the change in stored vapor implies export of 0.021
and 0.022 mm/day in the two periods. Storage uses the first and last 71.5-hour mean in each model year. The
product of saved winds and humidity across 60° N implies exports of 0.53 and 0.49 mm/day, respectively. The
sampled products of the fields omit transport within an output interval, use humidity aligned across records
for defect A10, and interpolate the latitude boundary. The discrepancy precludes attributing the drying to
increased horizontal export from these products.

**Follow-up.** The [direct polar water budget](open_moon_budgets.md#1-how-the-northern-air-dried-after-a-moist-first-half)
recovered storage in years 71 and 118. The two northern caps had nearly equal vapor at midyear. Over
the second half the wind exported 32.84 kg/m² more in year 71, accounting for 95% of the difference
in storage changes. The replay resolves the transport in these two years. The longer swings require
a separate test of the circulation and the correction for negative humidity.

For a future comparison of mean
climates, predeclare a precision and a test on long blocks alongside the existing trend test. Across years
31–160 the range of moving means fell from 1.10 K over 20 years to 0.24 K over 60. The two successive 65-year
blocks averaged 288.53 and 288.65 K with net gains of −0.028 and +0.151 W/m². These values help size a future
test while preserving the original verdict.

## 3. The two effects of cloud

The lunar boxes in [the third cold-cloud study](cold_cloud_step3.md) used a 300 K sea, 551.58 W/m² normal
irradiance and a zenith angle of 42.05°. To compare at that illumination, I selected water within 30° of the
equator and 1 K of 300 K from two sampled records per cell per year. The design start supplied 126 columns
in years 1–2, the earlier warm confirmation 156 in years 5–6. Both samples use cell area weights. In the
cooler continuations, water in that latitude band averaged 294.70 and 293.53 K in years 49–68. Their
separate comparison uses 294 ± 1 K. The fluxes below are all-sky less clear-sky net gains at the top, in W/m².

| Column or box | Infrared | Solar |
|---|---:|---:|
| CM1, Morrison microphysics | +24.91 | −16.45 |
| CM1, National Severe Storms Laboratory (NSSL) scheme | +41.64 | −34.15 |
| Design start, cloud at 235.15 K and warmer only | +8.92 | −41.06 |
| Design start, native cover and ice factors at one | +23.46 | −48.08 |
| Same columns, cold path ×6.04 in the first five levels | +47.24 | −61.71 |
| Same columns, the six Terluna factors | +51.04 | −77.86 |
| Warm confirmation, native cover and factors at one | +30.0 | −49.2 |

At the design start the warmer clouds alone reduce absorbed sunlight by 41.06 W/m² relative to clear sky.
They increase upward solar flux by 41.86 W/m² while the curvature correction adds an extra 0.80 W/m² of
incoming light. The clear skies themselves differ. The design columns emitted 237.8 W/m² of infrared and
reflected 82.8 W/m² of sunlight, against 208.6 and 101.7 W/m² in Morrison's box. Matching sea temperature and sunlight leaves different profiles,
cloud overlap, radiative transfer and sampling. In particular the selected warm water samples only part of the
tropical ocean. At 294 ± 1 K in the later runs the unscaled effects on each run's own cover were +24.9 and
−26.2 W/m² for the design run and +15.1 and −21.4 W/m² for the other. The two temperatures call for separate
comparisons.

**Cover and optics.** At fixed cover I varied the path multiplier from 0.01 to 40 at 15 values, each at
radius factors 1, 1.6 and 2.5, on the cold portions of levels 1–5. The smallest solar cooling on the design
start was 44.52 W/m². Replacing cover on those levels with CM1's share of columns exceeding 1 g/m² of ice,
the peak cloud fraction excluding snow or the mean radiative cloud fraction, for each scheme, also left the
solar cooling above both box values across the grid. All 630 comparisons on the two warm samples missed
the solar component. The three definitions measure different properties. The grid
retains finite ice paths and cloud fractions even at the smallest multiplier.

As a check on the profile difference, I interpolated each box's temperature, vapor and radiative cloud
fraction to ExoPlaSim's levels. With the model's diagnosed condensate and factors of one the effects were
+59.3 and −49.5 W/m² for Morrison, +80.4 and −75.0 W/m² for NSSL. Using mass-weighted cover in each layer,
I also replaced the diagnosed path with CM1's cloud water and ice plus a snow estimate. Reducing the mass
of precipitating ice by the smaller of one and (130 µm / mean snow radius)² reduced the solar cooling from
118.9 to 88.4 W/m² for Morrison and from 189.3 to 164.7 W/m² for NSSL. This estimate treats graupel as snow,
uses domain means and omits rain. None of these substitutions preserves the joint distribution of condensate,
radius and cover in the box. The next radiative test should use the same individual columns in both codes
with clear sky, warmer clouds alone, cold clouds alone and the full profile, retaining snow and its radius
separately. The results give no basis to choose a larger ice factor.

**Individual columns.** Each lunar box saved 30 sets of three-dimensional fields at two-day intervals in
its final 60 days. I interpolated temperature, vapor and radiative cloud cover in log pressure to 15 levels.
For each time I passed the 1,024 columns separately through ExoPlaSim with its diagnosed condensate and
factors at one, then repeated the calculation on the horizontal mean of the remapped profiles. The comparison
below uses the box's own radiation diagnostics at those same 30 times, which differ from its three-hourly
means over the 60 days.

| Cloud effect, W/m² | Morrison infrared | Morrison solar | NSSL infrared | NSSL solar |
|---|---:|---:|---:|---:|
| CM1 at the field times | +25.02 | −16.28 | +39.97 | −32.25 |
| ExoPlaSim on the horizontal means | +58.87 | −48.70 | +82.25 | −80.35 |
| ExoPlaSim on individual columns | +56.90 | −46.11 | +82.98 | −82.36 |

Using individual columns reduced the solar discrepancy by 2.59 W/m² for Morrison and increased it by
2.01 W/m² for NSSL. The excess solar cooling persisted in each of five successive 12-day blocks and when
I averaged cover over each layer by pressure. Horizontal averaging accounts for little of the difference
under this condensate diagnosis. The saved fields lack the radiative particle radii of individual columns.
The [paired column replays](open_moon_budgets.md#2-cloud-radiation-and-heat) supplied the missing radii,
paths and overlap. Weighting cloud masks by frequency preserves their sampled distribution while
losing the association between a given mask and a particular wavelength. The
supplement in the research archive, `agents/settled_climate_reading_20261211/paired/individual.json`
(SHA-256 `e1186c7875edc3ca0e6e36d9beb5310b2b32cd8493029e5d66b5d1f79799f54a`), records the samples and
the identities of the fields and calculations.

**The lunar NSSL budget (defect C32).** I reproduced the earlier stored tendency sums for lunar NSSL, lunar
Morrison and Earth-gravity NSSL. For lunar NSSL the storage less level radiative heating, sensible heat and
the latent heat of rain was +16.60 W/m² over days 360–420. In CM1 r22.0, `mp_driver.F` lines 183–195 and
1694–1719 record a single step's change in potential temperature and vapor per second. Lines 958–975 recompute
pressure at fixed dry density under equation set 2. The NSSL routine separates freezing, deposition and liquid
phase changes at lines 26733–26815 of `module_mp_nssl_2mom.F`, with later melting and freezing adjustments.
The lab's gravity patch changes fall speeds and ventilation, which can change those rates indirectly.

A separate calculation differentiated the equation of state at fixed dry density to recover the temperature
tendency from the two archived tendencies. I multiplied by the heat capacity at constant volume including
hydrometeors and added the vapor tendency times the internal energy of vaporization, using the temperature
dependence in NSSL lines 15302–15345 as a common yardstick. The resulting excess over vapor conversion includes
fusion and sampling error. It averaged **+7.91 W/m²** for lunar NSSL, of which +4.89 W/m² came from levels at
258.15–273.15 K, against −1.74 W/m² for lunar Morrison and −0.64 W/m² for Earth-gravity NSSL over their full
columns. The sign persisted in five consecutive blocks of each case. An independent conversion of the radiation
tendency agreed with the heating of the levels within 0.04 W/m² in the three boxes.

The lunar diagnostics sample one step every three hours. A product of domain means also omits spatial
covariance. The 7.91 W/m² is therefore a clue about the region and processes to inspect, separate from the
16.60 W/m² residual. A [ten-day replay at two time-step ceilings](open_moon_budgets.md#2-cloud-radiation-and-heat)
located 8.79 W/m² of vaporization energy during particle settling with the original ceiling. The air
temperature stayed unchanged during that operation. The earlier 60-day residual remains open.

## 4. Cover, rock and the two solar bands

For each climate, the ratio of rainfall to Priestley–Taylor demand assigned each land cell to one of the
[six moisture classes](land_albedo.md). The demand uses the archived 2 m air temperature, surface pressure and
net radiation. I combined the class cover fractions and two-band plant reflectances with the mare boundaries
mapped by the Lunar Reconnaissance Orbiter Camera team (Nelson et al., 2014) and iron and titanium oxides from
Lunar Prospector. The rock fields use Terluna's soil-color interpolation, its titanium darkening and the
orientation of the original climate, at four pixels per degree with water excluded before averaging onto the
Gaussian grid. The T21 land mask agreed at all 2,048 cells with the source climate. Mapped mare covered 6.1%
of this model land. The actual geography constrains the parent rock. Soil development, wetness and future
vegetation are scenarios. The class values split at 0.70 µm and are applied to the model's split at 0.75 µm.

I sampled two 71.5-hour records per cell in each of twelve design years from 41 to 160, with the moisture
classes fixed from years 31–160. Each column used its own recorded mean positive solar cosine. The central
map assigned plant cover to 63.8% of the land. The short band supplied 61.0% of the two-band light reaching
land, compared with 67.1% at the start. This fraction excludes the separate broadband curvature correction.
Relative to 0.20 in both bands, the changes below are **global** absorbed solar flux at the top in W/m².

| Surface assumption | Warm start, years 1–2 | Later design climate |
|---|---:|---:|
| Central plants, highland soil throughout | +0.33 | −1.34 |
| Central plants and soil with local oxides | +0.54 | −1.05 |
| Same plants, darker exposed soil and the dark case's wetness | +1.66 | +0.93 |
| Darker exposed soil and darker plants | +2.19 | +1.57 |
| Central materials with 80% of the central plant cover | +0.41 | −1.19 |
| Brighter plants, thinner cover, lighter wetness assumptions and local oxides | −0.13 | −1.83 |
| Change just the short band of the central map, leave the long band at 0.20 | +2.21 | +1.90 |

In the later climate the two driest classes occupied 32.5% of land and reduced global absorption by
2.13 W/m² on the central map. Wet land alone returned 1.01 W/m² of that loss through greater absorption.
The long band's effect reversed the sign obtained from the short band alone. Holding the plant cover and
changing the exposed soil assumptions moved global absorption by **1.98 W/m²**. Reducing plant cover by a
fifth with the same materials moved it by −0.14 W/m². The optical properties of the exposed soils therefore
deserve particular attention. Applying the warm map to the later air gave −0.36 W/m². Reclassifying under
that climate lowered the result by another 0.69 W/m².

Across the twelve sampled years the central map gave −1.30 to −0.82 W/m², the dark case +1.34 to +1.69 W/m².
Using surface temperature for demand gave −0.98 W/m² for the central map. Replacing sampled weather with
period means and integrating over solar angle gave −0.97 W/m² at both eight and sixteen quadrature points,
although the mean columns overestimated the absolute ground absorption by 9 W/m². The sampled reference
columns gave 106.66 W/m² at the ground against 106.83 archived over land and 195.67 against 194.36 W/m²
absorbed at the top. The two-band perturbations hold the atmosphere fixed within each pair.

At 1.9 W/m²/K, the response magnitude used in the earlier land study on a warmer climate, the 1.98 W/m² soil
contrast would amount to 1.04 K and the dark to bright span of 3.40 W/m² to 1.79 K. The central estimate
against the current surface would be −0.55 K. These are conditional scales. In the [coupled runs](open_moon_budgets.md#3-ground-cover-under-full-light) the same
initial plants on darker soil averaged 2.03 K warmer than on the central soil in years 6–10. By years
31–40 the climates and plant cover had diverged and temperatures differed by 3.19 K. The four mapped
cases continued to adjust through the last decade.

## 5. Reproduction and limits

The driver at `266e247` followed the rules at `d276f71`. The original status, logs, runs and reductions are in
`agents/settled_climate` on the compute host. The local research store holds the calculations in
`agents/settled_climate_reading_20261211/follow`. Its `inventory.json` identifies the annual inputs, scripts,
calibrations, CM1 readings, rock sources and compiled model inputs by SHA-256. The committed numerical record
identifies that inventory and the result files. The annual profiles use the original clock study's regional
reader. Profiles and model-year means retain the original conventions for defect A10 (humidity) and C29
(clear-sky sampling). The solar and infrared cloud effects in section 3 use paired radiation calls on identical
profiles in place of subtracting differently sampled archive fields.

The offline driver calls the lab build's shortwave and longwave routines on batches of 512 columns. It
reconstructs the cloud water as in `rainmod.f90` lines 2292–2319, with 9.80665 m/s² for the diagnostic heights
and a scale of 0.1656234. It reads the archived gas, ice, curvature and longwave tables. A diagnostic copy
records downward short-band irradiance before the broadband curvature term. Humidity, cloud fraction and
temperature are averages over different parts of the output interval. Each replay approximates a column at
the output cadence. The model states, inputs, criteria and climate runs remain unchanged. The numerical checks
cover cloud-free identity under the factors, column ordering, the ground flux including curvature, the map
sums, the two angular quadratures and the 170 settling windows. The original analysis used the archived runs.
The subsequent [process study](open_moon_budgets.md) records the additional simulations.
