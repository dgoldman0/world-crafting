# How steam density changes a waterworld’s radiating area

13 December 2026 · [Numerical results](../validation/steam_density.json) · [Waterworld study](waterworlds.md) · [Earlier pressure and absorption tests](steam_boundary.md)

**Using the density of saturated water vapour to calculate atmospheric
thickness brought all 14 radiating areas within 1.5% of the published
curves.** The largest difference fell from 2.09% to 0.95%. With that
change the experimental calculation met all four of the lab’s comparison
criteria for [Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/abs/1906.10561v2).

The emitting and absorbing areas shrink together, so the change in
ocean temperature at Earth’s orbital distance is small.
On the world with surface gravity 2.3 m/s², the calculated ocean
temperature at 1,361 W/m² of sunlight rose from 310.19 to 310.25 K.
The published ocean curve at one astronomical unit gives about 319 K.
The lab compares flux at a given temperature, and the inverse comparison
can give a substantial temperature difference even when the fluxes agree
within tolerance.

## Where the atmosphere contracts

Figure 2 uses a world of 0.12 Earth masses with surface gravity 2.680 m/s².
At 598 K the ocean supports 12.03 MPa of steam. At that pressure the ideal
gas law gives 43.58 kg/m³ at the surface, while the saturation formula
gives 70.32 kg/m³. Denser steam requires less height for the same pressure
drop. Applying the density change only where pressure exceeds 1 MPa
accounts for 59.40 km of the total 69.71 km drop in emission height.

| At 598 K | Published area or inferred height | Ideal gas | Saturated vapour density |
|---|---:|---:|---:|
| Infrared emission height, km | 799.40 | 851.65 | 781.94 |
| Starlight absorption height, km | 430.45 | 464.97 | 414.13 |
| Emitting area / surface area | 1.41424 | 1.44381 | 1.40443 |
| Absorbing area / surface area | 1.21416 | 1.23223 | 1.20566 |

The reference heights follow from the [area scale in Figure 2](../../notes/waterworlds.md#the-radiation-against-the-papers-figures-2-and-3-a-first-look)
and the lab’s radius of 4,224.75 km. The two vertical scales in the
published figure disagree. Relative to the area scale, the new emission
height at 598 K is 17.46 km below the reference. At 400 K the emitting
area still exceeds the published value by 0.95%. The change of sign
limits what can be inferred about the original calculation. The authors
specify hydrostatic balance with variable gravity in their equation 3
and an ideal gas in the wind calculation. Their choice of density for
equation 3 remains uncertain.

![Area differences relative to Figure 2 at seven surface temperatures. At 598 K the emitting area shrinks by 2.73% and the absorbing area by 2.16%, so the sunlight required for radiative balance falls by 0.58%.](../validation/steam_density.svg)

The same spectrum escapes from each square metre of the emitting region
in both calculations. As the area of that region shrinks, the total
power radiated to space falls. The world also intercepts less starlight,
so the incident flux required for radiative balance at 598 K falls only
from 1,483.97 to 1,475.30 W/m². With the new heights, warming the surface
from 350 to 598 K increases the emitting area by 23.1% and the absorbing
area by 16.4%. The required sunlight increases by 5.8% over that interval,
compared with 6.4% for ideal steam.

## Why the temperate ocean remains cooler

Figures 3 and 5 use a smaller world of 0.0816 Earth masses. The experiment
used the same solar spectrum and albedo of 0.20, with the lab’s existing
fit to the escape of water. The lab interpolated the flux between
surface temperatures 5 K apart. The published temperatures were read
from the ocean curve in Figure 5. The extra decimal places resolve
the change between calculations. The grid spacing and the resolution
of the published figure limit the precision of the temperatures.

| Orbit around the Sun, astronomical units | Published ocean, K | Ideal gas, K | Saturated vapour density, K |
|---:|---:|---:|---:|
| 1.02 | 291.07 | 285.76 | 285.77 |
| 1.00 | 318.87 | 310.19 | 310.25 |
| 0.98 | 364.29 | 348.51 | 348.84 |
| 0.96 | 447.91 | 421.54 | 424.47 |
| 0.94 | 481.08 | 480.08 | 481.02 |

At the published temperature of 318.87 K at one astronomical unit,
the lab requires 1,375.79 W/m² to balance emission and escape. At this
distance the lab’s Sun supplies 1,361 W/m². Between 310 and 320 K the
calculated requirement increases by about 1.71 W/m² per kelvin, so the
14.79 W/m² shortfall corresponds to about 9 K of cooling.

Figure 3 gives a required flux of about 1,360.22 W/m² at 318.87 K.
Its two curves separate the **15.58 W/m²** difference from the lab
into two contributions. With both radiating areas equal to
the planetary surface area, the lab requires **8.04 W/m²** more sunlight
than the published calculation. Allowing the two areas to expand adds
**7.54 W/m²** more in the lab than in the paper. The denser steam alone
reduces the lab’s requirement by only 0.15 W/m² at this temperature.
Identifying the physical source of the remaining differences requires
a separate comparison of the outgoing spectrum and the pressures at
which infrared radiation escapes and starlight is absorbed.

At 0.96 astronomical units the temperature difference grows to **23.44 K**,
the largest among the 13 sampled distances where both the published
curve and the fitted wind calculation give an ocean temperature. Near
this orbit a small change in flux corresponds to a larger change in
temperature. With saturated vapour density, the
fitted wind and the printed equations give 424.47 K and 425.07 K
respectively.
Slightly closer to the Sun, at 0.94 astronomical units, the two wind
settings give **481 K and 584 K**. Agreement with the paper there
depends strongly on the fit to the escaping wind.

![The ocean is 8.63 K cooler than Figure 5 at one astronomical unit and 23.44 K cooler at 0.96 astronomical units. At 0.94 astronomical units the two wind calculations differ by 103 K.](../validation/steam_density_ocean.svg)

## How the comparisons change

The lab applied its [existing criteria](../../notes/waterworlds.md#the-acceptance-check)
to the same figure readings and kept the original 5,772 K Sun, 3,400 K
AD Leonis and four wind settings. The red star’s luminosity in this
comparison comes from the published freezing contour. That contour
therefore serves as a calibration for AD Leonis.

| Quantity compared | Values | Ideal gas | Saturated vapour density | Criterion |
|---|---:|---:|---:|---|
| Radiating areas, Figure 2 | 14 | 2.091% | 0.950% | Maximum difference 1.5% |
| Required sunlight through 450 K, Figure 3 | 79 | 1.616% | 1.616% | Maximum difference 3% |
| Orbital distances, Figures 4 and 5 | 31 | 0.861% | 0.861% | Maximum difference 1.5% |
| Quantities sensitive to escape | 38 | 38 within allowances | 38 within allowances | Range of squared sound speeds, radiation tolerance and reading uncertainty |

The lab multiplies the squared sound speed in the printed wind
equations by 4/3 for its fit. The two limiting multipliers of 1.2722
and 1.42 define an interval for each quantity. With the revised
heights, 12 of 38 readings fall outside that interval before allowances.
After applying the radiation tolerances, the widest range of
orbits with long-lived liquid water around AD Leonis is the sole
remaining discrepancy. Its 0.38% excess beyond the interval is within
the 2.62% uncertainty of reading the width from the figure.

Using the printed wind equations alone gives **554 K** for the ocean
temperature at which the water lasts a billion years at 2.3 m/s².
The fitted wind gives **442 K** and the lifetime scale of Figure 3 gives
about **445 K**. Changing the hydrostatic heights leaves the mass loss at
fixed temperature unchanged. It shifts the distance at which a world
attains that temperature. For the fitted wind, the widest orbital range
between freezing and a billion years of water loss narrows from 0.08317
to 0.08264 astronomical units around the Sun and from 0.008235 to
0.008214 around AD Leonis.

The new geometry preserves the rise in sunlight required for radiative
balance over each 5 K interval from 220 to 600 K at 2.3 m/s². At 600 K
the radiation-only requirement falls by 13.33 W/m². With the fitted
wind, the power needed to evaporate and lift the escaping water grows
rapidly with temperature. The same escape power must come from a smaller
absorbing area, so the effect on total required sunlight reverses between
515 and 520 K. With the printed wind the total stays lower from 275 to
600 K. The escape treatment therefore matters most for interpreting
the hot end of the calculation.

## Calculation and checks

The experiment changed only the conversion of pressure to height.
The original calculation integrates the ideal gas contribution to
geopotential across each layer. For the part of each layer at or above
273.16 K, the experiment added the integral of
`p/ρ − RᵥT` over log pressure in the direction of increasing pressure,
where p is pressure, ρ is vapour density, Rᵥ is the specific gas
constant of water vapour and T is temperature. The calculation used the
[saturated vapour density](../../python/atmosphere/waterworlds/balance.py)
at the local saturation temperature. Gravity varies inversely with the square
of the distance from the centre. The optical calculation retained
surface gravity for layer masses, ten layers per pressure decade,
the 0.01 Pa top, HITEMP2010 water lines and the MT_CKD 4.3 self
continuum with coefficients fixed at 296 K in warmer layers.

- The density calculation reproduced the three vapour densities in
  [Table 1 of the international steam reference](https://iapws.org/technical-guidance/release/Supp-sat)
  to the printed precision. Independent integration in temperature
  reproduced the revised heights within a micrometre in 85 columns.
  All 12 columns entirely below 273.16 K retained their original results.
- Recalculating the spectra directly for the eight Figure 2 columns
  verified the interpolation of heights at fixed optical depth. Changing
  the integration of the ideal gas term alone shifted the 598 K emission
  height by 70 m. Using four or eight quadrature nodes for the density
  correction changed that height by less than a micrometre.
- The calculation used 77 temperatures at 2.3 m/s² and the 137 grid
  points needed to interpolate the orbital boundaries for both stars
  across 16 gravities. Of those 137 points, 104 required a density
  change. Reconstructing the original comparison from these subsets
  reproduced the archived results. The experiment used 336 distinct
  cached absorption files, with matching hashes wherever reused.
- The [figure reader](../../python/atmosphere/waterworlds/figures.py)
  picked up lettering in 26 image columns of Figure 3 between 302.7 and
  323.2 K. Tracking the curve and masking the lettering separately
  gave the same readings. Both checks left the values sampled every
  5 K and the comparison at 318.87 K unchanged. The original extraction
  needs that correction for use between the sampled temperatures.
- The [numerical record](../validation/steam_density.json) identifies
  the scripts and data in `agents/steam_density_20261213_0GnmWWED`.
  GEEKOM used 3 minutes 44 seconds of job time including two preliminary
  checks. Forty focused Python tests passed.

The ideal gas calculation remains the lab’s baseline. Saturated vapour
density is a candidate for an explicit option in the steam column.
The comparison tests numerical agreement with published curves. The
ocean temperature differences and the unresolved wind law limit the
precision of climate and lifetime predictions.
