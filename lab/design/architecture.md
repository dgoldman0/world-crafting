# The lab: architecture

The lab's design on the `lab` branch, closed for coding on 2026-10-18 with the author's answers of
2026-10-17 and 18, to which the author added the flagship study on 2026-10-19 ([waterworlds.md](waterworlds.md)).
Each part described here stays a proposal until the code that builds it lands;
[inventory.md](inventory.md) describes what exists today, [regeneration.md](regeneration.md) what depends on
what.

## What the lab is for

A world is written down once, and ExoPlaSim and CM1, then SWAN, SWASH and other codes, are configured,
built, run, calibrated and analysed from that description. Three tasks that Terluna performs by hand
become the lab's routine work:

1. **Regeneration.** When a world, scenario or model parameter changes, the lab lists every derived input,
   calibration, build, run and analysis that depends on it, prices their rebuilding from past wall times
   and rebuilds them in order.
2. **Reach.** For any world the lab reports which of the models' Earth assumptions are repaired, which
   calibrations hold there, which need refitting and which schemes it refuses.
3. **Evidence.** Every product records its producer, its inputs and the parameter values it read, and the
   kind of evidence it is; a fit records the range of states it was fitted on as well.

The Open Moon, compared with Terluna's results, is the lab's test case, with Earth beside it as the Earth
control; both have Earth-like air, nitrogen and oxygen with water and modest carbon dioxide, the Moon's under
gravity, rotation, sunlight, column mass and scale height far from Earth's. The flagship study, a family of
low-gravity waterworlds after Arnscheidt, Wordsworth and Ding (2019), models each of its worlds under steam alone
and under such air ([waterworlds.md](waterworlds.md)). A scenario of steam alone, an air whose main gas condenses,
runs in a one-dimensional column of the lab's own, and the adapted three-dimensional models exclude it, as they
exclude scenarios whose air is dominated by CO2 or CH4, whose surface pressure reaches several bar, or whose
condensables are other than water; the registry refuses each of these for the three-dimensional models until one
that handles it is adapted. Three entries of the registry's seed state that rule since 6 December 2026:
`air-majority-gas` refuses a dry air whose largest gas is other than nitrogen or oxygen; `air-minor-gases` one in
which nitrogen and oxygen together hold less than 0.95 of the dry air's mole fractions, a proposed bound that
Earth's air and the Open Moon's meet near 0.99, since the models take a minor gas's heat capacity and its
broadening of the other gases' lines as air's; and `air-condensable` an air whose condensable is other than
water. CM1's case writer and job wrapper evaluate them with the registry's other entries, and ExoPlaSim's run
writer evaluates these three as it writes a run, the rest of its entries waiting for plan.md's stage 6. An air of
steam alone joins the first with its scenario field (plan.md, stage 9), and a surface pressure of several bar has
no entry yet.

The lab runs from the command line on one shared machine. Its stages are plain Python functions, which the
lab's runner, a small local service, calls in the order the stage graph sets; the command line is the
runner's first client, and a user interface can be a second.

## Principles

- **An ensemble of its own.** The lab models found and crafted worlds for their own sake, and its design,
  numerics and code are chosen for that work alone (the author's direction of 2026-10-18). The Open Moon's
  case and some of its data come from Terluna, and the lab compares its values with Terluna's records
  within stated tolerances; it reproduces none of Terluna's runs, inputs, keys or quirks byte for byte.
- **Self-contained.** What the lab uses for its own work lives in world-crafting and the lab's store: its
  specifications, adapters and case writers, run bookkeeping, analyses, builds and runs, and the data it
  reads, copied with their provenance. Terluna's files serve the comparison tests alone, which skip where
  Terluna is absent (the author's decision of 2026-10-17).
- **One description, with every derived value computed.** Surface gravity comes from GM, R and the spin, the
  solar day from the rotation and the year, PlaSim's model day from ExoPlaSim's own rounding rule, and CM1's
  domain length from the radius and the latitude. The sunlight at the top comes from the star's spectrum, or
  its temperature alone, the orbit and the scenario's filter. CM1's grid follows the scale height, its
  raindrop limits the capillary length, its soil layers the solar day and its Sun the season. A scenario's
  sunlight scale may follow its reference temperature, which the target stage meets over GCM runs. A world may
  state such a value with its basis, as Earth's seed states the standard gravity of 9.80665 m/s², and the lab
  records it beside its derivation (world_spec.md, rule 2).
- **Internal forms, converted on import.** Where a form of the lab's own serves its computation better than the
  forms its sources use, each kind of quantity keeps that one form inside the lab: heights above the geoid on a
  global grid, a pressure at an equipotential, a spectrum as wavelength and irradiance, a climatology as fields on
  its grid. A reader converts outside data into that form as it imports them, from the Planetary Data System's
  images and tables, Terluna's products or a published model's output, and records the conversion with the
  product (the author's direction of 2026-10-19). A value stated another way is converted on import as well:
  Mars's seed states its pressure at the mean radius, which the lab will convert to a pressure at the areoid once
  Mars has heights, and refuses until then.
- **One register for the world and its scenario.** The Open Moon charter requires one versioned register of
  pressure and composition, water, gravity, rotation and the filtered spectrum (Terluna
  `ensemble/planning/Open_Moon_Editorial_Charter_control-01.md`, E3). In Terluna these values are typed into
  about twenty files (inventory.md), and the lab's world and scenario specifications become that register.
- **A header on every product.** It records:
  - the product's schema;
  - its producer, as a code identity;
  - its inputs: upstream products by hash and external data by pin;
  - its read set: every value it used from the world, the scenario and its run's settings, by name and
    value;
  - its evidence statement and state;
  - for a fit, the envelope of states it was fitted on.

  The header extends Terluna's data-product convention (`shared/README.md`, "Data products") and the
  recording of constants by name and value in `shared/provenance.py`.
- **Computed staleness.** A product is current while its key is unchanged; the key covers its producer, its
  upstream keys, its external pins, its read set and its environment class.
- **Refusal with a reason.** In any of five cases the lab stops the stage and names the cause:
  - an input is missing;
  - a hash differs;
  - the scenario and the run's settings lie outside a calibration's envelope, in the dimensions they fix;
  - a registry entry forbids the scheme;
  - a declared pair differs outside its delta (below).

  Outside an envelope or against a registry entry, the stage runs only on an explicit override, as the
  author decided on 2026-10-17. The override records its justification, which the lab copies into every
  downstream header, and the lab warns of it in the plan, at the start of the run and in every report built
  on its products. The other three causes stop the stage until the input, the hash or the pair is corrected.
- **Declared pairs.** A run or case derived from another names its change, as set fields or as a variant
  that its model's defaults define. The lab compares the two fully resolved input sets, build flags
  included, and refuses the pair when they differ elsewhere. A series point that the declared switches
  need counts within the delta. The check refuses, for instance, a twilight case whose control was compiled
  with other optimisation flags, the fault defect log C8 records in Terluna's 45° N pair.
- **Earth in two checks.**
  - **Identity, per patch.** With its switch at its identity default, the patched model reproduces the
    released model's own Earth configuration byte for byte.
  - **The Earth control, per pipeline.** Earth's specification runs through the same derivations and
    adapters as any other world.
    - The lab's model defaults switch several repairs on for every world, the synodic Sun clock among them,
      so the pipeline's Earth run follows other code paths than the released model's. Byte identity is
      therefore required of each patch alone.
    - The pipeline's Earth run is compared with a released run configured through ExoPlaSim's own
      interface with the same air and sunlight: its global means of surface temperature, top-of-atmosphere
      net flux, precipitation and cloud cover must fall within two standard deviations of the released run's
      yearly means, a criterion the author accepted on 2026-10-17. Plan stage 8 opens with the two runs.
- **A shared machine.** Every job states its threads, memory and disk. The lab checks the load and the
  free disk before it starts one, and runs it at reduced priority.

## Concepts

| Concept | What it is | Identity | In Terluna today |
|---|---|---|---|
| World | A body: its size and mass, rotation, orbit, star and any host planet | Name and content hash | `shared/constants.json`, through `climate/gcm/boundary.py`, into `moon_gcm_configuration.json`; the year and eccentricity typed into `exoplasim_run.py:841-842` |
| Scenario | A designed or supposed state of a world: air, water, shield and sunlight scale, surface properties, outside forcings | Name and content hash | `EXPERIMENTS` (`exoplasim_run.py:85-94`), parts of `MODEL`, command-line flags |
| Model defaults | One model's settings for any world: upstream pin, patch-series state and switches, grid, physics options, output, guards. CM1's also name variants and give lengths, times and rates at a reference state | Name and content hash | `MODEL` (`exoplasim_run.py:98-145`), `BUILDS`, `case_settings` (`cm1_run.py:1979-2035`) |
| Study | One scenario's whole chain: its GCM runs and the CM1 cases forced from them, each extending its model's defaults | Name and content hash | `EXPERIMENTS` and `CASES` together |
| Calibration | A fitted product, with the states it was fitted on and its residuals | Content hash | Scalars typed into `MODEL`; JSON products in `climate/results/gcm/` |
| Experiment | A GCM run in a study: its settings, calibrations, initial state and length | Its product key ("The stage graph and staleness"), which names its folder in the store | GCM run folders and their run key (`exoplasim_run.py:905-911`) |
| Case | A cloud-resolving slice in a study, forced from one of its experiments and, for a box, from a ring's day–night circulation: geometry, years, variants, CM1 settings | Its product key, as for an experiment | `CASES` (`cm1_run.py:1093-1526`), `case.json` |
| Build | An executable made from an upstream pin, a patch set, compile-time constants and flags | Hash of all four, with the compiler and its version | `cm1/build/<label>/build.json`; the patched ExoPlaSim copy on the drive |
| Delta | The declared difference between two experiments or cases: set fields, named variants | Part of the derived item | Prose ("so the pair differs in that alone") |
| Registry entry | One Earth assumption in one model: its location, what it assumes, when it matters, what repairs it | Stable id (A1, B1, …) | `notes/defect_log.md` |
| Record | What happened: segments, wall time, outputs, checks | Belongs to its run or case | `progress.json` |

A world file holds what the body is, and a scenario file what has been made of the body or is assumed for
it. The Moon's shield, its 28% seas and its air are scenario choices, so the Moon at 1.0 atm becomes a
second scenario of the same world. A run's settings are its model's defaults with the study's changes, and
the registry and the envelopes test those resolved settings.

## Components

```mermaid
flowchart TB
  subgraph specs [Specifications, in Git]
    W[worlds] --- S[scenarios] --- C[model defaults] --- E[studies: experiments and cases]
  end
  specs --> D[derive: quantities every model needs]
  D --> R[registry and reach report]
  D --> G[stage graph: keys, read sets, staleness, plan]
  R --> G
  G --> RN[runner: the job queue, within the machine budget]
  RN --> P[producers: surface, sunlight, air, reference columns, ledger, fits]
  RN --> B[builds: ExoPlaSim, CM1]
  RN --> J[jobs: GCM experiments, CM1 cases]
  P --> ST[(store: products, builds, runs)]
  B --> ST
  J --> ST
  ST --> X[coupling: GCM state and ring output to CRM slices]
  X --> J
  ST --> DG[diagnostics and reports]
```

| Component | Working module | Does | Built from |
|---|---|---|---|
| Specifications | `lab/worlds/`, `lab/configs/`, `lab/studies/` | Worlds, scenarios, model defaults and studies in TOML; `extends`, `set` and `variants` express a derived item and its delta | `EXPERIMENTS`, `MODEL`, `CASES` |
| Derive | `worldlab.derive`, `worldlab.sunlight` | Pure functions from a specification to the quantities the models need: g; Ω; the solar day; the scale height, H/R, the column mass and the Chapman horizon factor; ExoPlaSim's calendar (rotations per year, model day, steps per day, whole-day run steps) and a run's level set, the released model's or one generated for the world; the gas mass fractions and gas constant; CM1's domain lengths and Coriolis parameters. `worldlab.sunlight` gives the sunlight at the top and the ice-optics weights from the star's spectrum and the filter | `paper/tools/regime_calc.py`, `boundary.planet()`, arithmetic spread through the runners |
| Registry and reach | `worldlab.registry`, `lab/registry/` | Earth-assumption entries and calibration envelopes, evaluated for a world, a scenario and a run's settings into a reach report | `notes/defect_log.md`, classes (a) and (b); the paper's table of reach |
| Stage graph and store | `worldlab.stages`, `worldlab.store` | Stage definitions, product keys and headers, read-set tracking, staleness, priced plans | Terluna's run key, `case.json`'s input hashes, `shared/provenance.py` |
| Model adapters | `worldlab.exoplasim`; `worldlab.cm1`, planned | Builds, input files, namelists, runs and guards for each model | `exoplasim_run.py`, `cm1_run.py`, `cm1_elec.py` |
| Coupling | `worldlab.couple` | GCM state to CRM inputs: reference profiles, mean vertical wind, sideways forcing, surfaces along rings and in boxes; a ring's output to a box's day–night forcing, which plan stage 3 replaces with the GCM's own budget at the box's site, through the whole column. That forcing is ported as `python/climate/crm/gcm_site.py` (16 November 2026), which the coupling calls: from a run's record and year files, the humidity read by the rule of defect A10, it gives a site box's files and namelist entries, and since 17 November 2026 a box that makes its own large-scale vertical wind by the damped gravity wave (patch 10 of the lab's CM1 series) or, since 18 November, by the weak temperature gradient (patch 11), against the GCM's air by local time or a column series the case supplies | `cm1_run.py:1162-1956`, `ring_crossings.day_night_advection`, `ring_heat_budget.gcm_sideways`; Terluna's `climate/crm/gcm_site.py` at `39c5ee04` |
| Producers | `worldlab.produce.*`, calling `python/`; `worldlab.gas_tables` since 6 December 2026 | The surface grid and sunlight files, reference columns, the reference radiation's gas tables, the curved-air ledger, the gas-band, shortwave, water-continuum and longwave fits, the ice optics; the seas from the heights and the lakes from runoff; the infrared of a glow in space. Each runs on the scenario's own values, where Terluna's tools default to Earth's air and a ground albedo of 0.1 | `boundary.py`, `exoplasim_run.sunlight`, `python/climate/gcm/*`, `python/atmosphere/*`, `python/illumination/sky/*`; Terluna's `geography/atlas.py`, `geography/drainage.py` and `glow.py` |
| Runner | `worldlab.runner` | A local service that keeps the job queue in the store, orders the stale products by the stage graph, starts each job once its inputs exist and the machine budget allows, and takes start, stop, resume, cancel and reorder from its clients | The shell chains in `session-tools/` |
| Jobs | `worldlab.jobs` | Each model job's wrapper: locks, segments, resume and stop files, with its progress written to its record | The loops of Terluna's two run scripts |
| Diagnostics | `worldlab.diag` | One implementation of the diagnostics every world needs: global and zonal means, energy budgets, composites by local solar time, profiles by band, GCM–CRM comparisons | `summarise_year`, `climatology.py`, the generic parts of the ring and box analyses |

Analyses particular to Terluna (comfort, named sites, the ecology and resource couplings) remain in Terluna
and read the lab's products.

## Specifications

Specifications are TOML, written by hand or by the lab's own commands and kept in Git, while products and
records are JSON written by the lab. In TOML a comment beside each value can give its source, and Python's
standard library reads the format (`tomllib`). A specification's identity is the hash of its resolved form,
computed after its `extends` chain and variants are applied and its derived values filled in, which leaves
formatting and comments out of the identity. [world_spec.md](world_spec.md) sets out the draft schema with
the Open Moon worked through.

The lab keeps three kinds of specification:

- **World and scenario files** hold the physical values once, for every model.
- **Each model's defaults** hold the settings only that model has, stated for any world.
- **A study** sets up one scenario's chain: its GCM runs, then the CM1 cases forced from them, each extending
  its model's defaults with the changes particular to the study.

Terluna builds families of cases, such as rings at six latitudes, in loops over Python dicts
(`cm1_run.py:1124-1159`). The lab generates each family into explicit entries of a study, which can then be
read and compared one by one.

## The stage graph and staleness

A **stage** is a producer with declared kinds of input, and a **product** is one result of a stage. A
product's key is a hash of five things:

- the producer's identity: the hashes of its module and of the in-house modules it imports, with models
  identified by build hash and external tools by version;
- the upstream products' keys, whose content hashes the header records;
- the pins of the external data it reads, such as HITRAN lines, TSIS-1, MT_CKD and the RRTMG tables;
- the values in its read set;
- the environment's class: Python and the major and minor versions of numpy, scipy and numba; for builds,
  the Fortran compiler and its version, and for a build at `-march=native` the CPU type it compiles for.

The full versions are recorded beside the key.

**Read sets** are declared by each stage, by name, so that a product's key follows from the specifications
before the product exists. The producer receives a tracking view of the specifications, which records each
value it reads by name and value and refuses a read outside the declaration. A derived value enters as
its value, so a consumer that reads only g stays current when GM and R change together and leave g where
it was. Terluna's `shared/provenance.py` applies this rule to its constants; the lab extends it to every
input. A run's guards, such as `guards.wind_share_of_limit`, warn without changing what the run computes, so its
read set leaves them out and a new share leaves every run current.

**Plan.** `lab plan` computes the keys from the current specifications and compares them with the store.
It lists the stale products in the order it would rebuild them, each priced from the wall times in its
records. `lab make` then hands them to the runner's queue, which runs them within the machine budget.

**The runner** is a long-lived local process that keeps its queue and each job's state in the store, so
that a restart, or another client, finds the work where it stood. It builds only what lacks a complete
product under its key, so the key remains the one test of staleness. Clients reach it through a local
socket in the store; `lab serve` starts it, as does the first client that finds it down.

- **Progress.** A job's wrapper writes its progress, by model year or one-day segment, into the job's
  record, which the command line and a user interface read alike.
- **Failure.** A failed job keeps its folder and record, from which it resumes.
- **Loops.** The fixpoint and target stages run as jobs that add their own GCM runs to the queue, each pass
  recorded.
- **Clusters,** later, through an adapter that submits a job to a scheduler such as Slurm in place of
  starting it here.

**The thin path** (18 November 2026; plan.md, stage 4). CM1's builds, cases and runs carry keys and headers
(`lab/worldlab/stages.py`): a case's key covers its producer, the hashes of the writer's modules and of the Python
tools it calls; its build's key; the forcing run's files by digest, with the years and site it reads; an upstream
case's key and the run's domain means within the reference's days; its settings' hash; its read set, declared by
hand as the derived values it takes, with the scaled values and the paths its study sets, since rule 9 leaves a set
value unscaled; and the environment's class. The producer holds the shared constants the air's and rain's tools read
(`python/shared/constants.py` and `constants.json`). The store caches the digests of large inputs by size and
modification time, and the forcing at a site by the run's files, the years and gcm_site's own hash. `python -m
worldlab plan <study>` computes each box's key from the specifications, finds whether its build, case and run stand
in the store, prices it from Terluna's sea box, which ran 59 lunar-day-equivalent days in 2.0 hours on 4 threads, and
lists the registry's checks, all before any run. Read-set tracking and staleness across the stage graph wait for the
stage.

**The test of the planner.** The dependency map in regeneration.md was worked out by hand from Terluna's
code. Before `lab make` acts on its plans, the planner's computed staleness must match the map in its
worked cases (plan.md, stage 4).

## Model adapters

Each model version has its own adapter, and a version that adds physics, such as reduced correlated-k
radiation or a deep-atmosphere core, also has its own patches and identity tests. An adapter states:

- what it needs from the derived quantities and the registry;
- how it makes a build;
- how it writes a run's input files;
- how it runs, resumes and stops;
- how its output is read into the diagnostics' variables.

**ExoPlaSim.**

- **Builds** (`lab/worldlab/builds.py`). A build extracts the ExoPlaSim 3.4.2 package from the pinned archive,
  takes from the lab's environment the compile files ExoPlaSim's configure wrote there for this machine, applies a
  point of the patch series and compiles PlaSim for the run's resolution, levels, ranks and precision with
  ExoPlaSim's own compile script, in an environment of PATH, home, temporary folder and the C locale alone, since the
  script's `make -e` would let any other variable override the makefile. Each input is read once, so the bytes the
  key hashes are the bytes the build uses: the archive, those compile files, the patches in order, the grid, the
  compile flags and the toolchain, each compiler's, mpirun's and make's path and version and the MPI wrapper's
  compile line. The lab files the build in the store at `builds/exoplasim-<the key's first 16 hex digits>/`,
  read-only, its record written last, and checks the executable against the record before it reuses a build.
  Terluna patched its shared installation with patches 01–06 and kept a second copy for 07–10 (inventory.md); in the
  lab each state of the series has a copy of its own. The build at patches 01–10 compiles Terluna's deployed sources
  byte for byte, in 25 s at T21. Run four steps on the adapter's files for Earth's control, the Open Moon and the
  seed waterworld, PlaSim compiled so reports the model day, steps per model day and days per year the lab derives.
- **The calendar** follows ExoPlaSim's own rule (`exoplasim/__init__.py:2609-2619`;
  `plasim.f90:1287-1302`):
  - `N_DAYS_PER_YEAR` is the year in whole days, 365 for Earth, when `rotationperiod` is 1, and otherwise
    12 · max(1, ⌊360/(12·P_rot) + 0.5⌋);
  - the model day is P_rot · N/(N − 1), and exactly one day when `rotationperiod` is 1 (`plasim.f90:1287`).

  The steps per model day, the whole-day run length, the steps per mean and the expected output count
  follow from it, replacing the values Terluna typed in for the Moon: 1,430 steps, 12 days a year and 120
  means (`exoplasim_run.py:98`). The steps per mean come from an interval in days: below a model day, the
  means a model day are the divisor of its steps whose mean lies nearest the interval, 10 means of 143
  steps for the Moon's 3 days; from a model day up, the interval takes whole model days.
- **Namelists and guards.** The lab writes every namelist from the pinned archive's templates: the entries
  ExoPlaSim's own configure writes for the same world, from the lab's derivations, then the series' switches and
  the run's calibrations, where Terluna's `build_model` (`exoplasim_run.py:1010-1085`) called configure and edited
  its files (world_spec.md, "Settled in code"). The guards remain: the band split, the run's key against resuming a
  changed run, free disk and the output count. A new guard checks the time step, a stated model choice,
  against the advective limit at the world's radius and the truncation with the run's largest wind, each
  model year.
- **Worlds all ocean and worlds locked to their star.** For an all-ocean world the writer sets ExoPlaSim's
  aquaplanet switch, `NAQUA`, and leaves the land mask and heights unwritten (`exoplasim/__init__.py:2858-2860`).
  For a world locked to its star it sets the synchronous mode, `NFIXED`, with the substellar longitude in
  `FIXEDLON` (`:2628-2630`), and gives the orbit's period as the rotation period, from which `ROTSPD` follows
  (`:2616-2617`); it keeps PlaSim's own Sun clock there, since patch 04's synodic clock replaces the mode's fixed
  hour angle and, at a rotation equal to the year, holds the star over 0° E whatever `FIXEDLON` states. The star's light files and, through patch 11, the ice-optics weights come from the star's own
  spectrum, which matters most around a red dwarf, whose light lies further into the near infrared than the Sun's.
- **Patch 10's solar weights.** Patch 10 writes the near-infrared weights of the TSIS-1 Sun into
  PlaSim as Fortran constants (regeneration.md, cross-dependency 13). Patch 11 reads them from the namelist
  as `ZICEW`, with patch 10's constants as its identity default, and the adapter writes them from the spectrum
  at the top of the air, the filter included. At that default, the build of patches 01–11 runs Earth's control
  with ice optics on, over two days, byte for byte as the build of patches 01–10, and the adapter's weights from
  the Sun's spectrum change its output (`lab/tests/test_builds.py`). A build whose series stops before patch 11
  keeps patch 10's weights, from the unfiltered Sun, and registry entry `exoplasim-ice-weights` warns of them.
- **The surface gust.** Patches 12 and 13 put Beljaars's convective gust and CM1's surface-layer similarity over
  ice-free water into PlaSim's surface transfer, in place of its free-convection term over water and its least wind
  of 1 m/s, each behind a namelist switch whose default keeps the released transfer (`models/exoplasim/README.md`).
  The adapter writes `NGUST` and `NSIMW` from one setting, `switches.surface_gust`, each where the run's series
  holds its patch, and refuses a gust whose patches the series lacks. The defaults keep `none`, the released
  transfer, until the Earth control's test (`PLAN.md`). At the switches' defaults the builds of patches 01–12 and of
  patches 01–13 run Earth's control, over two days, byte for byte as the build of patches 01–11, and each
  setting changes the output (`lab/tests/test_builds.py`).
- **The rain's drops.** Patch 14 evaporates PlaSim's falling rain from its drops' sizes and fall speeds, in place
  of the constant `gamma`, behind the third value of PlaSim's own switch `NEVAPPREC`
  (`models/exoplasim/README.md`). The adapter writes that switch from one setting, `switches.rain_evaporation`,
  where the run's series holds the patch. With `drop_sizes` it writes the patch's six entries and the table
  `lab_rain_law.txt` from one record of the run's calibrations (`RainDrops`): the fall law, the self-collection
  rate and the breakup's density exponent, which `python/climate/gcm/rain_drops.py` computes from the scenario's
  air at 2 m, and the rule and sizes of the rain's births, a calibration on cloud-resolving boxes. It refuses the
  setting on a series without the patch, in a first run, without that record, and with a table on which the model
  would stop. The defaults keep `gamma` until the Earth control's test (`PLAN.md`). At that default the build of
  patches 01–14 runs Earth's control, over two days, byte for byte as the build of patches 01–13, and the drops'
  sizes change the output (`lab/tests/test_builds.py`).
- **The twilight's clear share and its single count.** Patch 15 takes patch 07's twilight in each layer in the clear
  sky above it, its sunlight by PlaSim's random overlap of cover and its infrared escape through the cloud above at
  each layer's longwave transmissivity, and patch 16 starts each pass of `swr` from zero where the Sun is down, so
  that the clear-sky diagnostic's pass leaves its twilight out of the run (defect log C21;
  `models/exoplasim/README.md`). Both read the run's own cloud and Sun, so the ledger stays a clear-sky ledger of
  the world's column. The adapter writes `NTWLCLEAR` and `NTWLZERO` from `switches.twilight_clear_share` and
  `switches.twilight_counted_once`, each where the run's series holds its patch; both resolve off where the curved
  air's terms are off. The defaults keep patch 07's terms, since each fix enters opt-in, and count the night's
  twilight once, since that restores the released model's diagnostic (`PLAN.md`, "Decisions"); the clear share is
  refused on a series without patch 15, and a series that stops before patch 16 keeps patch 07's passes. At those defaults the builds of patches 01–15 and 01–16 run
  Earth's control with the Open Moon's ledger, over two days, byte for byte as the build of patches 01–14, with
  the twilight and the clear-sky diagnostic each on and off; with the single count, the run with the diagnostic
  ends in the state of the run without it, and the clear share changes the output (`lab/tests/test_builds.py`).
- **The wind at 10 m.** Patch 17 brings the lowest level's wind down to 10 m on Geleyn's profile through the
  lowest layer, from the drag of the surface transfer at each step and on that drag's roughness, and writes its
  means as codes 165 and 166, `uas` and `vas` (`models/exoplasim/README.md`). It is a diagnostic: the model's state
  stays as it was. The adapter writes `NWIND10` from `switches.wind_10m` where the run's series holds the patch, in
  a first run as in any other, and a series that stops before the patch writes none. The default writes the wind,
  since a diagnostic that changes no state leaves the Earth control's test nothing to gate (`PLAN.md`,
  "Decisions"). With the switch at 0 the build of patches 01–17 runs Earth's control, over two days, byte for byte as
  the build of patches 01–16; with the switch on, the run ends in the same restart byte for byte and
  its output gains the two codes, every other record byte for byte (`lab/tests/test_builds.py`).
- **The deep convection.** Patches 18 to 20 add Frierson's simplified Betts–Miller scheme beside Kuo's, behind
  PlaSim's own `NPRC` (`models/exoplasim/README.md`): the relaxation toward a lifted parcel's temperature and a
  share of its saturation (patch 18), the depth test as a share of each column's surface pressure with the mixing
  within layers (patch 19), and the shallow cap (patch 20). The adapter writes `NPRC` from `switches.convection`
  where the run's series holds patch 18, Kuo's 1 by default under the opt-in rule (`PLAN.md`), and with
  `betts_miller` the scheme's entries from `[betts_miller]`, each where the series holds the patch that reads it;
  its relaxation time is seconds, Frierson's 7,200 by default, or the world's by the similarity of rule 9
  (`world_spec.md`), and the run's record carries the time with its basis. The scheme is refused on a series
  without patch 18, and each setting away from its patch's default on a series without that patch. At Kuo's
  setting the whole series' build runs Earth's control, over two days, byte for byte as the build of patches
  01–17, and each of patches 19 and 20 at its default runs the scheme byte for byte as the build before it
  (`lab/tests/test_builds.py`).
- **The levels.** A run's `levels` is the released model's count, 10 by default, or the table of a set generated
  for the world from the scale height and the heights its study states (`python/climate/gcm/levels.py`;
  `models/exoplasim/README.md`, "Level sets"). The set takes no patch: PlaSim reads its half levels from the
  namelist. `derive.levels` resolves the setting to the set's count and half levels, the build compiles for the
  count, and the adapter writes `NEQSIG` −1, `SIGH` and `TFRC` for a generated set and nothing for the released
  one, so that the default's files stay as they were. A calibration whose rows hold one value for each layer, the
  ledger's terms and the longwave correction, states the half levels it is laid on, and the adapter reads it on
  those alone. `levels.carry_restart` writes a restart from one set onto another by a conservative remap in σ,
  which the runner will call where a run starts from a run on another set. With the released ten stated as a
  generated set, the whole series' build runs Earth's control, over two days, byte for byte as with PlaSim's own
  formula, and the build for fifteen levels runs the Open Moon's set from a cold start and from a carried
  ten-level restart (`lab/tests/test_builds.py`).

**CM1.**

- **Builds.** Gravity, CO2 and O2 are the three values Terluna's builds compile in: core patches 01–03, 06
  and 07 and the electrified series' fall speeds read them as macros (`models/cm1/README.md`), so each world
  or air has needed builds of its own. CM1's dynamics and the Morrison scheme already take gravity from
  `set_constants` as the model starts. Since 11 November 2026 patch 06 of the lab's series reads all three
  from the namelist as `world_g`, `world_co2` and `world_o2`, each with the build's value as its default: it
  gives `set_constants`, RRTMG and the CAPE diagnostic the run's gravity and RRTMG its CO2 and O2, so that one
  build of the core and lab series serves every world, as the author preferred on 2026-10-17
  (`models/cm1/README.md`, "The world from the namelist"). A companion patch in the electrified series, still
  to write, gives the NSSL fall speeds the same gravity; until then an electrified build compiles its gravity
  in. The MYNN and MYJ boundary layers and the MYJ surface layer take gravity when they compile and keep the
  build's value, 9.81 in a build without the macro; the registry refuses them off Earth, and the model stops
  on them where the namelist's gravity differs from the build's. Until the namelist build passes its checks
  on one-day segments (plan.md, stage 3), the adapter compiles the values in (`world_constants = "build"` in
  `cm1/defaults`), and a build's key covers them with its patch set, flags and compiler. Since 18 November 2026
  `lab/worldlab/cm1_builds.py` makes the builds of the thin path, the core and lab series on the OpenMP makefile at
  CM1's flags or `-O3 -march=native`, as `builds.py` makes ExoPlaSim's: each input read once and hashed into the key,
  the patched sources checked against `expected-series.sha256` before the compile, at nice 10 in a fixed environment,
  and the build filed at `builds/cm1-<the key's first 16 hex digits>/`, read-only, its executable and the run files
  CM1 reads beside it, its record written last. A case that names a variant waits for the variants' series to be
  checked after the lab's.
- **Points in the series.** A build names how far it applies each patch series, as ExoPlaSim's builds
  name their point in theirs. The lab's patches follow the core series in a series of their own
  (`series-lab`), and each at its identity default gives the output of the build without it: the build's
  gravity and air for patch 06, Morrison's 2.8 mm cap, patch 08's 5–80 cm soil for the lab's patch 07,
  patch 05's equinox Sun for the lab's patch 08, and CM1's nudging, the wind relaxed on `lsnudge_tau` at every
  level and the box's own air drawn in where the mean wind converges, for the lab's patch 09, and the large-scale
  vertical wind that CM1 imposes, for the lab's patches 10 and 11, and CM1's count of its nudging windows, one a step
  from the first after each restart, for the lab's patch 12. Patch 13, a repair of CM1's threading with no switch,
  gives the output of the build without it on one thread, and on several wherever CM1's fault stayed silent (defect
  log A6). The electrified series' companion patch follows its patch 9.
- **Case kinds,** as Terluna has them:
  - a ring on a circle of latitude, or on a tilted great circle;
  - a box: flat, over terrain, or over terrain with sea;
  - a window run again from a restart, which nudges toward the window of its time under the lab's patch 12
    (defect log A12);
  - another case's inputs with a new build;
  - a finer box;
  - CM1's own samples.

  The lab adds two kinds of its own, idealized cases with their own base states: dry air of constant stability and
  wind over a two-dimensional ridge, at any gravity (`lab/worldlab/cm1_ridge.py`; [terrain.md](terrain.md)), and a
  periodic box in radiative-convective equilibrium over a sea of fixed temperature (`lab/worldlab/cm1_rce.py`).
- **Variants.** Twilight, terrain, sea and the electrified build are variants in CM1's defaults, each adding
  its patch series and the settings it needs (`lab/configs/cm1/defaults.toml`). A case names its variants,
  and those names form its declared delta.
- **Lengths, times and rates scaled with the scale height.**
  - The Rayleigh damping rate and the boundary layer's length already follow g (`cm1_run.py:2004-2005`).
  - The column width, the vertical grid, the model top, the nudging heights and the time step follow it in
    the lunar cases only through the values chosen for them. The defaults state these at the Open Moon's
    state, where Terluna's rings ran them. The adapter multiplies lengths by H/H_ref, with H = RT/(Mg) at
    the scenario's reference temperature, times by (H/c)/(H/c)_ref, with c = (RT/M)^½, and rates by the
    inverse. The defaults' reference state is the one Terluna's rings ran at, the Open Moon's air at 295 K
    under Terluna's gravity, GM/R² (`cm1/defaults`, `[reference]`); the spin term moves the lab's own lunar
    cases 5 parts per million from it. At Earth's 288 K and air, with CM1's 9.81 m/s², lengths take 0.161,
    giving columns of 965 m and a 24.1 km top.
  - From plan stage 3 the nudging heights are taken out of the rule: the air is held to the GCM's only above the forcing GCM's
    convection top, read from its output, since in Terluna's box over the Near-side Sea the 8–16 km hold stood in
    for the deep convection (`notes/cm1.md`, "The nudging and the convection"). The forcing gives them from the GCM's
    first level above that top, fully from the next (`python/climate/crm/gcm_site.py`, `held_heights`), and refuses a
    case whose Rayleigh layer, from `damping_base_fraction` of its top, begins below the first of them
    (proposed; registry `cm1-damping-below-convection`).
  - **Unscaled:** with the world's Sun in a case, the run length is set in the world's solar days, and the
    output, restart and nudging intervals stay in seconds. Terluna's gravity pair, which ran without a Sun,
    scaled those too (`time_scale`, `cm1_run.py:1974-2029`).
- **Raindrops, soil and the Sun.** Each follows the world through a patch with an identity default, all in
  the lab's series since 11 November 2026 (registry B28, `cm1-soil-day`, `cm1-equinox-sun`):
  - Morrison's breakup diameter and its cap on rain's mean diameter scale as (9.81/g)^½, the capillary
    length. Patch 03 of the lab's CM1 series scales both inside CM1 at the build's gravity where the namelist
    sets `brkup_gscale = 1`, refines the breakup's lengths by the air's density and sets the cap on the fall
    speeds; patch 04 gives rain the single-drop solver's fall law and the world's self-collection rate; and
    `python/atmosphere/rain` computes their entries for a world (`models/cm1/README.md`; `notes/cm1.md`, "Fall
    speeds"). The registry warns of the scaling below 1.62 m/s² (`cm1-rain-limits-range`). NSSL's two-moment
    rain, which the electrified box runs, has its explicit breakup off (`irainbreak`), and stage 3 identifies
    any other size limit it holds.
  - The slab soil's layers scale as (solar day/1 d)^½, where patch 08 fixes the lunar 5–80 cm on every
    world. The lab's patch 07 reads the top layer from the namelist as `soil_dz1`, 0.05 m by default, and
    the four layers below double from it.
  - The Sun takes the declination of the case's season, where patch 05's stands at the equinox. The lab's
    patch 08 reads it from the namelist as `sun_decl`, in degrees north and 0 by default. Each case
    starts at its own sunrise, at an hour angle of −acos(−tan φ tan δ), and the GCM reference it is forced
    from averages a window of solar longitude around its season, where Terluna's rings averaged whole
    model years.
  - For a world locked to its star, a further planned patch holds the star fixed in the sky over the case,
    with the moving Sun as its identity default (plan.md, stage 12).
- **The case writer** (`lab/worldlab/cm1.py`, 18 November 2026; plan.md, stage 3). From a study's case, its world
  and scenario, CM1's defaults and the GCM run that forces it, the writer gives a box over the sea everything CM1
  reads beside the build's own files: the namelist from CM1's radiative–convective template, with the scaled lengths,
  times and rates, the world's entries of patches 06 to 08, the rain's entries of patches 03 to 05 from the site's air
  at 2 m, the switches of patches 01 and 02, and gcm_site's entries; the sounding of the air the box starts from, the
  grid, the sea at the GCM's temperature and the forcing's files, with one solar day of nudging windows. Its forcing
  run is a setting of the case, a pin read in place (`forcing_run`), or its study's own run (`forced_by`), which waits
  for block 3; by the author's decision of 18 November 2026 the coupling study's boxes take Terluna's present design
  climate as test input, the turned run `A28R_301k_design_l15_snow_s938_turned_refit_precession` over its forty
  settled years. The coupling and its settings pass to
  `gcm_site.case_inputs` as the case states them, so that coupling `'wtg'` is written once gcm_site takes it, and a
  coupled box's reference may be another case's own domain mean by local time, read from that case's run
  (`lab/worldlab/cm1_read.py`). The forcing averages every record of the case's years, since the lab reads no
  record's season yet: a case states `coupling.reference_season = "year"` with its reason, and the window of solar
  longitude that the Decisions below set (`"window"`) is refused until the season can be read. The case's intervals
  are checked as the wrapper's segments need them: each segment a whole number of restart intervals, and the outputs,
  domain means and statistics each a divisor of the segment, since CM1 counts them from each restart's time. The
  registry is evaluated on the case's context before it is written. The case lands
  whole and read-only at `cases/cm1-<key>/`, with `case.json` holding its header and its record, every value with its
  source, and `index/<study>/<case>` names it. Rings and boxes over land or terrain wait for stage 3's widening.
  A case of kind `ridge` goes to the idealized writer beside it (3 December 2026): from the case's own table of the
  ridge, the base state, the grid and the run it writes the ground's heights, the sounding and CM1's mountain-wave
  namelist, with no forcing run, scales them to the case's gravity where that differs from its world's, and keys the
  case by its producer, its build, its settings and its read set; the header, the record's run, grid and build and
  the folder take the forced box's forms, and the job wrapper runs a case that holds no nudging windows.
  A case of kind `rce` goes to a second idealized writer (10 December 2026): a periodic box with RRTMG, the MM5
  surface layer and CM1's simple boundary layer over water held at the case's temperature, under a Sun that stands
  still (CM1's `testcase = 8`), with no nudging, large-scale wind or rotation. It takes the defaults' scaled values at
  the scenario's world by rule 9 and, under another gravity, each scaled length and time times g_world / g and each
  scaled rate times its inverse, with its intervals in seconds and its days stated by the case. It starts from the
  intercomparison's analytic sounding, or from the domain mean of another case's run, whose files enter its key, read
  at Earth-equivalent heights so that a case and its twin start from one state in pressure. Its microphysics is
  Morrison's or stock NSSL's, with the ice switches of patches 14 and 15 from the settings' table `ice`
  (`cm1.ice_entries`), which a forced box takes for Morrison too.
- **Refused schemes.** At a gravity more than 0.5% from 9.81 m/s², the registry refuses the schemes that
  hard-code Earth's gravity (`notes/cm1.md`): MYNN, the GFS EDMF and GFDL layers, P3, WSM6, Jensen–Ishmael,
  LFO and Goddard radiation. The tolerance is proposed; it passes the Earth control's 9.80665 m/s². Stock NSSL,
  which patch 15 of the lab's series wires to the run's gravity behind a switch, runs there where a case states
  `physics.nssl_gravity = "world"` (`cm1-nssl-gravity`, require-switch).

## Calibrations, envelopes and loops

A calibration is a product whose header also records:

- the reference model and its version;
- the columns or states it was fitted on, as ranges of surface temperature, precipitable water, column
  mass, composition, spectrum and the GCM's levels, with the model switches in force, such as ice optics;
- the fit's residuals;
- the fit's form.

The lab checks the envelope twice:

- **Before a run,** the scenario and the run's settings must fall inside it in the dimensions they fix:
  column mass, composition, spectrum, the GCM's levels and the switches in force. Outside it, the run
  waits for an explicit override (Principles).
- **After a run,** the settled state must fall inside it in every dimension, surface temperature and
  precipitable water included. Outside it, the run's products are marked "used beyond its fit", and every
  report built on them carries the warning.

Terluna's longwave and ice test (`A28_corrected_970_lw_ice`), which settled near 307 K, shows what the second
check catches: its longwave correction was fitted at 295 K, and Terluna's plan records that the corrected
layers stray by 5–7 W/m² already at 302 K. The lab's own run of that pair, on such a correction, is marked
"used beyond its fit" wherever it settles outside the fit's range, and kept as a sensitivity until the
correction is refitted with ice optics on, as the author chose on 2026-10-17 (plan.md, stage 8).

The GCM's levels are a dimension the first check tests. A calibration fitted on one level set and read on another
lies outside its envelope: Terluna's longwave correction fitted on ten levels left 6.4–8.8 W/m² by layer on its
fourteen and fifteen (registry `exoplasim-longwave-fit`; the rain's births hold their set in
`exoplasim-rain-births`). A table by layer is also laid on particular half levels, which it states and which the
adapter requires to be the run's. A correction that the remap lays on a new set is therefore a product on that set,
and its envelope still names the set it was fitted on.

Three calibrations are fitted on the GCM's own columns, as Terluna fitted its own:

- the shortwave multipliers, on 11 columns (Terluna's from `A28_dim5`);
- the water continuum (`TH2OC`), on cloud-free columns at 280 and 310 K, where Terluna chose 0.004 by hand
  trials (inventory.md);
- the longwave correction, on about 2,100 cloud-free columns (Terluna's from `A28_corrected_970_heating`).

The lab fits the longwave correction with `python/climate/gcm/longwave_fit.py` (2026-12-05), on the states of single
steps whose humidity belongs to the step, read from a run's snapshots or mean output. Its product is a calibration
with this section's header: the reference's gas tables, a product of the store by its key with the digest of its
arrays or the tool's cache, with the kernel's key of the table and the code's hashes, the report of the columns
against the tables' range, the lay-out of the reference column, the fit's
form, the level set, the ranges of surface temperature, layer temperature, vapour column and surface pressure of the
columns fitted on, the gravity, the dry air, the longwave's switches in force, the residuals on the sample, on a
held-out half and by band of latitude, and the hashes of the run's inputs. Its `calibration` holds what the adapter's
`Longwave` takes: the two rows, their temperatures, the half levels they are laid on and the exponent of T/T_ref the
table was fitted with, 4 where a product states none, which the adapter writes as `NLWCEXP` where it differs from 4
(patch 27; 0 holds the rows fixed). The adapter's `longwave_table` returns the product's `lwcorr.dat` byte for byte
(`lab/tests/test_longwave_calibration.py`). The envelope's two checks are still to be built on these ranges: the
registry reports a `calibration` test as unevaluated, and the adapter takes the rows and their half levels from the
script that prepares a run.

**The gas tables of the reference radiation** are a standing product of the lab's toolkit (the author's decision of
6 December 2026, `PLAN.md` on main): the correlated-k tables of water vapour, CO2 and ozone, with the collision-induced pairs' tables,
on which every fitted longwave correction rests and which serve every world of nitrogen–oxygen air with water as
its condensable.

- **The product.** `python -m worldlab tables build` (`lab/worldlab/gas_tables.py`) computes a declared set of
  nodes, the routine 1,683 or the grid's 2,268, with the reference radiation's kernel
  (`python/atmosphere/radiative_convective/ck.py` on `spectroscopy.py`) and files them at
  `products/gas-tables/<the key's first 16 hex digits>/`, read-only, the record written last. The record is a
  product's header with the gases, the bands and g-points, the node axes and the declared nodes, the range and a
  digest of the arrays.
- **The key** hashes the kernel's modules, the spectroscopic files as read and checked against the tool's record
  of inputs, the kernel's key of the table, the tables' settings with the declared nodes, the environment's class
  and the record's schema. The modules that file and read the gases' nodes leave their values as the kernel wrote
  them and stay out of the key, so a change to the range's report leaves a product current; the record states
  their hashes. The pairs' tables are the tool's copy of the lines `ck.load` computes them with, and each build
  whose nodes the kernel can load holds them equal to `ck.load`'s own to the bit.
- **A build** keeps to the machine's budget, runs at its priority and resumes from the nodes its partial folder
  holds, one build of a key at a time; before it is filed the folder is swept of every file the record leaves
  unnamed and read once as a reader reads it. Nodes that the kernel computed earlier into a cache are adopted once
  a sample of them, computed anew, equals the cache's files byte for byte, and the record states the cache's
  folder and the sample.
- **A reader** takes the product of the key its own code and inputs give, or one named by key, so that a
  calibration's product states the key and the digest of the tables it was fitted against and that product stays
  in the store under it.
- **The range.** The tables state their range, 0.1 Pa to 3.2 × 10⁵ Pa, 100 to 375 K and water fractions up to 0.5,
  and the lab treats it as a calibration's envelope (Principles, "Refusal with a reason"). The model on the tables
  refuses a column with a layer beyond a bound. An explicit override holds the bound's value there, as the
  kernel's interpolation does, and the report of each quantity, bound, distance and count goes with the override's
  justification into the reference pass's result and the fit's product. Refusal is the default because a value
  held at a bound is an extrapolation whose error no check has measured, which a fit would take into its table
  unseen. A layer that takes a node the product leaves out is refused under the override too, since the product
  holds no value for it (`notes/reference_radiation.md`, "The gas tables as a product of the lab's store").
- **Cost and state** (`lab/validation/gas_tables.json`, a timing probe of 6 December 2026 on the compute machine).
  Every node, 2,268, takes about 19 minutes on 16 processes and 4.9 MB; the routine set, 1,683, takes 14.7 minutes
  and 3.7 MB; and the 514 nodes that the Open Moon's and the Earth control's columns take, all of them in the
  routine set, would take 4.6 minutes and 1.1 MB. The table built there on 5 December can stand as the product's
  first instance as it is: adopted into a scratch store in 14 s, its sixteen nodes computed anew equal its files
  byte for byte, and the product reads back equal to the cache. Both products stand in the compute machine's
  store since 6 December 2026: that table registered as `products/gas-tables/22cc13ace4f9ea27`, and the whole
  grid as `products/gas-tables/76f4369a5ae903dd`, its 585 further nodes computed in 4.8 minutes on 16 processes,
  5.1 MB. Their keys differ in the declared nodes alone, and through the whole grid the two worlds' fluxes on
  sample columns equal the cache's to the bit (`in_the_store` of the same record).

Each refit changes the climate that supplies the next columns, so a **fixpoint stage** runs the loop that
`notes/exoplasim.md` puts first among its improvements: run, take the columns, refit, run again. A world's
first run takes each calibration at its identity default, the released model's own value, and the fixpoint
starts from it.

- **Stopping.** The stage stops once the parameters and the climate each move less than stated tolerances,
  or at a stated pass limit.
- **Record.** Every pass is recorded, and the product's evidence state becomes "calibration, consistent
  after n passes" or "calibration, unconverged after n passes".
- **First use.** The first such loop is the paper's first item of next work, the longwave at the settled
  state.

A **target stage** finds the sunlight scale of a scenario whose `sunlight.scale` is
`to-reference-temperature`, within the bounds that the scenario declares. Within one GCM run it corrects the
scale after each model year, from that year's surface temperature and net flux at the top, until the
global-mean surface temperature meets the scenario's reference temperature, and it then holds the scale for
the record ([target_stage.md](target_stage.md), accepted on 6 December 2026 in place of secant steps over
whole runs; the stage is unbuilt). Terluna took secant steps by hand (regeneration.md, "Loops").

- **Stopping.** Steering ends after three successive years within 0.1 K of the target whose corrections fall
  below twice a year's noise. The record is ten model years at the constant scale, and the stage returns the
  scale with its uncertainty and one of five verdicts, "out of reach" at a bound among them.
- **Nesting.** Within the fixpoint, a calibration that holds only near the state it was fitted on is fitted
  with the world held at the target, and the lock follows (hold, fit, lock).
- **Order.** Stage 5 builds it and tests it by replaying Terluna's trial runs, and its own runs wait for
  stage 7's runner like any others.

**Lakes from runoff.** A run's surface takes the lakes routed from the runoff of a named earlier run of its
study (`lakes_from`), and the first run of a chain takes the lakes routed from the runoff of a pinned
climatology (`water.lakes_start`), so that each link is keyed, every link's lakes are routed over the lab's own
heights, and the chain holds no cycle. A fixpoint step repeats the chain on request, until the lake area moves
less than a stated tolerance or a pass limit stops it.

## The registry of Earth assumptions and the reach report

An entry records:

- **Location:** the model, the file and line in the pinned upstream, and the form (constant, unit of time,
  geometry, fit beyond its range, latent defect).
- **Assumption:** for example g = 9.81, a solar day of 86,400 s, H/R = 0.0013, or a surface pressure below
  1,053.63 hPa.
- **Condition:** a list of tests, all of which must hold, on derived quantities, specification fields and
  the run's settings. Examples: gravity more than 0.5% from 9.81 m/s² with the MYNN surface layer, or the lowest
  level's pressure above 1,053.63 hPa. The seed in `lab/registry/earth_assumptions.toml` encodes these as
  structured tests that the lab can check and print.
- **State:** repaired, with its patch, switch and identity default; calibrated, with its stage; bounded;
  or open.
- **Action** when the condition holds and the run's settings lack the repair:
  - require the switch;
  - require a build;
  - require a refit;
  - warn, the warning copied into every product;
  - refuse.
- **Evidence:** the defect-log and verification-record entries it cites.

For a world, a scenario and a run's settings, the lab evaluates every entry into a **reach report**, which
lists:

- what is repaired;
- what runs at its identity default;
- what needs a refit;
- what draws a warning;
- what is refused.

Its first test is to reproduce the paper's table of reach (`paper/sections/reach.tex`) for the ten worlds
of `paper/data/worlds.json` as of 2026-10-17. Three of those worlds are slow rotators, which test the
Sun-clock entry across ExoPlaSim's rounding.

## Storage and records

| Where | Holds |
|---|---|
| Git (this repository) | Specifications, the registry, the design, small products (calibrations, tables and reports of a few MB at most), the records index |
| The store, at `$WORLDLAB_STORE`: a folder of the lab's own, on the research drive on this machine | `data/<digest>/` for the manifest's files, `builds/<key>/`, `products/<stage>/<key>/`, `runs/<key>/`, `cases/<key>/`, `caches/`, an index of human names, and the runner's queue, job states and socket |

Each run and case is filed under its product key, as `runs/<key>/` and `cases/<key>/`, and the name its study
gives it, as `<study>:<name>`, becomes an alias of that key.

- **Links between records.** A case names its experiment by key.
- **Paths.** Paths enter keys relative to configurable roots, so the ledger takes from a root the run folder
  that Terluna's ledger hard-codes (`notes/reference_radiation.md`, section 3). Terluna's pins resolve
  through `$TERLUNA_REPO` and `$TERLUNA_DRIVE`, or `lab/local.toml` where those are unset, which the
  comparison tests read and skip without (`lab/worldlab/roots.py`); the lab's own pins resolve through the
  manifest at `lab/data/manifest.toml`. `$WORLDLAB_ENV`, or `lab/local.toml`, names the lab's Python
  environment, beside the system Python that runs `make check`: ExoPlaSim from its pinned archive, with netCDF4
  and the other packages of `lab/requirements.txt`.

**CM1's cases and runs** (18 November 2026). A CM1 case lives at `cases/cm1-<the key's first 16 hex digits>/` and its
run at `runs/cm1-<the same>/`, so that a case runs once; the run copies the case's files, links the build's
executable and run files, and keeps its record, `run.json`, beside CM1's output. `index/<study>/<case>` links a
study's name to its case's folder. The caches sit under `caches/`: `digests.json`, `gcm-site/` and `gcm-mode/`.

**Comparisons with Terluna.** A comparison reads Terluna's records and output in place, under the Terluna
roots, and reports where the lab's values differ from them and why. It files nothing in the store, and the
lab's studies take their parents from runs the lab made.

## Native code

Work that needs the speed or the numerics of compiled code is written in Fortran, as the models are, and
scaffolding, data handling and orchestration stay in Python (the author's direction of 2026-10-18). That day
the tools were timed on one thread at nice 19, with the machine's load average at 2–7, on synthetic optics
except for the geoid and the line absorption, which read their real inputs; their logs were read beside.
Four kernels were picked out, each called from Python:

| Kernel | Today | In Fortran |
|---|---|---|
| The two-stream solver (`python/atmosphere/radiative_convective/shortwave.py`), inside every reference column | NumPy on one thread: 0.77 s for a slab of 47 layers and 40,000 points | 0.12 s, within 10⁻¹¹ of NumPy |
| The sky's scattering solver (`python/illumination/sky/solver.py`): 37 minutes of each ledger on 6 threads | numba | 1.3–1.5 times faster, equal to the last bit with `-ffp-contract=off` |
| The ledger's beam step (`python/climate/gcm/twilight.py`, `illumination/sky/solved_transport.py`): 412 of the step's 523 s | numba | 3–4 times faster with its loops reordered |
| PlaSim's radiation, as the shortwave and longwave fits call it (`python/climate/gcm/plasim_shortwave.py`, `plasim_longwave.py`) | Python copies of `radmod.f90` | PlaSim's own patched routines, compiled from `models/exoplasim/`'s series, so that the fits run the model's own code |

The longwave copy has been the lab's own since 2026-12-05, for many columns at once in NumPy: the 7.5 million
columns of ten Earth years are read and passed through it in 12 s on 10 processes, where the reference takes 6 min
on 16 for 122,880 columns, nearly all of a fit's time. The copy returns the clear-sky fluxes of two runs within
0.003 and 0.007 W/m² in the mean (`notes/exoplasim.md`, "Offline copies of PlaSim's radiation, surface transfer and
falling rain"), and the compiled routine remains the way to run the model's own code where a switch outside the
copy enters.

The row loop of the correlated-k overlap (`python/atmosphere/radiative_convective/ck.py`) becomes NumPy
array operations. The line absorption, already batched with FFTs, and the longwave, whose exponentials ran
only 1.3–1.6 times faster in Fortran, stay in Python, as do the GRAIL geoid (1 s), the seas and lakes (about 20 s) and
the lab's own code.

- **Where.** Each kernel's Fortran sits beside its Python tool, built by `make` with its flags in the build's
  key and called through C bindings. PlaSim's routines compile from the patched upstream source in
  `models/exoplasim/`, with their Python bindings beside the fits in `python/climate/gcm/`.
- **Acceptance.** A kernel replaces its Python once it agrees with it within its stated numerical tolerance,
  with the same spectral channels and scattering orders where those are chosen as it runs (plan.md, stage
  5). Its tests run under `make check` wherever gfortran is, the sky solver's among them, which pytest leaves
  uncollected where numba is missing.
- **Threads** follow the models' `OMP_NUM_THREADS`, within the machine budget.
- **A model's own routines whole.** Where a tool runs a whole set of a model's routines in their own order, as the
  column of PlaSim's physics does (`python/climate/gcm/plasim_column.py`, since 18 November 2026), the model's own
  makefile compiles them from the pinned archive and the run's series with the flags ExoPlaSim's `configure` wrote,
  and the tool supplies only what the model's layout lets it swap or what it must replace: a message-passing layer
  through the makefile's `MPIMOD`, and four routines whose symbols objcopy weakens in PlaSim's objects so that the
  tool's driver takes their place, each named with its reason. The tool runs as a program in a folder of the model's
  own files, read by the model's own start-up, and the Python beside it writes the folder, runs the program and reads
  its output, so that a stop or a trapped fault in the model ends the model's own process. The build lands in the
  store's `builds/` under a key of its inputs, read-only and written whole, as the GCM's builds are.
- **One source for the processor and the graphics processor.** The flights of an array's rings
  (`lab/worldlab/array_flights.F90`, since 21 December 2026) are the first kernel to run on both. gfortran compiles
  the file for the processor's threads, and AMD's amdflang compiles it for the graphics processor through OpenMP's
  target directives, each in double or single precision. `lab/worldlab/array_flights.py` builds a version at its first
  use into the checkout's `build/`, under a name made from the source, the compiler, its flags and the machine. The
  NumPy flights stay as the reference that the tests hold every version against
  ([array_tiles.md](array_tiles.md), "Compiled flights").

## Jobs and the machine

Terluna's two run scripts already lock, run in segments, resume and stop on request, and the lab keeps each
of these.
It adds:

- **A machine budget,** set per machine: total threads (half the cores here), memory and disk, which the
  runner allots among its jobs; nice 10; and a minimum of free disk and a load-average ceiling, which the
  runner checks before it starts each job.
- **Thread variables set explicitly:** `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `NUMBA_NUM_THREADS`.
- **Chains as queued targets,** replacing the shell scripts in `session-tools/`.
- **Disk planning before a case starts.** A 3-D box at Jura's size writes 54 GB over two lunar days.

**The thin path** (18 November 2026; plan.md, stage 7). `lab/worldlab/jobs.py` wraps one CM1 run. The machine's
budget comes from `lab/local.toml`'s `[budget]`, by default half the cores' threads, nice 10, 20 GB of free disk kept,
a load ceiling of the core count and a minute between looks at the load. A run asking more threads than the budget's
stops before it starts. Before each segment the wrapper holds the run back in place, the reason and the readings
recorded, while the load average from other work and the run's threads together exceed the ceiling, or the free disk
less the run's remaining estimated need falls below the minimum; between its own segments the run's threads are taken
out of the load average, which still holds them, and a STOP file or the wall-clock budget ends the wait.

The wrapper checks the build's key against the case's and its executable and the case's files by hash, and
evaluates the registry on the case's context with the case's overrides and the run's own. Its lock is an exclusive
`flock` on `run.lock`, whose descriptor the wrapper keeps open and hands CM1 with each segment, so that the kernel holds
the lock until both have exited; the file's text names the two processes for a reader and decides nothing. CM1 runs
in segments from its restarts, with the thread variables set, an unlimited stack, and death with its wrapper, checked
after the `prctl` in case the wrapper died first. SIGTERM or Ctrl-C kills CM1 and records the run as interrupted.
Before each segment the wrapper writes that segment's nudging windows from the case's solar day of windows, numbered
from the window that holds its start, so that CM1's count of its windows, which each restart sets back to the first
(defect log A12), holds the segment's window from its first step, and a case of any length reads at most the few
windows of a segment, where CM1 reads a hundred. A segment is recorded once CM1 has printed its normal end and its
restart at the segment's end is complete, since the lab's patches stop CM1 with status 0; its restart set, outputs,
statistics and wave's record are then written through to the disk, and the record keeps the restart set's sizes and
hashes, the outputs' sizes, the byte lengths of the statistics and the wave's record, and the values CM1 echoed as it
read them. A run interrupted mid-segment resumes from its last recorded segment whose files verify against the record,
falling back past any that fail; the outputs, domain means and restart sets past that time are removed, and the
statistics and the wave's record truncated in place to the recorded lengths. A STOP file left from before a start,
when no wrapper held the run, is cleared, and a new record over a folder that already holds CM1's files is refused.
`python -m worldlab run`, `status`, `stop` and `read` reach a run by the case's key as the caller's worktree computes
it, leaving the store's shared index of names aside; the runner, its queue and its socket wait for stage 7.

## A session with the lab

Intended commands, to be built in plan stages 1–8:

```sh
lab reach moon/open-moon                         # what is repaired, what needs a refit, what is refused
lab new scenario moon/open-moon-0.960 --extends moon/open-moon --set sunlight.scale=0.960
lab new study open-moon-0.960 --extends open-moon --scenario moon/open-moon-0.960   # runs and cases, own keys
lab plan open-moon-0.960                         # stale products, their order and their cost
lab make open-moon-0.960                         # fits, builds, GCM runs and CM1 cases, within the budget
lab diff open-moon:design open-moon:design_lw_ice                     # resolved inputs that differ
lab status                                       # the runner's jobs: running, waiting, stopped, with progress
lab stop open-moon-0.960:design                  # the runner writes the job's stop file; it resumes later
```

## Decisions

**Taken by the author on 2026-10-17, 18 and 19:**

| Decision | Choice |
|---|---|
| Home | The `lab/` directory of world-crafting, beside the verified patches, tools and notes: the package in `lab/worldlab/` and its tests in `lab/tests/` |
| Self-contained | What the lab uses for its own work lives in world-crafting and its store; Terluna's files serve the comparison tests alone (Principles) |
| An ensemble of its own | The lab's design, numerics and code are chosen for its own work; it compares with Terluna's records within tolerances and reproduces none of Terluna's runs byte for byte, as the author directed on 2026-10-18 (Principles) |
| Patches | Builds apply the `models/` series alone, which `models/check_patches.sh` applies to the pinned upstream sources |
| Format | TOML specifications, with sources as comments beside values; JSON products and records, in the form of Terluna's products |
| Runs | The lab's own runs begin once stages 2–3 have checked its inputs and builds and stage 7's runner holds them to the machine budget, and they are filed in its store; Terluna's runs stay in Terluna's folders, where the comparisons read them |
| CM1 compiled once | Patch 06 of the lab's CM1 series reads gravity, CO2 and O2 from the namelist, with the build's values as its defaults (11 November 2026); once the namelist build passes plan stage 3, one build of each patch set serves every world, the electrified set after its companion patch (Model adapters) |
| The flagship | A family of low-gravity waterworlds after Arnscheidt, Wordsworth and Ding (2019): their steam worlds first, to evaluate the ensemble against the paper, then Gaean air over the same bodies, then protection where that air lasts too briefly ([waterworlds.md](waterworlds.md)); the Open Moon, compared with Terluna's results, is the lab's test case (2026-10-19) |
| Later additions | The Moon at 1.0 atm, the same body with every calibration refitted; Mars at 1 bar, a new column and ledger inside RRTMG's range; and a slowly rotating Earth-like planet, which needs the general repairs alone. The decision of 2026-10-17 placed them after the Open Moon, and since 2026-10-19 they wait as possible additions after the waterworlds |
| Internal forms | Where a form of the lab's own serves its computation better, each kind of quantity keeps that one form, and readers convert outside data into it on import, recording the conversion (2026-10-19; Principles) |
| Outside an envelope | The lab refuses the run unless explicitly overridden, warns clearly even then, and records the override (Principles) |
| The Earth control's test | Global means within two standard deviations of the released run's yearly means (Principles) |
| The longwave correction | Refitted with ice optics on, since it was fitted with them off (regeneration.md, example d) |
| Engine | A custom runner, a small local service with its job queue in the store; the command line is its first client, and a user interface can be a second ("The stage graph and staleness") |
| Workflow | The lab's code follows AGENTS.md's software workflow, in small tested changes each reviewed once; drafts and review rounds stay with the paper |
| Native code | Work that needs compiled speed or the models' own numerics is written in Fortran, and scaffolding stays in Python, as the author directed on 2026-10-18 ("Native code") |
| Time-step guard | A warning where a run's largest 3-day-mean wind passes 90% of the advective limit, `guards.wind_share_of_limit` in ExoPlaSim's defaults; the hottest of Terluna's 45 scanned runs, all stable, reached 83.5% (`lab/validation/timestep_guard.json`, which holds no unstable run) |

**Proposed values,** kept as data that later work may change without code:

| Decision | Choice | Reason |
|---|---|---|
| Registry thresholds | The schemes that hard-code Earth's gravity refused beyond 0.5% from 9.81 m/s²; a ledger of the world's own column required beyond 10% from Earth's horizon air mass of 35; the thin-shell warning above H/R = 0.01; the soil-layer warning beyond 10% of the day's depth; the equinox-Sun warning above an obliquity of 5° | 0.5% passes the Earth control's 9.80665 m/s², 0.01 is about 7.5 times Earth's H/R, and 10% admits Terluna's lunar layers (`lab/registry/earth_assumptions.toml`) |
| Target stage and seasons | The target stage stops steering after three years within 0.1 K, records ten model years at a constant scale and ends within 30 model years (target_stage.md); a CM1 case's GCM reference averages ±15° of solar longitude around its season | Ten years, as Terluna's ring references average; Terluna's trials stopped at 295.02 K, within 0.1 K; ±15° spans a twelfth of the year |
