# MITgcm for the Open Moon circulation experiment

The optional ocean in this experiment advances three-dimensional currents,
temperature and water level on the same horizontal cells as the climate
calculation. It uses [MITgcm checkpoint69s](https://github.com/MITgcm/MITgcm/tree/fef697a599dd2ad9918d2876d17b68764d32f871),
commit `fef697a599dd2ad9918d2876d17b68764d32f871`. The MITgcm Developers and
Contributors distribute the source under the [MIT license](https://github.com/MITgcm/MITgcm/blob/fef697a599dd2ad9918d2876d17b68764d32f871/LICENSE.txt).
The experiment uses the hydrostatic pressure solver and the
[Gaspar, Grégoris and Lefevre turbulence closure](https://mitgcm.readthedocs.io/en/latest/phys_pkgs/ggl90.html).
The upstream archive stays outside Git.

## Build and activation

From the repository root, with a full clean MITgcm checkout at `$MIT`, prepare
the pinned subset and build the one-tile, one-thread executable. The build
script expects an empty working directory and uses GNU Fortran. Its default
is one compiler process. The study used two.

```bash
root=$PWD
archive=$root/upstream/MITgcm-fef697a5-seas.tar.gz
git -C "$MIT" archive --format=tar.gz -o "$archive" fef697a599dd2ad9918d2876d17b68764d32f871 \
    model pkg tools eesupp verification/global_ocean.90x40x15/code LICENSE.txt
(cd upstream && grep ' MITgcm-' ../models/pins.sha256 | sha256sum --check -)
work=$(mktemp -d)
mkdir "$work/source" "$work/build"
tar -xzf "$archive" -C "$work/source"
(cd "$work/build" && JOBS=2 bash "$root/models/mitgcm/build.sh" "$work/source")
```

The build enables shortwave penetration and links the turbulence package
and the exchange routine. In this executable [the two calls in the time
step](forward_step.patch) always run, after loading forcing and before
writing state. The [wind patch](wind.patch) supplies the stress magnitude
at each cell centre to the default turbulence calculation. On this grid a
face can border land or another sea, so reconstructing the magnitude from
four velocity faces would weaken the driving stress at some coasts. The
momentum equations retain their own face stresses. The alternate mean
vertical shear option lies outside this experiment.

[The lab setup](../../lab/worldlab/seas.py) writes the ocean input files.
To reproduce the map, run `PYTHONPATH=python:lab python lab/tools/lunar_seas.py`
with the orientation record, binary land mask in ExoPlaSim text format and a
new output directory as its three arguments. The lab routes runoff on the
height grid and rotates the resulting wet pixels into the atmosphere frame.
It assigns mean depth over wet pixels and chooses the largest water body in
each coarse cell by area. Common faces between separate bodies are closed.
Disconnected pieces have individual water balances. Small channels can
disappear in this projection and the coarse coastline determines which
columns can exchange water.

In a new run directory, call `grid_inputs` with depth, basin labels and the
restart water temperature in degrees Celsius. Use `configure` with the
starting ocean iteration and the same isolation flag. The flag defaults to
false. With isolation enabled, internal faces close, tracer advection ceases
and the level of each water column is maintained locally. Both modes
retain turbulence driven by surface stress and stratification. In the open
basins, current shear also contributes. The difference between them includes
the response of the atmosphere and mixing to the currents.

### Salinity in warm basins

To start a salt basin, pass a two-dimensional array of practical salinity to
`grid_inputs(..., salinity=initial)`, with zero on land and in fresh water.
The writer repeats each value through the column. Use
`configure(..., saline=True)` at the start of each segment. This sets
`hydrogSaltFile` and writes the model state every 143 steps. The ordinary
pickups include salt. Freshwater exchange changes salinity locally in the
circulating case. In isolation the external reservoir balances the water
flux in each column, so the initial uniform salinity persists.

Read the profiles with `Exchange.salinity(folder, start, saline)`, where
`start` counts elapsed ocean steps and `saline` marks the chosen basin.
Pass those profiles as `salinity` to `mixed_depth` to include both temperature
and salinity in the density difference. The South Pole–Aitken comparison
starts from practical salinity 35. Its initial temperature profile is
identical to the freshwater control. The 155 cells of this basin occupy
17.65% of the water area on the comparison grid.

This option applies to a salt basin that stays above 0 °C. The common
thermodynamic ice routine uses the freshwater threshold. Before the ice adjustment the native
exchange stops on ice or a temperature at or below 0 °C in salt water.
For saline runs, the starting step and duration must both be multiples of
143. The reader independently rejects ice and any latent adjustment in the salt basin, checks positive
surface temperatures at the sampled endpoints and checks for salt in
fresh columns. Ice thickness entering the exchange is nonnegative. Where
it stays zero the routine can only add heat to supercooled layers, so a
zero mean heat adjustment checks every step in that interval. A salt
basin that reaches freezing needs local freezing temperatures and a salt
balance for ice growth and melt.

Use `Exchange.salt_inventory` with the partial layer thicknesses at rest and
the atmospheric area weights of the basin. The inventory at each sampled
time uses the instantaneous column volume. Compare it with the volume at
initialization times the initial uniform practical salinity.

### Exchange and restart

Create two named pipes with `mkfifo air.pipe sea.pipe` in that directory and
launch `mitgcmuv` alongside the [patched atmosphere](../exoplasim/README.md#sea-exchange).
Each needs a timeout in case its peer stops. A transfer uses a little-endian
32-bit step number followed by 64-bit real fields with longitude fastest
and the northern row first. Every 1,800 s the ocean reads net heating,
penetrating shortwave, liquid water input, east and north stress, ice
thickness, the previous water temperature and the land mask. It returns
water temperature and the power used to restore freezing water. The ice
routine uses the opposite power on its next step. Water colder than 0 °C
in a layer is brought to freezing with the corresponding latent heat, and
the surface beneath ice is held at freezing. This approximation omits
pressure-dependent freezing and the transport of frazil ice.

A continuation retains the atmospheric restart and both the fluid and
turbulence pickups at the same step, with byte hashes for each. Preserve
`sea.series` under a distinct name before starting the next segment. The
reader requires a whole number of 143-step intervals. An annual segment
advances 17,160 steps and writes 120 interval means.

## Water and energy accounts

The two polar water bands end at 89.4° and each borders one dry row.
All other latitude boundaries follow the cumulative Gaussian quadrature
weights. Heat and liquid volume supplied per unit air area are converted
to the ocean cell area. Wind stress is an imposed local stress. The free
surface uses the [rescaled vertical coordinate](https://mitgcm.readthedocs.io/en/latest/algorithm/nonlinear-freesurf.html)
with real freshwater fluxes. The ice routine subtracts gains in ice and snow
storage from precipitation plus runoff less evaporation. For a basin with a
maintained mean level, an external reservoir supplies or takes the basin
mean imbalance, uniformly per unit ocean area. Freshwater enters or leaves
at local surface temperature. The adjustment represents managed water
levels. Each connected basin retains its volume and salt inventory while
currents and freshwater fluxes redistribute salt within it.

[The reader](../../lab/worldlab/sea_results.py) converts the big-endian
exchange record into an initial state, interval means and ending states.
Each state contains column heat relative to 0 °C in J/m², column volume per
air area in m and 15 layer temperatures in °C. The eleven means, in order,
are the five fluxes above (W/m², W/m², m/s, Pa and Pa), the applied water
flux (m/s), heat entering with water (W/m²), latent adjustment (W/m²),
surface speed (m/s), water temperature (°C) and ice thickness (m).
Column storage less imposed heating includes lateral convergence. Its
integral over a closed basin measures the heat residual. Report mixed
depths from temperature profiles and the actual partial bottom cells.
Below the initial 50 m, the temperature departure from 4 °C decays over
150 m. Deeper layers start at or above freezing. This initial profile
is an assumption, so heat uptake at depth needs its own convergence check.

## Verification and limits

The pin and both modified source hashes enter `make check`. In paired
standalone forcing tests, 40 W/m² of net heating including 70 W/m² of
solar input increased the heat content at 40 W/m² to within 0.000001 W/m².
Uniform wind stress of +0.04 Pa east and −0.02 Pa north gave the same
surface turbulent kinetic energy in the 667 wet cells in both modes.
Both pickup files agreed byte for byte between 286 consecutive steps
and two 143-step segments. With practical salinity 35 in the southern sea,
the final salinity dump also matched. In this short forced test the southern
salt inventory changed by less than two parts in ten trillion. The atmosphere also resumed from a paired
restart after one model day. These checks test the exchange and numerics.
The turbulent constants, drag, background mixing and optical attenuation
are Earth-based choices. The study omits tidal stirring, moving ice,
wetting and drying, passable subgrid straits and feedback of surface
currents on atmospheric relative wind.
