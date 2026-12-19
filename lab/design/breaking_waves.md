# Bubbles, spray and the depth of wave mixing

15 December 2026 · [Numerical record](../validation/breaking_waves.json) · [Energy budget](wave_energy.md) · [Ocean model guide](ocean_models.md)

**Breaking waves could trap considerably more air in low gravity
if smaller, slower crests can also entrain gas.** On the same
archived Near-side Sea waves, two assumptions about the smallest
effective breaker give **145 and 653 litres of air per square metre
per 24 hours**. For each litre that returns to burst, the
largest change in spray mass among the tested assumptions comes
from varying which bubble sizes can eject jets. Measuring either
quantity alone would leave the depth of mixing uncertain.

On a separate water moon, keeping the upper **13.1 m** mixed
[doubled the oxygen below 100 m](wave_exchange.md#oxygen-beneath-the-water-moons-surface)
in a calculation with prescribed transport over 896 days. Mixing
the initial layer once would cost only **0.52%** of one day's
assumed wave energy at 1.50 m/s². A prediction of oxygen uptake
requires the depth and duration of stirring as well as the
fraction of oxygen that dissolves before bubbles resurface.
The comparisons below use existing spectra and density profiles.
Neither world has a measured gas flux or a predicted mixed depth
from these calculations.

![Air entrainment at six minimum breaking speeds in the older lunar sea calculation, alongside depths that three fractions of one day’s assumed wave energy could mix in the water moon profile at three gravities.](../validation/breaking_waves.svg)

## How much air the crests trap

Eight sites sampled every three hours through the second
illumination cycle give 1,888 equally weighted spectra. The
[earlier wave calculation](wave_exchange.md#power-lost-from-the-waves)
used 95% sunlight, a 50 m slab ocean for the atmospheric forcing,
air density 1.404 kg/m³ and wave-model water density 1,025 kg/m³.
These are site averages under that forcing. The later full-sun
ocean and the water moon have different winds and densities.

[Romero's breaking model](https://doi.org/10.1029/2019GL083408)
estimates breaking crest length from the variance in each wave
direction and frequency. Applying equations 11–29 to the saved
spectra gives **8.22 mW/m²** of breaking loss. The Komen formula
used to grow those waves gives **14.33 mW/m²**. Each estimates
the same loss. Evolving the spectrum with Romero's formula could
change the comparison.

For each frequency f, the deep-water wavenumber k is (2πf)²/g
and the crest speed c is 2πf/k. In every band contributing to
loss, k times water depth exceeds 21. With variance V in a band
of width Δln f, saturation B = k²V/(2Δln f). Distribute B by the
observed directional fractions per radian. The cumulative mean
square slope includes half the current bin. Integrate Romero's
directional crest density over k dk dθ using the mean wave direction
and wind coefficient 0.9. For crest length per area L in the band
and s = max(√B − √0.0011, 0), sum

    Power per area       P = (3.8 ρ/g) Σ L s^(5/2) c⁵
    Gas volume flux      Q = (3.8 χ/g) Σ L s^(3/2) c³

The reference gas calculation uses χ = 0.2 and counts only waves
with c ≥ 2 m/s. This speed limit draws on [Earth observations
of visible breaking](https://doi.org/10.1002/2017GL072883).
At the archived lunar gravity of 1.62422 m/s², those bands account
for **1.98 mW/m²** and an estimated active whitecap area of
0.055% of the water. The median gas flux is 25 L/m² per day,
the 95th percentile 703 and the largest tenth of samples contribute
59% of the total. A day denotes 86,400 seconds throughout.
Winds below the 4 m/s lower end of Romero's tuning runs account
for 1,273 samples and 7.9% of the gas.

### The threshold for entrainment

Moving the speed limit from 2 to 1.5 or 2.5 m/s changes the
mean from 145 to 394 or 60 L/m² per day. Halving χ halves each
volume. For an alternative gravity dependence, take c²/g as
the length scale and preserve the ratio of gravity to surface
tension forces, the Bond number ρc⁴/(gσ), at onset. With water
density ρ and surface tension σ fixed, the speed limit then
scales as g to the one-quarter power. This tests one possible
dependence. Air density, viscosity and wave shape can also
affect which crests trap gas.

For [geometrically similar waves](wave_energy.md#which-waves-to-include)
the speed distribution stays fixed. The 2 m/s rule therefore
gives 145 L/m² per day throughout. The alternative gives the
following results. Counting a fraction of the band cut by the
threshold assumes uniform flux per logarithmic frequency within
that band. The two lunar estimates remain well separated after
this change, at **175 and 676 L/m² per day**.

| Gravity (m/s²) | Constant Bond number threshold (m/s) | Flux by band centre (L/m² per day) | Flux with partial band (L/m² per day) |
|---:|---:|---:|---:|
| 1.50 | 1.25 | 653 | 707 |
| 1.62422 | 1.28 | 653 | 676 |
| 3.70 | 1.57 | 394 | 394 |
| 9.80665 | 2.00 | 145 | 175 |
| 19.6133 | 2.38 | 95 | 83 |

## How deep the bubbles and waves act

At the lunar 2 m/s threshold, χ times the selected power gives
0.396 mW/m² of buoyancy work. Dividing by ρgQ gives **0.14 m**
of displacement if the whole gas volume moves once at constant
volume. With the lower lunar threshold, more air shares the
available work and the equivalent displacement falls to **0.084 m**.
This permits a small fraction to go much deeper. Taking the entire
145 L/m² per day to 5 m would require 13.9 mW/m² before accounting
for compression or recovery during ascent. Track energy returned
to the water as gas rises.

In [Ruth and colleagues' tank experiments](https://doi.org/10.1029/2022GL099436),
bubble counts below the peak decayed over a distance comparable
to the characteristic amplitude a₀ = Hₛ/√8, where Hₛ is significant
wave height. For the lunar samples a₀ averages 0.53 m. The
largest estimated slope a₀k at the spectral peak is 0.145,
below the experimental range 0.17–0.35. The wind to phase speed
ratio also differs, with a maximum of 1.82 against 5.5–10.9 in
the tank. The numerical record includes an extrapolation of
their exponential tail as a diagnostic only. A bubble count at
depth measures neither the volume injected there nor the depth
over which dissolved oxygen mixes.

The spectra give a separate estimate of [Stokes drift](https://arxiv.org/abs/1601.08092),
the net horizontal motion of water particles due to the waves.
At depth z, sum the vectors of magnitude 2(2πf)kV exp(−2kz)
along the direction of each component, using bands with k times
depth to bed at least five. Averaging the resulting local speeds
gives **33.3 mm/s at the surface, 3.26 at 5 m and 0.62 at 13.1 m**.
Omitting the highest octave reduces the surface value to 27.2 mm/s.
Mean speed falls to 10% of its surface value at 4.92 m in the
lunar sea and at 0.82 and 0.41 m for similar waves at Earth
gravity and twice Earth gravity. The vertical gradient of drift
can drive circulation in sheared water. Its effect on vertical
exchange requires the current and density profiles.

## What bursts and what splashes

To isolate the effect of gravity on bursting, take one litre of
gas reaching the surface as spherical bubbles. Apply [Deike and
colleagues' drop production laws](https://doi.org/10.1029/2022AV000750)
for jets and the two modes of film breakup. Use an illustrative
continuous number density per unit radius proportional to R^(−3/2)
from 60 µm to 1 mm and R^(−10/3) from 1 to 10 mm, normalized by gas
volume. The change of slope approximates the size at which surface
tension resists turbulent breakup. In a coupled calculation the
spectrum of bubbles returning to burst will depend on their
motion, breakup, coalescence and dissolution.

The assumed litre contains 268,000 bubbles, 94% smaller than 1 mm
in radius but only 6.8% of the volume in that size range. If the
same spectrum applied at injection, the 145 L/m² per day estimate
would correspond to **39 million bubbles per square metre per day**.
Creating that much spherical interface from scratch would require
0.140 mW/m² at 0.072 N/m. Existing surface area folded into the
wave and its subsequent destruction affect the net cost.

Use density 1,000 kg/m³, viscosity 0.001 Pa s, surface tension
0.072 N/m and a contaminant Schmidt number of 1,000 throughout
the drop comparison. Integrate the gamma distributions of initial
drop radius from equations 1–4 with shape 11, weighting by the
third moment for liquid mass. As gravity falls, larger bubbles
can produce jets under the assumed capillary limit.

| Gravity (m/s²) | Capillary length (mm) | Liquid launched per litre of gas bursting (g) |
|---:|---:|---:|
| 1.50 | 6.93 | 11.97 |
| 1.62422 | 6.66 | 11.42 |
| 3.70 | 4.41 | 6.97 |
| 9.80665 | 2.71 | 3.78 |
| 19.6133 | 1.92 | 2.48 |

At lunar gravity, flapping films produce 86 million of the
88 million drops per litre in this calculation, while jets
produce over 99% of the mass. The film fits include saltwater
data and the fine-drop estimate remains uncertain in fresh
water. More importantly for the mass, [Berny and colleagues](https://doi.org/10.1029/2021GL092919)
describe water jets from bubbles up to about 3 mm in radius.
Counting jets only from bubbles up to that size while keeping
the whole gas distribution cuts the lunar estimate to **4.24 g/L**.
Truncating the underlying bubble population at 3 mm and
redistributing the litre among smaller bubbles gives **12.29 g/L**.
Measuring the size distribution and determining which bubbles
produce jets are separate requirements.

If all 145 litres returned with the original spectrum, complete
evaporation of the drops launched below 40 µm in radius would
consume 0.12 W/m² at 2.5 MJ/kg. Moving the change of slope in
bubble abundance from 0.5 to 2 mm changes that estimate from 0.40
to 0.040 W/m². Heat for evaporation comes from air and water.
Larger drops can exchange heat and water before falling back.
Net cooling depends on that return and on changes to evaporation
through the underlying surface.

Direct splashing needs a separate test. In three Earth plunging
breakers, [measured air pocket cross sections](https://doi.org/10.1017/jfm.2023.379)
were 2,222, 3,457 and 4,134 mm². The [companion drop measurements](https://doi.org/10.1017/jfm.2023.378)
counted 657, 839 and 1,122 drops of diameter at least 100 µm
crossing upward 1 cm above maximum crest height per event per
metre of crest. Interpolating in pocket area from the weakest
and strongest events predicts 957 for the middle event, 14%
high. The pocket can vent and the count includes several
production mechanisms. Compare modelled crossings at that same
height and diameter, separating impact and later bursting before
adding sources.

## Oxygen exchange on the water moon

At 275 K with 8,000 Pa of oxygen and saturated water vapour, a
litre of gas at the flat surface contains 0.112 g of oxygen.
The [windless tidal calculation](wave_exchange.md#bubbles-below-the-interface)
absorbed the equivalent of 1.27 such litres per square metre per
day. How much of the oxygen in a submerged bubble dissolves in
the first seconds depends strongly on the surrounding water.

For a controlled comparison, place the same illustrative size
distribution at a fixed depth in fresh water at 1.50 m/s².
Weight each radius by the initial oxygen molecules in it.
At depth h let p = 8,000 Pa + ρgh. With surface tension
σ = 0.075 N/m, the gas pressure attributable to oxygen in a
bubble of radius R is pᵦ = p + 2σ/R. The solubility in the
[tidal experiment](waterworld_tides.md) gives a water to gas
concentration ratio α = 0.0471 at equal oxygen pressure.
[Han and Bartels](https://doi.org/10.1021/jp952903y) give oxygen
diffusivity D = 1.03 × 10⁻⁹ m²/s at 275 K.

For bulk dissolved oxygen equivalent to pressure p∞, the initial
fixed-radius [diffusion solution of Epstein and Plesset](https://doi.org/10.1063/1.1747520)
gives the fraction lost by time t as

    3Dα (1 − p∞/pᵦ) [t + 2R√(t/(πD))] / R².

The square-root term accounts for the steep concentration gradient
as a new bubble meets the water. Dropping that term isolates
steady diffusion at the same radius.

| Depth | Initial oxygen in water | Dissolved in 1 s | Dissolved in 10 s | Steady diffusion alone in 10 s |
|---:|---|---:|---:|---:|
| 1 m | Oxygen-free | 0.205% | 0.688% | 0.057% |
| 1 m | Surface equilibrium | 0.035% | 0.119% | 0.011% |
| 5 m | Oxygen-free | 0.204% | 0.685% | 0.057% |
| 5 m | Surface equilibrium | 0.100% | 0.335% | 0.028% |

At 1 m in oxygen-free water, the 10 s estimate would require
**185 L/m² per day** of surface-equivalent gas to match the
earlier uptake through bubbles alone. This conversion has no
lunar sea forcing in it. For water already equilibrated at the
surface, compression allows more oxygen to dissolve at 5 m.

The fixed-radius estimate is most reliable at brief exposures.
For the smallest bubbles in oxygen-free water the estimated
loss reaches 67% in 10 s, enough to change the radius appreciably.
A separate calculation allowing shrinkage under steady diffusion
gives half-loss times at 1 m of 14 s for 60 µm bubbles and
3,811 s for 1 mm bubbles. Both calculations omit bubble rise,
turbulent renewal of the boundary layer and competition for
unsaturated water. Actual retention requires these processes
and the evolving radius together.

## Work needed to mix the surface layer

In a [separate water moon calculation](wave_exchange.md#power-available-to-move-the-oxygen)
a 5 m/s wind through thin air gave a water friction velocity u★
corresponding to ρu★³ = 6.61 µW/m². Assume a wave power of
100ρu★³ for 24 hours. This Earth-based estimate sets a common
scale, with actual wave growth in air of density 0.117 kg/m³
still uncertain.

For the [initial stable density profile](wave_energy.md) let
G(z) = ρN²/g_local be the density gradient inferred from the
squared buoyancy frequency at depth z. Keep G fixed when varying
gravity g. Homogenizing from the surface to H increases
gravitational potential energy per unit area by

    ΔE(H) = (g/2) ∫₀ᴴ G(z) z (H − z) dz.

Inverting this relation gives the depth that the available
work could mix once. At 1.50 m/s², converting 0.1%, 1% or 10% of the
assumed day's energy into potential energy gives **7.3, 16.8
or 42.7 m**. For the same fractions at twice Earth gravity
the depths are **3.0, 6.6 or 15.2 m**. These fractions span a
sensitivity test. The work to reach 13.1 m consumes 0.52%, 3.37%
and 6.73% of the assumed daily energy at water moon, Earth and
twice Earth gravity. Energy released near the surface may
dissipate before reaching the base of the layer, and heating or
freshening can restore the stratification.

## Proposed experiment

The proposed column calculation uses the following transfers
to connect a breaking event to subsequent mixing. Start with a
bubble injection rate S(R,z) per water volume per unit radius.
Its integral over radius and depth, weighted by each bubble's
surface-equivalent volume, must equal Q. Reject injection
profiles that require more work against buoyancy than the
assigned share of breaking power. Account for compression
through the varying volume in the [buoyancy integral](wave_energy.md#gas-pushed-below-the-surface).
For a local dissipation
rate ε per kilogram, use the [Hinze diameter](https://doi.org/10.1017/jfm.2022.604)
(We_c σ/(2ρ))^(3/5) ε^(−2/5) as a gradual transition for breakup.
Vary the critical Weber number We_c within the Earth comparisons.
A tenfold increase in ε reduces this diameter to 40% of its
former value at fixed fluid properties and We_c.

For transport, group bubbles by gas content m in moles excluding
water vapour. Convert the source S to a source Sₘ per mole using
the local pressure. Recover radius at each depth so that vertical
diffusion conserves gas as bubbles expand and contract. For mixtures
track the moles of each species. In a column with depth increasing
downwards, let w denote the downward water velocity, v the positive
rise speed, K the turbulent diffusivity, n the number per water
volume per mole and ṁ the rate of gas exchange per bubble,
positive into the bubble. For a single gas the number balance is

    ∂ₜn + ∂z[(w − v)n − K ∂z n] + ∂m(ṁ n) = Sₘ + breakup + coalescence.

Conserve gas moles during breakup and coalescence. Apply the
oxygen exchange with each bubble to the local dissolved inventory,
allowing the flux to reverse in supersaturated water.
The upward crossings at the surface determine the spectrum
available for bursting. Use the following tests together.

1. **Test production against Earth measurements.** Compare
   predicted active breaking, bubble counts by depth and drop
   crossings with the observation limits of each experiment.
   Reserve separate wave cases for verification. Distinguish
   splashes at impact, wind stripping from crests, film drops
   and jets. Retain both entrainment thresholds where the
   measurements leave their gravity dependence unresolved.
2. **Follow the particles.** Distribute the gas volume by radius
   and depth subject to the buoyancy and interface work budget.
   Evolve bubble moles, radius and pressure
   through descent, turbulent transport, rise and return. For
   spray use [size-dependent flight and heat exchange](https://doi.org/10.1175/JPO-D-13-0245.1).
   Integrate velocity under gravity and drag, mass under vapour
   diffusion, and temperature from sensible heat and evaporation.
   Return surviving water, dissolved gas, salt and enthalpy to
   the sea on impact. Replace any bulk exchange already attributed
   to these processes.
3. **Measure sustained mixing.** Compare the existing ocean
   boundary with a wave energy flux under the same winds and
   buoyancy forcing. Vary bubble exchange, spray and drift-driven
   circulation separately and together. Check [energy transfers
   and numerical minima](wave_energy.md#measuring-each-transfer-once)
   at each step. After a tracer pulse, record how long the
   tracer stays uniform, measuring contiguous depth within 5%
   of the surface excess above background while that signal
   remains resolvable. Repeat at 2% and 10%. A layer can remain
   uniform after stirring subsides. Use fresh pulses and turbulent
   flux across 13.1 m to test continued stirring. Track density
   and net heat, water and oxygen crossing 5, 20, 40 and 100 m.
   Compare a wave pulse with repeated forcing and follow the
   return of stratification.
4. **Separate gravity from the environment.** Use similar waves,
   then fixed fetch and wind duration. Change air density,
   rotation and tides separately. Keep fresh water in the
   Near-side Sea (0.14 g/kg), salt water in South Pole–Aitken
   (35 g/kg) and pure water in the 275 K oxygen comparison.
   Repeat with finer spectral, particle, depth and time
   resolution. Report changes smaller than the refinement
   spread or the conservation residual as unresolved.

A proposed first round of Earth comparisons and reduced column
tests has a ceiling of **60 minutes on one GEEKOM worker**.
Time a small subset first. The [earlier upper-ocean work](waterworld_oxygen_depth.md)
used 136 seconds including its controls, with no explicit
particle populations. The new timing will determine how many
cases fit. Three-dimensional circulation and simulations that
resolve individual breaking crests require separate estimates.

## Records and checks

The [numerical record](../validation/breaking_waves.json)
identifies the inputs, equations, assumptions and sensitivity
cases. The source files for all 1,888 spectra matched the
recorded digests. The sum across 36 directions in each of 49
frequency bands agreed with
the one-dimensional spectra within the saved precision. Directions
lost to rounding account for 0.0059% of variance. Using the
directional files alone changes the reference flux from 144.61
to 144.58 L/m² per day. Assigning the current bin's entire slope
to either side of the cumulative integral gives 131–158 L/m²
per day.

Rotating every direction by 70° preserved band rates to within
10⁻¹¹ of the peak band value. Calm spectra gave zero production.
Independent analytical and numerical integrals agreed on drop
moments and initial diffusion. Solving for mixed depth reproduced
the previous work at 13.1 m. Moving from the middle to the finest
saved density grid changed the inferred depths by at most 0.16%.

The private research archive under
`/media/projectspace/world-crafting-research/agents/breakers_20261215_evnfjY48`
contains the calculations, checks and replay instructions.
This stage used zero new simulation hours.
