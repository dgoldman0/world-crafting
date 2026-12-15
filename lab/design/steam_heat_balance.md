# Can the atmosphere supply enough heat to lose the ocean?

14 December 2026 · [Numerical record](../validation/steam_heat_balance.json) · [Ultraviolet heating near freezing](steam_freezing.md) · [Waterworld limits](waterworld_limits.md)

**The three proposed steam winds would cool too rapidly to sustain
the loss of an ocean in a billion years under the reference assumptions.**
For an ocean at 275 K on a world with surface gravity 1.5 m/s², the
rate to test is 2.10 million kg/s. The [previous calculation](steam_freezing.md)
found enough ultraviolet energy over the full path to sound speed
to warm and expand that much steam, provided the gas retained the
heat. Water vapour radiates strongly at the required 407–500 K.
The wind would need **29–93 W/m²** more heat even with a generous
estimate of absorption from the Sun and the atmosphere below.

These are powers per square metre of ocean required to maintain
the imposed temperatures. If the gas cools, its emission and escape
rate change together. Subtracting the shortfall from the ocean’s
energy balance would assume that the ocean had supplied it.
The result weighs against rapid escape as hot molecular steam.
Water could still be lost through the escape of hydrogen after
sunlight splits the molecules.

![Radiation escaping the wind exceeds the estimated supply across all three starting pressures. A separate increase in line strengths tests the deepest wind.](../validation/steam_heat_balance.svg)

## Heating from below and cooling to space

The world has 0.0277 Earth masses, 40% of it water. The [three
stationary winds](steam_freezing.md#where-the-energy-is-needed)
start at different pressures above the same saturated atmosphere,
with sunlight at 1.028 astronomical units from a solar twin.
Heating at greater pressure permits a cooler wind to transport
the same mass. The first comparison follows the infrared radiation
that water emits and absorbs as the molecule bends, near 6.3 µm.

The first two power columns count radiation emitted by the wind that
passes out of it. Radiation returning to the atmosphere below cools
the wind even though that energy remains on the planet. The last
column subtracts what the wind absorbs from sunlight and from below.
The lower boundary radiates at the temperature of the saturated gas
where heating begins, 183, 197 or 213 K. Powers are in W/m².

| Start, Pa | Wind, K | To space | Down through the base | From sunlight | From below | Net cooling |
|---:|---:|---:|---:|---:|---:|---:|
| 0.01 | 500 | 52.96 | 33.33 | 0.240 | 0.024 | 86.03 |
| 0.1 | 443 | 43.37 | 21.60 | 0.284 | 0.063 | 64.62 |
| 1 | 407 | 35.33 | 15.14 | 0.320 | 0.153 | 50.00 |

Giving the entire lower boundary the brightness of the 275 K ocean
raises absorption from below to 0.94–1.24 W/m² in this band. Even
that warmer boundary supplies little of what the hot gas emits.

### Can energy return from higher layers?

The largest shortfall in the ultraviolet calculation occurred near
three ocean radii from the centre, where warming and expansion had
cost 0.031–0.036 W/m² more than the available ultraviolet heat.
Dividing each wind at the nearest shell boundary separates radiation
exchanged between the two regions from energy crossing the outer
and lower boundaries. The columns below count photons emitted in
one region and absorbed in the other, in the same bending band.

| Start, Pa | Division, ocean radii | Upper to lower, W/m² | Lower to upper, W/m² | Net outward exchange, W/m² |
|---:|---:|---:|---:|---:|
| 0.01 | 3.01 | 1.92 | 5.60 | 3.68 |
| 0.1 | 3.04 | 1.90 | 4.77 | 2.86 |
| 1 | 3.03 | 1.93 | 4.27 | 2.33 |

The downward radiation alone exceeds the earlier shortfall.
The lower gas sends even more energy upwards, so the net exchange
adds to its cooling. Including the light that escapes through either
boundary, the gas inside the division accounts for 49.5–85.7 W/m²
of the net loss in this band.

Molecular conduction vanishes in an isothermal wind. A separate
estimate gives the upper gas a temperature of 1,173 K while keeping
the original energy demand and geometry. Even that contrast supplies
only about **0.2%** of the integrated conductivity needed to cover
the original ultraviolet deficit alone. This tests molecular
conduction in dilute steam. Bulk circulation and energy transport
by a different mixture require their own calculations.

## How much could other wavelengths change the result?

To favour heating, the next comparison credits the gas with every
photon it could absorb in 6.62 million retained water lines. It counts
overlapping lines separately and includes the molecular bending band.
The estimated input therefore replaces the two input columns in the
first table. Both the incident estimate and the calculation of
escaping bending radiation cover the entire wind up to sound speed.
For the separate set of rotational lines, the calculation of escaping
power includes emission and reabsorption only where the density
exceeds 10¹⁷ water molecules/m³. This choice favours heating.

| Start, Pa | Bending and rotational emission, W/m² | Possible input with cold base, W/m² | Possible input with 275 K base, W/m² | Heat still needed with 275 K base, W/m² |
|---:|---:|---:|---:|---:|
| 0.01 | 105.9 | 7.6 | 12.7 | 93.1 |
| 0.1 | 85.1 | 14.3 | 20.8 | 64.2 |
| 1 | 70.5 | 29.9 | 40.9 | 29.5 |

The last column adds the cost of warming and expansion and subtracts
the larger [ultraviolet heating estimate](steam_freezing.md#what-reaches-sound-speed),
using unrounded values. Even omitting rotational losses leaves
a shortfall of 9.5 W/m² in the deepest case. Raising the brightness
below changes the bending emission by less than 0.013 W/m² in the
paired 32-shell checks, so this comparison retains the reference
emission at the finer resolution.

### The deepest wind is the most sensitive

At 1 Pa, restoring all the water removed by ultraviolet light,
tripling the line strengths and omitting the stimulated emission
correction from the incoming allowance increases the possible
input from 40.9 to 72.5 W/m² at the reference resolution. Refining
the column and spectral bins twice gives a sequence of 73.6 W/m²,
72.5 W/m² and **72.0 W/m²** from coarsest to finest.

Applying the tripled strengths to emission as well as absorption,
with intact steam and a 275 K lower boundary, increases the estimated
output to 82.5 W/m². Reducing the collisional relaxation rate tenfold
lowers the output to 74.6 W/m². Restricting rotational emission and
reabsorption to densities above 10¹⁸ molecules/m³ then lowers it to
70.9 W/m². All three estimates use 48 shells for bending radiation.
With 32 shells the last value was 71.5 W/m².

The final margin of about 1 W/m² depends on which gas emits rotational
radiation. The last refinements changed the incident and emitted powers
by about 0.5 W/m² each. Near balance requires several favourable
assumptions together, and even an adequate total supply would still
have to heat the right layers.

## Consequences for the minimum mass

Near the published lower mass limit, the [two fits to the figures](waterworld_limits.md#how-small-can-the-world-be)
disagree about whether a thawed ocean lasts a billion years.
The rapid steam flow tested here is difficult to sustain even before
charging it for evaporation and lifting through the saturated atmosphere.
A cooler molecular layer could still feed a more dilute upper atmosphere
in which sunlight releases hydrogen. In the [cold saturated
column](steam_cold_hydrogen.md), direct reactions could supply
18–19% of the required hydrogen if both atoms eventually escape
per molecule. Estimating the lifetime requires accounting for
both intact water and escaping fragments.

## Methods and checks

**Infrared radiation.** The [earlier calculation](steam_cooling.md)
provides the 4,560 bending transitions of ordinary water from HITRAN
and the collisional relaxation coefficient of 5.49 × 10⁻¹⁷ m³/s from
[García Muñoz, Asensio Ramos and Faure (2024)](https://arxiv.org/abs/2404.02604).
The lab solves the balance of radiative and collisional transitions
between two vibrational states in 48 spherical shells, with rotations
in local thermodynamic equilibrium within each state. The density of
water follows the saved 192-shell ultraviolet calculation. Tracing
photons by their last emission separates internal transfers and the
two external sources. The outer boundary beyond sound speed is
transparent.

For pure rotation in the ground vibrational state, the calculation
sums overlapping Doppler profiles before integrating transmission.
Excluding centres within 40 thermal Doppler widths of a bending
line leaves 2,643–2,659 transitions. For an isothermal ray, the
intensity change is the difference between the Planck and incident
intensities times the absorbed fraction. The density cut tests the
uncertain rotational populations aloft. Extending the equilibrium
calculation to sound speed increases rotational cooling from
19–20 to 48–63 W/m². The wind calculation omits radiation from
fragments, chemical energy recovery and changes in velocity as the
gas splits and cools.

**Incident power.** The [retained HITEMP lines](steam_cooling.md#incident-power-across-the-water-spectrum)
use equilibrium strengths at the wind temperature. For each line,
integration of the [Voigt profile](https://dlmf.nist.gov/7.19) uses
the pressure width at the base along the whole ray. A flat extension
of the peak across twice the shift at sound speed favours absorption
by the moving gas. The calculation caps the resulting equivalent
width at the optically thin integral. The input estimate excludes
the continuum, lines outside the selection and absorption by other
species. The solar and lower spectra are blackbodies at 5,772 K
and the selected lower temperature. The direct ultraviolet test uses
a separate, shorter wavelength range.

**Conduction.** For radius *x* in units of ocean radius *R* and
cumulative heat deficit *D* per unit ocean area, steady inward
conduction requires ∫κ(*T*) d*T* = *R* ∫ *D*(*x*) d*x* / *x*²
from the heated base to the peak deficit. The [IAPWS 2011 formulation](https://iapws.org/public/documents/w-mwl/ThCond.pdf),
equation 16, gives dilute steam conductivity κ. From the wind temperature
to 1,173.15 K its integral gives 51–54 W/m against a requirement
of 25,665–27,696 W/m. This estimate varies the temperature contrast
only in the conduction calculation.

**Verification.** The 440 K comparison reproduced the archived bending
loss. The sum of the shell losses agreed with both boundary fluxes
combined within 10⁻⁶ W/m². Increasing the bending calculation from
32 to 48 shells changed cooling by less than 0.63%. The separate
angular and spectral refinements changed it by less than 0.004% and
0.09%. Changing the rotational grid from 96 to 192 shells moved
the dense-gas result by less than 0.83%. Refining the line and
column bins changed the whole-spectrum input estimates by less than
1.6%. These checks concern numerical consistency under the stated
assumptions.

The [numerical record](../validation/steam_heat_balance.json) identifies
the sources, methods, controls and eight calculations under
`agents/steam_heat_balance_20261214_sWiWKf32` on the research drive.
They took 117.55 seconds on one GEEKOM worker. The study reused the
saved wind profiles and required zero additional climate simulations.
