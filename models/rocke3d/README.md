# ROCKE-3D 2.0: a trial of the build, its cost and its radiation

ROCKE-3D is NASA GISS's general circulation model for rocky planets, built on ModelE2 (Way et al. 2017, ApJS 231,
12; version 2.0: Tsigaridis et al. 2025, Geosci. Model Dev. 18, 5825–5871). It would serve the lab as a third model
beside ExoPlaSim and CM1, an independent GCM with its own dynamical core, convection, boundary layer and radiation.
This folder records a trial of 30 November 2026: the pins, the two patches the build needs under the compute
machine's compilers, the build's recipe, two timings of an Earth run, the build of its SOCRATES radiation, a check
of that radiation against the project's line-by-line columns, and a reading of what a lunar run must adapt.
Whether the project takes the model up is open, and the trial decides nothing about it.

**Evidence state.** Builds, timings and one comparison of radiation codes on prescribed clear-sky columns. No
run's climate was compared with anything, and no lunar configuration exists yet.

## Upstream pins

| Source | Pin | Licence and credit |
|---|---|---|
| `modelE2_planet_2.0.tar.gz`, 5,445,753 bytes, from the Zenodo record "ROCKE-3D v2", doi:10.5281/zenodo.14721185 (all versions: 10.5281/zenodo.14721184), `https://zenodo.org/records/14721185/files/modelE2_planet_2.0.tar.gz`. The record states that the file is identical to "version 2.0 of ROCKE-3D model" on GISS's snapshots page, `https://simplex.giss.nasa.gov/snapshots/`, whose file has the same size. | sha256 `4e150466a4b4c12ebaa134cf8e11ca2e090098db09cad3badb9d672ab2ea616a`; md5 `3fdbaaded4c7e128111ccebd99a5fb68`, which equals the record's | The Zenodo record carries Creative Commons Attribution 4.0. GISS's snapshots page offers the code "for public download" and shows no licence text. The archive holds no licence file of its own; `model/apex/tiegcmlicense.txt` covers one component. Credit: Tsigaridis and others (2025), with the record's authors. |
| `socrates_1710.tar.xz`, 20,465,952 bytes, `https://simplex.giss.nasa.gov/snapshots/socrates_1710.tar.xz`: SOCRATES 17.10, the Met Office's radiation code as GISS serves it for ROCKE-3D (its `_version.txt`: trunk revision 409 of 5 October 2017) | sha256 `f5348d82e4a421df5f2695f72a0fcc34f91448986aed58934c1dd97004c08ab1` | BSD 3-clause, © British Crown Copyright 1990–2017, Met Office (`COPYRIGHT.txt` in the archive). Credit: the Met Office; Edwards and Slingo (1996). |
| `spectral_files.tgz`, 1,615,767,266 bytes, `https://www.giss.nasa.gov/staff/mway/spectral_files.tgz`, the address GISS's installation document names; 4.3 GB unpacked, twenty families | sha256 `f45886717a0d3c432bf411f4a2dd08dec72f4f77d81d00b2cf8cde24c2e81ac0` | No terms stated. GISS's page on the files credits HITRAN 2012, the MT_CKD 3.0 and CAVIAR water continua and the Met Office's files. Kept outside Git. |
| `stellar_spectra.tgz`, 23,366,103 bytes, `https://www.giss.nasa.gov/staff/mway/stellar_spectra.tgz` | sha256 `9471d297af1cd5595d5c3d4c5100a3a2746311cb6aea24516de75b71fcf71099` | No terms stated. Kept outside Git. |

The archives are pinned in `models/pins.sha256` and stay outside Git, as every upstream source does. The model's
input files stay outside Git too: its own script, `exec/get_input_data -w`, fetches them from NASA's NCCS data
portal (`portal.nccs.nasa.gov/GISS_modelE/modelE_input_data`), which states no terms. The trial fetched 58 entries,
779 MB, each listed with its size and sha256 in `agents/rocke3d_trial/logs/inputs.tsv` on the lab's research drive.
No download asked for an account or an agreement.

## Patches

`patches/series` lists them in order, each applied with `patch -p1` in the model archive's top folder. Both change
the build's settings and leave the model's source as released.

| Patch | Changes | Why |
|---|---|---|
| `01-gfortran-14-and-15-flags.patch` | `config/compiler.gfortran.mk`: gfortran 14 and 15 take the flags the file gives releases 10 to 13, `-fallow-argument-mismatch`, `-fwrapv` and `-fno-expensive-optimizations` | The release names gfortran up to 13. Without the first flag gfortran 15.2.0 stops at `Timer_mod.F90` and `Dictionary_mod.F90` on arguments of differing type, 14 errors in all. The other two follow the file's own treatment of release 13: wrapping integer arithmetic, and results that agree between `-O2` and `-O0`. |
| `02-open-mpi-5-libraries.patch` | `config/mpi.openmpi.mk`: where `mpirun --version` prints no version, the file reads the version `ompi_info --version` prints; and Open MPI 5 links `-lmpi_mpifh -lmpi`, as releases 2 to 4 do | The file takes the fourth word of `mpirun --version` as the version and gives any release it fails to recognise the old `-lmpi_f77`, a library that Open MPI 5 lacks. Ubuntu 26.04's Open MPI 5.0.10 prints a notice of a missing help file there in place of its version. |

`expected.sha256` holds the two files' hashes after the series, which the pinned archive gave on both machines. The
repository's patch checks leave this model's series out for now.

GISS states that it has run no regression tests under gcc 15 and documents one fix for it, an include of
`string.h` in `model/shared/system_tools.c`. The 2.0 archive already holds that include.

## The build on gfortran 15.2.0, Open MPI 5.0.10 and netCDF-Fortran 4.6.2

The trial used the compute machine's installed packages alone. Everything sits in one folder there, `rocke3d/` in
the machine's research folder: the unpacked and patched tree, a pristine copy, the settings file, the input files
in `in/`, SOCRATES with its spectral files and the run folders under `support/`.

1. **Settings file.** ModelE reads `~/.modelErc`; the environment variable `MODELERC` names another file, which
   keeps the home folder as it was. From `decks/`: `make config ModelE_Support=<folder>/support`, then in the file:
   `MPI=YES`, `MPIDISTR=openmpi`, `MPIDIR=/usr`, `MPIINCLUDEDIR=/usr/lib/x86_64-linux-gnu/openmpi/include`,
   `MPILIBDIR=/usr/lib/x86_64-linux-gnu/openmpi/lib`, `NETCDFHOME=/usr`, `NETCDFLIBDIR=/usr/lib/x86_64-linux-gnu`
   and `COMPILER=gfortran`, GISS's settings for Ubuntu; and `SOCRATESPATH` for a rundeck with SOCRATES.
2. **A short path for the inputs.** The model holds a text parameter in 128 characters, the path of each input
   file among them, and stops with "PARAM: Char string too long" beyond that. `GCMSEARCHPATH` therefore names a
   folder whose path with the longest file name, 53 characters, stays within the limit.
3. **Rundeck, inputs, compile, set-up**, from `decks/` with `MODELERC` exported:
   `make rundeck RUNSRC=P2GApM40 RUN=<name>`, `../exec/get_input_data -w <name> <input folder>`,
   `make -j2 setup RUN=<name>`. A rundeck with SOCRATES also names the folders of the spectral files and the
   stellar spectra (`spectral_dir`, `solar_spec_dir`).
4. **Run.** `../exec/runE <name> -cold-restart -np 2` makes the cold start and the first model hour, and
   `../exec/runE <name> -np 16` continues to the end date in the rundeck's `INPUTZ`. The run script passes
   `$MPI_FLAGS` to `mpirun`: `--bind-to core` gives each process a core on a free machine, and `--bind-to none`
   keeps Open MPI 5 from binding runs that share the machine to the same first cores. A run that has reached its
   end date starts again only after its `I` file is touched.

## What the builds and runs found

| Step | Outcome |
|---|---|
| The release's oldest Earth template, `E1oM20` (GISS's first test for version 1.0), unpatched | The compile stops in `model/shared` on the argument mismatches above. |
| `E1oM20` with the two patches | 161 sources compile and link in 74 s on two threads. The run starts under MPI and stops while it reads its inputs: "variable brightsoil not found in input file". By inference the template, of 2009, names a vegetation file without a variable that the 2.0 code reads; the template was left there. |
| `P2GApM40` with the two patches: version 2.0's Earth configuration with GISS radiation, Earth's air of 1850, a prescribed ocean, 4° × 5° and 40 layers | 172 sources compile and link in 48 s on two threads. The cold start and first model hour end normally on 2 processes in 6.3 s. |
| One model month of `P2GApM40`, December 1949, on 8 processes beside other runs | Ends normally in 185.4 s of wall time. |
| The same month on 16 processes, the machine otherwise idle | Ends normally in 85.0 s of wall time. |
| `P2SxpM40`, the same model with SOCRATES radiation, without ozone or aerosols | 315 sources compile and link in 60 s on two threads with no further patch, SOCRATES's radiation core among them. The cold start and first model hour end normally on 2 processes in 5.3 s. |

**The timings, scaled** (`agents/rocke3d_trial/timing16.json` on the research drive).

| Quantity | 16 processes, idle machine | 8 processes, beside other runs |
|---|---|---|
| Wall time for 31 model days | 85.0 s | 185.4 s |
| A model year at that rate | 16.7 minutes; 4.45 core-hours | 36.4 minutes; 4.8 core-hours |
| The model's own shares of the time | dynamics 15.2%, condensation 11.4%, radiation 11.4%, surface 46.6%, diagnostics 9.0%, other 6.3% | dynamics 14.8%, condensation 14.2%, radiation 23.5%, surface 38.3%, diagnostics 5.3%, other 3.8% |
| Largest resident memory of one process | 0.35 GB | 0.39 GB |

The month writes 33.6 MB of monthly diagnostics and a restart file of 76.7 MB, beside two checkpoint files of
142 MB each that the run rewrites.

GISS's published rate for this grid with GISS radiation is 10.6 core-hours a model year on its 2.6 GHz Haswell
cores, the dynamic ocean costing a tenth of it or less (Way et al. 2017). One core here therefore did the work of
2.1 to 2.4 of those on 16 processes. The lab's assessment of the same day (research drive,
`agents/rocke3d_assessment/assessment.md`) took 21 to 29 of GISS's core-hours for an Earth year under SOCRATES with
a slab ocean. With the machine factor measured here, and the cost of a shorter dynamics step redone from the
dynamics' measured share (15%, where the assessment assumed 25 to 45%), a lunar year comes to about 0.7 to 1.2
hours on 16 processes for dynamics steps of 112.5 or 56.25 s, and a settling run of 20 to 40 model years to about
14 to 48 hours. The assessment's wider cases, a halved physics step and wider spectral files, keep its upper range
of about 4 hours a year.

**Limits of the timings.** Each is one month from a cold start, under GISS radiation with Earth's constants.
SOCRATES's own cost on this machine was left unmeasured, and the surface's share of 38 to 47% belongs to this
first month and was left unexamined.

## SOCRATES's own tools

The offline comparison below runs SOCRATES's column tool, built from the pinned archive with the installed
compilers:

- `make/Mk_cmd` takes the archive's own `Mk_cmd_gfortran` with `INCCDF_PATH=/usr/include` and
  `LIBCDF_PATH=/usr/lib/x86_64-linux-gnu`; `./build_code` then compiles the Fortran tools in 19 s under gfortran
  15.2.0 and ends "All compiled OK".
- One C utility of `sbin/`, `Cgen_null.c`, fails under gcc 15, whose default C standard reads an empty
  parameter list as no parameters. The comparison has no use for it.
- The driver scripts ask for ksh, which the compute machine lacks. With their first lines changed to bash,
  SOCRATES's worked example `examples/netcdf/CIRC_case6/run_me` reproduces its reference heating rates.
- The column tool makes each layer's mass from its pressure thickness and Earth's gravity, compiled in
  (`src/modules_core/rad_ccf.F90`, `grav_acc`). A second build with the Moon's gravity serves the lunar columns,
  and a scratch change to both builds lets each layer's mass take a factor from a file, which gives the tool a
  reference's gravity by height. ROCKE-3D itself passes the planet's one gravity to SOCRATES (`planet_rad.F90`).
  The tool's other constants of the air (the gas constant of dry air, its molar mass, the nitrogen mass fraction)
  are Earth's, 0.5 to 1.4% from this air's, and stayed as released.

## The radiation check

Under rules fixed beforehand (`agents/rocke3d_trial/radiation_rules.md`, with dated amendments), SOCRATES ran
offline on the four clear-sky columns of the project's radiation benchmark (Terluna's
`radiation_benchmarks.json`: Earth's control and three lunar columns at 288 K), with ROCKE-3D's own options, and
was set beside the benchmark's line-by-line fluxes. The tolerance is the standing the project holds its other
models' radiation to against the same reference (`notes/verification_record.md`, section 3). The reduced record is
[../../lab/validation/rocke3d_radiation.json](../../lab/validation/rocke3d_radiation.json), and the account of the
difference is `agents/rocke3d_trial/continuum.md` on the research drive.

**The column each code integrates.** The reference takes each layer's mass as its pressure thickness over gravity
at the layer's own height, g₀ (R/(R+z))² (`thermodynamics.column_from_levels`); SOCRATES's tool, like ROCKE-3D,
takes one gravity. On the 1.2 atm lunar column the reference therefore integrates 79,641 kg/m² of air where one
gravity gives 75,661, and 116.2 kg/m² of water vapour where it gives 114.8, the ratio running from 1.004 in the
lowest layer to 1.75 at the top; on Earth's control the totals agree to 0.09%. The check's first run compared
those unlike columns. The readings below give SOCRATES the reference's layer masses, through a factor on each
layer's mass in a scratch build of its tool; the first run's stand in the record. One gravity leaves out 5% of
this column's air, worth 1.3 W/m² of outgoing longwave, in ROCKE-3D as in the tool.

**Thermal, SOCRATES minus line-by-line, W/m².**

| Column | Spectral files | Outgoing at the top (tolerance 2) | Downward at the surface (tolerance 3.3) | Largest of the 40 layers (tolerance 2.5) |
|---|---|---|---|---|
| Moon, 1.2 atm, titania stack | default, 9 bands (`sp_lw_ga7_dsa`) | +0.73 | **+7.02** | 1.43 |
| | 12 bands (`sp_lw_12_dsa`) | +0.30 | **+5.02** | 0.97 |
| | SOCRATES's 350-band reference (`sp_lw_350_dsa`) | +1.98 | +4.10 | 1.04 |
| Moon, 1.0 atm, titania stack | default | −0.15 | **+8.13** | 1.52 |
| | 12 bands | −0.45 | **+5.98** | 1.01 |
| | 350-band reference | +1.07 | +5.19 | 0.82 |
| Moon, 1.2 atm, 200 nm edge | default | +0.55 | **+6.84** | 1.44 |
| | 12 bands | +0.09 | **+4.89** | 0.98 |
| | 350-band reference | +1.59 | +4.01 | 1.07 |
| Earth's control | default | −0.41 | +1.69 | 0.91 |
| | 12 bands | −0.37 | +2.40 | 0.43 |
| | 350-band reference | +0.55 | +1.22 | 0.47 |

**Solar.** On the lunar column whose sunlight is unfiltered above 200 nm, the reflected, air and ground shares of
the incident sunlight stand within 1.8 points of line-by-line with the default pair and within 1.4 with the
12- and 21-band pair, at zenith cosines 1.0 and 0.5 and at the global mean (tolerance 2.5), and the 40 layers'
absorbed sunlight within 0.22 and 0.17 W/m² rms at the global mean (tolerance 0.97). On Earth's control every share
stands within 0.6 points. On the two columns behind the titania stack, whose filtered sunlight lies outside
SOCRATES's files, SOCRATES reflects 3.7 to 4.6 points more and its air absorbs 1.8 to 3.3 points less; those
columns' sunlight stays out of the verdict by the rules.

**Verdict: the check fails on one reading.** Both ready-made pairs hold every tolerance but the surface's downward
longwave on the lunar columns, where SOCRATES gives 6.8 to 8.1 W/m² more than line-by-line with the default pair
and 4.9 to 6.0 W/m² more with the 12-band pair, against 3.3. On the 1.2 atm column behind the titania stack the
surface's net longwave loss at 288 K is then 23.3 W/m² with the default pair and 25.3 with the 12-band pair, where
line-by-line has 30.3.

**Where the difference comes from.** It sits wholly in the infrared window, 780 to 1250 cm⁻¹, and belongs to the
water vapour continuum.

- **The two codes hold different data.** The reference holds HITRAN's 2020 edition, the MT_CKD 4.3 continuum and
  HITRAN's collision-induced absorption for N₂–N₂, O₂–N₂, O₂–O₂ and N₂–H₂O. SOCRATES's files, by their headers and
  by the scripts GISS published for them (github.com/DavidSAmundsen/socrates_tools), hold HITRAN 2012, MT_CKD 3.0,
  its foreign part folded into water's k-terms and its self part apart, and no collision-induced absorption of
  nitrogen or oxygen in the long wave.
- **By band.** SOCRATES's 350-band file stands 4.1 W/m² above the line-by-line at the lunar surface, 2.06 of it at
  780 to 980 cm⁻¹ and 2.16 at 980 to 1250; every other interval agrees within 0.1 W/m², −0.33 beyond 2000 cm⁻¹
  aside, since those bands are opaque at the surface in both codes.
- **By suspect,** with the line-by-line's parts exchanged or removed. The continuum of MT_CKD 4.1.1, before the
  window's revision of version 4.2, gives the line-by-line 2.4 W/m² more at the lunar surface and 1.7 on Earth,
  with the top unchanged: its self part alone +4.9, its foreign part alone −3.2. Collision-induced absorption is
  worth +0.3 W/m² at the lunar surface and −2.6 at the top, six times its effect on Earth. Against the
  line-by-line carrying what SOCRATES's file carries, the older continuum and no collision-induced absorption,
  the 350-band file stands 2.0 W/m² above at the lunar surface and 0.6 below at the top, and within 0.4 on
  Earth. The band files add their own, 0.9 W/m² for the 12 bands and 2.9 for the default nine.
- **Which is nearer.** AER's revision of the window in MT_CKD 4.2 rests on measurements of downwelling radiance
  at the surface, found the earlier self continuum too strong and the foreign too weak, and states a lower
  downward longwave at the surface in moist air as its result (Mlawer et al. 2024, J. Geophys. Res. Atmos. 129,
  doi:10.1029/2024JD041366; AER's list of revisions). The reference therefore holds the newer continuum, the newer
  lines and the collision-induced absorption, and is the nearer of the two: established for the codes' contents,
  supported by the literature for the continuum in Earth's air, and inference for this column, whose 116 kg/m² of
  vapour is about twice a wet tropical column's.
- **What stays open.** The 2.0 W/m² between SOCRATES with MT_CKD 3.0 and the line-by-line with 4.1.1, which lies
  in the self continuum (its temperature dependence changed in between), and the window at 301 K, where it weighs
  more than at 288.
- **The edge of the tables at 1 bar plays no visible part,** and the method of comparison adds little: the lowest
  six layers' differences at 1.2 atm equal the 1.0 atm column's within 0.12 W/m², a linear source in each layer
  moves the readings by 0.2 W/m² or less, and a vertical grid four times finer leaves the default pair's excess
  as it was.

**What follows.** Neither ready-made pair holds the current continuum or the collision-induced absorption; the
12- and 21-band pair is the nearer. A spectral file made for this air would hold MT_CKD 4.3, HITRAN's current
lines, the collision-induced absorption of nitrogen and oxygen as generalised continua, tables to at least 1.3 bar
and the shield's filtered sunlight; it waits on the author's decision. ExoPlaSim's and CM1's calibrations, fitted
to or checked against the reference, take no correction from this comparison. Had the reference proved the weaker,
the correction at 288 K would have been +2.4 to +4.1 W/m² of downward longwave at the lunar surface and up to
+2.0 W/m² at the top, on PlaSim's longwave by height and its continuum setting and on the standing of CM1's RRTMG.

## Toward a lunar configuration

Read from the archive and from the rundecks GISS published, with nothing run. The full inventory, with each point's
kind, its default and what GISS did in its lunar and Mars set-ups, is `agents/rocke3d_trial/adaptations.md` on the
research drive.

- **The 2.0 archive holds no lunar template and no lunar preset.** A planet's gravity, radius, air and pressures
  are compiled in from `model/shared/PlanetParams_mod.F90`, whose presets are `notEarth`, `anoxicEarth`, `likeMars`
  and the land planets of `LandPlanets.inc`; the templates hold Mars rundecks and the planetary families `P1…` and
  `P2…`. A lunar run takes a preset of its own, a patch to that file, and a rundeck. GISS's published lunar set-up
  belongs to the 1.0 line (Aleinov et al. 2019).
- **Facts settle most points:** the preset, rotation, orbit and tilt, the gases, ozone off, the map and the chain
  of files that follows from it, the slab's 50 m. Stability settles the time steps and bounds.
- **Eight points are judgments,** each a place where an independent check could be bent: the cloud parameters
  GISS tunes for radiative balance; the sunlight's scale, which the scenario sets so that ExoPlaSim reaches its
  reference temperature; the friction on the top layers (`rtau`) and the filter; the vertical layers, whose lowest
  holds about 1.1 km under lunar gravity; small seas as ocean or as lakes; the land's albedo and soil; the cloud
  droplet numbers; and the Earth constants of the convection and boundary layer.
- **The shield's filtered sunlight** needs a stellar spectrum of its own, and GISS's default files hold their star
  fixed.

## Records

Logs, the rundecks as run, the settings files, the list of inputs, the scripts, the rules and the full record of
the radiation check are on the lab's research drive under `agents/rocke3d_trial/`. On the compute machine the
trial's folder holds 6.3 GB, 4.3 GB of it the unpacked spectral files.
