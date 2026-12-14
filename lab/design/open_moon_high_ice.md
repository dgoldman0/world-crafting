# High ice and radiation over the Near-side Sea

13 December 2026 · [Numerical record](../validation/open_moon_high_ice.json) · [Original storm comparison](open_moon_matched.md) · [Atmospheric studies](gap_series.md#54-high-ice-and-radiation-at-the-near-side-sea)

**Removing suspended ice above about 59 km from the storm model's radiation
calculation closed 78% of the difference in infrared escape and 51% of the
difference in sunlight absorbed by the sea.** In the reverse experiment,
giving the global model ExoPlaSim the upper cloud properties from Cloud
Model 1 (CM1) reproduced nearly the whole solar difference. The lower
clouds already shaded the sea more strongly in CM1, leaving less sunlight
at the surface for additional ice to affect.

The largest increase in ice followed noon, when the prescribed circulation
supplied vapour to the storm's upper air almost as fast as CM1 lost it
across the microphysics step, which includes a numerical correction.
ExoPlaSim also condensed water there, while estimating the amount
left suspended for radiation from a separate height profile. The next
physical question concerns how much of the condensate remains aloft and for
how long. A [separate numerical source of vapour](#water-conservation-on-unequal-layers)
also affects the storm's water budget.

These calculations use saved weather over six sea cells near 9.24° S, 52.01° W
under 1,236.12 W/m² of sunlight normal to the rays. CM1 used a **293.175 K**
sea and the circulation from years 157–160 of the [50 m mixed-layer
climate](open_moon_columns.md), with both ice factors at one. The two lunar days
of measurement followed two lunar days of adjustment. Holding the weather
fixed isolates radiative effects at this site. Each model kept its own
treatment of ocean reflectivity within each pair. The equilibrium
temperature with circulating seas remains open.

![High ice increased after noon while the direct vapour correction was concentrated in the morning and after midnight. Removing upper ice increased both absorbed sunlight at the sea and outgoing infrared radiation.](../validation/open_moon_high_ice.svg)

Each bar spans 10° of local solar time, about 19.7 Earth hours. Ice is the mass
of suspended crystals above the pressure boundary. The lower panel gives the
net vapour correction through the full column, expressed as a water depth per
24 hours. The bars group the three-hourly ice measurements by observation
time and the hourly corrections by the midpoint of each hour.

## The afternoon supply of water

At pressures below 26.01% of the local surface pressure, corresponding to the
upper three global layers and a boundary averaging 58.84 km in CM1, the mass
of suspended ice averaged **106.12 g/m²** over 472 three-hourly samples. Both
lunar days had an afternoon maximum in the quarter means. The last two
columns average the vapour changes over both days. A positive sign denotes
a gain.

| Local quarter | High ice on day three, g/m² | High ice on day four, g/m² | Imposed vapour input above 60 km, g/m² per 24 h | Net vapour change across the CM1 microphysics step above 60 km, including correction, g/m² per 24 h |
|---|---:|---:|---:|---:|
| Morning | 24.97 | 28.94 | −1.12 | +0.52 |
| Afternoon | 274.70 | 267.55 | +249.91 | −253.38 |
| Evening | 91.64 | 83.33 | −10.26 | +5.42 |
| After midnight | 40.88 | 36.93 | −8.96 | +5.80 |

The 59 spatial fields saved every 24 hours contained 60,416 columns.
The smallest high ice path was 2.66 g/m², the median 63.89 g/m² and the
mean 105.97 g/m². Differences between snapshot means accounted for **99.1%**
of the variance across columns and times. At each of the 1,024 positions
across the 192 km box, the time mean was between 102.35 and 108.80 g/m²,
and high ice exceeded 10 g/m² in 53 or 54 of the 59 fields. The whole box
therefore shared a strong cycle of ice growth and loss. The lifetime of
individual crystals remains unknown.

### Why the prescribed circulation supplied vapour

The [site calculation](../../python/climate/crm/gcm_site.py) infers the
circulation's moisture input from the change in vapour after subtracting the
global model's local physical tendencies. A large condensation loss with
little change in humidity therefore implies a large supply. CM1 receives
that supply as a vapour tendency and calculates the fate of the water with
its own microphysics. The agreement between supply and removal is partly a
consequence of the forcing construction.

In the four global years, 117 records ended in the local afternoon.
After projection onto the global model's retained spatial harmonics,
large-scale condensation removed **601.86 g/m² per 24 hours** from the top
three layers. Dry convective adjustment redistributed 247.95 g/m² per 24
hours into those layers. Moist convection removed another 20.23, while
the global model's own correction of negative humidity added 43.27 in the
same units. Including mixing and the remaining terms gave a net removal of
**328.23 g/m² per 24 hours**, of which 315.43 came from the third layer
from the top. Projecting the combined physics and humidity correction
recovered the applied vapour change within 0.00016 g/m² per 24 hours in each
sampled cell and layer.

The storm calculation uses a fitted daily cycle, remaps the layers by pressure
and accounts separately for prescribed ascent. Summing over CM1 levels centred
above 60 km, starting at 61.79 km, the afternoon contribution balancing
the global physics was 255.99 g/m² per 24 hours. Humidity storage, the
column budget adjustment, the interaction of the pressure interpolation
slopes and the allowance for mean ascent reduced this to 249.91 g/m² per
24 hours. CM1's imposed vertical advection added another 7.48 g/m² per
24 hours there. CM1 measured its net vapour
loss of 253.38 g/m² per 24 hours from before the numerical correction to
after the cloud calculation. The whole-column correction gives no direct
measure of its share at these heights.

Fitting the global physics separately in each year gave afternoon contributions
of 159–323 g/m² per 24 hours above 60 km. Reducing the four harmonics of the
joint fit to three or two gave 256 and 233 respectively. This variation
qualifies the size of the pulse, while its sign persisted throughout.

### Ice growth and falling snow

Separate measurements confirm that vapour deposited on frozen particles.
At 67.79 km in the afternoon, deposition raised potential temperature at
a mean rate of 0.160 K per 24 hours, while sublimation lowered it by
0.005 K per 24 hours. By evening the rates reversed in strength, with
0.015 K per 24 hours of heating and 0.022 K per 24 hours of cooling.
These rates include ice, snow and graupel.

| Height, km | Afternoon downward flux of suspended ice, g/m² per 24 h | Afternoon downward flux of snow, g/m² per 24 h |
|---:|---:|---:|
| 85.79 | 5.63 | 0.29 |
| 67.79 | 56.06 | 39.02 |
| 61.79 | 85.58 | 258.10 |
| 59.79 | 85.69 | 420.99 |

Snow accounted for most of the downward flux of these two species near
the lower boundary, even though its direct effect on the radiation was
small. CM1 calculated the flux at each level centre from local density,
mixing ratio and fall speed relative to the air. Air motion can also
transport the particles. Growth within a layer, conversion between
species and transport all affect the difference between heights, so the
fluxes alone leave the residence time of suspended ice uncertain.

## What the ice did to radiation

### Removing ice from the storm

The storm's radiation routines evaluated 128 spatially stratified columns from
each of the 59 fields. The first three changes below scale only the suspended
ice mass above the pressure boundary, keeping particle sizes, cloud fractions
and snow fixed. Each experiment starts from the same 7,552 columns.

| CM1 radiation input | Sunlight absorbed by the sea, W/m² | Infrared escaping to space, W/m² |
|---|---:|---:|
| Original reconstruction | 104.53 | 74.60 |
| Half the high ice | 118.65 | 97.89 |
| One tenth of the high ice | 135.87 | 154.53 |
| High ice omitted | 141.88 | 186.87 |
| High snow omitted, high ice retained | 104.71 | 74.63 |
| All clouds above the boundary omitted by level centre | 142.67 | 188.67 |
| Only clouds above the boundary retained by level centre | 119.51 | 75.00 |
| Clear sky | 196.15 | 215.42 |

Omitting the suspended high ice increased absorbed sunlight by **37.35 W/m²**
and outgoing infrared by **112.27 W/m²**. These shifts amount to 51% and 78%
of the original differences of 73.65 and 144.16 W/m². Comparing only the
changes from clear sky in each model gives 51% and 86%, because the models
already differed by 14.08 W/m² in clear-sky infrared escape.

The three layers contained 0.83, 37.27 and 67.87 g/m² of ice from the top
down in the spatial fields. Among the three experiments omitting ice from
one layer, the largest increase in sunlight absorbed by the sea came from
removing the ice near 67 km (15.73 W/m²). The largest increase in infrared
escape came from removing the ice near 85 km (48.30 W/m²).
Because the layers partly shield one another, the separate effects sum to
less than the change from omitting all three together.

With the ice present the sea received **35.98 W/m² less net radiation**,
while the atmosphere and surface together retained **64.06 W/m² more**.
The reduction in infrared escape exceeded the additional 48.21 W/m² of
reflected sunlight. The ice therefore reduced radiative heating at the
sea while reducing energy loss to space. The eventual surface temperature
depends on how the atmosphere and ocean respond.

With upper clouds omitted, the sea absorbed 142.67 W/m² in CM1 against
196.15 W/m² under clear sky. The corresponding ExoPlaSim estimates were
184.05 and 200.64 W/m². In CM1, lower liquid clouds alone reduced
absorption to 163.05 W/m². With lower ice and snow also present, removing
just the liquid raised it from 142.67 to 162.74 W/m². The effect of one
species depends on how much radiation the others already intercept.

### Giving ExoPlaSim the storm's upper clouds

In the reverse experiment, the 15-layer radiation calculation used global
air and lower clouds at the corresponding local time, with the Sun at the
angle saved by CM1. Each row exchanges only the named properties of the
top three layers. In-cloud mass means the amount per square metre of cloudy
area. The size comparison uses an estimate of the effective radius of
the crystals.

| Upper cloud properties from CM1 | Sunlight absorbed by the sea, W/m² | Infrared escaping to space, W/m² |
|---|---:|---:|
| None | 178.95 | 216.20 |
| Radius alone | 178.89 | 215.29 |
| Cloud cover alone | 177.18 | 205.87 |
| In-cloud mass alone | 146.44 | 145.94 |
| Cover and mass, retaining the original radii | 104.48 | 66.43 |
| Cover, mass and radius | 107.29 | 60.05 |
| Cover and mass, recalculating radii with the global size law | 117.18 | 77.33 |

Increasing cover had little effect on sunlight while the upper clouds were
thin. With the larger in-cloud mass, the same change in cover reduced solar
absorption by **41.96 W/m²**. The combined effect exceeded the sum of the
two separate reductions by 40.20 W/m². Crystal sizes mattered most once
the clouds contained substantial ice. In that regime the global size
estimate at the higher concentration let 9.89 W/m² more sunlight through
to the water than the sizes inferred from CM1.

The timing also mattered. Replacing the varying upper cloud properties with
their means reduced the two fluxes by another 12.81 and 15.35 W/m². Keeping
their variation in time but shuffling the alignment of the three upper layers
across the box changed either mean by less than 0.01 W/m². This tests spatial
alignment among the coarse layers at this site, where the top two had
nearly complete coverage under the maximum-overlap construction. It leaves
the arrangement of clouds within each layer uncertain.

### What the global model assigned to high cloud

ExoPlaSim diagnoses cloud fraction and assigns radiation a condensate amount
that decreases exponentially with height. Because the saved amount is zero
on clear steps, multiplying the mean amount by the mean fraction can count
those clear periods twice. The [earlier nominal estimates](open_moon_matched.md#where-the-condensate-differed)
were 0.75 g/m² before multiplying and 0.33 g/m² afterwards. Recomputing the
height profile from the interval air state, then weighting it by the saved
cloud fraction, gave **0.65 g/m²**. Even with full cover at each level the
reconstructed formula assigned just 2.09 g/m². Using the [alternative
estimate based on rising air](open_moon_columns.md#condensate-at-each-level)
on the same global columns gave 0.36 g/m² at the saved fractions.

These estimates concern one site's optical inputs. The global model
calculates the water precipitated and the water used for radiation separately.
Neither formula follows the crystals through their formation, transport,
settling and sublimation. The amount of water passing through the condensation
calculation therefore gives a weak constraint on the amount visible to
radiation at any instant.

## Water conservation on unequal layers

The original CM1 storm gained the equivalent of **0.209 mm of water per
24 hours** through numerical adjustments, including 0.208 mm of vapour.
The vapour adjustment averaged 0.344 mm per 24 hours in the morning and
0.370 after midnight. During the afternoon ice maximum it averaged less than
0.000001 mm per 24 hours. The net adjustment peaked at a different
local time from the afternoon ice. Corrections at different heights can
cancel in the total, and earlier additions could affect later storms.

The [CM1 correction](../../notes/cm1.md#water-conservation-on-unequal-layers)
sets negative mixing ratios to zero and rescales positive values to preserve
the sum of density times mixing ratio. On layers from 100 to 2,000 m thick,
a unit change in that product corresponds to twenty times as much water
in the thickest layer as in the thinnest. Correcting a deficit high up while
taking compensating vapour from shallow layers near the sea can thus add
water to the column.

In a separate calculation each of the 60,416 saved columns received just
the prescribed vapour tendency for 78 seconds. Running the original compiled
correction on those inputs gave a mean addition equivalent to **0.2248 mm
per 24 hours**. Assigning equal thickness to all levels in the accounting
gave −0.0004 mm per 24 hours. Including thickness in the rescaling ratio in
double precision reduced the maximum absolute column error below
0.000000001 mm per 24 hours.

In the isolated 78-second calculation, the equivalent of 0.259 mm per 24
hours of the 0.264 mm per 24 hours of unmet drying occurred at 20–60 km.
Repeating with 39 and 156 seconds gave net additions of 0.2246 and 0.2251 mm
per 24 hours in double precision. The original hourly totals combine
heights. The isolated calculation omits other simultaneous tendencies, so
its vertical breakdown is an estimate of susceptibility. An exact attribution
requires recording the state on both sides of the correction in the storm.

## Implications for the next comparison

A correction for the stretched grid needs to conserve water and account
for where the compensating removal occurs. A thickness-weighted rescaling
can preserve the integral while drying the lower atmosphere to offset an
impossible demand aloft. In the isolated test the compensating removal below 20 km
rose from 0.038 to 0.253 mm per 24 hours. An alternative is to limit the
prescribed drying locally when vapour runs out and account for the unmet
transport separately. The [comparison using reconstructed inputs](open_moon_ice_residence.md#where-the-water-correction-acts)
quantifies the compensating removal under both treatments.

The [subsequent ice budget](open_moon_ice_residence.md#how-long-suspended-ice-persists)
estimated turnover times of 24 and 63 Earth hours near 67 and 85 km.
Continued growth and transport sustained the cloud well beyond these
times. Using those processes and cloud cover from one measurement day
in the other day's radiation calculation reduced both differences, with
the largest infrared effect near 85 km. Both ice multipliers remain at one.

## Sampling and verification

- The [storm calculation](open_moon_matched.md#experiment-and-verification)
  used Morrison microphysics and the continuation limiting negative gas
  absorption. Both radiation sources matched that build by SHA-256. With
  effective radii reconstructed from particle mass and number, the mean
  absolute errors against the selected columns were 0.027 W/m² for solar
  absorption and 0.005 W/m² for infrared escape. The complete three-hourly
  storm record averaged 104.38 and 74.65 W/m². Weighting the partial layer
  by pressure or by geometric thickness gave 106.12 g/m² of suspended ice
  to two decimal places in both cases. Dividing boundary layers
  by pressure thickness or choosing levels by the midpoint of their two
  boundary pressures changed either ice-removal result by less than 0.13 W/m².
- In ExoPlaSim, 472 intervals of 71.5 hours at six cells supplied 2,832
  air states. The humidity estimate averages the two endpoints, following
  the [year-file convention](../../python/climate/gcm/year_files.py).
  Using 11 solar angles per interval gave 175.62 and 216.29 W/m² against
  178.02 and 218.80 W/m² in the original run. For the exchange tests each
  of the 59 storm solar angles was paired with 1,024 latitude-weighted
  samples from within 18.16° of the corresponding local time.
  Narrowing the window to 6° with 256 samples changed either result with
  all three properties exchanged by less than 0.34 W/m².
- For each coarse layer and time, the calculation takes the maximum cloud
  fraction among overlapping levels with suspended ice in each column,
  then averages over the 1,024 columns. Dividing the mean ice path by this
  fraction gives the in-cloud amount. At fixed mean paths and sizes, using
  mean fractions interpolated to the three layer centres in place of the
  mean maxima increased the solar and infrared fluxes by 6.40 and 5.63 W/m².
- The radius estimate for ExoPlaSim divides the sum of ice mass by the sum
  of mass per unit radius. Over all samples the radii were 7.96, 29.10 and
  54.77 µm from the top down. The calculation used a minimum of 5 µm, while
  CM1's radiation routines used a temperature estimate for small crystals
  in cloudy air. Crystals at or below 5 µm accounted for 0.163 g/m², all
  in the highest layer.
- The original forcing file was recovered byte for byte. The [numerical
  record](../validation/open_moon_high_ice.json) identifies the inputs,
  solver builds, controls and scripts in the lab archive
  `agents/high_ice_20261213_Z7kCAQZZ`. The [source comparison](open_moon_matched.md)
  documents the Terluna context. The calculations used the existing lab
  case throughout.
