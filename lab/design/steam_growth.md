# Growth and loss of high ice above liquid clouds in steam

14 December 2026 · [Numerical record](../validation/steam_growth.json) · [Prescribed clouds](steam_clouds.md) · [Waterworld study](waterworlds.md)

**High ice can persist through the afternoon even when most of
the ice present at sunrise falls out within hours.** In one example over
a 310 K ocean, the suspended ice decreases from 244 g/m² at
sunrise to 24 g/m² an hour and a half after noon, then grows
again before sunset. Fresh ice replaces the particles
lost to settling. How much forms depends on how the steam cools
and how quickly vapour reaches the cloud.

In this example, liquid clouds alone cool the planet by 115.9 W/m²
relative to clear steam. When ice can also form above them, the
planet reflects an additional 24.1 W/m² of sunlight but emits
92.4 W/m² less heat to space. The two layers together therefore cool the
planet by **47.6 W/m²**, just short of the **50.4 W/m²** needed for
balance. Even under complete cover the net radiative heating is
2.8 W/m². The ocean temperature and vapour profile remain fixed.
Changing the production of new particles, the length of daylight
or the supply of ice can reverse the sign.

![Over a 24-hour cycle in steam, ice remains above the liquid through the afternoon. More new droplets, weak ice formation or a shorter cycle increase cooling beyond the 50.4 W/m² needed for balance.](../validation/steam_growth.svg)

The [prescribed liquid cloud](steam_clouds.md) gave a balance
near 320 K for 45% coverage, close to the [published 319 K](steam_density.md).
In the present liquid-only case, 43.5% coverage distributed evenly
over the cycle would offset the heat gain at 310 K. With the
reference ice supply, even 100% would fall short. The calculation
specifies the cloud heights and tests the supply. Predicting the
temperature still requires a physical estimate of how much cloud
forms in sunlight, how often the layers overlap and which particles
fall between them.

## How much ice can form

The [Open Moon calculation](open_moon_ice_residence.md) compared
the rate of supply with the rate at which ice left the cloud.
In pure steam, condensation removes the gas that supplies the
atmospheric pressure. The estimate here uses the local radiative
loss and latent heat to calculate a possible supply, with the
vapour profile restored externally. The Open Moon storm rates
and its nitrogen–oxygen atmosphere play no part in that estimate.

The [clear atmosphere](steam_shell.md) follows the saturation curve
above an ocean of radius 3,760 km under surface gravity of 2.3 m/s².
At one astronomical unit the solar irradiance normal to the rays is
1,361 W/m². The ocean stays at 310 K, with zero cooling by escape.
Both cloud layers cover the whole sphere. Each gram per square metre
of condensate refers to the area of its layer. Radiative powers
refer to a square metre of ocean, so conversion to a local rate
requires division by the ratio of the two areas.

| Layer | Temperature | Height | Thickness | Pressure from base to top | Area relative to ocean |
|---|---:|---:|---:|---:|---:|
| Liquid | 275.20 K | 131.6 km | 13.61 km | 794–631 Pa | 1.071 |
| Ice | 229.97 K | 383.1 km | 12.90 km | 10.00–7.94 Pa | 1.214 |

Start with the earlier example of 50 g/m² in each layer under
constant illumination. The effective radii are 10 µm for droplets
and 30 µm for ice. With both layers present, the following rates
compare the condensation needed to balance local radiative cooling
with the mass lost by settling through still vapour at fixed size.

| Layer | Radiative loss, W/m² | Condensation, g/m² per 24 h | Settling, g/m² per 24 h | Share needed to replace settling |
|---|---:|---:|---:|---:|
| Liquid | 6.79 | 219.27 | 3.54 | 1.6% |
| Ice | 42.42 | 1,063.53 | 338.51 | 31.8% |

The ice settles through its layer in about 3.5 hours. Condensation
could still replace it if roughly a third of the heat lost locally
came from vapour depositing as ice. This estimate applies to that
particular cloud mass and particle size. Both change as the cloud
grows, while the cloud itself alters how much sunlight the layer
absorbs and how much heat it emits.

## A day with both layers

During the first half of each cycle the column receives no sunlight.
During the second half the incident power follows a half sine wave
with a peak of π times the daily mean. The angular distribution
of the rays stays fixed. The 24-hour cycle tests the response to
varying intensity at a given mean power. It omits changes in
solar angle, planetary rotation and transport between the day
and night sides.

Starting with clear steam, the two layers approach a repeating
cycle in 11 days under the reference assumptions below. In the
last cycle, droplets evaporate as sunlight heats the liquid layer.
Most of the ice loss comes from settling. Ice peaks at dawn, with liquid
reaching its maximum about two hours later.

| Water per unit layer area, g/m² | Liquid | Ice |
|---|---:|---:|
| At sunrise | 315.1 | 244.4 |
| Minimum during the cycle | 83.8 | 23.6 |
| At sunset | 102.3 | 103.2 |
| Formed in 24 h | 284.8 | 1,168.3 |
| Evaporated or sublimated in 24 h | 227.4 | 38.5 |
| Settled out in 24 h | 57.4 | 1,129.9 |

The ice layer contains 1.086 kg/m² of vapour in the prescribed
profile. Even after sublimation returns 0.038 kg/m² to the vapour,
the ice lost by settling in a day exceeds that entire inventory.
Sustaining the cycle therefore requires a net supply from outside
the layer of about 1.13 kg/m² per day, equivalent to 1.37 kg/m²
per day over the smaller ocean area. The water budget closes for
the suspended particles with those sources and losses. The rate
at which the atmosphere can deliver the vapour remains open.

### Why less ice can initially warm the planet

The percentage below specifies how much of the **instantaneous
radiative loss in the ice layer** is balanced by ice formation.
The absolute loss changes with the cloud. The liquid layer keeps
its full supply and both layers can evaporate when heated. The last
three columns give daily means relative to a clear atmosphere.

| Share for ice | Minimum to maximum ice, g/m² | Less sunlight absorbed, W/m² | Less heat emitted, W/m² | Cooling, W/m² |
|---:|---:|---:|---:|---:|
| 100% | 23.6–244.4 | 143.20 | 95.61 | 47.58 |
| 60% | 21.7–150.8 | 135.01 | 93.10 | 41.91 |
| 40% | 19.6–101.0 | 129.53 | 89.27 | 40.26 |
| 25% | 15.6–60.6 | 122.32 | 80.04 | 42.28 |
| 10% | 5.7–15.5 | 114.28 | 40.60 | 73.68 |
| 3% | 0.5–1.0 | 118.16 | 6.10 | 112.06 |
| 0% | 0 | 119.07 | 3.17 | 115.90 |

Reducing the share from 100% to 40% costs 13.7 W/m² of reflected
sunlight while letting only 6.3 W/m² more heat escape. Reducing it
further from 40% to 10% lets 48.7 W/m² more heat escape, well above
the further 15.3 W/m² loss of reflection. The change from net heating
to net cooling falls between the tested shares of 25% and 10% for
these assumptions. Both clouds respond to the changing radiation.

Reducing the supply in **both** layers has a different effect.
When half of each layer's radiative loss drives condensation,
the clouds together warm the planet by 4.0 W/m² relative to clear
steam. With only a quarter the warming rises to 33.2 W/m². The
liquid cloud loses much of its capacity to reflect sunlight.

### Daylight and particle production

Spreading the same energy evenly across the cycle lets a thicker
liquid cloud persist. Under constant illumination, the layers retain
345 g/m² of liquid and 124 g/m² of ice after 600 hours. Effective
radii reach 25.1 and 32.1 µm. With a midday peak, the liquid cloud thins during the hours
when it could reflect the most light.

| Illumination at equal mean power | Cooling relative to clear, W/m² | Net heating at 310 K, W/m² |
|---|---:|---:|
| Constant | 77.04 | −26.63 |
| 12 h dark, 12 h at twice the mean | 61.07 | −10.66 |
| 6 h dark, 6 h smooth daylight | 65.33 | −14.92 |
| 12 h dark, 12 h smooth daylight | 47.58 | +2.83 |
| 48 h dark, 48 h smooth daylight | 2.20 | +48.21 |

At a fixed 24-hour period with smooth daylight, increasing the
number of new droplets per kilogram of condensate from 10 billion
to 100 billion reduces their effective radius from about 32 µm to
15 µm. Cooling rises from 22.3 to 74.9 W/m². The reference rate
of 31.6 billion gives droplets near 22 µm. With that rate fixed,
raising new ice particles from 4 to 13 billion per kilogram changes
cooling from 36.4 to 51.4 W/m². These particle production rates
are assumptions. The experiment tests their consequences while
leaving the availability of nuclei and the required supersaturation
to be determined.

## Falling ice and rain

A separate calculation estimates how much light falling particles
can intercept. It assumes steady illumination and fixed clouds.
The proposed transport follows the energetic argument of
[Ding and Pierrehumbert](https://arxiv.org/pdf/1608.03216#page=40)
for condensation in an atmosphere rich in vapour. At each height,
suppose that precipitation balances an equal upward mass flux of
vapour at the same temperature. The difference in enthalpy per
kilogram is then the local latent heat. The gravitational energies
cancel at the crossing. Neglecting kinetic energy and other heat
transport, the required mass flux is the net radiative loss of
the atmosphere above that level divided by the latent heat there.

For clouds close to the constant-light example, the required
downward flux rises from 1.33 kg/m² per day just below the ice
to 3.04 kg/m² per day just above the liquid, per unit ocean area.
The 238 km between the layers lose 44.3 W/m². In this approximation
additional vapour would have to condense along the way. At the
surface the corresponding flux is 3.01 kg/m² per day.

Particle size controls how long that water stays aloft. For each
shell, the upward vapour speed follows from the mass flux per local
area divided by vapour density. Dividing the shell thickness by
the particle speed relative to the ground gives a crossing time.
Multiplying by the local mass flux gives the suspended mass of
precipitation in that shell. The estimates below use the original
radiation field before adding precipitation to the light paths.

| Assumed radius | Time between layers | Ice in transit, kg/m² summed over layers | Approximate visible optical depth | Time below liquid |
|---:|---:|---:|---:|---:|
| 0.3 mm | 12.91 h | 0.802 | 4.37 | 10.16 h |
| 0.5 mm | 5.55 h | 0.345 | 1.13 | 4.98 h |
| 1.0 mm | 2.00 h | 0.126 | 0.21 | 2.27 h |

For the radiation comparison, falling ice fills the gap between
clouds and rain falls below the liquid layer. Both take the same
specified radius through the descent. A new radiation calculation
changes the flux required at each height, so the precipitation
amounts are updated five times, retaining a quarter of the previous
estimate after each pass. The last change requested in the mass
profile, summed in absolute value before relaxation, amounts to
less than 1% of the total in each sample.

The table gives cooling relative to clear steam in W/m².
The first pair of numbers describes the suspended liquid and
ice masses in g/m², the next pair their effective radii in µm.
The last four columns differ only in how falling particles
interact with radiation.

| Liquid / ice mass | Cloud radii | Clouds alone | 0.3 mm | 0.5 mm | 1.0 mm |
|---|---|---:|---:|---:|---:|
| 50 / 50 | 10 / 30 | 33.74 | 60.90 | 40.59 | 34.23 |
| 345 / 124 | 25 / 32 | 78.27 | 90.07 | 79.73 | 77.24 |
| 80 / 133 | 21 / 32 | 31.90 | 66.40 | 41.88 | 33.81 |
| 175 / 0 | 23 / — | 122.60 | 104.23 | 107.71 | 116.18 |

For the two thinner liquid clouds with ice above them, 0.3 mm
particles increase cooling enough to pass the 50.4 W/m² required
for balance. In the case with zero suspended high ice,
falling ice and rain reduce cooling. The steady calculation assigns
precipitation wherever the overlying atmosphere loses heat, even
when the upper cloud has zero mass.

The effect on the liquid layer itself limits how long the cooling
can last. For 345 g/m² of liquid and 124 g/m² of ice, adding
0.3 mm precipitation changes the liquid layer from radiative
cooling to heating in all four samples. Its mean gain is
1.47 W/m² per unit ocean area. Under the local growth law,
droplets would evaporate while others settled out. Maintaining
the assumed liquid mass would require another source of droplets
or cooling. The 90.07 W/m² in the table therefore describes the
fixed clouds in this steady calculation. Their cooling cannot be
added to the daily means. Transit times comparable with
daylight require tracking the particles from their time of formation.

## Calculation and checks

### Mass, number and radius

Each cloud layer of thickness H has suspended mass M and particle
number N per unit local area. At a positive net radiative loss Q
per ocean area, the condensation rate is C = ηQ/(AL), where A is
the layer area relative to the ocean, L the latent heat and η the
assumed fraction. The reference case uses η = 1. Heating removes
condensate at the corresponding full rate, limited to M divided
by 120 seconds, and removes number in proportion to mass. The
remaining heating or cooling is external to the fixed profile.

New particles form at a rate ξC, with reference yields ξ of
31.6 billion droplets or 10 billion ice particles per kilogram.
The number distribution in radius divided by effective radius,
u, is proportional to u⁷ exp(−10u). Its effective variance is
0.10. For particle density ρ and effective radius r, the mean
mass M/N is approximately 0.72 × 4πρr³/3. Condensation adds mass,
while collisions that merge two particles remove one particle
and conserve mass. Both change the effective radius. Liquid
and ice densities are 1,000 and 917 kg/m³ respectively.

Settling removes M and N at their respective mass-weighted and
number-weighted mean speeds divided by H. For a pair of particles
of radii a and b, the [geometric collision kernel](../../python/atmosphere/rain/fall_law.py)
uses π(a + b)² times their relative fall speed. Averaging over
pairs and multiplying by N²/(2H) and a merger efficiency gives
the loss of number per area per second. The reference efficiency
is 0.10. Raising it to 0.30 in both clouds reduces cooling from
47.6 to 33.9 W/m² in the smooth 24-hour case.

An alternative uses the dependence of collection on particle
inertia in [Ohno and Okuzumi, equations 9–10](https://arxiv.org/pdf/1701.00917#page=4).
With 12 hours each of darkness and uniform daylight, an ice
sticking probability of 0.10 and droplet sticking probabilities
of 0.10, 0.30 and 0.50 give cooling of 61.5, 54.1 and 47.5 W/m².
This comparison separates whether the particles meet from whether
they merge. The probabilities in steam remain uncertain.

Particle speeds use [the previous viscosity and molecular slip
calculation](steam_clouds.md), including the extrapolation of
[air measurements](https://nvlpubs.nist.gov/nistpubs/jres/110/1/j110-1kim.pdf)
to steam. For precipitation the Stokes speed is divided by the
[Schiller–Naumann drag correction](https://doi.org/10.1017/jfm.2025.10526)
of 1 + 0.15 × Re^0.687, solving for the speed at its own particle
Reynolds number Re. The estimate of visible optical depth uses
an extinction efficiency of two. The radiation calculation uses
[geometrical optics for spheres](https://www.giss.nasa.gov/staff/mmishchenko/books/Book_1.pdf#page=472),
with surface reflection, refraction and absorption along internal
paths. Diffraction is treated as exactly forward. Doubling the
128 incidence points and 64 internal path orders changed selected
absorbed fractions by less than 0.001 and mean scattering cosines
by less than 0.005. Particle shape, growth during descent and the
large wavelength limit remain sources of uncertainty.

### Numerical controls and scope

- Radiation through the clouds uses the [spherical calculation and
  material data](steam_clouds.md) at 1,221 distinct pairs of cloud
  states, sampled twice at nominally 1,536 wavelengths per spectrum
  with 24 paths each. The interpolation uses the logarithm of radius
  and the logarithm of one plus mass divided by 20 g/m² for liquid
  or 5 g/m² for ice. The retained cycles stay within the tabulated
  radii and masses for cloud amounts above 0.01 g/m². Outside cases
  are flagged in the record. Only the 10 µm liquid grid points at
  1,600 g/m² have solar paths cut short by the scattering limit,
  accounting for less than 0.25 W/m² per grid point. Peak liquid
  mass stays below 800 g/m² in the smooth cycles reported here.
  Particle pair integration at 96 and 192 radius points differs by
  less than 0.04% in the tested kernels.
- In the reference cycle with smooth daylight, successive sunset
  values of M and N/ξ agree to within 0.00001 after scaling each
  difference by 0.1 kg/m² plus the magnitude of the final value. The mass changes by at most 10⁻⁶ kg/m² between those sunsets. After accounting for this change and the
  integrated sources and losses, the residual in each layer is
  below 10⁻¹² kg/m². Halving the maximum time step from 0.30 to 0.15 hours
  and tightening the relative tolerance fivefold changed cooling
  by less than 0.001 W/m². The two separate radiation tables give
  46.1 and 49.2 W/m².
- A direct calculation at 16 midpoints along the saved cycle,
  with daylight normalised to preserve mean incident power, gives
  47.46 W/m² with a sample standard deviation of 0.37 W/m² across
  four independent samples at 4,096 wavelengths and 48 paths.
  This checks the radiation along the trajectory. It uses the
  same cloud history. The precipitation comparison uses four
  samples at 2,048 wavelengths and 24 paths.
- Suspended ice at dawn amounts to 22.5% of the mass of vapour
  in that layer. At eight fixed pairs of cloud states, reducing
  the gas thickness to accommodate the particle weight between
  fixed pressure boundaries changes mean planetary heating by at
  most 0.55 W/m² across six paired samples per state. The change
  to growth and settling in the thinner layer remains open.
- The [numerical record](../validation/steam_growth.json) identifies
  inputs, scripts, individual checks and reduced results. The
  research archive is `agents/steam_growth_20261214_uMCr7dzg`.
  One GEEKOM worker used 781.69 seconds including builds, three
  stopped setup attempts and six tests with archived inputs.
  Another 35 focused Python tests ran locally. The calculations
  used zero hours of global or storm simulation.

A coupled column would have to conserve vapour as well as condensate,
including the pressure change when water condenses. It would also
have to follow falling ice through the 238 km gap, including growth,
melting and evaporation. Those two rates, vapour delivery and ice
loss in transit, determine how much of the assumed supply and
overlap the atmosphere can sustain.

The [water budget at 310 K](steam_transport.md) follows vapour and
falling particles between pressure levels. It includes melting
and evaporation, with a prescribed radius for precipitation and
a fixed total mass in each pressure interval.
