# Tidal currents and dissolved oxygen on a water moon

15 December 2026 · [Orbital inputs](waterworld_moons.md) · [Numerical record](../validation/waterworld_tides.json) · [Waterworld study](waterworlds.md)

**The upper ocean rose and fell almost as a unit.** In a
551 km deep ocean on a moon orbiting a Jupiter analogue every
seven days, the typical surface displacement was 9.7–12.8 m.
Water 100 m below it moved by about the same amount. Relative
to a surface following the same fraction of the column's mass,
the water at 100 m moved only **1.0–1.3 cm**.

Over 896 days the changing tide made little difference to how
much dissolved oxygen reached depth. Both the steady and changing
tides left about **23 g/m² below 40 m and 0.42 g/m² below 100 m**.
The comparison isolates transport by the resolved currents.
Temperature, oxygen pressure and background mixing were fixed.
In a windless ocean with a smooth floor, this leaves out mixing
from storms, breaking waves and currents driven by uneven heating.

![Vertical displacement from rest and relative to moving water layers, with oxygen inventories after 896 days.](../validation/waterworld_tides.svg)

## The paired runs

The [reference moon](waterworld_oxygen_depth.md) has a radius of
2,714 km and a surface gravity of 1.50 m/s². Its freshwater
ocean extends from a surface at 275 K to high-pressure ice at
about 996 MPa. The giant orbits a Sun-like star at one astronomical
unit. Rows 6 and 7, counting from zero in the [orbital record](../validation/waterworld_moons.json),
start the moon at its closest approach to the giant, with an
initial eccentricity of 0.01. Their starting directions differ
by 90° relative to the line from the star to the system's centre
of mass. The star perturbs the orbits differently.

Each pair used the same rotation, initial thermal profile and
surface conditions. One ocean experienced the mean tidal field
in the rotating frame. The other received its time variation
from the saved positions of the giant and star. The steady
deformation defines the resting state, so the calculations
advance departures from it. Both steady controls remained at
rest. The changing part rose smoothly to full strength over
the first eight orbits to limit artificial waves at startup.
The 128 nominal orbits use the entire saved history once.
The initial experiment suppresses heat exchange with the air
in both cases. The [eclipse and giant light estimates](waterworld_moons.md#stellar-gravity-and-illumination)
therefore have no thermal effect here.

| Quantity | 0° start | 90° start |
|---|---:|---:|
| Fitted rotation period (Earth days) | 6.99688 | 7.00839 |
| Surface displacement (m) | 9.67 | 12.83 |
| Horizontal speed in the top layer (mm/s) | 0.305 | 0.404 |
| Relative displacement at 40 m (mm) | 3.91 | 5.19 |
| Relative displacement at 100 m (mm) | 9.77 | 12.96 |
| Relative displacement at 1 km (m) | 0.097 | 0.128 |
| Relative displacement at 6.13 km (m) | 0.58 | 0.77 |
| Relative displacement at 100 km (m) | 6.48 | 8.58 |
| Mechanical energy dissipated in water (mW/m²) | 0.0218 | 0.0383 |

Speeds and displacements are root mean squares over the globe
and final 64 orbits. The power values average the same interval.
The relative displacement integrates radial
mass flux through a moving level and converts it to distance
using the local density and area. It measures oscillatory motion
at that level. A parcel can cross the level in both directions.
The oxygen calculation measures what remains below it.

## Oxygen taken up from the air

The ocean began free of dissolved molecular oxygen. Holding
the air at 8,000 Pa of oxygen over freshwater at 275 K gives a
surface equilibrium concentration of 5.27 mg/kg under the
[earlier solubility assumptions](steam_oxygen.md). Oxygen passed
through the surface with a transfer velocity of 0.10 m/day.
The prescribed vertical diffusivity was 10⁻⁵ m²/s through
the first kilometre and 10⁻⁴ m²/s deeper. These choices
isolate the additional transport by the tide under the same
background mixing. Oxygen was passive, with no reactions.

| Inventory after 896 days, per square metre of moon | Steady tide | Changing tide, 0° | Changing tide, 90° |
|---|---:|---:|---:|
| Whole ocean (g/m²) | 127.55 | 127.55 | 127.55 |
| Below 40 m (g/m²) | 23.15 | 23.15 | 23.15 |
| Below 100 m (g/m²) | 0.424 | 0.424 | 0.424 |

The rows overlap. The last row accounts for about 0.33% of
all dissolved oxygen. At 1 km and deeper, including the ice
contact, the calculated inventories were below the numerical
uncertainty. In the top kilometre the distance √(2Kt) for
diffusivity K over the elapsed time t is just 39 m.

The table retains digits for comparing the runs on the same
grid. On that grid the largest difference between tides below
40 m was less than 0.0000018 g/m². Refining the vertical spacing
fourfold in the independent diffusion calculation changed the inventory
by 0.017 g/m² at 40 m and 0.003 g/m² at 100 m. The small
differences between tides therefore warrant little physical
weight. The higher-resolution estimates round to 23.17 and
0.43 g/m² respectively.

The [million-year transport experiments](waterworld_oxygen_depth.md)
prescribed a continuing oxygen supply and a current that could
return deep water to the air. Their bottom concentrations
depend on that connection. These 896 days test one possible
source of motion over two distinct orbital histories. They
leave the long-term renewal rate open.

## Where the tidal power goes

In the main calculation linear drag acts on the velocity
throughout the water, with a 30-day decay time for an unforced
velocity under that drag alone. Summing the loss over depth gave
0.0218–0.0383 mW/m². Of this, only 0.018% was dissipated in the
top 100 m, about 4–7 nanowatts per square metre. If mixing
acts equally on density and oxygen, overcoming the stable
density gradient there requires about 479 nanowatts per square
metre. This estimate integrates ρ K N² over depth with the
local shell area, where ρ denotes density and N the buoyancy
frequency. Local drag alone would supply less than
2% of this power even at complete conversion. The prescribed
mixing requires a separate source of energy.

The earlier **30 mW/m²** estimate for the entire moon assumed
a dissipative response k₂/Q of 0.01. The calculation here
solves for motion in the ocean under a specified drag. The
two estimates use different assumptions about dissipation.
Subtracting one from the other would give an unreliable
estimate for heat produced in rock and ice.

Changing the damping time from 10 to 90 days gave losses of
0.041 and 0.016 mW/m² respectively for the 0° start on a
40-layer grid. Relative motion at 100 m increased from 2.9 to
21.5 mm as the damping weakened. The main runs use a rigid
floor. In an illustrative test with a yielding floor the water
lost 0.011 mW/m² and the floor 0.128 mW/m². The latter depends
on the assigned stiffness and lag. Heat generated below the
ocean still has to cross the high-pressure ice.

**The next comparison should add wind and surface heating to
both members of the same pair.** Measure how frequently surface
water crosses the stable layer and whether the additional
mixing changes oxygen below 40 and 100 m. A separate test of
the concentration of tidal dissipation near the surface would
distinguish the small effect of the resolved currents from
mixing by breaking waves. A [subsequent analytical
comparison](wave_exchange.md) varies the depth of a uniformly
mixed surface layer and the transfer velocity independently,
using the same gas pressure and duration.

## Calculation and checks

### Three-dimensional response

The study used a linear rotating spherical shell, following
the treatment of [inertial waves in a deep rotating ocean](https://arxiv.org/abs/0903.4103)
with extensions for a compressible background, upper stratification
and time-dependent forcing. The [lab basin configuration](waterworld_ventilation.md#what-the-lab-can-reuse)
extends to 4,223 m. This separate calculation uses the full
550,842 m of liquid. The reference density rises from 999.89 to
1,236.91 kg/m³ and gravity rises from 1.50 to 1.70 m/s². Shell
masses, pressures and the ice contact follow the earlier freshwater
adiabat. In the upper 400 m the stable case adds buoyancy restoring
relative to surface heave. The density differences use the earlier
potential temperature profile, 275 K at the surface increasing
by up to 1.4 K with a 35 m depth scale, evaluated at a common
pressure for each adjacent pair. The comparison with zero
stratification changed the relative displacement at 100 m by
less than 0.2% for both starting directions.

The mass flux is divergence-free in the background density.
For radius r, surface radius R, surface density ρ₀ and outward
velocity uᵣ, the flux variable is

    F = (ρ/ρ₀)(r/R)² uᵣ.

Between adjacent radial faces the difference in F fixes the
divergent part of horizontal velocity. A second horizontal
component describes circulation along contours of the angular
basis functions. The calculation retains vertical acceleration
and the full Coriolis force. The coplanar tidal potential contains
azimuthal orders zero and two. Linear rotation couples spherical
harmonics of different degrees within each order. The production
calculation used even degrees through 64 for radial and divergent
motion and odd degrees through 65 for the other component.
It resolves longitude, latitude and depth within those symmetries.
Nonlinear momentum transport, additional frequencies from
wave interactions, rough topography and wave breaking remain
outside this model.

The tidal potential per unit mass is half the position vector
contracted twice with the saved gravity gradient. Surface gravity
restores the water level, including attraction by the displaced
water. At spherical harmonic degree l the surface correction
to gravity is 4πGρ₀R/(2l + 1), with G the gravitational constant.
Removing that attraction reduced surface motion from 9.67 to
6.74 m on the 40-layer comparison grid. The yielding-floor
test uses ice of density 1,310 kg/m³, twice the restoring
stiffness from the ice–water density difference and a damping
coefficient equal to that stiffness times 1,000 seconds. Both
interfaces then contribute to gravity. This test approximates
solid deformation at the floor. It leaves the internal structure
and melting of the ice unresolved.

Implicit midpoint integration advanced the velocity and displacement
every 6,300 seconds. For the two changing tides the largest
energy residual at orbit ends was below 0.00017 J/m². The balance includes
external work, kinetic and potential energy storage and loss
to drag. The instantaneous potential energy can change by
more than the accumulated loss, even across many orbits.

### Transport and resolution

The changing tides use a conservative oxygen grid with 80 latitude
bands and 16 longitude cells around the globe. The calculation
uses the repeating half of the longitude range. In the steady
controls, identical columns use two latitude bands and two cells
in that half, with the same vertical layers and diffusion as in
the corresponding changing tide. Subdividing the velocity layers
in the top 200 m gives 140 tracer layers. The top layer is
0.625 m thick. The radial flux across a level with fraction s of
the mass above it is F minus the linear interpolation of the
surface and floor fluxes at s. The layer masses change with the
total column mass. Angular fluxes integrate the velocity modes
on cell faces. Centred transport with a midpoint predictor and
implicit trapezoidal vertical diffusion advances the concentration.
At the surface the resistance to exchange includes both the air–sea
transfer and diffusion over half the upper cell thickness.

- In a nonrotating homogeneous shell with a rigid floor, the
  calculated free oscillation frequencies at degrees two and
  six agreed with the analytic values to within two parts per
  million at 128 radial layers. Both the radial shape and the
  frequency approached the analytic solution under refinement.
- Raising the maximum radial harmonic degree from 64 to 80
  changed dissipation by less than 0.5% and relative motion
  at 100 m by less than 1% in each full history. In shorter
  tests, increasing the layers from 80 to 120 changed that
  motion by 1.8%. Halving the time step changed it by less
  than 0.2%.
- Uniform saturation persisted under advection. The largest
  layer oxygen budget residual in the main runs was below
  3 × 10⁻¹³ g/m². The centred scheme produced small negative
  concentrations below the penetration depth, less than
  10⁻²⁵ mg/kg in magnitude. These tails have no physical
  interpretation.
- In a planar diffusion test the finest 0.0625 m grid recovered
  the analytic inventories below the surface, 40 m and 100 m
  within 0.001%. Repeating the spherical tracer calculation
  with half as many steps for both starts, then with 128 latitude
  bands and 32 longitude cells for the 0° start, kept the tidal
  differences below 40 m smaller than 0.000002 g/m².

The [numerical record](../validation/waterworld_tides.json)
identifies each input, job and check. The study archive
`agents/waterworld_tides_20261215_KkuFgH7o` includes the
solver, tracer kernel, reduced outputs and replay instructions.
The full velocity histories remain in the same directory on
GEEKOM. The first 12-orbit benchmark took 1.82 seconds across
11 short cases. Full steady and changing circulation pairs took
58.27 and 56.38 seconds, with another 34.14 and 34.05 seconds
respectively for the final oxygen pairs. Summed job time was
600.79 seconds on GEEKOM, including checks and retries. Early
tracer runs omitted the half-cell resistance and overestimated
oxygen uptake. The corrected runs supply all oxygen results above.
