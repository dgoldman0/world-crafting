# Joining an escaping wind to a saturated steam atmosphere

13 December 2026 · [Numerical results](../validation/steam_wind.json) · [Escape review](steam_escape.md) · [Waterworld study](waterworlds.md)

**The warm wind and the cool atmosphere predict very different
pressures at the same height.** Over a 440 K ocean the saturated
atmosphere cools to 183 K at 1,309 km, where its pressure is 0.01 Pa.
The published wind equations, with vapour kept at 440 K from the
same ocean, give 12.29 Pa there. In that wind the pressure falls
to 0.01 Pa only at 2,782 km.

The mismatch matters because the number of molecules available to
escape depends on the pressure where the wind starts. If the gas at
1,309 km warms back to 440 K at the local pressure of 0.01 Pa, the
same wind solution removes only one part in 1,229 of the water it
would remove starting from the ocean. Sustaining the original rate
from that altitude requires hotter gas. The faster loss rate fitted
to the published curves requires still more heat.

## How hot the upper atmosphere would need to be

The calculation uses three [saved steam columns](steam_density.md)
on a world with surface gravity 2.3 m/s², radius 3,760 km and water
making up 40% of its mass. In each column the temperature decreases
along the saturation curve up to the last radiation level at 0.01 Pa.

[Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/abs/1906.10561)
used a wind at ocean temperature as an upper estimate of escape.
The lab compares the mass loss from their printed equation 9 with
the larger rate obtained by multiplying the squared sound speed
by 4/3 to fit their figures. The new test specifies each rate in
turn and calculates the uniform wind temperature needed to sustain
it above the cold column. Both calculations use the ordinary
isothermal sound speed for water vapour.

| Ocean, K | Height of 0.01 Pa, km | Pressure there in the printed wind from the ocean, Pa | Upper temperature for printed rate, K | Upper temperature for fitted rate, K |
|---:|---:|---:|---:|---:|
| 440 | 1,309 | 12.29 | 585 | 1,178 |
| 445 | 1,327 | 14.02 | 599 | 1,233 |
| 480 | 1,451 | 34.15 | 710 | 1,841 |

These temperatures describe the conditions required by the imposed
rates. The calculation prescribes a thin heated layer at fixed radius
and pressure, followed by a wind at constant temperature up to the
sonic point, where the flow reaches the speed of sound. The actual
temperature depends on heating, cooling and chemistry.

## How much heat the wind needs

Each watt per square metre refers to the area of the ocean. The first
two columns of power below include heating the gas from 183 K and
replacing the energy it loses to expansion up to the sonic point.
For example, at 440 K the fitted rate requires 0.054 W/m² to heat
the gas and 0.162 W/m² to sustain expansion.

| Ocean, K | Heat for printed rate, W/m² | Heat for fitted rate, W/m² | Maximum direct heating below 121 nm for fitted rate, W/m² | Heat still required for fitted rate, W/m² |
|---:|---:|---:|---:|---:|
| 440 | 0.00000716 | 0.216 | 0.081 | 0.135 |
| 445 | 0.0000127 | 0.341 | 0.074 | 0.267 |
| 480 | 0.000487 | 6.553 | 0.033 | 6.519 |

The last column uses the unrounded powers. The solar comparison
fixes the distance at 0.95679 astronomical units
to give all three cases the same sunlight. The [solar reconstruction](steam_escape.md#power-available-to-lift-water)
averages April 1954 to November 2019. A disk of the planet's radius
intercepts 0.001282 W/m² at wavelengths below 121 nm. At 10%
conversion to heat this would cover the printed rates at 440 and
445 K. The 480 K case would require 38% conversion over that disk. Even if the wind intercepted this light
over a disk three times the planet's radius, at 10% conversion the
fitted rates would still require 0.215, 0.340 and 6.552 W/m² from
other sources.

For the fitted rates the table gives the wind every direct photon
in that band passing inside the sonic radius, with full conversion
to heat. As the required temperature rises, the wind reaches sound
speed closer to the planet. The collecting radius therefore falls
from 7.95 to 5.09 planetary radii while the heat needed increases
thirtyfold. At 480 K this band could supply at most 0.51% of the heat.
The remaining power would need to come from other wavelengths,
energy transported from below or energy returned from farther out.

The upper winds at the fitted rates require about 0.063%, 0.100% and
1.80% of the total sunlight absorbed at their respective original
balance orbits. The fraction of that energy reaching the wind remains unknown. The
[existing energy balance](../../python/atmosphere/waterworlds/balance.py)
already counts evaporation and lifting from the ocean to infinity.
The calculation here isolates the energy needed above a cold layer
and ends at the sonic point. Adding both charges would count some of
the work twice.

## Where heating starts

Moving the heated layer down to 1 Pa gives the flow denser gas at
213 K. At an ocean temperature of 440 K the upper temperature for the
fitted rate falls from 1,178 K to 862 K. The gas needs less heating
at the base but travels farther against gravity before reaching
sound speed. These changes nearly cancel in the heat budget. At
480 K the same move reduces the required power by 6.4%.

![At 440 K deeper heating raises the maximum share from direct sunlight below 121 nm from 37.6% to 70.3%. At 480 K even the deeper case reaches only 1.55%.](../validation/steam_wind.svg)

The shortfall persists at mean solar activity for all nine fitted
cases in the figure. During the high solar year from June 1979 to
May 1980 the most favourable combination, 440 K and 1 Pa, could
intercept 103% of the required power under the same ideal assumptions.
The wavelength dependence of absorption, the fraction converted to
heat and the survival of water molecules determine how much would
actually drive the wind.

## Derivation and checks

For a starting radius b and pressure p, the ideal gas density after
heating is p/(RᵥT), where Rᵥ is the gas constant for water vapour.
The [full wind solution](../../python/atmosphere/waterworlds/escape.py)
gives the speed v at b for a trial temperature T. Solving
j = (b/R)² p v/(RᵥT) for T gives the specified mass flux j per unit
area at the ocean radius R. The change in momentum flux across the
prescribed heated layer is at most 0.14% of its pressure at 0.01 Pa.

For sound speed c, the sonic radius is GM/(2c²), with GM the planet's
gravitational parameter. The heat per kilogram from the cold boundary
to the sonic point equals the change in specific enthalpy plus the
gains in kinetic and gravitational energy. With initial temperature
T₀ and speed v₀ this is

**q = cₚ(T − T₀) + GM/b − 3c²/2 − v₀²/2.**

The calculation uses the [lab's constant vapour heat capacity](../../python/atmosphere/radiative_convective/thermodynamics.py)
of 1,864 J/(kg K), based on gas near 300 K. Extrapolating to
1,841 K affects the sensible heating term, about 38% of the total
in that case. Mass conservation and wind speed determine the temperatures
independently of this heat capacity. The solar comparison
assumes straight rays and excludes power deposited outside the
sonic sphere from its direct contribution.

- The printed isothermal wind from the ocean requires 0.00000884,
  0.00001565 and 0.000602 W/m² to the sonic point at 440, 445 and
  480 K. About 71% to 73% of this expansion heating occurs above
  the height of the cold column's 0.01 Pa level. The numerical record
  separates the heating above and below that radius and the
  gravitational work to infinity for each imposed rate.
- The full velocity profile and mass conservation give the expansion
  heat by integrating −c² d ln ρ, where ρ is the density. At the
  printed billion-year threshold of 554.414366 K, the separate wind
  calculation reproduced 0.28724 W/m². Across 16 primary integrals,
  32 and 64 quadrature nodes agreed with the energy calculation to
  within 2 × 10⁻¹⁴ in relative terms.
- The six mass fluxes reproduced the archived escape powers after
  including evaporation. Substitution with 50 decimal digits gave
  absolute residuals below 1.1 × 10⁻¹³ in the dimensionless log
  velocity equation in all 30 combinations of rate, height and pressure.
  Reverting to ideal gas heights changed the temperatures for the
  fitted rates at 0.01 Pa by at most 14 K.
- One worker on GEEKOM took 0.27 seconds including Python startup.
  The [numerical record](../validation/steam_wind.json) identifies
  the scripts, source hashes and outputs in the research archive
  `agents/steam_wind_20261213_ORt84bNq`. The calculation reused
  the radiation results. Both existing wind settings remain unchanged.

## What would determine the loss rate

The first physical check is whether steam remains molecular and
collisional up to the calculated sonic radius. The numerical record
gives the effective collision cross section required for one collision
per density scale height there. A fluid wind requires frequent
collisions, and an adequate heat budget alone leaves the transition
to supersonic flow uncertain ([Johnson, Volkov and Tucker 2013](https://arxiv.org/abs/1302.6538)).
If the water splits, hydrogen can escape separately from oxygen
([Johnstone 2020](https://arxiv.org/abs/1912.07027)). Resolving
these possibilities requires collision and absorption data for
steam, followed by heating and cooling rates as functions of height.
The [molecular survival study](steam_molecules.md) tests collisions
and direct photon losses in these flows. The ocean's lifetime and
equilibrium temperature remain open.
