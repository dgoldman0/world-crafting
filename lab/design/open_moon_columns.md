# Cloud water and the climate of the Open Moon under full light

12 December 2026 · [Joint particle transport](open_moon_transport.md) · [Global reference run](settled_climate.md) · [Numerical record](../validation/open_moon_columns.json)

With full light and a 50 m ocean mixed layer, the surface temperature averaged
**10.91 °C** with revised cloud phase and particle sizes and **12.71 °C** with
the new cloud water prediction as well. The corresponding [original run](settled_climate.md)
averaged **15.44 °C** over the same 130 years. Both revised runs passed the
[original trend test](#the-original-test-and-the-following-century), with small
residual gains of energy at the top of the atmosphere. Their annual global
means varied little, while the [local changes](#temperatures-across-the-surface-and-through-a-lunar-day)
over a lunar day depended strongly on the underlying land or water.

The [later sea comparison](open_moon_seas.md) starts from year 60 of
the phase and particle size calculation. It resolves currents within the
basins and the salinity of South Pole–Aitken. During the first two years
the deeper water absorbed heat as the surface cooled. The comparison
measures the initial response. The equilibrium temperature with currents
remains open.

## Condensate at each level

In the 300 K marine atmosphere adjusted with joint particle transport, the cloud water
supplied to the radiation calculation averaged 62.31 g/m² over days 770–830.
With cloud fraction interpolated from Cloud Model 1 (CM1), the original ExoPlaSim
height profile put 25.46 g/m² in the column. Estimating the loss of vapor as cloudy
air rises through each layer raised the prediction to 44.14 g/m². The change improved
the vertical distribution most in two regions. In the lower atmosphere, where pressure
exceeds 70% of surface pressure, the new estimate recovered most of the missing
condensate. Higher up, where temperatures fell below 250.16 K, the estimate rose from
11.43 to 22.75 g/m² against 34.39 g/m² in CM1.

### Predicted source and fitted retention

The [calculation](../worldlab/cloud_water.py) estimates in-cloud condensate for
radiation. It uses layer temperature \(T\), specific humidity \(q\), cloud fraction
\(c\), central pressure \(p\) and pressure thickness \(\Delta p\). Given the
[earlier mixed-phase law](open_moon_trials.md), the frozen fraction \(f\) is one
below 250.16 K and zero above 273.16 K. Between them it is
\(1-[(T-250.16)/23]^2\). The same fraction weights two saturation vapor pressures
with constant latent heats of 2.500 and 2.834 MJ/kg. For either latent heat \(L_i\),
the vapor pressure is \(611.2\exp[(L_i/R_v)(1/273.16-1/T)]\) Pa. The mixture
\(e_s\) is capped at half the layer pressure. With \(\epsilon=R_d/R_v\),
\(q_s=\epsilon e_s/[p-(1-\epsilon)e_s]\) and \(L=(2.500+0.334f)\) MJ/kg,
the dilute saturated ascent approximation gives

\[
 A=\frac{d\ln T}{d\ln p}\simeq
 \frac{R_d+Lq_s/T}{c_p+L^2q_s/(R_v T^2)},\qquad
 S=q_s\max\left(0,\frac{L A}{R_vT}-1\right)
       \frac{\Delta p}{p}\min(1,q/q_s).
\]

Here \(R_d=288.37672092\), \(R_v=461.5\) and \(c_p=1004\) J/(kg K),
with \(L\) in J/kg in the calculation. The expression for \(S\) approximates
the pressure derivative of saturation humidity with a local, phase-weighted latent
heat. It omits the derivative of the phase weights. The humidity term reduces the
source in an unsaturated grid box. A fitted fraction \(r(T,c)\) represents the
combined effects of entrainment, export and precipitation on the part remaining
in the layer. The cloudy part contains \(rS\) kg/kg and the grid mean path is
\(1000 c r S \Delta p/g\) g/m². This diagnosis has no separate prognostic budget
for falling particles or imported water.

### Calibration and evaluation

For each paired column I distributed CM1's liquid, cloud ice and optically adjusted
snow paths across 15 pressure layers in proportion to the pressure overlap. Within
a coarse layer the union of the cloudy samples along each spectral ray gives a second
measure of cover, the fraction of rays that encounter condensate. I averaged the
solar and infrared measurements of path and ray coverage. Temperature, vapor and
cloud fraction for calibration come from the solar profiles, interpolated in log
pressure. The two radiation calculations use their respective profiles.

The calibration sample contains 30,720 columns from twelve alternating ten-day
intervals, beginning with days 410–420 and ending with days 630–640 of the CM1
run with joint advection and mixing. In layers with positive interpolated cover,
I accumulated the measured grid mean path and the potential path
\(1000 S \Delta p/g\) weighted by the fraction of rays with cloud. I assigned each
observation to the nearest bin in temperature and interpolated cover, smoothed
the sums separately with Gaussian widths of 5 K and 0.14 in cover, and divided the
path sum by the potential sum, with a maximum fraction of one. The resulting
[table](../validation/open_moon_cloud_column.dat) spans fractions of 0.00022 to 0.378.
The 112,410 layers with
positive interpolated cover spanned 172.03–292.06 K. Outside that range the table
depends on smoothing and at its edges on constant extrapolation.

A ray can cross cloud in a layer whose interpolated cover at the midpoint is zero.
For the comparison with measured cloudy area alone, `extend_clear=True` evaluates
the conditional amount at the zero-cover bin even in those layers. Ordinary
predictions assign them zero path.

I compared widths, humidity weighting and the two definitions of cloudy area during
days 710–770. Fitting to interpolated cover also in the denominator reduced the sum
of absolute mean profile errors from 18.08 to 10.26 g/m² at the selected widths,
but more than doubled the layer error with CM1 ray coverage supplied, from
44.19 to 98.81 g/m². I kept the ray-weighted fit to separate the estimate of
in-cloud water from the error in cloud occurrence. The 5 K width equals the bin
spacing. The humidity factor makes the source vanish in dry air. Neither radiation
errors nor a desired global temperature entered the numerical fit.

Days 770–830 supplied 15,360 paired columns for evaluation and days 830–840 another
2,560. These intervals were reserved for the water estimate. They also entered
the [previous particle study](open_moon_transport.md), which supplied the frozen
mass and inverse-radius moments from 7,680 calibration profiles. Consecutive blocks
sample the same weather sequence. CM1 supplies a numerical reference for this test.

| Water path, days 770–830, g/m² | CM1 | Original | Ascent estimate |
|---|---:|---:|---:|
| Whole column | 62.31 | 25.46 | 44.14 |
| Pressure above 70% of surface pressure | 12.01 | 1.14 | 10.39 |
| Temperatures below 250.16 K | 34.39 | 11.43 | 22.75 |
| Temperatures at least 273.16 K | 14.28 | 1.39 | 12.72 |
| Sum of absolute biases across 15 layers | — | 40.28 | 19.80 |
| Mean absolute whole-column error | — | 46.54 | 37.05 |
| Mean of the sum of absolute layer errors | — | 53.84 | 46.48 |

The pressure and temperature selections overlap. The sum of absolute layer biases
decreased in each of the six ten-day blocks. Replacing interpolated cover with
the measured cloudy fraction of rays in the area integral raised the new prediction
to 54.86 g/m². That substitution isolates an effect of area weighting while retaining
the interpolated cover in the prediction of in-cloud amount.

### Effect on radiation

In the [column calculation](open_moon_transport.md#radiation-on-the-same-columns),
each cloud effect is the difference between cloudy and clear net downward flux at
the top of the atmosphere. CM1's mean effects were −30.85 W/m² in sunlight and
+39.86 W/m² in the infrared. The comparison keeps the same interpolated cloud
fraction in four treatments. The original treatment uses an ice threshold of
235.15 K. The particle change combines the mixed-phase law with separate optical
areas for cloud ice and snow.

| Treatment, days 770–830 | Solar absolute error | Infrared absolute error | Net absolute error | Net bias |
|---|---:|---:|---:|---:|
| Original | 44.09 | 52.30 | 24.49 | +11.62 |
| Phase and size | 21.70 | 24.93 | 10.84 | +4.42 |
| Water amount alone | 42.74 | 42.77 | 18.84 | +1.29 |
| Phase, size and water amount | 19.97 | 23.73 | 12.58 | +6.99 |

Entries are means in W/m². Solar and infrared errors were added for each column
before taking absolute values for the net error. With phase and size changed, the
mean biases were +2.40 and +2.02 W/m². Changing water amount as well moved those
biases to −1.62 and +8.62 W/m². The mean absolute error of the sum increased
in each ten-day block, even though the individual bands improved over the full
interval. Days 830–840 gave net absolute errors of 10.55 and 12.13 W/m² in the same
order. The [global experiment](../../models/exoplasim/README.md#coupled-cloud-columns-under-full-light-optional-study-after-both-patch-27-and-the-phase-trial) therefore tests those two treatments
separately.

### Transfer to a different atmosphere

The atmospheric adjustment mattered even at the same sea temperature. In the
first 20 days over a 300 K sea, the analytic initial profile produced no sampled
cloud path. Starting with the mean profile of an adjusted atmosphere
produced 58.57 g/m² in ten days. The cloud populations also changed during
adjustment over cooler water. From day 10 to day 20 at 288 K, the original
height profile and the new source estimate both assigned large amounts of
condensate to a cloud field in which CM1's radiatively active path had declined.

| Sea and initial air | Days | CM1 path | Original path | Ascent estimate | Net error, phase and size | Net error, both changes |
|---|---:|---:|---:|---:|---:|---:|
| 288 K, analytic | 0–10 | 45.33 | 40.47 | 70.31 | 11.34 | 28.69 |
| 288 K, analytic | 10–20 | 13.44 | 91.32 | 116.92 | 39.68 | 46.00 |
| 294 K, analytic | 10–20 | 12.83 | 23.13 | 59.23 | 4.32 | 9.48 |
| 300 K, mean profile | 0–10 | 58.57 | 15.50 | 32.23 | 9.52 | 12.44 |
| 306 K, mean profile | 0–10 | 107.70 | 21.15 | 63.48 | 11.33 | 12.04 |

Paths are grid means in g/m². Net errors are mean absolute errors in W/m².
These comparisons have a nominal 6 km spacing and a 60 s step limit. With
the mean profile at 288 K the CM1 path averaged just 0.39 g/m², against 6.31
in the new calculation. The corresponding 294 K sample was clear. Each analytic
start at 300 and 306 K and the first ten days at 294 K also gave zero path.
Over the twelve new ten-day intervals with substantial condensate, phase and size
alone gave a smaller mean absolute net error than the combined treatment in eleven.
The exception, a 30 s restart at day 830, gave 10.87 versus 10.74 W/m².
Intervals from a common start or the same trajectory are dependent.

To test the influence of coarse layer thickness, I also integrated the dilute
ascent equation from the layer midpoint out to both boundaries in log pressure.
I used the resulting loss of saturation humidity across the layer, taking the
limiting saturation humidity at zero pressure as zero. Retention, humidity
weighting and cover were fixed. Increasing the fourth-order Runge–Kutta
integration from four to eight steps on each side changed the path by an average
of 0.00006 g/m² in summed absolute layer differences on days 770–830. The
integrated prediction rose from 44.14 to 48.44 g/m² there, but from 116.92 to
123.33 g/m² in the second 288 K interval, for which the reference was 13.44.
Finite layer thickness therefore accounts for only part of the error in the
adjusted atmosphere. The much larger error during adjustment persists even
with a more precise calculation of the parcel source.

## Transport across grids, steps and temperatures

### Common settings and initial conditions

The [joint transport and mixing experiment](open_moon_transport.md) moves
condensate mass and particle number together through the final advection stage
and through cloud mixing. It leaves the National Severe Storms Laboratory
two-moment scheme's settling treatment in use. I tested the same operations on
a periodic square about 192.001 km wide with 61 vertical layers, lunar gravity
of 1.62421067065339 m/s² and 400 ppm carbon dioxide. Changing the horizontal
grid from 32 cells per side to 24 or 48 required resizing the diagnostic arrays
and their grid checks. The transport equations stayed fixed.

Four analytic soundings, with surface relative humidity of 85.09% over liquid
water at 121,590 Pa, supplied the initial air for two consecutive ten-day intervals
at each sea temperature. The other fresh starts shared a profile of potential
temperature and water vapor averaged over days 760–770 of the earlier 300 K
simulation, with zero initial wind. These ten-day tests include adjustment to the
new boundary conditions. For a separate comparison with developed weather,
I reused all six restart streams from day 830 at 300 K and continued ten days.
For the two shorter limits I capped the first step read from the restart at
twice the new nominal step, matching the adaptive ceiling thereafter.

### What the correction conserves

The eighteen new ten-day intervals contain 280,916 steps, including six intervals
with zero sampled substantial condensate. Every twelfth step I compared domain
totals of eleven transported quantities, including the five particle counts and
graupel volume, using the transported dry carrier. I also compared four quantities
through the vertical exchange. I divided the absolute difference by the absolute
input sum with a floor of 10⁻³⁵ for an empty field. The largest relative errors
were 5.73 × 10⁻⁸ and 5.60 × 10⁻⁸ respectively. The dry carrier's relative change
was at most 4.37 × 10⁻¹⁴. Reusing fixed base-density weights at the receiving
end gave a largest discrepancy of 0.00249, which includes the change of carrier
in divergent flow.

In 23,407 sampled steps, 439,711,103 combinations of cell and species had at
least 10⁻⁸ kg/kg of condensed water after the source update. I counted zero
nonpositive particle counts in that population and zero negative transported
fields after advection or exchange. The full-step settling probes found no event
above the cutoff. The largest ten-day mean transfer of heat-equivalent water
vapor at the cutoffs, including traces below that mass, was 0.00000341 W/m².
The largest absolute water residual across the microphysics step, including
fallout, was 0.000925 mm/day.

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

Rain integrates the stepwise surface precipitation rate. Heat excess combines
sensible heat and the change in vapor energy across microphysics, less signed
ice-phase contributions. For the separate column residual, I fitted a trend to
the [atmospheric storage estimate](open_moon_transport.md#energy-water-and-equilibrium)
less the time integral of layer radiative heating, surface sensible heat and
evaporation energy. The trapezoid rule used 81 three-hourly observations including
both endpoints. The estimate uses products of domain means, omits horizontal
covariance and samples the fluxes intermittently. Across the new intervals it
ranged from −14.92 to +12.30 W/m² during adjustment. The corresponding maximum
absolute water residual from changes of total vapor and condensate, accumulated
rain and sampled evaporation was 0.057 mm/day.

Refinement increased ten-day rain by 0.067 mm/day in both grid comparisons.
Both time-step comparisons had an intermediate extremum at 60 s, in opposite
directions. These runs test conservation and sensitivity in diverging weather.
Determining a limiting rain rate requires comparable samples of adjusted weather
at each spacing and step.

### Heat added when storing the increments

The temperature update still produced a systematic residual. The NSSL routines
add computed potential-temperature and vapor increments to the old values in
single precision. The probes measure the stored change minus the requested
increment in double precision, converting each difference to energy using the
local heat capacity and pressure factor or the vaporization energy. A separate
probe compares temperature before and after updating pressure and reconstructing
potential temperature in CM1.

| Day 830 start, step limit | Potential-temperature addition | Vapor addition | Pressure update | Remaining difference | Total excess |
|---|---:|---:|---:|---:|---:|
| 120 s | +0.175 | −0.007 | +0.067 | +0.108 | +0.343 |
| 60 s | +0.352 | −0.012 | +0.130 | +0.071 | +0.541 |
| 30 s | +0.751 | −0.025 | +0.265 | +0.078 | +1.068 |

Entries are in W/m², rounded separately. The three measured terms account
arithmetically for 0.991 W/m² at 30 s. The pressure contribution was 7.80–7.95
J/m² per step over the three runs. More frequent updates therefore increased
its contribution per second. Subtracting the measured terms leaves 0.055–0.083
W/m² in the three mean-profile time-step tests. This subtraction is an accounting
exercise. A paired run retaining precision through both thermodynamic updates
would test how much of the residual can be eliminated in evolving weather.

### Rain accumulation at short steps

The day 830 restart with a 30 s limit crossed the 0.001 mm/day cross-check
between step-integrated rain and the change in the accumulated gauge. The first
gave 1.053170 mm/day over the ten days and the second 1.051231. I repeated
all 28,800 steps while recording each cell's rain counter before and after the
microphysics call, together with the surface rate. Of the files compared, 197
matched byte for byte, including the six final restart streams. The two radiation
streams matched after sorting the records by time and position.

The mean starting counter was already 74.7814 cm. Of 14,867,638 positive
increments, 11,989,435 left the single-precision counter unchanged. The lost
mass was small because those increments were tiny. Reconstructing the next
stored value from each measured rate and the preceding counter, with rounding to
single precision, reproduced 14,867,636 of the positive additions. Rounding in
the cell counters reduced the ten-day rain rate by 0.001936 mm/day after allowing
for upward rounding. The subsequent domain diagnostic accounted for the remaining
0.000003 mm/day. Accumulating the same rates from zero in single precision gave
1.053156 mm/day. Step-integrated precipitation therefore enters the microphysics
comparison, and the independent column check retains the gauge.

## Climate with an adjusting sea

With the revised phase and particle sizes the surface averaged **10.91 °C** over
years 31–160 at full light. Changing the water amount used in radiation as well
raised this average by **1.80 K**, to **12.71 °C**. The original calculation
averaged **15.44 °C** in those years. The two changes to radiation cooled the
surface relative to that reference by 4.52 and 2.72 K respectively.

### Common initial state and changes to radiation

Each continuation began at the end of year 10 with the same 294.69 K global
mean surface temperature. I used the [design configuration](settled_climate.md)
with the shield at full light, incident flux parameter 1,236.1202 W/m²,
400 ppm carbon dioxide, the ice water and radius factors at one on all levels,
and bare land reflectance 0.20. The ocean mixed layer was 50 m deep. The
land mask covers 61.60% of the area. ExoPlaSim ran at triangular truncation
21 on a 64 × 32 grid with 15 levels, 1,800 s steps and eight processes.

Both [study modes](../../models/exoplasim/README.md#coupled-cloud-columns-under-full-light-optional-study-after-both-patch-27-and-the-phase-trial)
use the mixed-phase and frozen particle area laws in solar and infrared transfer.
Mode 1 retains the original cloud water profile. Mode 2 estimates the amount
in cloudy layers from the local ascent and restores the original array after
the radiation call. Thus changes to heating and surface fluxes affect subsequent
weather, while the model's existing equations still govern cover, precipitation
and the atmospheric water budget. The global model uses particle sizes derived
from CM1, while its circulation and water transport remain those of ExoPlaSim.

In year 11, changing phase and size increased the outgoing infrared flux by
11.70 W/m², more than twice the increase of 4.77 W/m² in absorbed sunlight.
Adding the new water calculation changed the two fluxes by +7.17 and
+0.07 W/m² relative to the original. Net gain at the top of the atmosphere
therefore fell from −3.72 to −10.65 and −10.82 W/m². As the climates adjusted,
the two revised runs differed by 1.80 K in their long-term means despite that
similar initial energy loss.

### The original test and the following century

I applied the [two original trend limits](../validation/settled_climate_rules.json)
to each sequence of twenty annual means from years 11–30 through 141–160.
The absolute slopes must both fall at or below 0.005 K per model year for
surface temperature and 0.02 W/m² per model year for net energy gain. Each
run continued through year 160 to measure persistence after first passage.
Consecutive tests share nineteen years.

| Cloud treatment | First pass | Temperature, °C | Following 20 years, °C | Final 20 years, °C | Passes out of 131 | Longest sequence |
|---|---:|---:|---:|---:|---:|---:|
| Original | — | — | — | 15.62 | 0 | 0 |
| Phase and size | 28–47 | 10.93 | 10.89 | 10.91 | 98 | 43 |
| Phase, size and amount | 31–50 | 12.70 | 12.70 | 12.75 | 49 | 11 |

The first qualifying slopes were −0.003681 K and +0.016263 W/m² per model year
in mode 1, and −0.004895 K and +0.017437 W/m² per model year in mode 2. The
respective mean net gains were +0.246 and +0.200 W/m².
In years 141–160 mode 1 still met both limits. Mode 2 cooled by 0.00790 K per
model year, exceeding the temperature limit even though the mean for that
period was within 0.05 K of its first qualifying mean.
Over the longer common interval both revised surface trends were below
0.001 K per model year in magnitude. The small positive mean energy gains
remain in the calculations. The settling criterion measures drift and permits
a persistent energy imbalance.

| Global mean, years 31–160 | Original | Phase and size | Phase, size and amount |
|---|---:|---:|---:|
| Global surface, °C | 15.44 | 10.91 | 12.71 |
| Land, °C | 12.55 | 7.41 | 9.36 |
| Sea, °C | 20.06 | 16.52 | 18.10 |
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

I used the same years as the earlier design comparison, omitting the first
twenty years after the common restart. Despite the cooling, the two revised
runs had slightly more global rainfall. Over water, rainfall increased by
0.086 and 0.143 mm/day respectively, while the excess of rain over evaporation
on land decreased in both. Each configuration supplied one trajectory.

### Temperatures across the surface and through a lunar day

The change in global temperature from one year to another was small even
compared with the original calculation. The full range of annual means fell
from 1.60 K to 0.176 and 0.435 K. Differences between places
remained much larger. The colder mean over land accounts for much of the
spread. At the lowest model level air temperatures varied less with location
than the temperatures of the underlying surfaces.

| Years 31–160 | Original | Phase and size | Phase, size and amount |
|---|---:|---:|---:|
| Annual global surface mean, °C | 14.72 to 16.31 | 10.82 to 11.00 | 12.52 to 12.95 |
| Standard deviation of annual means, K | 0.472 | 0.034 | 0.082 |
| Middle 90% of surface means, °C | 9.3 to 23.0 | 3.8 to 19.6 | 5.9 to 20.9 |
| Middle 90% of lowest air means, °C | 10.8 to 17.7 | 6.2 to 13.8 | 8.0 to 15.3 |
| Lowest air, global mean, °C | 14.02 | 9.73 | 11.40 |
| Local range on land, K | 14.3 | 17.0 | 16.3 |
| Local range at sea, K | 0.9 | 1.0 | 1.0 |
| Local air range over land, K | 8.2 | 9.0 | 8.8 |
| Local air range over sea, K | 4.0 | 4.6 | 4.3 |
| Land area below freezing, time mean | 0.03% | 15.23% | 4.49% |
| Lowest air over land below freezing, time mean | 0.0000% | 0.0951% | 0.0000% |

The middle 90% spans the area-weighted fifth to ninety-fifth percentiles of
local means. The lowest air level is at 99.415% of surface pressure. The height
above ground varies. Field 167 includes a virtual temperature correction,
so I synthesized actual air temperature from spectral field 130. The surface
temperature is field 139. For the local ranges I took the difference between
the warmest and coldest of ten successive 71.5-hour record means in each
715-hour model day, then averaged over days and area. The model day is close
to the [708.74-hour solar day](oscillation.md). Shorter extremes are smoothed.
The freezing comparison counts records with mean temperature below 0 °C.
Even in the colder run the air over land fell below that threshold on only
0.095% of the area in the time average, against 15.23% for the ground.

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

Snow, sea ice and albedo came from the same 120 records per year as the
temperatures. Snow depth is liquid water equivalent. The fractions average
the share of land above a threshold on each record, starting in year 31.
A sequence of positive averages can include shorter snow-free episodes.
The prescribed soils, land reflectance and ice multipliers stayed fixed.
The [earlier crust comparisons](open_moon_trials.md) began in a warmer climate.
The temperature response to those maps in either cooler climate remains open.

### Choice of a working comparison

For the next comparison I would use the phase and size change with the original
profile. Its mean absolute error in net cloud effect was lower on the adjusted
300 K columns and in eleven of the twelve additional cloudy intervals. The new
amount improved the vertical distribution and each spectral band separately,
but the prediction during adjustment over cool water was too high. I would keep
its global result as a sensitivity calculation. Neither the spread between these
runs nor the variability within them measures uncertainty in the physical
temperature of the Open Moon.

To determine why retention changes, the next marine runs should measure
condensation, mixing, export and precipitation by layer over several adjusted
sea temperatures. The tests should separate cloud occurrence from the path
inside cloud, with different weather samples for fitting and comparison.
The measured heat residual also warrants a repeat of the day 830 restarts
with greater precision in the thermodynamic updates. A paired change of soil,
vegetation and wet reflectance in the cooler climate would then isolate the
land contribution.

### Verification and records

With the new cloud input absent, the study executable reproduced the original
year 11 weather file and restart byte for byte. All 34 annual products agreed.
The first reader of the active mode messages counted the seven lines on
standard output. The root process wrote its line to the diagnostic file.
I checked both streams and repeated year 11 of mode 2, reproducing the weather
and restart byte for byte. I checked the 23 common configuration files, the
year 10 state, the mode files, annual outputs and restart sequence on the
compute machine. The active-mode, optical, carbon dioxide and insolation
settings were checked in each year.

For each continuation I recomputed the annual means from the archived fields,
checked the 120 dates in each year and evaluated the trend tests with both
the original five-decimal inputs and the full means. Both precisions selected
the same windows. The two temperature extractions and the snow record use
the same weather file hashes. A separate fit of the trends agreed with the
original routine to within 5 × 10⁻¹³ in slope.

The [numerical record](../validation/open_moon_columns.json) identifies
the inputs, source revisions, transport probes, temperature summaries and
annual tables. On the research drive of geekom, the raw experiment files
are in `agents/cloud_budget_20261212_wzHOJZwb`. The local research drive
holds the reductions and analyses in `agents/vertical_clouds_20261212_wzHOJZwb`,
with the reproduction instructions in `work/archive.md`.
