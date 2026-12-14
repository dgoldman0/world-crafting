# The warmest regions as the Open Moon’s seas adjusted

13 December 2026 · [Regional map and trajectories](../validation/open_moon_regional_warmth.svg) · [Numerical record](../validation/open_moon_regional_warmth.json)

**The warmest land shifted toward the Near-side Sea, while sustained air temperatures
remained several kelvin below the terrestrial tropical range.** In the twenty-year
experiment with currents and fresh water throughout, one coastal cell warmed by 2.04 K.
That cell began on a cooler shore. Across all land the highest five-year mean rose
by 0.58 K as a different stretch of coast became the warmest.

In the newer full-light runs with seawater in South Pole–Aitken, even the warmer cloud
treatment left the mildest cool period on land **5.79 K below** the terrestrial
benchmark in year 2. These runs span the initial adjustment of the ocean. The
longer record measures how warmth spread under the earlier freshwater assumption.

## Warm spells and sustained warmth

The [Köppen tropical temperature criterion](https://hess.copernicus.org/articles/11/1633/2007/hess-11-1633-2007.pdf#page=4)
requires a coldest-month mean air temperature of at least **291.15 K**. For a comparison
of similar duration, each of the twelve model days lasts 715 hours, nearly 30 terrestrial
days. The calculation takes the coolest of those twelve means at each location, then
selects the location with the highest such minimum. The comparison concerns temperature
alone. Each model day includes one long daylight period and one long night.

The [air temperature diagnostic](../../models/exoplasim/README.md) labelled 2 m in
ExoPlaSim derives from the lowest atmospheric layer at surface pressure. The table compares
that estimate over land with water surface temperatures. Each column selects its own
warmest cell.

| Second year with southern seawater | Highest annual air mean | Mildest cool period | Warmest full model day | Highest annual water mean |
|---|---:|---:|---:|---:|
| Original deep profile, reference clouds, currents | 285.33 K | 284.59 K | 286.12 K | 292.34 K |
| Warmer deep profile, reference clouds, currents | 284.96 K | 284.42 K | 285.91 K | 292.09 K |
| Warmer deep profile, cloud water from ascent, currents | 286.09 K | 285.36 K | 286.66 K | 292.77 K |
| Warmer deep profile, cloud water from ascent, isolated columns | 287.87 K | 287.40 K | 288.41 K | 295.31 K |

With currents and cloud water estimated from ascent, the mildest cool period occurred
along the Near-side Sea at 13.8° N, 39.375° E on the climate grid. Full-day means
there ranged from **285.36 to 286.52 K**, even though temperatures within those days
ranged from **278.62 to 294.26 K**.
Twenty of the 120 intervals of 71.5 hours averaged at least 291.15 K there. Across
all land, 1.73% of intervals met that threshold after weighting by area. Over the
warmest water, which averaged 292.77 K, the air averaged 285.91 K.

Raising the [initial mean below 243 m](open_moon_deep_water.md) by 2.14 K
in the Near-side Sea changed the second-year air mean over land by just +0.002 K
with currents. At that warmer start, changing the [estimate of cloud water](open_moon_cloud_seas.md)
raised the land air mean by 1.10 K. Both differences include changes in weather.
Warming the deep water of one basin at the start tests only one part of the adjustment.

## How the pattern changed over twenty years

From year 6 to year 20 of the [earlier circulating control](open_moon_seas.md#the-cold-start-in-the-deeper-layers),
the highest annual water temperature rose from 290.51 K to 292.06 K. Over land the highest
annual air mean rose from 284.25 K to 284.88 K. Comparing five years around the cool
sixth year with the last five years reduces the influence of individual years and
tracks the same locations as the warmest region changes. Across the full twenty years,
even the warmest 715-hour mean over land was **287.43 K**. That maximum includes
windows starting at every saved interval with another nine intervals available,
including those that crossed a year boundary.

![Map of changes in mean air temperature over land and annual temperatures at three fixed coastal cells.](../validation/open_moon_regional_warmth.svg)

| Fixed land cell on the climate grid | Years 4–8 | Years 16–20 | Change |
|---|---:|---:|---:|
| A · Warmest early, 2.8° S | 284.303 K | 284.299 K | −0.004 K |
| B · Warmest late, 13.8° N | 283.970 K | 284.886 K | +0.916 K |
| C · Largest gain, 36.0° N | 282.234 K | 284.273 K | +2.039 K |

The shaded years in the graph define the two means. Cell B borders the Near-side Sea.
Water from that basin surrounds cell C on four sides. Across the full land area,
98.0% warmed and 4.6% warmed by more than 1 K. Mean air warming was 0.73 K along the
Near-side Sea, 0.59 K on land as a whole and 0.51 K on land within 20° of the equator.
The coarse 64 × 32 grid resolves broad patterns. Individual islands, sheltered valleys
and shorelines require finer terrain and air calculations.

The isolated columns ended after year 18. Comparing years 4–8 with **14–18** in both
runs, the land air mean rose by 0.53 K with currents and 0.02 K in isolation, while
the corresponding increases at C were 1.82 K and 0.04 K. Water movement, vertical
mixing, cloud and rainfall all changed together. The regional differences describe
that coupled response.

## Where the heat went

Water within 20° of the equator exported heat horizontally in all twenty years of the
freshwater control, averaging **6.31 W/m²** of water area. The direction persisted
with limits of 10° and 30°. Between years 6 and 20, heat gain below 243 m across the
whole ocean fell from 23.18 to 11.09 W/m². Continued storage at depth leaves further
surface warming possible, with its magnitude and distribution still open.

In the warmer cloud case with currents and southern seawater, the low-latitude water gained
31.85 W/m² locally in year 2. After exporting 8.77 W/m² toward higher latitudes, it
stored 23.08 W/m², of which 21.85 W/m² accumulated below 243 m. This distinction
explains how the equatorial water column could gain heat even while currents carried
heat away from the equator.

## Measurements and checks

The eight archived runs began from the same atmosphere at the end of year 60 under
full light of 1,236.12 W/m². All fifty saved model years contributed 120 intervals
each. The area weights follow the Gaussian latitude grid. Coasts share a cell edge
with water, and latitude refers to the rotation equator in the climate grid. For
each cell the land air series uses atmospheric output code 167 and its extrema
201 and 202, while code 139 measures the ground or water surface including ice.

Horizontal heat gain equals the change in full-column heat content less surface
heating, heat exchanged with added or removed water and the freezing correction.
Changing the reference temperature for heat transport from 273.15 to 287.15 K reduced
the mean equatorial export from 6.31 to 6.14 W/m² in the long run. Across all eight
runs, the largest annual heat residual for a whole basin was below 0.0012 W/m².
The largest apparent horizontal transfer in an isolated cell was below 2 × 10⁻⁹ W/m².

The [numerical record](../validation/open_moon_regional_warmth.json) includes the
annual budgets, coordinates, temperatures, cell histories, map values and input
hashes. The research archive at `agents/regional_warmth_20261213_NPYHjKo0` includes
the protocol and reductions, `recover.py` for reading the archived outputs,
`measure.py` for the comparisons, `regions.py` for the figure and `verify.py` for
independent checks. No new integrations were required.
