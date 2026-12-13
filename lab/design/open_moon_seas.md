# Currents, salt and the first two years of cooling on the Open Moon

13 December 2026 · [Full-light cloud calculations](open_moon_columns.md) · [Numerical record](../validation/open_moon_seas.json)

In the second model year, circulation narrowed the local temperature range over water from
**4.31 to 2.88 K** even as the local range on land grew from **16.83 to 18.53 K**. Over the
same year, seawater salinity left the surface of the South Pole–Aitken Sea
**0.82 K warmer** than in the circulating freshwater control, raising the global mean by
**0.12 K**.

With circulation, the global surface cooled to **281.81 K** in year two while water below
243 m gained 36.44 W/m². Because the initial deep water was cold and the upper 243 m
supplied part of that heat, the cooling relative to isolated columns includes a transient
response to the initial profile. Whereas the
[earlier 284.06 K mean](open_moon_columns.md#the-original-test-and-the-following-century)
describes 130 years over a 50 m slab, this paired calculation spans only two years, leaving
both the equilibrium temperature and the behaviour of multidecadal cycles with circulating
seas open.

## How the seas changed the weather

To measure the effect of circulation, the same seas were integrated both with currents and
with vertical mixing confined to isolated columns, starting from identical air and water
temperatures with seawater in South Pole–Aitken and fresh water elsewhere. In model year 61,
the first year after coupling, the global surface averaged 284.33 K over isolated columns
and 283.26 K with currents. The table compares the second year, where each range is the
area-weighted mean of local ranges through the model day and rates in mm/day use 24 hours.

| Year 62 | Isolated columns | Circulating seas |
|---|---:|---:|
| Global surface | 284.09 K | 281.81 K |
| Land surface | 280.70 K | 278.72 K |
| Water surface including ice | 289.53 K | 286.77 K |
| Air in the lowest layer over land | 282.05 K | 280.29 K |
| Local range over land | 16.83 K | 18.53 K |
| Local range over water | 4.31 K | 2.88 K |
| Global precipitation | 1.734 mm/day | 1.430 mm/day |
| Precipitation over water by day | 2.81 mm/day | 2.55 mm/day |
| Precipitation over water by night | 0.44 mm/day | 0.29 mm/day |
| Land with snow, mean area | 5.06% | 12.14% |
| Land with at least 1 mm snow water equivalent | 0.70% | 2.47% |
| Sea ice mask, mean share of water | 0.050% | 0.128% |
| Peak interval mean ice thickness | 0.58 m | 1.44 m |
| Net radiation at the top, per unit global area | −0.24 W/m² | +6.31 W/m² |

In the large near-side basin, circulation lowered mean surface temperature from 290.97 to
287.09 K, narrowed the local range from 4.56 to 2.50 K, and reduced rainfall from 1.56 to
0.96 mm/day. Over land, the area mean fell by 0.36 mm/day while the mean absolute local
change was 0.63 mm/day, with annual rainfall shifting by more than 0.5 mm/day across 35% of
land and 47% of land cells sharing a face with water. These comparisons include the
different weather developing in two individual integrations.

### Which waters mixed

Surface currents averaged 0.153 m/s across water, with means of 0.204 m/s in the large
near-side basin and 0.258 m/s in South Pole–Aitken. To measure vertical mixing from
interval-end temperature and salinity profiles, the diagnostic evaluates the depth above the
first layer whose potential density exceeds the top layer's by 0.03 kg/m³, extending down to
the actual bed.

| Mean mixed depth in year 62 | Day | Night |
|---|---:|---:|
| Isolated columns | 22 m | 46 m |
| Circulating seas | 42 m | 75 m |
| South Pole–Aitken in the circulating run | 45 m | 68 m |
| South Pole–Aitken in the all-fresh circulating control | 69 m | 91 m |

Raising the density threshold to 0.10 kg/m³ deepened the global water means to 33 and 68 m
in isolation and to 67 and 111 m with circulation. Although depth depends on that threshold,
both estimates place the deepest mixing at night and under circulation.

South Pole–Aitken stayed warmer in the saline run at 285.16 K against 284.34 K in the
all-fresh control even though its mean surface current was faster, 0.258 against 0.209 m/s.
With isolated columns, the corresponding temperatures were 287.90 and 287.77 K, and the
southern sea remained ice-free throughout. Over the two years with circulation, surface
salinity ranged from 34.36 to 35.09 on the practical salinity scale while the volume mean
stayed at 35, with the volume-weighted salinity total varying by less than five parts in a
trillion and the fresh basins retaining zero salinity.

### Where the heat went

| Year 62 storage per square metre of water | Isolated columns | Circulating seas |
|---|---:|---:|
| Surface to 63 m | −2.18 W/m² | −7.60 W/m² |
| 63–243 m | +1.99 W/m² | −3.21 W/m² |
| Below 243 m | +0.85 W/m² | +36.44 W/m² |
| Whole column | +0.65 W/m² | +25.63 W/m² |

Because the two upper depth ranges cooled, the deeper layers gained 10.81 W/m² more than the
whole ocean, warming the volume mean below 243 m from 277.65 to 278.34 K over two years with
circulation and to 277.67 K in isolation. Having only one water temperature per cell, the
50 m slab omits this deep exchange.

Two basins occupied 58.35% of water area and accounted for 95.26% of full-depth circulating
ocean heat gain in year 62. The large near-side basin stored 48.39 W/m² of its own area and
South Pole–Aitken stored 26.71 W/m², contributing 19.70 and 4.71 W/m² respectively out of
the 25.63 W/m² total once weighted by their area shares. At depth the partition differs:
integrating initial and final temperature profiles below 243 m within each basin, including
changing layer volumes, reproduced the whole-ocean deep gain to within 10⁻⁸ W/m².

| Year 62, below 243 m | Isolated columns | Circulating seas | Share of circulating deep gain |
|---|---:|---:|---:|
| Large near-side basin | +0.35 W/m² | +23.44 W/m² | 64.3% |
| South Pole–Aitken | +0.15 W/m² | +7.53 W/m² | 20.7% |
| Other water bodies | +0.35 W/m² | +5.48 W/m² | 15.0% |

Because these rates use total water area, they add directly apart from rounding. Under
circulation, mean temperature below 243 m warmed over that year from 279.11 to 280.14 K in the
near-side basin and from 277.57 to 277.75 K in South Pole–Aitken.

Horizontal transport also redistributed heat between columns. Subtracting local surface
heating, heat supplied with water and the freezing adjustment from each column's
heat-content change left a mean absolute annual remainder of 29.18 W/m² over water in year
62 with currents. Summing first within each basin cancelled inter-column transfers and left
a maximum absolute annual basin residual of 0.00023 W/m² or less over both years. While that
closure constrains the numerical heat balance, vertical redistribution can still depend on
unresolved eddies, numerical diffusion and the turbulence closure.

## Clouds and ground cover during the second year

Three perturbations started from the same year 61 atmospheric and ocean states. One retained
uniform land while changing only the cloud water prediction supplied to radiation, whereas
the other two retained reference clouds and replaced both land reflectances and their
weighted mean with the
[earlier soil and vegetation maps](open_moon_trials.md#3-soils-plants-and-reflectance).
Sharing the same plant fractions, parent material and prescribed optical wetness—with snow
able to cover either surface—the two maps differ only in biological crust reflectance across
608 arid and semi-arid cells.

| Year 62, with circulating seas | Global surface | Land | Water | Absorbed sunlight | Outgoing infrared | Ground snow |
|---|---:|---:|---:|---:|---:|---:|
| Reference clouds and uniform land | 281.812 K | 278.72 K | 286.77 K | 223.60 W/m² | 217.29 W/m² | 12.14% |
| Revised cloud amount | 282.276 K | 279.28 K | 287.09 K | 224.11 W/m² | 212.80 W/m² | 10.06% |
| Dark crust | 281.880 K | 278.83 K | 286.78 K | 224.78 W/m² | 217.60 W/m² | 12.15% |
| Pale crust | 281.636 K | 278.46 K | 286.74 K | 222.67 W/m² | 217.53 W/m² | 13.15% |

Measured as global means at the top of the atmosphere, changing cloud amount cut outgoing
infrared radiation by 4.49 W/m² while increasing absorbed sunlight by 0.51 W/m². Relative to
the reference, the surface warmed by 0.46 K and ocean heat uptake rose from 25.63 to
30.76 W/m² per unit wet area, even though the
[earlier comparison with simulated cloud columns](open_moon_columns.md#choice-of-a-working-comparison)
favoured the reference net cloud effect over cool water.

Changing pale crust to dark increased absorbed sunlight by 2.11 W/m², warming the mean
surface by 0.37 K on land, 0.04 K on water and 0.24 K globally. After the first interval,
both solar bands over snow-free land agreed with the specified maps to within 1.5 × 10⁻⁸.
Ground snow reports the mean fraction of land with positive snow water equivalent, and soil
moisture evolved while optical wetness and plant cover retained their assigned values.
Because these one-year differences combine weather variability with ongoing deep-water heat
uptake, their magnitude after adjustment remains unknown.

## The cold start in the deeper layers

To extend the adjustment record under an all-fresh salinity assumption, an earlier
freshwater pair continued for 20 years with currents and 18 years with isolated columns. In
both runs, upper water started at the 50 m slab temperature while at layer centres below
50 m the departure from 277.15 K decayed exponentially on a 150 m scale with a 273.15 K lower bound
below the surface layer. Water below 243 m therefore began at a volume mean of 277.65 K, and
in the circulating run the first year's deep gain exceeded that of the whole ocean because
the upper 63 m simultaneously lost 26.24 W/m².

| Year of adjustment | Global surface | Whole ocean | Below 243 m | Deep temperature at year end |
|---:|---:|---:|---:|---:|
| 1 | 283.19 K | +16.01 W/m² | +40.63 W/m² | 278.03 K |
| 5 | 280.69 K | +27.67 W/m² | +25.44 W/m² | 279.22 K |
| 9 | 280.90 K | +23.79 W/m² | +19.24 W/m² | 280.01 K |
| 18 | 281.72 K | +15.45 W/m² | +12.50 W/m² | 281.28 K |
| 20 | 281.84 K | +14.06 W/m² | +11.09 W/m² | 281.50 K |

Using total wet area allows the three depth ranges to add directly across the resting 63 m
and 243 m interfaces. Integrating temperature over changing layer volumes with a reference
density of 1,000 kg/m³ and specific heat of 4,180 J/(kg K) measures the rate of change of
heat content including heat supplied with water, which differs from the top-of-atmosphere
radiative balance per unit area.

In year 9 of this freshwater control, the near-side basin accounted for 9.03 W/m² of the
19.24 W/m² gained in deep water, South Pole–Aitken for 6.22 W/m² and the remaining basins
for 3.99 W/m². Over isolated columns, the volume mean below 243 m warmed to only 277.81 K
by year 18. Across
the last ten common years, the circulating ocean gained 19.74 W/m² against 2.10 W/m² in
isolated columns, with surface means of 281.39 and 283.89 K respectively. Even as the
circulating surface was already warming, deep water still absorbed most of the added heat,
so a single initial profile leaves its contribution to the surface temperature difference
uncertain.

The cold interval also expanded ground snow across those same ten years, covering 15.83% of
land on an average record with circulation against 5.11% over isolated columns. At least
1 mm of liquid water equivalent covered 3.94% and 0.65% respectively, raising mean land
albedo from 0.20042 to 0.20376. In the circulating run, snow covered 23.37% of land at night
and 8.29% by day, whereas only 0.37% had detectable snow across all 1,200 interval means,
each of which can include shorter bare-ground periods. Although daylight snow raises ground
reflectance and reinforces cooling, the paired change in circulation leaves the temperature
effect of snow alone unmeasured.

The [16-hour ice records](open_moon_freshwater_ice.md) distinguish survival through melt
periods from continued growth. In the small northern basin of Rozhdestvenskiy with currents,
eight of eleven cells retained ice at every observation from year 2 through year 20.
Between the ends of years 16 and 20 the basin mean declined from 3.456 m to 3.295 m while
the thickest cell grew from 6.552 m to 7.212 m.

Throughout the twenty years with currents, [low-latitude waters](open_moon_regional_warmth.md#where-the-heat-went)
exported heat horizontally, averaging 6.31 W/m² of water within 20° of the equator.
Over the common years the land air mean rose by 0.53 K with currents and 0.02 K in
isolation between years 4–8 and 14–18. The [regional map](../validation/open_moon_regional_warmth.svg)
compares years 4–8 and 16–20 of the circulating run.

## What changed in the model

Starting from the end of year 60 of the cloud phase and particle size run, the
local-storage 50 m water layer of the
[previous full-light climate](open_moon_columns.md#climate-with-an-adjusting-sea) was
replaced with a [hydrostatic ocean](../../models/mitgcm/README.md) using MITgcm, its JMD95Z
equation of state and the Gaspar, Grégoris and Lefevre turbulence closure. The ocean grid
has 15 levels with a 4 m surface layer. On every 1,800 s step, the atmosphere and ice supply
heat, penetrating sunlight, water and wind stress, while the ocean returns water temperature
and the heat used to correct supercooling, which the ice budget offsets at the following
step.

Both ocean modes share the same bed, surface stress calculation and turbulence closure,
differing only in lateral exchange. With cell faces closed, each column mixes vertically while an external reservoir balances
its liquid water flux. With faces open within each basin, currents transport heat and salt,
their shear contributes to mixing, and rain, evaporation, runoff and ice storage alter local
salinity while the reservoir balances only the basin-mean water flux. The contrast includes atmospheric and sea-ice responses to those
changes, while the surface-level constraint omits long-term changes in sea volume.

The incident flux parameter stayed at 1,236.12 W/m² under full light with 400 ppm carbon
dioxide, both cloud ice multipliers at one, and bare land reflectance at 0.20 in each solar
band outside the two land experiments. ExoPlaSim used 15 atmospheric levels and triangular
truncation 21 on 64 × 32 cells, with 17,160 steps per model year. Daily temperature ranges take the maximum minus minimum of ten successive 71.5-hour cell
means averaged over twelve 715-hour days—against a [solar day](oscillation.md) lasting
708.74 hours—and weighted by cell area. Day and night statistics use longitude relative to
the Sun at each interval, and air temperature refers to the lowest atmospheric layer.

### Where the salt is

Occupying 155 of the 667 water cells and 17.65% of water area, South Pole–Aitken begins at
seawater strength with practical salinity 35 throughout its column, affecting both the
equation of state and mixing, while the other basins use fresh water to approximate soda
lakes. Because the shared ice calculation applies the freshwater threshold, the ocean code
stops before applying it to any salt cell at or below 273.15 K. Diagnostics separate water and
ice, so the ice surface can cool below 273.15 K while the water beneath remains at freezing.

Built from lunar laser altimetry at 16 pixels per degree and the gravity field through
degree 330, the [basin projection](../tools/lunar_seas.py) yields 28.00% seas and 10.33%
lakes on the fine grid. Retaining the climate comparison's binary land mask and rotation
gives 38.40% water, with a mean depth of 1,027 m after partial bottom cells. Water
passes between adjacent cells only within the same mapped body, leaving 167 connected
components after coarsening—126 of them single-cell bodies accounting for 21.25% of water
area. The narrowest straits, individual river plumes and later atlas drainage works remain
unresolved.

The southern basin covers 2.31 million km² on the fine grid, close to the 2.31 million km²
in Terluna's sea inventory, and expands to 2.57 million km² on this climate grid. Terluna's
separate southern circulation study used 2,651 water cells, 32 layers and repeated
atmospheric forcing with temperature restoring, resolving alongside separate tidal studies
finer features absent here. This coupled comparison measures the atmospheric response to an
evolving sea while omitting tides, mobile ice and ocean surface-velocity effects on relative
wind, leaving drag, optical attenuation and background mixing uncertain.

### Salinity, freezing and density

For air pressure 121,590 Pa, the
[TEOS-10 freezing temperature](https://www.teos-10.org/pubs/gsw/html/gsw_t_freezing.html)
was evaluated at 2.0265 dbar sea pressure with zero dissolved air, and solving for zero
thermal expansion located the temperature of greatest density. Absolute salinity in this
table is mass per unit mass of solution, whereas the ocean model uses practical salinity and
its own equation of state.

| Absolute salinity, g/kg | Freezing, K | Greatest density in liquid water, K |
|---:|---:|---:|
| 0 | 273.151 | 277.125 |
| 8.5 | 272.692 | 275.275 |
| 17 | 272.236 | 273.395 |
| 35 | 271.239 | At freezing |

At about 23.82 g/kg, the density maximum coincides with the freezing point. Below that
salinity, further cooling of surface water past the maximum can leave a lighter layer on
top, whereas seawater continues gaining density down to freezing—a contrast missed by
altering the ice threshold alone. At zero sea pressure, the three interior maxima agreed with
the [reference table](https://www.teos-10.org/pubs/gsw/pdf/t_maxdensity_exact.pdf#page=2)
within 0.0011 K, and across 273.15–298.15 K at 1 K intervals the freshwater density used in the
mixed-depth diagnostic agreed with TEOS-10 to 0.0011 kg/m³.

## Fixed depths and the ice calculation

In the original slab calculation, crossing two depths with two freezing thresholds at a
fixed volumetric heat capacity of 4,305,400 J/(m³ K) produced the year 71–80 means below.
The ice column reports the largest 71.5-hour mean thickness anywhere during that decade.

| Depth | Freezing | Global surface | Local range over water | Peak ice |
|---|---|---:|---:|---:|
| 50 m | 271.25 K | 284.029 K | 0.957 K | 0 m |
| 15 m | 271.25 K | 284.227 K | 3.150 K | 0 m |
| 50 m | 273.15 K | 284.072 K | 0.962 K | 1.341 m |
| 15 m | 273.15 K | 284.220 K | 3.157 K | 0.945 m |

Reducing storage depth more than tripled the local temperature range over water while
changing the global mean by 0.15–0.20 K. Changing the freezing threshold at fixed depth
moved the global mean by at most 0.043 K because ice formed over a small area, occupying
0.157% of water area in the 50 m freshwater case within the northern Rozhdestvenskiy basin.

An [isolated test of the ice routine](../../models/exoplasim/check_ice.f90) identified a
second application of heat whenever ice was thinner than 0.10 m. The corrected routine
applied a 20 W/m² pulse once in each direction and excluded sunlight used to melt ice from
the water below, leaving a maximum pulse residual of 2.9 × 10⁻¹³ W/m². Adopted in both ocean
modes, that correction shifted the 50 m freshwater slab's year 61–70 mean surface
temperature from 284.034 to 284.039 K and raised peak ice thickness from 1.15 to 1.28 m.

## Numerical checks and limits

An inactive exchange build reproduced the earlier year 61 atmospheric weather and restart
files byte for byte. With the ocean active, verification compared returned water
temperatures against the atmospheric restart, checked timestamps and hashes of fluid and
turbulence restarts, and reconciled stored column heat against the sum reconstructed by
depth. In a separate 286-step test with the southern sea at practical salinity 35,
restarting after 143 steps reproduced the final ocean, turbulence and salinity files byte
for byte, while a forced cold salt cell stopped the exchange ahead of the freshwater ice
adjustment. Across the seven model years including the three sensitivity tests, the largest
absolute annual basin heat residual stayed at 0.00122 W/m² or less. Across all wet cells,
the volume residual remained below 9 × 10⁻²⁰ m/s in each 143-step interval, with the level
constraint included explicitly in that balance.

The [numerical record](../validation/open_moon_seas.json) identifies inputs, temperature and
salinity summaries, code revisions, annual results and matched intervals. Raw fields are
stored on the compute machine under `agents/seas_20261213_ZrEZyxH9`, where `brief.md`
specifies the short comparison, `brief.py` selects the seven model years and
`brief_analysis.py` checks the saved records. The matching local research directory contains
`work/basin_storage.py` to partition deep heat gain from saved annual endpoints, while the
fixed-depth reference comes from `agents/cloud_budget_20261212_wzHOJZwb`. Because a separate
local study of Cloud Model 1 ended before its two integrations completed their common
interval, its partial outputs are excluded from these comparisons.

## Separating deep storage from circulation

The [paired test of a warmer deep start](open_moon_deep_water.md) raised the initial mean
below 243 m in the large near-side basin from 278.03 to 280.18 K while keeping the upper water,
other basins and initial atmosphere fixed. In year 62 with currents, the basin's deep heat
uptake fell from 57.58 to 46.29 W/m² of its own area. The global surface cooling relative
to isolated columns changed much less, from 2.28 to 2.24 K. With both initial profiles,
currents reduced evaporative heat loss, increased the absorption of sunlight over water and
narrowed the daily temperature range there. The continuing heat gain at depth leaves the
eventual surface temperature and any multidecadal cycles open.
