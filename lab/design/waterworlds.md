# Low-gravity waterworlds: the flagship study

At the author's direction of 2026-10-19, the lab's flagship study is a family of low-gravity waterworlds, after
Arnscheidt, Wordsworth and Ding (2019), "Atmospheric Evolution on Low-gravity Waterworlds", ApJ 881, 60
(arXiv:1906.10561, version 2, read in full that day). The Open Moon, compared with Terluna's results, remains the
lab's test case ([plan.md](plan.md)). The author set three aims, in order:

1. to evaluate the ensemble against the paper's findings, on worlds under steam alone, the class the authors
   studied;
2. to give the same worlds Gaean air, nitrogen and oxygen with water as its condensable, and find where that air
   lasts;
3. where it lasts too briefly, to work out the shield that would keep it.

The lab maps the family in one dimension first, then runs ExoPlaSim, CM1 and the wave model at a few worlds chosen
from the maps.

## The completed comparison

The lab closed stage 9 on 14 December 2026 as a **qualified reproduction**.
In the [saturated vapour density experiment](steam_density.md), the largest
difference in radiating area fell from 2.09% to 0.95%, within the 1.5%
tolerance. With the agreed allowances for escape, that variant passed
[all four numerical comparisons](../validation/steam_density.json).
The ideal gas baseline still exceeds the tolerance for emitting area.
The lab retains its existing defaults.

The fitted wind approximates the published lifetimes, while the printed
equations imply much longer water lifetimes. The cause of the discrepancy
remains open. Even with the fitted wind and revised heights, the ocean
at 2.3 m/s² and one astronomical unit balances at 310 K against about
319 K in the paper. Stage 10 examines which loss rates the available
energy and molecular collisions permit. The [physical limits](waterworld_limits.md)
on the worlds themselves require that independent test.

## What limits a liquid ocean

The [comparison of water lifetime and heat balance](waterworld_limits.md)
of 14 December 2026 separates the lower mass limit from the
inner orbital limit. At 1.5 m/s², two fits to the published figures
put the billion-year limit at 277 K and 270 K, on opposite sides
of freezing. The minimum mass therefore depends on how rapidly
water escapes near 273 K.

The [first physical test near freezing](steam_freezing.md) prescribes
the 2.10 million kg/s that would consume this world’s water in a
billion years. Over a 275 K ocean the ultraviolet heat available up
to sound speed exceeds the cost of warming and expansion before
radiative losses. By the radius where half the expansion work is
complete, however, the gas has received only 20–38% of the energy
needed there.

The [infrared calculation](steam_heat_balance.md) gives a much
larger loss. In the band near 6.3 µm alone the wind cools by
50–86 W/m², and radiation transfers heat outwards from the lower
wind. Under the reference assumptions, even a generous allowance
for absorption across the water spectrum falls short. This weighs
against loss at the prescribed rate as hot molecular steam.

In the [cold saturated atmosphere](steam_cold_hydrogen.md), direct
ultraviolet reactions could supply 18–19% of the hydrogen required
to consume the same inventory in a billion years if each molecule
affected eventually loses both atoms. If all that hydrogen escapes
in a neutral 400 K flow with two hydrogen atoms per oxygen atom,
about 93% of the associated oxygen escapes too. A layer enriched
in hydrogen could leave much more oxygen behind. The actual rate
depends on how the gas separates and how much intact steam escapes.

In a [mixed wind](steam_mixed_escape.md) at the same prescribed
loss rate, dissociation increases the particle count and lowers
the temperature needed to maintain pressure. With a base at 1 Pa
and all the fragments formed below reaching the wind, 45.7% of the
oxygen remains in water at the original sonic radius. The wind
needs 22.57 W/m² after crediting ultraviolet absorption. Estimated
absorption from the Sun and lower gas rises from 18.57 to 25.38 W/m²
when the lower boundary radiates at 275 K in place of 213 K.
When [saturated steam absorbs radiation from below](steam_size.md),
the generous heating estimate falls to 20.68 W/m². At the published
gravity of 1.48 m/s², equivalent to a radius of 2,686 km, the
same calculation approaches balance if every fragment from below
reaches the wind. Along the mean upward flow the median trip
takes 72–98 years.
If all the products formed below return to water there, a shortfall
appears even at 2,547 km radius. The minimum size thus depends on
how rapidly the products mix upwards and how soon they recombine.

For the [free oxygen left after escape](steam_oxygen.md), the
dissolved share at a surface temperature of 275 K rises from 30.5%
at 2,299 km radius to 36.9% at 3,998 km if the entire liquid
ocean exchanges oxygen with the air. With mixing restricted to
the upper 10 km, the share ranges from 0.79% to 1.62%.
The abundance of free oxygen depends on the composition of the
escaping gas and the reactions that consume oxygen.

On the 2,714 km world the upper 100 m in isolation could contain
8.02 mg of O₂ per kilogram under a million years of the assumed supply.
At that supply, mixing all the liquid gives 5.35 mg/kg
and more than 3,300 times the dissolved mass. In [tests with finite
exchange](waterworld_oxygen_depth.md), the concentration just above
the ice after a million years rose from below 0.001 mg/kg with
vertical mixing alone to 3.49 mg/kg when a current exchanged one
ocean mass through the surface layer over that time. At that
turnover rate, matching final oxygen pressure across all 15 sizes
at 8,000 Pa narrowed the range at the ice to 2.88–2.94 mg/kg.

In the [day-length comparison](waterworld_rotation.md), the wind
and the imposed current speed stay the same when the illumination
period changes. The influence of initial stratification on oxygen
transport persists over 12-hour to 29.5-day cycles. A separate
rotating water layer responds strongly to spin under the same
stress. For a full-depth current, moving about 0.9 ocean masses
in a million years gives bottom water half the surface concentration
under the reference mixing and supply assumptions. Whether such
a current develops depends on surface forcing and heat transfer
through the ice.

For a [water moon of a giant](waterworld_moons.md), tides can
drive currents directly and heat the rock, ice and liquid.
At a seven-day period, initial eccentricity 0.01 and tidal
response k₂/Q of 0.01, the moon of radius 2,714 km generates about
30 mW/m² around all four giant analogues. How long the power
lasts depends on the giant and any source of eccentricity.
In the coplanar Jupiter case, eclipses reduce incident radiation
by more than 6 W/m² even after light from the giant is included.
The [three-dimensional tidal comparison](waterworld_tides.md)
isolated the mechanical effect over 128 orbits. The upper
100 m moved nearly together, so at fixed background mixing
the oscillation changed oxygen uptake by less than 0.001%.
In the [surface exchange estimates](wave_exchange.md), a
continuously mixed layer 13.1 m thick would double the oxygen
below 100 m relative to the analytical diffusion case at fixed
gas transfer over those 896 days. In the [wave experiments](wave_mixing.md)
at 5 m/s, waves increased oxygen uptake over 59 days. As the
surface mixed, the water beneath it became more resistant to
stirring by currents. By day 896 the layer from 100 to 400 m
contained 32 g/m² of oxygen with waves and 55 g/m² in the control.

At 2.3 m/s² and one astronomical unit, the smallest sampled heat
gain under clear steam is 3.90 W/m². Evaporating and lifting intact
water at the billion-year rate would remove only 0.37 W/m² at
the same temperature, 480 K. Cloud reflection could close the
difference, depending on how much ice overlies the liquid cloud
in sunlight. The orbital range under realistic escape, the survival
of nitrogen and oxygen and any need for shielding remain open.

The [proposed comparison with nitrogen](waterworld_nitrogen.md)
would test how much water condenses out of rising air at four
ocean temperatures from 275 to 310 K. Comparing steam with
0.1 to 100 kPa of nitrogen on the same world isolates the effect
of a gas that remains in the air as the water condenses. An
oxygen comparison at the same dry pressure would follow.

## The reference study

Arnscheidt and colleagues modelled a world whose water makes up 40% of its mass, under an atmosphere of water vapour
alone in equilibrium with its ocean, the temperature following the vapour curve at every height:

| Part | In the paper |
|---|---|
| Size | R/R⊕ = 1.258 (M/M⊕)^0.302, the relation of Sotin et al. (2007) for waterworlds of 0.01 to 1 Earth mass (eq. 1) |
| Radiation | A one-dimensional line-by-line model (Schaefer et al. 2016; Wordsworth et al. 2017) on HITEMP2010's water lines, truncated and accurate below 1,000 K, under clear skies, with clouds' reflection folded into a surface albedo of 0.2 |
| Radiating surfaces | The heights at which the optical depth from the top reaches one, averaged over the outgoing spectrum for the emitting surface and over a blackbody at the star's temperature for the absorbing one, with gravity falling as (r_s/r)² (eqs. 3 and 4) |
| Energy balance | (r_SW/r_s)² ¼ (1 − A) F − (g r_s + L) Φ = (r_LW/r_s)² F_out, solved for the surface temperature over gravity and starlight (eq. 2) |
| Escape | An isothermal, transonic wind at the surface temperature, an upper bound on the loss; the water lasts M_water/(4π r_s² Φ) (eqs. 5–11) |
| Stars | The Sun, a blackbody at 5,772 K, and AD Leonis, a blackbody whose temperature, luminosity and mass the paper leaves unstated |

The lab compared four findings from the paper.

- as the surface warms, the emitting surface gains area on the absorbing one, so the outgoing radiation keeps rising
  and these worlds meet no runaway greenhouse (Figure 3, at g = 2.3 m/s², about 0.08 Earth masses);
- a habitable zone, bounded by the 273 K contour and a water lifetime of 10⁹ years, is at most about 0.08 AU wide
  around the Sun and 0.008 AU around AD Leonis, its inner edge set by escape (Figure 4);
- the zone closes, by the authors' conservative estimate, at g ≈ 1.48 m/s², 0.0268 Earth masses, essentially the
  same for both stars; below that gravity, liquid water lasts less than a billion years at every distance from the
  star, and the authors call the change the transition from "planet-like" to "comet-like" worlds (Section 3.3);
- a snowball whose star brightens generally skips the long-lived habitable state, except at very low ice albedos
  (Figure 5, for a Sun-like star, at g = 2.3 m/s² and ice albedos of 0.25, 0.32 and 0.4).

By the paper's escape equations as printed (eqs. 9 to 11), its worlds keep their water 600 to 310,000 times longer
than its text and figures report, so that the 10⁹-year lifetime meets 273 K at 1.29 m/s², 0.019 Earth masses; with
the square of the sound speed taken as 4/3 kT/m, near water vapour's adiabatic value, the computed lifetimes fall
within 6.4 K of Figure 3's ([../../notes/waterworlds.md](../../notes/waterworlds.md), 2026-10-19).

In the [steam comparison of 13 December 2026](steam_boundary.md), the
emitting area grew by 26.5% as the surface warmed from 350 to 598 K on a
world of 0.12 Earth masses. Over the same interval the area absorbing
starlight grew by 18.9%, so the stellar flux needed for radiative balance
alone increased by 6.4%. The original and shorter columns both exceeded
the 1.5% tolerance for the emitting area at 500, 550 and 598 K. The
separate comparison of water line lists on PyRADS profiles met the 3% criterion.

The [steam density experiment](steam_density.md) reduced the largest
area difference from 2.09% to 0.95% by using saturated vapour density
in the calculation of height above the ocean. The experimental variant
met all four comparison criteria with the existing allowances for the
wind. The ideal gas baseline retains its original result. At 2.3 m/s²
and one astronomical unit from the Sun, the new heights raised the
calculated ocean temperature by 0.06 K to 310.25 K, still about 9 K
below the published curve. Closer to the Sun, at 0.94 astronomical
units, the fitted wind gives 481 K and the printed wind gives 584 K.

The authors published no code or data tables with the paper, so stage 9 compares with its stated numbers and the
curves of its Figures 2 to 5. They set aside carbon dioxide's cycling, ocean chemistry and three-dimensional
dynamics, treat clouds through the albedo alone and the stars as blackbodies, and name more detailed escape and
three-dimensional cloud models as further work (Sections 2.1, 2.3, 4.1 and 4.3).

The [escape review](steam_escape.md) compared the gravitational work
at the fitted billion-year loss rate with solar heating. At 2.3 m/s²
and 0.95679 astronomical units, lifting intact water from the ocean
requires 0.301 W/m². Sunlight below 121 nm intercepted over a disk
of the planet's radius supplies 0.00128 W/m² per unit planetary
surface area at the 1954–2019 mean.

The [first wind test](steam_wind.md) compared the pressure of a wind
kept at ocean temperature with the pressure in the cooler saturated
column. Over a 440 K ocean at 1,309 km altitude the wind gives
12.29 Pa and the column gives 0.01 Pa. Starting at that lower pressure,
an isothermal wind needs 585 K for the printed loss rate and 1,178 K
for the fitted rate. These are required temperatures. Predicting the
rate requires the heating profile and the altitude to which the water
remains molecular and collisional.

In the [molecular study](steam_molecules.md) the gas at the printed
rates becomes rarefied before reaching sound speed. The gas at the
fitted rates remains collisional in the intact steam approximation.
At 480 K with heating from 0.01 Pa, direct ultraviolet absorption
in the two main spectral comparisons supplies up to 0.86 W/m² before
chemical costs, against a requirement of 6.55 W/m² at constant heat
capacity.

Using the heat capacity of steam at each temperature increases the
480 K requirement to 7.14 W/m². With the hot absorption data and one water molecule destroyed
per absorbed photon, the [initial reactions and water loss](steam_heating.md)
leave 0.187–0.194 W/m² before any chemical recycling. At 440 K they leave
0.141–0.152 W/m² against a requirement of 0.222 W/m².

The larger obstacle is [infrared cooling](steam_cooling.md). In the
440 K case the prescribed 1,178 K steam would lose about 2,170 W/m²
in the bending band alone. The gas could absorb about 258 W/m² in
a comparison that gives it direct sight of the ocean at the heated
base and counts overlapping lines separately. The next estimate of
escape needs to resolve where molecules split, where the remaining
gas can heat up and whether hydrogen escapes separately from oxygen.
The resulting ocean lifetime and temperature remain open.

The [hydrogen study](steam_hydrogen.md) tests destruction of the
ocean through loss of its hydrogen. In a well-mixed neutral atomic
gas at 400 K, the flux needed to empty the ocean in a billion years
would remove 98.7% of the oxygen as well. The two published 292 K
absorption prescriptions give direct photon counts equivalent to
16–33% of that water loss rate in the saturated 440 K case. The
products may recombine, and some water could escape intact.

Reducing escape cooling at fixed albedo warms the ocean. At 0.95
astronomical units the temperature rises from 466 K at the fitted
rate to 502 K at zero escape. An albedo increase from 0.2000 to
0.2068 would offset the difference.

In the [reflection calculation](steam_reflection.md), a smooth ocean
under clear steam reflects 5.6% of the incident sunlight back to
space at 310 K and 18.8% at 440 K, using the solar reference
spectrum with free scattering from 200 to 333 nm. At one astronomical
unit with the earlier radiative areas and zero escape cooling,
the ocean balances at 378 K. This comparison replaces the assumed
cloud contribution along with the rest of the prescribed albedo.
The additional net cooling needed to keep this case at 310 K is
50 W/m² per unit ocean area.

Tracing [rays through the spherical atmosphere](steam_shell.md)
replaces both effective areas. When each layer's mass also follows
from local gravity, the clear solar case at one astronomical unit
gains energy at all 17 temperatures tested from 275 to 600 K.
At 480 K, the smallest mean surplus is 3.90 W/m² with zero escape
cooling. At 310 K, the need for about 50 W/m² of net cooling persists.
Between 440 and 600 K the expanded atmosphere and ocean absorb
15.7% more sunlight and emit 15.8% more heat. The near cancellation
leaves little change in the stellar flux needed for balance, even
as the thermal emission increases.

[Prescribed liquid clouds](steam_clouds.md) at 275.2 K can offset
that heat gain. With 50 g/m² of droplets of effective radius 10 µm,
the ocean balances near 298 K at 50% coverage, 320 K at 45% and
333 K at 40%. The middle case comes close to the published 319 K
by a different treatment of radiation. The cloud fractions assume
equal weighting for sunlight and thermal emission. Adding 50 g/m²
of 30 µm ice at 230 K above the droplets cuts the cooling under
complete cover from 106.51 to 33.83 W/m² at 310 K, leaving a net
gain of 16.58 W/m². An estimate of the climate requires the sunlit
cloud fraction, particle sizes and overlap of the layers.

When [cloud mass and particle number evolve](steam_growth.md) in
these two layers, fresh ice can replace the ice lost to settling.
In one 24-hour cycle at 310 K under complete cover, the upper layer
retains 24 g/m² at its afternoon minimum. Cooling relative to clear
steam falls from 115.9 W/m² with liquid alone to 47.6 W/m² with
both layers. Net radiative heating is then 2.8 W/m². Increasing
the number of new droplets per kilogram of condensate or shortening
the cycle reverses the sign.
The upper layer would need 1.13 kg/m² of fresh vapour per day
to replace settling losses in that fixed profile.

In a [column conserving water](steam_transport.md), the vapour
rising through each pressure level balances the water falling
across it. With a precipitation radius of 0.5 mm, 2.85 kg/m² per
day evaporates from the ocean. Below the liquid cloud the net
evaporation of falling water supplies another 0.40 kg/m² per day.
The upper layer gains 1.60 kg/m² of vapour per day over its own
area and retains ice through the afternoon. With collection by
precipitation switched off, the planet loses 13.4 W/m² at 310 K
under complete cover. For radii from 0.3 to 1 mm, a linear mixture
with clear columns would balance at about 65–88% cloud cover.

When 0.5 mm particles collect 10% of the cloud particles in
their geometric paths, the liquid thins enough for the planet
to gain 7.0 W/m² under complete cover. With the saved sizes
and speeds, [collision estimates](steam_capture.md) favour enough
collection by rain to thin the liquid cloud. At 0.5 mm radius,
applying the merger fraction inferred from measurements in air
at a similar size ratio gives about 60% gross collection in steam.
Faster impacts could return fragments to the cloud. At the
same radius, even complete capture of the ice in the paths of
falling particles would remove only about 9% of the new ice at
the original encounter rate. The two layers therefore warrant
separate tests. Precipitation sizes, the return of fragments
and sunlit coverage remain open.

## The worlds

| Parameter | Values | Basis |
|---|---|---|
| Mass | About 0.016 to 0.1 Earth masses, g from 1.2 to 2.5 m/s² | The paper's Figure 4 |
| Water | 40% of the mass | The paper |
| Star and distance | The Sun at 0.9 to 1.15 AU; AD Leonis at about 0.145 to 0.18 AU | The paper's Figure 4 |
| Air | Steam alone; Gaean air | The author's direction of 2026-10-19; the Gaean air's composition and pressure are a choice for stage 11 |
| Rotation, in three dimensions | Locked to AD Leonis, turning once in about 36 days at 0.16 AU for a star of 0.42 solar masses, the seed's provisional mass; a stated day around the Sun | Proposed; the day around the Sun is a choice for stage 12 |
| Protection | None; then a shield where the Gaean air needs one | The author's direction of 2026-10-19; the lab proposes the least shield that keeps the air |

By the paper's relation, with Earth's air at 288 K for the scale height H and the horizon factor √(πR/2H):

| Mass (Earth masses) | Moon masses | g (m/s²) | Radius (km) | Escape speed (km/s) | H (km) | H/R | Horizon factor |
|---|---|---|---|---|---|---|---|
| 0.016 | 1.30 | 1.21 | 2,299 | 2.36 | 68.5 | 0.030 | 7.3 |
| 0.0268, the transition | 2.18 | 1.48 | 2,686 | 2.82 | 55.8 | 0.021 | 8.7 |
| 0.05 | 4.07 | 1.89 | 3,243 | 3.51 | 43.6 | 0.013 | 10.8 |
| 0.1 | 8.13 | 2.49 | 3,998 | 4.47 | 33.2 | 0.008 | 13.8 |

The Moon's escape speed is 2.38 km/s and Mars's 5.03 km/s. Below about 0.076 Earth masses H/R exceeds 0.01, where
the registry's thin-shell entry, B21, warns for both dynamical cores, and with horizon factors of 7 to 14, against
Earth's 35, every world of the family needs a curved-air ledger of its own (B13), as the Moon does.

The lab holds the family in two forms. It computes the one-dimensional survey over a grid of gravity and distance
within one product, as the authors computed theirs, and turns the few worlds chosen for the three-dimensional
models, the anchors, into world and scenario files of kind `illustrative`, each generated with its basis, as it
generates CM1's case families into explicit entries (architecture.md, "Specifications").

## The work, in order

1. **The reproduction** (plan stage 9). The lab rebuilds the paper's model in one dimension on its own
   radiative–convective column, whose non-dilute moist adiabat (Ding and Pierrehumbert 2016) holds from vapour-poor
   air to steam and which computes its heights with g = GM/r² (`python/atmosphere/radiative_convective/METHODS.md`).
   The stage adds hot water's lines, the radiating surfaces, the energy balance, the isothermal wind and the water's
   lifetime, and maps them as the authors did. Each difference from the paper's numbers and curves is listed with
   its cause, and an input the paper leaves unstated, such as AD Leonis's temperature, takes the value the author
   chooses, recorded with its source.
2. **The ensemble's physics on the steam worlds** (stages 10 and 11). The lab replaces the paper's simplifications
   with its own physics one at a time and measures how the maps change under each: measured or modelled stellar
   spectra, the Sun's TSIS-1 among them; escape driven by the star's X-rays and extreme ultraviolet, through stage
   10's tools; a wind that cools as it rises; and clouds beyond a fixed albedo. Around AD Leonis the star's brighter
   youth may strip such worlds of their water early, as the authors note (Section 4.1), so the lab follows the
   star's history of luminosity and of high-energy light.
3. **Gaean air** (stages 10 and 11). The lab then gives the same bodies Gaean air, holding their masses, water and
   orbits. Water condenses at a cold tropopause, and what passes it diffuses up to where its hydrogen escapes, while
   nitrogen and oxygen escape thermally, at rates the exobase's temperature sets, and as ions and the fragments of
   broken molecules. The lab maps four diagnostics apart for each star, since their boundaries may differ: liquid
   water at the surface, the water's lifetime, the lifetimes of the nitrogen and the oxygen, and a surface within the
   Gaean class's pressures and temperatures. A billion years is the first horizon, as the paper's is, and shorter and
   longer horizons are its sensitivities.
4. **Anchors in three dimensions** (stage 12). About three worlds for each star, chosen from the maps near the
   transition, inside the long-lived region and near its inner edge, run in Gaean air in ExoPlaSim: all ocean, over
   a slab ocean, locked to AD Leonis or turning around the Sun, their sunlight from the star's own spectrum. Each
   anchor's climate is compared with the survey's column at the same point. At one or two anchors CM1 resolves
   storms over the open ocean, under a star fixed in the sky where the world is locked, and SWAN computes the waves
   that the anchor's winds raise on the global ocean.
5. **Protection where it is needed** (stage 13). For each anchor whose Gaean air lasts less than the horizon, the
   lab finds the least attenuation of the star's ultraviolet, and the least shelter from its wind, that keep the
   air. It then designs the shield for a planet alone with its star: its station near the star–planet L1 point,
   where the star's light pushes on it as well, its size, its optics and its control. Terluna's designs for the
   Open Moon's shield and its loss response are the starting point.

## What the lab adds

- **Specifications** ([world_spec.md](world_spec.md)): rotation locked to the star, a surface all ocean and the
  star's GM, settled in stage 2; the water's share of the body's mass and air of steam alone, to come with stage 9.
- **ExoPlaSim's input writer** (stage 2, written): for an all-ocean world, ExoPlaSim's aquaplanet switch, with no
  surface files; for a world locked to its star, the synchronous mode and its substellar longitude, with PlaSim's
  own Sun clock; the star's light files from its own spectrum, checked on a seed waterworld of provisional values
  (`lab/worlds/waterworld-seed`); and, through patch 11, the ice-optics weights from that spectrum, which matter
  most around a red dwarf, whose light lies further into the near infrared than the Sun's.
- **The registry,** which refuses ExoPlaSim and CM1 for air whose main gas condenses, since both treat water vapour
  as a minor part of the air; a steam scenario runs in the one-dimensional column alone.
- **Tools in `python/`:** the steam column (stage 9), and Terluna's thermal column, exobase, escape and
  loss-response tools, brought over and generalised for any body and star (stage 10).
- **SWAN's adapter,** for the patched build in `models/swan/`, checked on the Open Moon against Terluna's wave
  records before it serves the anchors (stage 12).
- **Data,** each by pin after its rights review: hot water's lines from HITEMP, as the authors used; a spectrum of
  AD Leonis with its X-rays and extreme ultraviolet, and the history of its activity.

## Choices for the author, at their stage

- AD Leonis's temperature, luminosity and mass, which the paper leaves unstated (stage 9). Set on 2026-10-19 for
  the temperature and luminosity: the reproduction takes a 3,400 K Planck curve at the 0.0242 of the Sun's flux that
  the paper's Figure 4 implies, and the survey the star's measured 3,414 K and 0.0227 (Kossakowski et al. 2022). The
  mass enters only the locked worlds' rotation, so the author chooses it at stage 12; stage 2's seed red dwarf keeps
  provisional values until then.
- The reproduction's tolerances against the paper's numbers and its digitised curves, and how it compares the
  lifetimes, given the printed escape's difference from the paper's figures (stage 9). Set on 2026-10-19, in
  stage 9's acceptance check (plan.md).
- The Gaean air's composition and pressure, such as Earth's at 1 atm or the Open Moon's at 1.2 atm (stage 11).
- The day of the worlds turning around the Sun, and the anchors themselves (stage 12). Set on 2026-11-11 for the
  anchor near the transition: the Moon's 29.5-day solar day and the Open Moon's air at 1.2 atm, which make it the
  Moon's all-ocean twin in the comparison of ExoPlaSim with CM1 ([gap_series.md](gap_series.md)).

## Ocean depth at the three-dimensional anchors

Stage 12 uses a slab ocean. For the rotating twin, compare the local temperature range,
the hour of maximum evaporation and the fraction of rain falling at night when assessing
the choice of slab depth. On a locked world, the corresponding spatial comparison is
between the illuminated and dark hemispheres. A slab can store heat locally while the
atmosphere transports heat between them. Testing the contribution of ocean currents would
require a separate [comparison with a circulating ocean](ocean_models.md). The Open Moon
basin experiments supply a method for that comparison. Their cooling during adjustment
applies to those basins and initial profiles.

## Possible later additions

- A three-dimensional model of steam, an air whose main gas condenses, for which the registry refuses ExoPlaSim and
  CM1.
- Ocean heat transport between the illuminated and dark hemispheres of a locked world.
- Water brought to a smaller rocky planet, with its changed mass, size and gravity.
- The Moon at 1.0 atm, Mars at 1 bar and a slowly rotating Earth-like planet (architecture.md, "Decisions").
