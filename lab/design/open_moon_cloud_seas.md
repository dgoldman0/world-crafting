# Cloud water and the first two years of ocean circulation on the Open Moon

13 December 2026 · [Full-light climate](settled_climate.md) · [Numerical record](../validation/open_moon_cloud_seas.json)

In the second year at full light, replacing the reference cloud water profile with an
estimate based on rising air warmed the global surface by **1.03 K** both with currents
and in isolated water columns. With this estimate the surface
averaged **282.92 K with currents** and **285.16 K in isolation**. The difference of
**2.24 K** was the same to two decimal places with either cloud treatment.

The change over time was smaller. From a common year-60 mean of **284.03 K**, the climate
with the new estimate cooled by **1.11 K** with currents while it warmed by **1.13 K** in
isolation. The circulating ocean was still gaining heat at depth, and the temperature
difference between the two ocean modes continued to grow during year 62.

## Global temperature over time and between ocean modes

| Year | Cloud water | Isolated columns, K | Currents, K | Effect of currents, K |
|---|---|---:|---:|---:|
| 61 | Reference | 284.321 | 283.268 | −1.053 |
| 61 | Ascent estimate | 284.804 | 283.752 | −1.052 |
| 62 | Reference | 284.129 | 281.889 | −2.240 |
| 62 | Ascent estimate | 285.159 | 282.919 | −2.240 |

Each row compares two simulations of the same basins from identical starting temperatures.
Both include vertical mixing. With currents, water can also move horizontally within each
basin. In year 62 with the ascent estimate, the surface with currents was
1.91 K cooler on the first model day and 2.50 K cooler on the last. Currents cooled the global mean
on each of the 24 paired days under each cloud treatment. Consecutive days sample one
weather history per case.

The two treatments gave nearly the same annual cooling even though their daily results
differed. In year 62, switching to the ascent estimate shifted the daily effect of currents
by amounts ranging from −0.093 to +0.169 K. Those shifts largely cancelled in the annual mean.
The last column below subtracts the response in isolation from the response with
currents. Differences use unrounded values.

| Ascent estimate minus reference in year 62 | Isolated columns | Currents | Difference in response |
|---|---:|---:|---:|
| Global surface, K | +1.0302 | +1.0299 | −0.0003 |
| Absorbed sunlight, W/m² | +0.21 | −0.22 | −0.42 |
| Outgoing infrared, W/m² | −2.03 | −3.67 | −1.64 |
| Net radiation at the top, W/m² | +2.24 | +3.46 | +1.22 |
| Full-depth heat storage, W/m² of water | +3.95 | +5.88 | +1.93 |

With currents, the ascent estimate reduced infrared loss to space by 3.67 W/m² while
absorbed sunlight fell by 0.22 W/m². Net radiation at the top of the atmosphere consequently
rose from +5.80 to +9.25 W/m². Over isolated columns it rose from −0.03 to +2.21 W/m².
The unequal gains and the different rates of ocean heat storage leave room for the
temperature responses to diverge as the seas adjust. Radiation is averaged over the
whole world and ocean storage over water alone, 38.4% of the surface.

## Where the cooling occurred

With the ascent estimate, currents cooled land by 2.01 K and water by 2.61 K.
Because land covers 61.6% of the surface, its cooling accounted for **1.24 K** of the
global difference and water for **1.00 K**. These contributions describe where the
surface cooled. The exchange of heat and moisture between land and sea through the
atmosphere couples their responses.

| Effect of currents in year 62, K | Reference | Ascent estimate |
|---|---:|---:|
| Land | −2.02 | −2.01 |
| Water and ice | −2.59 | −2.61 |
| Near-side Sea | −3.52 | −3.66 |
| South Pole–Aitken | −2.60 | −2.65 |
| Mean of local daily highs on land | −1.19 | −1.28 |
| Mean of local daily lows on land | −2.68 | −2.62 |
| Mean of local daily highs over water | −3.54 | −3.48 |
| Mean of local daily lows over water | −2.04 | −2.08 |

Over water, the local highs fell more than the lows, narrowing the daily range. On land
the lows fell more, widening the range. The two treatments agreed on the direction of
the annual temperature change due to currents over 98.0% of land and 99.0% of water.
Within those regions the size of the effect varied. For example, the ascent estimate
strengthened the cooling of the Near-side Sea by 0.14 K.

## Mixing and surface heat exchange

Under both cloud treatments, circulation nearly doubled the daytime mixed depth.
The same amount of daytime heating would then warm a larger mass of water, reducing
the rise in surface temperature. The amount of heat also changed in these runs.
The [mixed depth calculation](open_moon_deep_water.md#day-and-night-mixing-and-rain)
uses a density increase of 0.03 kg/m³ from the surface. Heat rates below use total water
area and a positive sign for heat gain.

| Year 62 | Reference, isolated | Reference, currents | Ascent, isolated | Ascent, currents |
|---|---:|---:|---:|---:|
| Heat supplied to liquid, W/m² | 0.71 | 23.65 | 4.66 | 29.53 |
| Storage through 243 m, W/m² | 0.03 | −8.57 | 3.98 | −0.67 |
| Storage below 243 m, W/m² | 0.69 | 32.22 | 0.69 | 30.21 |
| Full-depth storage, W/m² | 0.71 | 23.65 | 4.66 | 29.54 |
| Daytime mixed depth, m | 22.3 | 43.1 | 18.9 | 36.7 |
| Nighttime mixed depth, m | 46.6 | 77.7 | 38.6 | 65.9 |
| Local range over water, K | 4.33 | 2.83 | 4.50 | 3.10 |

With the ascent estimate, currents increased the heat supplied to liquid water by
24.87 W/m². Over water and ice, the reduction in evaporative heat loss contributed
14.52 W/m² and additional absorbed sunlight contributed 9.03 W/m². Sensible heat loss
declined by 3.49 W/m² while net infrared loss rose by 2.19 W/m². The ice calculation
accounts for the small difference between atmospheric exchange and the heat supplied to
liquid water. Full-depth storage also includes heat exchanged with water mass and the
correction for freezing.

The largest change in storage between cloud treatments occurred above 243 m. In the
circulating ocean those layers lost 8.57 W/m² with reference clouds but only 0.67 W/m²
with the ascent estimate. Meanwhile deeper layers gained 32.22 and 30.21 W/m² respectively.
Thus the warmer surface under the ascent estimate coincided with a **7.90 W/m² reduction
in upper-ocean heat loss** while deep uptake remained substantial.

In the northern basin of Rozhdestvenskiy, [freshwater ice](open_moon_freshwater_ice.md)
persisted in the same eight of eleven cells at every observation in year 62 with currents.
The ascent estimate reduced the year-end basin mean from 1.005 m to 0.777 m. With isolated
columns, every cell cleared at some point under both cloud treatments.

## Ground temperature, snow and precipitation

With the ascent estimate and currents, the mean fraction of land below 273.15 K was
21.44% for the ground and 0.29% for the lowest air layer. Each fraction measures the
area below the threshold in a 71.5-hour mean, averaged over the year. The lowest air
layer follows a pressure surface whose height varies above the ground. The model
therefore leaves frost frequency at a height of 2 m unresolved.

| Year 62 | Reference, isolated | Reference, currents | Ascent, isolated | Ascent, currents |
|---|---:|---:|---:|---:|
| Local range on land, K | 16.92 | 18.40 | 16.64 | 17.98 |
| Land with snow, % | 4.35 | 12.07 | 2.20 | 8.31 |
| Land with at least 1 mm of snow water, % | 0.53 | 2.62 | 0.26 | 1.59 |
| Ground below 273.15 K, % | 13.77 | 29.17 | 6.86 | 21.44 |
| Lowest air over land below 273.15 K, % | 0.10 | 2.12 | 0.00 | 0.29 |
| Water vapour above land, kg/m² | 62.04 | 49.55 | 68.27 | 56.06 |
| Evaporation over water, mm/day | 2.189 | 1.756 | 2.211 | 1.709 |
| Precipitation over land, mm/day | 1.771 | 1.471 | 1.756 | 1.495 |
| Land precipitation less evaporation, mm/day | 0.339 | 0.219 | 0.334 | 0.225 |

The mean land area with any snow increased from 2.20% to 8.31% when currents were included
with the ascent estimate. Requiring a snow water equivalent of at least 1 mm reduced those
fractions to 0.26% and 1.59%. Radiation, snow and weather evolved together, leaving the
individual contribution of snow reflectance to the temperature change open.

With either cloud treatment, currents reduced evaporation over water. As the sea
supplied less moisture, the air above land contained about 12 kg/m² less water
vapour and precipitation over land declined. The two treatments agreed on the sign of the local precipitation response over only 70.5% of land.
The change between treatments in the circulation effect on land precipitation averaged
+0.039 mm/day, while its absolute value averaged 0.505 mm/day across cells. A drainage
calculation therefore needs a separate check on the regional precipitation field.

The [regional air temperature comparison](open_moon_regional_warmth.md) uses the
nominal 2 m diagnostic derived from the lowest layer at surface pressure. In year 62
with currents, the ascent estimate raised this air temperature over land by 1.10 K,
while the highest annual land air mean rose from 284.96 K to 286.09 K. The warmest
water surface averaged 292.77 K in the ascent case, with air above it at 285.91 K.

## How the comparison was made

The global surface averaged **284.032 K during year 60** in the 50 m slab calculation with
revised cloud phase and particle size. Its end-of-year atmosphere and surface state supplied
the common restart. Both ocean modes began with the [warmer deep profile](open_moon_deep_water.md),
including a volume mean of 280.18 K below 243 m in the Near-side Sea. South Pole–Aitken began
at practical salinity 35. The other basins retained the freshwater approximation of the
[earlier sea comparison](open_moon_seas.md#where-the-salt-is).

In the reference treatment, radiation uses the original vertical profile of cloud water.
The second treatment estimates that water from local ascent. Both use the same rules for
cloud phase and particle size. The [cloud column tests](open_moon_columns.md#choice-of-a-working-comparison)
favoured the reference for the net radiative effect over cool water, even though the ascent
estimate improved individual spectral bands. The ascent estimate remains a sensitivity test.

In the coupled simulations, the atmospheric model ExoPlaSim exchanges fluxes with
the ocean model MITgcm. Currents transport heat, water and salt between cells. The resulting
shear can change vertical mixing. In isolation the water budget balances each column, while
with currents it balances each connected basin. The measured effect of currents includes
these changes and the ensuing adjustments of air, clouds and ice.

At full light the incident flux parameter was 1,236.12 W/m². Carbon dioxide remained at
400 ppm, both cloud ice multipliers at one and bare land reflectance at 0.20. The atmosphere
and sea each used 15 levels with 64 × 32 surface cells for the exchange of heat, water
and momentum every 1,800 s. Each model year comprised twelve days of 715 hours. Each local high and low
is the maximum or minimum of ten 71.5-hour mean surface temperatures within one such day,
averaged over days and area. Precipitation and evaporation use 24-hour days.

## Adjustment beyond two years

Only the [earlier all-freshwater pair](open_moon_seas.md#the-cold-start-in-the-deeper-layers)
has a longer matched record. It used the original cold profile, the reference cloud treatment
and an earlier ocean executable. Across the 18 common years, the largest global temperature
difference occurred in year six.

| Year after coupling | Isolated columns, K | Currents, K | Effect of currents, K | Deep gain with currents, W/m² |
|---|---:|---:|---:|---:|
| 2 | 284.13 | 281.69 | −2.44 | 41.17 |
| 6 | 283.86 | 280.63 | −3.24 | 23.18 |
| 18 | 283.88 | 281.72 | −2.16 | 12.50 |

Between years six and eighteen the circulating surface warmed by 1.10 K while the isolated
surface changed by only 0.02 K. The deep ocean continued to gain heat. This earlier pair
illustrates how the contrast can narrow during adjustment. Its salinity and deep temperatures
differ from those in the new comparison, so the timing and size of that recovery remain
unknown for a saline South Pole–Aitken Sea.

The [long 50 m slab calculations](open_moon_columns.md#climate-with-an-adjusting-sea)
averaged **284.06 K** with reference cloud water and **285.86 K** with the ascent estimate
over years 31–160. Both evolved from the same year-10 restart. Applying the two-year
circulation difference to either long mean would assume that the effect persisted as
the ocean gained heat. The paired years measure only the early response.

## Numerical checks and records

The new runs reused the atmospheric and ocean executables from the warmer deep comparison.
In each ocean mode the atmospheric input files, including the restart, matched the reference
apart from one byte in the [cloud water table](../validation/open_moon_cloud_column.dat).
That byte selects the treatment. The coefficients and all ocean inputs matched exactly.
The diagnostics confirmed the selected treatment on all eight atmospheric processes and
the restart checks linked each second year to its own atmosphere, ocean and turbulence state.

Across the eight case-years, the maximum absolute annual basin heat residual was
0.00111 W/m² or less. The largest absolute interval water residual averaged over water
was below 1.4 × 10⁻¹⁹ m/s, and the relative salt inventory error stayed below 3.0 × 10⁻¹².
The coldest sampled liquid surface in South Pole–Aitken was 277.21 K across all four
cases and 277.35 K in the two new runs. The model checks each exchange for salt water
at or below 273.15 K or for ice on that water. Neither condition occurred. Conditions
that permit saline ice require a local freezing point and salt accounting during freezing
and melt.

The [numerical record](../validation/open_moon_cloud_seas.json) uses kelvin throughout. It
records the sources, both years of each case, daily contrasts, regional means, annual budget
checks and the separate freshwater series. The reduced archives on the research drive are
`agents/near_sea_20261213_ShFLWBjU` for the reference and `agents/cloud_seas_20261213_91xRDxyk`
for the ascent estimate. In the latter, `study.md` specifies the comparison, `coupled.py`
prepares and runs the pair, `measure_cloud.py` reads the coupled fields, `evaluate.py` forms
the contrasts and `tables.py` generates the tables. The compute machine retains the raw fields.
