# Air meeting a barrier under low gravity: the terrain study

A proposal of 3 December 2026, with a first reading from existing output, an hourly reading from one repeated year
of the lab's lunar run, the software of its first stage and that stage's sizing, revised the same day once Terluna's
record of its runs over relief was read. The study asks how air that meets a ridge, a scarp or a rise from low to
high land moves under the Moon's gravity and under lunar-like gravity on other worlds: whether it crosses the
barrier or goes round it, which waves and downslope winds it makes, where it forms cloud and where its rain lands.
Terluna ran a ring and a box over real highlands in September and October 2026, which section 2 reports under
"What Terluna's runs over relief found"; the first wording of this note, that neither the lab nor Terluna had
studied the question, was wrong, the search behind it having looked for the terms of mountain meteorology in a
record filed under rings and terrain. The GCM carries the Moon's relief at T21, in cells 171 km wide, and each CM1
case of the lab so far stands over a flat sea [read: `lab/worldlab/cm1.py`]. Each run of the study starts at the
author's word.

Tags: [read] a named source; [calc] arithmetic and readings of model output here; [code] the lab's code; [lit]
published work, cited from memory and marked "to verify" until its source is read; [int] interpretation; [prop]
proposal. A back-of-envelope figure is named as one, and nothing here is a statement about the Moon's real climate.

## 1. The similarity argument

Air of wind speed U and Brunt–Väisälä frequency N has the kinetic energy to rise U/N against its own stratification,
so a barrier of height h is crossed where N h / U is small and blocks or diverts the low air where it is large. At
equal temperature structure N follows gravity: isothermal air at 300 K holds N = g (c_p T)^-½ = 0.00296 per second
under the Moon's 1.6242 m/s² and 0.0179 per second under 9.81 m/s² [calc]. At equal wind a lunar barrier therefore
acts as an Earth barrier a sixth as high, and the vertical wavelength of its hydrostatic waves, 2πU/N, is six times
Earth's: 21 km at 10 m/s, a back-of-envelope figure [calc].

The comparison becomes exact for dry air. With the temperature and the gas kept, multiplying every length and every
time by g_Earth/g_Moon = 6.04, the ratio of the scale heights (53.0 km against 8.78 km for CM1's dry air at 300 K),
leaves the compressible equations of adiabatic motion unchanged: speeds, the speed of sound, pressures and
temperatures keep their values, and N, a rate, takes the inverse factor [calc]. Dry flow over a lunar ridge of height
h and half-width a is then, in scaled coordinates, the flow over an Earth ridge of h/6.04 and a/6.04 at the same
wind, and a subgrid closure whose lengths follow the grid keeps the property [int]. A pair of runs built this way
tests the code: whatever separates the two holds a length or a time fixed at Earth's scale.

The processes that keep a scale of their own break the similarity, and they are the subject of the later stages:

| Process | What keeps its own scale | Expected consequence under the Moon's gravity |
|---|---|---|
| Rain | The drops' fall speed, which the lab's fall law lowers with gravity [read: `models/cm1/README.md`, core patch 04 and the lab's patch 04] | A drop falling from a cloud six times higher at a lower speed drifts farther downwind in scaled coordinates [int] |
| Saturation | Real relief, fixed in kilometres | Surface air of the lab's lunar boxes saturates after 4.4 to 6.2 km of lifting, against 0.7 to 1.0 km under Earth's gravity [read: `gap_series.md`, section 12], so relief below about 4 km lifts it short of cloud [int] |
| Boundary layer | Roughness lengths and the surface layer's depth, in metres | The mixed layer's depth against the barrier's height follows the heating over a day of 29.53 days [int] |
| Radiation and the day | Radiative times in seconds; 14.8 days of sunlight and of night | Slopes heat and cool through many crossing times, and a drainage wind feels a sixth of Earth's pull along the slope [int] |
| Rotation | The Moon's 27.3 days | At 30° the Coriolis parameter is 2.7 × 10⁻⁶ per second; the Rossby number of a ridge 100 km in half-width is 4.4 and the deformation radius of air blocked by 3 km, N h / f, is 2,440 km, beyond the Moon's radius of 1,737 km, so blocked air spreads over a whole basin [calc, from the night medians of section 2] |
| The winds | The GCM's own circulation | Section 2 |

## 2. A first reading from existing output

No model ran for this reading. It takes the GCM run that forces the lab's lunar boxes, Terluna's turned design run
read in place, over five settled years: 600 records, each a mean over a tenth of a solar day (70.9 hours), on fifteen
levels at T21. For each column and record a script lays the levels' heights by the hypsometric relation and forms,
for a barrier of height h, the bulk dry stability of the layer the barrier fills, N² = (g/θ)(θ(h) − θ(2 m))/h, the
speed U of the vector-mean wind over that layer, and N h / U; a neutral or unstable layer counts as N h / U = 0. The
record `lab/validation/terrain_regimes.json` holds the method, the shares by band of latitude and by quarter of the
solar day, and the scripts' location.

Medians over land columns and records, weighted by area, with the shares of columns and records in the classes that
cross (N h / U below 0.5) and that go round or stand blocked (above 2) [calc]:

| Barrier | Day: N (10⁻³/s), U (m/s) | Day: N h / U | Day: below 0.5, above 2 | Night: N, U | Night: N h / U | Night: below 0.5, above 2 |
|---|---|---|---|---|---|---|
| 1 km | 0.76, 1.9 | 0.39 | 55%, 14% | 2.39, 1.0 | 2.2 | 3%, 57% |
| 3 km | 1.31, 2.2 | 1.7 | 26%, 44% | 2.16, 1.2 | 5.5 | 0%, 97% |
| 5 km | 1.52, 1.9 | 3.7 | 12%, 72% | 2.10, 1.1 | 9.4 | 0%, 100% |
| 8 km | 1.66, 1.4 | 8.9 | 2%, 94% | 2.05, 1.0 | 15.7 | 0%, 100% |

By day 41% of the columns and records hold a neutral or unstable first kilometre, and the afternoon is the quarter
that lets the most air across: its median N h / U is 0 at 1 km and 0.98 at 3 km, where late night gives 2.5 and 6.5.
The depth of air under a crest with the energy to reach it, U/N, has a median of 2.6 km by day for a 1 km barrier,
falling to 0.9 km for 8 km, and 0.4 to 0.5 km at night. Over the sea, whose air meets a coast's scarp, a 1 km
barrier gives medians of 0.14 to 0.52 by day and 0.23 to 1.2 at night across the three bands. The lab's own lunar
run, the twin runs' `base`, agrees in scale: its records' winds on the six lowest levels have an rms of 2.3 to
2.8 m/s and a largest value of 7.8 to 9.7 m/s in year 10, and at the sea site its median N h / U is 0, 1.6, 5.9 and
12.9 for the four heights [calc].

The relief these classes stand for is common. In LOLA's heights, windows of a T21 cell's width (5.6°) hold a relief,
the 98th less the 2nd percentile of the radii, with a median of 3.7 km; it exceeds 1 km over 90% of the surface,
3 km over 66%, 5 km over 18% and 8 km over 0.7%, sea floors included [calc]. The GCM's own heights span 8.5 km, and
its neighbouring cells step by a median of 0.31 km, by more than 1 km in 16% of the pairs and by more than 3 km in
0.5% [calc].

Three results follow [int], stated as the hourly reading at the end of this section leaves them; the table and
the figures above stay as the record of what the 70.9-hour means gave. First, the lunar air of this GCM crosses
relief of 1 km by day, and at night it meets 1 km mostly in the middle class, N h / U between 0.5 and 2 in 57% of
the columns and hours and above 2 in 35%, where the means placed 57% above 2. Before relief of 3 km it goes round
or stands blocked through the night and in 30% of the day's columns and hours, where the means gave 44%, the
afternoon letting the most air across (N h / U below 0.5 in 40%); before relief of 5 km and more it goes round or
stands blocked through most of the day and all of the night. Second, the weak stability and the weak wind
offset each other: the back-of-envelope figure of section 1 assumed 10 m/s, and the GCM's hourly low-level winds
over land, with medians of 1.3 to 3.0 m/s and 90th percentiles of 2.3 to 5.3 m/s where the means gave 1 to 3 m/s,
return U/N to 0.6 to 0.7 km at night and to 1.2 to 2.6 km by day before relief of 3 km and more, the scale of
Earth's 1 km at 10 m/s and 0.01 per second, so a lunar barrier acts here about as an Earth barrier of its own
height. Third, this air meets real lunar relief of 3 km and more blocked at night and relief of 5 km and more
blocked by day, where flow around barriers, with drainage and slope winds over the long day, matters more than
mountain waves; the waves, breaking or whole, belong to relief up to about 3 km by day and near 1 km at night.

The reading has three limits. Each record averages 70.9 hours, so a wind that turns within a record enters below
its speed, although the lab's own run gives the same rms from its records' fields; the hourly reading measures the
loss, an eighth of the day's median wind and up to a fifth of the night's. The wind's angle to a barrier is
unknown, so the whole speed stands for the component across it and N h / U is a lower bound for a ridge met
obliquely. And the winds are those of a T21 model over cell-mean heights, which holds no slope wind, no channel and
no barrier narrower than 171 km.

The classes take their thresholds from published work, each to verify against its source [lit]: waves over a two-dimensional
hydrostatic bell-shaped ridge overturn from N h / U near 0.85 (Miles and Huppert 1969); air meeting an isolated hill
stagnates and splits from N h / U near 1.1 to 1.3 (Smith and Grønås 1993), with lee vortices below a Froude number
of 0.5 (Smolarkiewicz and Rotunno 1989); the layer below h(1 − U/(N h)) goes round a hill and the air above it
crosses (Sheppard 1956; Snyder and colleagues 1985); and linear theory gives a hydrostatic ridge of this shape the
drag (π/4) ρ N U h² per unit length (Smith 1979).

### The hourly reading

A mean over 70.9 hours hides the wind that turns within it, so one year of the lab's own lunar run was repeated
with hourly output [calc; record `lab/validation/terrain_regimes_hourly.json`]: the twin runs' `base`, year 30, from
the restart of its year 29, with two entries of its main namelist changed (NSNAPSHOT 0 to 1, NSTPS 480 to 2), under
which the model writes its instantaneous state every second 30-minute step, 8,580 snapshots in 310 s of wall time
on 4 processes. The rerun's mean output and closing restart equal the original year's byte for byte. `base` stands
settled in year 30 at a global mean surface temperature of 305.2 K, 3.6 K above its first year, and its own
143-step means, read by the first reading's method, return the table above (medians of 0.40 and 2.1 at 1 km, 1.7
and 5.5 at 3 km), so the differences below belong to the averaging.

The first reading's functions read each hour over land, with U the speed of that hour's layer-mean wind. The halves
of the solar day lie within 90° of the subsolar longitude and beyond it, and "means" is the same reading on means
of the hourly fields over the original records of 143 steps [calc]:

| Barrier | Day, hourly: N (10⁻³/s), U (m/s) | N h / U; below 0.5, above 2 | Day, means: N h / U; shares | Night, hourly: N, U | N h / U; below 0.5, above 2 | Night, means: N h / U; shares |
|---|---|---|---|---|---|---|
| 1 km | 0.22, 2.9 | 0.08; 70%, 5% | 0.24; 63%, 7% | 2.43, 1.5 | 1.55; 8%, 35% | 2.0; 5%, 50% |
| 3 km | 1.23, 3.0 | 1.1; 34%, 30% | 1.4; 30%, 37% | 2.27, 1.6 | 4.2; 0%, 90% | 5.2; 0%, 94% |
| 5 km | 1.51, 2.6 | 2.7; 16%, 62% | 3.2; 13%, 68% | 2.23, 1.4 | 7.7; 0%, 99% | 9.1; 0%, 100% |
| 8 km | 1.62, 2.0 | 6.4; 4%, 90% | 7.3; 2%, 94% | 2.08, 1.3 | 12.9; 0%, 100% | 14.5; 0%, 100% |

A record's mean hides an eighth of the day's wind and up to a fifth of the night's: the hourly median U stands 1.13
to 1.17 times the means' by day and 1.12 to 1.27 times at night, while N keeps its night median within 1%, so that
the medians of N h / U fall by 11% to 22% at night and by 12% to 20% by day before 3 km and more [calc]. The wind
holds its direction through most records, the speed of a record's vector-mean wind being 0.85 to 0.87 of its mean
hourly speed by day and 0.79 to 0.88 at night. On the six lowest levels the hourly wind has medians of 2.2 to
2.6 m/s, 90th percentiles of 4.4 to 5.2 m/s and largest values of 13.9 to 16.7 m/s, where the records' mean winds
have 1.9 to 2.2, 3.6 to 4.4 and 8.2 to 10.3 m/s.

Of the three results the second stands, and the first and the third change in two places [int]. At night the air
before 1 km falls mostly between 0.5 and 2 (57%), where published thresholds place breaking waves and a flow that
splits in part, with 35% above 2 where the means gave 50%; and by day the air before 3 km stands above 2 in 30%,
where the means gave 37%, beside 34% below 0.5. The night before 3 km and more and the day before 5 km and more
stay blocked. For ridge cases at these conditions the record proposes the layer's wind at its median and at its
90th percentile, in the morning, the afternoon and the night, with the stability found beside it [prop]: nine
stable pairs with N h / U from 0.27 to 4.4, and three neutral pairs by day, when a 1 km ridge stands inside the
mixed layer.

The hourly reading keeps the first reading's limits of angle and of T21, whose cells 171 km wide over cell-mean
heights hold no slope wind and no barrier narrower than a cell, and it adds three: it holds one year of a run 3.6 K
warmer than its start; a snapshot holds its lowest winds ahead of the step's friction and mixing [code: `plasim.f90`
calls `snapshotsp` ahead of `spectrald`], which raises U of the first kilometre by 4% to 5% against the run's own
means; and the lowest level's wind, at about 0.3 km, stands for the 10 m wind that the snapshots lack, which lowers
the 1 km medians of N h / U by 9%. Nothing here is a statement about the Moon's real climate.

### What Terluna's runs over relief found

Terluna's record of its CM1 work (`climate/crm/README.md` at commit 0800daaf) holds three results that bear on
the study, each a run of Terluna's own build of that date [read].

**A ring over highlands** ("Tilted rings"). On 29 September 2026 a great circle tilted 70° ran with its ground at
real heights, smoothed to slopes of at most 0.19 and reaching 8.3 km, beside a flat twin. For eleven model days the
low-lying places stayed within 0.4 °C of the flat ring's air, and the high ground ran about 1 °C cooler for each
kilometre. As night reached much of the high ground, gales broke out along the whole ring: a median wind at 10 m
of 7 to 10 m/s against 1 to 2 m/s in the flat twin, jets of 30 to 35 m/s through the lowest 2 km and 55 m/s aloft,
as strong over the seas and level land as on slopes. The record gives air forced over 8 km mountains in two
dimensions as the likely cause, and the ring was stopped at day 13. Terluna's decision of that day keeps its rings
flat and leaves the highlands' own weather to a box in three dimensions (`research/decisions.md`).

**A box over highlands** ("A box over the highlands"). On 1 and 2 October 2026 a box of 64 × 64 columns of 6.0 km,
385 km square and wrapping round on all four sides, ran over real ground from sea level to 6.9 km at 44.7° S,
246.1° E, the second time with each column held and forced at its own height; each run of two lunar days took 6.4
and 7.7 hours on 8 threads. Over the second lunar day cloud covers 1% of the box and 0.2 and 0.09 mm of rain fall
in a lunar day. The wind at 10 m blows up the slopes through the sunlit hours at 0.8 to 1.7 m/s and down them at
night at 0.2 to 0.9 m/s; at night the valleys run 0.28 and 0.17 °C colder than the ridges beyond what their heights
give; and the first run's rain falls three times as heavily on slopes the wind blows up as on those it blows down.

**The equatorial ring's winds** ("What the ring shows"). At 1 km the ring's wind has a median of 2.4 m/s, a 99th
percentile of 8.4 m/s and a largest value of 14.1 m/s, and at 10 m medians of 1.0 m/s over land and 1.7 m/s over
the sea. A model that resolves its storms thus gives winds of the scale the GCM's hourly winds have above, medians
of 2.2 to 2.6 m/s and largest values of 13.9 to 16.7 m/s [int].

Two matters stay open after these runs [int]. The box wraps round on every side, so its air returns to it: the box
shows the winds its slopes make, and it holds no air mass that arrives at a barrier and crosses it or turns aside.
And each run predates the correction of CM1's simple boundary layer, found on 21 October 2026, before which, by the
same record, every ring and box put 30 to 50% more of its surface's heat and water into its air than its surface
fluxes say and dragged its low wind harder, so the slope winds and the air near the ground carry that bias. The
ring's gales also set a limit on this study's own first stage: where the readings above find the air going round a
barrier, before relief of 3 km and more at night and 5 km and more by day, a case in two dimensions forces that
air over the crest.

## 3. The study in stages

**Revised on 3 December 2026** [prop]. The table below was drawn before Terluna's record was read, and it stands
with three changes. The runs of stage (a) are held (the author's decision of that day): the stage serves as the test
of the code and for relief the air crosses, N h / U up to about 1, and its ridge in two dimensions is unfit for
relief the air goes round. Stage (b) keeps to the same relief. Stage (c) loses its section in two dimensions and
becomes two candidates in three, each waiting on the author's word: Terluna's highland box repeated in the lab's
corrected series, which needs the terrain patches of plan stage 3 and whose run would take a few hours by
Terluna's 6.4 to 7.7 hours on 8 threads; and a box with open sides, an incoming wind and one barrier, the case that
holds an arriving air mass, which is unsized. For dry air the question of crossing or going round needs no lunar run
of its own: by the similarity of section 1 it is Earth's problem at the same N h / U and the same shape, so the
published thresholds of section 2 apply at the values the readings give [int; lit, to verify].

| Stage | What runs | What it decides for the lab | Marks, stated before any run [prop] | Cost |
|---|---|---|---|---|
| (a) Dry ridge | A two-dimensional ridge in dry air of constant N and U under the Moon's gravity and its scaled twin under 9.81 m/s², at N h / U = 0.5, 1 and 2, values inside the range the hourly reading of section 2 gives real ridges at the median wind (0.27 in the morning and 1.6 at night for 1 km; 0.89 to 4.4 for 3 km, whose night value lies beyond them): six runs of 50 a/U, and the control of mark 2 | Whether CM1 with terrain under 1.62 m/s² gives the twin's flow in scaled coordinates, and so whether its terrain dynamics hold a length or time at Earth's scale; whether the grid and the Rayleigh layer return linear theory | 1. At 0.5, where the flow stays laminar, the pair's u, w and θ′ at equal x/a and zN/U, and its pressure drag over ρNUh², agree within 1% of their largest values over 30 to 50 a/U. 2. At 1 and 2, where the waves break, the pair's means over 30 to 50 a/U of the drag, of the largest surface wind and of the blocked layer's depth agree within 10% and within twice the spread of a control, a second lunar run at 2 whose ground temperature differs in its last digit. 3. At 0.5 the drag is 1.0 to 1.3 times (π/4)ρNUh², steady within 5%, and the vertical wavelength lies within 5% of 2πU/N. 4. At 1 the lee slope's surface wind passes 2U and the TKE scheme mixes air aloft. 5. At 2 the upstream surface wind falls below 0.2U through a layer within 30% of h/2 | Six runs and the control: 29 minutes each on one thread, 3.4 thread-hours and 3.4 GB in all, about half an hour of wall time side by side (section 5) |
| (b) Moist ridge | The pairs of (a) with vapour and the lab's rain, a ridge below the saturation level (2.5 km) and one above it (6 to 8 km), radiation and surface fluxes still off | Whether lunar relief of a stated height forms cloud, and where its rain lands against the crest; how far the fall law moves the rain from the twin's landing place | Cloud forms where the ridge lifts surface air past its saturation level and stays absent below it; the twin's rain lands within one half-width of the crest in scaled x, and the lunar rain's displacement is reported against the ratio of fall time to crossing time | To size: (a)'s cost times the share Morrison's scheme adds, and a taller ridge needs N h / U near 6 or a stronger wind |
| (c) Real relief | One real barrier chosen from LOLA, a basin's rim of 3 to 5 km, first as a section and then in three dimensions, under the GCM's wind and stability by local time, with the boundary layer, radiation and the long day | Whether the GCM's cells of 171 km miss rain, cloud or wind that the barrier makes; which barrier flows the lab's waterworlds and constructed worlds need resolved | Set once (a) and (b) are read | A box of 96 × 96 columns at 2 km took 510 to 894 s a model day on 16 threads [read: `lab/README.md`], so a solar day in three dimensions costs about 6 hours on 16 threads [calc] |

Stage (c) waits on work that plan stage 3 already names: CM1 cases over land, the forcing of a case whose columns
stand at different heights (Terluna's terrain series, unchecked after the lab's), and a reader of LOLA's heights
for a case's ground.

**What stays out.** Rotation in stages (a) and (b), which the Rossby number of section 1 supports and stage (c)
revisits; a change to the GCM's terrain or to its drag; global or regional runs beyond one barrier; ocean waves at a
coast; dust; the electrified build; and a comparison with observed mountain waves on Earth, which would validate
CM1's terrain dynamics and belongs to the Earth control.

## 4. Stage (a) as written

The study file `lab/studies/ridge-similarity.toml` holds three lunar cases, their twins and the control [code]. The lunar wind
stands near the rms of the GCM's low levels and the stability at the night median of section 2; the ridge is
hydrostatic (N a / U = 10), and its waves are short against the scale height (0.15 H).

| | Moon | Twin |
|---|---|---|
| Gravity | 1.6242 m/s² | 9.81 m/s² |
| Wind U; stability N | 2.5 m/s; 0.002 per second | 2.5 m/s; 0.01208 per second |
| Half-width a; heights h for N h / U = 0.5, 1, 2 | 12.5 km; 625, 1,250, 2,500 m | 2.070 km; 103.5, 207.0, 413.9 m |
| Grid | 500 columns of 1,000 m; 240 levels of 125 m to 30 km | 500 columns of 165.6 m; 240 levels of 20.70 m to 4.967 km |
| Vertical wavelength 2πU/N | 7.85 km, 63 levels | 1.300 km, 63 levels |
| Rayleigh layer | from 18 km at 0.00055 per second | from 2.980 km at 0.003322 per second |
| Step; length | 20 s; 250,000 s, 50 a/U, in 12,500 steps | 3.311 s; 41,392 s in 12,500 steps |

`lab/worldlab/cm1_ridge.py` writes a case of kind `ridge` beside the thin path, and `worldlab.cm1` hands it such a
case, so that the lab's commands, keys, store and job wrapper serve it as they serve a forced box. A case states its
lengths, times and rates as they apply under its study's world, and a case that names another gravity is written as
the twin: each length and time times g_world/g, each rate times its inverse, the wind, the temperature and the
surface pressure kept. The writer gives CM1 the ridge h/(1 + (x/a)²) as a file of heights, a sounding of constant N
and U from a stated ground temperature at the scenario's surface pressure, and CM1's own mountain-wave namelist with
the case's entries: dry air, no radiation, surface flux, boundary layer or rotation, open lateral boundaries under
the Durran–Klemp condition, a Rayleigh layer under the top that relaxes toward the base state, the TKE closure from
the first step and a fixed step. CM1 r22.0 takes these through its own options, `itern = 4` for the heights and `isnd = 7` for the
sounding, so the case adds no patch to the lab's series (`models/cm1/README.md`, "Terrain from CM1's own options").

The gravity reaches CM1 compiled into its build, since registry entry B1 stops a case that hands another gravity
through the namelist until plan stage 3 has checked that build. A pair therefore takes two builds, the lunar build of
the lab's boxes and one at 9.81 m/s². The registry is evaluated on what a ridge case runs: its gravity, its build's
gravity and its stated physics, all 'none'; `cm1_damping_clearance_m` holds the height of the Rayleigh layer's base
above the crest; and the three warnings that read the soil, RRTMG's pressures and the planet's curvature are
reported unevaluated.

The writer refuses a case with physics other than 'none', a domain with more than one row, a crest nearer than ten
half-widths to an open boundary, a Rayleigh layer that begins less than one vertical wavelength above the crest or
is thinner than one, a top that holds no whole number of levels, intervals that hold no whole number of steps, a
forcing run and a variant. Moisture, another ridge shape, real relief, three dimensions, rotation and a land surface
stay refused until their stages.

Evidence state: the tests of `lab/tests/test_cm1_ridge.py` pin the values, the twin's scaling, the files and
entries, the refusals and the registry's checks, and they run a ridge of 32 columns for twenty steps on the lab's
lunar build where the store holds it; `lab/tests/test_jobs.py` runs a case without nudging windows through the
wrapper. These check the set-up. The marks of section 3 are unread until the runs, and a reader of the fields for
the drag, the blocked layer and the wavelength comes with them [prop].

## 5. Sizing

On 3 December 2026 the lunar ridge at N h / U = 2 and its twin each ran two segments of 1,250 steps, 10 of their 50
crossing times, under the lab's wrapper in a scratch store on the compute machine, and ran them a second time after
one change to the writer; `lab/validation/terrain_ridge_sizing.json` holds the timings and CM1's statistics. The
whole cases wait on the author's word.

**Cost.** A segment took 163 to 188 s on one thread beside other work, a mean of 172 s, and 90 s on three threads;
the sound steps take 48% of it [calc]. A case of ten segments therefore takes 29 minutes on one thread, the three
pairs 2.9 thread-hours and 2.9 GB, and the control of mark 2 another 29 minutes and 0.5 GB. The twin's build, at
9.81 m/s², compiled in 170 s on four jobs and stays in the store; the lunar cases take the build of the lab's
boxes.

**Stability.** Each of the four runs ended both segments normally and restarted from its first, the twin from a
restart at 4,139.17 s. Every statistic stays finite, and the largest Courant number is 0.39 in the lunar runs and
0.46 in the twin's. Within 10 crossing times the largest wind, found at the lowest level, reaches 9.9 to 10.1 m/s,
four times U, and the least wind at that level falls to −0.13 m/s [calc].

**The pair, and one change.** In the first round the pair's largest subgrid TKE stood apart from the fifth record,
0.030 against 0.0088 m²/s² after one crossing time. CM1's mountain-wave sample ramps the closure up over 1,800 s
(`ramp_sgs`, `ramp_time`), a time in seconds that spans 7% of the lunar case's first segment and 43% of the twin's
[code]. The writer now sets the ramp off, and in the second round the pair's statistics agree within a thousandth
of their largest values through 5.1 crossing times, the pressure perturbation of the impulsive start aside [calc].
From there the waves break and the pair parts: the least eastward wind at record 52, the largest vertical wind at
59, the TKE at 63, and over 10 crossing times the lunar case's largest TKE is 0.30 m²/s² against the twin's 0.18,
in both rounds.

Two causes are candidates [int]. A breaking flow amplifies differences at the last digit, and the twin's scaled
numbers round differently from the lunar case's; the control of mark 2 measures that spread, which is why the marks
of section 3 for the breaking cases were restated after this sizing, before any whole case ran. The second is a
number in CM1's TKE scheme: `turb.F` shortens the mixing length by the stability only where N² exceeds `nm_min`,
1.0 × 10⁻⁶ per second squared [code]. That threshold is a quarter of the lunar base state's N² of 4 × 10⁻⁶ and
1/146 of the twin's, so lunar air that is weakly stable mixes at the full grid length where the twin's is limited.
Should the pair part by more than the control's spread, the test is a patch that scales `nm_min` by (g/9.81)², with
CM1's value as its default, and a registry entry for the scheme at low gravity [prop].
