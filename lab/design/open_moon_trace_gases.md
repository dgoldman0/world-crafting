# Excess infrared heating from a fixed gas absorption table on the Open Moon

18 December 2026 · [Numerical record](../validation/open_moon_trace_gases.json) · [Methane and water vapour study](methane_water_vapour.md)

**The original absorption table overestimated heat retention by 2.84 W/m²
on average in the final 20 years of Terluna’s experiment.** The lab
compared the combined effect of methane and nitrous oxide on 320
weather profiles, reconstructing the clouds in each. At the same
temperatures, pressures and humidities, recalculating absorption for
each profile would reduce the mean global heat gain from **3.75 to
0.91 W/m²**. The eventual surface temperature depends on how the
climate responds to that change in the energy balance.

## How much of the excess persists under clouds

For the clear global mean atmosphere of year 129, the original table
overestimated the combined effect of the two gases by 4.27 W/m² relative
to a detailed spectral calculation. Repeating that comparison in local
weather over years 110–129 gave 3.49 W/m² with the clouds
removed and 2.92 W/m² with the clouds reconstructed. Both the averaging
period and the distribution of weather differ from the year 129 check.
Comparing the two skies on the same 320 profiles isolates the effect
of including clouds.

| Mean effect in W/m² | Top, clear | Top, clouds | Surface, clear | Surface, clouds |
|---|---:|---:|---:|---:|
| Year 29 table | 14.43 | 12.70 | 2.89 | 2.56 |
| Recalculated absorption, same cloud treatment | 10.98 | 9.86 | 1.03 | 0.95 |
| Detailed spectral calculation | 10.94 | 9.78 | 1.04 | 0.96 |
| Table minus recalculated absorption | 3.45 | 2.84 | 1.86 | 1.61 |
| Table minus detailed calculation | 3.49 | 2.92 | 1.85 | 1.59 |

A positive value at the top means less infrared escaping to space.
At the surface it means more downward infrared. The change in the
Moon’s energy balance depends only on the flux at the top. To isolate
the table approximation, the primary comparison retains the original
cloud and emission treatment and recalculates the gas absorption.
Reconstructing the clouds reduced the estimated excess from 3.45 to
2.84 W/m². Across the 320 profiles the excess ranged from 0.45 to
5.72 W/m², with an approximate 95% sampling interval of 2.75–2.92 W/m²
for the mean.

![Paired differences between the original table and recalculated gas absorption with clouds removed and with reconstructed clouds.](../validation/open_moon_trace_gases.svg)

In the 60 profiles where clouds transmitted less than half
the infrared along a path through the full atmosphere, the table
overestimated retention by 2.16 W/m² with clouds and 4.09 W/m²
with the clouds removed. The corresponding excess in the 56 profiles
free of suspended cloud water was 3.20 W/m².

With clouds reconstructed, the excess averaged
2.45 W/m² in the drier half of each year's sample and
3.22 W/m² in the moister half. The two groups also differ in
temperature, pressure and cloud properties. The [separate tests on
lab profiles](open_moon_vapour.md) vary humidity at fixed temperatures
and clouds to isolate the effect of water vapour.

## What the energy difference means

Terluna’s [annual energy record](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/energy_history.json)
gives a mean global heat gain of 3.75 W/m² in years 110–129.
With the original cloud treatment, the estimated excess amounts to
76% of that gain. Subtracting the paired excess leaves 0.91 W/m²
with a 95% sampling interval of 0.82–0.99 W/m². The detailed calculation
leaves 0.83 W/m². These estimates keep absorbed sunlight, cloud properties,
water vapour, temperatures and ocean circulation unchanged.

The two gases were introduced together. The oceans were already gaining
heat before either gas affected radiation. Separating the warming due to
methane, water vapour and ocean adjustment requires
[paired climate integrations](methane_water_vapour.md#test-amplification-in-a-changing-climate)
with the absorption updated as the atmosphere changes. Because the
table error varies with the weather, its share of the heat gain in
the final 20 years cannot be applied to the 11.11 K of surface warming
over the century.

In the original run the seas gained 8.10 W/m² of water area in the
final 20 years. Water below 243 m absorbed 5.74 W/m² of water area,
or 71% of the total. Its mean temperature rose from 288.20 K to 289.27 K.
The ocean figures use water area, while the global heat gain uses the
whole lunar surface. The [settlement criteria](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/methods.md#acceptance)
require heat storage in the sea as a whole and in deep water separately
to fall within 1 W/m² of zero. Changing the instantaneous infrared
calculation leaves the measured storage history unchanged.

In the [five-year lab continuations](open_moon_deep_trial.md) from
the end of year 129, the absorption calculation followed the changing
weather in both runs. With the original ocean, global heat gain averaged
2.39 W/m². With the deep water initially 1 K warmer on average it was
2.70 W/m². The two values describe years 130–134, while the estimate
of 0.91 W/m² applies to the fixed weather of years 110–129.

Over [years 130–149 with the original ocean](open_moon_control_window.md),
the mean global gain was 2.13 W/m² as the atmosphere and ocean evolved.
Applying the original table and the local calculation to the same
19,200 sampled columns from this control gave a mean excess of
3.30 W/m² for the table.

## Comparing the same weather

The source is [Terluna’s full-sunlight experiment](https://github.com/dgoldman0/Terluna/tree/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock).
Global mean surface temperature rose from 284.52 K in coupled year 29
to 295.62 K in year 129. Starting in year 30 the model calculated the additional
infrared absorption from methane and nitrous oxide together. The rest of
its infrared calculation continued to respond to humidity. For the two
added gases, the model used local temperatures and clouds but calculated
the overlap of absorption bands from the mean atmosphere of year 29.

The lab compared the heating from these two gases in the weather of
years 110–129. Each method measures their combined effect relative
to air free of both gases at the same temperature, humidity and
pressure. The calculations use 400 parts per million of carbon dioxide
and 0.10 parts per million of nitrous oxide in dry air, together with
the methane concentration at the beginning of each simulated year.
The additional infrared calculation uses a black surface and excludes
solar absorption by the two gases.

### Weather sample and weights

The model saved 1,320 intervals of 6.5 hours per year on
a grid of 32 latitudes and 64 longitudes. The 20 years contain 54,067,200
local profiles. The sampling probability for each location is proportional
to its area. All intervals have equal duration.

Within each year, splitting the profiles at the area-weighted median
column vapour mass separates drier from moister air. A second split
within each half uses the area-weighted median column mass of suspended
liquid and ice. Four independent draws with replacement from each group yielded
320 distinct observations, including 56 with zero suspended cloud water.
The weight of each draw equals one quarter of its group's share of
that year, divided by 20.

Each comparison uses the 15 temperatures, pressures, specific humidities,
cloud fractions and concentrations of suspended liquid and ice averaged
over the same 6.5 hours. The surface temperature is available every
71.5 hours. Linear interpolation supplies its value at each selected
midpoint, with the nearest value beyond the first and last midpoints.
The streams also record the heating that the model calculated at each
half-hour step, averaged over the 13 steps. Those recorded means permit
an independent check on the reconstruction.

### How clouds and gas absorption were combined

The [original infrared routine](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/water.inc)
computes the reduction in outgoing infrared at the top and the increase
in downward infrared at the ground. Along a path across several model
layers, the routine multiplies the transmissions of their clouds. The
lab reconstructs this transmission by dividing the grid mean condensate
concentration by fractional cover in cloudy air, converting it to water
mass per area using air density and pressure thickness, and applying the
[cloud optical properties](open_moon_vapour.md#which-nights-and-clouds-the-calculation-represents).
The frozen mass fraction comes from the saved ice and liquid concentrations.
For a layer free of condensate, transmission is one.

Three calculations use these profiles.

1. **Original table.** For each of the paths to a boundary, interpolate
   the saved table in source temperature, take the difference between
   neighbouring sources and multiply by the cloud transmission along
   that path. The annual tables match interpolation at the methane
   concentration used by the run.
2. **Recalculated paths.** Retain the same emitting layers and cloud
   transmissions. Recompute optical depths from the local pressure,
   temperature and humidity using the lab's
   [spectral absorption](../../python/atmosphere/radiative_convective/optics.py)
   and [trace gas routines](../../python/atmosphere/radiative_convective/reduced_gases.py).
   Integrate each path at the local source temperatures. The difference
   from the table also includes the effect of interpolating in source
   temperature and methane concentration.
3. **Detailed calculation.** Use the same new optical depths and
   [integrate the fluxes](../../python/atmosphere/radiative_convective/longwave.py)
   first with both gases absent and then with both present. The source
   varies linearly with optical depth within each sublayer. Each cloud
   has an effective vertical optical depth equal to minus the logarithm
   of its transmission divided by 1.66. Dividing this depth among
   sublayers in proportion to their pressure thickness gives the four
   rays different cloud transmissions.
   The difference between methods 2 and 3 therefore includes changes in
   both source temperatures within layers and the treatment of clouds.

The spectral calculation covers 1–3,000 cm⁻¹ at 0.02 cm⁻¹ spacing with
four ray angles. The [vertical reconstruction](../../python/climate/gcm/longwave_reference.py)
uses 64 sublayers up to 1 Pa and conserves the vapour mass of each
represented layer. The pressure grid and water mass follow the saved
weather. The conversion of cloud mass uses the climate run's gravity
of 1.624211 m/s², while the spectral reference uses 1.624219 m/s².

### Uncertainty in the estimate

The primary estimate is the mean of the original table minus the
recalculated paths, paired within profiles. For each group the variance
of its four differences is divided by four and multiplied by the square
of its population weight. The square root of the sum over all 80 groups
gives the sampling standard error. The approximate 95% intervals extend
1.96 standard errors on either side of the estimate. They describe
sampling from these 20 years alone. Time averaging, reconstructed cloud
properties and radiation physics contribute separate uncertainties.

## Verification and sensitivity

The 160 atmospheric streams passed their digest checks after lossless
decompression. The area-weighted mean heating from those streams matched
the [annual gas increments](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/energy_history.json)
at the top for all 20 years.
The full record averaged 12.60 W/m² of retained
infrared from the two gases, while the selected locations and times
averaged 12.73 W/m². Reconstructing the original table
calculation on these same profiles gave 12.70 W/m². Its root
mean square difference from the stored values was
0.10 W/m². Using the recorded values
directly in the paired subtraction gives a residual heat gain of
0.88 W/m². Comparing both methods on the same
sample avoids treating the difference in sampling as a radiation error.

The [two clear annual controls](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/clear_columns.json)
use spectral spacing of 0.01 cm⁻¹. The lab interpolates air temperature
below the lowest model centre to the ground. The controls use the lowest
measured air temperature at the intervening level and the original rounded
centre pressures. Applying the lab convention to the first control
changed the surface gas increment by 0.00032 W/m². Matching the source
convention reproduced the original results at both boundaries in years
29 and 129 within 1 × 10⁻⁸ W/m².

Each entry below is the largest absolute change in estimated excess at
the top with reconstructed clouds. Each resolution check used the same 16
profiles drawn from years 110–128. The final row uses the first 12
profiles from years 110–112.

| Check | Recalculated paths, W/m² | Detailed calculation, W/m² |
|---|---:|---:|
| Spectral spacing from 0.02 to 0.01 cm⁻¹ | 0.00241 | 0.00243 |
| From 64 to 122 sublayers | 0.00242 | 0.0248 |
| From four to eight ray angles | 0.000878 | 0.00719 |
| Near-surface temperature and pressure convention | 0.00000974 | 0.000308 |

Replacing the interpolated surface temperature by its 71.5-hour mean
changed the primary estimate by −0.001 W/m². Adding the lowest air
layer's 6.5-hour temperature anomaly to that mean changed the estimate
by +0.001 W/m² relative to interpolation. Halving each cloud
optical depth gave 3.07 W/m² of excess heating at the top,
while doubling it gave 2.55 W/m². Applying those two estimates
to the same heat budget leaves 0.68 and 1.19 W/m²
respectively, on either side of the study's global energy tolerance
of 1 W/m². These imposed cloud changes test sensitivity to the
reconstruction. They have no assigned probabilities.

## Records

The [numerical record](../validation/open_moon_trace_gases.json) identifies
the lab and comparison revisions, input digests, sampling weights, paired
results, resolution checks and ocean heat storage. The lab archive on
both research drives is `agents/trace_cloud_20261218_G6tSbuQ3`.
The laptop copy includes the data reductions, independent checks and
`REPLAY.md`. The original climate experiment and compressed atmospheric
streams remain in Terluna’s separate archive on GEEKOM.
