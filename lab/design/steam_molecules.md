# Molecular survival in a steam wind

13 December 2026 · [Numerical record](../validation/steam_molecules.json) · [Heating the wind](steam_wind.md) · [Waterworld study](waterworlds.md)

**At the slower loss rates from the printed equations, the steam
becomes too rarefied to behave as a fluid before it reaches the
speed of sound.** At the faster rates fitted to the published
figures, collisions remain frequent. The fastest wind also crosses
the atmosphere so quickly that most of the water could survive
direct ultraviolet exposure. Its main difficulty is the heat
needed to sustain that flow.

These tests use the [saved winds](steam_wind.md) above saturated
steam on a world with surface gravity 2.3 m/s² and radius 3,760 km.
The mass rates come from equation 9 of [Arnscheidt, Wordsworth and
Ding (2019)](https://arxiv.org/abs/1906.10561) and the lab's fit to
their figures. The fit multiplies the squared sound speed by 4/3
to obtain the rate. Given either rate, the lab used the ordinary
isothermal speed to calculate the upper temperature needed at the
pressure where heating starts. Every result below is conditional on
that prescribed motion and temperature.

![The gas becomes rarefied at the printed rates. At the fitted rates it remains collisional, while the energy intercepted by the 480 K wind reaches about 13% of its heat requirement even with the hot vapour data.](../validation/steam_molecules.svg)

## Where collisions become too infrequent

The Knudsen number compares the distance a molecule travels between
collisions with the distance over which the density changes appreciably.
At unity these lengths are equal. A fluid calculation requires the
first distance to be small compared with the second. The table uses
the 0.01 Pa upper boundary of the saved radiation profiles. R denotes
the radius of the ocean and the sonic point is where the predicted
outflow reaches sound speed.

| Ocean, K | Printed rate, radius at unity | Printed rate, sonic radius | Printed rate, Knudsen number at sound speed | Fitted rate, Knudsen number at sound speed |
|---:|---:|---:|---:|---:|
| 440 | 3.18 R | 16.02 R | 314 | 0.0122 |
| 445 | 3.34 R | 15.65 R | 178 | 0.00775 |
| 480 | 6.20 R | 13.20 R | 4.74 | 0.000419 |

At 440 K the slower wind would need to remain a fluid for another
13 planetary radii after the mean free path equals the density scale
height. At the fitted rate the mean free path at the sonic point is
122 km over a density scale height of 9,966 km. Moving the heated
base deeper to 0.1 or 1 Pa preserves this distinction in all three
cases. A kinetic treatment is needed for the slower outflows
([Johnson, Volkov and Tucker 2013](https://arxiv.org/abs/1302.6538)).

## How much steam can survive sunlight

The slow gas is also vulnerable close to its starting height, where
collisions are still frequent. Starting at 0.01 Pa, the first 5%
increase in radius at the printed rates takes 315 years at 440 K,
178 years at 445 K and 4.55 years at 480 K. Even applying the weakest light at the base
throughout this interval gives more than 4.89 lifetimes of exposure
on the ray facing the Sun with the reference water data.
Fewer than 1% of the original molecules would remain neutral water
on that path. This calculation gives the intact gas its full
shielding and extends it beyond the sonic radius at constant sonic
speed. The estimate applies to continuous direct illumination with
water as the sole absorber. Shadow, circulation and new molecules
formed by reactions can change the result.

In the faster winds, gas leaving the heated base can reach the sonic
point in hours or days. To assess the effect of shielding across the
whole flow, the calculation counts the photons intercepted by water
between the base and the sonic point. The last two columns give the
number of direct events possible per 100 water molecules supplied,
counting a dissociation or ionisation as the loss of one neutral
molecule.

| Ocean, K | Fitted wind, K | Travel time from 0.01 Pa | Reference water data | Hot vapour data |
|---:|---:|---:|---:|---:|
| 440 | 1,178 | 9.88 days | 26.6 | 55.9 |
| 445 | 1,233 | 6.69 days | 18.0 | 39.0 |
| 480 | 1,841 | 15.0 hours | 0.875 | 2.97 |

The photon count assumes an intact spherical flow and full exposure
at the sonic sphere. Depletion would reduce absorption by water.
These numbers bound the direct losses in the specified bands and
geometry. They exclude secondary reactions, energetic particles
and water formation. At 480 K the gas can stay largely molecular
under this test. At 440 K the height of heating matters much more.
Starting at 1 Pa increases the fitted travel time to 600 days and
the photon count to 55 or 164 per 100 molecules. A count above 100
means the photon supply could exhaust the incoming water, with the
surviving fraction dependent on depletion and transport.

Thermal dissociation by collisions between water molecules contributes
little in these thin winds. Even in the 1,841 K case the integrated
loss probability from that reaction alone is about 0.0054%. The
larger concern is what happens to hydrogen and oxygen after the
first photon absorption.

## How much of the heat could come from ultraviolet light

The [earlier energy comparison](steam_wind.md#how-much-heat-the-wind-needs)
counted sunlight below 121 nm incident on the entire sonic disk.
The new calculation includes longer ultraviolet wavelengths and
weights each ray by the amount the steam actually absorbs in the
prescribed profile. The table uses the 0.01 Pa starting pressure and
expresses power per unit area of the ocean.

| Ocean, K | Heat needed at fitted rate, W/m² | Reference absorption, W/m² | Hot vapour absorption, W/m² |
|---:|---:|---:|---:|
| 440 | 0.216 | 0.361 | 0.632 |
| 445 | 0.341 | 0.381 | 0.688 |
| 480 | 6.553 | 0.304 | 0.860 |

At 440 K the wind would need 34–60% of this energy as heat. At
445 K it would need 50–89%. Splitting and ionising molecules consumes energy,
and the products can radiate or transport it away. At 480 K even
complete conversion leaves a shortfall of at least 5.69 W/m² in
these two cases.

At 480 K, moving the heated base from 0.01 Pa to 1 Pa raises
absorption in the hot vapour comparison from 0.86 to 3.05 W/m²,
while the required heat falls from 6.55 to 6.13 W/m². The share
available before chemical costs rises from about 13% to about 50%.
Even at that deeper boundary, other wavelengths or energy transported
from outside the heated region would have to supply the difference.

The [ultraviolet heating calculation](steam_heating.md) follows the
energy spent on initial reactions as the water supply diminishes.
The [infrared calculation](steam_cooling.md) tests how much power
the prescribed hot steam would lose. The rates at which hydrogen
and oxygen escape separately and the consequences for ocean lifetime
and temperature remain open.

## Inputs, calculations and checks

### Flow and collision rates

The [archived numerical record](../validation/steam_molecules.json)
identifies the 18 prescribed flows, their input files and the analysis
scripts under `agents/steam_molecules_20261213_RiSZWzdE` on the
research drive. Evaluation of the [isothermal velocity formula](../../python/atmosphere/waterworlds/escape.py)
and mass conservation gives speed v and number density along each path.
The travel time integrates dr/v. The density scale height follows from
the logarithmic density gradient and equals one third of the sonic
radius there.

The mean free path uses [Sharipov and Seleznev, equation 2.3](https://srd.nist.gov/jpcrdreprint/1.556019.pdf)
and the [IAPWS dilute steam viscosity, equation 11](https://iapws.org/public/documents/FPpx6/visc.pdf).
For viscosity μ, pressure p, vapour gas constant Rᵥ and temperature T,
the path estimate is (μ/p)√(πRᵥT/2). All three fitted winds from
0.01 Pa exceed the formulation's 1,173.15 K range. The release
describes the dilute extrapolation through 2,500 K as physically
reasonable. This transport estimate assumes intact water. The
thermal dose integrates water number density times the coefficient
for dissociation in collisions between water molecules from
[Srinivasan and Michael (2006)](https://doi.org/10.1002/kin.20172)
over travel time, using their 300–3,400 K fit. Exposure in lifetimes
is the time integral of the loss rate per molecule. With no
replenishment the fraction surviving an exposure D equals exp(−D).

### Light and water spectra

The common orbit is 0.95679 astronomical units from the Sun. The
[quiet solar spectrum](https://doi.org/10.1029/2008GL036373) covers
10–16 April 2008. Ratios from the [Flare Irradiance Spectral Model](https://doi.org/10.1029/2020SW002588)
scale 15 bands below 175 nm to April 1954 through November 2019.
Longer wavelengths retain quiet values. Omitting the 30 filled solar bins
from 113 to 116 nm changes the reference photon counts by less
than 0.08%.

- The [Leiden water table](https://home.strw.leidenuniv.nl/~ewine/photo/display_h2o_b89e91ccf14bfd7f485dd7be7d789b0a.html)
  supplies the reference dissociation and ionisation cross sections
  from 6.2 to 206.64 nm. [Heays, Bosman and van Dishoeck (2017)](https://arxiv.org/abs/1701.04459)
  describe the database. The numerical record credits the nine
  underlying sources listed in the water file. With unattenuated
  quiet sunlight at one astronomical unit, the combined lifetime is
  24.02 hours, consistent with the [published quiet-Sun rate](https://doi.org/10.3847/PSJ/ade5b2).
- For the hot vapour comparison, [Fateev and colleagues' measurements
  at the Technical University of Denmark](https://www.exomol.com/data/molecules/H2O/1H2-16O/DTU/)
  replace or extend the reference at 118–183 nm with data at 1,630 K
  and 183–230 nm at 1,773.15 K. Each absorbed photon counts as one
  potential neutral loss. These [one-bar measurements](https://doi.org/10.1093/rasti/rzaf020)
  test sensitivity to the absorption data. The pressures and
  temperatures differ from those of the flow. Additional comparisons
  use 573.15 K at 125–190 nm and 1,630 K through 206 or 230 nm.
  The selected intervals exclude missing, zero and negative laboratory
  readings. The data are credited through [ExoMol](https://www.exomol.com/data/licence/)
  under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
  The repository records derived diagnostics and input hashes only.

### Integration

The cross sections are averaged over 0.1 nm solar bins. For each
straight ray the intercepted fraction is 1 − exp(−σN), with σ the
bin cross section and N the water column along the ray. Rays that
hit the opaque base end there. Other rays cross both sides of the
wind. Integration over projected area and wavelength gives photons
per second and absorbed power. The energy calculation precedes
secondary chemistry and cooling. For the separate sunward exposure
check the maximum added column in the assumed exterior equals sonic
number density times sonic radius.

A second integration using the isothermal energy relation for density
and a different distribution of rays agreed on photon counts within
0.025% across the 18 winds and eight spectral choices checked.
Refining the first integration from 512 to 1,024 radial intervals
and from 48 to 96 quadrature nodes changed the checked quantities
by less than 0.033%. One worker on GEEKOM used 1.59 seconds for both
analyses. The work required zero new simulation hours.
