# The curved-air table as a product of the lab

A design note of 10 December 2026, with the Open Moon carried end to end. It states how a study gets the table
that patch 07 of the lab's ExoPlaSim series reads as `twilight.dat`, what the lab's description of a world supplies
to it, and what a world other than the Open Moon would need. The code is `lab/worldlab/curved_air.py` over the
reference tools in `python/` (`notes/reference_radiation.md`, sections 2 and 3). Evidence tags follow the lab's
records: [code] the code as committed, [calc] a number computed here, [read] a named source, [prop] a proposal.

## The table and its product

A world whose air is tall against its radius takes in sunlight beyond each column's horizon and loses infrared past
its limb, and a flat column computes neither. The ledger sets both on one clear global-mean column: the sunlight the
curved air adds to the ground and to each layer by solar elevation, the infrared each layer and the ground lose to
space with the temperatures they are stated at, and the slant factors of the low Sun's path. Patch 07 adds the first
to PlaSim's shortwave, scales the second with (T/T_design)⁴ in its longwave, and reads the third from the namelist
[code].

The lab keeps a ledger as a product of its store, `products/curved-air/<key>/`, read-only [code]:

| File | What it holds |
|---|---|
| `ledger.json` | The tool's product (`python/climate/gcm/twilight.py`, `ledger`): the terms on PlaSim's ten levels and by shell, the planet it was computed for, the checks of its channels and its inputs' hashes |
| `upper_air/profiles/<case>.csv`, `upper_air/cases/<case>.json` | Each upper-air case the lab solved for it, as the middle atmosphere's runner writes a case |
| `record.json` | The product's header, written last: the key, the producer's modules and the inputs with their hashes, the read set, each file's sha256, the gas tables the cases were solved on, and the seconds of each step |

The key hashes the code along the chain, the tools' records of their outside files, the tree's cases the plan
reads, the values read from the world and the scenario, and the environment's class. It holds no file of the
store, so a machine that holds the code alone computes it and finds the product by it.

## How a study gets its table at case set-up

1. The study states the ground temperature its ledger is computed at, the scenario's reference temperature where
   it states none. The Open Moon's runs read a ledger at 301.0 K.
2. `python -m worldlab.curved_air show <scenario> --ts <T>` gives the plan, the key and whether the store holds the
   product.
3. Where it is missing, `python -m worldlab.curved_air build <scenario> --ts <T> --processes <n>` computes it,
   with `NUMBA_NUM_THREADS=<n>` for the sky's solver and `OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS` and
   `MKL_NUM_THREADS` at 1, as the lab's jobs set them. A build stopped midway resumes from the cases, the optics
   and the sky batches it holds.
4. The caller of the case writer forms the run's calibrations with
   `curved_air.ledger(store, world, scenario, run, ts_k=<T>, slant_ts_k=<T or None>)`. It lays the product on the
   run's own level set, in under a second, and returns the writer's `Ledger`: the terms in the `full` mode, the
   half levels the writer checks them against, and the two slant factors, whose column the caller must state (the
   next section).

The steps of a build, with what each cost for the Open Moon's column at 301.0 K: in the lab's build of 10
December 2026 on six threads of the compute machine at nice 10 [code; `lab/validation/curved_air_table.json`,
`costs`], and in Terluna's logs of 19 October 2026 on four threads of the laptop [read]:

| Step | Tool | The lab's build | Terluna's record |
|---|---|---|---|
| An upper-air case at a stored ground temperature | `atmosphere/middle_atmosphere` (`equilibrium.Solver`) on the lab's gas tables | 92 s, one case | 681 s, a case |
| The column's line optics: near infrared, longwave, visible at 0.025 cm⁻¹ | `twilight.near_infrared_optics`, `longwave_optics`, `illumination/sky/solved_optics.py` | 52 s | 34 s, 32 s and about 42 s |
| The multiple scattering of 267 channels in 12 batches | `illumination/sky/solved_transport.py` under numba | 854 s | 2,346 s |
| The ledger: the beam channels, the two-stream columns, the infrared's tracing | `twilight.ledger` | 120 s | 345 s |
| The laying on a level set | `twilight.levels_ledger`, `table_terms` | Under a second | Under a second |

The build took 18.6 minutes in all. The caches of a column, 1.04 GB, lie in `caches/curved-air/` of the
store, each by its own key, and the product holds 0.85 MB.

A machine that builds holds, beside the code: the lab's environment with numba (`lab/requirements.txt`); the line
model's inputs, 62 files of 329 MB, and the middle atmosphere's, 25 files of 1.2 MB, each restored into the code
folder and checked by its `fetch_inputs`; and the gas tables' whole grid in the store. The line model keeps its
own caches of line lists in the code folder, 0.8 GB more after this build, outside the store and the key.

## The slant factors and the shortwave calibration

The two slant factors stretch the absorber paths of PlaSim's own shortwave at the low Sun, one along the water's
path and one for well-mixed gases, and a run's shortwave calibration, its Rayleigh and water multipliers, is fitted
with them in place. Terluna refitted the Open Moon's calibration with the factors of its first ledger, on the
column at 294.9 K, and kept those factors when its table moved to the column at 301.0 K (its runner at 33652197,
`SLANT_PRODUCT`) [read]. The lab's writer therefore takes the factors of the column its caller names
(`curved_air.ledger(..., slant_ts_k=<T>)`, `curved_air.slant_factors`), or the product's own where the caller
states None; the argument has no default, so that every caller chooses. The factors take the column alone, with no line optics: the column at 294.9 K that the lab's description
gives returns the first ledger's six coefficients to their six figures [calc; `lab/tests/test_curved_air.py`].
A caller forming the Open Moon's cases names 294.9 K for as long as their shortwave calibration is the one fitted
with those factors; no study file states it yet, and the lab's Open Moon cases so far were prepared by scripts
outside the repository. A refit of that calibration with the factors of the 301.0 K column would let the table and the factors
stand on one column; it is a separate piece of work with its own runs [prop].

## What the lab's description supplies

| Quantity | Where the lab states it | Where it enters |
|---|---|---|
| Radius and GM | `world.toml`, `[body]` | The column's heights and gravity with height, the shells, the sky solver's sphere, the gravity of PlaSim's comparison column, and the planet the product states, with which a reader weights the shells on a level set |
| Surface pressure and CO2 | The scenario's `[air]` | The column and each upper-air case |
| Oxygen and argon | The scenario's `[air]` | Checked against the tools' recipe, Earth's oxygen pressure and argon share; a scenario that stands off by more than 10⁻⁴ in a mole fraction is refused |
| The solar day | `world.toml`, `[rotation]` | The upper-air case's day, for its day–night amplitudes |
| The filter | The scenario's `[sunlight]` | The upper-air case's shield; the plan refuses any but the titania stack |
| The star | `world.toml`, `[star]` | The plan refuses any but the Sun |
| The level set | The run's settings (`derive.levels`) | The laying of the product on the run's layers |
| The mixing of the upper air | From the gravity: (g_Earth/g)², to two figures | The upper-air cases; 36 for the Moon |
| The ground temperature | The study | The column, and the stored temperatures that bracket it |

For the Open Moon the plan formed from `lab/worlds/moon` equals, field for field, the column that the tools'
`design_column(301.0)` builds, and each of its cases equals the runner's own definition, the one from which
Terluna's stored cases were solved [calc; `lab/tests/test_curved_air.py`]. A scenario of another CO2 takes column
and case names that state it, so that no cache or stored case of the 400 ppm air serves it.

## What stays written into the tools

These hold the Open Moon's values, and a study of another world meets them [code]:

- the sunlight of the optics: the Sun's spectrum (TSIS-1) through the titania stack at a share of 0.95, which the
  sky's fine optics choose by the column's name (`solved_optics.fine_optics`);
- the ground of the sky's solve, albedo 0.1, and the upper air's ground, albedo 0.13;
- the upper air's boundary: N2O at 330 ppb, H2 at 0.53 ppm, a metre of precipitation a year;
- the troposphere's humidity, Manabe and Wetherald's profile from the ground;
- the stored temperatures, 288 K and every 10 K from it, between 268 and 308 K;
- the multipliers and band split of PlaSim's comparison column, those of Terluna's design run (2.215, 1.356,
  0.502). The terms a model reads are formed without that column.

## Another world

What a study of another world would need, in the order the plan refuses it:

1. **Its sunlight as an input of the tools** [prop]. The star's spectrum on the line model's grid and the
   scenario's filter, passed to the three places that now take the stack's sunlight (`fine_optics`,
   `near_infrared_optics`, the upper-air solver's `Sunlight`). The lab's `sunlight.py` already holds a star's
   spectrum for the GCM. A change of code with its tests; no machine time.
2. **Its upper-air cases.** One at each stored temperature that brackets the ledger's, two for most temperatures,
   each a solve of the middle atmosphere's column: 92 s on six processes for the Moon's at 308 K. The
   solver holds oxygen, hydrogen and nitrogen photochemistry in N2–O2 air with water and CO2, the Gaean class; an
   air of another majority gas lies beyond it. Its correlated-k tables span 0.1 Pa to 3.2 × 10⁵ Pa, 100 to 375 K
   and water up to half the air, and a layer beyond them stops the solve.
3. **Its gases' line data.** The line model reads HITRAN's lines of water, CO2 and O2 with the collision-induced
   pairs and the MT_CKD continuum, which its restored inputs hold. A gas beyond those needs its line list, its
   partition sums and its pairs, each a dataset with its licence review, and the registry's air class holds a run
   of such an air back before the ledger does.
4. **Its ground.** An albedo other than 0.1 for the sky's solve is a setting of the solve; the ledger's ground term
   is stated over that albedo (`notes/reference_radiation.md`, section 2.5).
5. **The build's machine time.** The steps of the table above for each ledger: about 19 minutes on six threads
   of the compute machine, with 1.0 GB of caches. A second ledger of the same column at another level set costs
   nothing more, since the laying reads the product.
6. **Whether it needs a ledger at all.** The terms scale with the air's height against the radius. The reach
   report's Chapman horizon (`lab/design/world_spec.md`, the derived quantities) sizes that before a build is
   asked.

## The Open Moon's table beside Terluna's

The lab built the Open Moon's product at 301.0 K on 10 December 2026 and set its table, on the fifteen levels in
the full mode, beside the table of Terluna's ledger on the same column, by rules committed beforehand
(`lab/validation/curved_air_table_rules.json`, `curved_air_table.json`) [calc]. The verdict is "within": every
number of the table equals Terluna's at the six figures the products keep, where the rules allow 0.02 W/m² in each
term and in each sum. The lab's upper-air case at 308 K equals Terluna's stored case in its temperatures at the
six figures of the profile table; its unrounded summary stands 2.1 × 10⁻⁸ K off at the top and 3.6 × 10⁻¹⁰ W/m²
off in the outgoing infrared, and 8 of its 27 columns differ in some rows, seven trace species of at most 10⁻²⁰ of
the air in their sixth figure and the ultraviolet's heating, which changes sign in one layer, by at most 2e-08 K a day. The two ledgers differ in
4 of the 49,240 numbers both state beside the solver's seconds, each in a shell's last figure. The `twilight.dat` that the writer forms, 2,872
numbers, is byte for byte the one the runs of 10 December read (sha256 a74f3d64…6646): an equality that the rules
asked of nothing and that their prediction denied. The comparison sets two calculations of one method beside each
other and validates neither against the Moon.

## Limits

The product is a runnable calculation on one clear column, without refraction and without empirical check. Its
escape is stated at one state and scaled with the fourth power of each layer's temperature; the form by layer is
open as defect C31 (`notes/defect_log.md`). The terms are clear-sky, and a model with cloud applies the clear
share (patch 15). `lab/worldlab/curved_air.py`'s `solve_case` and `build` are exercised by the build of the Open
Moon's product alone; the tests cover the plan, the key, the finding and the laying on a stand-in product.
