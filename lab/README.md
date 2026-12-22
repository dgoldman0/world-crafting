# The lab

An integrated environment for studying found and crafted worlds with the adapted Earth models: a world is
described once, and ExoPlaSim and CM1, then SWAN, SWASH and other codes, are configured, built, run,
calibrated and analysed from that description. The lab's test case is the Open Moon, Earth-like air under
gravity, rotation, sunlight, column mass and scale height far from Earth's, compared with Terluna's results, with
Earth beside it as the Earth control. Its flagship study is a family of low-gravity waterworlds, in steam and in
Gaean air ([design/waterworlds.md](design/waterworlds.md)).
The [waterworld synthesis](design/waterworld_limits.md) compares
the mass needed to retain water with the cooling needed to keep
an ocean in balance closer to the star.

Every product records its producer, its inputs and the values it read, from which the lab works out what a
changed parameter makes stale. A fit also records the states it was fitted on, against which the lab checks
each run that uses it.

**State on 15 December 2026.** Stages 1 and 2 passed. The lab closed
[stage 9](design/waterworlds.md#the-completed-comparison) as a qualified
reproduction and is testing physical limits on escape in stage 10.
In the [near-freezing calculation](design/steam_freezing.md), direct
ultraviolet heating supplies 20–38% of the energy needed by the time
the proposed steam wind has done half its expansion work over a 275 K
ocean at 1.5 m/s². The [infrared heat budget](design/steam_heat_balance.md)
then gives 50–86 W/m² of net cooling from molecular bending alone.
The proposed winds would lose heat too rapidly to maintain their
temperatures under the reference assumptions. In colder, saturated
steam the [initial reactions](design/steam_cold_hydrogen.md)
release 9–10% of the hydrogen needed to consume the water in a
billion years. Crediting both atoms in each affected molecule
raises that share to 18–19%. When [steam and fragments flow
together](design/steam_mixed_escape.md), the gas can exert the
same pressure at a lower temperature. Even with full delivery of
fragments from below, the deepest wind needs about 4 W/m² more
heat with a 213 K lower boundary. When the intervening steam
[absorbs radiation from below](design/steam_size.md), the shortfall
is 1.89 W/m² even with generous heating. At 275 K the estimated
power first falls short near 2,500–2,700 km radius, depending on
how many fragments reach the wind. These tests prescribe the water
loss rate. The physical minimum size remains open.

In the [proposed nitrogen comparison](design/waterworld_nitrogen.md),
8 kPa of nitrogen over a saturated ocean corresponds to 8.0% water
vapour by number at the surface at 275 K and 43.8% at 310 K.
The vertical profiles would measure how much water remains
after condensation as the air rises.

Of the [free oxygen left after escape](design/steam_oxygen.md),
30.5–36.9% dissolves if the entire liquid ocean exchanges oxygen with
the atmosphere at a surface temperature of 275 K. Mixing only
the top 10 km reduces this to 0.79–1.62%. How much oxygen becomes
available depends on the escaping mixture and subsequent chemistry.
In [transport tests](design/waterworld_oxygen_depth.md) on a world
of radius 2,714 km, vertical mixing alone dissolved 3.4% of a
prescribed million-year supply. A current connecting the surface
with the ice 551 km below dissolved 21.1% at one ocean mass per
million years. The circulation rate remains an input.
The [day length and circulation study](design/waterworld_rotation.md)
separates illumination from spin. At a fixed wind, the contrast
between stable and uniform water persisted from 12 hours to 29.5 days.
Heating deep water and exchanging it through the upper layers place
separate constraints on oxygen at the ice.

For [moons of gas and ice giants](design/waterworld_moons.md)
with the reference radius of 2,714 km, a seven-day period,
initial eccentricity of 0.01 and tidal response k₂/Q of 0.01,
initial tidal heating differs by less than 1% across the four hosts.
With free decay the power drops by half in 7.79 million years
around the Jupiter analogue and 1.12 million years around the
Neptune analogue. The ocean's share remains open.

In [three-dimensional ocean calculations](design/waterworld_tides.md)
over 896 days, the seven-day tide raised and lowered the upper
100 m almost as a whole. At 100 m depth the typical movement
relative to the column was about 1 cm. At fixed temperature
and background mixing in the absence of wind, the changing tide
made little difference to oxygen uptake.

In a [separate calculation of surface exchange](design/wave_exchange.md)
with the same oxygen pressure, keeping the top 5 m uniformly
mixed raised oxygen below 100 m from 0.427 to 0.550 g/m².
With 20 m mixed uniformly the inventory rose to 1.257 g/m².
The calculation prescribes those depths. How deeply waves
and currents actually stir the surface water remains open.

A [comparison of wave breaking across gravities](design/breaking_waves.md)
uses the earlier Near-side Sea spectra. Changing the speed at which
breakers begin to trap gas changes the estimated volume from 145 to
653 L/m² per day. How much oxygen dissolves depends on how long
bubbles remain submerged and how the surrounding water moves.

In the [wave and oxygen experiments](design/wave_mixing.md), a steady
5 m/s wind mixed a fresh tracer through a median depth of 4.5 m
per day in the water moon’s ocean. Wave stirring increased oxygen
uptake over 59 days, yet by day 896 the water below 100 m contained
32 g/m² with waves and 55 g/m² in the control. The difference
depended on how the density profile affected mixing by currents.

The [stage 10 escape review](design/steam_escape.md) and [wind calculation](design/steam_wind.md)
of 13 December 2026 compare the power needed to lift steam with the sunlight available to heat the wind.
The [molecular study](design/steam_molecules.md) tests how far steam remains collisional and how much
of the escaping water can absorb ultraviolet light. The [heating](design/steam_heating.md)
and [cooling](design/steam_cooling.md) calculations compare the energy left after water splits
with the infrared loss from the hot gas required for the faster flows.
The [hydrogen study](design/steam_hydrogen.md) tests direct water destruction, oxygen drag
and the sensitivity of ocean temperature to heat lost through escape.
The [reflection calculation](design/steam_reflection.md) compares clear steam under a blackbody
and the solar reference spectrum, including multiple scattering and reflection at the ocean.
The [spherical calculation](design/steam_shell.md) traces both sunlight and thermal
radiation through those layers and tests the effect of gravity on optical depths.
The [cloud comparison](design/steam_clouds.md) measures how the size, height and
overlap of liquid droplets and ice affect the heat balance of the same world.
The [cloud growth study](design/steam_growth.md) follows droplets and high ice
through daylight and darkness and estimates how falling precipitation affects
the radiation. The [water budget](design/steam_transport.md) connects the
vapour rising from the ocean with cloud formation and the descent, melting
and evaporation of precipitation. The [collection study](design/steam_capture.md)
compares the particle sizes and speeds in these columns with measurements
in air and estimates how much water rain and falling ice can collect.
Since 2026-11-18 the thin path of stages 3, 4, 6 and 7 builds CM1, writes a forced site box's case, checks
it against the registry and runs it in segments under the lab's own bookkeeping ([design/plan.md](design/plan.md)).
Since 3 December 2026 the same commands write and run an idealized case beside the thin path, dry air over a
two-dimensional ridge at any gravity ([design/terrain.md](design/terrain.md)). Since 10 December 2026 they write and
run a second idealized kind, a periodic box in radiative-convective equilibrium over a sea of fixed temperature
under a fixed Sun, with Morrison's or stock NSSL's microphysics and the ice switches of patches 14 and 15
(`worldlab/cm1_rce.py`), and `worldlab/cm1_rce_read.py` reads the selected interval, equilibrium and cold cloud.
The study runner (`tools/rce_chain.py`) runs each box in turn and checks the stopping rules in the study plan.

The commands, from the repository's root, with the lab's Python environment (`lab/local.toml`, `[roots] env`):

```sh
PYTHONPATH=lab:python <env>/bin/python -m worldlab plan open-moon-couplings              # boxes, keys, cost, checks
PYTHONPATH=lab:python <env>/bin/python -m worldlab build open-moon-couplings sea_imposed  # its CM1 build
PYTHONPATH=lab:python <env>/bin/python -m worldlab case open-moon-couplings sea_imposed   # its case
PYTHONPATH=lab:python <env>/bin/python -m worldlab run open-moon-couplings sea_imposed --segments 1   # a model day
PYTHONPATH=lab:python <env>/bin/python -m worldlab status open-moon-couplings sea_imposed
```

`plan ridge-similarity` lists the ridge study's seven cases in the same way, and its `build`, `case` and `run` take a
case's name as above. `run` resumes from the run's last recorded segment and takes `--override ID=justification` for a registry entry that
stops it; `stop` ends a run after the segment under way, and `read` gives a box's rain and ascent over solar days.

The gas tables of the reference radiation, on which every fitted longwave correction rests, are a standing product
of the toolkit since 6 December 2026 ([design/architecture.md](design/architecture.md), "Calibrations, envelopes and
loops"):

```sh
PYTHONPATH=lab:python <env>/bin/python -m worldlab tables                  # the key, the range, the cost of a build
PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build            # the routine nodes, filed in the store
PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build --nodes every [--adopt FOLDER]
```

The curved-air table that patch 07 reads is a product of the toolkit too, since 10 December 2026
([design/curved_air.md](design/curved_air.md)): the lab solves a scenario's upper air, computes its ledger and
files it in the store, and the case writer's caller takes its terms on a run's levels
(`worldlab.curved_air.ledger`):

```sh
PYTHONPATH=lab:python <env>/bin/python -m worldlab.curved_air show moon/open-moon --ts 301    # the plan and the key
PYTHONPATH=lab:python <env>/bin/python -m worldlab.curved_air build moon/open-moon --ts 301 --processes 6
```

A fit names the product it reads (`python -m climate.gcm.longwave_fit ... --tables STORE/products/gas-tables/KEY`)
and states its key; a column beyond the tables' range, 0.1 Pa to 3.2 × 10⁵ Pa, 100 to 375 K and water fractions up
to 0.5, is refused unless the fit is told to hold the bound's value, with a justification that its product keeps.

Following Terluna's comparison of CM1 boxes with the GCM, stage 3 forces CM1 through the whole column, holding the
air to the GCM's only above the GCM's convection, and the ExoPlaSim runs of stages 8 and 12 gain level sets and a
convection setting ([design/plan.md](design/plan.md), stage 3 and "The GCM's convection, boundary layer and
levels"). The repository's root README lists the findings beside the paper's passages they change ("Where current
understanding differs from the paper").

## Orbital arrays

The [array builder](design/array_builder.md) reads a complete case from [arrays/](arrays/).
With the lab environment active, run the following from the repository root to size the lunar
example and check the supplied energy terms. Omit `--build-only` to propagate the tiles.
The [fleet case](arrays/open_moon_fleet.json) takes its beam and the tiles' heat from the films
and orbits of the whole array.

```sh
OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python python -m worldlab.array lab/arrays/open_moon.json --build-only
```

To design tiles from their [parts](design/array_tiles.md) and check the whole stack they form, of one kind or
of several, run the design command on the [compute machine](#a-compute-machine). It lays the stack, flies its
rings through six years, lets a sample of its tiles steer themselves by light, and lists what holds, what
fails and what stays open. That takes seven to eight minutes on 24 threads. Without `--flights cpu` NumPy flies
the rings, which takes many times as long.

```sh
OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu --workers 6 --threads 4
```

Component-level hardware studies examining the tile sizing's assumed parts appear in
[design/tiles/README.md](design/tiles/README.md), starting with
[cryogenic switchable optical patches](design/tiles/cryogenic_patches.md).

## A compute machine

The heavy runs can go to a second machine that holds no version control. It keeps a copy of the lab's code at one
commit, which `lab/tools/send_checkout.sh <destination> [commit]` sends from the repository: the commit's tracked
files, made equal to the commit at each sending, with `checkout.json` beside them naming it. The rest is the
machine's own, and a sending leaves it as it is: the pinned archives in `upstream/` (`models/pins.sha256`), the
tools' inputs, the Python environment built from [requirements.txt](requirements.txt), in which ExoPlaSim's first
`Model` call writes the compile files for that machine's compilers, its store, and its `lab/local.toml`, whose roots
name those folders and whose budget states its threads, disk and load. Its `terluna` and `terluna-drive` roots name
read-only copies of the Terluna files that the tests and runs read.

A build's key holds its toolchain, so each machine compiles its own builds, a case's key follows its build's, and
the runs of one comparison share one machine. A finished run's record and reduced readings come back to the
repository's machine, and its raw output stays where it ran.

The builds and checks of a branch under work run there too, which leaves the repository's machine Git, the editing
and the records. `lab/tools/check_there.sh <destination> [commit] [name]` sends a commit to a code folder of its
own, `branches/<name>/` beside the main copy, hard-links the machine's own files into it from the main copy, runs
`make check` there with the machine's Python environment and a temporary folder on its drive (`tmp/check-<name>`),
and returns the checks' status with the end of their log. When the checks pass, the script clears that temporary
folder automatically, or logs an explicit warning to `check.log` and still exits 0 if removal fails; after a
failure, it leaves the folder in place for inspection. One code folder serves a branch across its commits, and
several branches keep several folders, each at the commit last sent; their checks run one at a time, since they
share the store.

**State (2026-11-30):** the first such machine, a Ryzen AI Max+ 395 with gfortran 15.2.0 and Open MPI 5.0.10, holds
the lab at `c514b4c`. `make check` passes there, 19 patch checks and 1,090 tests in under seven minutes, with four
skipped, two for want of mpmath and PyRADS as on the laptop and two that then passed once CM1 was built there
(111 s). The same suite passes on the laptop under gfortran 13.3.0. The second compiler found two identity tests
that held to the vectoriser's choice of `exp` and to the sign of a zero, and both now state what they hold
(`models/exoplasim/README.md`, patch 14; `models/cm1/README.md`, patch 04's limits).

A profiling round of the same day timed single runs there, each alone on the machine
([validation/compute_machine_profile.json](validation/compute_machine_profile.json)). One lunar day of the GCM,
1,430 steps from Terluna's restart of the turned design run, took 26.7 s on 2 processes, 14.8 s on 4, 8.6 s on 8 and
6.2 s on 16, where the laptop took 51.9 s on 2, so that a model year of 12 lunar days passes in 3.0 minutes on 4
processes and in 1.2 on 16. The first model day of the coupling study's sea box took 45.8 s on 4 threads, 29.9 s on
8 and 40.6 s on 16, against the 122 s of the laptop's estimate on 4, and a box of 118 model days then takes about
1.5 hours on 4 threads and 1.0 on 8. From these timings a box alone runs on 8 threads, boxes side by side on 4 each,
and a single GCM run on 16 processes. Four GCM runs of 4 processes each, side by side, then took 199–222 s a model
year against 177 s for one alone (the twin runs for A14 and A15,
[validation/twin_runs_a14_a15.json](validation/twin_runs_a14_a15.json)). Four CM1 boxes side by side on 4 threads
each took 65 to 71 s for their first model day, against the 45.8 s of a box alone, and 2.6 to 2.8 hours for their
118 days beside other sessions' GCM runs, and a fifth on 8 threads took 1.4 hours (the coupling test,
[validation/coupling_boxes.json](validation/coupling_boxes.json)). Through those runs the processor stood at 95 to
96 °C, from the second minute to the last, with the SSD below 40 °C. The raining box on a 2 km grid, 96 × 96
columns at a third of the step, later took 545 s for its first model day on 16 threads and 510 to 894 s a day over
its first 15 (the fine-grid test, [validation/fine_grid_box.json](validation/fine_grid_box.json)).

Two findings on repetition came with the timings. The GCM repeats bit for bit at one process count and parts between
counts: its surface temperature agrees for about nine Earth days and then differs by 4–6 K at single points, while
the lunar day's global means stay within 0.02 K and 1.6% of rain, so the runs of one comparison share one process
count as they share one machine. CM1 wrote the same bytes on 4 threads, on 8 and on 16 with each thread bound to a
core, whereas two runs on 16 unbound threads parted from those and from each other within the first six model hours,
and a second run on 8 threads kept the state and differed in one clear-sky diagnostic of the radiation
(`notes/defect_log.md`, A6). The cause was found the same day in CM1's longwave driver, whose threaded loop shares
three variables that each column sets for itself, and patch 13 of the lab's CM1 series removes it: with the patch
the box's first day wrote the same bytes on 4, 8 and 16 unbound threads (`models/cm1/README.md`, patch 13).

**The graphics processor.** [Array flights](design/array_tiles.md#compiled-flights) can run on the machine's Radeon
8060S. ROCm 10.2 came with AMD's Fortran compiler, amdflang, and without the compiler's library for the graphics
processor, `libompdevice.a`. AMD's package holds it. Unpacked beside the lab's other tools, it leaves the system as it
was, and `gpu-library` in `lab/local.toml` names the folder of the `.a` files:

```sh
apt-get download amdrocm-llvm-dev10.2
mkdir -p rocm-dev-10.2 && dpkg-deb --fsys-tarfile amdrocm-llvm-dev10.2_*.deb |
    tar -x -C rocm-dev-10.2 --wildcards '*/lib/llvm/lib/amdgcn-amd-amdhsa/*'
```

The main copy's `local.toml` needs that line as well, since `check_there.sh` copies the file into each new code folder.
Where the line is missing, the tests on the graphics processor skip.

Anything else that draws or computes on the device shares its speed. A launch lasts a fraction of a second, so other
work gets its turn.

## Reading order

Primary climate reports use kelvin (K) for temperatures, ranges and differences.
The atmosphere records absolute temperature in kelvin. The ocean model and the earlier
[sea](validation/open_moon_seas.json), [deep water](validation/open_moon_deep_water.json)
and [paired trial](validation/open_moon_deep_trial.json) records use Celsius for absolute
ocean temperatures. Add 273.15 to those values when reporting them in kelvin. Temperature
differences and ranges keep their numerical values. The [20-year control record](validation/open_moon_control_window.json)
uses kelvin for air and water.

| Document | Holds |
|---|---|
| [design/inventory.md](design/inventory.md) | The ExoPlaSim and CM1 machinery as it stands: runners, builds, cases, calibration and reference tools, analyses, records, and the Moon's values within them |
| [design/regeneration.md](design/regeneration.md) | What each parameter's change requires producing again, by which command and at what cost; the loops; the steps Terluna performs by hand |
| [design/architecture.md](design/architecture.md) | The lab: principles, concepts, components, the stage graph, adapters, calibration envelopes, the registry of Earth assumptions, storage, jobs, decisions |
| [design/world_spec.md](design/world_spec.md) | The draft specification schema, with the Open Moon worked through value by value |
| [design/plan.md](design/plan.md) | The stages that build the lab, each with its acceptance check and its state |
| [design/methane_water_vapour.md](design/methane_water_vapour.md) | First Open Moon results and proposed tests of methane forcing, water vapour feedback and errors from fixed absorption tables across gravities and pressures. |
| [design/open_moon_trace_gases.md](design/open_moon_trace_gases.md) | [Gas heating in 320 profiles](validation/open_moon_trace_gases.json) from Terluna’s warmer climate. With clouds reconstructed, the original absorption table overestimated heat retention by 2.84 W/m² on average. |
| [design/open_moon_deep_trial.md](design/open_moon_deep_trial.md) | [Five years with local gas absorption](validation/open_moon_deep_trial.json) from two deep ocean temperatures. Warming the water below 243 m by 1 K on average reduced heat uptake there while the upper layers gained more heat. |
| [design/open_moon_control_window.md](design/open_moon_control_window.md) | [Twenty years with the original ocean](validation/open_moon_control_window.json) and local gas absorption. The surface averaged 295.73 K. Water below 243 m warmed by 0.87 K as the seas continued to store heat. |
| [design/open_moon_vapour.md](design/open_moon_vapour.md) | [Infrared fluxes](validation/open_moon_vapour.json) for 64 nighttime profiles at fixed temperatures. With reconstructed clouds, a 15% rise in vapour cut emission to space by 1.50 W/m² in the cooler sample and 2.78 W/m² in the warmer sample. |
| [design/steam_boundary.md](design/steam_boundary.md) | Radiation from steam over a low-gravity ocean on 13 December 2026. The effect of atmospheric expansion, the pressure at the top of the column and the comparison of two water line lists on PyRADS profiles. |
| [design/steam_density.md](design/steam_density.md) | Steam density and atmospheric thickness on 13 December 2026. The four comparisons with published curves, the ocean temperature at fixed sunlight and the effect of the wind on hotter worlds. |
| [design/steam_escape.md](design/steam_escape.md) | Heating a steam wind on 13 December 2026. The energy required to lift water, the variation in solar heating and the proposed tests of molecular escape. |
| [design/steam_wind.md](design/steam_wind.md) | Joining a wind to the saturated atmosphere on 13 December 2026. The temperatures and heating needed to sustain two estimates of water loss above three oceans. |
| [design/steam_molecules.md](design/steam_molecules.md) | Molecular survival in a steam wind on 13 December 2026. Collisions, thermal dissociation, ultraviolet absorption and the energy available to the escaping gas. |
| [design/steam_heating.md](design/steam_heating.md) | Ultraviolet energy after dissociation, ionisation and depletion of water in the prescribed flows. |
| [design/steam_cooling.md](design/steam_cooling.md) | Infrared loss from hot molecular water and the stellar and thermal power it can absorb. |
| [design/steam_hydrogen.md](design/steam_hydrogen.md) | Hydrogen supply and oxygen drag at a specified loss rate, and how removing escape cooling changes the ocean energy balance. |
| [design/steam_reflection.md](design/steam_reflection.md) | Cloud-free reflection by steam and the ocean, and its effect on the stellar flux needed for thermal balance. |
| [design/steam_shell.md](design/steam_shell.md) | Radiation through spherical steam layers, including grazing rays and the effect of gravity on the mass above each level. |
| [design/steam_clouds.md](design/steam_clouds.md) | Prescribed liquid and ice clouds, the temperatures at fixed coverage and radiative cooling within the clouds. |
| [design/steam_growth.md](design/steam_growth.md) | Ice replenishment, droplet growth and settling through a day in steam, with a separate steady estimate for falling rain and ice. |
| [design/steam_transport.md](design/steam_transport.md) | Water and heat exchange between the ocean, steam, clouds and precipitation at 310 K. |
| [design/steam_capture.md](design/steam_capture.md) | Collection of cloud particles by precipitation, including contact, merger and the possible return of fragments. |
| [design/steam_freezing.md](design/steam_freezing.md) | Ultraviolet heating, molecular collisions and water destruction along prescribed winds near freezing. |
| [design/wave_mixing.md](design/wave_mixing.md) | How long waves stir surface water, how much oxygen dissolves in rising bubbles and how mixing changes its distribution. |
| [design/breaking_waves.md](design/breaking_waves.md) | How breaking crests trap air, how bursting bubbles produce spray and how much work could mix the water moon's surface layer. |
| [design/wave_energy.md](design/wave_energy.md) | Energy and momentum budgets for waves, spray, entrained gas and turbulent mixing from low to high gravity. |
| [design/wave_exchange.md](design/wave_exchange.md) | Wave energy, spray, rain and turbulent mixing on the Open Moon and oxygen uptake on a water moon. |
| [design/waterworld_tides.md](design/waterworld_tides.md) | Tidal currents through 551 km of ocean, dissipation by depth and oxygen exchange over 128 orbits. |
| [design/waterworld_moons.md](design/waterworld_moons.md) | Tidal heating, stellar forcing, companion orbits and illumination for water moons of gas and ice giants. |
| [design/waterworld_rotation.md](design/waterworld_rotation.md) | Day length, response to wind under rotation, heat through ice and the flow required to renew deep water. |
| [design/waterworld_oxygen_depth.md](design/waterworld_oxygen_depth.md) | Dissolved oxygen at depth across 15 sizes, surface heating and wind tests, and heat required for imposed circulation. |
| [design/waterworld_ventilation.md](design/waterworld_ventilation.md) | Oxygen uptake, heat exchange and transport to depth. Checks on the existing ocean diagnostics and proposed comparison. |
| [design/steam_oxygen.md](design/steam_oxygen.md) | Free oxygen in the atmosphere and liquid ocean across fifteen sizes and five mixing depths at 275 K. |
| [design/waterworld_nitrogen.md](design/waterworld_nitrogen.md) | Proposed pressure range, composition checks and limits of the radiation tables for nitrogen over an ocean. |
| [design/steam_size.md](design/steam_size.md) | Radius at which rapid water loss requires more heat than the atmosphere supplies in a prescribed wind. |
| [design/steam_mixed_escape.md](design/steam_mixed_escape.md) | Joint mass and heat budgets for steam, hydroxyl, hydrogen and oxygen above a 275 K ocean. |
| [design/steam_cold_hydrogen.md](design/steam_cold_hydrogen.md) | Hydrogen production in cold steam and conditional oxygen loss above a 275 K ocean. |
| [design/steam_heat_balance.md](design/steam_heat_balance.md) | Infrared heating, cooling and inward energy transport at the billion-year loss rate over a 275 K ocean. |
| [design/waterworld_limits.md](design/waterworld_limits.md) | Minimum mass, orbital range, cooling by escape and the prospects for a liquid ocean after thaw. |
| [design/waterworlds.md](design/waterworlds.md) | The flagship study: low-gravity waterworlds after Arnscheidt, Wordsworth and Ding (2019), in steam, in Gaean air and with protection where needed |
| [design/terluna_fixes.md](design/terluna_fixes.md) | Terluna's fixes of October and November weighed for the lab: each one's general form, the worlds where it holds and where it is untested, one component or several, and its cost |
| [design/gap_series.md](design/gap_series.md) | The proposed comparison of ExoPlaSim and CM1 on Earth, the Moon and its all-ocean twin. The lab took responsibility for investigating their disagreement on 9 November 2026. Sections 41–50 cover clouds, transport and the coupled seas at full light. Section 51 distinguishes the completed ocean comparisons from the proposed atmospheric test on Earth. Sections 52 and 53 compare the earlier storms with a new simulation driven by the full-light climate. |
| [design/array.md](design/array.md) | The four steps of the orbital shield programme and the [original flexible benchmark](validation/flexible_benchmark.json) |
| [design/array_builder.md](design/array_builder.md) | Build an array from a scenario, compare film loading and steering, check energy limits and sample a short flight. The [example results](validation/array_general.json) cover two environments, and the [fleet record](validation/array_fleet.json) compares the heat of the Open Moon's whole array with Terluna's. |
| [design/array_tiles.md](design/array_tiles.md) | Define a tile by its parts, size it, and check a whole array's mass, clearance, attitude and steering together. The [design record](validation/array_design.json) holds the Open Moon's design and the comparisons behind the method. |
| [design/terrain.md](design/terrain.md) | The terrain study, proposed on 3 December 2026: how air that meets a ridge, a scarp or a rise in the land moves under low gravity; the similarity argument and what breaks it; a first reading of N h / U for lunar relief of 1 to 8 km from the forcing GCM run's winds and stability ([validation/terrain_regimes.json](validation/terrain_regimes.json)), and an hourly reading from one repeated year of the lab's own lunar run, whose 71-hour means hid an eighth to a fifth of the median wind ([validation/terrain_regimes_hourly.json](validation/terrain_regimes_hourly.json)); the study in three stages, a dry ridge beside its scaled Earth twin, the same ridge with moisture, and real lunar relief, each with its marks; the first stage's software; and its sizing, 29 minutes a case on one thread ([validation/terrain_ridge_sizing.json](validation/terrain_ridge_sizing.json)) |
| [design/target_stage.md](design/target_stage.md) | The target stage, as accepted on 6 December 2026 and still unbuilt: a lock found within one run whose knob the stage corrects after each model year from that year's energy balance, with the store's yearly series and restart states as its history, bounds on the knob, a calibration fitted on a world held at the target, and its cost stated before the start; [design/architecture.md](design/architecture.md) keeps the accepted secant search until then |
| [design/real_world_checks.md](design/real_world_checks.md) | Real-world checks beyond Earth, a reading study of 6 December 2026 with its decisions open: Titan and Mars weighed as checks against measured climate, by component, by the data and their terms of access, and by candidate checks with their cost; neither tests the ensemble's climate as the Earth control does, Titan's measured winds could test the GCM's dry dynamics and damping at 17 to 29 hours a run, and Mars stays the illustration its seed was written for |
| [design/settled_climate.md](design/settled_climate.md) | The two full-light continuations and their [numerical record](validation/settled_climate.json), where the design run averaged 288.59 K over years 31–160 while missing the settling criterion, followed by circulation and energy budgets, tropical cloud radiative effects, and ground-cover reflectance maps |
| [design/open_moon_budgets.md](design/open_moon_budgets.md) | Polar transport in years 71 and 118, radiation on individual cloud columns, the energy of particle settling in lunar NSSL, and 40-year land experiments, with checks on water, heat, and changing maps in [validation/open_moon_budgets.json](validation/open_moon_budgets.json) |
| [design/open_moon_trials.md](design/open_moon_trials.md) | The 60-day CM1 energy budget with condensate retained, cloud phase and size comparisons, and four ten-year continuations with fixed ground cover, with land spectra, particle replays, and equilibrium tests in [validation/open_moon_trials.json](validation/open_moon_trials.json) |
| [design/open_moon_transport.md](design/open_moon_transport.md) | Joint transport and mixing of particle mass and number in CM1 and separate optical predictions for cloud ice and snow on fresh columns, with equilibrium checks and paired radiation errors in [validation/open_moon_transport.json](validation/open_moon_transport.json) |
| [design/open_moon_columns.md](design/open_moon_columns.md) | Full-light climate with an adjusting 50 m sea, [cloud water prediction](worldlab/cloud_water.py), [study input](validation/open_moon_cloud_column.dat), and [numerical record](validation/open_moon_columns.json), averaging 284.06 K over years 31–160 with revised phase and size and 285.86 K with the new water estimate as well |
| [design/ocean_models.md](design/ocean_models.md) | Choosing between prescribed sea temperatures, a slab, isolated columns and basin circulation. Worked comparisons distinguish surface exchange, horizontal heat transport and heat storage at depth. |
| [design/open_moon_seas.md](design/open_moon_seas.md) | Paired two-year full-light runs coupling ExoPlaSim to MITgcm on the Open Moon basin geometry with seawater (practical salinity 35) in South Pole–Aitken and fresh water elsewhere, tracking deep heat uptake below 243 m beside isolated columns, slab-depth and freezing-threshold controls, the thin-ice heat fix, and year-2 cloud and crust perturbations ([validation/open_moon_seas.json](validation/open_moon_seas.json)) |
| [design/open_moon_deep_water.md](design/open_moon_deep_water.md) | How a warmer deep start in the Near-side Sea changes the surface heat budget, mixing, daily temperatures and rain in the first two years with currents and in isolated columns ([numerical record](validation/open_moon_deep_water.json)) |
| [design/open_moon_cloud_seas.md](design/open_moon_cloud_seas.md) | [Paired full-light results in kelvin](validation/open_moon_cloud_seas.json) for both cloud water estimates at the same initial temperatures. In year 62, the ascent estimate warmed each ocean mode by 1.03 K, leaving 2.24 K of global cooling with currents while changing upper-ocean heat loss and snow cover. |
| [design/open_moon_freshwater_ice.md](design/open_moon_freshwater_ice.md) | [Growth and melt at full light](validation/open_moon_freshwater_ice.json) in the twenty-year freshwater control and the first two years with southern seawater. The [annual series](validation/open_moon_freshwater_ice.svg) compares local growth with ice volume across the basins. |
| [design/open_moon_regional_warmth.md](design/open_moon_regional_warmth.md) | [Regional temperatures and low-latitude heat export](validation/open_moon_regional_warmth.json) across eight full-light runs, with a [map and three coastal histories](validation/open_moon_regional_warmth.svg) from the twenty-year freshwater control. |
| [design/open_moon_agreement.md](design/open_moon_agreement.md) | Rain timing, amounts and upper-air temperatures after revising the clouds. The [five-year means](validation/open_moon_agreement.svg) compare the full-light simulations with the historical Near-side Sea storm pattern. The [numerical record](validation/open_moon_agreement.json) includes comparisons near 300 K. |
| [design/open_moon_ice_residence.md](design/open_moon_ice_residence.md) | Vapour conservation and high ice over the Near-side Sea on 13 December 2026. Two ways to limit negative vapour, the time to replace suspended ice and the effect of growth, transport and cover on radiation at fixed weather. |
| [design/open_moon_high_ice.md](design/open_moon_high_ice.md) | High ice over the Near-side Sea on 13 December 2026. The effect of ice above 59 km on sunlight and infrared escape, the afternoon supply of vapour and a numerical water source on unequal layers, calculated from saved columns. |
| [design/open_moon_matched.md](design/open_moon_matched.md) | [Rain and radiation over the Near-side Sea](validation/open_moon_matched.svg) with CM1 driven by the full-light global climate. The [numerical record](validation/open_moon_matched.json) includes the high ice layers, surface heat exchange and the trial limit on negative gas absorption. |
| [design/falling_water.md](design/falling_water.md) | [Rain and snow by layer](validation/falling_water.svg) in the global model, including snow above a dry surface. The [numerical record](validation/falling_water.json) compares losses during descent against the same storm. |
| [design/land_albedo.md](design/land_albedo.md) | A map of the land's albedo for the Open Moon, a reading study of 6 December 2026 with decisions in section 8 and a comparison on the later climate in section 9: what the true-colour ground of Terluna's globe holds and lacks for the GCM, the two band fields PlaSim's shortwave reads under a star file, class albedos from a published table, the effect of the land's mean on the absorbed sunlight and the surface from the lab's held state (0.16 to 0.24 K for each 0.01, with the sign open), and a bracket of three runs, a smallest map and a fuller one with their cost |
| [design/curved_air.md](design/curved_air.md) | The curved-air table as a product of the lab, a design note of 10 December 2026: how a study gets its table at case set-up, what the lab's description of a world supplies to it, what stays written into the reference tools, and what a world other than the Open Moon would need, with costs |
| [design/cold_cloud.md](design/cold_cloud.md) | The cold cloud's factors, a reading study of 6 December 2026 with its decisions open: what `ZICEWF` and `ZICERF` multiply and under which conditions, how Terluna made the six numbers from slabs of rising air at the Moon's gravity and at Earth's, why the design configuration cooled under them at the shield's full light, what in their form is tied to three layers and one mean column, and what a bracket by namelist, a remake and a changed form each take |
| [design/cold_cloud_step1.md](design/cold_cloud_step1.md) | Cold-cloud Step 1 zero-compute audit of 10 December 2026 ([validation/cold_cloud_step1_audit.json](validation/cold_cloud_step1_audit.json)): RCEMIP CM1 300 K Earth cirrus radiative profiles (with the `cvm/cp` archive heating-rate correction), 43-model anvil rankings and satellite benchmarks; Morrison, stock NSSL (`ptype=26/27`), WRF-ELEC and RRTMG microphysics audit with nonspherical gravity fall-speed exponents; PlaSim `mkclouds` and `mklsp` cold-cloud cover audit across yearly states and 122,880 own-step columns showing how the `σ 0.119` cover collapse reverses Terluna's factors from warming to cooling; and costed Step 2 specifications for CM1 patches 14 and 15 |
| [design/cold_cloud_step3.md](design/cold_cloud_step3.md) | Cold-cloud Step 3, specified on 10 December 2026 before any of its runs ([validation/cold_cloud_rce_rules.json](validation/cold_cloud_rce_rules.json); the study `cold-cloud-rce`): the Open Moon's air in radiative-convective equilibrium over a sea at 300 K under the Moon's gravity and under CM1's Earth gravity, with Morrison's microphysics and stock NSSL's and three lunar sensitivities; the equilibrium criterion, the Earth side's check against CM1's intercomparison run, the readings, the verdict's rule and the predictions; 7.5 hours on 8 threads and 8.4 GB by the timing tests of [validation/cold_cloud_rce_timing.json](validation/cold_cloud_rce_timing.json). Read on 11 December 2026 (section 12; [validation/cold_cloud_rce.json](validation/cold_cloud_rce.json)): the seven runs and the Earth-air control took 17.7 hours and 11.9 GB; the lunar cold layers hold 13.0 and 25.1 times the twin's ice path, nearly all of it snow; the cloud's net effect at the top fell by 3.0 ± 1.0 W/m² under Morrison and 6.8 ± 3.0 W/m² under NSSL, undecided by the rule, 0.06 W/m² short of cooling; section 13 links the Step 4 calculations on stored columns |
| [design/gcm_finer_grid.md](design/gcm_finer_grid.md) | A finer-grid test of the Open Moon's damping, sized on 10 December 2026 as a proposal with no machine time and run on 10 and 11 December ([validation/finer_grid_rules.json](validation/finer_grid_rules.json), [validation/finer_grid.json](validation/finer_grid.json); [design/gap_series.md](design/gap_series.md), section 40): what a T42 run needs that the T21 runs had ready, its measured cost (31.8, 21.6 and 16.1 minutes a model year on 4, 8 and 16 processes, 1.79 GB a model year, 12.9 hours and 90 GB for the whole chain), four options with their hours and disk, a sketch of the rules, the risks with how each showed, and a recommendation |
| [design/oscillation.md](design/oscillation.md) | The ten-year swing of the run `design_corrected`, read on 10 December 2026 from stored output and code with no model run ([validation/oscillation_hunt.json](validation/oscillation_hunt.json), its plan in [validation/oscillation_hunt_rules.json](validation/oscillation_hunt_rules.json)): a beat of two polar winds of zonal wavenumber 1, one following the Sun and one free in the frame of the dynamics' rotation count, whose period of 9.4 model years comes from PlaSim's dynamics step (A14) beside the synodic clock and whose decay comes from the top friction; the sea, the soil and the zonal-mean momentum excluded as its memory; what stays open, and five experiments described and waiting |
| [worlds/](worlds/) | Seed worlds and scenarios: the Moon with the Open Moon at 1.2 and 1.0 atm, Earth as the control, and Mars with an illustrative 1 bar of Earth-like air; the 1.0 atm scenario and Mars wait as later additions |
| [configs/](configs/) | Each model's shared defaults, stated for any world: ExoPlaSim's, and CM1's with its variants and its lengths, times and rates given at a reference state |
| [studies/](studies/) | The Open Moon study: the design case's two GCM runs and three CM1 cases forced from the first, each extending its model's defaults, the subjects of plan stages 2 and 3; and a third GCM run, `design_corrected`, which states the Open Moon's damping and boundary layer as decided on 30 November 2026 and, since 10 December 2026, the dynamics on the physics' step. The coupling test's study: five sea boxes over the Near-side Sea that test the couplings of a CM1 box to the GCM, run on 30 November 2026 ([validation/coupling_boxes.json](validation/coupling_boxes.json); [design/gap_series.md](design/gap_series.md), section 5). The fine-grid test's study: the coupling study extended by its raining box on a 2 km grid over the same 192 km square, with a third of the time step, run through its first lunar daytime on 2 December 2026 ([validation/fine_grid_box.json](validation/fine_grid_box.json); [design/gap_series.md](design/gap_series.md), section 13) The ridge study, `ridge-similarity`: three dry two-dimensional ridges under the Moon's gravity at N h / U = 0.5, 1 and 2, each beside its twin under 9.81 m/s² with every length and time scaled by the ratio of the gravities, with a control for the pairs whose waves break, written on 3 December 2026 and run at the author's word ([design/terrain.md](design/terrain.md), section 4). The cold-cloud study, `cold-cloud-rce`: four boxes in radiative-convective equilibrium, the Open Moon's air under the Moon's gravity and under 9.81 m/s² with Morrison's microphysics and with stock NSSL's, and three lunar sensitivities, written on 10 December 2026 and run at the author's word ([design/cold_cloud_step3.md](design/cold_cloud_step3.md)), with its Earth-air control, `cold-cloud-rce-control`: the Earth side's box under Earth's air at 1,014.8 hPa, queued behind the study's chain ([validation/cold_cloud_rce_control_rules.json](validation/cold_cloud_rce_control_rules.json)) |
| [requirements.txt](requirements.txt) | The lab's Python environment, which holds ExoPlaSim and netCDF4, and how to build it; [local.example.toml](local.example.toml) names its folder and the other roots on a machine |
| [data/manifest.toml](data/manifest.toml) | The data the lab's stages read, each file with its source, size, hash, licence and credit; the lab's copies sit in the store |
| [registry/](registry/) | A seed of the registry of Earth assumptions: thirty-five entries, twenty under the defect log's ids, twelve named by model and three on the class of air the models are adapted for, nitrogen–oxygen air with water as its condensable, with the thresholds awaiting the author's decision marked "proposed"; `worldlab.registry` evaluates a CM1 case's entries before it is written and before each run |

## What the lab is built from

| In this repository | Becomes |
|---|---|
| The `models/` patch series, pins and `check_patches.sh` | The single source of the builds' patches |
| The `python/` reference and calibration tools | The producers of reference columns, the curved-air ledger and the fits |
| `notes/defect_log.md` | The registry of Earth assumptions |
| `notes/verification_record.md` | The checks each stage runs and the evidence state each records |
| The notes' improvements in order of value | The order of model work once the lab can run it |
| `paper/tools/regime_calc.py`, `paper/data/worlds.json`, the paper's table of reach | The derived quantities and the reach report, with the paper's numbers as their first test |

The lab is self-contained: what it uses for its own work lives in this repository and the lab's store, the
Terluna data it needs among them, copied with their provenance. Terluna's run scripts, case definitions and
records stay where they are, and the lab's comparison tests read them there (design/architecture.md,
Principles).
