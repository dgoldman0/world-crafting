# Currents, salt and the first two years of cooling on the Open Moon

13 December 2026 · [Full-light cloud calculations](open_moon_columns.md) · [Numerical record](../validation/open_moon_seas.json)

Circulation reduced the local temperature range over water from **4.31 to
2.88 K** in the second model year, even as the local range on land grew
from **16.83 to 18.53 K**. In the same year the surface of the
South Pole–Aitken Sea was **0.82 °C warmer** with seawater than in the circulating freshwater
control. That change in salinity raised the global mean by **0.12 °C**.

With circulation the global surface cooled to **8.66 °C** in year two.
At the same time, the water below 243 m gained 36.44 W/m². The initial
deep water was cold, and the upper 243 m supplied part of that heat.
The temperature difference from the isolated columns therefore includes
a transient response to the initial profile. The [earlier 10.91 °C
mean](open_moon_columns.md#the-original-test-and-the-following-century)
describes 130 years with a 50 m slab. The new paired calculation spans
two years, leaving both the equilibrium temperature and the question
of multidecadal cycles with circulating seas open.

## How the seas changed the weather

To measure the effect of circulation, I compared the same seas with
currents and with vertical mixing confined to isolated columns.
Both calculations started with identical air and water temperatures,
seawater in South Pole–Aitken and fresh water elsewhere. The first year
after coupling was model year 61, when the global surface averaged
11.18 °C with isolated columns and 10.11 °C with currents. The table
compares the second year. Each range is the area-weighted mean of local
ranges through the model day. Rates in mm/day use 24 hours.

| Year 62 | Isolated columns | Circulating seas |
|---|---:|---:|
| Global surface | 10.94 °C | 8.66 °C |
| Land surface | 7.55 °C | 5.57 °C |
| Water surface including ice | 16.38 °C | 13.62 °C |
| Air in the lowest layer over land | 8.90 °C | 7.14 °C |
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

In the large near-side basin the mean surface temperature fell from
17.82 to 13.94 °C with circulation, while the local range narrowed
from 4.56 to 2.50 K. Rainfall there fell from 1.56 to 0.96 mm/day. Over land,
the area mean fell by 0.36 mm/day, while the mean of the absolute local
changes was 0.63 mm/day. The annual mean changed by more than 0.5 mm/day
on 35% of land. Among the land cells sharing a face with water, the
fraction was 47%. These comparisons include the different weather that
developed in two individual integrations.

### Which waters mixed

Surface currents averaged 0.153 m/s over water, 0.204 m/s in the large
near-side basin and 0.258 m/s in South Pole–Aitken. To measure mixing,
I took the depth above the first layer whose potential density exceeded
the top layer's by 0.03 kg/m³, down to the actual bed. The diagnostic
uses the temperature and salinity profiles at the end of each interval.

| Mean mixed depth in year 62 | Day | Night |
|---|---:|---:|
| Isolated columns | 22 m | 46 m |
| Circulating seas | 42 m | 75 m |
| South Pole–Aitken in the circulating run | 45 m | 68 m |
| South Pole–Aitken in the all-fresh circulating control | 69 m | 91 m |

Using a density difference of 0.10 kg/m³ deepened the global water means
to 33 and 68 m in isolation and 67 and 111 m with circulation. The depth
depends on the density threshold, but both estimates put the deepest
mixing at night and under circulation.

South Pole–Aitken stayed warmer in the saline calculation even though
the mean surface current was faster, 0.258 against 0.209 m/s. Its mean
surface temperature was 12.01 °C against 11.19 °C in the all-fresh
control. With isolated columns, the corresponding temperatures were
14.75 and 14.62 °C. The southern sea stayed ice-free in these comparisons.
With circulation, surface salinity ranged from 34.36 to 35.09 on the
practical salinity scale over the two years. The volume mean stayed at 35.
Summing practical salinity times volume over the basin gave a total
that varied by less than five parts in a trillion. The fresh basins
retained zero salinity.

### Where the heat went

| Year 62 storage per square metre of water | Isolated columns | Circulating seas |
|---|---:|---:|
| Surface to 63 m | −2.18 W/m² | −7.60 W/m² |
| 63–243 m | +1.99 W/m² | −3.21 W/m² |
| Below 243 m | +0.85 W/m² | +36.44 W/m² |
| Whole column | +0.65 W/m² | +25.63 W/m² |

The deeper layers gained 10.81 W/m² more than the whole ocean because the
two upper ranges cooled. The volume mean below 243 m rose from 4.50 to
5.19 °C over the two years with circulation and to 4.52 °C in isolation.
The 50 m slab has only one water temperature in each cell, so it omits
this exchange with the deeper layers.

Two basins occupied 58.35% of the water area and accounted for 95.26%
of the net heat gain in the circulating ocean in year 62. The large
near-side basin stored 48.39 W/m² of its own area and South Pole–Aitken
stored 26.71 W/m². Weighting by their shares of the water area gives
19.70 and 4.71 W/m² respectively out of the total 25.63 W/m². These
figures include the full depth of each basin.

The distribution differs at depth. I integrated the initial and final
temperature profiles below 243 m within each basin, including the
changing volume of each layer. The sum over basins reproduced the
whole-ocean deep gain to within 10⁻⁸ W/m².

| Year 62, below 243 m | Isolated columns | Circulating seas | Share of circulating deep gain |
|---|---:|---:|---:|
| Large near-side basin | +0.35 W/m² | +23.44 W/m² | 64.3% |
| South Pole–Aitken | +0.15 W/m² | +7.53 W/m² | 20.7% |
| Other water bodies | +0.35 W/m² | +5.48 W/m² | 15.0% |

The rates in this table use the total water area, so they add directly
apart from rounding. With circulation the mean temperature below 243 m
rose from 5.96 to 6.99 °C in the near-side basin over that year and from
4.42 to 4.60 °C in South Pole–Aitken.

Heat also moved between columns. After subtracting local surface heating,
heat entering with water and the freezing adjustment from the change in
each column's heat content, the mean absolute annual remainder over water
was 29.18 W/m² in year 62 with currents. Summing first within each basin
cancelled the transfers between its columns. The largest absolute annual
basin residual over both years was 0.00023 W/m² or less. This check
constrains the numerical heat balance. The vertical redistribution can
still depend on unresolved eddies, numerical diffusion and the turbulence
closure.

## Clouds and ground cover during the second year

I used the same year 61 atmospheric and ocean states for three
perturbations. One retained uniform land and changed only the prediction
of cloud water supplied to the radiation calculation. The other two
retained the reference clouds and replaced the two land reflectances
and their weighted mean with the [earlier soil and vegetation
maps](open_moon_trials.md#3-soils-plants-and-reflectance). The plant
fractions, parent material and prescribed optical wetness are common
to those maps. They differ in the reflectance of biological crust in
608 arid and semi-arid cells. Snow can cover either surface.

| Year 62, with circulating seas | Global surface | Land | Water | Absorbed sunlight | Outgoing infrared | Ground snow |
|---|---:|---:|---:|---:|---:|---:|
| Reference clouds and uniform land | 8.662 °C | 5.57 °C | 13.62 °C | 223.60 W/m² | 217.29 W/m² | 12.14% |
| Revised cloud amount | 9.126 °C | 6.13 °C | 13.94 °C | 224.11 W/m² | 212.80 W/m² | 10.06% |
| Dark crust | 8.730 °C | 5.68 °C | 13.63 °C | 224.78 W/m² | 217.60 W/m² | 12.15% |
| Pale crust | 8.486 °C | 5.31 °C | 13.59 °C | 222.67 W/m² | 217.53 W/m² | 13.15% |

The radiation fluxes are global means at the top of the atmosphere.
Changing cloud amount reduced outgoing infrared by 4.49 W/m² while
increasing absorbed sunlight by 0.51 W/m². The surface warmed by 0.46 °C
relative to the reference, and the ocean took up 30.76 W/m² against
25.63 W/m² per unit wet area. The [earlier comparison with simulated
cloud columns](open_moon_columns.md#choice-of-a-working-comparison)
favoured the reference prediction of net cloud effect over cool water.

Changing pale crust to dark increased absorbed sunlight by 2.11 W/m².
The mean surface difference was 0.37 °C on land, 0.04 °C on water and
0.24 °C globally. Over snow-free land after the first interval, the two
solar bands agreed with the specified maps to within 1.5 × 10⁻⁸.
Ground snow in the table is the mean fraction of land with positive
snow water equivalent. Soil moisture evolved in both cases, while the
optical wetness and plant cover retained their assigned values.
These one-year differences include weather variability and the ongoing
uptake of heat by the deep water. Their magnitude after adjustment
remains unknown.

## The cold start in the deeper layers

An earlier pair with fresh water throughout continued for 20 years
with currents and 18 with isolated columns. These runs extend the
record of adjustment under a different salinity assumption. In both,
the upper water began at the temperature of the 50 m slab. At layer
centres below 50 m, the departure from 4 °C decayed exponentially with
a 150 m scale, with a lower bound of 0 °C below the surface layer.
Water below 243 m therefore began at a volume mean of 4.50 °C. In the
circulating run the first year's deep gain exceeded the gain of the whole
ocean because the upper 63 m simultaneously lost 26.24 W/m².

| Year of adjustment | Global surface | Whole ocean | Below 243 m | Deep temperature at year end |
|---:|---:|---:|---:|---:|
| 1 | 10.04 °C | +16.01 W/m² | +40.63 W/m² | 4.88 °C |
| 5 | 7.54 °C | +27.67 W/m² | +25.44 W/m² | 6.07 °C |
| 9 | 7.75 °C | +23.79 W/m² | +19.24 W/m² | 6.86 °C |
| 18 | 8.57 °C | +15.45 W/m² | +12.50 W/m² | 8.13 °C |
| 20 | 8.69 °C | +14.06 W/m² | +11.09 W/m² | 8.35 °C |

The storage rates use the same total wet area, so the three depth ranges
add directly. The 63 m and 243 m interfaces are their resting depths.
I integrated temperature over the changing volume of the layers, using
a reference density of 1,000 kg/m³ and specific heat of 4,180 J/(kg K).
This measures the rate of change of heat content, including heat entering
with water. It differs from the radiative balance per unit area at the top
of the atmosphere.

In year 9 of this freshwater control, the near-side basin accounted for
9.03 W/m² of the 19.24 W/m² entering deep water, South Pole–Aitken for
6.22 W/m² and the remaining basins for 3.99 W/m². By year 18 the
volume mean below 243 m with isolated columns was 4.66 °C. Across the
last ten common years, the circulating ocean
gained 19.74 W/m² and the isolated columns gained 2.10 W/m². The
surface means were 8.24 and 10.74 °C respectively. In the circulating
case, the surface was already warming while the deep water still took up
most of the entering heat. A single initial profile leaves the contribution
of that profile to the temperature difference uncertain.

The cold interval also affected the ground. In those same ten years,
15.83% of the land had snow on an average record with circulation,
compared with 5.11% over isolated columns. At least 1 mm of liquid water
equivalent covered 3.94% and 0.65% respectively. Mean land albedo rose
from 0.20042 to 0.20376. Snow covered 23.37% of land at night and 8.29%
by day in the circulating run. Only 0.37% of land had detectable snow
in every one of the 1,200 interval means, each of which can include
shorter periods of bare ground. Snow that persists into daylight
raises the reflectance of the ground and reinforces cooling. The two
runs differ in circulation as well as snow cover, so the temperature
effect of snow alone remains unmeasured.

## What changed in the model

The [previous full-light climate](open_moon_columns.md#climate-with-an-adjusting-sea)
used a 50 m layer of water. Each cell stored its surface heat locally. Starting
from the end of year 60 of the cloud phase and particle size run, I replaced
that layer with a [hydrostatic ocean](../../models/mitgcm/README.md)
using MITgcm, its JMD95Z equation of state and the Gaspar, Grégoris and
Lefevre turbulence closure. The grid has 15 levels, with a 4 m surface
layer. At each 1,800 s step the atmosphere and ice
supply heat, penetrating sunlight, water and wind stress. The ocean returns
the water temperature and the heat used to correct supercooling. The ice
budget takes the opposite heat at the following step.

Both members of the comparison use the same bed, surface stress calculation
and turbulence closure. With the faces between cells closed, each column
mixes vertically and an external reservoir balances its liquid water flux.
With the faces open within each basin, currents transport heat and salt,
their shear contributes to mixing, and the reservoir balances only the basin
mean water flux. Rain, evaporation, runoff and ice storage can then alter the
local salinity. The difference includes the responses of the atmosphere
and ice to those changes. The level constraint omits long-term changes
in the volume of the seas.

The incident flux parameter stayed at 1,236.12 W/m² under the shield at full
light. The air contains 400 ppm carbon dioxide and both cloud ice multipliers
are one. Bare land has reflectance 0.20 in each solar band except in the two
land experiments. ExoPlaSim used 15 atmospheric levels and triangular
truncation 21 on 64 × 32 cells. The model year contains 17,160 steps.
Each temperature range through a model day is the maximum minus the minimum
of ten successive 71.5-hour means in the same cell, averaged over twelve
715-hour days and weighted by cell area. The [solar day](oscillation.md)
lasts 708.74 hours. Day and night statistics use longitude relative to
the Sun at each interval. Air temperature refers to the lowest atmospheric
layer.

### Where the salt is

South Pole–Aitken starts at seawater strength, practical salinity 35 through
the column. The other waters use fresh water, an approximation for the
soda lakes. The southern sea occupies 155 of the 667 water cells and 17.65%
of the water area. Its salinity enters the equation of state and mixing.
The common ice calculation uses the freshwater threshold, so the ocean
code stops before applying it to a salt cell at or below 0 °C. Water
and ice remain separate in the diagnostics. The surface temperature can
be below zero on ice while the underlying water stays at freezing.

The [basin projection](../tools/lunar_seas.py) uses lunar laser altimetry
at 16 pixels per degree and the gravity field through degree 330. The
fine grid has 28.00% seas and 10.33% lakes. I retained the climate
comparison's binary land mask and rotation, giving 38.40% water.
The mean depth over water after partial bottom cells is 1,027 m.
Water passes between adjacent cells only where they belong to the same
mapped body. Coarsening leaves 167 connected components. The 126 that
occupy a single cell account for 21.25% of the water area. The narrowest
straits, individual river plumes and the later atlas drainage works
remain unresolved.

The southern basin covers 2.31 million km² on the fine grid, close to
the 2.31 million km² in Terluna's sea inventory, and 2.57 million km²
on this climate grid. Terluna's separate southern circulation study used
2,651 water cells, 32 layers and repeated atmospheric forcing with a
restoring term on water temperature. That calculation and its separate
tidal studies resolve features absent here. The comparison here measures
the atmospheric response to an evolving sea. It omits tides, mobile ice
and the effect of ocean surface velocity on relative wind. Drag, optical
attenuation and background mixing remain uncertain.

### Salinity, freezing and density

For air pressure 121,590 Pa I evaluated the [TEOS-10 freezing
temperature](https://www.teos-10.org/pubs/gsw/html/gsw_t_freezing.html)
at 2.0265 dbar sea pressure with zero dissolved air. Solving for zero
thermal expansion locates the temperature of greatest density.
Absolute salinity in this table is mass per unit mass of solution.
The ocean model uses practical salinity and its own equation of state.

| Absolute salinity, g/kg | Freezing, °C | Greatest density in liquid water, °C |
|---:|---:|---:|
| 0 | +0.001 | 3.975 |
| 8.5 | −0.458 | 2.125 |
| 17 | −0.914 | 0.245 |
| 35 | −1.911 | At freezing |

At about 23.82 g/kg the maximum reaches the freezing point. Below that
salinity, further cooling of surface water through the density maximum
can leave a lighter layer on top. In seawater the surface can continue
to gain density as it cools to freezing. A change to the ice threshold
alone misses this difference. At zero sea pressure, the three interior
maxima agreed with the [reference table](https://www.teos-10.org/pubs/gsw/pdf/t_maxdensity_exact.pdf#page=2)
within 0.0011 °C. Over 0–25 °C at 1 °C intervals, the freshwater density
used in the mixed-depth diagnostic agreed with TEOS-10 to 0.0011 kg/m³.

## Fixed depths and the ice calculation

In the original slab calculation I crossed two depths with two freezing
thresholds, keeping the volumetric heat capacity at 4,305,400 J/(m³ K).
The following means cover years 71–80. The ice column reports the largest
71.5-hour mean thickness anywhere in that decade.

| Depth | Freezing | Global surface | Local range over water | Peak ice |
|---|---|---:|---:|---:|
| 50 m | −1.90 °C | 10.879 °C | 0.957 K | 0 m |
| 15 m | −1.90 °C | 11.077 °C | 3.150 K | 0 m |
| 50 m | 0 °C | 10.922 °C | 0.962 K | 1.341 m |
| 15 m | 0 °C | 11.070 °C | 3.157 K | 0.945 m |

Reducing storage depth more than tripled the local range while changing
the mean by 0.15–0.20 K. Changing the freezing threshold at a fixed
depth moved the global mean by at most 0.043 K. The ice appeared in a
small area. In the 50 m freshwater case the ice mask occupied 0.157%
of water area, corresponding to the northern Rozhdestvenskiy basin.

An [isolated test of the ice routine](../../models/exoplasim/check_ice.f90)
identified a second application of heat when the ice was thinner than
0.10 m. The corrected routine applied a 20 W/m² pulse once in each
direction and kept sunlight used to melt ice out of the water below.
The largest pulse residual was 2.9 × 10⁻¹³ W/m². With the 50 m freshwater
slab in years 61–70, correcting the flux changed the mean surface
temperature from 10.884 to 10.889 °C and the peak ice thickness from
1.15 to 1.28 m. Both ocean modes use the correction.

## Numerical checks and limits

An inactive exchange build reproduced the earlier year 61 atmospheric
weather and restart files byte for byte. With the ocean active, I checked
the returned water temperatures against the atmospheric restart, the
time and hashes of the fluid and turbulence restarts, and the stored
column heat against the sum reconstructed by depth. In a separate
286-step test with the southern sea at practical salinity 35, restarting
after 143 steps reproduced the final ocean, turbulence and salinity files
byte for byte. A forced cold salt cell stopped the exchange before the
freshwater ice adjustment. Across the seven model years, including the
three sensitivity tests, the largest absolute annual basin heat residual
was 0.00122 W/m² or less. At the scale of all wet cells the magnitude
of the volume residual stayed below 9 × 10⁻²⁰ m/s in each 143-step
interval. The level constraint enters that balance explicitly.

The [numerical record](../validation/open_moon_seas.json) identifies the
inputs, temperature and salinity summaries, code revisions, annual results
and matched intervals. The research store on geekom holds the raw fields
under `agents/seas_20261213_ZrEZyxH9`. In that directory, `brief.md`
specifies the short comparison, `brief.py` selects the seven model years
and `brief_analysis.py` checks the saved records. The matching local
research directory holds `work/basin_storage.py`, which partitions
the deep heat gain from the saved annual endpoints. The fixed-depth reference
comes from the earlier study in `agents/cloud_budget_20261212_wzHOJZwb`.
The separate local study of Cloud Model 1 ended before the two integrations
completed their common interval. Its partial outputs enter none of these
comparisons.

## Separating deep storage from circulation

The large near-side basin alone accounted for 64% of the second year's
deep heat uptake. A short paired test could vary its initial deep
temperature profile while keeping its surface temperature, the atmospheric
state, salinity and the other basins fixed. Comparing currents and
isolated columns again would measure how much that one assumption
changes the early cooling and the daily ranges. A search for cycles
would require a separate calculation after the initial adjustment.
