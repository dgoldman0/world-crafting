# How much cloud water rain collects in steam

14 December 2026 · [Numerical record](../validation/steam_capture.json) · [Water budget](steam_transport.md) · [Waterworld study](waterworlds.md)

**Rain probably removes enough liquid cloud to favour heating in
the 310 K example with 0.5 mm precipitation radius.** The main
uncertainty is how much water splashes back into small droplets
that stay aloft. In the lower cloud, the falling drops should
hit about 99% of the droplet mass in their geometric paths. If
the same fraction sticks on contact as in an experiment in air
with a similar size ratio, about **60%** of the swept water joins
the rain. This is a working estimate of gross collection.
The impacts in steam are much faster, so the fraction that
merges in steam remains uncertain.

In the [previous column calculation](steam_transport.md), even
10% collection thinned the liquid cloud enough to turn a planetary
heat loss of 13.4 W/m² into a gain of 7.0 W/m² under complete
cover. The change occurred in both sets of radiation samples.
The calculation applied the same efficiency to rain and ice.
The high ice survived in both cases, while the liquid cloud
lost much of its capacity to reflect sunlight. The 10% case is
a comparison with a known heat gain. The precise efficiency
for zero net heating remains open.

| Assumed collection in both clouds | Liquid, g/m² | Ice, g/m² | Liquid captured / formed | Ice captured / formed | Net heating, W/m² |
|---|---:|---:|---:|---:|---:|
| 0% | 207.9 | 212.0 | 0% | 0% | −13.4 |
| 10% | 129.2 | 210.8 | 41.7% | 1.0% | +7.0 |
| 50% | 49.0 | 207.2 | 83.8% | 6.0% | +39.9 |

These are saved results for a 310 K ocean under the solar
spectrum at one astronomical unit. Each mean covers the last
three days of two runs for 0% and 10%, and one run for 50%.
Cloud mass refers to the area of the respective cloud layer
and power to the ocean area. The efficiency applies to a single encounter.
The two capture ratios compare daily mass transfers with gross
cloud formation. At 10%, for example, precipitation collected
74.8 g/m² per day while 179.5 g/m² per day of liquid formed.
A droplet can encounter several falling drops before it leaves
the cloud.

## What a collision can tell us

![An experiment in air measured 59% collection. At 0.5 mm radius in steam, the estimates exceed the tested 10% value, with the result depending on the choice of merger law.](../validation/steam_capture.svg)

[Ochs and Beard, PDF page 4](https://ntrs.nasa.gov/api/citations/19820015577/downloads/19820015577.pdf#page=4)
measured 59% collection in 12 runs with droplets of radius
17 µm and collectors of radius 326 µm, with a reported uncertainty
of ±10%. From a calculated contact efficiency of 94% they
inferred that about 63% of collisions led to merger. The ratio
of the radii was 0.052, close to the mass-weighted mean of 0.049
for encounters with 0.5 mm rain in the steam column.

For the air comparison the formulas use the same 94% contact
efficiency. The [Gunn and Kinzer data](../../python/atmosphere/rain/vendor/rainprops/data/gunn1949_r_m_v_mpers.csv)
give a collector speed of 2.68 m/s by interpolation in standard
air at 293.15 K. Using that speed for the approach and then
reducing it to 2 m/s changes the estimates by less than 0.1
percentage point. These are approximate speeds for the comparison.
The measured collection efficiency is independent of that choice.

At the measured sizes the combined Beard and Ochs prescription
gives 72% collection and the Low and List fit gives 66%.
The 94% estimate from the Straub fit is too high for that pair.
The small-drop term of the combined prescription on its own
gives 45%. The experiment helps judge the spread at one size
ratio in air. At the corresponding ratio in steam the approach
speed is nearly 9 m/s, and the intervening gas is water vapour
at about 708 Pa. Both the drainage of that gas during contact
and the production of secondary droplets could change.

## Liquid collection at three rain sizes

The table weights encounters by the mass of cloud water in the
path of the rain. The columns after contact include both contact
and merger. The last column isolates the small-drop term as a
sensitivity test. The ranges across formulas describe differences
between assumptions. Each size uses the saved cloud and rain
masses from its runs with collection switched off.

| Rain radius | Approach, m/s | Contact | Air merger rate | Beard and Ochs combined | Low and List | Straub | Small-drop term alone |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.3 mm | 4.02 | 99.2% | 62.5% | 76.1% | 66.2% | 98.4% | 38.9% |
| 0.5 mm | 8.97 | 99.4% | 62.6% | 76.2% | 70.2% | 97.8% | 22.1% |
| 1.0 mm | 21.78 | 99.5% | 62.7% | 76.3% | 73.7% | 97.2% | 6.3% |

At 0.5 mm, the middle 90% of the mass swept up geometrically
comes from droplets of radius 13.8–38.2 µm. The contact estimate
by number is 99.1%. Diverting enough droplets around the falling
drops to keep the cloud bright therefore looks unlikely. For
gross collection below 10%, less than about a tenth of the
droplet mass making contact could merge. The small-drop term
alone gives 22.1% collection by mass and 32.7% by number, since
the smaller droplets contribute more to the count.

The size range limits the comparison. For these small ratios of
radii the speed-dependent term in the combined prescription
changes very little with impact speed. This term determines the
merger probability for over 99% of the swept mass at 0.5 mm,
even though Jacobson gives a small particle diameter range of
200–800 µm for this term. Low and List used small drops at least
395 µm in diameter, and [Straub and colleagues](https://doi.org/10.1175/2009JAS3175.1)
used at least 350 µm. Even the largest droplet in the sampled
0.5 mm case is only 144 µm across. The three estimates
from 70% to 98% therefore depend on extrapolation. At 1 mm,
the small-drop term alone gives less than 10% collection.

### How fragments could change the result

For each kilogram of cloud droplets in the path of the 0.5 mm
rain, transferring the merger rate from air gives 0.626 kg of
gross collection. Returning 0.526 kg as suspended fragments would
reduce net removal to 0.10 kg. That return amounts to 84% of
the gross collection. Suppose the extra fragments come solely
from collisions in which the original droplet returns to the
cloud. Those collisions would have to eject about 1.43 times
the incident droplet mass from the rain itself. The number and size of fragments would also matter for
reflection.

[Gielen and colleagues](https://arxiv.org/pdf/1611.05670) studied
drops about 115 µm across striking a deep pool. Their criterion
for splashing, maximized over impact angle, reaches 68 at most
for the 0.5 mm rain case, below their threshold of about 130.
For 1 mm rain about 5.4% of the swept mass could exceed the
threshold at some angle. A pool differs from a freely falling
curved drop. This comparison tests one mechanism for ejecting
water. It leaves open rebound, delayed breakup and the survival
of small fragments in steam.

Holding the original liquid cloud fixed while applying the
inferred merger fraction from air would transfer 0.716 kg/m² per day to rain,
four times the 0.176 kg/m² per day of fresh liquid production.
As the cloud thins, fewer droplets remain available for capture.
Consequently an estimate of heat gain requires a fresh calculation
of the evolving cloud, including the effect of fragments on both
mass and number.

## Ice at 230 K

Falling ice encounters much less gas at 8.91 Pa. The estimated
molecular mean free path of 369 µm is comparable with the 500 µm
collector radius and exceeds the radii of the cloud particles.
The middle 90% of the swept ice mass comes from radii of
21.7–59.8 µm. For these particles a collision across the geometric
section is a useful limiting case. Sticking after contact is
much less certain.

| Falling ice radius | Mean approach, m/s | Mass swept, kg/m² per day | Share of new ice collected at 0.6% | At 2.1% | At 34% |
|---|---:|---:|---:|---:|---:|
| 0.3 mm | 10.31 | 0.684 | 0.22% | 0.72% | 11.90% |
| 0.5 mm | 21.36 | 0.151 | 0.06% | 0.19% | 3.18% |
| 1.0 mm | 58.65 | 0.045 | 0.02% | 0.07% | 1.17% |

The table applies three terrestrial formulas separately at 229.97 K
to the original columns with collection switched off. For the
first two, full contact and the sticking laws of Cotton and Lin in
[the SCALE description, equations 8.325 and 8.324](https://scale.riken.jp/archives/scale_rm_description-5.0.0.pdf#page=91)
give 0.615% and 2.05%, taking particle and vapour temperatures
equal. The third uses the overall aggregation efficiency from
[Kienast-Sjögren and colleagues, equation 20](https://acp.copernicus.org/articles/13/9021/2013/),
33.97%. None of those temperature laws accounts for impact speed.
[Gundlach and Blum, figure 9](https://arxiv.org/pdf/1410.7199)
found that the speed for sticking changed strongly around this
temperature for ice grains of mean radius 1.5 µm striking an
aggregate. Applying their speed threshold directly to the larger
particles would require a model of size, shape and surface structure.

At 0.5 mm, even complete capture at the saved encounter rate would
remove only about 9% of fresh ice production. Ice fragmentation
could also produce new suspended particles. The high cloud remains
important for heat loss to space even though direct collection
removes a small share of its ice in this example.

## Calculation and checks

The [water budget](steam_transport.md) supplies 1,296 half-hour
intervals from 27 saved days across nine runs. The size comparison
uses the six runs with collection switched off. Three further
runs with collection switched on test the reconstruction. The
calculation uses the gas properties, two particle distributions
and terminal speeds from the [cloud growth study](steam_growth.md).
The layers remain at the original pressures. All precipitation
in a run has the same radius.

For a collector of radius R falling at speed V relative to the
gas and a cloud particle of radius r falling at v, the encounter
rate per cloud particle is N π(R + r)² |V − v|, where N is the
number of collectors per cubic metre. The calculation infers N
from precipitation mass, local area, particle density and layer
depth, including the reduction in depth due to condensate loading.
It sums the rates over the 96 bins of the original spectrum
and integrates by the trapezoid rule. Weighting by the cloud
mass in each bin gives the mass swept per day. Weighting by
particle number gives the corresponding count.

- With local gravity g, the Stokes number S = v |V − v| / (g R)
  compares the time for the small particle to adjust to the gas
  with the encounter time. The contact fraction for laminar flow is
  `max(0, 1 − 0.42 / S^0.75)` from [Ohno and Okuzumi, equations 9–10](https://arxiv.org/pdf/1701.00917#page=4).
  At 0.5 mm the central 90% of the swept liquid mass has S from
  127 to 757. The gas mean free path of 5.8 µm in the lower
  cloud is small compared with a 500 µm collector. For ice the numerical record includes the formal
  extension of this expression into rarefied gas for comparison.
- The combined prescription takes the larger of two probabilities
  following [Seifert and colleagues, equations 1–3](https://doi.org/10.1175/JAS3432.1)
  and [Jacobson, page 336](https://web.stanford.edu/group/efmh/jacobson/Articles/IX/JASBreakupMZJ2010.pdf#page=3).
  The small-drop term uses the root of the decreasing cubic on
  the probability interval, clipped to its endpoints, with merger
  set to unity below 14 µm diameter. The second term depends on
  size ratio and impact speed. Low and List and Straub use the
  [lab's energy formulas](../../python/atmosphere/rain/breakup.py)
  with the steam study's water density of 1,000 kg/m³.
  [Bayley and colleagues, equations 10–14](https://gmd.copernicus.org/articles/19/6121/2026/)
  specify the merged surface energy used for the Straub comparison.
- The pool comparison uses equation 4 of Gielen and colleagues with
  the positive sign and coefficient 0.44. The Reynolds and Weber
  numbers use liquid properties, the small droplet diameter and
  the relative speed. At 275.20 K the [surface tension](https://iapws.org/documents/release/Surf-H2O)
  is 0.07536 N/m and the [liquid viscosity](https://iapws.org/documents/release/viscosity)
  is 1.671 mPa s.
- Reconstructing the collection rates from the half-hourly
  snapshots recovers the archived liquid and ice transfers to
  within 0.1% for the paired 10% case and the single 50% case.
  Doubling the bin count changes the liquid efficiencies by
  less than 0.01 percentage point. Removing the molecular slip
  correction from cloud droplet speeds alone changes them by
  less than 0.21 percentage point. Eight focused Python tests
  of the lab's rain calculations passed.

The [numerical record](../validation/steam_capture.json) identifies
inputs, source material and calculation files in the research
archive `agents/steam_collection_20261214_UrQrdnqh`. The two SCALE
equations were checked in the indexed document. The direct
archive transfer timed out, so the recorded hash for that source
identifies the equation note. No new simulation time was used.

Among the earlier tests, 50% collection gives a plausible
starting point for the rain. A separate test could keep that
value for liquid, use the lower ice efficiencies and return
different fractions of the collected mass as small droplets. The 310 K experiments
determine heat gain or loss under prescribed coverage. The fraction
of the planet clouded during daylight and the equilibrium ocean
temperature remain open.
