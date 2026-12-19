# The target stage: a lock found within one steered run

The lab's design for the target stage, proposed and accepted on 6 December 2026 (the author's decisions, section 10).
It rests on reading, arithmetic and one run steered by hand; the stage is unbuilt. The target stage finds a lock, the
value of a scenario's knob at which a target holds: first the sunlight scale that holds the global-mean surface
temperature at the scenario's reference temperature. In the earlier design it took secant steps over whole GCM runs.
In this one it corrects the knob within one run, after each model year, from the energy that year gained or lost
([architecture.md](architecture.md), "Calibrations, envelopes and loops"; [plan.md](plan.md), stage 5). Each run named
here waits on the author's word.

Tags: [run] a reading of the lab's own runs, one realization at T21; [read] a named source; [calc] arithmetic
here, by uncommitted scripts on the records' yearly series and on the rule; [exp] an expectation that no run of
the lab has tested, beside its test; [prop] a part still proposed.

## What changes and what stays

| | Earlier design | This design |
|---|---|---|
| The search | Secant steps over three or four whole runs of 20 to 30 model years, six at most | One run: the knob corrected after each period, then held constant |
| What a run contributes | The mean of its last ten years | Every period's balance and temperature |
| First guess and start | A scale of 1 in a first run; the study's start | The store's series and restart states; for an empty store, a cold start at the target |
| The sea during the search | The scenario's depth | The scenario's depth; a thin slab waits for the waterworld work (section 4) |
| The knob's range | Unbounded | Bounds declared with each scenario, with their basis; none by default |
| The answer | A scale, within 0.1 K or stopped after six runs | A scale with its uncertainty and one of five verdicts, "out of reach" among them |
| Order with a calibration | The lock first in each pass of the fixpoint, then the refit | The world held at the target, the fit made there, then the lock |
| Output | Full output from every run | A row a period from the search; full output from the record |
| Cost | Priced by `plan` from past wall times | Stated before the start as a range with a limit |

Five things stay: the scenario's `sunlight.scale = "to-reference-temperature"` and its target,
`air.reference_temperature_k`; the tolerance of 0.1 K and a record of ten model years at a constant scale; the
scale's entry into a run as a calibration; the stage's place inside the fixpoint and in plan stage 5; and its
runs' keys, queueing and checks before each start.

## 1. The readings behind the design

The design's basis is the lab's lunar run of 6 December 2026: thirty model years at a sunlight scale of 0.938 under a
refitted longwave table, drifting for 25 years from 300.3 K to 289.5 K [run: `lab/validation/lunar_refit_run.json`;
[gap_series.md](gap_series.md), section 23]. Its first year lost 9.9 W/m² while absorbing 202.2, which places the lock
for 300.3 K at 0.938 × (1 + 9.9/202.2) = 0.984 [calc]. A prediction of its end from one feedback gave half of the
cooling found, the response reading 1.14, 0.18 and 1.48 W/m² per kelvin over three stretches. The table, fitted at 305
K, left four times its bound at 289.5 K, and a search proposed for the design temperature included a run at a scale of
1.03, above the 1.00 of the Sun's light through the shield.

The same day the lab steered one run by hand, with a rule fixed beforehand and applied at each year's end [run:
gap_series.md, section 24; `lab/validation/lunar_sunlight_sweep.json`]. Two model years at three scales from a start
near the target placed the lock at 0.9910, and a run corrected year by year held 300.3 K after six years at 0.9925, in
17 minutes of machine time. Three of its readings enter this design. The net flux rose by 181 W/m² per unit of scale
where absorbed sunlight proportional to the scale gives 215, so the stage takes the gain from the store's rows
wherever two knob values stand there (section 4). The term in the temperature did the cooling that a rule on the net
flux alone leaves to the world's own relaxation. And the scale that each year implies rose by 0.005 across the six
years, five times the yearly noise, so two held years bound the lock to 0.9925 to 0.995 and the record at a constant
knob is where a lock is stated (section 3). On the held state the table in force stood 6 W/m² from the reference, and
a table fitted there moves the lock by about 0.03 (section 6).

| Quantity | The Open Moon, fifteen levels | The Earth control, ten levels |
|---|---|---|
| Model year; its wall time on 4 processes | 357.5 days; 172 s [run] | 365 days; 104 s [run] |
| Balance per unit of scale, g = A/s | 215.5 W/m² [calc] | 240.2 W/m² [calc] |
| Heat capacity C, from the yearly series | 2.3 to 2.6 × 10⁸ J/m² per kelvin [calc] | 1.8 to 2.0 × 10⁸ [calc] |
| Feedback λ; C/λ | 0.80 W/m² per kelvin over the course, 1.4 to 1.7 in the twin runs [run]; 4.5 to 9.5 model years [calc] | 1.2 to 1.6; 3.7 to 5.0 years [calc] |
| Yearly spread when settled: balance; temperature | 0.21 W/m²; 0.05 K [run] | 0.15 to 0.19 W/m²; 0.07 K [run] |

Of the lunar capacity the 50 m slab holds 0.83 × 10⁸ J/m² per kelvin, the air 0.75 × 10⁸ and the vapour that left
the air between the two states 0.46 × 10⁸ [calc]. Earth's column comes from the corrected control's thirty years
from a cold start (`lab/validation/earth_convection_settled.json`).

## 2. The steering rule

After period k of length P, from the period's means of global surface temperature T, net flux at the top N and
absorbed sunlight A, the stage sets the knob s for the next period toward the target T*:

```
s(k+1) = s(k) + γ · [ (λ̂ + Ĉ/3P) · (T* − T(k)) − (N(k) − N₀) ] / g(k),        g(k) = A(k) / s(k)
```

The gain g is the balance gained per unit of knob: the store's fitted value where its rows hold two knob values
(section 4), and otherwise, for the sunlight scale, the period's own A/s, which overstated the Open Moon's measured
gain by 19% [run]. The heat capacity Ĉ and the feedback near the target λ̂ come from the store's series (section 4),
or else from the specification's slab, air and soil and from 0. N₀ is the net flux at which the configuration's
settled runs stand (section 3), and γ is 1, halved where successive corrections alternate in sign without shrinking.

The bracket is the imbalance wanted less the imbalance measured, the wanted one closing a third of the temperature
error within a period beside the flux by which the world's own response opposes it. At the rule's fixed point the
balance is N₀ and the temperature is the target whatever values Ĉ and λ̂ have, so the two estimates set the speed
alone, and the feedback on which the lab's prediction failed enters nowhere else. A step changes the balance by 10
W/m² at most, 0.046 of the Open Moon's scale and the size of the first-year loss under which the lab's run kept
every field finite [run], and it keeps the knob within its bounds.

On a linear energy balance stepped in periods, the error falls to 0.2 to 0.6 of its size each period while λ̂ lies
between half and twice the true feedback, and to 0.5 to 0.9 with λ̂ at 0, for λP/C from 0 to 3, a range that holds
the Open Moon's 0.10 to 0.22 and Earth's 0.20 to 0.27. The iteration stays stable while Ĉ overstates the capacity
less than sixfold and the realised gain stays below twice g [calc: the eigenvalues of the rule's map]; in the
lab's run a change of 12.5 W/m² in the table became 18.2 in the first year's balance, a factor of 1.46 [run].

The period is one model year, on which the model's calendar closes the day and the seasons: 357.5 days on the Open
Moon, 365 on Earth, and about 300 to 500 days under ExoPlaSim's calendar rule for rotation periods up to 20 days.
Beyond them the model year holds twelve model days, 8.7 years at a rotation of 243 days [calc, from the rule in
[world_spec.md](world_spec.md)]; where so slow a rotator has no seasons, the stage takes the least whole number of
solar days that spans 360 days [prop].

## 3. The stop, the record and the stated uncertainty

Steering ends once three successive periods each lie within 0.1 K of the target and each yield a correction
below twice one period's noise, 0.002 of the Open Moon's scale. The mean of their estimates of the lock,
ŝ = s + [λ̂ (T* − T) − (N − N₀)]/g, is the scale of the record: ten periods at that constant scale, with full
output. The record passes where its mean lies within 0.1 K of the target and the line through its yearly
temperatures changes by less than 0.1 K across it; a failed record takes one correction on its own means and runs
again, three records at most. From a start within 1 K the halving and the stop's three periods take five to
seven periods [calc], so a lock takes 15 to 17 model years where the earlier design's runs take 60 to 120.

The lab's settled Earth control keeps a net flux of −0.32 W/m² at the top, which read as an imbalance would move
Earth's lock by 0.2 to 0.3 K [run; calc]. The rule therefore subtracts N₀, read from the store and updated from
periods whose temperature holds, and the record's test rests on temperature and trend alone.

With the scale the stage states its standard error, the held temperature with its trend, and the temperature the
scale holds in the long run, the held mean plus the trend times C/λ. On the Open Moon's spread a ten-year record
resolves the scale to ±0.0003 and, at its C/λ of 4.5 to 9.5 years, the long-run temperature to ±0.03 to 0.06 K,
each one standard error [calc].

## 4. Reaching the target: the store, the start state and the thin sea

Under the rule a small error halves each period at any depth of sea, while a large one closes at the capped 10
W/m², 1.3 K a model year on the Open Moon [calc]; the time to a lock therefore depends on the start. For every
run the store keeps a series of one row a period (the configuration's key, the knob, the slab's depth and the
means of surface temperature, net flux at the top, absorbed sunlight, vapour, ice and snow), under 1 kB a row, and
the restart at each run's and each phase's end, 8.4 MB on fifteen levels [read: a restart on the research drive].

Runs belong to one configuration where their resolved inputs (the input files by hash, the build, the level set, the
calibrations) agree apart from the knob's own entry, `GSOL0` in `planet_namelist` for the sunlight scale: `base` and
`refit`, whose longwave tables differ, are two [run]. The first guess is a least-squares fit of N − N₀ = g (s − s*) −
λ (T − T*) to the configuration's rows within 3 K of the target, which returns the lock s*, λ̂ and, from rows at two
knob values, g; settled runs at two scales reduce it to the earlier design's secant step, and one drifting year to
the 0.984 of section 1. The start is the restart nearest the target in temperature among runs on the same grid, level
set and surface, on the side from which the wanted imbalance lies within the knob's bounds. By section 24's 0.9925 the
Open Moon's lock stands within 0.008 of its upper bound, where the remaining scale adds 1.4 W/m² at most and warms the
world by 0.2 K a year, so the stage starts warm [calc].

With an empty store the stage takes the scenario's stated first guess, or else the unscaled value, and the first
period then measures g and the balance. The start is a cold start at the target: PlaSim starts its air on a
profile whose ground temperature is `TGR`, its sea at the surface file's field, and its soil at the file's
`dtclsoil` or, where the file lacks it, at 273.16 K [read: `plasim.f90`, lines 1171 to 1196 and 1992 to 2079;
`oceanmod.f90`, lines 250 to 272; `landmod.f90`, lines 165, 319 and 1113 to 1122]. The lab's cold starts so far
began with the soil at 273.16 K, and its deepest layer took an e-folding time near 3.8 years to close on the top
one [run: gap_series.md, section 18]; that a start at the target shortens the settling is an expectation, tested
by run 3 of section 9 [exp].

The thin phase waits for the waterworld work (the author's decision of 6 December 2026): until then the stage searches
at the scenario's depth, and the phase stays unbuilt with its expectation untested. A thin sea, a slab of a few metres
in place of the scenario's, shortens the approach where the sea holds most of the heat: a 5 m slab divides the
capacity by 3.7 on Earth and by 1.5 on the Open Moon, whose air and vapour hold as much as its sea, and a 2.5 m slab
divides it by about 7 on an all-ocean world under Earth-like air [calc]. A thin slab also swings with the sunlight's
cycles: at 5 m by ±1.9 K over the lunar day and ±23 K over Earth's year for each 100 W/m² of amplitude in its heating,
ten times its swing at 50 m [calc]. Whether a sea that swings so holds the same mean climate is untested, and worlds
with long days or strong seasons are the weak case [exp]. The stage therefore takes the thinnest slab, 2.5 m at least,
whose swing under each cycle of the sunlight at the top of the air exceeds the scenario's by 1 K at most, and skips
the thin phase where that depth passes half of the scenario's [prop]. Under that bound the stage skips it on both
worlds read so far and admits it on a world without seasons whose day is short or whose star stands still in its sky,
the waterworld study's anchors among them [calc]. After a thin phase the stage restarts at the scenario's depth from
the thin run's state, PlaSim reading `MLDEPTH` at every start [read: `oceanmod.f90`, line 208], steers again and
records there, so that every lock rests on the scenario's sea. A thin phase that leaves its swing bound or forms ice
the start lacked ends early, and the search continues at depth. Run 4 of section 9 tests the expectation and sets the
bound.

## 5. Bounds, verdicts and locks that depend on the start

For each knob that follows a target, the scenario declares the bounds and their basis (6 December 2026).
The lab supplies no default bounds. The Open Moon's direct sunlight scale runs from 0.80 at the deepest
dimming to 1.00 at full filtered sunlight, 1,236.12 W/m² perpendicular to the beam. A study seeking a star or an orbit can specify a range that
extends above its reference star's flux.

For an array, the [energy limits](array.md#energy-limits-for-the-array) apply alongside the direct
beam bounds (19 December 2026). Check each proposed setting with the corresponding reflections,
thermal emission and any exhaust that reaches the world. Report any excess separately from the
temperature verdict. A search at the direct beam limit can establish that a target is out of reach
for the specified array configuration. Other configurations can deliver different amounts of
energy at the same scale.

| Verdict | When | What the stage states |
|---|---|---|
| Locked | A record passes | The scale, its uncertainties and its branch: the start state, the side of approach, the record's ice and snow |
| Out of reach | The knob stands at a bound for three periods while the rule's next step lies beyond it | The shortfall of the balance at the bound, read within those periods; the temperature the world heads for there, first as the range of T + (N − N₀)/λ̂, then measured as the run continues at the bound until it settles |
| Unconverged | 30 periods, or three failed records [prop] | The series and the last estimate with its spread |
| Held under steering only | Each record at a constant knob leaves the target at a growing rate | The scale, the rate, and the absence of a stable state at the target |
| Dependent on the start | Two searches from opposite sides differ beyond their uncertainties | Both branches, each with its scale, temperature and ice |

A lock depends on its start where the world has more than one settled state at one knob value, as the albedo of
ice and snow can produce. One search finds one branch, so every lock states its branch, and the stage marks a lock
whose ice or snow area moved during the search by more than twice its yearly spread; a second search from the far
side of the target runs on request, at the cost of a search and a record. Between two stable branches steering can
also hold a state that a constant knob leaves, and the record then departs from the target at a growing rate, the
fourth verdict. The lunar run held no snow or sea ice down to 289.5 K, so one branch is expected for the Open Moon
near 300 K [run; exp]; the Earth control holds 20 to 33 million km² of sea ice across three configurations [run].

## 6. A calibration fitted at the target

The lab's longwave table stays within its bound of 2.5 W/m² over about 4 K of surface temperature, and at one
sunlight each round of fit and run would settle colder than the last, since a table fitted at 289.5 K sends 10.4
W/m² more to space there [run: gap_series.md, section 23]. For a calibration that holds only near the state it
was fitted on, the order is hold, fit, lock:

1. The stage steers to the target under the table in hand and holds there without a record.
2. One period with hourly snapshots supplies the columns for the reference pass and the fit.
3. The run continues under the new table: the stage moves the knob by the two tables' difference in the balance
   over g, and the temperature stays within the few kelvin over which the table holds.
4. A second snapshot period tests the new table on the state held under it. Within the bound the loop is closed,
   and the stage steers to its stop and records; beyond it, steps 2 to 4 repeat, three passes at most, and the
   product is then marked "calibration, unconverged after n passes".

On Earth under a fixed sea, the lab's one test with the surface held, a table fitted on the uncorrected state left
2.7 W/m² at the top of the state it produced, where the unheld lunar run left 10.3 to 10.7 [run: gap_series.md,
sections 21 and 23]. Two passes are therefore expected on the Open Moon [exp], at 22 to 28 minutes each (four to
six steered years, a snapshot year of 3 minutes and 15.7 GB, a reference pass of 7.5 minutes on 16 processes
[run]), where the earlier design holds a whole search in each pass. Where the fitted table asks more of the knob
than its bound allows, the stage returns "out of reach" under that table, an outcome that the lab's estimates of
0.98 to 1.02 for 300.3 K leave open.

## 7. Cost before the start, and what the stage writes

Before its first period the stage prints each phase's range of periods, wall time and disk, with the limit of
periods, and checks them against the machine's budget. For the Open Moon on 4 processes:

| Phase | Periods | Kept on disk | Minutes |
|---|---|---|---|
| Approach, where the start lies beyond 1 K | The distance over 1.3 K a period | The series and the newest two restarts, 17 MB | 2.9 a period |
| Steering | 5 to 7 | The same | 14 to 20 |
| Record | 10 | Full output, 2.8 GB | 29 |
| Each calibration pass | 1, with snapshots, the reference pass and the fit | 15.7 GB while the pass is open | 11 |

A lock from a start within 1 K of the target is thus estimated at 43 to 49 minutes and 2.8 GB, or 18 to 21
minutes on 16 processes at the machine profile's 74 s a model year, and a lock from a cold start at 52 to 72
minutes if the settling takes three to eight periods [calc; exp]. The earlier design's three or four runs take
3.8 to 5 hours by plan.md's 75 minutes a run, and 17 to 35 GB at the twin runs' 2.9 GB for ten model years [run].
In a search period the model writes its output, and the stage reduces it to its row in 0.2 to 0.3 s [run] and
removes the fields once the row and the restart verify, so that a search holds one period's output at a time,
under 0.3 GB.

## 8. Other knobs and targets

The rule applies to another pair where three things hold. The model reads the knob at every start, as `gsol0` enters
through `planet_nl` [read: `p_exo.f90`, lines 17 and 79], so that a period continues under a new value from the
same restart; the surface pressure fails, since the restart holds the air's mass. The knob acts on the energy
balance with a gain that the stage states, as A/s, or measures from a first probe step. And the target is a period
mean that moves one way with the knob across the bounds: a site's or a season's mean temperature qualifies,
steered through its measured slope on the global mean, while two knobs for two targets, or a target with no
one-way tie to the balance such as a site's rain, stay outside the stage. A target that is itself a balance, as
the sea's heat uptake under a fixed sea to which the lab fitted a reference humidity (gap_series.md, section 19),
fits with the temperature term dropped [prop].

## 9. Tests and validation runs

The rule is tested on a zero-dimensional energy balance with seeded noise, in the check suite's seconds [prop]:
section 2's decay factors; a lock found with no feedback supplied while the true one changes from 0.18 to 1.5
W/m² per kelvin; the stop under noise of 0.2 W/m² and a settled net flux of −0.3 W/m²; each verdict, on a target
beyond a bound and on an ice-albedo balance of two stable states; and a first guess within tolerance of 0.970
from Terluna's trial runs at 0.9655, 0.9685 and 0.970 fed as history, plan.md's acceptance check in a new form.
The validation runs, on the compute machine:

| Run | What it settles | Cost |
|---|---|---|
| 1. A known answer on the Open Moon: under `refit`'s table and from its start, the stage is asked for 289.5 K, where thirty years at a constant 0.938 settled | Whether steering returns the scale that a long constant run holds, within 0.001 of 0.938 [prop] | About 25 model years: 72 minutes on 4 processes or 31 on 16; 2.8 GB |
| 2. The Earth control from a cold start, asked for 291.9 K, where the corrected control settled at a scale of 1.00 | The rule under seasons and sea ice with N₀ at −0.32 W/m², within 0.001 of 1.00 [prop] | 18 to 25 model years: 31 to 43 minutes on 4 processes; 4.9 GB |
| 3. The Open Moon from a cold start at 300.3 K under the table in force, beside the lock of gap_series.md, section 24, 0.9925 to 0.995 under that table | Agreement of the two locks within their uncertainties, or one verdict of out of reach at 1.00; the settling from a cold start | 18 to 25 model years: 52 to 72 minutes on 4 processes; 2.8 GB |
| 4. Held with the thin phase. Thin-sea pairs: `refit`'s and the Earth control's settled states continued for ten years at 50 m and at 5 m | The shift of the settled mean, the balance and the ice under a thin slab's swing; the continuation at another depth | About an hour, side by side; 15 GB |
| 5. One round of hold, fit and lock on the Open Moon at 300.3 K | Whether the loop closes within 2.5 W/m² in two passes, with the target inside the bound of 1.00 | 1.2 to 1.4 hours; 16 GB while a pass is open |

## 10. Decisions

The rule's numbers (the third of the error closed a period, the cap of 10 W/m², the 3 K window on the store's rows,
the 360-day floor, the limits of three records and 30 periods) are proposed values kept as data, as architecture.md
keeps its thresholds. Five decisions were taken on 6 December 2026 (the author's):

1. **The design is accepted.** The steered search with the store, the bounds, the order for calibrations and the cost
   statement is the lab's target stage, built within plan stage 5. Its tests add seconds to the check suite, and runs
   1, 2, 3 and 5 of section 9 take 3 to 4.5 hours of the compute machine in all, each at the author's word.
2. **Every knob states its bounds.** A scale that follows a target declares its bounds in its scenario, with their
   basis; the lab supplies no default and no general cap. The Open Moon's are 0.80 and 1.00 (section 5). Their keys
   enter the scenario's schema with the stage's code, at the cost of two values in each such scenario and one loader
   test.
3. **The thin sea waits.** It divides the capacity by 1.5 on the Open Moon and by 3.7 on Earth, and under the bound of
   section 4 the stage would skip it on both. The phase and its test, run 4, wait for the waterworld work.
4. **Hold, fit, lock.** A calibration that holds only near the state it was fitted on is fitted with the world held at
   the target, and the lock follows, at 22 to 28 minutes a pass on the Open Moon; run 5 tests the order in 1.2 to 1.4
   hours.
5. **The validation runs' order.** Run 1 goes first (31 to 72 minutes), its answer being known; then run 2 (31 to 43
   minutes), which adds seasons and ice; then run 3 (52 to 72 minutes), beside the lock that gap_series.md, section
   24, found; then run 5. Runs 3 and 5 read the Open Moon's table, so where the decision on the correction's form
   (gap_series.md, section 25) changes that table, they follow it. Each run starts at the author's word.
