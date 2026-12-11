# A finer-grid test of the damping's form: sizing [prop], with its measured costs [code]

10 December 2026. A proposal, written with no machine time: no build, no run and no timing test was made. It sizes
a test of the Open Moon's damping on a grid twice as fine, so that its cost is seen before anything is built.

11 December 2026. The test ran on 10 and 11 December as option B to year 10, from a cold start with one spin-up of 20
model years, by the rules of `lab/validation/finer_grid_rules.json`. Section 2 now holds the measured costs in place
of the estimates, section 3 states its hours and disk at the measured rates, and section 4 says how each risk showed.
The outcome is section 40 of `gap_series.md`, and its record is `lab/validation/finer_grid.json`.

**Why.** At T21 the climate moves 2.5 K between the horizontal diffusion at ten times its stated times and at the
stated times, and only the stated times give the Earth control's tail (`gap_series.md`, section 39 and its
addendum). That dependence points at the coarse grid. On a finer grid the diffusion acts on smaller scales: if the
forms then agree, the finer run says which T21 form stands nearer the model's own answer.

**Read for this note.** The lab's builder, writer, geography and derivations (`lab/worldlab/builds.py`,
`exoplasim.py`, `geography.py`, `derive.py`), `lab/configs/exoplasim/defaults.toml`, `models/exoplasim/README.md` and
the 27 patches; the patched source of the build the square ran on (`plasim.f90`, `plasimmod.f90`, `compile.sh`, read
in the store); `lab/validation/compute_machine_profile.json`; the logs of the six runs of section 39. In Terluna,
read only: `climate/gcm/README.md` and `boundary.py`, the names of the 202 folders of its GCM runs, and a search of
its documents and code for T42. Terluna made surface products on the T42 grid and ran no model there; neither
project holds a T42 timing [read].

Tags: [read] a named source; [code] source code or a run; [calc] arithmetic here; [prop] proposal.

## 1. What a T42 run of the Open Moon needs

The table holds the state of 10 December, before the driver and the rules were written. For the test the level set's
refusal was lifted, the T21 runs' own surface was carried to the finer grid area for area, the start was cold, and the
readings were restated for the grid (`lab/validation/finer_grid_rules.json`, `the_runs` and `readings`).

| Piece | State | Work |
|---|---|---|
| The build | Made by an existing tool. The builder compiles PlaSim for a run's resolution, levels, ranks and precision with ExoPlaSim's own script, which offers T21, T42 and T63 to T170 [code] | One build for each count of processes, about 15 s each at T21. Every patch's entry in the README lists T42 as untested [read] |
| The level set | To be written, small. The writer refuses a generated set of fifteen levels at T42, because PlaSim presets `gamma` 0.007 for ten levels there and 0.01 for every other count [read]. Fifteen levels at T42 keep the 0.01 of the T21 runs, and the Open Moon evaporates its rain by patch 14 (`NEVAPPREC = 2`) | Lift the refusal for a stated case, with its test and its line in the README; confirm in the source that `gamma` is idle under patch 14 |
| The step and the model day | Configuration alone. The model day lasts 2,575,191 s. A step of 15 minutes gives 2,861 steps a day, a prime, so no record divides the day. A step of 14.4 minutes (100 steps in 24 hours) gives 2,980 steps a day and 35,760 a year, with a record every 298 steps: ten a day of 71.5 hours, as at T21 [calc] | `timestep_min = 14.4`. Under the physics' step (`NDYNSTEP = 1`) the air, the ground and the Sun keep one clock, so defect A14 stays away at any count |
| The advective limit | Guarded by the lab. At 14.4 minutes the limit is 47.9 m/s, where T21 at 30 minutes has 46.0; the thirty-year check's largest wind reached 82% of that [read; calc] | The guard warns at 90%. A step of 12 minutes (57.5 m/s, 3,576 steps a day, twelve records) is the fallback, at 20% more time |
| Surface and geography | Made by an existing tool. `geography.model_surface` averages the scenario's seas, lakes and land heights onto any of ExoPlaSim's Gaussian grids, and the writer forms the two surface files (`N064_surf_0129.sra`, `N064_surf_0172.sra`) [code] | A run of the tool and a look at the fields. The finer relief and coasts are then part of what changes; holding the T21 surface on the finer grid takes the regridding of the next row |
| The start state | To be written, or a spin-up. A T21 restart cannot start a T42 run. `levels.carry_restart` carries a restart between level sets and reads the horizontal sizes from the file; a carry between truncations is new work: the spectral records padded with zeros, the surface, soil, sea and ice records regridded under the new mask [code; prop] | The carrier with its tests (a carry onto the same grid byte for byte; a first year without a shock), a few days of work. The other way is a cold start with a common spin-up of about 15 model years before the forms branch |
| The tables | Present. `twilight.dat` and `lwcorr.dat` hold one value for each layer, `lab_rain_law.txt` follows the air, and the star's files follow neither grid nor levels [read] | None to run. `lwcorr.dat` was fitted on a state of the T21 climate, so its standing on a T42 state is unread (risk 3) |
| The diffusion | Preset by the model, and other than T21's. At T21: second order (`ndel` 2) from wavenumber 16, with 0.2, 1.1, 5.6 and 0.1 days at n = 21 for divergence, vorticity, temperature and humidity. At T42: fourth order (`ndel` 4) from wavenumber 17, with 0.06, 0.3, 0.76 and 0.1 days at n = 42 [code] | The three forms at T42 are PlaSim's conversion (27.32 times), ten times and the stated T42 times, by the same namelist lines. What that does to the question is risk 4 |
| The 27 patches | A search of the patches' added lines found no truncation and no grid size named [code]. The top friction is stated by level, and the Sun's clock counts model days | None found. The first model day at T42 is the test of it |
| Reductions and readings | To be adapted. The yearly reduction takes its sizes from the file; the wind readings name the T21 rows at 86° and the spectra the wavenumbers 8 to 21 | The rows and the wavenumbers restated for T42, with the T21 measures kept on n up to 21 |
| T31 | To be written. PlaSim holds T31 (48 latitudes, its own step preset and surface files), and ExoPlaSim's script and the lab's table of grids leave it out [code] | A change to the compile script and to the lab's table, each with tests |

## 2. The cost, measured on 10 and 11 December 2026 [code]

The chain of the test measured each cost that this section had estimated from T21 records
(`lab/validation/finer_grid.json`, `the_chain_and_its_cost`): the Open Moon at T42 on fifteen levels, at a step of 14.4
minutes with 35,760 steps a model year.

| Processes | Minutes a model year, a run alone; its one model day of 2,980 steps from the cold start | In the chain | The estimate of 10 December, alone: low; middle; high |
|---|---|---|---|
| 4 | 31.8; 159.1 s | 41.5 to 42.5 with three runs side by side beside other work, and 35.5 in their last year | 25; 34; 49, and 40 side by side |
| 8 | 21.6; 108.0 s | unmeasured | 14; 20; 29, and 23 side by side |
| 16 | 16.1; 80.5 s | 15.2 to 16.6 over the spin-up's 20 years | 10; 14; 21, and 17 side by side |

Each measured rate lies inside its estimate's range. A run gains a factor of 1.98 from 4 to 16 processes. Beside the
T21 records the estimate was drawn from (177.1, 103.7 and 74.5 s a model year of 17,160 steps on 4, 8 and 16 processes
[read]), a T42 year costs 10.8, 12.5 and 13.0 times a T21 year and a T42 step 5.2, 6.0 and 6.2 times a T21 step [calc],
inside the 4 to 8 that the estimate spanned.

A model year fills 1.79 GB of a run's folder, where the estimate held 1.1 GB: 0.51 GB of output, 0.88 GB of the ice
module's output, 0.37 GB of the sea's and a restart of 0.03 GB. The estimate took four times T21's 276 MB a year; the
measured year is 6.5 times that.

The whole chain took 12.9 hours and 90.1 GB, which `du` prints as 84 GB in units of 2³⁰ bytes: the timing test on 4, 8
and 16 processes (6 minutes and 0.5 GB), the spin-up of 20 years on 16 processes (5.3 hours of run time, 5.5 with the
driver's reading of each segment's winds, and 35.8 GB) and the three forms for ten years side by side on 4 processes
each (6.9 hours of run time, 7.3 with the readings, and 17.9 GB each). The approval had held about 4.7 hours for the
spin-up and 6.7 for the three runs, within a factor of two, and about 55 GB. The patched model ran its 50 model years
with no abort at the step of 14.4 minutes, its largest 71.5-hour mean wind between 25% and 72% of the advective limit
of 47.9 m/s.

## 3. The test's design, as options

Each option runs under the physics' step at the shield's full light with the fitted table, the square's settings,
from one start. Hours are wall time with the runs side by side on 4 processes each, at the measured 42 minutes a
model year, where the proposal held 40 (29 to 58); disk follows the measured 1.79 GB a model year.

| Option | Runs | Model years | Hours | Disk |
|---|---|---|---|---|
| A | T42, the nonlocal layer; the stated times and 27.32 times | 7 | 4.9, at the rate of three side by side | 25 GB |
| B, as run | T42, the nonlocal layer; the stated times, ten times and 27.32 times | 7, then to 10 | 4.9, then 2.0 more: 6.9 measured | 38 GB, then 54 GB measured |
| C | T42, the three forms with and without the layer | 10 | 7.0 with six runs at once on 24 processes, a rate unmeasured, or 14 in two batches | 107 GB |
| D | T31, the nonlocal layer; the three forms | 10 | 1.9 to 2.9, an estimate still | 18 GB, an estimate still |

The years follow the T21 runs: beside the layer the stated times' effect showed from year 3, passed 1 K in year 6
and read 1.64 K in year 7 and 2.82 K in year 10. A cold start adds a common spin-up once: the proposal held about 15
years, 3.6 hours on 16 processes and 17 GB, and the 20 years that ran took 5.3 hours and 35.8 GB. Option D costs a
third of B and says less: T31 keeps T21's second order and its times, so at the stated times the wavenumber 21 is
damped over 7.8 days there, inside the range of the three T21 forms (1.1, 11 and 30 days for vorticity), where T42
at its stated times damps it over 219 days [calc].

**A sketch of the rules, to be fixed before any run.** Readings as in section 39: the global surface in the last
year, the relative humidity at σ 0.437, the two cells, the net flux's gain, and the spectrum.

- *The forms agree* at T42 where the stated times and 27.32 times stand within 0.5 K of each other in the last
  year, the middle air within 0.03 and each cell within 15%. At T21 they stand 1.64 K apart in year 7 and 2.82 K in
  year 10, 0.12 apart in the middle air and 33% to 49% in the cells.
- *The forms still part* where they stand more than half the T21 difference apart in the same year (0.8 K in year
  7, 1.4 K in year 10). The dependence then belongs to the diffusion and the grid leaves it standing.
- *The finer run sides with a T21 form* where the forms agree and their mean lies within 0.5 K of one T21 form of
  the same year and more than 1 K from the stated times' or from the other two, with the middle air, the cells and
  the gain nearest the same form (27.32 times: 0.50, 51 and 53, 1.38; ten times: 0.48, 56 and 58, 1.30; the stated
  times: 0.38, 68 and 78, 0.57). Ten times and 27.32 times stand 0.28 K apart at T21, so the surface separates the
  stated times from the pair, and the middle air, the cells and the spectrum on n up to 21 must separate the pair.
- A T42 state away from all three T21 forms is an outcome of its own: the finer grid changes the relief, the step
  and the share of rain that resolved ascent makes, each apart from the diffusion.

## 4. Risks that could void the test, and how each shows early

1. **The start adjusts too long.** A carried state that shocks, or a cold start, leaves the forms' differences
   inside a common drift. It shows in year 1: the baseline's first year at T21 read −5.35 W/m² at the top and
   300.59 K, and a carried start should read near them.
2. **An instability at the finer step.** An abort, or a largest wind above 90% of the limit. It shows in the
   timing test's model day and in year 1; the step of 12 minutes answers it at 20% more time.
3. **Tables fitted at T21.** `lwcorr.dat` removes the mean error of a T21 state. Every T42 form shares it, so their
   differences stand, and the comparison with T21 shifts by what the table misses. It shows as a common offset of
   the net flux in year 1; the table's test on a T42 state would read it, at four to eight times its T21 cost.
4. **The T42 times change the question.** At the stated T42 times the wavenumber 21, T21's truncation, is damped 100
   to 730 times more slowly than at T21's stated times and 4 to 27 times more slowly than at T21 under PlaSim's
   conversion, and the wavenumbers below it more slowly still [calc]. All three T42 forms then leave T21's scales
   nearly free, and may agree for that reason; the finer run would then side with the weakest T21 damping by
   construction. It shows in the spread of the three forms by year 3 to 5. A fourth run that gives T42 the T21 damping
   on the shared scales (`ndel` and `nhdiff` are namelist entries) would separate the grid from the diffusion, at one
   more run's cost.
5. **The untested path.** No patch has run at T42. It shows in the timing test.
6. **The cost.** The estimate holds within a factor of two; the timing test sets it.

**How each risk showed, 11 December 2026** [code; calc] (`gap_series.md`, section 40).

1. The start adjusts too long, and this is the test's first limit. The spin-up ended its 20 years at 291.13 K, still
   warming 0.20 K a year under +1.61 W/m², with an e-folding time of 6 to 8 years where the rules took 5; the form
   that continues it rose 1.16 K more in ten years, as much as the forms differ.
2. No abort and no restart at the shorter step: the largest 71.5-hour mean wind reads 72% of the limit, in the run
   at the stated times.
3. Unread. From a cold start the first year shows no common offset of the net flux, and the table's standing on the
   colder T42 states stays open.
4. The three forms part (1.06 K and 1.25 K below PlaSim's conversion in year 10 at the stated times and at ten
   times), so the agreement by construction that this risk named stayed away. Every T42 form holds the dry middle
   air and the strong cells of T21's stated times, where the risk expected the finer runs beside T21's weakest
   damping. The fourth run stays the reading that would separate the grid from the diffusion.
5. The path ran: the series of 27 patches at T42 for 50 model years, each namelist entry echoed as stated.
6. Each measured rate lies inside the estimate's range; the disk a model year stands 1.6 times the estimate.

## 5. Recommendation

Option B in two stages, after the timing test, from a carried T21 start. The layer stays in the design run, so the
layered runs decide and the six runs of option C would double the cost for the pair the choice leaves aside. Ten
times beside the two ends shows whether the forms keep their T21 order, and a stop at year 7 reads the outcome
where the T21 effect had passed 1 K, with three more years in reserve. T31 is set aside: it costs new code in the
build and keeps the damping on T21's scales inside the range already run.

The order of the work, each step at the author's word: the level set's refusal lifted; the timing test (10 minutes of
machine time); the restart's carrier with its tests; one model year at T42 under PlaSim's conversion from the carried
start, as a check of risks 1 to 3 (14 minutes on 16 processes, 10 to 21, and 1.1 GB); the rules; then the three runs
(4.7 hours and 23 GB to year 7). Before the first run three things are written: the writer's change, the carrier, and
the readings restated for the finer grid.

As run on 10 and 11 December 2026, by the rules: option B to year 10 from a cold start with one spin-up of 20 model
years in place of the carried start, as one unattended chain whose first stage was the timing test. The carrier
between truncations stays unwritten.
