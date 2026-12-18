# Five years after warming the deep seas on the Open Moon

18 December 2026 · [Numerical record](../validation/open_moon_deep_trial.json) · [Methane and water vapour](methane_water_vapour.md)

**Warming the deep seas by an average of 1 K shifted heat uptake toward the
surface. The seas as a whole kept gaining heat at nearly the same rate
as in the control.** Both lab runs updated methane and nitrous oxide
absorption as the weather changed. Only one started with warmer water
below 243 m. Over five years its deep layers took up 1.05 W/m² less
heat than in the control, while the water above them took up 1.28 W/m²
more. By the fifth year the global surface was 0.22 K warmer in that
run, with both climates still gaining energy.

## Where the extra heat went

The one-time addition supplied as much heat as the deep water would
gain in 18.6 model years at the [preceding 20-year rate](open_moon_trace_gases.md#what-the-energy-difference-means).
After five years the deep water in the warmer trial was still 0.95 K
warmer than in the control. The difference in heat content below 243 m
amounted to 95.1% of the initial addition. Across all depths the
difference grew from 3.297 to
3.332 gigajoules per square metre of sea because the warmer ocean
gained slightly more heat overall.

| Quantity in years 130–134 | Original ocean | Warmer deep water |
|---|---:|---:|
| Global surface temperature | 295.55 K | 295.63 K |
| Global radiation gain | 2.39 W/m² | 2.70 W/m² |
| Storage from the surface to 243 m | 0.87 W/m² | 2.15 W/m² |
| Storage below 243 m | 5.17 W/m² | 4.12 W/m² |
| Storage in all seas | 6.03 W/m² | 6.26 W/m² |
| Deep temperature at the end of year 134 | 289.51 K | 290.46 K |

The first five rows give five-year means. To express the ocean model’s
native temperatures in kelvin, the table adds 273.15 to their values
in the numerical record.

Heat storage uses water area, which covers 38.40% of the Moon.
Spread across the entire
surface, the seas gained 2.32 W/m² in the control and 2.40 W/m² in
the warmer trial. The differences of 0.08 and 0.30 W/m² from the
global gains include heat storage outside the seas and any model
energy imbalance. Totals use unrounded rates.

![Annual surface temperature and radiation gain over the Moon alongside heat storage in all seas and below 243 m.](../validation/open_moon_deep_trial.svg)

The annual mean surface temperatures differed by less than 0.03 K in
each of the first three years. The gap then grew to 0.14 K and 0.22 K,
calculated before rounding. In year 134 the control averaged 295.56 K
and the warmer trial 295.77 K. Across all five years the mean difference
was 0.08 K. With only one pair of runs, the contribution of weather
variability remains uncertain.

The reduction in deep heat uptake was greatest in the first year,
when the warmer trial gained 3.25 W/m² below 243 m compared with
5.46 W/m² in the control. Over the final three years the corresponding
rates averaged 4.34 and 4.98 W/m². By year 134 the difference had
narrowed to 0.33 W/m².

In the Near-side Sea the initial mean increment below 243 m was 0.391 K.
The temperature difference from the control narrowed to 0.305 K by
year 134. In South Pole–Aitken the corresponding difference fell from
1.186 to 1.148 K. Despite the larger initial addition there, deep
water in that basin still gained 10.38 W/m² of its own surface area
compared with 12.21 W/m² in the control.

## How the gas calculation affected the comparison

For [years 110–129](open_moon_trace_gases.md), recalculating gas
absorption on the original weather reduced the estimated heat gain
from 3.75 to 0.91 W/m². That calculation fixed the temperatures,
humidity, clouds and sunlight absorbed. The five-year control starts
at the warmer end of this period and the weather evolves with the
new absorption. Its **2.39 W/m²** gain is a direct measurement from
that continuation.

| Mean flux over the Moon in W/m² | Years 110–129, original calculation | Years 130–134, control | Years 130–134, warmer trial |
|---|---:|---:|---:|
| Absorbed sunlight | 211.07 | 210.80 | 210.78 |
| Outgoing infrared | 207.32 | 208.40 | 208.08 |
| Infrared retained by methane and nitrous oxide together | 12.60 | 9.38 | 9.34 |
| Net radiation with that increment subtracted | −8.85 | −6.99 | −6.64 |
| Net radiation in the simulated climate | 3.75 | 2.39 | 2.70 |

Between the earlier period and the control, the reduction in heat
retained by the gas pair was 3.21 W/m². The other radiation terms
offset 1.86 W/m² of that change. Subtracting the gas increment from
the net flux leaves each run’s weather in place. The two periods differ
in temperature and humidity. For instance, the mean water vapour
column rose from 160.42 to 175.27 kg/m². These differences include the
climate evolution between the two periods.

To isolate the table error on the new weather, the lab applied the
original table to 4,800 instantaneous columns per run at the actual
gas concentrations, temperatures and cloud transmissions. The old
table retained an extra 3.25 W/m² in the control sample and 3.30 W/m²
in the warmer sample. One column per atmospheric process was recorded
every 143 steps, rotating through the grid. The lab weighted each
recorded point by cell area, then each year equally. The sample
means for local absorption were within 0.04 W/m² of the complete
radiation records.

Relative to the clear-sky calculation in the control, clouds reduced
outgoing infrared by about 17.49 W/m² and the amount of sunlight
absorbed by 33.05 W/m².
Taken together, the two effects cooled the control by an estimated
15.55 W/m² and the warmer trial by 15.36 W/m². The clear-sky diagnostic samples the
last step of each interval while the ordinary fluxes average all 143
steps. The net cooling in each case can coexist with increased infrared
absorption by [water vapour at fixed cloud properties](open_moon_vapour.md).
Separating a humidity feedback from changing cloud cover requires
[experiments that vary them independently](methane_water_vapour.md#test-amplification-in-a-changing-climate).

## What the trials resolve

The [settlement test](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/methods.md#acceptance)
requires 20 consecutive years under unchanged settings. Mean global
radiation gain, mean storage in all seas and mean storage below 243 m
must each be within 1 W/m² of zero on their respective areas. The
absolute trends in global surface temperature and net radiation must
also stay within 0.005 K and 0.02 W/m² per year respectively.

In both runs, even the smallest annual gain in each of the three
budgets exceeded 1 W/m². For a 20-year mean of at most 1 W/m² over
years 130–149, the control would need to **lose** at least 0.68 W/m²
from the ocean as a whole and 0.39 W/m² from the deep layers on average
over the next 15 years. The warmer trial would need corresponding
losses of 0.75 and 0.04 W/m². These limits follow from the measured
storage in the first five years. The [20-year assessment](open_moon_control_window.md)
found that the control continued to gain heat over years 135–149,
averaging 5.22 W/m² in all seas and 4.47 W/m² below 243 m. The warmer
trial ended after year 134.

Because the deep seas kept warming from both initial temperatures,
these trials leave the upper limit of the search for equilibrium open.
Both runs began in an already warm climate with the same methane
inventory. The final temperature and the existence of a threshold for
entering a tropical state remain unresolved.

## Initial conditions

The two lab continuations use the state at the end of coupled year 129
in [Terluna’s water lock study](https://github.com/dgoldman0/Terluna/tree/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock).
The annual mean surface temperature that year was 295.62 K and the seas
gained 9.26 W/m² of water area. In both continuations the atmosphere
exchanges heat, water and momentum with the ocean every 1,800 seconds,
for 17,160 steps per year. Incident sunlight normal to the beam remains
1,236.12 W/m², carbon dioxide 400 parts per million and nitrous oxide
0.10 parts per million in dry air. Methane starts at 22.59732 parts per
million and reaches 22.59910 parts per million after five annual
updates under the original source and uptake law.
Throughout both runs the temperature exceeds the upper limit of the
[biological calculation](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/methods.md).
At this limit emissions stay constant while uptake varies with methane.
If emissions and the uptake coefficient stay at these limits,
the annual methane concentration would first exceed the fitted
upper limit of 22.61 parts per million at the start of year 167.
Continuing beyond year 166 would then require a wider calibration.

The initial atmosphere, land, ice, ocean currents, water volume,
salinity and upper nine water layers match between trials.
South Pole–Aitken retains its salt inventory and the other seas use
the original numerical fresh water treatment. Only the temperatures of
2,018 wet cells in the six layers below 243 m differ. The control starts
from the original ocean. In the warmer trial the mean potential
temperature below 243 m increases from 289.272 K to 290.272 K, weighted
by water volume. The extra heat per unit area of the Moon is
1.266 GJ/m². Each layer then evolves freely.

Adding 1 K uniformly would make the deeper water less dense than the
water above it at 220 interfaces. To preserve the stratification,
the increment at each wet point is proportional to
`tanh(max(T₁₉₈ − T, 0) / 3 K)`, where T₁₉₈ is the temperature at the
centre of the layer immediately above 243 m in the same column.
The common scale factor sets the volume mean. Local increments range
from 0.001 to 1.309 K, averaging 0.391 K in the deep Near-side Sea
and 1.186 K in deep South Pole–Aitken. At each affected interface the
density difference retains at least 56% of its original value, with
both layers evaluated at the same pressure using the ocean model’s
JMD95Z equation of state. This test checks static stability. The
currents can still adjust to the changed pressure gradients.

## Local gas absorption

Both runs replace the [fixed year 29 background](open_moon_trace_gases.md)
with a [local approximation](../../models/exoplasim/README.md#local-methane-and-nitrous-oxide-absorption-in-the-warm-open-moon-trial)
to the extra infrared absorption by methane and nitrous oxide. Each
column uses its own temperature, pressure and humidity at each radiation
step. The cloud transmissions and emission levels come from the same
atmospheric routines as before. The gas increment affects only infrared
radiation. The calibration applies to the warm atmosphere and to
22.59–22.61 parts per million of methane.

Of 320 profiles from years 110–129, 160 supplied the coefficients, 80
served during development and 80 were reserved for assessment. On the
reserved profiles with clouds reconstructed, the original table
overestimated the reduction in infrared loss by 2.769 W/m² on average.
For the local fit the corresponding bias was 0.001 W/m² and the root
mean square error was 0.019 W/m². On 32 profiles outside the fit,
the largest absolute error at any interface in either direction under
clear or cloudy skies was 0.074 W/m² rounded upward. These comparisons
use spectral absorption with the same source levels and cloud treatment.
The accuracy of the underlying spectroscopy and cloud physics remains
a separate question.

On new weather the lab recalculated the boundary fluxes directly
from the spectra at the emitting temperatures of 30 recorded columns.
For each run and year the lab drew two columns by area and selected
one of the remaining columns in which the most absorption paths
reached a limit on their fitted scores. For the 20 sampled columns
the root mean square error in the infrared increment at the top was 0.030 W/m². For the
ten selected extremes it was 0.055 W/m², with a largest absolute
error of 0.161 W/m². Fewer than 0.8% of paths in any year reached a
limit on the fitted scores. These spot checks measure errors
on individual columns. They leave the uncertainty in global climate
response open.

## Verification and records

The lab recovered the year 129 energy, water and methane budgets from
the archived output before branching. The only file that differed between
the two initial states was the ocean restart containing the modified
temperatures. At each year boundary the sea surface temperatures in
the atmospheric and ocean restarts matched exactly. The annual checks
also covered ocean temperature, salinity and continuity between years.
Heat storage summed over all layers agreed with the independently
recorded surface input to within 0.00004 W/m² in
each annual mean. The largest relative salt inventory error was below
6 × 10⁻¹¹.

The numerical checks covered 13,200 intervals of rain and snow in
the ten simulated years. A separate reduction of atmospheric output
recovered annual surface temperature, vapour and net radiation. A
[Python implementation](../worldlab/trace_paths.py) reproduced the
binary fit and the compiled routine’s flux increments at all 16
interfaces of the 9,600 recorded columns to within 4 × 10⁻¹⁴ W/m².

The private study directory on each research drive is
`agents/open_moon_deep_20261218_g4KFG4J0`. The laptop archive includes
the replay instructions, calibration spectra, annual means, layer
inventories, sampled weather, input and output digests, logs and
restart files. The complete atmospheric and ocean output remains on
GEEKOM. The paired five-year integrations took 42 minutes of elapsed
machine time, including waits for other work. The spectral calibration
stage took a further nine minutes before the integrations.
