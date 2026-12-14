# Hydrogen loss, oxygen drag and the temperature of the ocean

13 December 2026 · [Numerical record](../validation/steam_hydrogen.json) · [Wind cooling](steam_cooling.md) · [Waterworld study](waterworlds.md)

**Slow water loss can leave the ocean hotter.** At 0.95 astronomical
units from the Sun, a fixed albedo of 0.20 gives an ocean at 466 K
with the faster escape rates fitted to the published figures. With
very little energy lost to escape, the same atmosphere gives 502 K.
At 0.94 astronomical units the corresponding comparison goes from
481 K to a surplus of absorbed sunlight across the whole open-water
table, which ends at 600 K.

The [earlier energy tests](steam_cooling.md) make a sustained hot
wind of intact steam difficult to explain at the fitted rates.
Losing hydrogen separately could still destroy the water. Two
conditions matter for that possibility. Sunlight must release
hydrogen fast enough, and escaping hydrogen transfers momentum to
the heavier oxygen. At the rate needed to consume the ocean in a
billion years, a neutral atomic flow in the proportions of water
would remove about 99% of the oxygen as well.

![Water photolysis and escape cooling on the low-gravity world. The two water spectra agree high in the atmosphere and differ at depth. The three temperature curves separate sharply inward of 0.96 astronomical units.](../validation/steam_hydrogen.svg)

## The sunlight needed to release hydrogen

The [comparison world](steam_escape.md) has surface gravity 2.3 m/s²,
radius 3,760 km and 1.949 × 10²³ kg of water. Dividing that inventory
by one billion Julian years gives a water loss of 6.175 × 10⁶ kg/s.
Each square metre of ocean would have to lose the hydrogen in
1.162 × 10¹⁸ water molecules each second. That rate serves as a
common denominator throughout the photon comparisons.

The table counts each dissociating or ionising photon absorbed by
water as one opportunity to destroy a molecule permanently. A share
of 100% would suffice if each event released both hydrogen atoms
and both escaped. The table uses the saved saturated atmospheres
at a common distance of 0.95679 astronomical units, with a cold
hydrostatic extension above the last saved level at 0.01 Pa.

| Ocean, K | Leiden | Cutoff near 216 nm | Extrapolation to 230 nm | Continued to 243 nm | Hot vapour | Above 0.01 Pa alone, extrapolation to 230 nm |
|---:|---:|---:|---:|---:|---:|---:|
| 440 | 6.8% | 15.8% | 33.4% | 35.2% | 47.1% | 2.11% |
| 445 | 6.8% | 15.9% | 33.8% | 35.8% | 47.4% | 2.13% |
| 480 | 7.2% | 16.6% | 36.3% | 39.8% | 49.8% | 2.27% |
| 585 | 8.1% | 18.5% | 40.8% | 49.5% | 56.0% | 2.61% |
| 600 | 8.2% | 18.8% | 41.2% | 50.6% | 56.7% | 2.65% |

The difference between the two published prescriptions of
[Ranjan and colleagues (2020)](https://arxiv.org/abs/2004.04185)
comes largely from light absorbed at depth. With the 440 K ocean,
half of the absorptions occur above 33 Pa in the cutoff calculation.
With the longer tail, the corresponding pressure rises to about
2,300 Pa. The two prescriptions give nearly the same number above
0.01 Pa. Replacing the cold extension with a 400 K hydrostatic layer
increases the share above that boundary from 2.11% to 2.78% in the
longer calculation. The supply from deeper layers depends on mixing,
chemical reactions and the return of water to the ocean.

Geometry alone also limits what direct photons can do. To intercept
one photon per required molecule, a completely opaque disk absorbing
all light through 230.413 nm would need a radius of 1.98 ocean
radii. Counting even the light out to 243.04 nm, the ground-state
limit for H + OH, reduces that radius to 1.56. The 0.01 Pa surface at
440 K has radius 1.35. The calculated shares apply to these columns
and the specified solar spectrum. A more extended absorbing wind,
secondary chemistry, loss of intact water and a more active young
star are separate possibilities.

### The second hydrogen atom

A common primary reaction releases one hydrogen atom and a hydroxyl
radical, OH. In unattenuated sunlight at the comparison orbit, the
[Leiden OH spectrum](https://home.strw.leidenuniv.nl/~ewine/photo/data/photo_data/cross_sections/OH/OH_0.1nm.txt)
gives a mean photodissociation time of 110,400 seconds. About half
the rate comes from light at wavelengths of 250 nm and longer in
this spectrum, which represents lines with a width of 1 nm.

The [faster hot winds](steam_heating.md) provide a separate test of
timing. Assigning one OH to every primary loss at the radius of
that loss, then exposing it to unattenuated sunlight for the
remaining flight, would split about 52% of the OH before sound speed
at 440 K, 44% at 445 K and 11% at 480 K. These percentages assume
heating from 0.01 Pa and the hot vapour data. Placing production at
the two edges of each shell changes the result by less than 0.6
percentage points. The exercise excludes shielding, gas reactions
and later losses beyond the sonic point. The cold columns above
have different residence times.

## When oxygen must be included

For the [binary flow approximation of Luger and Barnes, equations
3–4](https://arxiv.org/pdf/1411.7412), take the base of the escaping
gas to contain two neutral hydrogen atoms for each oxygen atom.
Let F be the hydrogen number flux per unit ocean area. The onset
of oxygen drag occurs at

    F* = b g (mO − mH) XH / (k T)

where XH = 2/3, k is Boltzmann's constant and the adopted binary
diffusion parameter b is 4.8 × 10¹⁹ (T/K)^0.75 m⁻¹ s⁻¹. With
constant composition and temperature, the dilution of a steady
spherical particle flux and the decrease in gravity each scale as
inverse radius squared. Their ratio therefore has the same value
when both are referred to the ocean.

Above F*, the oxygen flux equals (F − F*)/2. Below it, the
approximation gives zero oxygen escape. At 400 K the threshold is
2.97 × 10¹⁶ hydrogen atoms/m²/s, or 1.28% of the required
2.324 × 10¹⁸ hydrogen atoms/m²/s. Hydrogen alone can escape at
this threshold. At the full target rate, 98.72% of the oxygen
escapes. Varying the assumed temperature from 200 to 1,500 K gives
98.48–99.08%. Even doubling the diffusion parameter at 400 K gives
97.45%.

With the nominal diffusion parameter at 400 K, the gravitational
power is 0.297 W/m² compared with 0.301 W/m² for removing the water
intact. The remaining oxygen would add the weight of about 0.29 bar
per million years if all of it accumulated at the surface under
constant gravity. Doubling the diffusion parameter reduces the power
to 0.294 W/m² and raises the pressure increase to 0.57 bar per
million years. Composition changes and oxygen sinks would alter the
accumulation rate. This is a
local collisional test of a specified flux. A hydrogen-rich layer
above separated oxygen, appreciable ionisation, a composition
gradient or a collisionless exosphere requires another treatment.
[Modirrousta-Galian and Korenaga (2024)](https://arxiv.org/abs/2402.06933)
discuss the dependence on where separation is evaluated.
[Johnstone (2020)](https://arxiv.org/abs/1912.07027) calculated the
transition from water to escaping atoms and ions under much stronger
stellar irradiation.

In addition to gravity, producing free H and O from water vapour
at the target rate requires about 1.77 W/m² at ground-state formation
energies. Returning the retained oxygen to O₂ lowers the combined
chemical and gravitational cost to 2.06 W/m². Evaporation is extra.
The chemical term depends on final products. Recombination can
return energy while also changing how much water is lost.

## How escape affects ocean temperature

The [saved area and radiation curves](steam_density.md) use saturated
vapour density in the hydrostatic calculation. The table changes
only the power removed by the outflow, preserving the 5,772 K Sun,
1,361 W/m² solar irradiance at one astronomical unit and albedo 0.20.
The printed and fitted rates use the same evaporation and gravity
terms, with the fitted rate calculated by multiplying the squared
sound speed in the rate formula by 4/3. The last column gives the
albedo that would reproduce the fitted ocean temperature with zero
escape cooling.

| Distance, astronomical units | Fitted rate, K | Printed rate, K | Zero escape cooling, K | Equivalent albedo |
|---:|---:|---:|---:|---:|
| 1.000 | 310.25 | 310.25 | 310.25 | 0.2000 |
| 0.960 | 424.47 | 425.07 | 425.07 | 0.2002 |
| 0.95679 | 442.01 | 445.69 | 445.69 | 0.2009 |
| 0.950 | 466.31 | 502.00 | 502.08 | 0.2068 |
| 0.945 | 475.25 | 552.86 | 557.93 | 0.2133 |
| 0.9425 | 478.31 | 572.02 | 593.79 | 0.2169 |
| 0.940 | 481.02 | 584.11 | Surplus through 600 | 0.2205 |

The effect grows rapidly near the inner end of the table. At 0.94
astronomical units, the 480 K state needs 9.46 W/m² of energy export
in addition to the tabulated thermal emission. At 600 K the surplus
is still 1.79 W/m². For scale, inserting the target water flux at
600 K costs 0.34 W/m² for evaporation and lift. If it escapes as
atoms with the calculated oxygen drag, including dissociation
raises this to 2.10 W/m². But even the longer published water
spectrum permits only about 0.89 W/m² in that accounting if each
primary leads to permanent loss and the oxygen drag is recalculated
at the reduced flux. Each comparison replaces the entire export
term. The energy terms are alternative balances.

Increasing the albedo to 0.2036 would remove the 600 K surplus
through reflection alone. Also, with ideal gas density in the
height calculation, the zero-escape curve still intersects at
580 K. The result at 0.94 astronomical units is therefore sensitive
to both reflectivity and atmospheric thickness. It leaves open
whether the actual ocean finds an equilibrium within the table,
and the table supplies no temperatures above 600 K.

The [clear-sky calculation](steam_reflection.md) replaces the fixed
20% with reflection by steam and a smooth ocean, then compares
the resulting temperatures under the two stellar spectra.

## Spectra and numerical controls

The [spectral inputs](steam_molecules.md) extend through 206.64 nm
for Leiden water. The two [published prescriptions](https://github.com/sukritranjan/ranjanschwietermanharman2020/blob/8b3b2d706fff4279a5a467e413b68eb311167c7f/H2O_prescriptions.txt)
at 292 K replace that spectrum from 192.1 nm to their final valid
samples at 216.328 or 230.413 nm. The continuation beyond 230.413 nm
is a lab sensitivity using the final logarithmic slope fitted above
211 nm. The separate hot comparison uses the Danish spectra at
1,630 and 1,773 K. These changes of opacity probe sensitivity to
the input data. The gas follows the temperature of its own column.

Above 0.01 Pa the calculation integrates hydrostatic balance with
variable gravity to 10⁻¹⁰ Pa, using the lab's [ice saturation
curve](../../python/atmosphere/waterworlds/steam.py). The extension
defines a cold column for photon counting. Its outermost gas may
be too rarefied to remain hydrostatic. Moving the cutoff to 10⁻⁸ Pa
changes the 440 K extrapolated share by less than 0.01 percentage
points. The gas stays intact for this count and the calculation
omits clouds, competing absorbers and scattering. A photon that
ionises a molecule counts once. The calculation assigns no extra
destructions to an energetic electron.

The [numerical record](../validation/steam_hydrogen.json) identifies
the files under `agents/steam_hydrogen_20261213_kMajXY7c` on the
research drive, including hashes for the lab profiles, water and
hydroxyl spectra and solar input. The solar flux uses the
1954–2019 mean scaling through 175 nm and the quiet reference at
longer wavelengths. The archive includes the original licence for
the 292 K data. The OH file credits Hrodmarsson, van Dishoeck and
Dalgarno, and Heays and colleagues.

- Shell absorption agreed with direct integration over wavelength
  and projected area within 5 × 10⁻¹² in relative terms. At 440 and
  600 K the change from 20 layers per pressure decade and two rays
  per annulus to 40 and three changed the reported total fractions
  by less than 0.0022 percentage points. Doubling the integration
  order within the wavelength intervals changed the checked fractions
  by less than 0.00005 percentage points.
- The local crossover mass at 2.8 ocean radii reproduced the oxygen
  flux from the difference of particle fluxes. The printed and fitted
  temperature calculations reproduced the three earlier comparisons.
  Shape-preserving cubic interpolation in place of the tabulated
  linear interpolation changed the roots checked by less than
  0.17 K. The finer height integration changed the zero-escape roots
  by less than 0.10 K. The extra digits identify the calculations.
- One worker on GEEKOM used 10.11 seconds for the static comparisons.
  These results require zero additional climate simulation hours.
  Determining the physical loss rate requires the coupled composition,
  energy and momentum balance of the upper gas.
