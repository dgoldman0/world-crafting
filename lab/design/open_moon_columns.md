# Cloud water and the climate of the Open Moon under full light

12 December 2026 · [Joint particle transport](open_moon_transport.md) · [Global reference run](settled_climate.md) · [Numerical record](../validation/open_moon_columns.json)

Under full light with a 50 m ocean mixed layer, global surface temperature over 130 years
averaged **284.06 K** with revised cloud phase and particle sizes and **285.86 K** with the
new cloud water prediction added, compared with **288.59 K** in the corresponding
[original run](settled_climate.md). Both revised runs passed the
[original trend test](#the-original-test-and-the-following-century) while retaining small
residual energy gains at the top of the atmosphere. Their annual global means varied little,
whereas [local changes](#temperatures-across-the-surface-and-through-a-lunar-day) over a
lunar day depended strongly on the underlying land or water.

Starting from year 60 of the phase and particle size calculation, the
[later sea comparison](open_moon_seas.md) resolves basin currents together with the salinity
of South Pole–Aitken. Because deeper water absorbed heat as the surface cooled during the
first two years, that experiment measures the initial response and leaves the equilibrium
temperature with currents open.

Using the phase and size run to drive a [storm over the Near-side Sea](open_moon_matched.md)
at 293.175 K gave closer agreement on the timing of rainfall and air temperatures
at 40 and 60 km. CM1 produced much more high-altitude ice than ExoPlaSim
assigned to its upper layers, and the sea absorbed 74 W/m² less sunlight in
CM1. In the [test on the cooler sea](open_moon_high_ice.md), the alternative
profile based on rising air assigned the upper three layers 0.36 g/m² at the
saved cloud fractions, against 0.65 g/m² from the reconstructed height law
and about 106 g/m² of suspended ice in CM1. Both estimates for ExoPlaSim
leave the amount of ice retained after condensation uncertain.

## Condensate at each level

In the 300 K marine atmosphere adjusted with joint particle transport, the cloud water
supplied to radiation averaged 62.31 g/m² over days 770–830, whereas ExoPlaSim's original
height profile assigned 25.46 g/m² with cloud fraction interpolated from Cloud Model 1 (CM1).
Estimating vapor loss as cloudy air rises through each layer raised the column prediction to
44.14 g/m², improving the vertical distribution most in two regions. In the lower atmosphere
where pressure exceeds 70% of surface pressure, the new estimate recovered most of the
missing condensate; higher up, below 250.16 K, it rose from 11.43 to 22.75 g/m² against
34.39 g/m² in CM1.

### Predicted source and fitted retention

Using layer temperature \(T\), specific humidity \(q\), cloud fraction \(c\), central
pressure \(p\) and pressure thickness \(\Delta p\), the
[calculation](../worldlab/cloud_water.py) estimates in-cloud condensate for radiation. Under
the [earlier mixed-phase law](open_moon_trials.md), the frozen fraction \(f\) is one below
250.16 K, zero above 273.16 K, and \(1-[(T-250.16)/23]^2\) between those limits. That
fraction weights two saturation vapor pressures computed with constant latent heats of 2.500
and 2.834 MJ/kg, where for either latent heat \(L_i\) the vapor pressure is
\(611.2\exp[(L_i/R_v)(1/273.16-1/T)]\) Pa. Capping the mixture \(e_s\) at half the layer
pressure and defining \(\epsilon=R_d/R_v\), \(q_s=\epsilon e_s/[p-(1-\epsilon)e_s]\) and
\(L=(2.500+0.334f)\) MJ/kg, the dilute saturated ascent approximation yields

\[
 A=\frac{d\ln T}{d\ln p}\simeq
 \frac{R_d+Lq_s/T}{c_p+L^2q_s/(R_v T^2)},\qquad
 S=q_s\max\left(0,\frac{L A}{R_vT}-1\right)
       \frac{\Delta p}{p}\min(1,q/q_s).
\]

Evaluated with \(R_d=288.37672092\), \(R_v=461.5\) and \(c_p=1004\) J/(kg K) and with \(L\)
in J/kg, \(S\) approximates the pressure derivative of saturation humidity using a local,
phase-weighted latent heat while omitting the derivative of the phase weights. The humidity
factor reduces the source in unsaturated grid boxes, and a fitted fraction \(r(T,c)\)
represents the combined effects of entrainment, export and precipitation on condensate
remaining in the layer. The cloudy fraction then contains \(rS\) kg/kg, giving a grid mean
path of \(1000 c r S \Delta p/g\) g/m² as a local diagnosis lacking any separate prognostic
budget for falling particles or imported water.

### Calibration and evaluation

For each paired column, CM1's liquid, cloud ice and optically adjusted snow paths were
distributed across 15 pressure layers in proportion to pressure overlap. Within each coarse
layer, the union of cloudy samples along each spectral ray defined a second measure of
cover—the fraction of rays encountering condensate—with both path and ray coverage averaged
across the solar and infrared streams. Calibration profiles of temperature, vapor and cloud
fraction came from the solar profiles interpolated in log pressure, while the two radiation
calculations each used their respective profiles.

The calibration sample comprises 30,720 columns from twelve alternating ten-day intervals,
running from days 410–420 through days 630–640 of the joint-advection-and-mixing CM1 run. In
layers with positive interpolated cover, the fit accumulated the measured grid mean path and
the potential path \(1000 S \Delta p/g\) weighted by the cloudy ray fraction. Assigning each
observation to the nearest bin in temperature and interpolated cover, smoothing the two sums
separately with Gaussian widths of 5 K and 0.14 in cover, and forming their ratio capped at
one produced the [table](../validation/open_moon_cloud_column.dat), whose fractions span
0.00022 to 0.378. Because the 112,410 layers with positive interpolated cover spanned
172.03–292.06 K, values outside that range rely on smoothing and, beyond the edges, on
constant extrapolation.

Because a ray can cross cloud in a layer whose interpolated midpoint cover is zero, the
diagnostic isolating measured cloudy area uses `extend_clear=True` to evaluate the
conditional amount at the zero-cover bin in those layers. Ordinary predictions assign them
zero path.

Smoothing widths, humidity weighting and both definitions of cloudy area were compared over
days 710–770. Including interpolated cover in the denominator as well lowered the sum of
absolute mean profile errors from 18.08 to 10.26 g/m² at the selected widths, yet more than
doubled the layer error with CM1 ray coverage supplied, from 44.19 to 98.81 g/m². Retaining
the ray-weighted fit therefore separated the estimate of in-cloud water from errors in cloud
occurrence. The 5 K smoothing width matches the bin spacing, the humidity factor vanishes in
dry air, and both radiation errors and any desired global temperature stayed outside the
numerical fit.

Days 770–830 supplied 15,360 paired columns for evaluation and days 830–840 another 2,560,
reserved for testing the water estimate while also appearing in the
[previous particle study](open_moon_transport.md), whose frozen mass and inverse-radius
moments came from 7,680 calibration profiles. Consecutive blocks sample the same weather
sequence, with CM1 supplying a numerical reference for this test.

| Water path, days 770–830, g/m² | CM1 | Original | Ascent estimate |
|---|---:|---:|---:|
| Whole column | 62.31 | 25.46 | 44.14 |
| Pressure above 70% of surface pressure | 12.01 | 1.14 | 10.39 |
| Temperatures below 250.16 K | 34.39 | 11.43 | 22.75 |
| Temperatures at least 273.16 K | 14.28 | 1.39 | 12.72 |
| Sum of absolute biases across 15 layers | — | 40.28 | 19.80 |
| Mean absolute whole-column error | — | 46.54 | 37.05 |
| Mean of the sum of absolute layer errors | — | 53.84 | 46.48 |

Although the pressure and temperature selections overlap, the sum of absolute layer biases
decreased in each of the six ten-day blocks. Substituting the measured cloudy fraction of
rays for interpolated cover in the area integral raised the ascent prediction to 54.86 g/m²,
isolating the effect of area weighting while retaining interpolated cover in the diagnosis
of in-cloud amount.

### Effect on radiation

In the [column calculation](open_moon_transport.md#radiation-on-the-same-columns), each
cloud effect is the difference between cloudy and clear net downward flux at the top of the
atmosphere, where CM1 averaged −30.85 W/m² in sunlight and +39.86 W/m² in the infrared.
Retaining the same interpolated cloud fraction across four treatments compares the original
235.15 K ice threshold against the mixed-phase law with separate optical areas for cloud ice
and snow, the new water amount alone, and both updates combined.

| Treatment, days 770–830 | Solar absolute error | Infrared absolute error | Net absolute error | Net bias |
|---|---:|---:|---:|---:|
| Original | 44.09 | 52.30 | 24.49 | +11.62 |
| Phase and size | 21.70 | 24.93 | 10.84 | +4.42 |
| Water amount alone | 42.74 | 42.77 | 18.84 | +1.29 |
| Phase, size and water amount | 19.97 | 23.73 | 12.58 | +6.99 |

Entries are means in W/m², summing solar and infrared errors for each column before taking
absolute values for the net error. Revising phase and size alone gave mean biases of +2.40 and +2.02 W/m², whereas changing
water amount as well shifted them to −1.62 and +8.62 W/m². That combined change increased
the mean absolute net error in each ten-day block even though individual bands improved
over the full interval. Because days 830–840 gave net absolute errors of 10.55 and
12.13 W/m² in the same order, the
[global experiment](../../models/exoplasim/README.md#coupled-cloud-columns-under-full-light-optional-study-after-both-patch-27-and-the-phase-trial)
tests those two treatments separately.

### Transfer to a different atmosphere

Atmospheric adjustment altered cloud path even at fixed sea temperature: over a 300 K sea,
the analytic initial profile produced zero sampled cloud path during the first 20 days,
whereas starting from an adjusted mean profile yielded 58.57 g/m² in ten days. Cloud
populations shifted similarly during adjustment over cooler water, so between days 10 and 20
at 288 K both the original height profile and the new source estimate assigned large amounts
of condensate to a cloud field whose radiatively active path in CM1 had declined.

| Sea and initial air | Days | CM1 path | Original path | Ascent estimate | Net error, phase and size | Net error, both changes |
|---|---:|---:|---:|---:|---:|---:|
| 288 K, analytic | 0–10 | 45.33 | 40.47 | 70.31 | 11.34 | 28.69 |
| 288 K, analytic | 10–20 | 13.44 | 91.32 | 116.92 | 39.68 | 46.00 |
| 294 K, analytic | 10–20 | 12.83 | 23.13 | 59.23 | 4.32 | 9.48 |
| 300 K, mean profile | 0–10 | 58.57 | 15.50 | 32.23 | 9.52 | 12.44 |
| 306 K, mean profile | 0–10 | 107.70 | 21.15 | 63.48 | 11.33 | 12.04 |

Paths are grid means in g/m² and net errors are mean absolute errors in W/m², from runs with
nominal 6 km spacing and a 60 s step limit. With the mean profile at 288 K, CM1's path averaged just 0.39 g/m² against 6.31 g/m² in the
new calculation, while the corresponding 294 K sample was clear. Each analytic start at 300
and 306 K, together with the first ten days at 294 K, likewise gave zero path. Over the twelve new ten-day intervals with substantial
condensate, phase and size alone gave a smaller mean absolute net error than the combined
treatment in eleven cases, with the sole exception being a 30 s restart at day 830 at 10.87
versus 10.74 W/m². Intervals sharing a common start or trajectory are mutually dependent.

To test the influence of coarse layer thickness, the dilute ascent equation was integrated
from each layer midpoint out to both boundaries in log pressure, taking limiting saturation
humidity at zero pressure as zero while fixing retention, humidity weighting and cover.
Increasing the fourth-order Runge–Kutta integration from four to eight steps on each side
shifted the path on days 770–830 by an average of 0.00006 g/m² in summed absolute layer
differences. That vertical integration raised the prediction from 44.14 to 48.44 g/m² there, yet also
raised it from 116.92 to 123.33 g/m² in the second 288 K interval against a reference of
13.44 g/m². Finite layer thickness thus explains only part of the
error in the adjusted atmosphere, while the much larger adjustment bias persists even with a
more precise parcel source.

## Transport across grids, steps and temperatures

### Common settings and initial conditions

The [joint transport and mixing experiment](open_moon_transport.md) moves condensate mass
and particle number together through the final advection stage and cloud mixing while
leaving the National Severe Storms Laboratory two-moment scheme's settling treatment in
use. Those operations were tested on a periodic square about 192.001 km wide with 61
vertical layers, lunar gravity of 1.62421067065339 m/s² and 400 ppm carbon dioxide. Changing horizontal resolution from 32
cells per side to 24 or 48 required resizing only the diagnostic arrays and their grid
checks, leaving the transport equations fixed.

Four analytic soundings with surface relative humidity of 85.09% over liquid water at
121,590 Pa supplied the initial air for two consecutive ten-day intervals at each sea
temperature. The other fresh starts began with zero initial wind from the mean potential
temperature and water vapor profile of days 760–770 in the earlier 300 K simulation, so both
sets include adjustment to the new boundary conditions. For a separate comparison in
developed weather, all six restart streams from day 830 at 300 K were continued ten days,
with the two shorter limits capping the first step read from the restart at twice the new
nominal step before tracking the adaptive ceiling thereafter.

### What the correction conserves

The eighteen new ten-day intervals span 280,916 steps, including six intervals with zero
sampled substantial condensate. Every twelfth step, the diagnostics compared domain totals
of eleven transported quantities (including the five particle counts and graupel volume)
using the transported dry carrier, alongside four cloud quantities through vertical exchange.
Taking each absolute difference relative to its absolute input sum with a floor of 10⁻³⁵ for
an empty field gave maximum relative errors of 5.73 × 10⁻⁸ and 5.60 × 10⁻⁸ respectively. The
dry carrier's relative change stayed at or below 4.37 × 10⁻¹⁴, whereas reusing fixed
base-density weights at the receiving end gave a largest discrepancy of 0.00249 that
includes the carrier change in divergent flow.

Across 23,407 sampled steps, 439,711,103 cell-and-species combinations had at least
10⁻⁸ kg/kg of condensed water after the source update, yet the probes recorded zero
nonpositive particle counts, zero negative transported fields after advection or exchange,
and zero full-step settling events above the cutoff. Even including traces below that mass
threshold, the largest ten-day mean vapor-energy transfer at the cutoffs was 0.00000341 W/m²,
and the largest absolute microphysical water residual including fallout was 0.000925 mm/day.

| 300 K comparison | Spacing, km | Step limit, s | Rain, mm/day | Heat excess, W/m² | Column residual, W/m² |
|---|---:|---:|---:|---:|---:|
| Mean profile | 8 | 60 | 0.837 | +0.350 | +1.25 |
| Mean profile | 6 | 60 | 0.904 | +0.338 | +3.10 |
| Mean profile | 4 | 60 | 0.971 | +0.324 | +3.12 |
| Mean profile | 6 | 30 | 0.810 | +0.546 | +2.16 |
| Mean profile | 6 | 120 | 0.812 | +0.228 | +2.88 |
| Day 830 | 6 | 30 | 1.053 | +1.068 | +3.52 |
| Day 830 | 6 | 60 | 0.973 | +0.541 | +3.45 |
| Day 830, earlier run | 6 | 120 | 1.054 | +0.343 | +4.91 |

Rain integrates the stepwise surface precipitation rate, and heat excess combines sensible
heat with the microphysical vapor-energy change less signed ice-phase contributions. For the
separate column residual, a trend was fitted to the
[atmospheric storage estimate](open_moon_transport.md#energy-water-and-equilibrium) less the
trapezoidal time integral of layer radiative heating, surface sensible heat and evaporation
energy over 81 three-hourly observations including both endpoints. Because that estimate
uses products of domain means, omits horizontal covariance and samples fluxes intermittently,
it ranged from −14.92 to +12.30 W/m² during adjustment across the new intervals. The
corresponding maximum absolute water residual from changes in total vapor and condensate,
accumulated rain and sampled evaporation was 0.057 mm/day.

Refinement increased ten-day rain by 0.067 mm/day in both grid comparisons, whereas both
time-step comparisons showed an intermediate extremum at 60 s in opposite directions.
Because these runs test conservation and sensitivity in diverging weather, determining a
limiting rain rate requires comparable samples of adjusted weather at each spacing and step.

### Heat added when storing the increments

A systematic residual persisted in the temperature update because the NSSL routines add
computed potential-temperature and vapor increments to the old values in single precision.
To measure that discrepancy in double precision, probes subtract each requested increment
from the stored change and convert the difference to energy using local heat capacity and
pressure factor or vaporization energy. A separate probe compares temperature before and
after CM1 updates pressure and reconstructs potential temperature.

| Day 830 start, step limit | Potential-temperature addition | Vapor addition | Pressure update | Remaining difference | Total excess |
|---|---:|---:|---:|---:|---:|
| 120 s | +0.175 | −0.007 | +0.067 | +0.108 | +0.343 |
| 60 s | +0.352 | −0.012 | +0.130 | +0.071 | +0.541 |
| 30 s | +0.751 | −0.025 | +0.265 | +0.078 | +1.068 |

Entries are in W/m² and rounded separately, with the three measured terms accounting
arithmetically for 0.991 W/m² at 30 s. Because the pressure update contributed 7.80–7.95
J/m² per step across the three runs, more frequent updates raised its rate per second.
Subtracting the measured terms leaves 0.055–0.083 W/m² in the three mean-profile time-step
tests as an accounting exercise; testing how much of the residual can be eliminated in
evolving weather requires a paired run retaining precision through both thermodynamic
updates.

### Rain accumulation at short steps

In the day 830 restart capped at 30 s, step-integrated rain over ten days gave
1.053170 mm/day against 1.051231 mm/day from the accumulated gauge change, crossing the
0.001 mm/day cross-check. Repeating all 28,800 steps while recording each cell's rain
counter before and after the microphysics call alongside the surface rate matched 197
compared files byte for byte, including all six final restart streams. The two radiation
streams matched after sorting their records by time and position.

Because the mean starting counter was already 74.7814 cm, 11,989,435 of 14,867,638 positive
increments left the single-precision counter unchanged, losing little total mass since those
increments were tiny. Reconstructing the next stored value from each measured rate and
preceding counter with single-precision rounding reproduced 14,867,636 of those positive
additions. Net of upward rounding, cell-counter rounding reduced the ten-day rain rate by
0.001936 mm/day, with the subsequent domain diagnostic accounting for the remaining
0.000003 mm/day, whereas accumulating the same rates from zero in single precision gave
1.053156 mm/day. Step-integrated precipitation is therefore used in the microphysics
comparison while the independent column check retains the gauge.

## Climate with an adjusting sea

Over years 31–160 at full light, global surface temperature averaged **284.06 K** with
revised cloud phase and particle sizes and rose by **1.80 K** to **285.86 K** when the
water amount supplied to radiation was updated as well. Relative to the **288.59 K** mean
of the original calculation across those same years, the two radiation changes cooled the
surface by 4.52 and 2.72 K respectively.

### Common initial state and changes to radiation

Each continuation began at the end of year 10 from the same 294.69 K global mean surface
temperature under the [design configuration](settled_climate.md). That setup fixes the
shield at full light with incident flux parameter 1,236.1202 W/m², 400 ppm carbon dioxide,
ice water and radius factors at one on all levels, and bare land reflectance 0.20. The ocean mixed layer was
50 m deep, the land mask covers 61.60% of the area, and ExoPlaSim ran at triangular
truncation 21 on a 64 × 32 grid with 15 levels, 1,800 s steps and eight processes.

Both [study modes](../../models/exoplasim/README.md#coupled-cloud-columns-under-full-light-optional-study-after-both-patch-27-and-the-phase-trial)
apply the mixed-phase and frozen particle area laws in solar and infrared transfer. Mode 1
retains the original cloud water profile, whereas mode 2 estimates cloudy-layer water amount
from local ascent and restores the original array after the radiation call. Altered heating
and surface fluxes therefore affect subsequent weather while ExoPlaSim's existing equations
still govern cloud cover, precipitation, circulation and water transport alongside particle
sizes derived from CM1.

In year 11, changing phase and size increased outgoing infrared flux by 11.70 W/m², more
than twice the 4.77 W/m² rise in absorbed sunlight. Adding the new water calculation shifted
those two fluxes by +7.17 and +0.07 W/m² relative to the original, lowering net gain at the
top of the atmosphere from −3.72 to −10.65 and −10.82 W/m². Despite that similar initial
energy loss, subsequent climate adjustment left the two revised long-term means 1.80 K
apart.

### The original test and the following century

The [two original trend limits](../validation/settled_climate_rules.json) were applied to
each sequence of twenty annual means from years 11–30 through 141–160, where consecutive
windows share nineteen years. Qualification requires absolute slopes at or below 0.005 K per
model year for surface temperature and 0.02 W/m² per model year for net energy gain, and
each run continued through year 160 to test persistence after first passage.

| Cloud treatment | First pass | Temperature, K | Following 20 years, K | Final 20 years, K | Passes out of 131 | Longest sequence |
|---|---:|---:|---:|---:|---:|---:|
| Original | — | — | — | 288.77 | 0 | 0 |
| Phase and size | 28–47 | 284.08 | 284.04 | 284.06 | 98 | 43 |
| Phase, size and amount | 31–50 | 285.85 | 285.85 | 285.90 | 49 | 11 |

In their first qualifying windows, mode 1 had slopes of −0.003681 K and +0.016263 W/m² per
model year with a mean net gain of +0.246 W/m². Mode 2 qualified with slopes of −0.004895 K
and +0.017437 W/m² per model year and a mean net gain of +0.200 W/m². By years 141–160,
mode 1 still satisfied both limits while mode 2 cooled at 0.00790 K per model year,
exceeding the temperature limit even though its mean for that period remained within 0.05 K
of its first qualifying mean. Over the longer common interval both revised surface trends stayed
below 0.001 K per model year in magnitude, yet small positive mean energy gains persisted
because the settling criterion constrains drift while permitting a steady energy imbalance.

| Global mean, years 31–160 | Original | Phase and size | Phase, size and amount |
|---|---:|---:|---:|
| Global surface, K | 288.59 | 284.06 | 285.86 |
| Land, K | 285.70 | 280.56 | 282.51 |
| Sea, K | 293.21 | 289.67 | 291.25 |
| Absorbed sunlight, W/m² | 210.72 | 218.97 | 218.07 |
| Outgoing infrared, W/m² | 210.66 | 218.78 | 217.92 |
| Net gain, W/m² | +0.061 | +0.188 | +0.152 |
| Surface trend, K per model year | +0.00037 | +0.00016 | +0.00046 |
| Net flux trend, W/m² per model year | +0.00352 | −0.00056 | −0.00014 |
| Cloud cover, % | 55.6 | 74.8 | 79.9 |
| Precipitable water, kg/m² | 98.56 | 64.36 | 75.06 |
| Rain, mm/day | 1.678 | 1.701 | 1.751 |
| Rain over land, mm/day | 1.763 | 1.747 | 1.793 |
| Rain over sea, mm/day | 1.541 | 1.627 | 1.685 |
| Land rain less evaporation, mm/day | 0.471 | 0.356 | 0.388 |

Averaging over the same years as the earlier design comparison omits the first twenty years
after the common restart. Despite cooling, both revised runs produced slightly more global
rainfall, increasing marine rain by 0.086 and 0.143 mm/day respectively while reducing the
excess of rain over evaporation on land; each configuration supplied one trajectory.
At the [Near-side Sea site](open_moon_agreement.md), stronger afternoon rain raised the
local mean even as the nighttime share declined from 31.1% to 18.6% with revised cloud
phase and particle sizes.

### Temperatures across the surface and through a lunar day

Interannual global temperature change stayed small even compared with the original
calculation, with the full range of annual means shrinking from 1.60 K to 0.176 and 0.435 K.
Spatial contrasts remained much wider, driven largely by the colder mean over land, while
lowest-level air temperatures varied less across locations than those of the underlying
surfaces.

| Years 31–160 | Original | Phase and size | Phase, size and amount |
|---|---:|---:|---:|
| Annual global surface mean, K | 287.87 to 289.46 | 283.97 to 284.15 | 285.67 to 286.10 |
| Standard deviation of annual means, K | 0.472 | 0.034 | 0.082 |
| Middle 90% of surface means, K | 282.4 to 296.2 | 276.9 to 292.7 | 279.0 to 294.1 |
| Middle 90% of lowest air means, K | 284.0 to 290.9 | 279.4 to 286.9 | 281.2 to 288.5 |
| Lowest air, global mean, K | 287.17 | 282.88 | 284.55 |
| Local range on land, K | 14.3 | 17.0 | 16.3 |
| Local range at sea, K | 0.9 | 1.0 | 1.0 |
| Local air range over land, K | 8.2 | 9.0 | 8.8 |
| Local air range over sea, K | 4.0 | 4.6 | 4.3 |
| Land area below freezing, time mean | 0.03% | 15.23% | 4.49% |
| Lowest air over land below freezing, time mean | 0.0000% | 0.0951% | 0.0000% |

In this table, the middle 90% spans the area-weighted fifth to ninety-fifth percentiles of
local means, and surface temperature is field 139. At the lowest air level—99.415% of
surface pressure, at variable height above ground—actual air temperature was synthesized
from spectral field 130 because field 167 includes a virtual temperature correction. Local
ranges take the difference between the warmest and coldest of ten successive 71.5-hour
record means in each 715-hour model day—close to the [708.74-hour solar day](oscillation.md)—averaged
over days and area, which smooths shorter extremes. Counting records with mean temperature
below 273.15 K confirms that even in the colder run, lowest-level air over land fell below
freezing on only 0.095% of the area in the time average, against 15.23% for the ground.

### Snow and reflectivity

Some land had snow in every year from 31 through 160 in both revised runs,
although even the longest sequence at a single cell was shorter than a model
year. Sea ice stayed at zero in all three runs from year 11 through year 160.

| Years 31–160 | Original | Phase and size | Phase, size and amount |
|---|---:|---:|---:|
| Average share of land with snow | 0.0031% | 4.7010% | 1.2526% |
| At least 1 mm | 0.00003% | 0.62409% | 0.16035% |
| At least 10 mm | 0.0000% | 0.0308% | 0.0362% |
| Longest sequence with snow, records | 3 | 58 | 28 |
| Longest sequence at or above 1 mm, records | 2 | 56 | 18 |
| Time and area mean land albedo | 0.20000 | 0.20039 | 0.20011 |

Extracted from the same 120 records per year as the temperatures starting in year 31, snow
depth is reported as liquid water equivalent and land fractions average the share of land
above each threshold per record, where a sequence of positive record means can still include
shorter snow-free episodes. Because prescribed soils, land reflectance and ice multipliers
stayed fixed throughout these integrations while the
[earlier crust comparisons](open_moon_trials.md) began in a warmer climate, the temperature
response to those surface maps in either cooler climate remains open.

### Choice of a working comparison

Revising phase and size with the original water profile serves as the working baseline for
the next comparison, since it gave a lower mean absolute net cloud-effect error on the
adjusted 300 K columns and in eleven of the twelve additional cloudy intervals. Although the
new water amount improved the vertical distribution and each spectral band separately, its
prediction during adjustment over cool water was too high, so its global run is retained as
a sensitivity calculation. Neither the spread between these runs nor the variability within
them measures uncertainty in the physical temperature of the Open Moon.

To determine why retention changes, the next marine runs should measure condensation,
mixing, export and precipitation by layer across several adjusted sea temperatures,
separating cloud occurrence from in-cloud path with distinct weather samples for fitting and
evaluation. The measured heat residual also warrants repeating the day 830 restarts with
greater precision in the thermodynamic updates, while a paired change of soil, vegetation
and wet reflectance in the cooler climate would isolate the land contribution.

### Verification and records

With the new cloud input absent, the study executable reproduced the original year 11
weather file and restart byte for byte, matching all 34 annual products. Inspecting both the
seven active-mode lines printed to standard output and the root process's line in the
diagnostic file, a repeat of year 11 in mode 2 likewise matched its weather and restart
files byte for byte. Verification on the compute machine covered the 23 common configuration
files, the year 10 state, the mode files, annual outputs and restart sequence, confirming
active-mode, optical, carbon dioxide and insolation settings in every year.

For each continuation, annual means were recomputed from the archived fields after checking
all 120 dates per year and verifying that both temperature extractions and the snow record
shared identical weather file hashes. Evaluating the trend tests with both the original
five-decimal inputs and full means selected the same windows, while a separate trend fit
agreed with the original routine to within 5 × 10⁻¹³ in slope.

The [numerical record](../validation/open_moon_columns.json) identifies inputs, source
revisions, transport probes, temperature summaries and annual tables. Raw experiment files
are archived on the research drive of the compute machine under
`agents/cloud_budget_20261212_wzHOJZwb`, while the local research drive stores the
reductions, analyses and reproduction instructions (`work/archive.md`) under
`agents/vertical_clouds_20261212_wzHOJZwb`.
