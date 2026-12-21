# How the lab is built

Each stage has a product and an acceptance check, and is marked done once its check has passed and been
recorded. A stage that builds on another waits for that record, so the work runs from the specifications,
through the lab's own inputs, builds and producers, to its runs. Until the lab has runs of its own, a check
that needs a GCM run's output or a reference column takes Terluna's, read in place as test input, and
compares the result with Terluna's product. A world's first GCM run takes each calibration at its identity
default, the released model's own value, with the twilight table and the longwave correction off; the
fixpoint of stage 8 then fits stage 5's calibrations on the lab's own runs and runs again until they settle.
The stages are built under AGENTS.md's software workflow: small changes committed on `lab`, each with its
tests and one code review, the full `make check` where that workflow asks for it, and the design documents changed
with the code they describe.

The Open Moon is the lab's test case, at the author's direction of 2026-10-19. Its stages compare the lab's
products with Terluna's within stated tolerances, so that each link of the chain, from the specifications to the
CM1 cases, is checked against earlier results before it serves other worlds. Where the lab's own choice for the
Moon differs from Terluna's, a check runs the code at Terluna's choice as well and records the difference's cause,
as the geoid's check at degree 200 did (`notes/geography.md`), and the lab refines the Moon's own data further only
for a study that needs it. The flagship study, a family of low-gravity
waterworlds in steam and in Gaean air, follows in stages 9 to 13 ([waterworlds.md](waterworlds.md)). It takes the
place the Moon at 1.0 atm held after the Open Moon, and the Moon at 1.0 atm, Mars at 1 bar and a slowly rotating
Earth-like planet wait as possible later additions.

The [orbital array builder](array_builder.md) sizes flexible tiles, compares sail loading and
steering, checks supplied energy budgets and samples receiver coverage in two example systems.
The [array energy checks](array.md#energy-limits-for-the-array) apply to both the future design
search and the climate inputs. The beam and the tiles' glow follow from the films and orbits
where a case describes its fleet. Deriving the light and infrared the films return remains step 3 of the array
programme. In stage 5 the search for a target climate will check the direct
sunlight bounds alongside the limits on energy delivered by the array.

| Stage | Product | Acceptance check | State |
|---|---|---|---|
| 0. Design | `lab/design/`; seed specifications in `lab/worlds/`, `lab/configs/` and `lab/studies/`; the registry seed | The author has answered the design's open questions and closed it for coding (architecture.md, "Decisions") | Passed on 2026-10-18. The thresholds, the target stage's tolerances and the season window stay proposed values in the data, which later work may change without code; the time-step guard's share became the author's choice in stage 1 |
| 1. Specifications, data and derivations | The package in `lab/worldlab/` and its tests in `lab/tests/`, which `pyproject.toml`'s `testpaths` and `pythonpath` gain so that `make check` runs them; `worldlab.spec` (load, `extends` and `set`, resolve, hash), `worldlab.derive` with every quantity of world_spec.md's table (gravity with the spin term, CM1's scale-height, capillary and soil factors, the Sun's declination, ExoPlaSim's output steps and time-step limit), `worldlab.sunlight` with the sunlight at the top and the ice-optics weights, and the data manifest, with the data the seeds pin copied into the store with their provenance | As listed under "Stage 1: checks" | Passed on 2026-10-18: the loader, the derivations, the data manifest, the sunlight and the guard's evidence (`lab/worldlab/spec.py`, `derive.py`, `data.py`, `sunlight.py`, `winds.py`, `lab/data/manifest.toml` and `lab/validation/timestep_guard.json`) pass their checks against world_spec.md, the paper, ExoPlaSim's own `configure` and PlaSim's own calendar, their comparisons with Terluna's records hold within their tolerances, and the store holds the manifest's files. The pressure at the surface's lowest point moved to stage 2, as the author agreed on 2026-10-18, with the geography producer that computes the heights and seas it needs; the loader's field tables, reference levels and source comments moved to the stages that first read them (world_spec.md, "Settled in code") |
| 2. ExoPlaSim inputs | The ExoPlaSim adapter's input writer, for worlds with land and for worlds all ocean, turning freely or locked to their star; the geography producer, with Terluna's `atlas.py` and `drainage.py` brought into `python/geography/`, for the seas from the heights, the lakes and the T21 surfaces, and the air's pressure at the surface's lowest point from them; ExoPlaSim's builds, keyed by their patch series; patch 11, which reads the ice-optics weights from the namelist | From the `open-moon` study and `exoplasim/defaults`, the lab writes the files of the first design run ("Stage 2: files") from its derivations, the manifest's data and the geography producer's surface, with each calibration at its identity default. Given calibration products, the writer writes their values, and given a ledger, the twilight table; for the run with the longwave correction and ice optics it adds `lwcorr.dat` and the namelist entries its switches need. Each namelist entry that ExoPlaSim's own `configure` also sets equals what `configure` writes, but for the output steps and the star files' names, which the lab sets by its own rules (`exoplasim.DEPARTURES`). From a seed waterworld, all ocean and locked to a red dwarf whose values stay provisional until the author's choice for AD Leonis (waterworlds.md), the writer writes ExoPlaSim's aquaplanet and synchronous settings and the star's light files, and there too each entry that `configure` also sets equals what `configure` writes. The geography producer's seas and lakes are compared with Terluna's `atlas_28pct_4ppd` and `drainage_28pct_16ppd`, and the run's inputs with those of Terluna's design run, `A28_corrected_970`, each difference listed with its cause. At its identity default, patch 10's constants, patch 11 leaves the output byte for byte as the build without it | Passed on 2026-10-19: the geography tools brought from Terluna (82b4b59) and generalised for any world, the Moon's heights above its geoid read through the manifest, and the Open Moon's seas and first lakes, routed over those heights from the pinned runoff of Terluna's run A28_dim5_moon, with their surface on ExoPlaSim's Gaussian grid and the air's pressure at the lowest point (`lab/worldlab/geography.py`, `notes/geography.md`); the input writer (`lab/worldlab/exoplasim.py`), each of whose files the design run's comparison lists below with its cause, and whose namelists ExoPlaSim's own configure writes alike but for the output steps and the star files' names, on the Open Moon, Earth's control and the seed waterworld, all ocean and locked to a red dwarf of provisional values (`lab/worlds/waterworld-seed`); ExoPlaSim's builds keyed by their patch series (`lab/worldlab/builds.py`), whose PlaSim, run four steps on the writer's files, reports the calendar the lab derives; and patch 11, which at its default runs Earth's control with ice optics on byte for byte as the build without it (`lab/tests/test_builds.py`) |
| 3. CM1 builds and cases | Build keys from patch sets and compile constants; the case writers and the GCM-to-CRM extraction; the patches that read the world from the namelist, in the lab's series since 11 November 2026 as patches 06 to 08, each with the present build's value as its default: gravity, CO2 and O2 (`world_g`, `world_co2`, `world_o2`), the slab soil's top layer (`soil_dz1`) and the Sun's declination (`sun_decl`) (`models/cm1/README.md`, "The world from the namelist"; architecture.md, "Points in the series"), with the electrified series' companion patch for NSSL's fall speeds still to write, after electrified 9; the fix that divides the air's density out of the simple boundary layer's tendencies (`ipbl = 2`, the lab's default; `notes/cm1.md`, "The simple boundary layer's density"); the patches for rain's limits, fall law and self-collection, taken from Terluna's and in the lab's series since 11 November 2026 as patches 03 and 04, with identity defaults and their Terluna provenance (`models/cm1/README.md`; `notes/cm1.md`, "Fall speeds"): the limits' scaling read from `&param3` and refined by the air's density (breakup from 0.84 mm and a 5.80 m/s cap on the fall speed besides the 6.88 mm cap on the Open Moon), the single-drop solver's fall law from a table and the world's self-collection rate, with their entries computed for a world by `python/atmosphere/rain`; this stage tests a compiled case's identity at their defaults, measures their effect, and has the case writer hand CM1 the unscaled `brkup_db` with the switch; the two factors on Morrison's autoconversion and accretion, the lab's own patch 05 of the same day with identity defaults (defect log B38), which the case writer sets from `physics.warm_rain_rates`; and the forcing of Terluna's site boxes (`climate/crm/gcm_site.py`): the GCM's own heating and moistening at the site, laid on CM1's levels with each layer's total kept, through the whole column, the air held to the GCM's only above the top of the forcing GCM's convection, and the mean wind nudged by local time. That forcing replaces the 8–16 km hold of `cm1/defaults` and a box's day–night forcing from a ring (world_spec.md, rule 9 and `day_night.from_case`; architecture.md, "Coupling"), since in Terluna's sea box the hold stood in for the deep convection (`notes/cm1.md`, "The nudging and the convection"). The extraction is ported (16 November 2026; `python/climate/crm/gcm_site.py`, with `python/climate/gcm/year_files.py`, the reader of the humidity by the rule of defect A10): from a run's record and year files it gives a site box's `terluna_wls.txt`, `terluna_lsadv.txt` and nudging windows and its `&param3`, `&param8` and `&param19` entries, which the core series and the lab's patch 09 read, and it refuses a case whose damping layer begins below the GCM's convection top plus one layer (proposed; registry `cm1-damping-below-convection`). The wind's own nudging time, its pull from the GCM's lowest level up and the inflow of the reference's air are patch 09 of the lab's CM1 series since 16 November 2026, from Terluna's corrected boxes, each entry's default CM1's nudging, with the base-state and geostrophic wind relaxed on the wind's time too (`models/cm1/README.md`, "The wind's own nudging and the inflow"; defect log C25), and the extraction writes their entries at Terluna's values. The damped gravity wave, by which a forced box makes its own large-scale vertical wind against the GCM's air by local time or a column series a case supplies, is patch 10 since 17 November 2026, its entries' defaults the wind CM1 imposes, and the extraction writes its inputs for a case that states coupling `'dgw'` (`models/cm1/README.md`, "The box's own large-scale vertical wind"); the weak temperature gradient, the second way a box makes that wind, is patch 11 since 18 November 2026, on the wave's reference, time, lid and base with a least stability of its own, and the extraction writes it for coupling `'wtg'` (`models/cm1/README.md`, "The box's own large-scale vertical wind by the weak temperature gradient"); the nudging's window held by the step's time, so that a box run in segments nudges as the box run whole, is patch 12 since 18 November 2026 (defect log A12), its default CM1's count, and the extraction writes it on for every forced case (`models/cm1/README.md`, "The nudging's window after a restart"); the case writer of this stage places the files and entries. A GCM run that forces a box writes PlaSim's heating and moistening by process, as Terluna's `--moisture-diagnostics` and `--heating-diagnostics` do, so the ExoPlaSim writer gains those outputs; a reader of CM1's radiative tendencies multiplies them by cvm/cp, or by cv/cp in a θ budget (`notes/cm1.md`, "Reading CM1's radiative output") | Over a one-day ring segment each, the namelist builds, core and electrified, match builds of the lab's own compiled with the same values and flags, at the Moon's values and at 9.81 m/s². Their output is identical, or differs from the compiled build's by no more than a last-bit nudge of that build does, the test by which Terluna accepted its `-O3` rebuild (`notes/verification_record.md`, "Compiler rebuilds"). At its identity default each planned patch leaves the output byte for byte as the build without it. NSSL's two-moment rain is searched for size limits besides its breakup switch. Timed best of three on a quiet machine, they run within 2% of the compiled builds' wall time. The lab then builds CM1 once per patch set and flags. Run on the output of Terluna's design run and of its 45° N twilight ring as test input, the case writers and the extraction write the files of the study's three cases, and a comparison with Terluna's cases lists each difference with its cause; the lab's own cases follow from its own design run in stage 8. With the density fix, a box's boundary layer takes the surface's evaporation and sensible heat within 1% (proposed, after Terluna's closure of 0.995 to 1.000). Run on Terluna's design-climate branch with its moistening by process (`A28R_301k_cold_moist`) as test input, the box writer's forcing keeps each GCM layer's total at the site, and a forced box's water budget closes within 0.1 mm/day (proposed, after Terluna's 0.01–0.06 mm/day); a comparison with Terluna's site boxes, `box_near_side_sea` and `box_0e_design`, lists each difference with its cause | Thin path under way since 18 November 2026 (`PLAN.md`, block 2). CM1's builds are keyed by their archive, makefile, series, flags, macros and toolchain and filed read-only in the store (`lab/worldlab/cm1_builds.py`), each checking its patched sources against `expected-series.sha256` before it compiles. Two builds of the core and lab series at `-O3 -march=native` stand there, one with the Open Moon compiled in (208 s on four jobs) and one told its world by the namelist (162 s). In a test run of one model day of the coupling study's imposed sea box, one thread each, the two wrote the same 47 output, domain-mean, statistics, restart and inflow files, byte for byte, in 386 and 385 s beside other work. Timed on four threads, alternating, best of three on a machine at a load of 8 to 14 from other work, the compiled build took 130.1 s and the namelist build 148.5 s, while each build's own three readings spread by 15 to 23%, so the 2% test waits for a quiet machine. The case writer for a box over the sea (`lab/worldlab/cm1.py`) writes a case's namelist, sounding, grid, surface, rain table and gcm_site's forcing with one solar day of its windows, from a forcing run the study names. By the author's decision of 18 November 2026 the coupling study's cases (`lab/studies/open-moon-couplings.toml`) are forced by Terluna's present design climate, read in place as test input: the turned run `A28R_301k_design_l15_snow_s938_turned_refit_precession` over its forty settled years at the Near-side Sea carried with the ground, the forcing averaging all 4,720 of their records, since the window of solar longitude about a case's season waits for a reading of each record's season and a case states the whole years' mean with its reason. The comparison with Terluna's turned sea box, forced by the turned run of an earlier sunlight, lists each difference with its cause (`lab/tests/test_cm1.py`). Waiting: rings and boxes over land or terrain, the variants' series after the lab's, the electrified build, segments at 9.81 m/s², each patch's identity on a lunar case, the timing on a quiet machine, the boundary layer's closure of the surface fluxes and the box's water budget. Beside the thin path since 3 December 2026: an idealized case of dry air over a two-dimensional ridge at any gravity, on CM1's own terrain options with no patch (`lab/worldlab/cm1_ridge.py`; [terrain.md](terrain.md), section 4), its runs waiting on the author's word |
| 4. Stage graph and planner | Keys, headers, declared read sets, staleness, `plan` | Keys computed from a study extending `open-moon`, which runs on the lab's own stages, before and after each of regeneration.md's worked changes differ for exactly the products the example lists; with nothing changed, no key changes. A declared pair whose resolved inputs or build flags differ outside its delta is refused, as a twilight case would be whose control was compiled with other optimisation flags (defect log C8) | Thin path since 18 November 2026: a key and header on each CM1 build, case and run, from its producer's module hashes, its upstream keys, the digests of the files it reads, its read set and the environment's class (`lab/worldlab/stages.py`), and `python -m worldlab plan <study>`, which lists a study's boxes with their keys, their state, their estimated four-thread hours and disk and the registry's checks before any runs. The read sets are declared by hand; staleness across the stage graph and the planner's test against regeneration.md wait for the stage itself |
| 5. Producers and calibrations | Stages for the ledger, the gas bands, the shortwave and longwave fits, the water continuum and the ice optics, with their envelopes; the glow producer; the target stage for the sunlight scale ([target_stage.md](target_stage.md)); the Fortran kernels of the two-stream solver, the sky's scattering solver and the ledger's beam step, and PlaSim's own radiation routines for the fits (architecture.md, "Native code") | Each passes the checks of its own physics that it states, and its products, compared with Terluna's from the same inputs, differ by no more than its stated tolerance or by a stated cause. The water-continuum stage, which replaces Terluna's hand trials, is compared with their `TH2OC` of 0.004 from the same cloud-free columns at 280 and 310 K. A test fails wherever a tool falls back on its own Earth defaults for the air or the ground albedo. Each Fortran kernel agrees with the Python it replaces within its stated numerical tolerance, with the same spectral channels and scattering orders where those are chosen as it runs, and its tests run under `make check`. The target stage, replayed on Terluna's trial runs at 0.9655, 0.9685 and 0.970 with their recorded global means, takes its secant steps and records where its tolerance stops it | To start. The gas tables of the reference radiation, on which the longwave fit rests, are a product's stage since 6 December 2026 (`lab/worldlab/gas_tables.py`; architecture.md, "Calibrations, envelopes and loops"), tested on a stand-in for their kernel; since that day the compute machine's store holds the routine set, registered from the table built on 5 December, and the whole grid of 2,268 nodes (`lab/validation/gas_tables.json`, `in_the_store`) |
| 6. Registry and reach | `lab/registry/`, completed from the defect log's classes (a) and (b); the reach report | The report reproduces the paper's table of reach for the worlds of `paper/data/worlds.json`, ten on 2026-10-17 | Twenty-entry seed drafted; the fifteenth, `cm1-rain-limits-range`, came with CM1's rain patches on 11 November 2026 and warns of the scaled limits below 1.62 m/s², and the sixteenth, B38, came the same day with the warm rain's factors; B30 and `exoplasim-rain-births` came that day with PlaSim's rain from its drops, and B31 and `exoplasim-longwave-fit` with the level sets; B39 and B34 came on 17 November 2026 with the simplified Betts–Miller scheme, warning where a run of the scheme keeps Frierson's 2 h off Earth's gravity or PlaSim's 700 hPa shallow top off Earth's surface pressure. The defect log's later entries join it when the stage is built: B29, B32 and B33 (PlaSim's Kuo convection, with its 700 hPa shallow top, its mixing lengths and wind floor, and its free-convection constant over water); B22 moves from open to bounded, the table's edge measured harmless for the Open Moon's air, and B28 takes Terluna's measured effect. Since 18 November 2026 the CM1 entries a box meets are evaluated on its case before the case is written and again before each run (`lab/worldlab/registry.py`): A9 joins, requiring the boundary layer's fix that CM1's defaults now take, B35 joins, warning of the MM5 gust over water off Earth's gravity, and B1 tests the build's compiled gravity against the world's; on the Open Moon's sea boxes B21, B22 and B38 warn and nothing stops. A14 joined on 29 November 2026 with patch 22 of ExoPlaSim's series, warning where a run keeps PlaSim's step of the dynamics and that step departs more than 1% from the physics' step (a proposed threshold), and A15 on 30 November 2026 with patch 23, warning where a run keeps PlaSim's conversion of its damping times and a time then acts more than 10% from its statement (a proposed threshold); the seed holds 27 entries. On 6 December 2026 `air-majority-gas` and `air-condensable` joined, the registry's rule for the class of air the three-dimensional models are adapted for: they refuse both models for a dry air whose majority gas is other than nitrogen or oxygen and for an air whose condensable is other than water (the author's decision of that day, [real_world_checks.md](real_world_checks.md), section 8), CM1 through its case writer and job wrapper and ExoPlaSim through its run writer, which evaluates these entries alone until this stage; `air-minor-gases` joined them the same day, refusing a dry air in which nitrogen and oxygen together hold less than 0.95 of the mole fractions, a proposed bound that the largest gas's test left open; the seed holds 34 entries. |
| 7. Jobs | The runner, a local service with its job queue in the store, and the job wrappers it starts within the machine budget | In tests, the runner holds a job back while the load exceeds its ceiling or free disk falls below its minimum; a restart mid-queue finds every job where it stood; and a client stops, resumes, cancels and reorders jobs | Thin path since 18 November 2026: the wrapper of one CM1 run (`lab/worldlab/jobs.py`) checks the build's key, the build and the case by hash and the registry anew, holds the run back in place while the load from other work with its threads or the free disk leaves the machine's budget (`lab/local.toml`'s `[budget]`), locks it by a `flock` that CM1 holds with it, runs CM1 in segments from its restarts, each segment's nudging windows written from its start, records each segment with its restart set's sizes and hashes, its outputs' sizes and the values CM1 echoed, written through to the disk, and resumes an interrupted run from its last segment that verifies, truncating the statistics and the wave's record to their recorded lengths. In the suite, on a stand-in for CM1 that counts its outputs and statistics as CM1 does across a restart, a run stopped by SIGKILL, SIGTERM or Ctrl-C resumes to the bytes of a run without the interruption, a restart emptied after its segment was recorded sends the run back to the segment before, and two wrappers started together never hold one run; in test runs of the imposed sea box a second day stopped mid-segment resumed and completed with every output, restart and statistic once. The runner's service, its queue and its client wait |
| 8. The first runs: the Earth control and the Open Moon's fixpoint and cases | The Earth control's study, `studies/earth-control.toml`, and its two runs, the first the lab makes itself. Its calibrations are the released model's own values for the shortwave multipliers and the water continuum (`model-default`, world_spec.md rule 5), and the ledger and gas-band fits of Earth's own column from stage 5's tools; the Open Moon's first design run, at identity calibrations, and the fixpoint stage on it, in the `open-moon` study, the target stage finding the sunlight scale in each pass (architecture.md, "Calibrations, envelopes and loops"), on the level set and convection scheme chosen under "The GCM's convection, boundary layer and levels" below; the study's CM1 cases, forced from the settled design run; the raindrop sensitivity, the 45° N ring with Morrison's own limits and with the capillary scaling | The pipeline's Earth run passes the Earth control's test against the released run. The fixpoint starts from the lab's first design run, and its passes fit stage 5's calibrations on the lab's own runs, the longwave correction with ice optics on. Each pass is recorded, and the stage stops within its tolerances or at its pass limit, recording which. Each run passes its registry and envelope checks before it starts, and its post-run envelope check is recorded with it. The target stage meets the reference temperature within its stated tolerance or records where it stopped. The raindrop sensitivity records the rain reaching the ground and the share of falling water that evaporates under each, beside Terluna's pair from one box (33 and 63 mm a lunar day, 86% and 48% evaporated; `notes/cm1.md`, "Fall speeds") | To start |
| 9. The steam column and the reproduction | A one-dimensional model of a waterworld under steam alone, in `python/`, built on the radiative–convective column: hot water's lines, the radiating surfaces under gravity falling with height, the energy balance, the isothermal wind and the water's lifetime, mapped over gravity and surface temperature and then over gravity and distance from each star; the size from the paper's relation and the stars as blackbodies; the water lines in the manifest after their rights review (waterworlds.md, "The reference study") | Over the paper's ranges, the lab's maps give its transition at g ≈ 1.48 m/s² and 0.0268 Earth masses for both stars, its habitable zones about 0.08 and 0.008 AU wide at their widest, and the curves of its Figures 3 to 5, digitised, within the tolerances the author sets when the stage is built; each difference is listed with its cause, the lab's choices for the inputs the paper leaves unstated among them. The author set the tolerances on 2026-10-19 from published practice: the instellation that holds a surface temperature within 3%, the largest spread Yang et al. (2016) found between two line-by-line codes on moist columns of Earth-like air at 250 to 360 K, and distances and each of Figure 2's radiating-surface factors, which enter the balance as a ratio, within 1.5%, half of it; each difference is reported beside the uncertainty of reading the figure and the lab's numerical error, in the form of ASME V&V 20's validation comparison. Every number that depends on the escape is compared by the equations as printed and with the sound speed's square at 4/3 kT/m; the check passes on the second, held to the spread among the paper's own figures, which need factors from 1.27 to 1.42, each of the paper's curves bound by the escape lying between the lab's at the two ends, the curves that carry the radiation within that bracket widened by the radiation's tolerance and any value within its reading uncertainty of it, by the author's decision of 2026-10-20, and records the printed equations' departure as a finding. AD Leonis is a 3,400 K Planck curve at the 0.0242 of the Sun's flux that Figure 4 implies, so the paper's 273 K contour fixes the star's flux; stage 11's survey takes its measured 3,414 K and 0.0227 (Kossakowski et al. 2022). On the radiative–convective tool's own checked columns, 250 to 360 K, the column with hot water's lines gives that tool's outgoing longwave within a stated tolerance, 3% by the author's approval of 2026-10-20 | [Closed as a qualified reproduction on 14 December 2026](waterworlds.md#the-completed-comparison). Work began on 19 October 2026 with the bodies of the size relation and their isothermal wind, the steam column with its absorption and radiating surfaces, and the energy balance, the columns' table over gravity and surface temperature and the contours over gravity and distance (`python/atmosphere/waterworlds/`); and the paper's Figures 2 to 5, read from the images in its source, with the comparison of the lab's results beside them. With the layers' masses at the surface's gravity, as the authors appear to have taken them for their optical depths, the lab's instellation at 2.3 m/s² runs 0.3 to 1.6% above the paper's from 260 to 450 K; by the paper's escape equations as printed the transition falls at 1.29 m/s², where the paper finds 1.48, and with the square of the sound speed at 4/3 kT/m the lab's 10⁹-year contour around the Sun comes within 0.0052 AU of the paper's from 1.6 to 2.4 m/s² and its widest habitable zones within 0.002 AU. The author set the check's tolerances, its treatment of the escape and AD Leonis's values on 2026-10-19 and downloaded HITEMP2010's water lines that day; the lab's data manifest records their 34 zips after the rights review, and `hitemp.py` keeps 6,617,956 of their 114,241,164 lines by the paper's cut at 1,000 K. On 2026-10-20 the author approved the continuum held at 296 K, the lab's reading of the paper's model, and 3% for the check on the radiative–convective tool's columns; the steam optics take HITEMP's lines with that hold, `column_check.py` makes the check, and `comparison.acceptance` applies the acceptance check. After the results on HITEMP's lines the author decided that the escape row passes on its bracket widened by the radiation's tolerance for the curves that carry the radiation, a value outside it by less than its reading uncertainty agreeing. On HITEMP's lines the check passes the instellation (worst 1.62%), the distances (0.86%) and the escape (one value outside, by 0.15% against a reading uncertainty of 2.6%), and fails on Figure 2's emitting factor, 2.09% above the paper's at 598 K. HITEMP's lines with the held continuum move the outgoing longwave at 2.3 m/s² by 0.04% and the factors by up to 0.12%, and the paper's 5,000-point spectral grid moves Figure 2's emitting factor by under 0.0004. The check on the column tool's columns passes, HITEMP within 0.23% of HITRAN, on columns rebuilt to the validation's description, 1.1 to 4.0% from the recorded values. On 13 December 2026 the [paired pressure and profile checks](steam_boundary.md) put the peak excess emitting area at 2.0910% for a top at 0.01 Pa and 2.0905% at 1 Pa. The largest change in outgoing infrared flux from switching water line lists on PyRADS profiles was 0.246%. The ideal gas baseline remains outside tolerance for emission. The [saturated vapour density experiment](steam_density.md) reduced the largest area error to 0.95% and met all four criteria with the existing escape allowances. At 2.3 m/s² the ocean at one astronomical unit was still about 9 K cooler than the published curve. Stage 10 examines which escape rates are physically possible. |
| 10. Escape and the upper air for any world | Terluna's thermal column (`atmosphere/thermal_column.py`), its exobase and escape model (`atmosphere/middle_atmosphere/escape.py`), its tracing of the heat that filtered light leaves along slant paths (`atmosphere/middle_atmosphere/limb_heat.py`, with `fetch_limb_inputs.py` and `limb_inputs.json`) and its loss response (`atmosphere/loss_response/`), with any missing dependencies, brought into `python/` byte for byte under their Terluna paths and generalised for any body and star, as stage 2 generalised the geography tools; a star's X-ray and extreme-ultraviolet spectrum and its history, by pin; for steam, stage 9's wind heated by that light and cooling as it rises | On the Open Moon the generalised tools give Terluna's recorded exobase temperatures and losses within stated tolerances, each difference with its cause; on a steam world at the paper's settings, the escape equals stage 9's isothermal wind | The [escape review](steam_escape.md) of 13 December 2026 identified the lunar comparison cases and calculated the energy needed to lift steam. The [first wind test](steam_wind.md) measured the heating required at prescribed loss rates above three saturated columns. The [molecular study](steam_molecules.md) compares collision lengths and ultraviolet losses along the prescribed winds. In the fitted flows, [ultraviolet heating](steam_heating.md) after the primary reactions falls well below [infrared cooling](steam_cooling.md) by molecular water. The [hydrogen study](steam_hydrogen.md) compares the supply of dissociating photons and the onset of oxygen drag with the rate needed to consume the ocean in a billion years. The [reflection calculation](steam_reflection.md) gives 5.6% planetary reflection at 310 K and 18.8% at 440 K for clear steam under the solar reference spectrum with free scattering in the short ultraviolet band. Tracing [rays through spherical steam layers](steam_shell.md) with local gravity gives positive net heating at 17 tested temperatures from 275 to 600 K under the solar spectrum at one astronomical unit with zero escape cooling. The smallest mean surplus is 3.90 W/m² at 480 K. In the [cloud comparison](steam_clouds.md), a 275.2 K liquid layer with 10 µm effective radius and 50 g/m² gives balances near 298, 320 and 333 K for 50%, 45% and 40% cover respectively. Cold ice above the droplets can offset their cooling. With [growth and settling](steam_growth.md) in two fixed layers, enough ice persists through the afternoon to reduce daily cooling from 115.9 to 47.6 W/m² in one 24-hour cycle at 310 K. Particle production and the duration of daylight can change the sign of net heating. With [vertical water transport](steam_transport.md), high ice persists under a range of precipitation sizes. At 310 K with complete coverage and a precipitation radius of 0.5 mm the planet loses 13.4 W/m² with collection switched off and gains 7.0 W/m² when precipitation collects 10% of the particles in its geometric path. For this rain size, [collision estimates](steam_capture.md) favour gross collection above 10%. The net removal depends on how much water returns to the cloud as small fragments. The [waterworld synthesis](waterworld_limits.md) identifies escape near freezing as the first test for the minimum mass. In [prescribed steam winds](steam_freezing.md) over a 275 K ocean at 1.5 m/s², ultraviolet heating supplies 20–38% of the energy required up to the radius where half the expansion work is complete. In the [infrared comparison](steam_heat_balance.md), net cooling in the water bending band alone is 50–86 W/m² for these winds. In the [cold saturated column](steam_cold_hydrogen.md), two published water spectra give 18–19% of the hydrogen needed to consume the water in a billion years if both atoms escape per primary reaction. A [mixed wind](steam_mixed_escape.md) starting at 1 Pa with full delivery of fragments from below lacks about 4 W/m² with a 213 K lower boundary. In the [size comparison](steam_size.md), transmission through saturated steam leaves a shortfall of 1.89 W/m² on this world. At 275 K the radius where heat first falls short in the tested flows depends on fragment delivery and ranges from about 2,500 to 2,700 km. At 275 K [oxygen dissolution](steam_oxygen.md) accounts for 30.5–36.9% of the free oxygen if circulation mixes the entire liquid ocean, falling to 0.79–1.62% if mixing reaches only 10 km. Predicting the sunlit coverage and overlap of the layers and calculating escape with variable temperature and composition remain open. They require stage 1 and, for steam, stage 9. |
| 11. The waterworld survey | Maps in one dimension for each star: the steam worlds under the lab's physics, each change from the paper's simplifications measured alone; Gaean air over the same bodies, with its cold trap, its water's loss and the losses of its nitrogen and oxygen; the four diagnostics mapped apart; and the anchors chosen from the maps (waterworlds.md, "The work, in order") | Each map records the inputs and evidence state of its points, and each boundary its diagnostic and horizon; at the paper's settings the steam maps give stage 9's; the anchors are recorded with the reasons for their choice | To start, after stages 9 and 10 |
| 12. The anchors in three dimensions | Each anchor's world and scenario files and its study; ExoPlaSim's runs in Gaean air, all ocean, locked to AD Leonis or turning around the Sun, each with its fixpoint, on the level set and convection scheme chosen under "The GCM's convection, boundary layer and levels" below; CM1 cases over the open ocean at one or two anchors, under a star fixed in the sky where the world is locked, through a planned CM1 patch with an identity default; SWAN's adapter, for the patched build in `models/swan/`, and its runs over the global ocean at one or two anchors, forced by their winds | Each run passes its registry and envelope checks before it starts, and its post-run check is recorded with it; each anchor's global means and profiles are compared with the survey's column at the same point, each difference with its cause. Before the anchors' wave runs, SWAN's adapter writes the inputs of a lunar sea of Terluna's and its run gives Terluna's recorded sea states within stated tolerances, each difference with its cause | To start, after stages 8 and 11 |
| 13. Protection where it is needed | For each anchor whose Gaean air lasts less than the horizon, the least attenuation of the star's ultraviolet and the least shelter from its wind that keep the air, from stage 10's tools; then the shield's design for a planet alone with its star, near the star–planet L1 point | The protected air lasts the horizon in stage 10's tools, and the shield's design is checked for its station against the star's gravity and light, its size and its optics | Follows stages 11 and 12, where their findings call for it |

## Stage 1: checks

- **Compared with Terluna's records.** The Moon's derived values agree with those Terluna recorded within
  each comparison's stated tolerance, or differ by a stated cause, such as the spin term in the gravity:
  - gravity and the partial pressures in `progress.json` of `A28_corrected_970`;
  - the build macros in `build.json`;
  - `var16` and `var19` in each ring case's `namelist.input`, and `grid.nx` and the ring length in its
    `case.json`;
  - the CM1 lengths, time step, boundary-layer length and damping rate scaled from `cm1/defaults`, against
    Terluna's ring settings.
- **Against ExoPlaSim.** `N_DAYS_PER_YEAR` and `ROTSPD` from `worldlab.derive` must equal what ExoPlaSim's
  own `configure` writes, and the model day and steps per model day what `plasim.f90:1287-1348` computes
  from them:
  - for the Moon;
  - for Earth, at `rotationperiod` 1, where the year sets the days (365);
  - for the periods in `exoplasim_slow_rotators` of `paper/data/regime_calc.json`;
  - on either side of the rounding's steps, where N falls from 36 to 24 just above 12 days and from 24
    to 12 just above 20 days.

  Both run in the lab's environment (`lab/requirements.txt`), whose pinned ExoPlaSim 3.4.2 compiles PlaSim the
  first time a run asks for it; PlaSim runs one step for the Moon, Earth, the 243-day rotator and either side of
  the step at 12 days, and its diagnostics give the model day and steps it computed (`lab/tests/test_exoplasim.py`).
- **The time-step guard.** At 90% of the advective limit, the author's choice of 2026-10-18, it stays silent on
  the largest 3-day-mean winds of Terluna's 45 lunar runs, all stable at 30 minutes in 526 model years; the
  hottest, `A28_corrected_970_lw_ice`, reached 38.4 m/s in its year 9, 83.5% of the 46.0 m/s limit, where the 80%
  first proposed would have warned (`lab/validation/timestep_guard.json`, made by `lab/worldlab/winds.py`). The
  record holds no unstable run, so it shows the guard silent on stable runs and leaves its warning ahead of
  instability to a run that goes unstable.
- **Against the paper.** The quantities world_spec.md derives agree with `regime_calc.json` to one part in
  10¹² and with `worlds.json` to its stated digits, each from the basis its row states, as `regime_calc.json`
  takes g = GM/R² and `worlds.json` states each world's g and temperature:
  - in `paper/data/regime_calc.json`: the gravity, column mass, scale height, horizon air mass, capillary
    length ratio, rotation, soil wave depth ratio, PlaSim calendar, Sun-clock skip and slow rotators;
  - in `paper/data/worlds.json`: each row's scale height, H/R, column mass and horizon factor.

  The paper's other entries, such as retention, flash density and the seas, stay the paper's.
- **The sunlight and the ice-optics weights.** A blackbody star's total equals its constant to 10⁻¹², and its
  band shares equal the blackbody's own by quadrature to 10⁻⁶; a blackbody sampled as a `shape` extends to that
  blackbody to 10⁻⁵, and an `irradiance` keeps its values while its tails fill the rest of the constant.
  Terluna's rule on the same TSIS-1 file gives patch 10's four constants to their four places, and on the same
  files the shield flux its record holds to 10⁻¹²; the lab's figure differs from that by its tails' passage at
  the shield's own transmission, stated to 10⁻¹².
- **The data manifest.** Every pin the lab's own stages read resolves within world-crafting and the store,
  with its hash, source, licence and credit recorded. Data from outside Terluna, such as LOLA, GRAIL and
  TSIS-1, pass the review of redistribution rights that AGENTS.md requires before they are copied. Terluna's
  other files are read in place, by the comparison tests alone.
- **Without Terluna.** With Terluna's paths absent, the stage's tests pass and the comparisons with Terluna's
  records report themselves skipped.

## Stage 2: files

For the design run, the lab writes, each from its derivations and products (world_spec.md, "Settled in code"):

- the namelists, which differ from the seven of `A28_corrected_970` that Terluna recorded in five entries: the
  gravity's spin term (GA, and CWSCALE with it), Terluna's radius divided by 6,371,000 m where ExoPlaSim multiplies
  by 6,371,220 m, Earth's eccentricity of 0.0167 where Terluna typed 0.016715, and GSOL0, 0.070% higher since the
  spectrum's tails pass at the shield's own transmission; five entries the lab adds hold PlaSim's and the patches'
  own values (NDIAGGP, IRTOPDAY, IRTOPNIGHT, NICEOPT, NLWCORR), and with ice optics on patch 11's weights of the
  light through the shield join them;
- `sun.dat` and `sun_hr.dat`, the sunlight through the filter, Terluna's within TSIS-1's measured range to 10⁻¹¹,
  their tail 0.897 of Terluna's, since it holds the rest of the Sun's constant;
- `twilight.dat`, from the ledger, and for the run with the longwave correction `lwcorr.dat`, Terluna's byte for byte
  from Terluna's products;
- the land mask and the surface heights, as `.sra` files, from the seas, the lakes and the heights: Terluna's byte
  for byte from Terluna's own surface at its gravity. From the lab's surface the mask holds 61.65% land against
  59.95%, where the lab's lakes cover 10.33% and those of Terluna's design surface 12.02%, and the masks part over
  111 cells. Over the 1,247 cells both hold as land, 57.2% of the surface, the lab's heights stand 7 m lower on
  average and differ by 78 m rms, up to 726 m, where the lakes take other parts of a cell from its land, the heights'
  own part being 26–28 m rms over the seas alone (`notes/geography.md`); over the 690 cells both hold as water, 35.6%,
  they differ by 15 m rms, 530 sea cells standing at the level in both.

## The GCM's convection, boundary layer and levels

Comparing CM1 boxes with the GCM at two sites (`notes/cm1.md`, "Rain against the GCM" and "The upper air"; defect
log B29–B34), Terluna traces the sea's night rain to PlaSim's Kuo convection and most of the colder upper air to the
mixing in CM1's updrafts, and it tests PlaSim's vertical levels and boundary-layer mixing as further causes, each of
them Earth's in the released model. The lab's ExoPlaSim runs, from stage 8's design run on, take them as settings,
each with an identity default equal to the released model:

- **Levels.** A level set derived from the world's scale height, with a thin lowest layer and levels through the
  boundary layer's depth, written by the input writer (`NEQSIG` −1 and `SIGH`, with the Rayleigh friction that
  PlaSim presets on its top two levels for ten levels alone), and a mass-conserving remap for restarts. Terluna's
  14- and 15-level sets for the Moon are the first test. Stage 5 keys each calibration by its level set, since a
  longwave correction carried onto other levels leaves 6.4–8.8 W/m² by layer. Since 11 November 2026 the run's
  `levels` takes the released model's count, the default, or a generated set's table: the scale height its heights
  are counted at, the count of the released model's highest half levels kept, and the heights of the half levels
  below them (`python/climate/gcm/levels.py`, from Terluna's module; `models/exoplasim/README.md`, "Level sets").
  From Terluna's values for the Open Moon the rule returns its fifteen levels, and in Earth's air it has nothing to
  add, the released ten standing at 142 m already. The study states the heights, which Terluna placed by hand from
  its CM1 boxes; a rule that places them from a boundary layer's depth is still to be chosen. The adapter reads a
  calibration by layer on the half levels it states, `levels.carry_restart` takes a restart from one set onto
  another, and registry B31 warns where the lowest full level stands above 345 m, a provisional threshold at the edge of
  the tested range (`PLAN.md`, "Decisions").
- **Convection.** The scheme as a setting (`nprc`), Kuo at 1 as the default. Terluna's simplified Betts–Miller
  scheme, as its design runs compiled and set it, is ported as an option for the work on the gap (`PLAN.md`, block
  4): since 17 November 2026 patches 18 to 20 of ExoPlaSim's series add it behind `NPRC` 2, with its depth test as
  a share of each column's surface pressure and the shallow cap holding to the same share, and the lab sets it
  through `switches.convection` with the settings of `[betts_miller]`, the relaxation time in seconds or by rule 9's
  similarity (`models/exoplasim/README.md`; registry B34, B39). Which scheme the Open Moon's runs take is block 3's
  decision. No setting of either candidate has matched CM1's rain by time of day at both of Terluna's sites, and in
  single columns the mass-flux scheme (Terluna's `nprc` 3, unported) loses the sea's night layer under deep
  convection whatever the boundary layer (defect log B29, B32); Terluna's CAPE trigger, night switch and closures,
  none of which passed its agreement test, stay in Terluna.
- **The boundary layer and the surface.** The free-convection constant over water derived from Earth's 0.0016 by
  (g/p_s)^⅓ against Earth's standard atmosphere, 0.00083 on the Open Moon; the vertical diffusion's mixing lengths
  scaled with gravity, and Terluna's nonlocal boundary layer (`nlpbl`), as sensitivities, the second bringing the
  land's afternoon mixed layer down toward CM1's in single columns; and the rain-evaporation constant as a setting with
  PlaSim's 0.01 as its default. Each becomes a registry entry in stage 6. Since 11 November 2026 patches 12 and 13
  of ExoPlaSim's series add Beljaars's gust with the similarity over ice-free water, which Terluna's design runs
  take and which drop the free-convection term; the lab sets them through `surface_gust`, off by default until the
  Earth control's test (`models/exoplasim/README.md`). Patch 14, of the same day, evaporates the rain from its drops'
  sizes and fall speeds, which Terluna's design runs take in place of the constant; the lab sets it through
  `rain_evaporation`, off by default until that test, with the fall law computed from the scenario's air and the
  rain's births a calibration that stage 5 fits (registry B30, `exoplasim-rain-births`). Since 18 November 2026 a
  column of PlaSim's own physics tests these settings outside the GCM (path 4 of the gap's review): patch 21 writes
  the GCM's dynamics as the storage of the state its physics sees less its physics, and
  `python/climate/gcm/plasim_column.py` compiles the physics from the series for a row of the GCM's grid and steps it
  under them. Given the GCM's state each step it gives the GCM's physics bit for bit; forced by the GCM's windows it
  held the Open Moon's frozen first lunar day within the check's rules and left Earth's warm pool after 6–11 days of a
  test month, so the tests took a settled warm climate: on the forcing run of 29 November 2026 the column held the
  turned sea site's warm lunar day under 2.5 h windows (`lab/validation/column_replay_warm.json`), and the tests of
  the mixing lengths and the wind floor ran there on 30 November. With the lengths halved, stretched by gravity's
  ratio or its square root, or the floor at 0.1 m/s, no variant closes half of the gap to Terluna's turned sea box
  in the night's mixed depth or in the vapour's fall, the mark set beforehand for proposing a GCM run, and CM1's
  own four sea boxes stand on both sides of the GCM in that depth (`lab/validation/column_mixing.json`; defect log
  B32); the GCM run with the lengths changed was set aside. The nonlocal boundary layer joined the series the same
  day as patch 24, off by default (`boundary_layer`, registry `exoplasim-nonlocal-layer-constants`), and in the
  column it met a mark set on the two measures every CM1 box shares, closing 85% of the night's gap in the
  vapour's fall and 90% in the lowest level's excess against the turned box, while by day it mixed the lowest
  levels past that box's and left seven of the replay's fourteen day quantities outside their tolerances
  (`lab/validation/column_nonlocal.json`). The met mark sent it to the GCM the same day: over ten model years
  beside the twin runs' `base` it left the global climate within the baseline's noise and met the night's mark at
  the sea site, 71% and 63% of the two gaps, without the column's morning drying; its boundary layer stands 1.0 to
  2.1 km deeper than CM1's in every quarter, B_L stays, and the land site's afternoon rain halves
  (`lab/validation/gcm_nonlocal.json`). By the decision of 30 November 2026 it becomes a setting of the Open
  Moon's runs with the corrected damping, patch 23's conversion with the diffusion at its stated times and the top
  friction stated at 546.4 and 2,732 days, and the Open Moon's study states both on its run `design_corrected`.
  Since 10 December 2026 that run states the dynamics on the physics' step as well (patch 22, defect A14), the
  standard of every GCM run of the Open Moon's own configuration (`lab/design/gap_series.md`, section 34).
  One run of thirty model years checked the configuration: no abort, 304.4 K over years 26 to 30 and still
  warming, 0.71 K below the baseline, the night's two gaps at the sea site closed by 104% and 73% over years 6
  to 10 and by 44% and 47% over years 26 to 30, and a largest wind at 82% of the advective limit
  (`lab/validation/open_moon_corrected.json`; `models/exoplasim/README.md`, "The forcing of a column and the
  column of PlaSim's physics", "The nonlocal boundary layer (patch 24)" and patch 23's section;
  `lab/validation/column_replay.json`).

The disagreement Terluna finds is largest over its open sea, which covers the whole of each stage 12 anchor, so the
anchors take the settings that the Open Moon's comparison with CM1 supports.

The account above comes from the ten-level runs under Kuo's scheme. On fifteen levels under simplified Betts–Miller,
boxes forced with the GCM's ascent rain 0.75–0.84 of its rain, while boxes that make their own ascent rain more than
the GCM at the sea and at 0° E, so that the two couplings bracket the GCM's rain at those sites; no closure tried in
PlaSim has passed (`terluna_fixes.md`, rows 12 and 13; the paper's version 2 draft, "The gap between the models").
On 9 November 2026 Terluna moved the work of closing the gap to this project, carrying the gap as a range in its own
studies (Terluna's `research/decisions.md` at `03da9585`, line 846). [gap_series.md](gap_series.md) proposes runs on
Earth, an all-ocean twin of the Moon and the Moon that separate the gap's causes, Earth first; `PLAN.md` step 4
revises this section with the ports.

## Methane forcing and water vapour feedback

On [64 Open Moon night profiles](open_moon_vapour.md), a 15% rise in
water vapour at fixed temperatures and cloud properties reduced emission
to space by 1.50 W/m² in the cooler sample and 2.78 W/m² in the warmer
sample. Overlapping absorption weakened methane's own contribution by
0.18 and 0.26 W/m² respectively. In 16 profiles tested at intermediate
humidities, each equal addition of water had a smaller effect.

In a [separate comparison on Terluna weather](open_moon_trace_gases.md),
the year 29 absorption table overestimated heat retention by methane
and nitrous oxide together by 2.84 W/m² across 320 profiles from
years 110–129 with clouds reconstructed. The mean global gain of
3.75 W/m² would fall to 0.91 W/m² at unchanged weather.

In [two lab continuations](open_moon_deep_trial.md) from year 129,
gas absorption varied with local weather. Over five years the Moon
gained 2.39 W/m² with the original ocean and 2.70 W/m² when the
water below 243 m began 1 K warmer on average. In the warmer trial the
deep layers gained less heat, while the upper layers gained more.
The seas as a whole continued to take up about 6 W/m² of water area
in both runs.

With the original ocean, the [20-year control](open_moon_control_window.md)
averaged 295.73 K at the surface and gained 2.13 W/m² globally.
The seas gained 5.43 W/m² of water area, including 4.65 W/m² below
243 m. Both storage rates exceeded the 1 W/m² limit, leaving the
equilibrium temperature unresolved.

The [remaining comparisons](methane_water_vapour.md) include the Earth
control, separate changes in gravity and pressure, and the causes of
the table error. Paired climate runs would measure how much extra
vapour methane warming produces and how strongly the vapour amplifies
that warming.

## Nitrogen over an ocean

The [proposed first profiles](waterworld_nitrogen.md) for stage 11
compare steam with nitrogen and water vapour on a world of radius
2,714 km. Measure the water fraction at the cold trap and at the
1 Pa level used in the steam escape study. Compare heat balance
under matched radiation and surface conditions before adding
oxygen. The survey mixture remains open.

## Ocean comparisons

The [guide to ocean models](ocean_models.md) uses the Open Moon to compare the daily temperature
range, heat exchange, mixing, ice and rainfall under different ocean treatments. The basin experiments
completed on 13 December 2026 measured the first response to circulation. Further study of the
Open Moon's regional climate and equilibrium belongs to Terluna. The lab retains the paired tests
for evaluating ocean models on other worlds and resumes the [atmospheric comparison](gap_series.md#51-ocean-models-and-the-atmospheric-comparison)
on Earth.

The 15 December [waterworld ocean comparisons](waterworld_rotation.md)
vary the solar day from 12 hours to 29.5 days and include steady
light, with flow speed independent of the period. They also estimate
how the surface current responds to spin at fixed wind stress and
how much water must circulate to transport oxygen to the ice.
Three questions guide the [next tests](waterworld_rotation.md#how-to-distinguish-the-circulation-patterns).

1. How much heat crosses the high-pressure ice under different
   cooling histories and tidal forcing?
2. How do spin and daylight separately affect clouds, winds and
   surface heat exchange, and how do they act together on the
   rotating and synchronously locked worlds?
3. How much water do the resulting currents bring through the
   upper few kilometres into contact with air, and how much
   oxygen reaches the ice?

For [water moons of giant planets](waterworld_moons.md), the
[first full-depth tidal experiment](waterworld_tides.md)
compared the changing tide with its mean over 128 seven-day
orbits around a Jupiter analogue at one astronomical unit.
The mechanical response alone produced little oxygen exchange
between layers at fixed background mixing. The [surface exchange
comparison](wave_exchange.md) separates gas transfer from the
depth of mixing. The [upper-ocean wave experiments](wave_mixing.md)
measure heat and oxygen transport under paired wind and buoyancy
forcing. Check how shear and breaking share the available power
before applying these results to circulation. Compare the two tidal
histories with that forcing, keeping eclipses as a separate variable.
Vary where tidal energy dissipates before applying the results
to a four-day orbit, a companion or an ice giant.

The stage 12 comparisons in nitrogen–oxygen air remain separate.

## Wave energy across gravities

The [surface energy comparison](wave_energy.md) applies to the
Open Moon, water moons and higher-gravity worlds. Compare
geometrically similar waves first, then vary gravity at fixed
physical fetch and duration. Check breaking power across spectral
ranges and measure the transfer to currents, turbulence, spray
and bubbles separately. The signed ocean boundary flux and
energy added by numerical limits are needed before comparing
the cost of mixing with the available power. The study uses
archived spectra and analytical balances.

The [breaking estimates](breaking_waves.md) and [wave experiments](wave_mixing.md)
compare Earth measurements, waves grown over 100 km and ocean
columns under sustained and fading waves. Under steady winds
of 5 and 10 m/s, daily stirring extended through 4.5 and 12.9 m
in the median case on the water moon. Oxygen below 100 m after
896 days depended on how strongly stratification limited shear
mixing. Resolve this dependence by measuring work and vertical
transport in the ocean turbulence scheme with the same surface
forcing. Check gas production against coincident measurements
of breaking area, bubble residence and spray. Determine the
minimum crest speed for trapping gas and the range of bubble
sizes that produce jets before prescribing a flux in a global model.

## Order and cost

- **Stages 1, 2, 4 and 6** cost seconds to minutes of one core.
  - Stage 1 copied 3.3 MB of Terluna's data, the shield's transmission and the lakes file whose 86 kB runoff
    climatology took its place in stage 2, and downloaded 45 MB from LASP and the PDS, in 5 s on 2026-10-18.
  - Stage 6, mostly data entry from the defect log, can proceed beside stages 2–5.
- **Stage 3 runs CM1 for its checks:** one-day ring segments of about 5 minutes each on 6 threads, three
  for each build timed.
  - The thin path's test runs of 18 November 2026 took about 38 four-thread minutes: twelve one-day segments of the
    32 × 32 sea box on four threads, 2.1–2.9 minutes each beside other work, two of them stopped mid-segment, two more
    of 6.4 minutes on one thread, and two builds of 2.7 and 3.5 minutes on four jobs. The review's fixes of the same
    day took about 5 more four-thread minutes: two days of the sea box forced by the turned design climate on three
    threads, 2.7 and 2.3 minutes, the second after a stop by SIGTERM at 100 s, and the suite's tiny boxes.
  - The coupling test's five boxes, four lunar days each, take about 4.0 four-thread hours each by Terluna's sea box
    (59 days in 2.0 hours), 20 together. Since 29 November 2026 each writes its fields in three dimensions once a
    day and keeps its newest two restart sets (`keep_restarts`, which the job wrapper takes from the case where the
    command line states none), 2.6 GB a box and 13 GB together by `python -m worldlab plan open-moon-couplings`,
    where fields every three hours and every restart kept came to about 24 GB a box; the domain means the test reads
    stay every 3 hours. On the compute machine the box's first model day took 45.8 s on 4 threads and 29.9 s on 8
    (30 November 2026, `lab/validation/compute_machine_profile.json`), which scales to about 1.5 hours a box on 4
    threads and 1.0 on 8: 4.9 hours for the five one after another on 8 threads, or about 2.5 hours with four side
    by side on 4 threads each and the fifth after them, if runs side by side keep the speed of a run alone. The day
    timed is the first from a cold start, ahead of developed convection.
  - **The five boxes ran** on the compute machine on 30 November 2026 (`lab/validation/coupling_boxes.json`), on
    the build of the series with patch 13, compiled there in 115 s: `sea_imposed`, `sea_dgw`, `sea_dgw_planet` and
    `sea_wtg` side by side on 4 threads each in 2.63 to 2.76 hours, then `sea_dgw_self` on 8 threads in 1.44 hours,
    4.2 hours from the first start to the last end, with no abort and no box held back, and 2.6 GB a box. Side by
    side a box's first model day took 65 to 71 s where the box alone took 45.8 s, and over the run the median was
    80 to 90 s a model day, beside other sessions' GCM runs; the fifth box's median was 43 s a model day against
    29.9 s for the box alone. So four boxes side by side cost about half again a box's own time before other work
    joins. The processor's temperature, logged once a minute beside the runs, rose from 35 °C to 95 °C in two
    minutes and stood at 95.2 to 96.2 °C through all 157 minutes of the four boxes, and at 94.7 °C in the mean
    through the fifth; the SSD's highest reading was 39.9 °C. The log holds no clock speed, so the share of the
    slowing that belongs to the processor's own limit is unmeasured.
  - **The GCM's first runs on the compute machine** were the twin runs for A14 and A15 (30 November 2026,
    `lab/validation/twin_runs_a14_a15.json`): four runs of ten model years, each on 4 processes, side by side in about
    35 minutes, 199–222 s a model year against 177 s for a run alone, with 2.9 GB of raw output a run. A plain
    `mpirun` of Open MPI 5 binds a run's processes to the first cores, so runs side by side start with
    `--bind-to none`; the lab's GCM runner, once built, is to place them. The raw output's postprocessor `burn7.x` lacks its
    netCDF C++ library in the lab's environment on both machines, and the runs' grid fields came from ExoPlaSim's
    Python postprocessor with its transform compiled beside the runs; a reader of the GCM's raw output belongs to the
    runner's work. Their follow-up of the same day, two runs that separate the fix's parts, four that sweep the
    damping times and two extensions of twenty model years (`lab/validation/twin_runs_a15_followup.json`), ran four to
    six side by side at 37 to 51 minutes for ten model years, and left 28.8 GB more of raw output. A candidate setting
    and an Earth control for the spectra followed (`lab/validation/twin_runs_a15_candidate.json`): ten model years
    in 48 and 30 minutes beside four CM1 boxes, and 7.8 GB more.
- **Stage 5** runs the reference tools and so waits for a quiet machine.
  - The ledger takes about 40 minutes of solving on 6 threads, and the ledger step itself about 9 minutes.
    Its optics caches take 0.1–0.4 GB each (`notes/reference_radiation.md`, section 3).
  - The shortwave and longwave fits take minutes, reading the output of the runs they are fitted on;
    Terluna fitted its own on `A28_dim5` and `A28_corrected_970_heating`.
- **Stage 8 runs the models.**
  - The Earth control's two 20-year runs take about 75 minutes each: an Earth year at a 30-minute step has
    17,520 steps, against the Moon's 17,160.
  - The target stage takes one steered run, estimated at 43 to 49 minutes for the Open Moon from a start
    within 1 K of its target (target_stage.md, section 7), where its earlier design took three or four GCM
    runs of about 75 minutes, as Terluna's trials for the Open Moon took three; the raindrop sensitivity takes
    two two-lunar-day rings of about 4.5 hours each.
  - A GCM year took 218 s on 4 ranks in `A28_corrected_970`, and 278 s in `A28_corrected_970_lw_ice` with
    its heating diagnostics, so 20 years take about 73–93 minutes.
  - Each one-day segment of the 45° N twilight ring took about 275 s on 6 threads, so its 59 days took 4.5
    hours. That ring wrote 8.5 GB, and the Jura box 54 GB over the same two lunar days.
- **Stages 9 to 11 run one-dimensional columns.** The authors' method computes the radiation once over a grid of
  gravity and surface temperature, and the maps then solve the energy balance on that grid, so the cost lies in
  the line-by-line columns, timed when stage 9 is built. Stage 9 needs stage 1 alone, and stage 10 needs stage 1
  and, for steam, stage 9; both can proceed beside stages 3–8.
- **Stage 12 runs the anchors.** At the Open Moon's 73–93 minutes for about 20 years of model time, six anchors'
  first runs take seven to nine hours of the machine together, and each fixpoint pass about as much again; CM1
  runs at one or two of them.

## What the lab takes from Terluna

- **Copied once into the store, with their provenance:** the two Terluna files the seeds pin for the lab's own
  stages, the shields' transmission `protection/spectra/shield_transmission.json` (0.6 MB, stage 1) and the
  climatology of run A28_dim5_moon, `climate/gcm/products/climatology_A28_dim5_moon.npz` (86 kB), whose runoff the
  lab routes into the Open Moon's first lakes (stage 2, in place of Terluna's lakes from the same runoff,
  `geography/products/drainage_28pct_16ppd.npz`, routed over Terluna's heights and copied in stage 1, which the
  comparisons now read in place, while the store keeps the stage-1 copy outside the manifest at the author's word
  of 2026-10-19; Terluna's Git ignores its products folder, so the copy there may be overwritten);
  `shared/constants.json` is in the repository
  already, as `python/shared/constants.json`, byte for byte as at 186b294. The TSIS-1 spectrum comes from LASP,
  and LOLA's heights and the GRAIL geoid from NASA's Planetary Data System, by the hashes Terluna recorded
  (`atmosphere/radiative_convective/inputs.json`, `geography/inputs.json`). `lab/data/manifest.toml` records
  each file's source, hash, licence and credit.
- **Brought into `python/` under their Terluna paths, with provenance:** in stage 2, `geography/atlas.py` and
  `geography/drainage.py`, which flood the heights to a seas share and route runoff into lakes, with the modules
  the atlas imports, `topography.py` (the heights above the geoid), `basins.py` (the levels and the connected
  seas), `nomenclature.py` (the gazetteer's names) and the input restorer `fetch_inputs.py`, and their tests,
  brought byte for byte from 186b294 on 2026-10-18 (82b4b59) and generalised the same day for any world, the lab's
  data manifest and specifications taking over from Terluna's input restorer and water scenario; in stage 5,
  `research/studies/solar_shield_array/glow.py`, which computes the infrared of a glow in space; in stage 10, the
  thermal column, the exobase and escape model, the limb tracing and the loss response (`atmosphere/thermal_column.py`,
  `atmosphere/middle_atmosphere/escape.py`, `limb_heat.py` and its inputs, `atmosphere/loss_response/`), with the
  modules they import, such as `protection/spectra/annulus_film.py`, and their tests.
- **Read in place by the comparison tests alone, where Terluna is at hand:**
  - `climate/gcm/exoplasim_run.py`, `climate/crm/cm1_run.py` and `climate/crm/cm1_elec.py`, Terluna's set-up
    of its runs, which the comparisons cite;
  - `climate/gcm/products/`: the planet record and the T21 surfaces;
  - `geography/products/` and `geography/results/`: the atlas, the drainage and its summary, and the level
    table, with which stage 2 compares the geography producer's seas and lakes;
  - `climate/results/gcm/`: the ledger, gas-band, shortwave and longwave products;
  - `gcm-runs/<run>/`: `progress.json`, `inputs/`, `model/*_namelist` and the yearly output
    `model/MOST.<year>.nc`, for the comparisons, the time-step guard's check and test input to the case
    writers and the producers, its `hus` records read by the rule for the held humidity (defect log A10);
  - `gcm-runs/cal_*`: the hand trials behind `TH2OC`;
  - `crm-runs/<case>/`: `case.json` and the input files, and the rings' output (`cm1out_t*_s.dat`), for the
    comparisons and the box's day–night forcing in stage 3's test;
  - `cm1/build/<label>/build.json`, whose macros stage 1 compares;
  - `atmosphere/middle_atmosphere/results/` and `atmosphere/loss_response/results/`, with which stage 10 compares
    the generalised escape tools;
  - `climate/waves/`, Terluna's set-up of its SWAN runs and their records, with which stage 12 checks SWAN's
    adapter.
