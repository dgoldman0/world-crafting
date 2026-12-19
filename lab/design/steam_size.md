# Size and water loss near freezing

15 December 2026 · [Numerical record](../validation/steam_size.json) · [Mixed wind](steam_mixed_escape.md) · [Waterworld limits](waterworld_limits.md)

**In the tested winds, the estimated heat supply first falls short
at about 2,500–2,700 km radius.** The smaller end applies
when water that splits below the wind reforms there. The larger end
comes from the calculation in which every fragment reaches the
wind. If many fragments recombine, smaller worlds could retain
water longer than the [published transition at 1.48 m/s²](https://arxiv.org/pdf/1906.10561) suggests. The energy
comparison alone leaves the physical minimum open.

The calculation prescribes how fast each world would have to lose
water to exhaust its initial inventory in a billion years. The
worlds contain 40% water by mass, with a 275 K ocean beneath pure
steam and the same sunlight at 1.02761 astronomical units from a
solar twin. As a water molecule breaks up, more particles exert
pressure at the same mass density. The escaping gas can then be
cooler, so it loses less heat to radiation. This matters most
near the base of the wind, where the gas is dense.

## Which sizes change the result

The wind starts at 1 Pa. Sunlight splits water into hydrogen and
hydroxyl above and below that pressure. The first column gives the
share of the products formed **below** the wind that reach it.
The calculation includes further reactions in the wind in every row.
The two sizes in each row are neighbouring tests. At the smaller
radius, the estimated heat supply could cover the cost of the
prescribed flow. At the larger radius it falls short. Power refers
to a square metre of ocean.

| Share arriving | Gravity, m/s² | Radius, km | Mass, Earth masses | Possible surplus at smaller radius, W/m² | Shortfall at larger radius, W/m² |
|---|---:|---:|---:|---:|---:|
| None | 1.36–1.38 | 2,519–2,547 | 0.0216–0.0225 | 2.87 | 0.44 |
| Half | 1.43–1.45 | 2,617–2,645 | 0.0246–0.0254 | 2.38 | 0.79 |
| All | 1.48–1.49 | 2,686–2,700 | 0.0268–0.0273 | 0.42 | 1.18 |

These intervals describe the spacing of the tests. The results
depend on the wind profile and the supply of fragments, so the
intervals have no statistical interpretation. A shortfall weighs
against this particular route to rapid loss. A surplus leaves open
whether the gas receives heat at the right depth and escapes.

![The change to a heat shortfall moves from about 2,530 km to about 2,690 km radius as the share of fragments arriving from below increases.](../validation/steam_size.svg)

## What the published gravity requires

At 1.48 m/s² the lab’s [mass and radius relation](../../python/atmosphere/waterworlds/body.py)
gives a radius of 2,686 km and a required loss of 2.03 million kg/s.
In the most favourable case the lower atmosphere supplies fragments
from 12.56% of the water, and a further 42.80% splits in the wind.
The temperature required for pressure support falls from 350.3 to
217.6 K along the flow. At the original steam wind’s sonic radius
44.6% of the oxygen remains in water.

With only half the products from below, the gas needs to be hotter.
On the common comparison grid the heating requirement rises from
19.90 to 29.85 W/m², while the estimated supply rises from
20.32 to 23.04 W/m², leaving a shortfall of **6.81 W/m²**.
Even the undimmed brightness of a 275 K ocean would leave a
shortfall of 1.88 W/m² including the allowance for omitted weak lines.

### How long the fragments have to survive

The average upward speed follows from the imposed mass flux and
the density of saturated steam. Dividing a spherical layer’s mass
by the escape rate gives the time a parcel takes to cross it.
Weighting the travel times by where sunlight splits water gives
the following results for two [water absorption
prescriptions](https://arxiv.org/abs/2004.04185). Both use the
upper wind with full delivery. The median pressure and time refer
only to reactions below the 1 Pa base.

| Water spectrum | Median formation pressure, Pa | Median travel time, years | Recycling time for half to arrive, years |
|---|---:|---:|---:|
| Cutoff at 216.328 nm | 48.7 | 71.8 | 107.5 |
| Extrapolation to 230.413 nm | 68.8 | 98.2 | 143.8 |

The final column assumes that the fraction still separated after
time *t* is exp(−*t* / τ) and solves for τ across the production
layers. If τ were one year, about 3% of the products would arrive
in either case. These are requirements on transport and chemistry.
The actual time to reform water remains unknown. Vertical mixing,
diffusion or ascent in a small part of the atmosphere could move
the fragments much faster than the global mean flow. Complete
delivery requires especially effective transport or very slow recycling.

## How much radiation reaches the wind

In the [previous test](steam_mixed_escape.md) at 1.50 m/s², the
wind needed 59% of the extra power available if its lower boundary
radiated at 275 K in place of 213 K. The intervening steam absorbs
many of the same wavelengths as the escaping water. Even a generous
estimate of transmission credits only **31% of that extra power**.
With this change the required 22.57 W/m² exceeds the estimated
supply of 20.68 W/m² by **1.89 W/m²**.

At 1.48 m/s² with complete delivery, the finer calculation credits
12.54 W/m² of sunlight in water lines, 7.70 W/m² from below and
less than 0.003 W/m² for omitted weak lines. The gross emission of
20.23 W/m² through the two boundaries falls to a net requirement
of 20.10 W/m² after accounting for ultraviolet absorption,
dissociation, enthalpy and mechanical work. The possible surplus
of **0.14 W/m²** is smaller than the change with grid refinement.

| Test at 1.48 m/s² with full delivery | Required, W/m² | Available, W/m² | Required minus available, W/m² |
|---|---:|---:|---:|
| 275 K, comparison grid | 19.90 | 20.32 | −0.42 |
| 275 K, finer grid throughout | 20.10 | 20.24 | −0.14 |
| 275 K, alternative water spectrum on comparison grid | 20.48 | 20.56 | −0.08 |
| 273.16 K, comparison grid | 20.63 | 20.25 | +0.39 |

Near the melting point the smaller atmospheric extent requires a
hotter wind at the same loss rate. The sign changes even over
1.84 K. The ocean temperature and sunlight are imposed independently,
so this comparison leaves the orbit of a stable, thawed ocean open.

## Method and checks

The [mixed wind calculation](steam_mixed_escape.md) sets the pressure,
density and velocity profiles by fitting a steam wind at each size
to the inventory loss rate. Each species moves at the same speed.
The share of reaction energy credited from below equals the share
of fragments supplied. The calculation follows the flow to the steam
wind’s sonic radius. The sonic condition of the reacting gas,
energy transport between layers, separation of species, cooling by
fragments and subsequent escape remain unresolved.
Each test uses present solar irradiation and keeps the world at
its initial mass.

For the thermal radiation from below, the calculation divides
saturated steam into layers equally spaced in log pressure. Each
layer absorbs according to its midpoint pressure and temperature
and emits at the warmer face. A vertical path favours transmission
from depth. Only the same transition in the overlying wind and
underlying steam contributes to the attenuation test for a given
line. Neighbouring lines and the continuum could absorb more light.
The stellar calculation retains the previous geometry, in which
the lower boundary blocks direct sunlight on the far side.

The [Voigt profile](https://hitran.org/docs/definitions-and-units/)
combines thermal Doppler and pressure broadening. For each line
the calculation permits as much wind absorption as possible away
from its opaque centre, in the wings where more radiation reaches
the wind from warmer layers below.
At a frequency offset *x* beyond the maximum bulk shift *b*, an
absorber displaced that far requires either a thermal displacement
above *t* in magnitude or a pressure displacement above *x* − *b* − *t*.
The sum of these two tail probabilities, minimised over trial values
of *t*, limits the optically thin area beyond *x*. The smaller of
that area and the [total width allowance](steam_mixed_escape.md)
weights each increase in emerging brightness. This treatment favours
heating within the adopted line model. Actual heating also depends
on what fraction of absorbed energy thermalises.

The comparison grid uses 288 chemistry shells and 66 radiation shells,
with the finest spacing near the base where hydroxyl dissociates.
Increasing these counts to 576 and 98 raises required power by
0.20 W/m² at 1.48 m/s². Refining the attenuation calculation from
32 to 64 lower layers with finer frequency spacing and more weak
lines reduces the available power by 0.10 W/m² at fixed wind
resolution. The earlier 96-shell calculation at 1.50 m/s² reproduced
the original powers within 0.000001 W/m². Summing the four mass
fluxes recovered the prescribed rate within 0.000001 kg/s in all
19 winds. Refining the production layers and rays changed the
median travel time by less than 0.01 year for the cutoff spectrum.

The [numerical record](../validation/steam_size.json) identifies the
methods, inputs and results in
`agents/steam_size_20261215_Nz8y0HbC` on the research drive.
The earlier near-freezing inputs use `v2/` on GEEKOM only.
The 23 calculations used 457.03 seconds on one GEEKOM worker.
