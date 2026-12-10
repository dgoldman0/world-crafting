# Provenance

Everything here came from Terluna (github.com/dgoldman0/Terluna, commit 186b294, 2026-10-17, the same
state as the author's local checkout that day) or from its research drive, or was generated from them.
This file records each origin and hash; the upstream archives are pinned in `models/pins.sha256`.

## Generated patch series

The patch files were generated on 2026-10-17 by applying, one group at a time, the edit lists in
Terluna's runners to pristine upstream sources and recording each group's unified diff:

| Series | Generated from (Terluna 186b294) | sha256 (first 16) of that file |
|---|---|---|
| `models/exoplasim/patches/` | `climate/gcm/exoplasim_run.py`: `PATCHES`, `TWILIGHT_PATCHES` (with constants from `climate/gcm/plasim_ice_optics.py`) | 20457ad6dbf94453 (with c21af4d40819633b) |
| `models/cm1/patches/` (core, terrain, sea, twilight, earth-fall, Makefiles) | `climate/crm/cm1_run.py`: `MAKEFILE`, `PATCHES`, `TERRAIN_PATCHES`, `SEA_COLUMNS_PATCH`, `TWILIGHT_PATCH`, `EARTH_FALL_PATCH`, `optimization_patch` | c779ac6e6ac20f50 |
| `models/cm1/patches/elec/` | `climate/crm/cm1_elec.py`: `quiet_msz`, `PATCHES` | 2619025f7b0a647e |
| `models/swan/patches/` | `climate/waves/build.py` | 74afe80f1161372e |
| `models/cm1/patches/lab/` (written 2026-11-08, from Terluna `bdda5a07`) | `climate/crm/cm1_run.py`: `PBL_DENSITY_PATCH`, `GUST_PATCH`, moved behind namelist switches | c0337fc8be2635ac |
| `models/exoplasim/patches/12-surface-gust.patch`, `13-similarity-over-water.patch` (written 2026-11-11, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/gcm/surface_gust.py`: `GUST_EDITS`; `climate/gcm/surface_similarity.py`: `SIMW_EDITS`; `climate/gcm/pbl_fortran.py`: the declarations of the five constants the depth rule reads | fb163850a4aa62d0, b676096169aa7f25, 66a8edb841195d7e |
| `models/cm1/patches/lab/03-raindrop-limits-at-the-builds-gravity.patch`, `04-rains-fall-law-and-self-collection-for-the-world.patch` (written 2026-11-11, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/crm/cm1_run.py`: `RAIN_LIMITS_PATCHES`, `RAIN_LAW_PATCHES` | ba507fc66d1ea4fd |
| `models/exoplasim/patches/14-rain-from-drop-sizes.patch` (written 2026-11-11, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/gcm/rain_drops.py`: `RAIN_DROP_EDITS`, without the snow's edits of `climate/gcm/snow_sublimation.py` that the list joins to them | a5d32149f2a2c1e1 |
| `models/cm1/patches/lab/09-the-winds-own-nudging-and-the-inflow-of-the-reference.patch` (written 2026-11-16, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/crm/cm1_run.py`: `WIND_TAU_PATCH`, `WIND_ALOFT_PATCH`, `INFLOW_PATCH` | ba507fc66d1ea4fd |
| `models/exoplasim/patches/15-twilight-clear-share.patch`, `16-twilight-counted-once.patch` (written 2026-11-16, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/gcm/exoplasim_run.py`: `TWILIGHT_CLEAR_EDITS`, `TWILIGHT_ZERO_EDITS` | 8c326baeb689ee06 |
| `models/exoplasim/patches/17-wind-at-10-m.patch` (written 2026-11-16, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/gcm/exoplasim_run.py`: `WIND10_PATCHES` (`WIND10_MOD_EDITS`, `WIND10_FLUX_EDITS`, `WIND10_OUT_EDITS`) | 8c326baeb689ee06 |
| `models/exoplasim/patches/18-betts-miller-convection.patch`, `19-betts-miller-depth-test.patch`, `20-betts-miller-shallow-cap.patch` (written 2026-11-17, from Terluna `39c5ee04`, branch `domain/climate`) | `climate/gcm/exoplasim_run.py`: `SBM_EDITS` with `SBM_CODE`, `SBM_DEPTH_EDITS`, `SBM_CAP_EDITS`; one line of `climate/gcm/pbl_fortran.py`'s `DIAGNOSTIC_PATCHES` | 8c326baeb689ee06, 66a8edb841195d7e |
| `models/cm1/patches/lab/10-the-boxs-own-large-scale-vertical-wind-by-the-damped-gravity-wave.patch` (written 2026-11-17, from Terluna `39c5ee04`, unchanged at `29af5c16`, branch `domain/climate`) | `climate/crm/cm1_run.py`: `DGW_PATCHES` (`DGW_DECLARATIONS`, `DGW_BLOCK`, `DGW_INFLOW_SUMS`, `DGW_FLUSH`, `DGW_TABLE`, `DGW_HPBL`) | ba507fc66d1ea4fd |
| `models/exoplasim/patches/24-nonlocal-boundary-layer.patch` (written 2026-11-30, from Terluna `0800daaf`, the file as `6d0c7077` of `domain/climate` left it) | `climate/gcm/pbl_fortran.py`: `PBL_PATCHES` (`module_edits`, `VDIFF_EDITS`, `PBL_CODE`), without its `DIAGNOSTIC_PATCHES` | 66a8edb841195d7e |
| `models/exoplasim/patches/25-equinox-regression.patch` (written 2026-11-30, from Terluna `33652197`, branch `domain/climate`, the file as `73501abc` left it) | `climate/gcm/precession.py`: `PATCHES` (`EDITS`) | 59818919ec1adc1a |
| `models/exoplasim/patches/26-cold-cloud-factors.patch` (written 2026-11-30, from Terluna `33652197`, branch `domain/climate`, the file as `30842dd1` left it) | `climate/gcm/exoplasim_run.py`: `ICE_FACTOR_EDITS` | b7b0010f71016a30 |

The last twelve rows differ. Patches 01 and 02 of `models/cm1/patches/lab/` were written by hand on 2026-11-08 from
Terluna's edits at `bdda5a07`, with namelist switches added. ExoPlaSim's patches 12 and 13 were written on
2026-11-11 from Terluna's edit lists at `39c5ee04`, applied to the pinned `fluxmod.f90` without Terluna's
free-convection and nonlocal boundary-layer patches, which they follow there, and with the air's viscosity derived
in each column. Their routines, from `gustnl` through `simwcol`, equal those of Terluna's deployed `fluxmod.f90`
(research drive, `exoplasim-twilight/exoplasim/plasim/src/`, sha256 `0eadda0bb213cf83…`, read on 2026-11-11) but for
comment lines and the two viscosity lines. CM1's patches 03 and 04 were written on 2026-11-11 from Terluna's two edit
lists at `39c5ee04`, applied after the lab's patches 01 and 02, with the entries of `&param3` under Terluna's names.
The identifiers, the comments and the table's file name are the lab's, and the headers Terluna's lists set at the
top of `morrison.F` are left out. The code differs from the lists in two ways: the two mean fall speeds that rain's
collection of snow and graupel reads are set once in a level, where Terluna's list branches at each of four
statements, and the scheme stops on a `brkup_gscale` other than 0 and 1 and on a table of fewer than two rows or
with a step of zero or less, which the lists leave unchecked (`models/cm1/README.md`). In a single scratch run on
2026-11-11, one column of the patched scheme returned the fields of the `morrison.F` of Terluna's build
`moon_omp_rain_law_pbl_wind_gust_aloft_inflow` (research drive, `cm1/build/`, sha256 `79170284b1487597…`) to the bit
on 21 test columns under CM1's flags, at the defaults and with the Open Moon's settings. Patch 05 of the same
folder, the two factors on Morrison's autoconversion and accretion, is the lab's own, written on 2026-11-11 with
no Terluna source (defect log B38). Patches 06 to 08, which read the world's gravity, CO2 and O2, the soil's top
layer and the Sun's declination from the namelist, are the lab's own too, written the same day: Terluna compiles
one build for each world, and its macros, which core patches 01 to 03, 06 and 07 read, give the entries their
defaults (defect log B1, B8, B10). ExoPlaSim's patch 14 was written on 2026-11-11 from Terluna's edit list at
`39c5ee04` (commits `8e805f60` and `f5f767fa`), applied to the pinned `rainmod.f90` after patches 02 and 03. The
comments are the lab's and the namelist's six names Terluna's. Its five routines from `rdroptab` through
`rdropevap` equal those of Terluna's deployed `rainmod.f90` (research drive,
`exoplasim-twilight/exoplasim/plasim/src/`, sha256 `4b154f40d48ab708…`, read on 2026-11-11) in every statement but
two: the slope is read from `LOG(pn/pf)`, without a guard that the routine's first test makes idle, and the set-up
is called from `rainini`. The rest differs in form (`models/exoplasim/README.md`): the fall law is read from
`lab_rain_law.txt` in the run's folder, where Terluna's list writes the Moon's table into the module as parameters;
the defaults are Earth's rate, no density exponent and unset birth sizes, where Terluna's are the Moon's; `rdropini`
checks the settings and the table and stops on those the scheme cannot take; `mkrain` takes one widened condition
and one branch, where Terluna's list adds a block that repeats the saturation and the snow's sublimation; and the
snow's sublimation by its flakes, with its diagnostics, is left out. CM1's patch 09 was written on 2026-11-16 from
Terluna's three edit lists of its site boxes' nudging at `39c5ee04` (commits `238638f8`, `3dd0c96c` and `191d9675`),
applied after the lab's patch 08, with entries of `&param3` under the lab's names where Terluna's build read `var10`,
`var8` and `var7`; the comments, the identifiers and the rates' file name are the lab's. The code differs from the
lists in two ways: `solve3.F` relaxes the base-state and geostrophic wind on the wind's own time, where the lists
leave it on `lsnudge_tau` (defect log C25), and `param.F` stops the model on settings it cannot take, which the lists
leave unchecked. In a single scratch run on 2026-11-16 the large-scale nudging of the lab's `solve1.F` returned the
bits of that of Terluna's deployed build `moon_omp_rain_law_pbl_wind_gust_aloft_inflow` (research drive,
`cm1/build/`, `solve1.F` sha256 `75b558a8a40749f1…`) in 120 runs on test domains under CM1's flags and as many under
`-O3 -march=native`, its slots given the lab's values. ExoPlaSim's patches 15 and 16 were written on 2026-11-16 from
Terluna's two edit lists of its twilight at `39c5ee04` (commits `b73fa088` and `2762669e`), applied to the pinned
`radmod.f90` after patch 14, where Terluna's runner applies the first before its ice weights and cold cloud's
factors and the second after them. The namelist's two names and the statements are Terluna's, the comments the
lab's. The statements of `twilight_term`, `twilight_lw` and the end of `swr`, and the line of `lwr` that records each
layer's transmissivity, equal those of Terluna's deployed `radmod.f90` (research drive,
`exoplasim-twilight/exoplasim/plasim/src/`, sha256 `14b6e9ac17849cfd…`, read on 2026-11-16), comments aside.
ExoPlaSim's patch 17 was written the same day from Terluna's three edit lists of the wind at 10 m at `39c5ee04`
(commit `4318bf67`, the lists unchanged since), applied to the pinned `plasimmod.f90`, `fluxmod.f90` and `outmod.f90`
after patch 16. The namelist's name and the statements in `plasimmod.f90` and `outmod.f90` are Terluna's and equal
those of its deployed sources (research drive, `exoplasim-twilight/exoplasim/plasim/src/`, sha256
`4f73e21fe3980fe2…` and `1b105606c36ebf73…`, read on 2026-11-16), the comments the lab's. In `surflx` the lab
computes the wind in a loop of its own after the transfer's, where Terluna's lines stand inside it, and under the
similarity over ice-free water takes the similarity's roughness, where Terluna's take PlaSim's; elsewhere the lines
compute what those of Terluna's deployed `fluxmod.f90` (`0eadda0bb213cf83…`) compute, operation for operation.
ExoPlaSim's patches 18 to 20 were written on 2026-11-17 from Terluna's three edit lists of its simplified
Betts–Miller scheme at `39c5ee04` (the scheme of commit `2542b57`, the depth test and mixing of `91ab10d`, the cap of
`ea1b62f`), applied to the pinned `rainmod.f90` after patch 17, with the line of Terluna's
`DIAGNOSTIC_PATCHES` that completes diagnostic 16 in `mksbm`. The statements are Terluna's, the comments the lab's,
and the namelist's names Terluna's but for the depth test's, which the lab reads as a share of each column's surface
pressure, `DSIGDEEP_BM`, in place of `DPDEEP_BM` in Pa. The code differs from the lists in four further ways:
`mkdqtgp` is called for `NPRC` 1 and 2 where the lists call it for any value from 1, `mkshallow` keeps PlaSim's top
wherever the scheme's cap has no depth test to hold to, `rainini` stops on settings the scheme cannot take, and the
CAPE trigger and night switch that Terluna's design build compiled at their idle defaults are left out
(`models/exoplasim/README.md`). The statements of `mksbm` and `mkshallow` equal those of the design build's
`rainmod.f90` (research drive, `gcm-runs/A28R_301k_design_l15_snow_s934_weather_test/build/plasim/src/`, sha256
`b55e297f48e3a268…`, the source the design run's record names, read on 2026-11-17) but for those departures, and
`python/climate/tests/test_betts_miller.py` compiles both into one program and finds every digit the same. CM1's patch 10 was written on 2026-11-17 from Terluna's edit
lists of its damped gravity wave at `39c5ee04` (commit `c3898a7c`, the lists unchanged at `29af5c16`), applied after
the lab's patch 09, with entries of `&param3` under the lab's names where Terluna's build read `var9`, `var4`, `var5`,
`var6` and `var8`. The wave's statements are Terluna's, the comments, identifiers and record's name the lab's. The code
differs from the lists in four ways: the record writes each interval of the domain diagnostics at the step that ends
it and the run's last at its last step, with each interval's start and the table's moistening, where the lists wrote
an interval a step after its end and lost each segment's last (defect log C26); the boundary layer's mean depth is
taken in `cm1.F` from the depths a restart file keeps, summed over every rank, where the lists took it in `turb.F` as
the surface layer ran, over one process's columns; the wave runs with the inflow on or off, under its own floor
`lsw_base` and its own switch for the table's cut, `lsw_table_heat`, where the lists tied it to the inflow and read
the floor from the wind's `var8`; and `param.F` and the block stop the model on settings it cannot take. In a single
scratch run on 2026-11-17 the part of the lab's `solve1.F` from the large-scale nudging through the table returned the
bits of that of Terluna's deployed build `moon_omp_rain_law_pbl_wind_gust_aloft_inflow_dgw` (research drive,
`cm1/build/`, `solve1.F` sha256 `c723f391d1107582…`) in 72 runs on test domains, 36 under each of CM1's flags and
`-O3 -march=native`, its slots given the lab's values and its record left unwritten. ExoPlaSim's patch 24 was written
on 2026-11-30 from Terluna's edit list of its nonlocal boundary layer at `0800daaf`, applied to the pinned
`fluxmod.f90` after patch 17, where Terluna's list goes over its free-convection patch and before its gust. The
statements of `pblnl` and `pblcol` are Terluna's and the comments the lab's. The code differs from the list in five
ways: the switch is `NPBL` where Terluna's is `nlpbl`; the five constants that patch 12 declared for the gust's
depth are read from there, and the patch declares the other six; two switches of the lab's, `NPBLCG` and
`NPBLENT`, stand before the countergradient and the entrainment fluxes; `fluxini` stops the run on any value of
the three switches other than 0 and 1; and `pblnl` leaves each column's record, with two numbers more than
Terluna's ten, u* and the first depth, in a common block that the column's driver writes out. The Python copy,
`python/climate/gcm/pbl_scheme.py`, came the same day with its two tests (`python/provenance.json`); on Terluna's
own 24 test columns at both mixing lengths it returned every number of Terluna's module to the bit, with the
local diffusion and with the scheme, and the patch's Fortran agrees with the copy to 10⁻¹⁰
(`python/climate/tests/test_pbl_fortran.py`). The statements of `pblnl` and `pblcol` equal those of Terluna's
deployed `fluxmod.f90` (research drive, `exoplasim-twilight/exoplasim/plasim/src/`, sha256 `0eadda0bb213cf83…`,
read on 2026-11-30) but for those departures: the record's length and its two further numbers, the common block
with its mark, the first depth kept in stable air for the record, and the two switches' tests.

ExoPlaSim's patch 25 was written on 2026-11-30 from Terluna's edit list of its regressing equinox (`precession.py`,
`EDITS`, of 8 November 2026 at `39ac7f0c`, unchanged since), applied to the pinned `radmod.f90` after patch 16. The
statement of the angle and the two sums it enters are Terluna's, with its two namelist names; the comments are the
lab's. The code differs from the list in five ways: `PRECSTEP0` is −1 by default, under which a run from rest counts
from its first step and a restarted run reads the count from its restart, where Terluna's is 0.0 and its runner
states the step for every run; `radstop` writes that count into each restart of a run whose equinox regresses;
the regression acts where `PRECYEARS` is other than 0, so that a negative period advances the equinox, where
Terluna's acts above 0; `solang` hands the orbit copies of its two constants, which the angle joins only where the
period is other than 0; and the synthetic ozone's season follows the equinox. `python/climate/gcm/precession.py`
is the lab's file of the same name: the functions of the orbit and of the angle are Terluna's (`orbit_constants`,
`orb_decl`, `angle`, `sun`, `restart_step`), `angle` taking a negative period; the period, the tilt's year and the
reading of a restart's count are the lab's; Terluna's edit list, its runner's hand-over of a branch's first step
and its check of a run's `czen` stay in Terluna. Its tests of the orbit follow Terluna's
`climate/tests/test_precession.py` (sha256 `950fac26d7fa8da9…`).

ExoPlaSim's patch 26 was written on 2026-11-30 from Terluna's edit list of the cold cloud's factors
(`exoplasim_run.py`, `ICE_FACTOR_EDITS`, of 20 October 2026 at `f9994921`, unchanged since), applied to the pinned
`radmod.f90` after patch 25. The two declarations, the two broadcasts and the four statements of the ice optics are
Terluna's, with its two namelist names; the comments are the lab's. The code differs from the list in two ways: the
two arrays are read through a statement of `radmod_nl` of their own, where the list adds them to PlaSim's
statement, and `radini` stops a run whose namelist holds a water factor below 0 or a radius factor at or below 0,
a check Terluna leaves to its runner's reading of the product. The factors stay
Terluna's product (`climate/results/gcm/cold_cloud_A28R_301k_s0897.json`, sha256 `db8132c9a5448fae…`, made by
`climate/gcm/cold_cloud.py`, sha256 `0f2d1b6b61681c1e…`, from the slabs of `atmosphere/snow/cirrus.py`): neither
tool nor the product was brought, and the lab's writer reads the product's central factors and layer bounds
(`worldlab.exoplasim.ColdCloud.from_product`, the lab's own), rounding the factors to six places as Terluna's
runner writes them.

ExoPlaSim's patch 21 and the column of PlaSim's physics (`python/climate/gcm/plasim_column.py`, `plasim_column.f90`,
`plasim_column_mpi.f90`), written on 2026-11-18, are the lab's own; no code came from Terluna. Terluna's process
diagnostics (`HEATING`, `MOISTENING` and `BUDGET` in `climate/gcm/exoplasim_run.py` on `domain/climate` at
`29af5c16`) and its single columns (`climate/gcm/pbl_column.py` with `pbl_scheme.py`, `pbl_mixing.py` and
`pbl_fortran.py`, Python copies of parts of PlaSim forced by CM1's boxes) were read as references. The column's
message-passing layer keeps the routine list of ExoPlaSim's `mpimod_stub.f90` and the restart and surface routines of
its `mpimod.f90`, and its `makeareas` the formula of ExoPlaSim's `utilities.f90`, all under the GNU GPL version 3 as
ExoPlaSim distributes them; the measures of its replay check take the definitions of the gap readings' scripts on the
research drive (`agents/gap_readings/scripts/gr_common.py`, 17 November 2026).

The runners themselves, which insert this code at build time, stay in Terluna. Applying the series to
the pinned sources reproduces the deployed sources (see each model's README and `models/check_patches.sh`).

## Files brought

| Here | From | sha256 (first 16) here | sha256 there |
|---|---|---|---|
| models/cm1/fortran/terluna_elec.F | Terluna climate/crm/fortran/terluna_elec.F | 698d87b20f1a8e20 | 698d87b20f1a8e20 |
| models/cm1/fortran/terluna_lightning.F | Terluna climate/crm/fortran/terluna_lightning.F | 332666577105b5cc | 332666577105b5cc |
| models/cm1/fortran/terluna_branched.F | Terluna climate/crm/fortran/terluna_branched.F | 36ea5092380f4ac5 | 36ea5092380f4ac5 |
| models/cm1/fortran/terluna_screen.F | Terluna climate/crm/fortran/terluna_screen.F | 60e47591506b4d16 | 60e47591506b4d16 |
| models/cm1/fortran/terluna_mlint2.F | Extracted from WRF-ELEC elec/module_boxmgsetup.F (e43041b) by Terluna cm1_elec.mlint2 | 204da89fd8684a7a | source file eca6882798713e9b |
| models/exoplasim/design_case/A28_corrected_970/radmod_namelist | research drive gcm-runs/A28_corrected_970/model/radmod_namelist | ef6f406ba20a1d2f | ef6f406ba20a1d2f |
| models/exoplasim/design_case/A28_corrected_970/rainmod_namelist | research drive gcm-runs/A28_corrected_970/model/rainmod_namelist | fa9b41795525ce17 | fa9b41795525ce17 |
| models/exoplasim/design_case/A28_corrected_970/plasim_namelist | research drive gcm-runs/A28_corrected_970/model/plasim_namelist | ebe3cc08315417f1 | ebe3cc08315417f1 |
| models/exoplasim/design_case/A28_corrected_970/planet_namelist | research drive gcm-runs/A28_corrected_970/model/planet_namelist | 6305555c03892c9e | 6305555c03892c9e |
| models/exoplasim/design_case/A28_corrected_970/landmod_namelist | research drive gcm-runs/A28_corrected_970/model/landmod_namelist | 2351e42beaa53ae3 | 2351e42beaa53ae3 |
| models/exoplasim/design_case/A28_corrected_970/oceanmod_namelist | research drive gcm-runs/A28_corrected_970/model/oceanmod_namelist | 1e3a55b418fb4a3a | 1e3a55b418fb4a3a |
| models/exoplasim/design_case/A28_corrected_970/icemod_namelist | research drive gcm-runs/A28_corrected_970/model/icemod_namelist | 38d0dacf99632342 | 38d0dacf99632342 |
| models/exoplasim/design_case/A28_corrected_970/twilight.dat | research drive gcm-runs/A28_corrected_970/model/twilight.dat | 33f11867ade29a40 | 33f11867ade29a40 |
| models/exoplasim/design_case/A28_corrected_970_lw_ice/radmod_namelist | research drive gcm-runs/A28_corrected_970_lw_ice/model/radmod_namelist | 3d832991a123576e | 3d832991a123576e |
| models/exoplasim/design_case/A28_corrected_970_lw_ice/lwcorr.dat | research drive gcm-runs/A28_corrected_970_lw_ice/model/lwcorr.dat | e8c187b3668d6137 | e8c187b3668d6137 |

## Not brought

Case set-up, run bookkeeping and analysis scripts (`climate/gcm/exoplasim_run.py`, `climate/crm/cm1_run.py`
and the CRM analysis modules, `climate/waves/*` runners) stay in Terluna. Model output stays on the research
drive. Upstream source code is never committed whole.

The lab's CM1 builds, case writer and job wrapper (`lab/worldlab/cm1_builds.py`, `cm1.py`, `jobs.py`, 2026-11-18) are
written anew for the lab. Each takes a rule from Terluna's `climate/crm/cm1_run.py` at `39c5ee04`, named in its
code: the arithmetic of `vertical_grid`; the window rule of `restart_windows`, which the wrapper applies to every
segment; the form of `input_sounding` and `terluna_surface.txt` that `setup` writes for a box; the namelist entries of
`case_settings` for a box forced from a GCM site, with the output of `RAIN_TEST_OUTPUT`; and the run loop's test of
CM1's normal end. The estimates of a box's wall time and disk take the records of Terluna's sea boxes (its
`climate/crm/README.md`; `crm-runs/box_near_side_sea_dgw` on the research drive).

## Python tools

The in-house reference and calibration tools under `python/` were copied byte for byte from Terluna, at
186b294 unless their entry names another commit, under their Terluna package paths; `python/provenance.json` lists the 174 files they hold with their
sha256 (98 brought first; the electricity package's conductivity column, muon ionization and charging laws, with
their three tests and committed products, added on 2026-10-17; and on 2026-10-18 the geography package's
heights above the geoid, storage levels, atlas, drainage and gazetteer reader, with their three tests and the
package's `.gitignore`; on 2026-11-08 CM1's output conventions and their test, from `bdda5a07`; and on 2026-11-11
the Python copies of PlaSim's gust and similarity over water with their two tests, from `39c5ee04`; and that day
the rain package's solver, breakup scale and fall law with their three tests, its record of sources and two files of
its vendored rainprops, from the same commit; and that day the Python copy of PlaSim's rain from its drops with its
test, from the same commit; and that day PlaSim's levels with their test, from the same commit; and on 2026-11-16
the reader of PlaSim's year files and CM1's forcing from a GCM site with their two tests, from the same commit; and on
2026-11-29 the orbital shield array's core with its tests and products and two input files, from `0800daaf`).
`python/climate/tests/test_plasim_ice_optics.py` takes the ice routines it compiles from
`models/exoplasim/patches/10-ice-optics.patch` in place of the runner's Python string (both hashes recorded).
The geography package came over byte for byte (82b4b59), with its input restorer and manifest, the level table
one test read and Terluna's water scenario, and was then generalised for any world: its five tools and three
tests hold both hashes and a note of each change, `tests/test_topography.py` is the lab's own, and the lab's
data manifest and specifications took over from the four files the generalisation removed.
On 2026-11-08 `climate/crm/cm1_output.py` came over byte for byte from Terluna at `bdda5a07`, with its test, whose
last check reads the pinned CM1 archive in place of Terluna's lunar build; both entries record that commit.
On 2026-11-11 `climate/gcm/surface_gust.py` and `climate/gcm/surface_similarity.py` came over from Terluna at
`39c5ee04` (branch `domain/climate`) with their tests, each changed as its entry records, with both hashes. The
Fortran edit lists are left out, since the patches are kept in `models/exoplasim/patches/`; `surface_gust.py`
includes the parts of Terluna's `pbl_scheme.py` and `pbl_fortran.py` that the depth rule shares; the similarity
takes the air's viscosity as an argument, derived for the world; and the tests compile the Fortran from the lab's
series applied to the pinned archive, through a fixture of the lab's own in `climate/tests/conftest.py`. That day
the gust's copy gave every number of Terluna's module bit for bit on that
module's 24 test columns, and the similarity's column agreed with Terluna's to 3 × 10⁻¹⁶ at the viscosity that
CM1's two lines share at 20 °C.
The same day `atmosphere/rain/` came over from Terluna at `39c5ee04`. `drops.py`, the single-drop solver, and
`sources.json`, Terluna's record of each source and of how far it was read, are Terluna's byte for byte. The solver
adapts the equations of K. Loftus's rainprops (github.com/kaitlyn-loftus/rainprops, commit `e2df9c2`, MIT licence),
which Terluna vendors whole; the lab keeps two of its files byte for byte under `atmosphere/rain/vendor/rainprops/`,
the licence and the transcription of Gunn and Kinzer's (1949) fall speeds that the solver's test on Earth reads,
with a record of their hashes and URLs. Where `drops.py` and `sources.json`, kept as Terluna wrote them, say that
rainprops' code is kept or vendored in `vendor/rainprops`, they describe Terluna's tree: the lab holds those two
files of it and none of its code. `breakup.py` and `fall_law.py` keep Terluna's functions and take any world's
air where Terluna's product builders took its target climates; `morrison.py`, the scheme's constants, is the lab's
own, with a test that reads each from the pinned CM1 archive. From the Open Moon's air the lab's modules returned
the numbers of Terluna's `rain_breakup.json` and `rain_fall_law.json` that were compared, the breakup scale with its
exponent, the five limits, the kernel ratio and the table's 903 entries, with no difference in any digit.
The same day `climate/gcm/rain_drops.py` came over from Terluna at `39c5ee04` with its test, each changed as its
entry records, with both hashes. The Fortran edit lists are left out, since the patch is kept in
`models/exoplasim/patches/`; `mkrain` and the functions under it take the fall law and the namelist's six settings
as arguments, where Terluna's module read the Moon's fall law, rate and exponent from its products when imported;
`settings` computes them for any world through `atmosphere/rain/fall_law.py`; Morrison's constants come from the
lab's `atmosphere/rain/morrison.py`; and the calls of Terluna's `snow_sublimation.py` are left out with that module.
`TERLUNA_OPEN_MOON_BIRTHS` records Terluna's calibration of the rain's births, the share rule with 0.439 mm and
2.95 mm, as a value that a study of the Open Moon supplies. In a single scratch run that day, with the table and
the entries that the lab's modules computed from the Open Moon's air, the copy gave every field of Terluna's module,
run in place from its worktree, bit for bit on 72 columns: Terluna's eight test columns at three seeds under each
of its three birth rules.
On 2026-12-10 the builder of the curved-air ledger came over from Terluna at `33652197` (branch `domain/climate`) into
`climate/gcm/twilight.py`, which had stood byte for byte as at 186b294 (sha256 `e59c31a0b2476e5c…`); Terluna's file at
that commit is `2bbb17cc4ed5396c…`. Brought as they stand: `STORED_TS`, `stored_case` and `design_column`, the column
at a ground temperature between the middle atmosphere's stored cases, and the `half` of `onto_gcm_layers`, with its
docstring kept to two lines. The port stands after `ledger`, so that the lines brought at 186b294 keep the numbers the
notes cite. Brought and changed: `terms_on_levels`, whose infrared part stands apart as `infrared_on_levels` with the
same arithmetic, and `levels_ledger`, which takes a set's half levels and a name where Terluna's named one of its
three sets, finds the layers shared with the released ten within 10⁻⁹, reports 0 for the shared layers of a set that
shares none, where Terluna's raises, names the ledger by its file, keeps the set's half and full levels as given
outside the six-figure rounding, and rewords one clause each of its evidence and its reading rule. `table_terms` holds
the arithmetic of `twilight_table` in Terluna's `climate/gcm/exoplasim_run.py` at the same commit
(`b7b0010f71016a30…`), whose text the lab's writer forms (`lab/worldlab/exoplasim.py`), and refuses a mode other than
`curved` and `full`, where Terluna's reads any other as `curved`. The lab's own in that file: `infrared_terms`, the
infrared lines of `ledger` as a function of a column under a schema of its own, and the two readers of the lab's
store. `illumination/surface_light/model.py`, the same in Terluna at both commits (`48749d6652dbd7f4…`), gains
`in_the_tree` and `register_stored_case`, so that a stored case the tree lacks, kept in the store, serves its `build`,
the tree's own cases read first. `climate/tests/test_twilight_levels.py` is the lab's own, its first test taken from
Terluna's `climate/tests/test_twilight.py` (`8024e49ac275c81e…`). Left in Terluna: `ledger`, the optics and the sky
batches for a column other than the design's with their cache keys, the completion of the solver's scattering orders,
`registered`, `product_path` and the command line's `--ts` and `levels`, since the sunlight of such a column takes the
sky model's solver (`illumination/sky/solver.py`) under numba, a package the lab's environment lacks. Three of
Terluna's files are read as they are, from the lab's store, with their entries in `lab/data/manifest.toml`: its ledger
of 19 October 2026 on the 301.0 K column (`climate/results/gcm/twilight_301k.json`, 817,521 bytes, sha256
`01c6eb854493aac6…`, last written by `b73fa088`) and the middle atmosphere's stored case at 308 K
(`atmosphere/middle_atmosphere/results/profiles/moon_1.2atm_titania_stack_ts308.csv`, 24,033 bytes,
`3ec5cfc5100f8902…`, and `cases/moon_1.2atm_titania_stack_ts308.json`, 1,682 bytes, `d1f848e752b8eec4…`, both of
`b199681d`). That day the port returned Terluna's product of the ledger laid on fifteen levels
(`twilight_301k_l15.json`, `7e3700ffb0d1953b…`) in each of its three blocks of terms and its checks, and the lab's
writer returned from it the table the Open Moon runs read (`twilight.dat`, `a74f3d641620aa52…`) byte for byte and,
from the ledger in the lab's tree, the design case's table (`33f11867ade29a40…`). The 301.0 K column rebuilt from the
stored cases returned the table's sixteen longwave rows from the line model within 0.0000081 W/m² and their
temperatures within 0.0005 K, in the port's test, run once that day on the compute machine in 40 s on at most 6
processes; the rebuild in the reading of the curved escape, with a lay-out of its own, had stood within 0.000023 W/m²
(`lab/validation/curved_escape.json`, `method_checks`).
The same day `climate/gcm/levels.py` came over from Terluna at `39c5ee04` (commits `697ac363` and `a75fd470`) with
its test, each changed as its entry records, with both hashes. Terluna's work on its level sets is Python and
namelist entries alone, PlaSim reading its half levels under `NEQSIG` −1, so the port adds no patch and
`models/exoplasim/expected-series.sha256` stands. Terluna's three named sets are left out: `generate` returns a
world's set from a scale height, a count of the released model's highest half levels and the heights a study states
below them, and `TERLUNA_OPEN_MOON_LEVELS` records the values, heights of 15.5, 11.5, 9.0, 7.0, 5.0, 3.1, 1.73 and
0.60 km counted at 51 km under six released half levels, from which it returns Terluna's fifteen at the four places
Terluna states them. `plasim_half` multiplies the released formula's powers out as the compiled model does, so two
of the fifteen doubles, 0.3736 and 0.9666, differ in the last bit from those of Terluna's module and of its runs'
`SIGH`. The remap's arithmetic and the restart's record lists are Terluna's; the carrier reads the horizontal sizes
from the restart's own records and writes to a new path alone, and Terluna's command line is left out. In single
scratch runs that day, with Terluna's doubles, the lab's remap matrices equalled those of Terluna's module, run from
a copy, on five pairs of its grids, and the lab's carrier wrote Terluna's carried fifteen-level restart of
`A28R_301k_cold` (research drive, `gcm-runs/A28R_301k_cold_l15_restart/MOST_REST.00019`, sha256
`29343e47f9b681b9…`) from its year-19 restart (`5a0f31f96382169a…`) byte for byte.
On 2026-11-16 `climate/gcm/year_files.py` and `climate/crm/gcm_site.py` came over from Terluna at `39c5ee04`
(commits `5a44e5e3`, `2cc51790`, `13e71235` and `984606a5`, branch `domain/climate`) with their tests, each changed
as its entry records, with both hashes; Terluna's head had moved to `81f405e4` by then, with the four files unchanged.
The forcing also takes, from Terluna's `climate/crm/cm1_run.py` at the same commit (sha256 `ba507fc66d1ea4fd…`),
the held air's heights (`held_heights`), the vapour held above the GCM's top level (`held_share_above`) and the
formats of `terluna_wls.txt`, `terluna_lsadv.txt` and the nudging files (`write_vertical_wind`, `write_day_night`
and the set-up's lines), and the entries a site box sets (`case_settings`). The reader keeps Terluna's rule and adds
the refusal of a file of fewer than three records. The forcing reads a run's record where Terluna's module reads its
planet record and constants, undoes the humidity's own filter in its fits, carries the vapour into CM1's mixing
ratio, and leaves out the capped forcing of
Terluna's first boxes and the GCM's weather at a site (`af42e928`).
On the same day `case_inputs` gained the entries of the lab's CM1 patch 09 at the values of Terluna's `corrected_wind`
and `corrected_inflow` (`cm1_run.py` at `39c5ee04`), the inflow's reckoning in a box budget (`box_budget`, `4f63c439`)
waiting for the lab's box budget; with Terluna's constants the entries take the values its set-up gave the sea box.
On 2026-11-17 the module gained the damped gravity wave's inputs, from Terluna's `dgw_forcing` and `first_mode`
(`gcm_site.py` at `39c5ee04`, unchanged at `29af5c16`, from `c3898a7c`) and `footprint_m`, `dgw_settings` and
`dgw_inputs` (`cm1_run.py`, the same): `first_mode` and `footprint_m` keep Terluna's arithmetic on the run's own
constants; `site_forcing` returns the air, the vertical wind and the circulation's horizontal part by local time that
`dgw_forcing` computed; `reference_column` builds the reference by local time with Terluna's vapour rule (its
yardstick's rule F3, a swing of a tenth) or from a column series a case supplies; and `case_inputs` writes patch 10's
entries, the nil vertical wind, the horizontal table laid on the box's starting air and the start from the first
window, as settings a case states. With Terluna's constants and choices `first_mode` gave the speed Terluna's three
damped-gravity-wave boxes record (research drive, `crm-runs/box_near_side_sea_dgw`, `box_0e_dgw` and `box_se_dry_dgw`,
`case.json` sha256 `c495bdd94c25ae3e…`, `86018e99dd36468c…` and `74afd349be021518…`) and `footprint_m` their lengths,
to the last bit, and the sea box's case gave its entries, windows, sounding and column split to their printed digits
and its table, laid on the GCM's mean air, within 1 part in 10⁴.
Run with Terluna's constants and choices stated as values, its undoing of the humidity's means as true means among
them, the lab's extraction gave the forcing that Terluna's
three site boxes on its design years record (research drive, `crm-runs/box_near_side_sea_design_years`,
`box_0e_design_years` and `box_se_dry_design_years`, `case.json` sha256 `19cfa6e54749e7c2…`, `0a9527e2e881d656…`
and `48dc816e4eaa1cf5…`) bit for bit at the GCM's levels, from the run `gcm-runs/A28R_301k_design_l15_snow_s934`
read in place, with each box's vertical wind and held air's heights to the digits its files print. The sea box's
nudging windows matched to their printed digits, their vapour within 1 part in 10³ once Terluna's specific humidity
was carried into a mixing ratio, and its table, with Terluna's addition of the mean wind's advection of its starting
air taken back out, within 1 part in 10⁴ of its largest value. The sea box is compared in the suite, and the three
boxes were in a single scratch run that day.
On 2026-11-29 the core of Terluna's orbital shield array came over from Terluna at `0800daaf`, its main head that day,
with its tests and products: 27 files (`lab/design/array.md`, step 1 of section 5). Twenty-three are Terluna's byte for
byte: `engineering/array_flexible.py`, with `array_support.py` and `array_tile.py`, which build the support the model
takes and which its test imports, and `flexible_sources.json`, Terluna's notes on the method's sources and how far
each was read; `protection/dynamics/__init__.py`, `flexible_fleet.py`, `flexible_optics.py`, `flexible_environment.py`,
`model.py` and `optical.py`; the films' `protection/spectra/annulus_film.py` and `short_wave.py`, with their products
`annulus_film.json` and `stack_short_wave.json` and the stored design they read, `protection/results/results.json`;
and eight tests, the five on the core with `engineering/test_array_tile.py`, `test_array_support.py` and
`protection/dynamics/test_dynamics.py`, which tests the ephemeris, the gravity and the occultation. Two are changed.
`protection/dynamics/ephemeris.py` changes one line: its `ROOT`, two folders above the file, is `python/` here, so the
kernel's default points at `protection/sources/de440s.bsp`, where Terluna's pointed into `research/runs/`, and
`ephemeris.json` names that folder and its restorer in its storage field (sha256 `9a162c3acf63a844…` and
`90fde7cb6142e5d4…` in Terluna, `f02178bff24fb942…` and `905f5871e894f47e…` here). The last two are the
refractiveindex.info files of Franta's silica and Siefke's titania that `short_wave.py` reads, which the database
dedicates to the public domain under CC0; they come byte for byte from Terluna's copy of its inputs, which Terluna's
Git ignores, and are committed in `protection/sources/`. CXRO's three files of scattering factors, the TSIS-1 spectrum
and the DE440s kernel stay outside Git in that folder. The lab's `protection/inputs.json` records all seven with their
sources, their terms as read on 2026-11-29, their credits and hashes, and `protection/fetch_inputs.py` restores them
through `shared/external_inputs.py`, where Terluna's restorer read its archive; the WHI 2008 spectrum that the films
read below 202 nm is the file `atmosphere/middle_atmosphere/inputs.json` already records. `shared/constants.py` gives
every name the core reads the value of Terluna's at `0800daaf`. Left out, and kept in Terluna: `protection/model.py`,
the September design's calculations, and the middle atmosphere's `escape.py` with the thermal column it imports,
which the films' spectral functions call and the five core tests leave untouched, so those functions raise an
ImportError here; Terluna's tests of the films, `protection/tests/test_annulus_film.py` and `test_short_wave.py`,
which call them; its `protection/fetch_inputs.py` and `inputs.json`, which the lab's replace; the READMEs of
`engineering/` and `protection/dynamics/`, which describe Terluna's wider packages; and the rest of both packages, the
tile's momentum, spin and service and 41 further dynamics modules with their two C++ kernels and 36 tests, for the
line's later steps. `protection/spectra/film_optics.py` with its test, and `lab/worldlab/array_benchmark.py` with its
test and `lab/validation/flexible_benchmark.json`, are the lab's own. In Terluna's library versions, those of its
research-drive environment `optics`, the lab rebuilt the support and Terluna's ten structural products to the bit and
its statement of the 24 fixed cases returned every number of Terluna's record to the bit; in the lab's environment
they agree within the benchmark's rules, the differences given causes in that record.
