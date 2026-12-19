# Rain, high ice clouds and heat exchange over the Near-side Sea

13 December 2026 · [Numerical record](../validation/open_moon_matched.json) · [Earlier comparison](open_moon_agreement.md) · [Atmospheric studies](gap_series.md#53-storms-under-the-updated-climate)

**The two models now agree much more closely on afternoon rain and upper-air
temperature. They disagree more strongly on the energy exchanged through clouds.**
Under full sunlight, Cloud Model 1 (CM1) produced 3.238 mm of rain per 24 hours
against 3.612 mm in the global climate model ExoPlaSim. Yet the sea absorbed
only 104 W/m² of sunlight in CM1 against 178 W/m² in ExoPlaSim. With clouds
omitted from the radiation calculations the two estimates were within 1 W/m².

The comparison covers one site under imposed atmospheric circulation. An
[arithmetic failure](#negative-gas-absorption) interrupted the original CM1 run
after adjustment. Both measurement days come from a separate continuation
that limited gas absorption to physically admissible nonnegative values.
The wind at 500 m also fell below its target on one night. These are diagnostic
results, with overall agreement still open.

![Quarterly rain shares and the solar and infrared fluxes with and without clouds in the November and full-light climate pairs.](../validation/open_moon_matched.svg)

## What changed between the comparisons

Each CM1 simulation used the circulation and mean water temperature of its own
global climate at the same six sea cells around 9.24° S, 52.01° W. The November
reference is the [lab's 30 November imposed-ascent case](gap_series.md#5-the-coupling-tests-boxes-30-november-2026).
The [previous analysis](open_moon_agreement.md) compared several climates to a
single 8 November storm over 304.574 K water at 92.4% sunlight. In that analysis
10.91% of the rain needed to change quarters to match the historical storm.
Driving CM1 with the updated weather gave **12.20%**.

| Paired measurement | November ExoPlaSim | November CM1 | Full-light ExoPlaSim | Full-light CM1 |
|---|---:|---:|---:|---:|
| Incident solar flux normal to the rays, W/m² | 1158.67 | 1158.67 | 1236.12 | 1236.12 |
| Mean or prescribed sea temperature, K | 304.475 | 304.475 | 293.175 | 293.175 |
| Rain, mm per 24 hours | 1.466 | 1.155 | 3.612 | 3.238 |
| Rain falling at night | 52.40% | 10.10% | 19.17% | 7.35% |
| Evaporation, mm per 24 hours | 3.397 | 2.561 | 2.999 | 2.618 |
| Column water vapour, kg/m² | 331.47 | 318.40 | 84.34 | 90.36 |
| Air at 40 km, K | 266.75 | 258.46 | 236.92 | 236.05 |
| Air at 60 km, K | 243.02 | 234.20 | 205.41 | 206.78 |

The full-light global run used [revised cloud phase and particle sizes](open_moon_columns.md#choice-of-a-working-comparison)
with the original condensate profile, both ice multipliers at one, 400 ppm
carbon dioxide, land reflectance 0.20 and a 50 m ocean mixed layer. Global
surface temperature averaged 284.06 K over years 31–160. CM1 used the **local**
mean sea temperature from years 157–160. The sea varied from 292.36 to 293.92 K
among those six-cell weather intervals. CM1 prescribed a constant temperature,
so the [response of circulating seas](open_moon_cloud_seas.md) remains a
separate question.

The November climate used 93.8% sunlight and years 10–49. Because sunlight,
cloud treatment, sea temperature, circulation and years sampled changed together,
the improvement measures the response to the revised climate as a whole.
[Tests on common atmospheric columns](open_moon_columns.md#effect-on-radiation)
isolate the optical changes under their own conditions.

## Rain timing, amount and upper air

The timing test compares the shares falling in morning, afternoon, evening and
after midnight. Half the sum of absolute share differences gives the smallest
fraction of the day's rain that would need to move between quarters. That fraction
fell from 42.92% to 12.20%, below the 15% limit. **Most of the change came from the
global model**, whose afternoon share rose from 46.93% to 80.39% while CM1's
rose from 89.85% to 92.59%. The wettest tenths of the day were adjacent.

| Full sunlight | CM1 day 3 | CM1 day 4 | CM1 pooled | ExoPlaSim |
|---|---:|---:|---:|---:|
| Rain, mm per 24 hours | 3.247 | 3.230 | 3.238 | 3.612 |
| Share displaced from ExoPlaSim | 12.15% | 12.30% | 12.20% | Reference |
| Air at 40 km, K | 236.08 | 236.01 | 236.05 | 236.92 |
| Air at 60 km, K | 206.85 | 206.72 | 206.78 | 205.41 |

The afternoon rates were 11.99 and 11.59 mm per 24 hours in CM1 and ExoPlaSim.
By late evening the rates fell to 0.65 and 1.54, and after midnight to 0.25
and 1.48 mm per 24 hours. In those two windows CM1 produced 42% and 17% of the
global rate, both below the two-thirds minimum. The relative shortfall in daily
rain narrowed from 21.21% to **10.34%**, just outside the 10% tolerance. In
absolute terms it grew from 0.311 to 0.373 mm per 24 hours.

Rain integrated over model steps averaged 3.240 mm per 24 hours. The accumulated
surface diagnostic gave 3.239. Changing the global reference to years 31–160
lowered the mean from 3.612 to 3.526 and the shortfall to 8.16%. That substitution
tests sampling sensitivity. The four years used to drive CM1 determine the formal
comparison. Tested separately against each of those years, the combined storm
pattern differed by 10.1–13.8% across quarters.

At 40 and 60 km the CM1 temperature differences changed from −8.29 and −8.82 K
to **−0.88 and +1.37 K**, both within the 3 K criterion. Replacing the historical
gas constants in the global height calculation with the lab values gave −1.17
and +0.93 K. During day four the mass-weighted 16–60 km temperature changed by
−0.03 K and column vapour by +0.32 kg/m², within the drift limits of 0.5 K and
5 kg/m². In November the corresponding changes were −0.76 K and −14.13 kg/m².

## High clouds and the surface energy budget

| Mean flux, W/m² | November ExoPlaSim | November CM1 | Full-light ExoPlaSim | Full-light CM1 |
|---|---:|---:|---:|---:|
| Sunlight absorbed by the sea, clear sky | 164.96 | 163.16 | 196.84 | 196.15 |
| Sunlight absorbed by the sea, with clouds | 117.53 | 120.36 | 178.02 | 104.38 |
| Infrared heat escaping to space, clear sky | 225.06 | 212.65 | 229.52 | 215.44 |
| Infrared heat escaping to space, with clouds | 159.98 | 161.69 | 218.80 | 74.65 |
| Net radiation into the sea | 105.47 | 105.83 | 116.41 | 49.16 |
| Net radiation less sensible and latent heat loss | −0.09 | +26.34 | −2.01 | −53.09 |

At full light the models absorbed almost identical fractions of incident sunlight
at the sea under clear skies, 50.37% and 50.45%. Including clouds reduced those
fractions to 46.27% and 26.85%. ExoPlaSim saved clear-sky snapshots and all-sky
interval means. Including all 120 records per year in place of the 118 interior
records changed either global fraction by less than 0.03 percentage points.
The water reflected 5.85% of the sunlight arriving at the surface in ExoPlaSim
and 8.00% in CM1. Most of the difference developed **above the surface**, where
the clouds in CM1 both reflected more sunlight and reduced outgoing infrared
radiation much more strongly.

The sea in CM1 lost 26.47 W/m² as sensible heat and about 75.79 W/m² through
evaporation, more than double the 49.16 W/m² supplied by net radiation.
Maintaining the prescribed temperature therefore requires a local heat supply.
The residual uses 2.5008 MJ/kg for vaporization in CM1 and the recorded turbulent
fluxes in ExoPlaSim. Its sign and size describe this forced column. Determining
the change in global temperature requires the response of the atmosphere and sea.

### Where the condensate differed

At pressures below 26.01% of surface pressure, corresponding to the upper three
ExoPlaSim layers, CM1 contained about **106 g/m² of suspended cloud ice**. The lower boundary averaged
58.84 km in CM1. At the two global level centres near 67 and 85 km the interpolated
CM1 cloud fractions were 63% and 95%, against 24% and 45% in ExoPlaSim.
Over the entire column CM1 diagnosed cloud ice above its occurrence threshold in
96.9% of columns, compared with 36.3% in November.

ExoPlaSim used its original height profile and a cloud water scale of 0.16562.
For the same three layers, multiplying the saved condensate mixing ratios by
layer mass at the site's mean surface pressure gave **0.75 g/m² before any
further weighting by cloud area**. Weighting by the corresponding interval-mean cloud
fractions gave 0.33 g/m². These estimates describe the prescribed profile supplied
to radiation. Products of interval means omit covariance within an interval.
CM1 paths use domain-mean density, humidity and ice content, with mass apportioned
by the fraction of each level's pressure thickness inside the selected layers.
Assigning whole CM1 levels by their centre pressures and using dry density
with the ice mixing ratio gave 106.29 g/m² against 106.12 g/m² with fractional
levels. The comparison excludes falling snow, graupel and rain.

The [high ice study](open_moon_high_ice.md) reconstructed the height profile
from the interval air state, giving 0.65 g/m² with the saved cloud fractions.
Exchanging cloud properties on fixed columns identified a strong interaction
between ice mass and cover. The physically correct ice amount remains uncertain.

## Other tests of the atmospheric response

The apparent agreement in rain less evaporation, 0.620 against 0.613 mm per
24 hours, depends on compensating terms. CM1 gained 0.399 mm per 24 hours
from prescribed transport, ascent, inflow and relaxation, while numerical
corrections to negative water added 0.209 mm per 24 hours, mostly vapour.
The latter is comparable to the transport shortfall. Subtracting it from
the sampled rain as a sensitivity gives 3.030 mm per 24 hours. The fraction
ultimately reaching the ground remains unknown.

| Test at full light | Measured result |
|---|---|
| Water balance and inflow | After including the numerical water source, residuals were 0.056 and 0.042 mm per 24 hours on days three and four, within 0.1. The inflow rates agreed with the independently calculated mass convergence to within 0.1%. |
| Low wind | After midnight at 500 m, CM1 reached 84.2% of the wind target on day three and 85.3% on day four. The 85% minimum applies to each measurement day. The remaining wind checks passed. |
| Evaporation and vapour | CM1 evaporation was 12.69% lower overall and 31.61% lower in the afternoon, exceeding the respective 10% and 20% tolerances. Column vapour was 7.14% higher, exceeding 5%. |
| Low air | Mean temperature and humidity near 300 m were within 0.5 K and 0.5 g/kg. The afternoon temperature difference was −1.78 K there. At 2 m the morning and post-midnight differences exceeded 1 K. |
| Evaporation during descent | The [17 December replay](falling_water.md) separated rain evaporation from snow sublimation. Evaporation divided by evaporation plus surface precipitation was 22.68% in ExoPlaSim and 37.42% in CM1, whose total includes evaporation from melting snow and graupel. |

Mean rain differed by 0.54% between measurement days. Moving 0.22% of the
rain between quarters would reproduce the other day's timing. None of the November rules
called for a fifth day in the updated case. In the [hourly water
budget](open_moon_high_ice.md#water-conservation-on-unequal-layers), CM1 added
very little vapour through numerical corrections during the afternoon ice
maximum. The hourly totals combine all heights. A separate calculation on
saved states located most of the unmet drying demand at 20–60 km.

## Negative gas absorption

After 59 complete 24-hour segments, the original CM1 build stopped during
segment 60 at hour 1438. Two diagnostic replays reproduced the last three-hourly
scalar file byte for byte. In the shortwave radiation calculation at 145.79 km,
gas optical depth was −0.00001049. Combining it with scattering gave a
single-scattering albedo of 1.073 and a square root argument of −0.0958.
Limiting the gas term to zero gave 0.514 and +1.318 respectively for the same
optical inputs. The continuation used that lower limit before combining gas,
cloud and Rayleigh terms. It preserved the cloud inputs and the water correction
already in CM1.

The trial recorded negative gas absorption at some wavelengths in every one of
1,452,032 logged sunlit column calls. The affected levels began at 129.79 km.
The top CM1 layer sampled 110.39–112.05 K, with temperature weights extrapolating
below the lowest tabulated values. The limit avoids negative absorption while the
physical absorption coefficients in that range remain uncertain.

During the seven overlapping morning samples, incoming sunlight at the sea
differed by at most 0.042 W/m² and temperatures at 40 and 60 km by less than
0.00002 K. The overlap covers only early morning. Before the limit was applied,
the sea already absorbed 102.68 and 94.47 W/m² on days one and two, while the
upper three layers contained 118 and 102 g/m² of ice. The large discrepancy
therefore predates the limit. Its effect over a full solar cycle remains unmeasured.

## Experiment and verification

The [numerical record](../validation/open_moon_matched.json) identifies the source
files, run keys, thermal profiles, comparison tests and hashes. Both global runs
used 15 layers and 30-minute steps. Replaying years 157–160 of the phase and
size run with the additional heating and moisture diagnostics enabled reproduced
all 83 original fields and the successor restart in each year. The forcing uses
cosine-of-latitude weights and 472 interior intervals of 71.5 hours. The
[site reader](../../python/climate/crm/gcm_site.py) adjusts the column moisture
supply from the step snapshots to the fitted water budget, here from 1.137 to
0.637 mm per 24 hours. That fitted mean differs slightly from the direct sample
mean of rainfall less evaporation.

Both CM1 cases used Morrison microphysics, a 192 km square with 32 × 32 cells,
the prescribed large-scale ascent and time-varying horizontal forcing and winds.
Both used the lab radiation scheme with the curved-atmosphere twilight option
off. The full-light global model includes that twilight correction. The
[separate particle transport test](open_moon_transport.md) used a different
microphysics scheme at a steady 300 K.

The updated atmosphere required two adjustments before launch. To keep damping
above the first global level over deep convection, its base rose from 115.50 to
116.79 km. The two highest interfaces would have extended the reference sounding
below its 100 K calculation limit. Lowering the lid from 150.00 to 146.79 km
retained the original 109 lower levels. The forcing also determined the low wind
reference height, relaxation heights and raindrop coefficients. Both cases passed
the setup checks with zero overrides.

Four lunar days span 118 model periods of 24 hours under the November convention.
The first two days serve for adjustment. Day means use raw three-hourly rates
and quarter shares use the original 36° moving average. Repeating the timing
test on raw rates gave 12.59%. An independent binary reader checked the two
daily samples and their pooled rain, temperatures and phase shares. For the
earlier lab comparison, all 44 weather inputs were checked and the stored CM1
rainfall recovered. The lab archive under `agents/matched_sea_20261213_ZfZNzPAy`
preserves the protocol, failed segment, trial change, analyses and reduced data.
Of the 945 scalar files, two contained a nonfinite diagnostic of equivalent
potential temperature aloft during adjustment, at hours 1143 and 1179.
Every field used in the calculations was finite in the completed series.
The original and trial runs remain separate on GEEKOM.

Terluna's historical rules come from `session-tools/gap_turned/rules.txt` and
`read_rules.py`, read alongside `climate/crm/box_budget.py` and
`climate/crm/box_analysis.py`. The project context comes from `research/decisions.md`
and the README files in `climate/crm`, `climate/gcm`, `climate/ocean`, `geography`
and `research/studies/climate_targets`. Terluna's design, atlas and
hydrology records remain unchanged.
