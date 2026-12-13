# Particle transport and cloud radiation on the Open Moon

12 December 2026 · [Numerical record](../validation/open_moon_transport.json) · [Previous trials](open_moon_trials.md)

**Joint advection and mixing removed the large transfer of condensed water to vapor in the lunar box.**
During days 410–470 under CM1's ordinary settling physics, the microphysical heat excess
fell from +12.019 to +0.288 W/m² while the column energy residual dropped from +14.715
to −0.950 W/m². The air was still cooling. With both transport changes active, the run
passed all nine criteria at day 830, whereas the separate comparison pairing joint advection
with condensate retention passed all nine criteria at day 710.

**Predicting separate optical areas for cloud ice and snow reduced the mean absolute
errors in the solar and infrared cloud effects from 32.40 and 50.95 to 21.70 and 24.93 W/m².**
Those figures come from 15,360 paired columns over days 770–830 of the joint-mixing run,
evaluated with the global model's water-amount estimate, the same mixed-phase law and cloud
occurrence interpolated from CM1. With that interpolated cover, changing particle size alone
lowered the net cloud-effect bias from +25.09 to +4.42 W/m². Supplying the actual CM1 masks
and paths alongside predicted phase and sizes reduced the solar and infrared errors further
to 9.92 and 8.10 W/m². At fixed cover, subsequent controls attributed a much larger flux
change to the water amount within each cloudy layer than to vertical overlap of the layers.

## The experiment

The [original heat imbalance](cold_cloud_step3.md#12-results-of-11-december-2026) occurred
in Cloud Model 1 (CM1) with the National Severe Storms Laboratory (NSSL) two-moment scheme
under lunar gravity. In the [follow-up replay](open_moon_trials.md), the final scalar update
often left rain mass paired with a negative particle count that CM1 zeroed, prompting the
settling routine to convert the rain to vapor while leaving air temperature unchanged.
Retaining the water during settling and estimating a new count reduced that energy error,
whereas the tests below examine what occurs when mass and count travel together from the
outset.

The comparisons start at day 410 of the same lunar run from the same six restart files, over
a 300 K prescribed sea with gravity of 1.62421067065339 m/s² and 400 ppm carbon dioxide. The
periodic box spans 32 by 32 cells at 6 km spacing and 61 stretched layers, adjusting its
time step up to 120 s in the primary runs and capping a second ten-day sample for each long
experiment at 60 s. Both ten-day samples record 80 sets of domain means at three-hour
spacing, and the global-model radiation calculations fix the ice path and radius multipliers
at one.

### Resolved transport

In the last Runge–Kutta stage, the
[joint transport patch](../../models/cm1/patches/studies/joint-transport.patch) reconstructs
condensate mass fluxes with CM1's fifth-order weighted essentially nonoscillatory scheme and
discards fluxes against the air motion. Each donor distributes its mass across six faces and
a retained portion, scaling the outgoing fractions together whenever their sum would exceed
0.999999. Applying those same fractions to particle number for cloud water, rain, cloud ice,
snow and graupel—and to graupel volume—gives each donor's size ratio first-order spatial
accuracy even though CM1 reconstructs mass at higher order. In a donor with zero mass, count
or volume follows the dry air, within the configuration limits specified in the
[implementation notes](../../models/cm1/README.md#joint-transport-of-condensate-and-particle-number-two-optional-studies-after-patch-15).

Initialized from base density times relative layer thickness and governed by the same
six-face donor limit, the dry carrier sets each recipient mixing ratio to the ratio of the
particle total received and retained to the updated carrier. Every twelfth step, the
diagnostic summed each of the eleven transported fields with those carrier weights and
computed the absolute difference relative to the sum of absolute input amounts, using a
floor of 10⁻³⁵ for an empty field. Repeating that sum with the original density weights at
both ends includes the carrier change in divergent flow. Because CM1 computes thermodynamic
density separately, full-step water and energy conservation require their own checks.

### Boundary-layer mixing

The first ten days with joint advection and ordinary settling still left 59,766 transfers at
a condensate mixing ratio of at least 10⁻⁸ kg per kg dry air, all involving droplets with a
combined water path of 0.06733 kg/m². Across the 600 sampled steps, 4,959 cells with at
least that much water had zero droplet count after the other tendencies were added, with a
single location able to contribute on many steps. After advection alone, the corresponding
count was zero.

With `ipbl = 2`, the simple boundary-layer routine calls `turbsz` for droplet and cloud-ice
mass while omitting that exchange for the corresponding counts, prompting a second
experiment that retains the ordinary settling rule. After advection, the
[mixing patch](../../models/cm1/patches/studies/cloud-mixing.patch) applies a common implicit
operator to each mass and number pair using density ρ, face density ρᶠ, eddy diffusivity Kₕ
and grid metrics from the boundary-layer call together with nominal spacing Δz. For layer
weight *w* = ρ/mₕ and interior conductance *a* = Kₕρᶠmᶠ/Δz², the tridiagonal matrix has
diagonal *w* + Δt(*a* below + *a* above), two off-diagonal entries equal to −Δt times the
respective conductances, and right side equal to *w* times the advected concentration.
Because the patch imposes zero flux on the four cloud fields through the two exterior faces
whereas the previous `bcturbs = 2` calculation extrapolated the first and last interior
fluxes, this treatment alters the boundary condition and operation order alongside particle
number. The old optional tendency output would describe only the preliminary solve and stays
off.

Comparing the two long runs—joint advection with condensate retention against joint
advection and joint mixing with ordinary settling—combines both changes, while the short
run with joint advection alone isolates each change over the first ten days. All runs share
the same archived reference for the initial state, and those retaining ordinary settling
directly measure how much water the original settling routine still returns to vapor.

### Ten days from the same state

| Treatment | Ceiling, s | Steps | Return, W/m² | Heat excess, W/m² | Water error, mm/day | Rain, mm/day |
|---|---:|---:|---:|---:|---:|---:|
| Original | 120 | 7,422 | 8.7864 | +9.079 | +0.002079 | 0.48484 |
| Retention only | 120 | 7,200 | 0 | +0.221 | −0.000167 | 0.59044 |
| Joint advection | 120 | 7,200 | 0.18179 | +0.395 | −0.000273 | 0.56916 |
| Joint advection and retention | 120 | 7,237 | 0 | +0.215 | −0.000300 | 0.51628 |
| Joint advection and mixing | 120 | 7,239 | 3.1966e-07 | +0.221 | −0.000301 | 0.52063 |
| Original | 60 | 14,400 | 0.26025 | +0.641 | −0.000453 | 0.54649 |
| Retention only | 60 | 14,400 | 0 | +0.362 | −0.000491 | 0.62182 |
| Joint advection and retention | 60 | 14,400 | 0 | +0.377 | −0.000510 | 0.60534 |
| Joint advection and mixing | 60 | 14,400 | 3.0314e-07 | +0.372 | −0.000541 | 0.57346 |

Return designates the change in vapor energy at the settling cutoffs. Under joint mixing,
the 120 s and 60 s ceilings gave rain rates differing by 0.053 mm/day as weather diverged
between the runs, so this ten-day comparison measures time-step sensitivity while leaving
the converged rain rate open.

### Conservation and particle consistency through day 840

In 26,095 samples from the joint-mixing run, the diagnostics found zero negative fields
after advection or vertical exchange and zero nonpositive counts with at least 10⁻⁸ kg/kg
of condensate. Maximum relative errors were 5.64e-08 for the transported moments and
5.75e-08 for the four cloud fields during vertical exchange. Using the original density
weights at both ends—a check spanning two substeps with different density weights—gave a
largest single absolute fractional change of 2.270% for any tracer and a largest mean
absolute change by tracer of 0.0222%.

The original settling check logged zero transfers at or above the recording threshold.
Across 313,139 steps including traces, settling transfers averaged 1.003e-06 W/m² in energy
change while the microphysical water residual averaged −0.000271 mm/day. In the retention
comparison, 259,803 of 683,951,640 cell steps with substantial mass lacked a count after the
source update, yet the subsequent retention rule reconstructed those missing counts,
accounting for the small energy error even where mixing left the droplet count at zero.

## Energy, water and equilibrium

Using the same [step accounting](open_moon_trials.md#the-whole-column-test) as the earlier
study, the budget sums the heat and water terms of every microphysics step. Heat excess
combines sensible heating with the change in vapor energy less signed ice-phase
contributions, while the step water residual sums changes in vapor, liquid and frozen mass
plus fallout, including trace vapor transfers below the single-cell recording threshold.

For the separate column check over 480 three-hourly domain means per 60 days, the residual
designated [C32](../../notes/defect_log.md) subtracts level radiative heating, surface
sensible heating and the latent heat of accumulated rain from the rate of energy storage,
combining trends in precipitable water and heat-capacity-weighted temperature. A second
estimate uses evaporation, retains instantaneous products in level heating and fits a trend
to stored energy less the trapezoidal time integral of the inputs. The two estimates thus
differ in their treatment of water storage, sampling and time weighting.

The [lab equilibrium criterion](../worldlab/cm1_rce_read.py) applies absolute limits to
storage below the highest level with at least 1% mean cloud cover beneath the damping layer,
the evaporation–rain residual, and seven changes from the first 30 days to the second. Both
halves share the same cold levels and level of maximum cold cloud fraction. A run
qualifies once all nine limits are satisfied together on a decision date—day 470 and every
60 days thereafter through day 830, the predeclared limit of 420 additional days—while
intermediate windows diagnose variability and a pass triggers a further ten days for a
separate optical comparison. Because these tests fix sea temperature under steady
illumination, the ocean and global climate can respond on different time scales.

### Matched budgets

Every entry below is reported in W/m², comparing the
[original and retention-only windows](open_moon_trials.md) against the two new integrations
started from the same initial state.

| Days 410–470 | Microphysics excess | Column residual | Integrated-input trend |
|---|---:|---:|---:|
| Original | +12.019 | +14.715 | +15.125 |
| Retention only | +0.294 | +0.183 | +1.309 |
| Joint advection and retention | +0.289 | −0.303 | +1.475 |
| Joint advection and mixing | +0.288 | −0.950 | +1.229 |

### Atmospheric adjustment

All energy rates below are in W/m², with the joint-mixing run combining joint advection,
joint vertical mixing and ordinary settling, and the retention run pairing joint advection
with the previous minimum-count rule.

| Run | Days | Passed | Storage below cloud top | Evaporation less rain | Column residual | Integrated-input trend | Rain, mm/day |
|---|---:|---:|---:|---:|---:|---:|---:|
| Joint mixing | 410–470 | 1/9 | −19.90 | −3.22 | −0.95 | +1.23 | 0.862 |
| Joint mixing | 470–530 | 2/9 | −7.29 | −3.75 | −1.11 | +2.70 | 0.969 |
| Joint mixing | 530–590 | 7/9 | −1.30 | −2.01 | +1.66 | +3.32 | 1.021 |
| Joint mixing | 590–650 | 5/9 | −3.85 | −1.06 | +3.57 | +3.10 | 0.978 |
| Joint mixing | 650–710 | 6/9 | −0.60 | −1.30 | +2.21 | +3.48 | 1.032 |
| Joint mixing | 710–770 | 6/9 | +0.07 | −0.16 | +4.19 | +3.49 | 0.999 |
| Joint mixing | 770–830 | 9/9 | −1.76 | −1.41 | +0.75 | +3.32 | 1.059 |
| Retention | 410–470 | 1/9 | −17.57 | −2.92 | −0.30 | +1.48 | 0.855 |
| Retention | 470–530 | 4/9 | −4.71 | −3.81 | +1.06 | +3.01 | 0.983 |
| Retention | 530–590 | 7/9 | −4.74 | −1.86 | +1.83 | +2.85 | 0.969 |
| Retention | 590–650 | 6/9 | −2.94 | −1.00 | +0.89 | +3.11 | 1.012 |
| Retention | 650–710 | 9/9 | +0.32 | +0.40 | +3.20 | +3.42 | 1.029 |

Joint mixing satisfied all nine conditions over days 770–830 and retention over days 650–710,
with the ten days following each qualifying window supplying a separate sample for radiation.
Intermediate windows—overlapping their neighbours by 50 days and therefore diagnosing
sensitivity to the sampling dates—also passed at days 670, 690, 730 and 810 under joint
mixing and at days 610, 640, 660 and 670 under retention.

The table below lists the final scheduled checks, where peak-level temperature refers to the
level of maximum cold cloud fraction and mean temperature is mass weighted beneath the
damping layer.

| Criterion | Absolute limit | Joint mixing, days 770–830 | Retention, days 650–710 |
|---|---:|---:|---:|
| Energy storage, W/m² | 3 | −1.764 | +0.315 |
| Water balance, W/m² | 3 | −1.415 | +0.398 |
| Column water, % | 1 | +0.035 | +0.255 |
| Mean air temperature, K | 0.15 | −0.094 | −0.025 |
| Peak-level temperature, K | 0.5 | −0.257 | −0.120 |
| Infrared effect, W/m² | 2 | +0.638 | +0.505 |
| Solar effect, W/m² | 2 | −0.443 | −0.143 |
| Cold ice path, % | 10 | −1.734 | −1.253 |
| Peak cloudy share, percentage points | 5 | −1.754 | −2.219 |

### Conditions in the two qualifying windows

Because these domain means come from the three-hour diagnostics, their sampling differs from
that of the paired radiation columns analyzed below. Although joint mixing qualified 120
model days later than retention, the two runs followed different weather trajectories from
the same initial state, so the timing alone leaves the effect of either change on the rate
of adjustment unmeasured.

| Domain mean | Joint mixing | Retention |
|---|---:|---:|
| Temperature below the damping layer, K | 250.943 | 251.200 |
| Precipitable water, kg/m² | 246.41 | 249.35 |
| Rain, mm/day | 1.059 | 1.029 |
| Cold ice path, g/m² | 435.14 | 421.99 |
| Solar cloud effect at the top, W/m² | −30.87 | −30.06 |
| Infrared cloud effect at the top, W/m² | +39.83 | +40.03 |
| Net cloud effect at the top, W/m² | +8.95 | +9.96 |
| Net cloud effect at the surface, W/m² | −22.65 | −22.09 |

In the joint-mixing run, clouds reduced the net energy received by the sea while increasing
that received by the ocean and atmosphere together because infrared trapping at the top
exceeded the accompanying loss of sunlight. Over the same window, the column energy residual
was +0.750 W/m² under the rain convention and +3.316 W/m² using integrated inputs, a spread
limiting the precision of the full-column budget in this interval to several W/m².

### Sensitivity to interval length

Fixing each run's final decision date while shifting the start date back tests how window
length affects the diagnostics, with storage and both radiation changes expressed in W/m²
and each change comparing equal halves of the stated interval. Because the longer periods
incorporate more of the initial adjustment and identify the level of peak cloud fraction
anew, only the 60-day interval is evaluated by the stopping rule.

| Run | Days to final decision | Storage | Mean temperature change, K | Solar change | Infrared change | Cold ice change, % |
|---|---:|---:|---:|---:|---:|---:|
| Joint mixing | 60 | −1.764 | −0.094 | −0.443 | +0.638 | −1.73 |
| Joint mixing | 120 | −1.088 | −0.075 | −0.913 | +0.375 | +6.97 |
| Joint mixing | 180 | −0.759 | −0.050 | +0.669 | −1.569 | −7.32 |
| Retention | 60 | +0.315 | −0.025 | −0.143 | +0.505 | −1.25 |
| Retention | 120 | −0.942 | −0.065 | +0.864 | +0.164 | +6.44 |
| Retention | 180 | −1.643 | −0.146 | −0.493 | +1.594 | +7.62 |

## Predicting the optical areas of cloud ice and snow

The [particle calculation](../worldlab/cloud_particles.py) calibrates on three older sets of
2,560 atmospheric columns from Morrison on days 290–300 and from NSSL under the original and
retention rules on days 410–420. All predictors were fixed and their hashes recorded before
the new radiation comparisons were read. Because the fits use only condensate paths, model
particle sizes and thermodynamic state, radiative effects and any desired climate surface
temperature remain outside the fit.

### What the prediction uses

CM1 supplies its Rapid Radiative Transfer Model for General Circulation Models (RRTMG) with
paths of liquid, cloud ice and falling snow, adjusting the snow input for the optical size
limit. The inferred snow mass and radius therefore describe the optical input and differ
from a census of precipitation particles.

For a path *p* in g/m² and effective radius *r* in µm, the area measure *p/r* scales with
projected area at fixed particle density and shape. In each cloudy layer, the reduction
accumulates the three species masses and two frozen area measures, passing ExoPlaSim the
effective radius (*p*ᵢ + *p*ₛ) / (*p*ᵢ/*r*ᵢ + *p*ₛ/*r*ₛ) with subscripts for cloud ice and
snow. That harmonic radius preserves the inverse-radius moment in the two-band scheme while
leaving the scattering laws and liquid treatment unchanged.

Separate tables were fitted on the 61 native layers and after pressure-overlap remapping to
the global model's 15 layers, where the remap sums each species and inverse-radius moment
along the actual cloudy ray. Each layer's approximate thickness is
R T (1 + 0.608 q) Δσ / (g σ) for specific humidity *q* and normalized pressure σ. Sampled
masses and areas are accumulated in the nearest cell of a grid spanning 160 to 310 K at 5 K
spacing and base-ten log total in-cloud condensate concentration in g/m³ from −10 to 1 at
half-decade spacing, weighted by the fraction of spectral points sampling that ray.
Smoothing the five sums with a Gaussian of standard deviation one grid interval in each
direction and normalizing each by total condensate yields tables evaluated by bilinear
interpolation with constant edge values, estimating conditional moments of the archived size
distributions.

In the size-only test, the calculation retains the [earlier mixed-phase law](open_moon_trials.md)
and partitions its frozen mass between cloud ice and snow in the fitted proportions while
preserving each species' ratio of area to mass. A separate test also takes the liquid
fraction from the table. Because both pair the original global-model water calculation with
cloud fractions interpolated from CM1, they isolate optical properties at a supplied
occurrence against the original reference switch assigning the whole layer to ice below
235.15 K.

### What the other comparisons measure

Using only the target column's 15 temperatures and specific humidities, the independent
estimate of amount and cloud cover retrieves at each level the 32 nearest archived band
records in coordinates of temperature scaled by 5 K and natural log of specific humidity.
Adjacent levels contribute at half the coordinate scale, with the edge level repeated at
each end. Because both radiation bands can supply records from the same atmospheric column,
fractional cover is estimated by averaging their cloudy shares and in-cloud path from the
ratio of mean layer path to mean share—assigning zero path where the share vanishes—testing
how well that estimate transfers within the prescribed marine box.

A sequence of controls supplies progressively more information from CM1: actual masks and
total condensate isolate phase and size, adding the frozen fraction isolates size alone, and
supplying both frozen areas measures what remains once particle inputs agree. On the
15-level grid those controls still include vertical aggregation, the global model's optical
laws and its radiative transfer, whereas native-grid calculations use the original pressure
profiles and plane-parallel transfer with the 15-level correction tables omitted. Their
differences from the 15-level results therefore combine both the vertical grid and the
change in correction tables.

Every ten-day comparison pairs the same 2,560 atmospheric columns in both bands, averaging
each set of distinct cloudy rays by its multiplicities among 112 solar and 140 infrared
spectral points. The solar beam is 42.05° from vertical at 551.58 W/m² normal to the beam
over a sea of reflectance 0.08. In each model, the cloud effect is the change in downward net flux at the top when clouds
are included, and bias is ExoPlaSim minus CM1, so negative solar bias marks excess
reflection and positive infrared bias marks excess trapping. Because the other model serves as the
reference on paired inputs, agreement here would still require testing in a coupled climate.

### Particle areas on days 770–830

The table below reports harmonic radii—computed as the ratio of summed path to summed area
measure over the solar masks on the native pressure grid—with total path and frozen fraction
fixed at CM1 values in the size-only row.

| Native layer inputs, solar masks | Cloud ice, g/m² | Snow, g/m² | Cloud ice radius, µm | Snow radius, µm | Combined radius, µm |
|---|---:|---:|---:|---:|---:|
| CM1 | 21.24 | 24.84 | 54.27 | 130.00 | 79.12 |
| CM1 frozen fraction, fitted split and sizes | 20.14 | 25.94 | 60.16 | 130.00 | 86.24 |
| Fitted phase, split and sizes | 20.15 | 25.91 | 60.16 | 130.00 | 86.22 |

Whereas the temperature table alone gave a combined radius of 36.09 µm, predicting separate
frozen areas lowered the mean vertically summed absolute error in frozen path per unit
radius from 0.7008 to 0.1199 g/(m² µm). At fixed total path, using the fitted phase likewise
reduced the column-summed mean absolute layerwise frozen mass error from 1.626 g/m² under
the earlier mixed-phase law to 0.452 g/m².

### Radiation on the same columns

Over days 770–830, CM1's mean solar and infrared cloud effects were −30.85 / +39.86 W/m².
All table entries are in W/m² with mean absolute errors taken over paired columns on 15
layers unless labelled otherwise, and the first four rows share the same cloud cover
interpolated from CM1.

| Cloud input | Solar bias | Infrared bias | Net bias | Solar absolute error | Infrared absolute error |
|---|---:|---:|---:|---:|---:|
| Global water estimate, 235.15 K switch | −37.81 | +49.43 | +11.62 | 44.09 | 52.30 |
| Global water estimate, mixed phase, temperature radius | −22.69 | +47.78 | +25.09 | 32.40 | 50.95 |
| Same phase, separate sizes | +2.40 | +2.02 | +4.42 | 21.70 | 24.93 |
| Separate sizes and fitted phase | +3.90 | +1.96 | +5.86 | 21.08 | 24.90 |
| Thermodynamic estimate of occurrence and amount, fitted phase and sizes | −105.23 | +82.56 | −22.68 | 108.80 | 84.10 |
| CM1 masks, global water estimate, fitted phase and sizes | −16.30 | +25.63 | +9.34 | 30.04 | 35.26 |
| CM1 masks and total paths, mixed phase, temperature radius | −32.58 | +25.16 | −7.42 | 32.59 | 25.17 |
| CM1 masks and total paths, mixed phase, separate sizes | −7.81 | +7.37 | −0.44 | 10.91 | 8.30 |
| CM1 masks and total paths, fitted phase and sizes | −6.68 | +7.14 | +0.46 | 9.92 | 8.10 |
| CM1 masks, paths and phase, separate sizes | −6.58 | +7.13 | +0.55 | 9.86 | 8.09 |
| CM1 masks, paths, phase and sizes | −8.93 | +8.65 | −0.27 | 9.54 | 8.73 |
| 61 layers, CM1 masks and total, mixed phase, temperature radius | −25.15 | +17.73 | −7.43 | 25.23 | 17.74 |
| 61 layers, CM1 masks and total, fitted phase and sizes | −1.32 | +2.70 | +1.39 | 7.15 | 4.72 |
| 61 layers, CM1 masks, paths and phase, separate sizes | −1.21 | +2.69 | +1.48 | 7.15 | 4.71 |
| 61 layers, CM1 masks, paths, phase and sizes | −2.95 | +3.99 | +1.05 | 5.42 | 4.17 |

Across the solar masks, the mean total optical path was 62.31 g/m² in CM1 against
25.46 g/m² from the global water estimate, yielding a column-summed absolute layerwise path
difference averaging 53.86 g/m². Even when actual masks, total paths and particle sizes all
come from CM1, a residual column error persists, so the next two controls separate the
contributions of vertical aggregation and the radiation correction tables.

### Separating the cloud amount, overlap and radiation tables

A further sequence on days 770–830 retains the fitted phase and sizes on the 15-layer grid,
reporting solar / infrared pairs in W/m² while evaluating each predicted radius and phase
at the water amount used in that row. The first two rows apply the global water calculation,
and actual layer cover denotes the fraction of CM1 spectral rays containing cloud after
remapping.

| Input | Mean absolute errors | Mean signed change from preceding row |
|---|---:|---:|
| Interpolated cover | 21.08 / 24.90 | — |
| Actual layer cover | 30.02 / 35.28 | −20.12 / +23.69 |
| Actual masks, including their vertical overlap | 30.04 / 35.26 | −0.07 / −0.01 |
| Same masks and mean in-cloud amount in each layer | 10.08 / 8.81 | +9.39 / −17.59 |
| Same masks and the amount on each ray | 9.92 / 8.10 | +0.23 / −0.91 |

At fixed layer cover, changing vertical overlap alone shifted the solar and infrared effects
by only 0.09 / 0.06 W/m² in mean absolute magnitude. Supplying each layer's mean in-cloud
amount—the ray-averaged total layer path per unit cloudy share—then shifted them by
22.74 / 32.60 W/m², and pairing that amount with the layer shares alone gave mean absolute
errors of 10.07 / 8.81 W/m². Together, these rows distinguish the effect of vertical water
placement from the much smaller effect of aligning clouds along individual rays.

In a separate control supplying all particle paths, masks, phase and sizes from CM1, moving
from 61 to 15 layers with both radiation correction tables off shifted mean cloud effects by
−2.43 / +0.85 W/m² via thermodynamic remapping and along-ray cloud aggregation. Switching the
tables on at 15 layers added a further shift of −3.55 / +3.81 W/m², isolating the tables on
this grid. Neither offset estimates an error in the full coupled system.

### Transfer between schemes and through time

Each entry below gives a solar / infrared pair in W/m², evaluating signed errors under the
same mixed-phase law for both radius predictions and pairing the thermodynamic estimate of
occurrence and amount with fitted phase and sizes in the final column. Whereas the first
three rows exclude the target's entire microphysics scheme during calibration, the remaining
rows use all three calibration sets, with early records sharing a restart with the NSSL
calibration trajectories and later records measuring transfer through adjustment.

| Withheld sample | Columns | Temperature radius | Separate sizes | Separate sizes, absolute error | Estimated occurrence and amount |
|---|---:|---:|---:|---:|---:|
| Morrison from NSSL | 2,560 | −19.46 / +31.09 | −4.80 / +3.34 | 11.66 / 12.35 | −2.81 / −23.20 |
| NSSL from Morrison | 2,560 | −24.39 / +40.02 | −3.16 / +6.04 | 30.28 / 32.14 | −144.32 / +80.23 |
| Retained NSSL from Morrison | 2,560 | −48.55 / +75.60 | −24.92 / +37.37 | 26.73 / 38.47 | −168.46 / +109.86 |
| Joint mixing, first ten days | 2,560 | −45.23 / +70.95 | −22.28 / +32.08 | 25.95 / 35.01 | −8.68 / +5.17 |
| Joint mixing, same days at 60 s | 2,560 | −44.45 / +69.20 | −21.57 / +31.12 | 26.83 / 35.79 | −7.10 / +3.17 |
| Joint mixing, first 60 days | 15,360 | −30.44 / +55.90 | −6.54 / +15.35 | 27.55 / 32.47 | +10.93 / −21.80 |
| Joint mixing, last decision | 15,360 | −22.69 / +47.78 | +2.40 / +2.02 | 21.70 / 24.93 | −105.23 / +82.56 |
| Joint mixing, following ten days | 2,560 | −22.35 / +46.05 | +3.23 / −0.63 | 20.52 / 23.16 | −112.30 / +78.87 |
| Retention, first 60 days | 15,360 | −27.75 / +50.48 | −4.97 / +11.28 | 25.19 / 29.31 | +11.17 / −23.09 |
| Retention, last decision | 15,360 | −23.44 / +48.15 | +1.68 / +2.16 | 20.37 / 23.33 | −48.81 / +50.41 |
| Retention, following ten days | 2,560 | −19.66 / +43.29 | +5.38 / −1.85 | 23.25 / 24.68 | −33.17 / +32.96 |

Over days 650–710, where the retention control satisfied the nine-part criterion, the 15,360
columns gave solar and infrared mean absolute errors of 20.37 and 23.33 W/m² with separate
sizes. Continuing the same trajectory over the following ten days reserved for comparison
yielded errors of 23.25 / 24.68 W/m², compared with 30.95 / 47.09 W/m² under the temperature
radius.

Across microphysics schemes, predicting occurrence and amount from temperature and humidity
produced large errors. In the original NSSL solar sample, the Morrison-calibrated lookup
estimated a column path of 1,874.6 g/m² against 64.8 g/m². On the sixth layer from the top
(σ = 0.5668), one Morrison record appeared in every target column's set of 32 neighbours and
all 2,560 sets drew from only 42 distinct records, concentrating heavy cloud from a few
columns across the domain. On days 770–830 of the joint-mixing run, the same estimator gave
a solar path of 538.63 g/m² against 62.31 g/m², leaving errors too large for a coupled test.

## Consequences for the comparison

For further study of this box, combining joint advection with joint mixing aligns condensate
mass and particle number before the ordinary settling check while leaving the default CM1
series unchanged. Ahead of adoption, the next transport checks are a separate test of cloud
boundary fluxes, resolution sensitivity of the size distributions and a water budget using
the prognostic air density across all dynamical stages. The two-moment comparison at lunar
and terrestrial gravities would then require fresh runs with the same transport.

Across both microphysics schemes, separate particle-area estimates lowered absolute mean
biases at a supplied cloud fraction, whereas overlap shifted fluxes far less in this box and
the thermodynamic occurrence estimator performed poorly across schemes. The next experiment
would therefore predict vertical water distribution from the condensate budget using
independent samples across several thermal states, while testing the radiation correction
tables against the same reference over a range of solar angles with both ice multipliers at
one. Because these calculations evaluate cloud fluxes at prescribed sea temperature, an
equilibrium surface-temperature response requires coupling the atmosphere to a responding
surface.

## Records and checks

* Built from the pinned upstream CM1 r22.0 archive, the lab series through patch 15, the
  optional study patches and the probes were compiled with GNU Fortran 15.2.0 using OpenMP,
  native optimization and four threads per run. Every ten-day block used six hashed restart
  files, and the analysis verified step sequences, file digests and 80 three-hour
  diagnostics per block while reproducing the earlier 60-day equilibrium and trend
  calculations from their archived inputs.
* The [transport regression](../../python/climate/tests/test_joint_transport.py) checks the
  compiled kernels against known fluxes and an independent tridiagonal solution. After
  moving the index bounds check ahead of the cloud source check, repeating days 410–420
  matched 184 of 186 recorded files byte for byte and matched both radiation streams once
  sorted by time and location. The checked-in advection patch omits trailing spaces on blank
  context lines and produces the same source digest as the build.
* The [particle tests](../tests/test_cloud_particles.py) verify harmonic size, phase,
  normalization, interpolation and clear layers. Using the lab ExoPlaSim series through
  patch 27 and the [study phase patch](../../models/exoplasim/patches/studies/cloud-phase.patch),
  the off-line drivers reproduced archived effects for the original, mixed and supplied-size
  controls across all three calibration sets to 10⁻⁸ W/m².
* The [record](../validation/open_moon_transport.json) identifies builds, code, inputs,
  calibration arrays, paired samples, windows and summary tables. The compute machine stores
  the full runs under `agents/lunar_transport_20261212_ahkPfgGI`, while the local research
  drive stores the analysis, reduced records and figures under
  `agents/lunar_transport_reading_20261212`. All comparisons are numerical tests on the
  stated configuration.
