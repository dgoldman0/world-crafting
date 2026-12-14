# CM1 on a breathable Moon: correctness, limits and room for improvement

Notes on the CM1 r22.0 patches in [../models/cm1/](../models/cm1/) other than the electrification
(see [electrification.md](electrification.md)). References to Terluna are at commit 186b294 unless another commit
is named; to CM1, at the pinned r22.0 source. Evidence states: **reproduction**, **identity**, **calibration** and
**sensitivity**, as in [exoplasim.md](exoplasim.md); none is a physical validation of a lunar climate.

## The series as a whole

Applied with GNU patch to pristine CM1 r22.0, the series reproduce every Fortran source of the
deployed builds behind Terluna's current results: the corrected and twilight 45° rings, the sideways
ring, the highland and Jura boxes, the Earth-fall box and the main electrified run
(`models/check_patches.sh`; [../models/cm1/builds.json](../models/cm1/builds.json)). Three facts about the
deployed builds matter for reading results:

- `moon_omp` was compiled on 2026-09-28 at CM1's own -O2 and never rebuilt after the 2026-09-30
  decision to compile OpenMP builds at -O3 -march=native. `ring_45n_corrected` and
  `ring_45n_corrected_sideways` ran on it; `ring_45n_corrected_twilight` ran on `moon_omp_twilight` at
  -O3. The twilight pair therefore differs in its compile flags as well as its twilight hook; Terluna's
  own test found -O3 runs departing from -O2 runs by 0.28–0.32 °C rms at 2 m within a day, with domain
  means within 0.04 °C, so the pair's reported 0.013–0.021 K effect of the twilight lies below what the
  pair can resolve. The sideways pair shares one build.
- `earth_g_omp_elec` predates the 2026-10-06 ventilation scaling; at Earth's gravity that scaling is the
  identity, so the Earth benchmarks stand.
- The MPI builds `moon` and `earth_g` (2026-09-26) predate core patches 10–17; no recorded case ran them.

Terluna's runs on more than one thread are realizations: on the cases' paths, runs on several threads part (a
restarted box parted from itself 50–85 steps in on four threads), while one-thread runs repeat bit for
bit (Terluna `climate/crm/README.md` 80–110). The lab located the cause on 30 November 2026 in CM1 r22.0's own
code: the longwave driver's threaded loop shares, among its threads, the three module variables that space a
column's layers above the model's top, and a column takes another's spacing whenever two threads meet there (defect
log A6). Patch 13 of the lab's series gives each thread its own copies, there and in two further loops, and with it
the lab's sea box wrote the same bytes on 4, 8 and 16 threads; Terluna's builds keep the fault.

## Gravity (core patches 01–03; the lab's patch 06)

**The Earth value.** CM1 r22.0 sets g = 9.81 in `constants.F` (the dynamics), separately in
`module_ra_etc.F`'s `module_model_constants` (whence RRTMG's `rrtmg_lw_ini`/`rrtmg_sw_ini` take their
`grav` for absorber mass per layer and for heating rates, and MYNN its gravity), in `getcape.F`, and as
`G` in `morrison.F`. Changing only `constants.F` would leave RRTMG putting a sixth of the lunar air over
each pascal into its gas columns.

**Correctness.** Checked in the pinned source on 2026-10-17: RRTMG's internal `grav` is set from the
patched constant (`module_ra_rrtmg_lw.F` 8092, `_sw.F` 4763, via `use module_model_constants, only : cp,
grv => g`). Calibration: on each model's own clear column at the equatorial crossing, RRTMG's shares of
sunlight reflected, absorbed in the air and reaching the ground lie within 2.5 points of the in-house
line-by-line model, and within 8 W/m² each over the lunar day. On 990 cloud-free columns of the 45° N ring,
CM1's longwave comes within 0.013 K a day of the correlated-k model in every layer (0.2–1.3 W/m²), and within
0.008 K a day of the same RRTMG run offline (Terluna `domain/atmosphere` fe49ad9).

**One build for every world.** Since 11 November 2026 patch 06 of the lab's series reads the gravity from the
namelist as `world_g`, and RRTMG's CO2 and O2 beside it as `world_co2` and `world_o2`, each with the build's
macro as its default, so that a build without the macros serves every world and a build with them runs as before
where its namelist is silent. `set_constants` gives CM1's `g` the entry, from which the dynamics, Morrison's
scheme and the schemes that take `g` by argument read it as they did; RRTMG's two initialisations take `g` as an
argument, where they read the constant of `module_model_constants`, and the CAPE diagnostic takes it as an
argument, where it held a constant of its own. Identity and reproduction: compiled on their own, the constants,
the diagnostic, one column of RRTMG and one of Morrison's scheme, handed the Moon's gravity and air, return the
bits of the same code with them compiled in, under CM1's flags and under `-O3 -march=native`. In single scratch
runs of that day, three hours of Terluna's 45° N ring from a rainy restart agreed byte for byte, output and
restart files alike, between a build with the Moon compiled in and one build told the Moon by its namelist,
under both flag sets, and CM1's released supercell kept its output at the defaults. The lab's adapter compiles
the world in until the one-day segments and the timing of plan stage 3 pass, the electrified series' NSSL still
reads the build's gravity, and the MYNN and MYJ schemes hold it as they compile (`models/cm1/README.md`, "The
world from the namelist").

**Reading CM1's radiative output.** Under `eqtset = 2`, the equation set of the lunar cases,
`radiation_driver.F` stores RRTMG's heating as `lwten = hr*cp/cvm`, and `swten` alike, with cp/cvm 1.38–1.39 in
this air; the tendency CM1 applies converts it back, so the air takes RRTMG's own heating. To compare a stored
tendency with another radiation code, a reader multiplies it by cvm/cp, and in a heat budget beside CM1's other θ
tendencies by cv/cp. CM1 also hands RRTMG the ground's temperature for the air at the ground, which an offline
column has to match (`python/climate/crm/cm1_output.py`, brought with its tests from Terluna's file of that path at `bdda5a07`,
holds these conventions and both conversions; Terluna `domain/atmosphere` fe49ad9).
Terluna's earlier analyses read the stored tendencies as rates at constant pressure, overstating the radiation by
38–40%, and extrapolated the air at the ground from the two lowest layers; the extra cooling of 4.5, 8.5 and
10.2 W/m² in the three lowest GCM layers that the paper's first released draft reports (claim V08) came from those
readings.

**Earth's gravity left in CM1 outside the lunar cases' paths.** The pinned source still sets Earth's
gravity in schemes the lunar cases do not select: the MYNN surface layer (`module_sf_mynn.F` 1294, 1320,
1348, 1375, 1582), the GFS EDMF boundary layer and GFDL surface layer (`module_gfs_physcons.F` 13,
`module_sf_gfdl.F` 918, in cgs), the exchange coefficients for hurricane runs (`module_sf_exchcoef.F` 38–208),
the P3 (`module_mp_p3.F` 206), WSM6 (`mp_wsm6.F` 106), Jensen–Ishmael (`module_mp_jensen_ishmael.F` 37) and
LFO (`lfoice.F` 122) microphysics, and the Goddard radiation (`radtrns3d.F` 1725). A scan of the patched source
for gravity's numbers on 11 November 2026, which the suite repeats (`python/climate/tests/test_cm1_world.py`),
found two more: the NASA-GSFC version of the LFO microphysics (`ptype` 2; `goddard.F` 1170, 981 cm/s² in its
hail's drag) and CM1's own copy of the NSSL scheme (`ptype` 26 to 28; `module_mp_nssl_2mom.F` 935 and 6857,
`gr = 9.8`), whose place the electrified build's WRF-ELEC module takes with the build's gravity. Since 10 December
2026 patch 15 of the lab's series wires stock NSSL's `gr`, fall speeds and ventilation to `world_g` behind opt-in
`nssl_gscale = 1` while keeping `gr = 9.8 m/s²` at default `nssl_gscale = 0`. Since the same day the lab's writer of
boxes in radiative-convective equilibrium hands CM1 stock NSSL with that switch set by `physics.nssl_gravity`
(`lab/worldlab/cm1_rce.py`), and the registry's entry `cm1-nssl-gravity` requires `"world"` wherever stock NSSL runs
off Earth's gravity, in place of the refusal that `cm1-earth-g-schemes` held for `nssl` until then. Three schemes
hold the build's gravity as a compile-time constant, `g` of `module_model_constants`: the MYNN boundary layer
(`module_bl_mynn_common.F`, `grav`, `gtr` and `g_inv`) and the MYJ boundary layer and surface layer
(`module_bl_myjpbl.F`, `module_sf_myjsfc.F`). They follow a gravity compiled in as `TERLUNA_G` and keep 9.81 in a
build told its gravity by the namelist, where the model stops on them unless `world_g` equals the build's value.
The registry refuses each of these schemes off 9.81 m/s² (`cm1-earth-g-schemes`). The scan finds numbers: the
fall-speed fits of the microphysics other than Morrison's and scaled NSSL hold Earth's gravity without one, as
Morrison's did before core patch 04, and no entry of the registry names them yet. CM1's `omega` is Earth's
2π/86,400 s and its `earth_radius` 6,370 km; both enter only the stock beta plane, which the tilted rings
replace and the boxes leave off. A case that switches to any of these options brings Earth's gravity
back, and a port to another world should either patch them or refuse them.

**The CAPE diagnostic's mixed layer.** CM1's output CAPE, CIN, LCL and LFC are those of a mixed-layer parcel
(`domaindiag.F` and `writeout.F` call `getcape` with source 3), which `getcape.F` averages over the sounding's
lowest 500 m (`ml_depth`) at every gravity. At lunar gravity those 500 m span a sixth of the pressure they span at
Earth's, about a hundredth of the Open Moon's scale height, and on a sounding whose second level stands above
500 m the diagnostic takes the lowest level alone (`python/climate/tests/test_cm1_world.py`). The surface parcel's and the most unstable parcel's energies are
the sounding's at any gravity, with their heights as 1/g. The depth is an Earth length that no patch scales; a
reader of CM1's CAPE fields on another world takes it as the parcel of the lowest 500 m (defect log B40).

## Fall speeds and microphysics (core patch 04; the lab's patches 03, 04, 05, 14 and 15)

**The repair.** In Morrison's scheme a particle regime V = A·D^B has a Reynolds number growing as the
Best number X to the power (B + 1)/3; X is proportional to g, so at a fixed size V ∝ g^((B+1)/3): cloud
droplets (Stokes, B = 2) fall 6.0 times slower at lunar gravity, rain (B = 0.8) 2.9 times, graupel
(B = 0.37) 2.3 times. The caps on mean fall speeds scale alike.

**Correctness.** The scaling is exact for particles whose mass grows as D³ and whose area grows as D²
(drops, graupel, hail) within the fitted power-law regime. For snow and ice crystals, whose mass and area
follow other power laws, the gravity exponent is (B + 1)/(β_m + 2 − σ_A) and is larger than the patch's.
Sensitivity: with Earth's fall speeds (the `earth-fall` control) the same box brings 77% more rain to the
ground (60 against 34 mm per lunar day), evaporates 64% of its falling water against 85%, and runs 1.0 °C
warmer and more humid near the ground.

**Limits.** In the core series Morrison's size limits stay Earth's: the slope bounds cap rain's mean diameter at
2.8 mm and graupel's at 2 mm, and raindrop self-collection turns to breakup above a 300 µm mean diameter (CM1's
default `brkup_db`). The largest stable raindrop scales as (σ/(Δρ g))^½, about 2.5 times larger at lunar gravity,
and slower drops collide more gently, so Earth's caps and breakup keep lunar drops small, and small drops evaporate
faster. Autoconversion and accretion rates carry no gravity and stay Earth's fits. By the scaling above, cloud
droplets overtake one another 6 times slower at lunar gravity and rain sweeps up cloud 2.9 times slower, while air
spends six times as long in a lunar cloud, so at Earth's rates the scheme forms rain several times too readily in
each passage; the effect is unmeasured (defect log B38). The lab's patch 05 puts a factor on each rate ("The warm
rain's factors", below).

**The limits at the world's gravity.** Terluna's later patch reads the limits' scaling from `&param3`
(`brkup_gscale`, `brkup_rhor`, `brkup_rhoexp`): the breakup lengths and the cap on the mean diameter grow as
(9.81/g)^½, the cap on the mean fall speed shrinks as (g/9.81)^¼, and a density-ratio refinement follows from the
drops' Weber number (after Straub et al. 2010), giving breakup from 0.84 mm, a 6.88 mm cap and a 5.80 m/s fall-speed
cap on the Open Moon (Terluna `domain/atmosphere` dd89cef, 8b55847). Over the small box's second lunar day the lunar
limits nearly doubled the rain at the ground, from 33 to 63 mm a lunar day while the box condensed 43% less water, cut
the share of falling water evaporated from 86% to 48% and the cloud cover from 47% to 36%, and warmed the air at 2 m
by 1.47 K (90% range 1.24–1.71 K, against a spread of 0.13 K between realizations; 21529d2). A second patch gives
Morrison's rain the single-drop solver's fall law as a table and self-collection its lunar rate, 1.98 times slower
than Earth's (Terluna `domain/climate` 5a44e5e).

Since 11 November 2026 the lab's series includes both, as patches 03 and 04 of `series-lab`, each off by default
([../models/cm1/README.md](../models/cm1/README.md), "Rain's limits, fall law and self-collection"), and
`python/atmosphere/rain/` computes the density exponent, the table and the rate for any world from its air at 2 m,
where Terluna's products give the Moon's. The evidence so far, by its state:

| Evidence state | What was found | How it is held |
|---|---|---|
| Reproduction of Terluna's calculation | The lab's modules return Terluna's numbers for the Open Moon | In the suite |
| Agreement with Terluna's code | On 21 test columns the lab's patched scheme returned the fields of Terluna's `morrison.F` to the bit under CM1's flags | A single scratch run, 11 November 2026 |
| Identity at the defaults, of the scheme's routine | One column of the scheme, compiled from the series, keeps its bits under CM1's flags and under `-O3 -march=native` | In the suite |
| Identity at the defaults, of a compiled case | CM1's released supercell case, on scratch builds of the whole model, kept its output byte for byte over 125 steps under both flag sets | A single scratch run, 11 November 2026 |
| The Fortran against the Python | The limits CM1 sets and the three moments it reads from the table are the Python's | In the suite |
| Effect, in one column | Rain settles at the breakup balance of the limits in force, 1.68 mm on the Open Moon against CM1's 0.60 mm, and falls and evaporates by the table | In the suite |
| Identity of a lunar case on the lab's builds; effect in a lab run | None yet | Waits for stage 3 |

Two findings came with the port. The first concerns the default path's last bits. On 21 October Terluna recorded
that its build with the second patch at its default parted from its rain-limits build in the last digits at
`-O3 -march=native` and matched it bit for bit when both were built with `-ffp-contract=off -nostdinc`, and it
attributed the parting to vectorisation and glibc's vector exp and log (`climate/crm/README.md` at `39c5ee04`, "The
build and the smoke test"). That strict build removes fused multiply-adds and vector maths together, and the lab's
scratch runs of 11 November removed them one at a time. With Terluna's branch at each of the four statements where
rain's collection of snow and graupel computes rain's mean fall speeds, the default path lost its last bits in 13 of
21 test columns under each of four flag sets with which gfortran fused products, three of which call no vector
maths, and kept them in all 21 under each of four sets with which it fused none, two of which call it. In CM1's
released case the same form changed 39 of the 2.4 million values of the fields after 125 steps under
`-O3 -march=native` and 53 in a build without vector maths, and none with `-ffp-contract=off`. In the lab's runs the
cause is therefore the fusing of products, and for Terluna's box the same cause is inferred, the lab having run
neither that box nor a build of Terluna's series. The lab's patch 04 sets rain's two mean fall speeds where its
slope is set, which leaves the collection free of branches, and it kept the bits on the columns under all eight flag
sets and in the compiled case under CM1's flags and under `-O3 -march=native` (`models/cm1/README.md`, "The default
path's last bits"). The column test repeats the check on each later patch to the scheme under those two flag sets.

The second finding concerns Earth. At 9.81 m/s² in Earth's air the scaled limits are CM1's own, and
`fall_law.settings` returns a self-collection rate of 5.7808 m³/kg/s, 0.01% above CM1's 5.78, since the Earth it
measures a world against is at the standard 9.80665 m/s². The table there is the solver's, of which Morrison's Earth
fit gives 0.87 to 1.12 in the mass-weighted speed under its cap, 0.93 to 1.23 in the number-weighted speed and 0.95
to 1.31 in the ventilation integral over mean diameters of 0.2 to 3 mm. An Earth control that reads the table
therefore changes its rain, and at the defaults it keeps Morrison's law and CM1's rate.

**The warm rain's factors.** Since 11 November 2026 the lab's series also reads two factors from `&param3` (patch 05,
the lab's own, with no Terluna source): `rain_autoconv_fac` on Khairoutdinov and Kogan's autoconversion and
`rain_accr_fac` on their accretion of cloud by rain, each 1 by default. Each multiplies CM1's rate once CM1 has
computed it, above freezing and below, so that the number tendencies follow by CM1's own statements
([../models/cm1/README.md](../models/cm1/README.md), "Factors on autoconversion and accretion"). By the fall-speed
scaling above, droplets overtake one another at a speed that goes as g and rain sweeps up cloud at one that goes as
g^0.6, and `python/atmosphere/rain/warm_rain.py` gives 0.166 and 0.340 for the Moon and 1 at CM1's 9.81 m/s². The
evidence so far, by its state:

| Evidence state | What was found | How it is held |
|---|---|---|
| Identity at the defaults, of the scheme's routine | One column of the scheme keeps its bits after the patch, under CM1's flags and under `-O3 -march=native` | In the suite |
| Effect, in one column | In columns built to isolate each process, the new rain and its drops scale by the autoconversion's factor, and the rain's gain and the cloud's loss by the accretion's, against hand arithmetic, at 290 K and at 270 K | In the suite |
| Identity at the defaults, of a compiled case | CM1's released supercell case kept its nine output files byte for byte over 125 steps between whole-model builds before the patch and after it, under CM1's flags | A single scratch run, 11 November 2026 |
| The entries in a compiled case | The model read the two factors from its namelist, and with 0.166 and 0.340 the storm's largest rain mixing ratio after 1,500 s was 0.009 g/kg against 3.7 g/kg, in an Earth case where those factors have no place | A single scratch run, 11 November 2026 |
| Effect in a run at the world's gravity | None yet | Waits for a sea box of two lunar days (`PLAN.md`, block 4, step 2) |

The scaling is a first-order law. It omits the collision efficiency's own dependence on the closing speed and the
collisions that turbulence drives, which are independent of gravity, and the two fits were made on drop spectra of
Earth's clouds; the boxes' 100 droplets per cm³, to whose −1.79 power the autoconversion goes, have no lunar basis
either. The factors multiply the formulas that the scheme's `IRAIN = 0` selects, the only ones CM1's copy takes, and
NSSL's rain keeps its own rates.

**Ice microphysics and nonspherical fall speeds.** Since 10 December 2026 patch 14 of the lab's series adds five
opt-in controls on Morrison's ice and snow to `&param3`, each preserving CM1's and core patch 04's exact path at its
default ([../models/cm1/README.md](../models/cm1/README.md), "Ice microphysics controls and nonspherical gravity fall
speeds"; `lab/design/cold_cloud_step1.md`, sections 2 and 4). `ice_nmax_cm3` (default `0.3 cm⁻³`) replaces the hard
`0.3E6/RHO(K)` anvil ceiling at the end of `M2005MICRO_GRAUPEL` while leaving Cooper's `500 L⁻¹` (`0.5 cm⁻³`) primary
nucleation cap untouched, so raising `ice_nmax_cm3` above `0.5 cm⁻³` opens headroom for homogeneous droplet freezing
(`T <= 233.15 K`), immersion freezing and ice multiplication while leaving primary deposition nucleation intact.
`ice_dcs_um` (default `125.0 µm`) sets `DCS` ahead of `CONS21`, `CONS22` and `LAMMINI = 1/(2*DCS + 100 µm)`, shifting
Harrington's continuous autoconversion `PRCI`, the `D < DCS` vapour-deposition partition, the `2*DCS` instant dump
threshold and the `1/LAMMINI` mean-diameter cap. `ice_instant_snow_dump` (default `1`) toggles the instant 100%
transfer of cloud ice into snow at `1/LAMI >= 2*DCS`; with `0`, `LAMMINI` and continuous `PRCI` stay active, and under
`radopt = 2` Morrison's `EFFI <= 140 µm` clamp bounds cloud-ice optical radii inside RRTMG's Fu tables (saturating
above `1/LAMI = 93.3 µm` while staying clear of RRTMG's quadratic `(130 / re_snow)²` snow mass clamping). Finally,
positive `ice_fall_gexp` and `snow_fall_gexp` (each `0.0` by default) replace core patch 04's spherical `(B + 1)/3`
scaling on `AI`, `VCAPI`, `AS` and `VCAPS` with `(g/9.81)^p`, correcting the spherical bias that places Morrison snow
(`p = 0.470`) below the `0.50` turbulent aerodynamic floor and understates lunar slowdowns by `1.29×` to `1.82×` for
planar ice habits (`p = 0.81–1.00`) and `1.42×` to `1.44×` for snow aggregates (`p = 0.665–0.671`). The evidence so
far, by its state:

| Evidence state | What was found | How it is held |
|---|---|---|
| Identity at the defaults, of the scheme's routine | Storm, cold-anvil and 12 random columns keep every field's bits at lunar and Earth gravity under `-O2` and `-O3 -march=native` (gfortran 13.3.0 and 15.2.0) | In the suite (`test_cm1_ice.py`) |
| Effect, in one column | Nonspherical fall speeds and caps match `(g/9.81)^p` to `2 × 10⁻⁵`; `ice_nmax_cm3` bounds frozen droplets while keeping Cooper's `500 L⁻¹` cap; `ice_dcs_um` scales `PRCI` analytically and shifts `LAMMINI` and `2*DCS`; `ice_instant_snow_dump = 0` retains `280 µm` cloud ice; twelve invalid values stop cleanly | In the suite (`test_cm1_ice.py`) |
| Identity at the defaults, of compiled 3-D cases | Earth (`9.81 m/s²`), `10.5 m/s²` and lunar (`1.6242 m/s²`) supercells on scratch builds under gfortran 15.2.0 (`-O3 -march=native`) matched the 13-patch executable byte for byte across all 22 output, statistics and restart files | Scratch runs, 10 December 2026 |
| Effect in compiled 3-D test storms | Non-default ice thresholds shifted Earth supercell cloud ice from `9.85 × 10³` to `1.21 × 10⁴ kg` and snow from `6.98 × 10⁴` to `3.90 × 10⁴ kg`; nonspherical fall exponents moved ice and snow mass at `10.5 m/s²` and echoed exact lunar coefficients; five invalid values stopped compiled `cm1.exe` | Scratch runs, 10 December 2026 |
| Climate effect in Earth and lunar cirrus | In one box in radiative–convective equilibrium (cold-cloud Step 3, read 11 December 2026): the nonspherical exponents raise the lunar cold layers' ice path 1.05 ± 0.05 times and the cloud's net effect at the top by 3.1 ± 0.8 W/m²; the lifted ceiling with the dump off lowers the path to 0.84 ± 0.05 and raises the net effect by 1.2 ± 1.0 W/m² | One realization on 32 × 32 columns (`lab/design/cold_cloud_step3.md`, section 12; `lab/validation/cold_cloud_rce.json`) |

**Stock NSSL gravity scaling, nonspherical fall speeds and ice controls.** Since 10 December 2026 patch 15 of the lab's
series wires CM1's stock non-electrified NSSL microphysics (`ptype = 26`, `27` and `28`; `module_mp_nssl_2mom.F`) to
`world_g` behind opt-in `nssl_gscale` in `&nssl2mom_params`, adds nonspherical gravity exponents `nssl_ice_gexp` and
`nssl_snow_gexp`, and exposes six built-in NSSL ice controls (`icefallopt`, `isnowfall`, `icenucopt`, `ciintmx`,
`icefallfac`, `snowfallfac`) at CM1's exact stock defaults ([../models/cm1/README.md](../models/cm1/README.md), "Stock
NSSL gravity scaling, nonspherical fall speeds and ice controls"; `lab/design/cold_cloud_step1.md`, sections 2.2, 2.3
and 4). At default `nssl_gscale = 0`, NSSL keeps `gr = 9.8 m/s²` and stock Earth fall speeds and ventilation bit for
bit, and `nssl_mp_params.out` stays byte-identical. With `nssl_gscale = 1`, `gr` takes `world_g` (scaling Stokes cloud
droplets as `g`, drag-law graupel and hail `icdx/icdxhl` in `1..5` as `g^0.5`, and drag-law `hwventc` as `g^0.25`),
`setvtz` scales rain (`0.6`), cloud ice (spherical `(B_i + 1)/3` across `icefallopt = 1..3`, or positive
`nssl_ice_gexp`), snow (spherical `(B_s + 1)/3` across `isnowfall = 1..3` and single-moment `ds`, or positive
`nssl_snow_gexp`), and `icdx/icdxhl = 6` graupel and hail by `(g / 9.81)^((bxx + 1)/3)`, and rain `rwvent`/`rwventz`,
cloud-ice `cireyn` and snow/graupel/hail ventilation scale consistently while preserving NSSL's `re_ice <= 125 µm`
optical radius cap. The evidence so far, by its state:

| Evidence state | What was found | How it is held |
|---|---|---|
| Identity at the defaults, of the scheme's routine | Storm, cold-anvil and 4 random columns under `ptype = 26` and `27` keep every field's bits at lunar and Earth gravity under `-O2` and `-O3 -march=native` | In the suite (`test_cm1_nssl_ice.py`) |
| Effect, in one column | Fall speeds match closed-form `(g/9.81)^p` across cloud droplets (`MOON_G/9.8`), rain, ice (`icefallopt = 1..3` and nonspherical `0.627`/`0.775`), snow (`isnowfall = 1..3` and nonspherical `0.670`/`0.676`), graupel (`icdx = 6` and drag-law `1`) and hail (`icdxhl = 6`); rain, ice, snow and graupel ventilation scale consistently; all six exposed ice controls take effect; 26 invalid cases stop cleanly | In the suite (`test_cm1_nssl_ice.py`) |
| Identity at the defaults, of compiled 3-D cases | Earth `ptype = 26` and `27` (omitted and explicitly defaulted), `10.5 m/s²` `ptype = 27` (active hail), lunar `ptype = 26`, and Earth `ptype = 5` supercells under gfortran 15.2.0 (`-O3 -march=native`) matched the 14-patch executable byte for byte across all 24 NSSL files (`nssl_mp_params.out` included) and 23 Morrison files | Scratch runs, 10 December 2026 |
| Effect in compiled 3-D test storms | Exposed ice controls shifted Earth `ptype = 26` cloud ice (`3.0930 → 1.3952 × 10⁴ kg`) and snow (`1.5984 × 10⁴ → 2.1333 × 10³ kg`); `nssl_gscale = 1` with spherical and nonspherical exponents shifted `10.5 m/s²` `ptype = 26`/`27` ice, snow, graupel and hail mass; lunar `ptype = 26`/`27` echoed exact scaled factors and finished cleanly; 11 invalid values stopped compiled `cm1.exe` in `<= 0.01 s` | Scratch runs, 10 December 2026 |
| Climate effect in Earth and lunar cirrus | In one pair of boxes in radiative–convective equilibrium (cold-cloud Step 3, read 11 December 2026): under `nssl_gscale = 1` the lunar cold layers hold 25.1 ± 2.5 times the twin's ice path and the cloud's net effect at the top stands 6.8 ± 3.0 W/m² lower; the lunar run stood short of equilibrium at 420 days with 16.6 W/m² of its heat budget unaccounted for (defect log, C32) | One realization on 32 × 32 columns (`lab/design/cold_cloud_step3.md`, section 12; `lab/validation/cold_cloud_rce.json`) |

## The Sun, the rings and the boxes (core patches 05, 15, 16; the lab's patch 08)

**Correctness.** Reproduction: a six-hour test of ring A gives the Sun's elevation within 8×10⁻⁷ of the
spherical formula and the Coriolis parameter within 3×10⁻¹² s⁻¹ of 2Ω sin(latitude); the rebuilt CM1
reproduced the first model day of `ring_80n_lsw` bit for bit, and again with its vertical wind given as a
table of identical columns.

**Limits.** The rings keep the equinox (the 1.54° tilt's quarter swing of 80° sunlight over the year is left
out). Since 11 November 2026 patch 08 of the lab's series gives the Sun of patch 05 a declination from the
namelist (`sun_decl`, in degrees north and 0 by default): the zenith cosine becomes sin(lat) sin(δ) + cos(lat)
cos(δ) cos(hour angle) at each column's latitude, on a circle of latitude or a tilted great circle, and the
equinox's loop stays as it was. Compiled on its own, the block follows the formula to 2 parts in 10⁶ and puts
the Sun on the horizon at the lab's sunrise hour angle, −acos(−tan φ tan δ); the declination holds through a
run, so a case that spans a season restates it with each segment (`models/cm1/README.md`, "The world from the
namelist"). The rings are two-dimensional, so storms organise into lines, air crosses mountains only over the
top (the terrain ring turned to gales along its whole length), and a ring at a latitude has no north–south flow.
Rain and cloud at a place depend on the slice's direction by a factor of several, while temperature, humidity
and wind at a place agree within about a degree and 0.3 m/s between crossing rings. A tilted ring holds one
upper-air profile along its whole path. A box takes one Sun across 385 km, 12.7° of longitude or about a day of
local time. Patch 16 changes the stock beta plane for every run that uses it.

## Soil (core patch 08; the lab's patch 07)

The slab soil's five layers are 5–80 cm thick in place of 1–16 cm, reaching below the month-long day's
thermal wave (about 0.6 m deep). The change is unconditional in the patched builds. It is a general
repair for any day of more than a few Earth days. Since 11 November 2026 patch 07 of the lab's series reads the top
layer from the namelist (`soil_dz1`, 0.05 m by default), and the four layers below double from it, so that a case
states the depth its world's day reaches: CM1's 1 cm times the square root of the solar day in Earth days, 5.4 cm
on the Open Moon and CM1's own 1 cm on Earth, where patch 08 alone leaves an Earth case with layers five times too
thick. CM1 lays the layers out at each start and keeps them out of its restart files, so a case holds one
`soil_dz1` over its segments. The effect of the layers on a run is unmeasured in the lab.

## Forcing a slice of the GCM (core 09–14, 17; terrain 01–09)

**Repairs and capabilities.** The GCM's mean vertical wind enters CM1's own large-scale advection, by column along
tilted rings and at each column's own height over terrain; a heating and moistening by local time and height
carries the day–night circulation a box lacks and, as one local-time bin, the GCM's sideways transport a ring
lacks; over terrain each column is nudged and forced at its own height above sea level. The rings and boxes that
the paper's first released draft reports held their air to the GCM's from 8 km, fully from 16 km, and a box's
day–night table reached 16 km, so that, as in weak-temperature-gradient experiments, the boundary layer and
convection would develop freely below.

**Correctness.** Reproduction: two three-hour box runs delivered a prescribed heating and moistening at
98% and 99.8% of the expected amounts (the nudging takes back the rest); the terrain build gave surface
pressure 1,087 hPa over ground at 5.6 km against 1,211 hPa at sea level, as the Moon's 52 km scale height
implies; the sideways ring's inputs match its control's byte for byte apart from the forcing file and its
switch, and its first two hours cooled the lowest 2 km 0.021 K and dried it 0.015 g/kg, as the forcing
gives.

**The nudging and the convection.** Lunar convection reaches 55–80 km, so a hold from 8 km covers most of the
convecting column. In Terluna's box over the Near-side Sea (5° S, 45° W), forced that way from Terluna's design
climate with the cold cloud's factors (a branch that settles near 298.5 K), the nudging supplied 89 of the 107 W/m² the box's radiation removed, standing in for the deep convection
that forms the GCM's rain at 18–72 km, and the box rained 0.06 mm/day against the GCM's 2.72. The table's stop at
16 km left out the 35.5 W/m² the GCM's circulation takes from the air above, and its interpolation between the
GCM's layers dried the column by 0.55 mm/day (Terluna `domain/climate` 13e7123). Terluna's boxes now take their
forcing from the GCM's own budget at the site, each GCM layer's tendency laid on CM1's levels with its total kept,
through the whole column; they hold their temperature and vapour to the GCM's only above the top of the GCM's
convection, 72 km at both sites, from its next level up at 93 km, and nudge their mean wind toward the GCM's by local
time
(`climate/crm/gcm_site.py`; 2cc5179, 5a44e5e, 13e7123). How far the 8–16 km hold restrained the rings' convection
is unmeasured.

**The lab's forcing at a site.** `python/climate/crm/gcm_site.py` carries Terluna's forcing of its site boxes into the
lab (Terluna `domain/climate` 39c5ee04, from 5a44e5e, 2cc5179, 13e7123 and 984606a). From a PlaSim run's record and
year files it takes the GCM's column at the site: the circulation's heating and moistening by local time from the
GCM's own budget, the humidity read by the rule of defect A10, the mean vertical wind from the GCM's continuity on its
harmonics, the wind by local time and the top of the convection. It lays the circulation on the box's levels by
pressure and writes `terluna_wls.txt`, `terluna_lsadv.txt`, the nudging windows and the entries of `&param8` and
`&param19`, which core patches 09–14 and 17 and CM1's own nudging read, so this part of the forcing needs no new
patch.

The lab's form departs from Terluna's in four places, each tested. The run's record supplies the gravity, radius, gas
constants, heat capacity and levels the GCM ran with, where Terluna's module took CM1's gas constant and the planet
record's radius: on Terluna's design run the run's GASCON of 288.38 J/kg/K, against CM1's 287.04, raises the GCM's
heights by 0.47% and the held air's start from 94.3 to 94.7 km. The window of each mean follows from the run's output
interval and the world's solar day, 36.32° of hour angle where Terluna's fits took 36°. The humidity's means, read by
the rule, average each interval's two ends, so the fits undo that filter, cos(n w/2) for the n-th daily harmonic;
Terluna's undid them as true means, which left the humidity's third and fourth harmonics at the ground at two thirds
and under half of their size, and the lab's moistening by local time departs from Terluna's by up to 8% of its
largest value. Last, the box's air and moistening reach CM1 as a mixing ratio, the variable CM1 holds, where
Terluna's set-up handed CM1 the GCM's specific humidity: at the ground over the sea that left the box's starting air
0.20 g/kg drier, 14.12 g/kg against 14.32, and its moistening there 1.4% weaker.

With Terluna's constants and treatment stated as values, the extraction gives the forcing that Terluna's three boxes
on its design years record, bit for bit at the GCM's levels (`python/climate/tests/test_gcm_site.py` for the sea box;
a single scratch run of 16 November 2026 for the two land boxes). A case whose Rayleigh layer begins below the GCM's
first level above its convection's top is refused, a proposed rule (registry `cm1-damping-below-convection`) that
Terluna's boxes cleared by 21 to 22 km. No lab run has taken the forcing; a forced box waits for the case writer of
`PLAN.md`'s block 2.

The three corrections of Terluna's later boxes stand in patch 09 of the lab's CM1 series (16 November 2026), each an
entry of `&param3` whose default keeps CM1's nudging, and `case_inputs` writes them for a forced box at Terluna's
values. CM1 relaxes the wind and the held air on one `lsnudge_tau`, whose 3 days held the sea box's mean wind at
44–67% of its target's speed, so `wind_nudge_tau` gives the wind its own time, Terluna's 2 hours (`var10`). A 2-hour
pull to the ground set the box's lowest levels against their own drag, its 50 m wind at 0.92–0.98 of the 0.3 km wind,
so `wind_nudge_zmin` pulls it from the GCM's lowest level up (`var8`), below which the windows only repeat that level's
wind. And since CM1's large-scale advection carries the box's own air in where the mean wind converges, which kept a
box drier than the GCM drying, `inflow_ref_air` draws the GCM's mean air in there (`var7`; Daleu, Woolnough and Plant
2012); in Terluna's day of trial it halved the sea box's drying of its column, 0.30 against 0.67 mm/day (238638f,
3dd0c96, 191d967). The lab's form adds one change of substance. CM1 relaxes the base-state wind, from which the
large-scale pressure gradient follows under Terluna's `lspgrad = 1`, and the geostrophic wind toward the same target
in `solve3.F`, which Terluna's edits leave on 3 days; the lab relaxes them on the wind's own time, so that the pressure
gradient follows the wind it balances. At the Moon's sea site, f = −4.6 × 10⁻⁷ s⁻¹, the 3-day lag turns the wind by
0.005 m/s, by estimate, and at Earth's 45° it would hold the wind 0.9 m/s off a 2.4 m/s target (defect log C25).

The suite checks the code: the nudging block of `solve1.F` and the relaxation of `solve3.F`, compiled and stepped on a
domain's means, keep their bits at the defaults under both flag sets, relax the wind on its own time from the given
height up, and draw the reference's air in at rates within 2% of an independent reckoning, Terluna's own check; and
`param.F`'s checks stop the model on settings it cannot take (`models/cm1/README.md`, "The wind's own nudging and the
inflow"). In single scratch runs of 16 November 2026 a lunar box of 8 × 8 columns forced through `gcm_site` from
Terluna's design run kept its 28 output and restart files byte for byte at the defaults under both flag sets, and with
the entries as `gcm_site` writes them its rates matched that check to 0.9978–1.0021 and its mean wind's distance from
its target fell to 0.22 of its start at 4.8 km over three hours, where the defaults' 3 days left 0.95; the lab's
nudging block returned the bits of the block in Terluna's deployed inflow build. No lab run has read a forced box as a
study, which waits for the case writer of `PLAN.md`'s block 2.

**The box's own ascent.** Patch 10 of the lab's CM1 series (17 November 2026) lets a forced box make its own
large-scale vertical wind by the damped gravity wave, Terluna's coupling of 5 November (`DGW_PATCHES`, c3898a7c), behind
entries of `&param3` whose defaults keep the wind CM1 imposes; `gcm_site.case_inputs` writes them for coupling `'dgw'`.
Each step the wave solves d²ω/dp² = R_d T_v′/(τ c² p) for the domain-mean ω from the box's virtual-temperature
departure from its nudging window, between the domain-mean boundary layer's top and a lid at the GCM's convection top,
with τ = L/c, the length the box stands for over the first baroclinic mode's speed, so that no Earth damping rate
enters: 2.85 h at the Near-side Sea, from its 418 km footprint and the 40.5–40.8 m/s of the design years' tropics. The
table then holds the circulation's horizontal part, the windows the GCM's air by local time, and the box starts from
its first window's air. The lab's form records the wave's means over every interval of the domain diagnostics, the
segment's last included, which Terluna's build lost, and takes the boundary layer's mean from the depths a restart
file holds, so that a restarted wave box stays on the path of the run it continues, where Terluna's parted from it at
each segment's first step. The suite checks the compiled block against the boundary-value problem, the first mode's rate,
the taper below the base, the inflow's conservation and the record; in single scratch runs a three-hour lunar box kept
its files byte for byte at the defaults, sank 5 mm/s aloft with the wave on, its wind within 1% of the problem solved on
its own mean air, and restarted byte for byte; and the lab's block returned the bits of Terluna's deployed one
(`models/cm1/README.md`, "The box's own large-scale vertical wind"). The case's settings let the gap's next test state a
reference from another box's domain mean by local time and a length of the planet's radius, 11.9 h, and patch 11 adds
the weak temperature gradient for the test's second box (below). Terluna's measured effects are its
runs: under the wave its sea box rained 2.85 mm/day against the GCM's 1.42 and 1.6–1.7 after midnight, where under the
imposed ascent it rained about 0.2, and its dry box dried out under steady descent; so the boxes' couplings disagree by
more than the two models do (`PLAN.md`, "Decisions", 17 November 2026). After every restart CM1 counts its nudging
windows up again from the first, one a step (defect log A12), which sets a restarted wave box against earlier windows
for up to an hour and a half of model time in a box of two lunar days; patch 12 holds the window by the step's time
(below). The lab's job wrapper (`lab/worldlab/jobs.py`, 18 November 2026) also writes each segment's windows anew,
numbered from the window that holds the segment's start and taken from the case's one solar day of windows at the same
phase, as Terluna's set-up wrote the windows of its run-on cases, so the count holds the segment's own window from its
first step; in the test run of that day the imposed sea box's second day, restarted at 86,400 s, held window 1 for 691
steps and window 2 for the rest, where CM1's own count would have climbed from the run's first window. The writing
also frees a box from CM1's hundred windows: a segment reads two or three, so a case of four lunar days runs as one,
where Terluna ran its third and fourth days as cases of their own.

**The weak temperature gradient.** Patch 11 of the lab's CM1 series (18 November 2026) gives a forced box a second way
to make its own large-scale vertical wind, the coupling that Edman and Romps (2015) found self-consistent in
radiative–convective equilibrium at each time they tried, 0.725, 7.25 and 72.5 h, its mean motion under 1 mm/s against a
clear-sky descent near 4 mm/s, where their damped-wave schemes sank about 2 mm/s at a length of 1,280 km. On the wave's
reference, time, lid and base, the branch sets w = θ_v′/(τ max(γ, ∂θ_v,r/∂z)) at the w levels from the first above the
base to the last below the lid, the box's departure in virtual potential temperature over the time and the reference's
own stability, and lets ω fall linearly in pressure below the base; `gcm_site.case_inputs` writes it for coupling
`'wtg'`. The form is Edman and Romps's (eq. 3.4 of Edman's 2017 thesis, after Raymond and Zeng 2005) with three choices
that suit another world: the base is the box's boundary layer's depth, as for the wave, where they fixed 1 km and Daleu
et al. (2015) 850 hPa; ω tapers linearly in pressure below it, as for the wave and in Daleu et al., where Edman and
Romps tapered w linearly in height; and the floor γ is their 0.01 K/km times the world's gravity over Earth's, 1.66 ×
10⁻⁶ K/m on the Moon (defect log B44). The departure is the wave's over π₀, formed so that it is nil wherever the box's
air equals its reference, under fused products too. The suite checks the compiled branch against a Python copy, its
sign, its floor and its relaxation of a departure at 1/τ under CM1's advection by its own wind, and keeps the imposed
wind's and the wave's bits (`models/cm1/README.md`, "The box's own large-scale vertical wind by the weak temperature
gradient"). In single scratch runs of 18 November a three-hour lunar box kept patch 10's files byte for byte under the
imposed wind and the wave, and under the gradient its wind matched the form on its own mean air within 1%, sank most
at 59 km, up to 18 mm/s where the window's stability falls to 0.28 K/km, and restarted on the path of the box run
whole. On the Near-side Sea's first window the GCM's lowest layers are near neutral, 0.013–0.072 K/km from 0.4 to
2.35 km, so a base below 2.4 km would turn a departure of 0.1 K into a wind of up to 0.7 m/s there; the sea box's base
held 2.8–3.2 km under the wave. No lab run has read a box under the gradient as a study.

**The nudging's window after a restart.** Patch 12 of the lab's CM1 series (18 November 2026) fixes A12 behind
`nudge_window_by_time` of `&param3`, whose default keeps CM1's count: with 1, `solve1.F` moves the count on at each step
until the window holds the step's time, bounded by the windows read, so a restarted run moves to its own window at its
first step and from there nudges as the run it continues. The count follows from the windows' times, which every run
reads afresh, so the restart files keep CM1's layout and a restart file of either build serves the other.
`gcm_site.case_inputs` writes the entry on for every forced case, which the lab's case writer takes by default, since it
makes a box run in segments follow the box run whole. The suite checks the compiled block: CM1's count, factor and
printout at the default, the climb without the fix, and with it the restarted run's count, factor and printout step for
step against the run done whole (`models/cm1/README.md`, "The nudging's window after a restart"). In single scratch runs
of 18 November a lunar box of two hours, its windows re-timed to 600 s, restarted inside its seventh window: without the
fix it nudged θ toward windows 2 to 7 over its first six steps and parted from the run done whole; with it the box held
the run's own windows and wrote the run's outputs, restart files and record byte for byte from its next radiation call
on, imposed, under the wave and under the gradient, under both flag sets.

**What the forcing revealed.** Without the GCM's sideways transport the 45° N ring drifts warm: its lowest
1.8 km warm from 20.0 to 26.7 °C over two lunar days. The GCM's circulation carries about 15 W/m² of heat
out of the air below 8 km at that latitude; imposed, it removes about a third of the offset (5.9 → 3.7 K
in the lowest 1.8 km), and the GCM's eddies faster than its 3-day means add 2%. PlaSim's longwave over-cools its
lowest layer by 10.6 W/m² against the correlated-k model, where CM1's departs by 0.2 W/m², and at the ring's
3.9 W/m² per kelvin that difference is worth about 2.7 K of the 3.7 K (Terluna fe49ad9; the paper's first
released draft gives 1.5 K, from the readings of CM1's radiation above). The ring also ran the boundary layer's
density fault (below), which hands the air 1.3–1.5 times the ground's heat and water. Terluna's boxes with that
fault removed and the forcing taken through the column run 1.15 K warmer than the GCM at 2 m over land at 0° E and
0.23 K over the Near-side Sea, over their second lunar day, where the September rings ran 2.4–4.7 °C warmer over
land and 1.8–2.4 °C over the seas. The boxes also differ from the rings in site and forcing state, and they carry
the lunar drop limits, which on their own warmed a box's air at 2 m by 1.47 K; Terluna reads most of the rings'
warmth as the boundary layer's fault (`domain/climate` 30e7f83, `climate/crm/README.md`, "Boxes on the design
climate"). The 45° N ring has yet to be rerun with both changes. Earlier tests at the 0° E crossing found the gap
little moved by two dimensions (a 3-D box ran warmer), by the land surface (at most 0.3 °C) or by the slow fall of
rain.

**Rain against the GCM.** The small box at 0° E forced from the Earth-orbit state rained 34 mm a lunar day where
the GCM rained 129 mm, a factor of about four, with 85% of its falling water evaporating. Terluna traces most of that
gap, by budgets and tests, to the forcing above, the boundary layer's density fault and Morrison's Earth drop
limits (Fall speeds, above). With all three changed, on Terluna's design climate, the land box at 0° E rains 92%
of the GCM's rain on the same cells and at the same hours, mostly in the afternoon, and the sea box rains 31% of it
over its second lunar day and 49% over its third, nearly all between noon and midnight; both evaporate 61% of
their falling water (Terluna 30e7f83, f07ad8d, ac0ee15). After midnight, under the GCM's sinking air, the sea box keeps a 6 km boundary layer with 1,300–1,500
J/kg of CAPE and under 1 J/kg of inhibition; nearly all that CAPE lies above 10 km, and the cloudy updrafts, mixing
in their surroundings four to five times as fast as in the afternoon, stop by 8.3 km. The quiet nights hold on 3
and 2 km grids (b80a012, b29112a), and the night layer, topped by cloud that radiation cools, carries 10–12 W/m²
of heat down through 6–7 km, at least two-thirds of it by CM1's subgrid mixing (6d0c707). PlaSim's Kuo scheme
rains the sea's evaporation through those hours ([exoplasim.md](exoplasim.md), "What stays Earth's in PlaSim").

**The upper air.** Over its third lunar day the settled sea box runs 7.7 K colder than the GCM that forced it at
42 km and 10.0 K colder at 56 km. Its updrafts mix in their surroundings and hold its air at 19–56 km 3.0–6.3 K
below the undiluted moist adiabat of its lowest 0.5 km, as a plume entraining 0.5–1 × 10⁻⁴ per metre would; the
GCM's air stays within 1.3 K of its own adiabat, and the GCM's lowest level carries 4.6 kJ/kg more moist static
energy, worth 3.1–4.0 K aloft. On the GCM's air the two models' longwave codes agree at 35–48 km and part by
2.7–3.8 W/m² at 48–63 km (Terluna 467a146).

**The wind inside the GCM's means.** The boxes' wind target is the GCM's mean wind vector by local time, and a mean
vector's speed understates the mean speed. In a year of Terluna's corrected design climate written every 6.5 hours,
the mean of the 6.5-hour speeds at 313 m stands 1.13 times the mean speed of the 3-day vectors over the water cells
and 1.16 times over the land, and a window holds 0.95–1.57 m/s beyond its vector, more as the vector's speed rises
(Terluna `domain/climate` 43b14b38, 39c5ee04; `research/decisions.md` line 870 at `59dcda1c`). A box nudged to the
mean vector therefore meets a weaker wind in its surface exchange than the GCM's own exchange met, most of all in
calm hours such as the sea's night, while a box that carries the GCM's weather from means of a few hours holds most
of that speed. After midnight the turned sea box's wind at 0.3 and 1 km averaged 0.72–0.81 of its target, under the
0.85 that its check of method asks, the check on the night wind that it missed (the paper's claim G30).

**The sea box by the GCM that forced it.** Forced through the whole column from the ten-level state with Kuo-type
convection, CM1's sea box rained 0.14 mm a day after midnight; forced in the same way from the fifteen-level state
with simplified Betts–Miller convection it rained 1.62–1.88 mm a day in those hours, against that GCM's 2.28 (the
paper's claim G25).

**A target for the upper air, and the plumes' dilution.** The design years' free troposphere stands 4.6–7.0 K warmer
than the centre of a target proposed from CM1's raining air and from Earth's convection translated to the Moon's
scales, about 3.5 K below a finely integrated undiluted parcel at σ 0.44–0.69 and about 4 K at 40–60 km; the
dilution study's rules gave no verdict. CM1's plumes dilute at 2.0×10⁻⁴ per metre in the lowest cloud layer,
1.0–1.6×10⁻⁴ in the band and 0.5–0.6×10⁻⁴ at 60 km, and one nudged pair on a finer grid sampled a higher rate (the
paper's claim N06).

**Limits.** The forcing is one-way and prescribed, so the slice's own state leaves its forcing unchanged. Over
terrain the imposed vertical wind is advected on the first column's metrics, understating vertical gradients by
the factor 1 − z/ztop (under 6% up to 8.3 km of a 150 km model). Cases set up before 2026-10-17 started with the
GCM's top vapour held constant above its top level, 6–15 times ice-saturated at 140–150 km; the ice that formed
stayed through both lunar days. The runner now keeps the top level's share of ice saturation above it
(`held_share_above`), for new cases only.

## Water conservation on unequal layers

Before Morrison microphysics (`ptype = 5`), the driver in `mp_driver.F` calls
`pdefq` in `misclibs.F` with a threshold of zero for vapour. For the column
correction selected in `param.F` (`pdscheme = 1`), the routine sets negative
vapour mixing ratios to zero. When the original column sum is positive it
then rescales the remaining vapour by the ratio of the sums of density
times mixing ratio before and after clipping. The recorded water budget
weights both sums by cell volume, including the layer thickness
`dz * rmh`. The rescaling omits this thickness, so a deficit removed from a
thick layer can outweigh the vapour taken from thinner layers below.

In the [Near-side Sea study](../lab/design/open_moon_high_ice.md#water-conservation-on-unequal-layers)
the numerical vapour correction added 0.208 mm of water per 24 hours. Applying
only the prescribed vapour tendency for 78 seconds to 60,416 saved columns,
then calling the original routine, added the equivalent of 0.2248 mm per
24 hours. Accounting for equal layer thickness gave −0.0004 mm per 24 hours.
These isolated calculations measure sensitivity to the prescribed tendency.
The hourly storm statistics combine heights and simultaneous processes.

Weighting the rescaling by thickness in double precision conserved the
column integral in the isolated calculation, while increasing the mean
compensating removal below 20 km from 0.038 to 0.253 mm per 24 hours.

The [reconstruction of the actual steps](../lab/design/open_moon_ice_residence.md#where-the-water-correction-acts)
used the logged durations and saved microphysical tendencies. Weighting by
layer thickness conserved the original demand by removing 0.2312 of the
0.2410 mm per 24 hours of compensation below 20 km. Limiting imposed
drying where vapour ran out left 3.94% of the requested drying unmet.
That approach requires reporting the unmet transport as a change in
forcing before applying a thickness-weighted correction to residual
deficits. The estimates describe the immediate redistribution of water
at fixed weather. The lab's CM1 source remains unchanged.

## The simple boundary layer's density

With `ipbl = 2`, CM1's simple boundary-layer scheme hands the solver its tendencies of θ, the mixing ratios and the
wind multiplied by the air's density (`turbtend.F`'s `turbsz`, `turbuz` and `turbvz`), and `solve1.F` adds them as
changes per second. YSU, MYNN and MYJ fill the same arrays with WRF's tendencies per second, so the fault is the
simple scheme's alone; it stands in the released cm1r22.0 and in NCAR's main branch. At the Open Moon's surface,
near 1.4 kg/m³, Terluna's boxes passed 1.32 to 1.35 times the surface's evaporation and 1.46 to 1.51 times its
sensible heat into their boundary layer, with the drag inflated alike; with the density divided out (Terluna's
build `moon_omp_rain_law_pbl`, `domain/climate` 13e7123), the boundary layer's water comes to 0.995–1.000 of the
evaporation. On Earth, where the boundary layer's air weighs 1.0 to 1.2 kg/m³, the same lines inflate the
tendencies by up to about 20%, a figure from the code, untested on an Earth case. Of Terluna's 59 CM1 runs, 51 used
the scheme, every ring and box the paper reports among them, and each carries the bias until a rerun with the fix
sizes it. The lab's series in [../models/cm1/](../models/cm1/) (`series-lab`, patch 01) divides the density out
when a case sets `ipbl2_per_mass = 1`, and keeps CM1's own scheme at the default 0;
`models/cm1/upstream-ipbl2-density.md` drafts the report to CM1's developer.

## The surface layer's gust over water

CM1's MM5 surface layer (`sfcmodel = 2`, `sfclay.F`) adds a convective gust to the wind in its bulk formulas. Over
land it takes Beljaars's form, vconvc (g/T_s h B)^⅓ with vconvc 1, from the build's gravity, the boundary layer's
depth h and its buoyancy flux B; over water it keeps the old MM5 formula √Δθv m/s, for Δθv in K, which has no
gravity in it, so it gives the gust that Δθv would drive at Earth's gravity. Over the lunar sea the air's virtual
temperature is 3–4 K below the sea's, and that formula gave Terluna's sea box a gust of 1.6–2.1 m/s, which raised the wind in its bulk formulas 1.6–1.8
times, where Beljaars's form from the box's own fluxes raises it 1.1–1.2 times (Terluna `climate/crm/cm1_run.py`
and `research/decisions.md` lines 560–561, at `bdda5a07`). Every CM1 run over the seas behind the paper's first
released draft took the MM5 formula. The lab's series (`series-lab`, patch 02) takes Beljaars's form over water too
when a case sets `gust_over_water = 1`. Since the change also moves Earth's output, the Earth control's test decides
whether it serves every world (`PLAN.md`).

## The MM5 surface layer's roughness diagnostics over land

CM1's MM5 surface layer (`sfcmodel = 2`, `sfclay.F`) computes its roughness lengths for heat and moisture, the
locals `Z0T` and `Z0Q`, over water alone, by Fairall's (2003) form, and copies both to its output at every point
(`z0tout(i) = z0t` and the line after it, 788–789 of the pinned file). Over land the fields `z0t` and `z0q`
therefore hold what the locals held: the last water point's values, or uninitialised memory in a row that begins
with land. In the lab's all-land test case of 11 November 2026, under CM1's flags, `z0t` read NaN in one build and
9.5 × 10²² m in the next and `z0q` read zero in both; under `-O3 -march=native` both fields differed from build to
build; and every other field of the builds compared agreed to the bit (`models/cm1/README.md`, "The world from the
namelist"). The two fields go to the output files and to the domain's averages (`writeout.F`, `domaindiag.F`), and
the model reads neither back, so its state is untouched; a reader takes CM1's `z0t` and `z0q` over water alone. The
lines stand in the released cm1r22.0 (defect log A11).

## The twilight hook (series-twilight)

**Correctness.** In a two-hour test, columns 2–10° past sunset gained 0.016–0.036 K a day of sunlight's
heating, averaged over their levels, where RRTMG gives none. **Sensitivity.** Below what the 45° N pair
can resolve (above). Shells above the model's 150 km top are left out with the air they stand for.

## Radiation inputs and range

- RRTMG's absorption tables run from 1,053.63 hPa down (`module_ra_rrtmg_lw.F` 3845–3848). At the lunar
  sea level, 1,216 hPa, its pressure interpolation extrapolates (fp ≈ −0.72 of a table interval)
  through about the lowest 7.5 km of air. Measured offline, the table's edge moves the lowest layers' cooling by
  0.002–0.003 K a day (Terluna `domain/atmosphere` 6f7d7b0), so the extrapolation is harmless for this air.
- RRTMG takes the Sun's own spectrum scaled to the shield's total (1,198 W/m² for the corrected design
  case), not the shield's filtered spectrum: about 5 W/m² of the air's absorbed sunlight at the crossing
  (Terluna's record).
- Ozone, methane, N2O and CFCs are zero, as the titania shield's design requires; cloud-ice radii reach
  RRTMG capped at 140 µm (logged above the cap in the NSSL runs). CO2 and O2 are the build's, or since the lab's
  patch 06 the namelist's (`world_co2`, `world_o2`); the gases set to zero stay so in every build, so an Earth
  case of CM1 runs without Earth's ozone, methane and nitrous oxide until a later patch reads them too.

## What a build still holds of a world

With patches 06 to 08 a build of the core and lab series takes the world's gravity, CO2, O2, soil and Sun from the
namelist, and on 18 November 2026 one model day of the coupling study's imposed sea box (`lab/studies/
open-moon-couplings.toml`) gave the same 47 output, domain-mean, statistics, restart and inflow files, byte for byte,
from the build without macros told the Moon by its namelist and from the build with the Moon compiled in, one thread
each (`lab/design/plan.md`, stage 3). A scan of the patched sources for what else a world needs finds:

- **The air's gas constant and heat capacity.** `set_constants` holds Earth air's 287.04 and 1005.7 J/kg/K for the
  dry air whatever its composition, with the vapour's 461.5. The Open Moon's air, 17.5% oxygen at 1.2 atm, has
  288.38 J/kg/K, so the box's heights, densities and potential temperature run on a gas constant 0.47% low.
  `gcm_site` writes the box's potential temperature and vapour in CM1's own constants, as CM1 holds them, while the
  GCM's heights keep the run's own gas constant; a world far from Earth's air, as a carbon dioxide or steam world,
  needs the two in the namelist, a patch and a registry entry of their own.
- **Earth's rotation and radius** in the beta plane (`constants.F`, `omega = 2π/86400`, and `earth_radius`), which
  the boxes and latitude rings leave off (defect log B10). Earth's rotation also reaches the slab soil (`slab.F`,
  `HM = 1.18 EOMEG (TG0 − TMN)`, with `EOMEG` of `turb.F`), as the force-restore term of a single-layer soil, which
  CM1's five layers leave unused.
- **The gases other than CO2 and O2**, set to zero by core patches 06 and 07 ("Radiation inputs and range").
- **The gravity of MYNN and MYJ**, compiled in, which the registry refuses off Earth and the model stops on
  (`cm1-earth-g-schemes`).

## Constant gravity and a thin shell

CM1, like PlaSim, holds gravity constant with height. The cases reach 150 km, where lunar gravity is 15%
lower than at the ground and constant-g heights read about 8% low. Terluna's radiative–convective model,
which uses g(z), finds the column holding about 5% more air per unit area than p_s/g_s.

## Improvements in order of value

1. Divide the density out of the simple boundary layer's tendencies in this repository's series, as Terluna's
   build does.
2. Rerun a reference ring with that fix and the forcing taken through the column, to size the bias the rings'
   results carry.
3. Done on 16 November 2026 as patch 09 of the lab's series: the wind's own nudging time, its pull from the GCM's
   lowest level up and the inflow of the reference's air, as Terluna's corrected boxes have them, behind entries with
   identity defaults, the base-state and geostrophic wind relaxed on the wind's time too.
   Done on 17 November 2026 as patch 10: the box's own large-scale vertical wind by the damped gravity wave, behind
   entries with identity defaults, its record complete over each segment and its base kept through restarts. Done on
   18 November 2026 as patch 11: the weak temperature gradient beside the wave (`lsw_coupling` = 2), in the form
   Edman and Romps found self-consistent, its floor scaled with gravity (defect log B44). Done on 18 November 2026 as
   patch 12: the nudging's window held by the step's time through restarts (defect log A12), on in every forced
   case.
   The lab's job wrapper also writes each segment's windows from the window that holds its start, which spares a
   run the climb with the entry off and frees a box from CM1's hundred windows.
4. Give NSSL's rain the limits, the fall law and the self-collection that Morrison's rain takes since patches 03
   and 04 of the lab's series, and run a box with them on the lab's own builds.
5. Size the two factors on Morrison's autoconversion and accretion, which patch 05 of the lab's series reads from
   the namelist with identity defaults, at 0.166 and 0.340 in a sea box of two lunar days (defect log B38; `PLAN.md`,
   block 4, step 2).
6. Give RRTMG the shield's spectrum.
7. Let a sea box follow the GCM's sea temperature by local time, as it follows the wind (defect log B37).
8. Two-way coupling, or nesting in the GCM, so that the slice's own state feeds back on its forcing.
9. Read the four further threaded loops that set a variable outside their lists, off the lab's path (defect log
   A6, "Remains"), and report the threading fault upstream (`models/cm1/upstream-threaded-loops.md`), at the
   author's word.
10. Gravity falling with height in the base state and hydrostatics for a 150 km domain.
11. Upstream: report the boundary layer's density fault and the surface layer's unset `z0t` and `z0q` over land, and
   offer gravity as one namelist entry, as the lab's patch 06 reads it, honoured by every scheme.
12. Choose how the lab's builds treat fused multiply-adds: time a build with `-ffp-contract=off`, under which the
   rain patches' default path kept its bits in Terluna's form as in the lab's on 11 November, against the present
   `-O3 -march=native`.
13. Give the electrified series its companion patch: NSSL's fall speeds and ventilation at the namelist's gravity,
   where patch 03 of that series reads the build's `TERLUNA_G`, so that one build serves every world there too.
14. Scale the CAPE diagnostic's mixed-layer depth with the world, where `getcape.F` holds 500 m at every gravity.
