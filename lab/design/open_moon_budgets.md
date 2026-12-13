# Water, cloud radiation and ground cover on the Open Moon

**11 December 2026.** Although the [study at full light](settled_climate.md) found a mean surface temperature of 288.59 K in years 31–160 with the ice factors at one, its original test of settling remained unmet, so three further tests fixed those factors at one alongside carbon dioxide at 400 ppm.

* Two replays account for the water lost by the northern polar cap: although the dry and moist years reached
  similar water content at midyear, the wind then exported substantially more water in the dry case.
* On common cloudy columns, treating liquid-free snow and ice as frozen even in relatively warm layers
  reduced errors in both solar and infrared flux. A separate energy check located a return of condensate to
  vapor during particle settling in Cloud Model 1, whose transfer cost accounts for 8.79 W/m² of the 9.08
  W/m² ten-day heat excess at the original time step.
* Over identical initial plant cover, changing exposed soil and its darkening with moisture changed global
  temperature by 2.03 K in years 6–10; across years 31–40, the four mapped climates averaged 286.21–291.47 K
  while successive maps still differed over more than a fifth of land cells.

Building on these budgets, the [subsequent trials](open_moon_trials.md) tested condensate retention over 60
days, predicted phase on both microphysics schemes and compared two fixed maps from cooler climates.

[Numerical record and input identities](../validation/open_moon_budgets.json) ·
[Earlier cloud study](cold_cloud_step3.md) · [Land assumptions](land_albedo.md)

## 1. How the northern air dried after a moist first half

Following years of similar global surface temperature, year 71 began dry and year 118 moist over the north
pole, yet by midyear that ordering had reversed: the northern cap contained 99.77 kg/m² of vapor in year 71
and 97.59 kg/m² in year 118. By year end, those totals stood at 68.55 and 101.02 kg/m² respectively. **The
two caps separated again as the wind exported much more water in year 71,** whereas local evaporation
exceeded precipitation by almost the same amount in each case.

Repeating each year from its archived state on the original eight processes took about two minutes per
replay, recorded the moisture terms over all 17,160 steps of 1,800 s, and reproduced both ordinary output
and the final restart byte for byte. In this pair, selected after inspection, the northern hemisphere
emitted 211.62 and 207.75 W/m² of infrared while the globe gained −0.98 and +0.92 W/m² in years 71 and 118
respectively.

### The reversal at midyear

Splitting each year into halves after inspecting the time series shows that during the first 178.75 days the
wind imported 11.91 kg/m² into the cap in year 71 while exporting 14.92 kg/m² in year 118, erasing the
initial gap. Over the second half, wind export reached 40.74 kg/m² in year 71 against 7.90 kg/m² in year
118, a 32.84 kg/m² difference that accounts for 95% of the second half's 34.66 kg/m² difference in filtered
storage changes. Of the remaining 1.82 kg/m², diffusion supplied 0.77, projection onto retained spatial
modes supplied 0.82, and evaporation less precipitation supplied 0.23.

Because net transport is a small difference between much larger, oppositely directed flows, the layers below
were grouped after examining their second-half differences. Positive numbers denote import per unit area of
the five northern rows over the last 178.75 days in kg/m², and the pressure ranges refer to interfaces as
fractions of local surface pressure.

| Layers counted from the top | Pressure range | Year 71 | Year 118 | Difference |
|---|---|---:|---:|---:|
| 1–9 | 0–0.8382 | +195.17 | +232.82 | +37.64 |
| 10–12 | 0.8382–0.9410 | +39.84 | −41.73 | −81.58 |
| 13–15 | 0.9410–1 | −275.76 | −198.98 | +76.78 |
| Column | 0–1 | −40.74 | −7.90 | +32.84 |

Although year 71 exported an extra 76.78 kg/m² in the three lowest layers, flow reversal in the three layers
immediately above more than offset that difference, leaving the net export in year 71 dependent also on
receiving 37.64 kg/m² less from the remaining layers. Integrating to exactly 60° N yields corresponding
differences of +75.47, −77.35 and +33.44 kg/m² from the ground up.

### Wind and water contributions to the transport

Repeating both years again to accumulate northward wind, pressure-weighted humidity and their products at
each step reproduced both weather and restart files byte for byte. In the second half, changes in the mean
northward component of the wind accounted for +33.09 kg/m² of the year-118 advantage in moisture transport,
while the change in mean water content acted in the opposite direction and was nearly offset by extra import
associated with where and when winds encountered moist air.

| Change in import, second half, kg/m² | Mean wind | Mean water | Covariance over time | Covariance around latitude circles | Total |
|---|---:|---:|---:|---:|---:|
| Layers 1–9 | −10.70 | −8.25 | +6.71 | +49.87 | +37.64 |
| Layers 10–12 | −46.18 | −5.05 | −3.70 | −26.64 | −81.58 |
| Layers 13–15 | +89.97 | −7.30 | +4.19 | −10.08 | +76.78 |
| Whole column | +33.09 | −20.60 | +7.20 | +13.15 | +32.84 |

Averaging each variable first around latitude circles and then over time separates the mean product into
three pieces: the product of the two overall means, the covariance over time between the two zonal means,
and the time average of covariance around each circle. To decompose the change in the product of means, each
difference was multiplied by the two-year midpoint of the other variable, with the water term incorporating
surface-pressure variations. Evaluated with the same spectral divergence and area integral as the moisture
budget, the reconstructed total agreed with the first replay within 5 × 10⁻¹⁴ kg/m² for every layer, row and
output interval.

Whereas the lowest layers differed mainly in mean flow, both mean terms in layers 1–9 would have reduced
import in year 118, so the positive gain there came primarily from spatial covariance alongside a smaller
contribution from covariance over time. Because this decomposition includes both stationary and traveling
patterns, testing the mechanism requires examining the longitude and time structure of the flow above the
lowest six layers alongside the opposing near-surface flows, while this selected pair alone leaves the
origin and recurrence of the circulation change open.

### Water north of 60° N

Computed over the five Gaussian latitude rows centred north of 60° N with positive values adding water, the
first two rows below give instantaneous column amounts and the remaining rows report annual rates in mm/day
of liquid water equivalent, with the final column subtracting year 71 from year 118.

| Quantity | Year 71 | Year 118 | Difference |
|---|---:|---:|---:|
| Initial vapor, kg/m² | 75.431 | 99.344 | +23.913 |
| Final vapor, kg/m² | 68.553 | 101.019 | +32.466 |
| Horizontal transport by the wind | −0.08063 | −0.06384 | +0.01679 |
| Horizontal diffusion | +0.04503 | +0.04226 | −0.00277 |
| Evaporation less precipitation | +0.02036 | +0.02152 | +0.00116 |
| Effect of projecting the local tendencies onto the retained modes | −0.00405 | +0.00493 | +0.00898 |
| Change in storage, including the time filter | −0.01929 | +0.00487 | +0.02416 |

Because the model represents the atmosphere with spherical harmonics truncated at total degree 21,
subtracting the local grid moisture tendency from its value after conversion to those modes and back
isolated a projection difference that changed sign between the two years and exceeded half the wind-export
difference at this boundary. Vertical advection and the correction for negative humidity redistributed water
among layers, with the correction able to draw on the rest of the latitude row and then on the globe. In
these replays, however, the vertically integrated correction averaged less than 5 × 10⁻¹⁵ mm/day in absolute
value in every latitude row and output interval, while precipitation includes snow in liquid water
equivalent.

**A check on the boundary.** Because the five rows cover a cap extending to 60.95° N, integrating the
degree-21 zonal means from exactly 60° N to the pole using 12-point Gaussian quadrature in the sine of
latitude served as a boundary check, yielding wind exports of 0.09079 and 0.08074 mm/day alongside storage
changes of −0.01894 and +0.00493 mm/day. Although the ordering survives this shift in boundary, the balance
between transport terms depends on latitude; restricting the domain to rows north of 65° N, for example,
yields net wind import in both years.

**Why the saved winds were misleading.** Multiplying saved winds by reconstructed humidity across the
interior 118 of 120 records per year in the [earlier calculation](settled_climate.md) implied exports across
60° N of 0.450 and 0.620 mm/day. By contrast, multiplying instantaneous wind and pressure-weighted humidity
before averaging over those same intervals and interpolating at the same latitude gives 0.080 and 0.074
mm/day, or 0.070 and 0.059 mm/day with endpoints included. Because multiplying archived fields omits joint
variation within the 71.5-hour intervals and uses the retained humidity of defect A10, the replay budget
relies on the model's spectral divergence directly.

### Moisture aloft

Within individual upper layers, the correction for negative humidity plays a major role: across the five
uppermost layers down to half the surface pressure, it supplied 0.106 and 0.165 mm/day in the two years
against net storage changes of only +0.00060 and +0.00063 mm/day. Over that same column, large-scale
condensation removed 0.084 and 0.179 mm/day, falling precipitation returned 0.056 and 0.070 mm/day to vapor,
and vertical transport removed 0.094 and 0.085 mm/day. In the table below, which lists rates in mm/day for
the fifth layer alone, terms are local grid tendencies before projection except for transport, diffusion and
storage in the retained modes.

| At 43.68% of surface pressure | Year 71 | Year 118 |
|---|---:|---:|
| Horizontal transport by the wind | −0.00624 | −0.02866 |
| Vertical transport | −0.04690 | −0.03073 |
| Horizontal diffusion | +0.00251 | +0.00226 |
| Turbulent mixing | −0.00037 | +0.00073 |
| Moist convection | +0.00050 | +0.00097 |
| Dry adjustment | −0.01409 | −0.00369 |
| Large-scale condensation | −0.00025 | −0.02263 |
| Evaporation of rain and sublimation of snow | +0.04162 | +0.05595 |
| Correction for negative humidity | +0.02450 | +0.02594 |
| Projection of local tendencies | −0.00081 | +0.00037 |
| Change in storage | +0.00046 | +0.00051 |

In the earlier archived profiles—subject to the sampling issue in A10—this layer averaged 21.3% and 35.5%
relative humidity over liquid, with the moister year losing more to horizontal export and condensation while
reduced losses to vertical transport and dry adjustment plus greater vapor return from falling precipitation
offset much of the difference. Because maintaining positive humidity requires such large local transfers,
the next comparison should test whether a conservative transport treatment that preserves positive humidity
sustains the same profile and infrared loss, since altering the correction alone could change the water
budget.

### Numerical checks

Writing pressure-weighted spectral humidity as x and the filtered previous value as y, the leapfrog update
with time filter coefficient ν = 0.1 advances as x′ = y + 2Δt F and y′ = (1−2ν)x + ν(y+x′), where F is the
total tendency. Because the quantity ((1−2ν)x+y)/(2−2ν) therefore changes by Δt F each step, storage rates
were evaluated from this filtered state—taking the year-71 column from 75.469 to 68.573 kg/m², for
instance—while retaining both actual endpoints separately, since simply differencing instantaneous amounts
omits the filter's endpoint contribution.

Across each 143-step block, independent sums of horizontal and vertical advection, physical tendencies and
diffusion recovered the filtered change within 4 × 10⁻¹⁴ mm/day per layer and latitude, and after summing
layers with measured surface fluxes the largest discrepancy remained below 2 × 10⁻¹³ mm/day. Annual
precipitation and evaporation by latitude agreed with ordinary output within 10⁻⁶ mm/day, verifying the
numerical accounting for these two selected years.

## 2. Cloud radiation and heat

### The two effects of cloud on the same columns

In both cloud samples, ExoPlaSim absorbed too little sunlight and trapped too much infrared relative to
Cloud Model 1 (CM1), largely because ExoPlaSim uses its liquid-cloud equations above 235.15 K even inside
layers containing only snow or ice. Evaluated as solar averages over the sampled cloud masks after CM1's
adjustment of snow mass at the particle size limit, 22.05 of the 22.21 g/m² of radiatively active frozen
material in that temperature range occurred in liquid-free layers under the National Severe Storms
Laboratory scheme (NSSL), against 4.84 of 6.70 g/m² under Morrison.

Repeating the last ten available days from each lunar box at a 300 K sea temperature—days 290–300 with
Morrison and 410–420 with NSSL—recorded the inputs to the Rapid Radiative Transfer Model for General
Circulation Models (RRTMG) at 16 of 1,024 horizontal positions. Rotating the sample every third radiation
call supplied 2,560 columns per scheme in each band, and across these two separate weather sequences all 80
diagnostic files, five files of three-dimensional fields and six restart files matched the originals byte
for byte.

Each pair in the table reports the change in **absorbed sunlight / retained infrared**, in W/m², under cloud
relative to the same air and sea under clear skies for a 551.58 W/m² beam at 42.05° from vertical. Archived
ratios of upward to downward surface sunlight set both direct and diffuse sea albedo to 0.08, all ice path
and radius multipliers stayed at one, and each calculation used the solar and infrared masks from its own
band.

| Calculation | Morrison | NSSL |
|---|---:|---:|
| CM1 radiation on the sampled columns | −16.94 / +25.56 | −32.92 / +40.51 |
| ExoPlaSim, 15 levels, interpolated cloud fraction and diagnosed water | −46.12 / +57.85 | −92.73 / +88.55 |
| 15 levels with CM1 overlap, paths and cold-cloud radii | −31.66 / +33.36 | −81.36 / +66.16 |
| Same, with ice optics also in frozen layers free of liquid | −26.96 / +31.34 | −42.06 / +49.45 |
| 61 levels, CM1 overlap and paths, ExoPlaSim’s cold-cloud radii | −39.25 / +46.47 | −72.15 / +63.98 |
| 61 levels with CM1 cold-cloud radii | −25.53 / +31.63 | −60.59 / +55.78 |
| Same, with ice optics also in frozen layers free of liquid | −21.29 / +28.91 | −35.12 / +44.45 |

On the 61 cloud levels, extending ice optics to liquid-free frozen layers reduced excess solar cooling from
8.59 to 4.35 W/m² for Morrison and from 27.67 to 2.20 W/m² for NSSL, lowering both reflected sunlight and
infrared trapping in every one of five successive two-day blocks per scheme. Across those blocks, the solar
change spanned 3.23 to 5.20 W/m² in Morrison and 8.01 to 46.95 W/m² in NSSL, while classifying mixed layers
by majority mass shifted the ten-day solar mean by another 0.70 W/m² in Morrison and less than 0.01 W/m² in
NSSL.

At 15 levels, the calculation still overestimated both effects, leaving NSSL errors of −9.15 and +8.94 W/m²
after the phase change that nearly cancelled in the net, while assigning each source layer to the
destination containing its pressure centre in place of splitting by pressure moved those fluxes by less than
0.4 W/m². Part of the difference between grids came from ExoPlaSim's curvature terms: omitting those terms
and the fixed infrared correction—which cancels between cloudy and clear skies—shifted the 15-level NSSL
result to −38.35 / +45.17 W/m², closer to the 61-level values of −35.12 / +44.45 W/m². Because the solar
effect incorporates a shift in incoming flux when the model computes twilight on a curved planet, the cloud
dependence of the curvature terms, vertical discretization and optical laws each deserve a separate test.

**How the schemes were paired.** Because CM1 generates a binary cloud mask for each of 112 solar and 140
infrared spectral points, ExoPlaSim's two-band solar and broadband infrared routines were evaluated on each
distinct mask and weighted by column frequency, preserving sampled overlap while losing the association
between a particular mask and wavelength. Liquid, ice and snow paths were combined by mass using their
mass-weighted harmonic radius wherever the climate model uses particle size—its liquid equations use water
path alone—with the 1,000 g/m² solar path cap applying to five sampled layers for Morrison and four for
NSSL. These comparisons measure sensitivity to the optical law, leaving the physical partition among liquid,
ice and snow to be predicted in the global model.

On the 15-level grid, temperature and water vapor mixing ratio were interpolated in log pressure before
converting to specific humidity, paths were split in proportion to pressure overlap with the integral tested
in each subcolumn, and every occupied destination layer in that subcolumn counted as cloudy. On the 61-level
grid, CM1's own layer temperatures, vapor and pressures were retained directly—extending the uppermost gas
layer to zero pressure from a mean upper interface near 21 hPa, preserving recorded cloud mass, and omitting
corrections fitted on 15 levels—although gas laws and treatment of air above the model top still differ.
Repeating the previous ocean prescription against the existing 15-level column program agreed within 3 ×
10⁻¹³ W/m² on 1,024 columns per sample, while removing all condensate and cloud from CM1 recovered its clear
fluxes within 0.00004 W/m².

### The lunar heat budget

Over days 360–420, the estimated storage rate in the lunar NSSL air column—combining the trend of
heat-capacity-weighted temperature times mean column heat capacity with the trend of latent energy in water
vapor—was +2.68 W/m². Against radiative heating of −36.92 W/m², surface sensible heat of +2.35 W/m² and
latent heat of rain at +20.64 W/m², which sum to −13.93 W/m², that rate left a pre-rounding discrepancy of
16.60 W/m² (defect C32). The direct tests below measure heat added by microphysics across the ten days
between the final two archived restarts at days 410 and 420.

Recording cell temperature alongside the masses of vapor, liquid and ice at the entry and exit of each
microphysics step allowed evaluating every cell's microphysical energy change directly. For each cell,
temperature change was multiplied by initial constant-volume heat capacity including water species and added
to the vapor-mixing-ratio change times the internal energy of vaporization, computed from NSSL's
temperature-dependent latent heat less the water vapor gas constant times temperature. Summed with dry air
mass and actual step lengths across the full horizontal domain, that difference turns positive under
freezing and negative under melting, so NSSL's heat of fusion from freezing, melting, deposition and
sublimation in the phase updates was integrated separately.

| Ten-day mean or total | Morrison | NSSL | NSSL, 60 s limit |
|---|---:|---:|---:|
| Number of steps | 7,261 | 7,422 | 14,400 |
| Mean step, s | 118.99 | 116.41 | 60.00 |
| Rain, mm/day | 1.3105 | 0.4848 | 0.5465 |
| Change in vapor due to microphysics, mm/day | −1.3653 | −0.3639 | −0.4326 |
| Vapor, liquid and ice changes plus fallout, mm/day | +0.00034 | +0.00208 | −0.00045 |
| Sensible heating in microphysics, W/m² | 37.93 | 18.74 | 12.18 |
| Heating less vapor conversion, W/m² | −0.10 | +8.43 | +0.11 |
| Earlier three-hour sampling method on the same ten days, W/m² | −1.05 | +3.37 | +1.15 |
| Fusion contribution, W/m² | — | −0.65 | −0.53 |
| Heating less vapor conversion and fusion, W/m² | — | +9.08 | +0.64 |
| Change across the pressure update, W/m² | — | +0.05 | +0.10 |

Replacing the 120 s ceiling with a 60 s limit from the same day-410 state lowered the five consecutive
two-day means after subtracting fusion from +0.15, +3.10, +41.84, +0.10 and +0.21 W/m² to +0.34, +0.22,
+1.81, +0.52 and +0.32 W/m², showing that the short event on days 414–416 dominated the original ten-day
excess. In both calculations, the pressure update—covering thresholding and conversion to and from potential
temperature—contributed little, while the difference between CM1's 718.66 and NSSL's 717 J/(kg K) dry heat
capacity accounted for only 0.04 and 0.03 W/m² respectively.

Shortening the step also altered the weather: at the recorded radiation calls, NSSL's solar and infrared
effects shifted from −32.92 and +40.51 to −14.06 and +19.01 W/m², while the 61-level solar discrepancy
dropped from 19.04 to 4.66 W/m² when liquid-free frozen layers used ice optics. Because a ten-day
continuation measures ceiling sensitivity across one evolving weather sequence, testing a particular update
requires feeding identical incoming cells from the event with wind and thermodynamic forcing fixed while
varying the step.

### The source of the extra energy in NSSL

A second replay instrumented around the internal calls of NSSL reproduced all 91 ordinary files and the
complete step record of the first diagnostic replay. Inside `module_mp_nssl_2mom.F`, `sediment1d` at line
3386 changed column vapor by **+0.321 mm/day with zero temperature change**, supplying 8.79 W/m² of implied
vaporization energy when weighted by dry cell mass. Because the settling routine computes particle fall
speeds through `ziegfall1d`—which returns condensate to vapor during checks on particle size, mass and
number—those transfers add to the vapor budget while leaving both latent heating and air temperature
unchanged.

| NSSL stage, days 410–420 | Vapor change, mm/day | Sensible heat, W/m² | Vapor energy, W/m² | Sum, W/m² |
|---|---:|---:|---:|---:|
| Particle settling | +0.32054 | 0.000 | +8.786 | +8.786 |
| Bulk particle processes | +1.11211 | −30.512 | +30.012 | −0.500 |
| Droplet formation, growth and evaporation | −1.79741 | +49.163 | −49.136 | +0.028 |
| Final removal of tiny values | +0.00089 | 0.000 | +0.024 | +0.024 |

Evaluating these four changes with heat-capacity and latent-energy coefficients fixed at the beginning of
settling yielded a sum of 8.339 W/m², which rises to 8.429 W/m² after accounting for the dry heat capacity
convention and the pressure update. At the surface, the model recorded 0.48484 mm/day of rain and less than
0.000001 mm/day of frozen precipitation—matching the 0.48484 mm/day lost together by the three airborne
water phases during settling—confirming that the vapor return is an internal transfer. Because transport of
frozen water between layers complicates using local ice-mass changes to measure fusion, the fusion estimate
relies on the phase rates inside NSSL.

### Which particles returned to vapor

Recording every assignment to vapor across the ten sites inside the fall-speed calculation showed that at
the original time step **one assignment accounted for the entire settling contribution**: line 8615 of
`module_mp_nssl_2mom.F` in the laboratory build of CM1 r22.0. That branch (lines 8611–8619) applies to
species with a number variable and no separate reflectivity variable, transferring all remaining mass to
vapor and clearing both mass and number whenever particle number is at or below its limit or the mass mixing
ratio falls below its own limit.

At the 120 s ceiling, only 2.4 × 10⁻⁸ mm/day of the 0.32054 mm/day vapor return came from mass below
species-specific limits, whereas **99.4% of the transfer by mass** originated from mixing ratios at or above
a separate diagnostic cutoff of 10⁻⁵ kg/kg. Because these transfers follow from the number test, the origin
of states combining appreciable mass with vanishingly small particle number still requires tracing.

| Particle | Vapor returned, mm/day | Vaporization energy, W/m² |
|---|---:|---:|
| Rain | 0.279650 | 7.663 |
| Cloud droplets | 0.038721 | 1.063 |
| Cloud ice | 0.000279 | 0.008 |
| Snow | 0.000530 | 0.015 |
| Graupel | 0.001359 | 0.038 |

Rain and cloud droplets accounted for 99.3% of this vaporization energy, and adding the 0.007 W/m² fusion
energy of frozen returns raises the total to 8.794 W/m², leaving 0.285 W/m² of the ten-day excess of 9.079
W/m² (against 41.06 and 41.84 W/m² during the two days of largest excess). Because this calculation
evaluates fixed recorded states, determining the response when the particle update itself conserves energy
still requires a model test.

Under the 60 s ceiling, the same assignment accounted for the settling return, which fell to 0.00953 mm/day
(0.260 W/m² including the frozen component) as rain vaporization dropped from 7.663 to 0.060 W/m² and cloud
droplets from 1.063 to 0.198 W/m², leaving 0.380 W/m² of the shorter run's 0.641 W/m² excess. Both particle
replays matched their corresponding 91 ordinary files and every step's phase budget, while summed particle
assignments agreed with the separately measured settling change at each step within 2.1 × 10⁻¹³ W/m² for
vaporization energy.

Following the same incoming cells through settling—including days 414–416—the subsequent
[particle replay](open_moon_trials.md#where-the-count-changed) traced the largest contribution to the energy
discrepancy to numerical transport leaving positive rain mass after particle number went negative. While the
retention trial tested that transfer at both step sizes and over a longer column budget, a joint transport
update and a test after adjustment remain open.

## 3. Ground cover under full light

### Uniform ground

Across the ten-year uniform runs, global surface temperature spanned **3.41 K** in year 10, while raising
only the near-infrared reflectance by 0.10 produced nearly the same cooling as raising both bands by 0.04,
leaving year-ten temperatures 0.004 K apart and land precipitation differing by 0.037 mm/day. In the table
below, reflectances apply below and above 0.75 μm, temperatures are global means, and top-of-atmosphere
changes in absorbed sunlight are measured relative to the uniform 0.20 reference in the same year or block.

| Ground | Year 1, K | Years 6–10, K | Year 10, K | Year 1 solar change, W/m² | Years 6–10 solar change, W/m² | Year 10 net gain, W/m² |
|---|---:|---:|---:|---:|---:|---:|
| 0.20 / 0.20 | 300.762 | 295.913 | 294.694 | 0 | 0 | −3.83 |
| 0.13 / 0.13 | 300.985 | 297.681 | 296.964 | +2.85 | +3.29 | −2.26 |
| 0.24 / 0.24 | 300.613 | 294.892 | 293.557 | −1.84 | −1.78 | −4.09 |
| 0.20 / 0.30 | 300.655 | 294.961 | 293.554 | −1.29 | −1.72 | −4.34 |

Both year-one absorption changes and year-ten temperature shifts showed the expected signs, with uniform
extremes separating by 0.37 K in the first year and averaging 2.79 K apart in years 6–10—exceeding the
[0.5 K threshold for mapped cover](land_albedo.md#8-decisions). Because every case was still losing heat in
year 10, these contrasts measure response during cooling from the warm start, while precipitation totals
below include snow in liquid water equivalent.

| Precipitation in years 6–10, mm/day | Whole globe | Land | Land north of 30° N | Land 0–30° N | Land 0–30° S | Land south of 30° S |
|---|---:|---:|---:|---:|---:|---:|
| 0.20 / 0.20 | 2.062 | 2.177 | 0.567 | 4.278 | 4.480 | 0.731 |
| 0.13 / 0.13 | 2.200 | 2.349 | 0.693 | 4.556 | 4.804 | 0.770 |
| 0.24 / 0.24 | 1.986 | 2.096 | 0.504 | 4.151 | 4.383 | 0.673 |
| 0.20 / 0.30 | 1.996 | 2.140 | 0.481 | 4.219 | 4.505 | 0.709 |

Running side by side in 37 minutes on four processes apiece, the three trials shared the design run's first
state and executable, with each namelist resetting the land routine's climatological fields at the start of
every year. Soil capacity, roughness and climatological soil water already equalled those values in the
restart and remained at 0.5 m, 2 m and 0.05 m respectively in the archived fields, while snow could still
cover the prescribed ground and sea and sea ice retained their own laws.

### Maps and the climate used to set them

The [earlier map calculation](settled_climate.md#4-cover-rock-and-the-two-solar-bands) combined Terluna's
cover rule and soil colors from its geography branch at `1d9f67de` with rotated mare boundaries, oxide
fields and the two-band plant values in the [land study](land_albedo.md). Starting from the same warm
atmospheric and ocean state as the uniform runs and identical moisture classes inferred from design years
31–160, each mapped case replaced the three background reflectance fields on land across all 14 calendar
entries while leaving hydrology, roughness and evaporation schemes unchanged. Area means in the table below
cover all 1,381 land cells.

| Initial map | Plant cover | Short band | Long band | Assumption |
|---|---:|---:|---:|---|
| Central | 63.75% | 0.1362 | 0.3390 | Local parent material, moisture-dependent soil and the central plant values |
| Dark soil | 63.75% | 0.1053 | 0.2771 | Same plants, dry soil 0.16 / 0.32 throughout, darkened at a lower moisture class |
| Dark combination | 63.75% | 0.0961 | 0.2601 | Same soil as the dark-soil case, darker foliage and straw |
| Bright combination | 51.00% | 0.1538 | 0.3530 | Local parent material, less wetting, brighter plants and four fifths of the central plant fraction |

Although the dark soil treatment also brightened 72 cells covering 8.58% of land where local material in the
central map was darker, pairing the central and dark soil cases isolates soil optical assumptions over the
first decade before divergent weather separates their plant fractions. Measurements of the lunar substrate
constrain geography, whereas these maps represent possible developed soils and plant cover.

After each decade, the ratio of each cell's mean precipitation to Priestley–Taylor demand—calculated from
that decade's 2 m air temperature, pressure and net surface radiation with a floor of 0.001
mm/day—reassigned the six moisture classes across the five boundaries at 0.05, 0.2, 0.5, 0.65 and 1. That
recalculated class set both reflectance bands for the next decade while continuing each case's own
atmosphere, soil and sea, with a new map qualifying as stable when fewer than 1% of land cells changed class
and the absolute area-mean shift in each band fell below 0.002. Each comparison ran for four decades, and
the final proposed map records the next update and has yet to drive a climate run.

**Variability with fixed land.** Applying the same classification to thirteen disjoint decades of the
unchanged 0.20 design run in years 31–160 gave twelve successive changes spanning 12.2–20.1% of land cells
(median 16.6%), with maximum shifts in inferred band means of 0.00365 and 0.00549, and even the two 65-year
halves differed over 9.7% of cells. Because that reference captures internal variability under fixed
reflectance, the proportion of cells crossing a class boundary by itself reveals little about a persistent
change in the surface.

### A two-degree effect with the same plants

In the second half of the first decade, the global surface averaged **2.03 K warmer under the darker soil
prescription** than under the central prescription, as the darker soil absorbed 2.77 W/m² more at the top of
the atmosphere, emitted 1.06 W/m² more infrared and lost heat 1.71 W/m² more slowly. That soil-only
temperature response nearly matched the 2.23 K span across the two combinations of soil and plant
properties, with year-ten contrasts widening to 2.59 K and 2.87 K respectively.

| Surface | Year 1, K | Years 6–10, K | Year 10, K | Years 6–10 solar change, W/m² | Year 10 net gain, W/m² | Years 6–10 land precipitation, mm/day |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 300.762 | 295.913 | 294.694 | 0 | −3.83 | 2.177 |
| Central | 300.736 | 294.889 | 293.439 | −1.02 | −4.27 | 2.162 |
| Dark soil | 300.835 | 296.916 | 296.032 | +1.75 | −3.40 | 2.263 |
| Dark combination | 300.896 | 297.044 | 296.167 | +1.91 | −2.76 | 2.290 |
| Bright combination | 300.709 | 294.811 | 293.294 | −1.57 | −5.15 | 2.160 |

Measured relative to uniform 0.20 ground, these solar differences incorporate cooling rates because every
surface was still losing heat. Having started from cover inferred under a much later, cooler climate, the
first update after year 10 changed the class of 54.7–57.3% of land cells, covering 48.8–51.6% of land area.

### Where sunlight and water changed

In years 6–10, the two driest initial classes occupied 32.5% of land where map-setting precipitation fell
below one fifth of demand. Switching those cells to the dark soil prescription raised top-of-atmosphere
solar absorption by 6.51 W/m² and warmed the surface by 2.68 K, supplying 1.30 W/m² of the 2.77 W/m² global
gain while those dry cells received slightly *less* precipitation. Most of the extra land rain fell in the
two wettest classes alongside higher precipitation over the sea, while global cloud cover declined by 1.66
percentage points so that marine columns supplied 0.70 W/m² of the extra global absorption despite the
unchanged optical law for water.

| Initial precipitation / demand | Area of globe | Local temperature change, K | Local solar gain at the top, W/m² | Local precipitation change, mm/day |
|---|---:|---:|---:|---:|
| Below 0.20 | 20.02% | +2.68 | +6.51 | −0.015 |
| 0.20 to below 0.65 | 20.79% | +2.20 | +2.19 | +0.013 |
| 0.65 and above | 20.79% | +2.00 | +1.48 | +0.298 |
| Sea | 38.40% | +1.61 | +1.84 | +0.148 |

Because each row compares identical places across the two runs, these group averages include effects of the
changing air above them and locate where the difference occurred, whereas isolating the radiative effect of
the ground alone relies on the fixed-air comparison in the
[earlier study](settled_climate.md#4-cover-rock-and-the-two-solar-bands).

### Four decades with evolving maps

The initial soil contrast persisted as the surfaces changed, leaving the two climates started with identical
plants **3.19 K** apart by years 31–40 once plant cover, precipitation, clouds and ocean temperatures had
diverged. Across that fourth decade, the darker combination averaged 5.25 K warmer than the brighter one
before narrowing to 4.35 K in year 40.

| Global surface temperature, K | Years 1–10 | Years 11–20 | Years 21–30 | Years 31–40 | Net gain in years 31–40, W/m² | Land precipitation in years 31–40, mm/day |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 297.60 | 292.36 | 290.25 | 288.88 | −0.76 | 1.808 |
| Central | 296.95 | 291.54 | 288.31 | 286.58 | −0.01 | 1.702 |
| Dark soil | 298.27 | 293.78 | 291.39 | 289.76 | −0.67 | 1.842 |
| Dark combination | 298.39 | 294.31 | 292.51 | 291.47 | −0.64 | 1.951 |
| Bright combination | 296.88 | 290.86 | 287.52 | 286.21 | +0.32 | 1.659 |

Each mapped case used four processes throughout—whereas the original uniform run used four through year 10
and eight thereafter—so comparisons among mapped surfaces share a constant process count. Verification with
a uniform 0.20 map reproduced the first year's archived weather and restart files byte for byte, while
snow-free samples from the three uniform changes and the first year of each mapped decade covered all 1,381
land cells with reported band reflectances agreeing with the prescribed maps within 3 × 10⁻⁸. Separately
reading annual 2 m air temperatures to regenerate all 16 map updates and 16 decade-starting restarts matched
their original values exactly.

### How close the maps came to repeating

As a control, moisture classes were also calculated across the same four decades for the original uniform
climate with ground reflectance unchanged at 0.20, starting its first comparison from the same years 31–160
classification used by the mapped cases. Each percentage below reports the proportion of land cells changing
class relative to the preceding map, while the last two columns give shifts in area-weighted band means at
the final update—showing, for uniform ground, the central map that would have followed from that climate.

| Surface | Year 10 | Year 20 | Year 30 | Year 40 | Short band shift | Long band shift |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 55.1% | 43.9% | 30.0% | 18.4% | −0.00202 | −0.00288 |
| Central | 57.3% | 51.6% | 32.1% | 26.9% | +0.00188 | +0.00249 |
| Dark soil | 54.7% | 43.7% | 34.3% | 21.9% | −0.00143 | −0.00116 |
| Dark combination | 56.9% | 41.6% | 28.5% | 25.1% | −0.00188 | −0.00208 |
| Bright combination | 55.8% | 49.0% | 32.8% | 30.0% | +0.00315 | +0.00550 |

All four mapped climates reached the four-decade limit, and although the dark soil map alone satisfied both
band bounds at the final update, 302 of its cells still changed class against an allowance of at most
13—comparable to the 254 cells reclassified in the control over the same interval. Mean reflectance and the
geographical distribution of cover therefore require separate tests.

Even though the central climate came closest to zero mean energy balance in years 31–40, its net gain
increased by 0.189 W/m² per model year over that decade. During years 21–40, fitted global temperature
slopes spanned −0.174 to −0.107 K per year across the four maps, each exceeding in magnitude the original
settling test's 0.005 K per year; because a change of map splits that interval, those slopes measure ongoing
adjustment across two maps while each surface's equilibrium temperature remains undetermined.

### What would distinguish the surface choices

Because the two soil prescriptions produced opposite signs relative to uniform land and the strongest
first-decade contrasts appeared where exposed dry ground dominated, the next material constraints are the
proportion of weathered local rock to added soil, the depth and optical properties of that soil, and the
change in its reflectance when wet. Integrating proposed soil and foliage spectra directly over the actual
stellar bands would remove the offset between the original class table's 0.70 μm split and ExoPlaSim's 0.75
μm split, allowing surface endpoints to be chosen for what they contain before comparing temperature
responses.

Using the two contrasting polar states, the
[fixed-map comparisons](open_moon_trials.md#4-fixed-land-maps-from-two-cooler-climates) measure how strongly
the starting climate changes the response. While the present comparison retains the original criterion, a
separate test of evolving cover could average over a longer climate window and check both spatial pattern
and energy balance against tolerances set beforehand from fixed-ground variability.

## 4. The calculation record

The earlier [settling study](settled_climate.md) records the original temperature and energy tests, the
[comparison of archived fields](settled_climate.md#3-the-two-effects-of-cloud) and the input sources, and
its conclusions about convergence stand. Each ExoPlaSim continuation retained the design illumination, the
common 1,800 s time step, 400 ppm carbon dioxide and the original 64 × 32 grid with 15 atmospheric levels,
while the cloud boxes used the matching prescribed illumination and a 300 K sea, with ice path and particle
radius factors remaining at one throughout.

All calculations, original files and separate diagnostic builds are identified in the
[numerical record](../validation/open_moon_budgets.json). On the compute machine,
`agents/open_moon_budgets_20261211` stores the raw fields, build records, restarts and simulation logs,
while the local research drive stores the readers, reductions, tables and instrument scripts in
`agents/open_moon_budgets_reading_20261211`—indexed by SHA-256 in `input_inventory.json`—and the earlier
directory `agents/settled_climate_reading_20261211/follow` supplies the baseline analyses along with rock,
plant and climate input records.

After the initial Morrison replay stopped on a missing table of rain properties and remained in its own
directory, a second preparation (`morrison2`) copied the original table from the stored run, verified the
inputs and reproduced all 91 archived files. Because parallel threads can emit repeated cloud records in
different orders, comparisons retain raw digests while also checking each record sorted by radiation call
and horizontal coordinates, whereas ordinary files and step budgets are compared byte for byte.

Together, these numerical tests span two selected model years, the last ten available days from each cloud
simulation and one trajectory per surface. Because every test of a proposed optical change evaluated
identical saved air on both sides of the comparison, its effect on the global climate remains open.
