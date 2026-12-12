# Water, cloud radiation and ground cover on the Open Moon

**11 December 2026.** The [study at full light](settled_climate.md) found a mean surface temperature
of 288.59 K in years 31–160 with the ice factors at one. Its original test of settling remained unmet.
Three further tests kept those factors and carbon dioxide at 400 ppm fixed.

* Two replays account for the water lost by the northern polar cap. The dry and moist years reached
  similar water content at midyear. The wind then exported substantially more water in the dry case.
* On common cloudy columns, treating liquid-free snow and ice as frozen even in relatively warm layers
  reduced the errors in both solar and infrared flux. A separate energy check located a return of
  condensate to vapor during particle settling in Cloud Model 1. The cost of the transfer accounts
  for 8.79 W/m² of the 9.08 W/m² ten-day heat excess at the original time step.
* Over the same initial plant cover, changing exposed soil and its darkening with moisture changed
  global temperature by 2.03 K in years 6–10. The four mapped climates averaged 286.21–291.47 K in
  years 31–40. The successive maps still differed over more than a fifth of land cells.

[Numerical record and input identities](../validation/open_moon_budgets.json) ·
[Earlier cloud study](cold_cloud_step3.md) · [Land assumptions](land_albedo.md)

## 1. How the northern air dried after a moist first half

Year 71 began dry and year 118 moist over the north pole, after years of similar global surface
temperature. At midyear the ordering had reversed. The northern cap held 99.77 kg/m²
of vapor in year 71 and 97.59 kg/m² in year 118. By the end of the year those amounts were 68.55 and
101.02 kg/m². **The two caps separated again as the wind exported much more water in year 71.**
Local evaporation exceeded precipitation by almost the same amount in each case.

I repeated each year from its own archived state on the original eight processes, recording the
moisture terms over all 17,160 steps of 1,800 s. In each replay the ordinary output and final restart
matched the archived files byte for byte. Each took about two minutes. The original pair was selected
after inspection. In years 71 and 118 the northern hemisphere emitted 211.62 and 207.75 W/m² of infrared,
and the globe gained −0.98 and +0.92 W/m², respectively.

### The reversal at midyear

The division into halves follows inspection of the time series. In the first 178.75 days the wind imported
11.91 kg/m² into the cap in year 71 and exported 14.92 kg/m² in year 118, accounting for the disappearance
of the initial gap. In the second half the wind exported 40.74 kg/m² in year 71 and 7.90 kg/m² in year 118.
The difference of 32.84 kg/m² accounts for 95% of the second half's 34.66 kg/m² difference in filtered
storage changes. Of the remaining 1.82 kg/m², 0.77 came from diffusion, 0.82 from projection onto the
retained spatial modes and 0.23 from evaporation less precipitation.

The net transport is a small difference between much larger, oppositely directed flows. I grouped the
layers after examining their second-half differences. Positive numbers denote import per unit area of
the five northern rows in the last 178.75 days, in kg/m². The ranges refer to the interfaces as fractions
of local surface pressure.

| Layers counted from the top | Pressure range | Year 71 | Year 118 | Difference |
|---|---|---:|---:|---:|
| 1–9 | 0–0.8382 | +195.17 | +232.82 | +37.64 |
| 10–12 | 0.8382–0.9410 | +39.84 | −41.73 | −81.58 |
| 13–15 | 0.9410–1 | −275.76 | −198.98 | +76.78 |
| Column | 0–1 | −40.74 | −7.90 | +32.84 |

In the three lowest layers year 71 exported an extra 76.78 kg/m². In the three just above, the flow reversed
between the two years, more than offsetting that difference. The net export in year 71 depended also on
receiving 37.64 kg/m² less from the remaining layers. Integrating to exactly 60° N gives corresponding
differences of +75.47, −77.35 and +33.44 kg/m² from the ground up.

### Wind and water contributions to the transport

I repeated the two years again, this time accumulating the northward wind, pressure-weighted humidity
and their products at each step. Both weather and restart files again matched byte for byte. In the
second half, changes in the mean northward component of the wind accounted for +33.09 kg/m² of the
year-118 advantage in moisture transport. The change in mean water content worked in the opposite
direction. Almost as large as that offset was the extra import associated with where and when the
winds encountered moist air.

| Change in import, second half, kg/m² | Mean wind | Mean water | Covariance over time | Covariance around latitude circles | Total |
|---|---:|---:|---:|---:|---:|
| Layers 1–9 | −10.70 | −8.25 | +6.71 | +49.87 | +37.64 |
| Layers 10–12 | −46.18 | −5.05 | −3.70 | −26.64 | −81.58 |
| Layers 13–15 | +89.97 | −7.30 | +4.19 | −10.08 | +76.78 |
| Whole column | +33.09 | −20.60 | +7.20 | +13.15 | +32.84 |

I first averaged each variable around latitude circles, then over time. The mean product separates
into the product of these two overall means, the covariance over time between the two zonal means and
the time average of the covariance around each circle. For the change in the product of means, I
multiplied each difference by the two-year midpoint of the other variable. The water term includes
surface-pressure variations. Each contribution uses the same spectral divergence and area integral
as the moisture budget. For each layer, row and output interval the reconstructed total agreed with
the first replay within 5 × 10⁻¹⁴ kg/m².

The lowest layers differed mainly in the mean flow. In layers 1–9 both mean terms would have reduced
the import in year 118. The positive change came mainly from their spatial covariance, with a smaller
contribution from covariance over time. This decomposition includes stationary and traveling patterns. Testing the mechanism requires
the longitude and time structure of the flow above the lowest six layers, alongside the opposing
flows nearer the surface. The selected pair alone leaves the origin and recurrence of the circulation
change open.

### Water north of 60° N

The means use the five Gaussian latitude rows centred north of 60° N. Positive values add water.
The first two rows are instantaneous column amounts. The remaining rows are annual rates in mm/day of
liquid water equivalent. The final column subtracts year 71 from year 118.

| Quantity | Year 71 | Year 118 | Difference |
|---|---:|---:|---:|
| Initial vapor, kg/m² | 75.431 | 99.344 | +23.913 |
| Final vapor, kg/m² | 68.553 | 101.019 | +32.466 |
| Horizontal transport by the wind | −0.08063 | −0.06384 | +0.01679 |
| Horizontal diffusion | +0.04503 | +0.04226 | −0.00277 |
| Evaporation less precipitation | +0.02036 | +0.02152 | +0.00116 |
| Effect of projecting the local tendencies onto the retained modes | −0.00405 | +0.00493 | +0.00898 |
| Change in storage, including the time filter | −0.01929 | +0.00487 | +0.02416 |

The model represents the atmosphere with a finite set of spherical harmonics, truncated at total
degree 21. I subtracted the local moisture tendency on the grid from its value after conversion to these
modes and back. That difference changed sign between the two years. At this boundary it was just over
half as large as the difference in export by the wind. Vertical advection and the correction for negative
humidity redistributed water among layers. The correction can also draw on the rest of the latitude
row and then on the rest of the globe. In these replays the vertically integrated correction averaged
less than 5 × 10⁻¹⁵ mm/day in absolute value in each latitude row and output interval. Precipitation
includes snow in liquid water equivalent.

**A check on the boundary.** The five rows have the area of a cap extending to 60.95° N. I also integrated
the degree-21 zonal means from exactly 60° N to the pole using 12-point Gaussian quadrature in the sine
of latitude. The wind exported 0.09079 and 0.08074 mm/day and storage changed by −0.01894 and +0.00493
mm/day. The ordering survives the change of boundary, while the division between the transport terms
depends on it. For example, using only rows north of 65° N gives net import by the wind in both years.

**Why the saved winds were misleading.** The [earlier calculation](settled_climate.md) multiplied saved
winds and reconstructed humidity for the interior 118 of 120 records in each year. It implied exports
across 60° N of 0.450 and 0.620 mm/day. Multiplying the model's instantaneous wind and pressure-weighted
humidity before averaging over those same intervals and interpolating at the same latitude gives
0.080 and 0.074 mm/day. With the endpoints included these become 0.070 and 0.059 mm/day. Multiplying the
archived fields lost the joint variation within the 71.5-hour intervals and used the held humidity of defect
A10. The budget uses the model’s spectral divergence directly.

### Moisture aloft

The correction for negative humidity matters greatly within a layer. In the five uppermost layers
down to half the surface pressure, it supplied 0.106 and 0.165 mm/day in the two years. The net storage
changes there were only +0.00060 and +0.00063 mm/day. Large-scale condensation removed 0.084 and 0.179
mm/day, falling precipitation returned 0.056 and 0.070 mm/day to vapor, and vertical transport removed 0.094 and
0.085 mm/day. The terms below are local grid tendencies before projection, except for the transport,
diffusion and storage in the retained modes. Rates are mm/day in the fifth layer alone.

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

The earlier archived profiles, subject to the sampling issue in A10, averaged 21.3% and 35.5%
relative humidity over liquid in this layer. The moister layer
lost more to horizontal export and condensation. Reduced losses to vertical transport and dry adjustment
and a greater vapor return from falling precipitation offset much of the difference. Given the large transfers needed to
keep humidity positive, the next comparison should test whether a conservative transport treatment that
preserves positive humidity sustains the same profile and infrared loss. A change in the correction alone
could change the water budget.

### Numerical checks

Write the pressure-weighted spectral humidity as x and the filtered previous value as y.
With time filter coefficient ν = 0.1, the leapfrog update uses x′ = y + 2Δt F and
y′ = (1−2ν)x + ν(y+x′), where F is the total tendency. The quantity ((1−2ν)x+y)/(2−2ν) therefore changes by Δt F
each step. I used this quantity for the storage rates, retaining both actual endpoints separately.
For instance, the year-71 filtered column went from 75.469 to 68.573 kg/m². Simply differencing the
instantaneous amounts omits the filter's endpoint contribution.

For each 143-step block the independent sums of horizontal and vertical advection, the physical tendencies
and diffusion recovered the filtered change to within 4 × 10⁻¹⁴ mm/day per layer and latitude. After
summing the layers and including the measured surface fluxes, the largest discrepancy was below
2 × 10⁻¹³ mm/day. Annual precipitation and evaporation by latitude agreed with the ordinary output
within 10⁻⁶ mm/day. The checks concern numerical accounting in the two selected years.

## 2. Cloud radiation and heat

### The two effects of cloud on the same columns

In both cloud samples the climate model absorbed too little sunlight and trapped too much infrared relative to
Cloud Model 1 (CM1). A large part of the difference arose where snow and ice occurred in air warmer than
235.15 K. ExoPlaSim uses its liquid-cloud equations at those temperatures, even in a layer containing only
snow or ice. In the sample from the National Severe Storms Laboratory scheme (NSSL), 22.05 of the 22.21 g/m²
of radiatively active frozen material in that temperature range lay in layers free of liquid. Under Morrison
those amounts were 4.84 of 6.70 g/m². These are solar averages over the sampled cloud masks after CM1's
adjustment of snow mass at the particle size limit.

I repeated the last ten days available from each lunar box at a sea temperature of 300 K, days 290–300 with
Morrison and 410–420 with NSSL. The probes recorded the inputs to the Rapid Radiative Transfer Model for
General Circulation Models (RRTMG) at 16 of 1,024 horizontal positions, rotating the sample every third
radiation call. Each scheme supplied 2,560 columns in each band. In both repeats the 80 diagnostic files,
five files of three-dimensional fields and six restart files matched the originals byte for byte.
The two samples come from separate weather sequences.

Each pair in the table is the change in **absorbed sunlight / retained infrared**, in W/m², under cloud
relative to the same air and sea under clear skies. The beam was 551.58 W/m² at 42.05° from vertical.
The archived ratios of upward to downward surface sunlight set both direct and diffuse sea albedo to 0.08.
All ice path and radius multipliers stayed at one. Each calculation used the solar and infrared masks from
its own band.

| Calculation | Morrison | NSSL |
|---|---:|---:|
| CM1 radiation on the sampled columns | −16.94 / +25.56 | −32.92 / +40.51 |
| ExoPlaSim, 15 levels, interpolated cloud fraction and diagnosed water | −46.12 / +57.85 | −92.73 / +88.55 |
| 15 levels with CM1 overlap, paths and cold-cloud radii | −31.66 / +33.36 | −81.36 / +66.16 |
| Same, with ice optics also in frozen layers free of liquid | −26.96 / +31.34 | −42.06 / +49.45 |
| 61 levels, CM1 overlap and paths, ExoPlaSim’s cold-cloud radii | −39.25 / +46.47 | −72.15 / +63.98 |
| 61 levels with CM1 cold-cloud radii | −25.53 / +31.63 | −60.59 / +55.78 |
| Same, with ice optics also in frozen layers free of liquid | −21.29 / +28.91 | −35.12 / +44.45 |

On the 61 cloud levels, extending ice optics to the liquid-free frozen layers reduced excess solar cooling
from 8.59 to 4.35 W/m² for Morrison and from 27.67 to 2.20 W/m² for NSSL. The change reduced both reflected
sunlight and infrared trapping in each of five successive two-day blocks per scheme. The size of the solar
change ranged from 3.23 to 5.20 W/m² in Morrison and from 8.01 to 46.95 W/m² in NSSL. Classifying mixed
layers by the majority of their mass changed the ten-day solar mean by another 0.70 W/m² in Morrison
and less than 0.01 W/m² in NSSL.

The 15-level calculation still overestimated both effects. With the phase change, the two errors in NSSL
were −9.15 and +8.94 W/m², almost cancelling in the net. Assigning each source layer to the destination
containing its pressure centre in place of splitting by pressure moved these two fluxes by less than
0.4 W/m². Part of the difference between grids came from the curvature terms in the climate model.
With those terms and the fixed infrared correction omitted on both grids, the 15-level NSSL calculation
gave −38.35 / +45.17 W/m². The corresponding 61-level values were −35.12 / +44.45 W/m². The fixed
infrared addition cancels between cloudy and clear skies. The cloud dependence of the curvature terms,
the vertical discretization and the optical laws each deserve a separate test. The solar effect includes
a change in the incoming flux when the model computes twilight on a curved planet.

**How the schemes were paired.** CM1 generates a binary cloud mask for each of 112 solar and 140 infrared
spectral points. I ran ExoPlaSim's two-band solar and broadband infrared routines on each distinct mask,
weighting by its frequency in that column. This preserves the sampled overlap and loses the association
between a particular mask and a particular wavelength. I combined liquid, ice and snow paths by mass
and used their mass-weighted harmonic radius where the climate model uses particle size. Its liquid
equations use water path alone. In sunlight the 1,000 g/m² path cap applied to five sampled layers for
Morrison and four for NSSL. These are sensitivities to a choice of optical law. They leave the physical
partition among liquid, ice and snow to be predicted in the global model.

On the 15-level grid, temperature and water vapor mixing ratio were interpolated in log pressure before
conversion to specific humidity. I split each path in proportion to its pressure overlap and tested the
integral in each subcolumn. Each occupied destination layer in that subcolumn counted as cloudy.
On the 61-level grid I used CM1's layer temperatures, vapor and pressures, extending the uppermost gas layer
to zero pressure from a mean upper interface near 21 hPa and preserving the recorded cloud mass. The
corrections fitted on 15 levels were omitted on 61. The gas laws and the treatment of air above the model
top still differ. Repeating the previous ocean prescription against the existing 15-level column program
agreed within 3 × 10⁻¹³ W/m² on 1,024 columns per sample. Removing all condensate and cloud from CM1
recovered its clear fluxes within 0.00004 W/m².

### The lunar heat budget

Over days 360–420 the estimated storage rate in the lunar NSSL air column was +2.68 W/m². That estimate
used the trend of heat-capacity-weighted temperature times mean column heat capacity, plus the trend
of latent energy in water vapor. Radiative heating of −36.92 W/m², surface sensible heat of +2.35 W/m²
and the latent heat of rain at +20.64 W/m² sum to −13.93 W/m². The difference from storage before rounding
was 16.60 W/m² (defect C32). The direct tests below measure heat added by microphysics during the ten days
between the final two archived restarts at days 410 and 420.

I recorded the cell temperature and the masses of vapor, liquid and ice at the entry and exit of each
microphysics step. For each cell I multiplied the temperature change by the initial heat capacity at
constant volume, including the water species, and added the change in vapor mixing ratio times the internal
energy of vaporization. The latter uses NSSL's temperature-dependent latent heat less the water vapor gas
constant times temperature. The sums use dry air mass, actual step lengths and the full horizontal domain.
Freezing can make the resulting difference positive and melting can make it negative. For NSSL I separately
integrated the heat of fusion from freezing, melting, deposition and sublimation in the phase updates.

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

The 60 s limit replaced the 120 s ceiling from the same day-410 state. In the original NSSL interval the
five consecutive two-day means after subtracting fusion were +0.15, +3.10, +41.84, +0.10 and +0.21 W/m².
With the lower ceiling they were +0.34, +0.22, +1.81, +0.52 and +0.32 W/m². The short event on days 414–416
dominates the original ten days. The pressure update includes thresholding and conversion to and from
potential temperature. Its contribution is small in both calculations. The difference between CM1's
718.66 and NSSL's 717 J/(kg K) for the dry heat capacity accounts for 0.04 and 0.03 W/m² respectively.

The shorter step changed the weather as well. At the recorded radiation calls, NSSL's solar and infrared
effects went from −32.92 and +40.51 to −14.06 and +19.01 W/m². With the shorter step, the 61-level
solar discrepancy fell from 19.04 to 4.66 W/m² when the frozen layers free of liquid used ice optics.
A ten-day continuation measures sensitivity
to the ceiling over one evolving weather sequence. A test of a particular update can use the same incoming
cells from the event, holding the wind and thermodynamic forcing fixed while varying the step.

### The source of the extra energy in NSSL

A second replay with probes around the calls inside NSSL reproduced all 91 ordinary files and the complete
step record of the first diagnostic replay. In `module_mp_nssl_2mom.F`, `sediment1d` at line 3386 changed
the column of vapor by **+0.321 mm/day with zero temperature change**. The implied
vaporization energy was 8.79 W/m². The dry mass of each cell weights these terms. The settling routine
calculates particle fall speeds through `ziegfall1d`, which returns condensate to vapor in several
checks on particle size, mass and number. These returns enter the vapor budget even when neither the
latent heating calculation nor the air temperature changes.

| NSSL stage, days 410–420 | Vapor change, mm/day | Sensible heat, W/m² | Vapor energy, W/m² | Sum, W/m² |
|---|---:|---:|---:|---:|
| Particle settling | +0.32054 | 0.000 | +8.786 | +8.786 |
| Bulk particle processes | +1.11211 | −30.512 | +30.012 | −0.500 |
| Droplet formation, growth and evaporation | −1.79741 | +49.163 | −49.136 | +0.028 |
| Final removal of tiny values | +0.00089 | 0.000 | +0.024 | +0.024 |

At the beginning of settling I fixed the heat capacity and latent energy coefficients used to evaluate
these four changes. The sum, 8.339 W/m², increases to 8.429 W/m² after accounting for the dry heat
capacity convention and the pressure update. At the surface the model recorded 0.48484 mm/day of rain
and less than 0.000001 mm/day of frozen precipitation. The three airborne water phases together lost
0.48484 mm/day during settling. The vapor return is an internal transfer. Transport of frozen water
between layers complicates the use of local changes in ice mass as a measure of fusion, which is why
the fusion estimate uses the phase rates inside NSSL.

### Which particles returned to vapor

I recorded each assignment to vapor at the ten sites inside the fall-speed calculation. At the original
time step, **one assignment accounted for the entire settling contribution**, line 8615 of
`module_mp_nssl_2mom.F` in the laboratory build of CM1 r22.0. The branch at lines 8611–8619
applies to species with a number variable and no separate reflectivity variable. If either the particle
number is at or below its limit or the mass mixing ratio is below its own limit, the routine transfers
the entire remaining mass to vapor and clears the particle mass and number.

At the 120 s ceiling, only 2.4 × 10⁻⁸ mm/day of the 0.32054 mm/day vapor return came from mass below
the species-specific limits. In fact, **99.4% of the transfer by mass** came from mixing ratios at or above
10⁻⁵ kg/kg, a separate diagnostic cutoff. These transfers follow from the number test. The origin of
states with appreciable mass and vanishingly small particle number still needs to be traced.

| Particle | Vapor returned, mm/day | Vaporization energy, W/m² |
|---|---:|---:|
| Rain | 0.279650 | 7.663 |
| Cloud droplets | 0.038721 | 1.063 |
| Cloud ice | 0.000279 | 0.008 |
| Snow | 0.000530 | 0.015 |
| Graupel | 0.001359 | 0.038 |

Rain and cloud droplets account for 99.3% of the vaporization energy in this operation. Adding the
fusion energy of the frozen returns, 0.007 W/m², brings the total to 8.794 W/m². Subtracting that cost
from the ten-day excess of 9.079 W/m² leaves 0.285 W/m². In the two days of largest excess, the
corresponding rates were 41.06 and 41.84 W/m². The calculation holds the recorded states fixed.
The response when the particle update itself conserves energy still requires a model test.

With the 60 s ceiling the same assignment accounted for the settling return. Its magnitude fell to
0.00953 mm/day, equivalent to 0.260 W/m² including the frozen component. The rain contribution to
vaporization fell from 7.663 to 0.060 W/m² and the droplet contribution from 1.063 to 0.198 W/m².
Allowing for the total cost leaves 0.380 W/m² of the shorter run's 0.641 W/m² excess. Both particle
replays matched their corresponding 91 ordinary files and every step's phase budget. The summed
particle assignments agreed with the separately measured settling change at each step to within
2.1 × 10⁻¹³ W/m² for vaporization energy.

The first repair test should follow the particle numbers and masses through settling in the same
incoming cells, particularly on days 414–416. If numerical transport leaves mass after the number
vanishes, test a joint update that keeps the two consistent. If water genuinely changes phase,
account for the corresponding latent heat. Require water and energy conservation in the cell tests,
then check the two ten-day runs and the longer column balance before using the lunar NSSL result to
choose cloud parameters. The shorter-step run by itself changes the weather as well as the transfer.

## 3. Ground cover under full light

### Uniform ground

The ten-year runs spanned **3.41 K** in global surface temperature in year 10. Raising only the near-infrared
reflectance by 0.10 produced nearly the same cooling as raising both bands by 0.04. Their year-ten temperatures
were 0.004 K apart. Their land precipitation differed by 0.037 mm/day. In the following table the reflectances
are below and above 0.75 μm. Temperatures are global means and the changes in absorbed sunlight at the top
of the atmosphere are relative to the uniform 0.20 reference in the same year or block.

| Ground | Year 1, K | Years 6–10, K | Year 10, K | Year 1 solar change, W/m² | Years 6–10 solar change, W/m² | Year 10 net gain, W/m² |
|---|---:|---:|---:|---:|---:|---:|
| 0.20 / 0.20 | 300.762 | 295.913 | 294.694 | 0 | 0 | −3.83 |
| 0.13 / 0.13 | 300.985 | 297.681 | 296.964 | +2.85 | +3.29 | −2.26 |
| 0.24 / 0.24 | 300.613 | 294.892 | 293.557 | −1.84 | −1.78 | −4.09 |
| 0.20 / 0.30 | 300.655 | 294.961 | 293.554 | −1.29 | −1.72 | −4.34 |

Both the year-one absorption changes and the year-ten temperature changes had the expected signs.
The uniform extremes differed by 0.37 K in the first year and 2.79 K on average in years 6–10.
The precipitation totals include snow in liquid water equivalent. Each case was still losing heat in year 10. These differences measure a response during cooling from
the warm start. The two extremes exceeded the [0.5 K threshold for mapped cover](land_albedo.md#8-decisions).

| Precipitation in years 6–10, mm/day | Whole globe | Land | Land north of 30° N | Land 0–30° N | Land 0–30° S | Land south of 30° S |
|---|---:|---:|---:|---:|---:|---:|
| 0.20 / 0.20 | 2.062 | 2.177 | 0.567 | 4.278 | 4.480 | 0.731 |
| 0.13 / 0.13 | 2.200 | 2.349 | 0.693 | 4.556 | 4.804 | 0.770 |
| 0.24 / 0.24 | 1.986 | 2.096 | 0.504 | 4.151 | 4.383 | 0.673 |
| 0.20 / 0.30 | 1.996 | 2.140 | 0.481 | 4.219 | 4.505 | 0.709 |

The three trials used four processes apiece and ran side by side in 37 minutes. Their first state and
executable matched the design run's. In each namelist the land routine reset its climatological fields
from the stated values at the start of each year. Soil capacity, roughness and climatological soil
water already equalled those values in the restart. The archived fields retained 0.5 m, 2 m and 0.05 m,
respectively. Snow could cover the prescribed ground. The sea and sea ice retained their own laws.

### Maps and the climate used to set them

The [earlier map calculation](settled_climate.md#4-cover-rock-and-the-two-solar-bands) combined
Terluna's cover rule and soil colors from its geography branch at `1d9f67de` with the rotated mare
boundaries and oxide fields and the two-band plant values in the [land study](land_albedo.md).
The mapped cases used identical starting moisture classes from design years 31–160 and the same
warm atmospheric and ocean state as the uniform runs. Each replaced the three background reflectance
fields on land, including all 14 calendar entries. In the following table the means use the area of the
1,381 land cells. Each case alters the optical properties of the ground. The hydrology, roughness
and evaporation schemes stay the same.

| Initial map | Plant cover | Short band | Long band | Assumption |
|---|---:|---:|---:|---|
| Central | 63.75% | 0.1362 | 0.3390 | Local parent material, moisture-dependent soil and the central plant values |
| Dark soil | 63.75% | 0.1053 | 0.2771 | Same plants, dry soil 0.16 / 0.32 throughout, darkened at a lower moisture class |
| Dark combination | 63.75% | 0.0961 | 0.2601 | Same soil as the dark-soil case, darker foliage and straw |
| Bright combination | 51.00% | 0.1538 | 0.3530 | Local parent material, less wetting, brighter plants and four fifths of the central plant fraction |

The dark soil treatment also brightened 72 cells covering 8.58% of the land, where local material in
the central map was darker. The central and dark soil cases isolate the soil assumptions over the first
decade. Later, the plant fractions can diverge as each run produces its own weather. The maps represent
possible developed soils and plant cover. Measurements of the lunar substrate constrain the geography.

After ten years I divided each cell's mean precipitation by Priestley–Taylor demand calculated from the same
decade's 2 m air temperature, pressure and net surface radiation. Demand has a floor of 0.001 mm/day.
The five boundaries of the six moisture classes were 0.05, 0.2, 0.5, 0.65 and 1. The recalculated class
set both bands for the next decade, continuing each case's own atmosphere, soil and sea. A new map
qualified as stable if fewer than 1% of land cells changed class and the absolute area-mean change
in each band fell below 0.002. The comparison allowed four decades per case. The final proposed map
records the next update. It has yet to drive a climate run.

**Variability with fixed land.** Applying the same classification to thirteen disjoint decades of the
unchanged 0.20 design run in years 31–160 gave twelve successive changes of 12.2–20.1% of land cells,
with a median of 16.6%. The largest shifts in the inferred band means were 0.00365 and 0.00549.
Even the two 65-year halves differed in class over 9.7% of cells. That reference measures variability
in the inferred maps under fixed reflectance. The proportion of cells crossing a class boundary by
itself gives little information about a persistent change in the surface.

### A two-degree effect with the same plants

In the second half of the first decade the global surface averaged **2.03 K warmer under the darker
soil prescription** than under the central prescription. The darker soil case absorbed 2.77 W/m² more
at the top of the atmosphere, emitted 1.06 W/m² more infrared and lost heat 1.71 W/m² more slowly.
The temperature response to this change alone was nearly as large as the 2.23 K span of the two
combinations of soil and plant properties. The year-ten contrasts were 2.59 K and 2.87 K respectively.

| Surface | Year 1, K | Years 6–10, K | Year 10, K | Years 6–10 solar change, W/m² | Year 10 net gain, W/m² | Years 6–10 land precipitation, mm/day |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 300.762 | 295.913 | 294.694 | 0 | −3.83 | 2.177 |
| Central | 300.736 | 294.889 | 293.439 | −1.02 | −4.27 | 2.162 |
| Dark soil | 300.835 | 296.916 | 296.032 | +1.75 | −3.40 | 2.263 |
| Dark combination | 300.896 | 297.044 | 296.167 | +1.91 | −2.76 | 2.290 |
| Bright combination | 300.709 | 294.811 | 293.294 | −1.57 | −5.15 | 2.160 |

Solar changes are relative to uniform 0.20. Each surface was still cooling, so the differences include
the rate of cooling. The first update after year 10 changed the class of 54.7–57.3% of land cells,
covering 48.8–51.6% of land area. Each run started with cover inferred from a much later, cooler climate.

### Where sunlight and water changed

In years 6–10 the two driest initial classes occupied 32.5% of land. Over those cells, with precipitation
below one fifth of demand in the climate used to draw the map, changing to the dark soil prescription
increased absorbed sunlight at the top by 6.51 W/m² and warmed the surface by 2.68 K. These cells accounted
for 1.30 W/m² of the 2.77 W/m² global gain in sunlight. They received slightly *less* precipitation.
Most of the extra precipitation over land fell in the two wettest classes. Precipitation over the sea also
responded. Global cloud cover fell by 1.66 percentage points, and columns over the sea accounted for
0.70 W/m² of the extra global absorption despite the unchanged optical law for water.

| Initial precipitation / demand | Area of globe | Local temperature change, K | Local solar gain at the top, W/m² | Local precipitation change, mm/day |
|---|---:|---:|---:|---:|
| Below 0.20 | 20.02% | +2.68 | +6.51 | −0.015 |
| 0.20 to below 0.65 | 20.79% | +2.20 | +2.19 | +0.013 |
| 0.65 and above | 20.79% | +2.00 | +1.48 | +0.298 |
| Sea | 38.40% | +1.61 | +1.84 | +0.148 |

Each row compares the same places in the two runs. The group averages include the effects of the
changing air above them. They identify where the difference occurred. Isolating the radiative effect
of the ground alone requires the fixed-air comparison in the [earlier study](settled_climate.md#4-cover-rock-and-the-two-solar-bands).

### Four decades with evolving maps

The initial soil difference persisted as the surfaces changed. The two climates with the same starting
plants differed by **3.19 K** in years 31–40. Their plant cover, precipitation, clouds and ocean
temperature had by then diverged. The darker combination averaged 5.25 K warmer than the brighter one.
The difference narrowed to 4.35 K in year 40.

| Global surface temperature, K | Years 1–10 | Years 11–20 | Years 21–30 | Years 31–40 | Net gain in years 31–40, W/m² | Land precipitation in years 31–40, mm/day |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 297.60 | 292.36 | 290.25 | 288.88 | −0.76 | 1.808 |
| Central | 296.95 | 291.54 | 288.31 | 286.58 | −0.01 | 1.702 |
| Dark soil | 298.27 | 293.78 | 291.39 | 289.76 | −0.67 | 1.842 |
| Dark combination | 298.39 | 294.31 | 292.51 | 291.47 | −0.64 | 1.951 |
| Bright combination | 296.88 | 290.86 | 287.52 | 286.21 | +0.32 | 1.659 |

Each mapped case used four processes throughout. The original uniform run used four through year 10 and
eight thereafter. Differences among the mapped cases retain the same process count throughout. A check with
a uniform 0.20 map reproduced the first year's archived weather and restart files byte for byte. With
the three uniform changes and the first year of each decade in the four mapped cases, snow-free
samples covered all 1,381 land cells. The reported band reflectances agreed with the prescribed maps
within 3 × 10⁻⁸. I separately read the annual 2 m air temperatures and regenerated the 16 map updates and
the 16 starting restarts for the mapped decades. Each matched its original values exactly.

### How close the maps came to repeating

I also calculated moisture classes during the same four decades for the original uniform climate,
leaving its ground at 0.20. In that control the first comparison uses the same initial classification
as the mapped cases, inferred from the later years 31–160. Each percentage below is the proportion of
land cells that changed class relative to the preceding map. The last two columns are the shifts in
the area-weighted band means at the final update. For uniform ground they describe the central map
that would have followed from the climate.

| Surface | Year 10 | Year 20 | Year 30 | Year 40 | Short band shift | Long band shift |
|---|---:|---:|---:|---:|---:|---:|
| Uniform 0.20 | 55.1% | 43.9% | 30.0% | 18.4% | −0.00202 | −0.00288 |
| Central | 57.3% | 51.6% | 32.1% | 26.9% | +0.00188 | +0.00249 |
| Dark soil | 54.7% | 43.7% | 34.3% | 21.9% | −0.00143 | −0.00116 |
| Dark combination | 56.9% | 41.6% | 28.5% | 25.1% | −0.00188 | −0.00208 |
| Bright combination | 55.8% | 49.0% | 32.8% | 30.0% | +0.00315 | +0.00550 |

All four mapped climates reached the four-decade limit. Only the dark soil map met both band bounds
at the final update. Even there 302 cells changed class against an allowance of at most 13. The control
reclassified 254 cells in the same interval. The mean reflectance and the geographical distribution of
cover therefore need separate tests.

The central climate came closest to a zero mean energy balance in years 31–40. Over those ten years
its net gain increased by 0.189 W/m² per model year. During years 21–40 the fitted global temperature
slopes ranged from −0.174 to −0.107 K per year across the four maps. The magnitude of each exceeded the
original settling test's 0.005 K per year. A change of map divides that interval, so the slopes measure the
ongoing adjustment across two maps. An equilibrium temperature for each surface remains undetermined.

### What would distinguish the surface choices

The two soil prescriptions gave opposite signs relative to the original land. The strongest local
differences in the first decade occurred where exposed dry ground dominated. The next material
constraints are the proportion of weathered local rock and added soil, the depth and optical properties
of that soil, and the change in its reflectance when wet. The original class table divides the spectrum
at 0.70 μm while ExoPlaSim divides it at 0.75 μm. Integrating the proposed soil and foliage spectra over
the actual stellar bands would remove this approximation. The resulting endpoints should be chosen
for what the surfaces contain, before comparing their temperature response.

I would then hold two such maps fixed across the same cooler starts, including the two contrasting
polar states. Comparing the responses from each starting state would separate part of the variability
from the effect of the surface. A separate test of changing cover could use a longer climate average
and check both the spatial pattern and the energy change. Its tolerance should be set against the
variability measured under fixed ground before the test begins. The present comparison retains the
original criterion.

## 4. The calculation record

The earlier [settling study](settled_climate.md) includes the original temperature and energy tests, the
[comparison of archived fields](settled_climate.md#3-the-two-effects-of-cloud) and the input sources.
Its conclusions about convergence stand. Each ExoPlaSim continuation uses the design illumination,
the common 1,800 s time step and 400 ppm carbon dioxide. The experiments use the original 64 × 32 climate grid with
15 atmospheric levels. The cloud boxes use the corresponding prescribed illumination and a 300 K sea.
The factors multiplying ice path and particle radius stayed at one throughout.

The [numerical record](../validation/open_moon_budgets.json) identifies the calculations, including the
original files and separate diagnostic builds. The raw fields, build records, restarts and simulation logs
are under `agents/open_moon_budgets_20261211` on the compute host. The local research drive holds the
readers, reductions, tables and instrument scripts in `agents/open_moon_budgets_reading_20261211`.
Its `input_inventory.json` identifies the files there by SHA-256. The earlier research directory
`agents/settled_climate_reading_20261211/follow` supplies the baseline analyses and the records of rock,
plant and climate inputs.

The initial Morrison replay stopped on a missing table of rain properties. The second preparation copied
the original table from the stored run, verified the inputs and reproduced the 91 archived files.
The successful run is `morrison2`. The first attempt remains in its own directory. Repeated cloud records
can arrive in different orders from parallel threads. Comparisons retain the raw digests and also check
each record in order of radiation call and horizontal coordinates. The ordinary files and step budgets
are compared byte for byte.

These are numerical tests of the two selected years, the last ten days available from each cloud
simulation and one trajectory per surface. Each test of a proposed change to the optical treatment
used the same saved air on both sides of the comparison. Its effect on the global climate remains open.
