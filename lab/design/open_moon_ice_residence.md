# Vapour conservation and high ice over the Near-side Sea

13 December 2026 · [Numerical record](../validation/open_moon_ice_residence.json) · [High ice and radiation](open_moon_high_ice.md) · [Atmospheric studies](gap_series.md#55-vapour-conservation-and-high-ice-turnover)

**The clearest discrepancy concerns the ice that persists near 85 km.**
At that height, the prescribed vapour supply and estimated growth and
loss rates accounted for only 8.18 of the 35.55 g/m² of suspended ice in
Cloud Model 1 (CM1) on the fourth lunar day. Using the previous day's
reconstructed deposition and vertical transport gave 38.76 g/m². The
global model ExoPlaSim assigned its radiation calculation just 0.18 g/m²
there.

Giving ExoPlaSim the estimated ice in two layers and the previous day's
cloud cover reduced its excess infrared escape by **94%** and its excess
sunlight absorbed at the sea by **75%**. Those reductions depend on
information from the same storm. With the prescribed vapour supply, storm
estimates of growth efficiency and loss time, and ExoPlaSim's own cloud
cover, the reductions were **32% and 37%**. The comparison favours more persistent
high ice at this site, while the amount to assign in a new climate remains
uncertain.

The [original experiment](open_moon_matched.md#experiment-and-verification)
used six cells around 9.24° S, 52.01° W under full sunlight of 1,236.12 W/m²
normal to the rays. The prescribed circulation and 293.175 K sea in CM1
came from years 157–160 of the global run with a 50 m mixed layer. Both
ice factors remained at one. The two measurement days followed two days
of adjustment and used the same [limit on gas absorption](open_moon_matched.md#negative-gas-absorption).
All calculations below use saved weather. They required **zero additional
hours of climate or storm simulation**.

## Where the water correction acts

When a layer runs out of vapour, CM1 sets its negative mixing ratio to
zero and takes compensating water from the rest of the column. The
[original calculation](../../notes/cm1.md#water-conservation-on-unequal-layers)
omits layer thickness in the compensation. A given change in vapour density adds
more water to a thick layer aloft than the same decrease removes from a
thin layer near the sea.

The 59 fields saved every 24 Earth hours span 60,416 columns. Subtracting the logged step
duration times the saved microphysical vapour tendency from the final
mixing ratio recovers an estimate of vapour just before the correction.
The reconstructed numerical gain at the model's storage precision averaged
0.2050 mm per 24 Earth hours. The corresponding 59 hourly records averaged
0.2058, with a correlation of 0.9993 and a mean absolute difference of
0.0060 mm per 24 hours. All 1,416 hourly records averaged 0.2082 mm per
24 hours. The [earlier 78-second test](open_moon_high_ice.md#water-conservation-on-unequal-layers)
applied only the prescribed vapour tendency and gave 0.2248 mm per 24 hours.

Setting negative values to zero added 0.2410 mm per 24 hours in the
reconstruction, 97.7% of it between 20 and 60 km. The alternatives differ
in how they account for that amount. The table gives the double-precision
estimates in mm per 24 Earth hours, with removals expressed as positive
amounts.

| Treatment | Removed across column | Removed below 20 km | Unmet drying recorded | Gain over original request | Unexplained gain |
|---|---:|---:|---:|---:|---:|
| Original rescaling | 0.0359 | 0.0344 | 0 | 0.2051 | 0.2051 |
| Weight by layer thickness | 0.2410 | 0.2312 | 0 | 0 | 0 |
| Limit local drying, then weight the remainder | <0.000001 | <0.000001 | 0.2410 | 0.2410 | 0 |

Thickness weighting preserves the original column demand by taking **95.9%**
of the compensation below 20 km. For a storm driven by prescribed local
tendencies, the preferred diagnostic treatment is to limit drying where
vapour runs out, record the unmet demand and use thickness weighting for
any residual numerical error. In each cell the rejected amount is the
smaller of the deficit and the imposed drying. It amounts to **3.94%** of
the requested 6.1223 mm of drying per 24 hours, summed over drying cells.
This choice changes the forcing budget. If the original total export is
required, the circulation calculation must identify where to take that
water.

Above 58.79 km both alternatives set the same negative inputs to zero.
Of the 8.197 g/m² per 24 hours restored there, nearly all was below
74.79 km. **None of the sampled cells between 74.79 and 98.79 km had
negative vapour.** Switching between the two treatments changed the amount
of compensating vapour removed above 58.79 km by 0.018 g/m² per 24 hours.
At fixed temperature and particle populations the mean absolute change in
deposition on suspended ice was just 0.00025 g/m² per 24 hours, against
70.96 g/m² per 24 hours of growth. The two treatments share the local
correction. Either could alter later convection and the lofting of ice
through changes to humidity below.

## How long suspended ice persists

The **turnover time** is the mean mass of suspended crystals divided by
their mean loss rate. Crystals leave this inventory by sublimating,
becoming snow, being collected by snow or falling below the layer. As falling crystals cross an
internal boundary they redistribute water, so the settling term for the
full region counts only crystals falling through its base. Air transport is estimated
separately. These rates describe how quickly the stock is replaced. The
saved fields cannot track individual crystals.

| Height range | Mean ice, g/m² | Loss, g/m² per 24 h | Turnover, Earth hours | Day three and day four separately, Earth hours |
|---|---:|---:|---:|---:|
| 58.79–74.79 km | 66.00 | 66.04 | 24.0 | 23.2 and 24.8 |
| 74.79–98.79 km | 39.41 | 15.02 | 63.0 | 62.1 and 63.9 |
| Above 58.79 km, including the highest layer | 106.29 | 72.99 | 34.9 | 34.1 and 35.8 |

Across the full region, losses in g/m² per 24 hours comprised 19.26 through
sublimation, 11.19 through conversion to snow, 17.62 through collection by
snow and 24.92 through settling. Mixing supplied 1.00 and mean vertical
motion removed about 0.19 in the same units. With deposition of 70.96 and
storage rising by 0.05, the estimated inputs fell short by 1.28 g/m² per
24 hours, about 2% of the losses.

In CM1 the mass of high ice took **102 and 99 Earth hours** to fall to half its
afternoon peak on successive days. These are first crossings in three-hourly
samples above the pressure boundary at 26.01% of surface pressure. Near
85 km the corresponding declines took 177 and 168 hours. Continued growth
and transport help explain why the cloud outlasts its turnover time. In the
afternoon, vertical mixing supplied 16.09 g/m² per 24 hours near 85 km,
comparable to the 14.90 deposited there. Even in the evening, when the
prescribed circulation removed 0.44 g/m² of vapour per 24 hours, deposition
averaged 16.14 and sublimation 14.58 in the same units. Growth and loss
occurred in different cells at the same time in all 15 evening fields.
A net vapour tendency misses much of that exchange.

## Estimating the next day's ice and radiation

The first estimate uses day three to determine the loss time and the ratio
of deposition on suspended crystals to positive local vapour uptake.
That ratio was 0.613 near 67 km and 0.879 near 85 km. In each band the
calculation sums the signed prescribed vapour input using day three's
mean air density, takes the positive part and multiplies by this ratio.
Earlier inputs contribute with exponentially decreasing weight. After one
loss time an input retains 37% of its initial weight. The integral uses the repeating solar
cycle of 708.73 Earth hours. The choice of loss times and fractions used
water and ice data alone.

Adding vertical transport from day three tests the effect of settling
from above, vertical mixing and mean ascent. Replacing the vapour estimate
of growth with reconstructed day-three deposition then tests the effect of
local exchange. The table compares the results with the 30 fields saved on
day four. The chart uses the same samples.

| Source for suspended ice | Near 67 km, g/m² | Near 85 km, g/m² |
|---|---:|---:|
| Reconstructed global radiation input | 0.42 | 0.18 |
| Prescribed vapour supply | 54.72 | 8.18 |
| Prescribed supply plus earlier transport | 58.95 | 21.00 |
| Earlier deposition and transport | 63.37 | 38.76 |
| CM1 on day four, by pressure | 66.14 | 35.55 |
| CM1 on day four, by height | 64.21 | 37.55 |

![Near 67 km both estimates reproduce much of the daytime peak. Near 85 km the estimate using earlier growth and transport recovers much of the afternoon peak and night-time ice that the prescribed supply misses.](../validation/open_moon_ice_residence.svg)

The global radiation calculation changed just the two layers in the table.
Air, sea temperature, surface reflectivity, lower clouds and the highest
cloud layer retained their global values. CM1 used its own treatment of
sea reflectivity. ExoPlaSim recalculated particle size from the cloud
properties throughout. For each layer and local time, dividing the
estimated mass by the mean cloudy fraction gave a common mass per cloudy
area, preserving the estimated total. The storm fractions interpolated
from day three averaged 90% and 99.7% near 67 and 85 km, compared with
23% and 45% in the global sample.

| Day four, matched local times | Sunlight absorbed by sea, W/m² | Infrared escaping to space, W/m² | Solar difference removed | Infrared difference removed |
|---|---:|---:|---:|---:|
| Reconstructed ExoPlaSim | 176.31 | 216.53 | 0% | 0% |
| Prescribed supply, global cover | 148.02 | 170.94 | 37% | 32% |
| Prescribed supply, earlier storm cover | 128.62 | 142.53 | 62% | 52% |
| Add earlier transport at that cover | 124.68 | 131.52 | 68% | 60% |
| Earlier deposition, transport and cover | 119.31 | 83.23 | 75% | 94% |
| CM1 reference | 99.85 | 74.46 | — | — |

With storm cover and the prescribed supply, excess infrared escape was
68.06 W/m². Substituting the estimate from earlier growth and transport
**only near 85 km** reduced that excess to 13.72 W/m². Changing only the
layer near 67 km left 52.06 W/m². Cover matters too. With the earlier
deposition and transport but global cover, 140.24 W/m² still escaped.

Using day four to estimate day three removed 82% of the solar difference
and 95% of the infrared difference with storm growth, transport and cover.
Using prescribed supply and global cover removed 41% and 35%. These are
comparisons between consecutive days of one storm with common forcing.
The percentages use the corresponding day's matched sample. The
[original flux comparison](open_moon_matched.md) averaged a different
set of hours over both days.

## Implications for the lab

The comparison favours more persistent, more extensive ice in the global
radiation calculation at this site, with particular attention to transport
and simultaneous growth and loss near 85 km. A physical treatment would
predict suspended ice and its area as the storm evolves. A fixed ice
multiplier has no mechanism for the observed transfer between layers.

The estimate using earlier growth, transport and cover left excesses of 19.45 W/m²
in sunlight and 8.76 W/m² in infrared on day four. In those fixed global
columns, net radiation into the sea fell from 115.73 to 62.50 W/m² while
net radiation into the whole column at the top increased from 65.47 to
132.83 W/m². Here the upper clouds shaded the sea while slowing infrared loss to
space. The sign of a global equilibrium temperature change remains open.

The local comparison can pause here. A global cloud scheme still needs
an independent test of its predicted ice mass and cover with a consistent
water budget.

## Reconstruction and checks

- CM1's saved vapour and potential temperature tendencies span the numerical
  correction and microphysics. The reconstruction uses the last applied
  step in each of 59 segment logs, from 50.26 to 64.80 seconds, with dry
  air density inferred at constant volume. The accumulated times agree
  with the segment lengths within 0.008 seconds. Both alternatives closed
  their respective budgets within 10⁻⁹ mm per 24 hours in double precision.
- The growth and loss estimates use the Morrison scheme's cold particle
  distributions at the end of the step, reconstructed input gas and
  temperature, and a 125 µm conversion threshold. They omit new crystal
  nucleation. Allocating the measured vapour changes among particle types
  by their calculated uptake rates gave 72.60 g/m² per 24 hours of growth
  on suspended ice, compared with 70.96 from the rate expressions.
- The 472 three-hourly profiles supply ice mass and settling at the lowest
  level centre of each band as an approximation to flux through its base.
  Resolved, subgrid and diffusive vertical fluxes reproduced the archived
  mixing tendencies within 6 × 10⁻¹⁵ kg/kg/s. The mean ascent estimate uses
  the prescribed wind and centred mixing ratios at layer faces. Moving
  the lower boundary up 2 km gave 37.4 hours of turnover. Using final gas
  gave 36.4 hours and including outward air transport gave 33.5 hours.
  Sampling every 48 hours at the two possible offsets gave 34.9 and 35.1 hours.
- The pressure layers span 7.66–16.16% and 16.16–26.01% of surface
  pressure. Comparing on the native height grid shifts about 2 g/m²
  between them. Doubling the integration samples from 2,880 to 5,760
  changed the estimated mass by at most 0.029 g/m². Integrating each
  linear segment of the three source histories analytically reproduced
  the estimates within 0.014 g/m² on both days. With prescribed supply
  plus transport, the calculation set negative estimates near 85 km to
  zero at 24% of day-four phases. Both the prescribed supply alone and
  the earlier deposition with transport gave positive mass throughout.
- Each time sample uses 1,024 weighted global columns within 18.16° of
  the local solar angle. Repeating the baseline and prescribed supply
  comparisons with 256 columns within 6° changed each mean flux by less
  than 0.44 W/m². The [previous study](open_moon_high_ice.md#sampling-and-verification)
  describes how overlapping ice clouds determine area. The [numerical
  record](../validation/open_moon_ice_residence.json) identifies the
  inputs, controls and scripts in the lab archive
  `agents/ice_residence_20261213_bK9EyV8l`.
