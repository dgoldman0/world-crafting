# In-house reference and calibration tools

The tools the ExoPlaSim and CM1 adaptations rest on, copied byte for byte from Terluna at 186b294 under
their Terluna package paths (`provenance.json` lists every file with its sha256 and, where another commit is its
source, that commit; the geography package, the surface transfer's two modules, the rain package's two, PlaSim's rain
from its drops, PlaSim's levels, the reader of PlaSim's year files, CM1's forcing from a GCM site, the copy of PlaSim's
longwave, the array's ephemeris with its manifest and fifteen tests are modified, below).
Import from this folder (`pytest` sets the path; elsewhere `PYTHONPATH=python`).

| Package | Holds | Notes |
|---|---|---|
| `atmosphere/radiative_convective/` | The line-by-line clear-sky radiative–convective column (HITRAN2020 lines, MT_CKD 4.3 continuum, collision-induced absorption, Rayleigh scattering; GM/r² hydrostatics; a pseudo-spherical solar beam) and the correlated-k thermal scheme built from the same spectroscopy. Every GCM and CM1 radiation calibration was fitted against it | [../notes/reference_radiation.md](../notes/reference_radiation.md) |
| `atmosphere/radiative_convective/gas_tables.py` | The correlated-k scheme's gas tables as a product, the lab's (2026-12-06), beside a kernel kept byte for byte as brought (`ck.py`, `spectroscopy.py`): the nodes of a named set (`routine`, the 1,683 of `ck.routine`; `every`, the grid's 2,268) or of a stated list computed by the kernel into a folder, with the four collision-induced pairs' tables; a product's arrays read back as `ck.load` returns the cache's, checked against its record's digest, without the spectroscopic inputs (`load`); the range the tables state, 0.1 Pa to 3.2×10⁵ Pa, 100 to 375 K and water fractions up to 0.5, with the temperatures each pair's sets span; the report of a column's layers beyond each bound and of a pass's columns (`departures`, `merge`); and `Longwave`, the model that refuses a column beyond the range unless it was made with `beyond='hold'`, on a product (`Longwave.from_product`) or on the tool's cache (`Longwave()`). The lab's stage keys and files the product (`lab/worldlab/gas_tables.py`) | [../notes/reference_radiation.md](../notes/reference_radiation.md), "The gas tables as a product of the lab's store"; [../lab/design/architecture.md](../lab/design/architecture.md), "Calibrations, envelopes and loops" |
| `atmosphere/middle_atmosphere/` | `equilibrium.py`, `photolysis.py`, `chemistry.py`: the radiative–photochemical equilibrium column to 0.1 Pa that the surface-light model and the sky's optics build their columns from. `run.py`, since 2026-12-10 from Terluna at 33652197, is the runner of its cases, whose writers the lab's builder calls for a case it solves itself (`lab/worldlab/curved_air.py`, `solve_case`). Its escape and exobase modules stay in Terluna | Terluna's `METHODS.md`, copied here |
| `atmosphere/electricity/` (`conductivity.py`, `muons.py`, `charging.py`) | The lunar conductivity column the electrified CM1's leakage and screening read: ion production from the CRAC:CRII tables and MCEq muons, small ions' recombination, mobility and attachment to humidity-swollen aerosol; and the graupel-crystal charging laws integrated over size distributions (Saunders and Peck, Takahashi, with WRF-ELEC's critical rime accretion rates). Terluna's thunder, occurrence and tower scripts are analyses and stay there; the package README is Terluna's and still lists them | [../notes/electrification.md](../notes/electrification.md) |
| `atmosphere/waterworlds/` (`body.py`, `escape.py`, `steam.py`, `steam_optics.py`, `hitemp.py`, `radiating.py`, `balance.py`, `steam_table.py`, `maps.py`, `figures.py`, `comparison.py`, `column_check.py`, `sampling.py`, `fetch_inputs.py`) | The lab's own tools for low-gravity waterworlds after Arnscheidt, Wordsworth and Ding (2019), new on 2026-10-19 for plan stage 9: bodies of the size relation of Sotin et al. (2007), fixed by their surface gravity; the isothermal transonic wind of steam that carries their water away; columns of steam alone, saturated at every height, with their absorption line by line from the radiative–convective column's spectroscopy, summed directly where hot steam's lines grow broad; HITEMP2010's water lines, read in place from the zips that the lab's data manifest records in its store and cut at 1,000 K as the paper's model cut them, with MT_CKD's continuum held at 296 K in warmer layers as the lab reads that model; and the heights from which those columns emit and at which they absorb; the energy balance; the table of columns over gravity and surface temperature that the paper computes once; and the contours over gravity and distance at 273 K and at a lifetime; the curves of the paper's Figures 2 to 5, read from the images in its arXiv source, which `fetch_inputs.py` restores by hash into the git-ignored `inputs/`; and the comparison of the lab's steam worlds with them, with stage 9's acceptance check; the check of HITEMP's lines on the radiative–convective column's own checked columns, rebuilt or PyRADS's own; and the test of the paper's spectral sampling | [../notes/waterworlds.md](../notes/waterworlds.md) |
| `atmosphere/rain/` (`drops.py`, `breakup.py`, `fall_law.py`, `morrison.py`, `warm_rain.py`) | Rain for CM1's Morrison scheme on any world, and the fall law for PlaSim's patch 14. Terluna's single-drop solver, after Loftus and Wordsworth (2021), gives terminal speeds in a world's air at 2 m; from them come the size scale of raindrop breakup against Earth's with its exponent on the air's density, the scheme's limits as patch 03 of the lab's CM1 series sets them, the table of the fall law's three moments that patch 04 reads, and the rate of rain's self-collection. `warm_rain.py` gives the two factors that patch 05 puts on the scheme's autoconversion and accretion at a world's gravity. `morrison.py` states the scheme's constants as the pinned CM1 source has them. `sources.json` is Terluna's record of each source and of how far it was read, and `vendor/rainprops/` keeps the MIT licence of Loftus's rainprops, whose equations the solver adapts, with its transcription of Gunn and Kinzer's fall speeds. Terluna's products for its three target climates, its survival and arrival tools and its recovered solver stay there | [../notes/cm1.md](../notes/cm1.md), "Fall speeds"; [../models/cm1/README.md](../models/cm1/README.md) |
| `illumination/surface_light/`, `illumination/cloud_light/model.py` | Columns and sunlight for the sky solver and the curved-air ledger. `surface_light/model.py` reads a stored case of the middle atmosphere from its tree and, since 2026-12-10, a case the tree lacks from the files registered for it (`register_stored_case`), as the lab's builder names the cases it solves itself; its column states its CO2 | |
| `illumination/sky/` | The spherical successive-orders sky solver and the solved-column sky. Since 2026-12-10, from Terluna at 33652197, `solved_sky.py` and `solved_checks.py`, whose `finish_orders` completes the scattering orders the solver's cap leaves open; the optics' record of inputs hashes a stored case kept outside the tree (`solved_optics.inputs`). The solver runs under numba (`lab/requirements.txt`) | [../notes/sky_solver.md](../notes/sky_solver.md) |
| `climate/gcm/plasim_shortwave.py` | PlaSim's clear-sky shortwave arithmetic for one column, and the fitters for its corrections | [../notes/exoplasim.md](../notes/exoplasim.md) |
| `climate/gcm/plasim_longwave.py` | PlaSim's clear-sky longwave off line, for many columns at once: the arithmetic of `lwr` with mko3's ozone, the continuum's setting, the pressure switch and the top's flux, the curved air's escape and the correction by height as patches 07 and 09 add them, the correction's rows under the exponent of patch 27 (`escape(..., exponent)`, 4 where unstated; a run's own from `NLWCEXP`), sea ice on the sea's row, and a run folder's settings read from its namelists and tables | the same, "Offline copies of PlaSim's radiation, surface transfer and falling rain" |
| `climate/gcm/longwave_state.py` | The state a run's clear-sky longwave met at one step, read from PlaSim's raw output, the lab's: the synthesis of PlaSim's spectral temperature, humidity and surface pressure on the Gaussian grid; the surface temperature from code 107, under the exponent the run applied its correction with; the age of the held humidity from the model's own step count, with the rule that takes the snapshots whose humidity belongs to their own step and the rule that estimates the state at a mean record's last step with the humidity of the record after, each refusing a run that offers none; and the copy's test against the run's clear-sky codes 104 and 102 | [../notes/exoplasim.md](../notes/exoplasim.md), the same section; [../notes/defect_log.md](../notes/defect_log.md), A10 and C30 |
| `climate/gcm/longwave_reference.py` | The reference column for a column of the GCM, the lab's: the power lay-out, eight sublayers a layer with the temperature a line in ln p and the humidity a power of pressure that keeps the layer's mean, the top carried to 1 Pa, each layer's ozone spread by mass and the surface at `lwr`'s emissivity; the correlated-k model's fluxes on it at the GCM's half levels, with the report of the column's sublayers against the gas tables' range (`range`; `laid_column`, `column_range`); the line-by-line model on the same column; the reference's identity for a fit's record, which states the tables a model read, a product of the lab's store by its key or the tool's cache (`identity(model)`); and the lay-out of Terluna's `gcm_column_levels`, kept as a named comparison | [../notes/reference_radiation.md](../notes/reference_radiation.md), "The reference on a column of the GCM" |
| `climate/gcm/longwave_fit.py` | The fit of the longwave correction by height (`lwcorr.dat`, patch 09) on a run's own columns, the lab's: each layer's term the mean of the copy's flux convergence less the reference's over land and over sea, scaled as `lw_correction` scales it under the exponent a run is to apply the table with (`exponent` in `fit`, `applied`, `residual` and `product`, `--exponent` on the command line; 4 where unstated, 0 for rows held fixed), with the ground's own term or the ground's error joined to the lowest layer's; the residuals on the sample, on a held-out half and by band of latitude; the gas tables read from a named product of the lab's store (`tables` in `reference_pass`, `--tables`) or from the tool's cache; the scan of a sample's columns against the tables' range (`range_scan`), the pass's refusal of a sample with a sublayer beyond it and the override that holds the bound's value with a justification (`beyond`, `justification`; `--beyond-range hold --justification`); and the product, a calibration that the lab's writer takes, with its exponent, its level set, the state it was fitted on, the lay-out, the reference's identity with the tables' key, the report against their range (`reference_range`) and the inputs' hashes | [../notes/exoplasim.md](../notes/exoplasim.md), "Longwave by height"; [../lab/design/regeneration.md](../lab/design/regeneration.md), "Producers today" |
| `climate/gcm/longwave_response.py` | The parts of a change of the clear sky's outgoing infrared between two states of a run, the lab's (2026-12-10): PlaSim's saturation humidity and relative humidity as `mkclouds` reckons them; columns that take the surface temperature, the temperature of named layers, the surface pressure or the relative humidity of named layers from another state of the same cells and records, each layer's humidity carried as relative humidity; the sample that takes each cell of the grid once over named records; the two-sided split of a change between two parts and the parts taken one at a time with their interaction; the lapse between full levels. The radiation code is the caller's, the off-line copy of `lwr` or the reference | `lab/design/gap_series.md`, section 36 |
| `climate/gcm/curved_escape.py` | The curved air's longwave escape on a column of the GCM beside patch 07's value, the lab's (2026-12-10): a GCM column laid on the ledger's 100 shells, with the temperature along straight lines in ln p between the full levels and held above the top one, each layer's vapour kept, and heights under the planet's gravity by height; a quantity by shell shared among the model's layers by their overlap in sigma, and each layer's mean by mass; the escape by shell from the ledger's tracing, the shells' infrared less the flat layers'; patch 07's term on a column under the fourth power or another exponent; and the exponent that carries one state's terms to another's sum. The line optics and the tracing stay `optics.py`'s and `twilight.py`'s | [../notes/reference_radiation.md](../notes/reference_radiation.md), section 2; [../lab/design/gap_series.md](../lab/design/gap_series.md), section 38 |
| `climate/gcm/plasim_ice_optics.py` | The ice optics of the `ice-optics` patch, in Python, with its PIFM two-stream | the same |
| `climate/gcm/surface_gust.py`, `surface_similarity.py` | PlaSim's surface transfer on one column, in Python: as released, with Beljaars's gust in the bulk formulas' wind, and with CM1's surface-layer similarity over ice-free water at the world's viscosity; the copies that the Fortran of patches 12 and 13 is tested against | the same |
| `climate/gcm/pbl_scheme.py` | PlaSim's vertical diffusion on one column, in Python, and Terluna's nonlocal boundary layer beneath it, Holtslag and Boville's profile with the explicit entrainment of Hong, Noh and Dudhia, with the lab's two switches of its countergradient and entrainment fluxes: the copy that the Fortran of patch 24 is tested against, with the scheme's eleven constants and their sources | the same; [../models/exoplasim/README.md](../models/exoplasim/README.md), "The nonlocal boundary layer (patch 24)" |
| `climate/gcm/precession.py` | PlaSim's orbit in Python with the equinox's regression of patch 25: the Sun's declination and distance at a step, the angle the equinox has regressed by, the period in the orbit's years and the tilt's year from a world's stated regression, and the step and the count a restart carries; the copy that the runs of patch 25 are read against. The orbit's functions are Terluna's, the rest the lab's | the same |
| `climate/gcm/rain_drops.py` | PlaSim's falling rain evaporated from its drops' sizes and fall speeds, on columns of any world, in Python: the copy that the Fortran of patch 14 is tested against. For a world's air at 2 m and a calibration of the rain's births it gives the entries of rainmod's namelist and, through `atmosphere/rain/fall_law.py`, the table of the fall law that the run's folder holds. It records Terluna's calibration of the births for the Open Moon | the same; [../models/exoplasim/README.md](../models/exoplasim/README.md), "Rain from drop sizes" |
| `climate/gcm/levels.py` | PlaSim's vertical levels for a world: the released model's half levels in the compiled model's doubles; the set generated from a scale height and the heights a study states for the half levels near the ground, under a stated count of the released model's highest half levels; the entries of a run on a generated set, `NEQSIG` −1, `SIGH` and `TFRC`; and the conservative remap in σ that carries a restart from one set onto another. It records Terluna's values for the Open Moon's fifteen levels | the same; [../models/exoplasim/README.md](../models/exoplasim/README.md), "Level sets" |
| `climate/gcm/plasim_column.py`, `plasim_column.f90`, `plasim_column_mpi.f90` | A column of PlaSim's own physics, the lab's: PlaSim compiled from the pinned archive and the lab's series by its own makefile and `configure`'s flags for one row of the GCM's grid, its message-passing layer replaced so that the GCM run's namelists, surface files and restart reach it at the row's grid points, and four routines, the time loop among them, taken over by the driver; started from a GCM's state and forced by the windows of patch 21 or given each step's state; with the readers of the GCM's raw output and dump, the column's folder and run, a site's grid point, and the replay check's measures and verdict | [../models/exoplasim/README.md](../models/exoplasim/README.md), "The forcing of a column and the column of PlaSim's physics"; [../notes/exoplasim.md](../notes/exoplasim.md) |
| `climate/gcm/year_files.py` | The humidity read from PlaSim's year files by the rule of defect A10: each interval's mean the average of a record and the next, each file's first and last records left out, and every field read over the same records; a run that writes the humidity's true mean keeps every record | [../notes/exoplasim.md](../notes/exoplasim.md), "Settings and inputs"; [../notes/defect_log.md](../notes/defect_log.md), A10 |
| `climate/crm/gcm_site.py` | CM1's forcing from a GCM run at a site, through the whole column: from a PlaSim run's record and its year files, the GCM's mean air and surface at the site's cells, its mean vertical wind from its continuity on its spectral fields, its circulation's heating and moistening by local time from its own budget, its wind by local time and the top of its convection; on a box's levels, the table with each GCM layer laid on them by pressure, the reference air in CM1's mixing ratio, the wind's nudging windows, the held air's heights and the proposed refusal of a damping layer below the GCM's convection; the files `terluna_wls.txt`, `terluna_lsadv.txt` and `lsnudge_NNNN.dat` and the namelist entries a case writer places, among them the wind's own nudging time, its pull's height and the inflow of the GCM's air that patch 09 of the lab's CM1 series reads; and for a box that makes its own large-scale vertical wind by the damped gravity wave (patch 10), the first baroclinic mode's speed over the run's tropics, the site's footprint, the GCM's air, vertical wind and circulation's horizontal part by local time, a reference column by local time from the GCM or from a series a case supplies, and the wave's entries, nil vertical wind, horizontal table and start; and for one that makes it by the weak temperature gradient (patch 11), the same files and patch 11's entries, its least stability scaled from Edman and Romps's with the world's gravity; and for every forced case patch 12's entry, on by default, which holds the nudging's window by the step's time after a restart. It records the sites of Terluna's boxes for the Open Moon | [../notes/cm1.md](../notes/cm1.md), "Forcing a slice of the GCM" |
| `climate/gcm/twilight.py` | The curved-air ledger: what the Moon's tall, curved air does to sunlight and infrared against flat columns, and the terms the GCM and CM1 patches read. Since 2026-12-10 the file is Terluna's at 33652197 with the lab's changes: a ledger for a column at a given ground temperature (`design_column`, `ledger`), a column that carries its planet and its air so that a caller builds one for another world, caches in the folder `$CURVED_AIR_CACHE` names, a ledger's terms laid on another level set given by its half levels (`levels_ledger`), the fields of `twilight.dat` in its two modes (`table_terms`) and the infrared of a column alone from the line model (`infrared_terms`). The lab's builder over it is `lab/worldlab/curved_air.py` | [../notes/reference_radiation.md](../notes/reference_radiation.md), sections 2 and 3; [../models/exoplasim/README.md](../models/exoplasim/README.md), "Level sets"; [../lab/design/curved_air.md](../lab/design/curved_air.md) |
| `climate/gcm/sun_check.py` | PlaSim's solar-position arithmetic, upstream and corrected, against a run's sunlight | [../notes/exoplasim.md](../notes/exoplasim.md) |
| `geography/` (`topography.py`, `basins.py`, `atlas.py`, `drainage.py`, `nomenclature.py`) | A body's heights above its geoid, from a PDS3 height image and a SHADR gravity field read through their labels, with the body's spin and the permanent tide of a host fixed in its sky; the common water level that floods a given share of the surface, and the connected seas below it; the atlas of seas, islands and flooded maria at that level; the steady routing of a GCM run's runoff into rivers and fill-and-spill lakes; and the IAU gazetteer's names. The lab's general versions of Terluna's lunar tools; Terluna's other geography tools (tides, groundwater, shores and coasts, the water inventory, the calendar) stay there | [../notes/geography.md](../notes/geography.md) |
| `engineering/` (`array_flexible.py`, `array_support.py`, `array_tile.py`) | The orbital shield array's tile, from Terluna at `0800daaf`: a square tile's support of radial and hub trusses with circular edge cables, sized for its loads, and the small-slope model of the scalloped membrane's normal displacement on that support, meshed in linear triangles, with its mass-normalised elastic modes; `flexible_sources.json` is Terluna's record of the method's sources | [../notes/array.md](../notes/array.md) |
| `protection/dynamics/` (`flexible_fleet.py`, `flexible_optics.py`, `flexible_environment.py`, `ephemeris.py`, `model.py`, `optical.py`) | The array's coupled fleet, from Terluna at `0800daaf`: each tile's centre, attitude, modes and wheels propagated from the kinetic energy of its lumped points, under point gravity and third bodies; the photon forces on the deformed mesh with mutual shadowing, finite-Sun sampling and sampled coverage; a bounded reflectance trim; the eclipses and differential gravity of supplied bodies; DE440s states through jplephem, and the Moon-centred gravity and occultation of a target path | the same |
| `protection/spectra/` (`annulus_film.py`, `short_wave.py`, `film_optics.py`) | The shield's films: Terluna's thin-film tools and their products, the annulus films' table and the stored stack's short-wave transmission, whose spectral functions call Terluna's `protection/model.py`, outside this port; and the lab's reader of each film's broadband reflectance, absorptance and transmittance for a case, with the window's dimmer reflected or absorbed as the case states. `protection/fetch_inputs.py` restores the films' and the ephemeris's outside inputs by hash into `protection/sources/` | the same |
| `climate/results/gcm/`, `atmosphere/*/results/`, `illumination/*/results/`, `protection/` | The committed products these tools wrote or read: the ledger (`twilight.json`), the gas-band fits, the longwave correction, the ice optics, the calibration and Sun checks, the middle-atmosphere cases the light models use, the shield's transmission, the films' tables and the stored stack's design | Data, with their producers' hashes inside |

## Running

```sh
python -m pytest python               # from the repository root: 372 tests, the sky solver's 34 among them
```

On 2026-10-17, after the electricity tools were added, all 111 passed in the research drive's `optics`
environment (Python 3.13.7, numpy 2.3.3, scipy 1.16.2, numba 0.68.0) with every input restored; the system Python, lacking numba, collects 77 and passes
them. Before that addition all 95 then present passed under Python 3.13 with numpy, scipy and numba 0.68, with the
spectroscopic inputs restored (176 MB for the radiative–convective model, fetched and hash-checked by
`python -m atmosphere.radiative_convective.fetch_inputs --download`; git-ignored). The 16 electricity tests
added the same day passed with their inputs restored (`python -m atmosphere.electricity.fetch_inputs
--download`: Takahashi's table, the CRAC:CRII tables and the PDG muon table, 0.7 MB, git-ignored; without
them three tests skip). `muons.py` needs MCEq, which Terluna keeps in a separate environment; its products
are committed. The geography package's 47 tests, on synthetic files, grids and fields, need no inputs; its
checks on the Moon's own heights and field, which the lab's data store holds, are in `lab/tests/test_geography.py`.
On 2026-10-18 the system Python (3.13.7, numpy 2.3.3, scipy 1.16.2), lacking numba, collected 124 tests and
passed 111: the sky solver's 34 stay uncollected, and without the inputs 13 skip. The waterworld tools' 70 tests,
added on 2026-10-19 and 2026-10-20, need no inputs but for these: sixteen read the spectroscopic inputs, two the
paper's source, four HITEMP2010's zips in the lab's store, two of them with the spectroscopic inputs too, and one a
PyRADS checkout beside the store. The ten on HITEMP's lines and the one on PyRADS's columns also import the lab's
`worldlab` package, and one of the wind's tests takes the mpmath package. The system Python then collected 194.
CM1's output conventions brought six tests on 2026-11-08, and the gust and the similarity over water sixteen on
2026-11-11, of which eight apply the lab's patch series to the pinned ExoPlaSim archive in `upstream/` with `patch`
and six of those compile its `surflx` with gfortran; without the archive or the tools they skip. The system Python,
lacking numba, then collected 216 and passed them, and the lab's environment, which lacks mpmath as well, passed
215 and skipped the one test that takes it. CM1's rain brought 49 on 2026-11-11: 36 of the single-drop solver, the
breakup scale and the fall law, which need no inputs but for one that reads the pinned CM1 archive, and 13 of the
lab's patches 03 and 04, which apply the CM1 series to that archive with `patch`; ten of those compile one column
of the Morrison scheme with gfortran and cpp, and without the archive or the tools they skip. The warm rain's factors
brought six more the same day: two of the factors and the scheme's constants, one of which reads the pinned archive,
and four of the lab's patch 05, three of which compile the column. PlaSim's rain from its drops brought fifteen that
day: seven in Python alone, one that reads Morrison's closures from the pinned CM1 archive and the patch's from the
ExoPlaSim series, and seven of the lab's patch 14, which apply that series to the pinned ExoPlaSim archive; six of
those compile `mkrain` with gfortran, and without the archives or the tools they skip. The lab's environment then
collected 286 and passed 285. PlaSim's levels brought forty that day, in Python alone and with no inputs, with which
the lab's environment collected 326. CM1's world from the namelist brought twelve that day, of the lab's patches 06 to
08, which apply the CM1 series to the pinned archive: four read the patched sources, a scan of all 91 for gravity's
numbers among them, and eight compile parts of the model with gfortran and cpp, the constants, the CAPE diagnostic,
one column of RRTMG with its two tables from the archive, the block that sets the Sun and the lines that lay out
the soil; without the archive or the tools they skip. The lab's environment then collected 338. The reader of the
year files and CM1's forcing from a GCM site brought 25 on 2026-11-16: six of the reader, two of them on netCDF files
written to carry the held humidity's fault, and nineteen of the forcing, seventeen on synthetic year files and inputs
written in the test and two that read Terluna's design run and its sea box in place from the research drive, through
the lab's `worldlab.roots`, and skip where it is absent; those two read ten year files twice, about 30 s. All need
netCDF4. The twilight's patches 15 and 16 brought six of the lab's own the same day, which apply the ExoPlaSim series
to the pinned archive with `patch`; five of them compile parts of `radmod.f90` with gfortran, and without the archive
or the tools they skip. The lab's environment then collected 377. The wind at 10 m, patch 17, brought eight of the
lab's own that day: three in Python alone, on the profile by hand arithmetic and on the Python copies of the surface
transfer, and five that apply the ExoPlaSim series to the pinned archive, four of which compile `surflx` or the
patched modules with gfortran; without the archive or the tools they skip. The lab's environment then collected 385.
The simplified Betts–Miller scheme, patches 18 to 20, brought seventeen of the lab's own on 2026-11-17, which apply the
ExoPlaSim series to the pinned archive with `patch` and compile parts of the patched `rainmod.f90` with gfortran:
`mksbm` and `mkshallow` against a stub of PlaSim's module, once with patch 14's `mkrain` beside them, the checks of
`rainini`, and the whole file with PlaSim's modules. One of them reads the routines of Terluna's design build from its
research drive through the lab's `worldlab.roots` and skips where the drive is absent; without the archive or the
tools they skip. The lab's environment then collected 402. The column of PlaSim's physics brought eleven of the lab's
own on 2026-11-18, in Python alone or on the pinned archive and the patched sources, with no compiler: the routines
the column takes over and its message-passing layer against PlaSim's own, patch 21's entries, the files' layouts,
the measures, the replay's verdict and a site's grid point; its builds and runs against the GCM's are in
`lab/tests/test_plasim_column.py`. The lab's environment then collected 437.
The orbital shield array's core brought 190 on 2026-11-29: Terluna's 178 of the tile, the support, the fleet, the
optics, the environment and the ephemeris, which need no inputs but for the five of the ephemeris, which read the
DE440s kernel restored by `python -m protection.fetch_inputs` and need jplephem, which joined the lab's environment
later that day (2.24), so that they pass there; and the lab's twelve of the films' coefficients, one of which reads
Terluna's `glow.json` in place and skips where Terluna's checkout is absent. The lab's environment then collected 649
here, and `make check` passed 1,072 of the 1,079 here and in `lab/tests/` and skipped seven.
The gas tables' product and range brought twenty-five of the lab's own on 2026-12-06, on a stand-in for the tables'
kernel that takes no spectroscopic input (`atmosphere/tests/gas_tables_standin.py`): twenty-one of the node sets,
the range, the report at each bound, the model's refusal and override, a product's arrays read back, a worker that
dies and the kernel's bytes against `provenance.json` (`atmosphere/tests/test_gas_tables.py`), one of the
reference's report and three of the pass on a named product, beyond the range and from the command line; the
product's stage is tested in `lab/tests/test_gas_tables.py`.

## What still needs Terluna

The column arithmetic, the reference models and their tests run here. The entry points of three tools read
Terluna's GCM output or case modules and run only inside a Terluna checkout; they are kept unmodified so that
their provenance stays exact:

- `plasim_shortwave.py`: `validate`, `fit`, `water` (they read GCM output through Terluna's
  `climate/gcm/radiation_check.py` and the planet through `climate/crm/cm1_run.py`);
- `sun_check.py`: `check` (a run folder, and `crm/ring_crossings.rounded` for output rounding);
- `twilight.py`: `ledger` and `plasim_column` (Terluna's `exoplasim_run` for the design run's configuration,
  and optics and scattering caches on the research drive; a full regeneration takes about 40 minutes of
  scattering on six threads).

The films' spectral functions, `indices`, `film`, `spectrum`, `heat`, `design_transmission`, `compute` and `main` of
`protection/spectra/annulus_film.py` and `short_wave.py`, import Terluna's `protection/model.py`, the September
design's thin-film recursion and titania table, and the middle atmosphere's escape model with its thermal column,
which stay in Terluna, so here they raise an ImportError and their products are read as Terluna wrote them.

A port to another world replaces those imports with a small configuration module.

## Changed from Terluna

`climate/gcm/plasim_longwave.py` was rewritten for the lab on 2026-12-05, since Terluna's module stopped at three
imports from its `climate/crm` package and read its runner's year files. The copy of `lwr` now takes many columns
at once and holds mko3's ozone, the top's flux, the pressure switch and the two escapes as the patches add them,
after the copy that the lab's readings of 3 and 5 December set against two runs. Terluna's trial exponents and
second continuum, its fit of `TH2OC` and its `validate` against the model's heating diagnostic stay in Terluna. Its
three tests are kept in the new terms. Since 2026-12-06 the copy applies the correction's rows under the exponent of
patch 27 of the ExoPlaSim series: `escape` takes it, 4 where unstated, and `Settings.from_run` reads a run's own
from `NLWCEXP`.

`climate/tests/test_plasim_ice_optics.py::test_the_fortran_patch_matches_its_python_copy` compiles the ice
routines taken from the committed patch `models/exoplasim/patches/10-ice-optics.patch` where Terluna's test
took them from the runner's Python string; it checks the patch this repository distributes against the
Python copy, to nine figures. `climate/tests/test_cm1_output.py`, from Terluna at `bdda5a07`, reads CM1's
conventions from the pinned CM1 archive in its last check, where Terluna's read its lunar build.

`climate/gcm/surface_gust.py` and `surface_similarity.py`, with their tests, came from Terluna at `39c5ee04`. Their
Fortran is in `models/exoplasim/patches/12-surface-gust.patch` and `13-similarity-over-water.patch`, where
Terluna's modules keep it as edit lists for its runner, and the tests compile `surflx` from the series applied to
the pinned archive, which a fixture of the lab's own supplies once in a session (`climate/tests/conftest.py`).
`surface_gust.py` includes the parts of Terluna's `pbl_scheme.py` and `pbl_fortran.py` that the
gust's depth rule shares with the nonlocal boundary layer, a scheme the series had no patch for until patch 24 of
30 November 2026; `climate/gcm/pbl_scheme.py`, which came from Terluna at `0800daaf` that day with its two tests,
takes those shared parts from `surface_gust.py`, adds the lab's two switches of the scheme's fluxes, and leaves
Terluna's copy of the dry adjustment in Terluna. Its tests compile `vdiff` from the series before patch 24 and with
it, as the gust's compile `surflx`.
`similarity_column` takes the air's kinematic viscosity as an argument, which `surface_transfer` derives from the
column's surface pressure, gas constant and lowest level's temperature with Sutherland's law, where Terluna's module
held CM1's two values for Earth's sea-level air (`cm1_viscosity` keeps CM1's line). The tests of Terluna's runner
and of its nonlocal scheme's depth stay in Terluna; in their place the tests here check the depth by hand
arithmetic at Earth's gravity and the Moon's and pin numbers that Terluna's modules gave.

`atmosphere/rain/` came from Terluna at `39c5ee04` (branch `domain/climate`) on 2026-11-11. `drops.py`,
`sources.json` and the two files of the vendored rainprops are Terluna's byte for byte; where the first two say that
rainprops' code is kept or vendored in `vendor/rainprops`, they describe Terluna's tree, of which the lab holds the
licence and the Gunn–Kinzer fall speeds alone. `breakup.py` and `fall_law.py` keep Terluna's functions and leave out
its product builders, which read its three target climates and write the Moon's values; in their place
`density_exponent`, `limits`, `table`, `self_collection` and `settings` take any world's air at 2 m, and
`fall_law.table_text` writes the table as Terluna's runner does. The lab's `morrison.py` states the scheme's
constants, which Terluna keeps in a later `shared/constants.json` than the copy pinned here, and `warm_rain.py`,
with its test, is the lab's own. The three tests run the
same calculation on the Open Moon's air and pin the numbers of Terluna's products, beside hand arithmetic at the
Moon's gravity and Earth's; the two tests of the recovered solver's vapour diffusivity stay in Terluna with
`recovered.py`. `climate/tests/test_cm1_rain.py` is the lab's own: it compiles one column of the Morrison scheme from
the lab's series on the pinned CM1 archive (`climate/tests/conftest.py`, `cm1_series`), where Terluna's tests of its
rain patches read its runner's edit lists. `climate/tests/test_cm1_world.py` is the lab's own too, with no Terluna
counterpart: it tests the three patches that read a world's gravity, air, soil and Sun from CM1's namelist, where
Terluna compiles a build for each world. `climate/tests/test_cm1_nudging.py` is the lab's own: it compiles the
large-scale nudging of `solve1.F` with the relaxation of `solve3.F` from the series before patch 09 and after it and
steps them on a domain's means, and compiles the patch's stops from `param.F`, where Terluna's tests of the three edit
lists read their text. `climate/tests/test_cm1_coupling.py` is the lab's own too: it compiles the part of `solve1.F`
from the large-scale nudging through the table and the damped gravity wave's record, from the series before patch 10
and after it, steps it on a domain's means, and tests the wave against the boundary-value problem solved apart, the
first mode's rate (Terluna's test, on the compiled block), the taper below the base, the inflow's conservation and the
record, with the patch's stops from `param.F`, where Terluna's `climate/tests/test_cm1_dgw.py` reads its edit lists
and a Python copy of the block. `climate/tests/test_cm1_wtg.py`, the lab's own, compiles the same part from the series
before patch 11 and after it in that test's driver, keeps its bits with the imposed wind and the wave, and tests the
weak temperature gradient's wind against a Python copy, its nil at the reference, its sign, its relaxation of a
departure at 1/tau under the advection of its own wind, its floor, the record and the inflow, with the stops of
`param.F`; Terluna has no code for it. `climate/tests/test_cm1_nudge_windows.py`, the lab's own, compiles the block
at the top of `solve1.F` that decides the nudging's window, from the series before patch 12 and after it, steps it
through a run's times, fresh and restarted, and checks CM1's count at the default, the climb without the fix and the
restarted run's count, factor and printout against the run done whole with it, with the stops of `param.F`.
`climate/tests/test_cm1_threads.py`, the lab's own, holds patch 13: a screen of CM1's threaded loops that lists the
variables an iteration sets outside the loop's `private` lists, which names the longwave driver's three in the series
before the patch and none after it, and a row of 96 columns of unlike depth run through RRTMG's two drivers on one
thread and on eight, whose bits agree with the patch.
`climate/tests/test_twilight_patches.py` is the lab's own as well: it compiles patch 07's
`twilight_term` and `twilight_lw` and the end of `swr` from the series before patch 15 and after patches 15 and 16,
under a stand-in for `radstep`'s two passes, and checks them against arithmetic written out in the test, where
Terluna's tests of its two edit lists compile a stand-in `swr` from the lists' text. `climate/gcm/twilight.py` and
its ledger stay Terluna's: the clear share of patch 15 reads the run's own cloud at each step, so the ledger keeps
its clear-sky terms. `climate/tests/test_wind_10m.py` is the lab's own too: it compiles `surflx` from the series
before patch 17 and with it, against the stub of PlaSim's module that the gust's test builds, and checks the wind at
10 m against a copy of Geleyn's profile written in the test on the transfer of `climate/gcm/surface_gust.py` and
`surface_similarity.py`, where Terluna's test of its edit list compiles the profile's lines alone on a stand-in.
`climate/tests/test_betts_miller.py` is the lab's own as well: it compiles `mksbm` and `mkshallow` from the series at
patches 18, 19 and 20 and checks them against a Python copy of Frierson's scheme written in the test, against
arithmetic on the relaxation, the rain and the moist enthalpy, against patch 14's Python copy of `mkrain` through
which the scheme's rain falls, and against the routines of Terluna's design build read from its research drive,
where Terluna's tests compile the routine from its runner's strings against its own copy, `climate/gcm/sbm.py`, which
stays in Terluna with the closures', the CAPE trigger's and the diluted parcel's code that it holds.

`climate/gcm/rain_drops.py` and its test came from Terluna at `39c5ee04` on 2026-11-11. The Fortran is in
`models/exoplasim/patches/14-rain-from-drop-sizes.patch`, where Terluna's module keeps it as an edit list with the
Moon's fall law written into it. Terluna's module reads its lunar products when it is imported, the fall law, the
self-collection rate and the density exponent; here `mkrain` and the functions under it take the fall law and the
six settings as arguments, `settings` computes them for any world's air through `atmosphere/rain/fall_law.py`, and
`law_from_text` reads the table's text as the model reads it. Morrison's constants come from the lab's
`atmosphere/rain/morrison.py`, which gains his evaporation closures. The snow's sublimation by its flakes, which
Terluna's `mkrain` also calls, stays in Terluna until its assessment (`PLAN.md`). The test takes the Fortran from the
lab's series, adds Earth-like columns on ten levels beside Terluna's lunar ones on fifteen, checks the copy against
hand arithmetic on a power law's closed forms, the stops and the identity under two sets of flags, and pins the
numbers that Terluna's module gave on its own test columns; the tests of Terluna's runner and of its edit lists
stay in Terluna.

`climate/gcm/levels.py` and its test came from Terluna at `39c5ee04` on 2026-11-11. Terluna's module holds three
named sets, PlaSim's ten and the fourteen and fifteen levels it placed by hand for the Open Moon at a 51 km scale
height, with the entries of a run on a set and the remap of a restart. Here `generate` returns a world's set from a
scale height, a count of the released model's highest half levels and the heights a study states below them, and
`TERLUNA_OPEN_MOON_LEVELS` records the values from which it returns Terluna's fifteen, and without the last height
its fourteen, at the four places Terluna states them. `plasim_half` multiplies the released formula's powers out, as
the compiled model does, where Terluna's takes numpy's powers, so that two of the fifteen doubles differ from
Terluna's in the last bit. The remap's arithmetic is Terluna's, with the two grids checked first, and on Terluna's
grids its matrices equalled that module's in a single scratch run; `carry_restart` reads the horizontal sizes from
the restart's own records, where Terluna's holds T21's, and writes to a new path alone;
`namelist_entries` returns values for the lab's writer; and Terluna's command line stays there. The test keeps
Terluna's checks of the sets' placement, of a run's entries, of the remap and of a carried restart, on sets the rule
generates, and adds the rule against hand arithmetic, the released half levels' doubles, Earth's values, a restart
carried onto its own set and the refusals; the tests of Terluna's runner and of its products on the two sets stay in
Terluna, and the compiled model's tests are in `lab/tests/test_builds.py`.

`climate/gcm/year_files.py` and `climate/crm/gcm_site.py`, with their tests, came from Terluna at `39c5ee04` on
2026-11-16 (commits `5a44e5e3`, `2cc51790`, `13e71235` and `984606a5`; Terluna's head has moved since, with both files
unchanged). The reader keeps Terluna's rule and functions and refuses a file of fewer than three records. The forcing
keeps Terluna's harmonics, continuity, fits, remap, convection's top and wind windows, and takes from Terluna's
`cm1_run.py` the pieces the forcing needs: the held air's heights, the vapour held above the GCM's top level, and the
formats of the three files. Where Terluna's module reads its planet record, its run folder by name and its constants,
the lab's reads a run's record (`run_record`): the gravity, radius, gas constant and heat capacity the GCM ran with,
PlaSim's gas constant of vapour and latent heat, the run's half levels and truncation, and its output interval, from
which the window of each mean follows; CM1's constants set the box's air. The humidity's fit undoes the filter its
records carry, the rule's average of two ends, where Terluna's undoes a true mean's (defect log A10). The table and
the reference air carry the GCM's specific humidity into CM1's mixing ratio, which Terluna handed CM1 unconverted.
Left out: Terluna's capped forcing of its first boxes (`top_m`), the table on the GCM's own levels, the command line,
and the GCM's weather at a site (`record_seconds`, `site_sequence`, `redamped`, `gcm_time`, `sequence_state`,
`sequence_tendency`, and the records `site_forcing` returned for them, from `af42e928`), which waits for a later port.
The damped gravity wave's inputs joined on 2026-11-17 from Terluna's `dgw_forcing` and `first_mode` (`gcm_site.py` at
`39c5ee04`, from `c3898a7c`) and `footprint_m`, `dgw_settings` and `dgw_inputs` (`cm1_run.py`, the same): `first_mode`
and `footprint_m` keep Terluna's arithmetic, `site_forcing` returns the air, vertical wind and horizontal part by
local time, `reference_column` builds the reference, and `case_inputs` writes patch 10's entries and files; the table
is laid on the box's starting air, where Terluna's took the GCM's mean air, and a case may state its reference as a
column series, such as another box's domain mean, and its coupling's length or time. The weak temperature gradient
joined on 2026-11-18, the lab's own: `coupling_entries` and `case_inputs` take coupling `'wtg'` on the wave's
reference, time, lid, base, table and start, write patch 11's entries with no mode speed and a least stability, Edman
and Romps's 0.01 K/km times the world's gravity over Earth's unless a case states it, and record the first window's
least stability between the lowest base and the lid. On 2026-11-18 `case_inputs` also took patch 12's
`nudge_window_by_time`, on for every forced case by default (`window_by_time`), with its record. `case_inputs` also
writes the three
entries of patch 09 of the lab's CM1 series at the values of Terluna's `corrected_wind` and `corrected_inflow`
(`cm1_run.py` at `39c5ee04`), as settings a case states; the inflow's reckoning in a box budget against the nudging
window CM1 holds at each output (Terluna's `box_budget`, `4f63c439`) waits for the lab's box budget. With Terluna's constants and choices stated as values,
its treatment of the humidity's filter among them, the lab's extraction gives Terluna's recorded forcing of its three
boxes on the design years bit for bit at the GCM's levels; on the run's own constants it departs by causes the test
states (`climate/tests/test_gcm_site.py`).

`protection/dynamics/ephemeris.py` and `ephemeris.json` came from Terluna at `0800daaf` on 2026-11-29 with the rest of
the array's core, which is Terluna's byte for byte. The kernel's default path is `protection/sources/de440s.bsp`,
where Terluna's pointed into its `research/runs/`, since the module's root, two folders above it, is `python/` here,
and the manifest's storage field names that folder and `protection/fetch_inputs.py`, the lab's restorer, which takes
the place of Terluna's restorer from its archive.

The geography package is the lab's general version of Terluna's, and `provenance.json` notes each file's changes.
Its tools take a body's grid, gravity field, rotation, tide and share as arguments, read PDS3 images and SHADR
tables through their labels, average the permanent tide over the host's eccentric orbit and its tilt to the
equator, and synthesise the geoid on the heights' own grid, which on LOLA's 16 pixels per degree removes the
0.17 m area-weighted rms, and 2.4 m at most, by which Terluna's interpolation from 4 pixels per degree erred.
The drainage summary lists lakes from label 1, where Terluna's reached label 0, the dry land, whenever fewer
than twelve lakes formed, and raised an OverflowError on its level of minus infinity. Terluna's input restorer, its manifest, the level table and the
water scenario gave way to the lab's data manifest and specifications. No other file differs from Terluna.
