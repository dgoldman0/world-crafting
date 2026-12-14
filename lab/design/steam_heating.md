# Ultraviolet heating of a steam wind

13 December 2026 · [Numerical record](../validation/steam_heating.json) · [Molecular survival](steam_molecules.md) · [Infrared cooling](steam_cooling.md)

**For winds starting at 0.01 Pa, direct ultraviolet heating
falls short of the power needed to sustain the faster steam winds.**
Over the 440 K ocean, the water can intercept 0.534 W/m² in the hot
vapour comparison. Splitting and ionising it leaves 0.141–0.152 W/m²
for heating if each absorbed photon destroys one molecule and the
gas retains all the excess energy. The wind needs 0.222 W/m² to warm
and expand before it reaches sound speed.
Infrared emission adds a much larger loss to that requirement.

The comparison concerns the [steam world](waterworlds.md) with
surface gravity 2.3 m/s² and ocean radius R of 3,760 km. The mass
rates come from the lab's fit to the figures of
[Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/abs/1906.10561).
The authors used an isothermal wind at ocean temperature as an upper
estimate of escape. The lab first multiplies the squared sound speed
by 4/3 to reproduce the faster rates and then uses the ordinary sound
speed to find the [upper temperatures](steam_wind.md) required at
those rates above a cooler saturated column. The results below test
whether the gas can stay that hot.

![Ultraviolet energy intercepted and retained in the 440 K case. By the radius where half the expansion work is complete, the primary reactions leave a quarter of the power needed up to that point.](../validation/steam_heating.svg)

## From absorbed photons to heat

At 0.01 Pa the saturated gas starts at 183 K. Each power in the
table refers to a square metre of ocean, integrated from that level
to the sonic point. All three oceans receive the same sunlight at
0.95679 astronomical units. The hot vapour data extend to 230 nm.
The two ends of each interval differ in the chemical products of the
oxygen branch.

| Ocean, K | Prescribed wind, K | Required, W/m² | Absorbed by intact water, W/m² | Absorbed with water loss, W/m² | Excess after reactions, W/m² | Water surviving to sound speed |
|---:|---:|---:|---:|---:|---:|---:|
| 440 | 1,178 | 0.222 | 0.632 | 0.534 | 0.141–0.152 | 52.5% |
| 445 | 1,233 | 0.352 | 0.688 | 0.619 | 0.163–0.175 | 64.9% |
| 480 | 1,841 | 7.135 | 0.860 | 0.855 | 0.187–0.194 | 97.0% |

In the 440 K case, allowing for the destruction of absorbers reduces
the intercepted power by 0.098 W/m². The primary reactions consume
another 0.383–0.393 W/m². In this comparison most neutral molecules
yield a hydrogen atom and a hydroxyl radical. The excess also includes energy that
the fragments could radiate away or remove from the flow, so the
calculation favours heating.

Where the energy becomes available matters even if subsequent
reactions can return some of it. In the first 5% increase in radius
above the heated base, the wind requires 0.069 W/m² and receives
0.004 W/m² at the lower end of the excess range. By 2.39 R it needs
0.141 W/m² and receives 0.034 W/m². Half the excess becomes available
only beyond 4.07 R. Using it to heat the denser gas nearer the ocean
would require inward transport.

The [earlier wind estimate](steam_wind.md) used the heat capacity
of steam at 300 K. Accounting for its variation with temperature raises
the 440 K requirement from 0.216 to 0.222 W/m². Of this, 0.060 W/m²
heats the gas and changes its speed across the thin starting layer,
while 0.162 W/m² replaces the work of expansion. At 480 K the
corresponding total rises from 6.553 to 7.135 W/m². These estimates
stop at sound speed and exclude the cost of evaporating the water
and lifting it through the saturated column below.

## Starting deeper

The fixed velocity and density fields describe steam throughout.
When sunlight destroys much of the water, fragments change the gas
pressure, sound speed and opacity. The survival percentages below
measure how far the assumed steam composition departs from the
composition calculated along those paths.

| Ocean, K | Base, Pa | Required, W/m² | Reference excess, W/m² | Hot vapour excess, W/m² | Reference survival | Hot vapour survival |
|---:|---:|---:|---:|---:|---:|---:|
| 440 | 0.01 | 0.222 | 0.120–0.134 | 0.141–0.152 | 74.9% | 52.5% |
| 440 | 0.1 | 0.218 | 0.166–0.185 | 0.172–0.183 | 63.3% | 22.2% |
| 440 | 1 | 0.218 | 0.207–0.230 | 0.149–0.155 | 52.1% | 2.8% |
| 445 | 0.01 | 0.352 | 0.129–0.143 | 0.163–0.175 | 82.6% | 64.9% |
| 445 | 0.1 | 0.344 | 0.186–0.206 | 0.225–0.240 | 73.6% | 39.2% |
| 445 | 1 | 0.343 | 0.240–0.266 | 0.248–0.263 | 64.7% | 17.2% |
| 480 | 0.01 | 7.135 | 0.098–0.105 | 0.187–0.194 | 99.1% | 97.0% |
| 480 | 0.1 | 6.473 | 0.191–0.205 | 0.377–0.392 | 98.2% | 93.3% |
| 480 | 1 | 6.274 | 0.291–0.312 | 0.572–0.594 | 97.2% | 89.3% |

Starting deeper at 440 K allows a larger mass of vapour to absorb
light, but the gas also spends longer in sunlight. At 1 Pa the hot
data would give 0.354 W/m² after reactions if the water remained
intact throughout the calculation of absorption. In the calculation
that removes each molecule after one event, only 2.8% survive, and
the available power falls to 0.149 W/m² for the same products.

With the reference spectrum at 1 Pa the reaction products can decide
whether ultraviolet heating alone covers expansion and heating. At
solar maximum even the lower of the two excesses increases from
0.207 to 0.241 W/m², enough for that part of the energy budget.
The [radiative loss](steam_cooling.md) remains a separate requirement.

## Which chemical assumptions matter

At 440 K and 0.01 Pa the gas would need to recover about 21% of
the energy assigned to chemistry in the 0.141 W/m² case to heat
and expand. At 445 K the share rises to 41%. These fractions assume
complete conversion of the excess to heat and redistribution over the
whole flow. They measure the required return before cooling. Chemical
recycling would also restore absorbers.

The hot vapour measurements determine absorption. The calculation
assumes each absorbed photon removes one water molecule. As a
sensitivity test, if half the absorptions at 183–230 nm converted
all their energy directly to heat and left the water intact, the
440 K result would rise from 0.141 to 0.271 W/m². The corresponding
445 K result rises from 0.163 to 0.306 W/m². The half fraction is
an imposed test. The rate of destruction at the pressure and
temperature of the wind remains uncertain.

## Calculation and checks

The [previous spectral study](steam_molecules.md) identifies the
solar spectrum, its 1954–2019 mean below 175 nm and the quiet Sun
at longer wavelengths. The reference uses Leiden dissociation and
ionisation from 6.2 to 206.64 nm. For the hot comparison the Technical
University of Denmark measurements replace the reference at
118–183 nm with absorption at 1,630 K and extend from 183 to 230 nm
at 1,773.15 K. The one-bar measurements test a change of spectrum
across all the flows. The [source record](../validation/steam_molecules.json)
credits the original measurements and the ExoMol distribution.

### Energy of the products

The [Active Thermochemical Tables, version 1.228](https://atct.anl.gov/Thermochemical%20Data/version%201.228/index.php)
give the formation enthalpies at 0 K. Per water molecule the neutral
thresholds are 5.1014 eV for H + OH, 5.0343 eV for O + H₂ and
9.5124 eV for O + H + H. The first agrees to 0.000006 eV with the
[spectroscopic measurement by Boyarkin and colleagues](https://www.ucl.ac.uk/mathematical-physical-sciences/sites/mathematical_physical_sciences/files/549.pdf).
The [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=20)
gives 12.621 eV for ionisation. Using this first threshold also for
dissociative ions favours heating. The signed debit from bins just
below the ionisation threshold stays below 8 × 10⁻⁹ W/m².

The [Leiden estimates by Heays](https://home.strw.leidenuniv.nl/~ewine/photo/H2O_photodissociation_branching.html)
divide the neutral products between hydroxyl and oxygen. The oxygen
fraction is interpolated from the 21,223 nonnegative pairs with
positive sum. The file includes 343 negative pairs and 157 zero
sums. Only fractions from valid rows are used, with zero oxygen
fraction outside 56.82–193.9 nm and the absolute cross sections of
the previous spectral study throughout. The oxygen fraction at
121.6 nm is 25.7%. In the higher heating estimate, atomic oxygen
forms with molecular hydrogen. In the lower estimate two hydrogen
atoms form wherever the photon has sufficient energy. Excitation
and subsequent reactions can change both estimates.

The change in steam enthalpy uses [NIST-JANAF water data](https://janaf.nist.gov/tables/H-064.html)
with heat capacities as slopes of a piecewise cubic interpolant.
Heating the neutral products to the wind temperature also costs
energy. With the tables for [H](https://janaf.nist.gov/tables/H-001.html),
[OH](https://janaf.nist.gov/tables/H-038.html), [O](https://janaf.nist.gov/tables/O-001.html)
and [H₂](https://janaf.nist.gov/tables/H-050.html), this lowers
0.141 to 0.128 W/m² in the first case. A separate sensitivity
uses the long-wavelength kinetic fraction discussed by
[Glassgold and Najita (2015)](https://arxiv.org/abs/1506.04167).

### Water and photon balance

For each spherical shell, the incident beam traverses the sunward
path and, for rays clear of the opaque base, the far side. With
water column N and cross section σ, transmission is exp(−σN).
Differencing transmission along the ray assigns each absorption to
a shell. Integration over projected area and 0.1 nm bins gives the
number of molecules removed and the energy deposited.

Within each shell the parent fraction declines exponentially with
travel time at the shell mean destruction rate. Updating the radial
mean fractions and the attenuated beam together equates the loss
of parents to the number of destructive events. The calculation
assumes rapid mixing around each sphere and transparent products
moving with the flow. It omits water formation, daughter absorption
and changes in velocity or temperature. The principal calculation
uses an empty exterior. Extending the surviving steam outwards at
constant sonic speed reduces the first hot result from 0.141 to
0.123 W/m².

Recomputing the undepleted power agreed with the earlier independent
integration within 0.021%. Integrating piecewise linear heat capacities
agreed with the gas enthalpy changes within 0.072%. Across the 18
faster wind and spectrum combinations the number of surviving parents plus
destructive events per supplied molecule differed from unity by less
than 2 × 10⁻¹⁰. Doubling the shells from 96 to 192 and changing the
rays per annulus from three to four changed survival by less than
0.018 percentage points and the lower excess by less than
0.000068 W/m². The slower rates from the printed equations appear
only in the intact calculation because those winds become rarefied.

The [numerical record](../validation/steam_heating.json) identifies
the inputs and calculation files in
`agents/steam_heating_20261213_z544r7Yp` on the research drive.
One worker on GEEKOM used 22.38 seconds for the ultraviolet analysis,
with zero additional climate simulation hours.
