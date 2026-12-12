# Particle transport and cloud radiation on the Open Moon

12 December 2026 · [Numerical record](../validation/open_moon_transport.json) · [Previous trials](open_moon_trials.md)

**Joint advection and mixing removed the large transfer of condensed water to vapor in the lunar box.**
During days 410–470 the microphysical heat excess fell from +12.019 to +0.288 W/m²
with CM1's ordinary settling physics. Over the same interval the column energy residual
fell from +14.715 to −0.950 W/m². The air was still cooling.
With both transport changes the run passed all nine criteria at day 830. The separate comparison with joint
advection and condensate retention passed all nine criteria at day 710.

**Predicting separate optical areas for cloud ice and snow reduced the mean absolute
errors in the solar and infrared cloud effects from 32.40 and 50.95 to 21.70 and 24.93 W/m².**
These are the 15,360 paired columns from days 770–830 with joint mixing,
using the global model's estimate of water amount, the same mixed-phase law and cloud
occurrence interpolated from CM1. With the actual CM1 masks and paths and a prediction
of phase as well as sizes, the errors were 9.92 and 8.10 W/m². At fixed cover the later controls attributed a much larger change in flux to the
amount in each cloudy layer than to overlap of the layers. With cover interpolated
from CM1, the net cloud-effect bias fell from +25.09
to +4.42 W/m² when only particle size changed.

## The experiment

The [original heat imbalance](cold_cloud_step3.md#12-results-of-11-december-2026)
occurred in Cloud Model 1 (CM1) with the National Severe Storms Laboratory (NSSL) two-moment
scheme under lunar gravity. In the [follow-up replay](open_moon_trials.md), the last scalar
update often left rain mass with a negative particle count. CM1 set the count to zero.
The settling routine then converted the rain to vapor, leaving air temperature unchanged.
Retaining the water during settling and estimating a new count reduced the resulting energy
error. The tests below examine what happens if mass and count travel together in the first place.

The comparisons start at day 410 of the same lunar run, with the same six restart files,
a 300 K prescribed sea, gravity of 1.62421067065339 m/s² and 400 ppm carbon dioxide.
The periodic box has 32 by 32 cells at 6 km spacing and 61 stretched layers. The time step
adjusts up to 120 s. A second ten-day sample for each long experiment has a 60 s ceiling.
Both include 80 sets of domain means at three-hour spacing. The global-model radiation
calculations keep the ice path and radius multipliers at one.

### Resolved transport

In the last Runge–Kutta stage the [joint transport patch](../../models/cm1/patches/studies/joint-transport.patch)
reconstructs condensate mass fluxes with CM1's fifth-order weighted essentially nonoscillatory
scheme. Fluxes against the air motion are discarded. Each donor distributes its mass over
six faces and a retained portion, scaling the outgoing fractions together when their sum
would exceed 0.999999. The same fractions transport number for cloud water, rain, cloud ice,
snow and graupel, and volume for graupel. Thus a donor's size ratio has first-order spatial
accuracy even though CM1 reconstructs mass with a higher-order scheme. Count or volume in
a donor with zero mass follows the dry air. The [implementation notes](../../models/cm1/README.md#joint-transport-of-condensate-and-particle-number-two-optional-studies-after-patch-15)
specify the configuration limits.

The dry carrier starts from base density times relative layer thickness. Its six-face
transfers have the same donor limit. The recipient mixing ratio equals the particle
total received and retained divided by its new carrier. Every twelfth step I summed each
of the eleven transported fields with these weights and divided the absolute difference by
the sum of the absolute input amounts, with a floor of 10⁻³⁵ for an empty field. I repeated
the sum with the original density weights at both ends. In divergent flow the second
comparison includes the change in the carrier. CM1 computes the thermodynamic density
separately, so water and energy over a full step require their own checks.

### Boundary-layer mixing

The first ten days with joint advection and ordinary settling left 59,766 transfers at a
condensate mixing ratio of at least 10⁻⁸ kg per kg dry air. All involved droplets. Their
combined water path was 0.06733 kg/m². In the 600 sampled steps, 4,959 cells with this
much water had zero droplet count after the other tendencies were added. The corresponding
count after advection alone was zero. A location can contribute on many steps.

With `ipbl = 2`, the simple boundary-layer routine calls `turbsz` for droplet and cloud-ice
mass. The corresponding counts lack this exchange. I therefore added a second experiment,
keeping the ordinary settling rule. The [mixing patch](../../models/cm1/patches/studies/cloud-mixing.patch)
applies a common implicit operator to each mass and number pair after advection. For layer
weight *w* = ρ/mₕ and interior conductance *a* = Kₕρᶠmᶠ/Δz², the diagonal of the tridiagonal
matrix is *w* + Δt(*a* below + *a* above), the two off-diagonal entries are −Δt times
the respective conductances, and the right side is *w* times the advected concentration.
The density ρ and face density ρᶠ, eddy diffusivity Kₕ and grid metrics come from the
boundary-layer call. Δz is the nominal grid spacing. The four cloud fields have zero
flux through the two exterior faces. The previous `bcturbs = 2` calculation extrapolated
the first and last interior fluxes. The experiment therefore changes the boundary condition
and order of operations as well as the treatment of number. The old optional tendency output
would describe the preliminary solve and stays off.

The two long runs compare joint advection with condensate retention against joint advection
and joint mixing with ordinary settling. Their difference includes both changes. The short
run with joint advection alone isolates each change over the first ten days. All use the
same archived reference for the initial state. The experiments with ordinary settling directly
test how much water the original settling routine still returns to vapor.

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

Return is the change in vapor energy at the settling cutoffs. With joint mixing the
120 s and 60 s ceilings gave rain rates differing by 0.053 mm/day.
The weather diverged between these runs. The comparison measures sensitivity over ten
days and leaves the converged rain rate open.

### Conservation and particle consistency through day 840

In 26,095 samples from the run with joint mixing, I found zero negative fields
after advection or after the subsequent exchange and zero cases of a nonpositive count
with at least 10⁻⁸ kg/kg of condensate. The largest relative errors were
5.64e-08 for the transported moments and 5.75e-08
for the four cloud fields during vertical exchange. With the original weights at both
ends, the largest single absolute fractional change of any tracer was
2.270%, and the largest mean absolute change by tracer
was 0.0222%. These checks concern two
substeps with different density weights.

The original settling check found zero transfers at or above the recording threshold. Across 313,139 steps including traces,
the energy change from settling transfers averaged 1.003e-06 W/m².
The microphysical water residual averaged −0.000271 mm/day.
In the retention comparison, 259,803 cell steps out of
683,951,640 with substantial mass lacked a count after the source
update. The subsequent retention rule reconstructs missing counts. This explains why the retention comparison can have very little energy error even
when the mixing step leaves the droplet count at zero.

## Energy, water and equilibrium

I summed the heat and water terms of every microphysics step, using the same [step accounting](open_moon_trials.md#the-whole-column-test)
as in the earlier study. Heat excess is sensible heating plus change in vapor energy less
the signed contributions from changes of ice phase. The step water residual sums the changes
in vapor, liquid and frozen mass plus fallout. The transfer to vapor includes traces below
the threshold for recording individual cells.

For the separate column check I used 480 three-hourly domain means per 60 days. The
residual designated [C32](../../notes/defect_log.md) subtracts the radiative heating
of the levels, surface sensible heating and latent heat of accumulated rain from the
rate of energy storage. Storage includes the trend in precipitable water and the trend
in heat-capacity-weighted temperature. A second estimate uses evaporation, retains
the instantaneous products in level heating and fits a trend to stored energy less
the time integral of the inputs, with trapezoidal integration. These estimates differ
in treatment of water storage, sampling and time weighting.

The [lab equilibrium criterion](../worldlab/cm1_rce_read.py) uses absolute limits
on storage below the highest level with at least 1% mean cloud cover beneath the
damping layer, the evaporation–rain residual, and seven changes from the first 30 days
to the second. The same cold levels and level of maximum cold cloud fraction apply
to both halves. A run qualifies when all nine limits hold together. The decision
dates are day 470 and every 60 days thereafter through day 830, the predeclared
limit of 420 additional days. Windows ending between those dates diagnose variability.
On a pass the protocol takes a further ten days for a separate optical comparison.
These are tests at fixed sea temperature under steady illumination. The ocean and the
global climate can respond on different time scales.

### Matched budgets

All entries below use W/m². The [original and retention-only windows](open_moon_trials.md)
share their initial state with the two new integrations.

| Days 410–470 | Microphysics excess | Column residual | Integrated-input trend |
|---|---:|---:|---:|
| Original | +12.019 | +14.715 | +15.125 |
| Retention only | +0.294 | +0.183 | +1.309 |
| Joint advection and retention | +0.289 | −0.303 | +1.475 |
| Joint advection and mixing | +0.288 | −0.950 | +1.229 |

### Atmospheric adjustment

All energy rates below use W/m². Joint mixing includes joint advection and retains ordinary
settling. Retention includes joint advection and the previous minimum-count rule.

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

Joint mixing met all nine conditions over days 770–830. The next ten days supply a separate sample for radiation. Retention met all nine conditions over days 650–710. The next ten days supply a separate sample for radiation. Intermediate windows also passed at days 670, 690, 730, 810 with joint mixing and at days 610, 640, 660, 670 with retention.
Such windows overlap their neighbours by 50 days. Their occurrence diagnoses sensitivity to
the sampling dates.

The last scheduled checks appear below.
Peak-level temperature refers to the level of maximum cold cloud fraction. Mean temperature
is mass weighted beneath the damping layer.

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

These domain means come from the three-hour diagnostics. They differ in sampling
from the paired radiation columns below. Joint mixing qualified 120 model days
later than retention. The runs followed different weather from the same initial
state, so the timing alone gives no estimate of the effect of either change
on the rate of adjustment.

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

For the run with joint mixing the clouds reduced the net energy received by the sea
while increasing that received by the ocean and atmosphere together. The infrared effect at
the top exceeded the loss of sunlight there. In the same window the column energy
residual was +0.750 W/m² using the rain convention
and +3.316 W/m² using integrated inputs. The difference between these estimates limits the
precision of the full-column budget to several W/m² in this interval.

### Sensitivity to interval length

For each run I held the final decision date fixed and moved the start date back.
Storage and both radiation changes use W/m². Each change compares equal halves
of the stated interval. The longer periods include more of the initial adjustment,
and the level of peak cloud fraction is identified anew. Only the 60-day
interval enters the stopping rule.

| Run | Days to final decision | Storage | Mean temperature change, K | Solar change | Infrared change | Cold ice change, % |
|---|---:|---:|---:|---:|---:|---:|
| Joint mixing | 60 | −1.764 | −0.094 | −0.443 | +0.638 | −1.73 |
| Joint mixing | 120 | −1.088 | −0.075 | −0.913 | +0.375 | +6.97 |
| Joint mixing | 180 | −0.759 | −0.050 | +0.669 | −1.569 | −7.32 |
| Retention | 60 | +0.315 | −0.025 | −0.143 | +0.505 | −1.25 |
| Retention | 120 | −0.942 | −0.065 | +0.864 | +0.164 | +6.44 |
| Retention | 180 | −1.643 | −0.146 | −0.493 | +1.594 | +7.62 |

## Predicting the optical areas of cloud ice and snow

The [particle calculation](../worldlab/cloud_particles.py) uses three older sets of 2,560
atmospheric columns, from Morrison on days 290–300 and NSSL under the original and retention rules
on days 410–420. I fixed the predictors and recorded their hashes before reading the new
radiation comparisons. These fits use condensate paths, model particle sizes and thermodynamic
state. Radiative effects and the surface temperature of a desired climate play no part in the fit.

### What the prediction uses

CM1 supplies its Rapid Radiative Transfer Model for General Circulation Models (RRTMG)
with paths of liquid, cloud ice and falling snow. The snow input includes the adjustment
for the optical size limit. Consequently the inferred snow mass and radius describe the
optical input. They differ from a census of the precipitation particles.

For a path *p* in g/m² and effective radius *r* in µm the area measure is *p/r*. It is
proportional to projected area for fixed particle density and shape. For each cloudy
layer I accumulated three masses and the two frozen area measures. The effective radius
passed to ExoPlaSim is (*p*ᵢ + *p*ₛ) / (*p*ᵢ/*r*ᵢ + *p*ₛ/*r*ₛ), with subscripts for
cloud ice and snow. This preserves the inverse-radius moment in the two-band scheme.
It leaves the scattering laws and the treatment of liquid unchanged.

I fitted separate tables on the 61 native layers and after pressure-overlap remapping
to the global model's 15 layers. The remap sums each species and each inverse-radius
moment along the actual cloudy ray. A layer's approximate thickness is
R T (1 + 0.608 q) Δσ / (g σ), with specific humidity *q* and normalized pressure σ.
The two coordinates are temperature from 160 to 310 K at 5 K spacing and the base-ten
logarithm of total in-cloud condensate concentration in g/m³ from −10 to 1 at half-decade
spacing. The sampled masses and areas enter the nearest grid cell with weights given by
the fraction of spectral points sampling that ray. I smoothed the five sums with a Gaussian
of standard deviation one grid interval in each direction and divided each by total
condensate. Prediction uses bilinear interpolation, holding the edge values beyond
the grid. The method estimates conditional moments of the archived size distributions.

In the size-only test I kept the [earlier mixed-phase law](open_moon_trials.md) and divided
its frozen mass between cloud ice and snow in the fitted proportions, preserving each
species' ratio of area to mass. A separate test also takes the liquid fraction from the
table. Both use the original global-model water calculation and cloud fractions interpolated
from CM1, so they test optical properties at a supplied occurrence. The original reference
switch assigns the whole layer to ice below 235.15 K.

### What the other comparisons measure

The independent estimate of amount and cloud cover uses only the target's 15 temperatures
and specific humidities. For each level I found the 32 nearest archived band records
in temperature divided by 5 K and natural log of specific humidity. The adjacent levels
enter with half the coordinate scale, repeating the edge level at each end. The two
radiation bands can contribute records of the same atmospheric column. Averaging their
cloudy shares and dividing mean layer path by mean share estimates fractional cover and
in-cloud path. A zero share gives zero path. This comparison tests the transfer of that
estimate within the prescribed marine box.

The controls supply progressively more information from CM1. Actual masks and total
condensate isolate the phase and size estimates. Supplying the frozen fraction as well
isolates size. Supplying both frozen areas measures what remains when particle input
agrees. On the 15-level grid the controls still include vertical aggregation, the
global model's optical laws and its radiative transfer. Native-grid calculations use
the original pressure profiles and plane-parallel transfer, with the 15-level correction
tables omitted. Their differences from the 15-level results therefore include both
the grid and the change in correction tables.

Every ten-day comparison pairs the same 2,560 atmospheric columns in both bands.
I averaged each set of distinct cloudy rays with its multiplicities among 112 solar
and 140 infrared spectral points. For each model the cloud effect is the change in
downward net flux at the top when clouds are included. Bias is ExoPlaSim minus CM1,
so negative solar bias means excess reflection and positive infrared bias means excess
trapping. The beam is 42.05° from vertical at 551.58 W/m² normal to the beam, over
a sea of reflectance 0.08. The reference is the other model's calculation on paired
inputs. Success here would still require testing in a coupled climate.

### Particle areas on days 770–830

These are harmonic radii, calculated as the ratio of summed path to summed area measure
over the solar masks on the native pressure grid. For the size comparison I held the
total path and frozen fraction at CM1 values.

| Native layer inputs, solar masks | Cloud ice, g/m² | Snow, g/m² | Cloud ice radius, µm | Snow radius, µm | Combined radius, µm |
|---|---:|---:|---:|---:|---:|
| CM1 | 21.24 | 24.84 | 54.27 | 130.00 | 79.12 |
| CM1 frozen fraction, fitted split and sizes | 20.14 | 25.94 | 60.16 | 130.00 | 86.24 |
| Fitted phase, split and sizes | 20.15 | 25.91 | 60.16 | 130.00 | 86.22 |

The temperature table alone gives a combined radius of 36.09 µm.
The mean of the vertically summed absolute errors in frozen path divided by radius
fell from 0.7008 to 0.1199 g/(m² µm) with the separate predictions.
Using the fitted phase at fixed total path gave a mean absolute layerwise frozen
mass error summed over the column of 0.452 g/m², compared
with 1.626 g/m² for the earlier mixed-phase law.

### Radiation on the same columns

CM1's mean solar and infrared effects were −30.85 / +39.86 W/m² over
days 770–830. All table entries are in W/m², with mean absolute errors taken
over paired columns. Rows use 15 layers unless labelled otherwise. The first four
use the same cloud cover interpolated from CM1.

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

The mean total optical path over the solar masks was 62.31 g/m²
in CM1 and 25.46 g/m² from the global water estimate. The
absolute layerwise path difference summed over a column averaged
53.86 g/m². With the actual masks and total paths the
error in a typical column remains even when all sizes come from CM1. The next two controls separate
vertical aggregation and the radiation correction tables.

### Separating the cloud amount, overlap and radiation tables

A further calculation on days 770–830 keeps the fitted phase and sizes.
All errors below are solar / infrared pairs in W/m² on the 15-layer grid. The first
two rows use the global water calculation. The actual layer cover is the fraction
of CM1 spectral rays containing cloud after remapping. Each predicted radius and phase
is evaluated at the water amount used for that row.

| Input | Mean absolute errors | Mean signed change from preceding row |
|---|---:|---:|
| Interpolated cover | 21.08 / 24.90 | — |
| Actual layer cover | 30.02 / 35.28 | −20.12 / +23.69 |
| Actual masks, including their vertical overlap | 30.04 / 35.26 | −0.07 / −0.01 |
| Same masks and mean in-cloud amount in each layer | 10.08 / 8.81 | +9.39 / −17.59 |
| Same masks and the amount on each ray | 9.92 / 8.10 | +0.23 / −0.91 |

At fixed layer cover the overlap change alone shifted the solar and infrared effects by
0.09 / 0.06 W/m² in mean absolute magnitude.
Supplying the layer's mean in-cloud amount then shifted them by
22.74 / 32.60 W/m². The mean in-cloud amount is total
layer path averaged over the rays divided by cloudy share. Using this amount with
the layer shares alone gave mean absolute errors of 10.07 / 8.81.
The two comparisons distinguish the effect of where the water occurs in the vertical
from the effect of aligning clouds along individual rays.

For a separate control I supplied all particle paths, masks, phase and sizes.
Moving from 61 to 15 layers with both radiation correction tables off shifted the
mean cloud effects by −2.43 / +0.85 W/m². Switching the
tables on at 15 layers shifted them by a further −3.55 / +3.81
W/m². The first change includes the remap of thermodynamic profiles and the
aggregation of cloud along each ray. The second isolates the tables on this grid.
Neither change estimates an error in the full coupled system.

### Transfer between schemes and through time

Each entry is a solar / infrared pair in W/m². Signed errors use the same mixed-phase
law for both radius predictions. The final column uses the estimate of occurrence and
amount from temperature and humidity and the fitted phase and sizes. The first three
rows exclude the target's entire microphysics scheme during calibration. The remaining
rows use all three calibration sets. The early records share a restart with the NSSL calibration trajectories. The later records measure transfer through the adjustment.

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

The retention control met the nine-part criterion for days 650–710.
On those 15,360 columns its solar and infrared mean absolute errors with
separate sizes were 20.37 and 23.33 W/m². In the next ten days reserved for this comparison
the corresponding errors were 23.25 / 24.68 W/m²
against 30.95 / 47.09 W/m² with the temperature
radius. The short sample continues the same trajectory.

Across schemes, predicted occurrence and amount could give very large errors. In
the original NSSL solar sample the estimated column path from Morrison was
1,874.6 g/m² against
64.8 g/m². On the sixth layer from
the top (σ = 0.5668) one Morrison record appeared in every target column's set
of 32 neighbours. All 2,560 such sets together used only 42 distinct records.
This reuse concentrates the influence of heavy cloud in a few columns. The same
estimator on days 770–830 of the joint-mixing run gave a solar path of
538.63 g/m² against 62.31 g/m². Its errors are
too large for a coupled test.

## Consequences for the comparison

For further study of this box, joint mixing and advection have the advantage that
the mass and number agree before the ordinary settling check. The default CM1
series remains unchanged. For adoption the next transport checks are a separate
test of the cloud boundary fluxes, resolution sensitivity of the size distributions
and a water budget with the prognostic air density through all dynamical stages.
The two-moment comparison at lunar and terrestrial gravities would then need fresh
runs with the same transport.

Across the two microphysics schemes the particle area estimates reduced the absolute mean biases at a supplied cloud fraction. The next experiment would predict the vertical water distribution from the
condensate budget, with independent samples from several thermal states. The separate
overlap test gave much smaller changes in this box. The thermodynamic estimate alone
performed poorly across schemes. The correction tables also warrant testing against
the same radiation reference over a range of solar angles. Both
ice multipliers remain one. These calculations give cloud fluxes at prescribed
sea temperature. An equilibrium surface-temperature response requires coupling
the atmospheric calculation to a responding surface.

## Records and checks

* The pinned upstream archive is CM1 r22.0. The lab series through patch 15,
  the optional study patches and the probes were built with GNU Fortran 15.2.0,
  OpenMP, native optimization and four threads per run. Every ten-day block
  used six hashed restart files. The analysis checked the sequence of model steps,
  file digests and the 80 three-hour diagnostics per block. The earlier 60-day
  equilibrium and trend calculations were reproduced from their archived inputs.
* The [transport regression](../../python/climate/tests/test_joint_transport.py)
  compares the compiled kernels with known fluxes and an independent tridiagonal
  solution. After moving the index bounds check before the cloud source check,
  a repeat of days 410–420 matched 184 of 186 recorded files byte for byte. The two
  radiation streams matched byte for byte after sorting by time and location.
  The checked-in advection patch omits trailing spaces on blank context lines and
  produces the same source digest as the build.
* The [particle tests](../tests/test_cloud_particles.py) cover harmonic size, phase,
  normalization, interpolation and clear layers. The off-line drivers use the lab
  ExoPlaSim series through patch 27 and the [study phase patch](../../models/exoplasim/patches/studies/cloud-phase.patch).
  The original and mixed controls and the supplied-size calculations reproduced
  the archived effects on all three calibration sets to 10⁻⁸ W/m².
* The [record](../validation/open_moon_transport.json) identifies builds, code,
  inputs, calibration arrays, paired samples, windows and summary tables.
  The compute host geekom holds the full runs under
  `agents/lunar_transport_20261212_ahkPfgGI`. The local research drive holds
  the analysis, reduced records and figures under `agents/lunar_transport_reading_20261212`.
  All comparisons are numerical tests on the stated configuration.
