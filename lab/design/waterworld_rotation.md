# Day length, spin and deep oxygen on waterworlds

15 December 2026 · [Numerical record](../validation/waterworld_rotation.json) · [Earlier oxygen profiles](waterworld_oxygen_depth.md) · [Waterworld study](waterworlds.md)

**The initial temperature gradient limited oxygen uptake across
the full range of day lengths.**
With a 5 m/s wind over a stable layer of fresh water, the ocean
absorbed 43–45 g of oxygen per square metre in 60 days. Starting
with water of uniform potential temperature increased uptake to
70–72 g/m². The relative difference was much greater below 40 m.
The stable column stored less than 0.4 g/m² there on average at
each tested period, while the uniform column stored 55–59 g/m².

The 29.5-day cycle produced the widest range of oxygen inventories
across starting times. Planetary spin can also change the currents
under a given wind. The experiments separate those effects so that
a change in the length of daylight leaves the imposed current speed
unchanged. The reference world has a radius of 2,714 km, surface
gravity of 1.50 m/s² and a freshwater ocean 551 km deep above
high-pressure ice.

![Oxygen below 40 m at equal sunlight and oxygen near the deep ice under two mixing assumptions.](../validation/waterworld_rotation.svg)

## 1. Heat available beneath the ocean

The heat source and the rate at which heat crosses the ice are
separate uncertainties. For a reference composition, assign the
60% of the world made of rock and metal the present radioactive
power per kilogram of the whole Earth, using [19.9 TW for
Earth](https://doi.org/10.1029/2019GC008865). Production per
planetary surface area then increases with gravity. On the
reference world this gives **3.58 mW/m²**, or 5.63 mW/m² at the
smaller ice surface if the same power passes through it.

The table compares production with two heat requirements calculated
in section 3. Each is the power needed to warm the returning
water in a specified flow. The column headings refer to potential
temperature differences measured at a common pressure of 12,867 Pa.
All fluxes in the table use planetary surface area. The temperature
of the heat source imposes a further constraint.

| Radius (km) | Radioactive power (mW/m²) | Conductive limit at ice contact (mW/m²) | Required at 0.05 K (mW/m²) | Required at 0.5 K (mW/m²) |
|---:|---:|---:|---:|---:|
| 2,299 | 2.88 | 0.113 | 3.67 | 36.69 |
| 2,686 | 3.53 | 0.160 | 3.35 | 33.49 |
| 2,714 | 3.58 | 0.163 | 3.33 | 33.25 |
| 3,243 | 4.52 | 0.232 | 2.87 | 28.69 |
| 3,998 | 5.94 | 0.333 | 2.33 | 23.33 |

### What can cross the ice

Where pure ice VI touches liquid at the melting temperature, the
temperature just inside the solid can increase with depth only as
fast as the melting curve before more ice melts. For a horizontal
interface at radius r on a world of radius R, this limits upward
conduction per unit planetary surface to

    q ≤ (r/R)² × conductivity × ice density × local gravity / (dP_melt/dT).

The [melting curve](https://www.nist.gov/system/files/documents/srd/jpcrd402011New.pdf)
gives 16.0 MPa/K near 300 K. The estimates use a representative
[ice VI density](https://doi.org/10.1021/acs.chemrev.7b00259) of
1,310 kg/m³ and a conductivity of 1.85 W/(m K). The latter is an
extrapolation from [measurements at 1.8–2.0 GPa](https://doi.org/10.1103/PhysRevB.83.132301)
to the contact at about 1 GPa. Varying conductivity from 1 to
3 W/(m K) and density from 1,200 to 1,500 kg/m³ gives
0.081–0.303 mW/m² on the reference world.

**Steady conduction through solid ice at that boundary could
account for only a small fraction of the assumed power.** Heat can
accumulate inside the world, and [ice convection with melting and
freezing](https://doi.org/10.1016/j.icarus.2023.115494) could transport
heat differently. The calculation constrains local conduction at
a melting surface. Determining the total heat transfer requires
the motion of that surface, latent heat and where melted water
refreezes.

**A stationary melting surface at this pressure is too cold to
heat the assumed return flow.** At 995.90 MPa the incoming water
is already at the melting point of 299.987 K. The two ideal paths
require water at 300.048 or 300.597 K there. On the ice VI melting
curve those temperatures correspond to pressures higher by 0.98
or 9.79 MPa respectively. Those offsets compare melting points
alone. Water travelling from a deeper source would also change
temperature along the way. A warmer source, heat deposited in the
liquid or transport from greater pressure would require a separate
physical calculation.

### Additional sources

Cooling the rock and metal by 100 K per billion years at a
specified heat capacity of 1,000 J/(kg K) would release a further
3.40 mW/m² on the reference world. The cooling rate is an
[Earth-scale comparison](https://people.earth.yale.edu/sites/default/files/korenaga18b.pdf).
The age and initial temperature of each world remain open.

For a synchronously rotating world, [eccentricity tides](https://doi.org/10.1016/j.icarus.2007.09.002)
depend on the orbit and dissipation inside the body. At the
[provisional red-dwarf orbit](../worlds/waterworld-seed/world.toml)
of 0.16 astronomical units the spin period is 36.07 Earth days.
The leading eccentricity term vanishes on the circular orbit.
With zero obliquity and the reference radius it would give
0.0083 mW/m² for eccentricity 0.01 and tidal dissipation factor
k₂/Q of 0.01, or 2.08 mW/m² at 0.05 and 0.1 respectively.
The examples use (21/2)(k₂/Q)n⁵R⁵e²/G for total power, with
mean orbital angular speed n and eccentricity e. Neither
dissipation nor eccentricity follows from the imposed daylight
period. The main oxygen comparison uses radioactive power alone.

For a [moon orbiting a giant](waterworld_moons.md), the spin
can follow the orbit around the giant while the star moves
across the sky. The tidal field changes throughout the ocean
and solid interior. On a seven-day orbit around a Jupiter
analogue, the reference moon initially generates 30.28 mW/m²
at eccentricity 0.01 and k₂/Q of 0.01. The proposed ocean comparison uses the
time-dependent gravity of the giant and star, keeping heat
transferred through the ice separate from work done on water.

## 2. Sunlight and spin

A solar day measures how often sunlight returns. The rotation
period relative to the stars determines the Coriolis acceleration.
The [planned all-ocean comparison](gap_series.md) pairs a
27.3-day spin with a 29.5-day solar day. In synchronous rotation
on a circular orbit with zero axial tilt the star stays in the
same place in the sky. A steady local heat source tests one aspect
of that limit. A locked planet also has a permanent spatial contrast
between day and night.

### Light timing under the same wind

The [previous surface experiment](waterworld_oxygen_depth.md#what-controls-exchange-at-the-surface)
used two 29.5-day cycles. In the new comparison the upper 400 m
start free of dissolved molecular oxygen (O₂) beneath an imposed
oxygen pressure of 8,000 Pa and saturated water vapour. Both
profiles start at 275 K at the surface. One has constant potential
temperature. In the other, temperature at common pressure increases
by up to 1.4 K with depth, which stabilises this cold fresh water.
The inventories below follow from that separate surface test.

| Illumination period | Stable, total (g/m²) | Stable, below 40 m (g/m²) | Uniform, total (g/m²) | Uniform, below 40 m (g/m²) |
|---|---:|---:|---:|---:|
| Steady | 43.42 | 0.297 | 70.21 | 57.8 |
| 12 hours | 43.43 | 0.297 | 70.09 | 57.6 |
| 1 day | 43.43 | 0.297 | 69.99 | 57.4 |
| 4 days | 43.45 | 0.298 | 70.30 | 57.5 |
| 10 days | 43.56 | 0.303 | 71.90 | 58.7 |
| 29.5 days | 44.96 | 0.389 | 70.87 | 54.9 |

Averaging over the starting time reduces the influence of a single
warm or cool interval. With stable water the 29.5-day cycle left
31% more oxygen below 40 m than the one-day cycle on average.
Individual values ranged from 0.233 to 0.613 g/m², spanning both
sides of the one-day result. Over exactly two 29.5-day cycles,
changing the starting time alone gave 0.221–0.552 g/m². The
earlier 0.55 g/m² estimate was near the upper end.

Each run received a mean 10 W/m². The calculation integrates
daylight as a half sine over each time step. Where the 60 days
include a partial cycle, the amplitude adjusts by at most 3.5%
to match total energy. Four equally spaced starting times cover
the three shortest cycles, eight cover 10 days and sixteen cover
29.5 days. Steady light requires one start. The eight starts over
59 days check the effect of ending partway through a cycle.
The wind and gas reservoir remain fixed. The [steam cloud tests](steam_growth.md#daylight-and-particle-production)
at 310 K found large changes in cloud cooling with illumination
period, so changing winds and clouds could alter these comparisons.

### Currents independent of the light cycle

Two equal areas received 15 and 5 W/m², with corresponding local
infrared losses at 275 K. In the earlier comparison a current
completed one circuit of the upper 100 m per lighting cycle.
The new calculation fixes the time per circuit in Earth days and
changes illumination independently. Averaging the two areas and
the dawn and dusk starts at each period, the stable columns
absorbed 45–47 g/m² with closed sides, about 118 g/m² at one
circuit per 118 days and about 133 g/m² at one per 29.5 days.
Reversing the stronger current gave similar total uptake. The imposed flow replaces water near the surface, sustaining
oxygen uptake across a wide range of illumination periods.

### A rotating surface layer

To isolate the effect of spin on water motion, a separate
[wind-driven layer calculation](https://journals.ametsoc.org/view/journals/phoc/45/12/jpo-d-15-0166.1.xml)
uses the same stress of 0.00352 Pa, a depth of 40 m and a linear
damping time of five days. At 45° latitude the steady current
under that stress changes from **0.86 mm/s for a one-day spin
to 19.9 mm/s for a 27.3-day spin**. At the slower spin, changing
the damping time from one to twenty days gives 7.2–23.1 mm/s.

For horizontal velocity u + iv and stress τ along the first
coordinate, the momentum equation is

    d(u + iv)/dt + (r + if)(u + iv) = τ/(ρH).

Here r is reciprocal damping time, f is twice the spin angular
speed times the sine of latitude, ρ is 1,000 kg/m³ and H is
layer depth. The experiment crosses six spins (0.5, 1, 4, 10,
27.3 and 36.07 Earth days) with latitudes from 0° to 75° in
15° increments and damping times of 1, 5 and 20 days. Alongside
steady stress, an additional test superposes a sinusoidal stress
of equal amplitude at each of the five illumination frequencies. The response at
angular frequency ω depends on both r and the separation of ω
from the inertial frequency |f|. The [data](../validation/waterworld_rotation.json)
include independent combinations and periods paired for prograde
rotation on a 365.25-day orbit or for synchronous rotation at the
red dwarf. The layer omits pressure gradients and exchange of
momentum with deeper currents. A horizontal speed alone gives
no rate of renewal at depth.

## 3. Exchange with the water above the ice

For a measure of renewal, require bottom water to attain half
the simultaneous mean O₂ concentration in the top 100 m after
one million years. In the [two-column ocean](waterworld_oxygen_depth.md#where-the-oxygen-goes)
with a fully connected current, the required flow spans **0.90–0.91
ocean masses** in that interval across 15 sizes at common resolution.
The threshold measures transport under the prescribed source and
duration. It has no biological significance.

The heat requirements in section 1 equal this mass flow times the
energy per kilogram to warm the returning branch at the pressure
of the ice. At 2,714 km the 0.05 K case requires about 93% of the
assumed radioactive power. At 0.5 K it requires over nine times
that power. As a sensitivity test, assign all 3.58 mW/m² to heating
the return flow from a source warm enough to do so. The contrasts
then imply flows of 0.97 and 0.097 ocean masses per million years
respectively. The slower flow leaves less than 0.001 mg/kg near the
ice even with a direct surface connection.

At the faster flow, the next comparison varies how much of the
rising water reaches the upper 100 m. The rest turns down again
at 6.13 km. Below that junction the entire flow circulates in
every case. The imposed oxygen supply of 23,800 kg/s and surface
transfer velocity of 0.10 m/day stay fixed. The returning mass
and heat demand are prescribed separately from the oxygen
calculation, which treats the gas as a passive tracer.

| Share reaching the upper 100 m | Bottom O₂ with reference mixing (mg/kg) | Bottom O₂ with weak upper mixing (mg/kg) |
|---|---:|---:|
| 0% | 1.221 | 0.025 |
| 10% | 1.290 | 0.341 |
| 100% | 3.416 | 3.415 |

Reference diffusivity is 10⁻⁵ m²/s down to 1 km and 10⁻⁴ m²/s
below. The weak case uses 10⁻⁶ m²/s from 100 m to the junction.
Even limited exchange through the top layer then increased bottom
oxygen by more than a factor of ten. Raising the gas transfer
velocity to 0.52 m/day changed bottom concentrations in these
six cases by less than 0.005 mg/kg. The controlling uncertainty
is how water moves through the upper kilometres when deep flow
and surface turbulence interact.

## How to distinguish the circulation patterns

1. **Measure heat through the ice.** In a thermal evolution model
   vary interior composition, age and, for a specified orbit, tidal
   dissipation. Balance stored heat, conduction and latent heat
   across moving ice boundaries. Compare the net flux reaching the
   liquid with the requirements for the simulated return temperature.
   A shortfall rules out that flow powered by basal heat alone.
2. **Calculate winds and surface heat exchange.** Start with the
   same 275 K ocean and specified gas mixture in each rotating
   atmosphere. First change spin at fixed illumination, then vary
   daylight at fixed spin. In physical orbit cases pair the two,
   including a fixed illuminated hemisphere for synchronous rotation.
   Measure wind stress, cloud shading, heat loss and the density of
   sinking water. An [atmospheric comparison at fixed sea temperature](https://wcd.copernicus.org/articles/6/489/2025/)
   can isolate the direct response to spin before coupling.
3. **Track water last exposed to the air.** Drive a rotating
   three-dimensional ocean with the resulting fluxes and compare
   stable and initially uniform upper profiles. Account for the
   varying gravity, shell area, density and freezing temperature
   over 551 km. Tag water that visits the surface, record the
   returning mass and temperature at several levels through
   3–10 km, and measure O₂ transport down to the ice. A deep
   current with little recent surface water indicates recirculation
   beneath the upper layer. Sustained tracer transfer through it
   indicates renewal. Separate initial heat storage from steady
   transport and test sensitivity to resolution before using those
   fluxes for a long tracer calculation.

The [current ocean setup](waterworld_ventilation.md#what-the-lab-can-reuse)
would need new geometry, thermodynamics and tracer transport.
The short experiments constrain what to measure. The coupled
circulation and the actual rate of free oxygen production remain
open.

## Checks and records

Eight original surface cases reproduced their archived values.
The 280 new surface cases include paired columns, starting times,
and grid and time-step comparisons. The largest heat residual
was below 3.2 × 10⁻⁸ W/m² and the O₂ residual below
8 × 10⁻¹⁴ kg/m². The main single columns use a 0.5 m top cell
and 900 s time step. Halving both at the dawn start of the
29.5-day case changed oxygen below 40 m from 0.613 to 0.621 g/m²
for stable water and 51.19 to 50.07 g/m² for uniform water.
For the pairs, refining from 1 m and 1,800 s to 0.5 m and 900 s
changed total uptake by at most 3.02 g/m². Small differences
between individual periods remain unresolved at this precision.

The steady and periodic velocity solutions agreed with direct
time integration to within 2 × 10⁻¹¹ m/s in the 45° tests at
five days damping. Twelve deep transport controls reproduced the
earlier concentrations within 4 × 10⁻¹⁵ mg/kg. Across 228 flow
cases the largest oxygen residual was below 2.1 × 10⁻¹⁰ of supply.
At 2,714 km the full-depth flow threshold changed from 0.905
to 0.899 and 0.896 ocean masses as the vertical and temporal
resolution doubled twice from the [common grid](waterworld_oxygen_depth.md#numerical-evidence).

The [record](../validation/waterworld_rotation.json) identifies
inputs, checksums, results and jobs. The research archive
`agents/waterworld_rotation_20261215_N00zOh9E` preserves the scripts
and full outputs. One GEEKOM worker used 528.76 seconds including a
55-second interior calculation stopped at its time limit. The
repeat used a cached water profile and a longer time limit. It
finished all sizes in 58.36 seconds.
An earlier transfer check detected two missing control files before
execution. Both matched their archived hashes on replay.
