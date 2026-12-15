# How breaking waves change oxygen uptake and mixing depth

15 December 2026 · [Numerical record](../validation/wave_mixing.json) · [Earlier energy estimates](breaking_waves.md) · [Ocean model guide](ocean_models.md)

**Waves mixed the surface water much more deeply, yet the water
below 100 m could end up with less oxygen.** In a fresh ocean at
1.50 m/s² under a steady 5 m/s wind, including waves raised the
oxygen absorbed in 59 days from 45 to 63 g/m². By day 896 the
water below 100 m contained **32 g/m² with waves and 55 g/m²
in the control**. As the surface layer mixed, the water just
beneath it became more resistant to stirring by currents.

On the Open Moon, a day of wave stirring could make a substantial
difference to the fresh Near-side Sea. Much of the salt water in
the South Pole–Aitken basin was already susceptible to overturning
in the saved profiles. Both results concern the redistribution of
surface water. The Earth comparisons below leave the absolute
rates of bubble and spray production uncertain.

![Daily tracer depth over 59 days and the change in oxygen below 100 m over 896 days under steady winds of 5 and 10 m/s.](../validation/wave_mixing.svg)

## Where the oxygen goes

The [earlier surface experiment](waterworld_oxygen_depth.md#what-controls-exchange-at-the-surface)
supplies the control. Fresh water initially free of oxygen warms
with depth from 275 K toward 276.4 K over a scale of 35 m. In this
range warmer water is denser. The air at 275 K supplies 8,000 Pa
of molecular oxygen (O₂) and saturated water vapour throughout.
Daylight pulses repeat every 29.5 days, averaging 10 W/m² with
an absorption depth of 5 m. A [net infrared loss](waterworld_oxygen_depth.md#heat-and-transport)
of 10 W/m² at 275 K varies with the change in blackbody emission.
The surface also exchanges sensible and latent heat. The column
ends at 400 m with zero flux across its base.

For each steady wind the control includes gas exchange through
the surface, mixing by shear and convection, and background
diffusion of 10⁻⁵ m²/s. The paired calculation adds wave stirring,
oxygen from rising bubbles and heat exchange with returning
spray. The steady-wind calculations use fixed wave spectra. All inventories are grams
of O₂ per square metre, integrated from the stated depth to 400 m.

| Wind | Waves | Total at 59 days | Below 40 m | Below 100 m | Total at 896 days | Below 40 m | Below 100 m |
|---|---|---:|---:|---:|---:|---:|---:|
| 5 m/s | Off | 45.23 | 0.560 | 0.000011 | 333.7 | 204.3 | 55.5 |
| 5 m/s | On | 62.94 | 0.567 | 0.000011 | 284.8 | 134.1 | 32.3 |
| 10 m/s | Off | 121.12 | 32.35 | 2.59 | 768.1 | 582.1 | 309.3 |
| 10 m/s | On | 153.17 | 38.28 | 3.29 | 780.1 | 584.6 | 303.8 |

At 10 m/s the extra 12 g/m² absorbed over 896 days accumulated
mainly in the upper 40 m. Oxygen from bubbles partly displaced
direct uptake as surface water approached saturation. In the
59-day test on the standard grid, switching on bubble transfer
with wave stirring and spray already active supplied 23.36 g/m²
through bubbles but increased the total by only 11.69 g/m².

The [earlier 896-day calculation](wave_exchange.md#oxygen-beneath-the-water-moons-surface)
gave 0.427 g/m² below 100 m with fixed diffusion and a transfer
speed of 0.10 m/day. Here even the controls have variable mixing
and transfer speeds averaging 0.52 and 0.87 m/day. Only comparisons
within each matched pair isolate the added wave processes.
The [551 km tidal experiment](waterworld_tides.md) concerns a
different circulation and lower boundary.

## Why the result changes with time

At 5 m/s, stirring weakened the density gradient near the
surface while strengthening it farther down. At 13.1 m the
mean squared buoyancy frequency, a measure of resistance to
vertical displacement, increased from 1.0 × 10⁻⁷ to 9.2 × 10⁻⁷ s⁻².
The model limits mixing by shear according to the power available
to move water against that gradient. The resulting mean diffusivity
from shear and background mixing at 13.1 m fell from 0.00230 to
0.000025 m²/s. Wave stirring added only 1.3 × 10⁻⁸ m²/s there.

To separate the effects, the calculation saved the mixing rates,
convective adjustments and gas exchange conditions at each time
step. Replaying oxygen transport under all 16 combinations of
the two histories for four processes reproduced both endpoints.
The table changes one process at a time in sequence. The middle
rows diagnose the effect of changing a rate while keeping the
temperature histories fixed. The increments depend on the order.

| Processes taken from the wave case, cumulatively | O₂ below 100 m after 896 days at 5 m/s (g/m²) | At 10 m/s (g/m²) |
|---|---:|---:|
| None | 55.5 | 309.3 |
| Add wave stirring | 79.1 | 334.1 |
| Replace shear mixing as the density gradient changes | 35.0 | 292.8 |
| Replace convective adjustments | 32.4 | 292.8 |
| Replace surface transfer, solubility and bubble supply | 32.3 | 303.8 |

**The sign at 10 m/s depends on the shear calculation.** The
reference allocates 15% of the water friction velocity cubed
times water density to mixing by shear, distributed over a 60 m
depth scale. In matched 896-day pairs on the standard grid,
changing this fraction reversed the effect at 10 m/s.

| Shear allocation | O₂ below 100 m at 5 m/s, control → waves (g/m²) | At 10 m/s, control → waves (g/m²) |
|---|---:|---:|
| 3% | 8.3 → 4.4 | 87.8 → 57.3 |
| 15% | 53.9 → 32.3 | 308.3 → 303.7 |
| 75% | 223.8 → 203.3 | 789.9 → 826.0 |

At 5 m/s waves reduced the inventory under all three allocations.
These deliberately wide tests measure
sensitivity. Predicting a world requires the vertical distribution
of the work done by currents.

## How long the stirring lasts

A fresh dose of tracer marks the top metre every 24 hours.
The mixing depth extends from the surface down to the first
departure of 5% from the surface concentration at day's end.
On the finest grid the median was **4.46 m at 5 m/s and 12.85 m at
10 m/s**. Changing the tolerance from 2% to 10% gave 3.58–4.91 m
and 10.74–14.48 m. A depth within the initial metre describes
a concentration gradient within the dose.

The [13.1 m target](breaking_waves.md#work-needed-to-mix-the-surface-layer)
comes from doubling deep uptake in the earlier fixed-diffusion
example. The 5% criterion extended that deep on zero of 59 days at 5 m/s
and 27 of 59 at 10 m/s. On average **0.0016% and 32.8%** of
each new dose moved below 13.1 m, compared with 44% and 77% of
the tracer released on the first day and left for 59 days.
The older tracer records cumulative transport.

To follow the waves after the wind subsided, a separate wave
calculation reduced the wind to zero between hours 24 and 25.
After a day of steady forcing in the water column, the next
24 hourly spectra supplied the residual wave energy. With an
initial wind of 10 m/s the significant wave height fell from
1.69 to 0.49 m over that day. The new dose mixed through 8.84 m,
compared with 0.44 m if wave forcing ended immediately. Doses
renewed every six hours mixed through 5.50, 3.69, 2.63 and
2.35 m in succession. At 5 m/s the corresponding daily depths
were 2.65 and 0.46 m. Daily comparisons use the doubled grid. These tests measure mixing while waves
decay. The turbulence calculation responds instantly to each
spectrum, so the lifetime of turbulence after breaking ceases
remains open.

With 10 m/s winds one day in three, including the residual
waves increased the count of days reaching 13.1 m from 5 to 12
in 59 days. Oxygen below 40 m stayed near 4.9 g/m² in both
cases, compared with 38.3 g/m² under steady wind. The experiments
prescribe the developed spectrum on windy days and end the
residual forcing after one day. Changing the duty cycle also
changes the total wind energy.

## Gravity, air density and breaking

The [SWAN wave model](../../models/swan/README.md), version 41.51,
grew waves from calm for 48 hours over 100 km of open water
1,000 m deep. At a wind of 5 m/s, increasing gas density from
0.117 to 1.404 kg/m³ at 1.50 m/s² increased significant wave
height from 0.62 to 2.17 m. The gravity comparison below keeps
the thinner air and the same wind. The last column uses the
5% tracer criterion on the standard column grid over 59 days.

| Gravity (m/s²) | Wave height (m) | Komen loss (mW/m²) | Gas trapped (L/m² per day) | Median depth (m) |
|---:|---:|---:|---:|---:|
| 1.50 | 0.615 | 0.799 | 5.94 | 4.41 |
| 3.70 | 0.337 | 0.918 | 1.24 | 2.46 |
| 9.81 | 0.169 | 0.990 | 0.147 | 1.35 |
| 19.61 | 0.099 | 1.014 | 0.0146 | 0.87 |

Shorter waves concentrated the power nearer the surface at
higher gravity. The [Komen loss](wave_exchange.md#power-lost-from-the-waves)
supplies the power in these cases. Applying [Romero's equations](https://doi.org/10.1029/2019GL083408)
to the same low-gravity spectrum gave only 0.025 mW/m² at
5 m/s and a median depth of 1.14 m. At 10 m/s the two estimates
were 9.37 and 4.87 mW/m², with depths of 12.82 and 12.48 m.
Both calculations use Romero’s estimate of gas entrainment
and one total loss at a time. Only the Komen formulation
determined the evolving spectra.

The [crest calculation](breaking_waves.md#the-threshold-for-entrainment)
estimates gas volume at surface pressure from the directional
spectra. The minimum crest speed scales with the fourth root
of gravity from 2 m/s on Earth. At 1.50 m/s² the threshold is
1.25 m/s. Keeping 2 m/s changed the estimated gas flux from
5.94 to 2.01 L/m² per day at 5 m/s and from 763 to 105 L/m²
per day at 10 m/s. Scaling the linear wave growth coefficient
by the gas density relative to 1.28 kg/m³ reduced the wave
heights to 0.50 and 1.20 m and gave 6.92 and 178 L/m² per day
at the lower threshold. This sensitivity tests an Earth-derived
source of small waves. Air density already affects the exponential
wind input.

## Bubbles, spray and heat

At 5 and 10 m/s the assumed [size distribution](breaking_waves.md#what-bursts-and-what-splashes)
gives **18 and 2,350 bubbles per square metre per second**.
Their surface radii span 60 µm to 10 mm. The available work against
buoyancy sets mean injection depths of 2.8 and 5.6 cm. Fractions
of 40%, 45% and 15% of the gas start at a quarter, one and three
times that depth. At each step during ascent the gas content
and pressure, including surface tension, determine the radius.
The calculation uses the surface oxygen concentration throughout
each path. Descent, coalescence and turbulent trapping remain
unresolved.

In oxygen-free water the gas-weighted rise times averaged 0.22
and 0.43 seconds. Only 0.45% and 0.84% of the injected oxygen
dissolved. At surface saturation the fractions fell to 0.033%
and 0.064%. Tripling travel time increased the 59-day bubble
contribution at 10 m/s from 23 to 55 g/m². Using an immobile
bubble surface reduced it to 7.8 g/m². These changes affect how
much oxygen dissolves within centimetres of the surface. Mixing
by water motions determines how much travels farther.

The bubbles that reach the surface produce film drops and jets
following [Deike and colleagues](https://doi.org/10.1029/2022AV000750).
For jets the default maximum bubble radius is 3 mm. Drops start
1 cm above the local surface moving upward at 1 m/s in still air.
Gravity and drag determine their flight, during which vapour
diffusion, heat exchange and salt concentration change the
evaporation rate. The mass balance separates water returned,
evaporated and still airborne after 60 seconds.

For a water surface at 275.25 K over initially oxygen-free water,
winds of 5 and 10 m/s give 16 and 2,086 g/m² of spray per day. Just
0.006 and 0.75 g/m² evaporate into saturated air at 275 K. In
the evolving 59-day columns, returning drops cooled the water
by 0.00012 and 0.043 W/m² on average. By comparison waves
increased mean upward heat transport through 13.1 m by 0.50
and 0.99 W/m². Only the sensible heat exchanged with returning
drops affects the column. Evaporation draws heat from both drops
and air. The column keeps its water mass and atmospheric state
fixed and omits oxygen exchange through spray.

At Open Moon gravity the separate 5 m/s wave calculation in
denser air gives a different scale. With air and water at
293.15 K and relative humidity of 80%, 6.34 kg/m² per day of
spray lost 35.9 g/m² by evaporation over fresh water (0.14 g/kg)
and 32.0 g/m² over salt water (35 g/kg). The corresponding
cooling was 0.46 and 0.41 W/m². Extending jet production up
to the capillary length raised the fresh spray mass to 17.5 kg/m²
per day. The warm cases approximate air as one gas for bubble
return. They illustrate sensitivity to humidity, salinity and
jet formation under specified conditions.

## What the Earth comparisons constrain

* In [bubble train measurements, tables 2 and 4](https://doi.org/10.1016/j.cej.2010.09.040),
  bubbles 3.6–4.2 mm across rose at 0.27–0.30 m/s in clean water
  and three sodium chloride solutions at 293.15 K. With the
  [drag and transfer laws](https://sintef.brage.unit.no/sintef-xmlui/bitstream/handle/11250/2719876/ChemEngScience_mass_transfer_seawater_postprint.pdf?isAllowed=y&sequence=2#page=5)
  for mobile surfaces, the calculated rise speeds were
  0.235–0.241 m/s and the liquid transfer coefficients were
  15–26% low. Calculated terminal speeds for six drops of
  diameter 0.1–2 mm agreed to within 8.2% with the
  [Gunn–Kinzer values](https://ceres.larc.nasa.gov/documents/STM/2013-05/13c-Cloud_group_20130506_CERES.pdf#page=30).
* In Earth air at 10 m/s the calculated whitecap fraction was
  0.804%. Two [fits to active whitecaps, equations 20–21](https://airsea.ucsd.edu/wp-content/uploads/sites/10/2019/06/2010_Kleiss_Melville-Journal_of_Physical_Oceanography_vol_40.pdf#page=17)
  give 0.024–0.027%. At 5 m/s the calculation gave 0.150%,
  compared with [about 0.02–0.05% near that wind speed](https://doi.org/10.1175/JTECH-D-24-0057.1).
  Wave age and the definitions of active area differ. As a
  sensitivity test, scaling the rate of gas-trapping events by
  the area ratios at fixed total loss reduced the water moon's
  10 m/s bubble input from 23.34 to 0.76 g/m² in 59 days.
  On the finest grid the median mixing depth changed by 0.04 m,
  similar to the effect of grid refinement.
* For three breaking waves, interpolating the early splash count
  from the two outer [air pocket areas](https://doi.org/10.1017/jfm.2023.379)
  predicted 331 drops for the middle event, 41% above the
  [observed 235 per metre of crest](https://doi.org/10.1017/jfm.2023.378).
  A second check places every bursting bubble at maximum crest
  height. At 1 m/s launch speed, 3.9 mL of injected gas at
  surface pressure per metre of crest would yield 839 crossings
  1 cm above that height, as many as the entire observed event.
  The calculation applies the 100 µm diameter cutoff at launch. The
  fraction actually bursting there is unknown. The estimated
  spray excludes direct impacts and wind stripping. Absolute
  production remains uncertain in both directions.

## What changes on the Open Moon

The [full-sun reference ocean with currents](wave_exchange.md#what-the-full-sun-ocean-already-includes)
supplied temperature and salinity at the end of year 62. A tracer
marked the upper 4 m before unstable layers mixed. The one-day
experiment follows the top 98 m as independent columns, transporting
density as a linear tracer. Wind speeds follow from the final
71.5-hour mean stress vector in each cell. The power and length
scales come from rescaling the [earlier Near-side wave spectra](breaking_waves.md#how-much-air-the-crests-trap)
at 95% sunlight to those speeds. The 251 spectra at 4.5–5.5 m/s
supply the reference. Wave height and length scale with speed
squared and power with speed cubed. The longer scale uses the
spectral peak. This tests sensitivity to added stirring in the saved
water profiles. Currents, weather and the original ocean turbulence
scheme remain outside the calculation.

| Basin | Fraction below 16 m after initial overturn | After a day with background diffusion | With wave stirring as well |
|---|---:|---:|---:|
| Near-side Sea | 23.44% | 23.44% | 32.72% |
| South Pole–Aitken | 46.06% | 46.52% | 46.87% |

Area averages include 238 of 241 Near-side cells (98.6% of basin
area) and all 155 southern cells. The saved freshwater calculation
approximates 0.14 g/kg by zero. The southern mean was 35.0 g/kg.
The extra **9.3 percentage points** in the Near-side Sea fell to
about 3.4 when stirring used just the shorter wave scale. In the
south the increment of about 0.36 percentage points is comparable
to sensitivity to vertical resolution. Initial overturn moved 46.06% of all
southern tracer below 16 m, accounting for 98% of the final
amount there.
The two basins differ in wind and temperature profiles as well
as salinity.

## Which measurement would help most

For deep oxygen, measure the turbulent transport of heat and
tracer immediately below the layer mixed by waves. Repeat the
same wind history with the ocean model’s turbulence scheme,
accounting for the energy already supplied by its surface
boundary. The critical comparison is how much the density
gradient strengthens there and how often currents erode it.
For spray, measure where bubbles burst relative to the crest
and separate their drops from those thrown by direct impact.
An increase in the estimated gas volume alone would leave both
questions open.

## Calculation and checks

SWAN used 50 cells, 300 s steps, 36 directions and 48 logarithmic
frequency intervals from 0.03 to 3 Hz multiplied by gravity relative
to Earth. The linear growth coefficient was 0.0015. The wave and
column calculations match wind speed. SWAN uses Wu drag, while
the ocean uses the earlier drag coefficient of 0.0012. Refining
space and time together, increasing frequency or direction
resolution, or doubling the upper frequency gave gas rates of
5.52–6.13 and 763–774 L/m² per day. Reconstructed heights agreed
with SWAN within 0.12%. These checks concern numerical sensitivity
within the chosen growth and breaking laws.

The column reserves power for submerging gas, creating interfaces
and launching drops before assigning 1% of the remainder to
mixing against stable density gradients. Half decays exponentially
with depth on the significant wave height. The other half uses
the larger of that height and the depth integral of wave drift
divided by its surface speed. Using the decay depth of the peak
wave alone for this second scale raised the median depth to
7.25 and 21.69 m. This prescription approximates the vertical
distribution of stirring. A three-dimensional flow would also
respond to wind direction, rotation and currents.

In each layer the smaller of a mixing-length estimate and the
diffusivity affordable at the local density gradient determines
wave mixing. The implicit step reduces wave mixing if work
against the updated gradient would exceed the allocation.
Mean work in the two finest 59-day cases was 0.40 and 0.76 µW/m².
The control's shear power is accounted separately. A coupled
model needs a common wind and wave energy balance before using
either estimate as a boundary condition.

Four original surface cases reproduced their archived diagnostics.
The new calculations start with 108 cells, 1,800 s steps and
48 bubble radii. For the principal 59-day pairs, the vertical and
time resolutions increase fourfold and the number of bubble radii
triples. The 896-day pairs and their transport replays double
all three where active. Mechanism and sensitivity tests use the
standard grid unless specified. Refining the grid increased the 896-day
control inventory below 100 m at 5 m/s from 53.9 to 55.5 g/m².
The wave case changed from 32.29 to 32.32 g/m². The [numerical record](../validation/wave_mixing.json)
includes independent checks of tracer conservation, heat and
oxygen inventories against integrated fluxes, and particle
mass balance.

Across the reported water columns the largest heat discrepancy
was below 10⁻⁷ W/m² and the largest oxygen discrepancy below
3 × 10⁻⁸ g/m². Each tracer inventory agreed to within 10⁻⁹ of
the dose. The first diagnostic exceeded the prescribed wave
allocation slightly at higher gravity under Romero loss. Repeating
those cases with the end-of-step limit removed the excess. The
Open Moon checks also account for tracer moved by initial
overturn. At eight subdivisions per layer and a 450 s step the
Near-side result differed by 0.03 percentage points from the
four-subdivision case at 900 s.

The [study record](../validation/wave_mixing.json) identifies the
source archives, SWAN builds and run digests. The private archive
at `/media/projectspace/world-crafting-research/agents/wave_column_20261215_d1YyBA2f`
includes the scripts, reduced outputs and replay instructions.
All trials and builds used **779 seconds on one GEEKOM worker**,
including four stopped trials and their successful replacements.
The global climate and circulation calculations remain unchanged.
