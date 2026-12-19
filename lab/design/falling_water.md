# Where falling rain and snow return to vapour

17 December 2026 · [Numerical record](../validation/falling_water.json) · [Original storm comparison](open_moon_matched.md) · [Diagnostic and checks](../../models/exoplasim/README.md#falling-rain-and-snow-optional-study-after-patch-27)

**Snow fell above a dry surface in the global climate model ExoPlaSim.**
The lab sampled six sea cells at 71.5-hour intervals. Of the 2,832
observations, 767 recorded zero surface precipitation throughout the
interval. In every one of those 767, snow crossed at least one boundary
between atmospheric layers and then sublimated, turning directly to vapour.
Liquid rain formed in none of them.

These cells span 8.3° to 13.8° south in the lab's full-sun comparison.
The amounts and frequencies apply to those columns. At any latitude,
surface precipitation alone leaves two possibilities open. Very little
water may start falling, or air below the clouds may absorb much of
what falls. Both processes can operate together.

![Falling snow vanished above the boundary near 11 km in the dry intervals. The full sample also includes snow melting into rain and rain reaching the sea. The right panel enlarges the flux scale 100 times.](../validation/falling_water.svg)

## How much fell when the surface stayed dry

In each dry interval, the lab measured the mean rate of snowfall at
each layer boundary and took the largest rate. The median of these
maxima was 0.020 mm of water per 24 hours. Of the 767 intervals, 512
reached 0.01 mm per 24 hours and 79 reached 0.1 mm per 24 hours.

Snow crossed the boundary near 15 km in 13 intervals. By the next
boundary, near 11 km, all of it had sublimated. The model resolves the
layer of loss. Visibility from the ground
and the precise height of the last flakes remain unknown.

Counting at each **30-minute model step** includes brief dry spells within
wetter intervals. Across the six cells, precipitation formed with zero
arrival on 47.9% of all steps by area and time. Those steps accounted for
only **1.6% of the water formed**. They include losses within the layer of
formation. The stricter test above requires evidence of downward motion
across a boundary. Of the water that returned to vapour, 94.0% did so on
steps when some precipitation reached the surface.

## Where the water went

The model assigns new precipitation to rain or snow according to air
temperature. Melting and freezing move water between those two forms.
Rain evaporates and snow sublimates in unsaturated air. Both processes
cool and moisten the air, reducing its capacity to absorb more water.
A layer that absorbs an entire light fall may therefore let part of a
heavier one through. All rates below are millimetres of liquid water
equivalent per 24 hours, averaged over the full sample.

| Fate in the column | Rain | Snow | Combined |
|---|---:|---:|---:|
| Newly formed | 2.163 | 2.772 | 4.934 |
| Net transfer through melting and freezing | +2.508 | −2.508 | 0 |
| Returned to vapour | 1.059 | 0.263 | 1.323 |
| Reached the sea | 3.612 | 0 | 3.612 |

Totals use unrounded rates. Melting transferred 2.510 mm per 24 hours to
rain and subsequent freezing returned 0.002 to snow. The initial phase
assignment excludes newly formed snow from that freezing rate. Altogether
**73.2%** of the precipitation reached the sea. Despite the prevalence of
snow aloft, the surface received only rain.

In this run, drop size and fall speed affect how long rain encounters
unsaturated air. The [rain calculation](../../models/exoplasim/README.md#rain-from-drop-sizes-patch-14)
uses the lab's drop spectrum and fall law. For snow, the model takes a
fraction of the local humidity deficit adjusted for cooling, with the
coefficient set to 0.01 and the loss limited by the available snow. The
height at which snow disappears therefore depends on a simpler assumption
than the one used for rain. A test at one gravity, 1.624 m/s², leaves the
sensitivity to gravity unmeasured.

## Testing a different column

First distinguish zero precipitation from a net loss of water at the
surface. If the surface loses more water to the air than it receives,
rain or snow can still reach the ground regularly.

Measure **formation**, **downward flux** and **surface arrival** separately
for rain and snow. A cloud can contain suspended droplets or crystals even
where the downward flux is zero. A positive flux above the ground with zero
arrival identifies precipitation lost in descent in ExoPlaSim. To determine
how much water this costs the surface, include losses during showers that
reach the ground as well.

For a model that moves falling particles with the wind or retains them
between steps, first account for horizontal transport and changes in the
water still aloft. Otherwise the water missing at the ground could simply
be falling elsewhere or arriving later.

## Comparison with the storm model

For comparison with the saved Cloud Model 1 (CM1) storm, let **E** be the
evaporation of falling precipitation, excluding direct snow sublimation,
and **P** the total precipitation at the surface. The fraction E / (E + P)
uses sums over each period. In ExoPlaSim, snow that melts can subsequently
evaporate as rain. In CM1 the Morrison scheme also counts evaporation from
melting snow and graupel, pellets of ice coated with frozen droplets.
The archived totals combine these losses with evaporation of raindrops.

| Sample | E, mm per 24 h | P, mm per 24 h | E + P, mm per 24 h | E / (E + P) |
|---|---:|---:|---:|---:|
| ExoPlaSim, years 157–160 | 1.059 | 3.612 | 4.671 | 22.68% |
| CM1, solar day 3 | 1.934 | 3.241 | 5.174 | 37.37% |
| CM1, solar day 4 | 1.940 | 3.239 | 5.178 | 37.46% |
| CM1, both days | 1.937 | 3.240 | 5.176 | 37.42% |

The storm fraction exceeded the global fraction by **14.74 percentage
points**. The four individual global years ranged from 21.03% to 23.62%.
Including direct snow sublimation in both the loss and the total for
ExoPlaSim would give 26.81%, narrowing the apparent difference by 4.13
percentage points through the definition alone.

CM1 delivered 0.372 mm less water per 24 hours even though E + P was
0.505 mm larger. Writing P as the product of E + P and the fraction left
after evaporation, the larger sum contributed +0.354 mm per 24 hours and
the larger evaporation fraction contributed −0.726. Each term uses the
two-model mean of the other factor. This arithmetic separates the two
contributions to the difference. CM1 can store, transport and recycle
water, so E + P has no unique interpretation as newly formed precipitation.
Neither fraction tracks individual drops through a storm.

Each model solar day in CM1 lasts 29.5 Earth days. Two days of
adjustment preceded the two measurement days. The [original
experiment](open_moon_matched.md) prescribed ascent and sea temperature
and set negative values of gas absorption to zero during measurement.
Numerical corrections added 0.209 mm of water per
24 hours, chiefly as vapour. The amount of that water reaching the sea
remains unknown. Integrating surface water at each step gives 3.240 mm
per 24 hours, compared with 3.238 from the earlier three-hour samples.
Deciding which calculation better represents atmospheric loss requires
independent evidence.

## Reconstruction and checks

The diagnostic replay used four separate archived restarts of the 50 m
mixed-layer climate at full sunlight, 1,236.12 W/m² normal to the rays.
For each year, eight processes recorded 120 means of 143 steps across
2,048 cells and 15 layers. All four weather files and all four successor
restarts matched their originals byte for byte. The largest liquid, solid
or column imbalance was below 1.2 × 10⁻¹³ mm per 24 hours. Across the entire
grid, total surface precipitation and surface snow matched the original
single-precision fields within 10⁻⁷ mm per 24 hours plus two parts per
million of each reference value.

The comparison uses intervals 2–119 of each year, matching the earlier
humidity calculation. Rates use equal time weights and cosine latitude
weights. Counts of whole cell intervals are unweighted. Heights follow
hydrostatic integration of the mean virtual temperature profile, with
interpolation in log pressure to each lower boundary. The level of a
boundary varies with the air column.

The [numerical record](../validation/falling_water.json) identifies the
archived inputs, source files, run times, hashes, annual and quarterly
means, profiles and checks. The research archive
`agents/falling_water_20261217_NFkK2Vhw` contains the protocol, replay,
reduction, analysis and figure scripts alongside the six-column data.
The archived patch and the patch in the repository differ in their
surrounding context and produce identical Fortran source. The reviewed
reader reproduced all four reduced files byte for byte. The CM1 rates were recalculated from
the original cumulative statistics and exact grid area.
