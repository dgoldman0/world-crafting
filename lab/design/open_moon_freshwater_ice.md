# Freshwater ice at full light on the Open Moon

13 December 2026 · [Basin geometry and circulation](open_moon_seas.md) · [Numerical record](../validation/open_moon_freshwater_ice.json)

**Ice survived repeated melt periods in the small northern basin of Rozhdestvenskiy.**
With currents, the same eight of its eleven cells retained ice through the second model
year in both [recent cloud treatments](open_moon_cloud_seas.md). In the earlier run with
currents and fresh water everywhere, those eight cells retained at least 0.42 m at every
observation from year 2 through year 20. The Near-side Sea and South Pole–Aitken remained ice-free
in the saved records of all six runs at full light (1,236.12 W/m²).

## Where the ice persisted with seawater in the south

Years count from the end of year 60 in the full-light atmosphere calculation. The recent
runs began with seawater in South Pole–Aitken at practical salinity 35 and a
[warmer deep profile](open_moon_deep_water.md) in the Near-side Sea. Elsewhere the
model approximated the fresh basins with pure water freezing at 273.15 K. In each pair
the water either circulated within each basin or mixed vertically in isolated columns.
The two estimates of cloud water supplied to radiation used the same cloud phase and
particle sizes.

| Year 2 in Rozhdestvenskiy | Global surface mean | Mean ice at year end | Cells retaining ice | Cells always classed as covered |
|---|---:|---:|---:|---:|
| Reference clouds, currents | 281.89 K | 1.005 m | 8 of 11 | 8 of 11 |
| Cloud water from ascent, currents | 282.92 K | 0.777 m | 8 of 11 | 5 of 11 |
| Reference clouds, isolated columns | 284.13 K | 0.154 m | 0 of 11 | 0 of 11 |
| Cloud water from ascent, isolated columns | 285.16 K | 0.009 m | 0 of 11 | 0 of 11 |

The model represents both ice thickness and the fraction of a cell covered by ice. It
classifies a cell as ice-covered when that fraction reaches 0.5. In the warmer run with
currents, the thinnest ice among the eight persistent cells measured 0.205 m, yet three
of the eight fell below the cover threshold at times. Averaged over year 2, the model
classified 70.9% of the basin and 0.111% of all water as ice-covered. With reference
clouds and currents the corresponding fractions were 72.7% and 0.129%.

## How growth slowed over twenty years

In the [earlier all-freshwater control](open_moon_seas.md#the-cold-start-in-the-deeper-layers)
with currents, the year-end mean in Rozhdestvenskiy peaked at **3.456 m in year 16**.
While the thickest cell grew from 6.552 m to 7.212 m over the next four years, the mean
fell to **3.295 m**. Across all basins together, ice volume declined in each of those
four years, for a total loss of **7.6%**. The model’s 9 m thickness limit remained
inactive. The ice mask covered 0.421% of the world’s water on average in year 20.

![The peak thickness rose throughout the run. The northern basin mean and total volume both peaked in year 16.](../validation/open_moon_freshwater_ice.svg)

Across years 9–18 with currents, ice persisted in 21 cells distributed over eight basins,
including nine cells in Rozhdestvenskiy. In isolated columns, only the eleven cells of
Rozhdestvenskiy retained ice throughout those ten years. Although two cells cleared at times with
currents, the basin mean at the end of year 18 was 3.310 m with currents against 1.092 m
in isolation. The comparison includes changes in mixing, water exchange and weather.

### Heat exchange and melt in Rozhdestvenskiy

| Years with currents | Mean annual gain | Mean annual loss | Annual net change | Heat lost to the atmosphere | Net heat from water | Upward conduction through ice and snow |
|---|---:|---:|---:|---:|---:|---:|
| 1–5 | 0.924 m | 0.527 m | +0.397 m | 10.50 W/m² | 6.80 W/m² | 8.62 W/m² |
| 6–10 | 0.610 m | 0.412 m | +0.199 m | 8.44 W/m² | 6.68 W/m² | 7.06 W/m² |
| 11–15 | 0.483 m | 0.392 m | +0.091 m | 6.70 W/m² | 6.12 W/m² | 5.71 W/m² |
| 16–20 | 0.502 m | 0.530 m | −0.028 m | 6.90 W/m² | 7.70 W/m² | 5.30 W/m² |

As ice thickened in Rozhdestvenskiy, less heat escaped by conduction through ice and
snow. Annual gains fell by nearly half between the first and last five years while losses
averaged about 0.53 m in both periods. In year 20 alone, gains of 0.508 m and losses
of 0.496 m left just **0.012 m of net growth**.

During the last five years the water supplied only 0.18 W/m² to the ice budget in the
thickest cell, compared with 8.46 W/m² across the other ten. After heat exchange with
the atmosphere, surface warming and snow melt, the thickest cell released 1.68 W/m²
through net freezing while the others absorbed 0.47 W/m² on average through net melt.
Conversion of snow to ice contributed the heat equivalent of 0.016 m of ice growth per
year across the basin, already included in the changes above.

The ocean model restores the surface water beneath ice and any supercooled water to
273.15 K. The ice budget includes the heat of that correction on the next step.
Separating lateral transport from local mixing requires the individual water-column
budgets. The decline in upward conduction also depends on snow depth and
the temperature difference across the ice. Conduction transfers heat internally, so
adding it to the two boundary fluxes would count part of the same heat twice.

## What the records resolve

The 64 × 32 climate grid assigns 22,879 km² to Rozhdestvenskiy, compared with 14,126 km²
on the finer basin map. The mean thickness includes all eleven equal-area cells,
with zero depth for open water. Ice volume is the sum of each cell’s stored depth
multiplied by its area. The model keeps ice in its cell while currents move water beneath
it. Ice drift and finer coastlines could change where thick ice accumulates.

The long control began with colder deep water and fresh water in South Pole–Aitken.
In year 20, water below 243 m still gained 11.09 W/m² per unit water area across the
world. The two recent years with seawater confirm early ice survival. The eventual
thickness and extent with the intended salinity remain open.

### Measurements and checks

The [numerical record](../validation/open_moon_freshwater_ice.json) covers 24,665 ice
observations across six runs totalling 46 model years. Persistence requires positive
thickness at both annual boundaries and every 16-hour observation between them. The
binary cover test uses the same times.
The annual area fractions use 120 averages of 71.5 hours per year. Shorter periods of
open water can escape detection between observations.

Gains and losses sum the positive and negative changes in each cell separately before
averaging over the basin. Opposite changes within a 16-hour interval cancel. Annual
changes use the two restart states, including their accumulated heat to split intervals
that span two years. Converting the phase-change heat to ice depth at 920 kg/m³ and
328,000 J/kg reproduced each retained cell’s annual change to within
2 × 10⁻⁸ m. Annual heat budgets closed to within 2 × 10⁻⁷ W/m². These checks measure
numerical agreement within the model.

The research archive at `agents/fresh_ice_20261213_mMH500vK` includes the reading
protocol, `extract.py` for the native ice and restart records, `analyse.py` for the
budgets and `figure.py` for the graph. The archived restarts, atmospheric output and
diagnostics matched their original hashes. The native ice files were hashed
during recovery. The numerical record lists those hashes alongside each year's
inputs and the [previous sea](../validation/open_moon_seas.json) and
[cloud](../validation/open_moon_cloud_seas.json) comparisons.
