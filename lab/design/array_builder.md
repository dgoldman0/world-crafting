# Building and analysing an orbital array

19 December 2026 · [Array programme](array.md) · [Limits of the flexible model](../../notes/array.md)

The [builder](../worldlab/array.py) turns a versioned scenario into individual flexible tiles in a
shared gravitational and optical environment. A calculation can stop after sizing the hardware
and checking the energy budgets, or it can propagate the tiles and sample the light at specified
receivers. The examples exercise these calculations on small parts of hypothetical arrays.
Their heat budgets are test inputs. The physical heat delivered by a fleet still needs the climate
calculation in step 3.

## Running a case

From the repository root, with the lab environment active, use a fresh output path for each report.

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=lab:python
python -m worldlab.array lab/arrays/open_moon.json --build-only --out sizing.json
python -m worldlab.array lab/arrays/open_moon.json --out lunar-flight.json
python -m worldlab.array lab/arrays/second_moon.json --out second-flight.json
```

The first two commands use the [three-tile lunar case](../arrays/open_moon.json).
The [second environment](../arrays/second_moon.json) includes a nearby planet, a moving companion
and a star illuminating different films. Its night budget deliberately exceeds the limit.
Omitting `--out` writes the report to standard output. The command protects existing output files.
The default limit of 32 members bounds the size of a local example. Set `--max-members` explicitly
for a larger calculation. Ray tracing and pairwise clearance checks become expensive as the fleet grows.

| Exit | Interpretation |
|---|---|
| 0 | Calculation completed with the declared energy limits met or with reference comparisons alone |
| 1 | An energy limit was exceeded or its check remains unresolved |
| 2 | Invalid case, unavailable input or output error |
| 3 | The numerical flight stopped early. Inspect the reason, last time and available samples |

Inspect `energy`, `loading` and `flight` separately. A successful calculation can find a gap in
coverage. Each report records its scenario, the identities of the code, structural models and
inputs, and the numerical library versions. The Python interface exposes the same calculations
through `with build(scenario) as case`, where `case.report` contains the sizing results,
`case.types` exposes the structural products and `case.analyse()` returns the flight report.

## A case for another world

Copy one of the examples and edit the following sections of `worldlab.orbital-array/1`.
Use International System (SI) units except where the key specifies another unit. Angles suffixed `_deg` use degrees.
The frame and epoch apply to the entire environment.

| Section | Inputs and conventions |
|---|---|
| `environment` | In `worldlab.array-environment/1`, name the origin and give each body's gravitational parameter in m³/s², radius in metres and position provider. The star is one of these bodies. Its radius and distance determine its angular extent. |
| `star` within the environment | State the spectrum and perpendicular irradiance in W/m² at the reference distance. Irradiance varies with inverse squared distance. Uniform disk samples use parallel rays at the origin. |
| `perturbers` and `occluders` | Select the bodies that exert differential gravity and those that block light separately. The origin supplies central gravity. Include it among the occluders to model night-side flight. |
| `target` | Supply the protected radius in metres and positions of receiver probes in the origin-centred frame. The probes sample a volume, so the reference body itself is omitted from their eclipse check. Set a maximum broadband transmission fraction and a minimum clearance in metres. |
| `numerics` | Supply the duration, output spacing bound and maximum integration step in seconds, solver tolerances and number of source rings. Zero, one and two rings give one, seven and nineteen source directions respectively. |
| `array` | Name the support designs and tile types, assign members to groups and optionally compare window and annulus loading. |
| `energy` | Specify the beam setting, optional bounds, use of propellant and comparable flux estimates for the candidate at that setting. |

In an illustrative nonrotating frame, each `state` supplies either `fixed_m` or
`samples_s_m`, a table of elapsed seconds and three Cartesian coordinates in metres.
Linear interpolation requires increasing times that span the flight. For Solar System positions
use the International Celestial Reference Frame (`ICRF`), an unzoned calendar epoch in barycentric
dynamical time (`epoch_tdb`) and `{"de440s":"moon"}` or another supported kernel body for
each state. The lab verifies the local ephemeris against its stored digest. The environment
subtracts the reference body's position from each supplied position and subtracts the
acceleration at that origin when evaluating perturbations.

## Hardware, layout and control

Each support uses the dimensions, loads and material properties of
[`scalloped_support`](../../python/engineering/array_support.py). A tile specifies its support,
membrane film, substrate mass and area-averaged trim hardware mass in kg/m², equipment mass
at the hub in kg, mesh divisions and retained elastic modes. Include wheel hardware in the
equipment mass when specifying rotors. On the `annulus_film.json` spectrum, select the window
stack or a catalogue row by thickness and coating. For another spectrum, supply the film's
mass, source and matched reflectance, absorptance and transmittance. The three fractions sum
to one. A dimmer redirects a share of the transmitted beam by reflection or absorption.
These choices change the pressure and the torque available to turn the tile.

A group specifies one Cartesian `state` or a circular `ring` segment of `count` members.
Cartesian positions and velocities are relative to the origin. The optional orientation
quaternion is scalar first. For a ring, rotate about the reference z axis by the node longitude,
then about the line of nodes by the inclination. The initial phase and spacing place each
member in that plane. Before applying roll and shingle angles, local x runs along the velocity,
y along the orbit normal and z radially outwards. Ring members begin with circular velocities
and the spin of the orbital frame. Their subsequent motion follows the flexible solver.

The optional group `control` requests a constant `force_world_N` or `torque_body_N_m`, or both.
Finite trim uses `trim_fraction` and `trim_max_reflectivity`. Each of the three wheel axes needs
a rotor inertia, torque limit and momentum capacity. The flight records residual forces and
torques, wheel utilisation and the stopping time at a known validity limit. The separate
loading comparison prescribes its own roll histories.

### What the estimates measure

* The structural calculation concentrates the masses of the booms and hub members at their
  endpoints. For each tile the report gives that inertia tensor beside the distributed
  reference and the relative difference in Frobenius norm. Columns of each inverse tensor give
  angular acceleration in rad/s² under unit torques of 1 N·m at rest. The comparison measures
  rigid response. The flexible flight still uses the endpoint approximation.
* The [loading comparison](../worldlab/array_loading.py) uses a circular orbit at the specified
  radius, parallel illumination in the orbit plane, initial irradiance and unobstructed tiles.
  With radial and tangential accelerations `fr` and `ft`, the eccentricity vector changes at
  `(2 ft r̂ − fr t̂)/v`, where `v` is orbital speed. Averaging its transverse component over a
  symmetric roll gives a drive per unit light pressure. The annulus loading that matches the
  window equals the window loading times the ratio of those drives. Loading uses the total
  modelled mass per retained membrane area. With zero roll the ratio reduces to the ratio
  of reflected plus absorbed fractions.
* The steering comparison rolls over one half orbit. With normal acceleration `fn`, the mean
  of `fn r̂/v` gives the plane rotation vector. Only reflection supplies side force in this
  model. The report compares the magnitude in degrees per day with any supplied demand and
  gives the change between 2,048 and 4,096 midpoint samples. The peak side acceleration is
  the separate optimum for a single tilted face. Eclipses, disturbances, needed roll momentum
  and actual steering in a fleet require further checks.
* The [energy checks](array.md#energy-limits-for-the-array) multiply the full beam flux on
  each row's basis by the declared scale. Supply each returned flux once. `redirected_starlight`
  comes directly from the star, while `returned_sunlight` and `returned_infrared` come back
  from the world. `glow` is the array's thermal emission reaching the world. `exhaust` counts
  deposited energy from propulsion, excluding any share already counted. Select `incident`
  or `deposited` for each budget and use the same boundary, averaging area and interval
  throughout that row. Each area or time limit needs its own row. An omitted or null return
  leaves sums involving it unresolved unless the known terms already exceed a limit.
  Propellant-free designs contribute zero exhaust heat. A full-beam comparison is a reference
  even when the scenario supplies no total limit.
* The flight reports coverage and transmitted light at the receivers, with eclipse effects
  separate. The lowest clearance estimate bounds separation between sampled mesh envelopes.
  A bound below the requested gap leaves clearance unresolved. The samples establish neither
  continuous separation nor ultraviolet protection. Material strength, thermal behaviour,
  hardware reliability and a complete operating cycle need independent evidence.

## Numerical checks

The [numerical record](../validation/array_general.json) separates the two example flights
from the [lunar benchmark](../validation/flexible_benchmark.json). The three-tile example uses
the central body's gravity, radii and stellar flux from the [shared constants](../../python/shared/constants.json).
The positions are a fixed test geometry. Both examples use the support assumptions of the lunar
benchmark. The second system's bodies, films and positions are illustrative.

| Two seconds of modelled flight | Three lunar tiles | Two tiles at the second moon |
|---|---:|---:|
| Global deposited power, limit 100 W/m² | 100 W/m² | 100 W/m² |
| Night deposited power, limit 0.6 W/m² | No night limit | 0.8 W/m² |
| Highest sampled transmission, limit 95% | 100% | 98.57% |
| Modelled annulus loading | 31.34 g/m² | 31.13 g/m² |
| Annulus loading for equal drive in the prescribed roll | 29.79 g/m² | 29.03 g/m² |
| Relative difference between annulus inertia tensors | 24.83% | 24.96% |

The synthetic second case puts 0.2 W/m² of exhaust heat over the night half and zero over
the day half, an average of 0.1 W/m² globally. At night it adds to 0.6 W/m² of glow.
Both groups of tiles leave receiver rays exposed. The comparison of annulus loadings uses
the example window masses, illuminated area convention and roll law. It applies to these
inputs alone.

The builder reconstructed all ten annulus products for the original 24 lunar flights.
Their model hashes matched the products built from the benchmark inputs in the same
environment. The existing flight harness reproduced 13 cases and met the integrator
tolerance in nine more. In the two cases cutting a pair of equal-frequency modes at
20 and 40 modes, the locally generated shapes differed. Repeating those two flights
on the recorded shapes reproduced the reference results, as required by the original
[comparison rules](../worldlab/array_benchmark.py). The
[mode selection limitation](../../notes/defect_log.md#c27-array-core-the-retained-modes-cut-inside-a-degenerate-pair-l-open)
remains. The test compares calculations within the model. The structural response of
real materials remains unverified.
