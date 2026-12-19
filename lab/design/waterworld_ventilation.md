# How far oxygen penetrates a waterworld ocean

15 December 2026 · [Saved calculations](../validation/waterworld_ventilation.json) · [Equilibrium comparison](steam_oxygen.md) · [Ocean model guide](ocean_models.md)

**A high oxygen concentration at the surface can coexist with very
little oxygen at depth.** On the world of radius 2,714 km, limiting
exchange to the upper 100 m gives 8.02 mg of molecular oxygen (O₂)
per kilogram of water. Mixing all 551 km gives 5.35 mg/kg, yet
the sea contains 3,367 times as much O₂. Both estimates start from the same oxygen
supply. What matters for the deep sea is how quickly mixing and
currents move oxygen away from the surface.

The figures below follow from the saved equilibrium estimates and
two checks of the lab's mixing diagnostic. The [subsequent
experiments](waterworld_oxygen_depth.md) measure oxygen by depth
under prescribed forcing and compare isolated columns with
currents confined to the upper ocean, confined to deep water or
connecting the surface to the ice.

## What the ocean could absorb

The [reference calculation](steam_oxygen.md#how-much-oxygen-is-available)
assigns a world of 0.0277 Earth masses and 1.50 m/s² surface gravity
a steady supply of 23,800 kg/s of free oxygen from water loss. The
comparison assumes a million years of that supply, zero initial O₂,
fresh water at 275 K at the surface and zero chemical consumption.
The duration sets a common inventory for comparison. The actual
supply can change as the atmosphere evolves.

Each row describes a separate ocean with the same liquid depth.
Only the stated thickness exchanges oxygen with the air. Each
concentration applies to that thickness alone. The column mass
counts the dissolved O₂ beneath a square metre of ocean surface,
including the change in area with depth.

| Depth exchanging O₂ | Concentration in that water, mg/kg | Column mass of O₂, kg/m² | Lower bound on transfer velocity, mm per 24 hours |
|---:|---:|---:|---:|
| 100 m | 8.02 | 0.802 | 0.000548 |
| 1 km | 8.01 | 8.01 | 0.00547 |
| 10 km | 7.94 | 79.4 | 0.0542 |
| 100 km | 7.30 | 727 | 0.497 |
| 551 km | 5.35 | 2,699 | 1.84 |

The initial water vapour pressure offers an earlier comparison.
When the O₂ partial pressure reaches 698 Pa, the equilibrium
concentration at the surface is only **0.46 mg/kg**. The higher
concentrations in the table depend on continued oxygen production.

### A necessary rate of supply across the surface

For the whole ocean to acquire 2,699 kg/m² in a million years,
net uptake must average **2.70 g/m² per year**. To test whether
exchange with the air can supply this much, use the
[concentration difference across the surface](https://ocw.tudelft.nl/wp-content/uploads/Aeration-and-gas-stripping-1.pdf#page=6).
Let C be kilograms of dissolved O₂ per kilogram of water immediately
beneath the surface and p its partial pressure in the air in pascals.
With surface density ρ in kg/m³ and transfer velocity k in m/s,
the downward flux J in kg/m²/s is

    J = ρ k (βp − C)

At 275 K the [freshwater solubility](steam_oxygen.md#calculation-and-checks)
β is 6.589 × 10⁻¹⁰ per pascal. The velocity k describes gas exchange
across the interface. The speed of sinking water is a separate quantity.

For an upper estimate of uptake, take C as zero and assign all
oxygen supplied so far to the air. In the thin oxygen column the
pressure then grows linearly to P = 12,169 Pa, so its mean over
duration T is P/2. For constant k and a fully open surface, the
target dissolved mass per surface area D therefore requires

    k ≥ 2D / (ρ β P T)

The last column uses ρ = 999.89 kg/m³. A smaller k rules out that
inventory for the chosen depth and duration. A larger k leaves both the actual
concentration difference and the transport to depth to be determined.
This bound applies to exchange through the surface alone. Bubbles,
oxygen supplied directly in water and variable forcing require their
own budgets.

## What the lab can reuse

The [atmospheric exchange](../../models/exoplasim/patches/studies/sea-exchange.patch)
passes net heat, penetrating sunlight, liquid input, two components
of wind stress, ice thickness, prior surface temperature and the land
mask to the [ocean](../../models/mitgcm/sea_exchange.F) every 1,800 s.
The ocean returns temperature and a heat correction for freezing.
These fields omit oxygen pressure, dissolved concentration and
gas flux. The [310 K steam calculation](steam_transport.md#where-the-water-comes-from)
checked evaporation at the interface. Oxygen uptake requires its own
exchange law.

The [ocean setup](../worldlab/seas.py) already permits isolated
columns and connected basins. In both, [wind stress](../../models/mitgcm/wind.patch)
drives turbulence. Opening the faces also permits horizontal transport
and current shear. The [Open Moon comparison](open_moon_deep_water.md#day-and-night-mixing-and-rain)
provides a way to separate these effects from the initial heat stored
at depth. Its numerical mixing depths apply to those basins.

Three changes matter for a waterworld ocean.

- **Depth and pressure.** The 15 model layers total 4,223 m. Extending
  that grid to 551 km would also require changes to the lunar radius,
  gravity, rotation, deep temperature profile, pressure dependence of
  density and freezing, and the volume represented by each layer.
  Use the saved shell masses in the first test. For a finer grid,
  repeat the compressible water calculation with gravity varying
  with depth. Stop at the first high-pressure ice.
- **Oxygen transport.** The [current build](../../models/mitgcm/build.sh)
  lacks a dissolved oxygen tracer. In isolated columns the coupler
  balances the water level locally, and with currents it balances each
  connected basin. Account for O₂ in any compensating water explicitly.
  The saved [71.5-hour means and layer snapshots](../worldlab/sea_results.py)
  omit the history of vertical oxygen flux. A replay from mean stress
  and temperature would lose the timing of mixing.
- **Forcing.** The [three-dimensional climate plan](waterworlds.md#the-work-in-order)
  uses nitrogen–oxygen air. For the present water and oxygen case,
  specify surface forcing directly. Keep the tests of slab depth,
  evaporation and rainfall in that later climate comparison.

### Why a density threshold can miss an oxygen gradient

The [mixed-depth diagnostic](../worldlab/sea_results.py) searches for
a density increase from the surface. In two constructed fresh layers
4 and 5 m thick at 275 and 276 K, the increase is 0.0268 kg/m³.
Both the 0.03 and 0.10 kg/m³ thresholds return the full 9 m. Changing
the lower layer to 277.15 K increases the contrast to 0.0372 kg/m³.
The thresholds then return 4 and 9 m respectively. Assigning 5 mg/kg
of O₂ above and zero below would leave all these answers unchanged.

Near 275 K, warming fresh surface water towards its density maximum
can make it sink. At depth, pressure shifts that maximum.
[Carmack and colleagues](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2021JF006288)
observed distinct upper and deep renewal in Great Slave Lake.
For the waterworld, compare parcel densities at the same local
pressure after adiabatic displacement and measure O₂ transport
directly.

## Proposed comparison

Start with the 2,714 km world. Retain the same gravity, area, water
inventory, oxygen supply and lower boundary in each pair. Treat O₂
as a passive tracer, with zero flux through the ice below. Measure
the oxygen crossing the surface separately from the oxygen passing
each depth. A shallow layer close to equilibrium above oxygen-poor
water indicates slow renewal at depth. A persistent surface deficit
can also arise when mixing continually replaces surface water, so
vary the two rates independently.

| Question | Matched change | Decisive measurement |
|---|---|---|
| How quickly does gas cross the surface? | At fixed 275 K mix the top 100 m uniformly. Compare instantaneous equilibrium with finite k and a sealed surface. | Time to reach half the equilibrium concentration after a pressure step, then uptake from a finite atmosphere. |
| How deep does oxygen travel? | At the same k compare a closed base at 100 m, transport between successive layers, and instant mixing throughout the liquid. Repeat with equilibrium at the surface. | O₂ concentration and cumulative downward transport at 100 m, 1 km, 10 km and 100 km, plus concentration just above the ice. |
| What drives renewal? | From matched profiles, impose a heating and cooling cycle, wind stress alone, then both together alongside an unforced control. | Heat storage by layer, heat and O₂ fluxes at the same depths, density and turbulence through each heating cycle. |
| When do currents matter? | In a subsequent spatial test open the sides of matched columns under uneven heating. Repeat from a second stable deep profile. | Separate lateral oxygen convergence and heat transport from vertical exchange and initial deep heat uptake. |

### First calculation and controls

1. **Check the surface law.** For constant imposed p and a mixed
   water mass per area W, the difference from equilibrium decays
   with time constant W/(ρk). Verify the analytic half-time, reverse
   the pressure step to check outgassing and track oxygen exchanged
   with the prescribed reservoir. For the finite atmosphere, let the
   mass of oxygen in air per surface area increase by supply less
   net uptake, with p equal to this mass per area times surface gravity.
   Reproduce each equilibrium row by closing its lower boundary and
   making both surface exchange and mixing above that boundary fast
   compared with the supply time.
2. **Separate the two rates.** Use water masses from the five nested
   depths by subtraction. Exchange equal masses of water in opposite
   directions at each internal boundary, so the net O₂ transfer is
   the water exchange rate times the concentration difference. Vary
   k across 0.1, 1 and 10 times the whole-ocean bound. At each
   boundary vary the time to exchange the water mass above it across
   0.01, 1 and 100 times the supply duration, first together and then
   one boundary at a time. These ratios test sensitivity. Inferring
   physical rates requires the heat and stress comparison.
3. **Resolve the surface layer.** Split the upper 100 m to resolve
   a moving mixed layer. Prescribe absorbed solar energy by depth,
   net infrared, sensible and evaporative heat loss, freshwater flux
   and surface stress separately. Count penetrating sunlight once.
   Compare uniform and pulsed heating at the same daily energy input
   and wind stress. Save the temperature at the interface separately
   from the mean in the first water layer. In a second pair, drive
   stress and turbulent heat exchange with the same air temperature,
   humidity, pressure and wind history. Compare wind over stationary
   water with wind relative to the moving surface. Check the fluxes
   against the prescribed forcing before applying the exchange law
   to a different gas mixture.
   For the same history of heat flux and water motion, fix k and
   compare solubility at 275 K with solubility varying with surface
   temperature. This pair isolates the direct effect of temperature
   on oxygen uptake from the effect of buoyancy on mixing. Then allow
   k to vary with turbulence. [Lake observations](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2010GL044164)
   motivate varying buoyancy and wind independently. The
   [Earth ocean wind relation](https://doi.org/10.4319/lom.2014.12.351)
   serves as a comparison at intermediate winds because air density,
   wave breaking and stress at a given speed can differ on these worlds.

Report dissolved O₂ in mg/kg by layer, total kilograms in the ocean,
the share below each depth and the first time each layer reaches
half the contemporaneous surface concentration after uptake begins.
Keep unreached depths explicit. Report both the net heat flux and
O₂ flux at each boundary and the change in heat content within each
layer. For the supply experiment, record profiles at 1%, 10% and
100% of the comparison inventory supplied
and when oxygen pressure first equals the original vapour pressure.

For the first test, require a relative oxygen residual below 10⁻⁸
against the cumulative positive supply at each output. Check the
zero-supply start separately. In the pressure step, aim for agreement
within 1% in half-time after refinement. These are proposed numerical
checks. Balance each internal transfer with an equal withdrawal
from the neighbouring layer. Check heat and water separately, including
latent heat and deep storage. Repeat with a smaller time step and
finer layers. Where the result changes by as much as the contrast
between cases, report the comparison as unresolved.

After the reference checks, repeat the controls at 2,299, 2,686 and
3,998 km radius to span the family and include the published
transition. If changing the water exchange rate determines whether
oxygen reaches the deeper layers, a later test with currents could
resolve how the water is renewed. The proposed budget for the
surface and layer exchange tests is **five minutes on one GEEKOM
worker**. Time the thermal and spatial tests separately before
choosing their extent. The diagnostics and arithmetic above used
saved data and zero simulation hours.
