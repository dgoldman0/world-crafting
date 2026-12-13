# Infrared cooling in a prescribed steam wind

13 December 2026 · [Numerical record](../validation/steam_cooling.json) · [Ultraviolet heating](steam_heating.md) · [Waterworld study](waterworlds.md)

**The faster rates of water loss require a layer of hot steam that
would radiate much faster than the gas can absorb energy from the
Sun and the atmosphere below in the spectra tested.** With a 440 K
ocean and heating from 0.01 Pa, the prescribed wind needs steam at
1,178 K. In one infrared band alone, that steam loses about
2,170 W/m² of ocean area. The net outward flux through the sonic
sphere is about 1,220 W/m², while the net downward flux through
the base is 950 W/m². The latter can warm the lower atmosphere.

This is a test of the [lab's proposed connection](steam_wind.md)
between a saturated atmosphere and an isothermal outflow on a
world with surface gravity 2.3 m/s². The imposed mass rates fit
the figures of [Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/abs/1906.10561).
The authors considered escape at ocean temperature as an upper
estimate. The much hotter layer above a cold column is a lab
experiment. Its energy deficit argues against maintaining those
rates by heating molecular water at the pressures tested.

![Across three oceans the net loss in one infrared band exceeds the power absorbed in a generous comparison using all the retained high-temperature water lines.](../validation/steam_cooling.svg)

## Why the dense gas matters

Water molecules exchange energy in collisions. At the base of the
440 K case the gas is dense enough that the population in the first
excited bending state in the lowest shell is about 96% of its value
in local thermodynamic equilibrium. The excited molecules emit near
6.3 µm. Other molecules absorb some of these photons, especially in
strong lines. Even allowing for repeated absorption, half the net
loss occurs by 1.44 ocean radii, just above the heated base at 1.35
ocean radii. The flow receives much of its [ultraviolet energy](steam_heating.md)
farther out.

This loss is the power needed to keep the gas at the prescribed
temperature. If the gas cools, fewer collisions excite the bending
mode and the loss declines. Subtracting 2,170 W/m² from the ocean's
energy balance would count a hypothetical emission rate from a
temperature the calculation gives the gas no means of sustaining.

## How much radiation could replace the loss

The first three power columns describe one band, calculated with
a cold lower boundary and incident starlight. Each boundary flux includes transmitted
radiation, which cancels in the sum. The last three
columns estimate the power that all the retained water lines could
absorb. They use different assumptions about radiation from below
and deliberately favour heating. All powers are in W/m² of ocean
area. Rounding accounts for differences in the last digit.

| Ocean, K | Base, Pa | Net to space | Net downward | Net loss | Sun and cold column | Sun and ocean | Stronger absorption |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 440 | 0.01 | 1,218 | 954 | 2,172 | 18 | 258 | 508 |
| 440 | 0.1 | 1,409 | 879 | 2,288 | 37 | 405 | 727 |
| 440 | 1 | 1,264 | 718 | 1,982 | 81 | 690 | 1,192 |
| 445 | 0.01 | 1,449 | 1,098 | 2,547 | 21 | 306 | 608 |
| 445 | 0.1 | 1,718 | 1,005 | 2,723 | 43 | 478 | 845 |
| 445 | 1 | 1,599 | 807 | 2,406 | 95 | 799 | 1,351 |
| 480 | 0.01 | 4,922 | 2,766 | 7,688 | 62 | 1,137 | 2,742 |
| 480 | 0.1 | 6,265 | 2,437 | 8,701 | 116 | 1,446 | 2,691 |
| 480 | 1 | 5,778 | 1,732 | 7,510 | 216 | 2,039 | 3,463 |

The cold column radiates as a black surface at its top temperature
of 183–213 K. To favour heating, the next calculation replaces it
with an unobstructed black surface at ocean temperature across the
whole base. The stronger absorption test also restores all the
water lost to direct sunlight, triples the line strengths and removes
the reduction due to stimulated emission. The factor of three tests
sensitivity to opacity. The estimates of incoming power use equilibrium populations
for the line strengths.

The heating estimates count overlapping lines separately, assign
all the absorbed power to heat and even count the bending band whose
incident radiation already reduces the quoted net loss. They serve
as comparisons of scale. A consistent energy balance would count
each photon once. The separate ultraviolet contribution is small.
Even before reaction costs, the intact hot spectrum supplies
0.63 W/m² above the 440 K ocean at 0.01 Pa and 3.05 W/m² in the
480 K case at 1 Pa.

## Dependence on molecular excitation

Collisions become less frequent along the flow, so the calculation
solves for the population of the bending state at each radius. For
the 440 K case at 0.01 Pa, forcing that population to remain in local
thermodynamic equilibrium gives a loss of 5,580 W/m². Allowing the
population to adjust to the radiation field and the collision rate
reduces it to 2,172 W/m².

| Change from the 440 K, 0.01 Pa test | Net band loss, W/m² |
|---|---:|
| Reference ultraviolet spectrum for water destruction | 2,249 |
| Keep the water intact | 2,270 |
| Reduce the collision rate tenfold | 1,261 |
| Increase the collision rate tenfold | 2,854 |
| Impose 440 K brightness below | 2,151 |
| Restrict the band to gas above 10¹⁷ water molecules/m³ | 2,097 |
| Double the Doppler width | 3,317 |
| Restrict to the dense gas, impose 440 K below and divide the collision rate by 100 | 291 |

The last test deliberately suppresses excitation. Its loss is
comparable to the generous 258 W/m² absorption estimate. These
variants change individual assumptions or combine extremes. Their
spread has no probability interpretation. Of particular importance,
the assumed rotational populations may depart from equilibrium in
the outer gas. Restricting emission and absorption to the denser
part of the flow tests how much the outer layers affect the result.

The next physical question is how much water remains where heating
becomes effective. A cooler molecular layer could supply a much
thinner upper region containing hydrogen, oxygen and hydroxyl.
Lighter particles can escape at lower temperatures, and dissociation
removes a strong coolant. Both effects make composition important
to any estimate of ocean lifetime. The calculations here determine
neither a loss rate for that mixture nor a revised ocean temperature.
The [hydrogen study](steam_hydrogen.md) tests the supply of photons,
oxygen drag and the effect on ocean temperature of changing the power
removed by escape.

## How the band calculation works

### Molecules and radiation

The calculation uses the [surviving water profiles](steam_heating.md)
from the hot vapour ultraviolet comparison and the [prescribed
velocity profiles](steam_wind.md). The kinetic temperature is uniform.
In each spherical shell the two groups of states are the vibrational
ground state (000) and the first bending state (010). Their combined
abundance follows the equilibrium partition sum fraction for these
two groups, between 79% and 100% in the nine calculations. Within
each group the rotational populations follow the kinetic temperature.
The ratio between the groups follows from collisions and radiation.

The [HITRAN data](https://hitran.org/docs/definitions-and-units/)
supply 4,560 transitions of [H₂¹⁶O](https://hitran.org/docs/iso-meta/)
between the groups. The isotope abundance is 0.997317. Doppler
profiles overlap on a fine frequency grid. Cells of similar opacity
and photon energy are grouped, conserving integrated absorption
and its first frequency moment. The calculation neglects bulk
velocity shifts in the cooling band. The main calculation uses four
samples per Doppler width, logarithmic opacity intervals of 0.4
and photon energy intervals of 0.2 kT, where k is Boltzmann's
constant. The Doppler width is the offset at which the Gaussian
falls to 1/e of its peak.

Let f be the excited fraction within the two groups and r the ratio
of their equilibrium partition sums, excited to ground. For
frequency ν, define a = exp(−hν/kT)/r, with h the Planck constant.
With absorption cross section σ for the lower group, the optical
depth through group column N is σN[1 − f(1 + a)]. The source in
photon occupation units is af/[1 − f(1 + a)]. These expressions
include stimulated emission. At f = r/(1 + r) the source reduces
to the Planck occupation.

For each ray the intensity leaving a shell equals incident intensity
times transmission plus the source times one minus transmission.
Rays intersecting the lower boundary terminate there, and the
outgoing beam starts at the prescribed brightness. Rays clear of
the base traverse both halves of the atmosphere. The radiation
incident from space is the spherical mean of a 5,772 K blackbody
Sun at 0.95679 astronomical units. The exterior beyond sound speed
is transparent. Integrating the change in photon flux over directions,
projected area and frequency gives the net photon production in
each shell. Weighting by photon energy gives the radiative loss.

### Collision rate and its limits

The net collisional excitation rate per participating molecule is
n K₁₀ [r(1 − f) − f], with n the local water number density.
[García Muñoz, Asensio Ramos and Faure (2024), appendix A and
tables 4 and 7](https://arxiv.org/pdf/2404.02604) give the water
self-relaxation rate used here, 5.49 × 10⁻¹⁷ m³/s at 400 and
800 K, based on Zittel and Masturzo. The calculation extends that
value to 862–1,841 K and applies it to both spin species. The
authors used many states and additional collision partners. This
two-group calculation takes only the rate and spectroscopic checks
from that study.

The populations satisfy net collisional excitation equal to net
radiative de-excitation in each shell, including absorption of
radiation from other shells. This stationary approximation neglects
transport of excited populations, chemical pumping, other bands,
collisions with fragments and electrons, and changes in the density
and temperature of the flow. Other bands and other species may heat
or cool. The net loss in one band therefore has a specific physical
meaning only for the assumed gas.

### Incident power across the water spectrum

The [lab data inventory](../data/manifest.toml) identifies the
HITEMP2010 files from HITRANonline, Rothman and colleagues (2010),
including the BT2 list of Barber and colleagues (2006). The
[water line selection](../../python/atmosphere/waterworlds/hitemp.py)
retains 6,617,956 transitions stronger than or equal to 10⁻³⁰ cm
per molecule at 1,000 K. The [spectroscopy input record](../../python/atmosphere/radiative_convective/inputs.json)
identifies the HITRAN lines of Gordon and colleagues (2022) and
the partition sums of Gamache and colleagues (2021).

The incident power estimate scales these line strengths to the
kinetic temperature using equilibrium populations. For a single
line with optical depth z at its centre, the equivalent width in
Doppler units integrates 1 − exp[−z exp(−x²)] over the offset x.
Multiplication by the Doppler width and the incident spectral flux
at line centre gives absorbed power for a ray. Integration uses the
stellar projection and the outward hemisphere of the lower surface.

Allowing the absorbing gas to move at up to sound speed in either
direction broadens the interval with peak absorption by twice the
maximum shift. An additional allowance for Lorentz wings uses the
self-broadened half width γ at the base pressure throughout the
path. For integrated optical depth A and peak absorption p, the
extra width is at most 2up + 2γA/(πu) in this prescription.
The first term covers line displacements up to u, the second the
remaining Lorentz area at optically thin absorption. Minimising
over u gives 4√(γAp/π). Each line or group is capped at its
optically thin integral. The calculation uses the upper edges of
0.01-wide natural logarithm bins in line-centre opacity. The
self width scales with base pressure in atmospheres and with
(296 K / T) raised to the tabulated air temperature exponent.
The estimate omits the continuum,
transitions outside the retained list and absorption by fragments.
Its scope is the specified line opacity and incident spectra.

## Checks and records

- The summed absolute error in the 296 K line intensities reconstructed
  from Einstein coefficients was 0.0078% of the summed intensities. At 400 K the mean spontaneous decay rate was 23.80 s⁻¹
  against 23.88 s⁻¹ in table 4. A band-centre calculation using 23.88 s⁻¹
  reproduces the published solar excitation rate of 2.649 × 10⁻⁴ s⁻¹
  at one astronomical unit with a 5,780 K Sun. The resolved lines
  give 2.456 × 10⁻⁴ s⁻¹, 7.3% lower. A separate calculation from
  the tabulated intensities reproduced the resolved value within
  0.05%. Both comparisons are retained in the numerical record.
- In three test flows an isothermal black enclosure gave less than
  10⁻⁸ W/m² total absolute spurious cooling. Independent integration
  in wavenumber from tabulated intensities agreed with the equilibrium
  flux within 0.26%. Summing the losses over shells agreed with the
  two boundary fluxes to within 10⁻⁶ W/m² across the reported cases.
- At 440 K with 0.01 and 1 Pa bases and at 480 K with a 0.01 Pa base,
  increasing the shell count from 32 to 48 changed the loss by less
  than 0.71%. Refining the frequency groups and angular quadrature
  separately changed it by less than 0.13% and 0.013% respectively.
  The two ultraviolet profiles use 48 shells. Other sensitivities
  use 32. The numerical checks test the calculation under its stated
  approximations.
- Independent integration of the Doppler equivalent width agreed
  within 4 × 10⁻¹³ in relative terms after refinement to 320
  quadrature nodes. Thirty stationary sample Voigt profiles also satisfied the
  wing allowance. The [record](../validation/steam_cooling.json)
  identifies the sources, scripts and both preliminary checks that
  required follow-up. External spectra remain in the lab store or
  the private research archive.

One worker on GEEKOM used 69.33 seconds for the infrared and
incident radiation tests under
`agents/steam_heating_20261213_z544r7Yp` on the research drive.
These calculations used zero additional climate simulation hours.
