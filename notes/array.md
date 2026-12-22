# The orbital shield array's core: correctness, limits and room for improvement

Notes on the core of Terluna's orbital shield array, ported on 29 November 2026 from Terluna at `0800daaf` under its
package paths (`python/provenance.json`; `PROVENANCE.md`, "Python tools"): the flexible tile in
`python/engineering/` (`array_flexible.py`, with `array_support.py` and `array_tile.py`, which build its support), the
coupled fleet, optics, environment, ephemeris and Moon-centred gravity in `python/protection/dynamics/`, and the films
in `python/protection/spectra/` (`annulus_film.py`, `short_wave.py` and their products). The lab adds three pieces of
its own: the reader of each film's coefficients (`protection/spectra/film_optics.py`), the restorer of the shield
tools' outside inputs (`protection/fetch_inputs.py`, `protection/inputs.json`), and Terluna's fixed-case benchmark
stated as a lab case (`lab/worldlab/array_benchmark.py`, its full run in `lab/validation/flexible_benchmark.json`).
The [programme](../lab/design/array.md) describes this port as step 1.
The [step 2 builder](../lab/design/array_builder.md) shares the structural product with the
benchmark and adds a configurable environment, a comparison of the inertia tensors, a
prescribed roll calculation and checks on supplied energy budgets. The
[numerical record](../lab/validation/array_general.json) separates these estimates from
the propagated trajectories. Since 21 December 2026 a case can describe its whole fleet, and
[orbit averages of its rings](../lab/worldlab/array_rings.py) then give the beam and the tiles' heat on the world
([record](../lab/validation/array_fleet.json)). Since the same day a [design command](../lab/design/array_tiles.md)
sizes tiles of one kind or several from their parts, orders the rings of the whole stack, flies them through six years
and lets a sample of their tiles steer themselves by light ([record](../lab/validation/array_design.json)).
Component-level studies examining the tile sizing's assumed hardware appear in
[lab/design/tiles/README.md](../lab/design/tiles/README.md).

## What the core computes

- **The tile's structure.** `scalloped_support` sizes a square tile's support, four radial trusses and a hub of four
  more, with circular edge cables, from a side, a membrane tension, an edge retreat, two materials and the loads it
  carries. `model_from_support` meshes the scalloped membrane with linear triangles (a Coons map onto the four arcs,
  2 to 40 divisions a side) and builds a small-slope model of normal displacement: the prescribed membrane prestress,
  the cables' geometric stiffness, a cantilever compliance at each boom tip and an assumed twist restraint at the hub,
  all measured from the hub's best-fit plane, which leaves three exact rigid normal modes. It returns a count of
  elastic modes, mass-normalised and orthogonal to rigid translation and tilt, with their squared frequencies. The film's
  mass goes to the triangles' corners, rescaled to the exact curved area; the cables' mass goes along the polygon's
  edges; the booms' and hub's mass goes to the members' two ends.
- **The coupled fleet.** `flexible_fleet.Fleet` propagates each tile's centre of mass, quaternion, body angular
  velocity and modal coordinates, with optional three-axis wheels, from the kinetic energy of lumped points at
  x + R(r + Φq): the full rotational and modal mass matrix, the centrifugal and Coriolis terms, point gravity at each
  node and optional third bodies whose acceleration at the origin is subtracted. It integrates the work and angular
  impulse of the external forces, so that energy less work and angular momentum less impulse check the integration,
  and stops at a slope limit or at the wheels' capacity. A bounded trim of reflectance over four sectors of the film
  takes force and torque requests from a controller by bounded least squares.
- **The optics.** `flexible_optics.photon_forces` recomputes each face's normal, area and mutual shadowing from the
  deformed mesh at every call, traces each face centre toward each solar direction through every other face, and
  pushes each face by (S/c) A cos θ (a k − 2 r cos θ n): absorbed light along the sunlight, reflected light along the
  normal, transmitted light with no push. Each face's absorptivity, reflectivity and transmissivity are supplied
  coefficients, the same on both sides. `solar_disk_quadrature` samples the Sun's disc in 1, 7 or 19 directions, and
  `receiver_rays` traces receivers toward the source for sampled coverage.
- **The environment.** `flexible_environment` gives the differential point gravity of external bodies, opaque
  spheres' shadows and, from a supplied ephemeris, the Sun's directions, pressure and the Earth and Sun as perturbers
  and occulters at the Moon's centre. `ephemeris.py` reads JPL's DE440s kernel, checked by hash, through jplephem, and
  interpolates its states; `model.py` and `optical.py` give the Moon-centred gravity of a target trajectory, the
  finite Sun's occultation by Earth and the bound on what photon momentum can supply.
- **The films.** `annulus_film.py` and `short_wave.py` compute the transmission, reflectance and absorptance of
  titania-on-silica films from 0.1 to 2,500 nm by a normal-incidence thin-film recursion with CXRO's, Franta's and
  Siefke's optical constants; `annulus_film.json`, `stack_short_wave.json` and `protection/results/results.json`
  (the stored anti-reflection design) are Terluna's products. Their spectral computations call Terluna's
  `protection/model.py` and the middle atmosphere's escape model, which stay in Terluna, so here `areal_mass`,
  `grid`, `cxro_index` and the band integrals run, and `indices`, `film`, `spectrum`, `design_transmission`,
  `compute` and `main` raise an ImportError; the products are read as Terluna wrote them.
- **Each film's own coefficients.** `film_optics.py` reads a film's broadband reflectance, absorptance and
  transmittance from `annulus_film.json` (any row, or the window stack) or, for the annulus film and the window
  stack, from the whole-spectrum values of Terluna's `glow.json`, and adds the window's 5% dimmer as reflected or
  absorbed light, the form stated by the case; `body_options` hands the two coefficients to `Body`.

## Checks

- **Terluna's tests.** The five core test files collect 95 tests here, the count of their share of Terluna's focused
  suite, and all pass in the lab's environment (NumPy 2.5.3, SciPy 1.18.1). With `test_array_tile.py`,
  `test_array_support.py` and `test_dynamics.py` the ported tests number 178, and all pass in the lab's environment
  since jplephem 2.24 joined it later on 2026-11-29, the five of the ephemeris among them, which skipped before. In
  Terluna's research-drive environment `optics` (NumPy 2.3.3, SciPy 1.16.2, jplephem 2.24), with the DE440s kernel
  restored by hash to `protection/sources/`, all 178 pass (2026-11-29).
- **The films' coefficients** (`python/protection/tests/test_film_optics.py`, 12 tests). The window stack's row
  gives 4.69% reflected, 4.49% absorbed and 90.83% passed; its dimmer takes 4.54% of the sunlight; a reflecting
  dimmer gives the constraints review's drive of 0.274 and steering coefficient of 0.185, and the glow basis gives its
  annulus figures, 5.79% and 3.03%, 2R = 0.116 and 2(R + A) = 0.1765. The test reads Terluna's `glow.json` in place
  and checks the four recorded values and the product's hash it names, and pushes a flat face and a face tilted 20°
  through `photon_forces` with each film's coefficients, recovering (2R + A) S/c at normal incidence and a side force of
  2R cos²θ sin θ S/c from the reflected light alone, to 10⁻¹³.
- **The benchmark** (`lab/validation/flexible_benchmark.json`; `lab/tests/test_array_benchmark.py`). The lab states
  Terluna's 24 fixed cases and its support case from the declared inputs of `flexible_benchmark.json`, rebuilds the
  support and the ten structural products with the ported code and runs the cases on the ported core with the annulus
  film's coefficients, by rules fixed before the first case ran. The rebuilt support is Terluna's to the bit. In
  Terluna's library versions every structural product is Terluna's to the bit, each model's hash the record's, and
  all 24 cases return every terminal observable and count of right-hand sides of the record to the bit, on the lab's
  products and on Terluna's. In the lab's versions the eigensolver returns other last bits: nine cases take a step or
  two more or fewer of the integrator, their terminal positions within 7.5 × 10⁻⁹ m and probes within 5.6 × 10⁻¹² m,
  and the two cases whose retained modes end inside a degenerate pair (C27) move their probes by 12–17 µm. On
  Terluna's products in the lab's versions 23 cases reproduce the record to the bit, and the trim case's residuals
  move by 2 × 10⁻⁹ of themselves. All 24 pass the rules. The suite's test reruns the support, one product and two
  cases in about 2 s.

## Choices and their sizes

- **The films' coefficients.** Terluna's ring, keeping and attitude studies take every tile as a specular reflector
  of 13.795%, a coefficient of 0.276 at normal incidence; the core takes each face's coefficients as supplied, and the
  benchmark ran on the annulus film's own, 5.42% reflected and 3.02% absorbed. With the window stack's 4.69% and 4.49%
  and a reflecting dimmer of 4.54%, the window's steering coefficient 2R is 0.185, two thirds of the convention's
  0.276; with an absorbing dimmer it is 0.094 and the pressure coefficient 2R + A 0.184.
- **The dimmer's form.** Terluna's records leave it open (`film_optics.py`'s docstring names them), and its
  constraints review takes it as reflected. `with_dimmer` takes the form as a stated argument, and a dimmer on other
  hardware leaves the tile's film as it is.
- **Two spectral bases.** `annulus_film.json` weights its shares over 0.1–2,500 nm; `glow.json` adds the Sun's
  infrared beyond 2.5 µm as a scaled 5,772 K blackbody, which raises the window's reflectance by 0.354 point and the
  annulus film's by 0.368. The constraints review takes the window's figures on the first basis and the annulus's on
  the second (defect log, section d); a case takes both films on one basis. The product's band integrals also stop
  short of the 2,500 nm sample (C28), 5.5 × 10⁻⁷ of the annulus film's absorptance against glow's integral.

## Limits

- **Modal truncation.** On the benchmark's 60 s case none of the 6-, 12-, 20-, 40- and 80-mode truncations meets the
  record's probe criterion, 0.1 mm and 1% of the largest probe displacement, against the complete 170-mode basis of the
  12-division mesh: their terminal probes differ by 18.8, 28.2, 18.2, 3.46 and 2.04 mm. Counts of 81–169 are untested.
  The square tile's symmetry gives many degenerate pairs of modes, and `model_from_support` cuts the retained set at a
  count wherever that count falls, so the 20- and 40-mode products each keep one vector of a pair, the one the
  eigensolver returns: across the two library versions the 40-mode error moves from 3.461 to 3.444 mm (C27).
- **The supports' lumped inertia.** Booms and hub members carry their mass at their two ends, which preserves the mass
  and its centre and overstates the second moment: the nodal inertia departs from the distributed-frame reference by
  24.83%, 24.19% and 23.97% (relative Frobenius norm) on the 8-, 12- and 16-division meshes, and refining the mesh
  leaves it there. The step 2 report compares the rigid response to unit torques under both mass distributions.
  The propagated flight still uses the endpoint mass approximation.
- **The supports' tubes.** As ported, `scalloped_support` sizes chords and posts for strength and for bending as
  columns, and lists the crumpling of their thin walls as unresolved. By the lower bound that NASA SP-8007 draws from
  tests, the benchmark's tubes, 2 m in radius with walls of 0.1 and 0.4 mm, hold between 2% and 58% of the load that
  sized them if the walls are as stiff round the tube as along it, and between 1.5% and 37% with the proportions
  measured on a telescope's truss tubes. Since 22 December 2026 `tube_wall_modulus_Pa` sizes the walls against that
  bound. The design command uses it, and the benchmark, which reproduces Terluna's support, runs without it. The tests
  behind the bound reach walls of 1/1500 of the radius. The posts of three of the Open Moon's four tiles have thinner
  walls, down to 1/3200, and take the bound beyond them.
- **The structural model's physics.** Normal displacement alone, linear about a prescribed uniform prestress: in-plane
  strain, wrinkling, changing prestress, thermal distortion, damping, joint slip and the members' own modes lie
  outside it, and the hub's twist restraint is an uncalibrated effective stiffness. The polygonal boundary overstates
  the membrane's area by 0.243%, 0.108% and 0.061% on the three meshes, and its coverage with it. On the complete bases
  the largest sampled slope still grows 25.4% from the 12- to the 16-division mesh, so the surface normals that the
  optics read are still resolving where the displacement meets its criterion.
- **The optics.** One centroid sample per face, grey coefficients the same on both faces and at every angle, straight
  transmission, and no diffuse reflection, thermal recoil or secondary rays; hardware outside the membrane casts no
  shadow. Broadband coefficients say nothing of the ultraviolet the film stops.
- **The trim and the wheels.** The trim responds instantly, with no bandwidth, switching power or thermal transient,
  and on the benchmark's trim case it leaves residuals of up to 3.213 N and 23.33 kN·m, short of its requests. The
  wheels attach to the mean reference frame, with no deformation of their mounts.
- **The environment written in.** `lunar_environment` takes parallel solar rays at the Moon's centre, the Earth and
  the Sun as point masses and the Earth and the Moon as opaque spheres; `model.py` projects on the ecliptic with
  Earth's obliquity and imports the Moon's constants. The benchmark itself uses lunar point gravity and a fixed Sun.
  The [general environment](../lab/worldlab/array_environment.py) now supplies these
  quantities to the fleet from the case file.
- **The ephemeris** needs jplephem, in the lab's environment since 2026-11-29 (2.24), and its kernel, which
  `fetch_inputs.py` restores by hash.
- **The film tools' spectral computations** need Terluna's `protection/model.py` and the escape model, outside this
  port; `stack_short_wave.json` records a producer hash of `short_wave.py`, `48006f1c…`, that matches no committed
  version of the file (defect log, section d).
- **Reproducibility across library versions.** The benchmark's step sequences turn on the last bits of their inputs:
  a one-bit change in the initial modal coordinates moved seven cases' counts of right-hand sides by 12 to 48. A
  comparison of the core across machines or library versions therefore takes physical tolerances, as the benchmark's
  rules 3 and 4 do, and bit-for-bit agreement holds within one library build.

- **The design command's estimates.** Two tiles stand for each ring of the wide flights that set the gaps and the
  rows, on the paths they are planned to keep and without the Moon's shadow. Three stand for each ring of a sample of
  about 90 rings, which steers itself with the pairs that the wide flights left the least room. Steering and the
  shadow take up to about 15 m of a gap that both fly, and every gap has 20 m for that. Without `--all-rings` some 540
  of the Open Moon's 1,388 rings fly, and the gaps between the others are read from those that fly beside them. The
  pull and the shadows of neighbours enter only through a mean count of films ahead, which takes films of one kind
  ahead of each other and light at normal incidence. The steady torque about a ring's pole adds gravity's part to the
  part from overlapped edges, whose signs may differ. A steering tile knows its place and speed exactly, and acts on
  them at once. Its two flaws, a wrong weight and an uneven push, are assumed.
- **Yearly trends.** Each start date gives one year, whose trend the fit separates from the wobble of the Moon's orbit
  plane and from the Sun's uneven motion. A ring and its mirror on the stack's other side turn at rates up to 0.015° a day
  apart in one year's fit, and their mean is used. Six years, spread over the 18.6 years of the wobble, stand for the
  whole of it. A single flight of many years with tiles that steer themselves has yet to be made.

## Room for improvement, in order of value

1. Cut the retained modes at the edge of a cluster of squared frequencies, or refuse a count inside one (C27), so
   that a truncated product is the same on every machine.
2. Step 2 reports the inertia sensitivity. Distributing support mass along the members in the flexible equations
   would extend that check to the propagated motion.
3. Fly neighbouring rings together, with every tile of a patch in the light and shadow of the others and with places that
   are measured, to find the error each tile keeps then. The [design command](../lab/design/array_tiles.md) steers single
   tiles under a mean count of the films ahead.
4. Test retained counts between 81 and 169 and finer meshes for the slopes, and budget the complete bases by their
   measured cost: 2.1 s and 7.9 s of integration for 60 s of flight on the 12- and 16-division complete bases.
5. Done on 2026-11-29: jplephem 2.24 joined the lab's environment, and the ephemeris tests run in the suite.
6. Port the stored stack's layers of Terluna's `protection/model.py` with the films' spectral tools, so that the film
   products can be regenerated and `stack_short_wave.json`'s producer settled. The recursion itself now stands in
   [film_bands.py](../lab/tools/film_bands.py), which reproduces twelve films of `annulus_film.json` within 4 × 10⁻⁵
   above 210 nm.
7. Take angle-dependent coefficients (glow's oblique tables) and diffuse reflection into the optics.
