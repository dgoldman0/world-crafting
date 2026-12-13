# How steam and the ocean reflect sunlight on a low-gravity waterworld

At Earth's distance from the Sun, a smooth ocean under clear steam
would absorb enough sunlight to warm past the lab's earlier 310 K
balance. The calculation with the solar reference spectrum gives
378 K when steam scatters light from 200 to 333 nm with zero
absorption in that band. At 310 K,
only 5.6% of the incident power returns to space. Keeping the ocean
at 310 K would require a further 50 W/m² of net cooling per unit
ocean area, for example through greater reflection by clouds.
Their thermal effect would also count toward that budget.

These are conditional balances for the [waterworld](waterworlds.md)
with gravity 2.3 m/s² and radius 3,760 km. The comparison preserves
the lab's absorption and emission areas at each ocean temperature
and omits cooling by escape. A separate test below varies that
cooling. At the hotter end of the range, the relative areas and
cloud effects each warrant an explicit calculation.

![Steam reflection rises with temperature and levels off near 19% for the reference Sun. The ocean temperatures at a given distance differ for the two spectra.](../validation/steam_reflection.svg)

## The effect of the spectrum

[Arnscheidt, Wordsworth and Ding (2019), sections 2.3 and
4.1.3](https://arxiv.org/abs/1906.10561) use an enhanced albedo of
0.20 to represent cloud reflection over liquid water. In the lab's
[reproduction](../../notes/waterworlds.md), this fraction reduces
the stellar input in the planetary energy budget. The clear cases
replace it with the fraction scattered or reflected back to space,
including multiple scattering between the vapour and the ocean.
Cloud scattering and cloud absorption are absent throughout these
clear cases.

At equal total irradiance, the 5,772 K blackbody supplies 12.0%
of its energy between 200 and 400 nm. The solar reference with its
short extension supplies 8.0% there. Rayleigh scattering favours
these short wavelengths, so replacing the blackbody by the Sun
decreases reflection as the atmosphere thickens. At 440 K the
vertical scattering optical depth is 3.50 at 550 nm. By then, the
ocean absorbs less than 1% of the incident stellar power. Most of
the remaining power heats the atmosphere.

| Ocean, K | Blackbody reflected | Sun reflected above 333⅓ nm | Sun reflected above 240 nm | Sun reflected above 200 nm | Sun absorbed by ocean |
|---:|---:|---:|---:|---:|---:|
| 310 | 6.60% | 4.83% | 5.58% | 5.64% | 54.87% |
| 380 | 17.92% | 12.92% | 15.23% | 15.34% | 11.87% |
| 440 | 21.61% | 16.00% | 18.65% | 18.76% | 0.95% |
| 480 | 21.94% | 16.23% | 18.93% | 19.05% | 0.20% |
| 600 | 22.07% | 16.30% | 19.04% | 19.15% | 0.02% |

Each percentage uses the full incident power as denominator. The
blackbody and ocean columns use the 200 nm limit. Water absorption
follows the line calculation down to 333⅓ nm. At shorter wavelengths
the three solar columns successively admit more reflected power
from a purely scattering band. Power below the specified limit
counts as absorbed. The 240 nm division tests sensitivity near the
[photodissociation threshold](steam_hydrogen.md). The extremes
bound this one missing contribution for the given scattering model.
Additional weak absorption within the line grid, atmospheric
products, clouds and ocean waves remain separate uncertainties.

## Where heating and cooling balance

| Distance, astronomical units | Fixed 20%, K | Clear blackbody, K | Clear Sun, K | Clear Sun above 240 nm, K | Clear Sun above 333⅓ nm, K |
|---:|---:|---:|---:|---:|---:|
| 1.000 | 310.25 | 365.54 | 377.72 | 378.34 | 394.35 |
| 0.980 | 348.84 | 382.18 | 401.53 | 402.64 | 446.05 |
| 0.960 | 425.07 | 407.55 | 466.60 | 471.16 | Surplus |
| 0.95679 | 445.69 | 413.80 | 489.95 | 495.64 | Surplus |
| 0.950 | 502.08 | 432.19 | 558.74 | 567.54 | Surplus |
| 0.940 | Surplus | 486.04 | Surplus | Surplus | Surplus |

The first two clear columns admit reflection down to 200 nm.
Surplus means absorbed sunlight exceeds thermal emission throughout
275–600 K. The temperatures come from linear interpolation in the
stellar flux required for balance on a 5 K grid. The decimals
identify calculations. The grid ends below the critical temperature
of water, so a surplus at 600 K leaves the hotter outcome open.

At 0.95679 astronomical units the fixed 20% case balances at 446 K.
The clear blackbody would cool this ocean and the clear Sun would
warm it. At 440 K with the Sun the cooling needed to restore balance
is 5.85 W/m². An increase in reflection from 18.76% to 20.14%
could supply it if thermal emission stayed fixed. The Sun at 0.94
astronomical units leaves a surplus of 6.01 W/m² even at 600 K.

For comparison, at 0.95 astronomical units the clear solar case
with reflection down to 200 nm balances at 559 K with zero escape
cooling, 554 K with the [printed escape law](steam_escape.md) and
476 K with the faster fit to the published curves. At one
astronomical unit all three give 378 K to the nearest kelvin.
The [wind energy calculation](steam_cooling.md) makes the faster
flow difficult to sustain as intact steam. The rate of loss from
a gas of changing composition remains open.

## Surface and atmospheric contributions

The following solar calculations change one input at a time,
using common wavelength samples and allowing reflection down to
200 nm. The smooth ocean row uses a separate sample from the
first table. The largest difference between their matched albedos
is 0.066 percentage points. In the local gravity case the pressure
difference across each layer is divided by gravity at its midpoint.
The continuum variations apply to sunlight alone.

| Reflected fraction | 310 K | 380 K | 440 K | 480 K | 600 K |
|---|---:|---:|---:|---:|---:|
| Smooth ocean | 5.650% | 15.411% | 18.820% | 19.106% | 19.212% |
| Black ocean | 2.812% | 15.196% | 18.817% | 19.105% | 19.212% |
| Diffuse ocean reflecting 20% | 13.005% | 16.299% | 18.836% | 19.107% | 19.212% |
| Local gravity | 5.706% | 15.667% | 19.126% | 19.482% | 19.777% |
| Scattering reduced by 10% | 5.449% | 14.735% | 18.286% | 18.604% | 18.724% |
| Scattering increased by 10% | 5.847% | 16.032% | 19.308% | 19.567% | 19.662% |
| Half continuum | 5.722% | 15.544% | 19.092% | 19.382% | 19.488% |
| Double continuum | 5.554% | 15.209% | 18.466% | 18.750% | 18.857% |
| Omit water lines below 400 nm | 5.657% | 15.597% | 19.356% | 19.760% | 19.956% |

At 440 K, changing the bottom boundary from black to 20% diffuse
reflection changes planetary reflection by 0.018 percentage points.
In comparison, adding the water lines between 333⅓ and 400 nm
reduces reflection by 0.535 percentage points. The optical
properties of the vapour matter more than the ocean surface in
these hot cases.

The effective area for solar heating also matters. The principal
comparison multiplies the absorbed fraction by the area from the
[previous column calculation](steam_density.md), which averages
the height of unit absorption optical depth under a blackbody.
Assigning each layer's absorbed power the area at its own midpoint
and keeping the original thermal emission would raise the solar
balance from 378 to 413 K at one astronomical unit. This is a test
of the area approximation. It omits grazing rays, changes to the
thermal calculation and horizontal propagation through curved layers.
The [spherical calculation](steam_shell.md) traces both stellar and
thermal rays through the same atmosphere. With local gravity for
optical depths, the clear solar case at one astronomical unit gains
energy at the 17 temperatures tested from 275 to 600 K with zero
cooling by escape.

## Calculation and checks

The [numerical record](../validation/steam_reflection.json) identifies
the inputs and the private research archive
`agents/steam_reflection_20261213_hhrbTld5`. The solar spectrum is
the lab's every hundredth sample of the [TSIS-1 Hybrid Solar Reference
Spectrum](https://doi.org/10.1029/2020GL091709) of Coddington and
colleagues, distributed by LASP through LISIRD. Between 202 and
2,729.9 nm its integral is 97.45% of 1,361 W/m². Blackbody tails
scaled to the remaining power complete the comparison. Both spectra
have 1,361 W/m² at one astronomical unit.

The 312 original absorption files used here retain HITEMP2010
water lines and the MT_CKD 4.3 self continuum, with its coefficients
fixed at 296 K in warmer layers. The extension uses the same line
cut and cross-section calculation from 25,000 to 30,000 cm⁻¹, with
729 line centres including overlaps at the join. The original and
extended grids agree exactly at 25,000 cm⁻¹ for all 156 layer
states. The continuum interpolation ends at 19,980 cm⁻¹.

The [IAPWS water index](https://iapws.org/public/documents/cMTlA/rindex.pdf)
sets specular Fresnel reflection at the saturated liquid–vapour
interface and molecular polarizability in the dilute limit.
The [Rayleigh cross section](https://lmdz-forge.lmd.jussieu.fr/mediawiki/Planets/index.php/Rayleigh_scattering)
uses a [depolarisation ratio](https://doi.org/10.1063/1.434794) of
0.0003 and is 3.33 × 10⁻³¹ m² per molecule at 300 K and 550 nm.
Polarizability and refractive indices use the nearest limit outside
261.15–773.15 K or 0.2–1.1 µm, retaining the inverse fourth power
of wavelength in scattering. Dense steam correlations and
polarisation of the radiation are omitted.

For a uniform planet the incident flux weights each cosine μ by
2μ, equivalent to unit diffuse radiance for the plane-parallel
column. Four Gauss directions per hemisphere resolve the scalar
Rayleigh phase function after averaging in azimuth. The calculation
combines each layer's reflection and transmission matrices,
including repeated reflection. At each temperature a stratified
sample of about 24,576 wavelengths uses one angle per hemisphere.
The mean difference between four angles and one on a second sample
of about 2,048 wavelengths corrects that estimate. Both samples
use eight spectral intervals with their exact grid weights.

- In five single-layer tests the response matrices agreed with
  direct matrix exponentiation within 10⁻¹³. A conservative slab
  preserved unit flux to 10⁻¹⁴. Splitting each layer into equal
  halves changed spectral reflection by less than 2 × 10⁻¹⁴ at the
  three temperatures tested.
- Across six temperatures from 310 to 600 K, increasing the samples
  to about 65,536 and 4,096 or using four angles directly on about
  6,144 independent wavelengths changed reflection by less than
  0.034 percentage points. Increasing four angles to eight on a
  common sample changed it by less than 0.013 percentage points.
  These checks measure numerical sensitivity within the stated
  physics.
- One GEEKOM worker used 60.20 seconds including a 0.25 second
  stop for a missing file list. The original list was copied and
  its hash verified before calculation. This comparison used zero
  additional climate simulation hours.
