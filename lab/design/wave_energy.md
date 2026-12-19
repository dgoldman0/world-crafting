# Energy transfer from waves to the ocean across gravities

15 December 2026 · [Calculations and inputs](../validation/wave_energy.json) · [Ocean model guide](ocean_models.md) · [Earlier wave and oxygen study](wave_exchange.md)

**A wave can lose the same power per square metre at two gravities
while stirring different depths.** For example, mixing the upper
13.1 m of the water moon's ocean once at 1.50 m/s² would raise
its gravitational potential energy by 0.29 J/m². At twice Earth
gravity the same initial density differences over the same depths
would require 3.85 J/m².

The comparison below separates the power lost by waves from the
work needed to distribute bubbles, spray and oxygen. It uses saved
fields and analytical changes of scale. The proposed measurements
would determine how much of that power actually goes into each
process. The lab has yet to measure those fractions at either
extreme of gravity.

![The fraction of wave variance and breaking loss retained by two frequency ranges, alongside mechanical work at different gravities for fixed tasks.](../validation/wave_energy.svg)

## Which waves to include

For a comparison at the same phase speed and steepness, multiply
gravity by q. Divide lengths, water depth and times by q, and
multiply each frequency and wavenumber by q. A wave of half the
height then passes twice as often when gravity doubles. Wave
energy per area scales as 1/q because it varies as gravity times
height squared. Under the [Komen whitecapping formula](https://swanmodel.sourceforge.io/online_doc/swantech/node16.html)
used in the [archived wave study](wave_exchange.md#power-lost-from-the-waves),
the fraction lost per period stays fixed. The two changes cancel
in power per area.

This gives a check on the range of frequencies to retain. Each
of the 1,888 archived spectra from eight sites was rescaled while
keeping its 49 frequency bins. Integrating the rescaled breaking
loss gave **14.33 mW/m² at every gravity**, as required by this
construction. The last two columns include only the bins that would
fit inside the original lunar range of 0.00497–0.497 Hz.

| Gravity (m/s²) | Corresponding frequencies (Hz) | Variance inside lunar range | Breaking power inside lunar range |
|---:|---:|---:|---:|
| 1.50 | 0.00459–0.459 | 100% | 100% |
| 1.62422 | 0.00497–0.497 | 100% | 100% |
| 3.70 | 0.0113–1.132 | 99.1% | 69.4% |
| 9.80665 | 0.030–3.00 | 73.3% | 13.2% |
| 19.6133 | 0.060–6.00 | 4.14% | 0.164% |

At 3.70 m/s² the retained variance would give almost the same
root mean square surface displacement while omitting 31% of the
breaking power. Even the 0.03–3 Hz Earth range would cover only
75.5% of the rescaled power at twice Earth gravity, despite
retaining 99.4% of the variance. These fractions use the full
spectrum to calculate the breaking rate in each bin. Truncating a live wave model
would also change wave growth, the spectral moments and the
transfer between frequencies.

The lab's [SWAN wave model patch](../../models/swan/README.md)
already scales the frequency at which initial wind growth changes
slope. Extend the comparison to integrated breaking and its
distribution over frequency. For different wind speeds U,
compare the dimensionless frequency fU/g, fetch gX/U², depth
gd/U² and duration gt/U, recording air density, drag and the
direction of the wind relative to the waves. In the earlier
fixed 100 km fetch and 48-hour cases, energy per area divided
by mean period was 62–73% of Earth's value on the Moon. That
ratio measures a power scale. Actual loss depends on breaking.

The [gravity and surface tension terms](https://thales.mit.edu/bush/wp-content/uploads/2024/03/Lec-8-Waves.pdf#page=9)
in the dispersion relation have ratio σk²/(ρg) for surface
tension relative to gravity. At the top of the scaled band
this ratio increases from 0.16% at lunar gravity to 1.88% at
twice Earth gravity for σ = 0.072 N/m and ρ = 1,025 kg/m³.
At the much smaller scales of [air entrainment and bubble
breakup](https://airsea.ucsd.edu/wp-content/uploads/sites/10/2019/06/2016_Deike_Melville_Popinet-Journal_of_Fluid_Mechanics_vol_801.pdf),
surface tension, viscosity and turbulence influence which sizes
form. Check those scales independently of the large waves.

## What the power can do

These three calculations fix the physical task as gravity
changes. They use fresh water of reference density 999.89 kg/m³.
The mixing column gives the energy for a single event. The
other two give power for separate flows of gas and droplets.

| Gravity (m/s²) | Mix 13.1 m once (J/m²) | Take bubbles to 5 m (µW/m²) | Form drops and lift them 1 m (µW/m²) |
|---:|---:|---:|---:|
| 1.50 | 0.294 | 77.9 | 2.33 |
| 3.70 | 0.726 | 141 | 3.21 |
| 9.80665 | 1.924 | 231 | 5.65 |
| 19.6133 | 3.849 | 304 | 9.57 |

### Work against stratification

In the earlier [oxygen comparison](wave_exchange.md#oxygen-beneath-the-water-moons-surface),
keeping the top 13.094 m uniformly mixed doubled the oxygen
below 100 m over 896 days at a gas transfer velocity of 0.10 m/day.
That sets a depth to test. To calculate the gravitational cost of
mixing once, take depth z positive down and D(z) as the local
density gradient after removing adiabatic compression. Replacing
the initial density by its mean through H increases potential
energy per area by

    ΔPE = (g/2) ∫₀ᴴ D(z) z (H − z) dz.

For constant D this reduces to g D H³/12. For the table, D comes
from the [tidal study's stable profile](waterworld_tides.md#three-dimensional-response)
at common pressure within each layer, using D = ρ N²/g at the
original local gravity. The calculation keeps that gradient
fixed in metres and treats the top water as a plane layer.
The three saved vertical resolutions gave 0.293, 0.294 and
0.294 J/m² at 1.50 m/s².

This potential energy increase excludes dissipation. Whether
surface heating promotes mixing depends on temperature, salinity
and pressure. Warming [fresh surface water near 275 K](waterworld_oxygen_depth.md#can-surface-water-descend-to-the-ice)
towards its [density maximum](https://doi.org/10.1029/2021JF006288)
can make it sink, while cooling can strengthen the stratification.
Above that maximum the thermal response reverses.

Under the original density gradient the prescribed diffusivity
of 10⁻⁵ m²/s would require 0.479 µW/m² across the top 100 m
if density and oxygen mix equally. Count the work against the evolving gradient once.
Adding the full cost of mixing the same water again would
overstate the demand.

### Gas pushed below the surface

The [windless water moon](waterworld_tides.md#oxygen-taken-up-from-the-air)
absorbed 127.55 g of oxygen per square metre over 896 days.
An equivalent amount of oxygen at 275 K and 8,000 Pa occupies
1.272 litres per square metre per day. Use that volume flux V₀
to compare the work against buoyancy if all gas reaches depth
h before any oxygen dissolves. With isothermal ideal oxygen,
saturated water vapour of constant partial pressure and negligible
gas weight and curvature, the volume declines with pressure.
Integrating ρg V(z) gives the gross downward power per area

    P = p V₀ ln(1 + ρgh/p),    p = 8,000 Pa.

Isothermal compression of the oxygen requires this same work.
Count it once and track heat from condensing vapour separately.
Resurfacing gas can return mechanical energy to the water.
At a fixed *pressure increase*, the work is identical at every
gravity. The 5 m descent at 1.50 m/s² corresponds to just
0.38 m at twice Earth gravity.

The table assumes complete retention after descent. At 10%
retention the same oxygen delivery through bubbles alone would
require ten times the gas flow. On the water moon the gross
power at 5 m would then be **779 µW/m²**, already greater than
the **661 µW/m²** estimated by applying an Earth wave coefficient
to the [separate 5 m/s thin-air wind case](wave_exchange.md#power-available-to-move-the-oxygen). This comparison
illustrates the importance of depth and retention. Earlier
dissolution, returning bubbles, other gases and direct surface
exchange all change the requirement. Neither the gas flow nor
the Earth coefficient has been measured for this moon.

### Spray and heat

At a latent heat of 2.5 MJ/kg, evaporation of 0.4 mg/m²/s
requires 1 W/m² of heat. For that liquid mass flux, the table
counts the new area of spherical drops of radius 50 µm and
their elevation by 1 m. The work per kilogram is 3σ/(ρr) + gh
for drop radius r and height h, neglecting air drag and any
existing excess area of the parent surface. If only 10% evaporates,
forming and lifting enough spray for the same evaporation
requires ten times the mechanical power in this example.

Wind can lift drops after launch. When launch speed supplies the
height, count that kinetic energy once. Heat for evaporation
can come from the air, the drops and the sea. The [temperature
and salinity of returning drops](https://people.nwra.com/resumes/andreas/publications/JPO_March-2010.pdf)
affect the sea's heat and salt budgets. A small mechanical cost
can accompany a substantial heat flux, while actual evaporation
depends on drop production, flight, humidity and cooling.

## Measuring each transfer once

Use a common horizontal area, time interval and velocity frame.
For open water and ice, retain separate fluxes and area fractions
before taking the cell mean. Record energy stocks in J/m² and
rates in W/m². For each reservoir evaluate

    residual = input − output − net lateral export − change in stock / elapsed time.

Store integrated contributions at the coupling step, including
positive and negative parts separately. An unmeasured term leaves
the budget open. Averaging stresses before computing power loses
the correlation with velocity.

### From wind to breaking

In the [spectral energy and momentum balances](https://www.ecmwf.int/sites/default/files/elibrary/2021/81274-ifs-documentation-cy47r3-part-vii-ecmwf-wave-model_1.pdf#page=88)
the wind supplies energy to waves, and swell can move that energy
away from its source. Count signed wind input, exchange with
currents, changes in wave energy, propagation across boundaries,
transfers through the spectral limits, offshore breaking, surf,
bed friction and ice separately. For a stationary medium with
no current, integrating variance sources multiplied by ρg gives
power per area. With changing currents or depth, use the wave
action balance and retain the corresponding work on currents
and boundaries. The energy transferred by interactions among
waves cancels only over a complete conservative spectrum.

Budget vector momentum alongside energy. Subtract the stress
taken up by growing waves from the atmospheric stress available
directly to currents, and credit the momentum returned where
waves decay to the receiving water, ice or bed. Charge direct
work on currents at the local water velocity. Track momentum
given to airborne drops and returned on impact. Retain the
reaction to wave forces in the wave and current budgets.

For a common control area and time interval the offshore and
surf breaking losses together supply power to the receiving
reservoirs. The residual measures the imbalance.

    breaking loss = current work + turbulent input + gas work
                  + spray work + direct dissipation + residual

Include any change in stored foam energy and its export if
tracked separately. If a power estimate proportional to
friction velocity cubed substitutes for breaking loss, omit
the corresponding spectral loss from the sum of inputs.

### From breaking to heat and transport

Assign each transfer to its immediate recipient. For example,
if breaking creates turbulence that subsequently forms bubbles,
charge entrainment to the turbulence. If the crest entrains the
air directly, charge it to breaking. Use the same distinction
for spray. Record the change in interface area where energy
remains stored in foam, drops or bubbles.

| Reservoir | Inputs and outputs to measure |
|---|---|
| Currents | Direct stress work, wave forces, tidal work, pressure work, shear production, drag and transport. |
| Turbulence | Signed surface flux, internal injection, shear production, buoyancy conversion, returning particles, dissipation, transport across layer faces and numerical adjustments. |
| Droplets and bubbles | Work at formation, work by wind and water, changing kinetic and potential energy, surface energy, energy returned, drag losses and export. |
| Water and air | Heat from dissipation, radiation, sensible and latent exchange, heat and salt transported with water, phase changes and the compensating water reservoirs. |

A layer receiving energy through its upper face loses what
crosses its lower face. Sum the layers to cancel their shared
fluxes. Stable mixing increases gravitational potential energy.
Track dissipation as heat, and account for any heat that the
model discards. Keep work by unresolved tides separate from
shear and drag already calculated from resolved tidal currents.
Treat rain impacts as incoming mechanical energy and rainwater
as a mass and enthalpy flux.

For spray, balance launch against liquid return, net evaporation,
export and change in suspended water. Track the salt left behind.
Compare total evaporation including the response of the underlying
surface against the control. For each gas, balance entrainment
against return, net dissolution, export and change in bubbles
still under water. Include any dissolved gas transported in spray.
Keep [direct and bubble-mediated exchange](https://repository.library.noaa.gov/view/noaa/59658/noaa_59658_DS1.pdf#page=3)
separate. A bulk coefficient calibrated to both processes needs
a direct-only estimate before adding bubbles explicitly.

### What the ocean code can measure

In the [lab ocean configuration](../../models/mitgcm/README.md),
let e₁ be the turbulent kinetic energy per kilogram prescribed
at the surface and e₂ that at the first interface below it.
For a wet top pair the ocean model's optional surface flux
diagnostic, `GGL90flx`, gives the following after multiplying
by the reference density ρ₀ of 1,000 kg/m³.

    F = ρ₀ Kₑ(2) (e₁ − e₂) / (drF(1) hFacC(1))

Here Kₑ is the diffusivity for turbulent energy and the denominator
is the wet thickness of the first cell. Positive F supplies the
water below. In the eight archived Open Moon snapshots, e₂
exceeded e₁ over **3.8–8.1% of water area with currents** and
over **0% in isolated columns**. This measures the area with a
gradient favouring upward transfer at those instants. The archived
states lack the step's diffusivity and the amount added by the
interior minimum. The mean power in either direction remains unknown.

For a budget that follows the actual update, record e₂ immediately
after the implicit solve, before its lower bound of 10⁻⁷ J/kg
is applied. The optional flux diagnostic uses the value after
that adjustment. Save the adjustment separately as the increase
in specific energy times the mass per unit area of the
associated control volume divided by the elapsed time.
Use the actual wet thicknesses.
The surface minimum of 10⁻⁴ J/kg acts through F, while interior
adjustments supply a separate numerical source. Compare a
wave-dependent surface flux with the original boundary as
alternative experiments. Any prescribed background mixing still
requires an identified energy source.

## Checks before interpreting a coupled experiment

* **Conservation.** Check each reservoir and the combined budget
  on the same interval. In the [illustrative arithmetic](../validation/wave_energy.json),
  wind supplies 1,000 µW/m² to waves and incoming swell supplies
  200 µW/m². Of that power, 300 µW/m² increases wave energy,
  100 µW/m² dissipates at the bed and 800 µW/m² goes to breaking.
  The five mechanical budgets close exactly.
  Counting the 450 µW/m² turbulence share twice leaves
  a 450 µW/m² surplus. Omitting 60 µW/m² returned from bubbles
  gives opposite residuals in gas and turbulence that cancel
  in the total. Separate mass and heat examples include particles
  still in transit.
* **Gravity.** Start with similar spectra, then keep physical
  fetch, wind, basin geometry and duration fixed while changing
  gravity. Keep air density and rotation fixed in this second
  comparison, then vary them separately. Resolve changes in
  dissipation by widening the spectral band and refining it
  independently. Include incoming swell with zero local wind
  and a calm sea with zero waves.
* **Transport.** Under matched forcing compare the original
  turbulence condition with a wave flux, then separate bubble
  exchange from direct transfer at the same water motion.
  Measure net heat, water and oxygen crossing 5, 20, 40 and
  100 m over complete cycles. Compare changes with uncertainty
  from refinement and with the integrated budget residuals
  in the same units. A change smaller than either leaves its
  cause unresolved. Repeat the wind and buoyancy comparison
  under both [tidal histories](waterworld_tides.md).

## Evidence and limits

The [numerical record](../validation/wave_energy.json) identifies
the sources by revision and digest. The [earlier lab study](wave_exchange.md#records-and-checks)
supplied the spectra and ocean snapshots. The spectral check
multiplied frequency by q and divided the variance density per
Hz by q³. Solving the finite-depth dispersion relation by
bisection and recalculating the Komen loss reproduced the stored
power in every nonzero bin within 2 × 10⁻¹² relative. This checks
similarity within the chosen law. The uncertainty from spectral
rounding and the unobserved tail described in that study still
applies.

The upper ocean check used the tidal archive's three saved
profiles and reproduced its separate spherical calculation of
work through 100 m. The [ocean source](https://github.com/MITgcm/MITgcm/blob/fef697a599dd2ad9918d2876d17b68764d32f871/pkg/ggl90/ggl90_calc.F#L1114-L1151)
and [lab stress patch](../../models/mitgcm/wind.patch) specify
the boundary calculation. The research archive
`agents/wave_energy_20261215_X9BBAgNR` under
`/media/projectspace/world-crafting-research` contains the
calculations, checks and replay instructions. This stage used
zero new simulation hours. The coupled measurements remain
proposed.
