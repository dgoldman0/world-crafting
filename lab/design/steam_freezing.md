# Can a small waterworld lose its ocean just above freezing?

14 December 2026 · [Numerical record](../validation/steam_freezing.json) · [Water retention and climate](waterworld_limits.md) · [Study aims](waterworlds.md)

**The steam absorbs most of its ultraviolet heat too high to drive
the lower part of the proposed wind by local heating alone.**
On a world with surface gravity 1.5 m/s² and an ocean at 275 K,
losing 2.10 million kg/s would exhaust the initial water in a
billion years. By the time the wind has done half the work of
expanding to sound speed, direct ultraviolet heating can supply
only **20–38%** of the energy needed up to that point under the
assumed chemistry. Farther out, the same calculation yields more
than enough energy in total, before radiative losses.

The distinction matters for the [minimum mass](waterworld_limits.md#how-small-can-the-world-be).
At 275 K, fitting the wind to the transition reported by
[Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/abs/1906.10561v2) gives
1.64 million kg/s on this world of 0.0277 Earth masses. Fitting the
water lifetime in their Figure 3 gives 4.85 million kg/s. The test fixes
the rate at the billion-year threshold between these estimates and calculates
the heat required to sustain it. The lower atmosphere needs heat
from another source or from above, or the flow must change.
The test leaves the actual escape rate and minimum mass open.

![Heating and expansion outpace direct ultraviolet heating near the base at all three pressures. Most of the energy becomes available farther out.](../validation/steam_freezing.svg)

## Where the energy is needed

The three starting pressures select different heights in the same
saturated atmosphere. Starting at 0.01 Pa, the gas must warm from
183 K to 500 K to sustain the prescribed steady flow. Starting
deeper, at 1 Pa, the higher density permits a cooler wind. The
table and figure use the finer calculation at 1.028 astronomical
units (AU). Power refers to a square metre of ocean. The last
three columns compare cumulative amounts at the radius where
half the expansion work is complete.

| Start, Pa | Initial gas, K | Wind, K | Required, W/m² | Available, W/m² | Share supplied |
|---:|---:|---:|---:|---:|---:|
| 0.01 | 183 | 500 | 0.0427 | 0.0085 | 19.8% |
| 0.1 | 197 | 443 | 0.0424 | 0.0133 | 31.3% |
| 1 | 213 | 407 | 0.0429 | 0.0164 | 38.1% |

For the 0.01 Pa start the gas has absorbed only 0.0366 W/m² by
that radius, less than the required 0.0427 W/m² even before
subtracting the energy spent splitting and ionising water.
At the deeper starts, the absorbed energy exceeds demand there
but the primary reactions consume most of it. Even if another
source paid for the entire initial warming, the remaining energy
would cover only 29–47% of the expansion work to that radius.

Half the expansion work is complete by 2.25–2.49 ocean radii
from the centre, yet half the available heat accumulates only
by 5.70–6.29 radii. For the lower heating estimate the largest
cumulative shortfall, near three radii, is **0.031–0.036 W/m²**.
The amount of heat that can flow inwards from higher layers
depends on the temperature gradient and composition.

## What reaches sound speed

The same winds reach sound speed at 8.83–10.84 ocean radii.
The table compares the full path to that point. The energy
range spans two choices for the products of photodissociation.
The first table and figure use the lower estimate.

| Start, Pa | Required, W/m² | Absorbed, W/m² | Available after primary reactions, W/m² | Water still intact |
|---:|---:|---:|---:|---:|
| 0.01 | 0.0720 | 0.3311 | 0.1163–0.1299 | 68.8% |
| 0.1 | 0.0744 | 0.4253 | 0.1442–0.1606 | 58.8% |
| 1 | 0.0776 | 0.4981 | 0.1653–0.1837 | 51.0% |

For intact steam the mean free path stays below 1% of the density
scale height through sound speed in all 36 cases. Collisions
would therefore be frequent on that scale. Yet 31–49% of the
original molecules split or ionise in the three cases above.
A mixture of lighter and heavier particles can change the speed
of sound, the absorption of sunlight and the mass that escapes.
The surviving fraction measures molecular destruction along an
imposed path. The actual loss of [hydrogen and oxygen](steam_hydrogen.md)
requires a separate calculation.

## How far the result extends

The 36 reference paths combine surface gravities of 1.4, 1.5 and 1.6 m/s²,
surface temperatures of 273, 273.16, 275 and 280 K and the three
starting pressures. The reference distances span 1.011–1.035 AU.
At half the expansion work the two product choices give **13–58%**
of the demand across that grid. At a common distance of 1 AU the
range is 14–59%. Even if a separate heat source warms the gas
at the start, direct ultraviolet heating supplies at most 70%
of the work done by that radius across both sets.

For the central world at 275 K, the shortfall also persists under
quiet and active solar conditions, with absorption by surviving
steam beyond sound speed, and with laboratory absorption data at
573 K over 125–190 nm. These are separate sensitivity tests.
For the same world and temperature, a
[second comparison](steam_hydrogen.md#the-sunlight-needed-to-release-hydrogen)
counts one permanently destroyed molecule per incoming photon.
Even complete absorption inside the 0.01 Pa radius would supply
only 9% of that count through 206.64 nm and 66% through 230.413 nm.
Counting every photon through 243.04 nm raises the share to 106%.
This last estimate assumes complete opacity out to the energetic
threshold for hydrogen and hydroxyl. The actual opacity and
transport from deeper layers determine how many molecules split
and stay split.

The [infrared and conduction test](steam_heat_balance.md) on the
275 K ocean at 1.5 m/s² finds a net transfer of radiation outwards
from the lower gas in the bending band. Molecular conduction also
falls short of supplying the missing heat. These winds would cool
under the reference assumptions. With the [calculated absorption
in a colder column](steam_cold_hydrogen.md), two published choices
of water opacity give 18–19% of the required hydrogen supply
even if each primary reaction eventually releases both atoms.

## How the comparison works

The surface gravity fixes the initial [mass and radius](../../python/atmosphere/waterworlds/body.py).
Water makes up 40% of the initial mass. Dividing that inventory by
a billion Julian years gives the loss rate to test. Dividing again
by surface area gives the flux *j*. This comparison keeps the
world’s mass, orbit and stellar activity fixed within a case.
As in the [paper comparison](waterworlds.md#the-completed-comparison),
273 K marks the published freezing threshold. The lab uses
saturation over ice at 273 K and over liquid from 273.16 K.

The reference distance uses the ideal gas heights from the
[earlier clear steam table](steam_density.md)
under a 5,772 K blackbody, a solar flux of 1,361 W/m² at one
astronomical unit and an albedo of 0.20. For the two temperatures
between grid rows, linear interpolation gives the emitted power per
unit surface area and the shortwave area factor separately. The
distance balances absorption against emission plus evaporation or
sublimation and the work of escape at flux *j*. This sets the
illumination for the wind test. Its ultraviolet budget uses the
[solar spectrum](steam_heating.md#calculation-and-checks) scaled
to that distance, with mean activity over 1954–2019 below 175 nm.
The ultraviolet power is part of that starlight.

Below the start of each wind the atmosphere follows the saturated
[steam column](../../python/atmosphere/waterworlds/steam.py), with
gravity decreasing outwards and the [saturated vapour density](steam_density.md)
at and above the triple-point temperature. At the starting radius *b*
the calculation heats the gas at constant pressure. The
[isothermal wind equation](../../python/atmosphere/waterworlds/escape.py)
then determines which temperature gives the required flux. The
sound speed *c* and radius *r* at sound speed satisfy
*c*² = Rᵥ*T* and *r* = GM/(2*c*²). Here Rᵥ is the specific gas
constant of water vapour and GM is the gravitational parameter.

The cost of heating includes the increase in [steam enthalpy](https://janaf.nist.gov/tables/H-064.html)
and kinetic energy across the starting layer. Expansion from
*b* to *r* costs *j* times the increase in gravitational and
kinetic energy per kilogram. The independent pressure calculation
gives the same cost, *j c*² ln(*p*<sub>base</sub>/*p*<sub>sonic</sub>). Both calculations
end at sound speed and exclude the cost of supplying the vapour
from below. The [collision estimate](steam_molecules.md) compares
the mean free path from the dilute steam viscosity with the
density scale height, which equals *r*/3 at sound speed.

The [ultraviolet calculation](steam_heating.md) follows rays
through concentric shells using the Leiden dissociation and
ionisation cross sections from 6.2 to 206.64 nm. The gas mixes
around each shell. Each primary event removes one water molecule
and leaves transparent products moving with the flow. The lower
estimate of excess energy assigns atomic hydrogen to the oxygen
branch where the photon permits, while the higher estimate assigns
molecular hydrogen. Both grant the wind the full remaining energy.
Changes in speed, opacity and cooling as the composition evolves
require a coupled calculation.

## Checks and records

The calculation reproduced the earlier 440 K reference wind’s
absorbed power, available heat, surviving fraction, energy cost
and peak deficit. Replacing the reference radiating areas with
the saturated density estimates at 275 K changed the implied
stellar flux by less than 0.0005%. Refining the height integral
changed wind temperatures by less than 0.006 K.

The main calculation used 96 radial shells and three integration
points per limb interval. For the central 275 K cases, increasing
these to 192 and four changed the fraction supplied at half
the expansion work by less than 0.03 percentage points. Switching
between the two product choices changed that fraction across the
reference grid by less than 0.04 percentage points. The photon
budget closed within 1.4 × 10⁻¹⁰ per supplied molecule.

The [numerical record](../validation/steam_freezing.json) identifies
the inputs and archived scripts under
`agents/steam_freezing_20261214_QmoozQyu` on the research drive.
The first calculation stopped when an independently rounded
sonic radius exceeded the velocity solver’s upper endpoint.
The complete calculation used the solver’s endpoint and checked
it against the independent formula within 2 × 10⁻¹⁵ in relative
terms. The first attempt, complete calculation and product
comparison took 1.44, 5.68 and 7.05 seconds respectively on
one GEEKOM worker. No climate simulation ran for this study.
