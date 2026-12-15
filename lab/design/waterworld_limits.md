# How small and how close to a star can a waterworld keep a liquid ocean?

15 December 2026 · [Study aims](waterworlds.md) · [Numerical record](../validation/waterworld_limits.json)

**The minimum mass depends on how quickly water escapes from a
world barely warm enough to thaw.** At a surface gravity of
1.5 m/s², the wind equations printed by
[Arnscheidt, Wordsworth and Ding (2019)](https://arxiv.org/pdf/1906.10561)
permit a liquid ocean lasting a billion years up to 319 K. Fitting
the wind to two different features of their figures puts the limit
at 276.6 K or 269.7 K. The second fit removes the entire liquid range.
In the [physical comparison at 275 K](steam_size.md), the rapid
loss of water requires more heat than the estimated supply above
roughly 2,500–2,700 km radius for the winds tested. The uncertainty
depends strongly on how many fragments of water reach the wind.

**Closer to the star, retaining water can make the ocean hotter.**
Escaping water removes heat. On the larger world tested under the
solar reference spectrum, steam would have to escape about 11 times
too fast to remove even the smallest clear-sky heat surplus at
Earth’s orbital distance. Clouds could supply the missing cooling.
The paper may overestimate the stabilising effect of atmospheric
expansion, while its assumed wind may underestimate water lifetime.
A longer water lifetime alone therefore gives little assurance
of a temperate ocean. The survival of nitrogen and oxygen and the
need for protection remain separate questions.

![At 1.5 m/s² two fits put the lifetime limit on opposite sides of freezing. At 2.3 m/s² the smallest clear heat gains at three orbits exceed the cooling from steam loss over a billion years.](../validation/waterworld_limits.svg)

## Scope of the results

The [comparison with the published study](waterworlds.md#the-completed-comparison)
closed on 14 December 2026. The following estimates distinguish what the
lab could reproduce under the published assumptions from the physical
limits still under investigation. The [project plan](../../PLAN.md#decisions)
records this division for a possible separate paper on waterworlds.

## How small can the world be?

The paper uses 273 K as the threshold for liquid water. Water makes
up 40% of the initial mass, and the lifetime equals that inventory
divided by a steady loss rate. This tests whether a world can be
warm enough and lose water slowly enough at the same time. Following
the star and atmosphere through a billion years is a separate test.

In the [reproduction with saturated vapour density](steam_density.md),
the lab used the paper’s expanding radiating areas, a fixed albedo of
0.20 over liquid water and blackbody spectra for both stars. The
following variants change only the multiplier on the square of the
isothermal sound speed in the escape formula. The minimum gravity
is where the lifetime reaches a billion years at 273 K. Orbital
widths are for **one world at 1.5 m/s²**, in astronomical units
(AU), the scale of Earth’s orbit.

| Wind prescription | Minimum gravity, m/s² | Minimum mass, Earth masses | Lifetime limit at 1.5 m/s², K | Width around the Sun, AU | Width around AD Leonis, AU |
|---|---:|---:|---:|---:|---:|
| Printed equations, ×1 | 1.292 | 0.0190 | 319.3 | 0.08171 | 0.00926 |
| Fit to the reported transition, ×1.2722 | 1.480 | 0.0268 | 276.6 | 0.00949 | 0.00128 |
| Approximate fit to Figure 3, ×4/3 | 1.520 | 0.0287 | 269.7 | None | None |
| Faster sensitivity test, ×1.42 | 1.575 | 0.0313 | 261.3 | None | None |

The paper’s **1.48 m/s² and 0.0268 Earth masses** are useful
comparison values. At 1.5 m/s² the world has 0.0277 Earth masses
and can lose at most **2.10 million kg of water per second** on
this lifetime criterion. Even the two close fits move the lifetime
limit from 3.6 K above freezing to 3.3 K below. The
[figure readings](../../notes/waterworlds.md#the-printed-escape-against-the-papers-figures)
also differ at 2.3 m/s², where the billion-year marks in Figures 3
and 5 correspond to about 445 and 427 K. The lab’s fits measure
how much the conclusions change across these readings. The physical
escape rate and the minimum mass remain open.

The [near-freezing calculation](steam_freezing.md) tests the rate
that would consume the initial water in a billion years. For a
275 K ocean at 1.5 m/s², the proposed wind absorbs enough ultraviolet
energy in total before radiative losses. By the time the gas has
done half its expansion work, the energy left after splitting and
ionisation supplies only 20–38% of the cost up to that point.
The shortfall persists for both choices of reaction products and
at the neighbouring gravities.

In the [infrared test](steam_heat_balance.md) at 1.5 m/s² and 275 K,
the isothermal winds need a further 29–93 W/m² even with the
brightness of a 275 K ocean from below. Molecular conduction vanishes
at uniform temperature and supplies little heat even in a separate test
with a large temperature gradient. The deepest wind approaches balance
when several assumptions change together. The calculation keeps the
steam intact, triples the line strengths, omits the stimulated emission
correction for incoming radiation, slows collisional relaxation and
restricts rotational emission to the densest gas.

In a [cooler saturated column](steam_cold_hydrogen.md) sunlight
initially releases 21,000–23,000 kg/s of neutral hydrogen atoms.
Crediting both atoms in each affected molecule gives 42,600–45,100
kg/s, at a further energy cost. Consuming the inventory in a billion
years requires 235,000 kg/s. If both atoms escaped in a neutral flow
at 400 K with the atomic proportions of water, the hydrogen would
drag about 93% of the associated oxygen along. Raising the hydrogen
abundance to 90% by number at the same hydrogen flux reduces that
share to about 20%.

Of the [oxygen that becomes free O₂](steam_oxygen.md), about a
third dissolves if circulation reaches the base of the liquid
ocean at 551 km depth on the 1.5 m/s² world. Restricting exchange
to the top 10 km reduces the dissolved share to 0.98%. With two
hydrogen atoms per oxygen atom in the flow and all 23,800 kg/s of
retained oxygen forming O₂, complete mixing would extend the time for
the weight of atmospheric oxygen to equal the original 698 Pa
vapour pressure from 57,400 to 86,000 years. The actual supply
depends on how escape and chemistry respond to the growing oxygen
abundance.

At 275 K and an oxygen partial pressure equal to the original
vapour pressure, equilibrium at the surface gives just 0.46 mg of
O₂ per kilogram of water. With [vertical mixing alone](waterworld_oxygen_depth.md)
on the 2,714 km world, oxygen pressure reached that value after
about 57,700 years of the prescribed supply. At 10 km depth the
water then contained only 0.10 mg/kg.

If [steam and its fragments flow together](steam_mixed_escape.md),
the extra particles supply pressure at lower temperature and the
remaining steam radiates less. With a base at 1 Pa and full delivery
of fragments produced below, 45.7% of the oxygen remains in water
at the original sonic radius. Even then the wind needs about
4 W/m² more heat than the estimated absorption from the Sun and
a 213 K lower boundary. Assigning that boundary the brightness of
the 275 K ocean could close the integrated deficit. If only half
the fragments arrive, even the warmer source falls short by about
6 W/m² on the coarser grid.

In the [size comparison](steam_size.md), the intervening steam
absorbs radiation at many of the same wavelengths as the wind.
At 1.50 m/s² even a generous estimate leaves a 1.89 W/m² shortfall.
At the paper’s 1.48 m/s², equivalent to 2,686 km radius, full
delivery leaves just 0.14 W/m² to spare on the finer grid, less
than the change with refinement. At the mean upward speed, the median
trip from the site of dissociation takes 72 or 98 years under
the two estimates of ultraviolet absorption.

When half the fragments arrive, the heat budget changes from
possible surplus to deficit between 2,617 and 2,645 km radius.
If all the products from below return to water there, that change
occurs between 2,519 and 2,547 km. These are adjacent tests at
275 K and fixed sunlight. Neither the escape rate nor its evolution
under a changing star has been determined.

At **2.3 m/s²**, the ×4/3 calculation permits a much wider interval
of 0.08154 AU around the Sun and 0.00762 AU around the red dwarf
AD Leonis. The widest intervals across the sampled gravities are
0.08264 and 0.00821 AU, close to the paper’s estimates. The lab
inferred the brightness of AD Leonis from Figure 4 itself. In this
wind formula only gravity, size and temperature determine loss, so
the same minimum gravity follows for both stars by construction.
A comparison of their actual spectra, early luminosities and
high-energy radiation could change both survival and orbital width.

The saturated density variant met all four numerical comparison
criteria with the lab’s allowances for the wind discrepancy. Even
so, at one AU the fitted calculation gives 310 K against about
319 K in the paper. The temperature difference illustrates how a
small error in the required sunlight can shift the ocean temperature
by several kelvin.

## Does expansion prevent a runaway greenhouse?

On the world with gravity 2.3 m/s² and radius 3,760 km, the
[clear spherical calculation](steam_shell.md) traces rays through
the expanded atmosphere using each layer’s local gravity. It
replaces the two effective areas and fixed albedo with absorption,
scattering and reflection over a smooth ocean. **From 440 to 600 K,
thermal emission rises 15.8% while absorbed sunlight rises 15.7%.**
The atmosphere emits more heat as it expands, but also intercepts
more light. The change in the sunlight required for balance between
those endpoints is smaller than the sampling scatter.

At one AU under the solar reference spectrum, the ocean and
clear steam gain heat at all 17 sampled temperatures from 275
to 600 K when escape cooling is zero.
An equal-flux 5,772 K blackbody gives a change from heating to
cooling between 390 and 395 K. Under the solar spectrum, increasing
the distance to 1.01 AU gives a crossing at 405–415 K and 1.02 AU
gives one at 380–390 K. Each crossing suggests a possible balance.
At one AU, a crossing between samples, a hotter balance or a change
in the atmosphere as the ocean warms could still halt the warming.
**A runaway remains possible but unproven.**

### How much can escape cool the ocean?

The larger world has 1.95 × 10²³ kg of water. Losing that inventory
in a billion years means 6.17 million kg/s. The table compares the
smallest clear heat gain at each orbit with the power to evaporate
and lift intact steam at that rate, at the **same ocean temperature**.
The innermost orbit is the ×4/3 lifetime boundary from the earlier
fixed-albedo calculation, used here as a comparison distance. The
ratios express the rates a heat balance would require, regardless
of whether the wind can achieve them.

| Distance from Sun, AU | Ocean, K | Clear gain, W/m² | Escape cooling, W/m² | Cooling still needed, W/m² | Required loss ÷ allowed loss |
|---:|---:|---:|---:|---:|---:|
| 1.00000 | 480 | 3.90 | 0.37 | 3.53 | 10.6 × |
| 0.98000 | 480 | 19.23 | 0.37 | 18.87 | 52.4 × |
| 0.95679 | 440 | 37.54 | 0.37 | 37.17 | 100.9 × |

At one AU the remaining 3.53 W/m² is only **0.95% of absorbed
sunlight**. In the [atomic escape case](steam_hydrogen.md), including
the energy to split water and drag oxygen away still leaves
1.77 W/m² of heating at 480 K. In the clear samples the smallest distance for balance
moves from 1.0053 AU with zero loss to 1.0048 AU with the full
intact steam allowance. The shift is small compared with the effect
of changing the spectrum. Sampling and radiation uncertainties
preclude locating an inner edge that precisely.

The [wind tests](steam_wind.md) concern this larger world.
At 440 K the ×4/3 flow, when connected to the saturated atmosphere
at 0.01 Pa, needs steam at 1,178 K. [Ultraviolet heating](steam_heating.md)
falls short of the expansion and warming cost even before the
[infrared losses](steam_cooling.md). At the slower printed rates
the [gas becomes too rarefied](steam_molecules.md) for the assumed
fluid description before the wind reaches sound speed. Loss of
hydrogen after water splits remains possible. The rate depends on
mixing, recombination, oxygen removal and stellar activity. Applying
either hot wind directly to a near-freezing, smaller world would
leave those conditions untested.

### Can clouds change the answer?

Yes, in the [prescribed cloud cases](steam_clouds.md). At 0.95679 AU
and 440 K, a liquid layer at 278.5 K could remove the remaining
37.17 W/m² with about **35% coverage**. Placing ice at 249 K over
the same liquid raises the required coverage to about **45%**.
With ice at 230 K, even complete coverage leaves **16 W/m² of
heating**. The colder cloud reduces outgoing heat enough to offset
much of the extra reflection.

These comparisons assign 50 g/m² to each layer, effective radii
of 10 µm for liquid and 30 µm for ice, and equal solar and thermal
coverage. The liquid layer alone gains heat locally even at one AU,
so sustaining it requires a supply of droplets or further cooling.
In the separate [water budget at 310 K](steam_transport.md), ice
persists through the afternoon. How much liquid cloud forms in
sunlight on the hotter world and how often ice overlaps it
remain open.

## Can a frozen world reach the liquid range?

The available test concerns a Sun-like star, 2.3 m/s² and the
fixed-albedo reproduction. When ice reaches 273 K and the surface
albedo falls to 0.20, the calculated open-ocean temperature depends
on how much sunlight was needed to melt the ice. With the ×4/3
wind, ice albedos of 0.25, 0.32 and 0.40 give **303, 439 and 502 K**.
The corresponding lifetime limit is 442 K. The middle case passes
by only 2.6 K. With the ×1.42 wind that same thaw gives 433 K against
a 422 K limit, reversing the result. With either wind the darkest
ice thaws into a long-lived ocean and the brightest into a
short-lived one. The ice branches in the [paper’s Figure 5](https://arxiv.org/pdf/1906.10561)
end at about 271–272 K. Thaw with changing clouds and a
changing stellar spectrum remains open.

## What to resolve first

1. **Minimum mass.** Near 2,500–2,700 km radius, the remaining
   uncertainty concerns vertical mixing, chemical recycling and
   where the gas absorbs heat. A physical minimum requires a flow
   whose temperature and composition evolve with its speed and
   whose loss rate follows from those processes.
2. **Inner orbits.** At 2.3 m/s², determine whether the sunlit
   cloud and overlapping ice can supply the required net cooling
   at the orbits above. Compare the two stars with their own
   spectra and histories before extending either result to a map.
3. **Nitrogen and oxygen, then protection.** On the same bodies,
   specify the starting pressure and mixture and check surface
   conditions, water survival, nitrogen survival and oxygen survival
   separately. Water can condense below the escaping gas while the
   other gases remain exposed. A shield requirement follows only
   where the unprotected atmosphere falls short, distinguishing
   ultraviolet heating from loss driven by the stellar wind. The
   steam results give no minimum mass or shield size for this air.

## Basis of the comparison

The [saved records](../validation/waterworld_limits.json) identify
the parent revision, input hashes and arithmetic in
`agents/waterworld_limits_20261214_EnA3DHrc` on the research drive.
The original [density study](steam_density.md) supplies the full
contours and thaw temperatures. A positive difference between
freezing distance and lifetime distance gives the orbital width.
The mass conversion uses the [waterworld radius relation](../../python/atmosphere/waterworlds/body.py).

For a distance *d* in AU, let *A* be absorbed sunlight at one AU,
*E* emitted heat and *B* the cost of the specified loss, all per
unit ocean area. The remaining heating is *A/d² − E − B* and the
distance for balance is *√(A/(E + B))*. For clouds, only the solar
part of their effect scales as *1/d²*. The ratios use unrounded
powers and fixed atmospheric properties. The escape terms are
alternative costs counted once. No new simulation ran.
