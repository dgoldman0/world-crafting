# ExoPlaSim 3.4.2 for a breathable Moon

Twenty-seven patches to PlaSim's radiation, cloud, surface-transfer, rain, convection, output, time-stepping,
damping, boundary-layer and orbit code inside ExoPlaSim 3.4.2, the settings that carry the Moon's orbit and
calendar, the level set generated for a world,
which takes no patch, the design case's namelists and input tables, and a column of PlaSim's own physics that the
twenty-first patch's forcing drives. The first
ten patches are Terluna's and the eleventh the world-crafting lab's; the lab wrote the twelfth to the twentieth
from Terluna's later code, the twenty-first to the twenty-third are its own, the twenty-fourth is Terluna's
nonlocal boundary layer with the lab's switches of its parts, the twenty-fifth Terluna's regressing equinox with
the lab's carrying of its count, the twenty-sixth Terluna's factors for the cold cloud, and the twenty-seventh the
lab's exponent for the rows of patch 09's longwave correction. Each patch adds a
namelist switch or values,
patch 14 a third value of PlaSim's own `NEVAPPREC` and patch 18 a second value of its own `NPRC`, whose defaults
reproduce ExoPlaSim as released, and each of patches 11 to 27 at its default reproduces the build of the patches
before it. Correctness, limits and room for improvement are in
[../../notes/exoplasim.md](../../notes/exoplasim.md).

## Upstream pin

| | |
|---|---|
| Source | ExoPlaSim 3.4.2, source distribution from PyPI (`pip download exoplasim==3.4.2 --no-binary :all:`) |
| sha256 of `exoplasim-3.4.2.tar.gz` | `fae502a92f5997ffd18b0bb85b9f0f0677857c62c5d1293f605c9799026f64c2` |
| Licence | GNU GPL version 3 (`LICENSE.TXT` in the distribution); these patches are distributed under the same licence |
| Patched files | `exoplasim/plasim/src/radmod.f90`, `rainmod.f90`, `fluxmod.f90`, `plasimmod.f90`, `outmod.f90` and `plasim.f90` |

## Applying the series

The patches take paths relative to the installed `exoplasim` package folder (the one holding
`__init__.py`):

```sh
cd "$(python -c 'import exoplasim, os; print(os.path.dirname(exoplasim.__file__))')"
for p in $(cat /path/to/world-crafting/models/exoplasim/patches/series); do
    patch -p1 < /path/to/world-crafting/models/exoplasim/patches/$p
done
rm -f plasim/run/most_plasim_*.x      # ExoPlaSim recompiles PlaSim at the next run
```

Terluna applied patches 01–06 to its shared installation and 07–10 to a separate copy that every run
imports first since 2026-10-14, so earlier runs kept their source. Applied in order to a pristine
3.4.2, patches 01–10 give `radmod.f90` sha256 `a49791572fa8f5b2…` and `rainmod.f90` `44c0668de3e8f7db…`,
the copy deployed on 2026-10-17 byte for byte (`expected.sha256`); patches 11 to 27 follow them, and the
whole series gives `radmod.f90` `0c57ca8d8bb3f81e…`, as patch 27 leaves it, `rainmod.f90` `f8462e2938c40275…`, as
patch 20 leaves it, `fluxmod.f90` `7d0ec24094372bc6…`, as patch 24 leaves it, `outmod.f90` `fb3881f805444df4…`, as
patch 21 leaves it, and `plasimmod.f90` `6980a0b00037b2f8…` and `plasim.f90` `33d12dc91567acdb…`, as patch 23
leaves them (`expected-series.sha256`). `models/check_patches.sh` reproduces these digests under the locale the
lab's builds pin, `LC_ALL=en_US.UTF-8`. The lab compiles each point of the series as
a build of its own (`lab/worldlab/builds.py`).

## The patches

| # | Patch | Switch (namelist) | Default | Change | Kind |
|---|---|---|---|---|---|
| 01 | `rayleigh-scale` | `RAYSCALE` (radmod) | 1.0 | Multiplies the Rayleigh coefficient ExoPlaSim derives from the stellar spectrum. Under a star file `solarini` returns 0.2738 for the unfiltered Sun, where PlaSim's Earth value is 1.0, so `RAYSCALE` 1 leaves an Earth-like run's coefficient at 0.27, and 3.6522 restores 1.000 for the lab's Sun (defect log B16; `lab/validation/earth_control_warmth.json`). The lab's Earth control states 3.6522 in its scenario (`sunlight.rayleigh_scale`), which a first run writes | Calibration |
| 02 | `cloud-water-gravity` | `CWGREF`, `CWSCALE` (rainmod) | 0 (the planet's g), 1.0 | Counts the CCM3 cloud-water profile's heights and precipitable water at a reference gravity, and scales the diagnosed water | General repair |
| 03 | `convective-day` | `CONVDAY` (rainmod) | 0 (the model's solar day) | Counts convective rain per `CONVDAY` seconds in Slingo's cover formula | General repair |
| 04 | `sun-clock` | `NSUNCLOCK` (radmod) | 0 (PlaSim's clock) | 1: one turn per model day; 2: the synodic rate, continuous from step 0 | General repair (removes a defect) |
| 05 | `water-shortwave-absorptivity` | `SWH2OSCALE` (radmod) | 1.0 | Multiplies water vapour's near-infrared absorptivity, keeping the band's transmission above 0.001 | Calibration |
| 06 | `top-infrared` | `IRTOPDAY`, `IRTOPNIGHT` (radmod) | 0, 0 | Adds infrared from space to the downward longwave flux at the model top, by day and by night | Capability |
| 07 | `curved-air` | `NTWILIGHT`, `NTWILW`, `ZMLUNAR(3)` (radmod); `twilight.dat` | 0, 0, 0 (Earth's slant factor) | Adds the sunlight and the infrared escape the tall curved air adds to flat columns, by solar elevation (below the horizon too) and layer; replaces Earth's horizon slant factor | General repair (method); lunar table |
| 08 | `gas-bands` | `NGASBANDS`, `ZGASQ(5,3)`, `ZGASW(2)`, `ZMAIRLUNAR(3)` (radmod) | 0 | CO2 and O2 absorption in PlaSim's two solar bands, along a slant path for well-mixed air | Calibration (its structure general, its coefficients lunar fits) |
| 09 | `longwave-by-height` | `NLWCORR` (radmod); `lwcorr.dat` | 0 | Adds a fitted extra escape to space for each layer and the ground, over land and over sea, scaled with temperature to the fourth power, or to the power patch 27 reads | Calibration |
| 10 | `ice-optics` | `NICEOPT`, `TICEOPT` (radmod) | 0, 235.15 K | Gives cloud colder than `TICEOPT` Ebert and Curry's ice optics (CAM3's, as RRTMG carries them) through a delta-scaled PIFM two-stream, with the Kristjánsson–Mitchell effective radius | General repair, within the parameterization's range (crystals of 10 µm and more, which the radius table reaches above 190 K) |
| 11 | `ice-weights` | `ZICEW(4)` (radmod) | patch 10's 0.6164, 0.2283, 0.0811, 0.0742 | Reads the shares of Ebert and Curry's four near-infrared bands within PlaSim's band 2 from the namelist, where patch 10 held them as constants from the unfiltered TSIS-1 Sun; the lab writes the shares of the light at the top of the air | General repair (the world-crafting lab's) |
| 12 | `surface-gust` | `NGUST`; `GUST_BETA`, `GUST_UMIN`; `PBL_B`, `PBL_EPS`, `PBL_BETAM`, `PBL_RICRU`, `PBL_BU` (fluxmod) | 0; 1.0, 0.1 m/s; 8.5, 0.1, 15, 0, 100 | 1: adds Beljaars's convective gust β w* to the lowest level's wind in the surface transfer, at least `GUST_UMIN`, and gives unstable water Louis's factor as land has it, in place of the free-convection term with its Earth constant and the least wind of 1 m/s; w* takes the surface fluxes of the step before and a boundary-layer depth by the bulk Richardson rule | General repair of an Earth value (B33, and B32's wind floor in the surface transfer), for convective surface layers; written by the lab from Terluna's code |
| 13 | `similarity-over-water` | `NSIMW`; `SIMW_MUB`, `SIMW_MUS` (fluxmod) | 0; 1.458 × 10⁻⁶ kg m⁻¹ s⁻¹ K⁻½, 110.4 K | 1: over ice-free water, takes the transfer of heat, vapour and momentum from CM1's surface-layer similarity at the lowest level's height, under the gust's wind, with the air's kinematic viscosity derived in each column | General repair, where the lowest level stands inside the surface layer; written by the lab from Terluna's code |
| 14 | `rain-from-drop-sizes` | `NEVAPPREC` 2, a third value of PlaSim's switch; `NRDROP_JOIN`, `RDROP_WARM`, `RDROP_MELT`; `RDROP_KSC`, `RDROP_RHOEXP`, `RDROP_STEP` (rainmod); `lab_rain_law.txt` | 1, PlaSim's own; 2, 0 m, 0 m; 5.78 m³ kg⁻¹ s⁻¹, 0, 1,000 m | 2: evaporates falling rain from its drops' sizes and fall speeds, in place of the share `gamma` of each layer's saturation deficit. The rain's drops fall with it as a second flux, Morrison's ventilated evaporation and self-collection with breakup act through each layer, and the fall law of the world's rain comes from a table in the run's folder | General repair of an Earth value (B30), for air of Earth-like composition under Morrison's exponential drop spectrum; the rule and the sizes of the rain's births are a calibration that a study supplies; written by the lab from Terluna's code |
| 15 | `twilight-clear-share` | `NTWLCLEAR` (radmod) | 0 | 1: takes patch 07's sunlight in each layer in the share of the sky clear of cloud above it, and lets each layer's and the ground's extra infrared through the cloud above at each layer's longwave transmissivity | Repair of patch 07's method, whose terms are clear-sky values; written by the lab from Terluna's code |
| 16 | `twilight-counted-once` | `NTWLZERO` (radmod) | 0 | 1: starts each pass of `swr` from zero where the Sun is down, so that with the clear-sky diagnostic on the twilight below the horizon is counted once | Repair of a defect in patch 07 (defect log C21); written by the lab from Terluna's code |
| 17 | `wind-at-10-m` | `NWIND10` (fluxmod) | 0 | 1: brings the lowest level's wind down to 10 m on Geleyn's profile through the lowest layer, from the drag `surflx` computes, and writes its means since the last output as codes 165 and 166 (`uas`, `vas`) | Diagnostic: the model's state stays as it was; written by the lab from Terluna's code |
| 18 | `betts-miller-convection` | `NPRC` 2, a second value of PlaSim's switch; `TAU_BM`, `RH_BM`, `EPS_BM`, `CIN_BM` (rainmod) | 1, Kuo's; 7,200 s, 0.7, 0, 0 J/kg | 2: Frierson's simplified Betts–Miller scheme in place of Kuo's: where a parcel lifted from the lowest level is buoyant, temperature and vapour relax over `TAU_BM` toward the parcel's temperature and `RH_BM` of its saturation, the rain is the vapour the column loses and one heating through the layers keeps the moist enthalpy; a column too dry to rain or held back by `CIN_BM` takes PlaSim's shallow scheme | Capability: a second deep convection, whose relaxation time and humidity are Earth's values (defect log B39, B42); written by the lab from Terluna's code |
| 19 | `betts-miller-depth-test` | `DSIGDEEP_BM`, `NSUB_BM` (rainmod) | 0, 1 | The cloud-depth test: deep convection only where the parcel's cloud, from the condensation level to the top, spans more than the share `DSIGDEEP_BM` of the column's surface pressure; and the parcel's mixing taken in `NSUB_BM` steps within each layer | Capability, its depth a share of the surface pressure where Terluna's is 200 hPa; written by the lab from Terluna's code |
| 20 | `betts-miller-shallow-cap` | `NSHCAP_BM` (rainmod) | 0 | 1, with the depth test: a column the scheme hands to the shallow scheme takes a top within the depth test's share above its condensation level, which `mkshallow` keeps in place of PlaSim's 700 hPa | General repair of an Earth value (B34) for the Betts–Miller scheme; written by the lab from Terluna's code |
| 21 | `column-forcing` | `NCOLFORCE`, `NCOLDUMP` (plasim) | 0, 0 | `NCOLFORCE` 1: at each output, the dynamics' tendencies of temperature, vapour, the winds and the surface pressure's log over the window since the last output, the storage of the state the physics sees less the physics' tendencies, with that state (codes 241–250); `NCOLDUMP` n: the physics' inputs and outputs at every grid point over a run's first n steps, to `plasim_column` | Diagnostic: the model's state stays as it was; the lab's own, the forcing of a column of PlaSim's physics (`python/climate/gcm/plasim_column.py`) |
| 22 | `dynamics-step-from-physics` | `NDYNSTEP` (plasim) | 0 (PlaSim's step) | 1: steps the dynamics, and the physics' tendencies they carry, by the physics' step, `delt` = `ww` × `deltsec`, in place of 2π/`ntspd` of the rotation, with which the air advances `sidereal_day/ntspd` seconds in each step of the physics, the ground, the slab sea and the Sun | Repair of a defect (defect log A14); the lab's own |
| 23 | `damping-times-by-sidereal-day` | `NDAMPTIME` (plasim) | 0 (PlaSim's conversion) | 1: turns each time of the horizontal diffusion, the Rayleigh friction, the Newtonian cooling and the top sponge into its rate of the scaled time with the sidereal day, `sidereal_day`/(2π τ), in place of `day_24hr`/(2π τ), under which a stated time acts over that time times `sidereal_day`/`day_24hr`; prints the days over which each rate acts | Repair of a defect (defect log A15); the lab's own |
| 24 | `nonlocal-boundary-layer` | `NPBL`; `NPBLCG`, `NPBLENT`; `PBL_A`, `PBL_BETAH`, `PBL_BETAS`, `PBL_RICRS`, `PBL_ENT`, `PBL_ENTU` (fluxmod) | 0; 1, 1; 7.2, 15, 5, 0.3, 0.15, 5 | 1: runs beneath `vdiff`'s local diffusion Holtslag and Boville's nonlocal boundary layer, as CAM3 describes it, with Hong, Noh and Dudhia's explicit entrainment: a depth from the bulk Richardson number, the profile's diffusivity inside it where it exceeds the local one, a countergradient flux (`NPBLCG`) and an entrainment flux at the depth (`NPBLENT`), the two fluxes explicit ahead of the implicit solve; leaves each column's depth and scales in a common block for the column's driver | Capability: a second boundary layer, whose eleven constants are Earth's (defect log B32; registry `exoplasim-nonlocal-layer-constants`); written by the lab from Terluna's code |
| 25 | `equinox-regression` | `PRECYEARS`, `PRECSTEP0` (radmod) | 0 (the held equinox), −1 (the count from the state) | A period other than 0: the equinox regresses once around the orbit in `PRECYEARS` orbital years, the Sun's mean longitude at the equinox and the perihelion's longitude from it both gaining the angle regressed since step `PRECSTEP0`, so that the Sun's distance keeps the orbit's year and its declination gains a turn each period; a period below 0 advances the equinox. The count's step enters each restart of a run whose equinox regresses, and a restarted run left at −1 reads it there | Capability: the orbit of a world whose spin axis precesses within a run's span, the Moon's with its orbit's node in 18.6 years (defect log B45); written by the lab from Terluna's patch |
| 26 | `cold-cloud-factors` | `ZICEWF`, `ZICERF` (radmod), each by level | 1 on every level | For cloud colder than `TICEOPT` under the ice optics (`NICEOPT` 1), the level's `ZICEWF` multiplies the water path and its `ZICERF` the crystals' radius that the ice optics take, in sunlight and in the infrared alike; the shortwave's path takes its factor before its cap of 1,000 g/m². PlaSim's cloud water, cover and rain stay as they are | Calibration: the cold cloud's water and crystals carried from Earth's gravity to the world's on the layers the factors were made for (registry `exoplasim-cold-cloud-earth`, `exoplasim-cold-cloud-factors`); written by the lab from Terluna's edit list |
| 27 | `longwave-exponent` | `NLWCEXP` (radmod), an integer from 0 to 4 | 4 (patch 09's fourth power) | Under the longwave correction (`NLWCORR` 1), each row of `lwcorr.dat` is applied times (T/T_ref)ⁿ with n = `NLWCEXP`, where patch 09 holds n = 4: at 0 each layer and the ground send their row to space as the table states it, at every temperature. The curved air's escape (patch 07, `twilight_lw`) keeps its fourth power. A value outside 0 to 4 stops the run as it reads its namelist | Calibration: the form under which a table of patch 09 is fitted and applied, a field of the lab's longwave calibration (defect log B18); the lab's own |

## The surface gust and the similarity over water (patches 12 and 13)

Patches 12 and 13 add to `fluxmod.f90` the surface transfer that Terluna wrote on 28 and 29 October 2026
(`climate/gcm/surface_gust.py` and `surface_similarity.py` on `domain/climate` at `39c5ee04`). Terluna's runner
applies that code as edit lists over its free-convection and nonlocal boundary-layer patches; the lab wrote it as
two unified patches, each behind its own switch. The lab's writer sets both through `switches.surface_gust`
(`lab/configs/exoplasim/defaults.toml`): `none`, the released model's transfer, which stays the default until the
Earth control's test (`PLAN.md`); `beljaars`, `NGUST` 1; and `beljaars_similarity`, `NGUST` 1 with `NSIMW` 1. It
writes each switch where the run's series holds its patch and refuses a gust whose patches the series lacks.

**What changes.** PlaSim's `surflx` gives each surface the transfer |U| C_N F: the lowest level's wind, at least
1 m/s, a neutral coefficient from that level's height and the roughness, and Louis's factors of the bulk Richardson
number. Over unstable water the factor for heat and vapour is instead Miller, Beljaars and Palmer's (1992)
interpolation toward free convection over a tank, whose constant, 0.0016 m s⁻¹ K⁻¹ᐟ³, is the still-air limit of a
tank law at Earth's gravity and sea-level air (defect log B33).

- With `NGUST` 1 the wind in the bulk formulas is max(√(|U|² + (β w*)²), u_min), where
  w* = (g/θ_v · h · (w′θ_v′)₀)^⅓ is the convective velocity of the boundary layer's eddies in unstable air and nil
  in stable or neutral air (Beljaars 1995, as CM1's surface layer takes it). The Richardson number takes that wind,
  and unstable water takes Louis's factor as land does. The buoyancy flux (w′θ_v′)₀ comes from the sensible heat and
  the evaporation of the step before, and the depth h from the rule of Terluna's nonlocal boundary layer: the bulk
  Richardson number, counted from the lowest level upward with 100 u*² in its shear, reaches zero at h for a parcel
  that carries the thermals' excess 8.5 (w′θ_v′)₀/w_m (Holtslag and Boville 1993 as CAM3 has it; Vogelezang and
  Holtslag 1996; Hong, Noh and Dudhia 2006). The series has no patch for the nonlocal scheme, so patch 12 declares
  the five constants that its depth rule reads, under Terluna's names. PlaSim's `zumin` keeps its second use, the
  least wind shear in the vertical diffusion.
- With `NSIMW` 1 as well, each ice-free water column takes its transfer velocities from CM1's surface layer over
  water (`sfclay.F`, `sfcmodel` 2 with `isftcflx` 0), evaluated at the lowest level's height under the gust's wind:
  κu*/ψ_q for heat and vapour and u*²/U for momentum. The bulk Richardson number selects the regime, Paulson's
  functions serve unstable air, the roughness is Charnock's with the smooth-flow term, the roughness for heat and
  vapour is Fairall's, and u*, the temperature scale and the roughness pass from each step to the next as CM1
  carries them. The velocities enter `surflx` as its stability factors against the neutral coefficient, in which
  PlaSim's own sea roughness then cancels, so the stress, the sensible heat and the evaporation's implicit step take
  them unchanged. Land, sea ice and partly frozen sea keep Louis's factors under the gust's wind.

**The world's values and Earth's.**

| Quantity | Its value in the patched code |
|---|---|
| Gravity, in w*, the levels' heights, both bulk Richardson numbers, z/L and Charnock's roughness 0.0185 u*²/g | The model's `ga` |
| The gas constant, κ, the heat capacity and the vapour's terms in the virtual temperature and the heat flux | The model's `gascon`, `akap`, `acpd`, `adv` and `rdbrv` |
| The air's density under the surface fluxes | The surface pressure over `gascon` and the surface temperature |
| The air's kinematic viscosity ν, in Fairall's roughness Reynolds number and in the smooth-flow roughness 0.11 ν/u* | Each column's own: Sutherland's dynamic viscosity at the lowest level's temperature, over the density that the surface pressure and `gascon` give. It comes to 1.46 × 10⁻⁵ m²/s at Earth's sea level and 288 K and to 1.31 × 10⁻⁵ m²/s in the Open Moon's air at 300 K. CM1's code, and Terluna's patch after it, sets the viscosity of Earth's sea-level air: (1.32 + 0.009 (T − 273.15)) × 10⁻⁵ m²/s in the Reynolds number and 1.5 × 10⁻⁵ m²/s in the smooth-flow term |
| Sutherland's constants, 1.458 × 10⁻⁶ kg m⁻¹ s⁻¹ K⁻½ and 110.4 K | Earth's dry air, from the 1976 US Standard Atmosphere; `SIMW_MUB` and `SIMW_MUS` set them for another air |
| The cap of 2.85 mm on the sea's roughness | Earth's: WRF's surface layer took it from its hurricane options (`sfclay.F`: "V3.9: Add limit as in isftcflx = 1,2") |
| Charnock's 0.0185; Fairall's roughness for heat and vapour, 5.5 × 10⁻⁵ m (u* z₀/ν)^−0.6 within 2 × 10⁻⁹ and 10⁻⁴ m; Paulson's functions and the regimes' limits | Earth's, from measurements over its seas and in its surface layer |
| β = 1, the least wind of 0.1 m/s, the start of the carried state (u* 0.1 m/s, a roughness of 0.1 mm) and the depth rule's five constants | CM1's and the cited boundary-layer studies', fitted on Earth; β and the depth rule's constants are dimensionless |

**Verification.** The evidence states are those of the notes: none of them validates a climate.

- **The patches apply.** `models/check_patches.sh` applies the whole series to the pinned archive and finds
  the sources of `expected-series.sha256`. On 11 November 2026 the routines of the patched `fluxmod.f90`, from
  `gustnl` through `simwcol`, differed from those of Terluna's deployed copy (`exoplasim-twilight` on its research
  drive) in comment lines and the two viscosity lines alone.
- **They compile.** The lab's builds at patches 01–12 and at patches 01–13 compile PlaSim at T21 on ten levels
  (`lab/tests/test_builds.py`), and the patched `fluxmod.f90` compiles with PlaSim's module on fifteen levels
  (`python/climate/tests/test_surface_gust.py`, `test_surface_similarity.py`).
- **Identity at the defaults.** On Earth's control over 96 steps on four ranks, the build of patches 01–12 gives
  PlaSim's output and restart byte for byte as the build of patches 01–11 from the same folder, and so does the
  build of patches 01–13 with `NGUST` 0 and `NSIMW` 0; with the gust on, that build with `NSIMW` at its default
  gives the output of the build of patches 01–12 (`lab/tests/test_builds.py`). In a harness of `surflx` alone, each patch
  with its switch off prints every digit the routine before it prints.
- **The switches' effect.** In those runs the gust changes the output and the similarity changes it again. On
  Earth's control with the Moon's gravity in place of its own, a made-up world that puts open sea under 1.62 m/s²,
  the whole series runs one day from a cold start with the gust and with the similarity beside it, under the
  floating-point traps ExoPlaSim compiles with, and the similarity changes the state in which the run ends.
- **Agreement with the Python copies.** `surflx` from the patched source, compiled with ExoPlaSim's flags against a
  stub of PlaSim's module, gives the transfer coefficients of `python/climate/gcm/surface_gust.py` and
  `surface_similarity.py`, and the similarity's carried state, to 10⁻¹⁰ on lunar columns on fifteen and forty
  levels and Earth-like columns on ten: sea unstable, calm, windy and stable, land by day, by night and in neutral
  air, and a sea-ice twin, from fresh and settled states.
- **Agreement with Terluna's code.** The gust's Python copy gave every number of Terluna's module at `39c5ee04` bit
  for bit on that module's own 24 test columns (11 November 2026), and the tests pin its numbers on one written-out
  column at each gravity. The similarity's copy, given the 1.5 × 10⁻⁵ m²/s that both of CM1's viscosity lines take
  at 20 °C, gives Terluna's numbers to 10⁻¹², pinned at each gravity.
- **Terluna's runs**, made with its own patches at CM1's viscosities, on fifteen levels under simplified
  Betts–Miller convection: over four years the gust lowered the transfer coefficient for vapour at the Near-side
  Sea site to 0.67 of the baseline's and left the globe 0.18–0.55 K warmer with 6% less rain, and over one lunar
  day the similarity then raised the sea's evaporation 17% and the globe's rain 5% (Terluna's
  `climate/gcm/README.md` at `39c5ee04`).
- **Physical validation** remains to be done. The lab's runs with either switch are the tests' own, of two days at
  most, and the Earth control's test against the released model, which decides whether the two serve every world as
  one component, comes with the lab's first runs (`lab/design/plan.md`, stage 8).

**Limits.**

- The similarity takes the flux as constant with height up to the lowest level. PlaSim's ten levels put that level
  near 0.15 km on Earth and 0.9 km in the Open Moon's air, and Terluna's fifteen-level set near 0.3 km; a warning
  where the level exceeds a tenth of the boundary layer's depth is proposed (`lab/design/terluna_fixes.md`, row 4)
  and unbuilt.
- The depth h comes from the model's own levels: it is at least the lowest level's height, and Terluna records it
  as untested against CM1's depths.
- β is CM1's 1, where COARE takes 1.25, and the buoyancy flux is the step before's.
- The fluxes of the step before and the similarity's carried state stay outside PlaSim's restart file, as in
  Terluna's patch. Each restarted segment therefore starts with one step that takes no gust and with the
  similarity at its start values, from which u* closes about half its distance to the settled value at each step.
- `NSIMW` 1 with `NGUST` 0 runs the similarity under PlaSim's own wind with its floor of 1 m/s; the lab's writer
  sets the similarity only with the gust.
- Four cases are untested anywhere: a run past the tests' 96 steps; a restart with either switch on; `NSIMW` 1
  with `NGUST` 0; and PlaSim compiled in single precision (`precision` 4), where every test builds at 8.
- In strongly stable air CM1's floor of −10 on ψ transfers more than Louis's factors, and CM1's subgrid wind is
  left out (Terluna's record).

**Choices made in the port,** where the design left them open:

- two patches, one for each switch, so that each point of the series adds one capability with its own identity test;
- the depth rule's constants in patch 12 under Terluna's names (`PBL_*`), which a later patch for the nonlocal
  scheme can share;
- PlaSim's free-convection constant left as the released source's literal 0.0016, since the gust drops the term:
  Terluna's namelist variable `cfree` and its lunar value have no patch here;
- the viscosity derived inside the model, column by column, with Sutherland's two constants in the namelist;
- one setting of three values in the lab, with β, the least wind and the depth rule's constants left at the
  patch's defaults;
- the carried state kept outside the restart, as Terluna has it.

## Rain from drop sizes (patch 14)

Patch 14 adds to `rainmod.f90` the evaporation of falling rain that Terluna wrote on 29 October 2026
(`climate/gcm/rain_drops.py` on `domain/climate` at `39c5ee04`, commits `8e805f60` and `f5f767fa`). Terluna's
runner applies that code as an edit list that writes the Moon's fall law into the source as Fortran constants;
the lab wrote it as one unified patch that reads the fall law from the run's folder and takes every other value
of the world from the model's own variables or the namelist. The lab's writer sets it through `switches.rain_evaporation`
(`lab/configs/exoplasim/defaults.toml`): `gamma`, the released model's evaporation, which stays the default
until the Earth control's test (`PLAN.md`), and `drop_sizes`, `NEVAPPREC` 2 with the six entries and the table.
The writer writes `NEVAPPREC` where the run's series holds the patch, refuses the drops' sizes on a series
without it and in a first run, which has no calibration of the births, and refuses a table on which the model
would stop.

**What changes.** PlaSim's `mkrain` takes each column's precipitation down through its layers, as snow where
the air is at or below freezing and as rain above, and evaporates in each unsaturated layer the share `gamma`,
0.01, of the layer's saturation deficit in each step, at most the precipitation there. The constant was set
for Earth, and the scheme takes no account of the drops' sizes or fall speeds (defect log B30). With `NEVAPPREC` 2 the rain
has, beside its mass flux F, the flux of its drops' number F_N, and its spectrum is Morrison's exponential
one, N₀ exp(−λD), whose slope follows from the two fluxes: F_N/F = λ³ V_n(λ)/(π ρ_w V_m(λ)).

- **Evaporation.** In each metre of its fall the rain loses the share
  k = 2ρ D_v λ⁴ W (q_s − q)/(ρ_w V_m AB) of its water, with W = F1R/λ² + F2R (ρ_f ρ/μ)^½ Sc^⅓ T₃, the
  ventilated diffusion of each drop integrated over the spectrum, as CM1's Morrison scheme evaporates its rain.
  AB is PlaSim's own latent-heat factor, and the drops go in proportion to the water.
- **Collisions.** The drops collect one another at the rate K (F/V_m)(F_N/V_n) and break up above a mean
  diameter D_b by the factor 2 − exp(K_B (1/λ − D_b)), which turns negative past the size at which the two
  balance, so that falling rain grows toward that size and stops there. The collisions leave rain thinner than
  10⁻⁸ kg/kg as it is.
- **The fall law.** The mass-weighted and number-weighted mean speeds V_m and V_n and the ventilation integral
  T₃ come from `lab_rain_law.txt`, linear in ln λ, times Morrison's density factor ρ_f = (ρ_ref/ρ)^0.54 and its
  square root. The mean speeds are capped at 9.1 (g/9.81)^¼ m/s times that factor, and the mean diameter lies
  between 20 µm and 2.8 mm (9.81/g)^½.
- **The births.** New rain enters each layer at its middle. Rain melted from snow there comes as drops of mean
  diameter `RDROP_MELT`. Rain formed as rain, W, comes as drops of `RDROP_WARM` with `NRDROP_JOIN` 0; with 1 it
  joins the rain already falling through the layer, and makes new drops where none falls; and with 2 the share
  W/(W + F) of it makes new drops and the rest joins, F being the rain that arrives at the layer's middle.
- **The steps and the bound.** Each half of a layer is taken in midpoint steps of at most `RDROP_STEP`, and a
  layer evaporates at most what would saturate it over the time step, the convective and the large-scale rain
  giving up that water in proportion to their fluxes.

The snow sublimates by `gamma` under either setting, and `mkrain`'s phase rule, which makes each layer's
precipitation all rain or all snow, stays as released. The scheme stores nothing from one step to the next, so
the restart file needs nothing from it.

**The world's values and Earth's.**

| Quantity | Its value in the patched code |
|---|---|
| Gravity, in the layers' depths, the column's mass, the cap on the mean diameter, the cap on the mean fall speeds and the breakup's two lengths | The model's `ga` |
| The gas constant, the vapour's term in the virtual temperature, the heat capacity, the latent heat and the saturation curve behind AB | The model's `gascon`, `rdbrv`, `acpd`, `ADV`, `ALV`, `ra2`, `ra4` and `TMELT` |
| V_m, V_n and T₃ at each slope | `lab_rain_law.txt`, the table that patch 04 of the lab's CM1 series reads: the single-drop solver's terminal speeds in the world's air at 2 m, integrated over the spectrum (`python/atmosphere/rain/fall_law.py`). Terluna's patch compiles the Moon's table in |
| The self-collection rate K | `RDROP_KSC`, by default Morrison's 5.78 m³ kg⁻¹ s⁻¹ for Earth; for a world, that rate over the ratio of Earth's collision kernel to the world's (`fall_law.self_collection`): 2.919 for the Open Moon's air, Terluna's default |
| The breakup's cutoff D_b and rate K_B | Morrison's 300 µm and 2,300 m⁻¹, the length times and the rate over (9.81/g)^½ (p_s/1013.25 hPa)^`RDROP_RHOEXP`, with each column's own surface pressure p_s. The exponent is 0 by default and in Earth's air, and 0.687 for the Open Moon's air, Terluna's default (`python/atmosphere/rain/breakup.py`) |
| The birth rule and the two birth sizes | `NRDROP_JOIN`, `RDROP_WARM` and `RDROP_MELT`, a calibration on cloud-resolving boxes of the world. The patch's defaults leave both sizes at 0, on which a run with `NEVAPPREC` 2 stops. Terluna's defaults are its calibration for the Open Moon: the share rule, 0.439 mm and 2.95 mm |
| Morrison's ventilation coefficients, 0.78 and 0.308; the vapour's diffusivity, 8.794 × 10⁻⁵ T^1.81/p m²/s; the air's viscosity, 1.496 × 10⁻⁶ T^1.5/(T + 120 K) kg m⁻¹ s⁻¹; water's density, 997 kg/m³ | Earth's, as CM1 r22.0's `morrison.F` states them: fits to measurements in Earth's air, which serve air of Earth-like composition at the model's own pressure and temperature |
| The density factor's reference, air at 850 hPa and 0 °C, and its exponent 0.54; the breakup law's form; the bounds of 20 µm and 2.8 mm and the cap of 9.1 m/s at 9.81 m/s²; the floor of 10⁻⁸ kg/kg under self-collection | Morrison's, for Earth's rain; the lengths and the cap scale with gravity as above |
| The step of 1 km and the 2,001 slopes of the inverse table | Numerical settings. Terluna records that 1 km steps stayed within 0.25% of 50 m steps on the fifteen-layer columns of its boxes |

**What a run supplies.** `python/climate/gcm/rain_drops.py` computes the entries and the table for a world from
its air at 2 m, a `drops.Column` of gravity, surface pressure, temperature, humidity and composition, and from a
calibration of the births (`settings`, about three seconds on one thread): `RDROP_KSC` and `RDROP_RHOEXP` as
`fall_law.settings` gives them for CM1's patches 03 and 04, the table as `fall_law.table_text` writes it, and
`NRDROP_JOIN`, `RDROP_WARM` and `RDROP_MELT` from the calibration. `TERLUNA_OPEN_MOON_BIRTHS` in that module
records Terluna's calibration for the Open Moon with its sources: the share rule, adopted on PlaSim's fifteen
levels; new rain of 0.439 mm, CM1's own size where its sea box forms rain as rain afresh; and melted rain of
2.95 mm, the size lunar snow melts into in Terluna's McSnow run at 1 mm/h. Another world, another level set or
another microphysics in the boxes takes a calibration of its own.

**Stops.** With `NEVAPPREC` 2 the run stops at its start, with PlaSim's abort message, on an `NRDROP_JOIN`
other than 0, 1 and 2, on a birth size or a step of zero or less, on a negative rate, on a missing table, on a
table of fewer than two rows, with a step of zero or less, with fewer or more rows than its first line states,
or with a first line it cannot read, and on a table whose F_N/F fails to rise with λ over the scheme's range,
from which no slope could be read back. With `NEVAPPREC` 1 or 0 the run opens no table and uses none of the
six settings.

**Verification.** The evidence states are those of the notes: none of them validates a climate.

- **The patch applies.** `models/check_patches.sh` applied the series of fourteen to the pinned archive and
  found the sources that `expected-series.sha256` then recorded.
- **It compiles.** The lab's build of patches 01–14 compiles PlaSim at T21 on ten levels
  (`lab/tests/test_builds.py`), and the patched `rainmod.f90` compiles with PlaSim's module on fifteen levels
  (`python/climate/tests/test_rain_drops.py`).
- **Identity at the default.** On Earth's control over 96 steps on four ranks, the build of patches 01–14 gives
  PlaSim's output and restart byte for byte as the build of patches 01–13, from the folder written for that
  build, whose namelist names none of the patch's entries, and from folders that state `NEVAPPREC` 1
  (`lab/tests/test_builds.py`). In a harness of `mkrain` alone, with `NEVAPPREC` 1 and with 0, the patched
  routine prints every digit that the routine before it prints, on lunar and Earth-like columns, under
  ExoPlaSim's flags and under `-O3 -march=native`, each with the loop vectoriser off since 30 November 2026.
  With it on, gfortran 15.2.0 calls glibc's vector `exp` in the patched harness's saturation loop and the scalar
  `exp` in the other's, two functions whose last bits differ, and the two outputs then stand 7 × 10⁻¹⁵ apart at
  most; gfortran 13.3.0 calls one function in both. The model's builds, where `mkrain` compiles inside
  `rainmod`, call the vector function once in `mkrain` at every point of the series from 10 patches to 22, under
  both compilers, and their byte-for-byte comparison above holds under 15.2.0 too.
- **The switch's effect.** In that control the rain evaporated from its drops' sizes, by the fall law of
  Earth's own air and births made up for the test, changes the output and the restart, and without its table the
  run stops with the abort message. On Earth's control under the Moon's gravity, the made-up world of the gust's
  test, the whole series runs two days from a cold start with the Open Moon's table, rate and exponent and
  Terluna's births, under the floating-point traps ExoPlaSim compiles with, and ends in another state than the
  run with `gamma`.
- **Agreement with the Python copy.** `mkrain` from the patched source, compiled with ExoPlaSim's flags against
  a stub of PlaSim's module, reads the table that `fall_law.table_text` writes and gives the tendencies and the
  precipitation of `rain_drops.mkrain` to 10⁻¹⁰ under each of the three birth rules, on lunar columns of fifteen
  levels and Earth-like columns of ten, also with rain falling hard into air 5–30% humid and births of 20 µm,
  0.465 mm and 6.5 mm.
- **Hand arithmetic.** On a table of the closed forms of Morrison's own power law, the copy's two loss rates at
  one slope, its midpoint steps through one layer under falling rain and its count of new drops under each birth
  rule agree to 10⁻⁹ with the same arithmetic written out from the closed forms, at the Moon's gravity and
  Earth's. The copy keeps each column's water to 10⁻¹², evaporates rain in unsaturated air alone, and in
  saturated air its drops grow to between half the breakup's equilibrium size and that size.
- **Agreement with Terluna's code.** From the Open Moon's air the Python gives the entries that Terluna's patch
  sets as defaults, 2.919 m³ kg⁻¹ s⁻¹ and 0.687, with the 6.88 mm cap on the mean diameter and the 5.80 m/s
  cap on the fall speeds, and the tests pin the sums of Terluna's module on its eight test columns at one seed
  under each birth rule. In a single scratch run on 11 November 2026 the copy gave every field of Terluna's
  module at `39c5ee04`, run in place, bit for bit on 72 columns, three seeds under each rule. The five routines
  from `rdroptab` through `rdropevap` equal those of Terluna's deployed `rainmod.f90` (`exoplasim-twilight` on
  its research drive, sha256 `4b154f40d48ab708…`, read that day) in every statement but two, listed under the
  choices below.
- **Wrong code at twelve places.** In a single scratch run on 11 November 2026, twelve wrong statements put one
  at a time into the patch each failed the suite's Fortran tests: a table row read for another, the ventilation
  without the density factor, the share rule's share, the breakup without gravity, the uncapped mass speed, the
  layer's saturation bound, the split between convective and large-scale rain, the drops' loss, the count of
  midpoint steps, the melted rain's size, the default path's evaporation and the rain counted as arriving.
- **The table on every rank.** In a single scratch run that day, `rdropini` from the patch, with its broadcasts
  made through MPI itself, left each of four ranks with the same table, inverse table and cap. That run, the
  twelve wrong statements and the single-precision compile named under the limits used the source as it was
  before one comment of `rdroprates` was reworded; `rainmod.f90` compiles to the same object file, byte for
  byte, from both texts under ExoPlaSim's flags.
- **Terluna's runs**, made with its own patch on fifteen levels under simplified Betts–Miller convection
  (Terluna's `climate/gcm/README.md` at `39c5ee04`, "PlaSim's rain from its drops"). Offline, on the mean air
  of its three CM1 boxes, the share rule with melted rain at CM1's own 0.865 mm gave 0.96–1.05 of CM1's column
  evaporation, and with the lunar 2.95 mm 0.91–0.98; every new drop at one size gave 1.15–1.31 and rain joining
  whatever falls 0.64–0.80. In PlaSim over one lunar day the share rule evaporated 45% of the rain formed,
  against 20% with `gamma`, and brought 1.71 mm/day to the ground against 2.00; Terluna's first build, under the
  one-size rule, ran that day in about 1% more time than `gamma`'s. The lab has run none of these.
- **Physical validation** remains to be done. The lab's runs with the switch are the tests' own, of two days,
  and the Earth control's test against the released model, which decides whether the scheme serves every world
  as one component, comes with the lab's first runs (`lab/design/plan.md`, stage 8).

**Limits.**

- The births are a calibration. Terluna fitted its rule and sizes on three CM1 boxes of the Open Moon, on its
  fifteen levels, and the share W/(W + F) depends on the layers' thickness: on CM1's own levels Terluna's rule
  made 42–47% of the rain formed as rain into new drops, against 65–69% on PlaSim's layers. One melted size
  serves every snowfall. The lab has no calibration for Earth or for any other world, and its writer refuses
  the drops' sizes without one.
- The CM1 boxes behind that calibration ran Khairoutdinov and Kogan's Earth rates of autoconversion and
  accretion (defect log B38) and ice sized by Earth's limits, so the size of new rain, 0.439 mm, inherits both.
- The collisions follow Morrison's self-collection and breakup, taken to another gravity by the drops' Weber
  number, a similarity that no measurement at another gravity tests (`python/atmosphere/rain/breakup.py`). The
  exponent is fitted on the two airs' densities, and the scheme raises the pressure ratio to it, as CM1's patch
  03 does: for the Open Moon's air the breakup's scale is then 0.2% larger than the collisions' own.
- The diffusivity and the viscosity are Morrison's fits for Earth's air, and the fall law is the solver's in
  the world's air at 2 m, at one temperature and humidity, taken to each level by the density factor alone.
- The collisions take the grid cell's mean rain content. On the rain-covered shares of Terluna's boxes, 25–78%
  by level, the content inside the rain moved the column's evaporation by at most 0.03 of CM1's.
- New rain enters at each layer's middle. In the thick layer about the Moon's freezing level, Terluna's column
  therefore took its new rain in near 29 km, where CM1 formed that layer's rain at 24.5–25.9 km on average.
- The table's text states ten significant digits, so the model's moments lie within 10⁻⁸ of the solver's.
- Untested anywhere: a run past the tests' 96 steps; a run restarted with the switch on; a level set other
  than PlaSim's ten in the whole model; ranks other than four; and a run of PlaSim compiled in single precision
  (`precision` 4), where every test builds at 8 and the patched `rainmod.f90` was compiled once at 4, in a
  scratch folder, without a warning in the patch's lines.

**Choices made in the port,** where the lab's form differs from Terluna's or the design left it open:

- the fall law in a table in the run's folder, in the format and under the name of CM1's, so that one writer
  serves both models, where Terluna's patch declares the Moon's 301 rows as Fortran parameters;
- the defaults of an Earth run or none: Morrison's 5.78 m³ kg⁻¹ s⁻¹, an exponent of 0 and birth sizes of 0 that
  stop the run, where Terluna's patch defaults to the Moon's rate, exponent and births;
- the set-up in `rdropini`, called once from `rainini` on every rank, with the stops above, where Terluna's
  `rdropevap` builds the inverse table at its first call and checks nothing;
- one condition of `mkrain` widened and one branch around its two statements for rain, so that the saturation
  and the snow's sublimation by `gamma` are written once, where Terluna's patch repeats them, about thirty
  lines, in a block of its own; the identity tests above were run on this form;
- the slope read from `LOG(pn/pf)`, where Terluna's statement guards `pn` with a constant of 10⁻³⁰⁰ that the
  routine's first test already makes idle and that underflows in a single-precision build;
- the snow's sublimation by its flakes, which Terluna's `mkrain` calls behind `nsnowsub`, left out until its
  assessment (`PLAN.md`), with the output diagnostics that serve it;
- one setting of two values in the lab, `switches.rain_evaporation`, with the rain's entries and table in one
  record of the run's calibrations (`RainDrops` in `lab/worldlab/exoplasim.py`).

## The twilight's clear share and its single count (patches 15 and 16)

Patches 15 and 16 add to `radmod.f90` two corrections of patch 07's twilight that Terluna made on `domain/climate`:
the terms in the clear share above each layer (`TWILIGHT_CLEAR_EDITS`, commit `b73fa088`, 19 October 2026) and
each pass of the shortwave started from zero where the Sun is down (`TWILIGHT_ZERO_EDITS`, `2762669e`, 8 November;
defect log C21), both in `climate/gcm/exoplasim_run.py` at `39c5ee04`. Terluna's runner applies them as edit lists
in its twilight copy of ExoPlaSim and switches both on in its runs, the clear share since 19 October and the zero
start since 8 November. The lab wrote them as two unified patches after patch 14, each behind its own switch and
under Terluna's name for it, so that patch 07 stays as Terluna deployed it on 2026-10-17 (`expected.sha256`). The
lab's writer sets them through `switches.twilight_clear_share` and `switches.twilight_counted_once`
(`lab/configs/exoplasim/defaults.toml`). The clear share is false by default, since each fix enters the lab opt-in,
and the single count true, since the double count lets a diagnostic change the run's state where the released
model's diagnostic leaves it alone (`PLAN.md`, "Decisions", 2026-11-16). It writes each switch where the run's
series holds its patch, resolves both off where the curved air's terms are off, a first run's among them, refuses
the clear share on a series without patch 15, and takes patch 07's passes on a series that stops before patch 16.

**What changes.** The ledger's terms are clear-sky values: the sunlight that the curved air adds to each layer and to
the ground, and the infrared that it lets out of each layer and the ground, computed on a cloudless column. Patch 07
adds each layer's sunlight in every column and the ground's in the share of the column clear of cloud, and lets out
the infrared in every column, cloudy or clear.

- With `NTWLCLEAR` 1, `twilight_term` takes each layer's sunlight in the share of the sky clear of cloud above that
  layer, the product of 1 − cover over the layers above it, by PlaSim's own random overlap (`zcs` in `swr`), as the
  ground already takes its own in the whole column's share. `lwr` records each layer's longwave transmissivity
  under its cloud, its own `ztaucc0` with patch 10's ice optics where `NICEOPT` 1, in `twltau`, and `twilight_lw`
  lets each layer's escape and the ground's through the cloud above at the product of those transmissivities.
- With `NTWLZERO` 1, `swr` sets `dfu`, `dfd` and `dswfl` to zero where the Sun is down before `twilight_term` adds
  to them. `radstep` sets the fluxes to zero once and, with the clear-sky diagnostic on (`NDIAGCF` 1), calls `swr`
  twice, first without cloud and then with it. `swr` writes the fluxes only where the Sun stands above the horizon
  (`losun`), and `twilight_term` adds the curved air's sunlight wherever the Sun's elevation lies in its table,
  down to 40° below the horizon. Below the horizon the all-sky pass therefore keeps the clear pass's twilight and
  adds its own: under cover c the ground takes T(2 − c) of the clear twilight T, where T(1 − c) is meant, and each
  layer its clear term beside its own. Where the Sun is up, `swr` writes every level in each pass, so those columns
  stay as they were; the diagnostic's own clear-sky fluxes, read after the clear pass, stay as they were too, and
  the longwave needs no such start, since `lwr` sets its fluxes to zero at each call.

Neither patch holds a value of the Moon's. The clear share reads the run's own cloud cover and longwave
transmissivity at each step, and the zero start reads where the Sun is up; the terms come from the world's own
ledger, as before (`lab/design/terluna_fixes.md`, row 10). The ledger itself is unchanged, and
`python/climate/gcm/twilight.py` keeps computing clear-sky terms, which the model now takes in the clear share.

**Verification.** The evidence states are those of the notes: none of them validates a climate.

- **The patches apply.** `models/check_patches.sh` applies the series to the pinned archive and finds the sources
  of `expected-series.sha256`.
- **They compile.** The lab's builds of patches 01–15 and of the whole series compile PlaSim at T21 on ten levels,
  and the whole series compiles on fifteen (`lab/tests/test_builds.py`).
- **Identity at the defaults.** On Earth's control over 96 steps on four ranks, with the released model's values
  stated as calibrations and the Open Moon's ledger for the curved air's terms, the folders written for the builds
  of patches 01–14, 01–15 and 01–16 differ in the two entries alone and give the same output and restart, each under
  its own build, with the curved air's terms on and off and with the clear-sky diagnostic on and off; the folder
  that names neither entry gives them under the build of patches 01–16 too (`lab/tests/test_builds.py`). In a harness
  of `twilight_term`, `twilight_lw` and the end of `swr`, taken from the series and compiled with ExoPlaSim's flags
  under a stand-in for `radstep`'s passes, the patched routines at their defaults print every digit that patch 07's
  print (`python/climate/tests/test_twilight_patches.py`). Compiled with `-O3 -march=native`, where the compiler
  fuses products and sums, they agree with patch 07's within a few units of the last place: there a factor of 1 can
  change which product a sum takes unrounded. The lab's builds compile with ExoPlaSim's flags.
- **The switches' effect, in the whole model.** On that control with the twilight on, `NTWLZERO` 1 changes nothing
  without the diagnostic, where `swr` runs once a step. With the diagnostic, patch 07's passes end the run in another
  state than the run without it, and with `NTWLZERO` 1 the run ends in that run's state byte for byte, with the
  clear share and without it. With the twilight off, the diagnostic leaves the run's state as it was. The clear share
  changes the output and the state (`lab/tests/test_builds.py`).
- **The switches' effect, against arithmetic.** In the harness, with the diagnostic on, patch 07's passes give each
  night column under clear sky exactly twice the twilight of one pass and, under cover c, T(2 − c) of the clear
  twilight on the ground where one pass gives T(1 − c); with `NTWLZERO` 1 the two passes print every digit of one.
  With `NTWLCLEAR` 1 each layer's sunlight and each layer's and the ground's escape follow the arithmetic written out
  in the test, the clear sky above by random overlap and the product of the transmissivities above, to 10⁻¹²; under
  an opaque layer the layers below it and the ground take no twilight sunlight.
- **Wrong code at eight places.** In a single scratch run on 16 November 2026, eight wrong statements put one at a
  time into the two patches each failed the harness's tests: the zero start on the sunlit columns, never taken, or
  leaving `dswfl`; the clear share counting the layer's own cover, kept with the switch at 0, or left off a layer's
  sunlight; and the longwave share counting the layer's own cloud or left off the ground's escape.
- **Agreement with Terluna's code.** The statements of `twilight_term`, `twilight_lw` and the end of `swr`, and the
  line in `lwr` that records the transmissivities, equal those of Terluna's deployed `radmod.f90` (`exoplasim-twilight`
  on its research drive, sha256 `14b6e9ac17849cfd…`, read on 16 November 2026), comments aside.
- **Terluna's runs**, made with its own edits (Terluna's `climate/gcm/README.md` at `39c5ee04`, "The terms in the
  clear share", "Each sunlight pass from zero where the Sun is down" and "The design years (20 October)"). On ten
  levels, a twin of the 301 K branch without the clear share (`A28R_301k_s0894_noclear`) settled near 301.9 K where
  the branch with it settled near 301.0 K, so the clear share cooled that climate by about 1 K; both runs had the
  clear-sky diagnostic on and carried the double count, so that at night the clear share acted on one of the two
  counts. Over the years 10–49 of the turned design run, on fifteen levels, the double count added 2.70 W/m² at the
  top of the air in the global mean, 1.5% of the 178.2 W/m² absorbed, rising from 1.7 W/m² at the equator to
  17.7 W/m² at 85.8°, all on the night side, and the search for the design temperature took it into the sunlight
  scale, 0.924 where about 0.938 holds without it. The lab has run none of these and has measured neither switch's
  effect on a climate.
- **Physical validation** remains to be done. The lab's runs with either switch are the tests' own, of two days,
  on Earth's control with the Open Moon's ledger.

**Limits.**

- The clear share takes the twilight that the cloud above a layer intercepts out of the budget: the cloud neither
  absorbs nor reflects it. A layer's own cloud leaves its own term whole, the cover overlaps at random, and the
  infrared passes the cloud at PlaSim's transmissivity for diffuse light, where the curved air's escape leaves
  along slant paths.
- The ledger's ground term is the sunlight absorbed over ground of albedo 0.1 (`SKY_ALBEDO` in `twilight.py`),
  whatever the run's ground: by Terluna's record that puts 11% too much of the term into land and 3% too little into
  the sea of its turned design run, and 1.5–4.5 times too much into snow or sea ice. A ledger solved at several
  ground albedos would correct it.
- At the writer's defaults a run with the twilight and the clear-sky diagnostic, as `exoplasim/defaults` has it,
  counts the night's twilight twice, as every Terluna run with the twilight before 8 November did.
- Untested anywhere: a run past the tests' 96 steps; a run restarted with either switch on, though the patches keep
  nothing between steps that the next step reads; either switch in a test on a ledger laid on a level set other
  than the released ten, which the lab lays since 10 December 2026 (`lab/worldlab/curved_air.py`, `ledger`); ranks
  other than four; and PlaSim compiled in single precision.

**Choices made in the port,** where the lab's form differs from Terluna's or the design left it open:

- two patches, one for each switch, in the order Terluna made them, so that each point of the series adds one
  capability with its own identity test; Terluna's runner applies the clear share before its ice weights and cold
  cloud's factors and the zero start after them, where the lab's patch 11 precedes both;
- after patch 14, where the paper's defect log has the zero start ported into patch 07, which the lab keeps as
  Terluna deployed it;
- Terluna's statements, in which the clear share is a factor of exactly 1 with the switch at 0, which leaves every
  product as it was under ExoPlaSim's flags. A form that kept patch 07's statements on a branch of their own was
  tried in a scratch build and also moved the last bits under `-march=native`, so it gained nothing;
- the clear share off by default and the single count on, where Terluna's runner switches both on for every run
  with the twilight, and both resolved off with the twilight, where they would change nothing.

## The wind at 10 m (patch 17)

Patch 17 gives PlaSim the wind at 10 m that Terluna added on 19 October 2026 (`WIND10_PATCHES` in
`climate/gcm/exoplasim_run.py` on `domain/climate`, commit `4318bf67`, its statements unchanged at `39c5ee04`).
Terluna's runner applies it as three edit lists in its twilight copy of ExoPlaSim under `--wind10`. The lab wrote it
as one unified patch after patch 16, behind Terluna's switch `NWIND10` in fluxmod's namelist, 0 by default. The lab's
writer sets it through `switches.wind_10m` (`lab/configs/exoplasim/defaults.toml`), true by default, since a
diagnostic that changes no state leaves the Earth control's test nothing to gate (`PLAN.md`, "Decisions",
2026-11-16); it writes `NWIND10` where the run's series holds the patch, in a first run as in any other, and a run on
a series that stops before the patch writes no wind at 10 m.

**What PlaSim writes near the ground.** The released PlaSim writes no wind below its lowest full level. ExoPlaSim's
postprocessor names codes 165 and 166 `uas` and `vas`, the eastward and northward wind at 10 m (`pyburn.py`), and
`outmod.f90` writes neither code; the postprocessor marks a requested code that the raw output lacks for derivation,
holds no derivation for these two, and so leaves both names out of the file without an error (Terluna's
`climate/gcm/README.md` at `39c5ee04`, "The surface stress and the 10 m wind in the output"). The nearest wind in
the output is the lowest full level's, in the spectral vorticity and divergence (codes 138 and 155) from which the
postprocessor derives `ua` and `va`. Since the released levels are fixed in σ, that level's height in metres
follows the world's scale height: about 0.15 km on Earth's ten levels, 0.9 km in the Open Moon's air and 0.3 km on
Terluna's fifteen. Beside it the output holds the surface stress (codes 180 and 181, means over the interval), u*³
(159), the roughness (173) and the 2 m temperature (167), which is the lowest level's virtual potential temperature
at the ground's pressure. A near-surface wind read from the released output is therefore the wind at the lowest
level's height; Terluna's lake studies brought that wind down a neutral log profile from about 0.9 km, which takes
the lunar air near the ground as neutral (the same section of Terluna's record).

**What changes.** With `NWIND10` 1, `surflx`, once it has computed each column's transfer, takes the lowest level's
wind u_L at height z_L down Geleyn's (1988) profile through the lowest layer:

    u(z) = u_L [ln(1 + z/z0) − (z/z_L)(B_N − B_D)] / B_D,   B_N = ln(1 + z_L/z0),   B_D = κ/√C_D

C_D = C_N f_m is the drag coefficient of `dtransm` against the wind of the bulk formulas: C_N = (κ/ln(1 + z_L/z0_P))²
is PlaSim's neutral coefficient on its own roughness z0_P (`dz0`) and f_m its stability factor for momentum
(`zrifm`), so that B_D = ln(1 + z_L/z0_P)/√f_m. The profile reaches u_L at z_L, and near the ground it is the log law
of the friction velocity √C_D u_L; neutral air takes the log law throughout, stable air brings less of the wind down
and unstable air more, and the factor on u_L is held between 0 and 1. The drag is whichever the surface transfer
computed at that step: Louis's factors under PlaSim's wind with its least value of 1 m/s, the same factors under
Beljaars's gust (`NGUST` 1), and over ice-free water with `NSIMW` 1 the similarity's transfer velocity u*²/U, for
which B_D = κU/u*. The roughness z0 in the log and in B_N is that drag's: PlaSim's `dz0`, and under the similarity
over ice-free water the similarity's own, as `simwcol` finds it before carrying it to the next step. `outaccu` sums
the wind at each step, `outgp` divides the sums by the steps counted since the last output and writes them as codes
165 and 166 after the 2 m temperature on the mean output's unit, and `outreset` starts the sums again. The wind and
its sums sit in PlaSim's module beside its other accumulators and stay outside the restart, so the model's state,
and with it the restart, stays as it was.

**The world's values and Earth's.**

| Quantity | Its value in the patched code |
|---|---|
| The lowest level's height z_L | The model's own, computed by `surflx` from that level's temperature, `gascon` and `ga` |
| The drag's neutral coefficient and stability factor | Those `surflx` computes at the step: Louis's factors of the bulk Richardson number, which takes `ga`, with ECHAM's constants of 5 (`vdiff_b`, `vdiff_c`, `vdiff_d`), fitted on Earth; under patches 12 and 13, their transfer (above) |
| The roughness | PlaSim's own: over the sea Charnock's 0.018 u*²/g from the model's stress and gravity, at least 1.5 × 10⁻⁵ m (`seamod.f90`), 10⁻³ m over sea ice, and over land 2 m or the surface file's (`landmod.f90`), each constant Earth's (defect log B41); under the similarity, its own, with the Earth values listed for patch 13 |
| The height of 10 m | The convention of codes 165 and 166: the height of the surface stations' anemometers on Earth (WMO), at which bulk flux formulas and wave models, SWAN among them, take their wind |
| The profile | Geleyn's interpolation through a layer of constant flux, faithful where the lowest level stands in the surface layer ("Limits") |

**Verification.** The evidence states are those of the notes: none of them validates a climate.

- **The patch applies.** `models/check_patches.sh` applies the series of seventeen to the pinned archive, now with
  `plasimmod.f90` and `outmod.f90` among the files it takes out, and finds the sources of `expected-series.sha256`.
- **It compiles.** The lab's build of the whole series compiles PlaSim at T21 on ten levels and on fifteen
  (`lab/tests/test_builds.py`), and the patched `plasimmod.f90` and `fluxmod.f90` compile with PlaSim's module on
  fifteen levels (`python/climate/tests/test_wind_10m.py`).
- **Identity at the default, and a diagnostic with the switch on.** On Earth's control over 96 steps on four ranks,
  the folder written for the build of patches 01–16 gives the same output and restart under the build of patches
  01–17, and so does the folder written for that build with `NWIND10` 0. With `NWIND10` 1 the run ends in the same
  restart byte for byte, under PlaSim's own transfer and under the gust with the similarity over water, and its
  output holds every record of the run without the switch, byte for byte and in order, with codes 165 and 166 after
  each 2 m temperature at the same output time (`lab/tests/test_builds.py`). In a harness of `surflx` taken from the
  series and compiled against a stub of PlaSim's module, the transfer, the 2 m temperature and the similarity's
  carried state print the same digits as the series before patch 17 prints, with the switch at 0 and at 1, under
  ExoPlaSim's flags and under `-O3 -march=native`.
- **The wind against its formula.** In that harness `surflx` gives the wind of the Python copy written in the test
  to 10⁻¹⁰ on lunar columns on fifteen and forty levels and Earth-like columns on ten, under PlaSim's transfer, the
  gust, and the gust with the similarity from fresh and settled states, over sea, land and sea ice. The copy itself
  gives the log law in neutral air, the lowest level's wind at its height, the log law of √C_D u_L near the ground,
  and Terluna's recorded factors at 885 m over a roughness of 0.1 mm: 0.72 in neutral air, 0.51 and 0.88 at stability
  factors of 0.5 and 1.5. On one column in σ the lowest level stands 6.04 times higher at the Moon's gravity than at
  Earth's and the factor falls; with the similarity settled in neutral air, the wind follows the similarity's own log
  law.
- **Wrong code at fifteen places.** In a single scratch run on 16 November 2026, fifteen wrong statements put one at
  a time into the patch each failed the harness's tests: the stability factor without its square root, PlaSim's
  roughness where the similarity's belongs, at either of two places, the similarity's roughness taken over sea ice or
  left out, the sign of the linear term, the cap at 1 dropped, the two components exchanged at either place, the
  broadcast dropped, the zonal mean left undivided, the meridional sum fed with the zonal wind, the count left
  running past an output, the meridional mean written under code 165, and the switch on by default. The wrong
  meridional sum passed the first round of the tests, and the test of the output's lines, which now pins both sums,
  catches it.
- **Agreement with Terluna's code.** The patch's lines in `plasimmod.f90` and `outmod.f90` equal those of Terluna's
  deployed sources (`exoplasim-twilight` on its research drive, sha256 `4f73e21fe3980fe2…` and `1b105606c36ebf73…`,
  read on 16 November 2026), comments aside. In `surflx`, where the roughness is PlaSim's own, the lines compute what
  Terluna's deployed `fluxmod.f90` (`0eadda0bb213cf83…`) computes, operation for operation, in a loop of their own
  after the transfer's; under the similarity over ice-free water they take its roughness ("Choices made in the
  port"). In a single scratch run on 16 November 2026, the harness compiled with Terluna's three lines in place of
  the lab's printed every digit of the lab's wind on every column off the similarity's ice-free water, under
  ExoPlaSim's flags and under `-O3 -march=native`.
- **Terluna's runs**, made with its own edits (Terluna's `climate/gcm/README.md` at `39c5ee04`). A one-year smoke run
  on the 301 K design case's surface wrote both codes (commit `4318bf67`). Over a month from one restart, the
  fifteen-level run's wind at 10 m averaged 1.24 m/s against 1.17 m/s on fourteen levels, whose lowest level stands
  three times as high, and over two years 1.28 against 1.19 m/s. The lab has run neither comparison.
- **Physical validation** remains to be done: no wind at 10 m from a cloud-resolving box or an observation has been
  set beside the patch's.

**Limits.**

- Geleyn derived the profile for a layer of constant flux, so it is faithful where the lowest level stands in the
  surface layer, the lowest tenth of the boundary layer: the level near 0.15 km on Earth's ten levels needs a layer
  1.5 km deep, the level near 0.3 km on Terluna's lunar fifteen one of 3 km, and the level near 0.9 km on the Open
  Moon's released ten one of 9 km. Under shallower layers, stable nights among them, the profile interpolates between
  the drag at the ground and the wind at the lowest level; the registry's B31 warns where that level stands above
  345 m.
- The means are means of the components, so the speed of the mean wind understates the mean speed where the wind
  turns within an interval (Terluna's record).
- The sums stay outside the restart: a segment that starts between two outputs averages its first wind at 10 m over
  its own steps, while the other means also count the steps before the restart. The lab's output steps fill each
  model year with whole means (`derive.output_steps`), so a segment of whole years starts on an output.
- Over land, under PlaSim's preset roughness of 2 m, 10 m stands five roughness lengths above the ground, where
  profiles over tall vegetation take a displacement height that the profile lacks.
- The snapshot and high-cadence files (`NSNAPSHOT`, `NHCADENCE`) carry no wind at 10 m.
- Untested anywhere: a run past the tests' 96 steps; a run restarted with the switch on; the similarity with
  `NGUST` 0, which the writer never sets; ranks other than four; and PlaSim compiled in single precision.

**Choices made in the port,** where the lab's form differs from Terluna's or the design left it open:

- one patch after patch 16, under Terluna's switch name and with its state in PlaSim's module, as Terluna's lists
  have them; the comments are the lab's;
- the wind computed in a loop of its own after the transfer's, where Terluna's lines stand inside the transfer's
  loop, so that the transfer's loop compiles from the same statements whatever the switch;
- under the similarity over ice-free water, the profile on the roughness of the drag the similarity sets, where
  Terluna's lines take PlaSim's `dz0` on every surface. The drag's B_D comes from the similarity's friction velocity
  on its own roughness, and a profile on PlaSim's roughness then runs its log on another roughness than the drag's.
  In neutral air the lab's wind follows the similarity's log law exactly, while on PlaSim's Charnock roughness the
  wind at 10 m comes out 5.4% stronger at 2 m/s on the Moon's fifteen levels and 6.8% on Earth's ten
  (`python/climate/tests/test_wind_10m.py`), and 0.3% and 0.5% stronger at 10 m/s (a scratch calculation of
  16 November 2026 on the same columns). Terluna's runs whose commands its README lists with `--wind10` and
  `--surface-gust beljaars_similarity` took the wind on PlaSim's roughness;
- the setting on by default, since the patch changes no state; a run on a build before patch 17 writes none.

## Simplified Betts–Miller convection (patches 18 to 20)

Patches 18 to 20 add to `rainmod.f90` the simplified Betts–Miller scheme of Frierson (2007, J. Atmos. Sci. 64,
1959–1976) that Terluna wrote from 21 October 2026, in the form its design runs compiled and set: the scheme itself
(`SBM_EDITS`, `SBM_CODE`), its cloud-depth test with the mixing within layers (`SBM_DEPTH_EDITS`) and its shallow cap
(`SBM_CAP_EDITS`), all in `climate/gcm/exoplasim_run.py` on `domain/climate` at `39c5ee04`, unchanged since. Terluna's
runner applies them as edit lists to its twilight copy of ExoPlaSim; the lab wrote them as three unified patches, one
for each list, behind PlaSim's own switch `NPRC`, whose released default, 1, keeps Kuo's scheme. Terluna's design run
`A28R_301k_design_l15_snow_s934` sets `NPRC` 2, `TAU_BM` 7,200 s, `RH_BM` 0.7, `EPS_BM` and `CIN_BM` 0, `DPDEEP_BM`
20,000 Pa and `NSHCAP_BM` 1 in its `rainmod_namelist`, beside rain evaporated from its drops (`NEVAPPREC` 2). The lab's
writer sets the scheme through `switches.convection` (`lab/configs/exoplasim/defaults.toml`): `kuo`, the default under
the opt-in rule for each port (`PLAN.md`), and `betts_miller`, with the settings of `[betts_miller]`, whose defaults
are the design scheme's. It writes `NPRC` where the run's series holds patch 18 and each of the scheme's entries where
the series holds the patch that reads it, refuses the scheme on a series without patch 18, and refuses a setting away
from its patch's default on a series without that patch. Which scheme the Open Moon's runs take is block 3's decision
(`PLAN.md`).

**What Terluna's design build compiled.** The design run's record names its `rainmod.f90` by the hash
`b55e297f48e3a268`, the source of a test build of the same run that Terluna's research drive keeps
(`gcm-runs/A28R_301k_design_l15_snow_s934_weather_test/build/plasim/src/rainmod.f90`), and the design executable
carries that source's namelist entries. Beside the three edit lists, its `mksbm` holds the CAPE trigger (`cape_bm`,
`epst_bm`) and the night switch (`ndiagnight_bm`), both compiled in at their defaults of 0, which the design run leaves
unset and which keep them off; Terluna's `DIAGNOSTIC_PATCHES` line that completes PlaSim's diagnostic 16; and a call of
`mkdqtgp` for every `NPRC` from 1. The trigger, the night switch and the closures (closure (c), the two redesigns and
route L), none of which passed Terluna's agreement test, stay in Terluna; the design build compiled no closure. The
same source holds Terluna's mass-flux scheme (`NPRC` 3), which the design run leaves unused and which stays in
Terluna.

**PlaSim's own Betts–Miller scheme.** The pinned archive also ships `rainmod_bm.f90`, PlaSim's rainmod of 2002, with
the full Betts–Miller scheme in Betts's saturation-point form (`mkbm`): a deep threshold at 700 hPa, saturation-point
differences in Pa, and relaxation times of 2 h for deep and 4 h for shallow convection, Earth's values. ExoPlaSim
compiles `rainmod.f90` (`RAINMOD=rainmod` in `make_plasim`), and `rainmod_bm.f90` predates the parts of that file on
which ExoPlaSim and this series build, so the patches add Frierson's scheme to the rainmod that ExoPlaSim compiles.

**What changes.** With `NPRC` 2, `rainstep` calls `mksbm` in place of `kuo`, on each column's state after the step's
tendencies so far.

- **The reference.** A parcel from the lowest level, lifted dry adiabatically across each layer and condensed to
  PlaSim's saturation in two Newton steps, as Kuo's parcel is, with the latent heat of sublimation below freezing,
  gives the reference temperature T_ref from the lowest level up. With `EPS_BM` above 0 it mixes in the share
  1 − exp(−ε ln(p_below/p)) of each layer's air. The reference vapour q_ref is `RH_BM` of saturation at T_ref.
- **Where the column convects.** The parcel's level of free convection is the lowest level above its start at which
  it is warmer than the air, and its top the last level above that through which it stays warmer. Its inhibition is
  R Σ max(0, T − T_ref) Δσ/σ over the levels below its level of free convection.
- **The relaxation.** From the top to the lowest level, dT/dt = (T_ref − T)/τ + ΔT and dq/dt = (q_ref − q)/τ, with τ
  `TAU_BM` and at least `deltsec2`. The rain P is the vapour the column loses, −Σ (dq/dt) m, over the layers' masses
  m = p_s Δσ/g, and the one heating ΔT added at every convecting level releases its latent heat, Σ c_p (dT/dt) m = L P,
  so that the column keeps its moist enthalpy Σ (c_p T + L q) m. The rain forms at each level in proportion to the
  vapour removed there (`dprcl`), and the levels that lose vapour become the convective cloud layers (`icclev`,
  `icctot`), the top one an anvil's where it stands above σ 0.4, as under Kuo's scheme.
- **The shallow scheme.** A column whose relaxation would remove no vapour (P ≤ 0), whose parcel's inhibition exceeds
  `CIN_BM` J/kg where that limit is set, or whose top's pressure exceeds PlaSim's `pdeep` takes PlaSim's shallow
  scheme (`mkshallow`) from the lowest level to the parcel's top; it mixes temperature and vapour through those layers
  and forms no rain, as under Kuo's scheme.
- **The depth test** (patch 19, `DSIGDEEP_BM` above 0). A column convects deep only where the parcel's cloud, from the
  condensation level of the lowest level's air, found by 24 halvings of the interval in log pressure, to the top, spans
  more than the share `DSIGDEEP_BM` of the column's surface pressure; a thinner cloud takes the shallow scheme. The rule
  is the IFS's, which separates deep from shallow convection at 200 hPa on Earth (documentation Cy36r1, Part IV,
  section 6.4).
- **The mixing within layers** (patch 19, `NSUB_BM` above 1 with `EPS_BM` above 0). The parcel crosses each layer in
  `NSUB_BM` equal steps of log pressure, each lifting it dry adiabatically, mixing in its share of the air interpolated
  linearly in log pressure, and condensing the mixture.
- **The shallow cap** (patch 20, `NSHCAP_BM` 1, with the depth test). A column the scheme hands to the shallow scheme
  after the depth test, too dry to rain or held back, takes as its top the highest level at or below the parcel's top
  whose pressure is at least its condensation level's less the depth test's share of the surface pressure, and
  `mkshallow` keeps that top in place of its own, the lowest level above `pdeepth`, 700 hPa (defect log B34). A cloud the depth
  test hands over already lies within the share and keeps its parcel's top, so the cap lowers every top it sets.

**How the rain and the cloud reach the rest of PlaSim.** `mksbm` writes the rain by level and the convective cloud
layers into the variables Kuo's scheme writes, and `mkrain` and `mkclouds` take them unchanged. `mkrain` adds each
level's rain to the convective rain falling there and turns it to snow where the air is at or below freezing; with
patch 14 (`NEVAPPREC` 2) each level's rain enters the falling rain at that level as new drops by the run's birth rule
and evaporates from its drops below it, the configuration of Terluna's design run. `mkclouds`, the same routine in
the lab's series as in Terluna's design build, draws the convective cover from the convective rain at the ground over
the layers in `icclev`. The scheme also sets Kuo's diagnostics 8, 16 and 18, the heating and the vapour by layer that
the convection adds and the dynamics' vapour, read with `NDIAGGP` 1, and `rainstep` calls `mkdqtgp` for `NPRC` 2 as
for 1, so that diagnostic 18 holds the step's own tendency.

**The world's values and Earth's.**

| Quantity | Its value in the patched code |
|---|---|
| Gravity, the levels, each column's surface pressure, the gas constant, κ, the heat capacities, the latent heats and the saturation curve | The model's own: `ga`, `sigma`, `dsigma`, `dp`, `gascon`, `akap`, `acpd`, `ADV`, `ALV`, `ALS`, `ra1`, `ra2`, `ra4`, `TMELT` and `rdbrv` |
| The relaxation time, `TAU_BM` | 7,200 s by default, Frierson's 2 h for Earth (defect log B39). The lab's writer keeps it, or with `relaxation_s = "similarity"` takes 7,200 s times (H/c)/(H/c)_ref at the scenario's reference temperature from Earth's gravity and the Earth control's air at 288 K (`[betts_miller.reference]`; `lab/design/world_spec.md`, rule 9): 12.25 h for the Open Moon at 295 K, 10.4 h for the waterworld seed and 2 h for the Earth control. Registry B39 warns where a run of the scheme keeps 7,200 s off Earth's gravity |
| The reference humidity, `RH_BM` | 0.7, Frierson's for Earth's tropics (defect log B42) |
| The depth test, `DSIGDEEP_BM` | A share of the column's surface pressure, 0 by default; the writer's default is the IFS's 200 hPa over Earth's 1013.25 hPa, 0.1974, 240 hPa at the Open Moon's 1,216 hPa, where Terluna's 200 hPa holds 16% of the column (defect log B42) |
| The shallow cap's depth | The depth test's share |
| PlaSim's `pdeep` | 999,999 Pa, an absolute pressure, idle at its default, as under Kuo's scheme |
| PlaSim's shallow scheme: its diffusivity `rkshallow`, 10 m²/s, and without the cap its top at `pdeepth`, 700 hPa | Earth's, as under Kuo's scheme; the top is defect log B34, which registry B34 warns of where a run of the scheme leaves the cap off away from Earth's surface pressure |
| The anvil's σ 0.4 | Kuo's, a share of the surface pressure |
| The condensation level's 24 halvings | Numerical: the base to 2⁻²⁴ of the interval in log pressure |

**Stops.** With `NPRC` 2 the run stops at its start, with PlaSim's abort message, on a `TAU_BM` of zero or less, an
`RH_BM` outside the range above 0 to 1, a negative `EPS_BM` or `CIN_BM`, a `DSIGDEEP_BM` outside 0 to below 1, an
`NSUB_BM` below 1, and `NSHCAP_BM` 1 without the depth test. Under `NPRC` 1 or 0 the scheme's settings are left
unread. The scheme stores nothing from one step to the next, so the restart file needs nothing from it.

**Verification.** The evidence states are those of the notes: none of them validates a climate.

- **The patches apply.** `models/check_patches.sh` applies the series of twenty to the pinned archive and finds the
  sources of `expected-series.sha256`.
- **They compile.** The lab's builds of patches 01–18, 01–19 and the whole series compile PlaSim at T21 on ten levels
  (`lab/tests/test_builds.py`), and the patched `rainmod.f90` compiles with PlaSim's module on fifteen levels
  (`python/climate/tests/test_betts_miller.py`).
- **Identity at the defaults.** On Earth's control over 96 steps on four ranks, the folder written for the build of
  patches 01–17, whose namelist names no `NPRC`, gives the same output and restart under the whole series' build, and
  so does the folder written for the whole series, which states `NPRC` 1. Under the scheme without its depth test and
  cap, the folder written for the build of patches 01–18 gives the same output and restart under the builds of
  patches 01–19 and 01–20, and with the depth test the folder written for the build of patches 01–19 gives the same
  under the whole series (`lab/tests/test_builds.py`). In a harness of `mksbm` and `mkshallow` alone, each patch at
  its defaults prints every digit the routine before it prints, under ExoPlaSim's flags and under `-O3
  -march=native`, and patch 20's `mkshallow` prints the released routine's digits under Kuo's scheme, under the
  scheme without the cap and with the cap but no depth test.
- **The scheme's effect, in the whole model.** In that control the scheme changes the output and the restart against
  Kuo's, and the depth test changes them again. At the writer's settings, the design scheme with its depth test and
  cap, the whole series runs two days from a cold start under the floating-point traps ExoPlaSim compiles with, with
  PlaSim's `gamma` and with the rain's drops: in both runs the convective rain at the ground (code 143) is finite and
  positive in every output mean, the drops change it and the state, and the cap changes the state.
- **Agreement with the Python copy.** `mksbm` from the patched source, compiled with ExoPlaSim's flags against a stub
  of PlaSim's module, gives the tendencies, the rain by level, the cloud layers and the tops handed to the shallow
  scheme of a Python copy of Frierson's scheme written in the test, to 10⁻¹⁰, on Earth-like columns on PlaSim's ten
  levels and lunar columns on Terluna's fifteen and on forty, at 1.2 and 0.5 bar: deep, thin, too dry to rain, held
  back and buoyant nowhere, with the parcel undiluted and mixing, at 2 h and at 12 h. Its diagnostics 8, 16 and 18
  hold the scheme's heating, its vapour in m/s of water and the dynamics' vapour, and a deep cloud topped above σ 0.4
  takes an anvil where one topped between σ 0.4 and 0.5 takes none.
- **Against arithmetic.** On deep columns at both gravities the vapour relaxes toward `RH_BM` of saturation at the
  copy's reference temperature over τ to 10⁻¹², the temperature toward the reference shifted by one heating at every
  convecting level, twice the time halves every tendency and the rain, and a time below `deltsec2` takes `deltsec2`.
  The rain equals the vapour the column loses to 10⁻¹², forms where the vapour is removed, and the column's moist
  enthalpy changes by under 10⁻¹² of the rain's latent heat. Each deep cloud turns shallow as the share passes its
  depth over its surface pressure, at 1.2 and 0.5 bar and at Earth's 1 atm, and a column whose parcel crosses colder
  air turns shallow as the inhibition limit falls below its inhibition, counted as the copy counts it. On clouds too dry to rain or held back the
  cap hands `mkshallow` the highest level within the share of the base, which `mkshallow` keeps, where without the cap
  it takes the parcel's top lowered to the lowest level above 700 hPa; a thin cloud keeps its parcel's top.
- **The scheme's rain through the drops.** `mksbm` and patch 14's `mkrain`, compiled into one program and called as
  `rainstep` calls them, on Earth's air and the Open Moon's: with `NEVAPPREC` 2 mkrain's tendencies and the
  precipitation at the ground are those of patch 14's Python copy given the scheme's rain by level, to 10⁻¹⁰; rain
  formed aloft evaporates below its levels, the column keeps its water to 10⁻¹⁰, and the drops evaporate another
  amount of the scheme's rain than `gamma` does.
- **Agreement with Terluna's code.** The statements of `mksbm` and `mkshallow` equal those of the design build's
  source, comments aside, but for the CAPE trigger and the night switch, which the lab leaves out, the depth's share,
  and the condition in `mkshallow` (choices below). Compiled into one program with the design build's two routines,
  read from Terluna's research drive under their pinned hash, the lab's routines print every digit Terluna's print in
  every tendency, rain, diagnostic, cloud layer and shallow top, at Earth's gravity and the Moon's and at four surface
  pressures, on deep, thin, dry, held-back and stable columns, under the design scheme, with the inhibition limit, with
  the mixing within layers, without the cap and without the depth test, the lab's share set so that it comes to
  20,000 Pa exactly at the column's surface pressure (`python/climate/tests/test_betts_miller.py`, which skips where the
  drive is absent).
- **Wrong code at fifteen places.** In single scratch runs on 17 November 2026, fourteen wrong statements put one at
  a time into the patches each failed the tests of `python/climate/tests/test_betts_miller.py`: the reference
  humidity left out, the closure's heating of the wrong sign, the rain without its Δσ, the depth taken on Earth's
  surface pressure in place of the column's, the condensation level taken from the level above the lowest, the cap at
  half the share, PlaSim's top dropped without the depth test, the mixing within layers weighted a step behind, the
  anvil below σ 0.5, diagnostic 16 left at minus the tendency, the inhibition without its weight, the relaxation time
  let below `deltsec2`, the depth taken to the level below the top, and the stop on the cap without the depth test
  dropped. The anvil's and the diagnostic's were caught at first by the comparison with Terluna's build alone; the
  tests added for them catch both with the research drive absent. A fifteenth, the inhibition counted from the level
  of free convection, changes nothing, since the parcel is warmer than the air there.
- **Terluna's runs**, made with its own edits on its runs' configurations (Terluna's `climate/gcm/README.md` at
  `39c5ee04`). On ten levels at the design climate's sunlight, the scheme at Frierson's settings settled at 299.6 K
  against Kuo's 298.4 K and rained 2.32 mm/day against 2.19; at the Near-side Sea it rained 1.45 mm/day from midnight
  to sunrise against Kuo's 2.93 and CM1's box's 0.17. Over two years the depth test at 200 hPa cut the sea's rain after
  midnight by a quarter, to 1.55 mm/day, and on fourteen levels the cap moved the global ground by under 0.05 K. On
  fifteen levels, with the gust, the similarity over water and the rain's drops, the scheme is the design climate's,
  301.0 K over years 10–49 of the turned design case (`PLAN.md`). No setting of the scheme matched CM1's rain by time
  of day at both of Terluna's sites. The lab has run none of these.
- **Physical validation** remains to be done. The lab's runs with the scheme are the tests' own, of two days on
  Earth's control.

**Limits.**

- The scheme relaxes the whole column, from the lowest level to the top, toward an undiluted parcel's temperature at
  the design settings; CM1's mixing updrafts hold the Moon's upper air 3.0–6.3 K below that adiabat (defect log B29),
  and Terluna's closures, which change the reference, passed none of its tests.
- One relaxation time, one reference humidity and one depth serve every column, each Earth's value at the defaults
  (defect log B39, B42); the similarity that scales the time is untested on the scheme.
- The parcel starts at the lowest level, whose height follows the level set, and the condensation level and the cap's
  top fall on the model's levels.
- The rain forms where the relaxation removes vapour and the heating spreads by one amount through the convecting
  levels, so the scheme has no plumes, downdrafts, cold pools or organization, and its rain follows the instability
  after a fixed delay (Terluna's record).
- Untested anywhere: a run past the tests' 96 steps; a restart with the scheme on, though it keeps nothing between
  steps; the mixing within layers and the inhibition limit in the whole model; a generated level set with the scheme in
  the whole model; ranks other than four; T42; and PlaSim compiled in single precision.

**Choices made in the port,** where the lab's form differs from Terluna's or the design left it open:

- three patches, one for each of Terluna's edit lists, so that each point of the series adds one capability with its
  own identity test;
- the depth test as a share of each column's surface pressure, the new entry `DSIGDEEP_BM`, in place of Terluna's
  `DPDEEP_BM` in Pa, as `PLAN.md` sets: 200 hPa is 16% of the Open Moon's 1,216 hPa and 40% at 0.5 bar
  (`lab/design/terluna_fixes.md`, row 12); the shallow cap holds to the same share. Where the share times the
  surface pressure equals Terluna's depth, the arithmetic is Terluna's;
- PlaSim's 700 hPa top kept wherever the scheme's cap has no depth to hold to, where Terluna's `mkshallow` drops it
  whenever `NPRC` is 2 and `NSHCAP_BM` 1, which with no depth test would leave the shallow tops at the parcel's top,
  unbounded; Terluna's runner refuses that combination, and the lab's patch stops on it as well;
- stops on settings out of range, where Terluna's patch checks none and its runner refuses them;
- `mkdqtgp` called for `NPRC` 1 and 2, where Terluna's patch calls it for any value from 1;
- diagnostic 16 completed as the design build completes it, by Terluna's `DIAGNOSTIC_PATCHES` line, so that it holds
  the vapour the convection adds, where Terluna's scheme patch alone leaves it at minus the tendency before the scheme;
- the CAPE trigger, the night switch and the closures left in Terluna;
- in the lab's writer, one setting of two values and a table of the seven settings at the design scheme's values,
  the relaxation time Frierson's 7,200 s by default, with the world's value by similarity as a stated option.

## The forcing of a column and the column of PlaSim's physics (patch 21)

In the lab's offline readings of the gap between the GCM and CM1's boxes, the GCM's share of it lies in the state of
its boundary layer: in every GCM run read, the lowest level's equivalent potential temperature stands 4–7 K above the
mean over σ 1.0–0.85 where CM1's layer is well mixed, and PlaSim's vertical diffusion, with Earth's mixing lengths and
its 1 m/s least wind shear (defect log B32), is the leading suspect (`lab/design/gap_series.md`, section 3). A test of
a mixing scheme in the whole GCM costs a two-year run, and every feedback of the climate enters its answer. A column
that runs the GCM's own physics under the GCM's own dynamics tests a scheme in seconds, under the forcing CM1's boxes
receive. Patch 21 writes that dynamics from the GCM, and `python/climate/gcm/plasim_column.py` compiles PlaSim's
physics from the lab's series for one row of the GCM's grid and steps it under that forcing. Terluna's single columns
(`climate/gcm/pbl_column.py` and its modules on `domain/climate`) were Python copies of parts of PlaSim forced by
CM1's boxes, and they convected unlike the GCM (the paper's claim N05); this column runs PlaSim's own Fortran, and its
replay of the GCM is checked before anything is read from it.

**What patch 21 writes.** Two entries of `plasim_nl`, both 0 by default, at which the patch leaves the build before it
byte for byte. With `NCOLFORCE` 1, `gridpointd` keeps at every grid point the state its physics sees at the first step
of a window, the temperature, specific humidity, winds and the log of the surface pressure after the adiabatic step,
and sums the physics' tendencies over the window's steps as `gridpointd` hands them to the spectral step: `dtdt`,
`dudt`, `dvdt`, and for the vapour `gqdt` brought back to kg/kg/s, which holds the humidity fixer's part beside
`dqdt`. A window runs from one output step to the step before the next, the first from the run's first step; the
initial short steps of a cold start stand outside every window. At the step that ends a window, the dynamics'
tendencies over it are the storage of that state, from the window's first step to this one, less the mean of the
physics' tendencies over the window's steps, formed in double precision; `outgp` writes them with this step's state,
after every other record of the output:

| Code | Field | Units |
|---|---|---|
| 241–244 | The dynamics' tendencies of temperature, specific humidity and the eastward and northward wind, by level | K/s, kg/kg/s, m/s² |
| 245 | The dynamics' tendency of the log of the surface pressure | 1/s |
| 246–249 | The temperature, specific humidity and winds the physics sees at the output's step, by level | K, kg/kg, m/s |
| 250 | The surface pressure the physics sees at that step | Pa |

The standard means of the output run over the steps after one output through the next, so the forcing's windows
stand one step earlier than those means. With `NCOLDUMP` n, the physics' inputs and outputs at every grid point over a
run's first n steps go to `plasim_column` in double precision: the state the physics sees with the surface's
temperature and humidity, the winds, the surface pressure and `psurf`, then the physics' tendencies, the dynamics'
vapour tendency Kuo's scheme read (`dqt`), the vapour tendency in `gqdt`'s units, the temperature and humidity after
the physics, the rain, snow, evaporation and heat fluxes, the radiation at the ground and the cloud cover. The lab's
writer sets the two through `switches.column_forcing` and `switches.column_dump_steps`, off and 0 by default, writes
them where the run's series holds patch 21, and refuses either on a series without it.

**Why the dynamics' tendencies.** The alternative, the physics' summed tendencies, leaves the storage to be formed from
the output, which holds means of the temperature and winds over each interval and the humidity held from an
interval's start (defect log A10); differences of means mix each interval's physics with its neighbours'. Formed in
the model, the dynamics' tendencies take the storage between the exact states at a window's two ends, and their
single-precision record carries their own rounding alone. With the state written beside them, a column starts at
any output, and the replay finds the GCM's own record at each grid point. Each output gains (8L + 2) fields of 2,048
values in single precision on L levels: 0.68 MB at T21 on ten levels and 1.0 MB on fifteen. Over a month of Earth's
control with an output every 3 hours the raw output held 379 MB, against 27 MB with the lab's 3-day means.

**The column.** `plasim_column.build` extracts PlaSim's sources from the pinned archive, applies the run's series and
compiles them with PlaSim's own makefile and the flags ExoPlaSim's `configure` wrote for the machine, in double
precision, for one latitude a process: `NPRO_ATM` equal to `NLAT_ATM`, so that `NHOR` is one row of the GCM's grid.
The makefile's `MPIMOD` takes the column's message-passing layer, `plasim_column_mpi.f90`, in place of PlaSim's
single-process stub: its one process stands for the process of that decomposition that holds the row, so that each
scatter hands it the row's share of a global field and each gather places its share among zeros. objcopy weakens four
of PlaSim's routines in their objects and the column's driver, `plasim_column.f90`, takes their place: `master`, the
time loop; `mkdqtgp`, which brings the dynamics' vapour tendency for Kuo's scheme from spectral space; `makeareas`,
whose single-process form reads latitudes a process of one row lacks, and which the driver gives the whole grid's
Gaussian latitudes from `inigau` under `utilities.f90`'s formula; and `oroini`, which gathers the whole grid to route
the rivers. PlaSim's `plasim_main` and `prolog` start the column as they start the GCM, reading the GCM run's own
namelists, surface files and restart, and the driver ends the program at the end of its loop, before `epilog`. The
build lands in the store's `builds/` as `plasim-column-<key>`, read-only, its key over the archive, the patches, the
compile files, the column's two Fortran files, the grid and the toolchain, written as `lab/worldlab/builds.py` writes
its builds. It takes about 40 s.

The driver steps every grid point of the row through the physics in `gridpointd`'s order: `miscstep` (the humidity
fixer), `fluxstep`, `radstep` where `NRAD` is on, `rainstep`, `surfstep`, `carbonstep` and `hurricanestep`, from
tendencies set to zero as `gridpointd` sets them, and advances the clock as `master` does. In mode 2 each step's
state is the GCM's own at that step from `plasim_column`, with the `dqt` Kuo's scheme read there. In mode 1 the column
starts from the GCM's state at its first step and steps on under the windows of patch 21: the state the physics sees
steps forward by the step times the window's dynamics' tendencies and the column's own physics' tendencies, so that
over each window the column's storage equals the GCM's wherever its physics equals the GCM's, and Kuo's scheme reads
the window's vapour tendency plus the vapour times the window's tendency of the surface pressure's log, the form
`mkdqtgp` gives. A second scheme,
PlaSim's leapfrog with Robert and Asselin's filter, the window's tendencies in place of the adiabatic step, stays as an
option (`scheme='leapfrog'`). Every step writes the state the physics saw and what it made of it, at the row's grid
points a caller names, in `plasim_column`'s layout. `plasim_column.windows` reads a run's forcing at a row from its
raw output, `start` its first state from the dump, `prepare` writes the column's folder, with entries of the GCM's
namelists changed where a test asks, `run` runs it under `nice`, and `site_point` finds a site's grid point by the
site machinery of `climate/crm/gcm_site.py`. A lunar day of 1,429 steps took the column 6–12 s on one thread over a
row of 64 points on fifteen levels, and a month of Earth's control 1.5–3 s on ten.

**What the physics reads, and where the column takes it.**

| Input | In the column |
|---|---|
| Latitude: the sines, weights and cosines of the Gaussian latitudes (`sid`, `gwd`, `csq`, `rcs`, `cola`, `deglat`, `rcsq`) | The row's, as `prolog` scatters them from `inigau`'s global arrays to the process that holds the row, bit for bit; the ice and ocean modules' own copies by the same scatter |
| Longitude, through the Sun's hour angle in `solang` (`jlon`·2π/`NLON`) | Each grid point of the row at its own longitude |
| The time: the step, the calendar, the orbit, the Sun's clock of patch 04 | The restart's step, advanced as `master` advances it |
| The land mask, orography, roughness, albedo, soil and the climatologies of the surface files (`N032_surf_*.sra`) | The GCM run's own files, read whole by `get_surf_array` and the row's share kept |
| The prognostic state of the land, soil, snow, sea ice and slab sea, the cloud and the accumulated fields (`plasim_restart`) | The GCM's own restart, read whole, the row's share kept; the modules carry them on step by step |
| The sea's temperature | Carried by the slab sea (`seamod`, `icemod`, `oceanmod`) under the column's own surface fluxes, from the restart's value; never prescribed from the GCM |
| The air's temperature, vapour, winds and surface pressure | The GCM's at the first step (mode 1) or at each step (mode 2), from `plasim_column`; `psurf` the GCM's |
| The dynamics' tendencies, and `dqt` for Kuo's scheme | Patch 21's windows (mode 1), or the GCM's `dqt` (mode 2) |
| The world's values: gravity, gas constant, levels, step, rotation, orbit | The GCM run's own namelists, read by `prolog` |
| Patches 07–20: `twilight.dat`, `lwcorr.dat`, `lab_rain_law.txt`, the star's files and every switch | The GCM run's own files and namelist entries |
| Work PlaSim does across processes: the humidity fixer's last, global step; the rivers' routing; the carbon cycle's global means; the check of sea ice given in percent | The row alone. The fixer's global step acts only where a whole latitude lacks the vapour to fill its negative humidity; the rivers keep the speeds the restart holds, exchange no water with other rows and return nothing to the air or the sea |
| Stochastic large-scale rain (`NSTORAIN`), whose random numbers PlaSim draws for each process; semi-Lagrangian humidity, aerosols, the stratosphere's cooling, glaciers, initial short steps | The column stops on each |

**Verification.** By evidence state; none of these validates a climate.

- **The patch applies.** `models/check_patches.sh` takes `plasim.f90` out of the archive with the five files before
  it, applies the series of twenty-one and finds the sources of `expected-series.sha256`.
- **Identity at the defaults, and diagnostics with the switches on.** On Earth's control over 96 steps on two
  processes, the folder written for the build of patches 01–20 gives the same output and restart under the whole
  series' build, and so does the folder that states both entries 0. With `NCOLFORCE` 1 the restart stays byte for
  byte and the output holds every record of the run without it, in order, with codes 241–250 after the last record
  of each output at its time; with `NCOLDUMP` 3 the restart and output stay byte for byte and `plasim_column` holds
  the run's first three steps (`lab/tests/test_plasim_column.py`). The patch declares, reads and broadcasts each
  entry once, calls its three routines behind its switches and writes codes PlaSim writes nowhere else
  (`python/climate/tests/test_plasim_column.py`).
- **The forcing is the storage less the physics.** On Earth's control with an output every 12 steps and every step
  dumped, each output's state equals the dump's at that step in single precision, and each window's dynamics'
  tendencies equal the dump's storage less its physics' mean within 2 × 10⁻⁶ of their scale; the vapour's physics
  comes back from `gqdt` by PlaSim's scale `ww`, which the dump's columns untouched by the fixer give as 2π over
  `readnl`'s sidereal day.
- **Step for step, bit for bit (the replay check's part a).** On Earth's control under Kuo's scheme, a day from a cold
  start and three steps from its restart, the column given each step's state gives every field of the GCM's physics
  bit for bit at every grid point of rows 1, 9, 16, 17 and 32: the tendencies, the humidity after the fixer, the
  surface's temperature and humidity as the modules carry them, the rain, snow, evaporation and heat fluxes, the
  radiation at the ground and the cloud. On the Open Moon over its own surface with every switch of the series on,
  the curved air's terms with Terluna's calibrations, the gust with the similarity, the rain's drops, the simplified
  Betts–Miller scheme with its depth test and cap, it does the same at rows 1, 17 (the Near-side Sea's), 24 and 32.
  With Kuo's dynamics' vapour tendency set to zero the comparison sees the column leave the GCM. In scratch runs of
  18 November 2026 the same held on Earth's control at rows 1, 10, 16 and 32 over four steps and on the Open Moon's
  fifteen levels under the design scheme at rows 1, 17, 18 and 32.
- **With windows of one step the column retraces the GCM.** On Earth's control under the design scheme with an output
  at every step, the forward column started from the GCM's state keeps every grid point of its row within 10⁻⁵ K and
  10⁻⁸ kg/kg of the GCM over eleven steps (`lab/tests/test_plasim_column.py`); over 47 steps from the end of a
  month's test run it stayed within 1.4 × 10⁻⁷ K and 2.4 × 10⁻¹⁰ kg/kg, its convective rain the GCM's (a scratch run).
  On PlaSim's leapfrog the same column leaves the GCM by 1.9 K within one step, since the leapfrog applies each
  window's tendency to states two steps apart.

**The replay check's part b, a lunar day and a month.** The rules were fixed before each run, at 11:56 and 12:02 EST
on 18 November 2026, and stand whole in `lab/validation/column_replay.json` with the results. Quarters of the day
follow the point's hour angle from the subsolar longitude of each output's mean solar height; the quantities are the
rain at the ground, and from the state the physics sees at each output the lowest level's temperature, vapour and θe,
θe_B over σ 1.0–0.85, the lowest level's excess over θe_B and the vapour's fall to the level nearest σ 0.85, by the
gap readings' definitions. Each quarter's mean at the site's grid point holds within its tolerance: the rain within
the larger of 25% and 0.5 mm/day, the lowest level within 1.0 K, 1.0 g/kg and 2.0 K of θe, θe_B within 1.5 K, the
excess within 1.0 K and the vapour's fall within 1.0 g/kg. Both checks ran on test runs from cold starts, on two
processes, under the simplified Betts–Miller scheme with the gust and the similarity:

| Check | GCM test runs | Site and grid point | Windows | Verdict | Largest quarter differences |
|---|---|---|---|---|---|
| The Open Moon, fifteen levels | One model day (1,430 steps) from the cold start, then one with the forcing | The Near-side Sea; row 17, point 57 (2.8° S, 315° E) | 2.5 h | PASS | Rain 0.004 mm/day; lowest level 0.15 K, 0.01 g/kg, 0.16 K of θe; θe_B 0.04 K; excess 0.19 K |
| Earth's control, ten levels | 30 days from the cold start, then 30 with the forcing | The west Pacific's warm pool; row 16, point 29 (2.8° N, 157.5° E) | 3 h | FAIL | Rain 1.4–1.7 mm/day below the GCM's 3.6–5.4 in every quarter; lowest level +0.45 K, +1.8 g/kg, +6.0 K of θe; θe_B +6.4 K; excess 0.5 K; fall 0.45 g/kg |
| The Open Moon, fifteen levels, warm (29 November 2026) | Two lunar days from Terluna's settled design state at year 49, then one with the forcing (`lab/validation/column_replay_warm.json`) | The Near-side Sea as turned; row 18, point 56 (8.3° S, 309.4° E) | 2.5 h | PASS | Rain 0.14 mm/day; lowest level −0.39 K, −0.46 g/kg, −1.75 K of θe; θe_B −1.49 K; excess 0.39 K; fall 0.37 g/kg |

The Moon's test runs start from ExoPlaSim's cold state, and after one model day the Near-side Sea's lowest level stood
at 240–258 K with 0.2–0.4 g/kg of vapour, a column below freezing that rained 2.6 mm/day in the afternoon and almost
nothing else; its pass says little of the 301 K design climate whose boundary layer the mixing tests address, which
the warm check of 29 November 2026 takes up. Its forcing run starts the lab's GCM from Terluna's year-49 state, on
Terluna's turned surface and tilt, and there the column held a whole warm lunar day at the turned sea site within
the rules, its night boundary layer drifting 0.4 g/kg drier and its θe_B after midnight 1.49 K below the GCM's
against the tolerance of 1.5 K; joined to 25 h, the same windows break five tolerances. Earth's
warm pool convects within days of a cold start, and there the column kept the lowest level's vapour within 0.5 g/kg of
the GCM's for 6–11 days under windows of 30 min to 6 h, and then left it. Its lower free troposphere cooled until its
saturation θe stood 7 K below the GCM's, its boundary layer's θe rose 6 K, the simplified Betts–Miller scheme gave way
to large-scale condensation, and the column rained a third less than the GCM from a moister layer that evaporated less.
What limits the replay is the coupling the forcing leaves out: the GCM's dynamics answer its convection within hours,
and a forcing written from one trajectory stays as written whatever the column does. The window's length sets how soon
the column leaves the GCM:

| Windows at the Earth site | First day the lowest level's vapour stands 0.1 g/kg off | 0.5 g/kg off | The row's sea points that pass the rules |
|---|---|---|---|
| 30 min | 9.2 | 9.25 | 44 of 50 |
| 1 h | 3.7 | 9.25 | |
| 3 h | 3.6 | 10.6 | 28 of 50 |
| 6 h | 0.5 | 5.9 | |
| 24 h | 0.25 | 1.9 | |

Over the day after the month's test run, with a window at every step, the dynamics' tendencies at the site varied within
each 3 h by a standard deviation of 2–4 K/day in temperature through σ 0.57–0.98 and of 8–13 g/kg/day in vapour at σ
0.92–0.98, against window means of 1–5 g/kg/day there. On the Moon's row, 38 of 39 sea points pass at 2.5 h; windows of
5 h put the site's lowest level 1.4 K too cold after midnight, and windows of 25 h 1.5–1.6 K too warm in the evening and
after midnight, beyond the rules. The checks' first runs stepped the column on PlaSim's leapfrog; the Moon passed with
differences up to 0.44 K and Earth failed as above, and after the test with windows of one step showed the leapfrog
leaving the GCM's states within a step, the column steps forward and both checks ran again under the same rules, with
the results above.

**Limits.**

- In a warm, convecting column the replay follows the GCM for a time and then settles into a state of its own: at
  Earth's warm pool after 6–11 days, while at the Open Moon's warm sea a lunar day under 2.5 h windows stayed within
  the rules, its boundary layer drifting drier by night toward the edge of their θe_B tolerance. A replay longer than
  that, or at a point that drifts sooner, needs windows refreshed from the GCM's state or the free troposphere held
  to the GCM's; the mixing tests of 30 November 2026 kept within the lunar day that the warm check holds.
- The forcing records one trajectory of the GCM: a column whose physics changes keeps the GCM's dynamics, so that
  its circulation answers nothing the column does.
- PlaSim applies each physics tendency over 2π/`ntspd` of its own scaled time, which `ww`, 2π over the sidereal day,
  makes `sidereal_day/ntspd` seconds a step against the 1,800 s of the physics, the surface modules and the Sun's
  clock: 0.27% short on Earth's control and 8.3% short on the Moon, whose 1,430 steps a model day cover a solar day
  of 2,575,191 s and whose sidereal day is 2,360,592 s. The GCM's storage carries the difference, so the forcing
  holds it in the dynamics' tendencies, and the column applies its physics over the full step; a change of physics in
  the column then acts about 9% more strongly on the Moon than the same change would in the GCM. A GCM run with
  patch 22's `NDYNSTEP` 1 steps its dynamics by the physics' step, so that its forcing holds the dynamics' own
  tendencies and a change of physics in the column acts as it would in that GCM; the column takes the GCM's step from
  its `plasim_namelist`.
- The column takes its restart and first state from the GCM and steps alone after them; the work PlaSim does across
  processes covers the row, as the table states.
- Untested: the column on a generated level set other than Terluna's fifteen, at T42, in single precision, and on a
  world locked to its star; a GCM run with the forcing past a lunar day; the forcing with `NLOWIO` 0; and a restart
  written by a run with the forcing on, which carries none of its sums, so that a segment starts a new window.
- Physical validation: none. The column replays PlaSim and is set beside no observation or box.

**The mixing tests** (30 November 2026; `lab/validation/column_mixing.json`, with the rules fixed beforehand; defect
log B32). Each variant runs the column from the restart, state and windows of the warm check's replay, with entries
of the GCM's `fluxmod_namelist` changed through `prepare`'s `changes`, and is read by quarter beside the unchanged
column and Terluna's CM1 boxes: the mixed layer's depth by Terluna's rise rule (θ_v 0.5 K above the lowest level's),
the vapour's fall from the lowest level to 6.3 km, θe_B, the lowest level's excess, the rain, and vdiff's diffusivity
recomputed from the column's states. The unchanged column gave the replay's `column_output` to the byte.

| Variant | `VDIFF_LAMM`, m (heat's length) | `ZUMIN`, m/s | Mixed depth after midnight, km | Vapour's fall, 0.3–6.3 km, g/kg | Excess, K | Night's rain, mm/day | Replay tolerances broken against the unchanged column |
|---|---|---|---|---|---|---|---|
| As the GCM ran | 160 (438) | 1 | 4.64 | 5.25 | 5.25 | 0.35 | |
| Lengths halved | 80 (219) | 1 | 4.70 | 5.50 | 5.60 | 0.37 | Morning: the lowest level's θe, the excess |
| Lengths × √(g_E/g), 2.46 | 393 (1,077) | 1 | 4.42 | 5.66 | 4.84 | 0.07 | Morning: the excess, the fall to σ 0.85; evening: the rain |
| Lengths × g_E/g, 6.04 | 966 (2,646) | 1 | 4.39 | 5.54 | 4.55 | 0.07 | Morning: the lowest level's θe, the excess, the fall to σ 0.85; evening: the rain |
| The floor at CM1's least wind | 160 (438) | 0.1 | 4.42 | 5.85 | 5.81 | 0.33 | After midnight: the lowest level's θe |
| The full stretch and the floor | 966 (2,646) | 0.1 | 4.45 | 5.77 | 5.52 | 0.21 | None |
| CM1, Terluna's turned sea box | | | 3.24 | 3.64 | 2.77 | 0.17 | |

- **What the entries scale.** `VDIFF_LAMM` is Blackadar's asymptotic length for momentum, and `vdiff` takes the
  length for heat and vapour as √(3 d/2) times it, 2.739 with `VDIFF_D` at 5, so the one entry scales both. `ZUMIN`
  is the least difference of wind speed between neighbouring levels in `vdiff`'s shear; under `NGUST` 1 the surface
  transfer takes the gust's own least wind, so the change reaches the diffusion alone.
- **The result.** No variant closes half of the gap to CM1's box in the night's mixed depth or in the vapour's
  fall, the mark for proposing a GCM run. Where the night's layer convects, the diffusivity changes by a factor of
  2.2 over a factor of 12 in length; in the stable air above, the full stretch raises its median at 5–9 km from 0.03
  to 0.1–1.6 m²/s, which moves vapour from 6.3 km into the layers at 8–11 km over the run. The stretch lowers the
  lowest level's excess, and under the middle and the full stretch at PlaSim's floor the convection scheme, which
  fires in two events of the unchanged column's evening, never fires. The defect log's B32 holds the account, with
  CM1's four sea boxes read by the same rule.
- **The nonlocal scheme** joined the series the same day as patch 24, its switch off by default, and the column
  built from that series ran it at the same site under the same forcing: "The nonlocal boundary layer (patch 24)",
  below, holds the scheme, its tests and the column's result.

## The dynamics on the physics' step (patch 22)

PlaSim counts its spectral model's time in units of the rotation: `ww` = 2π/`sidereal_day` (`readnl`), and `master`
steps the dynamics by `delt` = 2π/`ntspd`, where `ntspd` is the count of whole physics steps in the solar day. Each
step therefore advances the dynamics, and the physics' tendencies that `gridpointd` divides by `ww` and hands them, by
`delt`/`ww` = `sidereal_day/ntspd` seconds, while the physics computes those tendencies over `deltsec` =
`day_24hr`/`mtspd`, the step the land, sea-ice and slab-sea modules take and by which the Sun's clock turns (defect
log A14). PlaSim's own declaration of `delt` in `plasimmod.f90` names it `deltsec * Omega (ww)`. The two steps differ
by 0.27% on Earth's control, whose `readnl` sets the sidereal day to 364/365 of 86,400 s over 48 steps, and by 8.3% on
the Moon, whose 1,430 steps a model day give the air 1,650.763 s a step against the ground's and the Sun's 1,800 s.
Rounding `ntspd` down to whole steps lengthens the dynamics' step, so the departure takes either sign: on Mars the
49.39 steps of the solar day round down to 49, and the air there advances 0.50% more than the ground a step
(`lab/worldlab/derive.py`, `dynamics_step_departure`).

**What changes.** With `NDYNSTEP` 1 in `plasim_nl`, `master` sets `delt` = `ww` × `deltsec` before the run's loop, and
in each of the initial short steps from that step's own `deltsec`, so that `delt2`/`ww` equals `deltsec2` and every
part of the model advances the same seconds a step. `makebm` builds the semi-implicit matrices from `delt` after each
setting, as before. `readnl` prints both steps in seconds to `plasim_diag` and stops the run on any value other than
0 and 1. At the default, 0, the model computes as released, the patch adding the two lines of `plasim_diag` and
the check of the entry. The lab's writer sets the entry through `switches.dynamics_step`
(`lab/configs/exoplasim/defaults.toml`): `plasim`, the default under the opt-in rule for each fix (`PLAN.md`), and
`physics`, which the Open Moon's own configuration states since 10 December 2026 (`lab/studies/open-moon.toml`,
`design_corrected`). It writes `NDYNSTEP` where the run's series holds the patch and refuses `physics` on a series
without it. Registry entry A14 warns where a run keeps PlaSim's step and that step departs more than 1% from the
physics' step, a proposed threshold about four times the Earth control's 0.27%; ExoPlaSim's runs take the registry's
checks when plan stage 8 builds them.

**What depends on the step.** The review of 29 November 2026 read every use of `delt`, `delt2`, `ww`, `deltsec`,
`ntspd`, `mtspd`, `mpstep`, `sidereal_day` and `solar_day` in PlaSim, ExoPlaSim's additions and the lab's series:

| Quantity | Where | With `NDYNSTEP` 1 |
|---|---|---|
| The leapfrog and the adiabatic step | `spectrala`, `spectrald`: `delt2` × the tendencies | Follow the new step: they take `delt` as set |
| The semi-implicit matrices | `makebm`: `delt`², and `delt` in `spectrala`'s right-hand side | Follow it: `makebm` runs after each setting of `delt` |
| Robert and Asselin's filter | `pnu`, a share per step | Unchanged per step; its damping per second follows the step's length |
| The physics' tendencies | `gridpointd`: each divided by `ww`, then applied over `delt2` | Follow it: applied over `delt2`/`ww` = `deltsec2`, the time the physics computed them for, where PlaSim's step applies them over `2 sidereal_day/ntspd` |
| The humidity fixer's hand-off | `fixer` (miscmod): its change of vapour over `delt2` into `gqdt` | Follows it: the leapfrog's `delt2` returns the fixer's whole change under either step |
| Kuo's dynamics' vapour tendency | `mkdqtgp` and `kuo` (rainmod): the adiabatic tendency times `ww` | Unchanged: a rate per second of the dynamics' time, now the physics' |
| Horizontal diffusion, Rayleigh friction, Newtonian cooling, the top sponge | `initpm`, `readnl`: `day_24hr`/(2π τ), rates per unit of the scaled time; `spectrald` applies them over `delt2` | Their rates per second of the dynamics' time stay as they were, and each step applies them over the new step; the time scales count in rotations, a stated τ standing for τ × `sidereal_day`/`day_24hr` of the dynamics' seconds under either step (27.3 τ on the Moon), which patch 23 repairs behind a switch of its own |
| The dynamics' scale | `ww`, `cv` = `plarad` × `ww`, `ct` | Unchanged |
| The output of the spectral fields | `writesp` scales vorticity and divergence by `ww` | Unchanged |
| The output's means and accumulation | counts of steps (`naccuout`, `nafter`) | Unchanged; each mean's steps now span the same seconds for the air as for the ground |
| The restart | the spectral state at two time levels and `nstep`; no step | Unchanged; a run restarted across a change of the entry joins two levels a step of the old length apart in its first leapfrog step |
| The calendar and the run's length | `nstep`, `ntspd`, `mtspd`, `n_steps_per_year` | Unchanged: they count physics steps |
| The Sun's clock, with patch 04's `NSUNCLOCK` | `solang`: `nstep` × `mpstep` × 60, the physics' seconds, in each of its three modes | Unchanged; by the Sun's clock the air's frame now turns once a sidereal day, at `ww`, where under PlaSim's step it turns once a solar day, at the synodic rate |
| The land, sea ice, slab sea and soil | `deltsec` (landmod), `xdt` and `dtmix` = `day_24hr`/`mtspd` (icemod, oceanmod) | Unchanged: the physics' step |
| The physics' implicit steps and rates | `deltsec2` throughout fluxmod and rainmod, patches 12 to 20 among them | Unchanged |
| Semi-Lagrangian vapour and aerosols | `tracer_main` and `dq` += `dqdt` × `deltsec` | Unchanged: they already take the physics' step |
| Diagnostics | the entropy and energy diagnostics' `ww` × `tfrc`/(1 + `tfrc` × `delt2`), `mkdheat`'s `delt2` and `deltsec2` | Follow `delt` as set; only `nentropy` and `ndheat` read them |
| Patch 21's forcing of a column | `colwindow`: the storage over `ncfacc` × `deltsec`, less the physics | Unchanged in form; the dynamics' tendencies lose the term (`sidereal_day/ntspd`/`deltsec` − 1) × the physics' tendency that PlaSim's step folds into them |
| The column of PlaSim's physics | its `master` sets `delt` as PlaSim's does | Takes the GCM's step from the GCM's `plasim_namelist`, which `plasim_column.prepare` writes into `column_namelist` as `ndynclock` |

The review left the proposed form, `delt` = `ww` × `deltsec`, as it stood and found three further places it reaches:
the initial short steps' own setting of `delt`, the column's copy of `master`, which the fixer's hand-off ties to the
GCM's step bit for bit, and the lab's guard on the time step, which compares the winds with the advective limit at
the physics' step and so holds exactly for the dynamics with the fix and within the departure above under PlaSim's
step.

**Verification.** The rules of each test run were fixed before it ran and stand whole in
`lab/validation/dynamics_step.json` with the runs, their times and the results; every run took T21, ten levels and two
processes. None of these validates a climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-two to the pinned archive and finds
  the sources of `expected-series.sha256` under `LC_ALL=en_US.UTF-8`.
- **The source.** The patch declares, reads and broadcasts `NDYNSTEP` once at a default of 0; each of `master`'s two
  settings of `delt` keeps PlaSim's line and takes `ww` × `deltsec` on the next with the switch; and the column's
  `master` sets its step by the same statement from its own entry (`python/climate/tests/test_dynamics_step.py`).
- **Identity at the default.** On Earth's control over 96 steps, the folder written for the series of 21 gives the
  same output and restart under the builds of 21 and 22 patches, and so does the folder that states `NDYNSTEP` 0;
  with 1 the run ends in another state (`lab/tests/test_dynamics_step.py`). In test runs of 29 November 2026 the same
  three runs agreed byte for byte over three days of Earth's control from a cold start, and over one model day of the
  Open Moon over its own surface at first-run calibrations (1,430 steps).
- **The air's and the ground's steps, read from the model.** The humidity fixer changes the vapour by an increment
  and hands the dynamics that increment over `delt2`, so the dump of patch 21 returns twice the dynamics' step in
  seconds at every level the fixer changed; over open water PlaSim's skin scheme sets a step's surface temperature to
  the slab sea's after the step before, so the sea's warming over the heat it took returns the ground's step. On
  Earth's control three steps from a day's restart gave the air 1,795.068 s a step under PlaSim's step and 1,800.000 s
  under the physics', each within 3 × 10⁻¹⁰ at 36,000 level-points, and the slab sea 1,800.000 s under both at 2,329
  sea points; on the Open Moon, three steps from a restart 96 steps in, the air took 1,650.763 s and 1,800.000 s at
  26,000 and 30,000 level-points. `plasim_diag` printed the same steps. The Moon's sea, frozen 96 steps from a cold
  start, offered no open water, so its ground's step went unread and that part of the check failed for lack of points.
  The check's first reading of the ground took the sea's temperature after the step as its own, missed the skin
  scheme and failed on Earth too; the reading above follows a rule written after that failure and before it was
  computed. The suite repeats the Earth readings (`lab/tests/test_dynamics_step.py`).
- **Stability.** With the physics' step, Earth's control ran 30 days from a cold start, its largest wind 73.9 m/s
  against the advective limit's 168.5 m/s, and the Open Moon two model days, 27.7 m/s against 45.96 m/s, each with
  every field of its last output finite; under PlaSim's step the twins reached 75.8 and 27.4 m/s. At day 30 Earth's
  global mean surface temperature stood at 285.13 K with the fix and 284.94 K under PlaSim's step, and the Moon's after two days
  at 249.03 and 248.55 K, differences of test runs from cold starts that size nothing. In both Moon runs one record of
  the Sun's declination (code 52) at step 1,286 held a NaN in one of its two values, under either step.
- **The column, step for step.** With `NDYNSTEP` 1, the column built from the series of 22 and given each step's state
  gives every field of the GCM's physics bit for bit at rows 1, 9, 16, 17 and 32 on Earth's control
  (`lab/tests/test_plasim_column.py`), and in a test run at rows 1, 17, 24 and 32 on the Open Moon; told PlaSim's
  step in its place, it leaves the GCM in `gqdt` alone, at every one of those rows.

**Limits.**

- The fix's effect is sized on one climate, the Open Moon's as the lab's GCM runs it from Terluna's state, over ten
  model years in which no run reached balance (below).
- The diffusion's, the friction's, the cooling's and the sponge's time scales keep PlaSim's conversion under this
  patch, which counts a time τ in seconds as τ/`day_24hr` rotations (defect log A15; patch 23 converts them with the
  sidereal day where a run asks): on the Moon the horizontal diffusion of temperature, which e-folds the
  smallest scale in 5.6 days by PlaSim's default, takes 5.6 sidereal days of 27.3 Earth days under either step. Under PlaSim's step that
  scale spans 5.6 solar model days of the Sun's clock, and under the physics' step 5.6 sidereal days, 8.3% fewer
  steps on the Moon.
- The model day stays `ntspd` whole steps, which falls short of the solar day by the rounding of `ntspd`; the Sun's
  synodic clock of patch 04 turns continuously across it.
- A run restarted with the entry changed takes one leapfrog step between levels a step of the old length apart.
- The guard on the time step computes the advective limit at the physics' step, so its shares hold for the dynamics
  exactly with the fix. Under PlaSim's step the Moon's dynamics stepped 1,651 s, and their own shares stood 8.3% below
  the guard's: the 83.5% that the hottest of Terluna's stable runs reached (`lab/validation/timestep_guard.json`) was
  76.6% of the limit for its dynamics, and the same winds with the fix stand at the guard's 83.5%.
- The twin runs below took the fix through ten model years of the Open Moon, restarted each year, on Terluna's fifteen
  levels under the simplified Betts–Miller scheme and the design run's other switches. Untested: a run of Earth past the
  test runs' 30 days; T42; and single precision.

**The runs that sized the fix (30 November 2026).** Four runs of the Open Moon's design settings on Terluna's fifteen
levels, ten model years each from Terluna's state at year 49 of its turned design run, on one build of the series of 23
patches and 4 processes on the compute machine: a baseline, a run with `NDYNSTEP` 1, a run with patch 23's `NDAMPTIME` 1
and a run with both, read under rules fixed before the first step (`lab/validation/twin_runs_a14_a15.json`; the research
drive, `agents/twin_runs/`). A difference of the means of years 6 to 10 counts as an effect above twice s, the standard
deviation of the baseline's five yearly values. With the physics' step the global surface temperature stood 0.53 K below
the baseline's 303.96 K (s 0.25 K), the column vapour 5.7% lower, the sunlight absorbed 1.3 W/m² less, the evaporation
1.8% less and the largest zonal-mean wind at 20.2 m/s against 22.9, each an effect by the rule; the rain (−1.6%), the
net radiation at the top (−0.4 W/m²) and the cloud cover stayed within twice s. At the turned sea site the surface stood
0.48 K cooler, the rain's totals and its night share stayed within the noise of a single grid point, and the lower
troposphere's buoyancy B_L rose 0.46 K by night against an s of 0.24 K. Beside the floors proposed on 29 November (0.2
K, 5% of the rain, 1 W/m²) the fix passes the first alone. The baseline itself was still warming, by 0.15 K in its tenth
year under a net gain of 1.2 W/m², since the lab's series lacks four parts of the physics of the run whose state it
starts from, so the differences stand between runs still adjusting. Each run took about 35 minutes with the four side by
side.

**Choices made in the fix,** where the defect log's proposal left them open:

- the patch after patch 21, so that each point of the series adds one capability with its own identity test;
- the entry in `plasim_nl`, beside `MPSTEP` and `NTSPD`, where PlaSim reads its clock;
- the physics' step written into `delt` alone: `ww`, the units of the dynamics, the calendar and the physics' steps
  stay PlaSim's, so the conversions of the output and of the diffusion keep their meaning;
- the time scales of the diffusion, friction, cooling and sponge left in PlaSim's units of rotation, which patch 23
  took up on 30 November 2026;
- both steps printed in `plasim_diag` under either setting, and a stop on a value outside 0 and 1;
- the column's own entry, `ndynclock`, under another name than `NDYNSTEP`, so that the column compiles from a series
  before patch 22, with `prepare` reading the GCM's value from its namelist;
- the writer's setting a name of two values, `plasim` and `physics`, after the Sun's clock (`sun_clock`).

## The damping times at their stated lengths (patch 23)

PlaSim counts its spectral model's time in units of the rotation, `sidereal_day`/2π seconds each (`ww` =
2π/`sidereal_day`, `readnl`), and damps its spectral fields at rates per unit of that time, which `spectrald` applies
implicitly over `delt2`: the horizontal diffusion of divergence, vorticity, temperature and humidity (`tdissd`,
`tdissz`, `tdisst`, `tdissq`), the Rayleigh friction (`tfrc`), the Newtonian cooling (`restim`, as `damp`) and the top
sponge (`dampsp`). Each rate comes from a time τ in seconds, which `dayseccheck` and `readnl` make of a namelist's
days with `day_24hr`, as `day_24hr`/(2π τ) (`initpm`, and `readnl` for the sponge). Since the day of the scaled time
is the sidereal day, such a rate e-folds over τ × `sidereal_day`/`day_24hr` (defect log A15): 0.27% short of τ on
Earth's control, whose `readnl` sets the sidereal day to 364/365 of 86,400 s, 2.6% long on a Mars of 1.026 days, and
27.32 times τ on the Moon. There the diffusion's 0.2, 1.1, 5.6 and 0.1 days at T21's smallest scale act over 5.46,
30.05, 153.0 and 2.73 days, and the friction that PlaSim presets on the top two of ten levels, 20 and 100 days, over
546 and 2,732.

**What changes.** With `NDAMPTIME` 1 in `plasim_nl`, `readnl` sets the day of the conversion, `dampday`, to
`sidereal_day`, and each of the seven conversions divides `dampday` where PlaSim's divides `day_24hr`, so that each
rate is `sidereal_day`/(2π τ) and each time acts over τ. At the default, 0, `dampday` holds `day_24hr` and the model
converts by PlaSim's arithmetic. Under either setting `initpm` prints to `plasim_diag` the conversion's day and the
24-hour days over which each rate acts, `sidereal_day`/(2π × rate × `day_24hr`): the diffusion's at the smallest
scale, from its shortest time among the levels to its longest, the friction's and the cooling's at each level that
has them, and the sponge's. PlaSim's own line, "e-folding time for smallest scale", keeps the stated days under both
settings, and its line of the diffusion coefficient in m²/s, the rate times `ww` and the radius squared, follows the
rate. `readnl` stops the run on any value other than 0 and 1. The lab's writer sets the entry through
`switches.damping_times` (`lab/configs/exoplasim/defaults.toml`): `plasim`, the default under the opt-in rule for
each fix (`PLAN.md`), and `stated`. It writes `NDAMPTIME` where the run's series holds the patch and refuses `stated`
on a series without it. `derive.calendar` gives the factor `day_24hr`/`sidereal_day` by which the fix shortens the
time each damping acts over, 1.00275 on Earth's control, 0.97470 on Mars and 0.036601 on the Moon, with the departure
`sidereal_day`/`day_24hr` − 1, and registry entry A15 warns where a run keeps PlaSim's conversion and that departure
passes 10%, a proposed threshold about four times Mars's 2.6%; ExoPlaSim's runs take the registry's checks when plan
stage 8 builds them.

**The conversions the patch covers and those it leaves.** The search of 30 November 2026 read every use of
`day_24hr`, `sidereal_day`, `solar_day`, `TWOPI` and `ww` beside a time in PlaSim's sources and ExoPlaSim's additions:

| Time | Where | PlaSim's conversion | Patch 23 |
|---|---|---|---|
| Horizontal diffusion, `tdissd`, `tdissz`, `tdisst`, `tdissq` | `initpm` | `day_24hr`/(2π τ), a rate of the scaled time | Covered |
| Rayleigh friction, `tfrc`, as a namelist states it or as `readnl` presets it for ten and for twenty levels | `initpm` | The same | Covered |
| Newtonian cooling, `restim`, as `damp` | `initpm` | The same | Covered |
| Top sponge, `dampsp` | `readnl` | The same | Covered |
| A namelist's days made seconds | `dayseccheck`, and `readnl` for the sponge: × `day_24hr` where a value lies below the step's seconds | Days of 86,400 s | Left: the stated days are 24-hour days under both settings |
| The stratosphere's cooling, `taucool` | `gridpointd`: the physics' tendency per second, divided by `taucool` × `day_24hr` | Seconds, as stated | Left: its time acts over its stated days on every world |
| The nudging of the top level's temperature toward a climatology, `tnudget` | `miscini` (miscmod.f90): 2π × `tnudget`/`ww` seconds | The stated days counted as sidereal days, the same stretch by another form | Left: miscmod.f90 lies outside the series' six sources, `nudge` is 0 in every run the lab's writer writes, which states no entry of miscmod's, and a study that nudges can state `tnudget` times `day_24hr`/`sidereal_day` |
| The coupling time of PlaSim's paired runs, `synctime` | `readnl`: 1/(2π × `synctime`), added to the state at each step | A strength per step | Left: read only by the synchronisation of two instances (`mrnum` 2), which a single run never enters |
| The sea ice's and the slab sea's relaxation toward a climatology, `taunc` | `iceini`, `oceanini`: days × the 24-hour day that `seamod` hands them | Seconds, as stated | Left |
| The soil's and the vegetation's times, `tau_soil`, `tau_veg` | landmod: years of `m_days_per_year` 24-hour days | Seconds, as stated | Left |

**With patch 22's step.** Neither switch reads the other. A rate of the scaled time acts over `delt2` of that time at
each leapfrog step, so with `NDAMPTIME` 1 a time τ acts over τ seconds of the air's own clock. Under PlaSim's step
that clock advances `sidereal_day/ntspd` seconds in each step of the physics' `deltsec` (defect log A14), so by the
ground's and the Sun's clock τ then spans τ × `ntspd` × `deltsec`/`sidereal_day`, 9.0% more than τ on the Moon and
0.27% more on Earth's control. With `NDYNSTEP` 1 as well, the air's clock is the physics', and τ spans τ by every
clock in the model. The released pair, PlaSim's conversion under PlaSim's step, makes τ span τ × `ntspd` ×
`deltsec`/`day_24hr` by the Sun's clock, the stepped model day in 24-hour days, 29.79 τ on the Moon. On Earth's
control the suite reads the same seven rates under the stated lengths with either step.

**Verification.** The rules of each test run were fixed before it ran and stand whole in
`lab/validation/damping_times.json` with the runs, their times and the results; every run took T21, ten levels and two
processes, on the laptop under gfortran 13.3.0. None of these validates a climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-three to the pinned archive and finds
  the sources of `expected-series.sha256` under `LC_ALL=en_US.UTF-8`.
- **The source.** The patch declares, reads and broadcasts `NDAMPTIME` once at a default of 0; `readnl` sets `dampday`
  on the two lines after `ww`, to `day_24hr` and, with the switch, to `sidereal_day`; each of the seven conversions
  stands once with `dampday` where the source before it holds the same line with `day_24hr`; the patch removes those
  seven lines, the last line of `plasim_nl`'s list and the argument of PlaSim's print of the stated time, and nothing
  else; and `taucool`'s, `synctime`'s and `dayseccheck`'s lines stay (`python/climate/tests/test_damping_times.py`).
- **Identity at the default.** On Earth's control over 96 steps, the folder written for the series of 22 gives the
  same output and restart under the builds of 22 and 23 patches, and so does the folder that states `NDAMPTIME` 0;
  with 1 the run ends in another state (`lab/tests/test_damping_times.py`). In test runs of 30 November 2026 the same
  three runs agreed byte for byte over three days of Earth's control from a cold start and over one model day of the
  Open Moon over its own surface at first-run calibrations (1,430 steps), with the hashes that patch 22's identity
  runs recorded for those cases, and on both a fourth run with `NDAMPTIME` 1 ended in another state.
- **The days each damping acts over, read from the model.** `initpm` prints them from the rates as converted, the
  arrays that `spectrald` then applies, and PlaSim's own line of the diffusion coefficient states the temperature's
  rate a second time. With the cooling's time set to 15 days on every level and the sponge's to 2 days, so that all
  seven conversions ran, four-step runs printed, to the six digits of each line: on Earth's control under PlaSim's
  conversion 0.199452, 1.09699, 5.58466 and 0.099726 days for the diffusion, 19.9452 and 99.726 for the friction,
  14.9589 for the cooling and 1.99452 for the sponge, each 364/365 of its statement; on the Open Moon 5.46433,
  30.0538, 153.001, 2.73217, 546.433, 2,732.17, 409.825 and 54.6433, each 27.3217 times its statement; and with
  `NDAMPTIME` 1 the stated 0.2, 1.1, 5.6, 0.1, 20, 100, 15 and 2 days on both. PlaSim's line printed 5.6 days in
  all four runs, and its diffusion coefficient went from 2.337 × 10⁶ to 2.330 × 10⁶ m²/s on Earth and from 6,343 to
  173,300 m²/s on the Moon, the rates' ratios to the four digits of the line. The suite repeats the readings on
  Earth's control, with patch 22's step as well, and on the Open Moon (`lab/tests/test_damping_times.py`).
- **Stability.** With the stated lengths, Earth's control ran 30 days from a cold start, its largest wind 72.0 m/s
  against the advective limit's 168.5 m/s, and the Open Moon two model days, 27.1 m/s against 45.96 m/s, and with
  patch 22's step as well 33.7 m/s, each with every field of its last output finite; under PlaSim's conversion the
  twins reached 75.8 and 27.4 m/s. The Moon's 33.7 m/s stood in one output of twenty, the fourteenth, where the same
  output held 27.1 m/s with this fix alone and 24.7 m/s with neither. At day 30 Earth's global mean surface
  temperature stood at 285.15 K with the fix and 284.94 K without, and the Moon's after two days at 248.62 K with the
  fix, 248.88 K with both fixes and 248.55 K with neither, differences of test runs from cold starts that size
  nothing. In all three Moon runs one record of the Sun's declination (code 52) at step 1,286 held a non-finite
  value, as in patch 22's test runs.

**Limits.**

- The fix's effect is sized on one climate, and it is large (below): on the Moon the fix strengthens the horizontal
  diffusion and the top levels' friction 27.3 times at once, three quarters of its cooling comes through the friction,
  and the climate follows the damping through the whole range between PlaSim's conversion and the stated times.
- The times themselves keep the values PlaSim's developers chose for Earth's T21 (defect log B36). With the switch
  on, the Moon's diffusion acts at those stated times on a sphere whose smallest wave spans 520 km against Earth's
  1,906 km, and B36's test, the four times multiplied by the radius ratio of 0.27, then runs with the switch on in
  place of a second factor on the times.
- By the ground's and the Sun's clock a stated time still runs 9.0% long on the Moon under PlaSim's step of the
  dynamics, which patch 22's switch removes.
- `tnudget` and `synctime` keep their conversions (the table above).
- The twin runs below took the fix through ten model years of the Open Moon from a restart written under PlaSim's
  conversion, on Terluna's fifteen levels with the lab's `TFRC`, and the suite's tests of the patch pass under gfortran
  15.2.0 on the compute machine (1,102 passed at `a0117bd`). Untested: a run of Earth past the test runs' 30 days; T42,
  whose shorter presets `readnl` sets before it reads the namelist and the same conversions then take; twenty levels,
  whose friction `readnl` presets after the namelist; the sponge and the cooling in a run that applies them (`NSPONGE`,
  `RESTIM`), beyond their printed rates; and single precision.

**The runs that sized the fix (30 November 2026).** The four runs described under patch 22, a baseline, each fix alone
and both, share one restart, one build and one process count (`lab/validation/twin_runs_a14_a15.json`). With the damping
times at their stated lengths the climate parted from the baseline's in the first year and kept parting: over years 6 to
10 the global surface temperature stood 7.5 K below the baseline's 303.96 K, and 8.8 K below in year 10, where the run
still cooled 0.44 K a year under a net loss of 2.9 W/m² at the top. Its column vapour was half the baseline's, 179
against 360 kg/m², its rain 19% less, its cloud cover 0.42 against 0.47, and the sunlight it absorbed 4.4 W/m² less. The
flow aloft nearly stopped: the largest zonal-mean wind fell from 22.9 m/s at σ 0.12 to 7.0 m/s at σ 0.21, the
root-mean-square wind on the top two levels from 5.8 and 18.9 m/s to 0.8 and 4.1, and the kinetic energy at σ 0.5 to 16%
of the baseline's, with 48% left in wavenumbers 15 to 21. The air cooled 13–16 K above σ 0.4 against 7.9 K at the lowest
level, and the surface at 86° N stood 4.8 K below the tropics', where the baseline held it within 0.7 K. At the turned
sea site the rain moved from the afternoon into the night, whose share of the lunar day's rain rose from 0.17 to 0.79;
by night B_L rose 3.7 K to −6.5 K and the lowest level's θe stood 2.7 K above its boundary layer's mean against the
baseline's 5.9 K. The run with both fixes followed the damping's, 7.8 K below the baseline, and the two fixes added
within the noise in the surface temperature, the rain, the evaporation, the cloud cover and the vapour; in the net
radiation at the top and in the largest zonal-mean wind the single effects' sum exceeded the pair's effect. The wind
peak of the two-day test stayed away: the largest wind of any output reached 58% of the advective limit with this fix
and 55% with both, in the first year, and 14–20 m/s afterwards, against 66% in the baseline.

**The follow-up: the fix's parts, where the runs settle, the spectra, the heat and a sweep (30 November 2026).** Eight
more runs from the same restart, build and process count took up what the four left open
(`lab/validation/twin_runs_a15_followup.json`; the rules' fourth to sixth amendments, research drive,
`agents/twin_runs/rules.md`). Each run that states other times was checked, before it started, against the model's own
print of the days each rate acts over.

*The two parts.* Two runs gave the fix to one part at a time, the other part's times stated 27.32 times longer so that
it acted as in the baseline. Over years 6 to 10 the friction alone, 20 and 100 days on the levels at σ 0.04 and 0.12,
cooled the global surface by 5.66 K, 0.76 of the fix's 7.46 K, and carried about four fifths of the change in the net
radiation at the top, the column vapour and the sea site's B_L, and all of the fall of the winds aloft, the
root-mean-square wind on the second level standing at 3.8 m/s against the fix's 4.1. The diffusion alone cooled the
surface by 0.58 K, carried 0.73 of the fall in cloud cover and about half of the fall in rain, left the large-scale
winds near the baseline's, and raised the largest wind of any output to 34.7 m/s, 76% of the advective limit. The two
parts add within the noise in the rain, the vapour, the cloud and the net radiation, and their sum falls 1.2 K short of
the pair's cooling.

*Where the runs settle.* Carried to year 30, the baseline levelled at 305.11 K over years 26 to 30 (standard deviation
0.05 K, net radiation at the top +0.14 W/m²), 4.2 K above Terluna's years 45 to 49. The run with the fix reached its
lowest yearly mean, 294.16 K, in year 23 and rose to 294.70 K in year 30, with +0.59 W/m² at the top over years 26 to
30, so it stands 10.5 K below the baseline and still adjusts by tenths of a kelvin. No output of either run held a
surface below freezing, snow or sea ice; with the fix the coldest surface of any output was 278.3 K, and the surface at
86° N stood 6 K below the tropics'.

*The spectra.* PlaSim's diffusion at T21 acts on wavenumbers 16 to 21 alone (`NHDIFF` 15, `NDEL` 2). Under PlaSim's
conversion, where it acts 27.3 times more slowly than stated, the kinetic energy of the output's fields at wavenumbers
18 to 21 stands at 0.51, 0.63 and 0.82 of that at 8 to 12 at σ 0.21, 0.44 and 0.86, and the humidity's variance at 1.52,
1.08 and 0.89, rising toward the truncation aloft, the mark of too little diffusion. At the stated times the kinetic
spectrum falls with a slope of −5.4 to −6.1 over wavenumbers 17 to 21 against −0.8 to −1.4 over 8 to 16, and the
humidity's variance at the tail stands at 0.05 to 0.19 of the middle's. The temperature's spectrum keeps a slope between
−1.3 and −1.6 in every run.

*The heat.* `mkdheat` returns the kinetic energy that the friction and the diffusion of vorticity and divergence remove,
the friction's as heat at each grid point and the diffusion's as heat spread over each level, under `NDHEAT` 1, the
model's default and these runs' setting; the diffusion of temperature and humidity removes no kinetic energy, and the
Newtonian cooling and the sponge are off. Sized from the output's interval means, a lower bound, the three remove 0.03
W/m² in the baseline and 0.12 to 0.17 W/m² with the fix, and the diffusion of temperature and humidity on sigma
surfaces, weighted by the surface pressure over the relief, changes the column's heat by −0.08 and by +0.27 to +0.37
W/m² with the fix. Against a change of 6.0 W/m² in the net radiation at the top and a feedback of 1.4 to 1.7 W/m² per
kelvin read from the extensions, energy dropped by the damping accounts for no real share of the cooling, which follows
the circulation that the friction stops.

*A sweep.* Four runs with every stated time multiplied by 13.66, 6.83, 3.415 and 1.708 join the baseline (27.32) and the
fix (1) in a series that halves. Over years 6 to 10 the global surface temperature read 303.96, 303.54, 302.51, 300.15,
297.90 and 296.50 K: every halving moved it, the first by less than twice s, and no range of the factor left the
temperature, the rain, the vapour or the winds level. The cloud cover, the net radiation and the sea site's B_L levelled
off from 3.4 times down, and the sea site's rain changed between 6.8 and 3.4 times from an afternoon rain (night share
0.12 to 0.22) to a night rain (0.74 to 0.84). By the rule fixed before the sweep, the kinetic spectrum keeps one slope
to the truncation at 13.7 times the stated times at all three levels and at 6.8 times at two of them, piles up at the
top level at 27.3 and falls off from 3.4 times down; the humidity's variance falls toward the truncation at every level
from 6.8 times down.

*What this left.* The climate of the lab's Moon follows a numerical setting through the whole range, most of it through
a friction whose 20 and 100 days are PlaSim's preset for the top two of ten levels and which acts here on the level
where the baseline's jet peaks. For the diffusion alone the spectra showed PlaSim's conversion leaving it too weak on
the Moon and, by the rule of one slope, times 7 to 14 times the stated keeping the spectrum's slope. That rule had no
Earth control beside it, and the next runs supplied one.

**A candidate setting and an Earth control (30 November 2026).** Two more runs tested the middle that the rule pointed
to (`lab/validation/twin_runs_a15_candidate.json`; the rules' seventh and eighth amendments). The candidate takes patch
23's conversion with the diffusion's times stated at 10 times their preset and the friction's at 27.32 times, so that
the friction acts as in the baseline. Over years 6 to 10 its global surface temperature stood 0.06 K from the
baseline's, inside the noise, with 2.5% less rain and a cloud cover 0.010 lower; the sea site's measures stayed inside
the noise and its rain stayed an afternoon rain. Its kinetic spectrum keeps one slope at the three levels, while its
humidity's variance still rises toward the truncation at σ 0.21 (tail ratio 1.14), so of the four statements fixed for
it beforehand the second fails.

The Earth control then changed what the spectra say. The lab's Earth control, PlaSim's own ten levels and settings from
a cold start, ten model years, gives over years 6 to 10 a kinetic spectrum that falls with a slope of −5.4 to −6.5 over
wavenumbers 17 to 21 against −1.7 to −3.7 over 8 to 16, with tail ratios of 0.06, 0.10 and 0.19 at σ 0.21, 0.44 and 0.82
and a humidity tail of 0.02 to 0.07; the numbers hold steady from the second year, while the control's surface still
warms. Where its diffusion times were chosen, then, this model cuts its last five wavenumbers as steeply as the Moon's
runs do at the stated times (−4.9 to −6.1), the single slope that the rule looked for is absent from the model at home,
and the candidate's −0.6 to −1.8 lies far from it. A second number agrees: the turnover time of the smallest wave, a/(21
u) with u the wind held in wavenumbers 16 to 21, over the time the diffusion of vorticity acts over reads 1.0 to 1.7 in
the Earth control, 1.1 to 1.9 on the Moon at the stated times, 0.11 to 0.14 in the candidate and 0.04 to 0.05 in the
baseline. The Moon's smallest waves are 3.7 times shorter than Earth's and their winds three to four times weaker, so
they turn over in about the same time, and the stated times meet them as they meet Earth's. That number was defined
after the Earth control's first year had been seen, and it stands as a supplement to the fixed readings.

The setting these runs support for the diffusion is therefore the stated times under patch 23's conversion, which the
follow-up's run with the fix given to the diffusion alone already holds: 0.58 K cooler than the baseline over years 6 to
10, cloud cover 0.435 against 0.473, 9% less rain, the sea site's rain still in the afternoon, and the largest wind of
any output at 76% of the advective limit against the baseline's 66%. The factor 0.27 of defect B36 supposed equal winds
on the two worlds. The friction stays without an anchor: every run that keeps the design climate near the baseline's
holds it 27.3 times weaker than its statement, which comes near leaving it out. Under either setting the design climate is to be locked again: the lab's GCM levels
at 305.1 K under Terluna's calibrations, and the stated diffusion moves it by about half a kelvin and the cloud cover by
0.04. The Earth control read here is a cold start whose climate still warms, on ten levels; a settled control would firm
the reading.

**Decided on 30 November 2026** (`PLAN.md`). The Open Moon's runs take the fix with the diffusion at its stated times
and the top friction stated at 546.4 and 2,732 days, 27.32 times PlaSim's preset, so that the friction acts as it did
under PlaSim's conversion; Titan's observed winds, which models reach only under weak dissipation aloft, concur in
direction by the sources read (`lab/design/gap_series.md`, section 4). The lab's writer states the friction through
a run's `top_friction_days`, and the Open Moon's study holds the setting as its run `design_corrected`
(`lab/studies/open-moon.toml`). The model's default stays PlaSim's conversion, and the paper's version 2 counts A15
among the released codes' defects. The friction keeps its want of an anchor on the Moon, which is stated wherever the
rain's timing over the sea is read.

**The configuration checked by one run** (`lab/validation/open_moon_corrected.json`; research drive,
`agents/open_moon_config/`, rules fixed beforehand with one amendment). The two decisions had each run alone beside
the twin runs' baseline, and one run then took them together: thirty model years written by the lab's writer from
the study's `design_corrected`, with the twin runs' recipe, from Terluna's state at year 49 on 4 processes of the
compute machine. Beforehand the whole suite passed there for the commit (1,164 passed, 2 skipped), the run's folder
differed from the scheme's own run's in `NDAMPTIME` and `TFRC` alone, and the model's print gave the conversion by the
sidereal day, the diffusion's four times as stated, the friction over 546.4 and 2,732 days and the scheme's three
switches. The run ended with no abort and every output finite. Its readings, each against the baseline's
year-to-year spread:

- **Its level.** The run is short of level at year 30. Its global surface temperature climbs from 302.9 K in year
  10 to 304.4 K over years 26 to 30, by 0.31 K across those five years, under a net gain of 0.68 W/m² at the top,
  where the baseline stands near level at 305.1 K. The line of its yearly net radiation on its yearly temperature,
  which the rules had fixed for the feedback, has a correlation of 0.06 and gives none. With the twin runs' feedback
  of 1.4 to 1.7 W/m² per kelvin, taken by an amendment made after the readings were seen, the run heads for about
  304.8 to 304.9 K, 3.8 to 3.9 K above the design's 301 K, which asks about 3% less absorbed sunlight, a sunlight
  scale of 0.908 to 0.913 where the design run has 0.938. That scale is an estimate on a borrowed feedback, in a
  series that lacks four parts of Terluna's physics, and runs to balance replace it.
- **Beside the baseline.** Over years 26 to 30 the run stands 0.71 K below the baseline, with 7.7% less rain, 10%
  less column vapour and a cloud cover 0.003 lower. Over years 6 to 10 the differences were 1.20 K, 10.6%, 14% and
  0.020, the run warming more slowly than the baseline.
- **Whether the two changes add.** Over years 6 to 10 the run's difference from the baseline stays within twice the
  noise of the sum of the two changes' own in the surface temperature (−1.20 K against −0.58 and −0.15), the cloud
  cover and the column vapour, and parts from it in the rain and the winds; 39 of 75 quantities add.
- **The turned sea site.** After midnight the run closes 104% and 73% of the gap to CM1's turned box in the
  vapour's fall and the lowest level's excess over years 6 to 10, and 44% and 47% over years 26 to 30, short of the
  column's mark of one half in the later period, where the run is warmer and moister. Its mixed layer stands 0.4 to
  1.4 km deeper than the baseline's in every quarter of both periods, the morning's lowest level 1.1 to 2.1 g/kg
  drier and above the box's, and the night's share of the rain is 0.08 to 0.10 against the baseline's 0.17 to 0.19
  and the box's 0.08.
- **The wind.** The largest wind of any output rises through the run from 66% of the advective limit in year 1
  to 82% in year 28, at σ 0.12 near 75° S, below the guard's 90% and above the baseline's 70% and the 76% of the
  stated diffusion alone.
- **The spectrum.** The kinetic energy keeps the cut of the stated diffusion, tail ratios of 0.09, 0.17 and 0.33 at
  σ 0.21, 0.44 and 0.86 beside the Earth control's 0.06, 0.10 and 0.19 and the baseline's 0.51, 0.63 and 0.82.

The run changes no sunlight scale and starts no relock. It is one realization from one restart, read on means over
143 steps, against one CM1 box forced by a climate one refit earlier.

**The column of PlaSim's physics** takes no counterpart of the switch. Its replay computes the physics' tendencies
alone, the damping acts in `spectrald`, and what the damping does reaches the column inside the dynamics' tendencies
that patch 21 hands it, whichever conversion the GCM ran with. The column's driver reads none of the seven times and
stops on `NSTRATOSPONGE` above 0 (`python/climate/gcm/plasim_column.f90`).

**Choices made in the fix,** where the defect log's proposal left them open:

- one day of the conversion, `dampday`, set once in `readnl` beside `ww`, with each conversion's `day_24hr` replaced
  by it, so that the seven conversions read alike; at the default the variable holds `day_24hr`'s value and each
  division returns PlaSim's bits, which the identity runs found;
- the stated days still made seconds with the 24-hour day, so that a namelist's days are days of 86,400 s under both
  settings and a study's times keep their meaning when it takes the switch;
- the days each rate acts over printed under both settings, and PlaSim's line of the stated time kept at the stated
  days, so that a run's log states the stretch under PlaSim's conversion and its absence under the fix;
- `tnudget` left where it is, miscmod.f90 lying outside the series' sources;
- the writer's setting a name of two values, `plasim` and `stated`, after `dynamics_step`'s `plasim` and `physics`;
- a proposed threshold of 10% for the registry's warning, where A14's is 1%: a damping time is a tuning value, PlaSim's
  own presets at T21 and T42 standing up to 7.4 times apart, while a step's length enters every tendency.

## The nonlocal boundary layer (patch 24)

PlaSim mixes its air in the vertical by a local diffusion (`vdiff`): at each interface the diffusivity is
l² |ΔV/Δz| F(Ri), with Blackadar's mixing length, the Louis–ECHAM stability functions and a least wind-speed
difference between levels, all three with Earth's values (defect log B32). The column's tests of 30 November 2026
found that longer lengths and a lower floor leave the Open Moon's sea column short of CM1's night boundary layer:
where the air is stable the local diffusivity stays small under any length (`lab/validation/column_mixing.json`).
Patch 24 puts beneath that diffusion a boundary layer whose diffusivity follows from the layer's depth and the
surface's fluxes: Holtslag and Boville's (1993) nonlocal profile as CAM3's technical description gives it (Collins
and others 2004, section 4.11), with the explicit entrainment flux of Hong, Noh and Dudhia's (2006) YSU scheme. It is
the scheme Terluna wrote for PlaSim and tested in single columns on 27 October 2026 (Terluna `domain/climate`
6d0c7077); the lab's patch carries Terluna's Fortran with two switches of its parts and a record of each column.

**The scheme.**

- **The depth h** comes from the bulk Richardson number between the lowest level and the levels above, in
  Vogelezang and Holtslag's (1996) form with `PBL_BU` u*² added to the shear. In unstable air the lowest level's
  virtual potential temperature gains the thermals' excess `PBL_B` (w′θv′)₀/w_m, and h is the height where the number
  reaches `PBL_RICRU`, 0, the inversion's base, as YSU sets it where the entrainment flux is explicit; in stable and
  neutral air the critical number is CAM3's 0.3 (`PBL_RICRS`). The depth is linear in the number between levels.
- **The velocity scales** come from u* and w* = ((g/θv)(w′θv′)₀ h)^⅓: w_m = (u*³ + `PBL_BETAM` ε κ (g/θv)(w′θv′)₀ h)^⅓,
  0.6 w*³ at the defaults, for momentum, and w_m/Pr for heat and vapour, the Prandtl number matched to surface-layer
  similarity at ε h (`PBL_EPS`, 0.1); in stable air u*/φ_h(z/L) with Pr 1.
- **The profile** K = κ w z (1 − z/h)² holds at the interfaces inside h, where the diffusivity is the larger of the
  profile's and PlaSim's local one. Above h PlaSim's local diffusion runs alone, with the run's own mixing length.
- **The countergradient flux** K γ, γ = `PBL_A` w* (w′c′)₀/(w_m² h), carries heat and vapour inside h in unstable
  air (`NPBLCG` 1).
- **The entrainment flux** at h is −`PBL_ENT` (θv/g)(w*³ + `PBL_ENTU` u*³)/h for θv, −0.15 of the surface's buoyancy
  flux in free convection (`NPBLENT` 1). Heat and vapour cross the interface between the two levels that bracket h
  at the velocity that flux sets over the jump of θv, at most (w*³ + 5 u*³)^⅓, each in proportion to its own jump,
  and the flux falls as (z/h)³ below.
- **The numerics** follow Holtslag and Boville's appendix B: the countergradient and entrainment fluxes enter as an
  explicit step on the state before `vdiff`'s implicit solve, each interface's flux leaving the layer above for the
  layer below, so the column keeps its sums of σ-thickness times temperature and vapour exactly as `vdiff` keeps
  them, and the solve then diffuses with the raised diffusivities. A vapour profile that the explicit step would
  leave negative anywhere keeps its own.

**What changes.** With `NPBL` 1 in `fluxmod_nl`, `vdiff` keeps the state it is about to diffuse, calls `pblnl` after
its local diffusivities and takes its tendencies of temperature and vapour against the kept state. `pblnl` forms each
column's kinematic surface fluxes from the fluxes `surflx` has just computed, `dshfl` and `devap` over the surface
air's density p_s/(R T_s) and, for the heat, the moist heat capacity `mkshfl` uses, takes u* from `dust3`, and hands
the column to `pblcol`, which is the Python copy `python/climate/gcm/pbl_scheme.py` step for step. Every statement
the patch adds to `vdiff` stands behind the switch; at the default, 0, the model computes PlaSim's numbers.
`fluxini` stops the run on any value of `NPBL`, `NPBLCG` or `NPBLENT` other than 0 and 1. `pblnl` leaves each
column's record of the step, twelve numbers (h, w*, w_m, Pr, the excess, the entrainment velocity, whether the air
was unstable, whether the vapour kept its profile, the inversion's interface, the surface buoyancy flux, u* and the
first depth), in a common block, `labpbl`, with a mark that the scheme ran. PlaSim reads none of it; the column's
driver writes it to `column_pbl` at each step (`plasim_column.read_pbl`), and takes it through the common block so
that the driver compiles and links on a series with the patch or without it.

The lab's writer sets the entries through `switches.boundary_layer` (`lab/configs/exoplasim/defaults.toml`):
`plasim`, the default under the opt-in rule for each port (`PLAN.md`), and `nonlocal`, with the two parts in
`[nonlocal_boundary_layer]` (`countergradient`, `entrainment`, both true). It writes `NPBL` where the run's series
holds the patch, the two parts with the scheme, and refuses `nonlocal` on a series without the patch. The eleven
constants keep `fluxmod`'s defaults; a study that changes one states it in `fluxmod_nl` itself.

**Gravity and the constants.** Gravity enters the scheme in four places, each by its physics: the heights of the
levels, R T_v/g in each layer; the surface buoyancy flux (g/θv)(w′θv′)₀; the bulk Richardson number; and the
entrainment flux's θv/g, which the g of w*³ cancels, so that the flux is a share of the surface's own. On one column
given in σ, h and every height go as 1/g, w*, w_m, Pr, the excess and the entrainment's flux of θv keep their
values, and the profile's diffusivity goes as 1/g (`python/climate/tests/test_pbl_scheme.py`). Every constant is a
pure number:

| Constant | `fluxmod_nl` | Value | Source |
|---|---|---|---|
| Thermals' excess b | `PBL_B` (patch 12) | 8.5 | Holtslag and Boville (1993), eq. 3.12 and A14, after Troen and Mahrt (1986) |
| Countergradient a | `PBL_A` | 7.2 | Holtslag and Boville (1993), eq. 3.10 and A14 |
| Surface layer's share of h, ε | `PBL_EPS` (patch 12) | 0.1 | Holtslag and Boville (1993), A13 |
| Unstable gradient constants | `PBL_BETAM` (patch 12), `PBL_BETAH` | 15, 15 | Dyer (1974), through Holtslag and Boville (1993), A6 and A8 |
| Stable gradient constant | `PBL_BETAS` | 5 | Holtslag and Boville (1993), A3 and A5 |
| Critical bulk number, stable; unstable | `PBL_RICRS`; `PBL_RICRU` (patch 12) | 0.3; 0 | CAM3 (Collins and others 2004, eq. 4.471); Hong, Noh and Dudhia (2006), A12 |
| u*² factor in the bulk number | `PBL_BU` (patch 12) | 100 | Vogelezang and Holtslag (1996), through CAM3 |
| Entrainment ratio; its u*³ factor | `PBL_ENT`; `PBL_ENTU` | 0.15; 5 | Hong, Noh and Dudhia (2006), A8 and A9, after Noh and others (2003) |

The equation numbers are those Terluna's module cites for each value; the lab checked the values against
Terluna's code, bit for bit, and has yet to read each against its paper.

Each was fitted to Earth's boundary layers, by observation or by large-eddy simulation, and none has a test at
another gravity; the registry's entry `exoplasim-nonlocal-layer-constants` warns where a run takes the scheme more
than 10% from Earth's gravity, a proposed threshold. The five constants of patch 12 also set the gust's depth where a
run takes Beljaars's gust, so a study that changes one changes both. One number in the code has a dimension and is
a guard, the least squared wind difference in the bulk number, 10⁻³⁶ m²/s², and von Kármán's constant is PlaSim's
0.4. The dimensional floors and caps that CAM's and WRF's implementations add to these schemes, on the
depth, the diffusivity, u* and the countergradient terms, are left out; Terluna's record lists them
(Terluna `climate/gcm/README.md`, "A nonlocal boundary layer for the Moon"), and the one cap kept is YSU's on the
entrainment velocity.

**Choices in the scheme's place in PlaSim.**

- The diffusivity inside h is the larger of the profile's and the local one, so the scheme can only add mixing to
  PlaSim's, and above h the local diffusion stands unchanged, with Earth's lengths and floor (B32) or a study's.
- The scheme takes the outer layer's velocity scales at every interface inside h, an interpretation of Terluna's:
  PlaSim's lowest interface stands 0.6 km up on the Open Moon's fifteen levels, at or above the surface layer's top
  (0.1 h) for any h below 6 km, where CAM3's surface-layer forms would be read far outside the range of their fit.
- Momentum takes the profile's diffusivity and no countergradient or entrainment flux, as in Holtslag and Boville.
- The surface fluxes are the step's own, which `surflx` computes just before `vdiff`; the gust of patch 12, which
  runs inside `surflx`, takes the fluxes of the step before.
- PlaSim's dry adjustment (`mkdca`) stays as it is.
- The two switches of the parts are the lab's. `NPBLCG` 0 takes the flux K γ off and leaves the Prandtl number,
  which holds the same constant, as the profile's own; `NPBLENT` 0 takes the flux at h off and leaves the depth's
  rule, with its critical number of 0 in unstable air.

**Verification.** Every whole-model run took T21 and two processes, on the laptop under gfortran 13.3.0. None of
these validates a climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-four to the pinned archive and finds
  the sources of `expected-series.sha256` under `LC_ALL=en_US.UTF-8`; `fluxmod.f90` becomes `7d0ec24094372bc6…`.
- **The source.** The patch changes `fluxmod.f90` alone and removes one line, the last of `fluxmod_nl`'s list, which
  it continues; it declares, reads and broadcasts each of its nine names once, with the defaults of the Python copy;
  and the statements it adds to `vdiff` are the kept state's declaration, the call behind `npbl == 1` and the two
  tendencies behind it (`python/climate/tests/test_pbl_fortran.py`).
- **The Fortran against the Python copy.** PlaSim's `vdiff` with the patch, compiled with ExoPlaSim's flags against
  a stub of PlaSim's module, gives the copy's tendencies of temperature, vapour and both winds to 10⁻¹⁰ of each
  tendency's scale on 24 columns, lunar on fifteen levels and on forty equal ones and Earth-like on PlaSim's ten,
  unstable, calm, windy, stable, neutral and nearly dry, at PlaSim's mixing length and at gravity's, with the scheme
  off, whole, without each part and without both; and the record it leaves in `labpbl` is the copy's to 10⁻¹⁰. The
  columns reach unstable air with and without u*, stable air, an entrainment flux and a kept vapour profile.
- **Conservation.** With the scheme whole and without each part, the Fortran keeps each column's sums of σ-thickness
  times vapour, temperature and each wind to 10⁻¹² of their content, and the copy keeps them on the scheme's four
  settings under upward, downward and no surface flux, its dissipation heating equal to the kinetic energy lost.
- **Limits of the forms.** In free convection w_m = 0.6^⅓ w* and Pr = a κ ε/0.6^⅓; with u* the scales follow
  (u*³ + 0.6 w*³)^⅓; in neutral air the profile is κ u* z (1 − z/h)² with heat's diffusivity equal to momentum's and
  h at the stable critical number; in stable air the scheme has no excess and no explicit flux; above h the
  diffusivities are `vdiff`'s own, bit for bit, and inside it at least those; and the entrainment's flux of θv at h
  is −0.15 of the surface's with the u*³ term (`python/climate/tests/test_pbl_scheme.py`).
- **The copy against Terluna's.** On Terluna's own 24 test columns at both mixing lengths, the copy returned every
  number of Terluna's module at 0800daaf bit for bit on 30 November 2026, 25,994 numbers with the local diffusion
  and the scheme; nine numbers of a written-out column are pinned in the suite at the Moon's gravity and Earth's.
- **Identity at the default, in single columns.** With `NPBL` 0 the patched `vdiff` prints every digit the `vdiff`
  of the series before it prints, on the 24 columns at both lengths and with the parts' switches either way.
- **Identity at the default, in the model.** On Earth's control over 96 steps, the folder written for the series of
  23 gives the same output and restart under the builds of 23 and 24 patches, and so does the folder that states
  `NPBL` 0; with the scheme the run ends in another state, and without its entrainment in a third
  (`lab/tests/test_boundary_layer.py`).
- **The column beside the GCM.** With the scheme on in Earth's control, the column of PlaSim's physics, compiled
  from the same series and given each step's state, gives every field of the GCM's physics bit for bit over three
  steps at rows from pole to pole, and writes the scheme's record of each step and grid point, with an unstable and
  a stable surface among them; with the scheme off in the column's namelist alone its physics leaves the GCM's and
  it writes no record (the same file).
- **The Open Moon.** Over its own surface at the Moon's gravity, the design settings ran 96 steps from a cold start
  with the scheme to their end, the floating-point traps armed, and ended in another state than the run without it
  (the same file).
- **The column's default.** Built from the series of 24 with the driver's new record, the unchanged column returned
  the stored replay's `column_output` of 29 November to the byte (sha256 `821fc699…`).
- **Under the second compiler.** The whole suite passed on the compute machine under gfortran 15.2.0 at the patch's
  tree, 1,146 tests, and a model year of the Open Moon at the default reproduced the build of 23 patches there
  ("The GCM run", below).

**The column's tests, 30 November 2026.** Under rules fixed beforehand (`lab/validation/column_nonlocal.json`, which
holds them whole; research drive, `agents/nonlocal_scheme/`), the column ran the warm lunar day of its forcing run at
the turned sea site with the scheme whole, without its entrainment, without its countergradient flux, as its profile
alone, and whole with gravity's lengths in the local diffusion, beside the unchanged column. The mark for proposing
a GCM run was set on the two measures on which every one of Terluna's CM1 sea boxes parts from the GCM in one
direction: a variant closes from one half to one and a half of the gap to Terluna's turned sea box after midnight in
the vapour's fall from 0.3 to 6.3 km and in the excess of the lowest level's θe over the boundary layer's.

| After midnight at the sea site | Vapour's fall, g/kg | Excess, K | Share of the gap closed: fall, excess | Mixed depth, km | Night's rain, mm/day |
|---|---|---|---|---|---|
| The column, unchanged | 5.25 | 5.25 | | 4.64 | 0.35 |
| The scheme whole | 3.88 | 3.02 | 0.85, 0.90 | 4.58 | 0.07 |
| Without the entrainment | 4.11 | 2.83 | 0.71, 0.98 | 4.56 | 0.07 |
| Without the countergradient flux | 3.80 | 3.11 | 0.90, 0.86 | 4.66 | 0.07 |
| The profile alone | 4.30 | 3.17 | 0.59, 0.84 | 4.64 | 0.07 |
| Whole, with gravity's lengths | 4.25 | 2.92 | 0.62, 0.94 | 4.54 | 0.07 |
| CM1, the turned box (the reference) | 3.64 | 2.77 | | 3.24 | 0.17 |
| CM1, the design years' box | 3.21 | 2.96 | | 5.02 | 0.22 |
| CM1, the DGW box | 0.23 | −0.73 | | 3.53 | 1.31 |
| CM1, the October box | 0.37 | 0.58 | | 6.48 | 1.56 |

- **The mark is met by night.** Every variant closes more than half of both gaps after midnight, the scheme whole
  85% of the fall's and 90% of the excess's. With the scheme the vapour of the lowest four levels, 0.3 to 4.2 km,
  stands at 13.80, 14.07, 13.88 and 13.48 g/kg, beside the turned box's 14.00, 13.82, 13.95 and 13.31 and the
  unchanged column's 14.51, 14.78, 14.38 and 12.82. The profile alone carries most of it; the entrainment adds 0.14
  of the fall's gap and the countergradient flux takes 0.05 from it. Against the design years' box the whole scheme
  closes 67% and 98%, and against the DGW and October boxes, whose vapour stays nearly uniform past 6 km, 27–28% of
  the fall and 37–48% of the excess. In the evening the shares against the turned box are 33% and 37%.
- **By day the scheme mixes the lowest levels past CM1's.** In the morning the vapour at 0.3 km falls from the
  unchanged column's 14.20 g/kg to 11.39, where the turned box holds 14.15, the excess from 7.43 K to −0.06 K
  against the box's 5.38, and the fall to 6.3 km from 5.73 to 2.11 g/kg against 4.30, shares of 3.7 and 2.5 of
  gaps the mark would have closed at 1; in the afternoon the excess goes from 4.51 to 0.75 K against 4.05 and the
  fall from 3.22 to 1.75 g/kg against 2.93. The scheme's own depth stands at a median 2.8 km in the morning and
  2.6 km in the afternoon, above CM1's 1.9 and 1.7 km, and on fifteen levels the interface at 1.8 km lies inside it
  at 89% and 64% of the outputs, so the levels at 1.2 and 2.5 km, the second of whose layers reaches 3.3 km, mix
  with the lowest: the column holds 11.5 g/kg at all three in the morning, where CM1's vapour falls from 14.4 to
  12.9 and 11.8. Against the unchanged column the scheme whole leaves seven of the fourteen day quantities of the
  replay's check outside their tolerances, and each variant six to eight.
- **The rain.** The convection scheme, which fires in two events of the unchanged column's evening (0.48 mm/day
  over the quarter), fires in none under any variant, as under the stretched lengths of the B32 tests, and the
  night's rain falls from 0.35 to 0.07 mm/day, past the turned box's 0.17; the day's stays at 0.63–0.71 mm/day.
- **The scheme's record.** The sea's surface is unstable at every step of the lunar day. The depth's median is
  4.9 km in the evening and 4.4 km after midnight, with w* 0.5–0.6 m/s and an entrainment velocity of 0.6–3 mm/s.
  After midnight the profile's diffusivity for heat and vapour stands at a median 133, 180 and 62 m²/s at 0.6, 1.8
  and 3.3 km, where the column's local diffusion gives 175, 13 and 0.9 and CM1's effective diffusivity for vapour
  is 61 m²/s at 0.6 km and 4.2 at 3.3 km; at 5.2 km and above the interfaces lie outside h and the local 0.02 m²/s
  stands beside CM1's 2.0. The explicit step stays resolved: the entrainment velocity times the implicit step
  reaches at most 1.7% of the thinner bracketing layer at the 90th percentile of any quarter, and no step left the
  vapour its own profile.
- **A cloud-top term.** After midnight the scheme's depth reaches the top of the layer whose vapour the turned box
  keeps uniform, and the fall closes, so against that box these two measures call for no term driven from the
  cloud's top. The boxes whose night layers stand uniform past 6 km lie above the scheme's depth, the place where
  such a term would act, which agrees with Terluna's October test of the scheme against the October box.
- **The land site.** The unchanged column at the ground of Terluna's turned land box (7.85 S, 6.28 W; row 18,
  point 64) leaves the GCM in the afternoon beyond the replay's tolerances, its lowest level 2.3 g/kg moister and
  its boundary layer's θe 7.3 K higher, so by the rules the land case is unusable and no variant was read there.

**Limits.**

- A column under one-way forcing keeps the GCM's dynamics whatever its mixing does, and the forcing was computed
  with PlaSim's local diffusion; these are one lunar day's effects at one sea site, and a change of physics acts
  about 9% more strongly in this column than in the GCM (the column's limits, above). A coupled run alone can say
  what the climate does with the scheme, by night and by day.
- The day's result carries the grid: one interface, at 1.8 km, decides whether the layer to 3.3 km joins the mixed
  layer. A level set with more layers below 3 km, or a depth rule that tops the layer lower by day, would change it;
  neither is tested.
- The reference is one CM1 box of one realization, forced by Terluna's turned climate one refit before the forcing
  run's, and CM1's boxes differ among themselves in every measure but the direction of these two.
- The scheme is driven from the surface. Over land, in stable air and over ice its record is tested on synthetic
  columns and on Earth's control alone; the column's site was unstable throughout.
- The explicit step is bounded by the entrainment flux for heat and by YSU's cap on the velocity for vapour; where
  the jump of θv is small and the vapour's is large, the velocity at its cap could carry more vapour in a step than
  a layer holds, which the rule of the kept profile then stops. The column's steps stayed far from it.
- Untested: T42 and other level sets in the model; the scheme with Kuo's convection in a climate, with patch 22's
  step or with the stated damping times of patch 23; a restart across a change of the switch; and a run to
  balance.

**The GCM run, 30 November 2026.** The met mark sent the scheme to the GCM (`PLAN.md`). Under rules fixed
beforehand (`lab/validation/gcm_nonlocal.json`, which holds them whole; research drive, `agents/nonlocal_gcm/`), two
runs of the twin runs' recipe started from Terluna's year-49 restart on one build of the series of 24, fifteen levels
and four processes of the compute machine: `pbl_base` with `NPBL` 0 and `pbl_nonlocal` with the scheme whole, under
PlaSim's step and PlaSim's conversion of the damping times. They are sensitivity runs of one model from one restart,
read over years 6 to 10 against the baseline's year-to-year spread s, an effect standing above 2 s.

- **The default over a model year.** `pbl_base`'s first year gave the twin runs' `base` year 1, built from the series
  of 23, byte for byte: the raw output, the restart and the ice's and the sea's outputs, over 17,160 steps of the
  Open Moon's design settings under gfortran 15.2.0. `pbl_base` stopped there and `base` is the baseline.
- **The column beside this run.** For the scheme's own depth, one further lunar day ran from the year-10 restart
  with every step's physics written out, and the column of PlaSim's physics, given each step's state, returned the
  GCM's physics bit for bit over its 1,430 steps at each of eight rows from 19° N to 19° S, with the scheme on.
- **The run.** Ten model years with no abort and every output finite; the largest wind of any output 29.1 m/s, 63%
  of the advective limit, against the baseline's 30.3 m/s. Beside the same load the scheme's first year took 248 s
  where the baseline's took 244 s.
- **The global climate stays the baseline's.** The global surface temperature stands at 303.80 K against 303.96 K
  (s 0.25 K), within the noise, with the net radiation at the top and the column vapour. The cloud cover rises from
  0.473 to 0.489, an effect, with 2.3 W/m² less sunlight absorbed and 2.1 W/m² less longwave lost; the rain and the
  evaporation rise 1.2%, marginal. The largest zonal-mean eastward wind falls from 22.9 to 21.7 m/s and the kinetic
  energy near σ 0.85 to 0.73 of the baseline's, each an effect.

| The turned sea site, years 6 to 10 | Baseline | Scheme | CM1, the turned box | Share of the gap closed |
|---|---|---|---|---|
| After midnight: the vapour's fall, 0.3 to 6.3 km, g/kg | 6.70 | 4.58 | 3.72 | 0.71 |
| After midnight: the lowest level's excess, K | 6.96 | 4.30 | 2.77 | 0.63 |
| After midnight: B_L, K | −10.8 | −9.9 | +1.2 | 0.07 |
| After midnight: the mixed depth, km | 4.30 | 4.83 | 3.24 | −0.49 |
| Evening: the fall; the excess | 4.67; 4.85 | 2.26; 2.49 | 2.62; 1.99 | 1.17; 0.82 |
| Morning: the fall; the excess | 6.04; 7.85 | 5.58; 5.85 | 4.33; 5.38 | 0.27; 0.81 |
| Morning: the lowest level's vapour, g/kg | 16.77 | 16.25 | 14.15 | 0.20 |
| Afternoon: the fall; the excess | 3.59; 4.74 | 2.65; 3.31 | 2.93; 4.05 | 1.43; 2.06 |
| Morning and afternoon: the mixed depth, km | 2.04; 2.43 | 2.86; 3.62 | 1.86; 1.58 | −4.4; −1.4 |
| Evening: the convective rain, mm/day | 0.54 | 0.09 | 0.22 (all rain) | |
| The lunar day's rain, mm/day; the night's share | 1.29; 0.17 | 0.68; 0.12 | 1.08; 0.08 | |

- **The mark is met in the coupled run.** After midnight the scheme closes 71% of the gap in the vapour's fall and
  63% in the excess, differences of 8 and 20 s. Its vapour stands at 16.55, 16.62, 16.58 and 16.03 g/kg from 0.3 to
  4.3 km, uniform within 0.6 g/kg as the turned box's 14.00, 13.82, 13.95 and 13.24 is, where the baseline's falls
  from 17.56 to 15.07; the whole profile stands 2.6 g/kg above the box's, the lab's GCM being 3.3 K warmer at its
  lowest level there than the box. Against the design years' box the night's shares are 0.63 and 0.67,
  and against the DGW and October boxes 0.33 to 0.42.
- **The column's two day effects stay away.** The morning's lowest level dries by 0.51 g/kg, marginal, and stays
  above the turned box's, where the column's dried by 2.8 g/kg to below it; the column held the dynamics'
  tendencies as the unchanged GCM computed them, and the coupled circulation is free to answer the mixing, which is
  the reading taken here of the difference (an interpretation). The evening's convective rain falls from 0.54 to
  0.09 mm/day, lower in each of the five years, within the noise of a baseline whose years run from 0.17 to
  1.34 mm/day.
- **The day's cost in the coupled run is the layer's depth.** The mixed layer deepens by 0.5 to 1.2 km in every
  quarter and stands 1.0 to 2.1 km above the turned box's; the morning's vapour falls 0.9 g/kg from 0.3 to 2.6 km
  where the baseline's and the box's both fall 2.6; and the afternoon's excess goes past the box's, 3.31 K against
  4.05, on a marginal difference. The scheme's own depth over the tropics' sea has medians of 3.1, 3.9, 3.5 and
  2.9 km through the four quarters, with the surface unstable at all but two of 341,770 values.
- **B_L stays.** The deep-inflow buoyancy moves by 0.9 K of a gap of 12 K: the scheme redistributes vapour within
  the boundary layer and leaves its mean θe, so the GCM's low buoyancy against CM1's, which the gap's readings found
  in the state, is beyond this scheme.
- **Over land the afternoon's rain halves.** At the ground of Terluna's turned land box the afternoon's rain falls
  from 30.8 to 15.8 mm/day, an effect of 5.4 s, and the lunar day's from 9.6 to 5.5 mm/day, while the afternoon's
  mixed depth rises from 1.7 to 3.0 km and the excess falls from 8.6 to 4.8 K. The same ground's CM1 box before the
  turn holds 19.3 mm/day, 1.5 km and 2.9 K, context from another latitude and climate. Over the tropics' land the
  surface is unstable at 64% and 54% of the day's values and 1 to 2% of the night's, where the depth's median is
  0.4 to 0.5 km.
- **Limits of the pair.** Neither run reached balance: the net radiation at the top stood at +1.2 and +1.4 W/m² in
  year 10 and the surface temperature's line rose 0.6 K across years 6 to 10 in both. The damping times are an
  open question since the twin runs (defect log A15), and this pair runs under PlaSim's conversion. The outputs are
  interval means ten times a lunar day; the scheme's depth comes from one lunar day of year 11; one restart and ten
  years give s four degrees of freedom.

**Decided on 30 November 2026** (`PLAN.md`). The scheme meets its night mark in the column and in the coupled run
and leaves the global climate within the baseline's noise, and it becomes a setting of the Open Moon's runs, beside
the corrected damping of patch 23's section: the Open Moon's study states both on its run `design_corrected`, and
the model's default stays PlaSim's diffusion alone. Its cost is a boundary layer deeper than CM1's in every
quarter, an afternoon excess past the turned box's, and half of the land site's afternoon rain, so a rule for the
day's depth and levels below 3 km stay on its list of tests. The registry's 10% threshold stays a proposal. The
run that checked the configuration is read in patch 23's section: with the corrected damping the scheme closes 104%
and 73% of the night's two gaps over years 6 to 10 and 44% and 47% over years 26 to 30
(`lab/validation/open_moon_corrected.json`).

## The equinox's regression (patch 25)

PlaSim places the Sun from two constants of a run, the mean longitude at the vernal equinox, `lambm0`, and the
longitude of perihelion from the equinox plus π, `mvelpp` (`radmod.f90`, `solang`, with `orb_decl` from CCSM, and
`gen_orb_decl` for the general Keplerian orbit). The equinox therefore keeps one place in the orbit, and the tilt's
seasons meet the same distance from the star in every year. That suits Earth through a run of decades, its
equinoxes regressing once in about 26,000 years. The Moon keeps Cassini's state 2: its spin axis precesses with its
orbit's node, once in 18.6 years, so its equinox regresses a turn in that time, the Sun's tilt seasons follow the
eclipse year, 346.6 days, and each pole has the summers nearer the Sun for half of every 18.6 years. With a held
equinox one pole has them throughout, as the south did in Terluna's turned design run until Terluna's patch of
8 November 2026 (`domain/climate` 39ac7f0c), which this port brings into the series.

**What changes.** With `PRECYEARS` other than 0 in `radmod_nl`, `solang` adds to both constants the angle the
equinox has regressed by since step `PRECSTEP0`, `precang` = 2π (`nstep` − `PRECSTEP0`)/(`PRECYEARS` ×
`n_steps_per_year`), a whole turn in `PRECYEARS` of the orbit's years, which PlaSim counts in `n_steps_per_year`
steps whatever the length of a run's output years. The mean anomaly, `lambm` − `mvelpp`, and with it the Sun's
distance, keeps the orbit's year, while the Sun's longitude from the equinox, and so its declination, gains a turn
each period. The general Keplerian orbit takes the angle on its perihelion's longitude. A period below 0 advances
the equinox. At the default, 0, `solang` hands `orb_decl` and `gen_orb_decl` copies of the orbit's own two
constants, so the model computes what it did before. The synthetic ozone's seasonal term (`mko3`, `NO3` 1), which
follows the orbit's year in PlaSim, follows the regressing equinox with the patch, by the same angle. As it reads
its namelist the root prints the period and the step it counts from to `plasim_diag`.

**The count through restarts and branches.** The angle is counted from a step, so a run that began the count again
at each start would set its equinox back: by 189° in Terluna's first branch from a regressing run, before Terluna
handed a branch its parent's first step through the namelist (43b14b38). In the lab's patch the model carries the
count. `radstop` writes the step as the record `precstep0` into each restart of a run whose equinox regresses, and a
run with a held equinox writes the restart it wrote before. `radini` resolves the count on the root. A stated
`PRECSTEP0`, from 0 up, stands. Left at its default, −1, a run from rest counts from its first step, and a restarted
run reads its restart's record, so that a restart and a branch keep the equinox regressing where the state left it.
A restarted run whose restart holds no record, the state of a run that held its equinox or of an earlier build,
stops in PlaSim's own `get_restart_real`, after a line of the patch's that names the remedy: such a run states the
step it counts from. The restart's own step gives a regression that begins unbroken at the branch, and another
model's count continues that model's Sun, as 2,934,936 continues Terluna's design run from its year-49 state.
`python/climate/gcm/precession.py` reads a restart's step and its count.

**The lab's settings.** `switches.equinox` is `held`, the default under the opt-in rule for each port (`PLAN.md`),
or `regressing`, with which the writer states `PRECYEARS` as the world's `rotation.equinox_regression_days` over
the orbit's sidereal year: 18.6126 for the Moon's 6,798.38 days. `[equinox_regression]` states `count_from`:
`state`, which leaves `PRECSTEP0` to the model, or a step. The writer writes `PRECYEARS` where the run's series
holds the patch, 0.0 for the held equinox, and refuses `regressing` on a series without it and for a world that
states no period. Registry entry B45 warns where a world states a regression of under
100,000 days, a proposed threshold, and the run holds its equinox.

**Where the port departs from Terluna's patch.** The statement of the angle and the two sums it enters are
Terluna's, and so are the two namelist names, so a run that states Terluna's two values has Terluna's Sun. Four
things differ:

| | Terluna's patch | The lab's patch 25 |
|---|---|---|
| The count | `PRECSTEP0`, 0.0 by default, stated by Terluna's runner for every run; a branch's from its parent's record | −1 by default: the model's own count, written into each restart and read from it; a stated step stands |
| The period's sign | Acts where `PRECYEARS` is above 0 | Acts where it is other than 0, so that a negative period advances the equinox |
| The default's arithmetic | The two calls take `mvelpp + precang` and `lambm0 + precang`, the angle 0.0 | The two calls take copies of the two constants, which the angle joins only where the period is other than 0 |
| The synthetic ozone | Keeps the orbit's year | Its season follows the equinox |

**The Moon's period, and its frame.** The world file states 6,798.38 days, Terluna's value (its
`geology/interior_sources.json`, `nodal_period`, a standard value), which Terluna's design run took. With the
sidereal year it gives a tilt's year of 346.633 days, where the eclipse year is 346.620 days. The eclipse year
comes from the sidereal year with 6,793.48 days and from the tropical year with 6,798.38 days
(`python/climate/tests/test_equinox_regression.py`), so the stated value is the node's period against the moving
equinox, and against the stars, the frame of PlaSim's sidereal year and fixed perihelion, the node turns in
6,793.48 days, the value PlaSim's sidereal year would call for. The difference is 0.013 days in each tilt's year,
0.26 days of the seasons' phase across a whole regression. It was accepted on 30 November 2026: the Moon's file
keeps Terluna's value, so that the lab's Sun is the design run's (defect log B45).

**What the patch leaves.** Fields prescribed by calendar month, a sea's or an ice cover's climatology among them,
keep the orbit's year; the lab's runs carry a slab sea and prescribe none. With `NFIXORB` 0 PlaSim computes Earth's
orbit from Berger's series, and the angle joins those constants as it joins a fixed orbit's; the lab's runs fix
their orbit (defect log A2). The Moon's monthly swing toward and away from the Sun is the Sun's distance, a
separate option of the scenario (defect log C22).

**Verification.** The tests are code checks; the runs below test the code's path and size one sensitivity, and
none is a statement about the Moon's climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-five to the pinned archive and finds
  the recorded digests.
- **From the sources** (`python/climate/tests/test_equinox_regression.py`). The patch touches `radmod.f90` alone and
  removes two lines of it, the two calls of the orbit, which it restates with its two locals. The period is 0 and the
  count −1 by default; a second statement of `radmod_nl` names the two entries and PlaSim's own statement stands; the
  locals take the orbit's constants and the angle joins them only where the period is other than 0; the count is
  read from a restart and written into one only inside the test of the period; and the module names no other
  module, so its build keeps its two prerequisites.
- **The copy of the orbit** (the same file, after Terluna's tests). It holds the fixed orbit's seasons, keeps the
  Sun's distance under the regression to 10⁻¹⁴, turns the tilt's seasons once in the tilt's year, hands the summers
  at perihelion from the south to the north in half a period, and turns the other way for a negative period.
- **Identity at the default, and the Sun under the regression** (`lab/tests/test_equinox_regression.py`, two
  processes, Earth's control with a regression of five days, the tests' own). Over 96 steps the folder written for
  the build of 24 patches gives the same output and restart under the builds of 24 and 25 patches, and so does the
  folder that states `PRECYEARS` 0; neither restart holds a count. With the equinox regressing the model prints the
  count from its first step and its restart carries it; its declination, written at every step, follows the copy
  of the orbit to 2 × 10⁻⁵ degrees while the held equinox's lies more than 10° away by the run's end, and its
  distance is the held run's to rounding.
- **The count through a restart** (the same file). A second day run from the first day's restart prints the first
  run's count, hands it on in its own restart, and continues the copy of the orbit counted from the first run's
  first step, where a count begun again at the restart would lie more than 10° away. A regressing run from a held
  run's restart, left to the state, stops with the patch's line and PlaSim's message in its output; stating the
  restart's own step, it runs, counted from that step.
- **The writer and the registry** (`lab/tests/test_exoplasim_files.py`, `test_registry.py`). `PRECYEARS` is 0.0 by
  default and 18.6126 for the Moon with the switch, `PRECSTEP0` appears where a step is stated, a series that stops
  before the patch writes neither, and the refusals hold; the registry's entry warns for the Moon with a held
  equinox and falls silent with a regressing one and for a world that states no period.
- **Under both compilers.** The whole suite ran on the compute machine under gfortran 15.2.0; the run tests of
  this patch also ran on the repository's machine under gfortran 13.3.0.
- **A model year at the default on the Moon** (`lab/validation/equinox_regression.json`; research drive,
  `agents/port7/`, rules fixed before any run). From Terluna's year-49 state on the turned surface, by the twin
  runs' recipe on 4 processes, a year of 17,160 steps on the build of 25 patches with every later switch at its
  default gave the raw output, the restart, the ice output and the sea output of the twin runs' `base` year 1, on
  the build of 23 patches, byte for byte: 128,180,720, 8,445,340, 105,999,360 and 44,166,400 bytes.
- **The Sun of a regressing run on the Moon** (the same record). With the Moon's 18.6126 years counted from step
  2,934,936, the first step of Terluna's regressing design run, the model printed that period and count and its
  fifth year's restart carries the count. Its declination by output, a mean over the 143 steps that end at the step
  each record's header states, equals the copy of the orbit to 2 × 10⁻¹² degrees in its first and its fifth year,
  where the held equinox would lie up to 2.95° and 1.54° away.
- **Sized on one climate** (the same record). Over five model years beside `base`, whose equinox the lab's writer
  held and so set back at its first step, the run with the regressing equinox stood within the noise: its global
  surface temperature differed by +0.003, +0.016, +0.053, −0.034 and −0.059 K in years 1 to 5, −0.006 K over years
  2 to 5 against a year-to-year spread of 0.25 K in `base`, and its rain by −0.018 mm/day, 0.7%, against a spread of
  0.024 mm/day. Both runs were still adjusting from Terluna's state. The regression therefore carries none of the
  4 K by which the lab's GCM runs warm under Terluna's calibrations; its effect is on the two poles' seasons, which
  these global means leave unread.

**Limits.** One restart and five model years, a quarter of a regression; the poles' seasons, the reason for the
port, are unread here and wait for the run with all four parts of Terluna's physics. The run tests take Earth's
control with a five-day regression, a setting chosen to move the Sun within two days. A run from a state without a
count states its step, and a wrong step sets the equinox at another place with no warning from the model. The
Moon's stated period is the node's against the moving equinox, 0.07% longer than its period against the stars.

## The cold cloud's factors (patch 26)

For cloud colder than `TICEOPT`, 235.15 K, the ice optics of patches 10 and 11 take two things from the model: the
layer's cloud water path, `dql` times the layer's mass, and the crystals' effective radius, `ice_radius` of the
layer's temperature. Both hold Earth's gravity. The water is PlaSim's diagnosed cloud water, CCM3's profile, which
under `cloud_water` `earth_path` (patch 02, defect log B12) gives each pressure Earth's in-cloud water path. The
radius is Kristjánsson and Mitchell's table, measured in Earth's cirrus (defect log B19). At a sixth of Earth's
gravity a layer of the same pressure thickness is six times as deep and its crystals fall more slowly, so the same
ascent leaves more ice aloft, in larger crystals.

**What changes.** `ZICEWF` and `ZICERF`, one value for each level and 1 by default, multiply what the two routines
of the ice optics take on that level: in `ice_cloud_sw` the radius, `ice_radius(T)` × `ZICERF`, and the water path,
inside its cap of 1,000 g/m², × `ZICEWF`; in `ice_cloud_lw` the water path × `ZICEWF` and the radius of Ebert and
Curry's grey absorption, 0.005 + 1/(`ice_radius(T)` × `ZICERF`) m²/g. The four statements are Terluna's (its edit
list of 20 October 2026). With every factor at 1 the model computes what the build before it did. The factors reach
the radiation alone: PlaSim's cloud water, its cover, which it diagnoses from the humidity, and its rain are as they
were. On the root `radini` stops a run whose namelist holds a water factor below 0 or a radius factor at or below 0.

**How the factors were made, in Terluna.** Terluna's `climate/gcm/cold_cloud.py` makes them from slabs of rising
air (its `atmosphere/snow/cirrus.py`), for the top three layers of a run:

1. Each layer's bounds come from the run's sigma levels and its mean surface pressure, and the temperature at its
   bottom from the run's mean temperatures, interpolated in ln σ: for `A28R_301k_s0897`, years 5 to 14, a surface
   of 117,476 Pa and 180.5, 208.2 and 233.8 K at the bottoms of the three.
2. A slab of air rises through the layer from ice saturation at its bottom, once at the Moon's gravity in the
   Open Moon's air and once at Earth's in Earth's, at the same pressure velocity and the same depth in pressure, so
   that it cools and condenses alike per kilogram on both worlds. The top layer's slab stops at its full level.
   Crystals freeze homogeneously on a haze of fixed number, grow by deposition under a coefficient of 0.5 and fall
   out; the slab has no aggregation, no heterogeneous nuclei, no waves and no ice falling in from above.
3. The central case of a layer takes the pressure velocity at which Earth's slab of 4 kPa holds the GCM's own water
   path there, 0.053 to 0.058 Pa/s, so that the factors start from the ascent PlaSim's Earth values stand for. The
   top layer's formula water exceeds what its air holds at ice saturation, so it takes the layer below's velocity.
4. The factors are the Moon's in-cloud ice path, the slab's mean ice mixing ratio times the layer's pressure
   thickness over g, and its effective radius, each over Earth's.

| Layer of ten levels, and of Terluna's fifteen | σ | Water factor (range) | Radius factor (range) | Ice lost to fall-out, Earth / Moon |
|---|---|---|---|---|
| 1 | 0 to 0.0766 | 6.089 (6.07 to 6.50) | 1.001 (1.00 to 1.00) | 0.8% / 0.02% |
| 2 | 0.0766 to 0.1616 | 36.61 (12.8 to 52.8) | 1.680 (0.98 to 3.05) | 97% / 30% |
| 3 | 0.1616 to 0.2601 | 42.07 (36.2 to 55.3) | 1.605 (1.44 to 1.79) | 98% / 92% |

The range is Terluna's: every slab of 2 to 8 kPa at pressure velocities within a factor of three of the central
one, the deposition coefficient at 0.1 and 1, and the haze's number at a fifth and five times
(`climate/results/gcm/cold_cloud_A28R_301k_s0897.json`, sha256 `db8132c9…`). In the top layer neither world's slab
loses its ice, and the factor is the gravity ratio, 6.04, to within 1%: the same mixing ratio over the same pressure
thickness weighs six times as much above each square metre. In the two layers below, Earth's slab loses nearly all
of its ice to fall-out and the Moon's keeps a part, in crystals 1.6 to 1.7 times as large, so the path grows 37 and
42 times.

**What is fitted, and on what.** The factors hold no constant of the model's; each is a ratio of two runs of
Terluna's slab model, and what they carry from Earth is that model's own: the haze's number, the deposition
coefficient and the crystals' fall law, with the slab's depth and the ascent taken at their central values. They
belong to one world's gravity and air, to the layers they were made for, and to the mean column of one run, a
climate near 301 K on ten levels. The lab takes them as a calibration, `Calibrations.cold_cloud`
(`worldlab.exoplasim.ColdCloud`), which states the factors with the sigma bounds of their layers;
`ColdCloud.from_product` reads Terluna's product and rounds its central factors to six places, as Terluna's runner
writes them into a run.

**The lab's settings.** `switches.cold_cloud` is false by default under the opt-in rule for each port (`PLAN.md`).
True writes `ZICEWF` and `ZICERF` on each layer the calibration holds and leaves the levels below at PlaSim's 1. It
is read with `ice_optics` on and is refused in a first run, without the calibration, on a series before the patch,
and on a run whose top half levels are other than the factors', each within 10⁻⁵ in sigma, the distance Terluna's
runner allows its products' single-precision bounds. Terluna's three layers bound the released model's ten levels
and Terluna's fifteen alike, the fifteen keeping the released model's six upper half levels. Two registry entries
come with the patch. `exoplasim-cold-cloud-earth` warns where a run takes the ice optics more than 10% from
Earth's gravity, a proposed threshold, without the factors. `exoplasim-cold-cloud-factors` asks for a refit where a
run takes the factors outside their calibration's envelope; the lab holds no envelope for that calibration yet, so
a run that switches the factors on states an override with its reason until stage 5 fits the lab's own.

**A world with other levels, another top or another gravity.** The factors are tied to their layers: a level set
with other top half levels needs factors made on those layers, since a layer's bottom temperature and pressure
thickness enter each slab. A higher or lower model top moves the first layer's bounds. Another gravity or another
air changes the fall speeds and the path's weight, and another climate the temperatures at the layers' bottoms. In
each case the factors are made again, by Terluna's tool until the lab holds one of its own, which needs Terluna's
slab model of cirrus, a tool the lab has yet to bring.

**Where the port departs from Terluna's patch.** The four statements are Terluna's, with its two namelist names.
The lab's patch reads the two arrays through a statement of `radmod_nl` of its own, so that PlaSim's and the
earlier patches' statements stand, and stops a run on a factor that is no positive radius or a negative water,
where Terluna's runner checks the product. In the writer the factors are a calibration that states its layers,
checked against the run's level set, where Terluna's runner takes the product's path.

**Verification.** The tests are code checks; the runs below test the code's path and size one sensitivity, and
none is a statement about the Moon's climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-six to the pinned archive and finds
  the recorded digests.
- **From the sources** (`python/climate/tests/test_cold_cloud_factors.py`). The patch touches `radmod.f90` alone and
  removes four lines of it, the four statements it restates with their factors. Both arrays are 1 on every level by
  default, named in one further statement of `radmod_nl` and broadcast once; each of the four statements stands
  once, in the routine it belongs to; the factors appear in no statement of the series besides these, their
  declaration, their check and their broadcast, so PlaSim's cloud water, cover and rain are untouched; and both
  routines run with the ice optics on alone, for cloud colder than `TICEOPT`. The check's message fits the 60
  characters that PlaSim's abort prints of one.
- **The longwave statement beside Terluna's product** (the same file). For each of the three layers the product
  states its run's water path and radius, the grey emissivity those give, and the emissivity under its factors. The
  patched statement, written in Python, returns the first with factors of 1 and the second with the product's
  factors, to nine places: 0.584 to 0.995, 0.266 to 0.999 and 0.296 to 1.000 from the top down. The factors
  therefore scale the path and the radius where the product's first-order estimate took them to act.
- **Identity at the default, and a thicker cloud** (`lab/tests/test_cold_cloud_factors.py`, two processes, Earth's
  control with the ice optics on and the tests' own `TICEOPT` of 400 K, under which the ice optics act on every
  cloud; two days from a state the test spins up for thirty). The folder written for the build of 25 patches gives
  the same output and restart under the builds of 25 and 26 patches, and so do the folder of the series of 26 with
  the factors off, which states none, and the folder that states a factor of 1 on each of the ten levels. With five
  times the water path and crystals half again as large on every level the run ends in another state, the air
  takes in less sunlight and sends less infrared to space, each by more than 1 W/m² in the global mean. A radius
  factor of 0 stops the run as it reads its namelist, with the patch's message.
- **The writer and the registry** (`lab/tests/test_exoplasim_files.py`, `test_registry.py`). With the switch on and
  Terluna's factors as the calibration, the released ten levels and the Open Moon's fifteen take the six entries
  Terluna's runner writes; with it off the namelist states neither name. The refusals hold: a series before the
  patch, the ice optics off, a first run, a missing calibration, and a level set with other top layers or fewer
  levels than the factors' layers. `ColdCloud.from_product` returns Terluna's product's factors and bounds and
  refuses another schema, a missing layer and a gap between layers. `exoplasim-cold-cloud-earth` warns for the Moon
  with the ice optics on and the factors off, and `exoplasim-cold-cloud-factors` holds a run that takes the factors
  until an override states its reason.
- **Under both compilers.** The whole suite ran on the compute machine under gfortran 15.2.0; the run test of
  this patch also ran on the repository's machine under gfortran 13.3.0.
- **A model year at the default on the Moon** (`lab/validation/cold_cloud_factors.json`; research drive,
  `agents/port8/`, rules fixed before any run). From Terluna's year-49 state on the turned surface, by the twin
  runs' recipe on 4 processes, a year of 17,160 steps on the build of 26 patches with the ice optics on and the
  factors off gave the raw output, the restart, the ice output and the sea output of the twin runs' `base` year 1,
  on the build of 23 patches, byte for byte: 128,180,720, 8,445,340, 105,999,360 and 44,166,400 bytes.
- **Twenty model years with Terluna's factors on the Moon** (the same record). Terluna's year-49 state was made
  with the factors on, so `base`, which the lab's writer ran without them, left Terluna's cloud at its first step,
  and the run that states them continues it: `ZICEWF` 6.088986, 36.612346 and 42.066985 and `ZICERF` 1.000651,
  1.680425 and 1.604935 on levels 1 to 3, the six entries of Terluna's design run's namelist, and no other
  difference from the folder of the year above. Global means, the run with the factors before `base`:

  | Years | Surface temperature, K | Net radiation at the top, W/m² | Rain, mm/day | Cloud cover | Column vapour, kg/m² |
  |---|---|---|---|---|---|
  | 1 | 300.91 / 301.52 | +0.08 / +4.86 | 2.006 / 2.317 | 0.366 / 0.488 | 288.7 / 289.9 |
  | 5 | 301.09 / 303.33 | +0.03 / +3.45 | 1.981 / 2.477 | 0.365 / 0.483 | 291.4 / 338.4 |
  | 10 | 301.28 / 304.25 | +0.30 / +1.18 | 2.007 / 2.560 | 0.363 / 0.468 | 296.1 / 371.5 |
  | 15 | 301.28 / 304.74 | −0.43 / +0.67 | 2.030 / 2.570 | 0.363 / 0.461 | 297.0 / 389.2 |
  | 20 | 301.29 / 305.00 | −0.23 / +0.08 | 2.028 / 2.576 | 0.362 / 0.454 | 296.5 / 399.8 |
  | 16 to 20 | 301.26 / 304.88 | −0.20 / +0.46 | 2.017 / 2.578 | 0.363 / 0.457 | 295.9 / 395.7 |
  | Difference over 16 to 20 (noise) | −3.62 (0.10) | −0.66 (0.28) | −0.561 (0.005) | −0.094 (0.002) | −99.8 (3.9) |
  | Terluna's years 45 to 49 | 300.90 | −0.09 | 1.944 | 0.378 | 292.2 |

  The noise is the standard deviation of `base`'s five yearly values over years 16 to 20; over its years 6 to 10,
  while it warmed faster, the same measure gives 0.25 K, 0.57 W/m², 0.024 mm/day, 0.005 and 9.8 kg/m². Every
  difference exceeds twice the noise of years 16 to 20, and all but the net radiation's exceed twice the earlier
  noise. The record holds every year.
- **Where the run heads** (the same record). With the factors the surface warmed 0.46 K in twelve years, to
  301.36 K, and then stood between 301.21 and 301.30 K through years 16 to 20, +0.03 K across them, with the net
  radiation at the top between −0.49 and +0.13 W/m², −0.20 in the mean: the run has levelled 0.36 K above Terluna's
  years 45 to 49. `base` was still warming, +0.22 K across the same years under +0.46 W/m².
- **How the thicker ice acts** (the same record). In the first year from the common state the air of `base`
  absorbed 22.2 W/m² more sunlight than the run with the factors and sent 17.4 W/m² more infrared to space, which
  left it +4.86 W/m² at the top where the run with the factors held +0.08, and that imbalance warmed it. Over years
  16 to 20 the run with the factors absorbs 25.2 W/m² less sunlight and sends 24.6 W/m² less infrared to space than
  `base`. The cover of the second level, where the water factor is 37, stands at 14% of the sky against `base`'s
  30%, the fall Terluna's own run showed there, from a third to a seventh; the top level holds 7% against 9% and
  the third 11% against 9%.
- **Beside Terluna** (the same record). Over years 16 to 20 `base` stands 3.98 K above Terluna's years 45 to 49
  and the run with the factors 0.36 K, so the factors remove 3.62 K of that distance, 91%; they remove 89% of the
  rain's, 0.634 to 0.073 mm/day, and 96% of the column vapour's, 103.6 to 3.7 kg/m², and carry the cover from 0.079
  above Terluna's to 0.016 below. A supplementary reading, made after those of the rules, sets the run beside the
  level `base` reached by its years 26 to 30, 305.11 K, the 4.21 K above Terluna that the twin runs' follow-up
  reports: the run with the factors stands 3.85 K below it, again 91%. Terluna's own test of the factors, twenty
  years from its 301 K design years, settled 2.8 K cooler with 19% less rain; the lab's pair differs by 3.6 K and
  22% in the rain. The 0.36 K that remains was left unseparated among the two parts of the design run's physics
  the series still lacks, Terluna's snow edits and its depth test in pascals, and the known differences of the
  lab's inputs, among them a sunlight at the top 0.070% above Terluna's, 0.13 W/m² of the 180 W/m² absorbed.
- **The committed code and the runs' build** (the same record, by an amendment to the rules made while the run
  was in its fifth year). The two runs took the build of the series at an earlier commit of the port, whose patch
  differs from this one in the text of its abort message alone, shortened since to the 60 characters PlaSim
  prints. The folder that this code's writer gives for the run with the factors equals that run's inputs byte for
  byte, and one model year on this code's build gave the run's first year byte for byte in its raw output,
  restart, ice output and sea output.

**Limits.** One restart, one model and one set of factors: Terluna's central values, taken as given, since the lab
has brought neither the slab model that makes them nor a test of it. They were made on the mean column of an
earlier run on ten levels (`A28R_301k_s0897`, years 5 to 14), and the design run lays them on fifteen levels, on
the same three layers at that later run's temperatures. In the two lower layers their ranges are wide, 12.8 to 52.8
and 36.2 to 55.3 on the water path, and the runs take the central values alone. PlaSim diagnoses its cover from the
humidity, and the cover's response to the thicker ice, which decides the sign of the factors' effect on the
climate, is the part of its own run that Terluna judges least certain; the lab's run inherits it. The factors act
below `TICEOPT` alone, a step at 235.15 K in each layer's own temperature. The run test takes Earth's control with
a threshold of 400 K, a setting chosen so that every cloud takes the ice optics within two days. The lab holds no
envelope for the calibration, so the registry holds each run with the factors until an override states its reason.

## The longwave correction's exponent (patch 27)

Patch 09 applies each row of `lwcorr.dat`, a layer's or the ground's extra escape to space over land or over sea,
times (T/T_ref)⁴, T the layer's own temperature and T_ref the row's temperature in the table. A table removes the
mean errors of the state it was fitted on, and on another state its rows change with that fourth power: fitted at
305.2 K and applied to states at 300.2 and 289.5 K of the same lunar configuration, the scaled rows leave 6.0 to
10.7 W/m² in the mean at the top, where rows fitted on the same state and held fixed leave 1.5 to 1.9 W/m²
(`lab/design/gap_series.md`, section 25; `lab/validation/longwave_correction_form.json`, a calculation on stored
columns). The patch lets one build run either form, so that a run can test the rows held fixed.

**What changes.** `NLWCEXP`, an integer of `radmod_nl`, 4 by default, is the power of each temperature ratio in
the two statements of `lw_correction`, the ground's and the layers': (T/T_ref)ⁿ with n = `NLWCEXP`. At 4 the
routine computes what patch 09's does. At 0 each ratio's power is 1, so each layer and the ground send the row
that `lwcorr.dat` states, and the table's sum leaves the top of every column whatever its temperatures; the
routine still forms each ratio, so the table's third row, the temperatures, holds values above 0 K as before.
Values of 1 to 3 scale the rows with lower powers. The
entry is read with `NLWCORR` 1 and idle without it. `twilight_lw`, the curved air's escape of patch 07, keeps its
fourth power, and patch 09's file is unchanged, so every build of the first 26 patches keeps its sources. On the
root `radini` stops a run whose namelist states a value below 0 or above 4, with the correction on or off.

**An integer.** Under gfortran the literal 4 of patch 09 compiles to two multiplications, (x·x)·(x·x), and an
integer exponent to the library's power by repeated squaring, which at 4 forms the same two products, so the
default returns patch 09's bits, which the tests below hold. The forms that the reading of section 25 compared
are the integers 0 to 4, and its bound at the top holds up to an exponent of 0.19, so 0 and 4 are the values a run
takes; a real exponent would serve values that no finding asks for, through another power routine.

**The lab's settings.** The exponent is a field of the longwave calibration, `worldlab.exoplasim.Longwave.exponent`,
4 where a calibration states none: a table belongs to the exponent it was fitted with, and the fit tool's product
states it in its `calibration` (`python/climate/gcm/longwave_fit.py`, `--exponent`). The writer states `NLWCEXP`
in `radmod_namelist` where a run reads the correction under an exponent other than 4, and the run's record then
holds it; at 4 it writes no entry, so the files of every run written before the patch stay byte for byte and a
build of an earlier point of the series reads a namelist of the names it knows. An exponent other than 4 is refused
on a series before patch 27, whose build would scale the rows with the fourth power. `lwcorr.dat` keeps its three
rows under every exponent. No switch is added, and the registry's entry `exoplasim-longwave-fit` names the entry.

**Verification.** The tests are code checks; the runs below test the code's path, and none is a statement about
a climate.

- **The patch applies.** `models/check_patches.sh` applies the series of twenty-seven to the pinned archive and
  finds the recorded digests.
- **From the sources** (`python/climate/tests/test_longwave_exponent.py`). The patch touches `radmod.f90` alone and
  removes two lines of it, the two statements it restates. The exponent is declared once, 4 by default, named in
  one further statement of `radmod_nl`, checked on the root after the namelist is read and before it is broadcast,
  and broadcast once; it appears in no other statement of the series; `lw_correction` is the earlier routine but
  for the two powers, and `twilight_lw` is the earlier routine. The check's message fits the 60 characters that
  PlaSim's abort prints of one.
- **The routine compiled alone** (the same file). `lw_correction` from the patched source, compiled against a stub
  of the module's arrays under ExoPlaSim's flags, in double and in single precision, on 48 columns of fifteen
  levels between 150 and 330 K: with the exponent unstated and with 4 stated it prints the upward and the net flux
  of the routine before the patch digit for digit, in 17 significant digits; at each exponent from 0 to 4 it
  returns what the off-line copy forms (`plasim_longwave.escape`, `with_escape`) within 10⁻¹¹ W/m²; and at 0 each
  column gives up its rows' sums from the ground upward, on those temperatures and on temperatures 60 K lower.
- **Identity at the default, and rows held fixed, in the model** (`lab/tests/test_longwave_exponent.py`, two
  processes, Earth's control with the correction on under a table of the test's own, 0.5 W/m² over land and 0.25
  W/m² over sea in each layer and at the ground at 150 K; two days from a state the test spins up for ten). The
  folder written for the build of 26 patches gives the same output and restart under the builds of 26 and 27
  patches, and so do the folder of the whole series, whose files are those of the series of 26 by sha256, and the
  folder that states `NLWCEXP = 4`. With the calibration's exponent at 0 the writer states `NLWCEXP = 0` and the
  run ends in another state. In the first step from the common state the net infrared at the top under rows held
  fixed stands below the run without the correction by 5.5 W/m² over land and 2.75 W/m² over sea, each column's
  rows' sum as the copy forms it, within 0.001 W/m², and under the scaled rows by more than 1.5 times that on
  every column. An exponent of 5 or of −1 stops the run as it reads its namelist, with the patch's message.
- **The copy, the fit and the writer** (`python/climate/tests/test_plasim_longwave.py`, `test_longwave_state.py`,
  `test_longwave_fit.py`; `lab/tests/test_longwave_calibration.py`, `test_exoplasim_files.py`). The copy takes the
  exponent in `escape` and in a run folder's settings; the reader of a run's state returns the surface
  temperature from code 107 under each exponent; the fit returns, under each exponent from 0 to 4, the table whose
  terms made the errors, and at 0 its rows are the mean errors; the product states its exponent; the writer
  states `NLWCEXP` at 0 to 3, leaves it out at 4 on every point of the series, and refuses it before patch 27.
- **A model year at the default on the Moon and on Earth** (`lab/validation/longwave_exponent_patch.json`; research
  drive, `agents/longwave_exponent/`). On the compute machine, under gfortran 15.2.0 on 4 processes, the build of
  27 patches ran two stored first years again, each from the stored run's own input files, held to the hashes of
  its preparation, with no `NLWCEXP` stated: year 1 of the refit run, the lunar baseline configuration on fifteen
  levels from Terluna's year-49 state under the table of the power lay-out, and year 1 of the fixed-sea Kuo run of
  Earth's control under its fitted table, from a cold start. Each gave the stored year's mean output, end restart,
  ice output and sea output byte for byte: 128,180,720, 8,445,340, 105,999,360 and 44,166,400 bytes on the Moon,
  and 329,626,600, 7,116,300, 108,372,480 and 45,155,200 bytes on Earth. Both stored years ran on builds of the
  first 23 patches, so the identity holds across patches 24 to 27 at their defaults.
- **A lunar year under rows held fixed, beside the copy** (the same record). The same lunar year with
  `NLWCEXP = 0` and hourly snapshots ran to its end in 182 s. On its 60 snapshots that hold their own step's
  humidity, 122,880 columns, the off-line copy under the run's exponent stands 0.0024 W/m² from the run's
  clear-sky net infrared at the top and 0.0010 W/m² at the ground in the area-weighted mean, and 0.0038 W/m² at
  the most among the means over every column, land and sea, within the 0.01 W/m² that bounded the earlier copy
  tests. On those states the table's rows sum to +1.67 W/m² where the same rows scaled with the fourth power sum
  to −2.93 W/m², and the copy under the exponent 4 stands 4.61 W/m² from the records at the top, so the test
  tells the two forms apart. The year's climate was left unread.
- **The fit tool beside the form reading** (the same record). On the stored columns of the three lunar states,
  `longwave_fit.fit` and `residual` at the exponents 0 to 4 return the mean residuals of
  `lab/validation/longwave_correction_form.json` on its 30 pairs, at the top and by layer over land and over sea,
  to that record's third decimal: 1.509 and 1.752 W/m² at the top for the rows fitted on the 305.2 K state and
  held fixed on the 300.2 K state, and 5.962 and 6.280 W/m² for the rows fitted there under the fourth power.
- **Where the tests ran.** The tests named above passed on the repository's machine under gfortran 13.3.0 and
  Open MPI 4.1.6, at the commit the record names; the whole suite had yet to run on the compute machine when the
  record was made.

**Limits.** The exponent is one integer for every layer, the ground, land and sea. The patch changes how a table
is applied and fits nothing: by layer neither rows held fixed nor rows scaled with the fourth power held within
2.5 W/m² on another of the three lunar states read in section 25, and rows held fixed keep the upper air's extra
cooling at its fitted size while that air cools. A table fitted under one exponent and run under another removes
no mean error; the writer takes both from one calibration, and a namelist edited by hand has no such guard. With
`NLWCORR` 0 a stated exponent is checked and unused. The model ran at 0 and at 4; the exponents 1 to 3 ran in the
routine compiled alone and in the tools. The lunar year under rows held fixed read a table whose ground term is
zero, so the ground's term at 0 is tested in the model by the run test on Earth's control alone. Each identity at
the default is one model year beside a year stored from a build of 23 patches, and the builds of 26 and of 27
patches stand side by side in the run test's two days.

## Local methane and nitrous oxide absorption in the warm Open Moon trial

The [15-layer trial module](trace_paths.f90) recalculates the incremental
infrared flux from the two gases on each column and radiation step. The
[earlier calculation](../../lab/design/open_moon_trace_gases.md) used the
same year 29 background absorption in every column. As the air became
moister, that approximation overestimated the contribution from the gas
pair. The [lab calibration](../../lab/worldlab/trace_paths.py) varies the
overlap of absorption bands with local air temperature, pressure and
humidity while preserving the cloud transmissions, source levels, black
surface and signs of the earlier increment.

### Build and controls

This experiment uses the archived, coupled ExoPlaSim build with the
[original path routine and atmospheric recorder](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/water.inc)
from Terluna. The standard 27-patch series stays unchanged. In a private
copy, compile the module before `radmod.f90` and link its object with the
model. Include [the trial adapter](trace_trial.inc) after `water.inc`
in `radmod.f90` and replace the call to `trace_flux(ztaucc0)` in `lwr` with
`trial_flux(ztaucc0)`. The adapter expects the clear diagnostic before
the normal call on every step, as in this experiment with `NDIAGCF = 1`.
The [compiled test](check_trace.f90) uses a small model state and a
substitute for the parent routine to verify the two branches.

With `trial_namelist` absent or `use_local = .false.` the adapter calls
the original routine, which reads `trace_table.dat` when present. To
activate the local treatment, omit the old table, supply `trace_fit.bin`
from the calibration and set the concentration at the beginning of each
year in `trial_namelist`. For the first year of the pair use

```fortran
&trace_trial
  use_local = .true.
  methane = 22.597321863140746
/
```

Use little-endian 64-bit reals, the archived sigma grid and the original
lunar gravity of 1.62421067065339 m/s². Each input specific humidity
must be below 1 kg/kg. Python checks this upper bound, while the native
module relies on its caller. Both treat a negative numerical excursion
as zero when computing vapour mass.

The binary input begins with
`WCPATH01`, the 15 layer thicknesses in sigma and their 15 centres, then
one record for each path from level i through j in increasing i and j
order. Each record contains eight means, eight inverse scales, three
vectors of 15 coefficients, three lower and three upper score bounds,
then five values for each integer source temperature from 140 to 330 K.
The five values are the mean emission difference, its three fitted
variations and the mean derivative per part per million of methane.
The adapter records the pressure, temperatures, humidities, cloud
transmissions and both flux increments of one column per process every
143 steps, with cumulative counts of paths on which a limit applied.

### Calibration and range

At 22.598 parts per million of methane and 0.10 parts per million of
nitrous oxide in dry air, integrate the loss in infrared transmission
along each of 120 paths for black sources at 5 K intervals from 50
through 400 K. Compute the methane derivative at the same temperatures.
The fit uses three singular vectors of the variation across profiles,
scaled by the mean curve between 140 and 325 K. A cubic spline supplies
the integer temperature knots, between which the model interpolates
linearly. It adjusts the mean curve to first order in methane within
22.59–22.61 parts per million.

The predictors are the logarithm of the vapour path, surface pressure,
mass-weighted mean air temperature, vapour-weighted means of sigma,
specific humidity and temperature relative to 270 K, the end-to-end
temperature difference and a measure of dryness. Adding 0.25 kg/m²
to the vapour path in the logarithm and the three denominators keeps
dry paths finite. The final predictor is the vapour path divided by
that same augmented mass. Each path uses its own regression of the
three scores on the eight standardised predictors and all six second-order
terms in the first three. The ridge penalty is 0.1 on each
coefficient except the intercept. Inputs are limited to four standard
deviations and scores to their observed ranges extended at each end
by 20% of the span. The calibration checks positive, increasing emission
over the full bounded range.

In the [tests](../../lab/tests/test_trace_paths.py), a linear source
with a different coefficient for every path permits an independent
sum at every interface. The compiled adapter also runs on synthetic
profiles with clear, opaque and partially transmitting clouds. On 80
reserved profiles from years 110–129, the root mean square error in
the change to outgoing infrared with the original cloud treatment was
0.019 W/m² against the recalculated paths. This checks the local
approximation in warm weather. The cold initial climate, a wider
methane range and the accuracy of the underlying cloud and spectral
physics require separate tests.

## Falling rain and snow (optional study after patch 27)

The [falling-water patch](patches/studies/falling-water.patch) records the
water crossing each layer in the precipitation routine `mkrain`. Apply
it at the package root with `patch -p1 -F0` after the lab series and
rebuild the model. The standard series stays unchanged. In the
`rainmod_nl` group of `rainmod_namelist`, `NFALLSTEPS` defaults to zero,
which disables accumulation and output. A positive integer gives the
number of precipitation calls per output mean. Use 1 for individual
steps or match the usual weather interval for a comparison. The last
block includes any remaining calls at shutdown.

Use a separate output folder for each restart. Each process creates a
new file `fall_<rank>.bin` on its first call and refuses to overwrite
an existing file. The [Python reader](../../python/climate/gcm/falling_water.py)
expects the lab's little-endian, double-precision build and equal latitude
bands per process. Its independent count of calls detects missing whole
intervals. For example, one replay year used 17,160 calls and a period
of 143. With the repository's `python/` on the import path, read all
intervals so that the trailing-record check runs.

```python
from climate.gcm.falling_water import intervals

for block in intervals("157", expected_steps=17160):
    print(block.first_step, block.steps, block.residuals())
```

Array order is level from the top, latitude from the north, longitude.
Rates are means in mm of water per 24 hours. Combine intervals in
proportion to their durations, especially across a partial final block.

| Field | Meaning |
|---|---|
| `sigma`, `height_m` | Pressure divided by local surface pressure at the model level and approximate height above the surface in metres, integrated hydrostatically with virtual temperature. |
| `rain_formed`, `snow_formed` | New precipitation in the layer, assigned to snow at or below freezing and rain above freezing. Suspended cloud water is outside this budget. |
| `melted`, `frozen` | Transfers after that initial assignment, including a possible second conversion at the surface. These fluxes exclude the initial freezing of a cold source. |
| `evaporated`, `sublimated` | Rain and snow returned to vapour within the layer. |
| `rain_out`, `snow_out`, `surface` | Fluxes across the layer's lower boundary after conversions and losses, and the sum of the two at the ground. |
| `vanished`, `vanished_step_fraction` | Water formed on calls with positive formation and exactly zero surface flux, averaged over all calls, and the fraction of all calls meeting that condition. Both arrays have one value per horizontal cell. |

The reader checks each phase layer by layer and the combined column,
with a default tolerance of 10⁻⁹ mm per 24 hours. A
[native column test](check_fall.f90) exercises the inactive default,
two phase changes in the last layer, complete evaporation and sublimation,
and a short final block. The [four-year replay](../../lab/design/falling_water.md)
also compares the independent surface diagnostics and successor restarts.
These tests check water accounting. The model takes precipitation
through a column within one call, so the output describes neither particle
trajectories nor the time of descent.

## Mixed cloud phase in individual columns (optional study after patch 27)

Applied after the lab series at the `exoplasim/` package root with `patch -p1 -F0` while remaining outside the
standard series, [the column experiment](patches/studies/cloud-phase.patch) lets an offline driver set `phase_trial`
in `radmod` when ice optics are enabled, keeping the two calibration factors at one. Its default of 0 retains the
existing temperature threshold, mode 1 applies the complement of the liquid fraction from
[IFS cycle 48r1, part IV, equation 7.6](https://www.ecmwf.int/sites/default/files/2023-06/Part-IV-Physical-Processes.pdf#page=115)
across the whole cloud (whereas the original relation described selected cloud sources), and mode 2 reads frozen
fraction from `supplied_ice` alongside positive effective ice radii in micrometres from `supplied_radius`, falling
back to the existing temperature table otherwise.

Assuming equal condensate path per cloudy area makes the ice mass fraction equal the ice share of cloudy area, so the
routine weights per-band solar reflectance, solar transmission, and infrared transmission by those area shares ahead
of layer coupling while omitting optical interaction between phases within a single cloud patch.

The patch check verifies the resulting source digest, a
[compiled layer test](../../python/climate/tests/test_plasim_phase_trial.py) checks the original threshold, pure
phases, a mixed layer, and supplied radii, and the [paired column results](../../lab/design/open_moon_trials.md)
separate phase, condensate path, and particle size while leaving coupled runs untouched.

## Coupled cloud columns under full light (optional study after both patch 27 and the phase trial)

Applied on top of the [phase trial](patches/studies/cloud-phase.patch) with `patch -p1 -F0` (both study patches
stay outside the standard series), [the coupled trial](patches/studies/cloud-column.patch) reads
`cloud_column.dat` on the first `radstep` call whenever present on every rank (retaining original radiation when
absent), requiring 15 levels, `NICEOPT=1`, unit `ZICEWF` and `ZICERF`, and active computed cloud optics
(`NCLOUDS=1`, `NSWRCL=1`, `CLGRAY` at or below zero, since prescribed optics bypass the calculation).

The [study input](../../lab/validation/open_moon_cloud_column.dat) starts with format version 1 and mode 2 (editable
to `1 1` for mode 1): both modes apply the mixed-phase fraction and an effective frozen radius derived from two
tabulated moments, with mode 1 retaining PlaSim's own in-cloud water whereas mode 2 replaces it for solar and
infrared radiation using saturation loss over local ascent scaled by a fitted retained fraction. Because `radstep`
restores the incoming water array before returning, cloud occurrence, precipitation, and restart water fields still
follow PlaSim's existing scheme while responding indirectly through altered radiative heating.

Its first 32 data rows tabulate retained fractions from 160 to 315 K in 5 K steps across six cloud fractions from
zero to one, and the next 713 rows tabulate frozen mass and its inverse-radius moment per gram of condensate across
31 temperatures (160 to 310 K) and 23 concentrations spanning 10⁻¹⁰ to 10 g/m³ in half decades; both tables use
bilinear interpolation clamped at the edges—in temperature and cover for retained fraction, and in temperature and
log concentration for the two moments whose ratio gives the effective radius in micrometres.

The patch check verifies each resulting source digest, the
[compiled column test](../../python/climate/tests/test_plasim_column_trial.py) checks both active modes, the default,
and array restoration against the [Python calculation](../../lab/worldlab/cloud_water.py), and the
[study](../../lab/design/open_moon_columns.md) evaluates the fitted fractions on fresh CM1 columns, noting that these
Open Moon level-set and cloud calibrations require fresh evaluation on other pressure grids or cloud regimes.

<a id="sea-exchange"></a>
## Sea exchange and thin ice (optional study following the cloud trials)

Applied at the same source root with `patch -p1 -F0`, [the sea patch](patches/studies/sea-exchange.patch) leaves the
original ocean and ice routines untouched whenever both activation files are absent. Placing `thin_ice.fix` activates
only the heat correction: below the 0.10 m ice skin threshold the skin calculation assigns the full atmospheric flux
to melt while the snow routine also adds the unused balance to conduction, so clearing the duplicate conductive input
ahead of the snow step counts the flux once (requiring interactive ice with skin temperature, snow, and zero flux
correction).

Placing `ocean.mode` activates the same thin-ice correction alongside flux exchange with
[MITgcm](../mitgcm/README.md), selecting open basins (0) or isolated water columns (1) on the 64 by 32 grid with
64-bit reals, a 1,800 s exchange interval, one ice step per exchange, freshwater freezing at 273.15 K, and zero flux
correction. Shortwave penetrates strictly through open water above freezing, leftover heat after ice phase change warms the top
water layer, snow and ice water-equivalent changes adjust the ocean's liquid supply, and atmospheric field 110
retains the nominal slab depth so mixing diagnostics use ocean temperature profiles directly.

The [native heat test](check_ice.f90) drives the patched routines with ±20 W/m² pulses, a snowmelt case, and a
solar-penetration check across the ice threshold, confirming that a 20 W/m² flux on 5 cm ice drove 40 W/m² of
melting or freezing originally against 20 W/m² after correction with a maximum residual below 3 × 10⁻¹³ W/m² across
all six conditions.

## Level sets (no source change)

PlaSim reads its half levels from the namelist under `NEQSIG` −1 (`SIGH`; `plasim.f90`, `initpm`), so a level
set for a world takes no patch: the lab's writer states the set in `plasim_namelist`, and the run's build
compiles PlaSim for the set's count. Terluna's fourteen and fifteen levels have the same form
(`climate/gcm/levels.py` at `39c5ee04`: three named sets, a run's entries and a restart's remap). The module
came over as `python/climate/gcm/levels.py`, with a rule that generates a world's set from its scale height in
place of the named sets (defect log B31).

**The setting.** A run's `levels` (`lab/configs/exoplasim/defaults.toml`) takes one of two forms:

| Value | The run's levels | Entries in `plasim_namelist` |
|---|---|---|
| A count, 10 by default | The released model's own, from PlaSim's formula | `NEQSIG` 0, as configure writes it |
| A table of `scale_height_m`, `upper` and `interfaces_m` | A set generated for the world | `NEQSIG` −1; the half levels in `SIGH`; in `TFRC`, in seconds, the Rayleigh friction of 20 and 100 days that PlaSim presets on its top two levels where it is compiled for ten |

A run's `top_friction_days` states the friction itself: `"plasim"`, the default, keeps the preset as the table
gives it, and a list of days of 24 hours from the top level down, 0 for a level without friction, goes into `TFRC`
in seconds on the released levels as on a generated set, with no friction below the levels stated
(`lab/worldlab/exoplasim.py`, `top_friction`; `lab/tests/test_exoplasim_files.py`). PlaSim reads `TFRC` after its
preset, so the stated list replaces it. The times act over their stated lengths under patch 23's `NDAMPTIME` 1.

A study supplies the table's three values for its world: the scale height at which the heights are counted, a
number of metres or `"scenario"` for the scenario's own at its reference temperature; `upper`, from 2 to 9, the
count of the released model's highest half levels that the set keeps; and `interfaces_m`, the heights above
the ground of the half levels below them, the highest first. The set's count is `upper` plus the heights plus
one. With the default the writer's files are those it wrote before the setting took a table.

**The rule** (`levels.generate`). The set keeps the released model's `upper` highest half levels in the doubles
the compiled model computes, puts one half level at each stated height, at σ = exp(−z/H) to four places, and
ends at the ground's 1. A height that falls on a released half level at four places takes that half level's own
double, so that a layer two sets share holds the same numbers in both. The heights are a world's layer
boundaries near its ground: the depth of its lowest layer, whose middle in σ is the level at which PlaSim takes
its surface fluxes, and boundaries through its boundary layer and its low cloud. The rule converts them at one
scale height, and a run's own temperatures set the heights its levels stand at. It refuses heights out of
order, a height at or above the lowest released half level kept, a height within the rounding of its neighbour
or of the ground, and a set that keeps fewer than the released model's two highest half levels, whose layers
take the friction.

**Terluna's fifteen levels for the Open Moon** are what the rule returns from Terluna's values
(`levels.TERLUNA_OPEN_MOON_LEVELS`): heights counted at 51 km, the released model's six upper half levels, and
half levels at 15.5, 11.5, 9.0, 7.0, 5.0, 3.1, 1.73 and 0.60 km, the seventh of them the released model's own
lowest. Terluna placed them by hand from its CM1 sea box, whose 6 km boundary layer and night cloud from 6.2 km
to tops at 7–8 km fall inside the released model's one layer from 6.4 to 13.7 km, and whose air at 50 m holds
1.4–2.3 kJ/kg more moist static energy than the released lowest layer, the ground to 1.73 km.

| | The released ten | The Open Moon's fifteen |
|---|---|---|
| Half levels, σ | 0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7651, 0.8816, 0.9666, 1 | 0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.9410, 0.9666, 0.9883, 1 |
| Full levels, km at 51 km | 166, 108, 79, 59, 42, 29, 18.2, 9.9, 4.0, 0.86 | 166, 108, 79, 59, 42, 29, 19.2, 13.5, 10.2, 8.0, 6.0, 4.0, 2.4, 1.16, 0.30 |
| Least share of mass a layer holds of the layer above | 0.39, the lowest layer's | 0.54, the lowest layer's |

The fifteen equal Terluna's at the four places it states them (`climate/results/gcm/levels_l15_test.json`), and
without the last height the same values give its fourteen. Two of the fifteen doubles, 0.3736 and 0.9666,
differ in the last bit from those that Terluna's runs state in `SIGH`: Terluna's module computes the released
formula with numpy's powers, and the lab keeps the doubles of the compiled model, which multiplies the powers
out, so that the layers a generated set keeps are the released model's own to the bit. The values are a record
that a study of the Open Moon states; counted at the scenario's own 52.4 km, the same heights give other half
levels, 0.9886 for the lowest.

**Earth.** In Earth's air at 288 K, H 8.43 km, the released ten put the lowest full level at 142 m under a
lowest layer 286 m deep, where the Open Moon's stand at 882 m and 1,779 m. The rule has nothing to add near
Earth's ground: it refuses the Open Moon's 600 m layer there, which is deeper than the released model's own,
and the Earth control keeps `levels = 10`, as `PLAN.md` decides for a world whose scale height is near
Earth's. Registry entry B31 warns where a run's lowest full level stands above 345 m at the scenario's
scale height (`exoplasim_lowest_level_m`): the Open Moon on the ten draws the warning, and on the fifteen, at
307 m, it falls silent. The threshold is provisional and of low confidence: it marks the tested range, 10% over
the highest such height run so far, the Open Moon's fifteen levels in Terluna's design runs, and it is to be
revisited when the automatic rule for the heights is designed (`PLAN.md`, "Decisions").

**What follows the count in PlaSim.** The friction's preset holds for ten levels alone (`readnl`), which the
`TFRC` entry replaces. `rainmod` presets `gamma` 0.007 for ten levels at T42 and switches the shallow
convection off for five at T21 (`rainini`), so the writer refuses a generated set of another count at T42 and
one of five levels at T21, unless the run states `switches.level_presets = "by_count"`: fifteen levels at T42 then
keep the `gamma` of 0.01 that fifteen keep at T21, which under patch 14 still sets the falling snow's sublimation. `radmod`'s presets by level count are idle in every run, since `radini` tests the
daily cycle's module default, on, before it reads the namelist. The reference temperature of the semi-implicit
scheme is 250 K at every level of every set, and the lowest layer's cloud threshold `RCRIT` takes the set's
count as its index.

**Calibrations by layer.** `twilight.dat` and `lwcorr.dat` hold one value for each layer, so the ledger and the
longwave correction state the half levels their rows are laid on (`Ledger.half_levels`,
`Longwave.half_levels`). The writer reads them on those half levels alone, each within 10⁻⁹ of the run's, and
on a generated set it refuses a calibration that states none. A calibration fitted on one set and read on
another lies outside its envelope (registry `exoplasim-longwave-fit`, `exoplasim-rain-births`).

**The ledger on a set** (`lab/worldlab/curved_air.py` over `python/climate/gcm/twilight.py`, since 10 December
2026; `lab/design/curved_air.md`). The lab computes a scenario's ledger with its own tools and files it as a
product of its store. `curved_air.ledger` lays that product on a run's level set and returns the writer's `Ledger`:
`levels_ledger` shares the ledger's terms by shell among the set's layers by their overlap in σ, as the ledger
shares them among the released ten; `table_terms` gives the curved light and the curved escape, with the shells'
widening in each layer's sunlight and escape in the `full` mode that Terluna's runs have read since 14 October
2026; and the two slant factors are those of the column the caller names, or the product's own where it states so.
For the Open Moon's cases the caller names the column at 294.9 K, whose factors their shortwave calibration was
fitted with, so the namelist's slant factors keep the values the runs of 10 December read. The lab's first
product, the Open Moon's at 301.0 K, stands within the tolerances of rules committed beforehand beside Terluna's
ledger on the same column (`lab/validation/curved_air_table.json`): every number of its table equals Terluna's at
the six figures the products keep, so the `twilight.dat` the writer forms from it is byte for byte the one those
runs read (sha256 a74f3d64…6646), an equality the rules asked of nothing. From the ledger in the lab's tree on the
released ten the writer returns the design case's table below within its seven figures. `infrared_terms` computes
the longwave rows anew from the line model for a column.

**The restart** (`levels.carry_restart`). PlaSim reads a restart by its records' names and takes each field at
the size of its own level count, so a restart from one set starts a run on another once it is carried there.
σ counts the air's mass, and the carry is a conservative remap in σ: each old layer's profile is reconstructed
linearly about its full level with the centred slope of its neighbours, and each new layer takes the mean over
its σ range. The surface pressure, and with it each column's mass, stays as it is, and each column keeps its
integrals over σ of vorticity, divergence, temperature and vapour, so its water and its enthalpy at a constant
heat capacity; kinetic and potential energy lie outside what it keeps. Shared layers are copied bit for bit,
and a restart carried onto its own set comes back byte for byte. The remap is one linear operator in the
vertical, so it acts on the spectral coefficients directly. Its slopes are unlimited, so a new layer's value
can pass its neighbours' where a profile bends sharply; the cloud cover is then clipped to 0–1 and the cloud
water to 0 and above, two fields that the radiation of the run's first step reads and `mkclouds` then computes
anew. A record sized like a field by level that the carrier's lists leave out stops the carry.

**Verification** (2026-11-11), by what each check shows:

- **The default writes what it wrote.** For an integer `levels` the writer states `NEQSIG` 0 and neither
  `SIGH` nor `TFRC` (`lab/tests/test_exoplasim_files.py`). In a single scratch run the working tree and the
  tree at `10bf621` wrote the same 114 files, byte for byte, for five runs on the released ten: Earth's
  control, the Open Moon's first design run, its longwave-and-ice run, one with the surface cloud's threshold
  and the gust, and the waterworld seed. The store's five ten-level builds were found under their keys.
- **The namelist's route is the released model's.** On Earth's control over two days (96 steps), the whole
  series' build gives the same output and restart, byte for byte, from the folder that leaves the levels to
  PlaSim's formula and from one that states the released ten as a generated set, through `NEQSIG` −1, `SIGH`
  and `TFRC`; the two folders differ in those three entries alone (`lab/tests/test_builds.py`). The test also
  pins the released half levels' doubles: in a single scratch run the same ten written with numpy's powers,
  which end one or two units of the last place away at 0.3736, 0.8816 and 0.9666, changed the output and the
  restart.
- **PlaSim on a generated set.** On Earth's surface under the Moon's gravity, the build compiled for fifteen
  levels runs two days from a cold start on the Open Moon's fifteen, under the floating-point traps ExoPlaSim
  compiles with; its output's header states fifteen levels and the set's half levels, and its diagnostic
  prints the set's full levels to eight places. A ten-level run's restart, carried onto the set, starts a
  fifteen-level run that counts its steps on from the restart's and ends in another state than the cold start.
  The runs test the code's path and no climate. In a single scratch run Earth's control at Earth's own
  gravity, where the fifteen's lowest level stands near 50 m, also ran two days from a cold start and from a
  carried restart.
- **The carry.** On that restart each spectral field keeps its column integrals within 10⁻¹⁰ of their size,
  the test's bound, and the restart carried onto its own ten levels comes back byte for byte. In Python the
  remap keeps column integrals to 10⁻¹¹ on random fields, reproduces linear profiles to 10⁻¹³, copies shared
  layers exactly, agrees with hand arithmetic on two layers split into four, and refuses a restart of another
  level count, an unknown field by level, a truncated file and an existing target
  (`python/climate/tests/test_levels.py`).
- **The rule.** `generate` agrees with hand arithmetic at a 10 km scale height, returns the released ten from
  their own heights at four scale heights, gives Terluna's fifteen and fourteen at the four places Terluna
  states, with the two last bits pinned, and refuses twenty-three malformed inputs (the same file).
- **Against Terluna's module**, in single scratch runs. On five pairs of Terluna's grids the lab's remap
  matrix, shared layers and a remapped field equal those of Terluna's module, run from a copy. With Terluna's
  doubles the lab's carrier turns Terluna's year-19 restart of `A28R_301k_cold` (sha256 `5a0f31f96382169a…`)
  into its carried fifteen-level restart byte for byte (`29343e47f9b681b9…`), each spectral field's column
  integrals within 3 × 10⁻¹⁴ of their size; with the lab's doubles the fields differ from Terluna's by at
  most 2 × 10⁻¹². There the clip moved the cloud cover's column sum by up to 0.010, against a typical 0.034,
  and the cloud water's by 2.0 × 10⁻⁷ against 4.3 × 10⁻⁷.
- **Terluna's runs** on its two sets are Terluna's (`climate/gcm/README.md` at `39c5ee04`, "Fourteen levels
  near the ground" and "Fifteen levels: a thin bottom layer"): its month trials cost 1.6 times a ten-level
  run's on fifteen levels; over two years each set moved the rain by time of day and the air near the ground;
  and its longwave correction fitted on ten levels left 6.4–8.8 W/m² by layer on the new sets. The lab has
  run none of them and has measured no set's effect on a climate.

**Limits.**

- The heights are the study's. Terluna's come from its CM1 boxes of the Open Moon; the lab has none for any
  other world, and no rule here chooses heights from a scale height alone.
- A set counted at `"scenario"` needs a stated reference temperature; a scenario whose temperature the
  fixpoint is to find states its scale height in metres.
- One scale height converts every height, so a run's levels stand off the stated heights by its own
  temperatures: on Terluna's sea box the fifteen's lowest level stands at 313 m, against 299 m at 51 km.
- The released half levels' doubles are those of gfortran's arithmetic at double precision on this machine,
  for ten levels. A build at single precision, or a compiler that fuses the formula's products and sums,
  computes other last bits, and the byte-for-byte test would show it.
- Each set takes its own calibrations: the longwave correction, the ledger's terms on its layers and the
  rain's births. The lab has fitted none on a generated set.
- Untested: a run past the tests' 96 steps on a generated set; a generated set with the gust, the similarity
  or the rain's drops switched on, and with the curved air's or the longwave's tables in the model; a set at
  T42 or above; ranks other than four; single precision; and a restart carried between two generated sets in
  the model, which the Python tests alone cover. The Earth control's test of a generated set is ahead and
  waits for the author's word.

**Choices made in the port,** where the lab's form differs from Terluna's:

- a rule and a study's values in place of Terluna's three named sets, with Terluna's values for the Open Moon
  kept as a record;
- the released half levels in the compiled model's doubles, where Terluna's module computes them with numpy's
  powers and its sets differ from the model's own by a last bit at 0.3736 and 0.9666;
- the refusals at T42 and at five levels, where Terluna ran T21 alone;
- the calibrations by layer keyed to stated half levels and refused elsewhere, where Terluna's runner also
  carried a ten-level correction and ledger onto a new set (`levels_product`); the lab lays or fits each on
  the run's own set, the ledger by `curved_air.ledger` since 10 December 2026;
- the carrier's horizontal sizes read from the restart's own `nrsp`, `nlat` and `nlon`, where Terluna's holds
  T21's 506 and 2,048, and a carried restart written to a new path alone;
- Terluna's command line, with its heights at 51 km, left there: the lab's runner will call the carrier.

## Settings that carry the Moon (no source change)

These go through ExoPlaSim's `configure` and namelists. Two of them avoid, by configuration, behaviour
that holds only on Earth; the defect or limitation stays in the released code for runs that leave them unset.

| Setting | Design value | Why |
|---|---|---|
| `fixedorbit=True` (`NFIXORB=1`) | | With the default, PlaSim replaces the configured obliquity and eccentricity with Berger's orbit of the Earth for its start year (1 AD: 23.695°, 0.0175). Avoidance by configuration |
| `runsteps` | 17,160 (12 model days of 1,430 half-hour steps) | Whole model days per year, so the ten output means of each model day fall at the same places every year. Under the synodic clock the Sun shifts 3.2° a model day against those means (12.1 lunar days in a model year), so day–night analyses sort the output by the Sun's position (corrected 2026-10-17; the earlier text said the means stay aligned with the Sun, which held under PlaSim's own clock). Avoidance by configuration |
| `CONVDAY`, `NSUNCLOCK` | 86,400 s, 2 | Patches 03 and 04 |
| `rotationperiod`, `synchronous` | 27.32166 d, False | The Moon turns once a sidereal month against the stars; the Sun's day follows from the year |
| `year`, `eccentricity`, `obliquity` | 365.25636 d, 0.016715, 1.5424° | The Earth–Moon system's orbit of the Sun; the lunar equator's tilt to the ecliptic |
| `radius`, `gravity` | 1,737.4 km, GM/R² = 1.62422 m/s² | ExoPlaSim takes the radius in Earth radii and multiplies by 6,371,220 m for the model and its postprocessor; Terluna's runner divided by 6,371,000 m, so PlaSim's `PLARAD` is 1,737,460 m, 60 m (0.0035%) long |
| Air | 121,590 Pa at the water level; O2 21,227 Pa, Ar/N2 as Earth's, CO2 400 ppm (`GASCON` 288.38) | Terluna's design air |
| Sunlight | TSIS-1 HSRS times the shield's transmission, a 5,772 K tail past the measured spectrum, times the sunlight scale (0.970 for the design case: `GSOL0` 1,198.2 W/m²) | Sets the total and the split between PlaSim's two solar bands |
| Surface | T21, 10 levels; 50 m slab ocean with sea ice; land albedo 0.2 (placeholder); `ozone=False` | The design case ran on the released ten levels; Terluna's later design runs take its fifteen ("Level sets", above) |

## The design case

[design_case/](design_case/) holds the namelists of `A28_corrected_970` (the design case since
2026-10-14: patches 01–08, the curved air and the gas bands on, 295.0 K over years 10–19) and of
`A28_corrected_970_lw_ice` (the same with patches 09 and 10 switched on, settling near 307 K), with
the `twilight.dat` and `lwcorr.dat` tables those runs read. Both ran the clear-sky diagnostic with the curved air's
terms, before Terluna's clear share and zero start, so the night's twilight counted twice in them (defect log C21),
as the lab's writer reproduces with patches 15 and 16 at their defaults.

`twilight.dat` holds, in order: the number of solar elevations; for each elevation (degrees) the
sunlight added to the ground and to each layer, top first, per unit sunlight at the beam; the extra
infrared each layer and the ground lose to space (W/m²); the temperatures that infrared is given at.
`lwcorr.dat` holds three rows of 11 values, the extra escape over land and over sea (W/m², top layer
first, ground last) and the temperatures they are given at. Both were written by Terluna's runner from
`climate/results/gcm/twilight.json` and `longwave_A28_corrected_970_heating.json` at 186b294. The lab's writer
returns each number of this `twilight.dat` within a part in a million from that ledger through
`twilight.table_terms` in the `full` mode (`python/climate/tests/test_twilight_levels.py`).

## Provenance of runs

[runs.json](runs.json) matches each Terluna GCM run to the state of this series it compiled, from the
source hashes the runner recorded: 32 runs reproduce a prefix of the series exactly (patches 01–02 for
the cloud-water bracket, 01–03 for the 28% seas and the dimming runs, 01–05 for the first corrected
design case, 01–08 for the current design case, 01–10 for the 307 K test). Two do not: `A_corrected_clouds`
compiled an uncommitted draft of patch 03 on 2026-09-25, whose committed form reproduces its first year
byte for byte (`regression_convday_on`), and `A28_dim5_moon_twilight` used a separate sunlight-only copy
of an early patch 07, stopped after four years. Eleven runs from before source hashing carry no record.
