# Choosing an ocean model for a climate study

Choose the simplest ocean that resolves the quantity of interest at the study's
spatial and temporal scales. A small change in global temperature can accompany a large
change in the daily cycle. In the [Open Moon slab runs](open_moon_seas.md#fixed-depths-and-the-ice-calculation),
reducing the depth from 50 to 15 m at the original 271.25 K freezing threshold raised the
global surface mean by 0.198 K over years 71–80. The mean local temperature range over
water more than tripled, from 0.957 to 3.150 K. Yet the [mean nighttime rain rate over
water](../validation/open_moon_seas.json) rose from 0.439 to 0.462 mm per 24 hours.
The two runs (`split` and `salt15`) began at the same restart. Each rate averages the
half of the model day centred on local midnight. Locating a shift in peak rain requires
shorter intervals.

## Which processes does the comparison need?

| Question | Ocean representation | What the comparison can resolve |
|---|---|---|
| How do two atmospheres respond to the same sea temperature? | Prescribe the surface temperature field and its evolution. | Compare surface fluxes, clouds and rain at a common temperature. The net surface flux measures the energy imbalance under the imposed temperature history. |
| How does heat capacity affect the daily cycle? | Let the temperature of a fixed-depth, well-mixed slab evolve. | Vary depth at fixed volumetric heat capacity, freezing law and optical properties. Test the resulting temperature range and phase against the study's tolerance. |
| How much water mixes by day and by night? | Couple the atmosphere to vertically resolved columns with closed sides. | Diagnose the depth of mixing and heat stored below it when neighbouring columns exchange no water. |
| How does circulation change surface exchange or redistribute heat? | Open the connections within each basin and compare with the same columns in isolation. | Measure horizontal heat transfer from the heat budget and the surface response to the combined changes in transport, shear and mixing. |

Before choosing a more expensive ocean, specify how large a change in the target quantity
would affect the conclusion. In a paired test, match the atmospheric restart, forcing,
grid, coastlines, time step, sampling and exchange interval. Match the water and ice state
where the two representations permit it. Record differences in heat content, salinity, depth,
solar penetration and water balance. In the [lab's MITgcm ocean configuration](../../models/mitgcm/README.md),
a reservoir compensates for water gains and losses in each isolated column, or across
each connected basin with currents. Account for the heat exchanged with that water
when estimating horizontal transport.

## Surface exchange and the daily cycle

Measure the temperature range in each cell before taking the area mean. Compare local
solar times of peak temperature, evaporation and rainfall over water and adjacent land.
Report the averaging interval, since averaging suppresses brief extremes. Track absorbed
sunlight, net infrared exchange, evaporation and sensible heat alongside the heat supplied
to liquid water. Ice can store or release part of the energy exchanged with the air.

In the [second year from a warmer deep profile](open_moon_deep_water.md#day-and-night-mixing-and-rain)
with reference clouds, daytime mixing reached 22.3 m in isolation and 43.1 m with currents.
The mixed depth was measured to a potential density increase of 0.03 kg/m³ from the surface or to
the bed. A threshold of 0.10 kg/m³ gave the same ordering. Across ten 71.5-hour intervals
per model day, the local surface range narrowed from 4.33 to 2.83 K over water and widened
from 16.92 to 18.40 K on land. Evaporation over water fell from 2.189 to 1.756 mm per
24 hours. Of the additional 22.94 W/m² per unit water area supplied to liquid water
with currents, 12.55 W/m² came from reduced evaporative heat loss over water and ice.

### Breaking waves, spray and bubbles

At a given wind stress, distinguish the kinetic energy per
kilogram prescribed at the surface from the power transferred
through it. The [Open Moon ocean boundary](wave_exchange.md#what-the-full-sun-ocean-already-includes)
remained at its minimum over 71–82% of the water area across eight
year-end snapshots. To compare a wave-dependent boundary with it, record
the energy flux at every exchange and its dissipation by depth.
Deduct any breaking contribution already included in the wind
scheme before assigning wave power to mixing.

Track the water and heat returned by spray, the oxygen retained
from bubbles and the transport below the directly stirred layer.
At the reference gas transfer rate, [uniformly mixing the upper
5 m or 20 m](wave_exchange.md#oxygen-beneath-the-water-moons-surface)
gave respectively 0.550 or 1.257 g/m² of oxygen below 100 m
after 896 days in the water moon calculation.

For comparisons across gravities, [check the spectral range
against breaking power](wave_energy.md#which-waves-to-include).
In a similarity calculation at twice Earth gravity, retaining
the 0.03–3 Hz band included 99.4% of the wave variance but only
75.5% of the breaking loss. Measure the signed energy flux
before applying the ocean's interior minimum, and account for
the adjustment separately. The [energy budget](wave_energy.md#measuring-each-transfer-once)
distinguishes gas pushed below the surface, spray lifted above
it and the power that stirs the water.

For the [archived Near-side Sea waves](breaking_waves.md#how-deep-the-bubbles-and-waves-act),
the mean horizontal drift due to waves falls to a tenth of its
surface value at 4.92 m. On the separate water moon, mixing
13.1 m once would cost 0.52% of a day's assumed wave energy at
1.50 m/s². In the [wave and mixing experiments](wave_mixing.md)
a new tracer mixed that deep on 27 of 59 days at 10 m/s and
on zero days at 5 m/s. Measure mixing with fresh releases,
since earlier releases retain the effects of previous storms.
Use the simulated decay of the wave spectrum after the wind
subsides when estimating the duration of stirring.

At 5 m/s the added stirring increased oxygen uptake over 59 days.
Over 896 days the resulting density profile restricted mixing
by shear enough to reduce oxygen below 100 m. Compare the
transport due to shear, overturning and waves separately while
accounting for the power available to each. For the Open Moon,
allow initially unstable water to overturn before attributing
changes in the depth of mixing to wave breaking.

### Oxygen as a measure of exchange with deeper water

A density threshold locates a change in stratification. Near the
temperature of maximum density in fresh water, even a 1 K change
can leave the density contrast below that threshold. For a
[waterworld at 275 K](waterworld_ventilation.md), track dissolved
oxygen as a separate tracer. Measure the flux across the surface,
the amount crossing each layer boundary and the concentration by
depth, so that a shallow oxygenated layer can be distinguished
from renewal throughout the ocean.

In the [upper-ocean tests](waterworld_oxygen_depth.md), water
beneath a stable surface layer took up far less O₂ below 40 m
than an initially uniform column under the same wind and heating,
even at nearly equal rates of gas transfer per unit concentration
difference. The longer experiments isolate the contribution of
prescribed currents to oxygen transport through the full depth.
At fixed wind the contrast persists [across illumination periods](waterworld_rotation.md).
Changing spin affects the response to wind even at constant
stress. Assess the two effects independently before pairing the
orbital and rotation periods, and measure the fraction of deep
flow that exchanges water with the surface.

On [moons of giant planets](waterworld_moons.md), compare the
changing tide with its time mean at the same spin, wind and
illumination. Measure work on the ocean separately from heat
crossing the ice. Track recently exposed water over whole cycles
because a large oscillating current can return the same water
to depth. In a [seven-day example](waterworld_tides.md), water
at 100 m moved about 10–13 m from its resting height and only
about 1 cm relative to the overlying water column. Measure
transport across surfaces that follow a fixed share of column
mass to distinguish those movements.

## Where the heat goes

For a region, express rates per unit water area over the same interval, positive for
heat gain. Subtract the heat supplied to liquid water, the heat exchanged with water
added or removed and the freezing correction from the full-depth storage rate. The
remainder estimates horizontal heat convergence. Check for a residual in each closed
basin and each isolated column. When mass crosses a regional boundary, state the heat
reference temperature and check how much the result changes with that choice.

In the [belt within 20° of the equator](open_moon_regional_warmth.md#where-the-heat-went)
the water column gained heat while currents moved heat away from the equator. In year two
with seawater in South Pole–Aitken and cloud water estimated from ascent, local sources
supplied 31.85 W/m². Currents exported 8.77 W/m², leaving a gain of 23.08 W/m², of which
21.85 W/m² accumulated below 243 m.

## How long does the comparison need?

An initial response can be measured from paired starts. Repeat the contrast from a
plausible alternative deep profile when initial storage could affect the result.
For example, [raising the initial mean temperature below 243 m](open_moon_deep_water.md#one-change-below-243-m)
by 2.14 K in the Near-side Sea reduced second-year heat uptake at those depths from
57.58 to 46.29 W/m² of basin area with currents. The global cooling relative to isolated
columns changed from 2.28 to 2.24 K. A small change in that contrast can coexist with
substantial uncertainty in the deep heat budget.

For an equilibrium estimate, compare successive windows of surface temperature,
net radiation at the top of the atmosphere and heat storage above and below the
seasonally mixed water. Choose the depth boundary, averaging window and tolerable drift
for the question and grid. Compare the remaining drift and variability across windows
with the precision the study needs. Check regional quantities separately. For a cycle
search, specify the periods of interest and a stopping criterion before extending a run.

In the [paired cloud tests](open_moon_cloud_seas.md#mixing-and-surface-heat-exchange),
the global surface with currents averaged 2.24 K cooler than with isolated columns in
year two under either cloud treatment. Yet under the reference treatment the upper
243 m lost 8.57 W/m² with currents, compared with 0.67 W/m² under the ascent estimate.
Deeper water gained 32.22 and 30.21 W/m² respectively. The 243 m boundary follows a layer
interface on this grid. Because the deeper water was still gaining heat, the 2.24 K
difference describes adjustment. The equilibrium difference remains open.

## Salinity, ice and limits of transfer

Use salinity in the density calculation and check which basins connect on the model
grid. The coupled Open Moon runs approximate fresh water as pure water. In the runs with
seawater in South Pole–Aitken, that basin began at practical salinity 35. The coupler
stops if saline surface water reaches 273.15 K or ice appears there. Extending the
calculation to freezing seas requires local freezing temperatures and a salt budget
through freezing and melt.

Report ice thickness, volume, fractional cover and persistence at a stated sampling
interval. In the [freshwater ice study](open_moon_freshwater_ice.md#where-the-ice-persisted-with-seawater-in-the-south),
eight of eleven cells in Rozhdestvenskiy retained ice at every 16-hour check in year two
with currents and the ascent estimate. Only five stayed at or above half cover throughout
those checks. Sum thickness times cell area across the basin to distinguish growth at
one location from growth in total volume.

The [numerical checks](../../models/mitgcm/README.md#verification-and-limits) test
conservation and restarts. The 64 × 32 Open Moon grid can close narrow passages. The
calculations omit tides, ice drift and the effect of currents on the wind relative to the water.
For another world, reassess those processes, drag, turbulent mixing and light penetration
before applying the comparison. The direction and size of the response depend on the
world and its initial state.
