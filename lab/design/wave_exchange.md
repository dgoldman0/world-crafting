# Breaking waves, spray and oxygen in low gravity

15 December 2026 · [Numerical record](../validation/wave_exchange.json) · [Ocean model guide](ocean_models.md) · [Tidal experiment](waterworld_tides.md)

**In the water moon calculations, oxygen below 100 m responded
more to sustained vertical mixing than to faster gas transfer.**
Increasing the rate of surface gas transfer 5.2 times
raised the amount of oxygen below 100 m by 51% over 896 days.
Doubling vertical diffusivity through the column increased it
almost elevenfold. Those changes are independent sensitivity
tests. Breaking waves could change both rates, over different depths.

On the Open Moon, the coupled ocean model assigned the same minimum
surface turbulent energy to **71–82% of the water area** in eight
year-end snapshots. At wind stresses below **0.0267 Pa**, where
this minimum applies, an earlier wave calculation predicted increasing
energy loss from breaking crests as the wind strengthened. The
coupled ocean's surface condition could therefore miss variations
in stirring and also supply excess turbulence during calms.
The net bias remains open.

![Wave loss estimates across wind stresses in the earlier Near-side Sea study and oxygen below 100 m in independent water moon calculations.](../validation/wave_exchange.svg)

## Wave height and spray in low gravity

The clearest gravity comparison comes from Terluna's [matched wave
experiments](#records-and-checks). Each wind blew for 48 hours over
100 km of water, 1,000 m deep. Both gravities used the same air and
water densities, wind drag law and spectral treatment of breaking.
The significant wave height Hₛ is four times the standard deviation
of the surface elevation. The mean period T is the ratio of the
zeroth to first frequency moments of the wave spectrum.

| Wind at 10 m (m/s) | Earth Hₛ (m) | Moon Hₛ (m) | Earth T (s) | Moon T (s) | Moon/Earth Hₛ/T | Moon/Earth steepness |
|---:|---:|---:|---:|---:|---:|---:|
| 2.15 | 0.099 | 0.472 | 1.24 | 6.39 | 0.92 | 1.08 |
| 4.00 | 0.296 | 1.357 | 2.12 | 10.69 | 0.91 | 1.09 |
| 5.84 | 0.573 | 2.412 | 2.92 | 13.74 | 0.89 | 1.14 |

Under lunar gravity the waves grew 4.2–4.8 times as high and
took 4.7–5.2 times as long to pass. Their characteristic vertical
speed scale Hₛ/T fell slightly, while steepness estimated from
the deep-water wavelength gT²/(2π) rose 8–15%. Wave energy per
area, ρgHₛ²/16, increased 2.9–3.7 times. Determining the rate of
energy loss requires the spectrum and a breaking law. Neither
height nor stored energy measures the amount of spray.

Once a drop leaves a crest, its flight depends on size. At identical
launch speed in a vacuum, both rise height and time aloft vary as
1/g. For a **20 µm diameter** drop launched upward at 0.10 m/s in
the same still air, [Stokes drag](https://narac.llnl.gov/sites/narac/files/2024-02/UCRL-AM-212798.pdf#page=15)
limits the rise to about 0.088 mm on Earth and 0.111 mm on the Moon.
If lifted a metre by the air, the drop would take about 85 and
513 seconds respectively to settle that metre at terminal speed.
The calculation fixes the diameter and omits evaporation. Slower
settling prolongs exposure even when drag limits the initial rise.

Surface tension also changes the comparison at small scales.
With surface tension 0.072 N/m the capillary length
√[σ/((ρwater − ρair)g)] grows from 2.7 to 6.7 mm. The [transition
between spilling and plunging breakers](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/capillary-effects-on-wave-breaking/FEE287FB958B401CEE7450E27442CEA0)
depends on capillarity. The large waves alone leave the yield of
droplets and entrained bubbles uncertain.

## Power lost from the waves

For eight sites in the Near-side Sea, 236 simultaneous samples
at three-hour intervals span the second illumination cycle of
Terluna's older wave calculation. Its atmosphere used a sunlight
scale of 0.95, with a 50 m slab ocean. The wave
calculation used 1.404 kg/m³ air and 1,025 kg/m³ water. Those
densities belong to that experiment. The later full-sun ocean
calculations used different forcing and approximated the fresh
Near-side Sea as pure water.

Reconstructing the [SWAN wave model's Komen whitecapping
term](https://swanmodel.sourceforge.io/online_doc/swanuse/node28.html)
from the saved spectra gives a mean loss of **14.3 mW/m²** across
the 1,888 site samples. This is a model estimate of energy lost
from the resolved wave frequencies as crests break offshore.
The separate indicator for depth-induced breaking was zero at
these deep sites. It describes a different process from whitecapping.

| Wind stress within 5% of (Pa) | Site samples | Median wave loss (mW/m²) | 5th–95th percentiles (mW/m²) |
|---:|---:|---:|---:|
| 0.005 | 29 | 1.00 | 0.51–1.40 |
| 0.010 | 48 | 3.07 | 1.76–3.82 |
| 0.020 | 92 | 9.44 | 7.96–10.89 |
| 0.025 | 95 | 13.12 | 11.49–15.14 |
| 0.050 | 65 | 34.68 | 30.85–38.36 |

For wind stress magnitude τ and water density ρ, the water friction
velocity is u★ = √(τ/ρ). The mean of ρu★³ was 0.140 mW/m².
The ratio of mean wave loss to that scale was 102, close to the
coefficient 100 used in [one Earth estimate of wave energy
transfer](https://journals.ametsoc.org/abstract/journals/phoc/52/7/JPO-D-21-0218.1.xml).
The lunar calculation itself uses Earth-derived wave physics.
This agreement checks the order of magnitude within that treatment.

The depth over which the energy dissipates determines what
mixing it can drive. [Earth observations by Thomson and
colleagues](https://faculty.washington.edu/jmt3rd/Publications/Thomson_etal_2016a_surfaceturbulence.pdf)
place strong dissipation close to the moving surface. The wave
loss includes energy spent in that shallow water. Applying the
entire loss again at depth would overstate the available power.

### What the full-sun ocean already includes

The [coupled ocean](../../models/mitgcm/README.md) receives wind
stress every 1,800 seconds. The turbulence scheme prescribes
specific turbulent kinetic energy at the surface in J/kg as

    e_surface = max(0.0001, 3.75 × τ / 1,000)

where the reference water density is 1,000 kg/m³ and τ is in Pa.
The wind contribution exceeds the minimum above **0.0267 Pa**.
The coefficient 3.75 multiplies a **squared speed**. Treating
3.75ρu★³ as a measured energy flux would give the wrong budget.
The flux depends on vertical exchange with the water below.
Wind stress also drives currents, whose shear can generate turbulence
even when the surface value remains at its minimum.

| Full-sun case | Area at minimum, end of year 61 | End of year 62 | Year 62 intervals below or at threshold | Evaporative loss (W/m²) |
|---|---:|---:|---:|---:|
| Reference clouds, isolated | 80.1% | 71.1% | 75.0% | 63.36 |
| Reference clouds, currents | 82.2% | 71.4% | 75.2% | 50.81 |
| Ascent estimate, isolated | 77.9% | 74.3% | 76.9% | 63.98 |
| Ascent estimate, currents | 80.4% | 72.3% | 78.7% | 49.47 |

The first two percentages use the actual turbulent energy at
two instants per case. The third uses the magnitude of the mean
stress vector in each cell over each of 120 intervals of 71.5 hours,
weighted by water area including ice. Averaging can cancel changes
in direction and conceal brief gusts. The fraction of individual
1,800-second exchanges at the minimum remains unknown.

For comparison, 1,202 of the older wave samples fell below the same
stress threshold and accounted for 24.7% of their combined wave
loss. The two archives span different weather and sampling intervals.
Their comparison identifies a range of stresses worth resolving.
The difference between them gives no measure of missing power.

### How much gusts change the estimate

In Terluna's earlier cloud model over the Near-side Sea, rain
reached 5 mm/h somewhere in a 192 km square in 487 of 3,776
three-hourly snapshots. Those **12.9% of snapshots accounted for
28.7%** of the summed wind stirring estimate, ρu★³. Computing it
on the 6 km cells gave a value **6.5% higher** overall than
computing it from the box average of stress magnitude. During
the rainy snapshots the difference rose to 15.6%.

This comparison uses fixed air and water densities, so the ratio
can be calculated directly from the air friction velocity.
The cloud model relaxed the mean wind towards the older climate
calculation over two hours. The comparison measures spatial
averaging within one patch at 5° S. Finer gusts, larger storms
and the response of the waves remain unresolved.

## Spray, rain and heat

Terluna's separate South Pole–Aitken spray calculation used
a 301 K design climate and seawater with 35 g of salt per kg.
The central source emitted 1.019 g of salt per square metre of
sea per Julian year. At the assumed salinity this represents
28.1 g of original liquid water excluding salt. Evaporating that
entire mass at 2.5 MJ/kg would require **0.0022 W/m²**. Across
the five source estimates the corresponding range is
0.00076–0.0072 W/m². This limit applies to the original water
in the modelled particles, whose radii at 80% relative humidity
span 0.035–20 µm. Surf, coarser drops, sea foam and changes in
clouds fall outside it. The estimate from salt applies to this
salt sea alone.

In the [full-sun comparison](open_moon_cloud_seas.md#mixing-and-surface-heat-exchange)
with clouds estimated from ascent, a 1 W/m² change would require
0.0346 mm of additional evaporation per day, about 2% of the
mean with currents. Matching the entire 14.52 W/m² difference
between ocean modes would require a **difference** in extra
evaporation of 0.502 mm/day over all water. Equal additions in
both runs would cancel. These are comparison scales for heat
exchange, while the South Sea estimate describes an older climate
and one source of droplets. Evaporating drops can draw heat from
the air and [return cooler to the surface](https://journals.ametsoc.org/view/journals/phoc/51/10/JPO-D-21-0023.1.xml).
A heat budget must include the returning water and the response
of evaporation from the sea itself.

Rain also produces splash. With currents and the ascent estimate,
mean precipitation over water and ice was 1.378 mm/day. If all
of it struck liquid water as rain at 1, 2 or 4 m/s, the mean
impact power would be 8, 32 or 128 µW/m² from half the mass flux
times speed squared. These speeds sample the range of earlier
Open Moon drop calculations. Actual impact speeds, phase and
storm intermittency remain unresolved in these means.
[Freshwater experiments](https://doi.org/10.1371/journal.pone.0299998)
link rain to enhanced gas exchange and rapidly declining turbulence
over the first few centimetres.

## Oxygen beneath the water moon's surface

The [seven-day tide experiment](waterworld_tides.md) began
with oxygen-free fresh water at a surface temperature of 275 K,
oxygen pressure of 8,000 Pa and a 551 km ocean above high-pressure
ice. The changing tide moved the top 100 m nearly together.
To isolate the effect of surface exchange and mixing, the
calculation below uses the analytical solution for flat,
stationary water extending to great depth, with the same gas
pressure and constant solubility over 896 days. The reference
transfer velocity k is 0.10 m/day and the vertical diffusivity
K is 0.00001 m²/s, as in the upper kilometre of the tidal runs.

| Change from reference | Oxygen below 40 m (g/m²) | Oxygen below 100 m (g/m²) |
|---|---:|---:|
| Reference | 23.17 | 0.427 |
| k raised to 0.52 m/day | 30.94 | 0.644 |
| Surface always saturated | 33.48 | 0.731 |
| Upper 1 m mixed uniformly | 24.04 | 0.448 |
| Upper 5 m mixed uniformly | 27.86 | 0.550 |
| Upper 20 m mixed uniformly | 47.94 | 1.257 |
| K doubled throughout | 51.63 | 4.627 |

When only the top metre mixes uniformly, oxygen below 100 m
increases by 5%. Keeping the upper **13.1 m** uniformly mixed
doubles that inventory at the reference k. The calculation
includes the time needed to oxygenate this layer. Its thickness
is a diagnostic target for the next comparison. A breaking crest
could inject bubbles into a much shallower layer, with cooling,
shear or circulating water moving the oxygen farther.
The last row varies diffusivity at every depth to illustrate
the sensitivity to sustained transport.

### Bubbles below the interface

[Gas exchange through bubbles](https://doi.org/10.1029/2018GL078758)
can supply oxygen beneath the surface even when the top water
has equilibrated with the air. At the stated oxygen pressure
and temperature, a litre of gas contains about 0.112 g of oxygen.
The windless experiment absorbed 127.55 g/m² over 896 days,
equivalent to the entire oxygen content of **1.27 litres of
surface gas per square metre per day**. At 10% net retention
a bubble source alone would require 12.7 litres to match that
daily uptake. These conversions set a scale for measuring
entrainment. The two fluxes interact through dissolved oxygen.

For an oxygen and steam bubble at 275 K in water at the same
temperature, take vapour at saturation and ignore curvature.
Hydrostatic compression raises the oxygen partial pressure
to about 9,500 Pa at 1 m and 15,500 Pa at 5 m. Bubble size,
gas composition, lifetime and return to the air determine how
much dissolves. The saturated-surface row bounds transfer
through the flat interface alone.

### Power available to move the oxygen

In a [separate 59-day comparison](waterworld_oxygen_depth.md#heat-and-transport)
a 5 m/s relative wind through thin oxygen and vapour gave
0.00352 Pa stress and ρu★³ of 6.61 µW/m². The reference limit
on additional work against stable stratification was 15% of
that scale, or 0.99 µW/m² before accounting for depth and
local limits. The prescribed background mixing continued separately.

For comparison, sustaining the tidal experiment's background
diffusivity against its initial stratification through 100 m
requires 0.479 µW/m² if heat and oxygen mix equally. Local
tidal drag supplied just 0.004–0.007 µW/m². At the separate 5 m/s
wind stress, the nominal Earth estimate 100ρu★³ would be
661 µW/m². Only 0.072% of that power would cover the calculated
requirement if delivered at the necessary depths. Wave growth in
air of density 0.117 kg/m³ and the fraction of power redistributed
through 100 m are both uncertain. The energy comparison alone
leaves the mixing depth open.

The saved stable-column tests illustrate why the deposition
profile matters. At fixed wind, initial temperature contrast
of 1.4 K, heating cycle and intermediate resolution, the gas
transfer velocity averaged 0.5203 m/day to within 0.0001 m/day.
The limit on work varied as exp(−z/H)/H with depth z.

| Work limit as share of ρu★³ | Scale H (m) | Oxygen below 40 m after 59 days (g/m²) |
|---:|---:|---:|
| 3% | 60 | 0.019 |
| 15% | 60 | 0.538 |
| 75% | 60 | 13.238 |
| 15% | 20 | 0.976 |
| 15% | 160 | 0.104 |

At the same nominal 15% allowance, oxygen transport across 40 m
increased as the mixing concentrated near the upper density
gradient. Changing H also changes the mixing length. The 400 m
column includes 91.8% of the exponential work allowance at
H = 160 m and nearly all at H = 20 m, before local limits apply.

For deep renewal the next question is
whether currents intercept that water. In six [million-year
comparisons](waterworld_rotation.md) at matched resolution,
raising k from 0.10 to 0.52 m/day changed oxygen next to the ice
by at most 0.0042 mg/kg under prescribed circulation. Those
calculations specify the flow and omit a separate bubble source.

## A test that separates the mechanisms

First measure how much additional water moves across 5, 20,
40 and 100 m when a sea-state-dependent turbulence boundary
replaces the wind-based surface condition. Compare at matched wind,
buoyancy forcing, rotation, initial profile and time step. Retain
a control with the original minimum and record the turbulent
energy flux at every exchange. The floor sets an energy per mass.
The missing quantity for the comparison is power per area.

* Account for wind work on currents, changes in wave energy,
  wave propagation and dissipation separately. Partition breaking
  loss among near-surface dissipation, bubble entrainment, spray
  and turbulence exported downward. A wind-based estimate and
  a wave estimate of the same loss are alternatives.
* With identical water motion compare direct surface gas exchange
  alone with explicit bubble uptake. Subtract any bubble contribution
  already included in the bulk coefficient. Charge the atmosphere
  only for net oxygen lost after bubbles resurface. Diagnose the
  oxygen that remains below each depth.
* For heat and water, measure net evaporation after subtracting
  returning spray, the heat returned with the drops and the change
  in exchange at the underlying surface. Keep the energy needed to
  launch spray separate from heat consumed during evaporation.
  Account for rain impacts separately from freshwater input.

If oxygen rises near the interface while the amounts below 40
and 100 m remain unchanged within refinement error, the effect
is shallow. A change at depth under identical gas transfer would
identify transport as the cause. The same comparison under both
tidal histories would test whether the tide modulates that exchange.

The [energy comparison across gravities](wave_energy.md)
calculates the work of mixing to 13.1 m once, the cost of
submerging gas and the frequency range required to compare
wave losses. It also identifies the measurements needed to
separate turbulent energy transfer from numerical adjustments.

## Records and checks

The [numerical record](../validation/wave_exchange.json) identifies
the source commits, input files, SHA-256 digests and calculations.
The accompanying research archive is
`agents/wave_exchange_20261215_GJGkb1Q8` under
`/media/projectspace/world-crafting-research`. The analysis used
saved outputs and closed forms, with zero new simulation hours.

* **Terluna.** At commit `4af57a10`, the matched cases are the
  patched rows of `climate/waves/results/waves.json`. The older
  basin study uses `climate/waves/results/nearside.json`, the
  original hourly wave heights, wind tables and spectra at hours
  711 through 1,416. The source for salt is
  `research/studies/south_sea_ocean/results/spray.json`, annualised
  from year 10 at 6.5-hour intervals. The decisions register and
  the wave, ocean, aerosol, South Sea and rain studies distinguish
  the design cases. The spectra and wind records matched the
  segment hashes. The cloud model fields in the South Sea
  study's storm archive cover the Near-side Sea. Using records
  474–4,249 reproduced the archived ratios for gusts, calculated
  as the mean cube of the air friction velocity divided by the
  time mean of the spatial mean square raised to the power 3/2.
* **Wave loss.** For variance in each of 49 logarithmic frequency
  bins use Vᵢ = E(fᵢ) fᵢ Δln f. Compute total variance V,
  harmonic mean angular frequency ωₘ and mean wavenumber
  kₘ = (V / Σ(Vᵢ/√kᵢ))² with the model's frequency tail in those
  moments. Solve ωᵢ² = g kᵢ tanh(kᵢ d) at local depth d.
  The resolved loss in W/m² is
  ρg × 2.36 × 10⁻⁵ × (kₘ² V / 0.00302)² × ωₘ × Σ[Vᵢ(kᵢ/kₘ)²].
  The coefficients follow the archived SWAN 41.51 logs and
  routines SINTGRL and SWCAP. The estimate uses the recorded spectra
  at three-hour intervals and excludes dissipation beyond the
  printed band. The highest octave supplied 24.5% of the loss,
  so convergence in height alone leaves dissipation uncertain.
* **Spectral precision.** Reconstructed 4√V agreed with archived
  heights within 0.085%. A deep-water moment calculation on the
  same input agreed in power to 1.5 × 10⁻⁹ relative. Summing
  the 36 separately rounded directions produced 14.04 mW/m²
  against 14.33 from the frequency files. The difference exceeded
  the initial 1% check. All 92,512 bin comparisons fit the
  combined rounding precision, and using the frequency file for
  just the highest eight bins recovered 14.32 mW/m². Individual
  power estimates differed by up to 25%. The frequency file
  preserves weak bins more precisely.
* **Full sunlight.** The year-62 mean fluxes and eight turbulence
  snapshots use the reference and ascent archives named in the
  [paired comparison](open_moon_cloud_seas.md). The archived
  ocean files matched the recorded hashes. The 16 checks of
  precipitation, evaporation, evaporative heat loss and net heat
  supplied to liquid water agreed within 5 × 10⁻¹¹ in mm/day or
  W/m². The [stress patch](../../models/mitgcm/wind.patch) and
  ocean logs confirm the active boundary. Using the mean vector
  in ρu★³ yields a lower estimate by convexity, 102 µW/m² with
  currents under the ascent estimate. This is a stress scale.
* **Drop flight.** For diameter d and air viscosity μ, let
  τd = ρwater d²/(18μ) and v = (1 − ρair/ρwater)gτd.
  The rise at launch speed U is τd[U − v ln(1 + U/v)].
  With densities 1,000 and 1.4 kg/m³ and μ = 1.85 × 10⁻⁵ Pa s
  the initial Reynolds number is 0.15.
* **Oxygen.** For an instantly mixed layer of thickness h, the
  dissolved concentration C balances exchange k(Ceq − C) against
  storage h dC/dt and downward diffusion. Below depth z ≥ h,
  the Laplace transform of the inventory per area, divided by
  the equilibrium mass per volume, is
  √(K/s) exp[−(z−h)√(s/K)] k / [s(hs + √(Ks) + k)].
  Here s is inverse time. The closed form follows by factoring
  the denominator in √s. Independent numerical inversion
  reproduced 48 inventories within 5 × 10⁻¹⁴ g/m². With h = 0
  the three reference values reproduce the earlier planar control.
  The 0.427 g/m² below 100 m compares with 0.424 on the tidal
  grid and about 0.43 after vertical refinement. These checks
  concern the calculation, while the actual breaking rates, gas
  retention and mixing depths remain to be determined.
