# Vapour supply and precipitation over a 310 K ocean

14 December 2026 · [Numerical record](../validation/steam_transport.json) · [Cloud growth](steam_growth.md) · [Waterworld study](waterworlds.md)

**A column of pure steam can sustain high ice through a
24-hour cycle while conserving water.** With a precipitation radius of
0.5 mm and collection by rain and falling ice switched off, the
ice layer receives a net 1.60 kg/m² of vapour per day. The
[earlier estimate](steam_growth.md) required 1.13 kg/m² per day
to maintain a thinner cloud. The net supply now replaces
1.60 kg/m² of settling ice each day. New ice stops forming for
2½ to 3 hours in the late morning, yet enough remains aloft
to last through the afternoon. The minimum averages 48 g/m²,
compared with 24 g/m² in the earlier calculation.

**How much liquid cloud survives the rain determines whether this
case warms or cools.** With complete cover, a 310 K ocean
and a precipitation radius of 0.5 mm, the planet loses
13.4 W/m² when precipitation passes through cloud with
collection switched off. When falling particles collect a
tenth of the cloud particles in their geometric paths, the planet
gains 7.0 W/m². Each result averages the last three days of
two runs that sample different wavelengths and light paths.
Both examples sustain high ice.

The previous two-layer calculation gave a gain of 2.8 W/m²
under the same illumination. It removed falling particles as
they left each cloud and restored the gas externally. Following
them through the atmosphere changes how much light they intercept
and how much water returns to the clouds.

![Evaporation of rain adds to the rising vapour below the liquid cloud. High ice persists through the afternoon for all three precipitation sizes.](../validation/steam_transport.svg)

The result describes a possible circulation. At each pressure
level, the model requires the rising vapour to replace the mass
falling through it. The ocean supplies evaporation and stays at
310 K even when it loses energy. The experiment tests whether
enough water can reach the ice layer under those conditions.
The actual upward motion and the fraction of the planet covered
by cloud remain uncertain.

## Where the water comes from

At the ocean surface, 2.85 kg/m² of water evaporates per day
in the 0.5 mm case with collection switched off. Rain evaporating
below the liquid cloud adds a net 0.40 kg/m² per day to the
rising vapour. The total flux at the base of the liquid cloud is
therefore 3.25 kg/m² per day, part of it recycled.

Each upward flux of vapour equals the downward mass flux of
falling water at that level. The fluxes in kg/m² per day refer
to the ocean area. The last column uses ice cloud area for the
difference between the two fluxes at the base and top of that
cloud.

| Particle radius | Ocean | Liquid base | Liquid top | Ice base | Ice top | Net supply per m² of ice cloud |
|---|---:|---:|---:|---:|---:|---:|
| 0.3 mm | 2.87 | 3.15 | 3.16 | 3.10 | 0.74 | 1.95 |
| 0.5 mm | 2.85 | 3.25 | 3.22 | 2.28 | 0.34 | 1.60 |
| 1.0 mm | 2.94 | 3.36 | 3.31 | 1.80 | 0.26 | 1.27 |

For 0.5 mm precipitation, dividing the upward flux by the saturated
vapour density at 10 Pa gives a speed of 0.23 m/s at the cloud base.
The settling calculation uses the mean density within the layer,
which gives 0.26 m/s. About 85% of the vapour reaching the layer
condenses there on balance. At dawn the mean suspended ice mass is
341 g/m², so the layer replaces several times that amount
during a day.

The power needed for ocean evaporation is 79.57 W/m². The ocean
receives 66.15 W/m² of net radiation, leaving a deficit of
13.42 W/m². Maintaining 310 K would require an equivalent
heat supply to the ocean. The difference between that deficit
and the planetary heat loss is the change in atmospheric
enthalpy over the sampled days. Melting ice higher up absorbs
about 12.6 W/m². The calculation already accounts for this in
the heat transported across the freezing level.

As a check on the surface exchange, the [Hertz–Knudsen relation,
equation 2.15](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/dynamics-of-hygroscopic-aqueous-solution-droplets-undergoing-evaporation-or-vapour-absorption/0E725F750BC6AB7AE7DE368654A850F2)
at equal liquid and vapour temperatures gives a mean pressure
deficit of 0.031 Pa below saturation for the reference evaporation
rate and unit evaporation and condensation coefficients. Choosing
0.01 for both coefficients increases the deficit to 3.1 Pa, against
a saturation pressure of 6,231 Pa. This estimate concerns exchange
at the interface. The energy required to evaporate the water and
its transport through the atmosphere are separate constraints.

## How much the clouds cool the planet

Small falling particles spend longer between the clouds, and for
a given mass they intercept more light. From the 1 mm to the
0.3 mm case, the mean mass of ice falling through the gap rises
from 0.18 to 1.39 kg/m² of ocean. The planet absorbs 24.4 W/m²
less sunlight while emitting 4.3 W/m² less heat. The difference
accounts for the stronger cooling with smaller particles.

In this size comparison, falling particles pass through the clouds
with collection switched off. The two runs for each size use
independent sets of wavelengths and ray paths. Daily minima
refer to the lowest half-hourly reading each day. The table
averages the final three days of each run. Heating is positive
when the ocean and atmosphere gain energy. The last column gives
the fraction of cloud cover that would balance the heat budget
if the rest of the planet had [clear steam](steam_shell.md) gaining
50.41 W/m². The area weighting is the same for absorbed sunlight
and emitted heat.

| Radius | Afternoon ice minimum, g/m² | Sun absorbed, W/m² | Heat emitted, W/m² | Net heating, W/m² | Cover for balance |
|---|---:|---:|---:|---:|---:|
| 0.3 mm | 101.5 | 163.0 | 189.9 | −26.9 | 65% |
| 0.5 mm | 48.0 | 179.1 | 192.5 | −13.4 | 79% |
| 1.0 mm | 33.2 | 187.4 | 194.2 | −6.8 | 88% |

The [prescribed liquid-only example](steam_clouds.md) gave an
ocean temperature near 320 K for 45% cover, close to the [published
319 K](steam_density.md). Applying 45% cover to the present
columns leaves the planet gaining **15.6 to 24.7 W/m² at 310 K**. These are
conditional estimates at one temperature. A prediction of the
equilibrium would require estimates of how cloud coverage and
particle sizes vary with the climate, especially during daylight.

## What changes the sign of the heat balance

### Collection by precipitation

The reference case lets cloud particles merge with one another
and permits evaporation of falling particles. It omits collisions
between those two populations. When falling rain collects cloud
droplets it transfers their water into faster, larger particles.
The cloud can then reflect much less sunlight even though its
water remains in the atmosphere until it falls out or evaporates.

![With 0.5 mm precipitation, raising collection efficiency reduces liquid cloud mass and changes net cooling to heating.](../validation/steam_collection.svg)

The following comparisons use the first set of radiation samples
at 0.5 mm. Each changes one assumption over the same six days,
starting from the same cloud and precipitation profile. The table
averages the final three days of each run. Cloud masses refer
to layer area and powers to ocean area.

| Case | Liquid, g/m² | Ice, g/m² | Sun absorbed, W/m² | Heat emitted, W/m² | Net heating, W/m² |
|---|---:|---:|---:|---:|---:|
| Reference | 212.9 | 215.1 | 178.3 | 193.3 | −15.0 |
| Falling particles transparent | 272.6 | 161.6 | 178.8 | 194.7 | −15.9 |
| Collection efficiency 0.10 | 129.7 | 213.2 | 198.8 | 193.0 | +5.8 |
| Collection efficiency 0.50 | 49.0 | 207.2 | 232.9 | 193.0 | +39.9 |
| Cloud evaporates first | 188.2 | 214.8 | 183.6 | 193.1 | −9.5 |

For each cloud particle size, the collection rate is the number
of falling particles per unit volume times their relative speed,
the collision cross section and an assumed collection efficiency.
An efficiency of 0.10 retains a tenth of the encounters predicted
from geometry. It applies to both clouds. This transfers
0.075 kg/m² per day from cloud droplets to rain,
leaving just 130 g/m² suspended on average. The mean ice
mass changes by only 1.9 g/m². With thinner liquid
cloud the planet absorbs 20.5 W/m² more sunlight, enough to
reverse the sign even under complete cover.

With the second set of samples the same collection efficiency
changes a loss of 11.9 W/m² to a gain of 8.1 W/m².
Both tests use assumed collection efficiencies. The fraction of
encounters leading to capture in steam remains uncertain.

When precipitation is transparent, the liquid cloud thickens
while the upper cloud loses ice. With these adjustments, the
mean cooling changes by about 1 W/m². If the available heat
evaporates cloud particles first, the liquid cloud thins and
the planet still loses 9.5 W/m².

### Cloud formation or immediate precipitation

The next comparison redirects new condensate to precipitation
at the moment of formation in one or both layers. The water
continues to fall, interact with radiation and evaporate.
These four cases start clear, with 0.5 mm precipitation and
zero collection of suspended particles. They use seven days,
36 radiation updates per day and 25-second steps for water
transport. Each radiation update samples about 1,024 wavelengths
per spectrum with 12 paths each, using the same seven sample
seeds as the first set. The means cover days five to seven.

| Suspended layers | Liquid, g/m² | Ice, g/m² | Sun absorbed, W/m² | Heat emitted, W/m² | Net heating, W/m² |
|---|---:|---:|---:|---:|---:|
| Liquid and ice | 194.4 | 204.8 | 181.1 | 191.6 | −10.4 |
| Liquid only | 98.8 | 0.0 | 241.0 | 265.7 | −24.7 |
| Ice only | 0.0 | 202.7 | 249.8 | 191.6 | +58.2 |
| Neither | 0.0 | 0.0 | 298.2 | 266.3 | +31.9 |

With liquid cloud present, keeping ice suspended reduces cooling
by 14.2 W/m². The planet emits 74.1 W/m² less heat and absorbs
59.8 W/m² less sunlight as both clouds adjust. With ice
alone the planet gains 58.2 W/m². The last row still includes
falling water, which distinguishes it from clear steam. These
differences compare the four seven-day runs with one another.
The sampling and initial states differ from the six-day runs.

## How the column conserves water

The earlier [steam cloud calculation](steam_growth.md) supplied
vapour externally wherever the atmosphere cooled and removed
settling particles from the two cloud layers. Here each falling
particle population supplies water to the next layer down. The
ocean exchanges water and energy with the bottom layer. No water
crosses the top at 0.01 Pa.

The gas initially follows the saturation curve over a 310 K ocean.
The [spherical radiation calculation](steam_shell.md) uses the
solar reference spectrum at one astronomical unit, 1,361 W/m²
normal to the rays, an ocean radius of 3,760 km, surface gravity
of 2.3 m/s² and zero escape. Cloud formation is confined to two
pressure intervals. In the initial profile, the liquid layer
from 794 to 631 Pa centres on 275.2 K at 132 km, and the ice layer
from 10.00 to 7.94 Pa centres on 230.0 K at 383 km. Condensate
formed elsewhere joins the falling precipitation immediately.

### Water moving in opposite directions

Each pressure interval contains a fixed total mass W of vapour,
cloud and precipitation, per square metre of ocean. For a shell
of area A times the ocean area and local gravity g, W = A Δp/g.
The calculation fixes A and g at their initial values in the
mass budget and uses 29 layers up to 7.94 Pa. The remaining gas
above that pressure forms one volume for transport. Its 29
radiative layers share the same temperature excess and condensed
mass fraction. The bottom sublayer sets the speed and mass per
unit depth at the outlet.

Pure steam supplies the gas pressure. As particles take up some
of the weight between two pressure levels, the vapour inventory
falls and the distance between those levels contracts at saturation.
The radiation calculation updates heights, gas mass and emission.
A layer that exhausts its condensate can warm above saturation.
The calculation expands the gas according to its temperature
and retains the original absorption cross sections per molecule.
The reference areas used for transport neglect the change
in gravity as the column contracts.

At each interface a downward mass flux F of precipitation and
settling cloud requires the same upward mass flux of vapour to
keep W fixed. The upward speed w follows from the vapour mass,
the depth of the layer and the downward speeds of particles
relative to the gas. Specifically, for vapour mass G, particle
masses m and terminal speeds v, the approximation solves

```text
G w = Σ m max(v − w, 0)
```

Dividing either side by the depth gives F. Cloud particles slower
than the rising vapour stay in their layer. With the vapour and
particles moving in opposite directions, the net vapour supply
to a layer is the upward flux at its base minus that at its top.
Evaporation of falling particles can increase the upward flux
with height. The model calculates a circulation consistent with
mass balance. An independent solution for pressure gradients and
momentum would be needed to test the actual ascent.

### Heat, condensation and evaporation

The heat budget uses the difference between vapour and condensate
enthalpies in pure steam, following the energy accounting discussed by
[Ding and Pierrehumbert](https://arxiv.org/pdf/1608.03216#page=10)
and [Tan and colleagues](https://arxiv.org/pdf/2111.15265#page=2).
At fixed pressure the layer enthalpy relative to saturated vapour
is X = E − L M. Here M is the combined cloud and precipitation
mass, L the local latent heat and E the sensible heat of vapour
above saturation. Phase adjustment leaves either M or E equal
to zero.

At an interface, the two equal mass fluxes have the same
gravitational potential. Their net upward energy flux J is F
times the latent heat at the interface plus F times any excess
sensible heat per kilogram of the rising vapour. For net radiative
loss Q, the time derivative of X is

```text
dX/dt = J at the base − J at the top − Q
```

As ice crosses the melting region, the change from sublimation
to vaporisation enthalpy accounts for the heat of fusion.
After transporting the particles the calculation partitions
the updated X between condensate and warmer vapour. A decrease
in condensate removes water from cloud and precipitation in
proportion to their masses in the reference case. After the
last particle evaporates, the heat capacity of steam determines
the temperature rise. Kinetic energy and horizontal heat transport
are omitted.

Cloud particle number, growth by condensation, mergers and
settling follow the [earlier particle calculation](steam_growth.md).
The reference case produces 31.6 billion droplets and 10 billion
ice particles per kilogram of new cloud water, with a merger
efficiency of 0.10. Cloud particles leaving a layer join the
precipitation in the next layer down.
For falling particles the radius stays fixed across the melting
transition. New mass changes the number of these particles
implicitly. Their size distribution and breakup remain open.

### Radiation and numerical checks

Sunlight varies as a half sine over 12 hours followed by 12 hours
of darkness, preserving the daily mean irradiance. The angles
of the rays retain the spherical distribution throughout daylight.
Liquid and ice share the entire column. The calculations sample
a temporal cycle with prescribed coverage, independent of any
assumed rotation rate.

The light paths include cloud and falling particles together.
When either population could scatter a ray the choice is weighted
by their separate scattering optical depths. Cloud absorption,
scattering and the angle distributions are interpolated in log
effective radius from the [sphere calculations](steam_clouds.md).
Falling ice and rain use the [large particle approximation](steam_growth.md).
With precipitation excluded from the cloud layers, the extended
calculation reproduced the prior radiation routine at the tested
interfaces for each of the three sizes.

For each precipitation size, the first calculation began with
clear steam. From the end of day eight, two calculations
of six days each used 48 radiation updates per day, 20-second
water transport steps and seven sets of about 1,280 wavelengths
per spectrum, cycling through them with 10 paths per wavelength.
The incident power is integrated over each half hour. The
means below cover days four to six of each calculation.

| Radius | First sample, W/m² | Second sample, W/m² | Mean difference from preliminary scattering rule, W/m² |
|---|---:|---:|---:|
| 0.3 mm | −27.82 | −26.07 | +0.04 |
| 0.5 mm | −14.96 | −11.88 | +0.15 |
| 1.0 mm | −7.95 | −5.70 | −0.26 |

A preliminary rule counted gas scattering twice when selecting
between suspended and falling particles. A test with a known
mixture reproduced the error. The corrected rule selects between
particles using only their two scattering depths after the gas
choice. Repeating the six-day integrations from identical day-eight
states changed the three-day means by at most 0.88 W/m²
across the six pairs. The comparison above uses the corrected
rule for both samples. The initial states and the following
time-step diagnostics come from the preliminary calculation.

- At 0.5 mm, halving the time steps from 45 to 22.5 minutes for
  radiation and from 30 to 15 seconds for transport changed heating
  by 3.0 W/m² with one spectral sample and 2.0 W/m² with another.
  Changing the spectral sample and path count at fixed time
  steps changed heating by 7.5 to 8.5 W/m². The main comparison
  therefore alternates independent wavelength sets. Replaying
  the same heating history with 7.5-second transport steps changed
  either cloud mass by less than 0.05 g/m².
- Four new radiation samples along each final day of the first
  set used 12 two-hour bins, 3,072 wavelengths per spectrum
  and 32 paths per wavelength. Mean heating differed from the
  original final day by up to 1.9 W/m². Sample standard deviations
  ranged up to 0.54 W/m². These checks keep the cloud trajectories
  fixed.
- Tests covered a prescribed steady mass flux, heating of pure
  vapour, condensation at each level, the melting transition,
  collection, and a separate solution for the vapour speed.
  Across 178 daily budgets and 7,952 radiation intervals,
  residuals in the individual cloud, precipitation and vapour
  budgets stayed below 10⁻⁹ kg/m². The daily energy residual stayed
  below 10⁻⁸ W/m². Conservation checks the accounting within the
  stated assumptions.
- During the final three days of each reference run, the largest
  excess temperatures above saturation are 15.3 K in the volume
  above 7.94 Pa and 1.5 K in the layers beneath it. Over the same
  days the change in thickness due to particle loading alone moves
  the 7.94 Pa level by up to 8.5 km. Resolving the top
  volume and updating absorption as the gas warms would test this
  approximation.
- The [numerical record](../validation/steam_transport.json)
  identifies the inputs, calculation scripts, samples and
  conservation checks. The research archive is
  `agents/steam_transport_20261214_woq0yX2J`. One GEEKOM worker
  used 1,373.90 seconds across the column calculations, checks
  and an initial attempt that stopped during input lookup.
  The 35 local Python tests and six tests with archived radiation
  inputs on GEEKOM passed. The experiment used zero hours of
  global or storm simulation.

## What would constrain the climate

The two radiation samples agree on the direction of the change
when falling particles collect cloud water. The next physical
constraint is the fraction of droplets that rain and melting
ice actually capture, given their sizes and relative speeds.
The vertical water budget can sustain high ice in these columns.
To infer a temperature for the planet also requires the fraction
of the sunlit area where the liquid cloud survives.

The [collection study](steam_capture.md) estimates the fraction
of cloud droplets that collide with rain and the fraction that
merge. It compares the original rates of ice production with
the amount of ice falling particles could intercept.
