# The orbital shield array: Terluna's work, a handoff checked, and the lab's line of work

**19 December 2026.** The [step 2 builder and analyser](array_builder.md) accepts multiple
environments and checks supplied fluxes against scenario limits. The [numerical checks](../validation/array_general.json)
cover the lunar benchmark and two illustrative flights. Since 21 December a case that describes its whole
fleet [derives its beam and glow](array_builder.md#the-fleets-beam-and-glow) from the films and orbits. Deriving
the returned light and infrared, handing the fluxes to climate runs and searching across designs remain
steps 3 and 4.

**22 December 2026.** The Open Moon array [closes in the lab's design check](array_tiles.md#the-open-moon-design) with
four kinds of tile, 11 and 13 km wide near the middle of the stack and 20 km beyond. It comes to 139 Gt in 11.8 million
tiles, where the best design with [tiles of one size](array_tiles.md#one-size-or-several) that closes takes 169 Gt. All
rings are held at one shape, which light sets by the weight of the tiles. Small window tiles are light, so every orbit
can be longer and every tile lighter, while large annulus tiles keep the stack shallow. The check lets tiles steer
themselves through six years by their patches, their roll and their shingle, which holds flawed tiles within about 35 m
of their paths, and every gap between rings gets the room that its own two rings were seen to ask for. It also sizes the
tubes of the frames against crumpling, which a first design of the same day with 14 km tiles would have failed. The
checks leave several things open, among them assumed materials, the sheet's own bending and how a tile knows its place
([list](array_tiles.md#what-stays-open)), addressed component by component in
[tile science and hardware design](tiles/README.md).

**21 December 2026.** A [tile is now defined by its parts](array_tiles.md), and a design command sizes it, flies a year
of its rings and orders them into a stack. The rings' [flights are compiled](array_tiles.md#compiled-flights) for the
processor and for the machine's graphics processor, which carries tens of thousands of rings at once and so opens step
4's search to whole stacks. The limits in section 3 below describe Terluna's design as it stood in November.

The original review of 29 November 2026 used the records available that day. World-crafting is to hold the orbital shield array system
(the decision of that day, `PLAN.md` on main), and this study reviews a handoff that proposes an NPU-assisted search
of the array's designs beside Terluna's work on the array. The handoff, written by Codex for Terluna's development
agent, is kept on the lab's research drive (`agents/array_review/npu_assisted_array_analysis_handoff.md`, sha256
`2552eff1…7a1b2e`). Terluna is read at `0800daaf`, its main head that day and the commit the handoff cites. Section 5
follows the day's decisions and the [energy limits added on 19 December 2026](#energy-limits-for-the-array).

Tags: [read] a named source; [calc] arithmetic here; [lit] a vendor's page, fetched on 29 November 2026; [int]
interpretation; [prop] proposal; [run] the lab's tests and benchmark runs of step 1, made later that day.

**Answers.**

- The handoff's facts hold: each claim checked against Terluna's repository matches it, and each vendor claim
  checked matches the vendor's page as fetched that day [read; lit].
- Its search method serves the lab. The NPU's gain is unmeasured, and the handoff itself leaves it to measurement on
  the device. Terluna's recorded timings put a small ranking model's inference at a vanishing share of a campaign
  [calc], an estimate from another machine's archived timings. The NPU's usefulness stays an open question (the
  author's reservation of 29 November 2026), so the plan measures it on the device.
- At the start of the review the lab used the shield’s spectral tables. The core and builder followed in steps 1 and 2.
- The lab takes the array as a line of work in four steps: the core's port, its generalisation to any world, its
  coupling to the climate, and the search [prop; decided 29 November 2026].

## 1. The handoff, checked

**Against Terluna's repository** [read: the files named, at `0800daaf`; bare names lie in
`research/studies/solar_shield_array/`].

| The handoff's claim | Checked in | Result |
|---|---|---|
| 2,700 mechanical designs and 16,200 spacing configurations; 2,404 pass the member and 150 m clearance screens; none within the 13.765 g/m² allowance of a complete tile | `flexible_coupling.md` | Holds. Of the 2,700, 2,650 converge, 30 diverge and 20 reach the iteration limit; the lightest passing film-plus-support subtotal is 21.472–23.590 g/m² |
| The 6- to 80-mode truncations fail the displacement criterion against the complete basis | `flexible_coupling.md` | Holds for 6, 12, 20, 40 and 80 modes against the complete 170-mode basis on the 12-division mesh; counts of 81–169 are untested |
| Convergence over the 60 s case leaves slopes and normals unresolved | `flexible_coupling.md` | Holds: the largest sampled slope grows 25.35% between the complete 12- and 16-division meshes |
| Supports lumped at their ends carry about 24% more inertia than the distributed reference | `flexible_coupling.md` | Holds: 24.83%, 24.19% and 23.97% on the three meshes |
| The 361-tile example at 36.186 TJ, its return unresolved | `README.md`; `natural_return.md` by its figures | Holds: the slower-turn baseline of the service-led natural-return search, whose coupled replay reaches the 100 m limit at hour 13.799825 |
| Timings of about 310 s and 125 s | `flexible_coupling.md` | Holds: 310.34 s on one thread for 18,900 records; 125.25 s for ten structural products and 24 fixed cases, with a climate model on four other cores. The 125.25 s and the note's table of integration costs belong to the record of 14 October; the record in the tree, regenerated on 17 October with every case's numbers unchanged, took 80.73 s (`notes/defect_log.md`, section d) |
| `scenario.json` keeps a sunlight multiplier of 0.95 | `scenario.json` | Holds (`climate_sunlight_scale`), beside `protected_radii` 4 |
| The entry points of `geometry_screen.py`, `flexible_benchmark.py`, `protection/dynamics/flexible_fleet.py`, `flexible_optics.py`, `ephemeris.py` and `model.py` | The files | Each function and class exists as named |
| The seven test files of the focused suite; `make check` and `make check-plan` | The tree and the `Makefile` | Each exists |
| The product `terluna.engineering.array-flexible/1` at the engineering-to-dynamics boundary | `flexible_coupling.md` | Holds |

**Against the vendor's pages** [lit: fetched 29 November 2026, each answer with the page's own sentence].

| The handoff's claim | Page | Result |
|---|---|---|
| Ryzen AI Software 1.9.0; Ubuntu 24.04 LTS, kernel 6.10 or later, Python 3.12, 64 GB recommended | ryzenai.docs.amd.com/en/latest/linux.html | Holds |
| The runtime places supported subgraphs on the NPU and leaves the rest on the CPU | ryzenai.docs.amd.com/en/latest/modelrun.html | Holds; a report of the placement comes through `XLNX_ONNX_EP_REPORT_FILE` |
| Quark 0.13, installable on a machine without a GPU | quark.docs.amd.com/latest/install.html | Holds |
| IRON/MLIR-AIE 1.4.5, whose `npu2` target includes Strix Halo | xilinx.github.io/mlir-aie/1.4.5/Devices/ | Holds: Strix, Strix Halo and Krackan Point, 8 columns and 6 rows |

Two facts on those pages bear on the plan and go unsaid in the handoff [lit]. The NPU's formats under Linux are
8- and 16-bit: INT8 in three quantization configurations (XINT8, A8W8, A16W8) and BF16, for CNN, encoder and LLM
flows, with no 32- or 64-bit floating format. And AMD's Linux page names support "beginning with Strix Point", with
Strix Halo unnamed, so the machine's own NPU is confirmed at set-up. The operators' table still carries the label of
release 1.8.0 under the 1.9.0 header.

## 2. The handoff's plan, weighed

**What it proposes** [read: the handoff]. A search loop with deterministic seeds and resumable records: a bounded
batch of candidates from a declared space; the existing cheap physical checks and sizing; a learned model's ranking;
reference evaluations shared among promising candidates, uncertain ones and a random audit sample; stored results,
failures and costs; and an independent replay of the final shortlist at full resolution. Around it stand a
versioned record of every case, failure statuses kept apart (timeout, invalid state, missing input, nonconvergence,
domain violation, physical failure), feasibility gates kept apart from preference weights, a kept Pareto set, and
seven work packages, the first four of which need no NPU.

**What the lab keeps** [int]. The loop, the record contract, the statuses, the splits grouped by design family, the
random audit with known selection probabilities, the comparison of search policies on equal budgets and seeds, and
the reporting rules of its section 13 match the lab's own evidence practice, and they pass into the lab's search as
written.

**The NPU's share, by Terluna's timings** [calc, from `flexible_coupling.md`].

| Operation | Recorded cost | What follows |
|---|---|---|
| The algebraic screen | 310.34 s for 18,900 records on one thread, 16.4 ms each | Sixteen cores finish it in about 20 s |
| The coupled solver, one tile on the complete 16-division basis | 12.177 s of wall time for 60 s of flight, 317 right-hand sides | A six-hour service pass at that rate takes 73 minutes for one tile; a fleet costs more than a linear extrapolation, since the cost follows the shadow candidates, the mesh and the source samples [read] |
| A compact ranking network over the screen's 16,200 configurations | A few billion multiply-adds in all: four layers of 256 units come to about 0.2 million a candidate | Well under a second on a CPU |

By these timings a ranking model of that size takes a vanishing share of the campaign time in the handoff's own
accounting identity, whichever processor runs it. The dynamics stay on the CPU in either case, since the NPU's 8-
and 16-bit formats exclude the 64-bit arithmetic that their reference frames and cancellations need, a division
the handoff's section 6 already makes. The estimate covers one size of model and one candidate space, from archived
timings on another machine, and measurement on the device settles it. **The NPU's usefulness stays an open
question** (the author's reservation of 29 November 2026), and four cases would show a use that the estimate leaves
out, each to be measured on the device: ranking that runs while the physics occupies every core; a surrogate large enough, or a candidate space
wide enough, at 10⁷ candidates a round and more, for inference to take a measurable share of the time; learned
forces or torques evaluated at each right-hand side across a fleet; and emulators for the lab's other models, such
as a GCM's radiation over all its columns. The handoff's three gains, of search policy, of inference in time or in
energy, and of the whole campaign, are the measures (its section 11).

**A correction that precedes the search** [read: `constraints_review.md`, finding 1;
`protection/dynamics/flexible_optics.py` by its docstring and its check of the coefficients]. Terluna's ring, keeping
and attitude studies model every tile as a specular reflector of reflectance 13.795%, a force coefficient of 0.276
at normal incidence, at the window tile's 26 g/m² (`attitude_schemes.py`, `cycling_search.py`, `ring_layout.py`,
`frozen_rings.py`, `ring_screen.py`). The window stack reflects 4.69% of the sunlight and absorbs 4.49%, its dimmer
taking 4.54% more, and the annulus film reflects 5.79% and absorbs 3.03%. Absorbed light pushes along the sunlight
and reflected light along the tile's normal, so a tilt or a roll turns the reflected force alone: per unit of drive
the steering and keeping authority is 0.67 of the modelled for window tiles, 0.66 for annulus tiles matched on the
drive and 0.79 for annulus tiles at their present 13.765 g/m², and the edge rings need 1.1–1.45 of the reach their
films give, by that review's estimate. The review's findings wait for the author in Terluna. The core's flexible
optics already take each face's absorptivity, reflectivity and transmissivity as supplied coefficients, so the
convention reaches a search through the coefficients a case supplies and through the gates computed under it, the
annulus allowance matched to the window's loading and the steering reach. A model trained on labels under those
gates learns the convention with them. The lab's cases therefore supply each film's own reflectance and absorptance
from the start (decided 29 November 2026), and the allowance and the reach are recomputed from them in step 2
[prop]. The labels' other stated limits, the modal truncation and the supports' lumped inertia, enter each record's
fidelity fields, as the handoff asks.

**Its scope** [int]. The handoff places its search code in Terluna's study folder and its reusable evaluators in
Terluna's dynamics package, works in the Earth–Moon environment, and leaves a second environment to its last
package. The lab reverses that order: the entities of its section 9, the massive body, the radiation source, the
array, the protected target and the numerical scenario, are the lab's world, scenario and study files, so the
environment enters as a versioned input from the first port.

## 3. Terluna's array as it stands

[read: the study's `README.md` whole, `flexible_coupling.md` whole, `constraints_review.md` to its first finding,
`ring_fault.md`'s answer; the other records through the README's account]

**The design.** About 28.2 million tiles, each 10 km square, fly in 1,859 nested rings near 20,000 km from the
Moon's centre, each ring one orbit of shingled tiles at a radius of its own between 19,600 and 21,900 km, and
together they shade a region of four lunar radii. Photon forces keep the rings on station, and a roll outside the
service arc turns the tiles' glow from the Moon. Window tiles carry the titania stack's ultraviolet filter with a
5% dimmer at 26 g/m²; annulus tiles carry a film of 10.211 g/m² that stops the extreme and far ultraviolet and are
allowed 13.765 g/m² in all, since nested rings need one sail loading. The design also has the fleet beam power to
the Moon's loads (`ring_fault.md`), and a planned branch of Terluna's, `research/array-industry`, takes up heat,
computing and industry in orbit.

**What binds it.**

| Limit | Where it stands |
|---|---|
| The annulus tile's mass | No architecture tested fits 13.765 g/m². The lightest film-plus-support subtotal passing the 150 m gate is 139–345 g/m² at the flown 1.5° shingle and 21.5–23.6 g/m² at 3° with 5 km tiles in 4.3 times the count; a rigid frame weighs 2,684 g/m². Matched on the eccentricity drive, the allowance is 16.6 g/m² by the constraints review's estimate, 18.9 with the corrected climate window |
| The photons' authority | The rolled layout's edge rings need 0.86–0.95 of the modelled steering reach at 1 km between strips, 1.1–1.45 of the reach their films give by the constraints review's estimate |
| The momentum store for the roll | 1.0–2.3 × 10¹⁰ N·m·s, 5–12 times the chosen store |
| Service | 5,153 planned exchanges and 773 failures a day against 6,184 dispatches, 4.35% spare |
| Faults across the ring | Ten classes reach the whole ring. Once the beams' control is kept apart from the tiles' attitude and keeping, three can still open the shade: space weather, shared navigation and timing, and a collision cascade at the common line of nodes. The loss of 28,000–254,000 tiles lets enough ultraviolet through to pass the upper air's latch |

No tile design closes and no operating cycle or fleet is accepted; the coupled design search is Terluna's own stated
next step (`flexible_coupling.md`).

**Energy reaching the Moon.** Terluna's optical estimates in `results/glow.json` distinguish the films'
thermal emission from the Moon's own infrared and reflected sunlight that the films return. Together they
average 14.12 W/m² over the Moon in the original layout. With both halves of the orbit rolled by up to 80°
outside the service arc and the layout adjusted to the changed force, the estimate falls to 5.95 W/m².
Of this, 5.34 W/m² is infrared and 0.61 W/m² is returned sunlight [read]. The earlier climate study
estimated that 2.0% extra dimming would offset the total at an infrared efficacy of 0.71. The estimate
of about 0.59 under revised radiation ([regeneration.md](regeneration.md)) illustrates why a new climate
calculation must assess the temperature response to each form of heating.

**The code.**

| Part | Files | Lines |
|---|---|---|
| The flexible structure: a small-slope membrane with its normal modes, handed to the dynamics as the product `terluna.engineering.array-flexible/1` | `engineering/array_flexible.py` | 321 |
| The coupled fleet: centre of mass, attitude, modal coordinates, wheels, gravity at each node, perturbing bodies | `protection/dynamics/flexible_fleet.py` | 433 |
| The optics on the deformed mesh: shadows, multilayer transmission, photon forces, finite-Sun quadrature | `protection/dynamics/flexible_optics.py` | 401 |
| The ephemeris and the Moon-centred gravity | `protection/dynamics/ephemeris.py`, `model.py` | 133, 100 |
| The annulus film | `protection/spectra/annulus_film.py` | 206 |
| Among those six modules' imports | `protection/dynamics/optical.py`, `protection/spectra/short_wave.py`; `shared/constants.py`, of which the lab's copy holds every name these modules use | 105, 154 |
| The tile's engineering: tile, supports, momentum, spin, service | `engineering/array_{tile,support,momentum,spin,service}.py` | 1,423 |
| The algebraic screen and the benchmark, with the study modules they import | `geometry_screen.py`, `flexible_benchmark.py`; `tile_design.py`, `support_comparison.py` | 387, 667; 331, 253 |
| The wider dynamics: rings, keeping, patterns, returns, shadows, with two C++ kernels | `protection/dynamics/`, 48 modules | 6,109, and 9,039 with their tests |
| The study's runners, products and records, Terluna's own | `research/studies/solar_shield_array/`, 140 modules and 32 documents | 26,134 with tests; 11,448 of text |

The film and the ephemeris read outside inputs [read: the modules' input lists]: CXRO's atomic scattering factors
for oxygen, silicon and titanium, Franta's silica and Siefke's titania optical constants, the TSIS-1 HSRS spectrum,
the WHI 2008 reference irradiance, the stored anti-reflection design of `protection/results/results.json`, and an
ephemeris fetched through the manifest `ephemeris.json`. Each is reviewed for redistribution rights and recorded
with its source, hash and credit before it enters the lab, as the file practice requires. The focused suite's 119
tests span seven files, five on the core with 74 test functions and two on the screen and the benchmark with 24.

## 4. The core after step 1

The lab reads the filter and direct beam from `sunlight.filter` and `sunlight.scale`. The input writer also
accepts prescribed day and night infrared fluxes through `forcing.top_infrared_w_m2`
([world specification](world_spec.md), [input writer](../worldlab/exoplasim.py)).
The shield's transmission tables are in `python/protection/`
(`spectra/shield_transmission.json`, `transmission/results/uv_transmission.json`). Stage 13 takes the
Open Moon's shield as the starting point for [waterworlds](waterworlds.md) that need one.
`lab/design/regeneration.md` lists Terluna's glow among the tools a study copies.

Since step 1, `python/` holds the array's core from Terluna at `0800daaf` under its package paths [read;
`PROVENANCE.md`]: the flexible tile with the support it models (`engineering/array_flexible.py`, `array_support.py`,
`array_tile.py`); the coupled fleet, its optics, the environment, the ephemeris and the Moon-centred gravity
(`protection/dynamics/`); the films' tools with their products and the stored stack (`protection/spectra/`,
`protection/results/results.json`), whose spectral functions wait on Terluna's `protection/model.py`; and the shield
tools' seven outside inputs, two of them committed under CC0 and five restored by hash (`protection/inputs.json`,
`protection/fetch_inputs.py`). A case takes each film's own reflectance, absorptance and transmittance through
`protection/spectra/film_optics.py`, the dimmer's form stated by the case, since Terluna's records leave it open.
`lab/worldlab/array_benchmark.py` states Terluna's 24 fixed cases from their record's declared inputs, and in
Terluna's library versions its rebuilt structural products and its runs return the record's numbers to the bit; in
the lab's environment they agree within the rules fixed before the runs, each difference with its cause
(`lab/validation/flexible_benchmark.json`) [run]. The original ring layout, station keeping, attitude,
spin, service and search studies remain in Terluna. The [core notes](../../notes/array.md) describe the
limits of the solver used by the lab.

## 5. The line of work

Decided on 29 November 2026 (`PLAN.md`, "Decisions"): the array's search system lives in world-crafting, with
Terluna's array as its first case and Terluna's study records staying in Terluna; the line starts with the port of
the core; the NPU enters as an optional backend measured at the end; and the array's cases carry each film's own
reflectance and absorptance from the start. The work proceeds on a branch of `lab` in a worktree of its own, each
step at the author's word, in small tested changes with one review each. The steps' contents, acceptance and costs
below are proposals [prop].

| Step | What | Acceptance, proposed | Cost |
|---|---|---|---|
| 1. The core's port | The flexible structure, the coupled fleet, the optics, the ephemeris and gravity and the annulus film enter `python/` at Terluna's package paths with their provenance, as the climate tools did, with the modules they import, their tests and the records of their outside inputs. The lab's cases supply each film's own reflectance and absorptance to the optics. **Done on 29 November 2026, for review** [run]: 2,957 lines of Terluna's code and 1,692 of its tests, `film_optics.py` and the benchmark's 832 lines of the lab's own | Terluna's tests of the ported modules pass here, and Terluna's benchmark, stated as a lab case on its own coefficients, returns the recorded structural product and 24 fixed cases within stated tolerances, each difference with its cause. **Met** [run]: the 95 tests of the five core files pass, and 178 with the support's, the tile's and the dynamics' own, five of which take jplephem, which joined the lab's environment later that day, and pass in both environments; the support and the ten products rebuild Terluna's to the bit in Terluna's library versions, and all 24 cases pass the rules, to the bit in those versions; two faults are logged (C27, C28) | One agent's session; on one thread the port's 178 tests take about 7 s, the film reader's and the benchmark's tests about 3 s, and the benchmark's 24 cases 82–87 s |
| 2. Generalisation | Version the environment, including each body's GM, radius and state provider, the star's extent, flux and spectrum, the array and the protected target. Recompute the annulus allowance and steering reach from each film's coefficients. Distribute the supports' inertia or report the sensitivity. Record faults in the defect log. | Recover step 1 results where the inputs agree, run a second environment and check the [energy limits](#energy-limits-for-the-array) in both. | Of step 1's order, to be estimated once step 1 has shown the interfaces |
| 3. The climate's coupling | Derive the filter, direct sunlight, reflected radiation, thermal emission and any exhaust contribution for the climate calculation. | Reproduce the energy checks on the actual climate inputs. A changed array design changes exactly the keys of the runs that read it. | Climate adapter and tests, plus any exhaust calculation still to estimate |
| 4. The search | Start with the tile engineering and algebraic screen. Implement the search and its records on the CPU (packages A to D). Measure the NPU on the device (package F) against the three gains and four cases of section 2. | Reproduce results with the same seed, compare search quality on equal budgets, check exported models within declared tolerances and recover the same decisions on energy limits. | About a week of agent work before the device, with compute bounded by measured costs |

### Step 2 implementation

In the [builder](array_builder.md), each case specifies the source, gravity, positions,
opaque bodies, receivers, film properties and initial member states. The comparison of
loading and steering uses the film coefficients under prescribed roll histories. An
inertia comparison gives the sensitivity of angular acceleration to the support mass
distribution. The flight itself uses the original flexible core. The energy calculation
checks the supplied fluxes before propagation. The climate adapter will need to repeat
the checks on the fluxes supplied to the climate model.

### Energy limits for the array

**Requirement of 19 December 2026.** When evaluating an array, the lab must flag any scenario limit
exceeded by reflected radiation, thermal glow or exhaust from a design that uses propellant.
Check their combined effect with transmitted sunlight as well as any limits on individual
contributions ([project decision](../../PLAN.md#decisions)).
The Open Moon's scale of 1.00 limits the direct beam. In the [20-year control](open_moon_control_window.md)
the beam supplied 1,236.12 W/m² perpendicular to the rays and the prescribed infrared from space was
zero by day and night. A physical array can deliver more energy at that same beam setting.

**Proposed check [prop].** Evaluate each candidate before accepting it in a search and repeat the
check on the inputs supplied to the climate model. Compare like quantities at the boundary, over the
area and during the interval named by the scenario. For a global mean, integrate the incident
flux over the illuminated area and divide by the whole surface area before adding global mean returns.
Preserve day and night values for separate limits. For a limit on absorbed power, use the absorbed
share of each flux. Evaluate any temperature target with the climate model.

| Contribution | Quantity to count once |
|---|---|
| Direct starlight | Beam transmitted through the filter after dimming |
| Reflection | Starlight redirected to the world and the world's own reflected light and outgoing infrared returned by the array, recorded separately |
| Glow | The part of the array's own infrared emission that reaches the world |
| Propulsion | For a design using propellant, the energy that plume radiation or arriving exhaust delivers to the atmosphere or surface. Exclude escaping exhaust and any emission already in the glow. Track deposited material separately from heat. |

Report the limit, each contribution, the total and any excess in the limit's units. Retain the original
beam setting. Show how far the total exceeds the full filtered beam on the same basis even if the
scenario sets no combined limit. Label that comparison as a reference and report breaches of declared
limits separately. If an applicable contribution is unknown, report the comparison as unresolved
unless the known contributions already exceed the limit. In that case report the minimum excess. A design using no propellant contributes zero exhaust heat.

**Proposed acceptance cases [prop].** In a synthetic case with an inclusive 100 W/m² limit on mean
deposited power, 99 W/m² from the beam, 0.4 W/m² from reflections and 0.6 W/m² from glow meet the
limit exactly. Depositing another 0.2 W/m² from exhaust must flag an excess of 0.2 W/m². Repeat with
reflection and glow each causing the excess alone, with the array absent, with a missing exhaust estimate
and with a night limit exceeded while the global mean passes. If a graphics processing unit (GPU) or
neural processing unit (NPU) accelerates the analysis, check the same cases against the CPU calculation.
Resolve any disagreement at the limit with the reference calculation before accepting the candidate.

## 6. The machine for heavy runs

The machine was set up on 30 November 2026, and it is the one the handoff describes [read: the machine, that day]:
a Ryzen AI Max+ 395 (Strix Halo) of 16 cores and 32 threads with AVX-512, 122 GiB of memory visible of the 128 GB
it shares with its Radeon 8060S, 1.3 TB of disk free, and an XDNA 2 NPU bound to the kernel's `amdxdna` driver. It
runs Ubuntu Server 26.04.1 on kernel 7.0, where AMD's Linux page and the handoff name Ubuntu 24.04, and its Python
is 3.13, where Ryzen AI Software asks for 3.12. By the set-up's record the NPU has 8 columns on firmware 1.1.2.65,
a vendor-independent runtime's validation passes on it, Ryzen AI Software is absent, and no model has run on the
NPU. So the section 1 question of whether Strix Halo's NPU is supported under Linux has its first answer, the
driver binds, while Ryzen AI Software on this newer system is still to be tried before step 4's measurement.

The machine compiles with gfortran 15.2.0, Open MPI 5.0.10 and netCDF-Fortran 4.6.2. On the set-up day it held no
checkout, store, environment or build of the lab (`PLAN.md`, "The machines", with its working budget). Once the lab
stands on it, the heavy runs go there: the coupling test's five CM1 boxes, 20 four-thread hours by the laptop's
timings, the GCM's twin runs and reruns, and the array's coupled evaluations. The lab stands there since 30 November
2026, and that day's profiling round timed the GCM and a CM1 box on it (`lab/README.md`, "A compute machine";
[validation/compute_machine_profile.json](../validation/compute_machine_profile.json)): a box takes about an hour on
8 threads and a model year of the GCM 1.2 minutes on 16 processes.

## Sources

- The handoff: `agents/array_review/npu_assisted_array_analysis_handoff.md` on the lab's research drive, sha256
  `2552eff160f4965ba158b9174c73c9a41411da847d02a95818a41476fb7a1b2e`, read whole.
- Terluna at `0800daaf67103a2d0286d6404579732cf716be60`: the study's `README.md` and `flexible_coupling.md` read
  whole; `constraints_review.md` to the end of its first finding; `ring_fault.md`'s answer; `natural_return.md` by
  its figures; `scenario.json`; the named code by its definitions, with `flexible_optics.py`'s docstring, the six
  core modules' import lines and the film's and ephemeris's input lists; `research/decisions.md`'s rows on the array
  from 12 October 2026. `glow.md`, `integrated_comparison.md`, `relative_orbits.md` and the remaining records enter
  through the README's account.
- The 19 December check used Terluna's `glow.md` and `results/glow.json` at `0800daaf` for the
  original and rolled layouts. For the lab control, the `planet_namelist` and `radmod_namelist` files in
  the [control archive](open_moon_control_window.md#checks-and-records) matched the input hashes for
  each of years 130–149.
- The lab's own records: `lab/design/world_spec.md`, `waterworlds.md` (stage 13) and `regeneration.md` (the glow's
  efficacy); `python/protection/` and `python/shared/` by their listings.
- The vendor's pages, fetched on 29 November 2026: ryzenai.docs.amd.com/en/latest/linux.html, modelrun.html and
  ops_support.html; xilinx.github.io/mlir-aie/1.4.5/Devices/; quark.docs.amd.com/latest/install.html.
