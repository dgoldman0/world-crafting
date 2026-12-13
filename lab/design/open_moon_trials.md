# Particle settling, cloud phase and the ground on the Open Moon

While the [transport and radiation study of 12 December](open_moon_transport.md) continues the cloud experiments from the same day-410 state, the ground comparisons below remain the current land tests.

**11 December 2026.** The [original climate calculations](settled_climate.md) left two questions about
clouds and a third about the surface. Under lunar gravity, the National Severe Storms Laboratory (NSSL)
microphysics scheme in Cloud Model 1 (CM1) produced a large heat discrepancy, while on cloudy columns the
global climate model ExoPlaSim reflected too much sunlight and retained too much infrared; separately, solar
absorption by the proposed soils and plants in the cooler climate remained undetermined.

**The two proposed ground treatments differed by more than a degree.** With identical plants and soil,
lowering biological crust reflectance to 60% of the underlying ground warmed the global surface by 1.21 and
1.54 K in the last five years of the two ten-year comparisons, and by 0.79 and 0.50 K against the original
uniform ground—shifts that capture transient adjustment.

In the new CM1 trials, most of the extra heat traced to rain that retained mass after scalar transport drove
its particle count negative; preserving that condensate reduced the 60-day microphysical heat excess from
12.02 to 0.29 W/m² while the repaired atmosphere continued to cool. Predicting mixed phase improved cloud
radiation in both spectral regions, although large errors remained in the climate model's prediction of
cloud amount and particle area.

Throughout these radiation and climate calculations, the global comparisons fix design illumination at full
strength and carbon dioxide at 400 ppm, the cloud boxes retain the prescribed illumination of the original
300 K sea experiment, and both calibration factors on ice path and radius remain at one. Both optional
patches are confined to this study, leaving the original configurations and their criteria available for
comparison.

[Numerical results and input records](../validation/open_moon_trials.json) ·
[Earlier process comparisons](open_moon_budgets.md) · [Cloud equilibrium criteria](cold_cloud_step3.md)

## 1. Condensed water and the energy budget

The earlier [NSSL diagnosis](open_moon_budgets.md#which-particles-returned-to-vapor) traced a vapor gain to
the calculation of particle settling speeds in the two-moment scheme, where each species tracks both mass
and particle count. Whenever particle count fell to its cutoff—even inside cells containing substantial
mass—a check at the start of `ziegfall1d` in `module_mp_nssl_2mom.F` transferred the condensate to vapor,
raising vapor energy while air temperature stayed fixed.

To prevent that unphysical transfer, the
[optional patch](../../models/cm1/patches/studies/retain-condensate.patch) retains positive condensate
whenever mass is at or above the species threshold and particle count falls to or below the cutoff. In those
cells, it estimates a minimum count per cubic metre from the ratio of air density times the mixing ratio to
the product of reference particle density and maximum particle volume, enforcing a floor just above the
numerical cutoff. Below the mass threshold, the local speed calculation skips the trace and CM1 retains the
stored mass and count. Restricted to the two-moment branch with graupel and no hail used here, this change
creates a particle count where the calculation lost one, so its physical accuracy depends on the particle
size distribution and, for graupel, on a density that can depart from the reference value.

### Replaying the same cells

Over 60 days, the compiled original and trial loops received the same 301,185 inputs recorded at the number
cutoff with condensate of at least 10⁻⁸ kg per kg of dry air: 300,449 had exactly zero stored particles and
736 had small nonzero counts. Every case occurred in calls covering the full set of species, as
distinguished from single-species calls during subcycling. Whereas the original routine transferred the full
selected mass to vapor, the trial retained it in every case with the expected replacement count and
unchanged vapor; because counts tally calls at a grid location, a single parcel or location can contribute
repeatedly.

| Species | Calls | Condensate transferred in the original, kg/m² over 60 days | Mean vaporization energy, W/m² |
|---|---:|---:|---:|
| Rain | 55,341 | 22.079 | 10.082 |
| Cloud droplets | 218,521 | 3.311 | 1.513 |
| Cloud ice | 5,828 | 0.020 | 0.010 |
| Snow | 13,402 | 0.023 | 0.011 |
| Graupel | 8,093 | 0.113 | 0.053 |
| Total | 301,185 | 25.545 | 11.669 |

Integrated masses in the table are dry-air-weighted domain means before rounding, with energy evaluated from
the original single-precision vapor change and local internal energy of vaporization. Alongside these
replays, the [compiled regression](../../python/climate/tests/test_nssl_number_repair.py) verifies transfer
behavior at the cutoff by checking the exact threshold, a trace with a valid count, zero mass and branches
outside the trial, while a second replay traced mass and number back through the last stage of the transport
calculation.

### Where the count changed

Repeating the original trajectory for days 410–420 saved mass and number at step start, a projection with
tendencies passed to the final scalar transport calculation, updated fields and values immediately before
and after the positivity adjustment. All 94 output and diagnostic files matched the first replay byte for
byte, and the same 33,920 selected transfers agreed across all 18 recorded values after sorting by content.

Of those transfers, **33,722 arrived at the positivity adjustment with a negative number**, where `pdefq` in
`misclibs.F` sets negative values to zero and rescales remaining positive entries in a vertical column while
treating particle number and mass separately. At every selected transfer, the mass just after this operation
matched the mass passed to the settling test, and converting count to particles per cubic metre reproduced
the settling count within a relative tolerance of 3 × 10⁻⁶.

Rain accounted for 7.662 W/m² of the selected 8.786 W/m², with 4,998 of its 6,103 transfers starting from a
positive count in the projection before scalar transport while the remaining 1,105 began with zero mass and
number in that grid cell. In those 4,998 cases, the update in `solve2.F` after `advs` contributed its
tendencies produced a negative count alongside positive rain mass—reaching a median magnitude of 34.5% of
the positive projection and exceeding 1% in 4,709 cases—so subsequent conversion to vapor supplied **7.643
W/m²**.

Although this comparison locates the largest contribution within the final scalar update, the selected calls
include only cells that subsequently triggered the settling condition, giving neither a domain frequency of
negative counts nor attribution to a particular transport direction. Evaluating joint mass-and-number
transport requires comparing fluxes into and out of these cells before applying the positivity adjustment,
whereas the current retention trial acts later after the count has been lost.

### Integrating the heat over 60 days

Because day 360 was unavailable as a restart, both 60-day continuations ran from the original day-410 state
to day 470 under a 120 s step ceiling in the 32 × 32, 61-level box with lunar gravity and a prescribed 300 K
sea. A shorter-step pair used days 410–420 under a 60 s limit, with weather evolving separately in each
simulation.

| Days | Step ceiling, s | Particle treatment | Steps | Vapor gain in settling, mm/day | Excess heating, W/m² | Water residual, mm/day | Rain from steps, mm/day |
|---|---:|---|---:|---:|---:|---:|---:|
| 410–470 | 120 | Original | 44,821 | 0.42580 | +12.019 | +0.002588 | 0.71873 |
| 410–470 | 120 | Retain condensate | 43,629 | 0 | +0.294 | +0.000131 | 0.85171 |
| 410–420 | 120 | Original | 7,422 | 0.32054 | +9.079 | +0.002079 | 0.48484 |
| 410–420 | 120 | Retain condensate | 7,200 | 0 | +0.221 | −0.000167 | 0.59044 |
| 410–420 | 60 | Original | 14,400 | 0.00953 | +0.641 | −0.000453 | 0.54649 |
| 410–420 | 60 | Retain condensate | 14,400 | 0 | +0.362 | −0.000491 | 0.62182 |

Excess heating in this table equals sensible heating plus the change in vapor energy less signed heat from
freezing, melting, deposition and sublimation. As in the
[process study](open_moon_budgets.md#2-cloud-radiation-and-heat), every step was evaluated with initial
constant-volume heat capacity and local temperature-dependent internal energy of vaporization, while the
water check sums changes in vapor, liquid and frozen mass together with fallout.

Including transfers below the sampling threshold, the full settling trace accounted for +11.670 W/m² over
the original 60 days; after repair, that transfer vanished and the excess dropped in every ten-day interval,
with a smaller change at 60 s because the original 60 s run already transferred far less mass. Rain
increased at both step sizes, leaving the two repaired ten-day rain rates 0.031 mm/day apart across their
different weather sequences.

### The whole-column test

Reproducing the project's [C32 defect record](../../notes/defect_log.md), which compares several separately
estimated terms over 60 days, recovered its original +16.604 W/m² for lunar NSSL over days 360–420 and
+2.478 W/m² for the archived lunar Morrison comparison. The new paired windows use 480 three-hourly domain
means and accumulated rain at both boundaries: storage sums the trend in heat-capacity-weighted air
temperature times mean constant-pressure heat capacity and the trend in precipitable water times latent
heat, whereas heating of the levels uses the model's radiative tendencies and constant-volume heat capacity.

| 60-day quantity, W/m² except rain | Original | Retain condensate |
|---|---:|---:|
| Heat storage rate, including vapor | +2.953 | −18.456 |
| Radiative heating of the levels | −34.878 | −45.820 |
| Surface sensible heat | +2.316 | +2.532 |
| Latent heat from accumulated rain | +20.800 | +24.649 |
| Rain from accumulation, mm/day | 0.719 | 0.852 |
| Latent heat from surface evaporation | +21.119 | +22.061 |
| Storage less heating, using rain as in C32 | **+14.715** | **+0.183** |
| Storage less heating, using evaporation | +14.396 | +2.770 |
| Trend in storage less accumulated heating, using evaporation | +15.125 | +1.309 |

That small C32 remainder depends on the choice of water term: because rain exceeded evaporation while the
repaired column dried, using evaporation as incoming vapor energy increases the remainder by 2.588 W/m². A
second methodological difference arises because the slope of stored energy weights heating more heavily near
the middle of the interval, whereas mean flux weights every sample equally.

For the last row, the instantaneous product of heat capacity and radiative tendency at each level was
integrated alongside sensible and evaporation fluxes using trapezoids between three-hour records before
fitting the trend in stored energy less that integral across all 480 records. Evaluating each interval from
its left or right sample yields +1.331 and +1.287 W/m² in the repaired case, while differencing the
endpoints yields +0.911 W/m²; every diagnostic confirms a large drop in the discrepancy, though exact
residual values depend on energy definition, sample spacing and averaging procedure while the step
calculation covers microphysics alone.

### Adjustment after the repair

Both 60-day windows still fail the equilibrium test, as the original exceeded four of the nine limits and
the repaired box exceeded eight. Energy storage below cloud top shifted from +3.52 to −19.50 W/m² against a
±3 W/m² bound, while between the two 30-day halves of the repaired run mean temperature fell 0.538 K against
a 0.15 K limit and cold ice path rose by 283.70 g/m², equal to 77.9% of its 60-day mean. Because the box
began in a climate warmed by substantial excess heating, its ongoing post-repair cooling precludes using the
new cloud effect as an equilibrium target.

Assessing the repair further requires continuing through adjustment into a fresh equilibrium window tested
under the same nine limits, while recognizing that the inferred minimum count affects cloud and rain
particle sizes and optical properties; C32 therefore remains open pending both the joint transport test and
an equilibrium window.

## 2. Predicting how much of a cloud is frozen

On the original CM1 levels, the new phase rule reduced the mean absolute error in frozen path from **22.21
to 2.98 g/m²** under NSSL, from **6.70 to 2.03 g/m²** under Morrison, and from **10.69 to 1.04 g/m²** with
the particle repair. Averaged over solar masks and columns as sums of absolute layer differences, all three
comparisons use CM1's condensate amount in each cloudy layer, leaving prediction of condensate amount and
particle area from global model fields as a separate problem.

### The physical assumptions

Standard ExoPlaSim applies ice optics only below 235.15 K even though warmer layers can contain considerable
snow, so the [study patch](../../models/exoplasim/patches/studies/cloud-phase.patch) adopts the liquid
fraction from the European Centre for Medium-Range Weather Forecasts'
[Integrated Forecasting System, cycle 48r1, part IV, equation 7.6](https://www.ecmwf.int/sites/default/files/2023-06/Part-IV-Physical-Processes.pdf#page=115).
Liquid occupies zero below 250.16 K, the entire cloud above 273.16 K, and the square of (T − 250.16 K) / 23
K in between; because the forecasting system applies that relation only to selected cloud sources, extending
it to the full condensate path including falling snow remains a hypothesis for these columns.

Assigning equal mass per unit covered area to the liquid and frozen portions inside each cloudy layer makes
frozen fraction by mass equal to frozen fraction by area. Before coupling one layer to the next, the code
averages the corresponding solar reflection and transmission coefficients in both bands alongside the
infrared transmissions, representing separate patches of ice and liquid within a layer whereas ice crystals
and droplets mixed along a single ray could behave differently.

Evaluation drew on the two ten-day records from the
[earlier comparison](open_moon_budgets.md#2-cloud-radiation-and-heat) (with Morrison covering days
290–300), its shorter-step NSSL control, and both new day-410 to day-420 trials, where “Retained” denotes NSSL
with the particle repair and unmarked ceilings are 120 s. Each ten-day record supplies 2,560 sampled columns
over a 300 K sea with identical air seen by both radiation codes under a 551.58 W/m² beam normal at 42.05°
from vertical and sea reflectance of 0.08. CM1's Rapid Radiative Transfer Model for General Circulation
Models (RRTMG) provides the reference across its 112 solar and 140 infrared spectral masks per column, while
weather varies between samples.

### What the global model can predict

Interpolating air and cloud fraction from CM1 to the 15 global levels allows ExoPlaSim to diagnose
condensate amount and apply its own ice radius table. Each entry below reports the change under cloud
relative to clear air in **absorbed sunlight / retained infrared** at the top of the atmosphere in W/m²,
while the last two columns give mean absolute differences between paired columns so opposing column errors
accumulate.

| Microphysics | CM1 | Standard | Mixed phase | Standard absolute error | Mixed phase absolute error |
| --- | ---: | ---: | ---: | ---: | ---: |
| Morrison | −16.94 / +25.56 | −46.12 / +57.85 | −36.40 / +56.65 | 31.73 / 34.36 | 23.57 / 33.46 |
| NSSL | −32.92 / +40.51 | −92.73 / +88.55 | −57.31 / +80.53 | 66.10 / 53.65 | 39.02 / 48.95 |
| Retained | −9.34 / +11.07 | −81.47 / +90.36 | −57.89 / +86.66 | 72.53 / 79.46 | 49.23 / 75.87 |
| NSSL 60 s | −14.06 / +19.01 | −80.43 / +90.06 | −56.62 / +86.24 | 68.65 / 72.20 | 45.32 / 68.52 |
| Retained 60 s | −9.38 / +11.37 | −78.94 / +89.36 | −56.84 / +85.78 | 69.94 / 78.17 | 48.34 / 74.72 |

Mean absolute differences fell in both bands across all five samples, lowering absolute block-mean error in
24 solar comparisons and all 25 infrared comparisons across the five sets of five successive two-day blocks
(though blocks within one weather sequence are dependent). Even after repair, CM1's solar effect dropped to
about −9 W/m² while the diagnosed value under mixed phase stayed near −57 W/m², because ExoPlaSim estimated
33.47 g/m² of total cloud material in the repaired 120 s sample (against 28.00 g/m² on CM1's solar masks)
and 29.11 g/m² of frozen material (against 16.47 g/m²). Prescribing CM1's total path and masks on the same
15 levels lowered the phase rule's frozen estimate to 15.32 g/m², indicating that the climate model needs a
better prediction of cloud presence, vertical extent and condensate amount alongside the change of phase.

### Distinguishing size from phase

The table below uses the cloud masks and paths recorded at every sampled CM1 radiation call and reports the
**signed difference from CM1** in absorbed sunlight / retained infrared in W/m², where a negative first entry
indicates excess solar cooling. Because the 61-level calculation uses plane geometry whereas at 15 levels
the original curvature terms remain active and both path and the ratio of mass to radius transfer by
pressure overlap, the grid comparison includes a change in geometry, while the numerical record also
includes the 15-level plane calculation.

| Microphysics | 61, predicted phase | 61, supplied phase | 61, supplied phase and size | 15, supplied phase and size |
| --- | ---: | ---: | ---: | ---: |
| Morrison | −19.95 / +19.52 | −19.71 / +19.43 | −3.64 / +3.23 | −8.66 / +5.57 |
| NSSL | −23.40 / +15.60 | −21.82 / +15.13 | −2.20 / +3.94 | −9.14 / +8.94 |
| Retained | −13.74 / +8.87 | −12.19 / +8.40 | −4.59 / +2.49 | −9.88 / +4.26 |
| NSSL 60 s | −16.22 / +10.60 | −14.96 / +10.18 | −4.66 / +2.84 | −10.00 / +5.46 |
| Retained 60 s | −13.75 / +8.89 | −12.27 / +8.44 | −4.70 / +2.46 | −9.95 / +4.23 |

While the first two columns differ solely in frozen share, the third also uses the radii supplied to CM1's
radiation code, combining cloud-ice and snow radii by mass-weighted harmonic mean because the extinction law
includes an inverse radius. Even with CM1's actual frozen fraction in the 120 s repaired case, ExoPlaSim's
temperature table produced a mass-weighted radius of 54.0 µm against 109.6 µm from the supplied sizes, which
represent optical equivalents after CM1's snow-path adjustment and include snow near the 130 µm upper limit.
Across all five controls with supplied phase, extrapolating the temperature table below 180 K and above 274
K affected less than 0.6% of mask-weighted frozen mass below the table and less than 0.2% above in each
band.

Replacing cloud-ice and snow radii separately and then jointly with path and phase fixed—averaging each
species' marginal effect across both possible orders—distinguishes their radiative roles on the 61 levels.
Cloud-ice and snow radii accounted for +11.01 and +5.06 W/m² of the change in absorbed sunlight under
Morrison, +8.57 and +11.05 W/m² under NSSL, and +3.68 and +3.92 W/m² with the repair, showing that both
species matter while snow's share changes with the microphysics.

### A separate estimate from ice concentration

As a further sensitivity test after comparing supplied radii, the
[Japan Meteorological Agency's 2025 global model prescription, equation 3.2.34](https://www.jma.go.jp/jma/jma-eng/jma-center/nwp/outline2025-nwp/pdf/outline2025_03.pdf#page=13)
was evaluated with all published parameters in the [calculation](../worldlab/open_moon_optics.py), setting
ice radius between 13 and 130 µm from temperature and in-cloud ice concentration in g/m³. Layer thickness
was inferred from pressure difference and ideal-gas density so that, under equal paths per cloudy area,
concentration within an ice patch equals total in-cloud path over layer thickness.

On CM1 paths, that estimate produced solar-sample harmonic mean radii of 22.5 µm for Morrison, 24.7 µm for
NSSL and 27.3 µm for repaired NSSL against CM1 effective radii of 82.9, 81.3 and 109.6 µm, leaving 15-level
diagnosed-cloud solar errors of −29.22, −44.98 and −66.36 W/m². That shortfall favors treating cloud ice and
falling snow separately in the next calculation and testing predictions of particle area and cloud
occurrence on fresh columns before modifying the coupled radiation scheme.

## 3. Soils, plants and reflectance

Whereas the earlier [surface tests](open_moon_budgets.md#3-ground-cover-under-full-light) varied soil and
updated cover after each decade, these runs fixed cover and materials beforehand and varied only the
contrast between a biological crust and the soil beneath it over identical crust area. Both maps represent
proposed optical conditions: in the pale case, crust reflectance equals the substrate value—equivalently
measuring removal of the optical contrast—whereas in the dark case its reflectance is 60% of the substrate
value in each solar band.

### What covers the ground

The lab's [earlier classification](settled_climate.md)—defined by the ratio of precipitation to potential
evaporation in the full-light climate over years 31–160—is retained here alongside all 1,381 land cells and
the mapped mare fraction of dry surface in those coordinates. Covering 6.11% of model land, that mare
fraction sets the basalt analogue area in the new [map calculation](../worldlab/open_moon_surface.py) in
place of the earlier soil map's iron-abundance interpolation and titanium darkening.

Terluna's soil study (*Soils the Open Moon can keep, by climate zone* of 3 November 2026, sections 2.1–2.5)
proposes stony ground in the driest regions, crusted sandy soils in arid areas and perennial grasses and
shrubs separated by crust in semi-arid regions. Alongside it, the atlas ground model
(`visualization/atlas/ground_kinds.py` at `33652197`) describes dark-humus steppe soils, cracking clay on
basalt and wetter ground under nearly closed vegetation, proposing 85% crust cover on stable open ground at
a reflectance ratio of 0.60. Applying that fraction to all plant gaps in the arid and semi-arid classes
places crust over 25.56% of model land. Although terrestrial measurements by
[Xiao and Bowker](https://pubmed.ncbi.nlm.nih.gov/32615433/) found a 43.4% broadband albedo reduction for
moss crust relative to bare soil at one site—incorporating roughness and moisture—applying a single contrast
to both lunar solar bands remains a design assumption.

Setting the semi-arid plant fraction to the midpoint of the soil study's proposed one third to three fifths
lowers that class from 71.65% to 46.67% plants and total land plant cover from 63.75% to 57.28%. Both maps
preserve the tree and herb proportions from earlier cover curves alongside unchanged plant fractions in the
other five classes.

| Class | Land share | Plants | Trees among plants | Green among herbs | Highland analogue | Soil multiplier |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hyper-arid | 11.6% | 3.0% | 0.0% | 0.6% | Fine andesite | 1.00 |
| Arid | 20.9% | 22.4% | 0.8% | 10.5% | Yellow sand | 1.00 |
| Semi-arid | 25.9% | 46.7% | 14.4% | 47.2% | Yellow loam | 1.00 |
| Dry sub-humid | 7.8% | 89.3% | 46.4% | 72.8% | Yellow loam | 0.75 |
| Humid | 6.2% | 94.6% | 70.5% | 84.0% | Yellow loam | 0.50 |
| Wet | 27.5% | 99.0% | 96.3% | 96.3% | Yellow loam | 0.50 |

Drawn from the ECOSTRESS material spectra in the pinned ExoPlaSim 3.4.2 archive, fine andesite represents
stony ground optically, yellow sand and yellow loam represent exposed sand and developed soil, and solid
basalt represents the mare endmember. As optical analogues for a mixture of local rock and developed soil of
unspecified depth, these choices leave grain size, organics, imported material and the sub-cell distribution
of darker clays, pale salts and loose sand as free design parameters. The experiment changes reflectance
alone, while moisture storage capacity, vegetation drag and evaporation physics retain their reference
settings.

### Water and the two solar bands

For the coupled maps, each sample spectrum—beginning at 0.34 µm in the archive—was integrated under a 5,772
K Planck spectrum across ExoPlaSim's two bands split at 0.75 µm, yielding 0.045 and 0.233 for the aspen
forest spectrum used for trees. The
[earlier terrestrial canopy estimates](land_albedo.md#3-from-a-cover-class-to-two-band-albedos) supply green
herbs at 0.09 and 0.30 and dry herbs at 0.15 and 0.35 while retaining the 0.70 µm band approximation. Each
pair below refers to the short and long solar bands, using the Biosphere–Atmosphere Transfer Scheme (BATS)
saturation multiplier of 0.50 from the earlier table.

| Substrate analogue | Nominal dry reflectance | Saturated assumption |
|---|---:|---:|
| Fine andesite | 0.203 / 0.212 | 0.102 / 0.106 |
| Yellow sand | 0.224 / 0.433 | 0.112 / 0.217 |
| Yellow loam | 0.171 / 0.369 | 0.086 / 0.184 |
| Solid basalt | 0.127 / 0.179 | 0.064 / 0.089 |

Over snow-free land, these prescriptions produce area means of **0.126 / 0.300** for pale crust and **0.106
/ 0.259** for dark crust. Although soil water continues to evolve in the model and snow can cover the
surface, each soil's optical wetness follows its fixed class, leaving storm-time wetting, crust growth,
erosion and leaf-area changes outside the experiment.

### A check against measured wet and dry surfaces

To constrain the range of plausible contrasts, these assumptions were compared against laboratory
measurements released by [Sophie Fabre and Xavier Briottet, version 1.2](https://doi.org/10.57745/RV7CNY),
which recorded directional reflectance at nadir under 15° illumination over 0.40–2.50 µm with moisture
expressed as the ratio of water mass to wet sample mass. Because radiative transfer requires hemispheric
albedo, the driest and wettest terrestrial samples tabulated below bound the range of optical contrasts.

Estimating which wavelengths reach the ground used the lab's radiative–convective tool—running the pinned
TSIS-1 solar spectrum and its thermal extension on a 0.202–5 µm grid—at 117,000 Pa dry surface pressure, 400
ppm carbon dioxide, its Manabe–Wetherald humidity profile, uniform 0.20 ground albedo and six solar angles.
Because the share below 0.75 µm was 56.9% at 289 K and 60.2% at 300 K while measured wavelengths accounted
for 95.5% of surface light in the cooler calculation, spectral weights were normalized within the measured
part of each band, yielding clear-sky weights separate from the coupled model's cloud and illumination
histories.

| Sample | Water, driest to wettest | Driest, 289 K spectrum | Wettest, 289 K spectrum | Wet / dry |
|---|---:|---:|---:|---:|
| River sand | 2–18% | 0.171 / 0.251 | 0.137 / 0.184 | 0.80 / 0.73 |
| Montgiscard clay loam | 4–33% | 0.176 / 0.365 | 0.140 / 0.232 | 0.80 / 0.64 |
| Saint-Julien clay loam | 6–28% | 0.512 / 0.680 | 0.335 / 0.450 | 0.65 / 0.66 |

In every pair, the wettest sample retained more than half its driest reflectance in both bands, and the two
clay loams differed more from each other than either shifted between measured moisture extremes. Assigning
measured river sand to the arid highlands and one measured clay loam from the semi-arid class onward—while
retaining dry, midpoint and wet class assignments and reweighting other archive spectra by the clear lunar
spectrum—yields the two offline alternatives below, confirming that ground texture alone is too broad a
description for an optical prescription.

### Immediate solar effect at fixed air

Repeating the [earlier column calculation](settled_climate.md) for each material choice across 33,144
cases—two samples per land cell across 12 years spanning years 41–160 with identical air, clouds, incident
light and season within every pair—reproduced the earlier central map's 12 recorded annual differences
within 10⁻⁸ W/m². Relative to uniform 0.20 land, the prescribed crust contrast raised global
top-of-atmosphere solar absorption by 1.305–1.506 W/m² across the 12 years; the first row below reports the
maps used in the coupled experiments, whereas the remaining rows show offline sensitivities weighted by the
289 K spectrum.

| Material choice | Pale crust, W/m² | Dark crust, W/m² | Difference, W/m² |
|---|---:|---:|---:|
| Prescribed maps | −0.11 | +1.31 | +1.42 |
| Same samples with surface spectral weights | −0.65 | +0.86 | +1.51 |
| River sand and Montgiscard loam | +0.38 | +1.52 | +1.14 |
| River sand and Saint-Julien loam | −2.15 | −0.13 | +2.02 |

Changing only the loam in the dark-crust calculation moved global solar absorption by **1.66 W/m²**,
matching the 1.66 W/m² contrast at 300 K. Although these measured samples span plausible optical contrasts
for investigation, the soil composition and water content of exposed areas determine how much of that range
a specific design occupies, while climate adjustment governs the resulting temperature response.

Separating wetting sensitivity from loam choice under dark crust with unchanged basalt shows that shifting
exposed river sand and loam together from their driest to wettest measured states adds 0.64 W/m² for
Montgiscard and 1.29 W/m² for Saint-Julien. By comparison, applying the prescribed factor of one half across
the entire exposed mineral surface including rock adds 1.90 W/m² in the dark case and 2.62 W/m² in the pale
case, yielding limiting fixed-foliage bounds whose realistic area means depend on how often exposed ground
stays damp under daylight.

## 4. Fixed land maps from two cooler climates

Whereas the earlier 40-year evolving-map runs began in a warmer climate and continued cooling as cover
changed, these trials fixed the new maps and compared each against the archived climate with 0.20
reflectance in both bands. Starting from two design-run restarts ending at global mean surface temperatures
of 288.552 and 288.673 K—whose following years, 71 and 118, began with dry and moist northern polar air
respectively—samples the response across two contrasting circulation states from one simulation.

Each ten-year continuation ran the reference executable on eight processes with the original inputs,
replacing only the two spectral background fields and their weighted mean across all 14 monthly records in a
copied restart—a step verified by rewriting 0.20 to reproduce the entire restart byte for byte at both
dates. Contrast between the pale and dark maps is confined to 608 arid and semi-arid cells (28.88% of the
globe), leaving plant cover, substrate, surface water physics and initial snow identical within each pair.

Verification checked all 120 outputs per year, the final step, continuation from each preceding restart,
both factors across all 15 levels and the carbon dioxide setting. Across 6,573,311 snow-free land
observations from outputs 2–120—with every one of the 1,381 land cells contributing every year—the maximum
reflectance discrepancy in either band was 1.5 × 10⁻⁸, matching the 1.5 × 10⁻⁸ bound verified separately on
the first output.

### Temperature, energy and rain

The first table lists means over years six through ten after each restart, where positive net flux denotes
net downward gain at the top of the atmosphere and rain denotes area-mean precipitation.

| Model years | Land | Surface, K | Absorbed sunlight, W/m² | Outgoing infrared, W/m² | Net, W/m² | Rain, mm/day | Rain on land, mm/day |
|---|---|---:|---:|---:|---:|---:|---:|
| 76–80 | Uniform | 288.020 | 210.788 | 210.942 | −0.154 | 1.6754 | 1.7750 |
| 76–80 | Pale crust | 287.598 | 210.205 | 210.080 | +0.125 | 1.6516 | 1.7302 |
| 76–80 | Dark crust | 288.808 | 211.931 | 211.758 | +0.173 | 1.7174 | 1.8314 |
| 123–127 | Uniform | 289.093 | 210.760 | 210.415 | +0.345 | 1.6888 | 1.7639 |
| 123–127 | Pale crust | 288.053 | 210.169 | 210.589 | −0.421 | 1.6758 | 1.7577 |
| 123–127 | Dark crust | 289.597 | 211.753 | 211.652 | +0.101 | 1.7286 | 1.8221 |

Pairing matched years, the next table separates global temperature changes over the first and second five
years while restricting the two rightmost columns to the arid and semi-arid cells over the second five
years, with surface solar flux defined as net downward.

| After year | Difference | Early global, K | Late global, K | Ten years, K | Late global net, W/m² | Late local, K | Late local surface solar, W/m² |
|---|---|---:|---:|---:|---:|---:|---:|
| 70 | Pale less uniform | −0.277 | −0.422 | −0.349 | +0.279 | −0.608 | −5.961 |
| 70 | Dark less uniform | +0.349 | +0.789 | +0.569 | +0.327 | +0.852 | −2.205 |
| 70 | Dark less pale | +0.626 | +1.211 | +0.918 | +0.048 | +1.460 | +3.755 |
| 117 | Pale less uniform | −0.339 | −1.039 | −0.689 | −0.765 | −1.318 | −5.224 |
| 117 | Dark less uniform | +0.341 | +0.505 | +0.423 | −0.243 | +0.512 | −2.043 |
| 117 | Dark less pale | +0.680 | +1.544 | +1.112 | +0.522 | +1.829 | +3.181 |

### Solar and infrared changes

Paired differences over the last five years of each pair appear below in W/m², with all-sky fluxes, global
net flux and temperatures evaluated from interval means throughout. Because the model saves only one
clear-sky diagnostic step per 143-step interval on the same run's air with clouds removed, subtracting that
sample from the interval mean in the cloud columns introduces the sampling error recorded in
[defect C29](../../notes/defect_log.md).

| Model years | Difference | Clear solar sample | Solar difference | Clear infrared sample | Infrared difference | Net |
|---|---|---:|---:|---:|---:|---:|
| 76–80 | Pale less uniform | −0.198 | −0.385 | +0.817 | +0.045 | +0.279 |
| 76–80 | Dark less uniform | +1.973 | −0.830 | −1.070 | +0.254 | +0.327 |
| 76–80 | Dark less pale | +2.171 | −0.445 | −1.888 | +0.209 | +0.048 |
| 123–127 | Pale less uniform | −0.279 | −0.312 | +0.492 | −0.666 | −0.765 |
| 123–127 | Dark less uniform | +1.954 | −0.961 | −1.174 | −0.063 | −0.243 |
| 123–127 | Dark less pale | +2.233 | −0.649 | −1.665 | +0.603 | +0.522 |

Counting both solar and infrared fluxes as positive downward, this decomposition incorporates coupled
changes in air, cloud and snow, whereas the fixed-air calculations in section 3 isolate the immediate change
in absorption for the same atmosphere.

Relative to uniform ground, the pale map reduced solar absorption by 0.58 and 0.59 W/m² from the two starts
while its outgoing infrared response reversed from a 0.86 W/m² reduction to a 0.17 W/m² increase. **The
shift in the all-sky infrared response was concentrated in the north.** Evaluated from interval means, grid
cells north of 30° N contributed +1.14 W/m² to the global change of +1.04 W/m² in outgoing infrared against
−0.11 W/m² from other latitudes (subject to rounding), while the pale climate contained 2.78 and 8.81 kg/m²
less vapor respectively than the uniform climate.

Under the downward convention of the table, the sampled infrared difference attributed to clouds shifted
from +0.045 to −0.666 W/m², with cells north of 30° N supplying −0.61 W/m² of that −0.71 W/m² swing.
Attributing that shift physically requires accumulating clear-sky and all-sky fluxes over identical steps,
as performed on paired columns in section 2.

### How much temperature depends on the ground

Dark crust gave a warmer global surface in all 20 matched years, averaging 0.92 and 1.11 K above the pale
case across the two decades taken separately. From years six through ten, arid and semi-arid regions
absorbed an additional 3.76 and 3.18 W/m² at the ground and warmed locally by 1.46 and 1.83 K relative to
pale crust, accompanying global differences of 1.21 and 1.54 K and land precipitation gains of 0.101 and
0.064 mm/day.

During those five years, the dark climate absorbed an extra 1.73 and 1.58 W/m² globally at the top of the
atmosphere while emitting an extra 1.68 and 1.06 W/m² of outgoing infrared. Consequently, net energy gain
differed by only 0.05 W/m² in the first pair and 0.52 W/m² in the second, leaving individual energy balances
and trends open.

Baseline choice matters as well: against uniform 0.20 land, the darker map warmed both climates by less than
a degree while the pale map cooled both, yet every comparison with uniform ground simultaneously alters the
substrate map, solar-band distribution, plant contribution and crust. Only comparing the two mapped surfaces
isolates the prescribed crust contrast; one trajectory per map and start checks sign across these two
initial states, whereas the original joint temperature-and-energy trend test requires a 20-year window.

### Which comparisons would narrow the uncertainty

On land, the next decision centers on the exposed material inside the 608 cells where the maps differ, since
the two terrestrial loams yield sharply different solar absorption even under identical vegetation.
Specifying a measured mixture of pale mineral sediment, organic soil and basalt—together with the share of
stable gaps acquiring a crust and the time each spends wet in daylight—would constrain spectrum choice.
Until then, these two fixed maps measure sensitivity to crust contrast while leaving other soil choices
open, after which a selected map can continue from both starts through the original settling test before
coupling cover updates to climate.

For clouds, resolving the transport discrepancy precedes the optical comparison: replaying rain fluxes into
cells with conflicting mass and number would test a joint update, and a longer post-correction run can check
whether cloud and energy statistics settle. Once settled columns exist, remaining radiation errors warrant
separate tests of cloud frequency, water path and the particle areas of snow and cloud ice, while neither
trial warrants changing the two ice calibration factors.

## 5. Calculation record

Experimental settings, hashes, three-hour and step budgets, paired radiation and material comparisons, and
annual responses are recorded in the [numerical record](../validation/open_moon_trials.json). The
[prior record](../validation/open_moon_budgets.json) identifies the original radiation samples, earlier rock
and climate grids and the year-71 and year-118 replay checks—both of which reproduced original field output
and the next restart byte for byte—while the [settling test](settled_climate.md) retains its original
20-year criteria.

* Separate CM1 builds from r22.0 with the lab series through patch 15 apply identical probes to both 120 s
  runs, add the optional condensate patch for the two repair trials, and lower the step ceiling in the 60 s
  build. Running on four threads per ten-day segment—from the same initial restart for segment one and the
  preceding segment's six restart files thereafter—the first control segment repeated 80 domain diagnostics,
  five three-dimensional outputs, six restart files and three process records byte for byte. The cell log
  captures original-transfer inputs with condensate of at least 10⁻⁸ kg/kg of dry air, excluding smaller
  transfers that remain in the full-domain process sums.
* Radiation work uses the ExoPlaSim 3.4.2 lab series through patch 27, where pure-ice or pure-liquid
  assignment at the original threshold reproduces the control on checked columns and supplying predicted
  fractions as data reproduces the compiled mixed-phase calculation. Across all five samples, the 15-level
  driver agrees with the earlier column executable within 10⁻⁸ W/m² in its control and reproduces the
  earlier standard results on original Morrison and NSSL samples, while prescribed phase and radius serve
  strictly as diagnostic controls.
* Built on the earlier rotated rock and climate products, the land maps draw design assumptions from
  Terluna's `session-tools/agents/soils/soils_maintenance.md` and `visualization/atlas/ground_kinds.py`,
  alongside plant-type weights from earlier atlas cover curves, while remaining independent of Terluna's
  climate runs. Licensed under CC BY-NC-SA terms, Fabre and Briottet's instrument description, moisture
  table and three original reflectance files matched repository checksums and are identified alongside the
  pinned solar spectrum in the input record, while raw laboratory and library spectra stay outside the
  repository.
* On the compute machine, `agents/moon_follow_20261211_i7ZdX3CS` stores the runs, builds, inputs, diagnostic
  probes and logs, while the local research drive archives the analysis, source records, input inventory and
  report in `agents/moon_follow_reading_20261211`. Those records identify every source file used for each
  calculation, including the guard against empty spectrum inputs added after land runs began, after which
  the revised reader produced a byte-identical file of surface fields.

Taken together, this work tests numerical behavior and physical hypotheses on this configuration across
paired model cloud columns, terrestrial surface measurements and coupled land continuations spanning two
initial conditions from one climate trajectory.
