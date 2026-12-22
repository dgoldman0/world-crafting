# Designing an array from its tiles' parts

21 December 2026 · [Array programme](array.md) · [Building and flying a few tiles](array_builder.md) ·
[Record](../validation/array_design.json) · [Compiled flights](../validation/array_flights.json) ·
[Limits of the core](../../notes/array.md)

A tile is now defined by its parts, and the lab works out the rest: its weight, its depth, the light it catches behind
other tiles, the effort of turning it and the room it needs among its neighbours. The design command joins the tiles
into a whole stack, flies a year of its rings and reports each requirement beside what the design has.

The first design for the Open Moon carries its loads and covers its shade, and falls short in two places. Its rings need
up to 1.04 of the steering that a full roll gives, where the design allows 0.75, and the outer tiles need about twice
the switched reflectance they have ([below](#the-first-design-for-the-open-moon)). Several parts rest on assumed values,
which the command lists.

## Running it

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python
python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu --workers 6 --threads 2 --years 4 --out design.json
```

This takes about five seconds on 12 threads of the lab's compute machine, and design runs belong there
([lab/README.md](../README.md), "A compute machine"). The command prints a table and exits with 0 when every check
holds, 1 when one fails and 2 when the definition itself makes no array. `--out` keeps the full report in a new file.
`--years` flies the sample rings that long at the end, with their settings left alone. The
[example](../arrays/open_moon_design.json) reads the pinned DE440s ephemeris. A design for another world may put its
star and planets on stated circles instead (`world.sky.circles`).

`--flights cpu` compiles the flights with gfortran at the first use and flies them in double precision, and
`--flights gpu` takes them to an AMD graphics processor in single precision ([below](#compiled-flights)). By default
NumPy flies the rings, which needs no compiler and takes about 90 seconds on six cores.

## Describing a tile

| Part | What the definition states |
|---|---|
| `side_m` | The side of the square |
| `film` | Titania and silica thicknesses and the coating, from the [table of films by colour](../arrays/film_bands.json) |
| `carrier` | The sheet that takes the film's tension: its material and its mass per square metre |
| `patches` | The share of the film whose reflectance can be switched, the gain when it is on, its mass and its switching energy |
| `support` | The materials of booms and cables, the depth, bays, tubes and hub of the frame, the retreat of the edges, and the sag and give allowed |
| `store` | The spinning rims that turn the tile: material, radius, rim speed, mounts and reserve |
| `power`, `avionics_kg`, `growth` | Supply and housekeeping, electronics, and the allowance added to everything but the film |

Materials come by name from [a table](../arrays/materials.json) that says what stands behind each value: a maker's
figure with a stated reduction, or an assumption. The report repeats the assumed ones.

**Sizing.** Sunlight, the rolls and the change of gravity across the tile load the sheet. The load sets the tension that
keeps the allowed sag, the tension sets the cables and booms, and the finished mass sets the turning effort, the rims
and their power. The round repeats until the mass settles ([array_tile.py](../worldlab/array_tile.py)). A sized tile can
be handed to the [flexible builder](array_builder.md), which reproduces its mass.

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
orbit alone, the night half needs 5.9×10⁹ N·m·s where both halves need 9.5×10⁹, on Terluna's tile and roll. The slower
rolls of the present design need about 2×10⁹.

## Flying the rings and choosing their order

Each start date flies every kind of tile over a grid of radii and leans, unrolled and with either extreme roll, on both
sides of the stack ([array_dynamics.py](../worldlab/array_dynamics.py)). The yearly turning of a ring's plane becomes
repeatable once four things are kept apart from it:

- **The launch.** A ring launched off its resting shape circles it all year, and the turning mixes the two. A first
  flight shows the circling and the next leaves it out.
- **The mean orbit.** Earth's pull puts the radius at launch 1 to 2% off the mean, which alone moves the turning by about
  0.02° a day. Rings are named by their mean radius and lean.
- **The shared wobble.** The Moon's orbit plane swings against the Sun's path, and every ring follows. A straight line
  through one year, as Terluna drew it, reads that wobble as drift and sets the two sides of the stack about 0.02° a day
  apart. With the wobble fitted they agree within 0.005° on average and 0.015° at worst, and the mean of a ring and its
  mirror cancels most of the rest.
- **The step.** The integration drains an orbit's energy as the fifth power of its step. Near 19,000 km it takes 90 m a
  day from the radius with steps of 90 minutes and 3 m with the 45 minutes used here.

**The slow spiral.** A shingled tile leans 1.5° along its motion, so light pushes it back a little by day and on by
night. The films ahead weaken the night's push, and a ring left alone sinks by about 50 km a year and falls out of step
with the Sun. The patches cure it by reflecting less by day and more by night. That work, the hold on each ring's shape
and the turning of the tile share one budget, which the command checks.

Every ring crosses all the others on one line, where each needs a radius of its own. The
[order](../worldlab/array_stack.py) gives rings near the middle, whose planes hardly need steering, the radii that suit
nobody else, and finds the least steering that holds them all with the stated gap. Neighbours also have to keep nearly
the same shape and roll nearly alike, so tiles that meet in the stack have to be matched. The change in a held ring's
shape is carried back into its turning.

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
| NumPy, one core | the reference | the reference | 86 | 200 |
| The processor, double precision, 16 threads | within 10⁻¹³ | within 10⁻⁸ | 4,300 | 4,800 |
| The graphics processor, double | within 10⁻¹³ | within 10⁻⁸ | 1,500 | 7,200 |
| The graphics processor, single | typically 4 × 10⁻⁷, at most 2 × 10⁻⁵ | typically 0.02, at most 0.3 | 10,000 | 120,000 |

The double-precision figures compare 48 rings with NumPy, and the single-precision ones 10,000 rings with double. For one
ring in some thousands, two rates of circling fit a flight equally well, and single precision picks the other one. That
moves the ring's eccentricities by a few thousandths at most.

Checked with either kind of compiled flight, every line of the Open Moon design agrees with NumPy's within 0.004%. The
report names what flew its rings. Where a line of a design sits near its limit, the double-precision flights of
`--flights cpu` decide.

A single design takes four to five seconds either way, since its flights are small batches that leave most of the
graphics processor idle. The graphics processor gains with thousands of rings in one flight, as a search over many
designs would fly them. Leaner versions of the code, with the four stages of a step in one loop or with each ring's
settings copied into registers first, gained at most 7% on either device, so the plainer code stays.

## Covering the shade and clearing the crossings

**Two shades.** Every ray that could reach the Moon's surface has to pass a window tile, and the wider shade reaches out
to four lunar radii. Each kind of tile states the radius it guards (`shades_to_m`), and the command adds the width of
the Sun's disc. The rings keep to the plane of the Moon's orbit while the Sun stands up to 5.1° above or below it
through the year, which moves the whole pattern by about 1,700 km as the Sun sees it. `swing_deg` adds half a degree for
the straying of the planes. So the window tiles reach out to leans of 11° and the outermost rings to 25°.

**Rows as the Sun sees them.** A ring also crosses toward the Sun two to three kilometres further out than the one below
it, and at an angle that step opens the row between them. The rows therefore close up toward the edge. A count of rays
through a laid stack finds none that slips through with the Sun at 5° to either side.

**Crossing rings climb.** Where rings cross at the nodes, their tiles rise or sink by the eccentricity, along tracks
that part by twice the lean. Two crossing sheets are then out of parallel, and at the edge of the shade a 10 km tile
comes 280 m closer to the one it crosses than its centre does. Each ring gets that much more room.

## The first design for the Open Moon

| Tile | Where it flies | g/m² | Of which film | Booms and hub | Rims |
|---|---|---:|---:|---:|---:|
| Window | Leans up to 11° | 57.3 | 26.9 | 21.7 | 5.6 |
| Annulus | Beyond 11° | 54.5 | 10.2 | 34.5 | 6.5 |

| Check | Needs | Has | |
|---|---:|---:|---|
| Gap between a ring's own tiles, with 7 m of error each | 164 m | 165 m | |
| Gap between crossing rings, with 195 m of error each | 875 m | 880 m | |
| Gap between neighbours as they roll, with 195 m of error each | 613 m | 613 m | |
| Load on each tile's parts, against its limit | 0.80 | 1 | |
| Steering that holds every ring, of the full rolls | 0.92 | 0.75 | fails |
| The same rings in the hardest of six years | 1.04 | 0.75 | fails |
| Patches that turn the window tile and hold its ring | 0.66 | 1 | |
| Patches that turn the annulus tile and hold its ring | 2.05 | 1 | fails |
| Steering needed by ten pairs of rings flown in each of six years | 1.03 | 0.75 | fails |
| The same pairs left alone for four years | 1.65 | 0.75 | fails |

The array comes to 2,116 rings of 26.2 million tiles and 136 Gt, against 46 Gt in 28.2 million tiles for Terluna's
inventory, which had no room for a frame. The tiles send the Moon 1.6 W/m² averaged over its surface, 2.6 by day and 0.6
by night, with Terluna's 0.571 for the share of the heat that leaves toward the Moon.

**Where it falls short.** The rings share one line of crossings, so each needs a radius of its own there. The room for
the climb and the closer rows spread those radii wider than the rolls can hold in step with the Sun. The outer rings
then also have to be held well off the shape that light gives them, which the patches pay for.

Three changes could ease this, each still to be tried:

- **A small roll at the nodes.** Tiles that roll by the eccentricity times the tangent of the lean, at most 1.6°, as they
  cross lie parallel to the tiles they cross and need no room for the climb.
- **A steeper shingle by night.** The patches of the present design spend about half their strength on the spiral below.
  A tile that leans a little further along its motion by night than by day would balance that push by itself.
- **Films matched to each ring.** A slightly brighter or heavier tile rests at another eccentricity, so the shape a ring
  needs could be built in.

## What stays open

- **A ring and its mirror through the year.** With the Sun on one side of the plane, light pushes one ring of a pair
  harder than the other, by about 7% each way at a lean of 20°. Flown in a plain sky with nothing holding them, the two
  part by 40 to 520 km where they cross within a year, and their gap is 0.9 km. Patches that follow the season close most
  of that, at a cost the command has yet to count.
- **Twice a month.** Earth's pull swings leans, radii and shapes twice a month, which opens and closes the rows and the
  gaps a little. The command works from the means.
- **Holding position.** The design needs each tile within 195 m of its place among other rings, and within 7 m of its
  neighbours in its own ring. Terluna's exploratory flight kept 150 to 250 m, at 15,000 km with tiles of 62.7 g/m². These
  tiles have yet to be flown together.
- **Longer flights.** With their settings left alone the sampled rings fall further out of step each year, and their
  leans drift by up to 0.2° a year. A flight that keeps correcting its rings has yet to be made. The rings within 3° of
  the middle are outside the sample.
- **Assumed parts.** The carrier film, the rims, the switched patches and the power supply have no measured hardware
  behind them, and the makers' figures for booms and cables describe new material at room temperature.
- **The sheet and frame.** Wrinkles, joints, unfolding, heat bending and vibration under the switched patches lie outside
  the sizing. A strip of patches that is switched on carries about three times the light load the sheet is sized for.
- **Light the films return.** Moonlight and infrared sent back to the Moon, and starlight redirected by the films, belong
  to step 3 of the [programme](array.md).
- **Failures.** A tile loose in the stack is outside the calculation.
