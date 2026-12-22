# Designing an array from its tiles' parts

21 December 2026, extended 22 December 2026 · [Array programme](array.md) · [Building and flying a few tiles](array_builder.md) ·
[Tile science](tiles/README.md) · [Record](../validation/array_design.json) · [Compiled flights](../validation/array_flights.json) ·
[Limits of the core](../../notes/array.md)

A tile is defined by its parts, and the lab works out the rest: its weight, its depth, the light it catches behind other
tiles, the effort of turning it and the room it needs among its neighbours. An array may fly several kinds of tile,
which follow each other from the middle of the stack outward. The design command joins them into a whole stack and flies
its rings for a year from each of six start dates. Every gap between rings gets the room that its own two rings ask for,
a sample of tiles steers itself by light through each of those years, and the report sets every requirement beside what
the design has.

The Open Moon design of 22 December closes: all of the command's checks hold ([below](#the-open-moon-design)). Its
1,388 rings fly [four kinds of tile](#one-size-or-several), 11 and 13 km wide near the middle and 20 km beyond. They
need 0.32 of the steering that a full roll gives, where the design allows 0.45. The checks cover the frames, the
rolls, the order and spacing of the rings, the shade, and tiles that keep their paths through a year although they weigh
1% more or less than they believe and are pushed unevenly. Several parts still rest on assumed values, which the command
lists, and [what stays open](#what-stays-open) lies outside its checks.

## Running it

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python
python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu --workers 6 --threads 4 --out design.json
```

This takes seven to eight minutes on 24 threads of the lab's compute machine, and design runs belong there
([lab/README.md](../README.md), "A compute machine"). The command prints a table and exits with 0 when every check
holds, 1 when one fails and 2 when the definition itself makes no array. `--out` keeps the full report in a new file.
`--looks` says how often the sample is flown. The first three times the rings are ordered anew by the swings that were
seen. Then the order stands, and only the gaps still change ([what the check watches](#ordering-the-rings)).
`--all-rings` flies every ring for that, which takes about ten minutes. The
[example](../arrays/open_moon_design.json) reads the pinned DE440s ephemeris. A design for another world may put its
star and planets on stated circles instead (`world.sky.circles`).

`--flights cpu` compiles the flights with gfortran at the first use and flies them in double precision. With
`--flights gpu` an AMD graphics processor flies the charts, and the processor the tiles that steer themselves, which need
double precision ([below](#compiled-flights)). By default NumPy flies everything, which needs no compiler and takes many
times as long.

## Describing a tile

| Part | What the definition states |
|---|---|
| `side_m` | The side of the square |
| `film` | Titania and silica thicknesses and the coating, from the [table of films by colour](../arrays/film_bands.json) |
| `carrier` | The sheet that takes the film's tension: its material and its mass per square metre |
| `patches` | The share of the film whose reflectance can be switched, the gain when it is on, its mass and its switching energy |
| `support` | The materials of booms and cables, the depth, bays, tubes and hub of the frame, the retreat of the edges, the sag and give allowed, and the share of their depth that the booms keep at the corners (`taper`) |
| `store` | The spinning rims that turn the tile: material, radius, rim speed, mounts and reserve |
| `power`, `avionics_kg`, `growth` | Supply and housekeeping, electronics, and the allowance added to everything but the film |
| `ballast_kg` | The most ballast a tile may carry at its hub. Each ring gets the part of it that it needs |

Materials come by name from [a table](../arrays/materials.json) that says what stands behind each value: a published test,
a maker's figure with a stated reduction, or an assumption. The report repeats the assumed ones.

The stack's `kinds` say which tile flies where. Each kind goes as far as the edge of a shade (`shades_to_m`) or up to a lean
(`to_deg`), where the next kind with the same film takes the shade over. Each also states its own overlaps and how much
steeper its shingle may get by night. Neighbours of two sizes lie half a row of each apart, as the Sun sees them.

**Sizing.** Sunlight, the rolls and the change of gravity across the tile load the sheet. The load sets the tension that
keeps the allowed sag, the tension sets the cables and booms, and the finished mass sets the turning effort, the rims
and their power. The round repeats until the mass settles ([array_tile.py](../worldlab/array_tile.py)). A sized tile can
be handed to the [flexible builder](array_builder.md), which reproduces its mass.

**Tubes that hold.** Chords and posts are thin tubes, whose walls crumple under a fraction of the load that would bend
the tube as a whole. Each wall is therefore sized against the lower bound that NASA drew from tests of thin cylinders
([SP-8007](https://shellbuckling.com/papers/prelimNASA_SP-8007-2018-mwh-2019.07.24.pdf)), with the same factor of 2 as
for bending. A wound tube crumples by its stiffness round the tube and in shear as well as along it, which the equation
for such walls takes in. The booms take what was measured on the truss tubes of a satellite's telescope ([ICAS 2012,
paper 841](https://icas.org/icas_archive/ICAS2012/PAPERS/841.PDF), table 6): 153 GPa along the tube, 60 GPa round it and
43 GPa in shear. Such a wall holds as much as an even one of 98 GPa. The first design of 22 December, with tiles of 14
km, lacked this rule. The chords of its hubs would have crumpled under 2% of their load, and those of its window booms
under 10%. Narrower tubes with thicker walls hold.

**Tapered booms.** Tiles of neighbouring rings come closest at their corners, where the shingle lifts one edge toward the
next ring. Booms that taper keep the corners thin and put the depth at the hub, where a tile needs it. The buckling load
and the bending of a tapering boom are worked out in closed form and agree with beam elements and with Timoshenko's column.

**Film by colour.** A tile behind another receives light the first film has already filtered. Behind one annulus film,
a second lit from its inner face keeps 76% of the reflected push and 14% of the absorbed heat, so tiles on the far half
of an orbit steer more weakly and stay cooler than one share for the whole of sunlight suggests.

**Patches.** Half of each patch is on at rest, so switching can add to light's push or take from it. Facing edges
switched apart turn the tile. All edges switched together change the ring's orbit. The window's 5% dimmer is its patches
at rest.

## Rolling only where there is room

A roll about the direction of motion turns the push of light sideways, and that push steers the ring. Rings of one side
of the stack lie further out the further they lean, so a tile may lean its normal away from the stack's middle, by day
and by night ([array_roll.py](../worldlab/array_roll.py)). The same lean steers one way by day and the other way by
night. A slow roll of the far half toward its free side makes the ring's plane turn more slowly. A roll of the sunward
half outside the service arc makes it turn faster. A few degrees toward the crowded side at night add to that, within
the room the next ring leaves.

**Stored momentum.** Terluna set aside a roll of the night half alone, since its calculation gave a store 14 to 48 times
the chosen one. That calculation added up torques in axes that turn with the tile and left out the turning of the stored
momentum itself, as Terluna's own review of 14 October found. Followed in axes fixed in space, under gravity and the
orbit alone, the night half needs 5.9×10⁹ N·m·s where both halves need 9.5×10⁹, on Terluna's tile and roll.

## Flying the rings

Each start date flies every kind of tile over a grid of radii and leans, unrolled and with two rolls in part and in full,
on both sides of the stack ([array_dynamics.py](../worldlab/array_dynamics.py)). Smooth charts through those flights then
say what holds a ring's plane with the Sun at any radius and lean ([array_stack.py](../worldlab/array_stack.py)).

**One shape for all.** Light stretches a light tile's ring further than a heavy one's, and Earth swings an orbit in
measure of its eccentricity. All rings are therefore held at one shape, and each ring's tiles carry the ballast with
which it rests there by itself. The charts are flown with it. Charts flown at each tile's own shape and corrected
afterwards misjudged the rolls by a quarter and more near the edge of the stack. The shape may also change along the
stack, given as pairs of a lean and an eccentricity ([what that is worth](#one-size-or-several)).

**The yearly turning** of a ring's plane becomes repeatable once five things are kept apart from it:

- **The launch.** A ring launched off its resting shape circles it all year, and the turning mixes the two. A first
  flight shows the circling and the next leaves it out.
- **The mean orbit.** Earth's pull puts the radius at launch 1 to 2% off the mean, which alone moves the turning by about
  0.02° a day. Rings are named by their mean radius and lean.
- **The shared wobble.** The Moon's orbit plane swings against the Sun's path, and every ring follows. A straight line
  through one year, as Terluna drew it, reads that wobble as drift and sets the two sides of the stack about 0.02° a day
  apart. With the wobble fitted they agree within 0.005° on average and 0.015° at worst, and the mean of a ring and its
  mirror cancels most of the rest.
- **The Sun's uneven motion.** The Sun runs up to 1.9° ahead of an even motion and then behind it, and one year's fit takes
  a part of that for drift, with opposite signs for flights that start in winter and in summer. Planes are measured
  against the even Sun. Every start date then gives the same drift within 0.0001° a day.
- **The step.** The integration drains an orbit's energy as the fifth power of its step. Near 19,000 km it takes 90 m a
  day from the radius with steps of 90 minutes and 3 m with the 45 minutes used here. Patches switch, and tiles enter the
  Moon's shadow, within a step. Both are averaged over the way a tile goes in it. With the switch falling wherever a step
  happened to end, neighbours had seemed to close by up to 190 m more than they do.

**A roll for every ring.** Each ring takes the roll that its chart gives at its own radius. The slow roll works three
times as strongly as the fast one, so the roll that a ring needs turns a sharp corner where one gives way to the other.
Read there from a table of coarse steps, it came out wrong by up to a twentieth of the full roll, and planes of
neighbours then turned apart by kilometres within a year.

**The slow spiral.** A shingled tile leans along its motion, so light pushes it back a little by day and on by night. The
films ahead weaken the night's push, and a ring left alone sinks by about 50 km a year and falls out of step with the
Sun. Tiles whose shingle gets a little steeper by night balance that push by themselves, by about 0.3 to 0.5° here, and
the patches stay free for the rest. The same push along the motion sets the far point of an orbit aside of the line to the
Sun, by 0.0013 of the orbit's size, where the light that the films absorb feeds the orbit. Before this was counted, orbits
grew by 45 m a day, and the patches spent up to a fifth of their strength on taking that back. Rings left to themselves
now keep their size within about 10 m a day through four years, from each of the six start dates.

## Keeping the rings on their paths

Light alone keeps the rings in place ([array_keeping.py](../worldlab/array_keeping.py)). Three steps lead from the charts
to a year of steered tiles.

**Through the seasons.** The Sun stands up to 5.1° to one side of the stack and then to the other, which lights its two
sides unequally. Patches that follow the seasons bring all rings onto one slow motion that they share. Part of it is a
widening and narrowing of the orbits in about 400 days, which the Moon's eccentric path round Earth gives them and which
they are left to. It reaches 4.5 km near the middle of the stack and 0.3 km at a lean of 24°.

**Through the months.** Earth swings each orbit once and twice a month, neighbours a little differently and the two
sides apart, since the stack as a whole tilts by up to 0.6° against Earth's path. The patches also bring rings that lie
next to each other toward one swing, as far as that moves an orbit's far point. A shift of the far point changes by
itself: Earth turns it round and, twice a month, swaps it for its mirror image. Two test flights show how each ring
answers, and the patches are set by that. `together` says how much of its own swing a ring gives up for that of its
neighbours, for all rings or by lean. Giving up half of it takes about a third less of the patches than giving up all.
What stays of the swing is given room: neighbours of one side close by 60 to 690 m, and a ring and its mirror ring
part by up to 0.5 km near a lean of 3° and 7.3 km at 25°.

**Tile by tile.** Every tile sets its patches, its roll and its shingle anew 24 times a turn by the gains of a linear
regulator. The plan lives with the Moon's shadow, which kicks the inner rings once a turn for a season. Tiles that weigh 1%
more or less than they believe, and are pushed unevenly by 0.3% for eight hours at a time, stray up to 36 m from it,
and 21 m where rings cross. Corrections at half that pace let them stray almost three times as far. Both flaws are
assumed values.

## Ordering the rings

Every ring crosses all the others on one line, where each needs a radius of its own. The rings of one side can follow each
other closely. A change from one side to the other costs up to several kilometres, since the sides swing apart. A search over all
orders (dynamic programming) finds the one that asks for the least steering: runs of one side and then of the other, two
rings long near the middle and up to 192 further out, with 139 changes in all.

Rings that take turns, one of each side, fit nowhere: even three times the full rolls would leave them too little room. In a
trial that held each ring to its mirror ring by steering alone, the tiles ran out of patches beyond a lean of about 10°.

**What the check watches.** A sample of about 90 rings flies first, three tiles for each. It shows how much
neighbours close at every lean, how far the sides swing apart and how far rows open across a run of the other side. The
rings are ordered by that three times. Once the order stands, the stack flies widely, two tiles for each ring. Every
step flies where the sides change, two kinds of tile meet or the roll changes sides, and so do all rows across a run. In
each unbroken stretch of steps between those, the first, the last and one in twelve fly, and the others are read from
them.

Each gap then gets what its own two rings close, with a margin of a fifth and 40 m, and each row what it opens. Rows
across a run get three fifths, and so do gaps where the order jumps to the other side between rings whose leans differ
by more than 0.3°, since these swings differ most from year to year. All of them fly again until nothing falls short.

The wide flights are needed. The sample alone had passed a mix of tiles in which two rings of different sides ran into
each other and two rows opened, all of them between rings that the sample left out. The wide flights follow
planned paths, clear of the Moon's shadow. A last flight steers its tiles through the shadow, with their flaws: the
sample again, together with the pairs that the wide flights left the least room. On gaps that both show, steering takes
up to about 15 m more.

## Compiled flights

Flying the rings takes nearly all of a design's computing. One Fortran file,
[array_flights.F90](../worldlab/array_flights.F90), holds the pull, the light, the steps and the measurements, and
[array_flights.py](../worldlab/array_flights.py) compiles it for the processor's threads or for an AMD graphics
processor, in double or single precision. The NumPy code stays the reference. In single precision each ring's place and
speed carry along what rounding takes from them, and the pull of outside bodies is written so that it never subtracts
two nearly equal numbers.

Over one year, with rings drawn across the design's settings ([record](../validation/array_flights.json)):

| Flown by | Turning of a plane, °/day | Change of the radius, m/day | Years of rings each second, 600 at once | 10,000 at once |
|---|---|---|---:|---:|
| NumPy, one core | the reference | the reference | 66 | 155 |
| The processor, double precision, 16 threads | within 10⁻¹³ | within 10⁻⁸ | 3,400 | 4,000 |
| The graphics processor, double | within 10⁻¹³ | within 10⁻⁸ | 1,000 | 5,800 |
| The graphics processor, single | typically 4 × 10⁻⁷, at most 3 × 10⁻⁶ | typically 0.02, at most 0.2 | 7,000 | 91,000 |

The double-precision figures compare 48 rings with NumPy, and the single-precision ones 10,000 rings with double. For a few
rings among thousands, two rates of circling fit a flight nearly equally well, and single precision picks the other one.
That moved the eccentricities of such a ring by up to 0.002 here.

The charts can be flown in either precision. Tiles that steer themselves are set by differences of metres between flights,
where single precision strays by hundreds of metres within a month, so they are flown in double precision on the
processor. The graphics processor gains with thousands of rings in one flight, as a search over many designs would fly
them.

## Covering the shade

**Two shades.** Every ray that could reach the Moon's surface has to pass a window tile, and the wider shade reaches out
to four lunar radii. Each kind of tile states the radius it guards (`shades_to_m`), and the command adds the width of
the Sun's disc. The rings keep to the plane of the Moon's orbit while the Sun stands up to 5.1° above or below it
through the year, which moves the whole pattern by about 1,700 km as the Sun sees it. `swing_deg` adds half a degree for
the straying of the planes. So the window tiles reach out to leans of about 11° and the outermost rings to almost 26°.

**Rows as the Sun sees them.** A ring also crosses toward the Sun further out than the one below it, and at an angle that
step opens the row between them. Where a run of the other side lies between two neighbours, the step can exceed 100 km
and would leave several rows open. So each side's leans follow from where its own rings were laid, and the rows across a
run lie closer by as much as the two rings swing apart in the flights. The first rows of the two sides, which meet in the
middle, are closed in the same way. Rays aimed between every two rows of a laid stack find none that lets them through, with
the Sun at 5° to either side.

In flight the orbits also lean and tip a little to and fro, and tiles that lean further cover less. A row that is closed where
its rings cross toward the Sun can then stand open a few degrees beside that place. So the check follows every row across the
whole shade, at 58 places, by what the two rings' tiles cover on that day, for the Sun at any height it reaches.

**The edge.** The outermost planes sway by about 1° twice a month, so their rows go on beyond the edge of the shade by as
much as the flights see them fall back. A ring also stretches, and its own tiles draw apart where they serve, by up to
566 m for the largest, within the 780 m by which each covers the edge of the next.

**Crossing rings climb.** Where rings cross at the nodes, their tiles rise or sink by the eccentricity, along tracks
that part by twice the lean. Two crossing sheets are then out of parallel, and each ring gets the room that this takes.

## The Open Moon design

| Tile | Side | Where it flies | Weight without ballast, g/m² | Of which film | Booms and hub | Rims | Ballast carried | Strength of the patches |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Inner window | 11 km | Leans of 0 to 6° | 41 | 26.9 | 10.0 | 1.8 | 1 to 3 | 0.100 |
| Outer window | 13 km | Leans of 6 to 11° | 43 | 26.9 | 11.9 | 2.2 | 2 to 4 | 0.100 |
| Inner annulus | 20 km | Leans of 11 to 21° | 42 | 10.2 | 26.3 | 3.3 | 4 to 17 | 0.070 |
| Outer annulus | 20 km | Leans of 21 to 26° | 63 | 10.2 | 45.0 | 5.1 | 18 to 33 | 0.115 |

The strength of the patches is the share of the film they cover times what they add to its reflectance.

| Check | Needs | Has |
|---|---:|---:|
| Load on each tile's parts, against its limit | 0.80 | 1.00 |
| Steering that holds every ring, of the full rolls | 0.32 | 0.45 |
| The same by the drift that six flown years show | 0.32 | 0.45 |
| How much steeper the shingle gets by night | 0.50° | 0.56° |
| Gap left between neighbours of one side, after both tiles' errors | 150 m | 181 m |
| Gap left where a run of one side meets one of the other | 150 m | 198 m |
| Opening of the rows as the Sun sees them, within the overlap | 916 m | 1,050 m |
| Edge of the shade, and how far the last rows reach at the least | 1,829 km | 1,886 km |
| Parting of a ring's own tiles along it, within the overlap | 426 m | 480 m |
| Straying of a flawed tile | 36 m | 45 m |
| The same where rings cross | 21 m | 30 m |
| Patches that turn the inner window tile and keep its path | 0.73 | 1.00 |
| Patches that turn the outer window tile and keep its path | 0.65 | 1.00 |
| Patches that turn the inner annulus tile and keep its path | 0.83 | 1.00 |
| Patches that turn the outer annulus tile and keep its path | 0.87 | 1.00 |
| Widening or narrowing of an orbit, on the mean of the years | 5.6 m a day | 10.0 m a day |

The array comes to 1,388 rings of 11.8 million tiles at 17,761 to 19,898 km and 139 Gt, of which 21 Gt are
ballast. Terluna's inventory has 46 Gt in 28.2 million tiles and no room for a frame. The tiles send the Moon 1.7 W/m²
averaged over its surface, 2.7 by day and 0.7 by night, with Terluna's 0.571 for the share of the heat that leaves
toward the Moon.

**The gap.** The 150 m are the clearance that Terluna asked of two surfaces. Here they are what remains after both
tiles' errors, 45 m each and 30 m where rings cross, and after the swings that the flights show.

**All of its rings.** The table comes from the command with `--all-rings`. Without it 544 of the rings fly, and the
command gives the same verdict. All rings of the stack that it laid were then flown as well: no gap and no row fell short.

**On other flights.** The stack was also flown from twelve start dates that it was not laid for, spread between its own,
and from its own with steps half as long. Every line of the table holds there too. The closest neighbours keep 170 m
or more where 150 m are asked, rows open by 924 m at most, flawed tiles stray up to 35 m, and the patches need
at most 0.91 of their strength.

## One size or several

A ring's shape sets what its tiles have to weigh, since light stretches the ring of a light tile further. With one shape
for all rings, the tile that is heaviest for its place decides for the whole array. That is the window tile at the
middle, whose film alone weighs 27 g/m². A smaller window tile needs less of a frame, so every orbit can be longer and
every tile of the array lighter. Small tiles have their price in room. The gate, the errors and the lift of the shingle
take as much between rings of small tiles as between those of large ones, so more rings make a deeper stack, and a
deeper stack asks for more steering. The annulus tiles carry ballast in any case, and a larger frame can take its place.
So the window tiles are small, and the annulus tiles large enough to keep the stack shallow.

Patches weigh on the array, too. Half of each patch reflects while it rests. On the outermost tiles that makes up more
than two fifths of light's whole push, which weight has to balance. Only the last few degrees need patches of that
strength, and a second build with weaker ones serves the rest of the annulus.

Three designs went through the whole command under the same rules. Those of one size have one build for either film:

| Tiles | Shape | Rings | Million tiles | Gt | Steering | Patches, of 1 | |
|---|---:|---:|---:|---:|---:|---:|---|
| The mix | 0.050 | 1,388 | 11.8 | 139 | 0.324 of 0.45 | 0.87 | every check holds |
| 14 km throughout | 0.045 | 1,556 | 13.9 | 169 | 0.363 of 0.45 | 0.89 | every check holds |
| 13 km throughout | 0.047 | 1,682 | 16.2 | 160 | 0.455 of 0.45 | 0.95 | fails: the steering, the same by the flights |

So the mix weighs 18% less than tiles of 14 km throughout, with fewer tiles and less steering. Tiles of 13 km throughout
would weigh 160 Gt and ask for 0.455 of the full rolls, a little more than is allowed. Smaller ones make a deeper
stack still, and larger ones get heavier frames in the middle of the stack.

**A search over mixes.** One grid of 113,400 rings was flown for the window film and for the annulus film with patches
of five strengths, at five shapes. The graphics processor flew each of them through a year three times, all in 73
seconds. Each mix was laid from that grid in a few seconds, without the last fine spacing and with the weakest patches
that serve. Its figures lie 8 to 10% below the weights of the whole command and a fifth to a third below its steering,
and are best compared with each other ([record](../validation/array_design.json), `search`):

| What varies | Gt | Million tiles | Steering |
|---|---:|---:|---:|
| 12 km throughout, one build for either film, shape 0.048 | 143 | 18.5 | 0.39 |
| 13 km throughout, shape 0.047 | 146 | 15.7 | 0.31 |
| 14 km throughout, shape 0.045 | 153 | 13.5 | 0.29 |
| 13 km throughout, two builds of the annulus tile | 138 | 15.7 | 0.31 |
| Window tiles of 11 and 13 km, annulus tiles of 20 km, one build of these, shape 0.050 | 135 | 11.6 | 0.26 |
| The same with two builds of the annulus tile | 128 | 11.6 | 0.26 |
| With three | 126 | 11.6 | 0.26 |
| Two builds, annulus tiles of 14 km | 129 | 15.8 | 0.33 |
| Two builds, annulus tiles of 24 km | 129 | 10.4 | 0.26 |
| Two builds, window tiles of 12 km alone, shape 0.048 | 134 | 11.4 | 0.26 |
| Two builds, window tiles of 10 and 12 km, shape 0.052 | 123 | 13.2 | 0.30 |
| Two builds, rings that give up all of their own swing | 143 | 11.6 | 0.24 |
| Two builds, rings that give up none | 118 | 11.6 | 0.36 |
| Two builds, the shape growing from 0.050 at 12° to 0.054 at 26° | 125 | 11.6 | 0.31 |

Against 14 km throughout, mixing the sizes saves 11% of the weight and a seventh of the tiles. The second build of the
annulus tile saves another 6%, and would do so for tiles of one size as well. A third build, or a shape that grows
toward the edge, gains little.

The size of the annulus tiles hardly changes the weight, and trades their number against steering. Tiles of 28 km are
out of reach, since their frames alone weigh more than the shape allows. Tiles of 20 km were taken, since much of what
[stays open](#what-stays-open) gets harder with size. Window tiles of 10 and 12 km would save another 4% of the weight
for 14% more tiles.

## What stays open

- **Assumed parts.** The carrier film, the rims, the switched patches and the power supply have no measured hardware
  behind them, and the figures for booms and cables describe new material at room temperature. The two flaws of the
  steered tiles are assumed as well. Component-level studies examining these targets appear in
  [tiles/README.md](tiles/README.md), beginning with [cryogenic switchable optical patches](tiles/cryogenic_patches.md).
- **Knowing where a tile is.** The steering takes each tile's place and speed as known. Holding a tile within 30 m needs
  them to a few metres, by a means that is still to be designed.
- **The sheet and frame.** Wrinkles, joints, unfolding, heat bending and vibration under the switched patches lie outside
  the sizing. A strip of patches that is switched on takes three to four times light's mean push, where the sheet is
  sized for twice. The posts of three of the four tiles have walls down to 1/3200 of their radius, thinner than the tubes
  behind the crumpling rule, which reach 1/1500.
- **Ballast.** About a seventh of the array's weight is ballast, nearly all of it on annulus tiles, there to hold the
  rings' shape. A heavier sheet that does some work would serve better.
- **Many years in a row.** Six separate years, spread over the 18.6 years in which the Moon's orbit plane swings round,
  stand for the whole. The rolls could follow it from year to year, which a single long flight has yet to show.
- **Neighbours one by one.** Each tile flies alone. The pull of the tiles about it, and their passing shadows, enter only
  as a mean count of the films ahead.
- **Light the films return.** Moonlight and infrared sent back to the Moon, and starlight redirected by the films, belong
  to step 3 of the [programme](array.md).
- **Failures.** A tile loose in the stack is outside the calculation.
