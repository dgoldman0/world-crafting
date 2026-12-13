# Rain timing and upper-air temperature after the cloud revisions

13 December 2026 · [Numerical record](../validation/open_moon_agreement.json) · [Cloud comparison](open_moon_columns.md) · [Atmospheric research plan](gap_series.md#52-rain-and-upper-air-at-the-original-sites)

At the Near-side Sea, revising cloud phase and particle sizes in the global model
ExoPlaSim moved rain toward the afternoon. Over years 31–160 at full light, the fraction
falling at night declined from **31.1% to 18.6%**. The earlier Cloud Model 1 (CM1) storm
simulation produced **8.5%** of its rain at night. Against that fixed reference,
the revised global model met the original 15% tolerance for the distribution of rain
across quarters of the day in all thirteen decades. The reference storm ran
over warmer water and missed its overnight wind target while its water vapour was
still declining. In the [subsequent storm driven by the revised climate](open_moon_matched.md),
12.20% of the rain differed in timing by the same measure. Surface radiation
diverged even as the upper-air temperatures moved closer together.

## What changed in the rain

The November comparison used six sea cells around 9.24° S, 52.01° W, with sunlight
scaled to 0.924 of full light. Over years 10–49, the global model produced 1.414 mm
of rain per 24 hours and a mean sea surface temperature of 304.57 K. CM1, driven by
the atmospheric circulation from that climate, produced 1.061 mm per 24 hours on
lunar days three and four. The three long full-light runs used the same six sea cells and
a 50 m ocean slab. They began from a common restart at the end of year ten, with
both ice multipliers at one.

The original timing test divides the model day at sunrise, noon, sunset and midnight.
Each quarter's mean rain rate divided by the sum of the four rates gives its share of
the rain. Half the sum of absolute differences in those shares measures how much rain
would have to move between quarters to match CM1. The original tolerance was 15%.

| Climate and cloud treatment | Morning | Afternoon | Evening | After midnight | Share in a different quarter from CM1 |
|---|---:|---:|---:|---:|---:|
| Historical CM1 | 0.05% | 91.41% | 5.52% | 3.02% | Reference |
| Historical global model | 0.75% | 49.17% | 30.28% | 19.81% | 42.24% |
| Full light, original clouds | 0.69% | 68.22% | 13.99% | 17.10% | 23.19% |
| Full light, revised phase and sizes | 0.94% | 80.50% | 8.44% | 10.12% | 10.91% |
| Full light, also predicting cloud water from ascent | 0.58% | 77.71% | 9.26% | 12.45% | 13.71% |

The change from 42.24% to 23.19% spans different atmospheric configurations and
sunlight. The change from 23.19% to 10.91% compares full-light runs differing in cloud
phase and particle sizes, including the subsequent cooling and circulation response.
The [paired radiation test](open_moon_columns.md#effect-on-radiation) isolates a different
effect. With cloud fraction supplied by CM1 on the same atmospheric columns, those
revisions reduced the mean absolute difference in the net radiative effect of clouds
at the top of the atmosphere from 24.49 to 10.84 W/m².

![Five-year means of local sea temperature and rain timing relative to the fixed historical storm pattern.](../validation/open_moon_agreement.svg)

Across the thirteen successive ten-year blocks, the timing difference ranged from
20.9% to 25.7% with the original clouds and from 9.7% to 12.0% with revised phase
and sizes. Adding the ascent estimate placed ten blocks within 15%. Consecutive
blocks measure persistence along a single weather history for each treatment.
Using each of CM1's lunar days three, four and five separately as the reference
gave differences of 10.8–12.3% for the full 130 years with revised phase and sizes.

### Rainfall amounts and regional differences

Revising phase and sizes increased the afternoon rain rate over the sea from 9.09 to
11.36 mm per 24 hours. Late evening rain declined from 1.95 to 1.54 mm per 24 hours,
while the rate after midnight fell from 2.28 to 1.43 mm per 24 hours. Even that lower
rate exceeded the historical global model's 1.12 mm per 24 hours after midnight.

The original test also required CM1 to produce at least two thirds of the global
rate in each of these two nighttime periods when the global rate reached 0.5 mm per
24 hours. Historical CM1 produced just 0.31 mm per 24 hours in late evening and 0.13
after midnight. Peak timing agreed more closely. In ten equal intervals from midnight,
the three full-light runs peaked in the first interval after noon. Both historical
models peaked in the next interval, within the one-interval tolerance.

The stronger afternoon rain raised the whole-day mean even as nights grew drier.
The table compares site means in millimetres per 24 hours.

| Site | Full light, original clouds | Revised phase and sizes | Also revising cloud water |
|---|---:|---:|---:|
| Near-side Sea | 3.331 | 3.526 | 3.572 |
| Land near the equator | 4.604 | 4.233 | 4.402 |
| Southeastern dry region | 0.353 | 0.252 | 0.266 |

The ocean treatment also affected timing. In the [second year from the warmer deep start](open_moon_cloud_seas.md)
with revised phase and sizes, currents raised the nighttime share from 13.2% in isolated
columns to 22.0% as mean rain fell from 4.299 to 2.701 mm per 24 hours. The difference
from the historical CM1 pattern rose from 4.75% to 16.38%. With the ascent estimate,
the corresponding change was from 2.61% to 11.94%. These two-year pairs describe
initial adjustment while the deep ocean absorbed heat.

## Upper air at comparable sea temperatures

In the original comparison, CM1 ran 7.75 K colder than ExoPlaSim at 40 km and 9.05 K
colder at 60 km. In the full-light runs, revising phase and sizes alone cooled the
global model's air at those heights by 8.11 and 8.87 K at this site. Subtracting these changes
from the November differences would mix climates whose sea temperatures differ by
more than 11 K. Even the two full-light runs sampled separate temperature ranges
in years 31–160. The sea averaged 295.04–297.82 K across individual intervals with
the original clouds and 292.12–294.09 K with revised phase and sizes.

| Near-side Sea experiment | Sea surface, K | Air at 40 km, K | Air at 60 km, K |
|---|---:|---:|---:|
| Historical global model | 304.57 | 266.97 | 243.33 |
| Historical CM1 under that forcing | 304.57 fixed | 259.22 | 234.27 |
| Full light, original clouds | 296.43 | 245.06 | 214.30 |
| Full light, revised phase and sizes | 293.13 | 236.95 | 205.43 |
| Full light, also revising cloud water | 294.50 | 240.06 | 208.65 |

A second comparison uses the [CM1 transport experiment](open_moon_transport.md#energy-water-and-equilibrium)
over a fixed 300 K sea. Among the dates in years 11–160 when **all three** full-light
slab runs averaged 299–301 K at the site, 157 intervals qualified. All fell during
adjustment in years 11–13. The temperature and vapour means weight
each 71.5-hour interval equally. The sample includes 40 intervals in the morning,
36 in the afternoon, 42 in the evening and 39 after midnight.

| Sample near 300 K | Sea surface, K | Air at 40 km, K | Air at 60 km, K | Column vapour, kg/m² |
|---|---:|---:|---:|---:|
| ExoPlaSim, original clouds | 300.58 | 253.38 | 224.18 | 181.7 |
| ExoPlaSim, revised phase and sizes | 299.96 | 251.38 | 221.52 | 164.7 |
| ExoPlaSim, also revising cloud water | 299.70 | 251.60 | 221.84 | 163.6 |
| CM1, joint transport and mixing, days 770–830 | 300.00 | 251.44 | 222.79 | 246.4 |

The revised global model and CM1 were within 0.06 K at 40 km and 1.27 K at 60 km.
Even the original clouds gave differences below 3 K on this sample. Giving each
quarter equal weight changed the revised temperatures by less than 0.03 K, while
using the lab's gas constants in the height calculation changed them by up to 0.44 K.
The revised global model had about a third less water vapour yet produced 2.19 mm
of rain per 24 hours over the selected intervals. CM1 averaged 1.06 mm per 24 hours
over its full 60-day sample. CM1 received steady sunlight and lacked the site's
imposed circulation, so these differences include the effects of atmospheric forcing
and sampling.

At these same dates the nighttime share was **40.8% with the original clouds and 41.5%
with revised phase and sizes**. The large shift toward afternoon rain in the long means
developed as the climates adjusted. Selecting intervals by sea temperature also selects
weather and stage of adjustment, leaving the separate effects of cooling and circulation
unresolved. Widening the temperature selection to 298.5–301.5 K gave 43.3% and
40.1% respectively, still far above the long-run nighttime fractions.

### What the CM1 repair changed

The November sea box used Morrison microphysics and fixed the water at 304.574 K.
The later transport test used the two-moment scheme of the National Severe Storms
Laboratory (NSSL). From the same day-410 restart in NSSL, moving particle mass and
number together during transport and mixing reduced excess microphysical heating
from 12.019 to 0.288 W/m² over the next 60 days.
Rain integrated over model steps rose from 0.719 to 0.862 mm per 24 hours, while air
at 40 and 60 km cooled by 1.13 and 2.11 K relative to the control. The repaired run
qualified for the equilibrium sample much later, over days 770–830. Its increase in
rain during the first 60 days applies to NSSL in this experiment.

## Weather for the subsequent storm test

A direct comparison needs the storm model driven by the updated global climate over
the same sea cells through day and night. The [lab's forcing calculation](../../python/climate/crm/gcm_site.py)
uses four additional fields. The 458 archived full-light year files checked here omit
total diabatic heating, heating by large-scale precipitation and convection, and the
moisture tendency from the physics (codes 21, 27, 28 and 40). Replaying the final four
years from saved restarts supplied the missing fields and reproduced the original
weather. The [subsequent test](open_moon_matched.md#experiment-and-verification)
prescribed the new site mean of 293.175 K and retained Morrison microphysics.
After a numerical stop in the upper atmosphere, the continuation used a zero lower
limit on shortwave gas absorption.

## Sources and checks

The [numerical record](../validation/open_moon_agreement.json) identifies the runs, site
coordinates, source hashes, temperature selections and archived calculations.
Terluna's decision log in `research/decisions.md` and global climate record in
`climate/gcm/README.md` give the historical context. The November reference follows
the storm study in `climate/crm/README.md` under “The boxes on
the turned years” and the rules and forcing audit in `session-tools/gap_turned`.
Recalculation from the forty original global years and 472 storm diagnostics recovered
the quarter shares and mean rain, with temperatures at both heights within 0.00001 K
of the recorded values. The [30 November lab case](gap_series.md#5-the-coupling-tests-boxes-30-november-2026)
used the same six sea cells with different weather. The narrower sample in that
section describes a single global grid point over years 45–49.

The new extraction matched hashes for each weather file and its annual reduction.
The analysis weighted the six cells of each site by cosine of latitude, reconstructed
local solar time from the Sun angle, and used the 118 interior 71.5-hour records per
year with [interval humidity](../../python/climate/gcm/year_files.py). Using all 120
records for rain changed the timing difference by under 0.02 percentage points for
the original and revised phase-and-size runs. CM1's historical quarter rates use the
original 36° smoothing of three-hourly values. Heights follow the original hydrostatic
calculation above the local surface. The file `proof.json` in the research
archive records the weather and reduction checksums by model year. Independent
weather observations remain necessary for the [proposed Earth comparison](gap_series.md#proposed-earth-test).
