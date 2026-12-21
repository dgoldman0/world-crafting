# Plan

This plan orders the work across the repository's lines: the models' patches and tools, the lab (`lab/`, on the
branch `lab`) and the paper (`paper/`, on `paper/conclusion-development`). It is kept on main and brought up to date
in each integration round ([integration/](integration/)). Each line keeps its detailed plan with it: the lab's stages
in [lab/design/plan.md](lab/design/plan.md), the paper's drafts and readings in `paper/review/`.

## Current work after the fifth integration

**The Open Moon’s warming trend remains unresolved.** In the [lab control](lab/design/open_moon_control_window.md)
the global surface averaged 295.73 K over model years 130–149. From the peak in year 143 to year 149,
the annual mean fell from 295.92 K to 295.74 K while the seas below 243 m warmed by 0.23 K.
The Moon gained energy in every year, averaging 2.13 W/m² over the whole surface across the 20 years.
The seas stored 97.8% of that gain. All five measures of a settled climate exceeded their limits.

The control updated methane and nitrous oxide absorption as humidity and temperature changed.
In a [separate test of warm nights](lab/design/open_moon_vapour.md), adding 15% more water vapour
at fixed temperatures and cloud properties reduced infrared loss to space by 2.78 W/m² on average.
How clouds respond as the climate changes remains part of the [warming question](#open-items).
The [array programme](lab/design/array.md) distinguishes full direct sunlight through the shield
from the total energy an orbital array can deliver.

The lab also traced [falling snow](lab/design/falling_water.md) that returned to vapour above six sea
cells with dry intervals. In a separate [map comparison](lab/design/climate_distributions.md), assigning
the same climate states to different locations changed the local rainfall errors. Both source climates
came from the Open Moon. Combining physical data from different worlds for model tests remains open.

The [waterworld calculations](lab/design/steam_size.md) tested how much heat a wind needs to remove
water near freezing. Other studies followed [oxygen into the deep ocean](lab/design/waterworld_oxygen_depth.md)
and examined how [tides](lab/design/waterworld_tides.md) and [breaking waves](lab/design/wave_mixing.md)
redistribute water. The [nitrogen study](lab/design/waterworld_nitrogen.md) proposes tests of how much
water survives condensation on its way to the upper atmosphere. A separate waterworld paper remains conditional.

The ensemble manuscript is tagged `paper-v3` at `4929e2d`. Its [audit](paper/review/v3_preposting_audit.md)
records the corrections made before tagging. The lab studies above extend beyond that manuscript.

## The Open Moon findings behind the programme

The Open Moon's work in Terluna up to 8 November 2026 (Terluna `main` at `bdda5a07`) established two things about
the models.

**The Moon's turn.** Seas and lakes load the Moon unevenly: 0.02% of its mass, with products of inertia 13% of
C − A. Since angular momentum holds the spin axis fixed in space, the body turns beneath it until its axis of
greatest moment lies along the spin and, under the tidal lock, its axis of least moment points to Earth. Within
years the pole moves 8.05° toward 167° W, the point beneath Earth moves to 8.0° N, 6.1° E, and the spin axis's
tilt rises from 1.54° to 1.61°: an offline calculation, reproduced independently (Terluna
`research/studies/moon_orientation/`). The order in which the basins fill sets the path. Over geological time the
mantle's response eases the turn, to 6.6° at 10 million years in the central case of the present thermal state. A
shallow mantle as warm as the warmest published profile would bring it to 1.9° within about a thousand years, and
the measured heat flow favours the cooler profiles (Terluna `geology/`, `45c3d817`). At the same sunlight the turned Moon's climate runs
0.8 K warmer, its global rain and dry-land share unchanged while the near side's north grows wetter and the
southern highlands drier (model runs). Terluna's runner checks a turned surface's record when a run is started with
`--frame`; a run started without it takes today's orientation with no warning.

**The GCM–CM1 comparison.** Terluna's GCM runs on fifteen σ levels with simplified Betts–Miller convection,
Beljaars's gust with similarity theory over ice-free water, and rain evaporated from drop sizes at lunar fall
speeds. CM1's builds take the density fix of the simple boundary layer, the gust over water at lunar gravity and
the lunar raindrop limits, and CM1's boxes take the GCM's forcing through the whole column. On the design years the
boxes rain 82–84% of the GCM's rain at three sites. Three differences remain: at sea, 22–41% of CM1's rain falls in
another quarter of the lunar day; CM1's air at 40–60 km runs 3.5–10 K colder than the GCM's; and no refinement of
the GCM's convection has passed Terluna's agreement test, so every one stays off. Every CM1 run behind the paper's
first version used CM1's gust over water, a formula with no gravity in it, which made the sea box's surface wind
1.6–1.8 times stronger. The design climate is the turned Moon at sunlight 0.924
(`A28R_301k_design_l15_snow_s924_turned_refit`): 301.33 K over years 10–19, and 301.20 K with 1.97 mm/day of rain
over years 10–49.

**Since 8 November.** Terluna corrected its design climate and handed over the gap (Terluna `main` at `59dcda1c`,
`domain/climate` at `39c5ee04`). With the night's twilight counted once and the equinox regressing with the orbit's
node, its design case holds the target at sunlight 0.938: 301.0 K and 1.95 mm/day of rain over years 10–49
(`A28R_301k_design_l15_snow_s938_turned_refit_precession`). Boxes forced with the GCM's ascent rain 75–84% of its
rain, boxes that make their own ascent rain more than the GCM at the sea and at 0° E, and no closure has passed.
Terluna carries the difference as a range in its own studies and, on 9 November, moved the work of closing it to
this project. A pass over the models here on 9 November, with Terluna's records of 10 November, added a fault in
ExoPlaSim's output and five open entries to the defect log on the lab's branch (A10, B36–B39, C22).

## Decisions

- The paper and the lab study the Open Moon on the turned Moon.
- The physics the comparison confirmed as corrections enters this repository's patches and tools, and the lab and
  the paper take it together. Physics still under test enters as options, each at its released model's default.
- Each fix is recorded as general or as the Moon's, with the range within which it holds (the table below), in the
  defect log, the lab's registry and the paper's repairs.
- Terluna's methods enter the lab generalised: its tools take any world's figure, loads and gravity.
- The lab validates configurations, the orientation included. It derives a world's orientation from its surface
  loads whenever they change, and it warns or refuses when a run's orientation departs from the derived one.
- CM1's gust over water is an Earth value: an empirical formula, right at Earth's gravity, in a surface layer that
  scales its gust with gravity over land. It joins the inventory of Earth values with its repair. The released
  codes' defects number six: the first version's four, the simple boundary layer's density fault (A9) and the
  humidity held in ExoPlaSim's mean output (A10, counted on 11 November 2026).
- The paper's version 2 states the current understanding throughout and adds one section, just before the
  Conclusion, that summarises for its readers what changed in the paper from the first version (corrected on
  11 November 2026 from a section on how the models were refined). It is developed on the paper's branch and
  released once the CM1 results are realigned (below); the tag `paper-v1` keeps the first version.
- Components run when a study calls for them. Each fix enters with its released model's behaviour as its default;
  before anything runs, `lab plan` reports a task's estimated cost and the results of its checks, and compute runs
  once the user starts it and the checks clear.
- A fix serves every world as one component when the Earth control stays within 2σ of the released model's yearly
  means with it on; otherwise it becomes a switch that stays off for Earth.
- A fix that takes the Earth control outside that range also serves every world as one component when it moves
  the control toward the observed Earth (the author's decision, 2 December 2026). The observed Earth is nearly
  the whole of the climate record these models can be tested against, so a model that fails to match it has a
  fault whichever version of itself it agrees with. The record of such a fix states each quantity it moves toward
  the observed Earth and each it moves away, and where it does both, its acceptance is the author's. The parcel's
  mixing in the simplified Betts–Miller scheme is the first case; its acceptance waits for settled Earth runs.
- The Earth control takes the fixes together. If it leaves the 2σ range, they are added back singly, in the order
  its evaluation indicates (11 November 2026).
- Level sets are generated for each world from its scale height, and a world whose scale height is near Earth's
  keeps ten levels.
- CM1 boxes that carry the GCM's weather are an option for the studies that need them.
- The unified interface, in which a user describes a world, chooses its components, sees their cost and checks and
  starts the compute, gets its own design step before any user-facing work.
- The lab's design temperature for the Open Moon is Terluna's, so that results found here, a closure of the gap
  among them, can be carried back to Terluna's studies (11 November 2026). It follows Terluna's relock near 300 K:
  300.3 K, where Terluna's design climate has stood since 17 November 2026 (Terluna `research/decisions.md`), in
  place of 301 K (the author's direction of 6 December 2026). Records made for 301 K before that day keep their
  figure.
- The lab's target stage finds a lock, the knob value that holds a target, within one steered run, as
  `lab/design/target_stage.md` sets out (the author's decisions of 6 December 2026). Every knob that follows a
  target declares its bounds in its scenario with their basis, and the lab supplies no default and no general cap:
  the Open Moon's direct sunlight scale runs from 0.80, the array's deepest dimming, to 1.00, the Sun's light through the
  shield, while a study that seeks a star or an orbit for a world states its own range. A calibration that holds
  only near the state it was fitted on is fitted with the world held at the target, and the lock follows. The thin
  sea and its test wait for the waterworld work. The stage is built within stage 5 of the lab's plan, and its
  validation runs go in an accepted order, each at the author's word: the known answer on the Open Moon, the Earth
  control from a cold start, the Open Moon from a cold start, then one round of hold, fit and lock, the last two
  after the decision on the correction's form where it changes the Open Moon's table.
- **Energy from the orbital array (19 December 2026).** At full filtered sunlight the Open Moon can still
  receive energy from reflections, the array's own infrared emission and, where thrusters use propellant,
  their exhaust. When the lab generalises the array, it must flag any scenario limit exceeded by these
  contributions individually or together, even at a direct sunlight scale below 1.00. Report the contributions,
  the limit and the excess on the same physical basis. The same checks apply if graphics or neural processors
  accelerate the analysis. The [array programme](#the-orbital-shield-array-beside-the-blocks)
  assigns this work to the design and climate calculations.
- The gas tables of the lab's reference radiation become a standing product of its toolkit (the author's decision
  of 6 December 2026): the correlated-k tables of water vapour, CO₂ and ozone in nitrogen–oxygen air, which span
  0.1 Pa to 3.2 bar, 100 to 375 K and water vapour up to half the air (`notes/reference_radiation.md`), built from
  the lab's pinned inputs, kept in the lab's store under a key, with their range stated and a report wherever a
  column leaves it. They are built soon, whatever the correction's form turns out to need, since the same tables
  serve every world of the Gaean class and every fitted correction rests on their exact version. The build of the
  whole range starts at the author's word once its machine time is measured. Methane and nitrous oxide, and a fast
  solver that reads the tables inside the GCM, stay later steps.
- The Earth control stays the lab's one gate against measurement (the author's decision of 6 December 2026, on the
  reading study `lab/design/real_world_checks.md`). Neither Titan nor Mars can test the ensemble's climate, since
  methane and haze at 70 to 94 K on the one, and dust, CO₂ frost and a column a sixtieth of Earth's on the other,
  lie outside the Gaean class and the lab's physics. A dry-dynamics run beside the wind profile that Huygens
  measured on Titan, the one real world near the Open Moon in rotation, gravity and column mass, is held ready for
  the day the Open Moon's damping is reopened or the gap series closes (2 to 4 days of work, about an hour for its
  gate and 17 to 29 hours of machine time for each of two runs, each at the author's word). Mars stays the
  illustration its seed was written for, the reference radiation keeps its floor at 100 K, and the registry gains
  an entry on the air's majority gas and condensable.
- The Open Moon's longwave correction table takes its rows held fixed for now (`NLWCEXP = 0`, patch 27; the
  author's decision of 6 December 2026): fitted on the state of the run that reads it, such a table held within
  0.3 W/m² at the top of that state and across 15.7 K in the reading of three states. The Earth control keeps its
  table scaled with T⁴, since fixed rows leave 7.5 W/m² in its lowest layer near the south pole where the scaled
  rows leave 4.3.
- The Open Moon's land takes a map of its albedo in the model's two solar bands, in place of the uniform
  placeholder of 0.2 that every climate run of the lab and of Terluna carries (the author's decisions of 6
  December 2026, on the scoping study `lab/design/land_albedo.md`). A bracket of three runs at the shield's full
  light comes first, in the design configuration, once that configuration's run is read (about 35 minutes of
  machine time, 8 GB); the smallest map follows, one pair of band albedos for each moisture class. The map holds
  Terluna's cover rule as a stated input, with the dry soils' brightness given as a dark map and a bright map. The
  loop between the climate and a cover that follows it is closed by passes to a fixed point, as the lakes' and the
  calibrations' loops are, with one start from a dark map and one from a bright map to show whether it has more
  than one settled state. Each run starts at the author's word.
- The registry's rule on the class of air also bounds the minor gases (the author's decision of 6 December 2026):
  beside the largest gas being nitrogen or oxygen, the two together hold at least 0.95 of the dry air, a proposed
  value kept as data (`lab` 2eea2d1).
- Further cold-cloud runs of the GCM stay paused (the author's direction of 10 December 2026), after the run of the
  design configuration without the cold cloud's factors was read: the three other design settings carry 4.4 K of
  the configuration's 7.5 K below the baseline at full light and the factors 3.1 K, both runs still cooling.
  Following the year 5 to 8 circulation reading and Step 1 zero-compute cold-cloud audit (`lab` ffbef80), the
  ten-year swing beat reading (`lab` eb2fea8), the zero-compute single-setting circulation attribution (`lab`
  ae2de85), and cold-cloud Step 2 (`lab` 2e467e1: opt-in identity-default CM1 `series-lab` patches 14 and 15 for
  Morrison and stock non-electrified NSSL two-moment ice) all landed on `lab`. Whether the Open Moon's design runs
  take the physics' step (`NDYNSTEP` 1) ahead of re-judging the corrected damping and nonlocal boundary layer at
  full light, how the design run treats cold cloud, and when cold-cloud Step 3 Earth-against-lunar CM1
  radiative–convective equilibrium runs start stay open with the author.
- Two pieces of machine work are approved beyond the pause on the GCM's runs (the author's word of 10 December
  2026). The first is one run of the GCM: the run without the cold cloud's factors repeated with the dynamics on
  the physics' step (`NDYNSTEP` 1), ten model years at the shield's full light under the fitted table, about 30 to
  45 minutes and 2.9 GB, with its predictions fixed beforehand; it tests the reading of the ten-year swing and
  shows what the three settings of 30 November do without the model's ten-year clock. The second is Step 3 of the
  cold cloud's plan: CM1's Earth-against-Moon pair in radiative-convective equilibrium under Morrison and under
  stock NSSL, about 8 to 16 hours at 8 threads and 10 to 15 GB, its case specification and rules committed before
  any production run. Every other run of the GCM stays paused.
- Every run of the Open Moon's GCM steps the dynamics by the physics' step from 10 December 2026 (`NDYNSTEP` 1,
  patch 22, the fix of defect A14; the author's decision of 10 December 2026), on the ground of the clock test, in
  which the fix removed the ten-year swing in five of six readings (`lab` 111d430). The setting stands on the
  study's `design_corrected`, the Open Moon's own configuration (`lab` fa9996b), while the general default, the
  Earth control and the two cases kept as the chain Terluna ran keep PlaSim's step. Two further pieces of work are
  approved with it (the author's word of the same day): the baseline configuration repeated on the physics' step
  at the shield's full light, ten model years at about 30 minutes and 2.7 GB, and a reading without a model run
  that passes the runs' own columns through the reference radiation model, within 30 minutes of machine time.
  Every other run of the GCM stays paused.
- Two further pieces of work are approved (the author's word of 10 December 2026), after the baseline under the
  common clock and the clear sky's reading. The first is two runs of the GCM, the two decisions of 30 November
  apart under the physics' step: the corrected damping alone and the nonlocal boundary layer alone on the baseline
  of `fixed_dyn`, ten model years each at the shield's full light, about 31 minutes and 2.7 GB each, with their
  predictions fixed beforehand. They settle which of the two cools the configuration by 3.3 K and dries the middle
  air, and so which belongs in the design run. The second, with no model run, is a ledger of the curved air's
  longwave escape on the cooled column of the run with the three settings, at most about 46 minutes on 6 threads,
  to show whether the escape falls as patch 07's scaling with the fourth power of temperature makes it. Every
  other run of the GCM stays paused.
- The nonlocal boundary layer stays in the Open Moon's design run at full light (the author's decision of 10
  December 2026; `lab` 6e7ce46, section 37 of the gap series): alone it leaves the baseline within 0.5 K in year
  10, with the baseline's rain, middle air, cells and response kept.
- The form of the Open Moon's damping is sized before it is chosen (the author's decision of 10 December 2026).
  The corrected damping of 30 November, with the horizontal diffusion at its stated times, cools the configuration
  by 1.9 K alone and 2.8 K beside the nonlocal layer in ten years at full light, drying the middle air and
  strengthening the cells. Two runs are approved to size it: patch 23's conversion with the diffusion at ten times
  its stated times, alone and with the nonlocal layer, ten model years each under the physics' step, about 35
  minutes and 2.7 GB each. The choice among that form, PlaSim's conversion with defect A15 standing, and the
  decision of 30 November as it is follows their reading. Every other run of the GCM stays paused.
- The lab makes its own curved-air table, for each world from its own tools, and reads no file from Terluna for it
  (the author's direction of 10 December 2026). A first port of the ledger's builder, agreed the same day, rebuilt
  the Open Moon runs' table from Terluna's ledger of 19 October on a column at 301.0 K and read three of Terluna's
  files from the lab's store; that arrangement is set aside as a dependence the lab is to hold none of, and the
  port stays unmerged until it is finished. The work approved: numba joins the lab's environment (numba 0.68.1
  with llvmlite 0.50.0, installed on both machines with NumPy unchanged), since the sky model's solver needs it
  for the sunlight half; the rest of the builder, the runner of the middle atmosphere's cases and the world as an
  input come into the lab; the lab computes the Open Moon's table itself and compares it with Terluna's within a
  tolerance fixed beforehand, never byte for byte; and the three files leave the manifest. About an hour of
  machine time on 6 threads is stated for it. The runs of 10 December stand as made under Terluna's table, a table
  of the lab's own differs from it within the tolerance, and a run of the GCM under the lab's table waits on the
  author's word.
- The choice of the damping's form is held until a finer grid has been read (the author's decision of 10 December
  2026). At T21 the Open Moon's climate at full light moves 2.5 K with the horizontal diffusion's times between
  ten times their statement and the statement itself, and the stated times alone give a spectrum's tail like the
  Earth control's, so the coarse grid itself may be the limit. A test at T42 is approved at full length, to run
  unattended overnight with little agent work: the three forms (the stated times, ten times, 27.32 times) with the
  nonlocal layer under the physics' step, ten model years each from one common spin-up after a cold start, with a
  timing test first. By the sizing from records it takes about 3.6 hours for the spin-up and 6.7 hours for the
  three runs, within a factor of two, and about 50 GB (`lab/design/gcm_finer_grid.md`). Where the three T42 forms
  agree, their climate is the reference that the T21 forms are set beside. Every other run of the GCM stays
  paused.
- The Open Moon's damping keeps the form decided on 30 November: patch 23's conversion with the horizontal
  diffusion at its stated times and the top friction at 546.4 and 2,732 days (the author's decision of 11 December
  2026, which ends the hold of 10 December). The grounds are three readings that agree: the stated times alone
  keep a spectral tail free of marks at T21 and at T42; they damp the smallest wave as strongly, against its
  turnover, as the Earth control's times do (1.4 to 1.6 beside 1.4 to 1.7); and each of the three forms at T42
  shows the dry middle air and the strong cells that the stated times gave at T21 (`lab` 69b6a10;
  `lab/design/gap_series.md`, sections 37, 39 and 40). The study's `design_corrected` already states this form
  with the nonlocal boundary layer and the physics' step, so no file changes. The cost is stated with the
  decision: at the shield's full light the configuration stands 2.8 K below its partner under PlaSim's conversion
  in year 10 at T21 and still cools, so the design temperature of 300.3 K lies well beyond the reach of sunlight
  alone, and how the design climate is warmed is the open question that follows.
- The design configuration is run to its settled state on the coarse grid, in two runs side by side (the author's
  directions of 11 December 2026). The first continues `nofactors_dyn` from the end of its year 10 at the shield's
  full light, with the cold cloud's factors at 1. The second takes the same start with the factors switched on as
  the lab's earlier design runs held them, its one change, so that the two differ by the factors alone. Each runs
  at T21 in yearly segments by an unattended chain, until a criterion of settling fixed beforehand holds over 20
  model years or a ceiling of 150 further model years is reached. The cost stated: on 8 processes each, about 1.75
  minutes a model year, one to three hours for 40 to 100 model years, at most about 4.4 hours at the ceiling and
  up to 40 GB a run. The finer grid is left out of these runs.
- The two full-light continuations ended on 11 December 2026: with the six ice factors at 1 the surface averaged
  288.59 K over years 31–160 while none of the 131 windows satisfied both trend bounds, whereas with those factors
  on years 49–68 satisfied both bounds at 288.42 K while lowering rain by 16% and both absorbed sunlight and outgoing
  infrared by about 18 W/m² at equal age, giving the two samples different standing under the original test.
- Three follow-up investigations proceeded from those stored climates at 400 ppm carbon dioxide (11 December 2026,
  recorded in section 41 of the gap series and `lab/design/settled_climate.md`). They traced the temperature swings
  through circulation, moisture, and energy budgets alongside the model clocks; compared both CM1 cloud schemes
  against the GCM at matched sea temperature to separate solar and infrared effects of cover and ice optics while
  checking lunar NSSL's heat budget; and estimated two-band ground-cover reflectance effects from the climate, rock
  distribution, and plausible soil and plant reflectances.
- Three further process checks ran on 11 December 2026 at 400 ppm carbon dioxide with the ice path and
  particle-radius factors at one (`lab/design/open_moon_budgets.md`). The checks replayed years 71 and 118 from saved
  states for full process-resolved water budgets, compared both radiation schemes on individual cloud columns beside
  per-step lunar NSSL microphysics budgets at two time-step ceilings, and ran three ten-year uniform-albedo tests
  plus dynamic mapped-soil and vegetation comparisons whose surface choices remain open.
- Paired trials on 11 December 2026 (`lab/design/open_moon_trials.md`) tested an optional NSSL condensate-retention
  repair over a 60-day energy budget, a gradual mixed-phase cloud relation against both NSSL and Morrison, and fixed
  wet/dry-reflectance soil and vegetation maps started from two cooler climate states, all at full illumination,
  400 ppm carbon dioxide, and unit ice factors.
- Following the finding that scalar transport left rain mass in cells with negative particle counts, the 12 December
  2026 trials (`lab/design/open_moon_transport.md`) tested joint transport and mixing of mass and number in lunar CM1
  for conservation and equilibrium beside separate optical-area predictions for cloud ice and falling snow on fresh
  columns, with unit ice multipliers, 400 ppm carbon dioxide, and existing land maps.
- The second 12 December 2026 full-light study (`lab/design/open_moon_columns.md`) tested diagnostic in-cloud
  condensate predictions and joint CM1 transport across multiple horizontal spacings, time steps, and sea
  temperatures, and ran global continuations with the revised cloud treatments over the 50 m slab ocean under 400 ppm
  carbon dioxide, unit ice factors, and 0.20 bare land reflectance. Those runs retained the earlier run for
  comparison, applied the original settling test, and separated local temperature shifts from annual global means.
- The work of closing the gap between the GCM and CM1 is this project's. Terluna carries the gap as a range in its
  own studies and runs no further work toward closure (Terluna's decision of 9 November 2026).
- MITgcm stayed outside the lab by the decision of 9 November 2026 (`lab/design/gap_series.md` records the assessment
  placing it later as the lab's ocean) until the 13 December 2026 sea comparison reopened the ocean branch below.
- The Open Moon's seas took priority in the full-light comparison on 13 December 2026, reopening the ocean part of
  the November assessment to distinguish fresh, brackish, and saline water in freezing and density calculations and
  to compare the 50 m reference against 15 m and column-resolved mixing. Heat, water, and momentum were coupled
  between ExoPlaSim and MITgcm on the basin geometry—using Terluna's ocean studies as comparisons—to measure diurnal,
  basin, and global shifts ahead of cloud, land-reflectance, and settling reassessments at full light, 400 ppm carbon
  dioxide, and unit cloud ice factors.
- On 13 December 2026, the sea comparison was limited to the initial adjustment (`lab/design/open_moon_seas.md` and
  `lab/validation/open_moon_seas.json`), reusing completed controls beside paired two-year runs with and without
  circulation (both with seawater at practical salinity 35 in South Pole–Aitken and fresh water elsewhere) and three
  one-year perturbations in year 62 for clouds and biological crust from the coupled year-61 state. Heat storage
  above and below 243 m is tracked separately, simulations run on the compute machine, the separate CM1 thermodynamic
  precision trial is suspended, and multidecadal cycle searches wait for a specific question and stopping criterion.
- That paired sea comparison completed on 13 December 2026 (`lab/design/open_moon_seas.md`,
  `lab/validation/open_moon_seas.json`, `lab/design/gap_series.md` section 46). In year 62, basin circulation
  narrowed local water temperature range from 4.31 to 2.88 K while widening local land range from 16.83 to 18.53 K,
  cooled the global surface from 284.09 to 281.81 K, and sent +36.44 W/m² per unit wet area into water below 243 m
  (64.3% in the large near-side basin and 20.7% in South Pole–Aitken) from the cold 277.65 K initial deep profile,
  leaving early cooling mixed with initial-profile adjustment. Seawater in South Pole–Aitken left that basin
  0.82 K warmer (285.16 against 284.34 K) and raised the global mean by 0.12 K relative to the circulating
  freshwater control, while year-62 perturbations moved global surface temperature to 282.276 K under the revised
  cloud water estimate, 281.880 K under dark biological crust, and 281.636 K under pale crust.
- Halving the initial temperature contrast across the 243 m interface in the large near-side basin raised the
  volume mean below it by 2.14 K. With the same atmosphere, upper water and salinity, the warmer start reduced
  second-year deep heat uptake in that basin from 57.58 to 46.29 W/m² with currents, while the global cooling
  relative to isolated columns changed from 2.28 to 2.24 K (13 December 2026, lab study
  `lab/design/open_moon_deep_water.md`).
- Primary climate reports use kelvin (K) for temperatures and differences. Source files retain their native units.
  The full-light comparison from the warmer deep start covered years 61 and 62 with each of two estimates of
  cloud water supplied to radiation. In the second year, estimating cloud water from ascent raised the global
  surface mean by 1.03 K in both ocean modes. With either estimate, the global surface averaged 2.24 K cooler
  with currents than with isolated columns. In the circulating runs, heat uptake below 243 m per unit water
  area was still 32.22 W/m² with the reference estimate and 30.21 W/m² with the ascent estimate. The 2.24 K
  difference measures early adjustment, while the longer 50 m slab means describe separate climates
  (`lab/design/open_moon_cloud_seas.md`, 13 December 2026).
- On 13 December 2026 the lab concluded this series of Open Moon ocean comparisons. The lab retains the
  Open Moon as a test case for model development, including the comparison between the global climate model
  ExoPlaSim and Cloud Model 1 (CM1). The ocean guide (`lab/design/ocean_models.md` on the lab branch)
  draws on the paired runs, freshwater ice budgets and regional heat transport in sections 46–50 of
  `lab/design/gap_series.md`. Further work on the world's settled climate, individual seas, regional climates,
  hydrology and atlas belongs to Terluna. The lab resumes the broader comparison across worlds in block 4.
- On 14 December 2026 the lab closed its comparison with Arnscheidt, Wordsworth and Ding (2019) as a
  qualified reproduction. The saturated vapour density experiment passed the four numerical comparisons
  with the agreed allowances for escape. The printed wind equations and the published figures still imply
  different loss rates. The ideal gas baseline and the lab's defaults remain unchanged.
- If a separate paper on low-gravity waterworlds follows from the study, its first part will compare the
  published calculations with the lab's reproduction and account for the discrepancies. Its second part
  will explain what can be inferred about the worlds themselves, which processes set the limits on liquid
  oceans and atmospheric survival, and where the evidence still permits different outcomes. This prospective
  paper has a narrower subject than the ensemble paper (14 December 2026).
- The lab's work runs in the five blocks of "The sequence", in that order (11 November 2026).
- The machinery of the lab's stages 3 to 7 is built as a thin path first, the least of each stage that runs one GCM
  run and one CM1 box under the lab's own bookkeeping, and widened afterwards (11 November 2026).
- The waterworld twin of the gap's series takes the Moon's 29.5-day solar day and the Open Moon's air at 1.2 atm
  (11 November 2026).
- Sunlight taken at the Earth–Moon barycentre's distance is an idealisation of the scenario as run, stated in its
  set-up, and stays outside the count of defects. The lab offers the Moon's monthly swing in sunlight as an option
  that a study switches on or off (11 November 2026).
- A study states the heights of its GCM's levels near the ground, and the lab also offers a rule that places them
  for a world automatically, as an option beside the stated heights (11 November 2026). The rule is still to be
  designed.
- The lab's writer counts the night's twilight once by default (`twilight_counted_once`, patch 16 of the lab's
  ExoPlaSim series, defect log C21). The double count is a bookkeeping fault, in which the clear-sky diagnostic's
  pass changes the model's state, where the released model's diagnostic leaves it alone, so the fix restores the
  released behaviour; it departs from the rule that fixes enter opt-in for that reason. The twilight's clear share,
  a change of physics, stays opt-in (16 November 2026).
- The lab's writer writes the wind at 10 m by default (`wind_10m`, patch 17 of the lab's ExoPlaSim series). A
  diagnostic that leaves the run's state as it was gives the Earth control's test nothing to gate, so it departs
  from the opt-in rule; it adds about 2 MB of output a model year at T21, which the waves and lakes downstream read
  (16 November 2026).
- A11, CM1's MM5 surface layer writing its roughness lengths from unset memory over land, counts as the seventh
  defect in the released codes, by the paper's rule for its count, the defects on the lunar runs' paths, under which
  A10's output fault counts as well. The paper takes it in its next revision, after the author's reading of the
  present draft, so that the draft under reading stays as it is (16 November 2026).
- The Open Moon's study counts its level heights at Terluna's 51 km, which returns Terluna's fifteen levels, so
  that the lab's runs compare with Terluna's on the same levels (11 November 2026).
- The registry warns of a GCM run whose lowest level stands above the tested range: 10% over the highest
  lowest-level height that the lab or Terluna has run, today the Open Moon's fifteen levels, which puts the warning
  at about 345 m. **Provisional, and held with low confidence** (11 November 2026): it is taken for now and is to be
  revisited when the automatic rule is designed. A test against the boundary layer's depth was weighed and set
  aside. That depth grows with the scale height as gravity falls, so the released ten levels stand at about 15% of
  it on Earth (142 m of about 1 km) and on the Open Moon (882 m of about 6 km) alike, at the same surface humidity,
  and a share that passes Earth's released levels passes the Moon's as well; Earth's levels serve Earth through
  the tuning of the model's physics on them. The lifting condensation level of the scenario's surface air, which
  gives about 6 km for the Open Moon as Terluna's CM1 boxes do, is noted as an estimate of the depth for the rule's
  design, in which Terluna's fifteen levels put the lowest level at about 5% of it.
- The yardstick of the gap is tested before either model's convection changes again (17 November 2026). A review of
  that day by reading (`agents/gap_alternatives/` on the lab's research drive, with the lead's corrections) found the
  two ways of coupling a CM1 box to the GCM further apart than the two models: under the GCM's imposed ascent Terluna's
  sea box rains about 0.2 mm/day after midnight, and making its own ascent by the damped gravity wave it rains
  1.6–1.7, against the GCM's 1.21, so the night gap on which Terluna's redesigns of the convection rested depends on
  the coupling. Two steps follow at once. Four offline readings of Terluna's existing output run beside the ports
  (`agents/gap_readings/`; under 4.5 four-thread hours, no model runs): rain conditioned on the column's saturation
  and its lower-tropospheric buoyancy across every coupling, the sub-cloud layer's budget in both couplings, the
  relaxation time's bound from the grid with a check for grid-point storms, and the ratio of the air's radiative
  cooling aloft and below. And CM1's port 5, the damped gravity wave, comes next, ahead of ExoPlaSim's ports 7 to 10,
  built so that a case states its reference column and coupling length and so that a weak-temperature-gradient
  coupling can join it, for three sea boxes that test the couplings' consistency once the lab's stage 3 runs them.
- Two lines of code move beside each other on branches of `lab`, each in a worktree of its own (18 November 2026):
  the weak-temperature-gradient coupling of CM1's series, beside the damped gravity wave of patch 10, and the thin
  path of block 2 that builds CM1, writes a site box's case and runs it in segments under the lab's bookkeeping. Test
  runs serve the work; the boxes that test the couplings, and every other full run, wait for the author's word.
- A trigger for the GCM's convection on the lower troposphere's buoyancy is studied offline, on existing output, after
  a review of Terluna's history of triggers and closures shows that it repeats none of the efforts that failed there
  (18 November 2026). The readings of 17 November found the GCM's rain picking up at a buoyancy of −7.5 to −8.6 K,
  where CM1's and Earth's pick up near nil (`lab/design/gap_series.md`, section 3).
- The simplified Betts–Miller scheme's relaxation test runs at 10 h, inside the grid's bound of about 11 h at T21 and
  near the 12 h that gravity's similarity gives (18 November 2026).
- CM1's count of its nudging windows after a restart (defect log A12) is fixed in a patch of the lab's CM1 series of
  its own, which leaves CM1 as released at its default and which the lab's case writer turns on by default, since it
  makes a restarted run follow the run it continues, as the twilight's single count restores a run's own bookkeeping.
  A12 counts as the eighth defect in the released codes, on the lunar runs' path, since Terluna's boxes ran in
  restarted segments; the paper takes it in its next revision with A11 (18 November 2026).
- The trigger on the lower troposphere's buoyancy is set aside (18 November 2026). Offline it shuts all of the GCM's
  deep convection, the afternoon's with the night's, since no record of the GCM's reaches Earth's onset, the failure of
  Terluna's closure (c); the GCM's buoyancy is set by its state, a boundary layer whose lowest level stands 4–7 K above
  its mean in θe beneath a warm free troposphere (`agents/trigger_study/` and `agents/subcloud_check/` on the lab's
  research drive).
- A driver that replays the GCM's own physics in one column under the GCM's own forcing is built in a third worktree
  (`lab-column`, 18 November 2026), with the diagnostic that writes the forcing, so that PlaSim's vertical mixing
  (defect log B32) can be tested in minutes under the forcing CM1's boxes receive; the replay is checked before any
  test reads it, and the two-year rerun that writes a settled climate's forcing and the mixing tests wait for the
  author's word.
- The boxes that test the couplings are forced by Terluna's present design climate, the corrected run on the turned
  geography (`A28R_301k_design_l15_snow_s938_turned_refit_precession`, read in place as test input, its forty settled
  years 10–49), at the sites carried with the ground when the Moon turned (18 November 2026). The test asks whether the
  couplings agree with themselves under a given forcing, so the lab's own design run, which block 3 makes, is left for
  the cases that study the Moon's climate; Terluna's planned run on the atlas round's final surface may take the
  place of the present one once it exists.
- CM1's simple boundary layer divides its tendencies by the air's density by default in the lab's CM1 cases
  (`physics.pbl_per_mass`, patch 01 of the lab's series), since the registry's A9 requires the fix wherever that
  scheme runs; it departs from the rule that fixes enter opt-in for that reason (18 November 2026).
- The boxes that test the couplings write their three-dimensional fields once a day and keep their newest two
  restarts, which brings a box's output under 3 GB from about 24 GB with fields every three hours and every restart
  kept (29 November 2026). Their runs still wait for the author's word.
- Whether Terluna's segmented boxes wrote a record between a restart and the next radiation call (defect log A13) is
  checked offline on their existing output, a matter of minutes, and on its result rests whether the paper counts A13
  (29 November 2026).
- ExoPlaSim's two clocks (defect log A14) are fixed in a patch of the lab's ExoPlaSim series that leaves the released
  model's behaviour at its default. A two-year run, 0.3–0.7 four-thread hours, sizes the fix's effect at the author's
  word, and the paper counts A14 once that effect is known (29 November 2026).
- The column's mixing tests of B32 read a forcing run of a few lunar days of the lab's GCM, started from the settled
  state of Terluna's design run at year 49 with patch 21's output on, in place of a two-year rerun from a cold start;
  by the two-year run's rate it takes under a quarter of a four-thread hour, at the author's word (29 November 2026).
- Those mixing tests ran on 30 November 2026 on the warm forcing run (`lab` c11d524,
  `lab/validation/column_mixing.json`): with PlaSim's mixing lengths halved, stretched by the gravity ratio or its
  square root, or the diffusion's wind floor at 0.1 m/s, no variant closes half of the gap to Terluna's turned sea
  box in the night's mixed depth or in the vapour's fall, the mark set beforehand for proposing a GCM run. Read by
  one rule, CM1's four sea boxes stand on both sides of the GCM in that depth, 3.2 to 6.5 km around 4.3 km, while
  every box keeps a smaller vapour fall and a smaller excess of the lowest level's θe over its boundary layer's. A
  GCM run with the lengths changed is therefore set aside. The nonlocal boundary layer that Terluna tested in single
  columns, Holtslag and Boville's profile with YSU's entrainment, is written as patch 24 of the lab's ExoPlaSim
  series, off by default, and tested in the column first against the two measures every box shares; a GCM run, about
  30 minutes for ten model years on the compute machine, follows if the column meets the mark (30 November 2026).
- That scheme is patch 24 of the lab's ExoPlaSim series since 30 November 2026, off by default (`lab` 8a877ab, from
  0a35218; `NPBL`, registry `exoplasim-nonlocal-layer-constants`): Terluna's scheme of October, Holtslag and
  Boville's profile with the explicit entrainment of Hong, Noh and Dudhia, with the lab's switches of its two
  fluxes. In the column of PlaSim's physics at the turned sea site (`lab/validation/column_nonlocal.json`, rules
  fixed beforehand) every variant met the mark: the scheme whole closes 85% of the night's gap to Terluna's turned
  sea box in the vapour's fall from 0.3 to 6.3 km and 90% in the lowest level's excess. By day it carries both
  measures past that box's, the morning's lowest level 2.8 g/kg drier than CM1's, and leaves seven of the replay
  check's fourteen day quantities outside their tolerances; the land site's unchanged column broke the replay check
  and was left unread. The mark being met, the GCM run with the scheme beside a baseline followed on the compute
  machine the same day (`lab` ee09958, from 076b1bc; `lab/validation/gcm_nonlocal.json`): ten model years with the
  scheme whole beside the twin runs' `base`, from one restart on one build and four processes, under PlaSim's
  conversion of the damping times. A first year on the build of 24 patches with the scheme off gave `base`'s year 1
  byte for byte. Over years 6 to 10 the scheme leaves the global surface temperature, the net radiation at the top
  and the column vapour within the baseline's noise and raises the cloud cover by 0.016. At the turned sea site it
  meets the column's mark, closing 71% of the night's gap to Terluna's turned CM1 box in the vapour's fall and 63%
  in the lowest level's excess, and the column's morning drying stays away. Its boundary layer stands 1.0 to 2.1 km
  deeper than that box's in every quarter, B_L moves by 0.9 K of 12 K, and the land site's afternoon rain halves.
  Open with the author: whether the scheme becomes a setting of the Open Moon's runs, with what rule for the day's
  depth or what levels below 3 km, and under which damping once A15 is settled; and the registry's proposed
  threshold of 10% in gravity.
- Three indirect studies of 30 November 2026 read the night's gap over the sea without a model run (`lab` 17f29f4,
  from c24a288; `lab/validation/gap_indirect.json`, `lab/design/gap_series.md` section 4). In pressure the mixed
  depth and the night's share of rain lie inside the range of CM1's own four boxes, and the vapour's fall and the
  lowest level's excess survive. PlaSim's diffusion mixes at K/(w* h) of 0.017 against 0.090 in CM1's box and 0.075
  in the nonlocal scheme. The budgets close on the large-scale term: the boxes under imposed ascent stand 4 to 7 K
  below their nudging target aloft, the DGW box holds it, and the top friction cuts the night's import of heat by
  53 W/m² while condensation rises by 42 W/m². Titan's observed winds side with weak dissipation aloft, by the
  sources read. So the mixing inside the boundary layer leans to CM1 and patch 24, and the night's depth and rain
  wait on the coupling. The coupling boxes take the budget and the box-less-target readings at no machine cost.
  Open with the author: CM1's own Earth cases as a benchmark, about 2 to 3 hours on 8 threads after half a day of
  set-up, and the reference box's night at a 2 km grid, about 2 hours.
- How the nonlocal scheme's overshoot by day weighs against its mark by night is decided once its GCM run beside a
  baseline has reported (30 November 2026). The run has reported, above: the column's overshoot by day stays away
  in the coupled run, and the day's cost is the layer's depth and a land site's afternoon rain.
- The top friction of the Open Moon's GCM stays as weak as it has acted, stated openly: with patch 23's fix on, its
  times on the top two levels are stated at 546 and 2,732 days in place of 20 and 100, on the condition that
  Titan's observations concur (30 November 2026). By the sources read they do in direction: models of Titan reach
  its observed winds only under weak dissipation aloft, and one group names its top damping layers as a sink of
  angular momentum (`lab/design/gap_series.md`, section 4); a second source on the same point refused the reader
  and stands as a search summary. With the Earth control's reading of the diffusion, the corrected damping for the
  Open Moon is therefore the fix on, the diffusion at its stated times and the friction at those two times, the
  run already made, 0.58 K cooler than the baseline. It is the damping under which the design climate is locked
  again, and the friction's want of an anchor on the Moon is stated wherever the rain's timing over the sea is read.
- The nonlocal boundary layer, patch 24, becomes a setting of the Open Moon's runs, with the corrected damping
  above (30 November 2026). The Open Moon's study states both; the model's defaults stay as released, each patch
  off. The configuration is checked by one run to its level before the design climate is locked again, and the
  scheme's deeper layer by day, a land site's halved afternoon rain and levels below 3 km stay on its list of tests.
- The design climate is locked again near 300 K, the author's present choice of target, under the corrected damping
  and with the nonlocal boundary layer, and the lab's series first takes the four parts of the design run's physics
  it lacks: the equinox's regression (port 7), the cold cloud's factors (port 8), Terluna's snow edits and the
  depth test in pascals as an option beside the share of the surface pressure (30 November 2026). Each part comes as
  the earlier ports did, one at a time by a subagent, off by default with identity at the default, and reviewed
  before it joins the lab; a run from Terluna's state with all four on then shows whether the lab's GCM holds
  Terluna's climate, and the relock's passes follow at the author's word.
- The Open Moon's study states the two decisions on a run of its own, `design_corrected`, whose whole change from
  `design` is the conversion of the damping times, the top friction's 546.4 and 2,732 days and the nonlocal
  boundary layer; the lab's writer gained `top_friction_days` for the friction, and the model's defaults, `design`
  and the cases forced from it keep what they had (`lab` 0d7b3ec, from d4689a2 and 83766a2). One run of thirty model
  years checked the configuration (`lab/validation/open_moon_corrected.json`): no abort; 304.4 K over years 26 to
  30, still rising 0.31 K across them under a net gain of 0.68 W/m², 0.71 K below the baseline's 305.1 K with 7.7%
  less rain. The line the rules had fixed for the feedback gave none, and by the twin runs' feedback of 1.4 to 1.7
  W/m² per kelvin, taken in an amendment after the readings were seen, the run heads for about 304.8 K, which puts
  the sunlight scale for 301 K at 0.908 to 0.913 where the design run has 0.938, an estimate. At the turned sea
  site after midnight the run closes 104% and 73% of the gap to CM1's turned box in the vapour's fall and the lowest
  level's excess over years 6 to 10, and 44% and 47% over years 26 to 30, short of one half in the later, warmer and
  moister period. Its largest wind rises to 82% of the advective limit by year 28, and its kinetic spectrum keeps
  the stated diffusion's cut. Open with the author: a run on to its level before the design climate is locked
  again; how the night's shares of years 26 to 30 weigh on the scheme's place; and the wind's rise.
- The coupling test's five boxes ran on the compute machine on 30 November 2026 (`lab` from 0cf529d;
  `lab/validation/coupling_boxes.json`; `lab/design/gap_series.md`, section 5), with no abort, in 4.2 hours. The
  imposed box repeats Terluna's turned box. The couplings part: the wave against the imposed box's own mean returns
  neither its ascent nor its rain, the two forms of a box's own ascent differ, and every box that makes its own
  ascent dries through its four solar days, its rain falling toward nil, unsettled. The imposed box stands 4.8 and
  6.3 K below its nudging target aloft by night while the others hold theirs within 0.4 K, so that split belongs to
  the coupling. After midnight every box keeps a smaller vapour's fall and excess than the GCM under every
  coupling; the depth, B_L and the rain follow the coupling. Through the runs the processor stood at 95 to 96 °C,
  its designed ceiling, which the author accepts as it is. Open with the author: longer runs of the boxes that make
  their own ascent, about 1.4 hours for four more solar days on 8 threads; whether the weak-temperature-gradient
  box's absence of rain is a fault of patch 11 or a dry state; and the coupling against which the gap is read,
  since none of the five holds both the GCM's air and its water. A reading of patch 11 on 1 December 2026 found no
  fault (research drive, `agents/coupling_boxes/wtg_check/`): rebuilt from the box's domain means, the formula gives
  the recorded wind, its sign at 37,978 of 37,988 level-intervals and its size at a median ratio of 0.999. The
  coupling holds the box within 0.05 K of the GCM's column, a profile under which CM1 raises no deep convection,
  where the imposed box, when it rains, stands 5 to 9 K below that column at 20 to 70 km; descent then balances
  the radiative cooling and dries the box. So the dry state belongs to the set-up, and it places the gap aloft: the
  two models differ by 5 to 9 K in the upper air that convection keeps. Left open by the reading: why the box
  stayed dry on days 12 and 13, when its air saturated at 8 to 12 km as the wave box's did before that box rained;
  the stratification's floor, a hundredth of the 1 K/km recalled from the literature; and a test of moist CM1
  under the coupling.
- The GCM's closure was read on Earth on 1 December 2026, where ERA5 gives the entrainment of raining tropical air
  (`lab/validation/earth_convection.json`; `lab/design/gap_series.md`, section 6; `lab` 7f1e0f4). The Earth
  control of 30 November had run with Kuo's scheme, so it ran once more with the simplified Betts–Miller scheme of
  the Open Moon's runs at the lab's defaults, the pair differing in `rainmod_namelist` alone (17.4 minutes on 4
  processes). Over sea points within 20° of the equator raining at least 5 mm/day in years 6 to 10, Palmer and
  Singh's zero-buoyancy diagnostic reads −0.051 per km under Betts–Miller and −0.007 under Kuo at 850 to 500 hPa,
  against the 0.15 to 0.4 per km of their ERA5 analysis, literature values read in the dilution report. By the rule
  written before any output was read the closure is implicated: PlaSim's raining tropics keep a nearly undiluted
  adiabat on Earth under either scheme, as the lunar runs do. The Betts–Miller run's air stands 3.1, 5.8 and 8.4 K
  above the zero-buoyancy state at ERA5's fit at 571, 440 and 319 hPa, the size of the 5 to 9 K that separate the
  two models aloft on the Moon, and the scheme's one-step parcel on ten levels is 2 to 4 K warmer than a finely
  integrated one. Limits: ten levels, a cold-start climate still warming, one realization of each run, a
  zero-buoyancy state taken at the model's humidity of 0.70 where ERA5's columns hold about 0.83, and no
  reanalysis data handled. Proposed next, each awaiting the author's word: the Earth control with `parcel_mixing`
  at ERA5's 1.27 per e-folding and at the two ends of its range, with `mixing_steps` above 1, and on fifteen
  levels, about 17 minutes a run; and CM1's side of the test, the two benchmarks on hold.
- The scheme's parcel mixing was then read on Earth the same day, in four runs of the Betts–Miller Earth control
  that differ from it in `EPS_BM` and `NSUB_BM` alone (`lab/validation/earth_convection_mixing.json`;
  `lab/design/gap_series.md`, section 7; `lab` 550b0fe). With four mixing steps a layer, the runs at 2.1 and at 3.29
  per e-folding of pressure, the mode and the upper end of the ERA5 analysis, read 0.212 and 0.273 per km at 850 to
  500 hPa, inside ERA5's 0.15 to 0.4; the run at ERA5's fit of 1.27 is split, its median at 0.170 and its mean
  column at 0.135 per km; and the fit on one step reads 0.107, below the range. The raining air's excess over the
  zero-buoyancy state at ERA5's fit falls from the undiluted run's 3.1 to 8.4 K between 571 and 319 hPa to 0.9 to
  2.0 K at the fit and 0.2 to 0.6 K at 2.1. Against the undiluted run over years 6 to 10, the three rates on four
  steps cost 2.5, 4.4 and 6.2 K at the surface, 14 to 26 kg/m² of the 66.5 kg/m² of column vapour and 0.28 to 0.55
  mm/day of rain, under first-run calibrations and in climates still warming from a cold start, and at 2.1 the
  run's global means lie near the Kuo control's. The step count moves the reading as much as the rate does, four
  steps adding 0.063 per km at the fit, so a rate has its meaning only with its steps, and the layer's humidity
  holds at the scheme's 0.7 where ERA5's columns hold about 0.83. Proposed next, each awaiting the author's word:
  on Earth, 8 and 16 steps at 1.27 and 2.1, the reference humidity, and runs long enough to settle the climate,
  about 22 minutes for four ten-year runs side by side; and a lunar run with the mixing on, which tests whether
  the GCM's upper air then moves toward CM1's. The Earth control comes before the lunar run, by this plan's own
  order, and the control itself stands far from the observed Earth (next entry).
- The Earth control's warmth was read on 2 December 2026 from its existing output, with no new run (research
  drive, `agents/earth_warmth/report.md`). Over years 6 to 10 the Kuo control stands at 295.9 K, about 8 K above
  the observed Earth, and still gains 1.87 W/m² at the top. One cause is established by the files. Given the Sun
  as a spectrum file (`NSTARFILE` 1), ExoPlaSim's `solarini` lays its reference blackbody on PlaSim's own grid
  from 316 nm and integrates it over the file's wavelengths from 200 nm, so the Rayleigh coefficient comes to
  0.2738 for the unfiltered Sun, where PlaSim's Earth value is 1.0 and consistent grids give 0.930; the run
  prints the value, and the same arithmetic on its star file returns it to 15 digits. This is the cause in the
  code of defect B16, which the defect log had laid to the filtered Sun's missing ultraviolet (0.214 on the Open
  Moon). The Open Moon's runs state `RAYSCALE` 2.237, fitted against the line-by-line reference with the low
  coefficient inside the fit (`plasim_shortwave.py`, `RCOEFF_PER_RAYSCALE`), so the calibration makes up the
  coefficient there. The Earth control runs at the identity calibration, `RAYSCALE` 1, and its clear sky reflects
  about 18 W/m² too little by Rayleigh scattering, 8 to 16 W/m² in all sky. In year 1, at 288.9 K, the run gains
  13.0 W/m² more than the observed Earth, 7.0 W/m² through sunlight and 5.9 W/m² through infrared; that the
  coefficient makes most of the 8 K is an inference a run would test. The infrared share belongs to the released
  model's own balance on ten levels, with a slab sea that carries no heat and sea ice that falls from 18.6 to
  8.8 million km² in ten years, and CO2 at 400 ppm adds 0.6 to 1.5 W/m². The lab has made no Earth run of the
  released configuration (stage 8), and its planned comparison passes the star file to both runs, which would
  share the coefficient.
- Two runs of 2 December 2026 sized that cause (`lab/validation/earth_control_warmth.json`; defect log B16;
  `lab` 2ed9ba8). The control with `RAYSCALE` 3.6522, which restores a coefficient of 1.000, holds 290.81 K over
  years 6 to 10 where the control held 295.85 K, so the coefficient made 5.04 K, 64% of the control's excess over
  288 K, and the corrected run absorbs 239.5 W/m² of sunlight against the observed 240.9. The control without a
  star file, at 360 ppm of CO2 and 1,367 W/m², holds 291.23 K, a first reading of the released model's Earth in
  the lab. Both still warm by 0.18 to 0.19 K a year, toward an estimated 291.2 to 292.0 K. The 2.8 to 3.2 K that
  remain lie in the infrared budget of the model as released on ten levels, which at 288.0 K emits 233.1 W/m²
  against the observed 240.1; the corrected runs also hold 37 to 38 kg/m² of vapour against the observed 25,
  3.3 mm/day of rain against 2.7, a tropical sea 4.2 K above PlaSim's own file and more sea ice than its
  climatology, the marks of a slab sea that carries no heat. Limits: ten levels, ten years from a cold start, one
  realization of each run, observed values as literature values. B16 now gives the cause in the code and proposes
  a repair with no patch written: an Earth-like control states `RAYSCALE` as the reciprocal of the coefficient
  `solarini` prints for its star file, and a later patch behind a switch evaluates the blackbody on the
  wavelengths it is integrated over, which gives 0.930 for the Sun and calls for a new fit of the Open Moon's
  `RAYSCALE`.
- Earth-like controls state `RAYSCALE` as the reciprocal of the coefficient `solarini` computes for their star
  file, 3.6522 for the lab's Sun (the author's decision, 2 December 2026): a control at `RAYSCALE` 1 under a star
  file stands 5 K from the model's own Earth, too far to test a fix against the observed one. The Open Moon's
  fitted scale stays as it is until a patch repairs `solarini`. The convection runs of the entries above are made
  again on the corrected control, with and without the parcel's mixing, and read against the observed Earth at
  the surface and aloft (the author's word, the same day).
- Both were done on 2 December 2026 (`lab` 2c37b10, with a test repaired in 6455b6e, at which `make check` passes
  on the compute machine; the merge's own statement of a pass was wrong by that one test, which runs only where an
  ExoPlaSim build exists). The Earth control's scenario states `sunlight.rayleigh_scale = 3.6522`, which a first
  run writes in `RAYSCALE`; a later run takes its calibrations' scale. On the corrected control the simplified
  Betts–Miller scheme ran without its parcel mixing and at 1.27, 2.1 and 3.29 per e-folding on four steps
  (`lab/validation/earth_convection_corrected.json`; `lab/design/gap_series.md`, section 8). Over years 6 to 10,
  against an observed 288 K, 25 kg/m² of vapour and 2.7 mm/day of rain: the corrected run under Kuo's scheme
  holds 290.8 K, 36.3 kg/m² and 3.23 mm/day; the undiluted Betts–Miller run 295.8 K, 52.6 kg/m² and 3.99 mm/day,
  farther from the observed Earth than Kuo's on every quantity read; and the three mixing rates 291.5, 289.8 and
  288.1 K with 37.0, 32.6 and 29.4 kg/m² and 3.52, 3.42 and 3.31 mm/day. The runs at 2.1 and 3.29 lie inside
  ERA5's 0.15 to 0.4 per km of entrainment (0.227 and 0.295 in the median), the fit of 1.27 stays split, and
  Kuo's reads −0.046. Between 571 and 319 hPa the raining air's excess over the zero-buoyancy state at ERA5's fit
  falls from the undiluted run's 3.8 to 8.5 K to 0.0 to 0.8 K at 2.1. The run at 2.1 is nearly settled at 289.8 K
  and stands nearer the observed Earth than Kuo's in surface temperature, vapour, outgoing infrared and tropical
  sea temperature, while every Betts–Miller run rains more than Kuo's and the two stronger rates hold more sea
  ice (27.9 and 32.9 million km² against an observed 20.9); the run at 3.29 is still cooling with growing ice.
  By the gate of this plan, which measures a fix against the released model, each setting leaves Kuo's 2σ range
  on eight or nine of nine quantities, so the scheme stays a switch that is off for Earth as far as ten years
  show. Limits: ten levels, ten years from a cold start, one realization of each run, a slab sea that carries no
  heat, observed and ERA5 values as literature values. Awaiting the author's decision: the gate has no clause for
  a setting that leaves the released model's range toward the observed Earth, as 2.1 and 3.29 do. Proposed with
  it: thirty-year runs under Kuo and at 2.1 and 3.29, about 66 minutes side by side, for settled climates and a
  σ from a settled run; 8 and 16 steps at 2.1 and a reference humidity nearer ERA5's 0.83, about 22 minutes; and
  then the lunar run with the mixing on.
- Noted as a candidate on 2 December 2026, to be sized once the lunar run with the parcel's mixing has shown how
  much of the gap remains: a regional CM1 run, one domain of 1,000 to 1,500 km over the Near-side Sea and its
  coasts that takes the GCM at its edges alone and makes its own winds within, as a middle ground between the
  boxes, whose night rain and depth follow the coupling chosen, and a run of the whole Moon. By the boxes'
  timings a domain 1,150 km square, 36 boxes at 6 km, would take about a day and a half of the compute machine
  for four lunar days, and CM1 would need a patch that feeds it changing conditions at its edges, whose size is
  unassessed. Weighed beside it and set aside for now: CM1 over the whole Moon, about 1,000 boxes at 6 km and
  beyond the machine's memory, or a belt at 12 km in several days, on a flat grid since CM1 has no spherical one
  (to be confirmed in its documentation), with the settled climate still the GCM's; a wide equatorial ring, which
  is Terluna's two-dimensional ring of the equator made three-dimensional and left free; and the GCM at T42,
  about 4 hours for ten model years, which needs the Moon's surface files at that resolution. No work on any of
  them starts before the author's word.
- The Earth runs were settled and the mixing was read on the Moon on 2 December 2026 (`lab` e611a2b;
  `lab/validation/earth_convection_settled.json` and `moon_parcel_mixing.json`; `lab/design/gap_series.md`,
  sections 9 and 10).
  - **Earth, years 21 to 30 of thirty.** The corrected control holds 291.88 K under Kuo's scheme, 290.25 K with
    the parcel's mixing at 2.1 per e-folding and 288.17 K at 3.29, against an observed 288 K, each with a trend
    under 0.02 K a year; column vapour 38.6, 33.6 and 29.4 kg/m² against 25; rain 3.31, 3.47 and 3.32 mm/day
    against 2.7; tropical sea 304.5, 302.5 and 301.0 K against 299.6; sea ice 20.5, 26.3 and 32.6 million km²
    against 20.9. The mixing runs keep 0.226 and 0.295 per km of entrainment, inside ERA5's range. By the gate's
    second clause each rate moves the surface temperature, the vapour and the tropical sea toward the observed
    Earth and the sea ice away, with the rain and the cloud cover away at 2.1 and the absorbed sunlight and the
    outgoing infrared away at 3.29. The case is mixed, so its acceptance is the author's and stays open. Settled,
    Kuo's run stands 3.9 K above the observed Earth, 1.1 K more than its ten years showed.
  - **The Moon.** A twin of the twin runs' `base`, changed in the mixing alone (2.1 on four steps), reads 1.76
    per e-folding at σ 0.85 to 0.5 where the base reads −0.60, and its raining air stands 0.5 to 0.8 K above the
    zero-buoyancy state where the base stands 3.8 to 6.3 K above it. Relative to each profile's lowest level the
    mixing closes 0.45 to 0.51 of the gap to CM1's raining box between 20 and 70 km; in absolute temperature it
    closes 0.05 to 0.08, because the twin's surface warms by 3.26 K and warms twice as fast as the base, under
    0.043 less cloud cover and 6.7 W/m² more absorbed sunlight. The cloud cover answers the mixing with opposite
    signs on the two worlds: on Earth the same setting cooled the surface by 6.0 K under 0.033 more cloud. By
    night the vapour's fall and the lowest level's excess move away from the boxes (6.30 to 8.50 g/kg and 5.91 to
    8.35 K), and the night's share of rain stays within the noise. Limits: one realization of ten years from
    Terluna's year 49, both runs still warming, a base that already stands 4 to 6 K above the climate that forced
    the boxes, and Terluna's calibrations, fitted with an undiluted parcel.
  - **Open with the author:** the acceptance of a mixing rate on Earth; why the lunar cloud cover falls with the
    mixing, which a reading of the two runs' cloud by level and latitude would take up with no new run; and a
    lunar comparison on one surface climate, which needs the calibrations refitted with the mixing on, a pass of
    the fixpoint of about three hours, and boxes forced from that run.
- The cloud's answer to the mixing was read on both worlds the same day, from the existing runs (`lab` 635ea50;
  `lab/validation/moon_mixing_cloud.json`; `lab/design/gap_series.md`, section 11). On the Moon the cover falls
  by 0.043 over years 6 to 10, at 57 to 97 km and at 6 to 11 km, on the day side, and the cloud's effect supplies
  6.71 of the 6.72 W/m² of added absorbed sunlight; four fifths of that gain stands within the first lunar day,
  while the surface is under a kelvin warmer, so the warming comes through cloud and starts ahead of the surface.
  On Earth the cover rises by 0.032 as low cloud at one level near the surface (σ 0.924) in the quiet tropics,
  present within the first thirty days, with none of the rise over the growing ice. On both worlds the mixing
  dries the free air, by 0.09 to 0.14 of relative humidity from σ 0.32 to 0.89 on the Moon, and `mkclouds` turns
  that into less stratiform cover by its rule ((rh − rcrit)/(1 − rcrit))² with rcrit = max(0.85, σ, 1 − σ). The
  worlds part in the low cloud: Earth's lies beneath the dried air and grows, the Moon's lies inside it and
  shrinks. The cover rules hold PlaSim's constants, and Terluna's fitted calibrations act on the clear sky, whose
  absorbed sunlight changes by 0.01 W/m², so no fitted calibration sets the lunar sign. Two Earth-shaped values
  in the path stay untested: the critical humidity laid on σ, which reads 0.954 to 0.994 through the lowest 2.6 km
  of the lunar air, and the level sets, ten on Earth and fifteen on the Moon. Limits: one realization of each
  run, the lunar pair still warming, lunar records that are means over 71.5 hours, and a mechanism read from the
  code and the output with no run that varies a threshold. Proposed, awaiting the author's word: the lunar pair
  with the critical humidity of the seven lowest layers laid by height, and the Earth pair on fifteen levels,
  about 35 minutes each pair.
- Both pairs ran on 2 December 2026, four runs of ten model years, with a cross-check from CM1's five coupling
  boxes (`lab` 673aabc; `lab/validation/cloud_threshold_and_levels.json`; `lab/design/gap_series.md`, section 12).
  - **The Moon, critical humidity by height.** The low group took PlaSim's rule at each layer's height in Earth's
    air: 0.85 from σ 0.855 to 0.954, then 0.857 and 0.961, where the rule on σ gives 0.855 to 0.994. The mixing
    still lowers the cover by 0.043, and the run with mixing absorbs 7.4 W/m² more sunlight and is 3.5 K warmer,
    beside 6.7 W/m² and 3.3 K on PlaSim's thresholds, so the lunar sign belongs to the dry free air. The lower
    thresholds add shallow cloud between 1.2 and 6.3 km, most over the sea (a cover below σ 0.92 of 0.036 against
    0.020), which shrinks with the mixing as the layer above it does, and they cool the undiluted run by 0.38 K
    under 1.40 W/m² less absorbed sunlight.
  - **Earth on the Moon's fifteen levels.** The low cloud still rises with the mixing, by 0.046 against 0.073 on
    ten levels, which clears the level set of the sign. The size of the answer follows the level set: the surface
    cools by 1.9 K where ten levels gave 6.0 K, and the absorbed sunlight falls by 0.9 W/m² where it fell by 9.3,
    over years 6 to 10 of runs that still warm by 0.4 K a year. The entrainment diagnostic reads −0.069 and 0.226
    per km, as on ten levels.
  - **CM1.** The five boxes hold no cloud below 3 km at any of their 472 outputs, and their lowest cloud stands at
    5.3 km, at 10.0 km in the box that rained, so they lie nearest the runs on PlaSim's own thresholds. At 6 km a
    box counts cloud only where a whole grid point holds it, so a shallow layer narrower than that escapes the
    count.
  - **What follows.** PlaSim's thresholds on σ stay in the lunar runs, and the lunar fixpoint with the mixing on
    keeps its place among the proposals. The gate's reading of section 9 weighed the mixing's cooling on ten
    levels, where its size belongs in part to the level set.
  - **Decided the same day.** The two proposed entries stand in the defect log as B46, the critical humidity laid
    on σ, and B47, the ten levels' single layer for the low cloud (`lab` 7b083d4). The fifteen-level Earth pair's
    continuation to year 30, about 90 minutes for the two runs side by side, is held. The next machine time is
    meant for a CM1 box on a finer grid, provided the results in hand favour one.
  - **The cross-check, qualified.** Surface air at the boxes' 62% to 71% humidity saturates on lifting at 4.4 to
    6.2 km under the Moon's gravity, where Earth's gives 0.7 to 1.0 km, by a parcel calculation recorded in
    section 12. Cloud's absence below 3 km follows from that lifting and reads little about the GCM's
    thresholds. The box that rained holds its lowest cloud at 9.3 km, about 4 km above its saturation level, and
    whether a 6 km grid lifts surface air that far is untested, which is the question a finer grid takes up.
- The raining sea box ran on a 2 km grid the same day, through its first lunar daytime (`lab` bcdc801;
  `lab/validation/fine_grid_box.json`; `lab/design/gap_series.md`, section 13). The study `open-moon-fine-grid`
  adds one case to the coupling study, `sea_imposed_2km`, changed in the grid alone: 96 × 96 columns of 2 km over
  the same 192 km square, at a third of the time step. Its 15 model days took 2.52 hours on 16 threads, about
  10 minutes a model day, and were read against the 6 km box over the same hours.
  - **Cloud.** On either grid no output holds cloud within 1.5 km of the level at which the surface air
    saturates, 4.8 km at 6 km and 5.3 km at 2 km, or any cloud below 12 km. The rain is equal, 0.138 mm/day, and
    falls from layer cloud above 20 km.
  - **Lifting.** The 2 km grid resolves the boundary layer's overturning and carries 44 W/m² of vapour on its
    resolved motion at 1 km, where the 6 km grid carries 20. Above the mixed layer, 1.1 to 2.2 km deep, the boxes
    agree: a layer whose relative humidity falls to 0.43 near 2.5 km keeps the surface air some 3 km short of its
    saturation level. Between the grids the air from 4 to 12 km stays within 0.2 g/kg and 0.1 K, and the
    temperature profile's shape between 20 and 70 km agrees within 0.2 K.
  - **What the stretch covers.** Neither box convects from its lower air before sunset. The first deep
    convection opens after sunset with its cloud at 12.7 km on both grids, about 7 km above the surface air's
    saturation level, in air at a relative humidity of 0.88. Across this stretch the 6 km grid's width is cleared
    as the cause of the missing low cloud; the settled afternoons, in which the 6 km box rains from cloud at
    9.3 km upward, lie outside it. Each box is one realization in its first lunar daytime.
  - **Open with the author:** the 2 km box, paused at day 15, continued to day 45, about 5.0 hours on 16 threads,
    which reaches the second afternoon, where the 6 km box convects. The reading of the 6 km box's solar days
    2 to 4 followed the same day and is the next entry.
- The 6 km box's solar days 2 to 4 were read the same day for the air its cloud condenses from (`lab` 0e679be;
  `lab/validation/cloud_origin_box.json`; `lab/design/gap_series.md`, section 14). The reading used the existing
  run under rules fixed before its fields were read, and no model ran.
  - **Verdict.** The cloud condenses from moist air aloft, by three marks that agree: the level at which air
    lifted from each height saturates, the equivalent potential temperature and total water of the cloudy
    updraughts' bases, and the depth to which ascent reaches under them. The afternoon cloud with a base below
    15 km, at 10.9 km in the median, condenses from air between about 6 and 10 km, and 7 of its 238 columns root
    in the mixed layer. The cloud above 15 km condenses from air within about 3 km under its own base.
  - **Why the surface air stays below.** A parcel from the lowest level saturates at 4.7 km and stays colder
    than its surroundings up to 9.3 km, under an inhibition of 63 J/kg, the kinetic energy of an ascent of
    11 m/s, where the box's largest ascent below 5 km is 1.85 m/s. Parcels from 8 to 10 km stand under 2 to
    7 J/kg, within reach of the 2.0 m/s the box holds at those heights.
  - **The forcing's part.** The advection imposed on the box from the GCM's circulation (patch 17) supplies 0.18
    of the 0.24 g/kg per day by which the layer from 8 to 12 km moistens through the mornings, and it dries the
    air at 1 km by 1.5 to 2.1 g/kg per day. The height of this box's cloud therefore follows the forcing imposed
    on it, and as a check on the GCM's low cloud the box depends to that extent on the GCM (interpretation).
  - **Limits and figures made exact.** The run is one realization on a 6 km grid with fields one Earth day
    apart, 12 and 13 of them under the two classes' verdicts. A minor share of mixed-layer air in the low cloud
    stays open: the share reads 0.20 in the median, and 0.50 from equivalent potential temperature alone. The
    readings of the forcing were chosen after the marks were read. Cloud below 15 km is common in the settled
    afternoons, in 118 of 177 outputs, at 11.8 km in the median and 9.3 km at the least, and those afternoons
    rain 3.65 mm/day where the whole solar days average 1.16.
  - **Followed the same day** by the reading of the study's other four sea boxes, the next entry, which also
    states what becomes of the repeats proposed here.
- The coupling study's other four sea boxes were read by the same rules the same day, and the line of readings on
  the boxes' cloud stops there (`lab` d9c2633; `lab/validation/cloud_origin_other_boxes.json`;
  `lab/design/gap_series.md`, section 14). No model ran.
  - **Verdicts.** The box coupled to its own mean (`sea_dgw_self`) and the box coupled to the GCM's air
    (`sea_dgw`) read moist air aloft, the second on a narrow margin that turns on the thresholds. The box at the
    Moon's radius (`sea_dgw_planet`) is undecided on 39 columns of one afternoon, and the weak-temperature-gradient
    box (`sea_wtg`) holds layer cloud alone. Of the 267 low-class columns in the three coupled boxes that convect,
    none roots in the mixed layer.
  - **Across the five boxes.** The lowest afternoon cloud stands at, or up to 2.2 km above, the level where the
    least lift saturates the air, between 5.7 and 11.8 km, while the surface air saturates between 4.2 and 5.6 km.
    The imposed table moistens the layer from 8 to 12 km alike in each box, by 0.27 to 0.30 g/kg per day, and each
    coupling's own ascent sets the height of the humid layer that the cloud follows.
  - **What the lab takes from the line.** Under lunar gravity the absence of cloud below about 4 to 6 km reads
    the gravity and the air's humidity. Above that, a box's cloud base follows its forcing, and each box takes its
    table from the GCM's run, so the boxes test the GCM's low cloud only as far as their forcing is independent of
    the GCM (interpretation). A 2 km grid leaves the first daytime's cloud and rain as the 6 km grid has them.
  - **Where the line stops.** An investigation earns its machine time by moving the lab along (the author's
    direction of 2 December 2026). The repeats with a tracer or with the moistening removed, the 2 km box's
    continuation and a further budget reading explain the boxes further and settle no step of this plan, so each
    stays a noted candidate in section 14, and the work returns to block 3, the first simulations. One observation
    is kept for whoever next relies on a coupled box's vapour budget: two of CM1's budget labels track the
    ascent's term with opposite signs, and the code that fills them needs a reading first.
  - **Open with the author:** the acceptance of a mixing rate on Earth, which decides the convection setting of
    the Open Moon's design run and its refits. Two tests of that rate followed the same day, the next entry.
- Two tests of the parcel's mixing rate ran the same day, one from the side of what the rate changes and one from
  the side of what sets it (`lab` 24a2e95; `lab/design/gap_series.md`, sections 12 and 15;
  `lab/validation/earth_fifteen_levels_settled.json` and `cm1_rcemip_dilution.json`).
  - **The fifteen-level Earth pair, continued to year 30.** The two runs took 77 and 81 minutes side by side.
    Over years 21 to 30 the mixing at 2.1 per e-folding cools the fifteen-level Earth by 0.54 K, 0.09 of the
    6.03 K by which it cooled the ten-level control, so by rules fixed beforehand the ten-level cooling belongs
    mostly to the level set (B47); the verdict is provisional while the mixing run warms by 0.04 K a year. The
    diagnostic reads the same dilution on both level sets, 0.215 and 0.226 per km, inside ERA5's range.
  - **The fifteen-level Earth itself.** Both runs settle 11 K above the observed surface, at 299.69 K undiluted
    and 299.15 K with the mixing, with 0.6 to 0.7 million km² of sea ice against 20.9 and half the ten-level
    runs' cloud cover at the lowest levels, where the critical humidity laid on σ reaches 0.954 to 0.994 (B46).
    In year 10 they already stood 9 to 11 K above the observed surface, which the entry on their first ten years
    left unsaid. Kuo's scheme has no run on fifteen levels and the ten-level undiluted run stopped at year 10
    while it warmed by 0.37 K a year, so the warmth's shares between the level set and the undiluted
    Betts–Miller scheme are unseparated.
  - **CM1's published Earth runs.** After a rights review, CM1's entries in RCEMIP (Wing et al. 2018, 2020; runs
    by G. H. Bryan; hosted by DKRZ) were read through the lab's inversion code with no model run. CM1 reads 0.497
    per km at 1 km on 74 levels, 0.450 on 146 levels and 0.519 at 200 m, against ERA5's 0.15 to 0.4, so it
    dilutes beyond the range on Earth and the finer grid raises the rate; seventeen other cloud-resolving entries
    of the same experiment read 0.08 to 0.43, each below CM1. The lunar boxes' 0.6 to 1.0 per km therefore serves
    as an upper bound on the GCM's mixing (interpretation). One domain-mean column for each run stands beside
    ERA5's raining columns, and the layer's bounds move the 1 km reading from 0.39 to 0.65 per km. The 55 files
    taken, 96 MB, stay outside Git, since the dataset's README leaves redistribution unaddressed.
  - **What the tests say of the rate.** Earth's surface temperature chooses no rate on either level set, and CM1
    bounds the rate from above. The evidence that remains is the dilution observed on Earth, 1.23 to 3.29 per
    e-folding with its mode at 2.1, which the GCM's own storms reproduce at a setting of 2.1 on both level sets.
  - **Decided on 3 December 2026.** The parcel's mixing takes 2.1 per e-folding as its central value, with the
    range 1.23 to 3.29 stated beside it, on the evidence of the dilution observed on Earth. Two Earth runs go
    ahead to separate the level set from the scheme in the fifteen-level Earth's warmth: Kuo's scheme on fifteen
    levels for thirty years, and the ten-level undiluted run continued to year 30. Side by side they take about
    two hours at the fifteen-level pair's own pace of four minutes a model year. They bear on whether the
    Betts–Miller scheme passes Earth apart from the ten levels' low-cloud layer, and so on the scheme of the
    Open Moon's design run.
  - **Open with the author:** the notice of use that RCEMIP's README asks each user to send through its form.
- The two Earth runs separated the level set from the scheme on 3 December 2026 (`lab` 1b1d97a;
  `lab/validation/earth_level_set_and_scheme.json`; `lab/design/gap_series.md`, section 12). Kuo's scheme on
  fifteen levels ran its thirty years in 96 minutes, and the ten-level undiluted run reached year 30 in 40.
  - **Surface temperature, years 21 to 30, against an observed 288.0 K.** Kuo's scheme holds 291.88 K on ten
    levels and 294.33 K on fifteen. The undiluted Betts–Miller scheme holds 297.58 K on ten levels, still warming
    by 0.04 K a year, and 299.69 K on fifteen. With the mixing at 2.1 it holds 290.25 K on ten levels and
    299.15 K on fifteen.
  - **Shares.** The scheme warms Earth by 5.7 K on ten levels and by 5.4 K on fifteen; the level set warms it by
    2.4 K under Kuo's scheme and by 2.1 K under the undiluted scheme. By rules fixed beforehand, 0.71 of the
    fifteen-level Earth's 7.81 K over the released configuration belongs to the scheme and 0.29 to the level
    set, provisionally while the ten-level undiluted run drifts.
  - **The scheme against Earth.** The undiluted scheme moves eight of the gate's nine quantities away from the
    observed Earth on each level set, and its cloud reflects 6.0 to 6.7 W/m² less sunlight than the cloud under
    Kuo's scheme, a loss whose cause is unread. With the mixing at 2.1 the scheme stands 1.6 K below Kuo's run on
    ten levels and 4.8 K above it on fifteen, so its agreement with the Earth control on ten levels rests on the
    single low layer's answer to the mixing (B47). As it stands the scheme fails the Earth gate apart from that
    layer (interpretation). In the lab the scheme is an option under test and the GCM's writer keeps Kuo's
    scheme by default, so no lab run rests on it yet; Terluna's design climate uses it under its calibrations.
  - **Open with the author:** whether the scheme can be finished before the Open Moon's design run takes it. Two
    steps would tell: a reading of where the Betts–Miller runs lose the cloud that Kuo's runs hold, with no
    model run; and an Earth run with the scheme's reference humidity raised from 0.7 toward the observed 0.83,
    thirty years on ten levels in about 45 minutes, on the untested reading that a column relaxed toward 0.7
    stays under the cloud rule's threshold of 0.85. The fallback is Kuo's scheme with its night rain repaired.
- The Betts–Miller scheme's lost cloud was read on 3 December 2026, with one new Earth run (`lab` ca6c3ed;
  `lab/validation/earth_bm_cloud_loss.json`; `lab/design/gap_series.md`, section 16).
  - **Where and why.** On ten levels the loss lies between 30° S and 30° N, and ice and snow account for at most
    0.35 of the extra absorbed sunlight. The code leaves no cloud term out. The schemes differ in the humidity
    they hand the cloud rule: the Betts–Miller scheme relaxes a convecting column toward 0.7 of saturation, under
    the rule's critical humidity of 0.85, so its raining columns reach that threshold on 1 to 13% of their days
    where Kuo's reach it on 22 to 78%.
  - **The run.** With the reference humidity at 0.83, the humidity section 6 reads for ERA5's raining layer, the
    ten-level undiluted run settles at 282.32 K, 5.7 K below the observed surface, with a cloud effect of
    −63.61 W/m² against Kuo's −49.52 and sea ice of 55.1 million km² against an observed 20.9. At 0.7 the same
    run holds 297.58 K, 9.6 K above the observed surface. By rules fixed beforehand the humidity target is the
    cause, provisionally while the run at 0.7 still warms.
  - **What it means** (interpretation). Across the two runs 0.13 of reference humidity moves the settled surface
    by 15.3 K, and a straight line places the observed surface near 0.78. The gap between two Earth values, the
    scheme's reference humidity (B42) and the cloud rule's critical humidity (B46), sets the scheme's cloud, on
    the Moon as on Earth. The scheme can be brought to Earth through that entry; with the humidity at its
    observed value the cloud rule forms too much cloud, so the same result reads as a fault of the threshold.
  - **Decided on 3 December 2026.** The reference humidity is fitted on Earth, a calibration, and the pairing
    stands in the defect log as B48 (`lab` 7c22409). The caution on the ten levels is accepted: their single low
    layer answers the mixing too strongly (B47), so a pass there needs confirming on a level set with more low
    layers.
- The reference humidity was fitted on Earth the same day (`lab` cc57a1c;
  `lab/validation/earth_bm_humidity_fit.json`; `lab/design/gap_series.md`, section 17): four runs of thirty years
  on the ten levels, at 0.74 and 0.78 with the undiluted parcel and with the mixing at 2.1, in 80 to 85 minutes
  side by side.
  - **The surface.** At 0.78 the control settles at 288.69 K undiluted and at 288.67 K with the mixing, 0.7 K
    above the observed 288.0 K, where Kuo's run stands 3.9 K above it. The reference humidity that holds 288.0 K
    reads 0.785 with the undiluted parcel and 0.806 with the mixing, the second an extrapolation; each is a
    calibration on Earth's ten levels.
  - **The two settings together.** The mixing's cooling shrinks from 7.3 K at 0.70 to 4.5 K at 0.74 and to
    0.02 K at 0.78, and the cover it adds lies in the single low layer (B47). The mixing runs' dilution stays
    inside ERA5's range, 0.23 per km.
  - **The gate.** By the rules no run passes. Near the observed surface each run holds about 32 million km² of
    sea ice against an observed 20.9 and absorbs 232 to 236 W/m² of sunlight against 240.9. Across the nine
    ten-level runs the sea ice follows the settled surface at −3.1 million km² per K, which places 34.6 million
    km² at 288.0 K, so a setting that holds the observed surface keeps those failures whatever the convection.
    Kuo's run holds the observed ice at a surface 3.9 K too warm. The likely cause lies in the control's slab
    sea, which carries no heat toward the poles (interpretation, unread).
  - **Open with the author:** the acceptance of 0.78 with the mixing at 2.1 as the Open Moon's working
    configuration, on terms that set the sea ice and the sunlight it reflects aside as the Earth control's own;
    the fifteen-level Earth pair at 0.78, mixing off and on, about 100 minutes side by side, which reads the fit
    on the level set the design run uses; and an entry for the control's sea ice.
- Runs of the Earth control under an observed sea were sized the same day (`lab` 2d83d1c;
  `lab/validation/fixed_sea_sizing.json`; `lab/design/gap_series.md`, section 18). The acceptance of 0.78 was
  declined because the fit of section 17 was made over a slab sea whose excess ice the fitted value partly
  offsets. With `NOCEAN = 0` and `NICE = 0` the model holds the sea surface temperature and the ice at the
  control's climatology files and leaves the air and the land free, which separates the air's faults from the
  sea's.
  - **The test.** One model year of the ten-level Kuo control, changed in those two entries alone, ran in 104 s
    on 4 processes: the sea's temperature lies within 1.5 × 10⁻⁵ K of the file's field at every record and the
    ice mask agrees in every cell. Neither Terluna nor the lab held such a run or a flux correction. The test
    also places the earlier records' observed ice of 20.9 million km² as a mean over the file's fourteen fields,
    which counts December and January twice; the twelve months give 21.2.
  - **The runs.** Nine runs of fifteen years from a cold start, read over years 6 to 15 since the land's soil
    takes about five years to settle: Kuo's scheme, and the Betts–Miller scheme at reference humidities of 0.70,
    0.74, 0.78 and 0.83 with the undiluted parcel and with the mixing at 2.1. They take about 1.5 hours of
    machine time and 64 GB on the compute machine's disk, where the raw output stays.
  - **The reading.** The fitted reference humidity is the value at which the sea's heat uptake crosses the
    observed net flux, and its distance from section 17's 0.785 and 0.806 measures what the slab's ice put into
    that fit. The marks' observed values were recalled or taken from a search summary, the ERA5 values excepted,
    so each is verified from its source and the rules are committed before any output is read.
  - **The sea's heat.** The heat that the model adds to hold the sea at the files, summed from the south pole,
    gives the transport a real sea would carry at each latitude. Written by month into two surface files and
    read with `NFLUKO = 1`, it becomes the slab's flux correction, a path untested that takes one more slab run
    of thirty years (70 to 85 minutes) and stays undecided.
  - **Decided on 3 December 2026** (the author's decision): the nine runs start, with the observed values
    verified first. A fixed sea leaves the surface's own response and the ice's feedback unread, on one
    realization at T21 and ten levels (B47).
- The nine runs were made and read the same day (`lab` 42565d6; `lab/validation/earth_fixed_sea_rules.json`,
  committed before any output was opened; `lab/validation/earth_fixed_sea.json`; `lab/design/gap_series.md`,
  section 19). They ran in 48.6 and 46.2 minutes and take 66.3 GB on the compute machine.
  - **The gate.** By the rules no setting passes. The mixing run at 0.83 alone holds the sea's heat uptake in
    its band, and it moves the absorbed sunlight, the outgoing infrared, the cloud's shortwave effect, the
    vapour, the rain and the land's surface away from the observed values.
  - **The fit.** The sea's uptake crosses the observed 0.71 W/m² at a reference humidity of 0.797 with the
    undiluted parcel and 0.829 with the mixing at 2.1, each bracketed between the runs at 0.78 and 0.83, and
    0.012 and 0.023 above the slab fit. The slab's excess ice therefore put little into that fit.
  - **The air's infrared.** With the sea at the files the model's clear sky sends 253 to 255 W/m² of infrared to
    space against CERES's 268.1, and the sea under Kuo's scheme takes 7.0 W/m² against the observed 0.71, the
    likely reason the slab control settles 3.9 K too warm (interpretation). A scheme fitted to the sea's balance
    closes it by reflecting 15 to 16 W/m² more sunlight than observed, with both fluxes near 231 W/m² against 240.
    The deficit's cause is unread; B18 names the longwave scheme's too small cooling aloft, found on the Moon, and
    the vapour's excess of 2 to 4 kg/m² and the ten levels' top are the other candidates.
  - **A bias in the earlier cloud readings.** PlaSim writes its clear-sky fluxes as the value at each record's
    step, one instant a day with the lit half over the Pacific, so the cloud's shortwave effect of sections 11,
    16 and 17 reads 4.2 to 4.3 W/m² too strong against CERES. Differences between runs of the same years hold.
  - **The sea's heat.** Under Kuo's scheme the heat that holds the sea at the files implies a northward
    transport of 1.80 PW at 17°N, 1.54 PW at 24°N and −0.66 PW at 30°S, inside the published ranges of 1.5 to
    2.0 and −0.6 to −0.9 PW. Near the fitted Betts–Miller values the southern transport nearly vanishes, so a
    flux correction written there would carry the air's error as much as a sea's transport.
  - **The observed values.** Verification changed four, each far inside its band: the cloud's longwave effect
    27.9 W/m², the vapour 24.9 kg/m², the rain 2.69 mm/day and the land's surface 281.74 K. Ganachaud and Wunsch
    (2000) and Johnson et al. (2016) stay known through the papers that cite them.
  - **Open with the author:** a reading of the clear sky's infrared by latitude and against B18 on the existing
    output, with no run; the clear-sky fluxes as interval means, by a patch of a few lines or one year written
    hourly; three proposed defect-log texts held in the record; the flux-corrected slab run; and the acceptance
    of any setting for the Open Moon, to be taken once the infrared deficit's cause is read.
- The clear sky's infrared deficit was read the same day against the in-house correlated-k model, on existing
  output with no model run and under rules committed beforehand (`lab` ee4dd52;
  `lab/validation/earth_clear_sky_infrared.json`; `lab/design/gap_series.md`, section 20; 46 minutes of machine
  time). Terluna's comparisons of this kind stand on the Moon, and neither project held one on Earth.
  - **The split.** On 737,280 columns of the fixed-sea Kuo run, the longwave scheme holds 2.2 to 3.3 W/m² of the
    13.4 W/m² at the top and the model's state 10.0 to 11.2 W/m²; a Betts–Miller run repeats the split. Inside
    the state's share the vapour column's excess holds 1.5 W/m² and the single top layer 2.2 W/m², and 10.6 to
    11.8 W/m² stay undivided between the model's temperature, the distribution of its vapour and both sides'
    errors, since no observed profile has stood beside the model's.
  - **By height.** The scheme errs on Earth as B18 found on the Moon and at the same size: 27 W/m² of cooling too
    much below σ 0.5 and 24 W/m² too little above. The upper air's temperature and vapour form under that
    misplaced cooling, as each convection setting was fitted under it (interpretation).
  - **A caution on B18's lunar numbers.** The lunar comparison laid out its reference column by a routine that
    reads 3.2 to 12.5 W/m² low on a known Earth column. What that moves in the lunar numbers by layer and in the
    tables fitted from them is unread, and the lab's copy of the fit depends on a Terluna package the lab lacks.
  - **The defect log** gained B49 (the ice's thickness built with Earth's hemispheres and months), B50 (the
    clear sky's infrared deficit) and C29 (the cloud's shortwave effect from clear-sky records of one instant a
    day), with B18's evidence on Earth and the caution (the author's decision of 3 December 2026).
  - **Open with the author:** a correction by height fitted on Earth's columns with one fixed-sea Kuo run under
    it, about 70 minutes of machine time and 7.4 GB, which tests whether the repaired cooling moves the state's
    share and so which repair comes first; the lunar comparison behind B18 read again under the better lay-out,
    under a minute of computing once lunar columns with their heating are at hand; and a reanalysis's zonal
    means of temperature and humidity passed through the same reference, which needs a download and a rights
    review.
- The first two of those steps were taken on 5 December 2026 (the author's decision; `lab` 3ff0906;
  `lab/design/gap_series.md`, sections 21 and 22; `lab/validation/earth_longwave_fit.json`,
  `lab/validation/lunar_longwave_layout.json`), each under rules committed beforehand.
  - **The correction fitted on Earth.** A table for patch 09 (`NLWCORR`) was fitted on the fixed-sea Kuo run's
    columns under the better lay-out, and the run was repeated under it (41 minutes of machine time, 7.5 GB).
    The upper air cools by 7 to 10 K, high cloud grows from 0.22 to 0.36 of the sky, the cloud's longwave effect
    reaches CERES's 27.9 W/m² and its shortwave effect comes within 3.3 W/m², and the sea's heat uptake rises
    from 7.0 to 16.7 W/m².
  - **What it settles.** The state's share of the clear-sky shortfall moves by 1.0 to 1.4 W/m², inside the rules'
    2.5 W/m², so the misplaced cooling holds about a tenth of it and 8.6 to 10.1 W/m² stay unplaced. The
    correction moves the sea's uptake by 9.7 W/m² through cloud, however, so a convection setting fitted before
    the longwave repair stands for the uncorrected scheme alone, the reference humidity's fit of sections 17 and
    19 included. The result points to the longwave repair first, a proposal whose acceptance stays open.
  - **The lunar table takes a refit.** Each of the lab's 32 lunar run folders reads one `lwcorr.dat`, from
    Terluna's refit, whose reference column held 1.3 to 30 times the state's vapour in the four highest layers.
    On a known lunar column that lay-out reads the outgoing infrared 6 to 26 W/m² low, where the better one
    stays within 1.2 W/m². The table therefore takes about 11 W/m² from the Moon's outgoing infrared where a few
    W/m² more are asked for, about 15 W/m² at a fixed state and near 8% of the sunlight the turned design run
    absorbs, before any answer of the climate. The verdict carries the rules' provisional mark, a tenth of the
    effect's size. Terluna's own tables hold the same lay-out.
  - **A table holds near its state.** The Earth table leaves 2.7 W/m² at the top of the state it produced, and
    the lunar table strays by up to 7.4 W/m² in a layer on a run 3.8 K warmer than its fit, so a refit belongs
    with each configuration's own settled years.
  - **The defect log** states both results in B18 and B50, extends A10 to snapshot output, and gains A16: `lwr`
    leaves the surface's reflected infrared with the ground, 9.7 W/m² over the Open Moon's sea.
  - **Open with the author:** the longwave fit brought into the lab as tested code, since the lab's tool stops
    at imports from Terluna; one lunar run under a table refitted on the lab's own columns, 1.4 to 2.1 hours of
    machine time, which reads how far the Moon's climate and upper air move; the sunlight search under the new
    table, two to four such runs, once the configuration is settled; and observed profiles through the same
    reference on Earth, which places the 8.6 to 10.1 W/m² and needs a download after a rights review.
- The longwave fit entered the lab as tested code on 5 December 2026 (the author's decision; `lab` bfb6556;
  `lab/validation/longwave_fit_tool.json`), ahead of one lunar run under a refitted table.
  - **The tool.** Four modules under `python/climate/gcm` run with no import from Terluna: the off-line copy of
    PlaSim's clear-sky longwave for many columns, the reader of the state a run's longwave met at one step, the
    reference column under the better lay-out, and the fit, `python -m climate.gcm.longwave_fit`. The fit takes
    its level set from the run, gives the ground its own term or joins the ground's error to the lowest layer's,
    and writes a calibration that the lab's writer returns byte for byte.
  - **Acceptance.** The copy stands 0.0024 W/m² from the lunar rerun's clear-sky outgoing infrared and 0.007 W/m²
    from the Earth run's in the mean, and the tool returns the Earth table of section 21 within 0.0004 W/m² and
    the lunar errors by layer of section 22 within 0.005 W/m². The full suite passed on the compute machine with
    1,286 tests.
  - **Two lunar tables.** Fitted on the 122,880 columns of the 60 snapshots of `base`'s hourly rerun whose
    humidity is their own step's, each table adds 1.7 W/m² to the outgoing infrared at the fixed state where the
    table in force takes 10.5 to 11.2 W/m² from it, so the air sends 12.5 W/m² more to space over the globe, where
    section 22 estimated about 15 W/m². On six columns the reference's net infrared at the ground stands 1.54 W/m²
    below its line-by-line model in the mean, 0.04 W/m² beyond the bound fixed beforehand, so by that rule the
    lunar run reads the table without the ground's term. The reference's own table was rebuilt from the lab's
    inputs in 14.5 minutes on 16 processes and equals the copied one to rounding.
  - **The lunar run** under that table started the same day: `base`'s inputs with `lwcorr.dat` alone replaced,
    thirty years, 1.4 to 2.1 hours of machine time, read under rules committed beforehand.
  - **Open with the author:** the product's envelope, which is recorded and tested nowhere yet (its evaluation in
    the registry and a reader in the adapter are new lab code); whether a fit takes every column or the cloud-free
    ones, which moves a term by up to 2.2 W/m²; and whether the lab's cache takes the rebuilt reference table.
- The lunar run under the refitted table was read on 6 December 2026 (`lab` 937d81a; `lab/design/gap_series.md`,
  section 23; `lab/validation/lunar_refit_run.json`), under rules committed before its output was opened.
  - **The run.** The twin runs' `base` was repeated from its own start with `lwcorr.dat` alone replaced by the fit
    tool's table without the ground's term. The inputs and the executable agree by hash, and the tool's copy
    returns the run's clear-sky records within 0.006 W/m², so the model applied the table as the copy does. Thirty
    years took 86 minutes on 4 processes and 24.9 GB with the hourly snapshots of year 30.
  - **It settles 15.6 K colder.** Over years 26 to 30 the run stands at 289.5 K where `base` stands at 305.1 K,
    about twice the 7.3 to 8.9 K predicted from 12.5 W/m² over the twin runs' feedback. The vapour column falls
    from 402 to 114 kg/m², the cloud's longwave effect by 8.0 W/m², 5.9 W/m² of it within the first year, and the
    absorbed sunlight by 7.2 W/m². No output holds snow or sea ice.
  - **The table holds over about 4 K.** On the new state the table leaves 10.3 to 10.7 W/m² at the top against a
    bound of 2.5 W/m²: each row scales with its layer's T⁴, the upper levels cooled by 24 to 29 K, and the rows'
    sum moved from +1.7 to −7.1 W/m². That scaling supplied 0.56 W/m² per kelvin of the run's clear-sky response
    of 1.76, where the reference's outgoing infrared changes by 0.64 W/m² per kelvin between the two states, so
    the table's form supplies about half to seven tenths of the lunar GCM's restoring response there, an
    interpretation. A table fitted on the new state would send 10.4 W/m² more to space, so at this sunlight the
    loop of fit and run moves toward colder states.
  - **What it means for earlier runs.** Each lunar run of the lab before this one read the table fitted against
    the low-reading reference, which holds the baseline configuration 15.6 K warmer at one sunlight. A statement
    of the Open Moon's climate from those runs waits on a sunlight search, while paired differences keep the
    standing section 22 gave them.
  - **The sunlight's bound.** A scale of 1.00 gives 1,236 W/m² of the Sun's 1,361 W/m² through the Open Moon's
    shield. This bound applies to the direct beam varied in this search. An earlier wording of this entry
    proposed a search up to a scale of 1.03, beyond that bound, and is withdrawn. By the method of the run's rules
    the scale for 300.3 K is 1.01 to 1.02 with the twin runs' feedback, 0.98 with this run's 0.80 W/m² per kelvin
    and 0.98 by the first year's loss, each an estimate. Under the table in force the baseline configuration
    therefore reaches the design temperature with about 2% of dimming at most, or falls short of it with the array
    removing nothing, where Terluna's design climate holds 300.3 K at scales of 0.930 to 0.936 under a table
    fitted with Terluna's lay-out, as the table that `base` read was.
  - **What followed.** The search for the scale was made the same day on a leaner course (next entry), where the
    correction's form stays open; a second round at the present sunlight (1.6 hours), which would cool the run
    toward freezing surfaces, stays left out.
- The sunlight scale that holds 300.3 K under that table was found on 6 December 2026 (`lab` 3eca1d3;
  `lab/design/gap_series.md`, section 24; `lab/validation/lunar_sunlight_sweep.json`), under rules committed
  before its output was opened.
  - **A leaner course.** Two runs at scales of 0.97 and 1.00 were started as thirty-year runs, paused after two
    model years and ended there: the three runs share a start near 300 K, so their first years state the energy
    balance at the design temperature, and one run corrected at each year's end then confirmed the scale. The
    search took 34 minutes of machine time with the table's test and 19 GB, 15 GB of it one year of hourly
    snapshots, where the two whole runs would have taken about 95 minutes.
  - **The scale.** The first two years place zero net flux at 300.31 K at 0.9910 (0.9891 to 0.9923), the net flux
    rising by 181 W/m² per unit of scale where absorbed sunlight proportional to the scale gives 215. The
    confirming run holds 300.25 and 300.24 K in its years 5 and 6 at 0.9925, 0.75% below the shield's full light,
    with no snow or sea ice. The scale that each year implies rose from 0.990 to 0.995, so the scale is read as
    0.9925 to 0.995, on two held years where a settled run takes five.
  - **The table fails on the held state.** It leaves 6.0 to 6.3 W/m² at the top against a bound of 2.5: between
    305.2 and 300.2 K its rows scaled with T⁴ change their sum by 0.91 W/m² per kelvin where the reference's
    outgoing infrared changes by 0.20, so near the design state a table of this form holds over about 2 K. A table
    fitted on the held state would send 6.1 W/m² more to space, which asks for a scale near 1.03, beyond the bound
    of 1.00. That figure is an estimate with the cloud held, untested by a run, against a reference unread beside
    its line-by-line model on that state; by it the baseline configuration under a table that holds at the design
    state stands below 300.3 K with the array removing nothing.
  - **The rows' scaling.** At the top the scheme's own shortfall against the reference reads 1.7, 3.3 and 3.4 W/m²
    on the three states at 305.2, 300.2 and 289.5 K. Rows held fixed from the first state would therefore leave
    1.6 and 1.7 W/m² at the top of the other two, where the scaled rows leave 6.1 and 10.4, a calculation from the
    three records' sums at the top; by layer it is uncomputed.
  - **A proposed lock-finder.** `lab/design/target_stage.md` (`lab` 904150e) proposes that the lab's target stage
    find a lock within one steered run, in place of secant steps over three or four whole runs: the knob corrected
    after each model year from that year's temperature and net flux, the store's yearly rows and restart states as
    first guess and start, bounds declared with each knob and a verdict of out of reach, a calibration fitted with
    the world held at the target, and the cost stated before the start with one row kept from each search year. It
    estimates a lock at 43 to 49 minutes where the accepted design takes 3.8 to 5 hours, and it finds the thin sea
    of little use on the Open Moon, whose air and vapour hold as much heat as its 50 m sea. The proposal was
    accepted the same day, with its decisions (the decisions list above; `lab` 2005051).
  - **What followed.** The calculation on the correction's form was made the same day (next entry). A second round
    under the table fitted on the held state stays set aside until that form is decided, and which quantity of the
    design moves should 300.3 K lie beyond the bound stays the author's decision.
- The form of the longwave correction was read on three lunar states on 6 December 2026 (`lab` 98e676e;
  `lab/design/gap_series.md`, section 25; `lab/validation/longwave_correction_form.json`), by arithmetic with no
  model run, against a criterion fixed beforehand: 2.5 W/m² in the mean at the top over land and over sea.
  - **At the top, rows held fixed pass.** A table fitted on one of the states at 305.2, 300.2 and 289.5 K and
    applied to the other two leaves 0.02 to 1.91 W/m² with its rows held fixed, and 5.7 to 15.4 W/m² with rows
    scaled with T⁴, the form patch 09 applies; the bound holds up to an exponent of 0.19. Fixed rows add nothing
    to the clear sky's response, where the table in force adds 0.91 W/m² per kelvin between the two warm states.
  - **By layer, neither form holds.** Fixed rows leave 5.8 to 8.7 W/m² in the worst layer of a pair and scaled
    rows 5.7 to 11.3. Fixed rows do worse in the three upper layers, by up to 7.3 W/m², since the scheme's error
    there falls as the air cools, and they pass at the top through layers that offset one another.
  - **The scale's estimate stands under every form.** A table fitted on the 300.2 K state asks for a sunlight
    scale of 1.026, and the 305.2 K rows held fixed for 1.017, both beyond the Open Moon's bound of 1.00, with the
    state and the cloud held and no run behind them.
  - **Limits.** Each state formed in a run under the T⁴ form, so what the model does under fixed rows is unread.
    Beside its line-by-line model on six columns of the warmest state the reference reads the outgoing infrared
    0.8 to 1.5 W/m² high, the size of what fixed rows leave at the top.
  - **What followed.** The first two steps, the same arithmetic on the Earth control and a selectable exponent in
    the model, were made the same day (next entry); the pair of runs at the bound stays open there.
- The Earth reading of the correction's form and the selectable exponent entered the lab on 6 December 2026 (`lab`
  6ed5035 and 32b4d9b; `lab/design/gap_series.md`, section 26;
  `lab/validation/longwave_correction_form_earth.json`; `models/exoplasim/README.md`, patch 27;
  `lab/validation/longwave_exponent_patch.json`).
  - **Earth agrees at the top.** Between the Earth control's two states read under the power lay-out, rows held
    fixed leave at most 0.6 W/m² at the top and the T⁴ form 2.5 to 3.2 W/m². Earth alone would leave the exponent
    open from 0 to 3, so the Moon's three states narrow it to zero. By layer both forms hold within 2.5 W/m² on
    Earth. Within one Earth state the scaling does work by latitude: between 90° S and 60° S fixed rows leave 7.2
    to 7.7 W/m² in the lowest layer where scaled rows leave 3.7 to 4.3. The states lie within 0.9 K at the
    surface, so the reading tests the form chiefly in the upper air.
  - **Patch 27, `NLWCEXP`.** The model reads the power of T/T_ref for the table's rows, an integer from 0 to 4,
    with 4 as the default; the fit tool, the off-line copy and the writer take the same exponent, and the writer
    states the entry only where it differs from 4. Under the build of 27 patches at the default, one stored lunar
    year and one stored Earth year return byte for byte; with the exponent at 0 the off-line copy returns the
    model's clear-sky records within 0.004 W/m² on 122,880 columns. The verification took 8.1 minutes of machine
    time and 16 GB. A fault in the state reader, which had inverted the ground's infrared as a fourth power
    whatever the exponent, was fixed with a test.
  - **What followed.** The pair of runs, the Earth control under fixed rows and the calculation by layer were made
    the same day (next entry).
- The two forms of the longwave table were run in the model, and the errors read by layer against the layer's own
  state, on 6 December 2026 (`lab` 24da3b2 and 6f46f94; `lab/design/gap_series.md`, sections 27 and 28;
  `lab/validation/correction_form_runs.json` and `longwave_correction_by_state.json`), each under rules committed
  beforehand.
  - **At the shield's full light the baseline configuration stays below 300.3 K.** Under a table fitted on the
    held state, two runs at a sunlight scale of 1.00 stand after ten model years at 299.0 K with rows scaled with
    T⁴ and at 298.6 K with rows held fixed, still cooling under −0.5 and −0.7 W/m², and by their own lines head
    for 298.7 and 298.2 K, 1.6 and 2.1 K short. The tenth years imply scales of 1.016 and 1.022 for 300.3 K, where
    the earlier estimate gave 1.02 to 1.03. Each level is an estimate from one run of ten years at T21 in the
    baseline configuration, and no cell holds snow or ice.
  - **The forms.** Each table holds on the state its own run produced, with 0.1 to 1.0 W/m² at the top. The two
    forms share a response of 1.9 W/m² per kelvin near 300 K and differ by 0.45 K in level, so the earlier reading
    that the scaling supplies half or more of the restoring response holds between 305 and 289.5 K under one table
    and fails near the design state under tables fitted there.
  - **Rain and cloud.** Global rain stays at 2.37 to 2.39 mm/day in both runs, beside 2.37 on the held state at
    300.2 K and 2.56 under the earlier table at 305.1 K, and land rain at about 2.6 mm/day; the vapour column
    falls by 11 to 14% and cloud cover from 0.49 to 0.46 to 0.47. Rain fell to 1.64 mm/day only in the run that
    was dimmed to 0.938 under the new table. Terluna's relation between dimming, cooling and rain therefore fails
    to carry over to a cooling that comes from the table at full light.
  - **Earth under fixed rows.** The fixed-sea control holds at the top (−0.02 W/m² over land, −0.60 over sea) and
    leaves 7.5 W/m² in the lowest layer between 90° S and 60° S, where the T⁴ table leaves 4.3, with the polar low
    air about 1 K warmer.
  - **No correction that follows a layer's own state serves.** Forms that scale each row with the layer's
    temperature, its vapour path or both, fitted on two lunar states and tested on the third, all do worse at the
    top than rows held fixed, and none holds the layers; only the two uppermost layers follow their own
    temperature by a steady law, and no form fitted on one world holds on the other. A correction of that kind is
    set aside. The Open Moon's design run takes a table fitted at its own state, and the general route for other
    worlds is a scheme that reads the gas tables.
  - **Cost.** The three runs took 69 minutes of machine time and 46 GB, 6 GB above the stated 40; the load read
    29.1 against the ceiling of 28 for some minutes when another session's job started beside the last reference
    pass.
  - **Under way.** The Open Moon's design configuration (`design_corrected` with the cold cloud's factors) at a
    scale of 1.00 under rows held fixed, started on 6 December 2026 at the author's word: ten model years at most,
    about 30 minutes, then its table's test. The form was taken as rows held fixed for this run, ahead of the
    author's ruling on it.
  - **What followed and what stays open.** The form was ruled the same day: rows held fixed for the Open Moon for
    now, the Earth control keeping its T⁴ table (the decisions list above). A scoping study of a land albedo map
    drawn from Terluna's true-colour ground was started at the author's word, with no machine time, and a draft
    note for Terluna on what the corrected reference does to its dimming was written for the author to send (on
    the lab's research drive, `agents/terluna_note/`). Open with the author: which quantity of the design moves if
    the design configuration also falls short at the shield's full light.
- The gas tables entered the lab as a product on 6 December 2026 (`lab` ddf84c6; `notes/reference_radiation.md`;
  `lab/validation/gas_tables.json`), with the registry's rule on the class of air.
  - **The product.** `python -m worldlab tables build` computes a declared set of nodes from the pinned
    spectroscopic inputs and files them in the store under a key, with a record of the gases, the nodes and their
    range, the sources and a digest. The reference pass and the longwave fit can read a named product, and a fit's
    product then states the tables it rests on. The kernel's files are unchanged byte for byte.
  - **The range.** The pass scans every column before any flux and reports each layer beyond 0.1 Pa to 3.2×10⁵ Pa,
    100 to 375 K or a water fraction of 0.5. A column beyond the range is refused by default and passes under a
    stated override whose justification the fit's product keeps. The two worlds' samples lie wholly inside the
    range.
  - **The registry.** Two entries, placed first, refuse for both three-dimensional models an air whose largest dry
    gas is other than nitrogen or oxygen and an air whose condensable is other than water; the condensable is a
    new optional field of a scenario. ExoPlaSim's run writer now evaluates these two entries before it makes a
    file. The change to the derived quantities gives every CM1 case a new key.
  - **Cost of the tables, measured.** A build of every one of the 2,268 nodes takes about 19 minutes on 16
    processes and 4.9 MB; with this week's 1,683 nodes adopted, under 5 minutes; the part the two worlds use is
    514 nodes. This week's table can be registered as the first instance by one command of about 15 seconds.
  - **In the store.** At the author's word of 6 December 2026 the table rebuilt on 5 December was registered as
    the first product (1,683 nodes, 15 s) and the whole grid built beside it (2,268 nodes, 585 computed in 305.5 s
    on 16 processes, 5 MB), on the compute machine (`lab` fd48137; `lab/validation/gas_tables.json`). Fluxes on 62
    columns of each world agree to the bit through the product and through the cache.
  - **The minor gases.** The registry's third entry on the class of air refuses an air in which nitrogen and
    oxygen together hold less than 0.95 of the dry air, a proposed value kept as data (`lab` 2eea2d1); the five
    seed scenarios stand at 0.990. Noted for later: a surface pressure of several bar has no entry, and a dry run
    of a methane world, Titan's check, would take an override.
- The land's albedo was scoped on 6 December 2026 (`lab` 7ae6104; `lab/design/land_albedo.md`), by reading and
  arithmetic, with no run.
  - **What exists.** Terluna's true-colour ground is a rule set and a display texture in three visible channels,
    called a guess by its own source, on Terluna's design surface; it holds nothing beyond 700 nm, where plants
    reflect three to five times as much. The model reads two band albedos over land, below and above 0.75 µm,
    which a run the lab writes fills with one value.
  - **The size.** By arithmetic on the held run, each 0.01 of land albedo is worth 0.16 to 0.24 K, and published
    class values put the land's mean between 0.13 and 0.24: between 1.6 K warmer and 0.9 K cooler than under 0.2,
    where the shortfall at full light is 1.6 to 2.1 K. The sign rests on the brightness of the dry soils, about
    half the land, whose cover waits on Terluna's biome design.
  - **A defect found on the way (B51).** The Earth control's land is uniform as well: the model reads Earth's
    albedo map and the shortwave leaves it unused under a star file, taking 0.203 over all snow-free land. Its
    effect on the control is uncomputed.
  - **The Earth probe** ran the same day at the author's word (`lab` 3b69cb5; `lab/design/gap_series.md`, section
    30; `lab/validation/earth_land_probe.json`): the fixed-sea control for fifteen model years with the model's
    own map in both band fields, beside its twin. By the criterion fixed beforehand little moves: 0.62 W/m² more
    absorbed sunlight over the globe, 0.32 W/m² more net flux at the top, −0.02 K on the land and 1.7% more land
    rain, with no mark against measurement changing its band. Under those means the land's bands move with
    opposite signs: south of the equator the land absorbs 6.0 to 7.4 W/m² more and takes 11% more rain, and
    between the equator and 30° N it absorbs 4.6 W/m² less and stands 0.67 K colder. The run took 34.7 minutes
    where 26 were stated, the machine being shared.
  - **Decided:** the Earth control keeps its uniform land (the author's decision of 6 December 2026), and its
    calibrations keep the state they were fitted on; the regional reading stays on record under B51.
- The Open Moon's design configuration was run at the shield's full light on 6 December 2026 (`lab` ae80a21;
  `lab/design/gap_series.md`, section 29; `lab/validation/design_at_bound.json`), under rules committed before the
  run started.
  - **The run.** The study's `design_corrected` (the corrected conversion of the damping times, the top friction
    of 546.4 and 2,732 days, the nonlocal boundary layer) with the cold cloud's factors of patch 26 at Terluna's
    values, from the baseline's start, at a sunlight scale of 1.00 under the table of rows held fixed.
  - **It cools through all ten years.** From 300.2 to 291.1 K, still losing 5.9 W/m² at its end, 9.25 K below the
    design temperature, where the baseline under the same table stands at 298.6 K. Rain falls to 1.62 mm/day over
    the globe and 1.70 over land, a third below the baseline's; cloud cover falls from 0.47 to 0.35 while the
    cloud takes 16 W/m² from the balance where the baseline's takes 5. The table holds at the top of that state,
    within 0.3 W/m².
  - **What it shows.** The cold cloud's factors, 6.1, 36.6 and 42.1 on the three upper layers' ice, were fitted in
    Terluna on its climate near 301 K under the earlier table and entered unchanged. The run leaves their share
    unseparated from the other three settings, which the earlier reading puts at 0.7 to 1.2 K. Read so, the
    factors are a calibration of the earlier climate and take a fit of their own before a design run, and the
    cloud's treatment moves the answer by about 10 K.
  - **Cost.** 30 minutes for the run and 17 for its table's test, where 11 were stated, the pass sharing the
    machine with another session's job; 18 GB.
  - **Revised on 10 December 2026.** The run without the factors, in the next entry, places the larger part of the
    drop with the three other settings, and the scoping study after it expects a fit of the factors by Terluna's
    method to return nearly the same numbers.
- The design configuration was run without the cold cloud's factors on 6 December 2026 and read on 10 December
  (`lab` 72db85b; `lab/design/gap_series.md`, section 31; `lab/validation/design_without_factors.json`), under
  rules committed before the run started.
  - **The run.** The inputs of the run above with the six factors left out, so that the three settings of
    `design_corrected` are its one difference from the baseline's run under the same table and the factors its one
    difference from the design run.
  - **The two shares.** It stands at 294.1 K in its tenth year, 4.4 K below the baseline's run and 6.2 K below the
    design temperature, still losing 6.9 W/m² and cooling 1.0 K a year, where the earlier reading of the three
    settings predicted 0.7 to 1.2 K below the baseline. Of the 7.5 K between the design run and the baseline's in
    that year, the three settings' share is 4.4 K and the factors' 3.1 K. Rain over years 9 and 10 is 2.07 mm/day,
    13% below the baseline's, and the factors take it to 1.62.
  - **The shares differ in their course.** The factors' share holds between 3.1 and 3.4 K from year 6 on, the size
    of their reading under the earlier table. The settings' share stays within 0.9 K for six years, as the earlier
    reading gave, and then grows by about 1 K a year.
  - **The event of year 7.** A reading beyond the rules, made after the output was opened, from the stored yearly
    means: the middle troposphere south of 30° S dries, the relative humidity at σ 0.44 between 90° S and 60° S
    falling from 0.42 to 0.09 within two years, so that the clear sky sends 2.5 W/m² more infrared to space in the
    global mean and the cloud's longwave effect falls by 2.2 W/m². The design run shows the same drying a year
    later and the baseline's run none, so the event belongs to the corrected damping, the nonlocal boundary layer
    or the two together. By the yearly means no level's crossing of the ice optics' threshold marks it, and no
    snow or sea ice formed. The reductions hold no wind, so what the circulation did is unread, as is whether the
    dry state lasts.
  - **Cost.** 30.1 minutes and 2.7 GB for the run, as stated. The table's test (17 minutes, 16 GB) was left out by
    the rules' condition, the tenth year standing more than 3 K from the baseline's, so the table's standing on
    this state is unread.
- The scoping study of the cold cloud's factors closed on 6 December 2026 and was read with the run above on 10
  December (`lab` 72db85b; `lab/design/cold_cloud.md`), a reading study without machine time.
  - **What the factors are.** Ratios of the ice path and the crystal radius from two slabs of rising air, the
    Moon's over Earth's, at the ascent at which Earth's slab holds the water of PlaSim's formula. That match is
    the one fitted quantity, and no radiative reference enters.
  - **A remake by Terluna's method is expected to return nearly the same six numbers.** The lab's held state lies
    within 2.1 K of the fitted state at the three layers' bottoms, and Terluna's own remake on a later state moved
    one factor by 11.5% and the rest by under 2.5%. No slab was run for the study.
  - **Where the form fails.** Each factor belongs to a level number while the cold cloud is defined by
    temperature, so a fourth layer that cooled below 235.15 K took ice optics at a factor of 1 beneath a layer at
    42; the layers' bottoms stood 7 to 18 K below their fitted temperatures by year 10, where no slab has been
    run; and the second layer's factor spans 7 to 50 across ascents. With the factors a cloudy cold layer is black
    in the infrared and reflects half the sunlight on it, so the response follows the cover that PlaSim draws,
    which the factors take from 0.22 to 0.06 of the sky at σ 0.12.
  - **Its recommendation, undecided.** No remake by Terluna's method; one run with the gravity ratio alone, 6.04
    on the water path of the five upper levels (30 minutes, 2.7 GB); a design run without factors, with the cold
    cloud's ice at the world's gravity stated as an open defect; a form that follows temperature (2 to 3 weeks of
    work) where that run shows the factor's size to matter; and a reading study of PlaSim's cover for cold cloud.
- Further cold-cloud runs of the GCM stay paused (the author's direction of 10 December 2026). Two zero-compute
  studies ran on 10 December and merged into `lab` (`ffbef80`; `make check` on the compute machine: 1,354 passed,
  5 skipped):
  - **The year 5 to 8 circulation reading** (`lab/design/gap_series.md`, section 32;
    `lab/validation/nofactors_circulation_rules.json` committed before opening wind fields;
    `lab/validation/nofactors_circulation.json`). Across 48 stored raw `MOST` files read on the compute machine
    with zero model runs, `fixed` stays symmetric and superrotating (`S = 1.26–1.30`, high-latitude westerly jets
    `17.1–19.3 m/s` at `±63.7°`, equatorial Hadley center `+0.01°` to `+0.40°`), whereas `nofactors` undergoes a
    full dynamical regime transition across years 6 to 8: the cross-equatorial southern Hadley cell triples
    relative to `fixed` to `−153.2 × 10⁹ kg/s` in year 7 (`φ_{Ψ=0}` shifting to `+15.5° N`), the northern westerly
    jet collapses from `16.38` to `0.84 m/s`, superrotation drops from `1.24` to `0.84` (`ZKE` down `60%`),
    southern transient eddy kinetic energy doubles (`4.2 → 8.4 J/kg`), and eddy northward moisture export out of
    `90° S–30° S` more than doubles (`−0.20 → −0.51 mm/day`). `design` repeats the exact transition one year later
    in year 8. Under the warmer earlier longwave table (`0.938`), the 30-year `design_corrected` run underwent a
    milder version in years 6 to 9 (`90° S–60° S` RH at σ 0.437 falling `0.492 → 0.206`, northern jet staying
    above `13.5 m/s`) and recovered completely by year 12. **Under way at the author's direction of 10 December
    2026:** a zero-compute circulation read on stored earlier-table single-setting runs (`damp_diffusion` and
    `pbl_nonlocal` beside `base`) to attribute the instability between corrected damping and the nonlocal boundary
    layer before deciding whether single-setting runs at full light (~30 minutes and 2.7 GB each) or a `nofactors`
    continuation (~3 minutes a model year) are needed.
  - **Cold-cloud Step 1 zero-compute audit** (`lab/design/cold_cloud_step1.md`;
    `lab/validation/cold_cloud_step1_audit.json`). Part A audits the four 300 K RCEMIP Earth CM1 runs (uncovering
    that CM1 r19.6 exported `eqtset = 2` constant-volume heating rates `1.396×` RRTMG constant-pressure rates;
    multiplying by `cvm/cp` closes column cloud radiative divergence within `0.08 W/m²`), places CM1 in the upper
    quartile of 31 explicit RCEMIP models (`0.568` small-domain anvil cover, `0.240` aggregated, flipping net CRE
    from `+5.57` to `−2.87 W/m²`), compares Morrison (`ptype = 5`) against stock non-electrified NSSL two-moment
    (`ptype = 26/27`, which removes Morrison's `0.3 cm⁻³` anvil ceiling and `250 µm` instant snow dump while
    clamping `re_ice <= 125 µm` inside CM1's single OpenMP build), and computes exact nonspherical gravity
    fall-speed exponents (`1.29×` to `1.82×` extra lunar slowdown over spherical `(B + 1)/3`). Part B audits
    PlaSim's `mkclouds` and `mklsp` diagnostics (defect B20) across `122,880` exact own-step columns and stored
    runs: over `99%` of cold cloud comes from stratiform `mkclouds`, Terluna's factors add `+9.80` to
    `+14.90 W/m²` net warming at held cover, and `σ 0.119` flips to cooling only when cover collapses below
    `0.479×` (reaching `0.374×` in year 1 of `design`), while switching `mkclouds` to ice saturation retains
    `0.71–0.84×` under the year-1 shift and stays net warming. **Under way at the author's direction of 10
    December 2026:** Step 2, opt-in identity-default CM1 `series-lab` patches 14 (Morrison ice switches) and 15
    (stock NSSL gravity and ice switches), 3 to 5 days of code and tests and under 20 minutes of compile and
    `make check` time on the compute machine, with zero climate runs until Step 3 approval; any PlaSim
    `mkclouds`/`mklsp` change waits for Step 3 CM1 RCE results.
  - Open with the author: whether the corrected damping and the nonlocal boundary layer stay in the design run at
    full light, how the design run treats cold cloud, and which design quantity moves where 300.3 K lies beyond
    the shield's light. The land's bracket waits on the design configuration.
- The ten-year swing of the runs that carry the three settings of 30 November was read from stored output and code
  on 10 December 2026, with no model run (`lab` eb2fea8; `lab/design/oscillation.md`;
  `lab/validation/oscillation_hunt.json`, its plan committed before any phase was computed).
  - **The observation.** In the thirty-year run `design_corrected` the circulation event of years 6 to 9 returns
    near years 17 and 27, each time at about half its size: the hemispheres' cells, the jets and the polar
    humidity swing with a period of 10.0 to 10.2 model years and an e-folding of about 13 years. The reading of
    section 32 records the first event alone, as one that recovered by year 12.
  - **The clock is the model's.** PlaSim steps its dynamics as though the planet turned once in the model day's
    1,430 steps (defect A14, `NDYNSTEP` 0), while the synodic clock of patch 04 moves the Sun round the ground in
    1,417.47 steps. The Sun therefore passes through the dynamics' frame once in 9.43 model years, where under the
    physics' step (`NDYNSTEP` 1) it passes once in 1.022 model years, the orbit's year.
  - **The memory is a free polar wave.** Over each polar cap, between σ 0.12 and 0.32, a flow across the pole of
    zonal wavenumber 1 has a part that follows the Sun and a free part that keeps its place in the dynamics'
    frame. The two pass each other once in 9.9 to 10.1 years, and the cells follow the angle between them. The top
    friction of 546.4 and 2,732 days damps the free wave over 12 to 15 years. The sea's mixed layer, the soil and
    the zonal-mean momentum hold no memory of the swing: the sea's uptake is 0.4% of the swing in the energy
    carried across the equator.
  - **What the three settings do.** They raise the free wave fourfold and the cells' response to it, and they set
    neither the clock nor the memory. The baseline holds the same beat weakly, its cells' difference swinging by 4
    against 31 with 8.7 to 9.1 years, and the run under the physics' step shows no drifting part over its ten
    years (0.1 and 0.2 m/s at the two poles against the baseline's 1.9 and 3.1). The corrected diffusion alone and
    the nonlocal boundary layer alone each raise it part of the way.
  - **What it revises.** The southern drying of sections 31 and 32 and the collapse of the northern jet at full
    light read as responses to this beat, which the physics' step would move to one year. The 4.4 K by which the
    run without the cold cloud's factors stood below the baseline in its tenth year was read in the middle of the
    first swing, so a ten-year run under PlaSim's step with the three settings gives no level.
  - **Checked.** The merging session read patch 22 and the defect log's A14 against the note and recomputed the
    beat: 9.43 model years from the two step counts, and 9.98 and 8.9 years from the free wave's fitted speed in
    `design_corrected` and in the baseline, beside swings of 10.0 to 10.2 and 8.7 to 9.1 years. The spectral lines
    and the other runs' readings stand as the reading made them. The note states its confidence as high for the
    clock and moderate for the decay and for the link from the wave to the cells; why the three settings raise the
    free wave is unread.
  - **Open with the author:** whether the Open Moon's design runs take the physics' step (`NDYNSTEP` 1, sized on
    30 November at 0.53 K on the baseline), which removes the ten-year clock, before the three settings are judged
    at full light. Terluna's design case carries the same pairing of PlaSim's step with the synodic clock, so the
    same beat is expected in its runs, whose output is unread. The note describes five experiments, which wait on
    the author's word (ten model years about 45 minutes and 2.9 GB, thirty years 2.1 hours and 8.6 GB);
    ExoPlaSim's runs stay paused.
- Both approved follow-on items from 10 December 2026 completed and merged into `lab` on top of the ten-year swing
  reading (`lab` 2e467e1; `make check` on the compute machine: 1,370 passed, 7 skipped in 11 minutes, with all 18
  new patch 14 and 15 tests passing and the two store-dependent CM1 smoke tests skipping because the shared store
  still holds the 13-patch CM1 build):
  - **Zero-compute single-setting circulation attribution** (`lab` ae2de85; `lab/design/gap_series.md`, section 33;
    `lab/validation/single_setting_circulation_rules.json` committed at `ab7ed05` ahead of reading physical fields;
    `lab/validation/single_setting_circulation.json`). Across 52 stored earlier-table `MOST` files at sunlight
    scale `0.938` (`base`, `damp_diffusion`, `pbl_nonlocal`, `cand`, `design_corrected`), the pre-registered verdict
    is Outcome C (asymmetric nonlinear combination), reinforcing and sharpening `lab/design/oscillation.md`
    (`eb2fea8`): fast Earth-timescale horizontal diffusion under `NDAMPTIME = 1` (`0.2, 1.1, 5.6, 0.1` days,
    `27.32×` faster than `base`, with weak top friction and `NPBL = 0`) is the primary dynamical amplifier (`D2`
    full; `D1`, `D3`, `D4` partial: `ZKE −12%`, `NH TEKE +49%`, `SH TEKE +36%`, `|Ψ_SH| +68%` to `59.5 × 10⁹ kg/s`,
    `90° S–60° S` RH down `−0.133` to `0.375`); `NPBL = 1` alone (`pbl_nonlocal`, `NDAMPTIME = 0`) stays wet and
    symmetric (`D1` and `D2` absent, `RH = 0.522`, `|Ψ_SH| = 31.0 × 10⁹ kg/s`, flat eddy energy, symmetric
    `ZKE −11%`); combining both in `design_corrected` amplifies nonlinearly (`4/4` full, `ZKE −30%`, overturning
    asymmetry `+26.3` against additive `+13.1 × 10⁹ kg/s`, `RH` down to `0.206`); and slowing horizontal diffusion
    tenfold in `cand` (`2.0, 11.0, 56.0, 1.0` days under `NDAMPTIME = 1`, weak top friction, `NPBL = 0`) clears all
    four indicators (`4/4` absent, `RH = 0.518`, `|Ψ_SH| = 36.0 × 10⁹ kg/s`, `ZKE = 40.1 J/kg`), isolating the
    amplification specifically to fast horizontal diffusion speed. Paired with `oscillation.md`'s finding that the
    ten-year period arises from PlaSim's dynamics step (`NDYNSTEP = 0`, defect A14), deciding whether the Open
    Moon's design runs adopt `NDYNSTEP = 1` comes ahead of running single-setting full-light tests (`NPBL = 1`
    alone, `NDAMPTIME = 1` alone, or `cand`-speed diffusion with `NPBL = 1`, ~30 minutes and 2.7 GB each);
    ExoPlaSim's runs stay paused.
  - **Cold-cloud Step 2 — CM1 `series-lab` patches 14 and 15** (`lab` 2e467e1; `models/cm1/README.md`;
    `notes/cm1.md`; `python/climate/tests/test_cm1_ice.py` and `test_cm1_nssl_ice.py`). Patch 14 (`7088310`) adds
    five opt-in Morrison ice controls to `&param3` (`ice_nmax_cm3 = 0.3`, `ice_dcs_um = 125.0`,
    `ice_instant_snow_dump = 1`, `ice_fall_gexp = 0.0`, `snow_fall_gexp = 0.0`) with twelve validation stops,
    leaving Cooper's `500 L⁻¹` cap and Morrison's `EFFI <= 140 µm` clamp intact. Patch 15 (`05492a5`) wires CM1's
    stock non-electrified NSSL microphysics (`ptype = 26, 27, 28` in `src/module_mp_nssl_2mom.F` and `src/param.F`
    alone) to `world_g` behind opt-in `nssl_gscale = 0`, adds nonspherical exponents `nssl_ice_gexp = 0.0` and
    `nssl_snow_gexp = 0.0`, and exposes six built-in ice controls (`icefallopt = 3`, `isnowfall = 2`,
    `icenucopt = 1`, `ciintmx = 1.0e6`, `icefallfac = 1.0`, `snowfallfac = 1.0`) in `&nssl2mom_params` with eleven
    validation stops, keeping `nssl_mp_params.out` unchanged and stock `re_ice <= 125 µm` intact while
    `cm1-earth-g-schemes` in `lab/registry/earth_assumptions.toml` continues to refuse `nssl` off Earth until the
    CM1 case writer exposes stock NSSL and `nssl_gscale`. Each patch passed a fresh independent code review and
    verified byte-for-byte default identity across single-column tests (`-O2` and `-O3 -march=native`) and scratch
    3-D supercell builds on the compute machine (`gfortran 15.2.0`, `-O3 -march=native`: 22/22 Morrison files
    across Earth, `10.5 m/s²`, and lunar gravity; 24/24 NSSL files across Earth `ptype = 26/27`, `10.5 m/s²`
    `ptype = 27`, and lunar `ptype = 26`, plus 23/23 Morrison regression). Ready at the author's word: compiling
    the 15-patch OpenMP CM1 build into the compute machine's shared store (~102 s) and scoping or running
    cold-cloud Step 3 Earth-against-lunar CM1 radiative–convective equilibrium intercomparison runs with
    interactive RRTMG (~8 to 16 hours at 8 threads, ~10 to 15 GB disk).
- Under way at the author's word of 10 December 2026: the GCM's run with the three settings of 30 November under
  the physics' step at full light (branch `lab-clock-test`; rules before the run; the wind readings by the scripts
  of `lab/design/oscillation.md`), and the preparation of the cold cloud's Step 3 in CM1 (branch
  `lab-cold-cloud-step3`: the build of the full series in the store, what the case writer lacks for stock NSSL at
  the Moon's gravity, timing tests, the specification and its rules), whose production runs start once the
  specification is checked against the approved cost. The single-setting tests at full light, the continuation of
  the run without the factors, the land's bracket and a run of a hundred model years wait on the first run's
  reading. The compute machine's name was replaced in the records and in this plan's entries of 10 December by
  commits of their own.
- The clock test ran on 10 December 2026 (`lab` 111d430; `lab/design/gap_series.md`, section 34;
  `lab/validation/clock_test.json`, its rules committed before the run): the run without the cold cloud's factors
  with `NDYNSTEP` 1 as its one change, ten model years at the shield's full light under the fitted table.
  - **Five of six predictions hold.** Under the physics' step the polar wave's part that drifts once in 9.43 years
    reads 0.16 and 0.18 m/s at the two poles (the bound 2.0; 6.0 and 11.3 under PlaSim's step); the northern jet
    stays at 17 to 18 m/s through years 7 to 10, where it had fallen to 4 to 7; the cells' difference ranges over
    12.7 × 10⁹ kg/s against 140; the southern polar middle troposphere stays at 0.37 to 0.38 of saturation, where
    it had dried to 0.08; and no year's net flux moves by more than 0.73 W/m² from the year before, against a
    break of 4.06. The reading of the ten-year swing as a beat of the model's two clocks therefore stands at full
    light.
  - **The sixth fails: a steady cooling remains.** The run cools 0.58 to 0.76 K in every year and stands at 294.69
    K in year 10, 3.86 K below the baseline's run where 1.2 to 1.7 K was expected, with a net flux of −3.83 W/m²
    and a response near 0.4 W/m² per kelvin where the baseline showed 1.8. The 4.4 K of section 31 was therefore
    two things, the beat and this cooling, and the clock's fix removes the first alone.
  - **What differs from the baseline.** From the first year, at the baseline's surface temperature, the two cells
    are stronger (44 and 58 × 10⁹ kg/s against 40 and 43), the polar caps drier (0.36 to 0.38 against 0.44 to
    0.48) and the net flux 2.7 W/m² lower, the circulation staying symmetric. Over the ten years the clear sky's
    outgoing infrared falls by 6.05 W/m² across 6.1 K of cooling while the cover grows from 0.41 to 0.49 and the
    cloud's shortwave effect strengthens by 3.06 W/m².
  - **Beside the reference model.** On the known lunar column of `lab/validation/lunar_longwave_layout.json` the
    reference gives the clear sky's outgoing infrared 1.75 to 1.79 W/m² for each kelvin of surface between 270 and
    300 K, where this run shows 1.0 and the baseline's run 1.55, a comparison of unlike columns made by the
    merging session; the clear sky's part of the weak response is unexplained.
  - **Cost.** 30.6 minutes on 4 processes and 2.7 GB, within the approval; the wind readings took seconds.
  - **Open with the author:** whether every run of the Open Moon's GCM takes the physics' step from here on; and
    three steps that would each settle a part, each waiting on the author's word. The baseline configuration on
    the physics' step at full light (ten model years, about 30 minutes and 2.7 GB) separates the step's own share
    of the cooling from the three settings' and gives the baseline that later runs are set beside. A reading
    without a model run passes the runs' own yearly columns through the reference model, to show whether the clear
    sky's weak response belongs to the state or to the model's longwave. The two settings apart under the physics'
    step (two runs of the same cost) and a continuation of this run (3 minutes a model year) follow from those.
- Step 3 of the cold cloud's plan was prepared and started on 10 December 2026 (`lab` 4155eb2;
  `lab/design/cold_cloud_step3.md`; `lab/validation/cold_cloud_rce_rules.json`, fixed before any production run;
  `lab/studies/cold-cloud-rce.toml`).
  - **The preparation.** The lab's CM1 writer gained a case kind for a periodic box in radiative-convective
    equilibrium over a sea of fixed temperature, with the ice switches of patches 14 and 15 and stock NSSL at
    another gravity behind its own registry entry; one fresh reviewer read the code, and the full suite passed on
    the compute machine (1,423 passed, 5 skipped). The Moon's build and the twin's build of the full series are in
    the store. Timing tests took 26 minutes and 0.4 GB.
  - **The study.** Seven runs of 32 × 32 columns on 61 levels over a sea at 300 K under the intercomparison's
    fixed Sun, with the Open Moon's air on both sides so that gravity alone differs: the pair under Morrison, the
    pair under stock NSSL, and three sensitivities of the lunar side (the slow end of the crystals' fall,
    Morrison's two anvil limits lifted, the warm rain's rates scaled by gravity). At the measured rates the plan
    takes 7.5 hours on 8 threads and 8.4 GB, and 10.3 hours with every run at its longest, inside the approved 8
    to 16 hours and 10 to 15 GB. Two numbers of the plan's wording moved on test: 61 levels in place of 74 to 80,
    since the finer grid would take about 18 hours, and a lunar start from the twin's settled state, since a lunar
    box started from the sounding went 23 days without rain.
  - **The rules.** A run counts as in equilibrium by stated residuals and drifts; the Earth side under Morrison is
    held to CM1's published intercomparison run in six quantities before any lunar run is written; low gravity
    warms or cools through cold cloud where the lunar side's net cloud effect at the top differs from the twin's
    beyond 2 W/m² and its uncertainty under both schemes, and the outcome is undecided otherwise. The predictions
    written beforehand put the cold layers' ice path on the Moon at 6 to 25 times the twin's and leave the sign of
    the net effect open.
  - **Under way.** The runs go one at a time as an unattended chain on the compute machine, started at 17:06 UTC
    on 10 December, with the equilibrium gates and the check encoded and a stop on any gate that calls for a
    decision; its end is expected between 00:40 and 02:00 UTC on 11 December. The reader of the runs was committed
    before any production output was opened. The readings, the record and the verdict follow the chain's end.
  - **Taken as defaults, open to the author:** the warm-rain run as the third sensitivity, where a lunar run under
    the Moon's own day of 29.53 days (0.9 hours) or a wider domain (4.6 hours) could stand; an Earth-air control
    (1.2 hours) only where the check misses; the tolerances of the check and the threshold of 2 W/m².
- Under way at the author's word of 10 December 2026, beside the cold cloud's chain: the baseline's run on the
  physics' step (`fixed_dyn`, branch `lab-baseline-clock`, its rules committed before the run, with the setting's
  change in the Open Moon studies), and the clear sky's check on the runs' own columns (branch
  `lab-clear-sky-response`, its method and thresholds committed before any column is computed). The run separates
  the step's own share of the cooling from the three settings' and gives the baseline that later runs are set
  beside; the check assigns the clear sky's weak response to the columns or to the longwave scheme with its table.
  In the chain, the Earth run under Morrison passed the check against CM1's published run at day 50 and was
  extended, its energy and water residuals still outside the equilibrium bounds.
- The baseline under the common clock ran on 10 December 2026 (`lab` fa9996b; `lab/design/gap_series.md`, section
  35; `lab/validation/baseline_clock.json`, its rules committed before the run): the run `fixed` with `NDYNSTEP` 1
  as its one change, named `fixed_dyn`, ten model years at the shield's full light under the fitted table.
  - **The two shares.** The step's own share of the cooling is 0.56 K in year 10 (298.00 K against 298.55 K), the
    size that A14's sizing gave, and the three settings' share under one clock is 3.30 K, growing 0.3 to 0.5 K a
    year. The steady cooling of section 34 therefore belongs to the three settings. The baseline's own weak swing
    is absent under the fix: the polar wave's drifting part reads 0.13 m/s at each pole against 1.2.
  - **Two of eight predictions fail, both on the baseline's response.** Its own line over years 3 to 10 reads 1.06
    W/m² per kelvin, where 1.3 to 2.5 was predicted and `fixed` read 1.88: from year 6 the net flux stays between
    −1.46 and −1.18 W/m² while the surface cools 0.15 to 0.22 K a year. Between years 1 and 10 the two baselines
    gain 1.61 and 1.79 W/m² per kelvin, so the difference lies in the later years, and ten years leave the line's
    level of 297.07 K an estimate. The clear sky's outgoing infrared falls 1.36 W/m² per kelvin of cooling, beside
    1.55 in `fixed` and 1.00 under the three settings.
  - **At full light.** Year 10 stands 2.31 K below 300.31 K, and that temperature implies a sunlight scale of
    1.017 to 1.028, beyond the shield's bound of 1.00; `fixed` stood 1.76 K below it.
  - **The setting's place.** The physics' step is the third setting of `design_corrected`, whose settings hash
    changes with no stored record orphaned. The study's three CM1 cases are forced by `design`, a run under
    PlaSim's step, a matter for the plan's third block.
  - **Cost.** 31.2 minutes on 4 processes and 2.7 GB, within the approval; the full suite passed on the compute
    machine (1,423 passed, 5 skipped).
  - **Open with the author:** a continuation of `fixed_dyn` to year 20 (about 31 minutes and 2.7 GB), which would
    firm the baseline's level, to be weighed once the clear sky's check is read; and whether the corrected damping
    and the nonlocal boundary layer stand in the design run at full light, now that their 3.3 K stands under one
    clock.
- The clear sky's weak response was read on the runs' own columns on 10 December 2026 with no model run (`lab`
  ef34db2; `lab/design/gap_series.md`, section 36; `lab/validation/clear_sky_response.json`, its rules committed
  before any column was computed): the columns of years 1 and 10 of four Open Moon runs passed through the
  off-line copy of PlaSim's longwave and through the reference radiation model.
  - **The verdict: the columns'.** Across 6.05 K of cooling in the run with the three settings on the physics'
    step, the error of the scheme with its table at the top moves by +0.22 W/m² (standard error 0.08) against a
    threshold of 1.0, and stays within 0.55 W/m² across each of the four runs' coolings. The fitted table
    therefore stands at the top of the air, and no refit is asked before a further run is read for the design
    temperature.
  - **Why the response is weak.** On those columns the reference itself falls 0.51 W/m² per kelvin. The
    temperature at held relative humidity gives 1.19 W/m² per kelvin, and the drying of the middle air returns 57%
    of it, the relative humidity at σ 0.437 falling from 0.50 to 0.38. That drying belongs to the question of the
    three settings.
  - **The curved air's escape.** Of the model's own fall of 6.05 W/m², the scheme with its table gives 3.30 and
    the curved air's escape of patch 07 gives 2.75, 45%, by a scaling with the fourth power of each layer's
    temperature that was computed on the design column and is unread away from it; the plane-parallel reference
    holds no such term.
  - **By layer.** On the states 6 to 7 K below the fitted one the table leaves up to 6.1 W/m² in a layer, with
    residuals of both signs that sum to the small error at the top; heating read by level from those runs carries
    that error.
  - **A defect of the lab's reader, fixed.** The first form of the states failed the rules' closure (+0.61 and
    +0.65 W/m² against a bound of 0.3): the reader took a mean record's own humidity where PlaSim's accumulation
    places the field renewed nearest the record's step in the record after. The states were formed again (closure
    −0.06 W/m²), both forms are recorded and give the same verdict, and the reader is fixed with a test that
    failed first (defect log C30). The Earth control's readings took the record after already and stand unchanged.
  - **Cost.** 25.2 minutes on at most 4 processes and 0.09 GB, within the ceiling of 30 minutes; the estimate
    given beforehand was a few minutes.
  - **Open with the author:** a ledger of the longwave escape on the cooled column of year 10, at most about 46
    minutes on 6 threads, to show whether the escape falls as the scaling makes it; the two settings apart under
    the physics' step, two runs of ten model years at about 31 minutes and 2.7 GB each; and, once the design
    configuration is settled, a table fitted on its own settled state.
- The cold cloud's chain stopped at its first gate on 10 December 2026 (18:47 UTC, exit code 10, 1.68 hours) once
  the Earth run under Morrison had reached its longest length of 70 days; the stop was read from the output in
  hand, the test of equilibrium was amended, and the chain restarted at 19:34 UTC (`lab` ef34db2;
  `lab/validation/cold_cloud_rce_earth_stop.json`; `lab/design/cold_cloud_step3.md`, section 11; the rules'
  `amendments`).
  - **The missed check.** Five of the six quantities pass in the windows ending at days 60 and 70; the temperature
    at the cold cloud's peak reads 201.4 K against a range from 203.0 K, having read 205.9 K at day 50. The peak
    moved one level of 4.4 K between two levels whose shares tie within 0.006. At equal height the box is 7.7 to
    8.4 K colder than the published run, of which a pseudo-adiabat assigns 6.1 K to the Open Moon's thicker air.
    The rule gives the decision to the reading, and the pair goes on.
  - **The energy residual.** It stood at −5.4 to −5.9 W/m² against a bound of 3 through three windows whose drifts
    held. The layers RRTMG adds above the model's top take 1.6 W/m², the latent heat's bookkeeping beside the
    model's handling of falling water about 2, and 2.4 W/m² is storage, nearly all in the ozone-free air above the
    cloud, which the rules already kept outside the criterion. The test as first written stands near its own bound
    in a settled box.
  - **The amendment (the author's decision of 10 December 2026).** The energy part reads the storage of the air
    from the sea to the cloud's top within the same 3 W/m²; the rain is taken from CM1's accumulated rain; both
    Earth sides run their 70 days and are read over days 60 to 70, from which each lunar side starts. It was made
    after the first Earth run and before any lunar run, the rules keep the first text beside the amended one, and
    the verdict's quantity, errors and threshold are untouched. Under it the Earth run counts as in equilibrium at
    −0.09 W/m².
  - **Kept as specified.** The check's rule, with the reading as its answer and a share-weighted mean temperature
    reported beside the single-level value; and the Earth-air control at 1,014.8 hPa that the specification names
    for a missed check, defined with its rules before it runs and queued to start when the chain ends (1.7 hours).
    The control runs without ozone, as the lab's CM1 series does, and measures the thicker air's part.
  - **The chain's driver.** It entered the repository as `lab/tools/rce_chain.py` with a plan that holds the
    decisions it honours, read by one fresh reviewer before the restart. A run that stops short now holds only the
    cases that start from it, and the chain goes on with the others.
  - **Under way.** The first lunar run started at the timed cost. The chain's end is expected between 02:30 and
    04:30 UTC on 11 December and the control's 1.7 hours later. As planned Step 3 takes 10.7 hours and 12.2 GB in
    all, and 12.5 hours and 14.2 GB with the lunar runs at their longest, inside the approved 8 to 16 hours and 10
    to 15 GB. The readings, the results and the verdict follow the two ends.
- Under way at the author's word of 10 December 2026, beside the cold cloud's chain: the two settings apart under
  the physics' step (branch `lab-settings-apart`, rules before the runs, section 37 of the gap series) and the
  ledger of the curved air's longwave escape on the cooled column (branch `lab-curved-escape`, rules before any
  column, section 38).
- The two decisions of 30 November ran apart under the physics' step on 10 December 2026 (`lab` 6e7ce46;
  `lab/design/gap_series.md`, section 37; `lab/validation/settings_apart.json`, its rules committed before either
  run): the corrected damping alone (`damp_dyn`) and the nonlocal boundary layer alone (`pbl_dyn`), each on the
  baseline `fixed_dyn`, ten model years at the shield's full light under the fitted table.
  - **The damping carries the cooling.** Alone it stands 1.85 K below the baseline in year 10 and still gains 0.19
    to 0.33 K a year; the relative humidity at σ 0.437 falls from 0.47 to 0.39, the two cells strengthen by 41%
    and 33%, and the net flux stays between −3.6 and −2.8 W/m² from year 6 on while the surface cools about 0.5 K
    a year.
  - **The layer alone is nearly neutral.** It stands 0.48 K below the baseline, steady since year 8, through 0.02
    more cloud cover, with the baseline's rain of 2.34 mm/day, its middle air (0.50), its cells within 7% and its
    response; the northern jet holds 17.9 to 18.6 m/s.
  - **The two do more together than apart.** Both cool 3.30 K, 0.97 K beyond the sum of 2.33 K; beside the damping
    the layer costs 1.45 K.
  - **Predictions and cost.** All nine predictions hold. The runs took 34.6 and 36.4 minutes side by side, where
    about 31 were stated, and 2.7 GB each.
  - **What followed.** The layer stays in the design run and the diffusion's times are sized by two further runs
    (the decisions above), under way on branch `lab-diffusion-sized`. The top friction at its stated 20 and 100
    days is held by no run of the square, so its part at full light is unread.
- The curved air's escape was read on the cooled column on 10 December 2026 with no model run (`lab` 6e7ce46;
  `lab/design/gap_series.md`, section 38; `lab/validation/curved_escape.json`, its rules committed before any flux
  was computed): the ledger's own arithmetic on the mean columns of years 1 and 10 of the run with the three
  settings, beside patch 07's scaled value on the same columns.
  - **The verdict: the escape keeps its fourth power.** The ledger's escape falls 3.01 W/m² across 6.07 K where
    the scaling gives 2.74, a difference of +0.27 W/m² against a bound of 0.3, and of +0.03 under the design
    column's upper air. Land, sea and three belts give the same class, the belt of high latitudes alone reading
    +0.33. The model's clear-sky response of 1.00 W/m² per kelvin stands, with at most 0.04 more by the ledger.
  - **The method's check.** The design column rebuilt in the lab returns the table's sixteen rows within 0.00002
    W/m² a term before any column of the run was read. The prediction written beforehand, another form, failed:
    the cooled, drier column sends its infrared from lower and narrower shells.
  - **By layer.** The sum holds by a balance: the three layers above σ 0.26 keep 1.12 W/m² more escape in the
    model than the ledger gives them, and the layers from σ 0.74 down 0.66 less (defect log C31). A reading of
    heating by level from cooled runs carries that beside the longwave table's own layers.
  - **Both parts of the clear-sky response are now read against a reference on the run's own columns:** the scheme
    with its table within 0.22 W/m² and the escape within 0.27 W/m² across the cooling. The weak response is the
    drying of the middle air, which section 37 assigns to the corrected damping.
  - **Cost.** 4.3 minutes on at most 6 processes and 0.1 GB, against a ceiling of 46 minutes.
  - **What followed.** The builder of the ledger is ported into the lab (the decision above), under way on branch
    `lab-ledger-builder`. A form of the escape by layer waits until heating by level is read from cooled states.
- The diffusion's times were sized on 10 December 2026 (`lab` c531675; `lab/design/gap_series.md`, section 39 with
  its addendum; `lab/validation/diffusion_sized.json` and `diffusion_sized_spectra.json`, each with rules
  committed beforehand): the corrected damping with the horizontal diffusion at ten times its stated times, alone
  (`damp10_dyn`) and with the nonlocal layer (`both10_dyn`), ten model years at the shield's full light.
  - **Ten times keeps a tenth of the cooling.** Beside the layer the run stands 0.28 K below its partner of
    PlaSim's conversion in year 10, where the stated times stand 2.82 K below; without the layer 0.18 K against
    1.85 K. The middle air stays at 0.48 of saturation, the cells within 10% of the partner's, the rain 2.6%
    lower, and the response as the baseline's. The share kept, 0.098 at both states of the layer, lies nearest a
    line in the diffusion's rate. All nine predictions hold.
  - **The spectra separate the forms.** Under PlaSim's conversion, 27.32 times the stated times, kinetic energy
    stands piled at the truncation at σ 0.21 and 0.86, by marks fixed beforehand, and the humidity's variance at
    two levels. Ten times clears the kinetic pile at σ 0.21 and leaves one small mark at σ 0.86 beside the layer
    and the humidity's pile at σ 0.21. The stated times alone give the early fall of the Earth control, and a
    turnover of the smallest wave over the diffusion's time of 1.4 to 1.6, the Earth control's 1.4 to 1.7, where
    ten times gives 0.11 to 0.12.
  - **The sea site's night.** The layer's effect on the night measures is alike at the three sizes within the
    noise; the shares of the gap were left unformed, since this climate's baseline already stands at the turned
    box's values.
  - **The trade.** The cleanest numerics come with the configuration 2.8 K colder and still cooling, drier and
    with cells a third to a half stronger; the baseline's climate comes with energy piled at the truncation; ten
    times stands between, with no ground of its own for its size.
  - **Cost.** 33.9 and 35.5 minutes side by side and 2.7 GB each; the spectra's reading took 101 seconds on stored
    output.
  - **What followed.** The choice is held and a test at T42 is approved (the decision above); its sizing note was
    written from records with no machine time, and the chain is prepared on branch `lab-finer-grid-sizing`.
- The lab makes the Open Moon's curved-air table with its own tools since 10 December 2026 (`lab` ee6302e;
  `lab/worldlab/curved_air.py`; `lab/design/curved_air.md`; the comparison's rules committed before the lab's
  table was computed).
  - **The chain.** The builder of the design column, the sunlight half with the sky model's solver under numba,
    the runner of the middle atmosphere's cases and the world as an input from the lab's world description are in
    the lab. The lab solved its own upper-air case, computed its own ledger and filed it as a product in both
    stores; the build took 19.0 minutes on six threads, within the 70 stated.
  - **The comparison.** The lab's table agrees with Terluna's ledger of 19 October in every number the products
    keep, and the text the lab's writer forms is the table the runs of 10 December read. Taking the lab's table
    therefore changes nothing a run reads. Fourteen of fifteen predictions held; the one that failed expected the
    bytes to differ.
  - **What left.** The three files of Terluna's that the first port read are out of the manifest and the stores,
    with their readers.
  - **What the chain refuses for now, each with its reason:** a star other than the Sun, a filter other than the
    shield's, air away from Earth's oxygen pressure and argon share, and a ground outside 268 to 308 K. For
    another world the design note lists, in order, its sunlight as an input of three functions, its upper-air
    cases at about 1.5 minutes each, line data for any gas beyond water, CO2 and O2, and about 19 minutes and 1 GB
    a ledger.
  - **Checks.** One reviewer read the first port against its source and one read the whole chain twice; the full
    suite passed on the compute machine (1,537 passed, 9 skipped, the sky model's 34 solver tests among those
    passing since numba joined the environment).
  - **Open, each at no machine cost beyond minutes:** the Open Moon's study stating the two ground temperatures
    its table takes (301.0 K for the terms, 294.9 K for the slant factors, kept as the shortwave calibration was
    fitted); and the two stored cases and the first ledger that came with the import of 17 October remade by the
    lab's chain.
- Under way since 22:50 UTC on 10 December 2026: the finer-grid test's chain on the compute machine (branch
  `lab-finer-grid-sizing` at 570ce4c; `lab/validation/finer_grid_rules.json`, committed before the chain). The
  timing test passed into the spin-up, which runs 20 model years from a cold start under PlaSim's conversion with
  the nonlocal layer, five more than the sizing gave, on the ground of Terluna's record of a lunar cold start; the
  three forms branch from its end. The whole is expected to take about 11 hours within a factor of two and about
  55 GB, and the chain stops by rules fixed beforehand where a stage fails twice, the projection passes 20 hours,
  the disk runs short or the spin-up stays below 290 K.
- Step 3 of the cold cloud's plan was read on 11 December 2026 (`lab` 69b6a10;
  `lab/validation/cold_cloud_rce.json`; the results section of `lab/design/cold_cloud_step3.md`): seven boxes in
  radiative-convective equilibrium and the Earth-air control, read by the reader committed before the runs under
  the rules as amended, with no rule changed.
  - **The verdict by the rules: undecided, 0.06 W/m² short of cooling.** The lunar side's net cloud effect at the
    top stands 2.98 W/m² below the twin's under Morrison (uncertainty 1.04) and 6.82 below under NSSL (3.01, with
    the drift of the lunar run that ended short of equilibrium at its longest). The sign is negative under both
    schemes: the cloud's longwave effect falls by 4.6 and 10.4 W/m² under the Moon's gravity and its shortwave
    effect by 1.7 and 3.6.
  - **The ice.** The cold layers hold 13.0 and 25.1 times the twin's ice path, against predictions of 6 to 15 and
    8 to 25, nearly all of it snow; the cloud ice stands at 0.81 and 1.18 of the twin's. The three sensitivities
    move Morrison's difference between −3.5 and +0.1 W/m².
  - **Two limits.** The lunar box under stock NSSL leaves 16.6 W/m² of its heat budget unaccounted for, where the
    other seven runs leave 0.8 to 3.1 (defect log C32), and NSSL's difference rests on it. The Earth-air control
    passes its six checks and assigns 3.2 K of the colder peak to the thicker air, where the reading that let the
    pair go on had given 6.1 K; about 5 K between the lab's box and the published run in the same air stays
    unread. Several predictions written beforehand fail, among them the rise of both cloud effects.
  - **Cost.** 17.7 hours on 8 threads, 1.7 hours past the 16 stated, the runs having shared the machine with the
    finer-grid chain, and 11.9 GB within the 10 to 15 stated.
  - **Held, each at the author's word:** a reading on stored output that lays PlaSim's cold cloud beside the box
    and finds the factor at which its ice optics return the box's effects (Step 4's first option, no machine
    time); the diagnosis of the lunar NSSL run's heat budget; and the change to PlaSim's cloud cover, whose two
    conditions the boxes meet.
- The finer-grid test of the damping's form was read on 11 December 2026 (`lab` 69b6a10;
  `lab/design/gap_series.md`, section 40; `lab/validation/finer_grid.json`, its rules committed before the chain;
  `lab/design/gcm_finer_grid.md` with the measured costs).
  - **The three T42 forms part, by less than at T21.** In year 10 the run at the stated times stands 1.06 K below
    the run under PlaSim's conversion, against 2.82 K at T21, and the run at ten times the stated times 1.25 K
    below, beside the stated times where at T21 it stood beside PlaSim's conversion. By the rules the grade lies
    between agreement and the T21 dependence, and the three runs give no reference climate. Four of nine
    predictions fail.
  - **What every T42 form shows.** The dry middle air (0.31 to 0.36 of saturation at σ 0.437) and the strong cells
    (73 to 89 × 10⁹ kg/s) that the stated times alone gave at T21; and the stated times alone keep a tail free of
    marks on both grids.
  - **The first limit.** The spin-up from a cold start was still warming 0.20 K a year at the branch, and the T42
    runs stand 3.5 to 6.2 K colder than their T21 partners, so the comparison mixes grid with state.
  - **A finding at a bound.** Under PlaSim's conversion the T42 configuration heads for about 293 K at the
    shield's full light, 7 K below the design temperature, where T21 heads for 296.3 K.
  - **Cost.** 12.9 hours and 90 GB, against about 11 hours and 55 GB expected; a model year at T42 takes 31.8,
    21.6 and 16.1 minutes on 4, 8 and 16 processes, and 1.79 GB.
  - **Open with the author:** the damping's form, for which the stated times of 30 November are recommended; and,
    held, the same cold start at T21 to separate grid from start (about 1 hour and 14 GB) and a continuation of
    the T42 forms to year 20 (about 7 hours and 54 GB).
- A study of air meeting terrain under low gravity started on 3 December 2026 (the author's direction). An
  earlier wording of this entry, that neither this project nor Terluna had studied the question, was wrong.
  Terluna ran one case over real relief on 29 September 2026: a great-circle ring tilted 70° with its
  highlands, up to 8.3 km, beside a flat twin (Terluna `climate/crm/README.md`, "Tilted rings"). After eleven
  model days gales broke out along that whole ring, a median wind at 10 m of 7 to 10 m/s against 1 to 2 m/s in
  the flat twin, which Terluna assigned to two dimensions forcing the air over mountains that three would let
  it go round. The author's plan of that day keeps the rings flat and leaves the highlands' own weather to a box
  in three dimensions, 385 km square, over high ground. For the rest, the GCM carries the Moon's terrain in
  cells about 171 km wide, and the lab's CM1 writer ran flat cases alone. By a back-of-envelope figure, lunar air is about six times less stable than Earth's for
  the same temperature structure, so a lunar barrier should act like an Earth barrier one sixth as high, and
  surface air that must rise 4.4 to 6.2 km to saturate should make little cloud over low terrain. The first
  step, on the lab's sub-branch `lab-terrain`, holds a design note with the study's stages, a reading of
  existing output for which lunar relief the air crosses and which it goes round, the case writer's first
  idealized case with terrain, a dry two-dimensional ridge beside its scaled Earth twin, which belongs to the
  widening of stage 3, and sizing runs of at most 20 minutes of machine time. The full ridge runs wait on the
  author's word.
  - **The first step is in the lab** (`lab` 85cec49; `lab/design/terrain.md`; `lab/validation/terrain_regimes.json`
    and `terrain_ridge_sizing.json`).
  - **The reading corrects the back-of-envelope figure,** which assumed a wind of 10 m/s. Over five settled years
    of the GCM run that forces the lunar boxes, the low-level winds are 1 to 3 m/s, so the weak stability and the
    weak wind offset each other and a lunar barrier acts about as an Earth barrier of its own height. The air
    crosses relief of 1 km by day (median N h / U of 0.39) and goes round it at night (2.2); before relief of
    3 km and more it goes round or stands blocked through most of the day and all of the night, the afternoon
    excepted. Relief over 3 km lies within a GCM cell's width over 66% of the surface. The limits: winds
    averaged over 71 hours at T21, an unknown angle to the barrier, and thresholds cited from memory and marked
    for verification.
  - **The code.** The case writer writes a dry two-dimensional ridge at any gravity, with its twin under another
    gravity by exact similarity and with no patch to CM1; moisture, real relief, three dimensions, rotation and
    land stay refused. The sizing, about 15 minutes of machine time, found that CM1's sample namelist ramps its
    subgrid closure over a fixed 1,800 s, which the writer now switches off, after which the pair agrees within
    a thousandth until the waves break. It names one untested candidate Earth value: a stability threshold of
    10⁻⁶ per second squared in CM1's TKE scheme, a quarter of the lunar base state's stability squared.
  - **What Terluna's highland ring means for this study.** A two-dimensional ridge serves where the air crosses
    the relief, which the reading finds for relief of 1 km by day, and as a test of the code. Where the reading
    finds the air going round, before relief of 3 km and more, a two-dimensional run forces it over the crest
    and misleads, as Terluna's ring did, so that regime needs three dimensions.
  - **Terluna also ran the box in three dimensions** ("A box over the highlands", 1 and 2 October 2026): 64 × 64
    columns of 6 km over real ground from sea level to 6.9 km, two lunar days in 6.4 and 7.7 hours on 8 threads.
    It found dry, sunny highlands, a wind up the slopes by day at 0.8 to 1.7 m/s and down them at night at 0.2
    to 0.9 m/s, mild cold pooling and heavier rain on windward slopes. Two matters stay open after it: the box
    wraps round, so it holds no air mass arriving at a barrier, and it predates the correction of CM1's simple
    boundary layer, under which earlier runs put 30 to 50% too much surface heat and water into their air.
  - **The hourly reading** (`lab` b21729f; `lab/validation/terrain_regimes_hourly.json`). One year of the lab's
    own lunar run, repeated with hourly output in 310 s, gives winds a little above the 71-hour means: medians of
    2.2 to 2.6 m/s against 1.9 to 2.2 and largest values of 13.9 to 16.7 m/s against 8.2 to 10.3 on the six
    lowest levels, the means hiding an eighth of the day's median wind and up to a fifth of the night's. The
    reading's main lines stand: relief of 3 km and more stays blocked at night and relief of 5 km and more by
    day, while relief of 1 km at night falls mostly between the classes. Terluna's equatorial ring, which
    resolves its storms, gives winds of the same scale, a median of 2.4 m/s at 1 km.
  - **The design note is corrected** in the same merge. Its stages now hold the ridge in two dimensions as the
    code's test and for relief the air crosses, with its runs held (the author's decision of 3 December 2026).
    For dry air the question of crossing or going round is Earth's problem at the same N h / U by the similarity
    argument, so it needs no lunar run of its own (interpretation).
  - **Noted candidates, each waiting on the author's word:** the highland box repeated in the lab's corrected
    series, which needs Terluna's terrain patches ported with the widening of stage 3 and a run of a few hours;
    and a box with open sides, an incoming wind and one barrier, the case that holds an arriving air mass,
    unsized.
- Notes on ring cases are in the lab (3 December 2026; `lab` 713c244; `lab/design/rings.md`), written from
  Terluna's record of its rings read in place and from arithmetic, toward two decisions: how the lab sets rings
  up, and which rings are standard for a world. The equatorial ring serves as the base study of a new world (the
  author's direction of that day).
  - **What Terluna's rings established.** The equatorial ring followed its storms through three-hourly fields
    and made the circulation that follows the Sun. Where two rings cross, their air agrees within about a degree
    whichever way the slice faces, and their rain differs by a factor of several. The ring over highlands turned
    to gales, and each ring predates the corrections to CM1's boundary layer, hold and gust. Of the four rings
    tilted 45° that were designed, the first pair ran; the circles at 70° were set up and never run.
  - **What a ring gives.** Its daily cycle and storms are its own; its mean state is the GCM's, through the hold
    aloft, the mean vertical wind and the surface (interpretation).
  - **The proposed default set.** The equatorial ring for every world; one great circle tilted up to 70° on slow
    rotators, as the standing measure of the slice's error; a second where the hemispheres' land differs; circles
    of latitude for a question tied to a latitude; and no ring with relief or through a pole of a turning world.
    By the note's reading of the ring patches, local time bunches toward the top of a steep ring and falls to two
    values at a tilt of 90°.
  - **Cost.** Scaled from Terluna's 8.6 hours on eight laptop threads for the Moon's equatorial ring, a
    Mars-sized world's takes a day or two and an Earth-sized world's about a week, since the count of columns
    follows the radius over the scale height. The note proposes the standard under a cost bound.
  - **Open with the author,** each with options, a recommendation and a cost in the note's section 6: the
    equatorial ring as a standard case and its cost bound; the set beyond the equator; the ring's forcing;
    relief; the cap on tilt; the output's cadence for following storms; and a reference pair with the fixes on
    and off. The Open Moon's study lists the 45° N ring and no equatorial one today.
- The paper's version 2 counts the damping times (A15) and CM1's threaded loops (A6) among the released codes'
  defects, A15 as a mis-scaled numerical setting whose largest effect on the Moon comes through the top friction,
  with A14, whose effect is now sized at 0.53 K (30 November 2026).
- The draft report on CM1's threaded loops stays in the repository, unsent (30 November 2026): after the report on
  ExoPlaSim that a pending fix had already covered, a report upstream waits until the author asks for one.
- ROCKE-3D gets a first trial within the lab, as a third model beside ExoPlaSim and CM1, at version 2.0: its build
  on the compute machine with the toolchain installed there and, where it builds, a short Earth run for a measured
  speed. Any install on that machine is decided after the build's outcome, and whether the project takes the model
  up stays open (30 November 2026). The assessment behind the trial, written from the documentation alone, stands on
  the research drive (`agents/rocke3d_assessment/assessment.md`): about 1 to 1.5 hours of wall time for a model year
  on 16 cores by inference from published Earth timings, 11 to 24 working days to a one-year lunar benchmark, and
  three stop-points, the build with an Earth control, an offline check of the radiation at 1.2 bar and the lunar
  benchmark. By its reading the model suits the night's boundary layer over the sea and the rain's timing, gives
  weak evidence on the global mean temperature, and shares PlaSim's shallow-atmosphere limit.
- The trial ran the same day (`lab` 39eb0ba, from 3a6dbdb; `models/rocke3d/README.md`). The release builds on the
  compute machine's installed gfortran 15.2.0 and Open MPI 5.0.10 with two patches to its build settings and no
  install, so the question of an install lapses for now. Its Earth configuration under GISS radiation ran one model
  month on 8 processes in 185 s beside other runs, 36 minutes and 4.8 core-hours a model year, about twice the speed
  of the cores behind GISS's published rate, which moves the lunar estimate to about 1.2 to 1.8 hours a model year
  on 16 cores if 16 processes scale as 8 do. The 2.0 archive holds no lunar template or preset, so a lunar run
  takes a planet preset as a patch, and SOCRATES is to be had without an account. Open with the author: whether the
  project takes the model up; SOCRATES, its 1.6 GB of spectral files and the radiation check as the next step; the
  lunar preset as a patch on 2.0 or the 1.0 line with GISS's published lunar set-up; and a timing on 16 processes
  with the machine idle. That timing followed: the Earth month took 85 s on 16 processes with each on a core of its
  own, 16.7 minutes and 4.5 core-hours a model year, and with the dynamics' measured share of 15% the lunar estimate
  stands at 0.7 to 1.2 hours a model year on 16 processes, SOCRATES's own cost still unmeasured. The model's next
  steps, at the author's word of the same day, stay on version 2.0: the radiation check with SOCRATES against the
  project's reference columns, and an inventory of every point a lunar run must adapt, each marked as a fact about
  the world, a numerical choice or a tuning choice, with GISS's own practice beside it, so that the judgment calls
  come to the author before any lunar run.
- Both reported the same day (`lab` db8c9b7, from a7bb93b; `models/rocke3d/README.md`,
  `lab/validation/rocke3d_radiation.json`; the inventory on the research drive, `agents/rocke3d_trial/adaptations.md`).
  SOCRATES builds with the installed compilers, and ROCKE-3D with it. The radiation check against the project's
  line-by-line columns, under the tolerances the project holds its other models to, fails on one reading: on the
  lunar columns the surface's downward longwave stands 6.6 to 7.9 W/m² above line-by-line with the default spectral
  files and 4.7 to 5.8 with the 12-band files, against 3.3, while the outgoing longwave, the layers' cooling and the
  solar shares agree and Earth's control passes. The tables' edge at 1 bar plays no visible part; SOCRATES's own
  high-resolution files differ from the reference by 3.8 to 5.7 W/m² there, and the reference has no other
  independent check on the lunar column, so which is nearer is open and bears on ExoPlaSim's and CM1's calibration
  too. The inventory names eight judgment calls in a lunar run, the first three to be settled before any: the cloud
  parameters GISS retunes to balance each configuration, the sunlight's scale, and the top friction and filter, the
  kind of setting that moved ExoPlaSim 7.5 K; then the layers, whose lowest holds about 1.1 km under lunar gravity,
  small seas as ocean or lakes, the land's albedo and soil, the cloud droplet number and the Earth constants of the
  convection and boundary layer. The shield's filtered sunlight needs a stellar spectrum of its own. By its rules
  the trial stopped at the failed reading. Open with the author: the 12-band files with their excess stated, a
  spectral file made for this air, or first a third reference to settle which of the two is nearer; and the
  judgment calls.
- The failure was traced the same day, at the author's word to settle first which code is nearer (`lab` 9907389,
  from 4130447; `models/rocke3d/README.md`, `notes/reference_radiation.md`, `lab/validation/rocke3d_radiation.json`).
  Its first run had compared unlike columns, the reference taking gravity at each layer's height and SOCRATES one
  gravity, 5.3% apart in air on the lunar column; with the reference's layer masses the outgoing longwave agrees
  within 0.8 W/m² and the verdict stands, the surface's downward longwave 4.9 to 8.1 W/m² above line-by-line. That
  difference lies wholly in the window, 780 to 1250 cm⁻¹, and belongs to the water vapour continuum: the reference
  holds MT_CKD 4.3 and HITRAN's 2020 edition, SOCRATES's files MT_CKD 3.0 and HITRAN 2012, and the continuum before
  the window's revision gives the line-by-line 2.4 W/m² more at the lunar surface. Collision-induced absorption,
  absent from SOCRATES's long-wave files, is worth 2.6 W/m² at the lunar top, and one gravity for the column, which
  ROCKE-3D shares with ExoPlaSim, leaves out 5% of its air, 1.3 W/m² at the top. The reference is the nearer of the
  two, by its contents and by the literature on the window's revision, so ExoPlaSim's and CM1's calibrations take no
  correction. Open with the author: a spectral file for ROCKE-3D with the newer continuum, the collision-induced
  absorption, tables past 1.2 bar and the shield's filtered sunlight, 5 to 10 working days by the assessment, or the
  12-band files with their surface excess of 5 to 6 W/m² stated; a repeat of the comparison at 301 K; and the
  2.0 W/m² that remains in the self continuum.
- ROCKE-3D is paused at the end of its trial (30 November 2026). The trial leaves the model building on the
  compute machine with two patches and no install, its speed measured, its radiation's difference from the
  reference traced, and the eight judgment calls of a lunar run listed (`models/rocke3d/README.md`; the research
  drive, `agents/rocke3d_assessment/` and `agents/rocke3d_trial/`). Its ready-made radiation overstates the downward
  longwave at the sea's surface by 5 to 6 W/m², the quantity that drives the night boundary layer it was to judge,
  and the remedy is a spectral file made for this air. Whether the work resumes is decided after the coupling
  boxes and CM1's own benchmarks have reported; the spectral file comes first if it does.
- The orbital shield array's search system lives in world-crafting, as a line of the lab's work, with Terluna's array
  as its first case; Terluna's study records stay in Terluna (29 November 2026). `lab/design/array.md` holds the
  review behind the decision: a handoff proposing an NPU-assisted search of the array's designs, checked against
  Terluna at `0800daaf` and the vendor's pages, and Terluna's array as it stands.
- The array's line starts with the port of its core, the flexible structure, the coupled fleet, the optics, the
  ephemeris and gravity and the annulus film, on a branch of `lab` in a worktree of its own (29 November 2026).
- The array's cases carry each film's own reflectance and absorptance from the start, in place of the single specular
  reflectance of 13.795% in Terluna's ring, keeping and attitude studies, whose correction waits in Terluna's
  constraints review of 14 October (29 November 2026). The core's flexible optics already take each face's
  coefficients, so the lab's cases supply them, and the gates computed under the convention, the annulus allowance
  and the steering reach, are recomputed from them.
- The NPU of the machine expected about 1 December 2026 enters the array's search as an optional backend, measured on
  the device at the end of the line (29 November 2026). The estimate that a small ranking model's inference takes a
  vanishing share of a campaign rests on Terluna's archived timings from another machine, and the NPU's usefulness
  stays an open question until the device is measured (the author's reservation of the same day).
- A commit runs the tests of the code it changes and of the code that uses it. The full `make check` runs before a
  commit to the model patches, the build code, the shared constants or the world description, and once before a
  branch joins main (21 December 2026; `AGENTS.md`, "Software work"). The full suite takes 12 to 14 minutes on the
  compute machine, and a typical change leaves most of the tested code alone. A fault carried between distant parts
  can then surface as late as the check before main.

## Each fix: general or the Moon's

| Fix | Code | Kind | Holds within | State | Source in Terluna |
|---|---|---|---|---|---|
| Tendencies of the simple boundary layer (`ipbl = 2`) passed per unit mass, without the density weighting | CM1 | General: a coding defect, up to about 20% at Earth's air densities | Every run with `ipbl = 2` | Corrected | `domain/climate` 13e7123; checked in cm1r22.0, `lab` 0a2496f |
| Radiative tendencies read at constant volume under `eqtset = 2`: × cvm/cp beside another radiation code, × cv/cp in a heat budget | Readers of CM1's output | General | Every run with `eqtset = 2` | Corrected | `domain/atmosphere` fe49ad9 |
| The convective gust over water at the run's gravity, in Beljaars's form, which CM1 already uses over land | CM1 | General | Convective surface layers where similarity theory holds | Corrected | `research/decisions.md` lines 560–561; `climate/crm/cm1_run.py` |
| Beljaars's gust with similarity theory over ice-free water, replacing the Earth free-convection term and the least wind of 1 m/s | PlaSim | General | As above | Corrected | `climate/gcm/surface_gust.py`, `surface_similarity.py` |
| Morrison's raindrop limits scaled by gravity: the breakup lengths and the mean-diameter cap by (9.81/g)^½, the fall-speed cap by (g/9.81)^¼, with a density-ratio refinement | CM1 | General in gravity and air density | Liquid drops in air of Earth-like composition; the refinement within the range of Straub et al. (2010) | Corrected | `domain/atmosphere` dd89cef, 8b55847, 21529d2 |
| Rain evaporated from drop sizes at the world's fall speeds, replacing PlaSim's Earth constant γ | PlaSim | General | Air of Earth-like composition, under the scheme's drop-size distribution | Corrected | `climate/gcm/rain_drops.py` |
| CM1 forced by the GCM through the whole column, its air held to the GCM's only above the GCM's convection | CM1's set-up | General | A GCM whose convection top is known | Corrected | `climate/crm/gcm_site.py`; the lab's stage 3 |
| Fifteen σ levels, the lowest near 0.3 km | PlaSim | The Moon's level set; for another world, levels placed to resolve its boundary layer in its own scale height | — | Option | `climate/gcm/exoplasim_run.py`, `--levels l15` |
| Simplified Betts–Miller convection at 0.7 with a 200 hPa depth test, and its closures | PlaSim | Under test; the depth test, set in pressure, needs scaling to a world's pressure | — | Under test: Terluna's design runs use the scheme, and no closure has passed | the `SBM_*` edits in `climate/gcm/exoplasim_run.py` |
| Snow sublimed from McSnow's capped flakes | PlaSim | To be assessed | — | Under assessment | `climate/gcm/snow_sublimation.py` |
| The cold cloud's factors and the longwave refit `l15_turned` | PlaSim | The Moon's calibrations | The states they were fitted on, the orientation included | Calibration | `research/decisions.md` line 741 |
| RRTMG's tables past 1,053.63 hPa | CM1 | General | Computed to the Open Moon's 1.2 atm, where the extrapolation moves the lowest layers' cooling by 0.002–0.003 K/day | Computed offline | `domain/atmosphere` 6f7d7b0 |
| Reorientation by surface loads | The set-up of any GCM run | General | Degree-2 loads small beside the body's figure; the elastic turn within years; the long-term turn given an interior model | Computed offline, reproduced independently | `geology/orientation.py`, `climate/gcm/turned.py`, `climate/gcm/carry.py` |

## Porting: confidence, form and cost

Each fix enters the lab opt-in, as the decisions above set out, in the form below.
[lab/design/terluna_fixes.md](lab/design/terluna_fixes.md) holds the analysis behind the table, with its derivations.

| Fix | Confidence | Form in the lab | Cost of a run | Waits on |
|---|---|---|---|---|
| CM1's radiative tendencies read at constant volume | High: CM1's code; read so, CM1 comes within 0.01 K/day of RRTMG run offline and within 0.013 K/day of the correlated-k model | One rule for every reader, keyed on `eqtset` | ×1 | — |
| CM1's density fault under `ipbl = 2` | High: the fault in the lab's own CM1 source; the boxes' boundary layer took 1.32–1.35 times the surface's evaporation and 1.46–1.51 times its sensible heat | One patch, which the registry's A9 requires in every run with `ipbl = 2` | ×1 | — |
| CM1's gust over water at the run's gravity | High: CM1's own form over land; the old formula made the sea box's wind 1.6–1.8 times stronger | One component, for convective surface layers | ×1 | The Earth control's test |
| PlaSim's gust with similarity theory over water | High on the physics; over one lunar day it raised the sea's evaporation 17% and the rain 5% | One component, its air's viscosity derived for each world and its 2.85 mm roughness cap stated as Earth's; it ports with the depth rule it shares with the nonlocal scheme | ×1, with a calculation in each column | The Earth control's test |
| CM1's raindrop limits | High on the scaling, medium on its factors | One component, with a warning below 1.62 m/s², under the gravities its density refinement was computed for | ×1 | — |
| CM1 forced through the whole column | High that the hold from 8–16 km was wrong | One method; a case whose damping layer begins below the GCM's convection top plus one layer is refused (proposed) | ×1; forcing runs up to ×1.3 | The choice among the box forcings, below |
| Reorientation by surface loads | High within years, medium over geological time | One tool, rebuilt from the Moon's constants with branches for the rotation state, the source of the moments and the interior's response; the long-term branch assessed first | Offline minutes; one or two extra GCM passes for a world with land | — |
| PlaSim's rain evaporated from drop sizes | Medium | One scheme with tables for each world; its starting drop sizes a calibration fitted on the Moon's CM1 boxes, with γ outside that calibration's envelope | ×1; the calibration takes CM1 boxes of 2–27 hours each | The Earth control's test |
| Level sets | Medium | Generated for each world from its scale height, the calibrations keyed to the set | ×1.5–2.25 at fifteen levels, ×3–9 at thirty | The Earth control's test |
| PlaSim's clear-share twilight | Medium: one paired run, about 1 K of cooling | One component, its ledger computed for each world | ×1; the ledger about 50 minutes on six threads | — |
| PlaSim's 10 m wind | High: a diagnostic | One output | ×1 | — |
| Simplified Betts–Miller convection | Low to medium | A setting with Kuo's scheme its default; the depth test a fraction of the surface pressure | ×1 | The gap's work here (block 4) |
| The box forcings: converging inflow, carried weather and the box's own ascent | Low to medium | Case variants; carried weather an option for the studies that need it | Carried weather ×3.5–7 a box, up to about 380 GB for a large one; the ascent ×2 | The gap's work here (block 4) |
| The cold cloud's factors and the longwave refit | Medium, for Terluna's climate | The Moon's calibrations; stage 5 fits the lab's own | A refit of about three hours | The gap's work here (block 4) |
| Snow sublimed from capped flakes | Low: unassessed | Assessed before any port | — | Its assessment |

The type of world sets CM1's cost more than any fix. Under rule 9 of `lab/design/world_spec.md` CM1's grid follows
the scale height, so per simulated second a box costs in proportion to gravity and a ring to the radius times the
square of gravity: a ring on Earth costs about 130 times the Moon's, and the Moon's solar day, 29.5 times Earth's,
offsets most of that over a day and night. Columns of 3 or 2 km in place of 6 would cost 8 or 27 times as much.

## The sequence

The lab's work runs in five blocks, each resting on the one before: the ports, the machinery that runs the models,
the first simulations, the gap between the GCM and CM1, and the flagship waterworlds. The ensemble manuscript develops
alongside the lab. The orbital shield array has its own programme (after block 5, below). Each change is small and tested and gets one review
(AGENTS.md, "Software work"), each patch keeps an identity default, and compute runs at the author's word, once a
task's cost and checks are reported.

**State on 11 November 2026.** The records took the findings of 8 November. Three CM1 fixes are in the lab's series:
the density fault, the gust over water and the reading of the radiative output (`lab` f99b7e6). Version 2 is drafted
on the paper's branch. The lab's stages 1 and 2 have passed, and stage 9 is under way.

### 1. The ports

Terluna's code for the corrected physics enters `models/` as patches at the next numbers of each series, and
`python/` at Terluna's package paths, in the order of "Porting: confidence, form and cost"; the entries logged since
that table was made follow in the same lists. Each README states its fix's kind and limits. The block is code and
tests, and its compute is the tests' short runs.

| Order | ExoPlaSim (`models/exoplasim`, patch 12 on) | Waits on | State |
|---|---|---|---|
| 1 | Beljaars's gust with similarity theory over ice-free water | — | Done (`lab` fc20979) |
| 2 | Rain evaporated from drop sizes, its fall-law tables computed for each world (`python/climate/gcm/rain_drops.py`) | — | Done (`lab` 42a6bad) |
| 3 | Level sets generated from a world's scale height, with the restart's remap (the input writer; `python/climate/gcm/levels.py`) | — | Done (`lab` 173fca2), with no patch: a study states the heights of the half levels near the ground, counted at a scale height. Still to do: the automatic rule that places them for a world, an option beside the stated heights, and the registry's threshold for the lowest level moved from the port's 350 m to the tested range, a provisional choice ("Decisions"). The Open Moon's study states Terluna's 51 km |
| 4 | The clear share of the twilight, and the night's twilight counted once in patch 07 (defect log C21) | — | Done (`lab` 165fbc4) as patches 15 and 16, each off by default in the model; the lab's writer counts the night's twilight once by default ("Decisions"; `lab` 41e20dc) |
| 5 | The 10 m wind | — | Done (`lab` 7275699) as patch 17, a diagnostic off by default in the model; the lab's writer writes it by default ("Decisions"; `lab` 667d5df) |
| 6 | Simplified Betts–Miller convection as an option beside Kuo's scheme, its depth test a fraction of the surface pressure and its relaxation time a setting scaled with the world (B39) | — | Done (`lab` 3a58808) as patches 18 to 20, behind PlaSim's `NPRC` 2 with Kuo's scheme the default: the design scheme of Terluna's runs, its depth test a share of each column's surface pressure (200/1013.25 in the lab's writer) and its shallow cap holding to that share (B34); the relaxation time 7,200 s, or by rule 9's similarity 12.25 h for the Open Moon at 295 K, which registry B39 warns of where a run keeps 2 h off Earth's gravity |
| 7 | The equinox's regression, its count carried through restarts and branches | — | Done (`lab` from 0eeb7bd) as patch 25, off by default: `PRECYEARS` and `PRECSTEP0`, the count carried in each restart; five model years left the global temperature and rain within the noise (30 November 2026). A reading of the four parts the design run's physics holds beyond the lab's series puts most of the lab's 4 K with the cold cloud's factors, port 8, whose own 20-year run in Terluna settled 2.8 K cooler with 19% less rain; the snow edits follow, the largest patch, and the depth test in pascals, which equals the lab's share at the mean surface pressure. Three small differences stand beside them: the lab's sunlight at the top 0.07% higher, its near-infrared ice weights and its eccentricity |
| 8 | The cold cloud's factors as namelist values with identity defaults | — | Done (`lab` d12d20b, from 9d60e67) as patch 26, off by default: `ZICEWF` and `ZICERF`, read through a calibration that states its layers. From Terluna's year-49 state, twenty model years with Terluna's factors levelled at 301.26 K, 0.36 K above Terluna's years 45 to 49, where the run without them stood at 304.88 K: the factors carry 91% of the lab's 4.2 K and 89% of the rain's distance (30 November 2026). The factors are Terluna's central values, whose second level's water factor ranges from 12.8 to 52.8, and the cover's response is the part Terluna judges least certain. Open with the author: Terluna's product as the Open Moon's calibration with its envelope stated, which ends the override each run now takes; a defect-log entry of the cold cloud's own; a run at each end of the factors' range, about 70 minutes each; and the registry's proposed threshold. The snow edits and the depth test in pascals, with the remaining 0.36 K, are held |
| 9 | The humidity held in the output (A10): the reader's rule in `python/climate/gcm/year_files.py` first, then the true mean as a further output, Terluna's switch `nhusmean` (`domain/climate` b93a046e) | — | The reader's rule done (`lab` 5731fc5, with CM1's port 4); the true mean as a further output to start |
| 10 | The Sun's distance through a moon's month (C22), an option that a study switches on or off | — | To start |
| 11 | Snow sublimed from capped flakes | Its assessment | Waiting |

| Order | CM1 (`models/cm1`, series-lab 03 on) | Waits on | State |
|---|---|---|---|
| 1 | The raindrop limits, with the fall law and self-collection at the world's gravity | — | Done (`lab` 3e05ec2) |
| 2 | Factors on autoconversion and accretion (B38) | — | Done (`lab` ade4116) |
| 3 | Gravity, CO2 and O2 read from the namelist, with the soil's layers and the Sun's declination, so that one build serves every world (planned in the lab's stage 3) | — | Done (`lab` 3174a0e) as patches 06 to 08, each entry the build's value by default. The lab's adapter still compiles the world in until stage 3's one-day ring segments and timing are run, and the electrified series' NSSL reads the build's gravity until a companion patch |
| 4 | The whole-column forcing with the wind by local time and the inflow, and the extraction that writes it (`python/climate/crm/gcm_site.py`), which reads the GCM's humidity by the rule of A10 | — | Done (`lab` 5731fc5, 48603e3): the extraction, the forcing through the whole column and the wind by local time in Python, and patch 09 of the lab's CM1 series for the wind's own nudging time, its pull from the GCM's lowest level up and the inflow; a forced box's defaults follow Terluna's latest boxes |
| 5 | The damped gravity wave, by which a box makes its own ascent | — | Done (`lab` b9fb406) as patch 10, ahead of ExoPlaSim's ports 7 to 10, for the test of the box couplings ("Decisions"): off by default, a case stating its reference column, its coupling's length or time, lid and base; the weak-temperature-gradient coupling beside it as patch 11 (`lab` 4c4998c), and A12's fix for restarted runs as patch 12 (`lab` cbfc6d2), which the forcing tool turns on for every forced case |
| 6 | The sea's temperature by local time (B37) | — | To start |

The slab sea's depth and the diffusion's damping times are namelist values of the released model, so they need no
patch: `lab/configs/` gains them as settings by world, with the registry's entries (B36, B37).

Acceptance: each patch at its default reproduces the build without it byte for byte, a test pins its effect,
`models/check_patches.sh` covers the new patches, and `make check` passes.

### 2. The machinery

The lab can describe a world and write ExoPlaSim's inputs (stages 1 and 2 of `lab/design/plan.md`). Stages 3 to 7
build the rest, and they are built as a thin path first: the least of each stage that runs one GCM run and one CM1
box under the lab's own bookkeeping, widened afterwards to the stage's full acceptance check.

| Piece | Thin path | Widened afterwards |
|---|---|---|
| CM1 builds and cases (stage 3) | Build keys; one build of the core and lab series, with its identity and timing checks on one-day segments; the case writer for a site box and the extraction from a GCM run | Rings, terrain and electrified builds; every case of the study |
| Jobs (stage 7) | A wrapper that runs one job within the machine's budget, records its producer, its inputs and the values it read, and resumes | The runner's service and queue |
| Keys and the planner (stage 4) | A key and header on every product; `lab plan` listing a study's tasks with their estimated cost and their checks' results | Staleness across the stage graph |
| The registry (stage 6) | The entries the first runs meet, each with its check before a run: A9, A10, B28, B35–B39 and C22 | Every entry of classes (a) and (b); the reach report |
| Calibrations (stage 5) | The released model's values for Earth; for the Moon, the ledger, the gas bands and the shortwave and longwave fits of a first pass | Every producer with its envelope; the cold cloud and rain's sizes |
| The orientation check | The tools below, generalised, and the turned Moon derived by the lab's own tool | Tracking in the stage graph; the lakes' loop |

Acceptance of the thin path: from the lab's commands, one year of the Earth control and one day of a CM1 box run
with their records, and a run that fails a registry check is refused. The block's compute is small: one-day CM1
segments of about five minutes each, three for each build timed, and the ledger's fifty minutes. The unified
interface gets its design step once the thin path runs.

**State on 18 November 2026.** CM1's half of the thin path is in the lab (`lab` 0de269a, from a1742e7): CM1's builds
keyed and filed in the store, the registry evaluated for a CM1 case, the case writer for a forced site box, and the
job wrapper that runs a case in segments, resumes after an interruption and refuses a run that fails a registry check,
all from `python -m worldlab`; a fresh reviewer's fourteen findings are fixed in it. The imposed sea box ran its first
two model days as a test, its second stopped and resumed. The coupling test of `lab/design/gap_series.md` stands as
the study `open-moon-couplings`, forced by Terluna's present design climate: four boxes ready to run, about 4–5
four-thread hours each, and the wave against the imposed box's own mean after that box's run; the runs and their output
settings wait for the author. A column that steps PlaSim's own physics under the GCM's dynamics, with patch 21 of
ExoPlaSim's series to write them, is in the lab too (`lab` 295e657, from 88ae254): given the GCM's state each step it
gives the GCM's physics bit for bit, and run freely under one-way forcing it holds the GCM for days before it drifts,
so the mixing tests of B32 wait for a settled warm forcing run, at the author's word. The GCM's half of the thin path,
a year of the Earth control under the lab's bookkeeping, is still to come.

**State on 29 November 2026.** The column's forcing run ran (research drive, `agents/column_forcing/`): three lunar
days of the lab's GCM from the year-49 state of Terluna's present design run, two to adjust and one with patch 21's
forcing every 2.5 h, in 2.7 minutes on two processes. The lab's writer still gives the Moon today's orientation, so the
run took the turn from Terluna's run, its surface files and its tilt of 1.613°, until the orientation check below
brings the lab's own. Under that forcing the column held the warm lunar day at the turned sea site within every
tolerance of its replay check (`lab/validation/column_replay_warm.json`, `lab` 24d2ceb), its night boundary layer
0.4 g/kg drier than the GCM's. From Terluna's state the lab's GCM, which lacks four parts of Terluna's physics (the
equinox's regression, the cold cloud's factors, Terluna's snow and the depth test in pascals), warmed 0.15–0.25 K and
rained 15–22% more over the planet. The mixing tests of B32 wait for the author's word. The coupling test's boxes now
write their fields once a day and keep their newest two restart sets, 2.6 GB a box by the lab's estimate and 20
four-thread hours for the five. A13 was checked on Terluna's segmented runs, read only (`agents/a13_check/`): none of
the records behind their radiation readings fell between a restart and the next radiation call, so by the rule set
for it the paper leaves A13 out of its count of the released codes' defects.

**The orientation check.** Stage 2 derives a world's orientation, and stage 4 tracks it.

- `geology/orientation.py`, `climate/gcm/turned.py` and `climate/gcm/carry.py` enter `python/` and extend to any
  body: moments measured or hydrostatic, rotation free or locked, every surface load with its self-gravity and
  elastic response, the principal axes, the Cassini obliquity of a locked body, the surface's remap and the
  restart's carry.
- A world states the age of its water. Young water takes the elastic turn within years, which needs only the loads,
  the body's figure and its stiffness. Old water takes the long-term turn, which also needs an interior model; a
  world with old water and no interior model gets a warning, and its runs record which turn they used.
- The orientation's record enters every run's key, so a change of seas or lakes makes the runs on the earlier
  orientation stale. A run whose orientation departs from the derived one gets a warning once the pole's shift
  exceeds a tenth of the GCM's grid spacing, and a refusal past half of it: 0.6° and 2.8° on the T21 grid. The
  tilt's change is judged by its effect on the sunlight at the poles. An explicit override runs such a case with the
  warning recorded, as outside a calibration's envelope (`lab/design/architecture.md`).
- "Lakes from runoff" re-derives the orientation at each pass, until the lakes and the orientation settle.
- The longwave refit's envelope includes the orientation.
- `lab/design/world_spec.md` names the rotation state "orientation"; "frame" keeps its meaning for the heights'
  coordinates.

Acceptance: from Terluna's loads (`geology` `45c3d817`), the port reproduces the pole's move of 8.05° toward
167° W, the point beneath Earth at 8.0° N, 6.1° E, and the tilt of 1.61°, within a tolerance the stage sets
(0.01° in each angle and 0.5% in the products of inertia, proposed). Terluna's turns of 8.4° and 8.1° come from
different loads, the seas alone and the seas with the lakes, and test each load separately. Earth with its measured
moments shows no turn, and Mars with an illustrative sea has its turn computed and reported.

**The lab's documents and settings.** `lab/design/plan.md` takes stages 2, 3, 4, 5, 6 and 8 and the section
"The GCM's convection, boundary layer and levels", which names simplified Betts–Miller as the scheme of Terluna's
design runs. `lab/configs/` gains each new setting at its released model's default; `lab/studies/open-moon.toml`
takes the turned Moon and the whole-column forcing; `lab/registry/` takes the states of B29–B34, CM1's gust and the
orientation check. The Open Moon's scenario and CM1's reference state take the design temperature of 300.3 K in
place of 295 K (`lab/worlds/moon/scenarios/open-moon.toml`, `lab/configs/cm1/defaults.toml`).

### 3. The first simulations

The Earth control comes first, since a fix serves every world only once Earth has passed with it on. The Moon
follows, and its settled design run forces the CM1 cases that the paper's realignment waits on (stage 8 of
`lab/design/plan.md`).

| Order | Runs | Rough cost | Decides or gives |
|---|---|---|---|
| 1 | The Earth control with the released model: two runs of 20 years | 75 minutes each | Whether the lab's pipeline reproduces the released run |
| 2 | The Earth control with the fixes that change Earth's physics switched on together; if it leaves the range, the fixes added back singly, in the order its evaluation indicates | One 20-year run of about 75 minutes on Earth's ten levels; further runs only if it leaves the range | Whether the fixes serve every world as one component, within 2σ of the released model's yearly means, and otherwise which of them stays off for Earth |
| 3 | The Open Moon's design run at identity calibrations, then the fixpoint's passes, each refitting the calibrations on the lab's own run | About three hours a pass for 20 years on fifteen levels, and the fits beside it; three or four passes | The lab's own design climate, its lakes and orientation settled |
| 4 | CM1's cases forced from the settled design run: the three site boxes, the 45° N ring and the raindrop sensitivity | A box of two lunar days about two hours on four threads; a ring about 4.5 hours on six | The paper's realignment: the ring for Figure `fig_gap`, and the comparison near the ground |

Together the block is of the order of fifty machine hours, an estimate from Terluna's timings.

### 4. The gap

The lab uses the Open Moon to test which processes its models resolve. The
[ocean comparisons](lab/design/ocean_models.md) distinguish questions that require basin circulation
from those a column can answer. Over the Near-side Sea, the [comparison of high ice](lab/design/open_moon_ice_residence.md)
linked part of the difference in radiation to the amount of suspended ice near 85 km. Reconstructing
its growth and transport from the previous lunar day improved the estimate in the same storm.
Predicting how much ice persists in another climate remains an open problem.

The work of closing the gap is this project's. It opens with four runs that size the entries of the pass of
9 November (B36–B39), the mixed layer and the warm rain first, and goes on to the series of
`lab/design/gap_series.md`, which sets Earth and an all-ocean twin of the Moon beside the Moon. A change to either
model enters only on evidence apart from the comparison, as the agreement test requires.

| Order | Step | Rough cost | Decides |
|---|---|---|---|
| 1 | Reducing slab depth from 50 m to 15 m | Completed (`lab/validation/open_moon_seas.json`, years 71–80) | At the original 271.25 K freezing threshold the mean local temperature range over water rose from 0.957 to 3.150 K, while the nighttime rain rate over water rose from 0.439 to 0.462 mm per 24 hours. |
| 2 | The warm-rain factors at 0.166 and 0.34 | One sea box of two lunar days, about two hours | What Earth's rates cost the boxes' cloud and rain |
| 3 | The design scheme's relaxation time at 10 h, inside the grid's bound of about 11 h at T21 and near the 12 h of gravity's similarity, a time Terluna ran only beside closures with reference profiles of their own (`lab/design/gap_series.md`, section 3) | One GCM run | Its share of the rain's timing and of the upper air's temperature |
| 4 | The diffusion's times multiplied by 0.27, read beside the Earth control's spectra. By the follow-up's spectra of 30 November 2026 the factor 0.27 lies beyond the strong end of the range that keeps the spectrum's slope, about 7 to 14 times the stated times; a run with patch 23's fix, the friction held as the baseline has it and the diffusion in that range, beside an Earth control's spectra, is the test the spectra point to, and which run stands is the author's decision. That test's Earth control then spoke against both PlaSim's conversion on the Moon and the factor 0.27, which supposed equal winds on the two worlds: the step's run is the diffusion at its stated times with the friction held weak, already made, and a settled Earth control would firm it | One GCM run | Whether Earth's times leave noise at the Moon's truncation |
| 5 | CM1's RCEMIP output read through the zero-buoyancy inversion | No runs; a rights review first | Whether the Earth twin of the lunar grid dilutes as ERA5 does. Read on 2 December 2026 (`lab` 89f1886; `lab/design/gap_series.md`, section 15): CM1 reads 0.45 to 0.52 per km at 1 km and at 200 m, beyond ERA5's 0.15 to 0.4, and the finer grid raises the rate, so the lunar figure serves as an upper bound |
| 6 | The Earth control with the Moon's refinements beside Kuo's scheme; CM1 under observed forcing; Earth boxes, forced and making their own ascent | About 16 four-thread hours | Whether the two models pass the agreement test on Earth |
| 7 | The gravity pair, each member then making its own ascent | About 24 four-thread hours | The microphysics against similarity |
| 8 | The waterworld twin: the GCM, then sea boxes | 11–12 four-thread hours | Whether the sea's night-rain gap needs land |

Steps 6 to 8 follow the series' original order and cost estimates. The Earth controls in step 6 include the
fifteen-level comparison and the runs with observed sea temperatures (`lab/design/gap_series.md`, sections 12
and 19). The proposed test of CM1 under observed atmospheric forcing would compare its rain and upper air with
observations before using the two models to assess each other. The twin of step 8 takes the Moon's 29.5-day
solar day and the Open Moon's air at 1.2 atm.

### 5. The waterworlds

The one-dimensional work on low-gravity waterworlds builds on stage 1. On 14 December 2026 the lab
closed the [reproduction](lab/design/waterworlds.md#the-completed-comparison) in stage 9 with the
qualifications recorded above. At a surface gravity of 1.5 m/s², [two fits](lab/design/waterworld_limits.md)
to the published figures put the billion-year lifetime on opposite sides of freezing.
In [tests across world sizes](lab/design/steam_size.md), the heat needed for escape depended on
how much of the dissociated water reformed below the wind. The minimum mass remains open.
The upper atmosphere calculations in stage 10 inform the survey in stage 11. The three-dimensional
cases in stage 12 follow block 3 and the survey, using the settings supported by the Open Moon comparison.
Stage 13 examines protection where the atmosphere would otherwise escape too quickly.

### The orbital shield array, beside the blocks

The array is the Open Moon's shield and the starting point of the waterworlds' protection (stage 13). The lab
already reads a filter, a direct sunlight scale and prescribed infrared fluxes by day and night. Deriving the
energy received from an array design and checking it against the scenario's limits remain future work.
The array work proceeds beside the five blocks on a branch of `lab` in a worktree of its own, in the
four steps of `lab/design/array.md` (`lab` 0a772e8), whose contents, acceptance and costs are proposals. In Terluna
no tile design closes within the annulus allowance of 13.765 g/m², and the coupled design search is Terluna's own
stated next step, so the search of step 4 is where the line arrives.

| Step | What | Rough cost |
|---|---|---|
| 1 | The core's port: the flexible structure, the coupled fleet, the optics, the ephemeris and gravity and the annulus film, about 1,850 lines of code with their tests, after a rights review of the outside inputs that the film and the ephemeris read | Two or three subagent ports of the size of ExoPlaSim's; tests of minutes on the laptop |
| 2 | Generalise the environment as a versioned input (bodies, star, array, protected target), recompute the gates from each film's coefficients and distribute the supports' inertia or report its sensitivity. Check each design against the declared energy limits. | Of step 1's order, estimated once step 1 has shown the interfaces |
| 3 | Derive the filter, direct sunlight, reflected light, thermal emission and any exhaust contribution. Check the scenario limits and mark affected climate runs stale when the design changes. | Climate adapter and tests, with the cost of any exhaust calculation still to estimate |
| 4 | The search: the tile's engineering and the algebraic screen first, then the handoff's loop and record contract on the CPU, and the NPU as a backend measured on the device | About a week of agent work before the device; compute bounded by measured costs |

**State on 29 November 2026.** Reviewed and decided, and step 1 done the same day (`lab` 1b5184f, merged in f5372c5):
the core is in `python/` under Terluna's package paths, a case takes each film's own coefficients
(`protection/spectra/film_optics.py`), and Terluna's 24 benchmark cases, stated as a lab case, reproduce Terluna's
record bit for bit in Terluna's library versions and pass rules fixed beforehand in the lab's
(`lab/validation/flexible_benchmark.json`). Of the seven outside inputs, the two CC0 files are committed and five
are restored by hash. The port logged two faults, C27 and C28, unfixed. Each later step starts at the author's word.

### Beside every block

- **The records.** A defect that stays unfixed acts through the registry, which warns or refuses a run outside its
  tested range. The upstream reports go out as their fixes land: ExoPlaSim's Sun clock (reported as issue 69), its
  convective cover counted per model day, and CM1's density fault, whose report is drafted in
  `models/cm1/upstream-ipbl2-density.md`. ExoPlaSim's held humidity (A10) needs no report: upstream's pending pull
  requests 53 and 54 already state and fix it, and the lab's issue 71 of 11 November 2026 was closed by the
  maintainer as redundant the same day. Before any further report, the open pull requests are read with the issues.
- **Integration.** Each authorised round joins the lab and manuscript branches on main after the checks
  and independent review described in [the integration records](integration/README.md).
- **The machines.** Half the laptop's cores are the lab's budget (`lab/design/architecture.md`), and Terluna's runs
  share the laptop, so its long runs go overnight. The machine for heavy runs was set up on 30 November 2026 and
  read that day: a Ryzen AI Max+ 395 of 16 cores and 32 threads with AVX-512, 122 GiB of memory visible of the
  128 GB it shares with its Radeon 8060S, an XDNA 2 NPU bound to the kernel's `amdxdna` driver, Ubuntu Server
  26.04.1 on kernel 7.0, and 1.3 TB of disk free. It compiles with gfortran 15.2.0, Open MPI 5.0.10 and
  netCDF-Fortran 4.6.2, where the laptop compiles with gfortran 13.3.0. Its working budget, a starting point to
  refine after profiling, gives one run 16 threads at nice 10 and keeps all jobs together under a load of 28, with
  memory use below about 100 GB and at least 100 GB of disk free; Terluna's work shares it. Version control stays
  on the laptop, and the machine is for compute (30 November 2026): it holds a copy of the lab's code at one
  commit, which `lab/tools/send_checkout.sh` sends, with an environment, archives, inputs, store and builds of its
  own and read-only copies of the Terluna files the tests and runs read (`lab/README.md`, "A compute machine").
  The lab stands on it since that day (`lab` c514b4c): `make check` passes there under gfortran 15.2.0, 19 patch
  checks and 1,090 tests, and CM1 is built for the coupling boxes. A finished run's record and reduced readings are
  copied back to the laptop's drive, its raw output stays on the machine, and a regular backup is left until the
  first runs show what is needed. The lab's builds are keyed by their toolchain, so the machine has builds of its
  own, and the runs of one comparison share one machine. The heavy runs go there at the author's word: the
  coupling test's five boxes, 20 four-thread hours by the laptop's timings, the GCM's twin runs for A14 and A15
  and its other reruns, and the array's coupled evaluations. Its first timings are of the same day, single runs
  each alone on the machine (`lab` 6b0cc88, `lab/validation/compute_machine_profile.json`): a lunar day of the GCM
  from Terluna's restart of the turned design run takes 26.7 s on 2 processes, 14.8 s on 4, 8.6 s on 8 and 6.2 s on
  16, where the laptop took 51.9 s on 2, so a model year passes in 3.0 minutes on 4 processes and 1.2 on 16; the
  first model day of the coupling study's sea box takes 45.8 s on 4 threads, 29.9 s on 8 and 40.6 s on 16, against
  the 122 s of the laptop's estimate on 4. A coupling box of 118 model days then takes about 1.5 hours on 4 threads
  and 1.0 on 8, the five 4.9 hours one after another on 8 threads, and the three twin runs for A14 and A15 about 6
  minutes each over 2 model years and 30 minutes over 10 on 4 processes, with 276 MB of output a model year. The
  counts taken from these timings are 8 threads for a box alone, 4 threads each for boxes side by side and 16
  processes for a single GCM run; the box's day timed is its first, ahead of developed convection. The GCM's first
  runs there, the four twin runs for A14 and A15 (30 November 2026), ran side by side on 4 processes each, ten
  model years in about 35 minutes a run, 199–222 s a model year against 177 s for a run alone, and left 11.6 GB
  of raw output there as its only copy; CM1 boxes side by side are still to be timed. The follow-up ran eight more
  GCM runs, four to six side by side, at 37 to 51 minutes for ten model years, and left 28.8 GB more raw output,
  40.4 GB in all. The candidate and the Earth control ran ten model years in 48 and 30 minutes beside four CM1
  boxes, and 48.2 GB of raw GCM output now sits there.
- **The ensemble paper.** The [version 3 review record](paper/review/README.md) follows the version 2
  revision plan below.

## The paper's version 2 revision plan

**Historical plan.** The following schedule, including its proposed defect counts,
release conditions and earlier README heading, predates the tag `paper-v2` at
`b272157`. The [review record](paper/review/README.md) covers the later revisions through
the [audit of version 3](paper/review/v3_preposting_audit.md) before the tag at `4929e2d`.

Version 2 states the current understanding in every section; earlier readings, corrections and dates stay in the
repository's records. Since it describes the ensemble in this repository, it follows the ports. Terluna enters as
provenance, in the source records and the code and data statement. The revision runs in the order of synthesis: the
body, then the Introduction, then the Conclusion, and the abstract last, with one fresh reviewer's light reading at
each stage and a full editorial review to close, each recorded in `paper/review/`.

| Passage | What version 2 states | Ready, or waiting on |
|---|---|---|
| `abstract.tex` 15, `introduction.tex` 85, `assumptions.tex` 92 and its inventory, `changes.tex` and the root README's row | Eight defects in the released codes, the fifth the simple boundary layer's density fault (A9), the sixth the humidity held in ExoPlaSim's mean output (A10), the seventh the MM5 surface layer's roughness lengths written from unset memory over land (A11) and the eighth the nudging's count of its windows after a restart (A12); CM1's gust over water and its CAPE diagnostic's 500 m mixed layer (B40) among the Earth values | Six ready (paper branch ff378e2); the seventh, the eighth and B40 in the next revision, after the author's reading of the present draft |
| `introduction.tex` 67 | The GCM's convection, levels, gust and rain evaporation as run, convection the open item | The ports |
| `worlds.tex` 97 (H24), `appendix.tex` 62 | The turned Moon: its tilt of 1.61° and its orientation | Ready; the settled orientation if the orientation check moves it |
| `repairs.tex` and the appendix's repairs table | The repairs above, each with its kind and limits | The ports |
| `repairs.tex` 184–186 (R14), `appendix.tex` 84, `conclusions.tex` 37–39 | CM1 forced through the whole column, its air held only above the GCM's convection | Ready |
| `verification.tex` 70–72 (V08), `appendix.tex` 147 | CM1's longwave, read at constant volume, within 0.013 K/day of the correlated-k model in every layer (0.2–1.3 W/m²) | Ready |
| `results.tex` 36–60, Table `tab:states`, Figure `fig_repairs` | The design case on the turned Moon at sunlight 0.924: 301.20 K and 1.97 mm/day over forty years | Ready; the figure's bars for each repair wait on runs |
| `results.tex` 110–136 (G06–G11, G15), Figure `fig_gap` | CM1's boxes on the design years: 82–84% of the GCM's rain, the timing at sea, the upper air 3.5–10 K colder; the comparison near the ground | The realignment below |
| `next.tex` 3–32 | The open items in order: convection's closure, the upper air's temperature, cloud from CM1's resolved cloud, the reduced radiation scheme | Ready |
| `next.tex` 71–85 (N03) | The tables' edge computed at 0.002–0.003 K/day, with the shield's spectrum for RRTMG a next step; the raindrop limits applied | Ready |
| `reach.tex` | Surface water that turns a body, and the lab's orientation check | The orientation check (block 2) |
| The section before `conclusions.tex`, "Changes from the first version" (`changes.tex`) | What the first version stated and what version 2 states, side by side (below) | Drafted (paper branch b272157, integrated on main); for the author's reading |
| `availability.tex` | Terluna's commit for version 2 beside 186b294; the AI-use statement checked against version 2's work | Last |

**The new section.** "Changes from the first version" tells a reader how the paper changed, whether the reader
comes from the first version or reads the second first. A table sets the two versions' statements side by side:
CM1's longwave against the reference model, its forcing from the GCM, the count of defects in the released codes,
the two models as run, the design case, the rain in CM1 against the GCM, the air near the ground, RRTMG beyond its
tables and the order of the next steps. Six paragraphs follow, setting out what is understood differently across the
GCM–CM1 tie, the GCM's lower-air Earth values, the audit of CM1, the turned 301 K scenario, the six-defect inventory,
and the reordered work ahead. The section is the paper's summary of its own changes; an account of how the models
were refined, which the section held until 11 November, belongs to the notes.

**Realignment before release.** Version 2 waits on CM1 runs with the density fix, the gust at lunar gravity, the
raindrop limits and the whole-column forcing on the turned design years: the 45° N ring for Figure `fig_gap`, and a
comparison near the ground with the GCM. The sea's rain timing and the upper air stay open items in `next.tex`, and
the release proceeds with them open. Once the realignment lands, the
release is tagged `paper-v2` and deposited as a new Zenodo version, with the release register's rows (PASS,
BLOCKED, DEFERRED) on exact hashes. Until then version 2 stays unreleased, and the tag `paper-v1` marks the
released draft.

**The records at release.** `paper/notes/corrections_after_v1.md` becomes the record of what version 2 changed, and
the root README's "Where current understanding differs from the paper" then lists what differs from version 2.

## Open items

- **Open Moon warming.** The [control through year 149](lab/design/open_moon_control_window.md)
  leaves the eventual surface temperature, the contribution of methane alone and the possibility of a
  threshold for tropical conditions unresolved. The surface trend reversed as the deep ocean continued
  to warm. Distinguishing a temporary reversal from an approach to balance requires tracking both the
  global radiation budget and ocean heat storage. In the [five-year trial](lab/design/open_moon_deep_trial.md)
  a 1 K warmer deep ocean shifted heat uptake toward the surface while the seas kept gaining heat.
  Neither run bounds the final warming from above. If methane emissions and the soil uptake coefficient
  stay at their upper endpoints, another 20 model years would require a wider gas calibration before
  year 167. The saved climate ends at year 149.
- Identity at the default is a property of the code under a compiler (30 November 2026). The models' builds call
  glibc's vector math functions under gfortran 13.3.0 and 15.2.0 alike, and their byte-for-byte comparisons pass
  under both. Under 15.2.0 two stand-alone harness tests differed for reasons outside their patches, the
  vectoriser's choice of `exp` and the sign of a zero from `MIN`, and both now state what they hold. CM1's
  whole-model identity checks, first run on the laptop outside the suite, were repeated under 15.2.0 on the compute
  machine the same day, on a chain of 28 scratch builds from 2 lab patches to 13 under both flag sets (`lab`
  4bb4541, `lab/validation/cm1_threads.json`): the released supercell agrees byte for byte, the world case in every
  field but the two that CM1 leaves unset over land, the lunar box from 8 patches to 13, and the 45° N ring between
  the Moon compiled in and the Moon in the namelist. The entry, stop and restart checks of each patch stand as the
  laptop ran them.
- The notice of use that RCEMIP's README asks each user of its output to send through a form. The rights review is
  done (2 December 2026; `lab/validation/cm1_rcemip_dilution.json`): the README names no licence, declares the
  output publicly available and asks for citation of Wing et al. (2018, 2020) and an acknowledgement of DKRZ,
  both recorded; the files stay outside Git.
- The numbers for the orientation check's warning and refusal, and the reproduction's tolerance, proposed above and
  set at their stages.
- Snow sublimation's assessment, and CM1's clipped water, before either is classed.
- The unified interface's design.
- The automatic rule that places a world's GCM level heights, an option beside stated heights, with the registry's
  provisional threshold for the lowest level revisited beside it ("Decisions").
- The companion patch that hands the electrified series' NSSL the namelist's gravity.
- The wind's nudging time for a forced box on another world. Terluna's 2 hours is a tenth of the Moon's window of
  local time (0.82 days); Earth's windows last 40 minutes, so its boxes in block 4 need a time of their own, as a
  registry rule or a setting scaled with the window.
- The lab's writer gives the Open Moon today's orientation without a warning: its surface matches Terluna's unturned
  run at all but 8 of 2,048 grid points and differs from the turned run's at 531. Until the orientation check of
  block 2 is built, a lab run on the turned Moon takes the turn's surface and tilt from Terluna's run, as the
  column's forcing run did (29 November 2026).
- ExoPlaSim's two clocks (defect log A14, found on 18 November 2026 by the column driver): the dynamics, and the
  physics' tendencies they carry, step `sidereal_day/ntspd` seconds while the physics' own clock, the surface and the
  Sun step the solar day's share, 8.3% apart on the Moon. Its fix is patch 22 of the lab's series (`lab` 3cd1f81,
  merged in f2b918c): `NDYNSTEP` 1, `switches.dynamics_step = "physics"`, steps the dynamics by the physics' step, and
  the default keeps PlaSim's; registry entry A14 warns where a run keeps a step that departs more than 1%, a proposed
  threshold. The twin runs of 30 November 2026 sized the fix on the Open Moon (`lab/validation/twin_runs_a14_a15.json`
  on the branch `lab-twins`, 178e8c2): over years 6 to 10 of ten the run with the fix stood 0.53 K below the baseline,
  with 5.7% less column vapour and its rain within the noise, the baseline itself still warming. The effect the
  paper's count of A14 waited on is therefore known for one unsettled pair, and the count, the fix's default and the
  registry's threshold are open with the author.
- ExoPlaSim's damping times count in rotations (defect log A15, found on 29 November 2026 by patch 22's review):
  PlaSim converts the horizontal diffusion's times, the Rayleigh friction, the Newtonian cooling and the top sponge
  with the 24-hour day into rates of its scaled time, which runs on the sidereal day, so on the Moon each acts over
  27.3 times its stated length, the 5.6 days of temperature diffusion at T21 over about 153. Its fix is patch 23 of
  the lab's series (`lab` 326fd81, merged in a0117bd), off by default. The twin runs of 30 November 2026 sized it from
  the baseline they share with A14's: with the times at their stated lengths the lab's GCM stood 7.5 K below the
  baseline over years 6 to 10 and 8.8 K below in year 10, still cooling, with half the column vapour, the flow aloft
  nearly stopped and the sea site's rain moved from the afternoon into the night. The effect is of the first order,
  and three things bound it: no run reached balance; the fix strengthens the diffusion and the top levels' friction
  together, their shares unseparated; and the stated times are PlaSim's for Earth with a friction of 20 and 100 days
  on the top two levels, PlaSim's preset for the top two of its ten levels. The follow-up of the same day
  (`lab/validation/twin_runs_a15_followup.json`, `lab` 5bf0b99, from 17a71f8) separated the fix's parts: the friction
  on the top two levels carries 5.66 of the 7.46 K of cooling over years 6 to 10 and the diffusion alone 0.58 K. On
  the lab's fifteen levels the second of those levels, σ 0.12, sits where the jet peaks, so the friction at its
  stated 100 days brakes the jet itself. Near level by year 30, the run with the fix stands at 294.6 K, 10.5 K below
  the baseline's 305.1 K, with no frozen surface. PlaSim returns the damped kinetic energy as heat, and sinks of
  0.03 to 0.17 W/m² account for no real share of the cooling. The spectra bound the diffusion alone: under PlaSim's
  conversion kinetic energy and the humidity's variance pile toward the truncation, under the stated times the tail
  is cut hard, and the slope keeps one value at about 7 to 14 times the stated times. A sweep of all the times
  together, at 13.7, 6.8, 3.4 and 1.7 times the stated, moved the surface temperature at every halving, the friction
  driving most of it, so the climate follows this setting through the whole range, and the sea site's rain switches
  from the afternoon to the night between 6.8 and 3.4 times. Open with the author: the fix's default; the
  friction's levels and times, which the runs leave without a physical anchor; the diffusion's times within the
  spectra's range; a run with the fix, the friction held as the baseline has it and the diffusion in that range,
  beside an Earth control's spectra, as the candidate for a corrected setting; and whether the paper counts A15.
  That candidate ran the same day with the diffusion at 10 times its stated times
  (`lab/validation/twin_runs_a15_candidate.json`, `lab` 1ac08e1, from cab1f07): it stood 0.06 K from the baseline
  and failed one of its four fixed statements, its humidity's variance still rising toward the truncation aloft. The
  lab's Earth control, ten model years from a cold start and steady in its spectra from the second, then showed the
  model at home cutting its last five wavenumbers as the Moon's runs do at the stated times, and the two worlds'
  smallest waves turning over in about the same time, the Moon's 3.7 times shorter under winds three to four times
  weaker. The rule of one slope, which gave the range of 7 to 14 times, therefore asked for a shape the model lacks
  where its times were chosen, and the evidence for the diffusion stands with the stated times under patch 23's fix,
  the run already made with the diffusion as stated and the friction held weak: 0.58 K cooler than the baseline,
  cloud cover 0.04 lower, 9% less rain and a largest wind at 76% of the advective limit. The top friction has no
  anchor: every run that stays near the design climate holds it 27.3 times weaker than stated, close to leaving it
  out. Open with the author: the default, the friction's levels and times, a settled Earth control at a second
  resolution to firm the spectra's reading, and the paper's count.
- The lab's GCM leaves Terluna's climate from Terluna's own state (the twin runs' baseline, 30 November 2026): under
  Terluna's calibrations and on its turned surface the series of 23 patches warmed from 301.5 K in its first year to
  304.2 K in its tenth, still gaining 1.2 W/m² at the top, and over years 6 to 10 stood 3.1 K above Terluna's years 45
  to 49 with 30% more rain, 23% more column vapour and a cloud cover of 0.47 against 0.38. The series lacks four parts
  of that run's physics (the equinox's regression, the cold cloud's factors, Terluna's snow edits and the depth test
  in pascals), and the calibrations, the sunlight's scale among them, were fitted under Terluna's physics. Before the
  lab's GCM stands beside CM1 boxes forced from Terluna's climate, either those parts are ported or the lab's own
  calibration is run; which, and when, is open. Carried to year 30 by the follow-up, the baseline levelled at
  305.1 K, 4.2 K above Terluna's years 45 to 49, with 32% more rain and 38% more column vapour. Under any damping
  that keeps the friction weak the lab's GCM levels near 305 K, about 4 K above the design, so the design climate is
  to be locked again once the friction and the physics the series lacks are settled; the diffusion's choice moves
  the lock by about half a kelvin and the friction's by up to 10 K. By a feedback of 1.6 to 1.7 W/m² per kelvin the
  4 K come to about 3% of the absorbed sunlight, a sunlight scale near 0.91 where the design run has 0.938, an
  estimate that runs to balance replace; a thirty-year run takes about 45 minutes on four processes.
- Tools the twin runs lacked (30 November 2026): `burn7.x` in the lab's environment misses its netCDF C++ library on
  both machines, so the runs' grid fields came from ExoPlaSim's Python postprocessor with its transform compiled
  beside the runs, and a reader of the GCM's raw output belongs to the GCM runner's work; a plain `mpirun` of Open MPI
  5 binds each run to the first cores, so runs side by side start with `--bind-to none` until the runner places them;
  and `make check` on the compute machine needs its temporary folder on the drive (`TMPDIR`), since the job wrapper's
  test holds its tiny run back where the temporary folder's disk has less free than the budget keeps, 62 GB of
  memory-backed space against 100 GB. Reduction scripts on the compute machine cap numpy's threads
  (`OPENBLAS_NUM_THREADS=1`), after one ran on many threads and carried the load past the ceiling for about a minute.
- The GCM repeats bit for bit at one process count and parts between counts (the profiling round of 30 November
  2026, `lab/validation/compute_machine_profile.json`): from one restart its surface temperature agrees for about
  nine Earth days and then differs by 4–6 K at single points, while the lunar day's global means stay within 0.02 K
  and 1.6% of rain. The runs of one comparison therefore share one process count, as they share one machine, and
  the lab's rules for a comparison and its GCM runner, once built, are to state the count.
- CM1's threaded runs parted from one another through a fault in the released code, found and fixed on 30 November
  2026 (defect log A6, which Terluna met on the laptop and the profiling round met again in the lab's build; `lab`
  4bb4541). RRTMG's longwave driver threads its loop over rows and leaves three variables that space the layers
  above the model's top out of the loop's private list, so that a column can take another column's spacing; in a
  box, whose tops stand at nearly one pressure, the borrowed spacing differs in its last bits, and the convection
  grows the difference. Patch 13 of the lab's CM1 series names those variables and the other per-column variables
  of the two radiation drivers and of `calcksquick` in four private lists, with no switch and with one thread's
  results unchanged byte for byte, and with it the sea box's first model day is the same 34 files on 4, 8 and 16
  threads. The coupling boxes take the build of the new series, which each machine compiles first. Open with the
  author: whether the paper counts A6 among the released codes' defects, whether the draft report
  (`models/cm1/upstream-threaded-loops.md`) goes to CM1's developer after a reading of the forum and of any later
  release, and whether Terluna, whose builds keep the fault, is told. Four further loops off the lab's path share a
  variable by a reading of the source alone, recorded with the defect.
- A record of code 52, the Sun's declination, held a NaN at step 1,286 in both of patch 22's two-day test runs on
  the Moon from a cold start, with the fix on and off: an output fault still to be traced and classed.
- The array's line (`lab/design/array.md`): the films' spectral functions wait on Terluna's thin-film model
  (`protection/model.py`) and escape model; the dimmer's form, reflecting or absorbing, is the author's choice, open
  in Terluna's records too; the record of the new machine's processor, NPU, system and disk at its set-up; and the
  measurement of the NPU on the device, which settles the open question of its usefulness.
- `models/check_patches.sh` orders the files it hashes by the caller's locale, so its CM1 digests change under the C
  locale; the lab's builds pin en_US.UTF-8 meanwhile. The script and its digest files move to the C locale in a change
  of their own.
- The [basin comparison](lab/design/open_moon_seas.md) leaves the coupled equilibrium open. Before saline water
  cools to 273.15 K in a calculation, the ice scheme needs local salinity-dependent freezing points and a salt budget
  during freezing and melt. Multidecadal cycle searches await a specific question and stopping criterion.
- The optional CM1 NSSL joint-transport patches in the [transport](lab/design/open_moon_transport.md) and
  [cloud](lab/design/open_moon_columns.md) studies still need checks of full dynamical water budgets, cloud
  boundary fluxes and sensitivity to grid spacing and time step.
