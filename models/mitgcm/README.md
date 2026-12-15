# MITgcm for the Open Moon circulation experiment

This optional ocean advances three-dimensional currents, temperature, salinity, and water level on the atmosphere's
horizontal cells using [MITgcm checkpoint69s](https://github.com/MITgcm/MITgcm/tree/fef697a599dd2ad9918d2876d17b68764d32f871)
(commit `fef697a599dd2ad9918d2876d17b68764d32f871`, distributed by the MITgcm Developers and Contributors under the
[MIT license](https://github.com/MITgcm/MITgcm/blob/fef697a599dd2ad9918d2876d17b68764d32f871/LICENSE.txt)), with the
hydrostatic pressure solver and the [Gaspar, Grégoris and Lefevre turbulence closure](https://mitgcm.readthedocs.io/en/latest/phys_pkgs/ggl90.html).
The upstream archive stays outside Git.

## Build and activation

From the repository root, with a clean full MITgcm checkout at `$MIT`, prepare the pinned subset and compile the
one-tile, one-thread executable using GNU Fortran in an empty working directory (defaulting to one compiler process,
while the study compiled with two):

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

The build activates shortwave penetration, links the turbulence package alongside the exchange routine, and runs
[the two patched calls in the time step](forward_step.patch) after loading forcing and before writing state. Because
a cell face on this coarse grid can border land or another basin, reconstructing friction velocity from four velocity
faces would weaken coastal turbulence; the [wind patch](wind.patch) therefore supplies cell-centred stress magnitude
to the default turbulence calculation while leaving face stresses unchanged in the momentum equations and omitting
the alternate mean vertical-shear option.

With this option off, the GGL90 turbulence scheme sets the surface kinetic energy per unit mass to
`max(GGL90TKEsurfMin, GGL90m2 × |stress| / rhoConst)`. With the lab settings the values are
0.0001 J/kg, 3.75 and 1,000 kg/m³, respectively. Below 0.0267 Pa the surface boundary stays at
its minimum. Calculating power transferred into the water requires the turbulent energy flux.
The [wave comparison](../../lab/design/wave_exchange.md) checks the boundary against eight saved
states and separates it from the cubic wind scaling used in estimates of wave dissipation.

The optional upstream diagnostic `GGL90flx` uses the first interior value after enforcing
the lower bound on turbulent energy. To measure [energy transferred through the surface](../../lab/design/wave_energy.md#what-the-ocean-code-can-measure),
retain the value immediately after the implicit solve and the subsequent adjustment separately.
The exchange records from the coupled comparison omit both quantities.

[The lab setup](../../lab/worldlab/seas.py) writes the ocean inputs, and running
`PYTHONPATH=python:lab python lab/tools/lunar_seas.py` with the orientation record, the binary ExoPlaSim land mask,
and a new output directory reproduces the map by routing runoff on the height grid, rotating wet pixels into the
atmosphere frame, assigning wet-pixel mean depths, selecting each coarse cell's largest water body by area, and
closing faces between distinct bodies. Because disconnected pieces maintain individual water balances, narrow channels can vanish under coarsening and
the coarse coastline sets which columns exchange water.

In a new run directory, call `grid_inputs` with depth, basin labels, and restart water temperature in degrees
Celsius, then call `configure` with the starting ocean iteration and the matching isolation flag (false by default).
Enabling isolation closes internal faces, halts tracer advection, and maintains each column's water level locally,
whereas both modes compute turbulence driven by surface stress and stratification and open basins add current shear
so the paired difference captures the coupled atmospheric and mixing response to currents.

### Salinity in warm basins

Passing a two-dimensional practical-salinity array to `grid_inputs(..., salinity=initial)` (zero on land and in
fresh water) repeats each value down the column, and calling `configure(..., saline=True)` at the start of every
segment sets `hydrogSaltFile` while writing state dumps every 143 steps alongside standard pickups that retain salt.
In open basins, freshwater fluxes alter salinity locally, whereas in isolation the column-wise water-level reservoir
balances local fluxes so initial uniform salinity persists.

Reading profiles through `Exchange.salinity(folder, start, saline)`—where `start` counts elapsed ocean steps and
`saline` masks the chosen basin—supplies the `salinity` argument to `mixed_depth` so density differences combine
temperature and salinity; for South Pole–Aitken (155 cells, 17.65% of water area on the comparison grid), the saline
run starts at practical salinity 35 with the same initial temperature profile as the freshwater control.

Because the shared thermodynamic ice routine uses the freshwater threshold, this saline mode applies strictly while
salt basins stay above 0 °C, and the native exchange aborts ahead of the ice adjustment whenever ice appears or
salt water cools to or below 0 °C. Saline segments require both starting step and duration to be multiples of 143; the reader independently rejects
ice, any nonzero interval-mean latent adjustment in a salt basin, non-positive endpoint surface temperatures, or
salt in fresh columns—so a zero interval mean checks every step in the interval because non-negative ice thickness
allows only non-negative supercooling adjustments when thickness stays zero—and handling freezing salt water will
require local freezing points plus a salt budget for ice growth and melt.

Calling `Exchange.salt_inventory` with resting partial layer thicknesses and atmospheric basin area weights
integrates practical salinity over instantaneous column volume at each sampled time for comparison against the
initial volume times uniform starting salinity.

### Exchange and restart

Create two named pipes (`mkfifo air.pipe sea.pipe`) in the run directory and run `mitgcmuv` beside the
[patched atmosphere](../exoplasim/README.md#sea-exchange), giving each process a timeout against peer failure. Each
1,800 s exchange transfers a little-endian 32-bit step index followed by 64-bit real fields ordered longitude-fastest
from the northern row: the ocean receives net heating, penetrating shortwave, liquid water input, east and north
stress, ice thickness, prior water temperature, and land mask, and returns updated water temperature plus the heat
flux expended correcting supercooling so the ice routine applies the opposite flux on the next step. Any layer below
0 °C resets to freezing with the matching latent heat and water beneath ice stays at freezing, omitting
pressure-dependent freezing points and frazil transport.

Continuations preserve the atmospheric restart alongside both fluid and turbulence pickups at the matching step with
byte hashes for all three, moving `sea.series` to a distinct name before launching the next segment; the reader
requires whole 143-step intervals, so an annual 17,160-step segment writes 120 interval means.

## Water and energy accounts

The two polar water bands terminate at 89.4° beside dry boundary rows, while interior latitude edges follow
cumulative Gaussian quadrature weights. At each exchange, the coupler converts per-air-area heat and liquid fluxes
onto ocean cell areas and applies wind stress directly at each cell. Using the
[rescaled vertical coordinate](https://mitgcm.readthedocs.io/en/latest/algorithm/nonlinear-freesurf.html) with real
freshwater fluxes, the ice routine deducts snow and ice storage gains from precipitation plus runoff less
evaporation, and an external reservoir (representing managed water levels) adds or removes each basin's mean
imbalance uniformly per unit ocean area at local surface temperature so every connected basin preserves its total
volume and salt inventory as currents and freshwater fluxes redistribute salt inside it.

[The reader](../../lab/worldlab/sea_results.py) unpacks the big-endian exchange record into an initial state,
interval means, and ending states, where each state stores column heat relative to 0 °C (J/m²), column volume per air
area (m), and 15 layer temperatures (°C), and the eleven means store the five atmospheric fluxes (W/m², W/m², m/s,
Pa, Pa), applied water flux (m/s), heat advected with water (W/m²), latent adjustment (W/m²), surface speed (m/s),
water temperature (°C), and ice thickness (m). Subtracting imposed heating from column storage isolates lateral
convergence whose basin sum checks heat closure, while mixed depths use temperature profiles and resting partial
bottom cells; because initial temperature departures from 4 °C decay exponentially over 150 m below 50 m (floored at
freezing below the top layer), deep heat uptake requires its own initial-profile convergence check.

## Verification and limits

`make check` verifies the upstream archive pin and both modified source hashes. In paired standalone forcing tests,
40 W/m² of net heating (including 70 W/m² shortwave) raised heat content at 40 W/m² within 0.000001 W/m², and
uniform wind stress of +0.04 Pa east and −0.02 Pa north produced matching surface turbulent kinetic energy across all
667 wet cells in both modes. Both pickups matched byte for byte between 286 continuous steps and two 143-step
segments—with final salinity dumps also matching at practical salinity 35 in the southern sea while southern salt
inventory shifted by less than two parts in ten trillion—and the atmosphere resumed cleanly from a paired one-day
restart. Those checks verify numerical exchange and conservation while leaving Earth-fitted turbulence constants,
drag, background mixing, and optical attenuation unchanged, and omitting tides, mobile ice, wetting and drying,
subgrid straits, and ocean-current feedback on atmospheric relative wind.
