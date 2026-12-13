# How much heat a steam wind needs

13 December 2026 · [Numerical record](../validation/steam_escape.json) · [Steam density experiment](steam_density.md) · [Waterworld study](waterworlds.md)

**On the waterworld with surface gravity 2.3 m/s², lifting intact water
against gravity costs 0.301 W/m² at the steady loss rate that would
exhaust the water inventory in a billion years.** The fitted wind reaches that
rate at 0.95679 astronomical units from the Sun. At that orbit,
sunlight below 121 nm intercepted over a disk the size of the planet
supplies 0.00128 W/m² on average over recent solar cycles.
Even full conversion supplies only 0.43% of that work.
Both powers refer to the entire surface area of the planet.

The ocean and lower atmosphere absorb much more sunlight at longer
wavelengths. The next question is how much of that energy reaches the
rising vapour before it cools or the molecules split. A calculation of
that transfer is needed to choose a wind law and estimate how long the
ocean survives.

## Why the choice of wind matters

In the [published calculation](https://arxiv.org/abs/1906.10561)
by Arnscheidt, Wordsworth and Ding, the wind stays at the temperature
of the ocean until the flow reaches the speed of sound. In equations
7–9 the square of that speed is the water vapour gas constant times
temperature. Multiplying this square by 4/3 gives a closer fit to the
published curves. The fit changes the radius where the gas reaches
that speed and, exponentially, the density there.

For the same world, the sensitivity to this change depends on what
stays fixed.

| Comparison | Printed equations | Fit to the figures |
|---|---:|---:|
| Ocean at 440 K, power to evaporate and lift the escaping water | 0.00001135 W/m² | 0.30983 W/m² |
| Orbit at 0.94 astronomical units, ocean temperature | 584.11 K | 481.02 K |
| Orbit at 1 astronomical unit, ocean temperature | 310.25 K | 310.25 K |
| Ocean temperature at the billion-year lifetime | 554.41 K | 442.01 K |
| Solar distance at the billion-year lifetime | 0.94483 astronomical units | 0.95679 astronomical units |

At 440 K the energy per kilogram is the same in both calculations, so
the fitted loss rate is **27,300 times** the printed rate. At a fixed
orbit this extra loss removes heat from the ocean. The resulting difference
of 103 K at 0.94 astronomical units falls below 0.01 K at Earth's orbit.
The temperatures at fixed distance use the experimental saturated
vapour density for the height of the atmosphere. Both versions of the
[wind](../../python/atmosphere/waterworlds/escape.py) use ideal gas
density at the ocean. The extra digits distinguish the saved numerical
comparisons, whose orbital curves use temperatures spaced 5 K apart.

## Power available to lift water

Water makes up 40% of the planet's mass, or 1.949 × 10²³ kg. Dividing
by one billion Julian years gives 6.175 × 10⁶ kg/s. Spread over a sphere
of radius R = 3,760 km, that is a mass flux of 3.476 × 10⁻⁸ kg/m²/s. The
gravitational work per kilogram from the ocean to infinity is gR, or
8.648 MJ/kg. Their product gives 0.30058 W/m². This calculation fixes
the planet and loss rate at their current values. Evolution over a
billion years remains open.

Let F be the solar irradiance on a plane facing the Sun at one
astronomical unit. A disk of radius a at distance d in astronomical
units intercepts F(a/R)²/(4d²) per unit planetary surface area.
The table uses a = R, d = 0.95679 and wavelengths below 121 nm,
the band used for the lunar energy comparison.

| Solar interval | Irradiance at one astronomical unit, W/m² | Intercepted per unit surface, W/m² | Share of gravitational work at full conversion |
|---|---:|---:|---:|
| Quiet week, 10–16 April 2008 | 0.002955 | 0.000807 | 0.27% |
| Mean, April 1954 to November 2019 | 0.004694 | 0.001282 | 0.43% |
| High year, June 1979 to May 1980 | 0.006897 | 0.001883 | 0.63% |

Increasing the absorption radius to three planetary radii multiplies
the intercepted power by nine. At mean solar activity this supplies 3.84%
of the work at full conversion and 0.38% at 10% conversion. Full
conversion would require an opaque disk of radius 15.3 R for this
band alone to supply the work. The actual radius depends on wavelength
and the abundance of each absorbing species.

The lunar estimate based on intercepted power counts only the lift
from the absorption radius to infinity. Gas already at 3 R requires one third of the
gravitational energy per kilogram that gas at R requires. A calculation
starting at the ocean must also account for the work below 3 R.

Across the full solar spectrum, a disk of radius R with albedo 0.20
absorbs about 297 W/m² at this orbit. Lifting the escaping water would
take about 0.10% of that power. This geometric comparison leaves open
how much heat reaches the wind. The [global energy balance](../../python/atmosphere/waterworlds/balance.py)
already charges the ocean for evaporation and gravitational work.
A model that resolves heating by altitude must count each photon and
each energy cost once.

## What the lab can reuse

Terluna's lunar calculation follows conduction and the energy removed
by escaping nitrogen and oxygen through a nearly stationary upper
atmosphere. It estimates molecular loss at the exobase, where a molecule
travels about a pressure scale height between collisions. Its slant
paths and energy accounting can be tested independently of the lunar
shield. The prescribed composition, cooling, collisions, gravity and
shield transmission are specific to that calculation. Steam requires
water absorption and cooling data and an equation for the acceleration
of the gas.

Four saved lunar cases specify a first test for transferring the
molecular calculation. The surface was at 288 K and 122,891 Pa total
pressure, including 121,590 Pa of dry air. Interpolation in log pressure
in the saved profile gives 163.28874245 K at the 0.3 Pa lower boundary.
The original dry mixture has an oxygen partial pressure of 21,227 Pa
and 400 parts per million of carbon dioxide. The upper column uses
the oxygen mole fraction after normalising nitrogen and oxygen to sum
to one. These cases prescribe net heating in the middle of the column
and omit infrared cooling.

| Deposited heat per unit lunar area, µW/m² | Exobase temperature, K | Molecular loss, kg/s |
|---:|---:|---:|
| 0 | 163.288742 | 4.121470 × 10⁻⁸ |
| 1 | 178.521926 | 1.169280 × 10⁻⁶ |
| 3 | 209.464387 | 2.314136 × 10⁻⁴ |
| 10 | 315.533766 | 7.300775 |

These are comparison targets from Terluna. A proposed first check
would require agreement within 0.01 K and 0.1% in loss, preserving
the warning at 10 µW/m² that a kinetic calculation may change the
result. Wider tests of solar heating and cooling would follow.

## First steam test

The [completed calculation](steam_wind.md) gives the pressure
difference, the energy required above the saturated atmosphere
and the sensitivity to the altitude where heating starts. The
original test design follows.

1. At 2.3 m/s² use the saved states at 440 and 445 K on either side
   of the fitted lifetime threshold, then 480 K near the hot ocean
   at 0.94 astronomical units. Reconstruct the printed and fitted
   mass fluxes separately, checking the power at each temperature
   against the saved values. Keep the atmosphere, ocean albedo and
   gravity fixed between wind prescriptions for each pair.
2. For the printed isothermal wind, integrate the heat needed to
   offset expansion up to the sonic point, where the flow reaches
   sound speed c. Use the full velocity solution `transonic_speed`
   in the [wind calculation](../../python/atmosphere/waterworlds/escape.py)
   and mass conservation to calculate the density along the flow.
   The approximation `outflow_speed` drops the kinetic term and
   gives only 61% of c at the sonic radius.
3. Check the integral separately at the printed lifetime threshold
   of 554.414366 K. This check needs only the wind calculation.
   With negligible launch speed and constant specific enthalpy, the
   gain in gravitational and kinetic energy per kilogram is gR − 3c²/2
   because the sonic radius is gR²/(2c²). The required heating is
   0.28724 W/m² before evaporation costs. Use the fitted speed only
   to compare imposed mass fluxes. Its multiplier supplies no physical
   heating mechanism.
4. Separate the work below the top of the saturated column from
   the work above it. Report the heat required from below for a
   range of absorption radii and conversion efficiencies, with the
   thermal difference between the saturated column and the assumed
   warm wind explicit. Where the heating profile is unknown, report
   the required energy and leave the achieved rate open.

At the printed threshold, continuity gives an ideal gas pressure of
6.16 × 10⁻⁸ Pa at the sonic radius of 16.90 R. The standard
[radiation grid](../../python/atmosphere/waterworlds/steam.py) ends
at 0.01 Pa or deeper. Extending the calculation requires a check of
the molecular mean free path against the density scale height before
accepting a fluid sonic transition, as in [Johnson, Volkov and Tucker
(2013)](https://arxiv.org/abs/1302.6538).

If sunlight splits the water, hydrogen can escape while oxygen
accumulates, reacts or escapes with it. A separate calculation must
track both elements, their supply and the energy spent on chemistry.
[Johnstone (2020)](https://arxiv.org/abs/1912.07027) treated escaping
atoms and ions on terrestrial planets around active stars. Applying
that approach here would require the waterworld's gravity, stellar
spectrum and atmospheric composition. The solar comparison covers
recent solar conditions only.

## Sources and checks

The [numerical record](../validation/steam_escape.json) identifies
the inputs and the scripts archived under
`agents/steam_escape_review_20261213_77BzBL1r` on the research drive.
The review used saved columns and arithmetic, with zero new simulation
hours. The lab's wind and climate calculations remain unchanged.

- The solar calculation integrates the fourth column of the
  [Whole Heliosphere Interval reference spectrum, version 2](https://doi.org/10.1029/2008GL036373)
  in 0.1 nm bins centred below 121 nm, including 30 filled bins
  from 113 to 116 nm. These contribute 0.00003164 W/m² at one
  astronomical unit in the quiet week. The narrower interval from
  0.1 to 100 nm has zero filled bins and gives 0.002362 W/m².
- For each of ten bands the ratio of the period mean to the quiet
  week mean in the [Flare Irradiance Spectral Model, version 2](https://doi.org/10.1029/2020SW002588)
  scales the quiet spectrum. The period estimates are reconstructions.
  The 20 daily series files have continuous dates. The resulting
  quiet and high values reproduced 18 saved lunar energy estimates
  within a relative tolerance of 10⁻¹² across three radii and three
  efficiencies. The wind ratio calculated from equation 9 agreed with
  the archived powers at nine temperatures to the same tolerance.
- The Terluna comparison used the decisions and findings in
  `research/decisions.md` and `research/findings.md`, the index in
  `research/README.md` and the README files for `atmosphere/`, `atmosphere/middle_atmosphere/`,
  `atmosphere/loss_response/`, `protection/`, `research/studies/protection_architecture/`
  and `research/studies/joint_synthesis/`. The four cases come from
  `atmosphere/middle_atmosphere/results/escape_coupling.csv` and the
  profile `moon_1.2atm_titania_stack.csv`. The solar comparisons use
  `solar_cycle.json` and `loss_response.json` under
  `atmosphere/loss_response/results/`.
- The 15 source modules proposed for transfer import 12 additional
  local modules directly. Eleven match the lab copies byte for byte,
  including the annular film calculation. The shared constants module
  differs, with equal values for the 17 constants imported directly.
  All 39 files in Terluna's `limb_inputs.json` matched their recorded
  hashes in Terluna and in the main world-crafting input cache. The
  five atomic scattering and molecular absorption files concern
  nitrogen and oxygen. The other 34 files describe solar variability.
  A steam calculation needs its own absorption inputs and rights review.
