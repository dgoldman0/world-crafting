# Particle settling, cloud phase and the ground on the Open Moon

The [transport and radiation study of 12 December](open_moon_transport.md) continues the cloud experiments from the same day-410 state. The ground comparisons below remain the current land tests.

**11 December 2026.** The [original climate calculations](settled_climate.md) left two questions about the clouds. The National Severe Storms Laboratory (NSSL) microphysics scheme in Cloud Model 1 (CM1) produced a large heat discrepancy under lunar gravity. On cloudy columns, the global climate model ExoPlaSim reflected too much sunlight and retained too much infrared. A third question concerned how much sunlight the proposed soils and plants would absorb in the cooler climate.

**The two proposed ground treatments differed by more than a degree.** With the same plants and soil, reducing the reflectance of the biological crust to 60% of the underlying ground warmed the global surface by 1.21 and 1.54 K in the last five years of the two ten-year comparisons. Against the original uniform ground, the darker surface was 0.79 and 0.50 K warmer. These are changes during adjustment.

The new CM1 trials located most of the extra heat in rain that retained mass after the transport calculation drove its particle count negative. Preserving the water reduced the microphysical heat excess from 12.02 to 0.29 W/m² over 60 days. The repaired atmosphere was still cooling. Predicting mixed phase improved the cloud effects in both spectral regions, while large errors remained in the climate model's prediction of cloud amount and particle area.

The global comparisons hold the design illumination at full strength and carbon dioxide at 400 ppm. The cloud boxes keep the prescribed illumination of the original 300 K sea experiment. Both calibration factors on ice path and radius remain at one throughout the radiation and climate calculations. The two optional patches are confined to the study. The original configurations and their criteria remain available for comparison.

[Numerical results and input records](../validation/open_moon_trials.json) · [Earlier process comparisons](open_moon_budgets.md) · [Cloud equilibrium criteria](cold_cloud_step3.md)

## 1. Condensed water and the energy budget

The earlier [NSSL diagnosis](open_moon_budgets.md#which-particles-returned-to-vapor) traced a gain of vapor to the calculation of particle settling speeds. In the two-moment scheme each species has a mass and a particle count. A check at the start of `ziegfall1d` in `module_mp_nssl_2mom.F` transferred condensate to vapor whenever the count fell to its cutoff, even in cells with substantial mass. Vapor energy rose while the air temperature stayed fixed.

The [optional patch](../../models/cm1/patches/studies/retain-condensate.patch) retains positive condensate. For mass above or at the species threshold and a count at or below the cutoff it estimates a minimum count per cubic metre from air density times the mixing ratio divided by the product of reference particle density and maximum particle volume. It also enforces a count just above the numerical cutoff. Below the mass threshold the local speed calculation skips the trace, while CM1 retains the stored mass and count. The change is restricted to the two-moment branch used here with graupel and no hail. It creates a particle count where the calculation has lost one. Its physical accuracy depends on the particle size distribution and, for graupel, on a density that can depart from the reference value.

### Replaying the same cells

The compiled original and trial loops received the same 301,185 inputs recorded over 60 days at the number cutoff with condensate of at least 10⁻⁸ kg per kg of dry air. Of these, 300,449 had exactly zero stored particles and 736 had small nonzero counts. These cases all occurred in calls covering the full set of species, as distinguished from calls for one species during subcycling. The original transferred the full selected mass to vapor. The trial retained it in every case, with the expected replacement count and unchanged vapor. The counts are calls at a grid location, so a parcel or location can contribute repeatedly.

| Species | Calls | Condensate transferred in the original, kg/m² over 60 days | Mean vaporization energy, W/m² |
|---|---:|---:|---:|
| Rain | 55,341 | 22.079 | 10.082 |
| Cloud droplets | 218,521 | 3.311 | 1.513 |
| Cloud ice | 5,828 | 0.020 | 0.010 |
| Snow | 13,402 | 0.023 | 0.011 |
| Graupel | 8,093 | 0.113 | 0.053 |
| Total | 301,185 | 25.545 | 11.669 |

The integrated masses are dry-air-weighted domain means before rounding. For energy I used the original single-precision vapor change and the local internal energy of vaporization. The [compiled regression](../../python/climate/tests/test_nssl_number_repair.py) also checks the exact threshold, a trace with a valid count, zero mass and branches outside the trial. These tests verify the transfer at the cutoff. A second replay traced the mass and number back through the last stage of the transport calculation.

### Where the count changed

For days 410–420 I repeated the original trajectory, saving the mass and number at the start of the step, a projection with the tendencies entering the final scalar transport calculation, the updated fields and the values immediately before and after the positivity adjustment. All 94 output and diagnostic files matched the first replay byte for byte. The same 33,920 selected transfers matched in all 18 recorded values after sorting by their contents.

Of those transfers, **33,722 had a negative number entering the positivity adjustment**. The routine `pdefq` in `misclibs.F` sets negative values to zero and scales the remaining positive entries in a vertical column. It treats particle number and mass separately. At every selected transfer the mass just after this operation matched the mass entering the settling test. Converting the count to particles per cubic metre reproduced the settling count to within a relative tolerance of 3 × 10⁻⁶.

Rain accounted for 7.662 W/m² of the selected 8.786 W/m². Among 6,103 rain transfers, 4,998 had a positive count in the projection before scalar transport. In these cases the update in `solve2.F`, after `advs` contributed its tendencies, produced a negative count while the rain mass stayed positive. The negative count had a median magnitude of 34.5% of its positive projection. Its magnitude exceeded 1% of that projection in 4,709 cases. For all 4,998, the subsequent conversion to vapor supplied **7.643 W/m²**. The remaining 1,105 selected rain transfers began with zero mass and number in that grid cell.

This comparison locates the largest contribution within the final scalar update. The selected calls include only cells that subsequently met the settling condition. They give neither a domain frequency of negative counts nor an attribution to a particular transport direction. A test of joint mass and number transport should compare the fluxes into and out of these cells before applying the positivity adjustment. The current retention trial acts later, after the count has been lost.

### Integrating the heat over 60 days

Both continuations began from the original day-410 state and ended at day 470. Day 360 was unavailable as a restart. The 32 × 32 box has 61 vertical levels, lunar gravity and a prescribed 300 K sea. The 120 s ceiling applies to the longer integrations. The shorter-step pair uses days 410–420 and a 60 s limit. Weather evolves separately in each simulation.

| Days | Step ceiling, s | Particle treatment | Steps | Vapor gain in settling, mm/day | Excess heating, W/m² | Water residual, mm/day | Rain from steps, mm/day |
|---|---:|---|---:|---:|---:|---:|---:|
| 410–470 | 120 | Original | 44,821 | 0.42580 | +12.019 | +0.002588 | 0.71873 |
| 410–470 | 120 | Retain condensate | 43,629 | 0 | +0.294 | +0.000131 | 0.85171 |
| 410–420 | 120 | Original | 7,422 | 0.32054 | +9.079 | +0.002079 | 0.48484 |
| 410–420 | 120 | Retain condensate | 7,200 | 0 | +0.221 | −0.000167 | 0.59044 |
| 410–420 | 60 | Original | 14,400 | 0.00953 | +0.641 | −0.000453 | 0.54649 |
| 410–420 | 60 | Retain condensate | 14,400 | 0 | +0.362 | −0.000491 | 0.62182 |

The excess in this table is sensible heating plus the change in vapor energy less the signed heat from freezing, melting, deposition and sublimation. As in the [process study](open_moon_budgets.md#2-cloud-radiation-and-heat), I evaluated each step with the initial heat capacity at constant volume and the local temperature-dependent internal energy of vaporization. The water check sums the changes in vapor, liquid and frozen mass and the fallout.

The full settling trace accounts for +11.670 W/m² in the original 60 days, including transfers below the sampling threshold. After repair, the transfer vanished and the excess dropped in each ten-day interval. At 60 s the original already made far fewer transfers by mass. The smaller change in excess at 60 s is consistent with the smaller amount of vapor returned. Rain increased at both step sizes. The two repaired ten-day rain rates still differ by 0.031 mm/day, a difference that includes their different weather.

### The whole-column test

The project's [C32 defect record](../../notes/defect_log.md) compares several separately estimated terms over 60 days. I reproduced its original +16.604 W/m² for lunar NSSL over days 360–420 and +2.478 W/m² for the archived lunar Morrison comparison. The new paired windows use 480 domain means spaced three hours apart and the accumulated rain at both boundaries. Storage combines the trend in the heat-capacity-weighted air temperature times mean heat capacity at constant pressure and the trend in precipitable water times latent heat. Heating of the levels uses the model's radiative tendencies and heat capacity at constant volume.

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

The small C32 remainder depends on the choice of water term. Rain exceeded evaporation as the repaired column dried, so using evaporation as the incoming vapor energy increases the remainder by 2.588 W/m². There is a second difference in the original calculation. The slope of stored energy gives more weight to heating near the middle of the interval, while the mean flux gives each sample equal weight.

For the last row I integrated the instantaneous product of heat capacity and radiative tendency at each level along with the sensible and evaporation fluxes, using trapezoids between the three-hour records. I then fitted the trend in stored energy less that integral over the same 480 records. Taking the left or right sample of each interval gives +1.331 and +1.287 W/m² in the repaired case. Using the endpoint change over those records gives +0.911 W/m². These diagnostics agree on a large reduction in the discrepancy. The residual depends on the energy definition, sample spacing and averaging procedure. The step calculation covers microphysics alone.

### Adjustment after the repair

The 60-day equilibrium test still rejects both windows. The original exceeded four of the nine limits and the repaired box exceeded eight. The rate of energy storage below the cloud top changed from +3.52 to −19.50 W/m², against a bound of ±3 W/m². Between the two 30-day halves of the repaired run, the mean temperature fell 0.538 K against a 0.15 K limit, and the cold ice path rose by 283.70 g/m², equivalent to 77.9% of its 60-day mean. The box began in a climate that had received substantial excess heating. Its cooling after the repair precludes using the new cloud effect as an equilibrium target.

The next test of the repair requires a continuation through adjustment and a fresh equilibrium window using the same nine limits. The inferred minimum count affects the size and optical properties of cloud and rain. C32 remains open pending the joint transport test and an equilibrium window.

## 2. Predicting how much of a cloud is frozen

On the original CM1 levels, the new phase rule reduced the mean absolute error in frozen path from **22.21 to 2.98 g/m²** under NSSL and from **6.70 to 2.03 g/m²** under Morrison. With the particle repair, the NSSL error fell from **10.69 to 1.04 g/m²**. These are sums of absolute layer differences averaged over the solar masks and columns. All three comparisons use CM1's condensate amount in each cloudy layer. Predicting the amount of condensate and the area of the particles from the global model's fields is a separate problem.

### The physical assumptions

The standard ExoPlaSim ice treatment uses ice optics below 235.15 K. Warmer layers can contain considerable snow. For the [study patch](../../models/exoplasim/patches/studies/cloud-phase.patch) I used the liquid fraction in the European Centre for Medium-Range Weather Forecasts' [Integrated Forecasting System, cycle 48r1, part IV, equation 7.6](https://www.ecmwf.int/sites/default/files/2023-06/Part-IV-Physical-Processes.pdf#page=115). Liquid occupies zero below 250.16 K and the entire cloud above 273.16 K. In between, its fraction is the square of (T − 250.16 K) / 23 K. That relation applies to selected cloud sources in the forecasting system. Extending it to the full condensate path, including falling snow, is a hypothesis for these columns.

Within each cloudy layer I assigned equal mass per unit covered area to the liquid and frozen portions. The frozen fraction by mass then equals the frozen fraction by area. The code averages the corresponding solar reflection and transmission coefficients in both bands and the infrared transmissions before coupling one layer to the next. The calculation represents separate patches of ice and liquid within a layer. Ice crystals and droplets mixed along a single ray could behave differently.

I used the two ten-day records from the [earlier comparison](open_moon_budgets.md#2-cloud-radiation-and-heat), its shorter-step NSSL control, and both new day-410 to day-420 trials. Morrison covers days 290–300. “Retained” denotes NSSL with the particle repair. Unmarked ceilings are 120 s. Each ten-day record contains 2,560 sampled columns at a sea temperature of 300 K. Radiation sees the same air in each pair, with the beam at 42.05° from vertical, incident irradiance of 551.58 W/m² normal to the beam, and sea reflectance 0.08. The reference is CM1's Rapid Radiative Transfer Model for General Circulation Models (RRTMG). The solar and infrared calculations use their own 112 and 140 spectral masks per column. The weather varies between samples.

### What the global model can predict

The first comparison uses air and cloud fraction interpolated from CM1 to the 15 global levels. ExoPlaSim diagnoses the condensate amount and uses its own ice radius table. Each entry is the change under cloud relative to clear air in **absorbed sunlight / retained infrared** at the top of the atmosphere, in W/m². The last two columns give the mean absolute differences between paired columns, so errors of opposite sign in different columns accumulate.

| Microphysics | CM1 | Standard | Mixed phase | Standard absolute error | Mixed phase absolute error |
| --- | ---: | ---: | ---: | ---: | ---: |
| Morrison | −16.94 / +25.56 | −46.12 / +57.85 | −36.40 / +56.65 | 31.73 / 34.36 | 23.57 / 33.46 |
| NSSL | −32.92 / +40.51 | −92.73 / +88.55 | −57.31 / +80.53 | 66.10 / 53.65 | 39.02 / 48.95 |
| Retained | −9.34 / +11.07 | −81.47 / +90.36 | −57.89 / +86.66 | 72.53 / 79.46 | 49.23 / 75.87 |
| NSSL 60 s | −14.06 / +19.01 | −80.43 / +90.06 | −56.62 / +86.24 | 68.65 / 72.20 | 45.32 / 68.52 |
| Retained 60 s | −9.38 / +11.37 | −78.94 / +89.36 | −56.84 / +85.78 | 69.94 / 78.17 | 48.34 / 74.72 |

Both bands had smaller mean absolute differences in all five samples. Across the five sets of five successive two-day blocks, the absolute block mean error fell in 24 solar comparisons and all 25 infrared comparisons. Blocks from the same weather sequence are dependent. After repair the solar effect in CM1 fell to about −9 W/m², while the diagnosed value under the new rule remained near −57 W/m². The global model estimated 33.47 g/m² of total cloud material in the repaired 120 s sample, compared with 28.00 g/m² on the solar masks. Its estimate of the frozen part alone was 29.11 g/m² against 16.47 g/m². When I prescribed CM1’s total path and masks on the same 15 levels, the phase rule estimated 15.32 g/m² of frozen material. The climate model needs a better prediction of the presence, vertical extent and amount of cloud in addition to the change of phase.

### Distinguishing size from phase

For the next comparison I supplied the cloud masks and paths recorded at every sampled CM1 radiation call. Each entry is the **signed difference from CM1** in absorbed sunlight / retained infrared, in W/m². A negative first entry means excess solar cooling. The 61-level calculation uses plane geometry. At 15 levels the original curvature terms are active, and the path and the mass divided by radius are transferred by pressure overlap. The grid comparison therefore includes a change in geometry. The numerical record also gives the 15-level plane calculation.

| Microphysics | 61, predicted phase | 61, supplied phase | 61, supplied phase and size | 15, supplied phase and size |
| --- | ---: | ---: | ---: | ---: |
| Morrison | −19.95 / +19.52 | −19.71 / +19.43 | −3.64 / +3.23 | −8.66 / +5.57 |
| NSSL | −23.40 / +15.60 | −21.82 / +15.13 | −2.20 / +3.94 | −9.14 / +8.94 |
| Retained | −13.74 / +8.87 | −12.19 / +8.40 | −4.59 / +2.49 | −9.88 / +4.26 |
| NSSL 60 s | −16.22 / +10.60 | −14.96 / +10.18 | −4.66 / +2.84 | −10.00 / +5.46 |
| Retained 60 s | −13.75 / +8.89 | −12.27 / +8.44 | −4.70 / +2.46 | −9.95 / +4.23 |

The first two columns differ only in the frozen share, while the third also uses the radii supplied to CM1's radiation code. I combined the cloud ice and snow radii by their mass-weighted harmonic mean since the extinction law includes an inverse radius. In the 120 s repaired case, even with CM1's actual frozen fraction, the temperature table produced a mass-weighted radius of 54.0 µm against 109.6 µm from the supplied sizes. Those sizes include snow near the 130 µm upper limit in the radiation inputs. They describe optical equivalents after CM1's adjustment of the snow path. In the controls with supplied phase, the temperature table extrapolates below 180 K and above 274 K. In the five samples less than 0.6% of the mask-weighted frozen mass in each band lay below the table and less than 0.2% above.

To distinguish cloud ice from snow I replaced each species' radius separately, then both, keeping the path and phase fixed. I averaged the marginal effects of each species in the two possible orders. With Morrison the cloud-ice and snow radii accounted for +11.01 and +5.06 W/m² of the change in absorbed sunlight on the 61 levels. Under NSSL the corresponding gains were +8.57 and +11.05 W/m², falling to +3.68 and +3.92 W/m² with the repair. Both species matter, and the share due to snow changes with the microphysics.

### A separate estimate from ice concentration

After comparing the supplied radii, I tried the [Japan Meteorological Agency's 2025 global model prescription, equation 3.2.34](https://www.jma.go.jp/jma/jma-eng/jma-center/nwp/outline2025-nwp/pdf/outline2025_03.pdf#page=13) as an additional sensitivity test. The [calculation](../worldlab/open_moon_optics.py) uses in-cloud ice concentration in g/m³ and temperature, with radius limits of 13 and 130 µm. I inferred thickness from the layer's pressure difference and ideal-gas density. With equal paths per cloudy area, the concentration within an ice patch is total in-cloud path divided by thickness. All parameters came from the published prescription.

On CM1 paths, that estimate gave harmonic mean radii of 22.5 µm for Morrison, 24.7 µm for NSSL and 27.3 µm for repaired NSSL in the solar sample. The corresponding effective radii from CM1 were 82.9, 81.3 and 109.6 µm. With diagnosed cloud at 15 levels, the resulting solar errors were −29.22, −44.98 and −66.36 W/m². The comparison favors keeping cloud ice and falling snow distinct in the next calculation. It also argues for testing a prediction of particle area and cloud occurrence on fresh columns before changing the coupled radiation scheme.

## 3. Soils, plants and reflectance

The earlier [surface tests](open_moon_budgets.md#3-ground-cover-under-full-light) varied the soil and updated cover after each decade. This time I fixed the cover and materials before the runs and varied the contrast between a biological crust and the soil under it. The paired maps use the same area of crust. In the pale case that crust has the reflectance of the substrate. In the dark case its reflectance is 60% of the substrate value in each solar band. Both are proposed optical conditions. The pale case can also be read as a calculation of the effect of removing the optical contrast.

### What covers the ground

The lab's [earlier classification](settled_climate.md) uses precipitation divided by potential evaporation in the full-light climate over years 31–160. I retained that classification, the 1,381 land cells and the mapped mare fraction of the dry surface in the coordinates of this climate. Mare covers 6.11% of the model land. The new [map calculation](../worldlab/open_moon_surface.py) uses this areal fraction for the basalt analogue. The earlier soil map interpolated between endmembers by iron abundance and included darkening by titanium.

The soil study in Terluna's research archive, *Soils the Open Moon can keep, by climate zone* of 3 November 2026, sections 2.1–2.5, proposes stony ground in the driest regions, crusted sandy soils in arid areas and perennial grasses and shrubs with crust between them in semi-arid regions. The atlas ground model (`visualization/atlas/ground_kinds.py` at `33652197`) describes dark-humus steppe soils, cracking clay on basalt, and wetter ground under nearly closed vegetation. It proposes 85% crust cover on stable open ground with a reflectance ratio of 0.60. I applied that fraction to all plant gaps in the arid and semi-arid classes. Their crust covers 25.56% of the model land. Earth measurements by [Xiao and Bowker](https://pubmed.ncbi.nlm.nih.gov/32615433/) gave a 43.4% albedo reduction for moss crust relative to bare soil at one site. They measured a broadband response that included roughness and moisture. Applying one contrast to both bands on the Moon remains a design assumption.

I set the semi-arid plant fraction to the midpoint of the soil study's proposed one third to three fifths. This changes that class from 71.65% to 46.67% plants and the whole land from 63.75% to 57.28%. Both maps use the same tree and herb proportions from the earlier cover curves, with the unchanged plant fractions in the other five classes.

| Class | Land share | Plants | Trees among plants | Green among herbs | Highland analogue | Soil multiplier |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Hyper-arid | 11.6% | 3.0% | 0.0% | 0.6% | Fine andesite | 1.00 |
| Arid | 20.9% | 22.4% | 0.8% | 10.5% | Yellow sand | 1.00 |
| Semi-arid | 25.9% | 46.7% | 14.4% | 47.2% | Yellow loam | 1.00 |
| Dry sub-humid | 7.8% | 89.3% | 46.4% | 72.8% | Yellow loam | 0.75 |
| Humid | 6.2% | 94.6% | 70.5% | 84.0% | Yellow loam | 0.50 |
| Wet | 27.5% | 99.0% | 96.3% | 96.3% | Yellow loam | 0.50 |

The highland analogues come from the ECOSTRESS material spectra in the pinned ExoPlaSim 3.4.2 archive. Fine andesite represents stony ground optically. The yellow sand and yellow loam represent exposed sand and developed soil. Solid basalt represents the mare endmember. These are optical analogues for a mixture of local rock and developed soil of unspecified depth. The free parameters in the design include grain size, organics, the amount of imported material and the distribution of darker clays, pale salts and loose sand within each climate cell. The experiment changes reflectance alone. Moisture storage capacity, vegetation drag and evaporation physics retain their reference settings.

### Water and the two solar bands

For the coupled maps I integrated each sample under a 5,772 K Planck spectrum within the two ExoPlaSim bands, split at 0.75 µm. The archive starts at 0.34 µm. The aspen forest spectrum, used for trees, gives 0.045 and 0.233. The [earlier terrestrial canopy estimates](land_albedo.md#3-from-a-cover-class-to-two-band-albedos) supply green herbs at 0.09 and 0.30 and dry herbs at 0.15 and 0.35. Those herb estimates retain the earlier 0.70 µm band approximation. The soil multiplier of 0.50 at saturation comes from the Biosphere–Atmosphere Transfer Scheme (BATS) assumption in the earlier table. Each pair below refers to the short and long solar bands.

| Substrate analogue | Nominal dry reflectance | Saturated assumption |
|---|---:|---:|
| Fine andesite | 0.203 / 0.212 | 0.102 / 0.106 |
| Yellow sand | 0.224 / 0.433 | 0.112 / 0.217 |
| Yellow loam | 0.171 / 0.369 | 0.086 / 0.184 |
| Solid basalt | 0.127 / 0.179 | 0.064 / 0.089 |

The resulting area means over snow-free land are **0.126 / 0.300** for pale crust and **0.106 / 0.259** for dark crust. Soil water continues to evolve in the model, while the optical wetness of each soil follows its fixed class. Snow can still cover it. Storm-time wetting, crust growth, erosion and changes in leaf area lie outside the experiment.

### A check against measured wet and dry surfaces

I compared the assumptions with measurements released by [Sophie Fabre and Xavier Briottet, version 1.2](https://doi.org/10.57745/RV7CNY). Their laboratory measured directional reflectance at nadir under 15° illumination, over 0.40–2.50 µm. Moisture is the water mass divided by wet sample mass. The table uses the driest and wettest available measurements. The radiation calculation requires a hemispheric albedo, so the terrestrial samples constrain the range of optical contrasts.

To estimate which wavelengths reach the ground, I computed clear-sky surface irradiance using the lab's radiative–convective tool with 117,000 Pa dry surface pressure, 400 ppm carbon dioxide, its Manabe–Wetherald humidity profile, a uniform ground albedo of 0.20 and six solar angles. The share below 0.75 µm was 56.9% at a surface temperature of 289 K and 60.2% at 300 K over the tool's 0.202–5 µm grid. The shortwave solver uses the pinned TSIS-1 solar spectrum and its thermal extension. In the cooler calculation the measured wavelengths account for 95.5% of the light at the ground. I normalized the weights within the measured part of each band. These two clear-sky columns supply spectral weights, separate from the coupled model's cloud and illumination histories.

| Sample | Water, driest to wettest | Driest, 289 K spectrum | Wettest, 289 K spectrum | Wet / dry |
|---|---:|---:|---:|---:|
| River sand | 2–18% | 0.171 / 0.251 | 0.137 / 0.184 | 0.80 / 0.73 |
| Montgiscard clay loam | 4–33% | 0.176 / 0.365 | 0.140 / 0.232 | 0.80 / 0.64 |
| Saint-Julien clay loam | 6–28% | 0.512 / 0.680 | 0.335 / 0.450 | 0.65 / 0.66 |

In each pair the wettest sample retained more than half its driest reflectance in both bands. The two clay loams also differ more from each other than either changes between the measured extremes. For the two offline alternatives below I used the measured river sand in the arid highlands and one measured clay loam from the semi-arid class onward. The wetness classes retain the same dry, midpoint and wet assignments. The other archive spectra are reweighted by the clear lunar spectrum. Ground texture alone is too broad a description for an optical prescription.

### Immediate solar effect at fixed air

For each material choice I repeated the [earlier column calculation](settled_climate.md) in 33,144 cases, two samples in each land cell in 12 years spanning years 41–160. Air, clouds, incident light and season are identical within each pair. The earlier central map reproduces its 12 recorded annual differences to within 10⁻⁸ W/m². The table reports global changes in absorbed sunlight at the top relative to uniform 0.20 land. The prescribed contrast increased absorption by 1.305–1.506 W/m² across the 12 years. The first row uses the maps in the coupled experiments. The other rows are offline sensitivities using the 289 K spectrum for band weights.

| Material choice | Pale crust, W/m² | Dark crust, W/m² | Difference, W/m² |
|---|---:|---:|---:|
| Prescribed maps | −0.11 | +1.31 | +1.42 |
| Same samples with surface spectral weights | −0.65 | +0.86 | +1.51 |
| River sand and Montgiscard loam | +0.38 | +1.52 | +1.14 |
| River sand and Saint-Julien loam | −2.15 | −0.13 | +2.02 |

Changing only the loam in the dark-crust calculation moved global solar absorption by **1.66 W/m²**. At 300 K the corresponding difference was also 1.66 W/m². These measured samples span plausible optical contrasts for investigation. The soil composition and water content in each exposed area determine how much of that range a particular design would occupy. The magnitude of a temperature response also depends on how the climate adjusts.

The wetting sensitivity can be separated from the choice of loam. With dark crust and unchanged basalt, switching the exposed river sand and loam together from their driest to their wettest measured states added 0.64 W/m² for Montgiscard and 1.29 W/m² for Saint-Julien. Applying the prescribed factor of one half across the entire exposed mineral surface, including rock, added 1.90 W/m² in the dark case and 2.62 W/m² in the pale case. These are limiting tests with fixed foliage. Realistic area means depend on how often exposed ground stays damp under daylight.

## 4. Fixed land maps from two cooler climates

The earlier changing maps began in a warmer climate. In those 40-year runs, the climate was still cooling as the cover changed. I kept the new maps fixed and compared each one against the archived climate with 0.20 reflectance in both bands. Two restarts from the design run end years with global mean surface temperatures of 288.552 and 288.673 K. The following years, 71 and 118, began with dry and moist northern polar air respectively. Taking both starts tests the response in two different circulation states from one simulation.

Each ten-year continuation uses the reference executable, eight processes and the original inputs. I replaced only the two spectral background fields and their weighted mean in a copy of the restart, including each of the 14 monthly records. Rewriting 0.20 reproduced the entire restart byte for byte at both dates. The surface contrast between the two maps is confined to 608 arid and semi-arid cells, 28.88% of the globe. Their plant cover, substrate, surface water physics and initial snow are identical within each pair.

I checked 120 outputs per year, the final step, the continuation from each preceding restart, both factors on all 15 levels, and the carbon dioxide setting. Across 6,573,311 snow-free land observations from outputs 2–120, the maximum reflectance discrepancy in either band was 1.5 × 10⁻⁸. The first output, checked separately on snow-free land, differed by at most 1.5 × 10⁻⁸. Each of the 1,381 land cells contributed in every year.

### Temperature, energy and rain

The first table gives the means over years six through ten after each restart. Positive net flux means energy entered at the top of the atmosphere. Rain is the area mean of precipitation.

| Model years | Land | Surface, K | Absorbed sunlight, W/m² | Outgoing infrared, W/m² | Net, W/m² | Rain, mm/day | Rain on land, mm/day |
|---|---|---:|---:|---:|---:|---:|---:|
| 76–80 | Uniform | 288.020 | 210.788 | 210.942 | −0.154 | 1.6754 | 1.7750 |
| 76–80 | Pale crust | 287.598 | 210.205 | 210.080 | +0.125 | 1.6516 | 1.7302 |
| 76–80 | Dark crust | 288.808 | 211.931 | 211.758 | +0.173 | 1.7174 | 1.8314 |
| 123–127 | Uniform | 289.093 | 210.760 | 210.415 | +0.345 | 1.6888 | 1.7639 |
| 123–127 | Pale crust | 288.053 | 210.169 | 210.589 | −0.421 | 1.6758 | 1.7577 |
| 123–127 | Dark crust | 289.597 | 211.753 | 211.652 | +0.101 | 1.7286 | 1.8221 |

The next table uses matched years. The first two temperature columns cover the first and second five years. The two columns on the right refer only to the arid and semi-arid cells over the second five years. The surface solar flux is net downward.

| After year | Difference | Early global, K | Late global, K | Ten years, K | Late global net, W/m² | Late local, K | Late local surface solar, W/m² |
|---|---|---:|---:|---:|---:|---:|---:|
| 70 | Pale less uniform | −0.277 | −0.422 | −0.349 | +0.279 | −0.608 | −5.961 |
| 70 | Dark less uniform | +0.349 | +0.789 | +0.569 | +0.327 | +0.852 | −2.205 |
| 70 | Dark less pale | +0.626 | +1.211 | +0.918 | +0.048 | +1.460 | +3.755 |
| 117 | Pale less uniform | −0.339 | −1.039 | −0.689 | −0.765 | −1.318 | −5.224 |
| 117 | Dark less uniform | +0.341 | +0.505 | +0.423 | −0.243 | +0.512 | −2.043 |
| 117 | Dark less pale | +0.680 | +1.544 | +1.112 | +0.522 | +1.829 | +3.181 |

### Solar and infrared changes

The fluxes below are paired differences over the last five years of each pair, in W/m². The all-sky fluxes are interval means. The clear-sky calculation uses the same run’s air with clouds removed, but the model saves only one clear-sky step per 143-step interval. The cloud columns subtract that sample from the interval mean. As recorded in [defect C29](../../notes/defect_log.md), those differences include a sampling error. The global net flux and temperatures use interval means throughout.

| Model years | Difference | Clear solar sample | Solar difference | Clear infrared sample | Infrared difference | Net |
|---|---|---:|---:|---:|---:|---:|
| 76–80 | Pale less uniform | −0.198 | −0.385 | +0.817 | +0.045 | +0.279 |
| 76–80 | Dark less uniform | +1.973 | −0.830 | −1.070 | +0.254 | +0.327 |
| 76–80 | Dark less pale | +2.171 | −0.445 | −1.888 | +0.209 | +0.048 |
| 123–127 | Pale less uniform | −0.279 | −0.312 | +0.492 | −0.666 | −0.765 |
| 123–127 | Dark less uniform | +1.954 | −0.961 | −1.174 | −0.063 | −0.243 |
| 123–127 | Dark less pale | +2.233 | −0.649 | −1.665 | +0.603 | +0.522 |

Both solar and infrared fluxes count downward as positive in this decomposition. Changes in air, cloud and snow enter the coupled differences. The fixed-air calculations in section 3 isolate the immediate change in absorption for the same atmosphere.

Relative to uniform ground, the pale map reduced solar absorption by 0.58 and 0.59 W/m² from the two starts. The response in outgoing infrared changed from a reduction of 0.86 W/m² to an increase of 0.17 W/m². **The shift in the all-sky infrared response was concentrated in the north.** Grid cells north of 30° N contributed +1.14 W/m² to the global change of +1.04 W/m² in outgoing infrared. Other latitudes together contributed −0.11 W/m², subject to rounding. These quantities use the interval means. The pale climate also held 2.78 and 8.81 kg/m² less vapor respectively than the uniform climate.

In the downward convention of the table, the sampled infrared difference attributed to clouds changed from +0.045 to −0.666 W/m². Cells north of 30° N contributed −0.61 W/m² of that −0.71 W/m² shift. Its physical attribution requires clear and all-sky fluxes accumulated over the same steps. The paired radiation experiments in section 2 calculate both fluxes on the same columns.

### How much temperature depends on the ground

Dark crust gave a warmer global surface in all 20 matched years. The difference averaged 0.92 and 1.11 K over the two decades taken separately. From years six through ten, the arid and semi-arid regions absorbed an additional 3.76 and 3.18 W/m² at the ground under the dark crust. Their surface temperatures rose by 1.46 and 1.83 K relative to the pale case. The global differences were 1.21 and 1.54 K, with an increase in land precipitation of 0.101 and 0.064 mm/day.

During those five years the dark climate absorbed an extra 1.73 and 1.58 W/m² globally at the top of the atmosphere. Its extra outgoing infrared amounted to 1.68 and 1.06 W/m². Consequently, net energy gain differed by only 0.05 W/m² in the first pair and by 0.52 W/m² in the second. A small difference between the rates of energy gain leaves the individual balances and their trends open.

The choice of baseline matters. Relative to uniform 0.20 land, the darker map warmed both climates by less than a degree and the pale map cooled both. Each comparison with uniform ground changes the substrate map, the distribution across solar bands and the contribution from plants as well as the crust. Only the comparison of the two mapped surfaces isolates the response to the prescribed crust contrast. One trajectory per map and start permits a check of the sign across these two initial states. The original joint test of temperature and energy trends requires a 20-year window.

### Which comparisons would narrow the uncertainty

For the ground, the next decision concerns the exposed material in the 608 cells where the maps differ. A measured mixture of pale mineral sediment, organic soil and basalt, with the proportion of stable gaps that acquire a crust and the time each spends wet in daylight, would constrain the choice of spectrum. The two terrestrial loams give very different solar absorption even for identical vegetation. Until that composition is specified, the two fixed maps give a sensitivity to crust contrast. They leave other soil choices open. A selected map can then be continued from both starts through the original settling test before changing the cover with climate.

For the clouds, the transport discrepancy precedes the optical comparison. Replaying the rain fluxes into the cells with conflicting mass and number would test a joint update. A longer run after that correction can check whether the cloud and energy statistics settle. The remaining radiation errors warrant a separate test of cloud frequency, water path and the particle areas of snow and cloud ice on those later columns. Neither trial warrants a change in the two ice calibration factors.

## 5. Calculation record

The [numerical record](../validation/open_moon_trials.json) gives the experimental settings and hashes, the three-hour and step budgets, the paired radiation and material comparisons, and the annual response. The [prior record](../validation/open_moon_budgets.json) identifies the original radiation samples, the earlier rock and climate grids and the year-71 and year-118 replay checks. Those two replays reproduced both the original field output and the next restart byte for byte. The [settling test](settled_climate.md) retains its original 20-year criteria.

* The CM1 work uses separate builds from r22.0 with the lab series through patch 15, the same probes on both 120 s runs, and the optional condensate patch for the two repair trials. The 60 s build changes the step ceiling. Each ten-day segment uses four threads, the same restart for the first segment and the preceding segment's six restart files thereafter. The first control segment repeats 80 domain diagnostics, five three-dimensional outputs, six restart files and three process records byte for byte. The cell log records inputs at the original transfer for condensate of at least 10⁻⁸ kg/kg of dry air. It excludes smaller transfers. The full-domain process sums include them.
* The radiation work uses the ExoPlaSim 3.4.2 lab series through patch 27. A pure-ice or pure-liquid assignment at the original threshold reproduces the original control on the checked columns. Supplying the predicted fractions as data reproduces the compiled mixed-phase calculation there. Across the five samples the 15-level driver agrees with the earlier column executable to within 10⁻⁸ W/m² in its control. The archived comparisons also reproduce the earlier standard calculations on the original Morrison and NSSL samples. Prescribed phase and radius are diagnostic controls.
* The land grid uses the earlier rotated rock and climate products. The soil proposals come from Terluna's `session-tools/agents/soils/soils_maintenance.md` and `visualization/atlas/ground_kinds.py`. These supply design assumptions for the lab's calculations. The weights of the plant types follow the earlier atlas cover curves. The experimental maps are independent of Terluna's climate runs. The spectral measurements of Fabre and Briottet carry CC BY-NC-SA terms. Their instrument description, moisture table and three original reflectance files matched the repository checksums. The input record identifies those originals and the pinned solar spectrum. Raw laboratory and library spectra stay outside the repository.
* On the compute host, `agents/moon_follow_20261211_i7ZdX3CS` holds the runs, builds, inputs, diagnostic probes and logs. The local research drive holds the analysis, source records, input inventory and report in `agents/moon_follow_reading_20261211`. These records identify the source files used for each calculation, including the guard against empty spectrum inputs added after the land runs began. The revised reader produced a byte-identical file of surface fields.

The work tests numerical behavior and physical hypotheses on this configuration. The cloud comparisons use paired columns from model runs, the material measurements come from terrestrial surfaces, and the coupled comparisons cover two initial conditions from one climate trajectory.
