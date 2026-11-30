# ROCKE-3D 2.0: a first trial build

ROCKE-3D is NASA GISS's general circulation model for rocky planets, built on ModelE2 (Way et al. 2017, ApJS 231,
12; version 2.0: Tsigaridis et al. 2025, Geosci. Model Dev. 18, 5825–5871). It would serve the lab as a third model
beside ExoPlaSim and CM1, an independent GCM with its own dynamical core, convection, boundary layer and radiation.
This folder records a first trial of 30 November 2026: the release's pin, the two patches its build needs under
the compute machine's compilers, the build's recipe and one timed month of an Earth run. Whether the project takes
the model up is open, and the trial decides nothing about it.

**Evidence state.** A build and a timing. The run's climate was compared with nothing, and no lunar configuration
exists yet.

## Upstream pin

| Source | Pin | Licence and credit |
|---|---|---|
| `modelE2_planet_2.0.tar.gz`, 5,445,753 bytes, from the Zenodo record "ROCKE-3D v2", doi:10.5281/zenodo.14721185 (all versions: 10.5281/zenodo.14721184), `https://zenodo.org/records/14721185/files/modelE2_planet_2.0.tar.gz`. The record states that the file is identical to "version 2.0 of ROCKE-3D model" on GISS's snapshots page, `https://simplex.giss.nasa.gov/snapshots/`, whose file has the same size. | sha256 `4e150466a4b4c12ebaa134cf8e11ca2e090098db09cad3badb9d672ab2ea616a`; md5 `3fdbaaded4c7e128111ccebd99a5fb68`, which equals the record's | The Zenodo record carries Creative Commons Attribution 4.0. GISS's snapshots page offers the code "for public download" and shows no licence text. The archive holds no licence file of its own; `model/apex/tiegcmlicense.txt` covers one component. Credit: Tsigaridis and others (2025), with the record's authors. |

The archive is pinned in `models/pins.sha256` and stays outside Git, as every upstream source does. The model's
input files stay outside Git too: its own script, `exec/get_input_data -w`, fetches them from NASA's NCCS data
portal (`portal.nccs.nasa.gov/GISS_modelE/modelE_input_data`), which states no terms. The trial fetched 58 entries,
779 MB, each listed with its size and sha256 in `agents/rocke3d_trial/logs/inputs.tsv` on the lab's research drive.
No download asked for an account.

## Patches

`patches/series` lists them in order, each applied with `patch -p1` in the archive's top folder. Both change the
build's settings and leave the model's source as released.

| Patch | Changes | Why |
|---|---|---|
| `01-gfortran-14-and-15-flags.patch` | `config/compiler.gfortran.mk`: gfortran 14 and 15 take the flags the file gives releases 10 to 13, `-fallow-argument-mismatch`, `-fwrapv` and `-fno-expensive-optimizations` | The release names gfortran up to 13. Without the first flag gfortran 15.2.0 stops at `Timer_mod.F90` and `Dictionary_mod.F90` on arguments of differing type, 14 errors in all. The other two follow the file's own treatment of release 13: wrapping integer arithmetic, and results that agree between `-O2` and `-O0`. |
| `02-open-mpi-5-libraries.patch` | `config/mpi.openmpi.mk`: where `mpirun --version` prints no version, the file reads the version `ompi_info --version` prints; and Open MPI 5 links `-lmpi_mpifh -lmpi`, as releases 2 to 4 do | The file takes the fourth word of `mpirun --version` as the version and gives any release it fails to recognise the old `-lmpi_f77`, a library that Open MPI 5 lacks. Ubuntu 26.04's Open MPI 5.0.10 prints a notice of a missing help file there in place of its version. |

`expected.sha256` holds the two files' hashes after the series, which the pinned archive gave on both machines. The
repository's patch checks leave this model out for now.

GISS states that it has run no regression tests under gcc 15 and documents one fix for it, an include of
`string.h` in `model/shared/system_tools.c`. The 2.0 archive already holds that include.

## The build on gfortran 15.2.0, Open MPI 5.0.10 and netCDF-Fortran 4.6.2

The trial used the compute machine's installed packages alone. Everything sits in one folder there, `rocke3d/` in
the machine's research folder: the unpacked and patched tree, a pristine copy, the settings file, the input files
in `in/` and the run folders under `support/`.

1. **Settings file.** ModelE reads `~/.modelErc`; the environment variable `MODELERC` names another file, which
   keeps the home folder as it was. From `decks/`: `make config ModelE_Support=<folder>/support`, then in the file:
   `MPI=YES`, `MPIDISTR=openmpi`, `MPIDIR=/usr`, `MPIINCLUDEDIR=/usr/lib/x86_64-linux-gnu/openmpi/include`,
   `MPILIBDIR=/usr/lib/x86_64-linux-gnu/openmpi/lib`, `NETCDFHOME=/usr`, `NETCDFLIBDIR=/usr/lib/x86_64-linux-gnu`
   and `COMPILER=gfortran`, GISS's settings for Ubuntu.
2. **A short path for the inputs.** The model holds a text parameter in 128 characters, the path of each input
   file among them, and stops with "PARAM: Char string too long" beyond that. `GCMSEARCHPATH` therefore names a
   folder whose path with the longest file name, 53 characters, stays within the limit.
3. **Rundeck, inputs, compile, set-up**, from `decks/` with `MODELERC` exported:
   `make rundeck RUNSRC=P2GApM40 RUN=<name>`, `../exec/get_input_data -w <name> <input folder>`,
   `make -j2 setup RUN=<name>`.
4. **Run.** `../exec/runE <name> -cold-restart -np 2` makes the cold start and the first model hour, and
   `../exec/runE <name> -np 8` continues to the end date in the rundeck's `INPUTZ`. The run script passes
   `$MPI_FLAGS` to `mpirun`; `MPI_FLAGS="--bind-to none"` keeps Open MPI 5 from binding the processes to the first
   cores, which matters where other runs share the machine.

## What the trial found

| Step | Outcome |
|---|---|
| The release's oldest Earth template, `E1oM20` (GISS's first test for version 1.0), unpatched | The compile stops in `model/shared` on the argument mismatches above. |
| `E1oM20` with the two patches | 161 sources compile and link in 74 s on two threads. The run starts under MPI and stops while it reads its inputs: "variable brightsoil not found in input file". By inference the template, of 2009, names a vegetation file without a variable that the 2.0 code reads; the template was left there. |
| `P2GApM40` with the two patches: version 2.0's Earth configuration with GISS radiation, Earth's air of 1850, a prescribed ocean, 4° × 5° and 40 layers | 172 sources compile and link in 48 s on two threads. The cold start and first model hour end normally on 2 processes in 6.3 s. |
| One model month of `P2GApM40`, December 1949, on 8 processes | Ends normally in 185.4 s of wall time, 1,470 s of processor time. |

**The month's timing, scaled.**

| Quantity | Value |
|---|---|
| Wall time for 31 model days on 8 processes | 185.4 s, 0.10 minutes a model day by the model's own count |
| A model year at that rate | 36.4 minutes on 8 processes; 4.8 core-hours |
| The machine's load meanwhile | 13 to 19 on 32 threads, this run's 8 processes included; other runs shared the 16 cores |
| The model's own shares of the time | atmospheric dynamics 14.8%, condensation 14.2%, radiation 23.5%, surface 38.3%, diagnostics 5.3%, other 3.8% |
| Largest resident memory of one process | 0.39 GB in the month, 0.73 GB in the cold start |
| Output of the month | 33.6 MB of monthly diagnostics and a restart file of 76.7 MB, beside two checkpoint files of 142 MB each that the run rewrites |

GISS's published rate for this grid with GISS radiation is 10.6 core-hours a model year on its 2.6 GHz Haswell
cores, the dynamic ocean costing a tenth of it or less (Way et al. 2017). One core here therefore did the work of
about two of those at 8 processes, the low end of the 2 to 3 that the lab's assessment of the same day assumed
(research drive, `agents/rocke3d_assessment/assessment.md`). Its central estimate for a lunar year under SOCRATES
on 16 cores, 1 to 1.5 hours, then moves to about 1.2 to 1.8 hours, if 16 processes scale as 8 do. The dynamics'
share, 14.8%, lies below the 25 to 45% the assessment assumed, which lowers the cost of the shorter dynamics step a
small body needs.

**Limits of the timing.** One month from a cold start, on a machine other runs shared, at one process count, with
GISS radiation and Earth's constants. SOCRATES, which a lunar run needs, was left unbuilt. The surface's share of
38% belongs to this first month and was left unexamined.

## Toward a lunar configuration

Read from the archive, with nothing run:

- **The 2.0 archive holds no lunar template and no lunar preset.** A planet's gravity, radius, air and pressures
  are compiled in from `model/shared/PlanetParams_mod.F90`, whose presets are `notEarth`, `anoxicEarth`, `likeMars`
  and the land planets of `LandPlanets.inc`; the templates hold Mars rundecks (`E_Mars.R`, `PS_Mars.R`,
  `PSTdustM40_Mars.R`) and the planetary families `P1…` and `P2…`. The Moon is named only in the orbit and tide
  code. A lunar run therefore takes a preset of its own, a patch to that file, and a rundeck. GISS's published
  lunar set-up belongs to the 1.0 line (Aleinov et al. 2019).
- **SOCRATES comes without an account.** GISS serves version 17.10 as `socrates_1710.tar.xz`, 20.5 MB, and the Met
  Office keeps the code public on GitHub under the BSD 3-clause licence. The spectral files GISS names are one
  archive of 1.6 GB. None of these was fetched.

## Records

Logs, the two rundecks as run, the settings file, the list of inputs and the scripts are on the lab's research
drive under `agents/rocke3d_trial/`. On the compute machine the trial's folder holds 1.3 GB.
