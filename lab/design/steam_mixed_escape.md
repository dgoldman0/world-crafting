# Steam and its fragments in a common wind

14 December 2026 · [Numerical record](../validation/steam_mixed_escape.json) · [Waterworld limits](waterworld_limits.md)

**Breaking up steam makes rapid water loss easier to sustain, but the
most favourable mixed wind still needs about 4 W/m² more heat under
the cold lower boundary.** A water molecule that splits supplies more
particles for the same mass. They can exert the pressure of hot steam
at a lower temperature, while fewer water molecules remain to radiate
heat. Both changes reduce the cooling that ruled against the
[hot molecular winds](steam_heat_balance.md).

The [comparison world](steam_freezing.md) has 0.0277 Earth masses,
40% water by mass, surface gravity of 1.5 m/s² and a 275 K ocean at
1.028 astronomical units from a solar twin. Consuming the water in a
billion years would require **2.10 million kg/s**. For a wind starting
at 1 Pa, even that rate could fit the integrated heat budget if all
the fragments formed below it reach the wind and the gas receives
the full brightness of the ocean. With half the fragments delivered,
even that warm source leaves a 6.21 W/m² deficit on the coarse grid.
Saturated steam between ocean and wind absorbs some of that light.
In the [size comparison](steam_size.md), even a generous estimate
of transmission through that steam leaves a shortfall of 1.89 W/m²
on this world with full delivery. Fragment survival affects the
radius at which a shortage first appears.

![At 1 Pa, 45.7% of the oxygen remains in water. The estimated 18.57 W/m² from the Sun and a cold lower atmosphere falls short of the required 22.57 W/m².](../validation/steam_mixed_escape.svg)

## One supply of water

Each of the three [reference winds](steam_freezing.md#where-the-energy-is-needed)
prescribes pressure, density and speed up to the radius where the
original steam flow reached sound speed. Hydrogen, oxygen, hydroxyl
(OH) and water share a temperature and move together. If *w* water
molecules and *h* hydroxyl radicals remain per original molecule,
the flow also contains 1 − *w* − *h* oxygen atoms and 2 − 2*w* − *h*
hydrogen atoms. Dividing the reference steam temperature by the
particle count, 3 − 2*w* − *h*, preserves the pressure at each radius.
A reacting wind could reach sound speed elsewhere.

Sunlight splits water into H and OH. At the wind base, products
formed in the [saturated gas below](steam_cold_hydrogen.md) replace
a corresponding share of intact steam. The wind receives the same
share of the energy absorbed in those reactions. The remaining
products return to water below. Within the wind the calculation
follows the depletion of both molecules along the flow and
recomputes the light reaching each layer.

The reference solar spectrum and primary reactions follow the
[cold column calculation](steam_cold_hydrogen.md), with the
[292 K water absorption data](https://arxiv.org/abs/2004.04185)
cut off at 216.328 nm. A second photon can split OH into H and O.
Only photons from 230.5 to 264.9 nm contribute to that step, using
[Leiden OH cross sections](https://home.strw.leidenuniv.nl/~ewine/photo/cross_sections.html).
OH in the wind absorbs light that would otherwise reach deeper layers.
The two wavelength ranges are disjoint. This treatment assigns even
ionising events to neutral products and omits competing absorbers,
absorption by OH below the wind and recombination within it.

At 1 Pa with full delivery, the lower gas supplies fragments from
12.29% of the water and a further 42.05% splits in the wind.
Secondary reactions free 25.13% of the oxygen. At the outer radius
957,934 kg/s travels as steam, 578,736 kg/s as OH, 468,208 kg/s as
atomic oxygen and 93,292 kg/s as atomic hydrogen. Thus only 39.7%
of the hydrogen has to travel as free atoms in this example. The
temperature required for pressure support falls from 362.4 to
226.7 K along a path fitted at 406.9 K for steam alone.

## Where the heat goes

Powers below refer to a square metre of ocean. For the same flow,
ultraviolet absorption supplies 0.674 W/m². Forming the fragments
requires 0.471 W/m², gravitational and kinetic energy increase by
0.069 W/m² and sensible enthalpy increases by 0.004 W/m² relative
to saturated vapour at the base. The resulting 0.129 W/m² credit
before infrared losses applies at the outer radius. Even before
those losses, the gas lacks 0.015 W/m² near 2.98 ocean radii.
Heating farther out can offset an integrated deficit while leaving
too little energy at the level where the gas needs it.

The first comparison counts net cooling in the cores of water
bending and rotational lines. It includes sunlight and radiation
from saturated gas below in those same lines. The entries give
the remaining heat requirement in W/m² on a common 32-shell grid.

| Base pressure, Pa | Zero delivery | Half delivery | Full delivery |
|---:|---:|---:|---:|
| 0.01 | 99.15 | — | 30.21 |
| 0.1 | 72.67 | — | 19.92 |
| 1 | 52.56 | 25.71 | 14.21 |

At 1 Pa with full delivery, suppressing OH dissociation raises the
requirement to 28.45 W/m². Using the alternative water spectrum
through 230.413 nm with OH dissociation gives 15.20 W/m².

For a broader estimate of heating, the second comparison starts
with **gross** emission through both boundaries and subtracts the
ultraviolet credit once. The available power now includes absorption
across the water spectrum, replacing the narrower absorption estimate
above. At 0.01 and 0.1 Pa with full delivery, even allowing the
maximum pressure and speed along every ray and 275 K brightness
from below gives 8.97 and 15.02 W/m² against requirements of
30.75 and 20.63 W/m² from the line cores alone.

At 1 Pa, absorption depends strongly on pressure broadening.
The following estimates include emission in the wings of the two
line groups and restrict the heating estimate to the pressures
and speeds accessible along each ray. The last two columns give
sunlight plus radiation from below in W/m². A 213 K source represents
saturated gas at 1 Pa, while a 275 K source assigns the brightness
of the ocean to the entire lower boundary. Absorption was calculated
on 48 shells for the first three rows and 96 for the last.

| Delivery | Emission shells | Required, W/m² | With 213 K below | With 275 K below |
|---|---:|---:|---:|---:|
| Half | 32 | 34.64 | 20.74 | 28.43 |
| Full | 32 | 20.93 | 18.54 | 25.29 |
| Full | 48 | 21.37 | 18.54 | 25.29 |
| Full | 96 | 22.57 | 18.57 | 25.38 |

On the finest grid the line cores emit 16.44 W/m² and the wings
6.25 W/m². The gas absorbs an estimated 12.79 W/m² of sunlight in
water lines, separate from the 0.674 W/m² of ultraviolet energy
already credited. Balancing the flow would take about 59% of the
additional power available by replacing the cold source with the
warm one, assuming complete conversion of absorbed radiation to heat.
The comparison fixes emission at the cold solution. Recomputing the
populations with the warm source changed gross emission by less
than 0.001 W/m² in the 32-shell test.

## Scope and checks

The [water radiation calculation](steam_heat_balance.md) now uses
local temperatures, overlapping Doppler cores and a separate
population calculation for the bending vibration. Only water
molecules contribute to collisional excitation and de-excitation
in that calculation. Rotational levels within the ground vibrational
state follow thermal equilibrium at water densities of at least
10¹⁷ molecules/m³. The calculation omits rotational lines close to
the bending lines and rotational emission in thinner gas. The
pressure wings use the inverse-square Lorentz approximation with
local steam pressure, water self widths and the air temperature
exponent. They extend from seven thermal widths to
the nearer of 4,096 widths and half the closest line spacing, with
the core populations fixed.

The heating estimates favour escape. They count isolated absorption
lines independently even where they overlap, use total pressure for
broadening, and permit shifts from bulk motion while the emission
calculation uses static gas. The refined estimate limits shifts
within the slower gas and bounds the faster material by its optically
thin absorption. Screening the 6,617,956 water transitions by their
optically thin contributions omits at most 0.03 W/m² in the broad
comparison and 0.0025 W/m² in the finest test under these assumptions.
Additional emission by fragments and other water bands, separation
of species, supplying vapour to the base and escape beyond the
reference radius remain outside the budget.

Increasing the chemistry grid from 192 to 288 shells with finer
ray and wavelength sampling changed the final shares by less than
0.002 percentage points. The four mass fluxes sum to the prescribed
rate within 0.000001 kg/s. The original isothermal bending calculation
at 1 Pa reproduced the earlier net loss within 1%. The cold shortfall
grew from 2.39 to 4.00 W/m² across the radiation tests, which also
vary spectral grouping and input resolution. Its size remains
unconverged. These calculations test the feasibility of a prescribed
loss rate. The actual lifetime and minimum planetary mass remain open.

The [numerical record](../validation/steam_mixed_escape.json) identifies
the inputs, methods and outputs under
`agents/steam_mixed_escape_20261214_Dqc4qIMo` on the research drive.
The earlier near-freezing inputs include `v2/` in the GEEKOM path
only. Nine completed calculations and three stopped diagnostics
used 111.29 seconds on one GEEKOM worker. The diagnostics identified
zero cross sections, a scalar enthalpy routine applied to arrays and
slow iteration of the OH absorption. The completed calculation accepts
physical zeros, checks the vector enthalpies against the original
routine and accelerates the iteration. No climate simulation ran.
