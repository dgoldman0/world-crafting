# Cloud cover and the temperature of a low-gravity waterworld

13 December 2026 · [Numerical record](../validation/steam_clouds.json) · [Clear atmosphere](steam_shell.md) · [Waterworld study](waterworlds.md)

**Liquid clouds can offset the net heat gain of a clear steam world.**
At one astronomical unit from the Sun, the ocean balances near **298 K
with 50% cover, 320 K with 45% and 333 K with 40%** in one set of
prescribed clouds. Each cloudy column contains 50 g/m² of droplets
with an effective radius of 10 µm in a layer centred at 275.2 K,
just above the freezing temperature.

The middle case comes close to the [published temperature of about
319 K](steam_density.md) for the world with surface gravity 2.3 m/s²
and an ocean radius of 3,760 km. [Arnscheidt, Wordsworth and Ding
(2019)](https://arxiv.org/abs/1906.10561v2) represented clouds through
an assumed planetary albedo of 0.20. The new calculation prescribes the cloud
particles and computes both reflected sunlight and thermal emission.
The agreement in temperature depends on the chosen coverage. The
calculation leaves open how often droplets form in sunlight and how
much ice develops above them. A [follow-up at 310 K](steam_growth.md)
estimates how condensation, growth and settling change the two cloud
masses over a day at prescribed heights.

![At fixed liquid cloud cover, heating decreases as the ocean warms. Ice at 230 K above the liquid reduces cooling at a 310 K ocean below the amount needed for balance.](../validation/steam_clouds.svg)

## What keeps the temperature near a balance

As the ocean warms from 285 to 345 K, the clear atmosphere and ocean
gain about 21 W/m² less heat. Over the same interval the cooling from
complete cloud cover weakens by only 7 W/m². At each fixed coverage
below, the planet therefore gains heat on the cool side of the balance
and loses it on the warm side. Between 305 and 315 K, however, the
coverage needed to balance the radiation falls from 48.8% to 46.4%.
Losing just 2.4 percentage points of cover over that 10 K interval
would offset the stabilising response near 310 K, with the other
cloud properties fixed.

The calculation uses pure saturated steam, the solar reference spectrum
at 1,361 W/m² and zero cooling by escape. Fluxes are in W/m² of ocean surface
unless a local area is specified. The first two numerical columns give the clear heat
gain and the cooling from a complete cloud layer. The last three give
the remaining heat gain, with negative values for heat loss.

| Ocean, K | Clear gain | Cloud cooling | 40% cover | 45% cover | 50% cover |
|---:|---:|---:|---:|---:|---:|
| 285 | 56.12 | 107.93 | 12.95 | 7.55 | 2.16 |
| 295 | 54.16 | 107.38 | 11.20 | 5.83 | 0.46 |
| 300 | 53.00 | 106.82 | 10.27 | 4.93 | -0.41 |
| 310 | 50.58 | 106.20 | 8.10 | 2.79 | -2.52 |
| 315 | 48.86 | 105.22 | 6.77 | 1.51 | -3.75 |
| 320 | 47.16 | 104.76 | 5.26 | 0.02 | -5.22 |
| 325 | 45.28 | 104.51 | 3.47 | -1.75 | -6.98 |
| 330 | 43.11 | 103.84 | 1.57 | -3.62 | -8.81 |
| 335 | 40.44 | 102.93 | -0.73 | -5.87 | -11.02 |
| 345 | 34.91 | 100.98 | -5.48 | -10.53 | -15.58 |

Linear interpolation between adjacent means at 5 K intervals gives
the three temperatures above. The sample standard deviations across
four repeats of the partly cloudy estimates span 0.14 to 0.45 W/m².
At 320 K and 45% cover the mean gain of 0.02 W/m² is smaller than the
0.20 W/m² scatter. The 315 and 325 K means resolve the change of sign.

The calculation averages the results for fully clear and fully cloudy
spheres, applying the same coverage to solar and thermal radiation.
That assumption matters especially for cold clouds. If cloud reduces absorbed sunlight by
D and outgoing thermal radiation by G at complete coverage, the net
cooling is fₛD − fₜG, where fₛ weights coverage by the solar effect
and fₜ by the thermal effect. At night only the thermal term acts.
[Turbet and colleagues](https://arxiv.org/abs/2110.08801) found
preferential nightside cloud and warming in simulations of early
Venus and Earth. The calculation here leaves the day–night distribution
and horizontal transport of radiation between cloudy and clear regions
unspecified.

## Where condensation can offset radiative cooling

Over a 310 K ocean, the layer centred at 275.2 K extends from 794 to
631 Pa, about 132 km above the surface. Complete coverage reduces the
sunlight absorbed by 109.75 W/m² while the overlying steam absorbs
much of the thermal radiation in both cases. Outgoing heat falls by
just 3.24 W/m², leaving 106.51 W/m² of cooling.

The cloud layer itself also loses heat. It emits a net 22.69 W/m²
in the infrared and absorbs 14.86 W/m² of sunlight. Condensation can
release heat into that layer as it cools. The last column below gives
the net radiative loss of gas and particles together. These four cases
use the [earlier clear means](steam_shell.md) and an independent sample
of cloud effects, accounting for the small differences at 310 K.

| Ocean, K | Clear gain | Less sunlight absorbed | Less heat emitted | Planetary cooling | Cover for balance, % | Layer loss |
|---:|---:|---:|---:|---:|---:|---:|
| 310 | 50.41 | 109.75 | 3.24 | 106.51 | 47.33 | 7.83 |
| 380 | 15.68 | 98.05 | 3.11 | 94.95 | 16.51 | 6.17 |
| 440 | 4.62 | 102.04 | 2.95 | 99.09 | 4.67 | 4.20 |
| 480 | 3.90 | 106.54 | 2.90 | 103.64 | 3.76 | 3.58 |

At 480 K the same pressure layer is 640 km above the ocean. Moving
the droplets down just one layer to 278.5 K turns a loss of 3.58 W/m²
into a gain of 3.89 W/m² within the cloudy layer. The cloud still
reduces planetary heating by 100.31 W/m². Maintaining condensate
where radiation supplies heat requires cooling by another process
or import of cloud particles.

Two further comparisons separate the effects of particle size and
vertical extent at fixed liquid mass.

- At 310 K, radii of 5, 10 and 20 µm in the 275.2 K layer require
  about 32%, 47% and 80% coverage respectively. Smaller drops present
  more scattering area per kilogram.
- With 10 µm droplets spread downwards across three layers in proportion
  to gas mass, planetary cooling at 310 K falls from 106.47 to
  104.53 W/m² in the paired series. The whole cloudy region loses
  only 0.85 W/m², compared with 7.82 W/m² for the thinnest case.
  At 480 K the wider region gains 7.60 W/m².

## When ice warms the planet

At a 310 K ocean temperature, an ice cloud at 230 K with an effective
radius of 30 µm and a mass of 50 g/m² reduces outgoing heat twice
as much as it reduces absorbed sunlight. With more ice the thermal
effect approaches a limit while reflection keeps increasing. The
following columns compare 30 µm ice alone at two ocean temperatures.
Negative cooling means the cloud warms the planet.

| Ice, K | Mass, g/m² | Less sunlight absorbed at 310 K | Less heat emitted at 310 K | Cooling at 310 K | Cooling at 480 K |
|---:|---:|---:|---:|---:|---:|
| 249 | 10 | 9.75 | 16.96 | -7.22 | -9.28 |
| 249 | 50 | 48.64 | 40.75 | 7.88 | 4.19 |
| 249 | 200 | 126.67 | 47.58 | 79.09 | 74.17 |
| 230 | 10 | 7.31 | 37.00 | -29.69 | -36.98 |
| 230 | 50 | 45.03 | 91.22 | -46.19 | -64.23 |
| 230 | 200 | 125.63 | 104.73 | 20.90 | 1.66 |
| 220 | 10 | 6.32 | 44.00 | -37.68 | -47.28 |
| 220 | 50 | 41.64 | 112.84 | -71.20 | -95.24 |
| 220 | 200 | 122.96 | 129.57 | -6.61 | -33.77 |

The largest masses at low pressure test optical limits. At 220 K over
the 310 K ocean, 200 g/m² amounts to 56% of the vapour mass in that
layer. In contrast, the 275.2 K liquid example uses just 0.066%.
Prescribing condensate leaves the vapour mass unchanged. A calculation
of cloud growth would have to conserve water and account for the weight
of suspended particles.

Particle size can reverse the sign even at a fixed temperature and
mass. At 249 K over the 310 K ocean, changing the effective ice radius
from 10 to 45 µm at 50 g/m² changes 74.17 W/m² of cooling to 2.57 W/m²
of warming. Replacing the 10 µm ice spheres with supercooled droplets
of the same effective radius gives 75.81 W/m² of cooling. Real ice
crystal shapes and the persistence of supercooled liquid remain
uncertain.

### Ice above liquid

The two layers intercept some of the same sunlight. Adding their
separate cooling effects would overestimate reflection. With 50 g/m²
of liquid at 275.2 K and the same mass of ice at 230 K, the separate
effects sum to 60.32 W/m². Tracing radiation through both layers gives
only **33.83 W/m²**. Even complete coverage leaves the 310 K planet
gaining 16.58 W/m², although each cloudy layer loses heat locally.

The liquid stays fixed as the temperature and mass of the 30 µm ice
vary. The last two columns give the net radiative loss within each
cloudy layer over the 310 K ocean.

| Ice, K | Ice, g/m² | Less sunlight absorbed | Less heat emitted | Planetary cooling | Liquid layer loss | Ice layer loss |
|---:|---:|---:|---:|---:|---:|---:|
| 230 | 10 | 111.10 | 39.16 | 71.94 | 7.02 | 26.90 |
| 230 | 50 | 125.34 | 91.51 | 33.83 | 6.61 | 42.59 |
| 230 | 200 | 164.62 | 104.51 | 60.12 | 10.54 | 29.01 |
| 249 | 50 | 126.69 | 41.15 | 85.54 | 2.38 | 76.50 |
| 259 | 50 | 125.25 | 20.07 | 105.17 | -0.79 | 58.55 |

In the four-temperature comparison, 50% liquid coverage leaves
2.84 W/m² of cooling beyond the clear heat gain. Replacing a
liquid-only column with a column containing both liquid and 50 g/m²
of ice at 230 K reduces the cooling by 72.68 W/m² under complete
cover. For a planet half covered by liquid clouds and half clear,
ice above **about 4% of the planet** within the cloudy half would
therefore cancel the remaining cooling. The estimate assumes the
same mean illumination for each fraction.

## How long the particles could remain aloft

For the 275.2 K layer at a 310 K ocean, the radiative loss of 7.83 W/m²
of ocean corresponds to 7.31 W/m² of local area. If condensation alone
replaced this heat, about 253 g/m² would condense per day. Forming the
assumed 50 g/m² would then take 4.74 hours. The estimated rate of
removal by gravitational settling alone is about 3.5 g/m² per day.

Each case below uses a single layer of 50 g/m² over a 310 K ocean,
with 10 µm liquid droplets above freezing and 30 µm ice spheres
below freezing. The fall time is the layer thickness divided by the mean
settling speed weighted by condensate mass. The replacement time
is the latent heat of the prescribed condensate divided by the net
radiative loss per unit local area. It measures the condensation
needed to offset that loss with temperature fixed.

| Layer, K | Speed, cm/s | Fall time, h | Replacement time, h |
|---:|---:|---:|---:|
| 275 | 1.12 | 338.78 | 4.74 |
| 278 | 1.03 | 370.41 | 29.99 |
| 249 | 17.46 | 21.00 | 0.60 |
| 230 | 101.09 | 3.54 | 1.16 |
| 220 | 297.10 | 1.19 | 14.01 |

In the estimate for still steam, the 220 K layer loses ice faster than
radiative cooling could replace it. At 230 K, where ice above liquid
could cancel the cooling, the order reverses. A sustained cloud there
requires a supply of vapour, enough nuclei and sufficiently slow growth
into precipitation. These times omit advection, collisions, evaporation
during descent and the partition of cooling between condensation and
temperature change.

Settling uses Stokes drag at the local gravity and midpoint gas
properties, with the [dilute steam viscosity, equation 11](https://iapws.org/public/documents/FPpx6/visc.pdf).
To test how molecular slip affects settling, the calculation multiplies
the speed for each radius by the correction of [Kim and colleagues (2005)](https://nvlpubs.nist.gov/nistpubs/jres/110/1/j110-1kim.pdf),
using their mean free path convention with coefficient 0.491.
The measurements used polystyrene spheres in air. Application to
steam is an extrapolation, particularly for ice at low pressure.
For reference, the mean free path divided by effective radius rises
from 0.58 at 275 K to 37 at 220 K. The record includes both the original
and slip-corrected speeds. Latent heats follow the
[lab vapour curves](../../python/atmosphere/waterworlds/balance.py).

The next physical question is how much of the sunlit liquid cloud
shares a column with ice. [Tan, Lefèvre and Pierrehumbert](https://arxiv.org/abs/2111.15265)
found condensation driven by radiative cooling aloft in steam simulations
after the surface reservoir was exhausted. Here an ocean supplies
vapour, and the whole column follows the saturation curve. The
[radiative layers found by Selsis and colleagues](https://arxiv.org/abs/2311.08444)
in hot steam suggest a further test of that temperature profile.

## Calculation and checks

The [data record](../validation/steam_clouds.json) identifies the
inputs, scripts, random samples, checks and reduced results in
`agents/steam_clouds_20261213_6OAyJyxR` on the research drive.
A single GEEKOM worker used 583.22 seconds across the static
calculations, builds, controls and six lab tests, including two
initial attempts that stopped during checks or import. The other
35 focused tests ran in Python. The investigation used zero hours
of time-dependent climate simulation.

**Geometry and gas.** Each comparison uses the [spherical steam
layers](steam_shell.md) to 0.01 Pa, local gravity for optical mass,
a smooth ocean with Fresnel reflection of sunlight and a black
thermal surface. The [solar spectrum and gas absorption](steam_reflection.md)
retain the TSIS-1 reference with scaled blackbody tails, HITEMP2010
water lines and the MT_CKD 4.3 self continuum with coefficients
fixed at 296 K in warmer gas. Only molecular scattering and cloud
optics act between 200 and 333⅓ nm. Below 200 nm the ocean disk
absorbs the incident power in the budget.

For a test of missing ultraviolet absorption, replacing the entire
200 to 333⅓ nm band with complete absorption over the ocean disk
in both columns raises the cover needed at 310 K from 47% to 51%.
Using the top disk gives 55%. At 480 K the corresponding fractions
are 4%, 13% and 22%. These are geometric alternatives for the same
incident power. They illustrate why the smallest required fractions
are particularly uncertain.

**Cloud optics.** Complex refractive indices come from
[Segelstein’s liquid water data](https://hdl.handle.net/10355/11599)
at 298 K and [Warren and Brandt’s ice compilation](https://doi.org/10.1029/2007JD009744)
at 266 K, via [Mikhail Polyanskiy’s public-domain database](https://github.com/polyanskiy/refractiveindex.info-database/tree/e6d15e364f70de1cad8a96a20f75689f2fba8b21).
The comparison uses those indices at every temperature and densities
of 1,000 and 917 kg/m³. A gamma distribution of particle radii with
effective variance 0.10 weights the Mie scattering and absorption of
homogeneous spheres. At 550 nm the mass extinction coefficients are
156.72 m²/kg for 10 µm liquid and 55.70 m²/kg for 30 µm ice.
At 50 g/m² the corresponding optical depths are 7.84 and 2.78.

**Radiation.** Stellar photons travel forward from the top of the
atmosphere. Thermal rays trace the reverse path to an emitting layer,
the ocean or space, with the Planck source interpolated along each
segment. Both calculations sample repeated scattering by cloud
particles from their angular intensity distributions. Clear and
cloudy paths coincide until they encounter the first cloud layer.
Changes in radiation are measured against clear columns with the
same gas temperatures, optical depths and radii. Layer cooling is
the difference in net outward thermal power between its upper and
lower boundaries less the sunlight absorbed within it. Powers at
both boundaries include the areas of the respective spheres.

**Numerical checks.**

- Four first-order Mie coefficients agree with the [published test
  values](https://miepython.readthedocs.io/en/3.0.0/07_algorithm.html)
  to within 5 × 10⁻¹³ allowing for conjugate conventions. Integration
  of angular intensity reproduces scattering to within two parts
  in ten million. Sampling the angular distribution changes its
  mean cosine by less than 0.0005.
- Isothermal absorption and emission agree exactly for identical
  random paths. The absorbing-shell comparison with quadrature
  agrees within 0.0018 in normalised units. The independent layer
  test agrees within 0.005. Removing either cloud from the double
  layer reproduces the corresponding single layer. The maximum
  summed contribution of stellar paths cut short in the main
  comparisons is below 0.10 W/m². All thermal paths terminate.
- The main cases use four repeats with about 4,096 samples per
  spectrum and 48 paths per sample. The first size tests and the
  refinement use three repeats. Increasing the radius grid from
  48 to 96 points, the wavelengths from 455 to 907 and the scattering
  quantiles from 1,024 to 2,048, with about 8,192 samples and 80
  paths each, changes the mean cooling by at most 0.48 W/m² over
  14 comparisons. The temperature sweep uses the finer optics,
  about 6,144 samples per spectrum and 64 paths, with a separate
  clear estimate at each temperature.
- The 249 K ice case at a 480 K ocean gives 4.19 W/m² of cooling
  at 50 g/m², close to the 3.90 W/m² clear surplus. The sample
  standard deviation of the cooling is 0.48 W/m². Distributing
  that ice through three layers reduces the mean to 0.88 W/m².
  The change with vertical extent exceeds the sampling scatter.
  Uncertainty in particle growth, gas opacity and the thermal
  profile persists even as the sampling improves.
