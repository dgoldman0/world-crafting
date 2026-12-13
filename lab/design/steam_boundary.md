# Radiation from steam over a low-gravity ocean

13 December 2026 · [Numerical record](../validation/steam_boundary.json) · [Waterworld study](waterworlds.md) · [Methods and earlier comparisons](../../notes/waterworlds.md)

**Lowering the model top by 270 km reduced the infrared emission height
by just 12.5 m at 598 K.** That change removed less than 0.03% of the
52.26 km discrepancy with the height inferred from the published
emitting area.

The [reference study](waterworlds.md#the-reference-study) by Arnscheidt,
Wordsworth and Ding (2019) treats a world whose atmosphere consists of
water vapour in equilibrium with its ocean. As the ocean warms, evaporation
increases the pressure at the surface and the atmosphere expands. The area
from which the world radiates to space grows, as does the area over which
it absorbs starlight. Their ratio determines how strongly the two changes
affect the radiative balance.

## Changing the upper boundary

The test uses the world of 0.12 Earth masses in Figure 2 of the reference
study. Its radius in the lab is 4,224.75 km and gravity at its surface is
2.680 m/s². Each area factor is the square of the effective radius divided
by the square of the surface radius. The lab's column normally ends
at 0.01 Pa. To test the 1 Pa boundary used by Schaefer et al. (2016),
the calculation omitted the uppermost 20 layers. Pressures, temperatures,
altitudes and the number of molecules per unit area in each remaining
layer matched exactly.

![The infrared area exceeds the 1.5% tolerance at 500, 550 and 598 K. The height differences from Figure 2 span kilometres, while the effect of removing the upper layers spans metres.](../validation/steam_boundary.svg)

At a surface temperature of 598 K and pressure of 12.03 MPa, the
effective emission height was 851.65 km in the lab. For a planet of the
same radius, the published area factor implies 799.40 km. The
[area scale in Figure 2](../../notes/waterworlds.md#the-radiation-against-the-papers-figures-2-and-3-a-first-look)
provides the reference because the two vertical scales printed in the
figure disagree. The emission height would have to fall by 14.72 km to
meet the 1.5% limit.
At the original boundary, wavelengths where optical depth reached one
in the highest layer accounted for just 0.0081% of the outgoing infrared
flux.

| Quantity at 598 K | Published curve | Top at 0.01 Pa | Top at 1 Pa |
|---|---:|---:|---:|
| Emitting area factor | 1.414239 | 1.443811 | 1.443803 |
| Absorbing area factor | 1.214159 | 1.232228 | 1.232043 |
| Excess emitting area | — | 2.0910% | 2.0905% |
| Excess absorbing area | — | 1.4882% | 1.4729% |
| Outgoing infrared flux per unit emitting area, W/m² | — | 253.300 | 253.498 |

Both calculations exceeded the limit for the emitting area at **500, 550
and 598 K**. The other eleven comparisons met it. The separate area
differences partly cancel in the energy balance. At the original boundary
the emitting area divided by the absorbing area exceeded the published
ratio by 0.47–0.59% over the seven temperatures from 300 to 598 K.

## Why expansion matters

In the original calculation, each square metre of the effective emitting
surface radiated 253.30 W at every sampled temperature from 350 to 598 K.
Over that interval the emitting area grew by **26.5%** while the absorbing
area grew by **18.9%**. Expressed per square metre of ocean, the infrared
power escaping to space rose from 289.00 to 365.72 W/m².

With a fixed planetary albedo of 0.20, the incident stellar flux required
to balance radiation alone rose from 1,394.81 to 1,483.97 W/m², a **6.4%**
increase. Changing the top to 1 Pa altered that requirement by at most
1.38 W/m². This calculation isolates the radiative effect of expansion.
The [full energy balance](../../python/atmosphere/waterworlds/balance.py)
also includes the energy needed to evaporate and lift escaping water.

## Water absorption on matched atmospheric profiles

The separate radiation check uses moist air at constant gravity.
In the lab's earlier [reconstructed profiles](../../notes/waterworlds.md#hitemp2010s-lines),
the grid and saturation calculation differed from those in the original
validation. With the usual HITRAN2020 water lines, the outgoing infrared
flux on those reconstructions was 1.1–4.0% above the archived lab values.
PyRADS generated the original 60 levels of pressure, temperature and
humidity for each case. The lab solver then computed the radiation twice,
changing only the list of water absorption lines.

| Surface, K | Earth gravity, HITRAN2020 | Earth gravity, HITEMP2010 | Lunar gravity, HITRAN2020 | Lunar gravity, HITEMP2010 |
|---:|---:|---:|---:|---:|
| 250 | 194.83 | 195.19 | 179.63 | 180.05 |
| 280 | 263.98 | 264.62 | 224.70 | 225.25 |
| 300 | 290.90 | 291.55 | 235.10 | 235.68 |
| 320 | 298.78 | 299.33 | 242.90 | 243.43 |
| 340 | 299.24 | 299.60 | 244.43 | 244.75 |
| 360 | 296.58 | 296.80 | 242.33 | 242.50 |

Outgoing infrared fluxes are in W/m² at 9.8 and 1.6242 m/s² respectively.
The largest change from switching line lists was **0.246%**, at 300 K
under lunar gravity. All twelve cases met the 3% criterion.

On these profiles, the largest difference between the lab's current
HITRAN2020 flux and its earlier validation value was 0.0501 W/m², or
0.017%. On the earlier reconstruction the largest difference was
9.01 W/m², or 4.01%. Matching the profiles therefore accounts for
nearly all of the earlier discrepancy with the lab's own results.

The comparison against the archived output of the independent PyRADS
radiation solver gives a different measure. The largest departures were
2.41% with HITRAN2020 and 2.48% with HITEMP2010, both at 360 K under
lunar gravity. For that case PyRADS gave 236.63 W/m². The small change
between the lab's two calculations shows how little of the difference
with PyRADS can be attributed to this choice of line list.

## What remains open

The lab can retain the original 0.01 Pa top. The unresolved part of
the reproduction concerns **the height of the emitting region in hot,
pure steam**. Agreement on the moist air profiles extends only to 360 K.
The stellar flux, orbital distance and escape comparisons in the
[original study](../../notes/waterworlds.md#the-acceptance-check) keep
their previous results, including the separate treatment of the
discrepancy between the published escape equations and figures.

The next proposed test would calculate the thickness of the warm layers
with the saturated vapour densities already used for the heat of
vaporisation. Keeping pressures, temperatures and absorption fixed would
isolate the effect of assuming ideal gas density on the two effective
heights. Agreement after such a change would measure the sensitivity of
the geometry. The density convention behind the published curves would
still require independent confirmation.

## Scope and verification

- The steam calculation used the [original digitised curves](../../notes/waterworlds.md#the-acceptance-check),
  the 5,772 K stellar spectrum, ten levels per pressure decade, HITEMP2010
  lines and the MT_CKD 4.3 self continuum fixed at its 296 K value in
  warmer layers. Gravity decreased with altitude when calculating heights.
  Optical depth used layer masses at surface gravity. All 196 cached
  absorption files matched by hash. The 0.01 Pa calculation reproduced
  all 16 saved factors exactly, including two at 250 K beyond the plotted
  reference curves. The estimated figure-reading and numerical errors
  are about 0.1% each.
- The [profile calculation](../../python/atmosphere/waterworlds/column_check.py)
  used PyRADS version `c0a8647`, 100,000 Pa of dry air, saturation over
  liquid water, a diffusivity factor of 5/3 and both water continua from
  MT_CKD 4.3. Each profile ended at one ten-thousandth of surface pressure.
  The first five reached the 200 K temperature floor. At 360 K the
  uppermost level was still at 214.26 K and 17.18 Pa.
- The lab [validation record](../../python/atmosphere/radiative_convective/validation.json)
  contains two distinct reference series, the lab solver's fluxes and the
  independent PyRADS fluxes. The PyRADS series used its own absorption
  data, including MT_CKD 3.2 and the main water isotopologue. The present
  study reused those fluxes and ran the profile generator anew.
- GEEKOM took 43 seconds for the pressure comparison on one worker and
  29 minutes 33 seconds for the profile comparison on six workers.
  The [numerical record](../validation/steam_boundary.json) identifies
  the scripts and inputs in `agents/steam_boundary_20261213_BC4RXCh0`.
  The profile result is the lab product
  `products/hitemp-column-check/31ccc9e300e39972/check.json`.
  Fourteen focused Python tests passed, including checks on the shared
  pressure levels, optical-depth calculation and comparison limits.
