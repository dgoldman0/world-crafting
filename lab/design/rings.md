# Rings in the cloud-resolving model: their record, their use and the rings a world needs

A design note of 3 December 2026, by reading and arithmetic; no model ran and no code changed. It prepares two
decisions: how the lab sets up ring cases in CM1, and which rings are standard for a world. A ring is a
two-dimensional CM1 domain, in x and z, that closes on itself round the world along the equator, a circle of latitude
or a tilted great circle, so that the star crosses it once a solar day and each snapshot holds every local time. By
the author's direction of that day the equatorial ring serves as a base study for any new world, and which further
rings are standard depends on the world, its axial tilt and its relief among other properties. The lab's case writer
refuses a ring until plan stage 3 widens [code: `lab/worldlab/cm1.py`], and each run starts at the author's word.

Sources. Terluna is read at `0800daaf`: T "…" names a section of its `climate/crm/README.md`, R:n the row at line n of
its `research/decisions.md`, and "run folders" the cases' `progress.json` on its research drive; the lab at `1b1d97a`
and `PLAN.md` on main at `65f4380`. Terluna's results enter as comparisons; the lab reproduces none of its runs.

Tags: [read] a named source; [calc] arithmetic here; [code] the lab's code or its patches; [lit] published work, cited
from memory and marked "to verify"; [int] interpretation; [prop] proposal.

## 1. What Terluna's rings showed and where they fail

Every ring shared one set-up [read: T "The equatorial ring"]: columns 6.0 km wide on 111 levels to 150 km, Morrison's
microphysics, RRTMG, the MM5 surface layer over seas of fixed temperature and a placeholder land, CM1's simple
boundary layer, and two lunar days from sunrise (59 model days) with fields every 3 hours, the second day being read.
Above 8 km, and fully above 16 km, the ring's mean temperature, vapour and wind were held to a GCM profile over 3
days, in place of what the Hadley circulation carries away from a slice.

| Ring | What it was for | What its set-up adds | Wall time on the laptop | What it found | Limits |
|---|---|---|---|---|---|
| The equator, `ring` | The weather of the lunar day at every local time: storms, rain, cloud, wind | 10,916 km in 1,816 columns; seas over 43% of it at 298.9 K; land of one wetness, 0.5 | 8.6 h on 8 threads | About three storms rain at a time, seven in ten over land, their rain 30 km wide and their lives 6 h at the median. Near the ground the air flows toward the afternoon from both sides at up to 4.6 m/s, meets about 20° past noon, where the storms begin, and sinks at about 0.6 cm/s elsewhere. Rain over land is 2.1 mm/day against the GCM's 4.7 and falls in the afternoon [T "What the ring shows"] | Flat, at sea level; no inflow to its storms from north and south; storms line up more readily in two dimensions; lives read from 3-hourly fields; about 30 days to come into balance |
| Circles of latitude | The low Sun near the poles; later the mid-latitudes, the curved air's twilight and the GCM's transport | 80° N and S (1,896 km, 312 columns) and 45° N and S (7,719 km, 1,288 columns): the latitude's equinox Sun, its Coriolis parameter on departures from the reference wind, the nearest GCM row as reference, land as wet as the GCM's; then the GCM's mean vertical wind, sinking at 1–6.5 mm/s at 70° and 80° | 1.8–1.9 h at 80°; 4.5–7.9 h at 45° [read: run folders] | At 45° N on the corrected design ground, a desert: no rain and land air to 37.8 °C, where over-wet ground had given 0.31 mm/day and fog; twilight moves the ground by hundredths of a kelvin, below what that pair resolves by the lab's reading of its builds [T "Rings near the poles" and its two subsections; `notes/cm1.md`, "The series as a whole"]. For the 80° rings the README gives the set-up and no finding; their summaries stand in `climate/results/crm/`. The 70° circles were set up and hold no run record [read: run folders] | No north–south flow; the ring warms away from the GCM, its lowest 1.8 km from 20.0 to 26.7 °C over two lunar days [T "What else divides CM1 and the GCM at the crossing"] |
| Great circles tilted 45°, A and A′ | Every latitude to 45° on one ring; crossings | Each column takes its latitude, Sun, Coriolis parameter, surface and GCM vertical wind; one upper-air profile serves the path | 10.1–10.3 h each, side by side on 4 threads each | Warm, humid air from 45° S to 45° N alike, dewpoints averaging 21–22 °C in every band; the crossings below [T "Tilted rings"] | One profile aloft, which the record defends by the GCM's air: within 1.5 °C at every level from the equator to 80°. B and B′ are defined and hold no run folder, so of the twelve crossings designed among the four rings two were run [read: run folders] |
| Great circles tilted 70°, with the equator as a great circle of no tilt | Latitudes to 70°, with a crossing at 62.8° where the GCM put the start of comfortable air | Forcing from the corrected GCM; the rings cross at 62.8° N and S and at four points of the equator | 11.5–12.3 h each on 2–4 threads | Where the GCM's nearest cell is land below 1 km the rings run 2.4–4.7 °C warmer and count no comfortable hour, against the GCM's 116–458 a lunar day [T "Tilted rings"] | The driest land class, a wetness of 0.05, stood above the GCM's ground poleward of 45° |
| The 70° ring over its real ground | What highlands do, against its flat twin | Heights to 8.3 km, slopes to 0.19, a build of its own | Stopped at day 13, after 3.7 h [read: run folders] | Eleven days as expected, then gales along the whole ring (below) | Two dimensions |

**Crossings measure the flat slice's error.** Two great circles cross at two opposite points, where two runs hold one
place under one Sun in slices facing different ways. Their spread measures the error of two dimensions, while an error
every ring shares, such as the missing inflow from the sides, passes unseen [read: T "Tilted rings"]. A and A′ agree
on the air near the ground within 0.3 °C in temperature and 0.1 °C in dewpoint in the lunar-day mean and within 0.3
m/s in wind, and part severalfold in rain, 7 against 70 mm per lunar day at 0° E, a difference whose bootstrap range
excludes zero. The 70° rings and the equator repeat it: air within 0.7 °C, and 2 to 30 times less rain on the steep
rings. A ring's temperature, humidity and wind therefore hold whichever way its slice faces, while its rain and cloud
at a place carry an error of a factor of several.

**Relief.** For eleven days the terrain ring kept its low land within 0.4 °C of the flat twin's. As night reached its
high ground, the median 10 m wind rose to 7–10 m/s against the twin's 1–2, over seas and level land as on slopes, and
the time step fell from 80 s to about 23 s. The record's likely cause is air forced over 8 km mountains that it would
round in three dimensions [read: T "Tilted rings"]. By that day's decision rings run flat and are read for low-lying
land, with the highlands' climate theirs corrected for height and highland weather left to a box [read: R:68].

**What three dimensions added.** `box_0e`, ring A's patch at 0° E made 385 km square (6.6 h on 8 threads), took the
rings' day–night circulation as a prescribed heating and moistening, since a box that wraps round makes none. Its rain
and daytime cloud fell between the two rings' (38 mm against 7 and 70) and its air ran 1.6–1.9 °C warmer than both, so
the gap between CM1 and the GCM has a cause other than the rings' two dimensions, while the rings' circulation itself
stayed untested [read: T "A three-dimensional box at a crossing"]. Over high ground on the 70° ring's path a box of
the same size had slope winds under 2 m/s, where the terrain ring had gales, and its rerun showed that a ring's
day–night forcing must reach each column at the column's own height [read: T "A box over the highlands"].

**Which runs predate later corrections.** The README dates its last ring run to 16 October 2026, so each ring carries
what Terluna found or changed afterwards. The table states what the record says, and nothing is recomputed.

| Found or changed after the rings ran | What the record says of the rings |
|---|---|
| The simple boundary layer's density, 21 October | Each ring put 30–50% more of its surface's heat and water into its air than its surface fluxes state. Boxes with the fix and forcing through the column run 1.15 K above the GCM over land and 0.23 K over the sea, where the September rings ran 2.4–4.7 °C and 1.8–2.4 °C above; the rerun of a reference ring that would size the rings' share is unmade [T "How CM1 is set up for the Moon", "Boxes on the design climate: the Near-side Sea and 0° E"] |
| The hold from 8 km | In the sea box it stood in for deep convection reaching 55–80 km; its effect on the rings is unmeasured [`notes/cm1.md`, "The nudging and the convection"] |
| The gust over the sea; raindrop limits | On 28 October Terluna replaced MM5's gust, a formula without gravity, for the boxes and rings that follow [R:561]; each ring's build held Earth's raindrop limits [T "How CM1 is set up for the Moon"] |
| Threads | A ring run on several threads is one realization, by the fault the lab's patch 13 repairs [`notes/cm1.md`, "The series as a whole"] |
| The forcing GCM | Uncorrected before 29 September; later design cases have replaced the one behind the 45° rings of October [T "Tilted rings", "Rings near the poles"] |

## 2. What a ring is for in the lab

A ring is the one case in which CM1 makes the circulation that follows the star [int]. From a ring the lab reads where
the low air converges and at which local time the storms begin; how many storms a circle of the world holds, with
their widths, rain rates, heights, lives and drift; and how air, humidity, wind, fog and cloud near the ground run
through the solar day over land and over sea. A ring also tests the GCM's daily cycle, as when the equatorial ring
gathered into the afternoon the rain that the GCM spreads from mid-morning to evening [read: T "What the ring shows"].

Four questions go to other cases [int]: the amount of rain and cloud at a place, which depends on the slice's
direction by a factor of several and goes to a box; the mean state, which follows what the ring takes from the GCM and
the transport it lacks; whatever crosses the slice, whether inflow to storms from the sides, eddies and cyclones, flow
round relief or a breeze at an oblique coast; and the highlands' weather.

| Taken from the GCM | The ring's own |
|---|---|
| The starting air, and the ring-mean temperature, vapour and wind above the hold, which in Terluna began at 8 km under convection reaching 55–80 km | Each departure from the ring mean: the day–night contrast at every height and the circulation it drives |
| The mean vertical wind of the latitude, since a closed ring holds no mean ascent of its own | Where and when along the ring the air rises |
| The seas' temperature, held; the land's wetness and deep-ground temperature | The ground's and the air's daily course, the boundary layer, fog |
| In one ring, the heat and vapour that the GCM carries between latitudes: about 15 W/m² out of the air below 8 km at 45° N, which removed a third of the ring's warm offset from the GCM, 5.9 to 3.7 K in the lowest 1.8 km [R:405] | Storms, cloud, rain and its evaporation on the way down |

The ring's daily cycle is therefore its own, and its mean is the GCM's [int]. By the lab's reading of 2 December a
box's cloud base follows the table imposed on it from the GCM, so a box tests the GCM's low cloud only as far as its
forcing is independent of the GCM, an interpretation there [read: `PLAN.md`, the entry on the coupling study's other
four boxes]; a ring makes that circulation itself. To a box Terluna's rings gave their day–night circulation's heating
and moistening by local time and height, a site on their path, and their grid and reference [read: T "A
three-dimensional box at a crossing", "Jura Island"]. Under plan stage 3 the GCM's own budget at the site replaces the
first [read: `lab/design/plan.md`]. A ring then gives a box a second estimate of that forcing, independent of the GCM,
and the places worth a box, where storms begin and where ring and GCM part [prop].

## 3. Which rings, by the world's properties

| Property | Measure, from the specification or the GCM run | What it changes about the rings worth running |
|---|---|---|
| Solar day and rotation | The star's ground speed along the equator over the first baroclinic mode's speed c₁, and the equatorial deformation radius (c₁R/2Ω)^½ over the radius. With the Moon's c₁ of 40.5 m/s [T "Boxes that make their own large-scale motion"] kept on each world, since N H is the same under any gravity at equal temperature [int]: the Moon 0.11 and 2.1; a Mars-sized world turning as Mars 5.9 and 0.29; Earth 11 and 0.21 [calc] | Where the first is small and the second large, the air follows the star in a direct overturning, the GCM's upper air is nearly uniform with latitude and a ring on any path short of the poles is defensible, as on the Moon. Where the star's ground speed exceeds the waves', the daily signal travels as a tide, weather off the equator belongs to eddies that cross any slice and the upper air differs by latitude: the equatorial ring stays, read for the daily cycle of storms over land and sea, and tilted rings and circles of latitude drop [int; prop] |
| Axial tilt ε | Noon sunlight against the equinox's: cos ε on the equator, cos ε ± tan φ sin ε on the circle at latitude φ [calc] | The Moon's 1.54° leaves the equator within 0.04% and swings the daily sunlight at 80° by about a quarter over the year [T "Rings near the poles"]; 23.4° dims the equator's noon by 8% at the solstices and takes the noon Sun at 45° from 0.52 to 1.32 of its equinox value. A circle of latitude runs at its solstices where tan φ sin ε passes 0.1, and the equatorial ring gains a solstice run where the lab's GCM run moves its rain belt off the equator with the season [prop] |
| Lock to the star | No solar day; the star stands over one point | Composites run by angle from the substellar point; the equatorial ring and the great circle through the poles both serve (below) [prop]; the fixed star waits for the patch of plan stage 12 |
| Land and sea along the path | The path's share of land, and whether the hemispheres' ground differs | Rain depends on the ground beneath: the equatorial ring's quietest spans came as the afternoon crossed its widest seas, and Terluna ran both hemispheres because they share a sky and differ in ground [T "What the ring shows", "Rings near the poles"]. On an all-ocean world a tilted ring's node is free, one ring stands for its mirror, and hemisphere pairs drop [int] |
| Relief | N h/U from the forcing GCM's winds ([terrain.md](terrain.md), section 2); the share of the path's land above the height the air goes round | A flat ring is read for low-lying land alone [R:68], so a path is chosen for the most low land, and where the air goes round most relief, as before lunar relief of 3 km and more, highlands go to boxes [prop] |
| Radius over scale height | Columns ≈ 55 R/H at rule 9's width; R/H is 33 on the Moon, 148 on the Mars-sized world and 757 on Earth [calc] | Cost (section 4). A small R/H leaves few storms on the ring, about three raining at a time on the Moon, so rain at a place needs more solar days or more rings [int]. The flat slab also misstates lengths: the circle at the lunar ring's 150 km top is 8.6% longer than at the ground [calc] |

**The equatorial ring as the base [prop].** It lies on the geographic equator at the equinox, where the Coriolis
parameter vanishes along the whole path, the Sun passes overhead and the ring is the longest the world offers, and the
study has no path to choose. On a tilted world the path stays, and a season changes the Sun's declination, which the
lab's patch 08 reads, and the GCM forcing taken. On a world locked to its star the ring passes through the substellar
and antistellar points. Under a fixed star the zenith cosine along any great circle through the substellar point is
cos s, with s the arc from that point [calc], so the great circle through the poles sees the same star and differs in
its Coriolis parameter alone, the 2Ω sin s of patch 15 at a tilt of 90°; the pair separates the star's forcing from
the rotation's effect. The terminator's circle has no contrast along its length and stays out.

**Circles of latitude** hold one latitude's Sun at every local time under one Coriolis parameter and one GCM row, at a
cost that falls as cos φ. Their limit is the missing north–south flow: the mean sinking is imposed, and the 45° N ring
warmed until the GCM's transport was imposed too. They enter a study for a question tied to a latitude, such as a
polar cap to the 80° that Terluna ran, a season on a tilted world or the GCM's desert or rain belt, in one hemisphere
unless the ground differs [prop]. **Tilted great circles** reach every latitude up to their tilt and cross the
equatorial ring at two points, which makes one of them the cheapest standing measure of the slice's error [int]. Each
takes one upper-air profile for its whole path, so it suits a world whose GCM run keeps the upper air uniform along
that path, read from that run before any ring starts, with 2 K as the test after Terluna's 1.5 °C [prop].

**How steep, and the poles.** Terluna's steepest ring is tilted 70° and its highest circle stands at 80°, so no ring
passes through a pole. The record gives reasons for 70°, the land in each band and a crossing at 62.8°, and none for
stopping there [read: T "Tilted rings"; `cm1_run.py`, the comment above `ring_70_45e`]; a reading of the patches'
formulas gives one [int; code: core patches 05 and 15]. On a ring tilted i, with s the arc from its northward equator
crossing, patch 05 sets the latitude asin(sin i sin s) and adds to the hour angle the longitude gained, atan2(cos i
sin s, cos s); patch 15 sets f = 2Ω sin i sin s; and the runner projects the GCM's zonal wind on the ring by cos
i/cos(latitude). Local time therefore advances along the ring at cos i/cos²(latitude) of its mean rate, fastest at the
top and slowest at the equator, by a ratio of 2 at 45°, 8.5 at 70°, 33 at 80° and 132 at 85° [calc]. At 90° the gain
is 0° over one half and 180° over the other: each half holds a single local time, the Sun lights a whole half at once,
and the zonal wind's projection falls to zero, reading 0/0 at the pole. A ring through the poles of a turning world
thus loses what defines a ring: every local time in each snapshot, and a day–night contrast along its length. The cap
stays at the tested 70°, and the polar caps go to circles of latitude and to boxes [prop].

**Paths over low ground [prop].** With rings flat, a tilted ring's tilt and node are chosen by a score computed from
the geography products: the share of the path's land below the height that air crosses by day under the forcing GCM's
winds, 1 km on the Moon by [terrain.md](terrain.md)'s reading. Terluna chose its steep rings by the land in each band,
and about half the land along `ring_70_45e` stood above 2 km [read: T "Tilted rings"]. The default set follows [prop].

| Ring | Standard where | Dropped or changed where |
|---|---|---|
| E, the equatorial ring at the equinox | Every world | On a locked world it passes through the substellar point; above the cost bound of decision 1 it takes a stated reduced form |
| T, one great circle tilted up to 70°, its node by the low-ground score | The star's ground speed stays under c₁, the deformation radius exceeds the radius, and the GCM's upper air holds within 2 K along the path | Dropped on a fast rotator; on a locked world the great circle through the poles takes its place |
| T₂, a second with its node turned 90° | Land in both hemispheres, or a question at high latitude: tilted 70°, the two cross near 63° | Dropped on an all-ocean world, where T stands for every tilted ring |
| Circles of latitude | A named question at a latitude: a polar cap, a solstice where tan φ sin ε passes 0.1, a rain or desert belt | One hemisphere unless the ground differs |
| A ring with relief; a ring through a pole of a turning world | Nowhere | Relief returns once a study shows the air crossing it through the whole solar day (decision 4) |

## 4. What a ring costs on other worlds

The count of columns is the ring's length over the column width, and under rule 9 the width and the time step follow
the scale height, so per simulated second a ring costs in proportion to the radius times the square of gravity at
equal air, on 111 levels in each world [read: `lab/design/terluna_fixes.md`, "Cross-cutting", item 3].

| World | Scale height; column; step | Columns round the equator | Cost a simulated second, against the Moon's [calc] | Wall time a simulated day, on eight laptop threads | Two solar days | A run scaled by column mass |
|---|---|---|---|---|---|---|
| The Open Moon: 1,737 km, 1.62 m/s², 1.2 atm at 295 K | 52.4 km; 6.0 km; 40 s | 1,816 | 1 | 8.7 min, 7–10 in the record [read] | 59.1 d in 8.6 h [read] | The same |
| A Mars-sized world in Gaean air: 3,390 km, 3.72 m/s², 1 atm at 295 K, a solar day of 1.03 d | 22.9 km; 2.6 km; 17.5 s | 8,128 | 10 | 1.5 h | 2.06 d in 3.1 h | 21 d in 32 h |
| An Earth-sized world: 6,371 km, 9.81 m/s², 1 atm at 288 K | 8.4 km; 965 m; 6.5 s | 41,464 | 140; 134 at 295 K | 20 h | 2 d in 41 h | 8 d in about 165 h |

The wall times are scaled from one measured run, `ring`, and are estimates [calc]; Terluna's other great circles took
10–12 h on fewer threads, and no ring has been timed on the compute machine, where a 32 × 32 box's model day took 45.8
s on 4 threads against the laptop's 2.1–2.9 minutes [read: `lab/design/plan.md`, "Order and cost"]. By that ratio,
2.75 to 3.8 at four threads, the table's laptop times come to the following on eight threads of the compute machine,
the machine the lab's runs use: 2.3 to 3.1 hours for the Moon's equatorial ring, 8 to 12 hours for the Mars-sized
world's run scaled by column mass and 43 to 60 hours, about two days, for the Earth-sized world's; these are
estimates from one box's timing, and how a ring of many more columns takes sixteen threads is unmeasured, the
box's own day falling to 29.9 s on eight threads and rising again on sixteen [calc; int]. The last column
scales the Moon's 59 days by the column's mass, p/g, which sets the heat and water a column holds [int]: the lunar
ring took about 30 days to balance and keeps its water about 90 days against Earth's 9 [read: T "What the ring
shows"]. Two solar days of a fast rotator fall far short of such a time, so the last column is the fairer estimate.
Worlds then fall into three classes [int]. On Moon-like worlds, the lab's waterworlds among them at 0.7 to 5.4 times
the Moon's cost a simulated second [read: `terluna_fixes.md`], the equatorial ring costs hours. On a Mars-sized world
it costs a day or two of eight laptop threads, and on an Earth-sized world about a week of them, where it writes about
270 GB at the 45° N lunar ring's count of snapshots [calc], on OpenMP alone, since CM1's MPI builds predate core
patches 10 to 17 and ran no recorded case [read: `models/cm1/builds.json`]. Four ways lower the cost:

| Way | Saves | Gives up |
|---|---|---|
| Coarser columns, k times wider | Up to k², in columns and step | The storms' width: rain 30 km wide at the median spans five lunar columns and 2.5 at twice the width. Terluna's grid tests went finer alone, to boxes of 3 and 2 km [T "Boxes on the design climate: the Near-side Sea and 0° E"] |
| A sector: an arc of the ring under the true Sun, with open ends | The arc's share of the circle | The closed circulation, whose return flow would cross the ends. Patch 05 lights an arc correctly when `var16` keeps the full length [code]; CM1's open boundaries take no changing inflow without a patch of unassessed size [read: `PLAN.md`, the entry of 2 December on a regional run]. It suits a fast rotator's local storms and fails the overturning [int] |
| A shorter ring with the solar day wrapped round it | k for a ring k times shorter | The star's ground speed over c₁ and the cell's length over its depth, both changed k-fold, and the geography, compressed [int] |
| A shorter stretch of time | In proportion | Balance: the lunar ring's first 30 days were spin-up, and its second lunar day still warmed 0.1–0.5 °C on the day before [T "Tilted rings"] |

## 5. How the lab should set rings up

| The case writer needs | From | State in the lab; what is to write is proposed [prop] |
|---|---|---|
| The path: `kind = "ring"` with `latitude_deg`, or with `tilt_deg` and `node_deg` | The study file | The circle of latitude stands in `lab/studies/open-moon.toml` and `derive.ring_grid`; the tilted path's keys are Terluna's, to add [code] |
| The surface by column: sea, lake or land, and the real height for the low-ground score | `worldlab.geography`, the heights and the water on their grid | Core patch 08 reads segments of sea and land. Sampling along a path is to write; Terluna counted water where seas and lakes cover half a box 1° across |
| Sea temperature, the land's wetness and deep-ground temperature by column | The lab's own GCM run, along the path | To port from Terluna's `gcm_path_reference`; the lab's runs come with block 3 |
| The star: solar day, sunlight at the top, declination, the starting hour angle | `worldlab.derive`; along a tilted path patch 05 computes each column's latitude and longitude from the tilt | Core patch 05 and the lab's 08, present; a locked world waits for the fixed-star patch |
| The Coriolis parameter by column | `derive.coriolis` on a circle; 2Ω on a tilted ring, where patch 15 multiplies by sin(latitude) | Core patches 15 and 16, present |
| The forcing: the hold above the GCM's convection top, the ring-mean vertical wind, and the heat and vapour the GCM carries across the ring | `gcm_site.held_heights`; the GCM's mass budget of the latitude band; its meridional transport | Core patches 09 (the hold), 10–14 (the wind by height or by column) and 17 (a heating and moistening by height). The hold's heights are ported; the transport is to write after Terluna's `gcm_sideways`, and it leaves out the day–night circulation's own vertical transport, which the ring makes [int] |

**Patches.** The table's patches belong to the core series, which each lab build applies first; the lab's series adds
the boundary layer's density, the gust and the rain (01–05), the restart window (12) and the threading repair (13)
[code: `models/cm1/README.md`]. Its inflow and two couplings (09–11) stop on the wind by column, so a tilted ring
takes the imposed wind, while a circle of latitude could make its own mean ascent [code: the stops of patches 09 and
10]. The terrain, sea and twilight series are Terluna's, unchecked after the lab's, and a flat ring needs none.

**Checks to reuse [prop].** Terluna checked its ring patches three ways [read: T "Tilted rings"]: the rebuilt CM1
reproduced a ring's first model day bit for bit; the wind by column, given as identical columns, reproduced the wind
by height bit for bit; and a six-hour run gave the Sun's elevation within 8 × 10⁻⁷ of the spherical formula and the
Coriolis parameter within 3 × 10⁻¹² s⁻¹ of 2Ω sin(latitude). The lab's own check ran three hours of the 45° N ring
byte for byte on the namelist build [read: `models/cm1/README.md`, "The world from the namelist"]. For results the lab
takes Terluna's crossing comparison, composites by local time within 100 km with bootstrap ranges, and its settling
test, the last third of a solar day against the same local times a day before.

**Output for following storms [prop].** Terluna's rings wrote fields every 3 hours, and its tracker counts a storm's
life as the fields it appears in: the median life of 6 hours is two fields, and 46% of the equatorial ring's 291
storms appear in one [read: `climate/results/crm/ring_ring.json`]. Fields every hour on the Moon, a sixth of the
median life, would triple the output, to about 36 GB for the equatorial ring by the 45° N ring's 8.5 GB [calc], less
with a reduced list for the added hours: CM1 r22.0 writes the fields that `&param9` switches on at one interval,
`tapfrq` [read: `README.namelist` in the pinned archive]. A storm's life scales with H/c [int], which makes the
cadence a scaled time, about 10 minutes on an Earth-sized world, where rule 9 leaves output intervals in seconds.

**What stays out [prop].** A ring with real relief; a ring through a pole of a turning world; tilted rings and
mid-latitude circles on fast rotators; the belt in three dimensions, set aside in `PLAN.md` on 2 December; a ring's
table as a box's default forcing; Terluna's comfort and wave readers, wired to the Moon [read:
`lab/design/inventory.md`]; and any reproduction of a Terluna ring bit for bit; its numbers enter as comparisons.

## 6. Decisions for the author

| Decision | Options | Recommended, with its reason [prop] | Cost |
|---|---|---|---|
| 1. The equatorial ring as a standard case. `PLAN.md`'s block 3 and the Open Moon's study list the 45° N ring and no equatorial one | (a) Required of every world at rule 9's columns; (b) required, in a stated reduced form above a cost bound; (c) on request | (b), bounded at a day of the compute machine: Moon-like worlds cost hours there, and an Earth-sized world about two days by section 4's estimate, a week of eight laptop threads | For the Open Moon, about 2.3 to 3.1 hours on eight threads of the compute machine by that estimate, 9–12 laptop hours by Terluna's timings; unmeasured on the compute machine |
| 2. The set beyond the equator | (a) E alone; (b) E with one tilted great circle on slow rotators; (c) E with two rings tilted 70°, Terluna's set of 29 September | (b) by default, as the standing measure of the slice's error, and (c) for a world with land in both hemispheres, the Open Moon among them; each ring starts after E is read | One more equatorial ring's time for each |
| 3. The ring's forcing | (a) Terluna's hold from 8 km with the mean vertical wind; (b) the hold above the GCM's convection top, the mean vertical wind and the GCM's transport across the ring; (c) a mean ascent of the ring's own, by the lab's couplings, on circles of latitude | (b): the low hold stood in for deep convection, and the transport removed a third of the 45° N ring's offset; (c) follows as a test | The transport's extraction, to write and test |
| 4. Relief | (a) Flat rings chosen by the low-ground score, highlands to boxes; (b) relief admitted where N h/U stays under 0.5 through the solar day, a threshold [lit] to verify in [terrain.md](terrain.md) | (a) now, as Terluna decided after its terrain ring; (b) once the terrain study's dry ridge is read | Minutes of arithmetic on each world's geography products |
| 5. Steepness and the poles | (a) A tilt capped at 70°, polar caps by circles to 80° and by boxes; (b) a test at 80° | (a), the tested limit, with the great circle through the poles admitted on locked worlds | None for (a); a six-hour ring for (b) |
| 6. The cadence for storms | (a) Fields every 3 hours; (b) a reduced list every hour, scaled by H/c | (b): 46% of the equatorial ring's storms appear in a single field | Up to three times a ring's storage |
| 7. The reference pair. Terluna recommended a corrected rerun of one ring and left it unmade | (a) The lab's first equatorial ring alone; (b) that ring twice, the density fix and the gust on and off | (b) on the Open Moon alone: each ring result of September carries that bias unsized | One more ring |
