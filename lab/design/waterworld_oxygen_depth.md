# Dissolved oxygen from the surface to the ice beneath a waterworld ocean

15 December 2026 · [Numerical record](../validation/waterworld_oxygen_depth.json) · [Study plan](waterworld_ventilation.md) · [Equilibrium estimates](steam_oxygen.md)

**The most oxygen-rich surface water occurred above the least oxygenated deep sea.**
In a 551 km ocean, vertical mixing alone left 7.73 mg of molecular
oxygen (O₂) per kilogram in the upper 100 m and less than 0.001 mg/kg
just above the ice. When a current connected those layers, surface
water had less oxygen, 6.24 mg/kg, while bottom water had 3.49 mg/kg.
By returning oxygen-poor water to the surface, the current sustained
uptake from the air. The ocean absorbed six times as much oxygen.

Both calculations use the same [illustrative oxygen supply](steam_oxygen.md#how-much-oxygen-is-available).
The comparison measures the effect of circulation under that supply.
The rate of water loss, the fraction of residual oxygen that becomes
free O₂ and the circulation that would develop remain open.

The [day-length and spin comparison](waterworld_rotation.md)
repeats the surface experiment at equal elapsed time with
illumination period and current speed varied independently. It
also estimates the heat required for an ideal return path. At
the pressure where the descending water meets the ice, a stationary
melting surface is already at the temperature of that water.
Warming the return flow requires a hotter source.
The 29.5 days below refer to sunlight in the 59-day tests.
The long oxygen experiments prescribe currents independently of
planetary rotation.

In the separate [tidal experiment](waterworld_tides.md), the
currents followed from the changing gravity of a giant and its
star. Holding the oxygen pressure at 8,000 Pa over 896 days
left about 0.42 g/m² below 100 m with or without the changing
tide. The short experiment tests oscillatory transport. The
million-year cases below prescribe a sustained return flow.

![Oxygen concentrations at five depths and the share of the supply dissolved in each of four circulation cases.](../validation/waterworld_oxygen_depth.svg)

## Where the oxygen goes

The reference world has a radius of 2,714 km, a mass of 0.0277 Earth
masses and a surface gravity of 1.50 m/s². Its fresh ocean has a
surface temperature of 275 K. The liquid extends down to high-pressure
ice at about 996 MPa. All four cases start with zero free O₂ and
receive 23,800 kg/s for one million years, a total of 7.51 × 10¹⁷ kg.
Concentrations in the table are in mg O₂/kg of water at the end of
that interval. The last column measures the share of **all supplied
O₂** stored deeper than 100 km.

| Circulation | Top 100 m | At 10 km | At 100 km | Above ice | Total dissolved (kg) | Below 100 km |
|---|---:|---:|---:|---:|---:|---:|
| Vertical mixing alone | 7.73 | 5.39 | 0.53 | <0.001 | 2.56 × 10¹⁶ | 0.19% |
| Deep current below 6.13 km | 7.36 | 1.48 | 1.23 | 1.23 | 5.89 × 10¹⁶ | 6.11% |
| Full-depth current | 6.24 | 3.32 | 3.31 | 3.49 | 1.59 × 10¹⁷ | 17.06% |
| Full-depth current, tenfold flow | 5.37 | 5.15 | 5.15 | 5.15 | 2.41 × 10¹⁷ | 25.71% |

Each case uses the same vertical mixing and a surface gas transfer
velocity of 0.10 m/day. In two columns of equal area, a prescribed
current descends on one side and returns on the other.
Each slower current transports the equivalent of the entire liquid
mass in one million years, about 1.01 m/year of downward flow over
half the world at surface density. Some water can circulate repeatedly.
The profiles average the two columns at each depth.

**Where the current turns matters.** At equal flow, extending the
deep current through the surface layer more than doubled the
dissolved inventory. When the current stayed below 6.13 km, oxygen
had to diffuse down to it. Reducing the diffusivity between 100 m
and the current to 10⁻⁶ m²/s lowered the bottom concentration from
1.23 to 0.025 mg/kg. At 10⁻⁷ m²/s it fell below 0.001 mg/kg. Even a
tenfold current confined to the *upper* 10 km left the bottom below
0.001 mg/kg. Only the fast full-depth case approached the uniform
[5.35 mg/kg equilibrium](steam_oxygen.md#how-much-of-the-ocean-circulates).

### How long renewal takes

With vertical mixing alone, the upper 100 m reached 0.079 mg/kg
after 10,000 years and 0.79 mg/kg after 100,000 years. At 10 km,
concentrations were still 0.002 and 0.25 mg/kg respectively.
The next table gives the first time the mean at each depth reached half
the **concurrent** surface-layer mean. A dash means the ratio stayed
below one half for the million years tested.

| Circulation | 1 km (years) | 10 km (years) | 100 km (years) | Above ice (years) |
|---|---:|---:|---:|---:|
| Vertical mixing alone | 44,000 | 273,000 | — | — |
| Deep current | 120,000 | — | — | — |
| Full-depth current | 53,000 | 654,000 | 946,000 | 895,000 |
| Tenfold full-depth flow | 1,300 | 11,100 | 86,000 | 85,000 |

In the descending column oxygen travels down past 100 km before it
reaches the bottom. In the returning column the sequence reverses.
A two-column mean can therefore cross the threshold near the ice
first. The order of the two deepest crossings at tenfold flow changes
with resolution. Their timing is comparable.

## What changes with world size

Water makes up 40% of the mass of each of the 15 worlds. The
[neutral escape calculation](steam_cold_hydrogen.md#how-much-oxygen-accompanies-the-hydrogen)
starts with two hydrogen atoms per oxygen atom at 400 K. Above the
threshold for hydrogen to drag oxygen along, the residual oxygen
supply per unit area increases in proportion to gravity. If all of it
becomes O₂, the pressure before dissolution scales with gravity squared.
Larger worlds also have less distance from the surface to the ice.

The first three concentration columns give bottom O₂ in mg/kg under
that supply. The last column isolates the effect of size by adjusting
the supply separately for each full-depth case to end with the same
8,000 Pa of oxygen in the air. The duration and the fraction of an
ocean mass circulating per year stay fixed.

| Radius (km) | Earth masses | Liquid depth (km) | Deep current | Full depth | Tenfold flow | Full depth at matched pressure |
|---:|---:|---:|---:|---:|---:|---:|
| 2,299 | 0.0160 | 667 | 0.69 | 2.30 | 3.46 | 2.88 |
| 2,686 | 0.0268 | 558 | 1.18 | 3.40 | 5.03 | 2.91 |
| 2,714 | 0.0277 | 551 | 1.23 | 3.49 | 5.15 | 2.91 |
| 3,243 | 0.0500 | 444 | 2.30 | 5.50 | 7.98 | 2.93 |
| 3,998 | 0.1000 | 341 | 4.77 | 9.39 | 13.51 | 2.94 |

At matched final pressure the fourfold increase from 2.30 to
9.39 mg/kg shrinks to a 2% difference. Much of the apparent size
dependence therefore follows from the assumed supply and gravity.
The distinction between circulation paths persists. On the reference
world at that same pressure, the four surface concentrations span
only 5.20–5.26 mg/kg while the bottom spans less than 0.001 to
4.98 mg/kg. A surface measurement alone would tell little about
oxygen in the deeper ocean.

## What controls exchange at the surface

A separate 59-day experiment resolves the upper 400 m, starting
with oxygen-free water beneath a fixed 8,000 Pa of O₂ and saturated
water vapour at 275 K. The fixed gas reservoir isolates uptake and
mixing from changes in atmospheric composition. Two cycles of
29.5 days each supply 10 W/m² of mean sunlight in daylight pulses
with an absorption depth of 5 m. The initial potential temperature
is either uniform at 275 K or increases by 1.4 K below the surface
as 1 − exp(−depth / 35 m). At these temperatures warmer fresh water
is denser, so the second profile resists overturning. The oxygen
columns give final concentrations and inventories. The heat flux
is the 59-day mean across 40 m, excluding sunlight absorbed below
that depth.

| Initial profile | Relative wind (m/s) | Top 0.5 m (mg/kg) | Total O₂ (g/m²) | O₂ below 40 m (g/m²) | Downward heat flux at 40 m (W/m²) |
|---|---:|---:|---:|---:|---:|
| Stable | 5 | 4.28 | 45.91 | 0.55 | −1.75 |
| Uniform | 5 | 3.82 | 72.55 | 50.83 | 4.18 |
| Stable | 10 | 3.66 | 122.59 | 32.62 | −10.01 |

At 5 m/s both initial profiles gave almost the same mean gas
transfer velocity, 0.52 m/day. Yet the uniform column accumulated
about 90 times as much oxygen below 40 m. In the stable column,
mixing transported oxygen down while transporting heat up.
With transfer fixed at 0.10 m/day, varying solubility with skin
temperature changed total uptake from 21.18 to 21.21 g/m². The
temperature gradient mattered chiefly through its effect on mixing.

At equal incident energy, steady sunlight reduced the amount below
40 m from 0.55 to 0.27 g/m² in the stable case. With a 5 m/s wind,
a 0.5 m/s surface drift along or against the wind gave 0.25 or
1.04 g/m² at intermediate resolution. The energy available for
mixing remains especially uncertain. Changing the fraction assigned
to mixing against stable density gradients from 3% to 75% changed
the amount below 40 m from 0.019 to 13.24 g/m² on that grid.

A second comparison divided the surface equally between columns
receiving 15 and 5 W/m², with matching local infrared losses at
275 K. With the stable initial profile and a 5 m/s wind,
connecting their upper 100 m at one circuit per cycle raised
mean uptake from 46.5 to about 131 g/m² in either flow direction.
With the uniform profile it rose from 77.0 to 142–144 g/m².
The depth and strength of such currents in a planetary circulation
remain unknown.

## Can surface water descend to the ice?

**Surface heating alone has a limited reach in this reference
ocean.** In a freshwater column of uniform entropy, a parcel
warmed at the surface from 275 to 275.5 K initially sinks. As
pressure shifts the [temperature of maximum density](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2021JF006288),
the parcel becomes neutrally buoyant at 6.15 km. Even conserving
all the kinetic energy gained on descent, it would stop at 12.34 km.
Warming by 1 K gives a neutral depth of 5.36 km. The deep-current
test uses the grid face nearest the 0.5 K reversal, scaling its
depth inversely with surface gravity across sizes. A neutral depth
for one parcel places no fixed boundary on circulation.

Heat from below could sustain a different path. Consider an ideal
circuit in which water descends at a potential temperature of 275 K,
warms at the ice and returns at 275.5 K. Integration of the
difference in specific volume between the two paths over pressure
gives 191.7 J/kg of buoyancy work in the deep water against a cost
of 0.072 J/kg in the upper layer. At the base, warming from
299.99 to 300.60 K takes 2,298 J/kg. At one ocean mass per million
years this requires **36.7 mW/m² of heat from below** per unit
of planetary surface. Return contrasts of 0.1 and 1 K require
7.35 and 73.5 mW/m² respectively.

Each heat requirement applies to a chosen circulation rate and
temperature contrast. Actual flow depends on heat supplied
through the ice, entrainment, friction, rotation and where the
rising water loses its heat. A deep circulation could release heat
beneath a stable surface layer while exchanging little oxygen with
the air. Measuring the mass flux across the upper few kilometres
in a circulation driven by heat and stress would distinguish those
outcomes.

## Calculation and checks

### Long supply experiment

The [freshwater solubility and liquid structure](steam_oxygen.md#calculation-and-checks)
use a mass solubility β of 6.589 × 10⁻¹⁰ per pascal at 275 K.
For oxygen pressure p and dissolved mass fraction C, the downward
surface flux is ρ k (βp − C), where ρ is water density and k is
the gas transfer velocity. The thin oxygen column gives p as
gravity times the oxygen mass remaining in air per unit area.
The comparison at equal final pressure multiplies the entire
source history and concentrations by 8,000 Pa divided by the
original final p. This proportionality applies to fixed coefficients
and zero initial oxygen. There is zero exchange through the ice.
Oxygen acts as a passive tracer. Recombination, reactions with
minerals, biological consumption, hydrate storage and later loss
to space would change the inventory.

In the reference case the upper 100 m mix uniformly. Below this layer the flux between
shells uses their shared area, density and combined diffusive
resistance, with gravity and shell area varying through the ocean.
[Earth measurements](https://doi.org/10.1175/JPO-D-13-0104.1)
motivate the reference diffusivity of 10⁻⁵ m²/s to 1 km and
10⁻⁴ m²/s below. With this choice alone, the concentration fell
to half the surface value at 25 km after a million years. Using
the [molecular value](https://doi.org/10.1021/jp952903y) at 275 K
throughout, 1.03 × 10⁻⁹ m²/s, reduced that depth to 203 m including
the upper 100 m. A uniform 0.0075 m²/s was required to reach half
the surface concentration at the ice by diffusion alone.

At the reference diffusivity, increasing k from 0.01 to 1 m/day
raised the surface value from 7.63 to 7.74 mg/kg. With very slow
exchange at 0.0001 m/day it fell to 2.98 mg/kg. At a fixed k
of 0.10 m/day and with vertical mixing alone, oxygen pressure
first equalled the initial 698 Pa vapour pressure after 57,700
years. The surface contained 0.46 mg/kg, compared with 0.10 mg/kg
at 10 km. With a uniform gas composition and transfer driven by
a 5 m/s wind, the corresponding time was 73,800 years. Keeping
that wind and changing only the gas column from independent
weights to uniform composition reduced the final surface value
from 7.74 to 7.56 mg/kg. The changing mixture could also alter
the escape rate, which remains prescribed throughout.

### Heat and transport

The short experiments impose wind stress ρ_air × 0.0012 × U²
for relative speed U. A surface conductance of 600 W/m²/K links
the upper water cell to a skin losing infrared, sensible and
latent heat. The infrared loss is the local mean solar input plus
the change in blackbody emission from 275 K. The turbulent fluxes
use the same relative wind, a saturated atmosphere at 275 K and
a logarithmic correction for vapour transport. An external supply
or withdrawal of oxygen-free water compensates level changes.
The bottom at 400 m is insulating and impermeable.

The wind contribution to vertical diffusivity scales as
0.4 u★ z exp(−z / 60 m), with water friction velocity u★ and
depth z. Turbulent work against stratification is limited to
15% of u★³ per unit density, distributed exponentially, above
a prescribed background diffusivity of 10⁻⁵ m²/s. Unstable
neighbours mix after their densities are compared at common
pressure. A [lake gas transfer relation](https://doi.org/10.3402/tellusb.v66.22827)
combines destabilising surface buoyancy flux and wind shear
at 0.15 m. These choices test mechanisms under specified forcing.
Calibration for low gravity and a thin oxygen and vapour atmosphere
remains open.

In the long experiments heat and oxygen travel with the same
prescribed water fluxes. Independent temperature perturbations
relax at 5 W/m²/K toward surface contrasts of ±0.25 K from 275 K,
starting from uniform or graded profiles. Heat has zero feedback
on the prescribed currents in these tests. The parcel and energy
calculations use the IAPWS-95 equation of state for fresh water
at 12,867 Pa total surface pressure.

### Numerical evidence

* For 176 five-layer comparisons across four sizes, an augmented
  matrix exponential advances the gas and liquid inventories.
  The controls include a sealed surface, instantaneous surface
  equilibrium and zero initial oxygen. Tests vary gas transfer from
  0.1 to 10 times the bound and renewal times from 0.01 to 100
  times the supply duration at four internal boundaries.
  Twelve independent Radau integrations agreed within
  2.7 × 10⁻¹² mg/kg. At the [whole-ocean lower bound](waterworld_ventilation.md)
  on k, 0.00184 m/day, the pressure-step half-times were 103 years
  for 100 m and 519,355 years for the entire mixed ocean. Uptake
  and release agreed with the analytic half-times within 0.001%.
* Separate cumulative and local mass equations agreed within
  5.5 × 10⁻⁹ mg/kg. An analytic diffusion test with a linearly
  rising surface concentration gave a maximum normalised error
  of 3.5 × 10⁻⁵ at 1,200 cells. With currents, the largest relative
  oxygen residual was below 10⁻⁸. Across the 180 saved profiles
  for the size comparison, gas plus water agreed with supply
  to within 3.68 × 10⁻¹¹. At sampled depths the net flux
  and rate of change of the inventory below agreed within
  4.2 × 10⁻¹² of the supply rate.
* The common comparison uses 80 cells per factor of ten in depth
  below 100 m and 128 implicit time steps per interval ending at 100,
  1,000, 10,000, 100,000 and 1,000,000 years. Doubling and
  quadrupling both counts changed 3.49 mg/kg above the ice to
  3.53 mg/kg at the finest spacing for the full-depth current.
  The timing table uses that spacing. The deep-current crossing
  at 1 km varied from 105,000 to 120,000 years across grids.
* Repeating all 12 wind and gas column cases with an explicit
  check at each iteration reproduced every saved value. The
  largest change at convergence was below 10⁻¹⁰ of oxygen supplied
  and convergence took at most four iterations.
* Across 70 upper-ocean experiments and 18 pairs, the largest
  heat imbalance was below 4.6 × 10⁻⁸ W/m² and the oxygen
  imbalance below 2.3 × 10⁻¹⁴ kg/m². Halving the top cell and
  time step to 0.5 m and 900 s changed 0.54 to 0.55 g/m² below
  40 m in the stable 5 m/s case and 52.91 to 50.83 g/m² in the
  uniform case. The ideal circuit's net work agrees with the
  difference of heat input and release within 0.0001 J/kg.

The [numerical record](../validation/waterworld_oxygen_depth.json)
includes the 15 sizes, profiles, layer inventories, fluxes,
sensitivity tests, input hashes and the run ledger. The research
archive under `agents/ocean_oxygen_20261215_966VRoLm` preserves
the study scripts and full outputs, including superseded tests and
three stopped numerical checks. The runs used 135.81 seconds on
one GEEKOM worker. These are controlled calculations with
prescribed currents and a separate surface experiment. A coupled
prediction requires both the evolving oxygen source and an
independent estimate of circulation.
