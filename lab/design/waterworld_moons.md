# Tides and sunlight on water moons of giant planets

15 December 2026 · [Numerical record](../validation/waterworld_moons.json) · [Circulation and oxygen](waterworld_rotation.md) · [Waterworld study](waterworlds.md)

**At the same orbital period, the giant's mass makes little
difference to the initial heating from a specified eccentricity.
It makes a large difference to how long that heating lasts.**
For a seven-day orbit the reference water moon initially generates
about 30 milliwatts per square metre (mW/m²) around each of the
four giants. With tides in the moon alone, the power falls by
half in 7.79 million years around a Jupiter analogue and 1.12
million years around a Neptune analogue. Both estimates assume
an initial eccentricity of 0.01 and a fixed tidal response.
The heat generated in the moon can exceed the estimated radioactive
power even when very little of it reaches the ocean.

The [first ocean study](waterworld_tides.md) compared the
changing and steady tides on the same seven-day moon around
the Jupiter analogue. Most of the upper water rose and fell
together. The four-day orbit and a second moon remain separate
tests of stronger forcing and the energy available to sustain it.

![Decay of heating on seven-day orbits and the power available to pairs of moons.](../validation/waterworld_moons.svg)

## What changes with the giant

The [reference ocean](waterworld_oxygen_depth.md) starts at 275 K
at the surface and extends 551 km to high-pressure ice. The moon
has mass 1.655 × 10²³ kg, radius 2,714 km, gravity 1.50 m/s²
and a water mass fraction of 40%. Each giant orbits a Sun-like
star at one astronomical unit in this comparison. The prograde
moon turns once per orbit relative to the stars, so that a
seven-day rotation gives a nominal 7.137-day solar day before
stellar perturbations.

| Giant analogue | Distance between centres (km) | Moon mass / giant mass | Initial heat (mW/m²) | Eccentricity decay time (million years) | Mean heat in first million years (mW/m²) |
|---|---:|---:|---:|---:|---:|
| Jupiter | 1,054,971 | 0.0000872 | 30.28 | 22.48 | 28.97 |
| Saturn | 705,827 | 0.000291 | 30.27 | 10.07 | 27.45 |
| Uranus | 377,489 | 0.00191 | 30.17 | 2.88 | 21.76 |
| Neptune | 398,841 | 0.00162 | 30.19 | 3.22 | 22.48 |

The Jupiter case is closest to the [roughly one part in ten
thousand](https://www.nature.com/articles/nature04860) of giant
mass found in whole systems of regular satellites. The water
moon alone would use about sixteen times that fraction around
the Neptune analogue. Even the smallest moon tested there uses
about nine times the fraction. The ice giants therefore test the
dynamics of unusually massive moons. Formation and survival of
such systems remain open.

### The inverse cube and the heat budget

Across a moon of radius R at distance a from a giant of mass M,
differential acceleration scales as GM R/a³, where G is the
gravitational constant. At fixed period, a larger M requires a
larger a. Kepler's law gives GM/a³ = n²/(1 + q), where n is
the mean angular speed and q the moon to giant mass ratio.
Doubling distance at fixed M cuts the tidal gradient by eight.
A moon locked to its giant in an isolated circular orbit can
sustain a large *static* deformation with zero eccentricity heating.

For [synchronous rotation at small eccentricity](https://doi.org/10.1016/j.icarus.2007.09.002)
e and zero tilt, the mean power per unit moon surface area and
the [decay time of eccentricity](https://doi.org/10.1007/s11214-024-01049-2)
from tides in the moon are

    F₀ = (21/2) D n⁵ R³ e² / [4π G (1 + q)²]
    τₑ = (2/21) q (a/R)⁵ / (D n)
    F(t) = F₀ exp(−2t/τₑ).

Here D = k₂/Q describes the moon's dissipative response,
with degree-two Love number k₂ and tidal quality factor Q.
With a fixed response and eccentricity, shortening the period
from seven to four days increases the initial power by a factor
of 16.4. Around the Jupiter analogue the estimate rises from
30.28 to 497 mW/m², while the decay time falls from 22.48 to
1.99 million years. A ten-day orbit gives 5.09 mW/m² and 105
million years. At seven days, increasing the moon radius from
2,299 to 3,998 km raises the initial power from 18.4 to
96.8 mW/m² around this giant.

The reference D of 0.01 and giant response of 0.00001 are
orders of magnitude suggested by [astrometry of Io and Jupiter](https://www.nature.com/articles/nature08108).
The interior and forcing frequencies differ here. At seven days
around the Jupiter analogue, reducing e to 0.001 reduces initial
heat to 0.303 mW/m². Reducing D by a factor of ten at the original
e gives 3.03 mW/m² and ten times the decay time. For free decay
at fixed a to leading order in e, the integrated heat over the
whole moon is GMm e²/(2a), with m the moon mass. The finite
energy supply limits the duration of strong heating.

### Where the energy goes

The tide deforms the rock, high-pressure ice and ocean. The
quadrupole potential varies with the square of distance from
the moon's centre. At the ocean floor its amplitude is 63.5%
of that at the ocean surface. The [local dissipation](https://pmc.ncbi.nlm.nih.gov/articles/PMC11739232/)
depends on strain, material properties, fluid motion and phase
lag. How the layers share the heat remains open. Where a
[quadratic drag law](https://www.sciencedirect.com/science/article/pii/S0019103516300239)
applies, the mechanical power lost per unit boundary area is
ρ Cᴅ |u|³, with density ρ, drag coefficient Cᴅ and relative
velocity u. The velocity requires a calculation of the currents
and waves. A large oscillation can repeatedly move the same
water with little exchange between layers.

The earlier [oxygen experiment](waterworld_rotation.md#1-heat-available-beneath-the-ocean)
required a current connecting the atmosphere and deep ice to
exchange about 0.9 ocean masses in a million years for bottom
oxygen to reach half the surface concentration. Warming that
return flow by 0.05 K in potential temperature costs 3.33 mW/m²,
about 11% of the initial seven-day tidal power. Warming it by
0.5 K costs 33.25 mW/m², more than the entire initial tidal
power. The estimated radioactive source adds 3.58 mW/m² inside
the moon. At a stationary ice interface the incoming water is
already at the local melting point, 299.987 K. Heat from the
rock must cross the ice, whereas tides can work directly on the
liquid. A calculation of tidal work must count that energy once,
including the fraction which drives mixing before dissipating.

## Can a second moon sustain the tide?

A companion can maintain eccentricity by exchanging angular
momentum with the inner moon. For the pair to keep heating as
their orbits expand together, the spinning giant must supply
enough energy for both migration and dissipation.
For a [pair in steady resonance](https://doi.org/10.1007/s11214-023-01007-4),
take two inner orbits for each outer orbit and the same fractional
growth of both orbital radii. With torques Tᵢ from the giant and
orbital angular momenta Lᵢ, the power left after expansion is

    P = (n₁ − n₂)(T₁ L₂ − T₂ L₁)/(L₁ + L₂)
    Tᵢ = (3/2) Dₚ G mᵢ² Rₚ⁵/aᵢ⁶,     Lᵢ ≈ mᵢ √(GM aᵢ).

The giant of radius Rₚ spins faster than both moons orbit.
Take the same response Dₚ at both orbital frequencies and keep
the leading terms in mass ratio and eccentricity. If the inner
moon receives all this power and the outer moon has a tenth of
its mass, the seven-day Jupiter case yields at most **0.23 mW/m²**
at Dₚ = 0.00001. Even an equal-mass companion raises this to only
1.11 mW/m². With the smaller companion, sustaining 30.28 mW/m²
from this source would require Dₚ of 0.00130. The corresponding
four-day and eight-day pair can supply 3.81 mW/m² at the original
Dₚ. These estimates scale linearly with the assumed giant response.
Other torques, stellar forcing and reservoirs of free eccentricity
would change the budget.

The four-body integrations covered 64 initial configurations over
512 inner orbits. They paired four or seven days with an outer
period twice as long at one astronomical unit around the Sun.
For each of the Jupiter and Neptune analogues, the companion had
one tenth or all of the inner moon's mass and started on a
circular orbit at 0°, 45°, 90° or 135° from the outward line
from the star to the centre of mass of the giant and its moons.
The inner moon started at periapsis on that line, at e = 0.01
or the eccentricity inferred from allocating all the steady
power to that moon.

Periods initially in a two-to-one ratio gave
different trajectories with different starting longitudes.
For the four-day Jupiter case with a tenth-mass companion,
assigning all the available power to the inner moon corresponds
to eccentricity 0.000876 in the two-body formula. Starting there,
the median instantaneous orbital eccentricity ranged from 0.0036
to 0.0051 across four starting longitudes. These conservative
integrations include the [companion's gravity](https://doi.org/10.1029/2020GL088317)
and omit dissipative evolution. Substituting these eccentricities
in the two-body power formula would give an unreliable estimate
of sustained heat.

## Stellar gravity and illumination

The orbit survey used [giant system gravitational parameters](https://ssd.jpl.nasa.gov/astro_par.html)
as effective primary values, with [equatorial radii and spin
magnitudes](https://ssd.jpl.nasa.gov/planets/phys_par.html)
for spherical analogues. The spins and orbits are aligned and
prograde, including the Uranus analogue. The centre of mass of
each giant system starts on a circular orbit at one
astronomical unit from the Sun or 0.16
astronomical units from the [provisional red dwarf](../worlds/waterworld-seed/world.toml)
of 0.42 solar masses. At those distances the incident stellar
fluxes are 1,361 and 1,276 W/m² respectively.

Across 15 moon sizes, four giants, both stars and 11 periods
from half a day to 29.5 days, all 1,320 orbits initially clear
the giant and the [fluid disruption radius](https://academic.oup.com/mnras/article/516/1/39/6653105)
of 2.44 R ∛(M/m). Requiring the farthest point to fall within
[0.4061 of the Hill radius](https://doi.org/10.3847/1538-3881/ab89a7),
a conservative criterion for retaining a prograde moon,
leaves 1,020 candidates. Of these, 960
orbit more slowly than the giant spins. The initial distance
criterion at e = 0.01 gives limiting periods of **53.77 days
around the Sun and 5.31 days around the red dwarf**. A four-day
moon passes in both systems. Its proposed eight-day companion
passes only around the Sun.

For the reference moon, 112 three-body integrations included the
star's gravity over 1,024 nominal moon orbits. They covered four
starting directions for each giant at 4, 7, 10 and 15 days around
the Sun and 2, 3 and 4 days around the red dwarf. The smallest
sampled distance exceeded 2.98 disruption radii and the largest
stayed within 0.377 Hill radii. Longer survival depends on the
orbital evolution, including the effects of giant oblateness,
inclination and tidal migration omitted here.

Even starting on an instantaneously circular orbit, stellar gravity
produced a variation in moon distance at twice the frequency of
the solar day. Its fitted amplitude over 512 orbits was **1.42–1.64%**
of the nominal orbital radius for the four-day red-dwarf cases.
For seven days around the Sun it was 0.0390–0.0392%. Both period
and star change in that comparison. At the same four-day period
and initial e of 0.01, the rate of change of the giant's tidal
field was 0.076–0.084 around the Sun and 0.286–0.765 around the
red dwarf, in the units defined below. The star changes the tide
indirectly by perturbing the moon's orbit as well as acting
directly on its ocean.

[Eclipses and radiation from the giant](https://pmc.ncbi.nlm.nih.gov/articles/PMC3549631/)
affect surface heating. In the circular seven-day Jupiter case,
a central eclipse lasts 3.72 hours each solar day. Averaged over
the moon and over time, the shadow removes 7.29 W/m². Reflected
light adds 0.13 W/m² and thermal emission 0.27 W/m². Including
the varying distance to the star, the moon receives **6.88 W/m²
less** than a lone planet at the giant's orbital distance.
For the Neptune analogue the reduction is 6.37 W/m². The change
in incident energy is large compared with internal power, while
the effect on oxygen still depends on where the energy is
absorbed and where mixing occurs.

These estimates treat the star as a point, with the moon in
the orbital plane, the giant at fixed stellar distance and
inverse-square starlight at the moon. For the giant, a Bond
albedo of 0.3, diffuse reflection, uniform thermal emission and
zero internal power set the reference. The record includes
albedos from zero to one and internal fluxes of 0 and 10 W/m².
Tilt can remove eclipses for part of the year. A climate
calculation also needs the stellar disc, the spectrum and the
moon's own clouds and reflectivity.

## First circulation experiments

The [896-day experiment](waterworld_tides.md) completed the
linear ocean response and the transport of dissolved oxygen
at prescribed surface pressure. The sequence below also
describes further work on the solid interior, surface forcing,
nonlinear currents and tracer exchange.

1. **Test the tidal response.** Start with the seven-day Jupiter
   analogue at one astronomical unit and initial e = 0.01.
   Start the moon at 0° or 90° from the outward line from the
   star to the system's centre of mass. For each, compare the
   changing tidal field with its time mean using that series'
   fitted spin in both runs. Start each ocean in balance with
   the steady deformation.
   Before adding wind, check the resting state, the free surface
   and the work done on water, ice and rock. Vary the response
   of the ice and solid interior. Prescribing both total tidal
   heat and the corresponding mechanical work would count the
   same power twice.
2. **Separate surface cooling from stirring.** Match wind,
   starlight, shadow and giant light across the tidal comparison.
   Next change the eclipses alone. Use the same surface at 275 K
   for the first atmospheric response, then let the surface
   exchange heat. Repeat the tidal comparison at four days
   before introducing an eight-day companion. Compare a
   Neptune analogue at the original seven days to isolate host
   differences. The red-dwarf cases need the stellar perturbations
   throughout the calculation.
3. **Measure exchange with the surface.** Compare stable and
   uniform initial potential temperature. Track water last exposed
   to air and oxygen exchanged across 40 m, 100 m, 3–10 km and
   the ice contact. Record the net tracer flux and mechanical
   work over whole cycles so that back-and-forth motion can be
   distinguished from renewal. The [existing ocean configuration](waterworld_ventilation.md#what-the-lab-can-reuse)
   extends 4.223 km and lacks an oxygen tracer. A full-depth
   study needs the shell volumes, variable gravity, pressure
   dependence of density and freezing, and motion at the ice
   boundary. Benchmark a short calculation before selecting a
   duration for three-dimensional circulation.

## Numerical evidence and saved forcing

Direct integrations used Newtonian gravity in the orbital plane
with finite masses and an adaptive eighth-order integrator (DOP853).
The three-body calculation
used Jacobi coordinates. The four-body
calculation subtracted the acceleration of the giant. In 32
three-body repeats, tightening the relative tolerance from
2 × 10⁻¹¹ to 2 × 10⁻¹² and doubling sampling from 24 to 48
times per orbit changed the largest sampled distance in Hill
units by at most 3.0 × 10⁻⁶ and the giant tidal rate by at most
1.16 × 10⁻⁵. The 112 main three-body integrations conserved
energy and angular momentum within 2.1 × 10⁻⁸ and 9.5 × 10⁻⁸ of the respective
inner orbital scales. In 16 four-body repeats, median inner
eccentricity changed by less than 4.5 × 10⁻⁶. The span of the
resonant angle changed by up to 0.95 turns. The tests establish
neither capture nor a lasting resonance.

For a body with gravitational parameter μ, direction u and
distance d, its tidal acceleration at displacement r from
the moon's centre is T r to first order, with

    T = (μ/d³)(3 u uᵀ − identity).

The frame turns at the mean orbital rate fitted to the
unwrapped angle. The reported rate is the root mean square
of the Frobenius norm of dT/dt divided by n GM/a³. For an
isolated low-eccentricity orbit the leading value is √63 e.
The isolated controls gave 0.07944 at e = 0.01 and less
than 6 × 10⁻¹² at zero. The distance amplitude comes from
a simultaneous fit through the fourth harmonic of the angle
between the giant-to-moon line and the line from the star
to their centre of mass.
These diagnostics measure changing forcing. A conversion to
heat requires the frequency-dependent response of the moon.

The [numerical record](../validation/waterworld_moons.json)
identifies the inputs, settings, estimates, checks and files in
the research archive `agents/waterworld_moons_20261215_IkojDIrO`.
There, `fields.npz` stores 48 time series covering 128 nominal
orbits at 96 samples per orbit plus the endpoint. The first
axis follows the row order under `fields` in the record. Each
series includes time in seconds, the positions of the giant,
star and any companion in metres relative to the moon, and
four stored entries of the combined symmetric tidal
tensor in s⁻². The positive x direction initially faces the giant
and positive z follows orbital angular momentum. For the first
experiment use rows 6 and 7 counting from zero. Their fitted
rotation periods are 6.99688 and 7.00839 days respectively.
Use each row's angular speed (`omega`) in radians per second
for the Coriolis acceleration in that pair. Reconstruct
eclipse contacts by interpolation between positions. The ends
of a series generally differ in phase.

For 24 repeated series at twice the sampling and tighter
tolerance, the largest change in a tensor component at shared
times was 7.55 × 10⁻¹⁵ s⁻². Differentiating the stored tensor
independently reproduced its rate to within 0.002% in root
mean square. One GEEKOM worker used 51.35 seconds, including
a failed first export with an incorrect initial velocity at
90°. The corrected export checked initial orbital energy and
angular momentum. The final illumination calculation used the
seed star's luminosity of 0.024 solar luminosities, superseding
the preliminary value of 0.0227. The recalculation reproduced
all 1,320 orbital estimates exactly. The orbital calculation preceded the
separate ocean study.
