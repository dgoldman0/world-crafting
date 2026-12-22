# Designing an array from its tiles' parts

21 December 2026, extended 22 December 2026 · [Array programme](array.md) · [Building and flying a few tiles](array_builder.md) ·
[Record](../validation/array_design.json) · [Compiled flights](../validation/array_flights.json) ·
[Limits of the core](../../notes/array.md)

A tile is defined by its parts, and the lab works out the rest: its weight, its depth, the light it catches behind other
tiles, the effort of turning it and the room it needs among its neighbours. The design command joins the tiles into a
whole stack and flies its rings from six start dates. It then lets a sample of them steer themselves by light through each
of those years, and reports every requirement beside what the design has.

The Open Moon design of 22 December closes: all of the command's checks hold ([below](#the-open-moon-design)). Its
1,560 rings of 14 km tiles need 0.29 of the steering that a full roll gives, where the design allows 0.60. The
checks cover the frames, the rolls, the order and spacing of the rings, the shade, and tiles that keep their paths
through a year although they weigh 1% more or less than they believe and are pushed unevenly. Several parts still rest on
assumed values, which the command lists, and [what stays open](#what-stays-open) lies outside its checks.

## Running it

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python
python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu --workers 6 --threads 5 --out design.json
```

This takes about three minutes on 30 threads of the lab's compute machine, and design runs belong there
([lab/README.md](../README.md), "A compute machine"). The command prints a table and exits with 0 when every check
holds, 1 when one fails and 2 when the definition itself makes no array. `--out` keeps the full report in a new file.
`--looks` says how often the sample is flown. The first three times the stack is ordered anew by the swings that were seen,
and after that only its spacing changes, so that the last flights judge the stack they were flown for. The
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

Materials come by name from [a table](../arrays/materials.json) that says what stands behind each value: a maker's
figure with a stated reduction, or an assumption. The report repeats the assumed ones.

**Sizing.** Sunlight, the rolls and the change of gravity across the tile load the sheet. The load sets the tension that
keeps the allowed sag, the tension sets the cables and booms, and the finished mass sets the turning effort, the rims
and their power. The round repeats until the mass settles ([array_tile.py](../worldlab/array_tile.py)). A sized tile can
be handed to the [flexible builder](array_builder.md), which reproduces its mass.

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
measure of its eccentricity. All rings are therefore held at one shape, 0.046, and each ring's tiles carry the ballast
with which it rests there by itself. The charts are flown with it. Charts flown at each tile's own shape and corrected
afterwards misjudged the rolls by a quarter and more near the edge of the stack.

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

**The slow spiral.** A shingled tile leans along its motion, so light pushes it back a little by day and on by night. The
films ahead weaken the night's push, and a ring left alone sinks by about 50 km a year and falls out of step with the
Sun. Tiles whose shingle gets a little steeper by night balance that push by themselves, by about 0.4 to 0.8° here, and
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

**Through the months.** Earth swings each orbit once and twice a month, neighbours a little differently and the two sides
apart, since the stack as a whole tilts by up to 0.6° against Earth's path. The patches also give rings that lie next to
each other the same swing, as far as that moves an orbit's far point. A shift of the far point changes by itself: Earth
turns it round and, twice a month, swaps it for its mirror image. Two test flights show how each ring answers, and
the patches are set by that. In a trial at the edge of the stack, neighbours closed by 370 m then, where they had closed
by 580 m. What stays of the swing is given room: neighbours of one side close by 78 to 371 m, and a ring and its
mirror ring part by up to 0.6 km near a lean of 3° and 6.8 km at 25°.

**Tile by tile.** Every tile sets its patches, its roll and its shingle anew 24 times a turn by the gains of a linear
regulator. The plan lives with the Moon's shadow, which kicks the inner rings once a turn for a season. Tiles that weigh 1%
more or less than they believe, and are pushed unevenly by 0.3% for eight hours at a time, stray up to 32 m from it,
and 20 m where rings cross. Corrections at half that pace let them stray almost three times as far. Both flaws are
assumed values.

## Ordering the rings

Every ring crosses all the others on one line, where each needs a radius of its own. The rings of one side can follow each
other closely. A change from one side to the other costs several kilometres, since the sides swing apart. A search over all
orders (dynamic programming) finds the one that asks for the least steering: runs of one side and then of the other, two
rings long near the middle and up to 148 further out, with 130 changes in all.

Rings that take turns, one of each side, fit nowhere: even three times the full rolls would leave them too little room. In a
trial that held each ring to its mirror ring by steering alone, the tiles ran out of patches beyond a lean of about 10°.

**What the check watches.** The laid stack is judged by a sample of about 80 rings in each of the six years: neighbours
from the middle to the edge, watched at 48 places round the orbit, rings that meet across a change of side, rows across a
run of the other side, and the first and last rows of either side. The gaps and rows of all other rings are laid by what
the sample shows, widened by a fifth and 20 m, and by three fifths for rows across a run.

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
| NumPy, one core | the reference | the reference | 65 | 151 |
| The processor, double precision, 16 threads | within 10⁻¹³ | within 10⁻⁸ | 3,700 | 3,900 |
| The graphics processor, double | within 10⁻¹³ | within 10⁻⁸ | 1,200 | 5,800 |
| The graphics processor, single | typically 4 × 10⁻⁷, at most 3 × 10⁻⁶ | typically 0.02, at most 0.2 | 7,000 | 95,100 |

The double-precision figures compare 48 rings with NumPy, and the single-precision ones 10,000 rings with double. For a few
rings among thousands, two rates of circling fit a flight nearly equally well, and single precision picks the other one.
That moved the eccentricities of such a ring by up to 0.0003 here.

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

**The edge.** The outermost planes sway by about 1° twice a month, so their rows go on beyond the edge of the shade by as
much as the flights see them fall back. A ring also stretches, and its own tiles draw apart by up to 380 m where they
serve, within the 560 m by which each covers the edge of the next.

**Crossing rings climb.** Where rings cross at the nodes, their tiles rise or sink by the eccentricity, along tracks
that part by twice the lean. Two crossing sheets are then out of parallel, and each ring gets the room that this takes.

## The Open Moon design

| Tile | Where it flies | Full weight, g/m² | Of which film | Booms and hub | Rims | Ballast carried |
|---|---|---:|---:|---:|---:|---:|
| Window | Leans up to 11° | 54 | 26.9 | 12.1 | 3.3 | 2 to 6 |
| Annulus | Beyond 11° | 121 | 10.2 | 38.7 | 4.5 | 17 to 65 |

| Check | Needs | Has |
|---|---:|---:|
| Load on each tile's parts, against its limit | 0.80 | 1.00 |
| Steering that holds every ring, of the full rolls | 0.29 | 0.60 |
| The same by the drift that six flown years show | 0.29 | 0.60 |
| How much steeper the shingle gets by night | 0.91° | 1.10° |
| Gap left between neighbours of one side, after both tiles' errors | 150 m | 179 m |
| Gap left where a run of one side meets one of the other | 150 m | 350 m |
| Opening of the rows as the Sun sees them, within the overlap | 599 m | 980 m |
| Edge of the shade, and how far the last rows reach at the least | 1,828.6 km | 1,854.7 km |
| Parting of a ring's own tiles along it, within the overlap | 474 m | 560 m |
| Straying of a flawed tile | 32 m | 40 m |
| The same where rings cross | 20 m | 30 m |
| Patches that turn the window tile and keep its path | 0.81 | 1.00 |
| Patches that turn the annulus tile and keep its path | 0.86 | 1.00 |

The array comes to 1,560 rings of 13.9 million tiles at 17,798 to 19,908 km and 191 Gt, against 46 Gt in 28.2 million
tiles for Terluna's inventory, which had no room for a frame. The tiles send the Moon 1.7 W/m² averaged over its surface,
2.7 by day and 0.7 by night, with Terluna's 0.571 for the share of the heat that leaves toward the Moon.

**The gap.** The 150 m are the clearance that Terluna asked of two surfaces. Here they are what remains after both tiles'
errors, 40 m each and 30 m where rings cross, and after the swings that the flights show.

**On other flights.** The same stack was flown from six other start dates between its own, with twice as many pairs of neighbours,
and with steps half as long. Every line of the table holds there too. The closest neighbours keep 172 m or more where
150 m are asked, rows open by 622 m at most, flawed tiles stray up to 34 m, and the patches need at most 0.93 of their
strength.

**Other sizes.** The same tiles at other sizes, each with its lightest frame and its own ballast:

| Side | Rings | Million tiles | Gt | Steering | Night shingle | Patches, of 1 | |
|---|---:|---:|---:|---:|---:|---:|---|
| 17 km | 1,292 | 9.5 | 202 | 0.37 of 0.60 | 0.79 of 1.0° | 0.97 | closes |
| 14 km | 1,560 | 13.9 | 191 | 0.29 of 0.60 | 0.91 of 1.1° | 0.86 | closes |
| 12 km | 1,834 | 19.1 | 181 | 0.40 of 0.65 | 1.20 of 1.3° | 0.85 | closes |
| 10 km | 2,220 | 27.8 | 178 | 0.79 of 0.75 | 2.21 of 1.8° | 0.86 | fails |

Tiles of 14 km keep the largest reserve of steering, and larger ones weigh more. Terluna's 10 km comes close: its 2,220
rings ask for a little more steering and a steeper shingle by night than the design allows.

## What stays open

- **Assumed parts.** The carrier film, the rims, the switched patches and the power supply have no measured hardware
  behind them, and the makers' figures for booms and cables describe new material at room temperature. The two flaws of the
  steered tiles are assumed as well.
- **Knowing where a tile is.** The steering takes each tile's place and speed as known. Holding a tile within 30 m needs
  them to a few metres, by a means that is still to be designed.
- **The sheet and frame.** Wrinkles, joints, unfolding, heat bending and vibration under the switched patches lie outside
  the sizing. A strip of patches that is switched on carries about three times the light load the sheet is sized for.
- **Ballast.** Much of an outer tile's weight is ballast, there to hold the ring's shape. A brighter film or a heavier
  sheet that does some work would serve better.
- **Many years in a row.** Six separate years, spread over the 18.6 years in which the Moon's orbit plane swings round,
  stand for the whole. The rolls could follow it from year to year, which a single long flight has yet to show.
- **Neighbours one by one.** Each tile flies alone. The pull of the tiles about it, and their passing shadows, enter only
  as a mean count of the films ahead.
- **Light the films return.** Moonlight and infrared sent back to the Moon, and starlight redirected by the films, belong
  to step 3 of the [programme](array.md).
- **Failures.** A tile loose in the stack is outside the calculation.
