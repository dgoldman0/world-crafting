# Hydrogen production and oxygen escape above a 275 K ocean

14 December 2026 · [Numerical record](../validation/steam_cold_hydrogen.json) · [Steam wind heat budget](steam_heat_balance.md) · [Waterworld limits](waterworld_limits.md)

**The first reactions in cold, saturated steam release about 9–10%
of the hydrogen needed to consume this world's water in a billion
years.** The [comparison world](steam_freezing.md) has 0.0277 Earth
masses, surface gravity of 1.5 m/s² and 40% water by mass. Losing
that water in a billion years would require the escape of **235,000
kg of hydrogen per second**, the hydrogen in 2.10 million kg of
water per second.

Under the reference sunlight, two estimates of water absorption
give 21,000–23,000 kg/s of neutral hydrogen atoms in the initial
reactions. Crediting both hydrogen atoms in every affected molecule
raises the count to **42,600–45,100 kg/s**, or **18–19% of the target**.
Releasing the second atom requires further energy. Even then, the
hydrogen formed at depth must reach the escaping gas before it
combines with other fragments to form water again.

The [previous calculation](steam_heat_balance.md) found too little
heat to maintain the three proposed hot steam winds. The shortage
of hydrogen in the cooler column also weighs against rapid water
loss. A world near the
[published lower mass limit](waterworld_limits.md#how-small-can-the-world-be)
could therefore retain water longer than the faster fits to the
published figures suggest. The two calculations test different
atmospheres. The actual escape rate depends on how much water flows
out intact and where the gas heats, dissociates and separates.
In the [combined calculation](steam_mixed_escape.md), 39.7% of the
hydrogen travels as free atoms at the outer radius of the wind
starting at 1 Pa when all the fragments from below reach the wind.
Steam and hydroxyl account for the rest. Sustaining that flow still
requires more heat than the cold lower boundary and Sun supply
under the reference assumptions.

![Crediting both atoms per event gives 18.14% and 19.20% of the required hydrogen. In a neutral gas the fraction of oxygen lost with it depends strongly on the hydrogen abundance.](../validation/steam_cold_hydrogen.svg)

## Where sunlight splits the water

The [earlier geometric estimate](steam_freezing.md#how-far-the-result-extends)
counted every photon incident on an opaque disk out to the 0.01 Pa
radius. Including wavelengths through 243.04 nm, energetic enough to
form atomic hydrogen and hydroxyl, supplied 106% of the required count.
In the cold column, water vapour absorbs very little of that longer
wavelength light. The calculation below follows each ray through
the whole atmosphere, including gas beyond the edge of that disk.

Each percentage compares the number of primary dissociations and
ionisations with the required 7.58 × 10¹⁷ water molecules per square
metre of ocean per second. It also gives the fraction of the hydrogen
target if both atoms escape per event. The first two percentage columns
count successively deeper layers from space. The median pressure divides
the primary events equally by number.

| Water absorption data | Above 0.01 Pa | Above 1 Pa | Entire column | Median pressure, Pa |
|---|---:|---:|---:|---:|
| Leiden through 206.64 nm | 4.85% | 10.18% | 10.59% | 0.015 |
| Cutoff at 216.328 nm | 4.13% | 7.00% | 19.20% | 8.77 |
| Extrapolation to 230.413 nm | 4.13% | 6.92% | 18.14% | 7.97 |
| Continued to 243.04 nm | 4.13% | 6.92% | 18.15% | 7.99 |

The two central rows use the [292 K prescriptions of Ranjan and colleagues](https://arxiv.org/abs/2004.04185).
Starting at 192.1 nm the calculation assumes that each photon
absorbed by water causes one neutral dissociation. Those wavelengths
account for 75–77% of the events in these two rows. A lower yield
would decrease hydrogen production.

The two prescriptions differ even where they overlap. Between 192.1
and 216.328 nm, the extrapolation reduces the absorbed count by 2.20
percentage points of the target. Light beyond 216.328 nm restores
only 1.15 points. Continuing the final logarithmic slope to 243.04 nm
adds less than 0.005 percentage points. The continuation tests sensitivity
to absorption beyond the [published table](https://github.com/sukritranjan/ranjanschwietermanharman2020/blob/8b3b2d706fff4279a5a467e413b68eb311167c7f/H2O_prescriptions.txt).

In both central cases most of the reactions occur deeper than 1 Pa.
If only the products formed above 0.01 Pa escaped, the hydrogen supply
would fall to about **9,700 kg/s**. The two pressures measure where
the fragments form. Transport, collisions and chemistry determine
which fragments escape.

### The second hydrogen atom

Most of the neutral reactions produce one hydrogen atom and one
hydroxyl radical, OH. The [Leiden branching estimates](https://home.strw.leidenuniv.nl/~ewine/photo/H2O_photodissociation_branching.html)
also include a smaller branch that produces oxygen. Assigning
molecular hydrogen to that branch, then testing two free atoms
where the photon has sufficient energy, gives 8.95–9.64% of the
required hydrogen in the initial neutral products across the two
central spectra. An isolated OH radical in unobstructed sunlight
at this orbit has a mean photodissociation time of 35.4 hours.
Shielding, chemical reactions and the time available for further
illumination affect the second atom.

Energy also constrains this favourable count. Splitting the vapour
completely into neutral atoms in their ground states at the rates
of the two central rows costs 0.210–0.222 W/m² of ocean. Water itself
absorbs only 0.141–0.149 W/m² in the reaction bands. Further absorption
by the fragments or other sources of energy would have to supply
the difference as well as the work of escape.

## Sensitivity to an extended atmosphere

A hot wind intercepts more sunlight because water spreads over
a larger area. To measure this effect, the following test replaces
the gas above each starting pressure with the corresponding
[imposed wind](steam_freezing.md#where-the-energy-is-needed) at
2.10 million kg/s. The earlier ultraviolet test used the Leiden data
and stopped rays at the wind base. This calculation uses the two
292 K prescriptions on the same wind profiles and follows rays
through the cold gas below, including the far side where a ray
misses the ocean. A molecule destroyed in the wind ceases to absorb.
The final column restores the full molecular density everywhere
to favour absorption.

| Start, Pa | Wind, K | In the wind | Below the wind | Combined | Combined with intact steam |
|---:|---:|---:|---:|---:|---:|
| 0.01 | 500 | 30.2% | 14.0–15.0% | 44.2–45.2% | 46.7–47.7% |
| 0.1 | 443 | 37.9% | 12.8–13.9% | 50.7–51.8% | 55.0–56.1% |
| 1 | 407 | 44.8–44.9% | 11.2–12.2% | 56.1–57.1% | 62.4–63.5% |

These counts describe where photons could destroy molecules along
a prescribed flow. The lower atmosphere stays saturated, and the
test credits its fragments separately even though the wind already
starts with the full molecular supply. Water still intact at sound
speed can leave the world and split farther out. Consequently the
percentages constrain direct hydrogen production below that point.
They set no limit on the amount of intact steam that escapes.

## How much oxygen accompanies the hydrogen?

The [neutral drag approximation](steam_hydrogen.md#when-oxygen-must-be-included)
of [Luger and Barnes, equations 3–4](https://arxiv.org/pdf/1411.7412)
tests a specified hydrogen flux. At 400 K, with two hydrogen atoms
per oxygen atom in the escaping layer, collisions begin to drag
oxygen upwards at 1.94 × 10¹⁶ hydrogen atoms per square metre of
ocean per second, or **1.28% of the target**. The 400 K temperature
refers to the atomic flow. The ocean remains at 275 K.

The same percentage applies to the [larger world](steam_hydrogen.md#when-oxygen-must-be-included)
at the same atomic temperature and composition. The drag threshold
scales with surface gravity. At fixed water mass fraction and loss
time, the required particle flux scales with planetary mass divided
by surface area, hence also with gravity.

| Assumed source of escaping hydrogen | Hydrogen, kg/s | Oxygen, kg/s | Share of the associated oxygen lost |
|---|---:|---:|---:|
| Full billion-year target | 234,782 | 1,839,594 | 98.7% |
| Entire column, cutoff | 45,077 | 333,966 | 93.3% |
| Entire column, extrapolation | 42,595 | 314,271 | 93.0% |
| Above 0.01 Pa, cutoff | 9,700 | 53,193 | 69.1% |
| Above 0.01 Pa, extrapolation | 9,697 | 53,165 | 69.1% |

For the two whole-column rates, varying the atomic temperature
from 200 to 1,500 K gives 91.6–95.2% oxygen loss. Separation of
the gases matters more. If hydrogen accounts for 90% of the atoms
at the base of the flow, keeping the same hydrogen flux and 400 K
temperature reduces the escaping share to **about 20%** of the
oxygen originally bound in the water. The two dots on each curve
mark the two whole-column rates. The mixture at this level is a
sensitivity assumption.

With the two-to-one mixture, the escaping oxygen flux above the
drag threshold is half the difference between the hydrogen flux
and that threshold. The oxygen left behind therefore amounts to
23,800 kg/s in each row. At constant surface gravity, retaining
it all in the atmosphere would add the weight of **0.122 bar per
million years**. In about 57,400 years that weight would equal
the initial vapour pressure of 698 Pa, long before the ocean
lost much water. Reactions with hydrogen, uptake by the ocean
and changes in the escaping mixture could alter that amount.
The [calculation of dissolved oxygen](steam_oxygen.md) extends
that comparison to 86,000 years if all the oxygen left behind
forms O₂ and the entire liquid ocean exchanges gas with the
atmosphere throughout. The pressure comparison measures how quickly
oxygen could matter.

## Methods and checks

The [near-freezing world](steam_freezing.md#how-the-comparison-works)
receives the reference solar spectrum at 1.02761 astronomical units.
The [spectral calculation](steam_hydrogen.md#spectra-and-numerical-controls)
uses the 1954–2019 mean activity scaling below 175 nm and the
quiet reference at longer wavelengths. Changing the shorter wavelengths
between the quiet and solar maximum cases gives 17.95–19.42% of
the target across the two central prescriptions. A younger star
requires its own history.

The spherical hydrostatic column follows saturation down to a
pressure of 10⁻¹⁰ Pa, with gravity decreasing outwards. The outer
gas may become collisionless. Truncating the column at 10⁻⁶ Pa
changes the totals by less than 0.11 percentage points. A 250 K
isothermal continuation above 0.01 Pa ending at 10⁻⁸ Pa raises
the two central estimates to 19.48–20.53%. The molecular opacities
stay fixed across these temperature tests. The calculation excludes
scattering, competing absorbers, destruction by secondary electrons
and chemical chains. The [earlier energy calculation](steam_heating.md#energy-of-the-products)
identifies the molecular data and reaction thresholds.

The numerical checks compare the original and refined grids, the
integrated fluxes and the particle budgets.

* The archived 440 K totals and upper counts for the larger world
  reproduced at the original precision. Integrating straight through
  each ray and summing the shell absorptions agreed within 2 × 10⁻¹¹
  in relative terms for the cold columns.
* Increasing the cold grid from 40 to 60 layers per pressure decade
  and refining the ray integration changed totals by less than 0.0003
  percentage points. Doubling the wavelength quadrature order changed
  them by less than 0.0005 points. Increasing the wind grid from 192
  to 288 shells with finer ray and wavelength sampling changed combined
  totals by less than 0.003 points.
* The local crossover mass at two radii reproduced the oxygen flux.
  The sum of escaping hydrogen, escaping oxygen and retained oxygen
  matched the water mass flux in each trial. The [location of
  separation](https://arxiv.org/abs/2402.06933), ionisation and the
  gas energy balance remain physical uncertainties.

The [numerical record](../validation/steam_cold_hydrogen.json) identifies
the input files, archived methods and checks under
`agents/steam_cold_hydrogen_20261214_m1ALX8B4` on the research drive.
For the three inputs from the near-freezing study, the GEEKOM paths
include a `v2/` directory. The local files are directly in that
study’s archive with the same hashes. Four calculations took 8.74 seconds
on one GEEKOM worker and required zero additional climate simulations.
