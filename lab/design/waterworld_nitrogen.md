# How much nitrogen could dry the upper air above an ocean?

15 December 2026 · [Numerical record](../validation/waterworld_nitrogen.json) · [Steam comparison](steam_size.md) · [Waterworld programme](waterworlds.md)

**Test the same nitrogen pressures over cold and warm oceans.**
At 8 kPa of nitrogen, water accounts for 8.0% of the molecules
at a saturated surface at 275 K and 43.8% at 310 K. As air rises
and cools, condensation removes water. How much remains above
the coldest layer matters because sunlight can split that water
and hydrogen can escape. The first experiment would estimate how
strongly this cold trap reduces the water fraction in rising air.

The calculations below cover surface conditions, gas composition,
the range of two radiation tables and the conversion between
nitrogen mass and weight. The vertical profiles, heat balance
and escape rates remain to be calculated.

## A comparison with steam on the same world

Use the [275 K reference world](steam_size.md) with radius
2,714 km, mass 0.02772 Earth masses, 40% water by mass and
surface gravity 1.50 m/s². Retain the Sun at 1.02761 astronomical
units for the radiation comparison. Prescribe ocean temperature
for the first profiles, so the sunlight, rotation and tides play
no part in their calculation.

At each temperature, compare pure steam with **0.1, 1, 3, 5, 8,
16, 20, 40 and 100 kPa** of molecular nitrogen. These are surface
partial pressures. Add the saturation pressure of water to obtain
total pressure. Exclude other gases and cloud opacity at first.
The thin end approaches steam, while the thick end permits a check
against existing calculations. The intermediate pressures sample
both sides of the estimated change in upper-air moisture.

| Ocean temperature | Water pressure | Nitrogen pressure at M = 1 | Neighbouring tests | M at 8 kPa nitrogen |
|---:|---:|---:|---:|---:|
| 275 K | 0.698 kPa | 3.92 kPa | 3–5 kPa | 0.49 |
| 288 K | 1.689 kPa | 8.96 kPa | 8–16 kPa | 1.12 |
| 300 K | 3.537 kPa | 17.81 kPa | 16–20 kPa | 2.23 |
| 310 K | 6.231 kPa | 30.09 kPa | 20–40 kPa | 3.76 |

[Wordsworth and Pierrehumbert (2013, equations 18–20)](https://people.seas.harvard.edu/~rwordsworth/papers/wordsworth2013water.pdf#page=9)
compare the latent energy of the vapour with the sensible energy
of the noncondensing gas per unit volume at the surface. At high
values of their ratio M, heat released by condensation can keep
rising air warm enough for water to remain abundant aloft. For
saturated ideal gases the ratio is

    M = mᵥ L(T) eₛ(T) / [Cₚ T pₙ]

where mᵥ is the molar mass of water (0.01801528 kg/mol), L the
latent heat per kilogram from the lab’s saturation curve, eₛ the
saturation pressure, Cₚ the molar heat capacity of nitrogen
(29.12 J/mol/K), T the ocean temperature and pₙ the nitrogen
pressure. Computing the ratio from the two mass densities gives
the same values. For pure steam the denominator vanishes.
The equality estimates where to sample. Locating the change
in humidity requires the vertical comparison.

![Surface water percentages at four ocean temperatures and nine nitrogen pressures. Ten of the 36 mixtures exceed the water range in both infrared tables.](../validation/waterworld_nitrogen.svg)

## Building the profiles

**Specify the dry gas explicitly.** The lab’s [composition routine](../worldlab/derive.py)
accepted all nine pressures with nitrogen as the balance and zero
oxygen, argon and carbon dioxide. At zero carbon dioxide the
usual [climate routine](../../python/atmosphere/radiative_convective/climate.py)
reserves 21.227 kPa for oxygen. It rejected seven pressures through
20 kPa and assigned 53.1% and 21.2% of the dry molecules to oxygen
at 40 and 100 kPa respectively, with argon also present. Supply
the complete gas fractions to the column, radiation and upper-air
calculations. Even the ultraviolet calculation reads the oxygen
fraction when that value is zero. The [stored upper-air fits](../worldlab/curved_air.py)
assume the usual composition and span 268–308 K. Recompute the
profile for the mixture under study and retain the existing
defaults for their original cases.

**Let condensation determine the water left aloft.** The standard
relative humidity falls from 77% at the surface to zero where
pressure reaches 2% of its surface value. Above that level the
prescription alone can produce dry air. Start with a saturated
rising parcel and remove condensate as it forms. The lab’s
[temperature calculation](../../python/atmosphere/radiative_convective/thermodynamics.py)
already includes abundant vapour following
[Ding and Pierrehumbert (2016, equation 12)](https://users.physics.ox.ac.uk/~pierrehumbert/papers/NondilConvAdj2016.pdf).
Use the [steam calculation](../../python/atmosphere/waterworlds/steam.py)
at zero nitrogen and check the approach to that limit.

**Measure water at 1 Pa and at the cold trap separately.** The
earlier wind starts at 1 Pa, where saturated steam is at 212.57 K.
At 200 K the saturation pressure over ice is only 0.163 Pa.
If the rising air has yet to cool to 200 K at the top of the
grid, the existing column routine assigns the top as the tropopause
and imposes the specified temperature there. This can introduce
a spurious cold layer.

Trace the rising parcel to the actual intersection with an
isothermal upper layer at 200 K. Repeat at 180 and 220 K, where
the saturation pressures are 0.00539 and 2.65 Pa. At the
intersection each value is the water partial pressure. Nitrogen
raises the total pressure there. Extend the thermodynamic grid
above 1 Pa as needed, checking whether
collisions and gravity still permit a hydrostatic column. Record
an unresolved intersection if that approximation breaks down.
Above the intersection, retain the water mole fraction found there.
Report the minimum mole fraction, the value at 1 Pa and the
temperature, pressure, height, gravity and number density at
both levels. Halve the integration step and double vertical
resolution to measure numerical changes against the differences
between neighbouring pressures. Inspect raw fractions before
clipping, check the saturation limit and integrate the nitrogen
mass implied by each profile.

Adding nitrogen dilutes water at the surface even before the
parcel rises. To separate that dilution from drying by ascent,
divide the water mole fraction at 1 Pa by its surface value.
Compare this ratio and the absolute water fraction against
nitrogen pressure. Refine the intervals with the largest changes
per doubling of pressure. A change that shifts with the assumed
upper temperature warrants a thermal calculation before assigning
a pressure threshold.

## Heat balance and escape

The [stored comparison with the PyRADS radiation code](../../python/atmosphere/radiative_convective/validation.json)
used saturated profiles at 100 kPa dry nitrogen and constant
gravity. With matched water absorption data, outgoing infrared
fluxes agreed within 0.40% in eight cases at Earth or lunar
gravity. Across twelve cases using the lab’s default data the
largest difference was 2.42% at 360 K and lunar gravity. These
are comparisons between codes for water absorption alone.

The [infrared tables](../validation/gas_tables.json) cover water mole fractions
through 0.5, pressures from 0.1 to 316,228 Pa and temperatures from
100 to 375 K. The routine table accepts 18 mixed surface states.
The complete table covers eight more, including 8 kPa nitrogen
at 275 and 288 K. Ten mixtures exceed the water limit in both
tables. Check every atmospheric layer individually.
Treat the upper extension below 0.1 Pa separately.

Compare the spectra line by line on either side of the table
limit and against steam, using the same water data,
[solar spectrum and smooth ocean](steam_reflection.md),
[spherical geometry](steam_shell.md) and boundary temperatures.
Check spectral resolution in the thin gas. Separate changes in
the temperature profile from pressure broadening, molecular
scattering and absorption during collisions. The stored
nitrogen–water collision data cover 1,930–2,830 cm⁻¹ and 250–350 K.
Test the sensitivity to colder layers and to using air in place
of nitrogen for broadening and scattering. Add clouds after
measuring the clear-sky heat balance.

An escape calculation would then need the upward transport of
water and hydrogen through nitrogen, the splitting and reformation
of water, and the energy available to each escaping species.
The [steam size comparison](steam_size.md) tested the energy cost
of a prescribed loss rate. Its 2,500–2,700 km interval applies
to those flows. Surface liquid, water survival and retention of
each atmospheric gas over a billion years remain separate tests.

## From pressure to the amount of nitrogen

Fixing surface nitrogen pressure isolates the response to warmer
water at that pressure. To follow one world through warming,
conserve nitrogen mass.
For a planet of mass B and radius R let f be the fraction of B
in atmospheric nitrogen. Its mass times surface gravity g divided
by surface area is

    Pᵢ = f B g / (4πR²) = f g² / (4πG)

where G is the gravitational constant. An inventory equivalent
to 8 kPa by this convention on the reference world gives
f = 2.982 × 10⁻⁶. The same fraction on the [15 saved bodies](steam_oxygen.md)
from 2,299 to 3,998 km radius gives **5.18 to 22.10 kPa**.
This weight per area differs from the nitrogen partial pressure
in a moist atmosphere. Solve for that pressure by summing nitrogen
mass over spherical layers using each layer’s area, gravity and
nitrogen mass fraction. Include dissolved nitrogen when conserving
the combined inventory of air and ocean.

For a later oxygen comparison, replace 8 kPa of nitrogen with
8 kPa of oxygen, the pressure imposed in the [ocean experiments](wave_mixing.md).
Then compare 8 kPa of each gas with 16 kPa of nitrogen at the
same dry pressure. Estimating how much oxygen the world produces
requires a separate calculation. The final mixture for the
survey remains open. The [three-dimensional comparison](waterworlds.md)
retains its separate all-ocean world with 1.2 atmospheres of air
and a 29.5-day solar day.

The [numerical record](../validation/waterworld_nitrogen.json)
identifies the source files, stored products and arithmetic.
The scripts and checks are archived on the research drive under
`agents/nitrogen_design_20261215_3LkwYoSG`.
