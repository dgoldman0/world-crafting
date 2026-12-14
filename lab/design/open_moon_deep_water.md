# Initial deep temperature and surface heat exchange on the Open Moon

13 December 2026 · [Original sea comparison](open_moon_seas.md) · [Numerical record](../validation/open_moon_deep_water.json)

Raising the initial mean temperature below 243 m in the large Near-side Sea by **2.14 K**
reduced the second year's global cooling due to circulation by **0.04 K**. With the original
deep profile, the global surface was 2.28 K cooler with currents than in isolated columns.
With the warmer profile it was 2.24 K cooler. In the Near-side Sea itself, the corresponding
surface cooling fell from 3.89 to 3.52 K. All four runs began with identical surface temperatures.

The initial profile had a larger influence on the heat budget at depth. With currents, deep
heat uptake in the Near-side Sea fell from **57.58 to 46.29 W/m²** of basin area. Part of the
difference came from the water above 243 m, which lost less heat. The initial surface response
therefore persisted even as the redistribution of heat within the basin changed substantially.
Both circulating oceans were still warming at depth, leaving their eventual surface temperatures open.

## One change below 243 m

The [original comparison](open_moon_seas.md) began with cold deep water. The large near-side basin
accounted for 64.3% of the heat gained below 243 m in the second year with currents. Since the same
basin occupies 40.7% of the water area, changing its profile alone gives a direct test of how much
the initial deep temperature matters for the response to circulation.

In each near-side column extending below 243 m, every active layer below that interface began
halfway between its original temperature and the temperature of the layer centred at 198 m.
This halved the temperature contrast with the overlying layer while preserving the vertical
density ordering. Across 506 layer cells in 208 columns the volume mean rose from **278.03 to
280.18 K**, close to the 280.14 K reached after two years with currents in the original comparison.
The initial heat increment averaged 3.688 GJ/m² of the near-side basin. Each subsequent heat
budget starts from its own initial inventory.

The new pair used that profile in both ocean modes. All four cases shared the original temperature
field from the surface to 243 m, the full profiles of the other basins, the seafloor and the
salinity field. South Pole–Aitken began at practical salinity 35 and the other basins at zero.
The atmosphere resumed from year 60 of the [cloud phase and particle size run](open_moon_columns.md)
at full shield light (1,236.12 W/m²), with 400 ppm carbon dioxide, unit cloud ice multipliers,
the original cloud water amount and bare land reflectance 0.20. The coupled models, ExoPlaSim
and MITgcm, exchanged heat, water and momentum every 1,800 s.

The isolated columns mix vertically while each column retains its water volume. With open
connections, water can flow between columns in each basin, currents contribute to vertical
mixing through shear, and the water budget constrains the volume of each basin as a whole.
The circulation effect for each start is the result with currents minus the result with isolated
columns. Comparing those two differences cancels the part of the response to the warmer start
shared by both ocean modes. The perturbation changes heat content and stratification together,
so their individual effects remain unresolved.

## Cooling during the first two years

The global surface includes land, open water and ice. Each pair is identified by the mean
temperature below 243 m in the near-side basin at the beginning of year 61. Differences use the unrounded
results, with a negative value indicating cooling.

| Model year | Near-side deep start | Isolated columns | Currents | Effect of currents |
|---|---|---:|---:|---:|
| 61 | 278.03 K | 284.334 K | 283.265 K | −1.069 K |
| 61 | 280.18 K | 284.321 K | 283.268 K | −1.053 K |
| 62 | 278.03 K | 284.091 K | 281.812 K | −2.279 K |
| 62 | 280.18 K | 284.129 K | 281.889 K | −2.240 K |

In year 62 the warmer start raised the global mean by 0.077 K with currents and 0.038 K in
isolation. These shifts offset one another in the paired comparison, leaving a 0.040 K change.
In both pairs the cooling due to currents more than doubled between the first and second years.
This continuing adjustment limits how far the comparison can constrain a settled climate.

## How the sea gained heat while its surface cooled

Across all water, the warmer circulating ocean gained 23.65 W/m² in year 62. Water below
243 m gained 32.22 W/m² as the upper 243 m lost 8.57 W/m². In the original circulating case
the corresponding upper layers had lost 10.81 W/m². Each storage rate measures the change in
heat content over the year, with depth boundaries defined at rest and layer volumes allowed
to vary. The tables round each quantity independently.

| Year 62, W/m² of water | Original, isolated | Original, currents | Warmer, isolated | Warmer, currents |
|---|---:|---:|---:|---:|
| Net heating supplied to liquid | 0.65 | 25.63 | 0.71 | 23.65 |
| Storage from surface to 63 m | −2.18 | −7.60 | −2.12 | −6.80 |
| Storage from 63 to 243 m | 1.99 | −3.21 | 2.15 | −1.77 |
| Storage below 243 m | 0.85 | 36.44 | 0.69 | 32.22 |
| Full-depth storage | 0.65 | 25.63 | 0.71 | 23.65 |

Comparing currents with isolated columns, the additional deep heat gain fell from 35.59 to
31.54 W/m² between the two starts. The change was split almost equally between reduced
cooling of the upper 243 m and a smaller increase in heat storage over the full depth.

Within the Near-side Sea, the warmer initial profile reduced full-depth uptake from 48.39 to
43.13 W/m² of basin area. Meanwhile heat loss from its upper 243 m fell from 9.19 to
3.16 W/m². Together those two changes account for the reduction in the deep gain.
Even with the warmer start, that basin accounted for 58.5% of the deep gain across all water,
and its deep mean rose from 280.98 to 281.81 K during year 62.

### Exchange with the atmosphere

Circulation reduced evaporation over water by 0.46 mm/day with the original profile and
0.43 mm/day with the warmer one. The accompanying decrease in latent heat loss was the largest
contribution to the increased net heating at the surface. Water and ice also absorbed more
sunlight and lost less sensible heat to the air, while infrared losses increased. These are
changes in the components of a coupled energy budget. Isolating the response to cloud or
surface temperature alone would require holding the other fields fixed.

| Effect of currents in year 62, W/m² of water | Original start | Warmer start | Change in effect |
|---|---:|---:|---:|
| Net sunlight | +10.64 | +9.98 | −0.66 |
| Net infrared | −2.89 | −2.67 | +0.22 |
| Sensible heat | +3.75 | +3.05 | −0.70 |
| Latent heat | +13.45 | +12.55 | −0.90 |
| Total at the air interface | +24.95 | +22.91 | −2.04 |
| Net heating supplied to liquid | +24.98 | +22.94 | −2.04 |

Positive values indicate more energy directed downwards, including a reduction in an upward
loss. The first four rows describe the atmosphere over water and ice. The last row measures
heat supplied to liquid water after the ice calculation, including penetrating sunlight.
Heat transported with water and the freezing correction also contribute to full-depth storage.
The mean of the absolute local heat transfers inferred from the annual column budgets remained
large with currents, 29.18 and 27.33 W/m² for the original and warmer starts respectively,
although those transfers nearly cancelled within each basin.

## Day and night, mixing and rain

At both starting temperatures, currents deepened the mixed layer while narrowing the local
temperature range over water, whereas the range over land widened. The local range is the
difference between the highest and lowest of ten 71.5-hour means in a model day. The table
reports area means over twelve such days. Precipitation and evaporation use 24-hour days.

| Year 62 | Original, isolated | Original, currents | Warmer, isolated | Warmer, currents |
|---|---:|---:|---:|---:|
| Near-side surface, K | 290.97 | 287.09 | 291.00 | 287.48 |
| Local range in the near-side basin, K | 4.56 | 2.50 | 4.62 | 2.37 |
| Local range over all water, K | 4.31 | 2.88 | 4.33 | 2.83 |
| Local range on land, K | 16.83 | 18.53 | 16.92 | 18.40 |
| Mixed depth by day, m | 22.0 | 42.1 | 22.3 | 43.1 |
| Mixed depth by night, m | 46.0 | 75.5 | 46.6 | 77.7 |
| Evaporation from water, mm/day | 2.186 | 1.721 | 2.189 | 1.756 |
| Global precipitation, mm/day | 1.734 | 1.430 | 1.725 | 1.459 |
| Land precipitation, mm/day | 1.804 | 1.440 | 1.771 | 1.471 |

The mixed layer extends to the first interface where density exceeds its surface value by
0.03 kg/m³, or to the bed if the column remains well mixed. At the higher threshold of
0.10 kg/m³ the layers were deeper and the ordering persisted. With the warmer start,
nighttime mixing reached a mean depth of 68 m in isolated columns and 115 m with currents
at this threshold. The deepening and the reduced temperature range are consistent with
heat being distributed through more water each day.

For each initial profile, currents narrowed the water temperature range, increased the
net heat supplied to liquid water and reduced land precipitation on each of the 24 paired
model days. These days follow one another along a single trajectory per case. They measure
persistence during adjustment and give little information about variation among independent starts.

In year 62, the two starts agreed on the direction of the change due to currents over 97.2%
of water area for net heating and 94.2% for the local temperature range. For precipitation
over land the direction agreed over 70.7% of the area.
Changing the deep profile altered the circulation effect on mean land precipitation by
0.064 mm/day, whereas averaging the magnitude of that change cell by cell gave 0.519 mm/day.
The annual rainfall field therefore needs its own stability check before use in drainage studies.

## Implications for the lab

Even with vertical mixing in the isolated columns, the addition of currents nearly doubled
the daytime mixed depth and reduced the local temperature range over water by about a third.
For a slowly rotating world, those two quantities, the partition of surface heating and the
rainfall response over land give separate tests of a simplified ocean. An annual global
mean alone leaves each of these responses unresolved. Repeating the comparison with a
second profile tests its sensitivity to the assumed initial heat inventory.

The comparison uses a 64 × 32 atmospheric grid with 15 levels and a 15-layer ocean.
The numerical differences apply to this resolution, geometry, cloud treatment and two
early years. Both starts left the upper 243 m and the deep southern sea unchanged
at initialization. Sensitivity to those choices, to unresolved mixing and to longer
adjustment remains open. The [circulation model](open_moon_seas.md#where-the-salt-is)
also omits tides, mobile ice and the effect of surface currents on the relative wind.

The [paired change in cloud water](open_moon_cloud_seas.md) tested this comparison from
the warmer deep profile. In year 62, estimating cloud water from ascent warmed both ocean
modes by 1.03 K, while the upper 243 m in the circulating ocean lost 7.90 W/m² less heat.
This difference in storage makes the time evolution of the heat budget a useful check
alongside the annual surface temperature.

## Numerical checks and records

The new pair reused the two original executables and the same year-60 atmospheric restart.
The input files matched each corresponding reference case before the change in the deep
profile. An independent calculation from the four initial ocean records recovered the extra
initial heat in both modes and verified identical upper temperatures and water volumes.
Across the eight archived model years, the greatest absolute annual heat residual for
a basin was below 0.001 W/m². The maximum absolute interval water residual averaged across
water was below 9 × 10⁻²⁰ m/s, and the relative salt inventory error stayed below
4.1 × 10⁻¹². The southern sea remained above the freshwater freezing limit throughout the test.

The [numerical supplement](../validation/open_moon_deep_water.json) identifies the input
and output hashes, records the four annual series, and reports differences between modes,
their changes between profiles, paired days and spatial agreement. The archived control
is `agents/seas_20261213_ZrEZyxH9`. In `agents/near_sea_20261213_ShFLWBjU`, `near_profile.py`
constructs the perturbation, `initial.py` checks the initial heat inventory and `measure.py`
reads the exchanges and atmospheric fields. The research-drive copy includes the reduced
fields, `assemble.py` for the comparison and `verify.py` for the checks. The original model
outputs remain on the compute machine.
