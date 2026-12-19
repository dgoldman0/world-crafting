# Water vapour and infrared loss on Open Moon nights

18 December 2026 · [Numerical record](../validation/open_moon_vapour.json) · [Methane study](methane_water_vapour.md)

**Water vapour itself reduced the heat escaping to space in all 64
nighttime profiles, even under clear skies.** At fixed air and surface
temperatures, a 15% increase in vapour reduced emission to space by
**1.50 W/m²** in the cooler sample and **2.78 W/m²** in the warmer one
with cloud cover and opacity fixed. The corresponding reductions in
surface infrared loss were 4.84 and 5.52 W/m². These are averages over
32 profiles from each of two lab simulations of the Open Moon. The
comparison used methane at 22.562 parts per million of dry air.

In 16 profiles tested at intermediate humidities, each successive
addition of the same mass of water produced a smaller reduction at both
boundaries. An abrupt transition to a tropical climate remains an open
question. These calculations prescribe the extra vapour. Whether the
atmosphere gains water abruptly as the surface warms depends on how
evaporation, condensation and circulation respond.

![Individual profiles and mean reductions in surface and planetary infrared loss for three prescribed skies.](../validation/open_moon_vapour.svg)

## Surface cooling and emission to space

Net infrared loss at the surface equals the energy it emits minus the
infrared it absorbs from the sky. More vapour low in the atmosphere
increased the energy returning to the surface. Above the level where
pressure falls to half its surface value, extra vapour had little effect
on the ground but appreciably reduced emission to space.

| With reconstructed clouds held fixed | Cooler sample | Warmer sample |
|---|---:|---:|
| Mean vapour before and after moistening, kg/m² | 48.22 → 55.46 | 123.86 → 142.44 |
| Reduction in surface infrared loss, W/m² | 4.84 | 5.52 |
| Reduction in emission to space, W/m² | 1.50 | 2.78 |
| Range of reductions to space across 32 profiles, W/m² | 0.71–2.48 | 1.98–3.50 |
| Share of added vapour above half surface pressure | 1.06% | 2.50% |
| Share of the reduction to space from that upper air | 49% | 39% |
| Reduction to space south of 60° S, W/m² | 1.36 | 2.65 |
| Reduction to space elsewhere, W/m² | 1.64 | 2.91 |

To separate the two regions of the atmosphere, each calculation changed
humidity in the upper and lower layers in both orders and averaged each
region's contribution across the orders. The upper air accounted for
0.74 and 1.07 W/m² of the reduction to space but only 0.003 and 0.010 W/m²
at the surface. The percentages compare sample totals. Of the two
boundaries, only the top measures the change in energy lost by the
Moon and its atmosphere together.

A 15% rise added 7.23 kg/m² to the cooler columns and 18.58 kg/m² to
the warmer ones, on average. Dividing each sample's mean reduction to
space by its mean addition of water gives 0.21 and 0.15 W/m² per kg/m²
respectively. The larger absolute effect in the warmer sample therefore
accompanied a smaller effect per kilogram added. Both samples include a
range of surface temperatures and vertical humidity profiles.

### How clouds affect the comparison

Removing the clouds left the upper air's contribution almost unchanged.
In the warmer sample the upper layers accounted for **38.5%** of the
reduction in clear skies and **38.6%** with the reconstructed clouds.
Cloud cover and opacity stayed fixed through each humidity change, so
condensation into new clouds played no part in that result.

| Mean reduction in emission to space after moistening | Cooler sample | Warmer sample |
|---|---:|---:|
| All layers, clear skies, W/m² | 1.56 | 2.86 |
| Upper layers' contribution, clear skies, W/m² | 0.76 | 1.10 |
| All layers, reconstructed clouds, W/m² | 1.50 | 2.78 |
| Upper layers' contribution, reconstructed clouds, W/m² | 0.74 | 1.07 |

Near the ground, cloud thickness mattered. The reconstructed clouds were
often thin in the infrared, with median vertical optical depths of 0.012
and 0.019. At the moist endpoint these clouds reduced surface infrared
loss by 1.19 and 0.36 W/m² compared with clear skies. A prescribed low
cloud of optical depth one reduced that loss by 32.40 and 13.73 W/m²
relative to the same clear skies.

With that low cloud already present, adding 15% more vapour reduced
surface losses by only 1.11 and 1.41 W/m², while the reductions to space
were still 1.62 and 2.78 W/m². A low cloud can thus strongly limit
nighttime cooling at the ground even where vapour higher up continues
to affect the planetary energy budget.

### Four equal additions of vapour

Eight profiles per sample were evaluated at five humidities. Each step
added 3.75% of the drier column's original vapour mass, distributed in
proportion to the vapour in each layer. The table gives the mean
reduction in emission to space **during each step** with the
reconstructed clouds held fixed. In all 16 profiles, the reductions
diminished with each step at both boundaries, for both clear and
reconstructed skies.

| Specific humidity relative to the drier profile | Cooler sample, W/m² | Warmer sample, W/m² |
|---|---:|---:|
| 100% → 103.75% | 0.396 | 0.720 |
| 103.75% → 107.50% | 0.386 | 0.703 |
| 107.50% → 111.25% | 0.377 | 0.686 |
| 111.25% → 115% | 0.368 | 0.671 |

## How water vapour changes the effect of methane

At both humidity endpoints, adding methane to air containing nitrous
oxide reduced emission to space. Some of the absorption occurred at
wavelengths where water vapour was already absorbing infrared. As
humidity increased, the additional effect of methane declined in all
64 profiles under the reconstructed clouds.

| Mean reduction in emission to space, W/m² | Cooler sample | Warmer sample |
|---|---:|---:|
| Methane added to drier air | 8.60 | 8.46 |
| Methane added to moister air | 8.42 | 8.20 |
| Change in the methane effect | −0.18 | −0.26 |
| Vapour added in air free of methane | 1.68 | 3.04 |
| Vapour added with methane present | 1.50 | 2.78 |

The same interaction follows from changing the gases in either order.
Between 1,200 and 1,500 cm⁻¹, the decrease was 0.16 and 0.21 W/m²,
most of the change in each sample. At fixed pressure, adding vapour also
displaces some dry gas. Repeating the comparison with the dry gases'
optical depths fixed to their drier values changed the interaction at the
top by less than 0.0002 W/m² in every profile. Water absorption and
collisions between water and nitrogen were recalculated in this control.

These measurements concern instantaneous infrared exchange. The
[paired climate experiment](methane_water_vapour.md#test-amplification-in-a-changing-climate)
would measure how much extra vapour a methane perturbation produces as
the surface warms and how much that vapour adds to the warming.
Separating the effects of humidity and temperature on the error in a
fixed absorption table also requires a further comparison.

## Which nights and clouds the calculation represents

The two samples come from separate full-light experiments. In
[year 62 with ocean currents](open_moon_cloud_seas.md), the global surface
averaged 282.92 K. In [year 11 with a 50 m mixed layer](open_moon_columns.md),
it averaged 293.76 K. Both runs used the cloud water estimate based on ascent
and their oceans were still adjusting. They differed in ocean dynamics,
thermal history and atmospheric structure. The comparison isolates humidity
**within** a profile. A difference between sample means combines those other
differences with the amount of water added.

Each profile falls between two 71.5-hour intervals in which incoming
starlight at the top averaged at most 1 W/m² in **each** interval. Of the
46,612 qualifying locations and times in the cooler run and 41,124 in the
warmer run, each sample takes 16 south of 60° S and 16 elsewhere. Within
each region, land and water contribute eight profiles each. Splitting each
set at the median surface temperature, then at the median vapour mass above
half surface pressure, gives four groups. The two profiles in each group
come from the quarter and three-quarter ranks of total cloud cover.
Each profile counts equally. This selection gives southern nights extra
weight and describes neither a global mean nor the frequency of fog or frost.

The [profile reader](../../python/climate/gcm/longwave_state.py) averages air
temperature and surface pressure between the adjacent intervals. It infers
surface temperature from the upward infrared diagnostic and takes specific
humidity from the second interval, whose dominant humidity measurement
preceded the boundary by three half-hour steps. The profiles approximate
conditions during the night. Each humidity comparison uses identical
reconstructed temperatures and pressures.

The [cloud estimate](../worldlab/cloud_water.py) uses the average of the two
layer cloud fractions and the saved air profile before changing its humidity.
The [ascent calculation](open_moon_columns.md) and its
[particle table](../validation/open_moon_cloud_column.dat) specify in-cloud
water path and the radius of the frozen particles. In each layer, let $c$
denote cover, $f$ the [frozen fraction](../worldlab/open_moon_optics.py),
$W$ the in-cloud path in g/m² and $r$ the ice radius in micrometres.
The grey optical depth used here preserves the climate model's cloud
transmission at its diffusivity factor of 1.66.

$$
  \tau = -\frac{1}{1.66}\ln\left[1-c+c\left((1-f)e^{-1.66(0.1)W}
      +f e^{-1.66(0.005+1/r)W}\right)\right].
$$

Each sublayer gets its pressure share of this optical depth. Applying that
one effective opacity to every ray approximates partially cloudy skies.
The low cloud test replaces the reconstructed clouds with a single cloud
of optical depth one in the bottom layer, from 98.83% of surface pressure
to the ground. That thickness was prescribed to test how a low cloud
would affect surface cooling.

## Radiation and controls

The [column layout](../../python/climate/gcm/longwave_reference.py) represents
the lower 14 model layers with four sublayers apiece. In the top layer,
two sublayers extend to the full level and six more extend to 1 Pa, for
64 sublayers in all. The moist end uses the smaller of the reconstructed
specific humidity and the saturation value at each sublayer centre, over
liquid at and above 273.16 K and over ice below it. Dividing that profile by
1.15 gives the drier end. The saturation limit removed an average
of 0.023 kg/m² in the cooler sample and 0.046 kg/m² in the warmer one.
The 15% span approximates the fractional growth from 129 to 148 kg/m² in
[Terluna’s global means](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/energy_history.json)
between years 80–99 and 100–119. Those averages set the scale of the
perturbation. The lab profiles supply all temperatures, humidities and
clouds. Multiplying the drier specific humidity by 1.15 throughout
each column prescribes the vertical distribution of the added water.

The [infrared solver](../../python/atmosphere/radiative_convective/longwave.py)
integrates four ray angles in a plane-parallel, absorbing and emitting
atmosphere at 1.62421 m/s². Land emissivity is 1 and water emissivity 0.98.
The dry mixture uses a reference pressure of 121,590 Pa and oxygen partial
pressure of 21,227 Pa. Carbon dioxide and nitrous oxide stay at 400 and
0.10 parts per million of dry air in the methane comparison. Ozone is
absent. At each humidity the
[gas calculations](../../python/atmosphere/radiative_convective/reduced_gases.py)
use methane at zero and 22.562 parts per million. The
[HITRAN line and collision data](../../python/atmosphere/radiative_convective/inputs.json),
[additional gas lines](../../python/atmosphere/radiative_convective/inputs_added.json)
and MT_CKD 4.3 water continuum cover the calculation from 1 to 3,000 cm⁻¹ at
0.02 cm⁻¹ spacing. Air-broadened gas cross sections use interpolation in
the logarithm of pressure and in temperature. Water line widths and
continuum absorption change with humidity.
The [spectroscopy](../../python/atmosphere/radiative_convective/spectroscopy.py)
uses the closest available collision coefficient outside a band's tabulated
temperature range.

## Numerical checks

The same 16 profiles used for the four humidity steps sampled both
temperature groups, surface types and latitude regions in each run.
Each refinement below changed one setting at a time. The table gives
the largest absolute change in the effect of added vapour with the
reconstructed clouds fixed.

| Refinement | To space, W/m² | At the surface, W/m² |
|---|---:|---:|
| Spectral spacing from 0.02 to 0.01 cm⁻¹ | 0.000053 | 0.0000074 |
| From 64 to 122 sublayers | 0.00737 | 0.00154 |
| From four to eight ray angles | 0.00339 | 0.01359 |

For both clear and reconstructed skies, each refinement preserved the
sign of the vapour effect. The finer vertical grid also changes where
the saturation limit applies. Repeating the moist endpoint with
different groupings of the spectral grid reproduced the fluxes within
6 × 10⁻¹¹ W/m². On the 64 original profiles, the six spectral bands
summed to the total within 2 × 10⁻¹³ W/m². In the one profile with zero
reconstructed cloud optical depth, the two sky calculations agreed
exactly.

### Comparison with the climate model

A separate check used clear skies with both methane and nitrous oxide
absent, matching the saved clear-sky diagnostic. The
[ExoPlaSim infrared scheme](../../python/climate/gcm/plasim_longwave.py)
received the water mass summed over the sublayers of each of its 15
layers. At both humidities, the two methods used the same model-level
temperatures and pressures. Both predicted reduced losses at the
surface and to space in all 16 profiles.

| Reduction after moistening, W/m² | To space | At the surface |
|---|---:|---:|
| Mean in the detailed spectral calculation | 2.57 | 5.62 |
| Mean in ExoPlaSim | 2.55 | 5.68 |
| Largest absolute difference in a single profile | 0.53 | 2.07 |

The small differences in the pooled means partly reflect cancellation.
For emission to space, the detailed calculation gave a mean reduction
0.19 W/m² smaller than ExoPlaSim in the cooler group and 0.23 W/m²
larger in the warmer group.

The absolute fluxes differ more. At the moist endpoint, the detailed
calculation averaged 12.39 W/m² less emission to space than the saved
diagnostic. Reconstructing the profiles in ExoPlaSim increased its
mean emission by 0.11 W/m² and applying the saturation limit added
0.80 W/m². ExoPlaSim added 12.86 W/m² for radiation escaping through
the curved atmosphere. Omitting that term to match the plane-parallel
geometry, while retaining the fitted infrared correction, left the
detailed calculation 0.43 W/m² lower on average. The corresponding
surface difference averaged −1.24 W/m² and ranged from −16.92 to
+7.14 W/m².

At fixed temperatures, the curvature term and fitted correction cancel
between the two humidities in this clear-sky check. The comparison
therefore tests sensitivity to the choice of radiation scheme. The
absolute fluxes, cloud response and climate feedback still need
independent physical tests.

## Records

The [numerical record](../validation/open_moon_vapour.json) identifies
the source years, selected grid cells and times, gas inputs, code
revision and file hashes. It includes the differences for each profile,
the contributions by spectral band and the resolution checks. The
research drives on GEEKOM and the laptop use the same directory
`agents/vapour_20261218_AsPMMwuv` for the selected profiles, band fluxes
and logs. The laptop copy includes the reduction scripts and replay
instructions in `REPLAY.md`. The original climate output remains on
GEEKOM under the two source experiments.
