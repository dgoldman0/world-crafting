# ExoPlaSim on a breathable Moon: correctness, limits and room for improvement

Notes on the twenty-four patches in [../models/exoplasim/](../models/exoplasim/), Terluna's ten, the lab's patch 11,
patches 12 to 20, which the lab wrote from Terluna's surface transfer, its rain from drop sizes, its two corrections
of the twilight, its wind at 10 m and its simplified Betts–Miller convection, the lab's patch 21, the forcing of a
column of PlaSim's physics, with that column, the lab's patch 22, the dynamics on the physics' step, its patch 23,
the damping times at their stated lengths, and patch 24, Terluna's nonlocal boundary layer with the lab's switches of
its parts; the settings that carry the Moon, the level set generated for a world, the offline copies of PlaSim's radiation, surface transfer and
falling rain in `python/climate/gcm/`, and what in PlaSim stays Earth's. References to Terluna are at commit 186b294
unless another commit is named; to ExoPlaSim, at the 3.4.2 source distribution.

Evidence states used below: **reproduction** (the same code or arithmetic gives the same numbers),
**identity** (a switch at its default gives the output of the build without the patch byte for byte, the unpatched
model's for patches 01–10), **calibration**
(agreement with the in-house line-by-line model on the GCM's own columns, by construction near the
fitted columns), **sensitivity** (what the change does to the simulated climate). None of these is a
physical validation of a lunar climate, which no observation can supply.

## How the series was checked as a whole

- Applied with GNU patch to pristine ExoPlaSim 3.4.2, patches 01–10 reproduce the copy every Terluna run
  imported on 2026-10-17 byte for byte (`models/check_patches.sh`; `models/exoplasim/expected.sha256`), and the
  series of twenty-four gives the sources of `models/exoplasim/expected-series.sha256`.
- Prefixes of the series reproduce the source hashes 32 Terluna runs recorded, so each reported result
  can be rebuilt from the series (`models/exoplasim/runs.json`). The two exceptions are explained there.
- The deployed copy compiled and ran in Terluna's runs. The lab compiles each point of the series in its store
  (`lab/worldlab/builds.py`), and its build of patches 01–10 compiles the deployed sources byte for byte.

## Defects and Earth values repaired

### The Sun's clock (patch 04, `NSUNCLOCK`)

**The defect.** `solang` (radmod.f90, upstream lines 1336–1444) computes the hour angle as
`zmins * zrtim` with `zrtim = rotspd * TWOPI / 1440` and `zmins` the minutes since the start of the
current model day. For `rotspd` ≠ 1 the clock turns at the sidereal rotation rate while the model day
is the solar day `sidereal_day * N/(N-1)`, with N the rotations per 360-day year that ExoPlaSim's
Python rounds to a multiple of 12 (`__init__.py` 2615–2620). Each model day the Sun therefore sweeps
1 + 1/(N−1) turns and jumps back 1/(N−1) of a turn: 1.0° for N = 360, 2.0° at a 2-day rotation, 10°
at 10 days, 16° for rotations of 12–20 days (N = 24) and 33° for any rotation slower than 20 days, since N is floored at 12
(corrected 2026-10-17; `paper/data/regime_calc.json`, `exoplasim_slow_rotators`). At exactly one day (`rotspd` = 1)
the clock is consistent. On the Moon the sweep left longitudes from 270° E through 0° to 57° E 8.3%
short of their sunlight and the far side near 164° E up to 17% over (Terluna `climate/gcm/README.md`
182–200).

**Correctness.** Reproduction: `sun_check.py` rebuilds the uneven pattern of `A28_dim5` from `solang`'s
arithmetic alone with correlation 1.0000 (`sun_check_A28_dim5.json`). With the synodic clock the
two-year test `A28_dim5_sun_test` gives equatorial sunlight 0.991–1.017 of its row mean, what the new
arithmetic predicts for 12.1 lunar days in a year. Identity: `NSUNCLOCK` 0 is upstream's code path.

**Limits.** Mode 2 assumes a steady, non-synchronous rotation with ExoPlaSim's `slowdown` unused, and
counts turns from step 0, so a run restarted under a different clock setting changes phase. Mode 1 (a
turn per model day) is exact only when the model day equals the solar day.

**Improvement.** The author reported the defect upstream as ExoPlaSim issue #69 on 2026-09-29
(github.com/alphaparrot/ExoPlaSim/issues/69), which places it in non-synchronous runs with `rotationperiod`
≠ 1 and `keplerian=False`; it was open and unanswered on 2026-10-17, and Terluna's record does not link it.
The upstream fix is one line of arithmetic for any non-synchronous planet.

### The orbit default (setting `fixed_orbit=True`)

**The defect.** With `fixedorbit=False`, ExoPlaSim's default, `radmod.f90` (upstream 873–879) passes
`iyrad = 1950 - iyrbp` to `orb_params`, which computes Berger's (1978) orbit of the Earth for that
year and discards the configured obliquity and eccentricity. ExoPlaSim's docstring describes the switch
only as freezing Milankovitch variations (`__init__.py` 2188–2190). Every Terluna run before
2026-09-29 had Earth's 23.695° tilt and 0.0175 eccentricity in place of the Moon's 1.5424° and the
Earth–Moon system's 0.016715: at 86° the rows received 149 W/m² of mean sunlight in place of 29.

**Correctness.** Reproduction: the runs' logs report the orbit used; with `fixed_orbit` the test's log
reports 1.5424° and 0.016715, and the rows' sunlight follows the Moon's orbit within 0.1 W/m² rms
(`sun_check_A28_dim5_sun_test.json`).

**Limits and improvement.** None in the repair. Worth an upstream documentation change: any
exoplanet run that sets an obliquity without `fixedorbit=True` has Earth's seasons.

### Cloud water in metres (patch 02, `CWGREF`, `CWSCALE`)

**The Earth value.** `mkclouds` (rainmod.f90, upstream ~1950–1980) diagnoses the water clouds hold
for radiation from CCM3's formula, 0.21 g/m³ at the ground decaying with *geometric* height on a scale
of 700 ln(1 + PW) m (PW the precipitable water in kg/m²). At a sixth of Earth's gravity a pressure level
stands six times higher while 700 ln(1 + PW) grows only logarithmically, so clouds above about 20 km,
most of the model's cover, carried almost no water (Terluna `climate/gcm/README.md` 367–394).

**Repair.** `CWGREF` counts heights and PW at a reference gravity (9.80665), putting the formula in
pressure terms; `CWSCALE` scales the diagnosed mixing ratio. `earth_path` (CWSCALE = g/9.80665) gives
each cloud the water path it would hold at the same pressures on Earth; `full_column` (CWSCALE = 1)
keeps Earth's mixing ratio over a column six times heavier, the upper bound.

**Correctness.** Identity: with `plasim` (0, 1) the patched build reran year 39 of run A byte for byte
(`A_patch_check`). Sensitivity: on run A (25% water, the undimmed shield) the bracket spans 292.0 K
(`full_column`) to 298.0 K (`earth_path`), with PlaSim as released at 295.5 K, a value that rests on two
cancelling errors.

**Limits.** The repair keeps CCM3's Earth fit, now in pressure terms: Earth's cloud water at Earth's
pressures. Cloud water stays diagnostic and radiative only (rain comes from the condensation and
convection schemes). Where CM1's ring makes its own ice at 63–107 km it holds 1.5–3.5 times the water
PlaSim gives its clouds there.

**The cold cloud at lunar gravity, in Terluna.** Terluna's factors for the cold cloud, worked out from slabs of
rising air at lunar gravity, give the cloud at 63–107 km 37–42 times PlaSim's Earth water path, with crystals
1.6–1.7 times as large (Terluna `domain/climate` f999492). In a 20-year run from Terluna's 301 K design years the
thicker ice warms its own layer, PlaSim's cover at 81–107 km falls from a third of the sky to a seventh, the ground
absorbs 14 W/m² less sunlight, and the climate settles near 298.5 K, 2.8 K cooler, with 19% less rain; Terluna judges
the cover's response, a diagnosis from humidity that a lasting lunar ice cloud would outlast, the run's least
certain part (79dd316).
Halving or doubling the top three layers' cloud water or crystal size moves the top of the air by 8–11 W/m² and the
ground by 5–7 K, to first order (8641746). The lab's port of the factors is patch 26 ("The cold cloud's factors",
under Calibrations below).

**Improvement.** Calibrate cloud water by pressure against a cloud-resolving model at the same forcing,
or carry prognostic condensate.

### Convective cover counted per model day (patch 03, `CONVDAY`)

**The Earth value.** Slingo's convective cover, 0.245 + 0.125 ln P with P the convective rain in mm per
day, capped at 0.8, converts rain with `zrfac = solar_day * 1000` (rainmod.f90 upstream 1890). On the
Moon the model's solar day is 29.8 Earth days, so the formula read the rain about 30 times too heavy and
added 0.125 ln 29.8 = 0.42 to the cover, up to the cap. The bias for any world is 0.125 ln(day/1 d).

**Correctness.** Identity: with 0 the patched build reproduced year 14 of `A_earth_path_clouds` byte for
byte; with 86,400 it reproduced the corrected run's first year (`regression_convday_off`, `_on`).
Sensitivity: +1.6 K, cover 22% → 20%.

**Limits.** The repair restores Slingo's unit; the formula itself remains an Earth fit. A run counting
rain per 2,400 s (cover near its floor) warmed the Moon another 1.7 K, so the convective cover's
calibration is a live uncertainty.

**A defect by ExoPlaSim's own design (finding, 2026-10-17).** ExoPlaSim's description says it replaced the
solar day with a standard 86,400 s in its unit conversions (Paradise et al. 2022, Sect. 2.1); this
conversion is one that replacement left in place, so the paper classes it with the upstream defects, exact at
a one-day model day. It also acts in synchronous runs: `configure(synchronous=True)` sets only `NFIXED` and
`FIXEDLON` (`__init__.py` 2628–2630), while the rotation period still sets `ROTSPD` and
N = max(int(360/P/12 + 0.5), 1) × 12 (2616–2619), so `plasim.f90` (1296–1300) gives a model day of P·N/(N−1)
and the cover gains 0.125 ln of it: +0.23 for TRAPPIST-1e's 6.1-day rotation and +0.31 for Proxima Centauri b's
11.2 days (`paper/tools/regime_calc.py`, `exoplasim_synchronous_cover_bias`). It deserves an upstream report
alongside the Sun clock's.

### Liquid-only cloud optics (patch 10, `NICEOPT`, `TICEOPT`)

**The weakness.** PlaSim gives every cloud Stephens' (1978) fit of reflection to water path and
0.1 m²/g of infrared absorption. On the Moon the high cloud is cold (165–217 K after the longwave
correction) and thin; liquid optics reflect a seventh to a half of what ice with the same water would
and, at 63–81 km, trap about twice the infrared (`ice_optics.json`).

**Repair.** Below `TICEOPT` (235.15 K, where cloud water freezes by itself), Ebert and Curry's (1992)
extinction, single-scattering co-albedo and asymmetry, as CAM3 and RRTMG carry them, through a
delta-scaled PIFM two-stream for PlaSim's visible band and its near-infrared band as the TSIS-1-weighted
sum of their four bands; in the infrared their grey absorption 0.005 + 1/r m²/g. The effective radius
comes from Kristjánsson and Mitchell's table for hexagonal columns at 180–274 K (CAM3/WRF `reicalc`).

**Correctness.** Reproduction: the patch's Fortran, compiled as PlaSim compiles, matches the Python copy
(`python/climate/gcm/plasim_ice_optics.py`) to nine figures. Identity: with `NICEOPT` 0 the rebuilt
model repeats the longwave check year exactly (`A28_corrected_970_lwcheck_rebuilt`). Sensitivity: in a
year from the design case with the longwave correction, ice keeps 27% of the sky at 81–107 km (30%
without) and halves the high cloud's net warming, 5.7 W/m² in place of 12.4.

**Limits.** Below 180 K the radius follows the table's own trend (5.5% smaller per kelvin) to 2.6 µm at
165 K; Ebert and Curry fitted crystals of 10 µm and more, which the table reaches only from 190 K, so
the top two layers' optics are extrapolated in size. Crystal size has no gravity dependence: in a sixth
of Earth's gravity crystals can grow larger before they fall, which would reflect less and trap less.
The threshold is a step at −38 °C with no mixed phase, and the cloud's amount still comes from humidity
thresholds over liquid water.

**The weights (patch 11, `ZICEW`).** Patch 10 weights its four near-infrared bands within PlaSim's band 2
by constants Terluna computed from the unfiltered TSIS-1 Sun, with a tail 11% brighter than the rest of
the Sun's constant: 0.6164, 0.2283, 0.0811 and 0.0742. Patch 11, the world-crafting lab's, reads them from
the namelist with those constants as its default, and the lab writes the shares of the light at the top of
the air, the filter included (`lab/worldlab/sunlight.py`): 0.6295, 0.2276, 0.0752 and 0.0677 through the
Open Moon's shield, and 0.6202, 0.2297, 0.0816 and 0.0685 for the unfiltered Sun. Identity: at its default
the build of patches 01–11 runs Earth's control with ice optics on, over 96 steps, byte for byte as the
build of patches 01–10, output and status alike, and the Sun's own weights change the output
(`lab/tests/test_builds.py`), where the two run folders differ in the four weights alone, which shows the ice
path ran. The broadcast of the weights
to every rank is correct by reading, since a run whose root alone held them would pass the test as well. The weights stay one set for the whole planet, from the light at the top;
the light that reaches a cloud below other absorbers is redder.

### Flat, sunlit-only radiation and Earth's slant path (patch 07)

**The weakness.** PlaSim lights a column only while its Sun stands above the horizon and treats it as
flat layers, and it stretches the low Sun's water path by 35/√(1 + 1224 μ²), whose horizon value 35 is
Earth's Chapman factor √(πR/2H) for H ≈ 8 km. The Moon's air is tall against its radius (mass-weighted
height 48.6 km; a shell 50 km up has 5.8% more area than the ground under it), its horizon factors are
13.5 for water and 7.1 for well-mixed air, and its twilight is long and bright.

**Repair.** A table by solar elevation (−40° to 90°, 167 elevations) of the sunlight the curved air
adds to each layer and the ground (the ground's share in the column's clear share), and of each layer's
and the ground's extra infrared escape, scaled with temperature to the fourth power; and the Moon's
slant factor as (μ + a)/(μ² + bμ + c), a = 0.184013, b = 0.170061, c = 0.0135932 for water (within 0.30%
at every elevation, 1 overhead). The table comes from the curved-air ledger (`python/climate/gcm/twilight.py`;
[reference_radiation.md](reference_radiation.md)).

**Correctness.** Reproduction of the ledger's geometry: a thin shell at 46 km lets out 1.2250 times its
flat escape against the exact 1.2253; its flat side matches the radiative–convective solver within
0.7%. Sensitivity: the 20-year test settles 0.65 K cooler than the design case, the clouds returning
3.5 of the clear sky's 5.4 W/m² loss; a branch with only the curved sunlight warmed 3.7 K in four years.

**Limits.** One clear design column over ground of albedo 0.1 stands for every column and climate; the
infrared terms scale with each layer's temperature alone; no refraction; the ledger's multiple
scattering records `orders_converged = false`, its residual unquantified; clouds enter patch 07's terms
through the ground's clear share alone, which patch 15 extends to each layer ("The twilight's clear share and its
single count", below); and with the clear-sky diagnostic on, patch 07 counts the twilight below the horizon twice
(defect log C21), which patch 16 corrects. The two 20-year tests flew the first ledger's terms; the standard since
2026-10-14 uses the corrected ledger.

### CO2 and O2 in the sunlight (patch 08)

**The weakness.** PlaSim's two solar bands absorb by Rayleigh scattering and ozone (visible) and water
vapour alone (near infrared). The Moon's column holds 7.2 times Earth's air over each square metre, so
the strongest CO2 and O2 lines go dark high up: with the Sun overhead CO2 alone takes 6.1 W/m² in the
GCM's top layer, where PlaSim took nothing, and the water multiplier had absorbed their share low down.

**Repair.** Three bands (CO2 near infrared at 2.0, 2.7 and 4.3 µm; the O2 A band; O2 B and γ), each an
absorptivity a·u/((1 + b·u)^c + d·u) of its own pressure-scaled path u (mass weighted by (p/1 bar)^n),
fitted to the line-by-line direct beam's loss above each of 100 levels at slant factors 1–13, multiplied
into PlaSim's layer transmissions as water's are, along the well-mixed air's slant path.

**Correctness.** Calibration: largest fit errors 0.06%, 0.13% and 0.04% of each band's energy; by layer
PlaSim comes within 0.97 W/m² rms of the line-by-line column, against 1.71 before. Sensitivity: the
20-year test cools 2.2 K beyond the curved air's test, mostly through PlaSim's cloud: the top layer warms
7 K and its cirrus falls from 2.0% to 0.05%; the cloud-free column moves its ground only 0.57 K.

**Limits.** The fits hold for the design composition (CO2 mass fraction 6.1×10⁻⁴, O2 0.194) and the
paths they span; overlap with water is multiplicative; water's visible bands and the collision-induced
bands stay out of PlaSim and inside the water multiplier.

### The gust and the similarity over water (patches 12 and 13, `NGUST`, `NSIMW`)

**The Earth values.** Over unstable water `surflx` multiplies its transfer of heat and vapour by Miller, Beljaars
and Palmer's (1992) factor, (1 + (0.0016 Δθ_v^⅓/(|U| C_N))^1.25)^0.8, whose constant is the still-air limit of a tank
law at Earth's gravity and sea-level air, and it holds the wind of every bulk formula at 1 m/s or more. On the
3-day means of Terluna's fifteen-level runs, which smooth the wind and so overstate the term, the factor raised the
transfer at the Near-side Sea site 1.71–2.14 times, where the tank law carried to lunar gravity and the design air's
pressure gives 1.33–1.53 (Terluna `climate/gcm/README.md` at `39c5ee04`; defect log B33).

**Repair.** Patch 12 puts in their place the physics that Beljaars (1995), a co-author of the 1992 factor, proposed:
under a convective boundary layer the layer's large eddies sweep the surface at about their convective velocity
w* = (g/θ_v · h · (w′θ_v′)₀)^⅓, which joins the mean wind in the bulk formulas, so that gravity, the layer's depth
and the buoyancy flux each enter explicitly. With `NGUST` 1 every surface takes Louis's factors under that wind, its
least value CM1's 0.1 m/s, with the buoyancy flux from the step before's fluxes and the depth from the bulk
Richardson rule of Terluna's nonlocal boundary layer. Patch 13 then takes, over ice-free water, the transfer of CM1's
own surface layer at the lowest level's height (`NSIMW` 1): under the same gust Louis's factors evaporated 0.72–0.74
of that similarity's water on the air of Terluna's sea box and 0.82 on its GCM's, most of the difference in light
wind over warm water. The similarity's viscosity is each column's own, from the model's pressure, temperature and
gas constant with Sutherland's law, where CM1's code sets the viscosity of Earth's sea-level air;
[../models/exoplasim/README.md](../models/exoplasim/README.md) lists which of the two patches' values are the
world's and which stay Earth's.

**Correctness.** Identity: on Earth's control over 96 steps, each patch at its default gives the output and the
restart of the build before it byte for byte, patch 13 with the gust off and with it on (`lab/tests/test_builds.py`).
Reproduction: `surflx` from the patched source gives the transfer of the Python copies
(`python/climate/gcm/surface_gust.py`, `surface_similarity.py`) to 10⁻¹⁰ at the Moon's gravity and Earth's; the
gust's copy gave Terluna's module's numbers bit for bit on its 24 test columns, and the similarity's gives them to
10⁻¹² at the one viscosity both of CM1's lines share (`python/climate/tests/`). On one column in σ the gust's depth
goes as 1/g and its velocity keeps its value, since the heights go as 1/g and the buoyancy as g. Sensitivity, in
Terluna's runs with its own patches: the gust lowered the sea site's transfer coefficient for vapour to 0.67 of the
baseline's over four years, the sea warming 1.2 K and the globe 0.18–0.55 K with 6% less rain, and the similarity
then raised the sea's evaporation 17% and the globe's rain 5% over one lunar day. In the lab's two-day test on
Earth's control from a cold start, the gust changes the output and the similarity changes it again
(`lab/tests/test_builds.py`).

**Limits.** The similarity takes a constant flux up to the lowest level, 0.15 km on Earth's ten levels and 0.9 km
on the Open Moon's, where Terluna's fifteen-level set stands at 0.3 km. The depth comes from the model's levels, is
at least the lowest level's height, and is untested against CM1's depths. The step before's fluxes and the
similarity's carried state stay outside the restart, so each restarted segment begins with one step that takes no
gust and with the similarity at its start values. Charnock's constant, the 2.85 mm cap on the sea's roughness, Fairall's
roughness for heat and vapour and Paulson's functions remain fits to Earth's seas and surface layer. The Earth
control's test, which decides whether the two switches serve every world, is still to be run, and until then the
lab's default keeps the released model's transfer.

**Improvement.** The Earth control's test; the carried state and the fluxes in the restart; a warning where the
lowest level stands above a tenth of the boundary layer's depth; and the sea's roughness from the ensemble's wave
model at the world's gravity in place of Charnock's constant and its cap.

### Rain from its drops' sizes (patch 14, `NEVAPPREC` 2)

**The Earth value.** `mkrain` evaporates falling rain by one constant, `gamma`: in each unsaturated layer the rain
loses the share 0.01 of the layer's saturation deficit in each step, whatever its drops' sizes, their fall speeds or
the layer's depth. The constant was set for Earth. On the Moon PlaSim evaporated 29% of its rain where CM1's boxes
with lunar drops evaporated 61% over the sea and over land, and one constant matched the sea box at 0.027 and the
land box near 0.046 (Terluna `domain/climate` 05b1384, 30e7f83; defect log B30).

**Repair.** Patch 14 gives the rain its drops. With `NEVAPPREC` 2 each column's rain takes a number flux down beside
its mass flux, so that the slope of Morrison's exponential spectrum follows from the two, and through each layer the
rain evaporates by the ventilated diffusion of its drops, as CM1's Morrison scheme evaporates its own, while the
drops collect one another and break up toward the breakup's equilibrium size. The mean fall speeds and the
ventilation integral come from the fall law of the world's rain, a table of the single-drop solver's speeds in the
world's air that the run's folder holds and that CM1's rain law reads as well; gravity scales the bounds on the mean
diameter, the cap on the fall speeds and the breakup's lengths; and the namelist gives the world's self-collection
rate and the breakup's density exponent. New rain enters each layer at its middle, melted rain at one size and rain
formed as rain by a rule: every new drop at one size, all of it added to the drops falling, or the share W/(W + F)
of it as new drops. That rule and the two sizes are a calibration on cloud-resolving boxes, which a study supplies
for its world; [../models/exoplasim/README.md](../models/exoplasim/README.md) lists which of the patch's values are
the world's and which stay Earth's, and records Terluna's calibration for the Open Moon, the share rule with
0.439 mm and 2.95 mm.

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | On Earth's control over 96 steps the build of patches 01–14 gives the output and the restart of the build of patches 01–13 byte for byte, with `NEVAPPREC` unstated and stated as 1; `mkrain` alone prints the same digits with 1 and with 0, under ExoPlaSim's flags and under `-O3 -march=native` | `lab/tests/test_builds.py`; `python/climate/tests/test_rain_drops.py` |
| Reproduction | `mkrain` from the patched source gives the Python copy's tendencies and precipitation to 10⁻¹⁰ under each birth rule at the Moon's gravity and Earth's; the copy agrees with hand arithmetic on a power law's closed forms to 10⁻⁹ and keeps each column's water; from the Open Moon's air it gives the sums of Terluna's module on that module's test columns | `python/climate/tests/test_rain_drops.py` |
| Reproduction, single scratch runs of 11 November 2026 | The copy gave every field of Terluna's module at `39c5ee04` bit for bit on 72 columns; twelve wrong statements put one at a time into the patch each failed the suite | `models/exoplasim/README.md` |
| Sensitivity, in the lab's tests | With the drops' sizes Earth's control changes its output over two days, and Earth's control under the Moon's gravity runs two days under floating-point traps and ends in another state than with `gamma` | `lab/tests/test_builds.py` |
| Sensitivity, in Terluna's runs with its own patch | Offline on three CM1 boxes of the Open Moon the share rule gave 0.96–1.05 of CM1's column evaporation with CM1's melted size and 0.91–0.98 with the lunar one; in PlaSim over one lunar day it evaporated 45% of the rain formed against `gamma`'s 20% and brought 1.71 mm/day to the ground against 2.00, the ground ending the day 0.2 K cooler | Terluna `climate/gcm/README.md` at `39c5ee04` |

**Limits.** The births are the Moon's calibration, fitted on three boxes on fifteen levels, and the share of new
drops depends on the layers' thickness, so another world, level set or box microphysics takes its own; the lab
has none besides Terluna's, and its writer refuses the drops' sizes without one. The boxes behind it ran Earth's
rates of autoconversion and accretion (defect log B38) and ice sized by Earth's limits. The collisions follow
Morrison's self-collection and breakup, taken to another gravity by a similarity that no measurement there tests,
and the vapour's diffusivity and the air's viscosity are fits for Earth's air. The scheme evaporates and collects at
the grid cell's mean air and rain content, and the snow still sublimates by `gamma`. The Earth control's test, which
decides whether the scheme serves every world, is still to be run, and until then the lab's default keeps `gamma`.

### The twilight's clear share and its single count (patches 15 and 16, `NTWLCLEAR`, `NTWLZERO`)

**The weakness and the defect.** The ledger's terms are clear-sky values, and patch 07 adds each layer's sunlight
in every column and lets each layer's and the ground's extra infrared out of every column, whatever cloud stands
above them; only the ground's sunlight takes the column's clear share. With the clear-sky diagnostic on, `radstep`
calls `swr` twice after setting the fluxes to zero once, and since `swr` writes the fluxes where the Sun is up alone
while `twilight_term` adds below the horizon too, the all-sky pass keeps the clear pass's twilight beside its own:
under cover c the night's ground takes T(2 − c) of the clear twilight T where T(1 − c) is meant (defect log C21).
Every Terluna run with the twilight from 14 October to 8 November had the diagnostic on, and so does
`exoplasim/defaults`.

**Repair.** Patch 15 (`NTWLCLEAR` 1) takes each layer's sunlight in the share of the sky clear of cloud above it,
by PlaSim's random overlap of cover, and lets each layer's escape and the ground's through the cloud above at each
layer's longwave transmissivity, which `lwr` records from its own cloud transmissivities, ice optics included.
Patch 16 (`NTWLZERO` 1) starts each pass of `swr` from zero where the Sun is down, as `lwr` starts each of its own.
Both are Terluna's statements behind Terluna's switch names (`domain/climate` `b73fa088` and `2762669e`), off by
default in the lab and resolved off where the twilight is off. Neither holds a value of the Moon's, and the ledger
is unchanged: its terms stay clear-sky values, which the model takes in the run's own clear sky at each step.

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | On Earth's control over 96 steps, with the Open Moon's ledger, the builds of patches 01–15 and 01–16 at their defaults give the output and the restart of the build of patches 01–14 byte for byte, with the twilight on and off and the clear-sky diagnostic on and off; compiled alone with ExoPlaSim's flags the patched routines print every digit of patch 07's, and under `-O3 -march=native` they agree with them within a few units of the last place | `lab/tests/test_builds.py`; `python/climate/tests/test_twilight_patches.py` |
| Reproduction | With the diagnostic on, patch 07's passes give the night's columns exactly twice one pass's twilight under clear sky and T(2 − c) on the ground under cover c; with `NTWLZERO` 1 the two passes print every digit of one; with `NTWLCLEAR` 1 each layer's sunlight and escape follow the clear-sky arithmetic written out by hand, to 10⁻¹² | `python/climate/tests/test_twilight_patches.py` |
| Reproduction, single scratch run of 16 November 2026 | Eight wrong statements put one at a time into the two patches each failed the harness's tests; the routines' statements equal those of Terluna's deployed `radmod.f90`, comments aside | `models/exoplasim/README.md` |
| Sensitivity, in the lab's tests | With the diagnostic, patch 07's passes end Earth's control in another state than the run without the diagnostic, and with `NTWLZERO` 1 in that run's state byte for byte; without the diagnostic `NTWLZERO` changes nothing; the clear share changes the output and the state | `lab/tests/test_builds.py` |
| Sensitivity, in Terluna's runs with its own edits | A twin of the 301 K branch without the clear share settled near 301.9 K against 301.0 K with it, both carrying the double count; the double count added 2.70 W/m² at the top of the air in the turned design run's global mean, up to 17.7 W/m² at 85.8°, all on the night side, and moved the design sunlight scale from about 0.938 to 0.924 | Terluna `climate/gcm/README.md` at `39c5ee04` |

**Limits.** The cloud above a layer takes the twilight it intercepts out of the budget, neither absorbing nor
reflecting it; a layer's own cloud leaves its own term whole; and the infrared passes the cloud at PlaSim's diffuse
transmissivity, where the curved air's escape runs along slant paths. The ledger's ground term assumes ground of
albedo 0.1 whatever the run's ground, which by Terluna's record puts 1.5–4.5 times too much of it into snow or sea
ice. The lab's writer counts the night's twilight once by default (`PLAN.md`, "Decisions", 2026-11-16), and a run
on a build before patch 16 keeps patch 07's double count.

### Levels for a world (the `levels` setting; no patch)

**The Earth value.** PlaSim's ten σ levels are fractions of the surface pressure chosen for Earth's air, and a level
stands near −H ln σ: the lowest full level, σ 0.9833, at 142 m in Earth's air at 288 K and at 882 m in the Open
Moon's at 295 K, under a lowest layer 286 m and 1,779 m deep. On the Moon that layer averages away the 1.4–2.3 kJ/kg
of moist static energy that CM1's updraughts draw from the surface layer, and CM1's 6 km night boundary layer, with
its clouds' 7–8 km tops, falls inside the one layer from 6.4 to 13.7 km (Terluna `domain/climate` 697ac36, 03e7c41;
defect log B31).

**Repair.** A level set generated for the world, which PlaSim reads from its namelist under `NEQSIG` −1, so the
repair takes no patch. A study puts a table in place of the run's count of levels: the scale height its heights are
counted at, the count of the released model's highest half levels kept, and the heights of the half levels below
them. `python/climate/gcm/levels.py` keeps the released half levels in the compiled model's doubles and puts one
half level at each height, at σ = exp(−z/H) to four places; the lab's writer states the set in `SIGH` with PlaSim's
friction on its top two levels in `TFRC`, and the build compiles for the set's count. From Terluna's values for the
Open Moon, heights at 51 km under the released model's six upper half levels, the rule returns Terluna's fifteen
levels, the lowest full level at 0.30 km; in Earth's air it has nothing to add, and the Earth control keeps the
released ten. A restart goes from one set onto another by a conservative remap in σ, and a calibration by layer is
read on the half levels it states ([../models/exoplasim/README.md](../models/exoplasim/README.md), "Level sets").

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | With the released count the writer's files are unchanged: `NEQSIG` 0 and neither `SIGH` nor `TFRC`. On Earth's control over 96 steps the whole series' build gives the same output and restart, byte for byte, with the levels left to PlaSim's formula and with the released ten stated as a generated set | `lab/tests/test_exoplasim_files.py`; `lab/tests/test_builds.py` |
| Identity, a single scratch run of 11 November 2026 | The working tree and the tree at `10bf621` wrote the same 114 files for five runs on the released ten | `models/exoplasim/README.md` |
| Reproduction | The rule agrees with hand arithmetic, returns the released ten from their own heights, and gives Terluna's fifteen and fourteen at the four places Terluna states. The remap keeps each column's integrals over σ to 10⁻¹¹ on random fields, reproduces linear profiles, copies shared layers bit for bit, and returns a restart carried onto its own set byte for byte | `python/climate/tests/test_levels.py` |
| Reproduction, single scratch runs of that day | With Terluna's doubles the lab's carrier turns Terluna's year-19 restart into its carried fifteen-level restart byte for byte, each spectral field's column integrals within 3 × 10⁻¹⁴ of their size; the lab's remap equals Terluna's module's on five pairs of its grids | `models/exoplasim/README.md` |
| The model on a set, in the lab's tests | On Earth's surface under the Moon's gravity the fifteen-level build runs two days from a cold start, its output stating the set's half levels, and a ten-level restart carried onto the set starts a run there that counts its steps on | `lab/tests/test_builds.py` |
| Sensitivity, in Terluna's runs | A fifteen-level month cost 1.6 times a ten-level one; over two years each set moved the rain by time of day and the air near the ground; the longwave correction fitted on ten levels left 6.4–8.8 W/m² by layer on the new sets | Terluna `climate/gcm/README.md` at `39c5ee04` |

**Limits.** The heights are a study's to state: Terluna placed its own by hand from its CM1 boxes, the lab has none
for another world, and no rule here chooses them from a scale height alone. One scale height converts every height,
so a run's levels stand off them by its own temperatures. Two of the fifteen doubles differ in the last bit from
those of Terluna's runs, whose module computes the released formula with numpy's powers. The remap's slopes are
unlimited, the cloud cover and cloud water are clipped after it, and it keeps the vapour, the temperature and the
vorticity and divergence of each column, while kinetic and potential energy lie outside it. Each set takes its own
longwave correction, ledger terms and rain births, and the lab has fitted none on a generated set; a ledger's terms
it lays on one from its own product since 10 December 2026 (`lab/worldlab/curved_air.py`, `ledger`). PlaSim's presets
of `gamma` at T42 and of the shallow convection at five levels follow the count, so the writer refuses a generated
set there unless the run states `switches.level_presets = "by_count"` (10 December 2026, for the finer-grid test). The lab has run no climate on a generated set; the Earth control's test of one is ahead.

**Improvement.** A study's heights for each world from its own boxes, or a rule that places them from the boundary
layer's depth; the Earth control's test; the calibrations fitted on each set in stage 5; and more levels about the
tropopause, where the top three layers stay Earth's (below).

## Calibrations

### Rayleigh, water continuum and near-infrared water (patches 01 and 05, `TH2OC`)

**What they correct.** Unmodified, PlaSim on a warm, moist lunar column (310 K, 450 kg/m² of vapour)
reflected 0.203 of the clear-sky sunlight against line-by-line's 0.248 and emitted 12 ± 2 W/m² too
little: about 26 W/m² of spurious heating, which carried the uncalibrated design case past 310 K.
ExoPlaSim derives its Rayleigh coefficient from the spectrum normalised to a 5,772 K blackbody's
ultraviolet (0.21 for the filtered Sun); PlaSim's Rayleigh reflectance is an Earth fit compounded by the
column-mass ratio and applied in the lowest layer only; Lacis and Hansen's water absorptivity, fitted to
Earth's water paths, levels off toward half the sunlight and absorbed too little over the Moon's paths,
several times Earth's.

**Values.** `RAYSCALE` 1.8 → 2.215 → 2.237; `TH2OC` 0.024 → 0.004; `SWH2OSCALE` 1.356 → 1.292, refitted
with the slant factors and the gas bands. On the design case's own output the clear air takes
line-by-line's share within 0.6 points rms on 11 new columns; refitted with the bands the daily-mean
split holds within 0.014 points on average and 0.24 rms.

**Limits.** Each is one scalar fitted on the Moon's design columns: valid near this column mass, water
range, spectrum and surface. A larger absorptivity carried over best of three forms tried to columns
the fit did not see (a 303 K column 0.7 points short against 9.7 before; a cooler one 0.2 short). By
layer about 2 W/m² of water's sunlight still lands at 35–66 km in place of 66–85 km and the lowest 7 km,
worth 0.19 K of ground in the column; a pressure exponent on the water path makes the layers worse.

### Longwave by height (patch 09, `NLWCORR`)

**What it corrects.** PlaSim's broadband longwave (Sasamori's absorptivities, its continuum fitted to
the outgoing longwave alone) cools the Moon's moist, massive lower air too much and its upper air too
little: against the correlated-k model on about 2,100 cloud-free 3-day-mean columns, −9.7, −11.9 W/m² in
the lowest two layers (−16 over the sea) and +9.7, +12.0 W/m² in the top two. Refitting PlaSim's own
continuum or path exponents cannot move the cooling by height.

**Repair and correctness.** An extra escape to space for each layer and the ground, over land and over
sea, at reference temperatures and scaled with temperature to the fourth power, the top layer carrying
the outgoing longwave to correlated-k's. The offline copy reproduces PlaSim's heating within 0.01 K a
day; the correction removes every layer's mean error, leaving 1–5 W/m² column to column and within
2.5 W/m² in every band of latitude; in the GCM the patch reproduces the copy within 0.02 K a day.

**Sensitivity and limits.** With ice optics the 20-year test settles near 307 K, 11.5 K above the design
case, with cloud cover from 20% to 38% of the sky, most of the gain in the high layers (the 81–107 km layer from
5.6% to 27% in the check year; corrected 2026-10-17 from "high cloud from 20% to about 40%"). The correction was fitted at 295 K on clear
columns and scales with temperature alone, so water vapour, which doubles at the settled state (a global
mean of 170 kg/m² in the design case against 348 kg/m² in the test, years 15–19 of each, read from
their output on 2026-10-17), stays outside it. The 307 K state is therefore a
sensitivity of the model to its longwave's vertical placement, conditional on a correction used beyond
its fit.

**At the settled state, in Terluna.** Checked near 301 K, the 295 K fit leaves layers up to 5.9 W/m² off over land
and 6.8 over the sea at 301.2 K, and 4.2–7.6 W/m² in the worst layers at 302.5 K; a refit on 301 K columns holds
within 0.3 W/m² there (Terluna `domain/climate` 6fb0958). Each fit is tied to its state, level set and convection
scheme: on Terluna's settled 301 K design years the refit holds within 1.9–2.65 W/m² by layer against Terluna's
2.5 W/m² rule (8641746), the Betts–Miller scheme's climate leaves it 3.38 W/m² off (5578b55), and carried onto 14 or
15 levels it leaves 6.4–8.8 W/m², so runs on those sets take a refit on their own columns (6c78965, 805691b,
00da68d, 3fd43d5). With the 301 K refit, rebuilt lakes and the curved air rebuilt on a 301 K column, Terluna's design case
holds 301 K at a sunlight scale of 0.897, where the design case here took 0.970 for 295 K (8641746, b73fa08).

**The lab's fit tool (December 2026).** `python/climate/gcm/longwave_fit.py` fits the table in the lab, with the
copy of `lwr`, the reader of a run's state and the reference column beside it (`plasim_longwave.py`,
`longwave_state.py`, `longwave_reference.py`). A layer's error is the copy's flux converging in the layer less the
correlated-k model's on the reference column, and each term is the area-weighted mean error over land or over sea
divided by the mean of (T/T_ref)ⁿ, which removes each mean error as `lw_correction` applies the table under the
exponent n, 4 where none is stated and from 0 to 4 with patch 27 of the series (`--exponent`). The ground
takes its own term, or its error joins the lowest layer's: the two sum to the net flux at the lowest layer's top,
which the reference's flux at the ground leaves untouched, so that second table takes nothing from the reference
at the ground and still brings the outgoing infrared to the reference's. On six lunar columns the scheme stands
about as far below its line-by-line model at the lowest layer's top as at the ground, 1.4 to 2.0 and 1.3 to 1.8
W/m², so the second table holds that offset in its lowest layer where the first holds it at the ground
(`notes/reference_radiation.md`, "The reference on a column of the GCM"). The method departs from Terluna's routine
in seven places, which the module states with their reasons: the reference column's lay-out; the mean-removing
form of each term; the ground's share, which Terluna's routine passed to the top layer; flux convergence where
Terluna differenced heating rates through two heat capacities; `lwr`'s emissivity in the reference; columns at
single steps whose humidity is the step's own, weighted by area, where Terluna's were cloud-free 3-day means of the
held humidity (defect A10); and residuals on a held-out half and by band of latitude. The product states the level
set, the state fitted on, the lay-out, the reference's identity and the inputs' hashes, and its `calibration` is
what the lab's writer takes. Reproduction (`lab/validation/longwave_fit_tool.json`): on the 60 records of the
lab's Earth fit the tool returns each of that table's 22 terms within 0.0004 W/m², and on the 2,083 lunar
columns of the lab's lay-out reading its errors by layer under the power lay-out within 0.005 W/m². A table of
either kind is a calculation until a run reads it.

**The exponent of the rows (patch 27, `NLWCEXP`, December 2026).** Patch 09 scales each row with its layer's
temperature to the fourth power. Read on three lunar states of one configuration, a table of that form fitted on one
state leaves 5.7 to 15.4 W/m² in the mean at the top of the other two, where rows fitted on that state and held fixed
leave 0.02 to 1.91 W/m² (`lab/design/gap_series.md`, section 25; a calculation on stored columns, with no run under
fixed rows). Patch 27 reads the power from the namelist, an integer from 0 to 4 and 4 by default, so that one build
runs either form: at 0 each layer and the ground send the row `lwcorr.dat` states at every temperature. `twilight_lw`
keeps its fourth power. In the lab the exponent is a field of the longwave calibration, which the fit tool's product
states and the writer turns into `NLWCEXP` where it differs from 4; at 4 the writer adds no entry, so the files of
every earlier run stay as they were. Correctness: compiled alone under ExoPlaSim's flags, the patched routine at the
default returns the routine before it digit for digit in double and in single precision, and at each exponent what the
off-line copy forms (`python/climate/tests/test_longwave_exponent.py`); in the model, Earth's control with the
correction on runs byte for byte under the builds of 26 and 27 patches, unstated and at a stated 4, and under rows
held fixed a step's net infrared at the top stands below the uncorrected step's by each column's rows' sum within
0.001 W/m² (`lab/tests/test_longwave_exponent.py`). On the compute machine the build of 27 patches returns the first
year of the refit run and of Earth's control under its table byte for byte, each stored from a build of 23 patches,
and a lunar year at `NLWCEXP = 0` stands within 0.004 W/m² of the off-line copy in the mean on its 60 own-step
snapshots, where the copy under the fourth power stands 4.6 W/m² away (`lab/validation/longwave_exponent_patch.json`).
Limits: one exponent for every layer and the ground; by layer neither form held within 2.5 W/m² across those three
states; and what rows held fixed do to the upper air and the cloud in a run is unread (`models/exoplasim/README.md`,
"The longwave correction's exponent (patch 27)").

**Improvement, in order.** (1) Refit for each state, level set and convection scheme, as Terluna now does;
(2) carry humidity in the correction; (3) replace Sasamori's scheme with a reduced correlated-k scheme
built from the same spectroscopy.

### The cold cloud's factors (patch 26, `ZICEWF`, `ZICERF`)

**What it calibrates.** For cloud colder than `TICEOPT` the ice optics take two things that hold Earth's gravity:
PlaSim's cloud water, which under `earth_path` gives each pressure Earth's in-cloud path (patch 02), and
Kristjánsson and Mitchell's radius, measured in Earth's cirrus (patch 10). At a sixth of Earth's gravity a layer of
the same pressure thickness holds six times the mass above each square metre and is six times as deep, and its
crystals fall more slowly, so the same ascent leaves more ice aloft, in larger crystals. Patch 26 multiplies that
water path and that radius by a factor on each level, 1 by default, in the shortwave and the longwave routine of
the ice optics alike. The factors reach the radiation alone: the cloud's water, its cover, which PlaSim diagnoses
from the humidity, and the rain stay as they were.

**The factors.** They are Terluna's (`domain/climate` f9994921, its `climate/gcm/cold_cloud.py`): for each of the
top three layers, the in-cloud ice path and the effective radius of a slab of air that rises through the layer at
the Moon's gravity, over those of the same slab at Earth's, at one pressure velocity and one depth in pressure, with
homogeneous freezing on a haze of fixed number, growth by deposition and fall-out. Made on the mean column of
`A28R_301k_s0897`, a ten-level run near 301 K, they are 6.09, 36.6 and 42.1 on the water path and 1.00, 1.68 and
1.60 on the radius, from the top down. The top layer's is the gravity ratio, since neither world's slab loses its
ice there; in the two layers below Earth's slab loses 97–98% of its ice to fall-out and the Moon's 30% and 92%.
Across slabs of 2 to 8 kPa, pressure velocities within a factor of three of the central one, deposition
coefficients of 0.1 to 1 and a fifth to five times the haze, the two lower layers' water factors range over 12.8
to 52.8 and 36.2 to 55.3 and their radius factors over 0.98 to 3.05 and 1.44 to 1.79. The lab takes the factors as
a calibration that states its layers (`worldlab.exoplasim.ColdCloud`), reads Terluna's product for them, and lays
them on a run whose top half levels are the product's within 10⁻⁵ in sigma; Terluna's fifteen levels keep the
released model's six upper half levels, so the three layers are the same in both sets
(`models/exoplasim/README.md`, "The cold cloud's factors (patch 26)").

**Correctness.** Identity: with the factors unstated or stated as 1 on every level, the build of 26 patches runs
Earth's control with the ice optics on byte for byte as the build of 25 (`lab/tests/test_cold_cloud_factors.py`),
and on the Open Moon, from Terluna's year-49 state, a model year with the factors off gives the output and the
restart of the twin runs' baseline year on the build of 23 (`lab/validation/cold_cloud_factors.json`). Arithmetic:
the patched longwave statement returns the emissivities that Terluna's product states for its three layers with
and without its factors, 0.584 to 0.995, 0.266 to 0.999 and 0.296 to 1.000
(`python/climate/tests/test_cold_cloud_factors.py`).
Path: a thicker cloud of larger crystals on every level lowers both the sunlight the air takes in and the infrared
it sends to space in a two-day run.

**Sensitivity and limits.** On the Open Moon, from Terluna's year-49 state by the twin runs' recipe, twenty model
years with Terluna's six values held Terluna's climate where the same run without them, the twin runs' `base`,
warmed away from it (`lab/validation/cold_cloud_factors.json`, rules fixed before any run). Over years 16 to 20
the surface stood at 301.26 K against `base`'s 304.88 K, 3.62 K cooler against a year-to-year spread of 0.10 K, with
22% less rain (2.017 against 2.578 mm/day), a cover of 0.363 against 0.457 and 295.9 against 395.7 kg/m² of
vapour; the net radiation at the top was −0.20 W/m² and the surface changed +0.03 K across those years, so the run
has levelled, 0.36 K above Terluna's years 45 to 49 (300.90 K, 1.944 mm/day, 0.378, 292.2 kg/m²). The factors
therefore carry 91% of the distance between `base` and Terluna's design run in the surface temperature, 3.85 K of
the 4.21 K that `base` reached by its years 26 to 30, and 89% of the rain's. The thicker ice reflects and traps:
the air absorbs 25 W/m² less sunlight and sends 25 W/m² less infrared to space, and the cover of the second level
stands at 14% of the sky against 30%, the fall Terluna's own run showed there. That response of the cover, which
PlaSim diagnoses from the humidity and which a lasting ice cloud would outlast, is the part of its run that Terluna
judges least certain, and the lab's run inherits it. The factors are Terluna's central values for the Moon's
gravity and air, three layers and the mean column of one ten-level run near 301 K, with wide ranges in the two
lower layers; another world, level set, top or state takes factors made again. The remaining 0.36 K was left
unseparated among Terluna's snow edits and its depth test in pascals, which the series still lacks, and the known
differences of the lab's inputs, a sunlight at the top 0.070% above Terluna's among them.

**Improvement, in order.** (1) Make the factors for each level set, state and world on the lab's own columns, which
needs Terluna's slab model of cirrus in the lab (stage 5); (2) give the cover of a layer of lasting ice a rule of
its own, since the cover's response is the part of its run that Terluna judges least certain; (3) carry cloud ice
as a prognostic quantity with its own fall speed, which would replace the diagnosed water and both factors.

## Capability

### Infrared from space (patch 06)

Identity: at zero the patched build repeats the unpatched one exactly (`A28_cal_control_patched`). The
flux enters as broadband downward longwave at the top and is carried down with PlaSim's broadband
transmissivities, so its spectrum is ignored; about 4% of the ring fleet's glow reaches the ground and
the dimming that offsets it is 0.71 of its watts on the earlier radiation, about 0.59 on the corrected
radiation. The same hook carries any infrared source above the air: a host planet's glow for a moon.

### The wind at 10 m (patch 17, `NWIND10`)

**What PlaSim wrote.** The released model writes no wind below its lowest full level, whose height in metres follows
the scale height: about 0.15 km on Earth's ten levels and 0.9 km in the Open Moon's air. ExoPlaSim's postprocessor
names codes 165 and 166 the wind at 10 m, `uas` and `vas`, and leaves both out of a file that asks for them, since
PlaSim writes neither. A wind near the ground read from the released output is the lowest level's, and Terluna's lake
studies brought it down a neutral log profile from about 0.9 km.

**What the patch adds.** With `NWIND10` 1, `surflx` brings the lowest level's wind down Geleyn's (1988) profile
through the lowest layer, from the drag it has just computed: the log law in neutral air, less of the wind in stable
air and more in unstable air, the factor held between 0 and 1. The profile takes whichever drag the surface transfer
uses, PlaSim's, the gust's or the similarity's, on that drag's roughness, and the output writes its means since the
last output as codes 165 and 166. The statements are Terluna's (`domain/climate` `4318bf67`), but for two choices of
the lab's: the wind is computed in a loop of its own after the transfer's, and over ice-free water under the
similarity the profile takes the similarity's roughness, where Terluna's takes PlaSim's, on which the wind at 10 m
runs 5.4% stronger at 2 m/s in neutral air on the Moon's fifteen levels and 6.8% on Earth's ten
([../models/exoplasim/README.md](../models/exoplasim/README.md), patch 17).
Nothing in it is the Moon's: the lowest level's height, the drag and the roughness are the run's own at each step.

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | On Earth's control over 96 steps the build of patches 01–17 with `NWIND10` unstated or 0 gives the output and restart of the build of patches 01–16 byte for byte; with `NWIND10` 1 the restart stays byte for byte, under PlaSim's transfer and under the gust with the similarity, and the output gains codes 165 and 166 after each 2 m temperature, every other record byte for byte; `surflx` alone prints the transfer's digits of the series before the patch with the switch at 0 and 1, under ExoPlaSim's flags and under `-O3 -march=native` | `lab/tests/test_builds.py`; `python/climate/tests/test_wind_10m.py` |
| Reproduction | `surflx` from the patched source gives the wind of the Python copy in the test to 10⁻¹⁰ at the Moon's gravity and Earth's, under each surface transfer, over sea, land and sea ice; the copy gives the log law in neutral air, the lowest level's wind at its height, and Terluna's recorded factors of 0.72, 0.51 and 0.88 at 885 m; with the similarity settled in neutral air the wind follows the similarity's log law | `python/climate/tests/test_wind_10m.py` |
| Reproduction, single scratch runs of 16 November 2026 | Fifteen wrong statements put one at a time into the patch each failed the harness's tests, one of them after the test of the output's lines was tightened; with Terluna's three lines in place of the lab's, the harness printed every digit of the lab's wind on every column off the similarity's ice-free water | `models/exoplasim/README.md` |
| Terluna's runs with its own edits | A month from one restart gave a wind at 10 m of 1.24 m/s on fifteen levels and 1.17 m/s on fourteen, whose lowest level stands three times as high; two years gave 1.28 and 1.19 m/s | Terluna `climate/gcm/README.md` at `39c5ee04` |

**Limits.** Geleyn derived the profile for a layer of constant flux, so it is faithful where the lowest level stands
in the lowest tenth of the boundary layer: under a layer 1.5 km deep for Earth's ten levels, 3 km for Terluna's
lunar fifteen and 9 km for the Open Moon's released ten, where the registry's B31 warns. Under shallower layers the
profile interpolates between the drag at the ground and the wind at the lowest level. The means are means of the
components. The sums stay outside the restart, so a segment that starts between outputs averages its first wind over
its own steps. The roughness takes PlaSim's Earth values, Charnock's 0.018 and a floor over the sea and 2 m over
land (defect log B41), and over land 10 m stands five roughness lengths up. The snapshot and high-cadence files carry
no wind at 10 m.

### Simplified Betts–Miller convection (patches 18 to 20, `NPRC` 2)

**What PlaSim offered.** ExoPlaSim compiles one deep convection, Kuo's scheme, which its namelist switches on or off
(`NPRC` 1 or 0) and which rains a column's moisture supply wherever an undiluted surface parcel is buoyant (defect log
B29). Its archive also holds PlaSim's rainmod of 2002 with the full Betts–Miller scheme, which ExoPlaSim's makefile
leaves out.

**What the patches add.** Frierson's (2007) simplified Betts–Miller scheme as Terluna's design runs compiled and set
it, behind `NPRC` 2: where a parcel lifted from the lowest level is buoyant, the column's temperature and vapour relax
over `TAU_BM` toward the parcel's temperature and `RH_BM` of its saturation, the rain is the vapour the column loses,
and one heating through the convecting layers keeps the column's moist enthalpy; a column too dry to rain, or held
back by its inhibition, takes PlaSim's shallow scheme (patch 18). Patch 19 adds the IFS's cloud-depth test, which hands
a cloud thinner than a share of the column's surface pressure to the shallow scheme, with the parcel's mixing taken in
steps within each layer; patch 20 adds the shallow cap, which holds the tops the scheme hands the shallow scheme
within that share of their base in place of PlaSim's 700 hPa (defect log B34). The statements are Terluna's
(`domain/climate` at `39c5ee04`), its depth test in Pa carried here as a share of each column's surface pressure.
The scheme writes its rain by level and its cloud layers where Kuo's scheme writes them, so patch 14's drops and
`mkclouds` take them unchanged. Nothing in the patches is the Moon's: the scheme takes the run's gravity, levels and
surface pressure; its relaxation time and reference humidity are Frierson's values for Earth and the writer's depth
the IFS's 200 hPa over Earth's surface pressure (defect log B39, B42). The writer keeps Kuo's scheme by default
(`switches.convection`) and offers the relaxation time by rule 9's similarity as a stated option, 12.25 h for the
Open Moon at 295 K ([../models/exoplasim/README.md](../models/exoplasim/README.md), patches 18 to 20).

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | On Earth's control over 96 steps the whole series' build under Kuo's scheme gives the output and restart of the build of patches 01–17 byte for byte, with `NPRC` unstated and stated as 1; under the scheme, patches 19 and 20 at their defaults give those of the builds before them; `mksbm` and `mkshallow` alone print the digits of the routines before each patch at its defaults, under ExoPlaSim's flags and under `-O3 -march=native` | `lab/tests/test_builds.py`; `python/climate/tests/test_betts_miller.py` |
| Reproduction | `mksbm` gives the tendencies, rain, cloud layers and shallow tops of a Python copy of Frierson's scheme to 10⁻¹⁰ on Earth-like and lunar columns of every decision; on deep columns it relaxes over τ toward the references, rains the vapour the column loses and keeps the moist enthalpy to 10⁻¹²; the depth test turns a cloud shallow at its share of the surface pressure, the inhibition limit at the column's inhibition, and the cap's top follows the share; through patch 14's `mkrain` the scheme's rain by level gives the evaporation of patch 14's Python copy to 10⁻¹⁰ | `python/climate/tests/test_betts_miller.py` |
| Reproduction, single scratch runs of 17 November 2026 | Fourteen wrong statements put one at a time into the patches each failed the tests; a fifteenth, the inhibition counted from the level of free convection, changes nothing | `models/exoplasim/README.md` |
| Reproduction against Terluna's code | Compiled into one program with the routines of Terluna's design build, read under their hash from its research drive, the lab's routines print every digit of Terluna's at both gravities and four surface pressures, the share set to 20,000 Pa at the column's surface pressure | `python/climate/tests/test_betts_miller.py` |
| Sensitivity, in the lab's tests | The scheme changes Earth's control over two days against Kuo's, the depth test changes it again, the rain's drops change its convective rain and state, and the cap changes the state | `lab/tests/test_builds.py` |
| Sensitivity, in Terluna's runs with its own edits | On ten levels the scheme at Frierson's settings settled 1.2 K warmer than Kuo's 298.4 K and cut the Near-side Sea's rain after midnight from 2.93 to 1.45 mm/day, against CM1's 0.17; the depth test cut it by a further quarter; on fourteen levels the cap moved the global ground under 0.05 K; no setting matched CM1's rain by time of day at both sites | Terluna `climate/gcm/README.md` at `39c5ee04` |

**Limits.** The scheme relaxes the whole column toward an undiluted parcel's adiabat at the design settings, where
CM1's mixing updrafts hold the Moon's upper air 3.0–6.3 K below it, and Terluna's closures, which change the
reference, passed none of its tests. One relaxation time, reference humidity and depth serve every column, each
Earth's value by default, and the similarity that scales the time is untested on the scheme. The Earth control's test
and the gap's runs (`PLAN.md`, blocks 3 and 4) are still to come, and until then the writer keeps Kuo's scheme.

### A column of PlaSim's physics and its forcing (patch 21, `NCOLFORCE`, `NCOLDUMP`; `plasim_column.py`)

**What it is.** Patch 21 writes, at each output, the dynamics' tendencies of temperature, vapour, the winds and the
surface pressure's log over the window since the last output, the storage of the state the physics sees less the
physics' tendencies summed over the window's steps, beside that state, and over a run's first steps the physics'
inputs and outputs at every grid point. The column compiles PlaSim's own physics from the lab's series for one row of
the GCM's grid, starts from the GCM's restart and state through PlaSim's own `prolog`, and steps the row's grid points
through the physics in `gridpointd`'s order, given the GCM's state each step or forced by the patch's windows. Four of
PlaSim's routines give way to the driver's (`master`, `mkdqtgp`, `makeareas`, `oroini`); everything else is the
GCM's code ([../models/exoplasim/README.md](../models/exoplasim/README.md), "The forcing of a column and the column of
PlaSim's physics").

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | On Earth's control over 96 steps the whole series' build gives the output and restart of the build of patches 01–20 byte for byte, with the entries unstated and stated as 0; with `NCOLFORCE` 1 the restart stays byte for byte and the output gains codes 241–250 alone; with `NCOLDUMP` the output and restart stay byte for byte | `lab/tests/test_plasim_column.py` |
| Reproduction | Each window's written tendencies equal the dump's storage less its physics within 2 × 10⁻⁶ of their scale, and its written state the dump's in single precision; given the GCM's state each step, the column gives every field of the GCM's physics bit for bit at rows from pole to pole, on Earth's control under Kuo's scheme and on the Open Moon with every switch of the series on; forced by windows of one step, it retraces the GCM's states within 10⁻⁵ K and 10⁻⁸ kg/kg | `lab/tests/test_plasim_column.py` |
| Replay, test runs of 18 November 2026 under rules fixed beforehand | The Open Moon's frozen first lunar day at the Near-side Sea: PASS, every quarter within 0.2 K and 0.01 g/kg; Earth's warm pool over a month: FAIL, the column's lowest level 1.8 g/kg moister and its θe_B 6 K higher, its rain a third less, after it left the GCM 6–11 days in | `lab/validation/column_replay.json`; the README |

**Limits.** A column forced by one trajectory of the GCM keeps that trajectory's dynamics whatever its own physics
does, so at a convecting point it follows the GCM for days and then settles into a state of its own; the mixing tests
of 30 November 2026 kept within the one warm lunar day that the replay holds under 2.5 h windows. Work PlaSim does
across processes covers the row. The column's physics acts over the full step where the GCM's acts over
`sidereal_day/ntspd` of it (below), so a change of physics weighs about 9% more in the column on the Moon than in the
GCM, unless the GCM steps its dynamics by the physics' step (patch 22), as the column then does too. The checks are
test runs from cold starts and, since 29 November 2026, the warm lunar day of the column's forcing run.

**PlaSim's two clocks.** The spectral model scales its time by `ww`, 2π over the sidereal day (`readnl`), and steps
it by `delt` = 2π/`ntspd`, `ntspd` the steps in a solar day, so that each step advances the dynamics and applies the
physics' tendencies, divided by `ww` in `gridpointd`, over `sidereal_day/ntspd` seconds. The physics computes those
tendencies, the surface modules integrate their fluxes and the Sun's clock of patch 04 turns over `deltsec`, the
1,800 s of `MPSTEP`. The two agree within 0.27% on Earth's control, whose `readnl` sets the sidereal day to 364/365 of
86,400 s, and differ by 8.3% on the Moon, whose 1,430 steps a model day span a solar day of 2,575,191 s against a
sidereal day of 2,360,592 s: every step, the atmosphere's dynamics and its share of the physics advance 1,651 s while
the ground, the slab sea and the Sun advance 1,800 s. Defect log A14 records it, and patch 22 (below) steps the
dynamics by the physics' step where a run asks.

### The dynamics on the physics' step (patch 22, `NDYNSTEP`)

**What it repairs.** PlaSim's dynamics, and the physics' tendencies they carry, advance `sidereal_day/ntspd`
seconds in each step in which the physics, the land, the sea ice, the slab sea and the Sun's clock advance `deltsec`
(defect log A14). With `NDYNSTEP` 1 in `plasim_nl` the dynamics step by `ww` × `deltsec`, the step that PlaSim's own
declaration of `delt` names, so that the physics' tendencies act over the time the physics computed them for and
the air's frame turns once a sidereal day by the Sun's clock, where under PlaSim's step it turns once a solar day. The
lab's writer sets it through `switches.dynamics_step`, PlaSim's step by default, and registry entry A14 warns where a
run keeps a step that departs more than 1% from the physics' (proposed). The departure is 0.27% short on Earth's
control, 8.3% short on the Moon and 0.50% long on Mars, where `ntspd` rounds the solar day's steps down.

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | At the default, Earth's control over 96 steps and, in test runs of 29 November 2026, over three days and the Open Moon over one model day give the output and restart of the series of 21 byte for byte | `lab/tests/test_dynamics_step.py`; `lab/validation/dynamics_step.json` |
| Reproduction | Read from the humidity fixer's hand-off in the model's dump, the air advances 1,800.000 s a step with the fix and 1,795.068 s (Earth) or 1,650.763 s (the Moon) under PlaSim's step, within 3 × 10⁻¹⁰ at tens of thousands of level-points; read from the slab sea, Earth's ground advances 1,800.000 s under both; the column, given the GCM's step, gives the GCM's physics bit for bit | `lab/tests/test_dynamics_step.py`, `lab/tests/test_plasim_column.py`; `lab/validation/dynamics_step.json` |
| Stability, test runs | With the fix, 30 days of Earth's control and two model days of the Moon from cold starts ran with finite last outputs and winds at 44% and 60% of the advective limit | `lab/validation/dynamics_step.json` |

**Limits.** The fix's effect on a climate is unmeasured. The diffusion's, friction's, cooling's and sponge's time
scales keep PlaSim's units of rotation under this patch, a time τ standing for τ × `sidereal_day`/`day_24hr` of the
dynamics' seconds, 27.3 τ on the Moon, under either step; patch 23 (below) converts them with the sidereal day where
a run asks. A run restarted with the entry changed joins two time levels a step of the old length apart in its first
leapfrog step.

**Room for improvement.** The twin runs of 30 November 2026 sized the fix on the Open Moon
(`lab/validation/twin_runs_a14_a15.json`): 0.53 K cooler than the baseline over years 6 to 10 of ten, with the rain
within the noise. Its default is the author's decision, and a pair run to balance would give the settled difference,
which ten years left unread.

### The damping times at their stated lengths (patch 23, `NDAMPTIME`)

**What it repairs.** PlaSim turns each time of its horizontal diffusion, Rayleigh friction, Newtonian cooling and
top sponge into a rate of its scaled time with the 24-hour day, `day_24hr`/(2π τ), while the scaled time's day is the
sidereal day, so a stated τ acts over τ × `sidereal_day`/`day_24hr` (defect log A15): 0.27% short on Earth's control,
2.6% long on Mars and 27.3 times τ on the Moon, where the diffusion's 5.6 days for temperature at T21's smallest
scale act over 153 and the friction's 20 and 100 days on the top two levels over 546 and 2,732. With `NDAMPTIME` 1 in
`plasim_nl` each of the seven conversions takes the sidereal day and each time acts over its stated length. The
lab's writer sets it through `switches.damping_times`, PlaSim's conversion by default, and registry entry A15 warns
where a run keeps a conversion under which a time acts more than 10% from its statement (proposed).

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | At the default, Earth's control over 96 steps and, in test runs of 30 November 2026, over three days and the Open Moon over one model day give the output and restart of the series of 22 byte for byte | `lab/tests/test_damping_times.py`; `lab/validation/damping_times.json` |
| Reproduction | The days over which each of the seven rates acts, printed by the model from the rates as converted, equal the stated days with the switch and the stated days times `sidereal_day`/`day_24hr` without, to the six digits of each line, on Earth's control and the Open Moon; PlaSim's own line of the diffusion coefficient changes by the same ratio, to its four digits | `lab/tests/test_damping_times.py`; `lab/validation/damping_times.json` |
| Stability, test runs | With the switch, 30 days of Earth's control and two model days of the Moon from cold starts ran with finite last outputs and winds at 43% and 59% of the advective limit, and the Moon with patch 22's step as well at 73% | `lab/validation/damping_times.json` |

**Limits.** The fix's effect on a climate is unmeasured, and on the Moon it strengthens the diffusion and the top
levels' friction 27.3 times at once. The times themselves stay PlaSim's values for Earth's T21 (defect log B36). By
the ground's and the Sun's clock a stated time still runs 9.0% long on the Moon under PlaSim's step of the dynamics,
which patch 22's switch removes. The nudging time of the top level's temperature, `tnudget` in miscmod.f90, counts
its days as sidereal days by another form and stays as it is: the lab's writer states no entry of miscmod's, and
Terluna's turned design run none. The tests ran under gfortran 13.3.0 alone.

**The column of PlaSim's physics** takes no counterpart: it computes the physics alone, and the damping reaches it
inside the dynamics' tendencies of patch 21's forcing, whichever conversion the GCM ran with.

**Room for improvement.** The twin runs of 30 November 2026, their follow-up and a candidate run beside an Earth control
sized the fix, separated its parts, carried it to year 30, swept the times and read the spectra
(`lab/validation/twin_runs_a14_a15.json`, `twin_runs_a15_followup.json`, `twin_runs_a15_candidate.json`): three quarters
of the fix's cooling comes through the top levels' friction, the climate follows the damping through the whole range
between PlaSim's conversion and the stated times, and the Earth control's spectra place the diffusion at its stated
times, acting as stated. What remains: choose the friction's levels and times for a level set whose second level lies in
the jet, where PlaSim's preset meant the top of a ten-level model, or leave it out; firm the Earth control's reading
with a settled control and a second resolution; decide the default (B36); and lock the design climate again under the
damping chosen.

### The nonlocal boundary layer (patch 24, `NPBL`)

**What it adds.** PlaSim's vertical diffusion is local, so where the air is stable its diffusivity stays small under
any mixing length, and the Open Moon's sea column keeps a lowest level far moister than the air above it (defect log
B32). With `NPBL` 1 in `fluxmod_nl`, `vdiff` runs Terluna's nonlocal boundary layer beneath its own diffusion:
Holtslag and Boville's (1993) profile as CAM3 describes it, with the explicit entrainment flux of Hong, Noh and
Dudhia (2006). The layer's depth comes from the bulk Richardson number, the diffusivity inside it is the larger of
the profile's and the local one, and a countergradient flux and an entrainment flux at the depth enter as an explicit
step ahead of the implicit solve; `NPBLCG` and `NPBLENT`, the lab's, take those two fluxes off one at a time. The
lab's writer sets it through `switches.boundary_layer`, PlaSim's diffusion alone by default, and the registry's
`exoplasim-nonlocal-layer-constants` warns where a run takes the scheme more than 10% from Earth's gravity
(proposed).

**Correctness.** By evidence state:

| Evidence | What it shows | Where |
|---|---|---|
| Identity | At the default, Earth's control over 96 steps gives the output and restart of the series of 23 byte for byte, and `vdiff` alone prints every digit of the series before on 24 columns; the unchanged column on the series of 24 returns the stored replay's output of 29 November to the byte | `lab/tests/test_boundary_layer.py`; `python/climate/tests/test_pbl_fortran.py`; `lab/validation/column_nonlocal.json` |
| Reproduction | The patch's `vdiff`, compiled alone, gives the Python copy's tendencies and the scheme's record to 10⁻¹⁰ on 24 lunar and Earth-like columns at two mixing lengths and five settings of the switches; the copy returns every number of Terluna's module at 0800daaf to the bit on Terluna's own test columns; the column of PlaSim's physics gives the GCM's physics with the scheme bit for bit | `python/climate/tests/test_pbl_fortran.py`, `test_pbl_scheme.py`; `PROVENANCE.md`; `lab/tests/test_boundary_layer.py` |
| Conservation and limits | The column's sums of σ-thickness times temperature, vapour and wind stay to 10⁻¹² of their content with the scheme whole and without each part; the scales and the profile reach their forms in free convection, with shear, in neutral and in stable air; above the depth the diffusivities are PlaSim's own; on one column in σ the depth goes as 1/g and the velocity scales keep their values | the same two test files |
| Sensitivity, in a column under one-way forcing | Over the warm lunar day at the turned sea site, every variant of the scheme closes more than half of the night's gap to Terluna's turned CM1 box in the vapour's fall from 0.3 to 6.3 km and in the lowest level's excess, the scheme whole 85% and 90%; by day the scheme carries both measures past that box's, the morning's lowest level 2.8 g/kg drier than CM1's, and leaves seven of the replay check's fourteen day quantities outside their tolerances; the convection scheme fires in none of the variants' evenings | `lab/validation/column_nonlocal.json` |
| Sensitivity, in the GCM | Over years 6 to 10 of ten model years beside a baseline from one restart, the scheme leaves the global surface temperature, the net radiation at the top and the column vapour within the baseline's noise and raises the cloud cover by 0.016; at the turned sea site it closes 71% and 63% of the night's gap to Terluna's turned CM1 box in the vapour's fall and the lowest level's excess, without the column's morning drying; the mixed layer stands 1.0 to 2.1 km deeper than that box's in every quarter, B_L moves by 0.9 K of 12 K, and a land site's afternoon rain halves; a model year at the default reproduces the build of 23 patches byte for byte, and the column returns the GCM's physics with the scheme bit for bit over a lunar day at eight rows | `lab/validation/gcm_nonlocal.json` |

**Limits.** The column keeps the GCM's dynamics, at one site over one lunar day, and the land site's unchanged
column left the GCM beyond the replay's tolerances. The GCM pair is one restart and ten years, with neither run at
balance, under PlaSim's conversion of the damping times, which the twin runs left an open question (A15). In the
column the day's overshoot follows the grid as well as the scheme: the depth, a median 2.6–2.8 km
by day against CM1's 1.7–1.9 km, takes in the fifteen levels' interface at 1.8 km, above which one layer reaches
3.3 km. The eleven constants are Earth's, each a pure number with no test at another gravity. The scheme is driven
from the surface; a night layer mixed from its cloud's top, as Terluna reads CM1's deeper boxes, lies outside it.
The explicit step stayed resolved in the column, within 1.7% of a layer in a step at the 90th percentile and below a
whole layer at every step, and the code holds no bound of its own for vapour beyond the rule of the kept profile.

**The column of PlaSim's physics** runs the scheme as the GCM does, through the same `fluxstep`, and its driver
writes the scheme's record of each step to `column_pbl` from the common block the patch fills.

**Room for improvement.** Test a level set with more layers below 3 km, on which the day's depth falls between
interfaces; weigh a rule that tops the day's layer lower, since the coupled run's layer stands 1.0 to 2.1 km above
CM1's, and a term driven from the cloud's top for the night layers that stand uniform past 6 km; run the pair under
the damping the Moon is given once A15 is settled, and to balance; and carry the scheme's depth to the output as a
field of its own, which the GCM run read through a dump of one lunar day.

## Settings and inputs

- **Whole model days** (`runsteps` 17,160): before 2026-09-29 each year ran 17,280 steps and the output
  means slipped 120 steps against the Sun each year. The orbit and seasons follow the sidereal year
  (`n_steps_per_year = sidereal_year / timestep`, plasim.f90 upstream 1354), so the shorter model year
  affects only output bookkeeping.
- **The spectrum's tail**: the first runs held the last measured flux constant past 2.7 µm, which put
  86% of the sunlight in the near-infrared band, an albedo of 0.14 and a Moon past 320 K; a 5,772 K tail
  matched at the spectrum's end fixed it, and the runner now stops if the split falls outside 0.3–0.7.
- **Radius convention**: ExoPlaSim multiplies the radius in Earth radii by 6,371,220 m; the runner
  divided by 6,371,000 m, so PlaSim's radius is 60 m (0.0035%) long. Negligible.
- **Placeholder land** (albedo 0.2, roughness 2 m, a 0.5 m bucket), a 50 m slab ocean without ocean heat
  transport, no ozone (the titania shield's design).
- **The humidity in the output**: in low-I/O mode with spectral humidity, `hus` holds the humidity at the end of
  the interval before each record, where the temperature, pressure, winds and fluxes beside it are means, and each
  year file's first record holds about 2% of the vapour. A reader takes each interval's mean as the average of a
  record and the next and leaves out each file's first and last records, Terluna's rule, which the lab's reader
  holds since 16 November 2026 (`python/climate/gcm/year_files.py`), every field read over the same records. The
  rule's average of an interval's two ends damps the humidity's daily harmonics by cos(x) where the true mean damps
  them by sin(x)/x, x half the interval's share of the day in radians: 0.951 against 0.984 for a tenth of the day,
  and for the fourth harmonic 0.31 against 0.76. The records read as means lag by half an interval, an error about
  ten times the rule's on a daily cosine (`python/climate/tests/test_year_files.py`). CM1's forcing from a GCM site
  reads the humidity by the rule and undoes its filter, cos(x), in its fits by local time
  (`python/climate/crm/gcm_site.py`), where Terluna's undoes it as a true mean (defect log A10); each further reader
  of `hus` takes the rule too. Terluna's switch `nhusmean`
  writes the true mean as a further field (defect log A10), the second half of the port, still to come; the reader
  keeps every record of a run that writes it. Upstream's open pull requests #53 and #54 state the
  fault and fix it, unmerged as of 2026-11-11; the lab's issue #71 of that day was closed as redundant with them
  (`models/exoplasim/upstream-held-humidity.md`).
- **The equinox's regression**: PlaSim holds the equinox at one place in the orbit, where the Moon's spin axis
  precesses with its orbit's node and carries the equinox once around the orbit in 18.6 years (defect log B45).
  Terluna's precession patch (`domain/climate` 39ac7f0c) counts the regression from a starting step; a branch from a
  precessing run inherits its parent's count, and started again at zero the equinox would have jumped back 189° in
  Terluna's first such branch (43b14b38). The port is patch 25 of the lab's series (`PRECYEARS`, `PRECSTEP0`;
  `switches.equinox`, `held` by default), in which the model carries the count through restarts and branches: it
  writes the step into each restart of a run whose equinox regresses and reads it from there, and a run that starts
  from a state without a count states its step (`models/exoplasim/README.md`, "The equinox's regression
  (patch 25)"). Over five model years on the Open Moon, beside a run that held the equinox, the regression left the
  global surface temperature and the rain within the noise, −0.006 K and −0.7%
  (`lab/validation/equinox_regression.json`); the poles' seasons, which it changes, are unread so far. The Moon's
  stated period, 6,798.38 days, is Terluna's and is the node's period against the moving equinox; PlaSim's sidereal
  year would call for the node's period against the stars, 6,793.48 days, and the difference, 0.26 days of the
  seasons' phase across a regression, was accepted on 30 November 2026.
- **The Sun's distance**: the set-up takes the Earth–Moon barycentre's orbit, so the Moon's monthly swing toward
  and away from the Sun is left out. That swing moves the sunlight ±0.51% in step with the lunar day, and the far
  side's noon receives 1.0% more than the near side's. The set-up states the choice, an idealisation of the scenario,
  and the lab offers the swing as an option (defect log C22).

## What stays Earth's in PlaSim

| Part | Consequence on the Moon | Route |
|---|---|---|
| Cloud cover from relative humidity, thresholds `max(0.85, σ, 1−σ)`, saturation over liquid at all temperatures | High cloud starts at 136–149% of ice saturation; cover 17–46% depending on settings; moves the Moon between about 289 and 297 K across tested settings | CRM-informed cover; saturation over ice below freezing |
| Earth's σ levels | The top three layers span 0–9, 9–20 and 20–32 kPa (above 107 km, 81–107 km, 63–81 km); each spans about 25 K and ice saturation changes 55-fold across the 81–107 km layer, where the coldest, most saturated air lies | More levels in the upper troposphere and tropopause region |
| Kuo-type deep convection (`nprc` 1), its parcel lifted undiluted from the surface | It rains a column's moisture supply, the surface's evaporation included, wherever the parcel is buoyant: over the Near-side Sea 2.9 mm/day after midnight under sinking air, where CM1's box rains 0.14–0.17 mm/day; it holds the upper air within 1.3 K of the undiluted adiabat, where CM1's mixing updrafts hold theirs 3.0–6.3 K below, and CM1's air at 42–56 km runs 7.7–10 K colder (Terluna `domain/climate` f07ad8d, 467a146) | A scheme fitted to CM1's mixing and timing: Terluna's simplified Betts–Miller (`nprc` 2) and mass-flux (`nprc` 3) schemes, behind PlaSim's own switch, the first in the lab's series as patches 18 to 20 (`switches.convection`, Kuo's by default); so far each setting misses CM1's rain by time of day at one site or both, and in single columns the mass-flux scheme goes deep on every step of the sea's night (6d0c707; defect log B29) |
| Rain evaporation by one constant (`gamma` 0.01 in `mkrain`), at the series' defaults | Falling rain evaporates a share of each layer's saturation deficit per step, with no drop size or fall speed: 29% of PlaSim's rain on the Moon, an ordinary share on Earth, against 61% in CM1's corrected boxes; matching them takes 0.027 over the sea and about 0.046 over land (05b1384, 30e7f83) | Rain evaporated from its drops' sizes and fall speeds, patch 14 (`NEVAPPREC` 2), with the fall law computed for the world; it stays off until the Earth control's test, and the snow's sublimation keeps `gamma` (defect log B30) |
| With `NEVAPPREC` 2: the rule and the two sizes of the rain's births, a calibration; Morrison's ventilation coefficients, his fits for the vapour's diffusivity and the air's viscosity, the breakup law's form and the density factor's exponent 0.54 | The lab has one calibration of the births, Terluna's for the Open Moon on fifteen levels, from CM1 boxes that ran Earth's warm-rain rates and Earth-sized ice. Gravity enters the layers' depths, the fall law's table, the bounds, the cap and the breakup's lengths explicitly, and the fits are for air of Earth-like composition | A calibration of the births for each world and level set, from boxes with the warm rain and the ice at the world's gravity; the snow's sublimation by its flakes, once assessed |
| Earth's σ levels near the ground | At the Moon's 51 km scale height the lowest layer spans 0–1.73 km and one layer 6.4–13.7 km: the bottom layer averages away the 1.4–2.3 kJ/kg of moist static energy that CM1's afternoon and evening updraughts draw from the surface layer, and CM1's 6 km night boundary layer and its clouds' 7–8 km tops fall inside one layer (697ac36, 03e7c41) | A level set generated for the world from its scale height and the heights its study states, through the run's `levels` ("Levels for a world", above); Terluna's values for the Moon give its fifteen levels, the lowest near 0.3 km, at about 1.6 times a ten-level run's cost, each set with a longwave refit on its own columns. The released ten stay the default (defect log B31) |
| Vertical diffusion's mixing lengths (160 m for momentum, 438 m for heat and vapour) and its least wind shear of 1 m/s (`zumin`) | Over the Near-side Sea after midnight CM1's October box mixes to 6.5 km and the GCM to 4.3 km, while Terluna's later sea boxes stand at 3.2–5.0 km and every box keeps its vapour more nearly uniform than the GCM; through the day CM1 carries 28–112 W/m² of vapour up through 5.2 km, mostly by resolved motion, where PlaSim's median diffusivity is 0.1–0.3 m²/s (21d98fc; defect log B32) | Lengths scaled with gravity, which in the lab's column leave the sea's night layer within 0.3 km of its depth and widen the vapour's fall to 6.3 km, short of the mark for a GCM run (`lab/validation/column_mixing.json`); a nonlocal scheme with explicit entrainment, which in Terluna's single columns brings the land's afternoon mixed layer down toward CM1's and misses the sea's night against the October box, where Terluna reads CM1's 10–12 W/m² of heat carried down through 6–7 km as entrainment driven from the cloud's top (6d0c707; defect log B32). The scheme is patch 24 of the lab's series, `NPBL`, off by default: in the lab's column at the turned sea site it closes 85% of the night's gap to Terluna's turned box in the vapour's fall and 90% in the lowest level's excess, and by day it mixes the lowest levels past that box's (`lab/validation/column_nonlocal.json`); a GCM run awaits the author's decision. In the surface transfer, where the same `zumin` floors the wind, patch 12's gust takes its place with `NGUST` 1 |
| Free-convection constant over water, 0.0016 m s⁻¹ K⁻¹ᐟ³ (Miller, Beljaars and Palmer 1992), at the series' defaults | Its tank law goes as (g/p_s)^⅓, 0.00083 on the Moon; at that value the Near-side Sea's evaporation falls from 3.82 to 3.62 mm/day, against CM1's 2.98 (b182515) | Beljaars's gust with the similarity over ice-free water, patches 12 and 13 (`NGUST`, `NSIMW`), which drop the term; they stay off until the Earth control's test, and Terluna's lunar value of the constant has no patch here (defect log B33) |
| With `NSIMW` 1: Charnock's 0.0185, the 2.85 mm cap on the sea's roughness, Fairall's roughness for heat and vapour, Paulson's functions, and Sutherland's two constants for the dynamic viscosity of Earth's dry air (`SIMW_MUB`, `SIMW_MUS`), which the lab's writer leaves at the patch's defaults in every run; with `NGUST` 1: β = 1 and the depth rule's constants | Unmeasured. Gravity enters w*, the Richardson numbers, z/L and Charnock's relation explicitly, and the kinematic viscosity takes each column's own density under Earth's dry air's dynamic viscosity, while the cap and Fairall's lengths are fits to Earth's seas | The sea's roughness from the ensemble's wave model at the world's gravity; large-eddy runs at that gravity for β and the depth; the dynamic viscosity of the scenario's own air, written by the adapter |
| PlaSim's roughness: Charnock's 0.018 u*²/g over the sea with a floor of 1.5 × 10⁻⁵ m, 10⁻³ m over sea ice and 2 m over land | Gravity enters Charnock's relation and the constant and floor stay Earth's; at 2 m/s in neutral air PlaSim's sea roughness stands at 0.51 of the similarity's on the Moon, and a wind at 10 m on it runs 5.4% stronger (defect log B41) | The sea's roughness from the ensemble's wave model at the world's gravity; over land, a roughness and displacement height from the world's surface |
| Shallow convection's tops capped at 700 hPa | An Earth height, near 28 km in the Moon's air, to which a column too dry to rain mixes; below 700 hPa of surface pressure every shallow top stands at the second-lowest level | Under the simplified Betts–Miller scheme, patch 20's cap within the depth test's share of the cloud's base, on with the scheme by default; Kuo's scheme keeps 700 hPa (defect log B34) |
| Horizontal diffusion's damping times at the truncation scale: 0.2, 1.1, 5.6 and 0.1 days for divergence, vorticity, temperature and humidity, counted in 24-hour days | Earth's T21 times on a wave 3.7 times shorter: a given wind crosses the Moon's smallest wave 3.7 times faster while the damping keeps its time. The design run's spectra fall smoothly to the truncation except in the vertical motion, flat to wavenumber 18 | The Earth control's spectra as the comparison; one run with the times multiplied by 0.27 (defect log B36) |
| A slab sea 50 m deep (`MLDEPTH`) | Earth's seasonal mixed layer under a 29.5-day cycle of sunlight: the Near-side Sea site's surface swings 0.63 K through the lunar day, and by estimate two to four times that if the heat stays in the top 10–20 m; the sea's rain by time of day depends on the swing | One run at 15 m; the depth as a setting by world (defect log B37) |
| The simplified Betts–Miller scheme's relaxation time, 2 h (`TAU_BM`, patch 18) | Frierson's value for Earth; 12.25 h for the Open Moon at 295 K by the similarity that scales CM1's times | One run at 10 h, inside the grid's bound; the writer's `relaxation_s = "similarity"`, 7,200 s by default (defect log B39) |
| The simplified Betts–Miller scheme's reference humidity 0.7 (`RH_BM`) and the IFS's 200 hPa depth, which the writer carries as 0.197 of the surface pressure (`DSIGDEEP_BM`) | Frierson's and the IFS's values for Earth's convection; on the Near-side Sea's mean column the scheme rained only at a humidity of 0.6 or less | Fits on cloud-resolving boxes of the world (defect log B42) |
| Constant gravity and a thin shell | The column holds about 5% more air per unit area than p_s/g_s (the radiative–convective model's g(z) column), and about 12% more over a square metre of ground once the shells' growing area is counted (defect log B21); constant-g heights read about 5% low at 86 km; g there is 9% lower | Deep-atmosphere dynamics (White et al. 2005); or correct the mass and heights |
| Top layer from 112 km to the top of the air (575 km for 0.1 Pa) | One layer carries the whole upper atmosphere's radiation | A higher-resolution top; the middle-atmosphere model for the base of the thermosphere |
| Sasamori longwave, Lacis–Hansen shortwave | Calibrated near the design column only | k-distributions from the same spectroscopy |

## Offline copies of PlaSim's radiation, surface transfer and falling rain

`python/climate/gcm/plasim_shortwave.py` and `plasim_longwave.py` repeat PlaSim's clear-sky shortwave and
longwave arithmetic so their corrections can be fitted against the line-by-line and correlated-k models without
running the GCM. Reproduction: the shortwave copy matches the GCM's own clear-sky split within 0.4 points on all
11 columns of the corrected Sun's test, and its fitting driver reads GCM output (netCDF) and Terluna's column
choices, while its column arithmetic runs alone.

The longwave copy is the lab's since 2026-12-05 (`python/README.md`, "Changed from Terluna"): `lwr` for many columns
at once, with mko3's ozone, `TH2OC`, `NPBROADEN`, the flux at the top of patch 06, `TPOFMT`, and the curved air's
escape and the correction by height as `twilight_lw` and `lw_correction` add them, each layer's term joining the sum
from the ground upward, the correction's under the exponent the run states in `NLWCEXP` (patch 27), 4 where it
states none. The gas bands of patch 08 enter the shortwave routine alone, and under a clear sky the
clear share of patch 15 is 1, so the copy takes nothing from either. The land share `dls` sets the emissivity and
the correction's row, so sea ice takes the sea's. Terluna measured its copy against PlaSim's own heating, within
0.01 K a day on cloud-free 3-day means.

`python/climate/gcm/longwave_state.py` reads the state that the copy is set on from a run's raw output, and tests
the copy against the run's clear-sky codes 104 and 102. The humidity in the output is a held field (defect log
A10), so the reader works out its age at each record from the model's own step count, the restart's plus the
header's. From a snapshot file it takes the snapshots whose humidity was renewed at their own step, whose
temperature, pressure and fluxes are that step's too; from the mean output it estimates the state at a record's
last step, with the temperature of the two intervals about it and the humidity renewed nearest it, within one
step by default. That humidity is read from the record after on either side of the step, since PlaSim adds the held
field to a record at each of the steps before its write (defect log C30): the Earth control's record after holds
it at each of its 47 steps, and an Open Moon run's, read with three steps allowed, at 139 of its 142. The surface
temperature follows from code 107, which holds the ground's terms of the two escapes
as the run applied them: in closed form where the correction's term scales with the fourth power, and by
iteration under another exponent of the run's, exact in one step at 0.
Reproduction on the compute machine, 2026-12-05 (`lab/validation/longwave_fit_tool.json`): on the
60 qualifying snapshots of the Open Moon's hourly rerun the copy stands 0.0024 W/m² from code 104 and 0.0003 W/m²
from code 102 in the mean, 0.098 and 0.006 W/m² root mean square by column; on every record but each year's last
of years 6 to 15 of the fixed-sea Earth run it stands 0.007 W/m² from code 104 in the global mean and 1.26 W/m²
root mean square, the temperature there being a mean of 48 hours.

`python/climate/gcm/surface_gust.py` and `surface_similarity.py` repeat `surflx`'s transfer on one column, as
released and with patches 12 and 13, so that the patches' Fortran can be tested against them without the GCM.
Reproduction: `surflx` from the patched source, compiled alone, gives their transfer coefficients to 10⁻¹⁰ ("The gust
and the similarity over water", above).

`python/climate/gcm/pbl_scheme.py` repeats `vdiff` on one column, as released and with patch 24's nonlocal boundary
layer beneath it, so that the patch's Fortran can be tested against it without the GCM. Reproduction: `vdiff` from
the patched source, compiled alone, gives its tendencies to 10⁻¹⁰ ("The nonlocal boundary layer", above).

`python/climate/gcm/rain_drops.py` repeats `mkrain` with patch 14's rain on columns of any world, and computes what
a run of the patch takes for a world from its air at 2 m: the namelist's entries and, through
`python/atmosphere/rain/fall_law.py`, the table. Reproduction: `mkrain` from the patched source, compiled alone,
gives the copy's tendencies and precipitation to 10⁻¹⁰ ("Rain from its drops' sizes", above).

## The closures tried with simplified Betts–Miller convection, and the convective cover

None of the closures tried with the scheme passes the agreement test. The second refinement, the nearest, forms
0.87–0.95 of the rain at the boxes' sites by convection, yet within 30° of the equator it leaves 58–74% of the rain
to the large-scale condensation, and it dries the land to about 40% of its soil water. PlaSim run as a single
column convects unlike the full GCM, so a closure is chosen in GCM runs (the paper's claim N05). In raining windows
PlaSim's anvils cover 0.16–0.29 of the sky against CM1's 0.57–0.75; a lunar intercept for the convective cover
closed that gap on land, while at sea it follows the rain's timing (claim N07).

## Improvements in order of value

1. Constrain PlaSim's cloud amount and water with cloud-resolving runs forced from the same GCM state; by a
   first-order estimate the high cloud alone moves the ground 5–7 K per factor of two in its water or crystal size.
2. Replace the Kuo closure with a scheme fitted to CM1's mixing and timing, on levels that resolve the lowest
   kilometres, with a boundary layer that mixes through its whole depth, including entrainment driven from a cloud
   layer's top.
3. Refit the longwave correction for each state, level set and convection scheme.
4. Add upper-tropospheric levels where the lunar cold trap lies (60–110 km).
5. Replace the broadband schemes with reduced k-distributions built from the in-house spectroscopy.
6. Correct the column mass and heights for gravity falling with height, or move to a deep-atmosphere core.
7. An independent GCM (ROCKE-3D or the LMD Generic PCM) on the same scenario.
8. Take the gust and the similarity over water through the Earth control's test, carry their state in the restart,
   and warn where the lowest level stands above the surface layer.
9. Take the rain from its drops' sizes through the Earth control's test, and fit its births for each world and
   level set on boxes whose warm rain and ice follow the world's gravity.
10. Take a generated level set through the Earth control's test, fit each set's calibrations, and state each
   world's heights from its own boxes or from a rule on its boundary layer's depth.
11. Count the twilight once in every run that takes it with the clear-sky diagnostic, and solve the ledger's ground
   term at several ground albedos.
12. Upstream: the Sun clock, the orbit default's documentation, the free-convection constant's gravity, and the
   switches whose defaults are identity.
13. Carry the wind at 10 m's sums in the restart, write the wind in the snapshot and high-cadence files, and set it
   beside the 10 m winds of cloud-resolving boxes forced from the same GCM state.
14. Run the simplified Betts–Miller scheme at the world's relaxation time beside 2 h (`PLAN.md`, block 4, step 3),
   fit its reference humidity and depth on cloud-resolving boxes of the world, and take it through the Earth
   control's test.
15. Take the column of PlaSim's physics through a replay of a settled warm climate, with short replays or a free
   troposphere held to the GCM's, before it tests the boundary layer's mixing; and, the twin runs of 30 November 2026
   and their follow-up having sized and separated patch 22's step and patch 23's damping, an Earth control having
   placed the diffusion at its stated times, and the top friction being held at the lengths it acted over (the
   Open Moon's `design_corrected`, 30 November 2026), firm the spectra's reading with a settled Earth control and
   lock the design climate again under that damping: the run that checked the configuration was still warming at
   year 30, at 304.4 K, and its largest wind had risen to 82% of the advective limit, which a longer run watches.
16. Test patch 24's nonlocal boundary layer, a setting of the Open Moon's runs since 30 November 2026, for a rule
   of the day's depth and on more levels below 3 km: in its GCM run of that day it met the night's mark and left the
   global climate as it was, with a boundary layer deeper than CM1's by day and by night and half of a land site's
   afternoon rain; and with the corrected damping, over years 26 to 30 of the configuration's check run, it closed
   44% and 47% of the night's two gaps, short of one half.
