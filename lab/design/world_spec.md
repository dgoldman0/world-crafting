# Specifications: draft schema 0

Draft 4 of 2026-10-18. The seed files in [../worlds/](../worlds/) follow schema 0, and uncommitted scratch
scripts computed their derived quantities on 2026-10-17 and 18, with Terluna's formulas and constants and the
lab's own derivations: the spin term, the scale-height, capillary and soil factors. The code that stage 1 of
plan.md writes to read the seeds takes those derivations over.

## Four levels

| Level | Holds | Example | Where |
|---|---|---|---|
| World | The body: its size and mass, rotation, orbit, star, host planet and surface geometry. Its `kind` is `found` for an observed body and `illustrative` for a supposed one | `moon` | `lab/worlds/<world>/world.toml` |
| Scenario | The state of the world's air, water and land, the sunlight's filter and scale, and outside forcings, as observed, made or supposed. Its `kind` is `found`, `crafted` or `illustrative` | `moon/open-moon` | `lab/worlds/<world>/scenarios/<name>.toml` |
| Model defaults | One model's settings for any world: upstream pin, patches and switches, grid, physics, output, guards and the calibration stages it reads. CM1's also define named variants and give lengths, times and rates at a reference state | `cm1/defaults` | `lab/configs/<model>/defaults.toml` |
| Study | One scenario's whole chain: its GCM runs and the CM1 cases forced from them, each extending its model's defaults | `open-moon` | `lab/studies/<study>.toml` |

World and scenario kinds combine freely. The Open Moon and its 1.0 atm extension (`moon/open-moon-1.0atm`)
are crafted scenarios of a found world, an exoplanet study pairs a found world with an illustrative
scenario, and the waterworlds' anchors are illustrative worlds under illustrative scenarios.

## Rules

1. **Units.** Each key's suffix names its unit, as Terluna names them (`radius_m`, `gm_m3_s2`, `co2_ppm`,
   `sidereal_period_days`, `timestep_min`, `taper_km`), and the adapters convert to each model's own units.
   `_days` counts days of 86,400 s; `_solar_days` counts the world's solar days; `model_` names the model's
   own calendar, as in `model_years` and `whole_model_days`.
2. **Stated or derived.** Each derived quantity has one derivation.
   - A specification may state such a quantity together with its basis. The lab then compares the stated
     value with the derivation, within the derivation's tolerance, and records both.
   - The Moon's seed states its solar day as the synodic month, 29.53059 d, the value CM1's `var19` takes in
     Terluna's runner, against 29.5305882 d from 1/(1/P_rot − 1/P_year).
   - Earth's seed states the standard gravity of 9.80665 m/s², PlaSim's own Earth value. The derivation, GM/R²
     less the spin term, gives the area mean of 9.7977 m/s², 0.09% lower.
   - **Tolerances.** A stated gravity lies within 0.2% of its derivation, a stated solar day within one part in
     10⁵, a stated year within one part in 10⁴ of Kepler's third law where the star states its GM, and a stated
     sidereal period of a world locked to its star within one part in 10⁶ of its year; a breach refuses the world.
3. **Sources.** Every value of a found world or scenario names its source, and every crafted or illustrative
   value its basis. A model choice in a scenario of any kind, such as a slab ocean and its depth, names its
   basis.
4. **External data by pin.** External data are named by pinned identifiers, such as `tsis1-hsrs-stride100`
   or `terluna:protection/spectra/shield_transmission.json#titania_stack`. A plain name, such as the TSIS-1
   spectrum's, names data from outside Terluna that the manifest resolves to its source; a `terluna:` pin
   names a file in Terluna's repository and a `terluna-drive:` pin one on its research drive. `#` selects an
   entry in the file, and `@` appends the first 16 hex digits of the file's sha256.
   - **The lab's own stages** resolve a pin through the lab's manifest, which holds each one's hash, source,
     licence and credit and points to the lab's own copy.
   - **Comparison tests** read Terluna's records in place, under the Terluna roots, and skip without them.
5. **`"unchosen"` and `"model-default"`.** The lab refuses any stage that reads a field marked
   `"unchosen"`. A field marked `"model-default"` takes the model's own value, which the adapter records.
6. **Extended items.** `extends` names the parent, `[set]` lists the changed fields by dotted path, and
   `variants` names variants that the model's defaults define.
   - **The delta.** Every changed input enters through `[set]` or `variants`; descriptive fields such as
     `title` and `purpose` may be restated outside them.
   - **Replacement.** A set value replaces the parent's whole, an inline table included.
   - **Record.** The resolved form is hashed, and the delta, its set fields and variants together, is
     recorded with it.
7. **Model conventions belong to the adapters.** Examples:
   - **The radius.** ExoPlaSim reads it in units of 6,371,220 m (`shared/constants.json`, `model_closures`).
     Terluna's runner divided by 6,371,000 m, which lengthens PlaSim's radius by 60 m
     (`notes/exoplasim.md`).
   - **The solar day.** ExoPlaSim keeps a 24-hour solar day only when `rotationperiod` is exactly 1. For a
     world whose stated solar day is exactly one day, as Earth's is, the adapter passes 1; PlaSim's model day
     is then exactly one day (`plasim.f90:1287`), and the year holds its whole days, 365 for Earth
     (`exoplasim/__init__.py:2609-2610`). For any other world it passes the sidereal period.
   - **Molar masses.** ExoPlaSim computes the gas constant from its own molar masses: CO2 at 44.01 g/mol,
     against the 44.0095 g/mol of the lab's derivations.
   - **CM1's Earth gravity** is 9.81 m/s².
   - **Settings beyond a build's series.** A setting whose patch the build lacks resolves to what the build does:
     `capillary` to `breakup-only`, the scaled `brkup_db` under Morrison's own 2.8 mm cap, in a build without
     patch 03 of the lab's CM1 series; `from-season` to the equinox in a build without that series' patch 08; the
     day's soil depth to core patch 08's 5 cm top layer in a build without its patch 07; and `from-spectrum` to
     patch 10's weights in a build whose series stops before patch 11. The registry tests the resolved settings,
     so their entries warn wherever their conditions hold in such a build. On the Moon the soil and equinox
     entries stay silent in either build, since patch 08's 5 cm lies within 10% of the day's 5.4 cm and the
     obliquity is 1.54°.
8. **Studies extending studies.** A study may extend another: it inherits that study's runs and cases, adds
   its own and redefines none. An inherited item keeps its settings and their hash, and its product key
   differs from the parent study's where the scenario or an upstream key differs. A study extending
   `open-moon` runs the same chain on a changed scenario, as `lab new study` writes it (architecture.md,
   "A session with the lab").
9. **Scaling with the scale height.** Where a model's grid follows the scale height, as CM1's does, its
   defaults give their lengths, times and rates at a stated reference state, the gravity, temperature and
   air at which they were tested, from which the lab derives the reference scale height and speed as it
   does a scenario's.
   - **Scaled:** lengths follow H = RT/(Mg) at the scenario's reference temperature, so the adapter
     multiplies them by H/H_ref; times follow H/c, with c = (RT/M)^½ setting the speeds; rates such as the
     Rayleigh damping follow c/H. With the reference's air and temperature, all three reduce to the ratio
     of gravities.
   - **Other physical scales:** raindrop limits follow the capillary length, (9.81/g)^½ from Morrison's Earth
     values, and soil layers the depth the day's heat reaches, (solar day/1 d)^½ from CM1's own.
   - **Unscaled:** times tied to the day are given in the world's solar days, and the rest in seconds, the
     same on every world.
   - **ExoPlaSim:** its spectral grid spans the globe, so its defaults hold no scaled lengths.
   - **Studies:** a study, which belongs to one scenario, states its own values as they apply there,
     unscaled.

## World fields

| Field | Unit | Meaning |
|---|---|---|
| `kind` | – | `found` or `illustrative` |
| `body.radius_m` | m | Mean radius |
| `body.gm_m3_s2` | m³ s⁻² | GM; surface gravity is GM/R² less the spin term, the area mean, unless `body.gravity_m_s2` is stated with its basis |
| `rotation.sidereal_period_days` | d | Rotation against the stars; for a world locked to its star, the orbit's period, which a stated value must match to 10⁻⁶ |
| `rotation.locked_to`, `rotation.substellar_longitude_deg` | –, ° | `star` for a world that keeps one face to its star, and the east longitude of the point beneath it |
| `rotation.obliquity_deg` | ° | The equator's tilt to the orbit |
| `rotation.solar_day_days` | d | Optional, stated with its basis; otherwise 1/(1/P_rot − 1/P_year); none for a world locked to its star |
| `rotation.equinox_regression_days` | d | Optional: the period in which a precessing spin axis carries the equinox once backward around the orbit, negative for an equinox that advances; for a moon in a Cassini state, its orbit's nodal period. The tilt's seasons then take 1/(1/P_year + 1/P_regression) |
| `orbit.star`, `semi_major_axis_au`, `sidereal_year_days`, `eccentricity` | –, AU, d, – | The orbit about the star; the year follows Kepler's third law where the star states its GM, which a stated year must match to 10⁻⁴ |
| `orbit.perihelion_longitude_deg` | ° | The longitude of perihelion from the vernal equinox, which an eccentric orbit states (PlaSim's MVELP) |
| `orbit.from_host` | – | For a moon, the host planet whose orbit it follows, in place of the four fields above |
| `star.id`, `star.spectrum`, `star.spectrum_form`, `star.constant_w_m2`, `star.temperature_k`, `star.gm_m3_s2` | –, pinned name or `blackbody`, –, W m⁻², K, m³ s⁻² | The spectrum: a pinned measured or model spectrum, its tails the star's blackbody, or the blackbody alone; `irradiance` for a pinned irradiance at 1 AU, kept as measured with its tails holding the rest of the constant, or `shape` for one scaled whole to the constant; the total at 1 AU; the effective temperature that sets the blackbody; and the star's GM, from which a planet's year follows |
| `host.id`, `host.neglected` | – | A moon's planet, and the forcings from it left out, with their size |
| `host.semi_major_axis_m`, `host.eccentricity`, `host.inclination_to_equator_deg` | m, –, ° | The moon's orbit about its host, and its tilt to the moon's equator, over which a host's permanent tide is averaged |
| `surface.geometry` | pinned name | Heights over the geoid from a pinned source, `model-default`, `ocean` for a world all ocean, or `unchosen`: a height image and a gravity field, each with its PDS3 label |
| `surface.geoid_degree` | – | The gravity field's last degree in the geoid, stated with its basis |
| `surface.tide.from`, `surface.tide.love_k2`, `surface.tide.sub_longitude_deg` | –, –, ° | The permanent tide of a body fixed in the sky, for a field whose degree-2 terms leave it out: `host`, the k2 that scales it by 1 + k2, and the east longitude of the mean sub-host point, on the equator |

## Scenario fields

| Field | Unit | Meaning |
|---|---|---|
| `kind` | – | `found`, `crafted` or `illustrative` |
| `air.reference_level` | – | The equipotential at which the stated pressure holds: `water`, the seas' common level, or `sea`, the geoid; `mean-radius`, in Mars's seed, is refused where a stage reads the pressure's height, since a sphere of the mean radius crosses the equipotentials of a flattened world |
| `air.surface_pressure_pa` | Pa | Total pressure at that level |
| `air.o2_partial_pressure_pa` or `o2_mole_fraction`, `co2_ppm`, `ar_per_n2` or `ar_mole_fraction`, `balance` | Pa or –, ppm of the total, –, gas | The air: O2 by partial pressure or mole fraction, CO2 in ppm of the total, Ar by its ratio to N2 or its mole fraction, and N2 the balance; the lab derives the mole fractions, and from them the partial pressures |
| `air.reference_temperature_k` | K | The surface temperature the scenario is stated at, observed for a found scenario and designed or supposed otherwise, with its basis, or `settled`, the GCM's settled global mean, which the fixpoint finds: the design column, the ledger and the gas fits are computed at it, and the scale height and horizon factor take it as their reference |
| `air.cloud_droplets_per_cm3` | cm⁻³ | The cloud droplets the air's aerosol supports, which CM1's two-moment schemes take |
| `air.ozone`, `air.water_vapour` | – | `none`, `model-default` or a pinned profile; `prognostic` |
| `air.condensable` | – | The air's principal condensable by name, `H2O` where a scenario leaves the field out, as every seed scenario does; for another, such as `CH4`, registry entry `air-condensable` refuses ExoPlaSim and CM1, each as its writer evaluates the entry |
| `water.seas_share`, `water.seas`, `water.lakes` | –, pinned names | The standing water: the seas `from-heights`, the world's heights flooded to the share, and the lakes `from-runoff`, a GCM run's runoff routed over the heights; either may be pinned instead. `water.lakes_start` pins the first link of the runoff chain, a climatology whose runoff the lab routes over the world's heights, and a study's GCM run names `lakes_from`, an earlier run whose runoff fills its lakes; a run derived from another keeps its parent's lakes unless its delta sets `lakes_from` |
| `water.ocean` | – | `kind` (`slab`), `mixed_layer_m`, `sea_ice` |
| `land.albedo` | – | One value marked as a placeholder until a surface map exists |
| `sunlight.filter`, `sunlight.scale` | pinned name, – | A transmission spectrum or `none` and a wavelength-independent multiplier of the direct beam. The multiplier is stated or `to-reference-temperature`. The [target stage](target_stage.md) finds the latter from the global mean surface temperature within scenario bounds (0.80–1.00 for the Open Moon). The bounds and their basis join the schema with that stage. |
| `sunlight.rayleigh_scale` | – | Where stated, the multiplier a first GCM run writes in `RAYSCALE` (patch 01). An Earth-like control states the reciprocal of the Rayleigh coefficient that `solarini` computes for its star file, which restores PlaSim's Earth value of 1.0: 3.6522 in `earth/control`, for the lab's Sun (defect log B16). A scenario that leaves it out keeps 1 |
| `forcing.top_infrared_w_m2` | W m⁻² | Infrared from space at the top of the air, by day and by night (patch 06), stated or `from-glow`, computed from a pinned design of lit structures in space |

The planned [array checks](array.md#energy-limits-for-the-array) compare the energy reaching the world
with the scenario's declared limits. Reflections, thermal glow and any deposited exhaust energy are
separate from the direct beam multiplier. The current input writer accepts prescribed infrared fluxes
by day and night. Deriving them from the array remains future work.

## The first derived quantities

| Quantity | Derivation | The Moon (Open Moon design) | Used by |
|---|---|---|---|
| Surface gravity | GM/R² − (2/3)Ω²R, the area mean with the spin term | 1.6242107 m/s², against Terluna's GM/R² of 1.6242188765608128 m/s² | ExoPlaSim `gravity`; CM1's gravity, compiled in as `TERLUNA_G` or stated in the namelist as `world_g` (patch 06 of the lab's CM1 series; architecture.md, "Model adapters"); the surface geopotential; every hydrostatic height in the GCM-to-CRM extraction |
| Rotation rate | 2π/P_rot | 2.6616995 × 10⁻⁶ s⁻¹ | CM1's Coriolis parameter (`cm1_run.py:2038-2040`) |
| Solar day | 1/(1/P_rot − 1/P_year), or stated; none for a world locked to its star | 29.53059 d stated; 29.5305882 d derived | CM1 `var19` (`cm1_run.py:2016`; 2,551,443.0 s). PlaSim's synodic clock derives its own from the rotation and the year (patch 04), 0.2 s a lunar day shorter than CM1's |
| Partial pressures | x_i·p, from the mole fractions | N2 0.99128639, O2 0.21227, Ar 0.01185725, CO2 0.00048636 bar | ExoPlaSim `configure` |
| Mole fractions | CO2 as ppm of the total; O2 as p_O2/p or as given; the rest N2 and Ar, split by Ar/N2 or with Ar as given | CO2 4.0 × 10⁻⁴, O2 0.17457850 | CM1's CO2 and O2, compiled in as `TERLUNA_CO2` and `TERLUNA_O2` (written as 0.174579) or stated in the namelist as `world_co2` and `world_o2` (patch 06 of the lab's CM1 series) |
| Mass fractions | x_i M_i / Σ x_j M_j, from the mole fractions | CO2 6.1057 × 10⁻⁴, O2 0.19375 | PlaSim `ZGASW` (patch 08) |
| Molar mass and gas constant | Σ x_i M_i; 8314.46/M | 28.8319 g/mol; 288.38 J kg⁻¹ K⁻¹ | ExoPlaSim `GASCON`, computed inside ExoPlaSim |
| Majority gas, share of nitrogen and oxygen, and condensable | The dry gas of the largest mole fraction among N2, O2, Ar and CO2; the sum of the mole fractions of N2 and O2 in the dry air; `air.condensable`, or `H2O` where the scenario states none | N2; 0.9898; H2O | Registry entries `air-majority-gas`, `air-minor-gases` and `air-condensable`, which refuse ExoPlaSim and CM1 for an air outside nitrogen–oxygen air with water as its condensable; the second holds below a share of 0.95, a proposed bound (`air_majority_gas`, `air_n2_o2_share`, `air_condensable`) |
| ExoPlaSim's rotation period | 1 for a stated one-day solar day, otherwise P_rot (rule 7) | 27.321661 d | `rotationperiod` |
| ExoPlaSim's days per year | The year in whole days when `rotationperiod` is 1 (`exoplasim/__init__.py:2609-2610`); otherwise N = 12 · max(1, ⌊360/(12 P_rot) + 0.5⌋) (`:2618-2619`) | 12 | `N_DAYS_PER_YEAR` |
| PlaSim's model day | P_rot · N/(N − 1) (`plasim.f90:1292-1300`); exactly one day when `rotationperiod` is 1 (`:1287`) | 29.8054 d | PlaSim's `solar_day`, which registry entry B11 tests |
| Steps per model day | PlaSim first rounds the steps of a 24-hour day to an even count and divides the day by them, then counts nint(model day) ÷ nint(that step) as an integer division (`plasim.f90:1343-1348`) | 1,430 at 30 min | `NSTPW` 143 for the 3-day means, 10 a model day; `N_RUN_STEPS` 17,160 for 12 whole days; 120 means a year |
| The stepped model day | The steps per model day times PlaSim's step | 1,430 × 1,800 s, 29.7917 d | The calendar the outputs follow, the paper's `model_day_days` |
| Sunlight at the top | ∫ S_λ T_λ dλ × (1 AU/a)² × the scale, on the union of the spectrum's points and the filter's: S_λ the star's spectrum, holding its stated constant, and T_λ the filter's transmission, held at its end values beyond its range | 1,236.12 W/m² through the shield. TSIS-1 stands as measured, 1,326.23 W/m², and its tails hold the rest: 0.16 W/m² below 202 nm, where the Sun has about 0.1, and 34.61 W/m² past 2,730 nm. Terluna's 1,235.25 passed all 34.77 W/m² at the shield's 0.904 at 2,730 nm, and the lab's tails pass at the shield's own transmission along them, 0.070% more. Of the total, 6.21 W/m² passes beyond the shield file's 5 µm end at its held 0.934, where the file's model leaves out silica's absorption | ExoPlaSim `flux` (`GSOL0`) and its spectrum files; CM1 `var17` |
| Scale height, H/R, column mass, horizon factor | RT/(Mg), H/R, p/g and √(πR/2H), at `air.reference_temperature_k` | At 295 K: 52.4 km, 0.03015, 74,861 kg/m², 7.2 (`paper/data/worlds.json`) | The reach report; deciding whether a column needs a ledger of its own |
| The lowest point's pressure | The pressure at the reference level times exp(M g Δz/(R T)), with M the dry air's molar mass and Δz from the reference level down to the lowest exposed surface (sea, lake or dry ground) on the heights' grid, isothermal at `air.reference_temperature_k` | 1,215.9 hPa: the lowest exposed surface is the seas' own, the reference level | Registry entry B22, against RRTMG's 1,053.63 hPa (`lowest_level_pressure_hpa`) |
| Ring length and columns | 2πR cos(latitude); the column count a multiple of the ranks | At 45° N: 7,719 km, 1,288 columns of 5,993 m | CM1 `nx`, `dx`, `var16` (`cm1_run.py:2051-2056`) |
| CM1 lengths, times and rates | Lengths × H/H_ref, times × (H/c)/(H/c)_ref, rates × (c/H)/(c/H)_ref (rule 9) | A factor of 1 at the reference state, and 1 + 5.05 × 10⁻⁶ on the Moon with the spin term: 6 km columns, a 150 km top, nudging from 8 to 16 km (replaced in plan stage 3 by a hold above the forcing GCM's convection top), a 40 s step | CM1's grid, top, nudging heights, `dtl`, `l_inf` and `rdalpha` (`cm1_run.py:1979-2035`) |
| CM1's raindrop limits | Morrison's 0.3 mm breakup and 2.8 mm cap on rain's mean diameter × (9.81/g)^½ | × 2.4576: 0.737 mm and 6.88 mm | `brkup_db`; the cap through patch 03 of the lab's CM1 series (`brkup_gscale`, registry B28), which scales Morrison's own values inside CM1, refines the breakup's lengths by the air's density to 0.84 mm and sets a 5.80 m/s cap on the fall speed; with it the case writer hands CM1 the unscaled `brkup_db` (plan stage 3) |
| CM1's soil layers | CM1's 1 cm top layer × (solar day/1 d)^½, the four below doubling | × 5.4342: a 5.4 cm top layer, 5.4 to 86.9 cm | `slab_dzs`, through `soil_dz1` of patch 07 of the lab's CM1 series (registry `cm1-soil-day`) |
| CM1's Sun | Declination asin(sin ε · sin L_s), from the obliquity ε and the case's solar longitude L_s | 0 at the equinox the study's cases take | `sun_decl` of patch 08 of the lab's CM1 series (registry `cm1-equinox-sun`); the case's sunrise, −acos(−tan φ tan δ) |
| Ice-optics weights | The shares of Ebert and Curry's four near-infrared bands within PlaSim's band 2, from the spectrum at the top of the air, the filter included | 0.6295, 0.2276, 0.0752 and 0.0677 through the shield, the fourth 0.0581 were the shield opaque past 5 µm. From the unfiltered TSIS-1, 0.6202, 0.2297, 0.0816 and 0.0685; patch 10's 0.6164, 0.2283, 0.0811 and 0.0742 came from a tail 11% brighter than the rest of the constant, with the whole spectrum scaled to it | ExoPlaSim's `ZICEW`, through patch 11; a build without it keeps patch 10's constants, of which registry entry `exoplasim-ice-weights` warns |
| ExoPlaSim's output steps | `mean_interval_days`: below a model day, the divisor of the steps per model day whose mean lies nearest it; from a model day up, the divisor of the year's model days nearest it, the shorter at a tie, so that whole means fill each year | 10 means of 143 steps, 2.98 d; on Earth, 3 days give daily means | `NSTPW` |
| ExoPlaSim's time-step limit | The advective limit set by the radius a, the truncation N and the run's largest wind u: u·Δt·N/a below 1 | Checked in stage 1 against the largest winds of Terluna's runs, which ran stable at 30 minutes | The guard on `timestep_min` |
| ExoPlaSim's levels | The released model's own for a count, from PlaSim's formula in the compiled model's doubles; for a generated set, the released model's `upper` highest half levels, one at each stated height at σ = exp(−z/H) to four places, and the ground's 1 (`python/climate/gcm/levels.py`) | Ten by default. From Terluna's values, heights of 15.5, 11.5, 9.0, 7.0, 5.0, 3.1, 1.73 and 0.60 km at 51 km under six released half levels, its fifteen: σ 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.9410, 0.9666 and 0.9883 below the six | `NEQSIG`, `SIGH` and `TFRC`; the build's count of levels; the layers of `twilight.dat` and `lwcorr.dat`. A run's `top_friction_days` states the friction's times in `TFRC` itself |
| The lowest level's height | −H ln σ of the run's lowest full level, at the scenario's scale height | 882 m on the released ten, 307 m on Terluna's fifteen; 142 m for the Earth control | Registry entry B31, against a proposed 350 m (`exoplasim_lowest_level_m`) |

The registry's tests (`q`) name these quantities in snake case with their units: `gravity_m_s2`,
`exoplasim_rotationperiod_days`, `model_day_days`, `scale_height_over_radius`, `chapman_horizon`,
`lowest_level_pressure_hpa`, the air's pressure at the lowest point of the surface, `exoplasim_lowest_level_m`,
the height of a GCM run's lowest full level, and `soil_layer_ratio`, a case's top soil layer against
1 cm × (solar day/1 d)^½.

## Settled in code

`lab/worldlab/derive.py` computes the table's quantities, and its `planet()` gathers them into the planet
record under the registry's names, each stated value beside its derivation. The sunlight at the top and the
ice-optics weights come from `lab/worldlab/sunlight.py`, and the pressure at the surface's lowest point comes
with stage 2's geography producer, from the world's heights and seas. Each derivation takes its plainest form,
and the calendar follows the rounding of ExoPlaSim's configure and `plasim.f90`, which the model applies. The
derivations agree with `paper/data/regime_calc.json` to one part in 10¹² and with `worlds.json` to its stated
digits, and with Terluna's records within each comparison's stated tolerance. A world locked to its star takes
its rotation's period from its orbit's year, which Kepler's third law gives from the two bodies' GM where the star
states its GM; a moon takes its host's stated year. A locked world has no solar day: its planet record holds none,
nor a soil factor, and CM1's factors wait for stage 12's fixed-star patch.
`lab/worldlab/spec.py` codes these rules:

- **Ids.** A world takes its folder's name, a scenario `<world>/<name>`, a model's defaults `<model>/defaults`
  and a study its file's name. Inside a study, `extends` names model defaults where it holds a `/` and a
  sibling in the same table otherwise.
- **References.** `forced_by` and `initial.from` name another GCM run, and `site.ring` and
  `day_night.from_case` another CM1 case of kind `ring`. A run's start lies within its source's
  `model_years`, a case's `reference_model_years` within its forcing run's, and no chain of starts closes
  on itself.
- **Order.** A derived item takes its parent, then its own fields, then its added variants, then its
  `[set]`.
- **Variants** add to the parent's and apply in the order the model's defaults define them, which is the
  order in which `models/cm1/builds.json` applies their series. An item's series are rebuilt from the defaults' and its
  variants', so that they never depend on the chain that reached them. `requires` checks; two variants that
  set one path differently are an error, as is a variant that changes a value its parent's chain set.
- **Changes.** Only an item that extends model defaults adds fields of its own; any other changes through
  `[set]` and variants, and restates a field only with its parent's value, compared as the hash sees it.
  Descriptive fields (`title`, `purpose`) are restated freely and never inherited. A
  `[set]` path names an existing field and leaves structural ones alone (`schema`, `id`, `extends`, `set`,
  `variants`, `model`, `world`, `kind`, `patches`). A table that replaces a table keeps all its keys, which
  refuses the unquoted dotted keys TOML reads as nested tables.
- **Studies** may extend a study, taking its runs and cases; a parent's item is never redefined, only
  derived from.
- **The hash** is the sha256 of the resolved settings as JSON with sorted keys, no spaces and floats as
  Python writes them, its descriptive fields left out. It covers an item's own settings; stage 4's product
  keys add the scenario and the upstream keys.
- **Unchosen fields** are listed by path, for the stages that read them to refuse.

`lab/worldlab/sunlight.py` gives the sunlight at the top and the ice-optics weights, reading the star's
spectrum and the scenario's filter through the manifest:

- **The star's spectrum** is a pinned file of wavelengths in nm and irradiance in W m⁻² nm⁻¹ below one header
  row, or `blackbody`, the blackbody at `star.temperature_k` from where hc/(λkT) = 50 to 1 mm. A pinned
  spectrum takes that blackbody past each end where it leaves room, at the level of its own light within 2%
  of the end's wavelength. As an `irradiance` its values stand and its tails hold the rest of
  `star.constant_w_m2`; a spectrum holding more than the constant is refused. As a `shape` the spectrum and its
  tails are scaled together to the constant. The one spectrum gives the total and the band weights alike.
- **The filter** is `none` or a pinned JSON file of `wavelength_nm` and a `transmission` table, whose entry
  the pin names with `#`. Its transmissions lie between 0 and 1, read linearly between its points and held
  at its end values beyond them, and the filtered light is integrated on the union of the spectrum's points
  and the filter's.
- **The record** gives the star's total at the orbit's semi-major axis; for a pinned spectrum, the light it
  measures and the light each tail holds; what the filter passes, and the part of that beyond the filter's
  own range; the filter's share; and the filtered light times the scale where the scale is a number. It ends
  with the ice-optics weights of the filtered light and of the unfiltered star, each band's edges set into the
  grid.

`lab/worldlab/data.py` codes rule 4, and `lab/data/manifest.toml` holds its records:

- **Pins.** A pin reads `[root:]path[#entry][@digest]`, its root `terluna` or `terluna-drive` and its digest 16
  lowercase hex digits. A plain name takes lowercase letters, digits, `.`, `_` and `-`; a root's path is
  relative, without empty, `.` or `..` parts. A world's `star.spectrum` and `surface.geometry`, and a
  scenario's `sunlight.filter` and `water.lakes_start`, hold a pin or one of `none`, `model-default` and
  `unchosen`, or `blackbody` for a star and `ocean` for a surface; these fields alone name Terluna's files in the
  seeds.
- **The manifest** keys each entry by its pin without `#` or `@`. An entry holds a title, a use, the licence
  its review found, a credit, the review's date and its files; each file its name, size, sha256 and one
  source, a URL or a Terluna pin, with the date the lab took its bytes. A pin with a digest names one file of
  its entry. The manifest holds the pins the seeds name and the data a stage's tool names by its entry, so far
  stage 9's water lines (`hitemp2010-h2o`, which `python/atmosphere/waterworlds/hitemp.py` reads).
- **The store** keeps each file at `data/<digest>/<name>`, read-only. A fetch copies from Terluna's roots and
  downloads only when asked, writing through a temporary file and keeping only bytes of the recorded size
  and hash; each read checks both again. One file sits in the store outside the manifest: the copy of
  Terluna's `geography/products/drainage_28pct_16ppd.npz` (sha256 98842fc2…) that stage 1 took and stage 2's
  routed lakes replaced. The author kept it on 2026-10-19; Terluna's Git ignores its products folder, so the copy
  there may be overwritten. No stage reads it.
- **Comparisons** read Terluna's records in place, under the Terluna roots, and skip without them; their
  files enter neither the manifest nor the store.

`lab/worldlab/geography.py` gives a world's heights above its geoid, reading the files of `surface.geometry`
through the manifest with the readers of `python/geography/topography.py`, and a scenario's seas and first lakes
on them (`notes/geography.md`):

- **The files.** Among the pin's files, each PDS3 label names the file it describes: one a global
  simple-cylindrical height image, whose samples times its scaling factor, in its unit, are radii less its
  reference sphere, of radius OFFSET, and one a SHADR gravity table. The sphere's radius lies within 1% of
  `body.radius_m`, and the field's GM within one part in 10⁶ of `body.gm_m3_s2`.
- **The geoid** takes the field to `surface.geoid_degree` and the centrifugal potential of the sidereal
  rotation, synthesised on the heights' own grid. Where the world states `surface.tide`, it adds the host's
  permanent tide, (1 + k2) GM r²/a³ [A₀ P₂(sin φ) + A₂₂ cos²φ cos 2(λ − λ₀)] over the field's GM/r², with the
  host's GM from its own world: A₀ and A₂₂ are the time means of (a/d)³ P₂(sin β) and ¾ (a/d)³ cos²β cos 2λ' for the
  host at distance d and direction (β, λ') in the world's frame, over the mean anomaly and the perigee's angle from
  the node, and a circular orbit in the equator gives −½ and ¾, the host held over the sub-point. A host stays
  fixed in the sky only for a rotation synchronous with its orbit, so the world's rotation lies within 1% of the
  orbit's two-body period, which the Sun's pull lengthens by 0.14% on the Moon.
- **The record** gives the files read, the label's target, frame and product, the degree, the rotation rate,
  the field's GM and reference radius, and the tide's terms.
- **The water.** A scenario's seas, `from-heights`, flood the heights to `water.seas_share` at one common level,
  every cell below it counting as sea. Its first lakes, `from-runoff`, are routed by
  `python/geography/drainage.py` over the heights, the seas their outlets, from the precipitation less
  evaporation of the climatology `water.lakes_start` pins: a GCM climatology of Terluna's schema, holding its grid
  of ascending east longitudes, its land-sea mask and its means of precipitation and evaporation on that grid,
  taken as the scenario's own runoff. A scenario of `lakes = "none"` has its seas alone. The record gives the
  level, the shares of seas and lakes, the lakes' and rivers' totals, and the climatology's pin, sha256, run and
  years.
- **The model's grid.** The water and the land are averaged, area for area, from the heights' cells onto a GCM's
  Gaussian grid, laid out as ExoPlaSim's own T21.nc lays PlaSim's: its rows at the Gauss–Legendre latitudes,
  their edges in sin(latitude) the running sums of the weights from the north, and its columns centred on 0 E.
  Each cell holds its land fraction, the land's mean height above the water level, and the wet part's mean water
  surface above that level and its mean depth, 0 where the cell holds no land or no water.
- **The lowest point.** `water` sets the reference level at the seas' common level and `sea` at the geoid; the
  pressure at the lowest exposed surface, the sea's, a lake's or the dry ground's, follows by isothermal
  hydrostatics at the reference temperature and the world's surface gravity. Mars's seed states `mean-radius`,
  which the lab refuses until the world has heights and its scenario restates the pressure at the areoid.

`lab/worldlab/exoplasim.py` writes a GCM run's input files (plan.md, stage 2), `write_run` all of them:

- **The files.** Every namelist PlaSim reads starts from its template in the pinned ExoPlaSim archive,
  `upstream/exoplasim-3.4.2.tar.gz`, read from the bytes whose sha256 matches `models/pins.sha256`. Each entry is
  written as `NAME = value`, a number as Python writes it, as configure writes its own.
- **Configure's entries.** The lab writes what ExoPlaSim's own configure writes for the same world, from the lab's
  derivations: the calendar, the gravity, the radius, the orbit, the air's pressure, CO2 and gas constant, the
  ocean, sea ice, ozone and land albedo, and configure's own values for the features the lab leaves at its
  defaults. The test runs configure in the lab's environment, under the arguments `configure_arguments` gives, on
  the Open Moon's design run, Earth's control, the Moon with other ozone, ocean, albedo, time step, orbit and
  calendar settings, and Earth with CO2-free air and its own albedo; on each it writes the same entries to 10⁻¹², but
  for the output steps, `NSTPW`, which follow the lab's rule, the star's files, which the lab names in the run's
  folder, and the CO2 of CO2-free air, where configure writes its default of 300 ppm. GASCON takes ExoPlaSim's own
  molar masses (rule 7).
- **Scenario and world fields.** `air.ozone` "none" turns PlaSim's ozone off, and "model-default" keeps PlaSim's own
  synthetic ozone (`no3` 1), which configure turns off unless asked; `water.ocean.kind` is "slab";
  `air.reference_level` is "water" or "sea", the level PlaSim's heights start from; a land albedo of
  "model-default" keeps ExoPlaSim's albedo map; `forcing.top_infrared_w_m2` gives patch 06's infrared, the glow
  producer coming with stage 5. An eccentric orbit states `orbit.perihelion_longitude_deg`, PlaSim's MVELP, whose
  template holds Earth's 102.7°. A world locked to its star runs in configure's synchronous mode, `NFIXED` with the
  star over `FIXEDLON`, and keeps PlaSim's own Sun clock, since patch 04's synodic clock replaces the mode's fixed hour
  angle and, at a rotation equal to the year, holds the star over 0° E whatever `FIXEDLON` states. The mode holds
  the star at the latitude of the obliquity all year and leaves out an eccentric orbit's libration, so a locked world
  states obliquity 0 and eccentricity 0; PlaSim's synthetic ozone keeps a seasonal cycle on the orbit's year, which
  the seed's air leaves out. A world all ocean runs as configure's aquaplanet, `NAQUA`, with no surface files. On the seed
  waterworld, all ocean and locked to a red dwarf of provisional values (`lab/worlds/waterworld-seed`), configure
  writes the same entries as the lab.
- **The patches and calibrations.** The lab writes the namelist entries of every switch of the series that the
  defaults name, and `resolve` gives the switches as the build, the calibrations and the world make them, which the
  run's record carries and the registry tests (rule 7): `from-spectrum` ice weights become `ZICEW`, the shares of the
  light at the top of the air, through patch 11, and patch 10's constants in a build whose series stops before it,
  as registry entry `exoplasim-ice-weights` warns. `surface_gust` becomes `NGUST` and `NSIMW` in fluxmod's namelist
  through patches 12 and 13, each written where the run's series holds its patch, and a gust whose patches the
  series lacks is refused. `rain_evaporation` becomes PlaSim's `NEVAPPREC` in rainmod's namelist through patch 14,
  1 for the constant `gamma` and 2 for the rain's drops, whose six entries and table, `lab_rain_law.txt`, come from
  the run's calibrations (`RainDrops`); the drops' sizes are refused on a series without the patch, in a first run
  and without that record. `twilight_clear_share` and `twilight_counted_once` become `NTWLCLEAR` and `NTWLZERO` in
  radmod's namelist through patches 15 and 16, each written where the run's series holds its patch: the curved air's
  terms in the clear sky above each layer, and each pass of the shortwave started from zero where the Sun is down
  (defect log C21). Both qualify the twilight, so they resolve off where `twilight` is `none`, a first run's among
  them, and either is refused on a series without its patch. `wind_10m` becomes `NWIND10` in fluxmod's namelist
  through patch 17, written where the run's series holds it: the wind at 10 m, codes 165 and 166, brought down from
  the lowest level on the drag of the run's own surface transfer. A diagnostic on by default, it holds in a first
  run, and a series without the patch writes none. `convection` becomes PlaSim's `NPRC` in rainmod's namelist
  through patch 18, written where the run's series holds it: `kuo`, the default, 1, and `betts_miller` 2, the
  simplified Betts–Miller scheme, whose settings come from the run's `[betts_miller]` table through patches 18 to
  20, each entry where the series holds the patch that reads it: the relaxation time (`TAU_BM`) in seconds, or
  "similarity" for the table's reference time scaled by rule 9 from the reference state it states, the reference
  humidity, the parcel's mixing, its inhibition limit, the depth test as a share of each column's surface pressure
  (`DSIGDEEP_BM`), the mixing steps within each layer and the shallow cap. The scheme is refused on a series without
  patch 18, and a setting away from its patch's default on a series without that patch. `dynamics_step` becomes
  `NDYNSTEP` in plasim's namelist through patch 22, written where the run's series holds it: `plasim`, the default,
  0, PlaSim's step of the dynamics, 2π/`ntspd` of the rotation, which advances the air `sidereal_day/ntspd` seconds
  in each step of the physics' `deltsec`, and `physics` 1, the physics' step (defect log A14). `physics` is refused
  on a series without the patch, and registry entry A14 warns where PlaSim's step departs more than 1% from the
  physics'. The Open Moon's own configuration, `design_corrected` of the study `open-moon`, states `physics` since 10
  December 2026; the default and the Earth control keep `plasim`. `damping_times` becomes `NDAMPTIME` in plasim's
  namelist through patch 23, written where the run's series holds it: `plasim`, the default, 0, PlaSim's conversion of
  the diffusion's, the friction's, the cooling's and the sponge's times by the 24-hour day, under which a stated time
  acts over that time times `sidereal_day`/86,400 s, and `stated` 1, the conversion by the sidereal day, under which
  each acts over its stated length (defect log A15). `stated` is refused on a series without the patch, and registry
  entry A15 warns where PlaSim's conversion makes a time act more than 10% from its statement. `boundary_layer` becomes
  `NPBL` in fluxmod's namelist through patch 24, written where the run's series holds it: `plasim`, the default, 0,
  PlaSim's local vertical diffusion alone, and `nonlocal` 1, Holtslag and Boville's boundary layer with explicit
  entrainment beneath it, whose two explicit fluxes `[nonlocal_boundary_layer]` states (`countergradient`,
  `entrainment`; `NPBLCG`, `NPBLENT`) (defect log B32). `nonlocal` is refused on a series without the patch, and the
  registry's `exoplasim-nonlocal-layer-constants` warns where a run takes the scheme more than 10% from Earth's gravity.
  `equinox` becomes `PRECYEARS` in radmod's namelist through patch 25, written where the run's series holds it: `held`,
  the default, 0, PlaSim's equinox at one place in the orbit, and `regressing`, the world's
  `rotation.equinox_regression_days` in the orbit's years, 18.61 for the Moon, under which the equinox turns once around
  the orbit in that period while the star's distance keeps the orbit's year (defect log B45). `[equinox_regression]`
  states `count_from`: `state`, under which a run from rest counts from its first step and a restarted run from the
  count its restart carries, or a step, written as `PRECSTEP0`. `regressing` is refused on a series without the patch
  and for a world that states no period, and registry entry B45 warns where a world states a regression of under 100,000
  days and the run holds its equinox. `cold_cloud` becomes `ZICEWF` and `ZICERF` in radmod's namelist through patch 26:
  false, the default, writes neither, and the ice optics take PlaSim's cloud water and Kristjánsson and Mitchell's radii
  for cloud colder than `TICEOPT`; true writes, for each layer the run's calibration holds (`ColdCloud`), a factor on
  that water path and one on that radius, the world's cold cloud over Earth's on the layer, and leaves the levels below
  at 1. The calibration states the half levels that bound its layers, and the writer lays the factors on a run whose
  first half levels equal them within 10⁻⁵ in sigma. True is read with `ice_optics` on and is refused on a series
  without the patch, in a first run, without the calibration and on other top layers. The registry's
  `exoplasim-cold-cloud-earth` warns where a run takes the ice optics more than 10% from Earth's gravity without the
  factors, and `exoplasim-cold-cloud-factors` asks for a refit where a run takes the factors outside the envelope they
  were made in.
- **The levels.** A run's `levels` is the released model's count, 10 by default, or the table of a set generated
  for the world: `scale_height_m`, a number of metres or "scenario" for the scenario's own at its reference
  temperature, `upper`, the count of the released model's highest half levels kept, and `interfaces_m`, the heights
  of the half levels below them (`derive.levels`; `python/climate/gcm/levels.py`). With a count the lab writes
  configure's `NEQSIG` 0 and PlaSim computes its own levels. With a table it writes `NEQSIG` −1, the half levels in
  `SIGH` and PlaSim's friction on its top two levels in `TFRC`, and the build compiles for the set's count
  (`derive.level_count`). A run that states `top_friction_days`, a list of days of 24 hours from its top level
  down, has those times in `TFRC` in place of PlaSim's preset of 20 and 100 days, on the released levels as on a
  generated set (`exoplasim.top_friction`); the Open Moon's `design_corrected` states 546.4 and 2,732 days with
  patch 23's conversion, the lengths over which the preset acted on the Moon under PlaSim's (`PLAN.md`,
  30 November 2026). The ledger and the longwave correction state the half levels their rows are laid on,
  which the writer takes on those half levels alone, and a run on a generated set refuses one that states none. The
  longwave correction also states the exponent of T/T_ref its rows were fitted with, 4 where it states none: the
  writer adds `NLWCEXP` to `radmod_namelist` for an exponent from 0 to 3, on a series with patch 27 alone, and
  writes no entry at 4, patch 09's form, so that a run at 4 holds the files it held before the patch. A
  generated set is refused where rainmod's presets by truncation and count would differ from the released ten's:
  at T42 with another count than ten, and at T21 with five levels, unless the run states
  `switches.level_presets = "by_count"` and so takes the preset of its own count. The run's record holds the set.
- **A first run.** A first run
  (`Calibrations.identity()`) takes each calibration at its identity default: RAYSCALE and SWH2OSCALE 1, TH2OC
  PlaSim's 0.024, the curved air's terms and the gas bands off, and a sunlight scale of 1 where the scenario's
  follows its reference temperature; a first run that switches the longwave correction on is refused. Since the
  writer gives every run a star file (`NSTARFILE` 1), RAYSCALE 1 leaves the Rayleigh coefficient at the value
  `solarini` computes from the file, 0.2738 for the unfiltered Sun where PlaSim's Earth value is 1.0, and the Earth
  control held 5.0 K more over years 6–10 of a ten-year run at RAYSCALE 1 than at 3.6522, which restores 1.000
  (defect log B16; `lab/validation/earth_control_warmth.json`). An Earth-like control therefore states RAYSCALE as
  the reciprocal of the coefficient `solarini` computes for its star file (the rule of 2 December 2026): the Earth
  control's scenario states `sunlight.rayleigh_scale = 3.6522`, the reciprocal of 0.27380592547901383, and a first
  run writes the scale its scenario states, 1 where it states none, with the scale and its basis (`scenario`,
  `identity` or `calibration`) in the run's record (`exoplasim.rayleigh_scale`). A later run takes its
  calibration's scale, as the Open Moon's fitted 2.237. A later run is
  refused where a calibration its switches use is missing, and GSOL0's scale must agree with the scenario and the
  calibrations.
- **Against Terluna.** At Terluna's calibrations and sunlight scale, the design run's namelists are the seven of
  A28_corrected_970 that Terluna recorded, but for five entries, each with its cause: the gravity's spin term (GA,
  and CWSCALE with it), Terluna's radius divided by 6,371,000 m (PLARAD), Earth's eccentricity of 0.0167 where
  Terluna typed 0.016715 (ECCEN), and the sunlight at the top, 0.070% higher since the spectrum's tails pass at the
  shield's own transmission (GSOL0). The entries the lab adds hold PlaSim's and the patches' own values.
- **The star's files.** `sun.dat` and `sun_hr.dat` hold the star's light at 1 AU through the scenario's filter, on
  wvref.txt's 965 wavelengths and on PlaSim's fine grid of 2,048, in W m⁻² µm⁻¹ over the speed of light, as
  ExoPlaSim's own converter writes them. PlaSim takes their common shape, dividing both by the fine file's light,
  and GSOL0 the total at the world's distance. A blackbody star's fine file splits its light at 0.75 µm as PlaSim's
  own Planck function does, to 10⁻⁵. Against the design run's files, the wavelengths are Terluna's as written and
  the light within TSIS-1's measured range, 202.0 to 2729.9 nm, agrees to 10⁻¹¹; beyond it the lab's tail is 0.897
  of Terluna's, since it holds the rest of the Sun's constant where Terluna's runner matched the blackbody to the
  last measured value.
- **The surface's files.** A world of pinned heights takes its scenario's surface on the run's grid
  (`geography.model_surface`), and its scenario states its pressure at the water level, where the heights start;
  "sea" waits for a surface that carries the seas' level above the geoid. The binary mask turns cells to sea in order
  of least land until the sea covers the surface's water share, Terluna's rule. The geopotential multiplies by the
  gravity the land's mean height above the water level where a cell is land, and the water's own surface, a lake's
  above the seas' level, where it is water. Each value takes ten characters with three decimals, as Terluna's runner
  wrote them, and the lab refuses one whose digits would fill the ten, since PlaSim's list-directed read takes the
  blank before them. From Terluna's own surface of the design run, at Terluna's gravity GM/R², the files are
  Terluna's byte for byte; the lab's spin term lowers the geopotential by 5 parts in 10⁶. From the lab's own surface,
  the Open Moon's mask holds 61.65% land where Terluna's held 59.95%, the lab's lakes, routed from run A28_dim5_moon's
  runoff over its own heights, covering 10.33% of the surface, and those of Terluna's design surface, from run A's
  runoff over Terluna's heights, 12.02%. Cell by cell the masks part over 111 cells, 7.2% of the surface: 4.45% is
  land in the lab's mask where Terluna's holds water, and 2.75% the reverse, where the two surfaces' land fractions
  differ with their lakes. A world of the model's own surface, with seas of the model's own, keeps ExoPlaSim's files
  of the run's resolution from the archive, less the albedo map where the scenario states a land albedo, as configure
  removes it; on Earth's control they are configure's files by sha256.
- **The tables.** Where the switches read them, `twilight.dat` holds the ledger's terms and `lwcorr.dat` the longwave
  correction, in patches 07 and 09's layout, the ledger at 2 to 400 elevations as patch 07 reads them; from Terluna's
  products they are the design runs' files byte for byte. `lwcorr.dat` holds the same three rows under every
  exponent of the correction.
- **The folder.** `write_run` makes every file before it writes any, into a new or empty folder, and moves them there
  together, so that a refused run leaves no files and an earlier run's files never mix with a later run's.
- **The record.** `write_run` returns each file's sha256, the switches as resolved, the sunlight at the top with its
  scale and basis, the Rayleigh scale with its basis, and the surface's kind and land shares, for stage 4's product
  headers to record.

`lab/worldlab/cm1.py` writes a CM1 site box's case (plan.md, stage 3, its thin path of 18 November 2026):

- **The case's fields.** A box states its `site` (the GCM's cells within half widths of latitude and longitude, its
  surface `sea`), its `columns` (`nx`, `ny`), its `solar_longitude_deg`, its `reference_model_years`, and the GCM run
  that forces it: `forcing_run`, a pin of a run's folder read in place, or `forced_by`, a run of its study, which
  waits for the lab's own runs. `read_solar_days` names the days its analysis reads. The run's length is
  `unscaled.run_solar_days` of the world's solar day, cut to the last whole restart interval.
- **The world.** The world's gravity, CO2 and O2 reach CM1 compiled into the build or through the namelist, as
  `world_constants` states; the soil's top layer is the scaled `diurnal.soil_top_layer_m`, and the Sun's declination
  that of the case's season (`physics.sun_declination`). The box starts at sunrise at its site's latitude.
- **The forcing run's own values.** The box takes the forcing run's sunlight at the top (its GSOL0), so that it sees
  the GCM's Sun, and its sea's mean temperature over the site's cells. The rain's entries come from the site's air at
  2 m: the GCM's 2 m temperature and its lowest level's vapour at the surface pressure, in the scenario's dry air.
- **The coupling.** `coupling.coupling_length` is `footprint`, metres, or `radius`, the world's radius; a coupled
  reference is `gcm-by-hour`, `gcm-mean` or `{ from_case, solar_days }`, another case's own domain mean by local time.
- **The season.** `coupling.reference_season` is `year`, the whole years' mean of the forcing, with its reason in
  `coupling.reference_season_reason`; `window`, the solar longitudes about the case's season, is refused until the lab
  reads each record's season.
- **The intervals.** Each segment holds a whole number of restart intervals, and the outputs, domain means and
  statistics each divide the segment, as the wrapper's resumption needs.
- **The key's read set** holds the scaled values and the paths the study sets, which rule 9 leaves unscaled.

Still to settle, each with the stage whose code first reads it, where stage 1 left them on 2026-10-18: the field
tables of the defaults, studies, runs and cases, with optional fields and their defaults, as stage 2's and 3's
adapters read them; and whether sources stay as comments, with stage 4's product headers.

## The Moon worked through

Where Terluna holds each value of the seed files today (commit 186b294), and where the value enters the
models:

| Specification value | In Terluna | Enters |
|---|---|---|
| `body.radius_m`, `body.gm_m3_s2` | `shared/constants.json`, through `boundary.planet()` (`boundary.py:162-172`) into `climate/gcm/products/moon_gcm_configuration.json` | ExoPlaSim's radius and gravity (`exoplasim_run.py:814, 840`); CM1's build gravity (`cm1_run.py:969-971`), ring lengths (`:2051-2056`) and box columns (`:1828`); about 15 analysis scripts through `cm1_run.planet()` |
| `rotation.sidereal_period_days`, `obliquity_deg` | The same chain | ExoPlaSim's `rotationperiod` and `obliquity` (`exoplasim_run.py:841-842`); CM1's Coriolis parameter (`cm1_run.py:2040`) |
| `rotation.solar_day_days` | The same chain, as `solar_day_days` | CM1's `var19` (`cm1_run.py:2065-2066`); the CRM analyses through `solar_day_s()` |
| `orbit.from_host`, which takes Earth's year (365.25636 d) and eccentricity (0.0167) | Typed into `exoplasim_run.py:841-842` as 365.25636 d and 0.016715, the second a typed value beside the 0.0167 of Earth's file | ExoPlaSim's `year` and `eccentricity`, with `fixedorbit` |
| `star.spectrum`, `constant_w_m2` | The `atmosphere/radiative_convective` inputs (TSIS-1); 1361 typed into `exoplasim_run.py:983` | `sun_<shield>.dat` and `_hr.dat`, copied into the model folder as `sun.dat` and `sun_hr.dat`, and the total flux (`exoplasim_run.py:954-996, 1028-1029`) |
| `air.*` | `EXPERIMENTS['A28']` with `O2_PA`, `AR_PER_N2` and `CO2_PPM` (`exoplasim_run.py:78-92`) | ExoPlaSim's gases; CM1's build macros, read back from the GCM run's `progress.json` (`cm1_run.py:860-869`) |
| `water.*` | `EXPERIMENTS['A28']`; `boundary.py`, from the geography products, which the seed derives from the heights and the runoff | The T21 land mask and topography (`exoplasim_run.py:934-951`); CM1's surfaces along rings and in boxes, through `boundary.lakes_product` (`cm1_run.py:1607-1632, 1767-1821`) |
| `land.albedo` | `MODEL['land_albedo']` (`exoplasim_run.py:98`) | ExoPlaSim's `soilalbedo`; CM1's placeholder land row holds a separate value (`cm1_run.py:1088`) |
| `sunlight.filter`, `scale` | `EXPERIMENTS['A28']['shield']`; `--set sunlight_scale=0.970` in the session script, where the seed's scale follows its reference temperature | The spectrum files and `GSOL0`; CM1's `var17`, from the GCM run's recorded flux (`cm1_run.py:869, 2013`) |

**Two sources on the CM1 side.** CM1 reads the world from `moon_gcm_configuration.json` and again from the
GCM run's `progress.json`.

- A build records the air of the GCM run it was compiled against.
- A case may run against another GCM run whose CO2 and O2 match the build's, and then uses that run's
  sunlight (`cm1_run.py:2445-2449`).

The lab replaces both sources with one specification, which the case's namelist reads, and the build too
while builds compile the air in (`world_constants = "build"`); with the air in the namelist, a build holds none.

## Fields still to add

The waterworlds ([waterworlds.md](waterworlds.md)) need two more, each settled with the stage whose code first
reads it, its name a proposal; rotation locked to the star, a surface all ocean and the star's GM were settled in
stage 2 (World fields):

- **The water's share of the body's mass** (`body.water_mass_fraction`), from which the steam column takes the
  water's lifetime (stage 9).
- **Air of steam alone** (`air.kind = "steam"`), whose pressure follows the vapour curve at the surface
  temperature, and for which the registry refuses ExoPlaSim and CM1 (stage 9), through `air-majority-gas` once the
  field's derivation gives the majority gas as H2O.

CM1 under a star fixed in the sky comes with stage 12.

Later:

- Stellar spectra in formats beyond the comma-separated wavelength and irradiance the lab reads, such as
  model-atmosphere grids, with a star's X-ray and extreme-ultraviolet history (stage 10), and systems of more than
  one star.
- Surface geometry beyond a height image over a gravity field and a global ocean: heights measured from an
  equipotential already, as MOLA's MEGDR topography is, idealized continents and designed height fields.
- A rule that places a world's level heights from its boundary layer's depth, where today a study states them
  ("The levels", above), and the ledger's sunlight as an input of the reference tools, where the lab computes a
  ledger for a world under the Sun and the titania stack and lays it on a generated set
  (`lab/worldlab/curved_air.py`, since 10 December 2026; `lab/design/curved_air.md`, "Another world").
- Scenarios that change in time, such as a shield dimming over years.
