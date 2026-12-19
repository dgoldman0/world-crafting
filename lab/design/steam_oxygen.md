# Free oxygen in the air and ocean of a water world

15 December 2026 · [Numerical record](../validation/steam_oxygen.json) · [Size comparison](steam_size.md) · [Waterworld limits](waterworld_limits.md)

**About two thirds of the free oxygen stays in the atmosphere even
if circulation mixes the entire liquid ocean.** Across fifteen worlds
with a surface at 275 K, the ocean dissolves 30.5–36.9% of the available
oxygen. If only the upper 10 km exchanges gas with the air, that
share falls to 0.79–1.62%. In these tests, the depth of mixing
matters more to the split than the size of the world.

The percentages refer to the molecular oxygen (O₂) that forms from
oxygen left behind when hydrogen and some oxygen escape. The amount
that becomes free O₂ could vary widely. Oxygen can return to water, react with other
material or escape later. Dissolution alone is reversible, so an
ocean can also release oxygen as the pressure above it falls.

A [comparison of surface exchange and transport to depth](waterworld_ventilation.md)
relates each inventory to the net uptake it would require. In the
[time-dependent calculation](waterworld_oxygen_depth.md), the
ocean on the world of radius 2,714 km absorbs 3.4% of the comparison
supply by vertical mixing alone. A current through the upper layer
and down to the ice raises that share to 21.1% at one ocean mass
per million years and 32.0% at ten times that rate.

![Oxygen in the air and water at six sizes, followed by the effect of limiting the depth of mixing on a world of radius 2,714 km.](../validation/steam_oxygen.svg)

## How much oxygen is available?

In the [neutral gas calculation](steam_cold_hydrogen.md#how-much-oxygen-accompanies-the-hydrogen)
the escaping layer starts with two hydrogen atoms per oxygen
atom at 400 K. At the rate that would exhaust the initial
water in a billion years, collisions with hydrogen remove 98.7%
of the associated oxygen. Above the
[threshold for oxygen drag](steam_hydrogen.md#when-oxygen-must-be-included),
each additional pair of escaping hydrogen atoms takes another oxygen
atom along. The residual oxygen flux per unit area is half the threshold
hydrogen flux and grows in proportion to surface gravity.
At 1.50 m/s², the supply amounts to 23,800 kg of oxygen per second.

For a common comparison, the table assigns each world **one million
years of that steady supply** and converts all the remaining oxygen
to O₂. This choice sets the pressure scale. The physical evolution
of the atmosphere over a million years remains open. In particular,
the [wind with mixed gases](steam_mixed_escape.md) moves all species
together. Its calculated composition at the speed of sound gives
the chemical forms of the oxygen in flight. The separate calculation
of drag estimates how much oxygen stays on the world.

## How the split varies with size

Water makes up 40% of each world's mass. The comparison includes
the twelve sizes in the escape calculations and three further
[reference masses](waterworlds.md#the-worlds) of 0.016, 0.05 and
0.1 Earth masses. The liquid follows a path of constant entropy
from 275 K at the surface to about 300 K where
high pressure freezes the water. The entire liquid layer exchanges
oxygen with the air in this comparison. The supply column gives the
weight per unit area of all the free oxygen. The O₂ pressure column
gives its partial pressure at the surface after dissolution.

| Gravity, m/s² | Radius, km | Earth masses | Supply, bar | Liquid depth, km | Dissolved | O₂ pressure, bar | O₂ in water, mg/kg |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.21 | 2,299 | 0.0160 | 0.0788 | 667 | 30.5% | 0.0547 | 3.60 |
| 1.30 | 2,433 | 0.0193 | 0.0914 | 626 | 31.6% | 0.0625 | 4.12 |
| 1.36 | 2,519 | 0.0216 | 0.1000 | 601 | 32.2% | 0.0679 | 4.47 |
| 1.38 | 2,547 | 0.0225 | 0.1030 | 594 | 32.3% | 0.0697 | 4.59 |
| 1.40 | 2,575 | 0.0233 | 0.1060 | 586 | 32.5% | 0.0716 | 4.71 |
| 1.43 | 2,617 | 0.0246 | 0.1106 | 575 | 32.7% | 0.0744 | 4.90 |
| 1.45 | 2,645 | 0.0254 | 0.1137 | 568 | 32.9% | 0.0763 | 5.03 |
| 1.47 | 2,672 | 0.0263 | 0.1169 | 561 | 33.1% | 0.0782 | 5.16 |
| 1.48 | 2,686 | 0.0268 | 0.1185 | 558 | 33.1% | 0.0792 | 5.22 |
| 1.49 | 2,700 | 0.0273 | 0.1201 | 554 | 33.2% | 0.0802 | 5.28 |
| 1.50 | 2,714 | 0.0277 | 0.1217 | 551 | 33.3% | 0.0812 | 5.35 |
| 1.60 | 2,851 | 0.0326 | 0.1385 | 519 | 33.9% | 0.0915 | 6.03 |
| 1.89 | 3,243 | 0.0500 | 0.1942 | 444 | 35.3% | 0.1256 | 8.28 |
| 2.30 | 3,760 | 0.0816 | 0.2861 | 369 | 36.5% | 0.1817 | 11.97 |
| 2.49 | 3,998 | 0.1000 | 0.3362 | 341 | 36.9% | 0.2122 | 13.98 |

Stronger gravity increases both the oxygen left per unit area
and the weight of each kilogram, so the supply in bars grows as
gravity squared. It also reduces the mass of air needed for a given
pressure. Although liquid water extends to a shallower depth on the
larger worlds, the mass of liquid per unit surface area decreases
more slowly than the atmospheric mass per bar. Consequently a
slightly larger share dissolves there.

## How much of the ocean circulates?

At 2,714 km radius the comparison supplies 7.51 × 10¹⁷ kg of O₂.
Mixing all the liquid puts 2.50 × 10¹⁷ kg in solution and leaves
5.01 × 10¹⁷ kg in the air. Limiting mixing to shallower water
raises the surface pressure. The water in contact with that air
then contains more oxygen per kilogram even though much less
oxygen dissolves overall.

| Depth exchanging oxygen | Dissolved | O₂ pressure, bar | O₂ in mixed water, mg/kg |
|---:|---:|---:|---:|
| 100 m | 0.0099% | 0.12168 | 8.02 |
| 1 km | 0.0987% | 0.12157 | 8.01 |
| 10 km | 0.9786% | 0.12050 | 7.94 |
| 100 km | 8.9642% | 0.11078 | 7.30 |
| 551 km | 33.2685% | 0.08121 | 5.35 |

At the imposed rate the weight of atmospheric O₂ would equal the
initial 698 Pa vapour pressure in about 57,400 years with all the
oxygen in the air, or 86,000 years with immediate mixing through
the whole ocean. These times compare amounts. Once oxygen contributes
appreciably to surface pressure, the supply of water vapour to the
upper atmosphere and the escaping mixture can both change. Even
at the same hydrogen flux, raising the atomic hydrogen abundance to
90% in the two earlier whole-column tests increased the oxygen
left behind by factors of 11.4–12.0. Predicting the oxygen pressure
requires following those changes and the chemical consumption of O₂.

## Calculation and checks

At 275 K the [Gibbs SeaWater oxygen fit](https://teos-10.org/pubs/gsw/html/gsw_O2sol_SP_pt.html)
of Garcia and Gordon gives 434 micromoles of O₂ per kilogram of
fresh water under moist terrestrial air. At 101,325 Pa total
pressure, assuming 20.946% oxygen in dry air and saturated water
vapour, the oxygen partial pressure is 21,077 Pa. Dividing the
dissolved mass fraction by this pressure gives a solubility β of
6.589 × 10⁻¹⁰ kg of O₂ per kilogram of water per pascal. The
atmosphere of the water world contains only water and oxygen in
this calculation. For surface partial pressure p, circulation
distributes the mass fraction βp uniformly through the exchanging
water mass W.
Only the surface contacts gas. Pressure from the weight of the
water at depth affects its density and phase.

The thin atmospheric approximation treats oxygen as supporting its
own weight. For area A and surface gravity g the oxygen column then
contains pA/g kilograms. Conservation of free oxygen of mass M gives

    p = M / (A/g + βW)
    dissolved share = βW / (A/g + βW)

With fixed gas mass per pascal, the split is independent of M in
this dilute approximation. The [general Henry constant correlation](https://iapws.org/public/documents/yW0H3/HenGuide.pdf)
gives 431 micromoles per kilogram at the same reference pressure.
Its authors recommend dedicated fits at low temperatures. Using the
general correlation as a check lowers the dissolved share at 2,714 km
from 33.27% to 33.11%.

Scaling β alone by the ratio of solubilities
at practical salinities 35 and zero lowers the dissolved share at
2,714 km from 33.3% to 27.6%. Separately, spherical geometry in an
isothermal oxygen atmosphere gives 31.6%, and a thin atmosphere
mixed uniformly with saturated surface vapour gives 32.5% at the
tabulated supply.

The spherical ocean calculation integrates the changes in pressure,
enclosed mass and gravity using the [water equation of state](https://iapws.org/public/documents/k3PSK/IAPWS95-2018.pdf).
On each world the [ice VI melting curve](https://iapws.org/public/documents/MdUFK/MeltSub2011.pdf)
intersects the liquid profile at 996 MPa, within the equation's
1,000 MPa range. The liquid accounts for 96% of the water on the
smallest world and 30% on the largest. Shifting the assumed bottom
pressure by ±3% gives 32.8–33.9% dissolved at 2,714 km, using an
upper bound on the added mass from the base radius and the minimum
enclosed mass. Keeping the water at 275 K throughout moves the
boundary to 652 MPa and gives 24.8–28.4% dissolved across the fifteen
sizes. Ice, trapped gas hydrates and reactions with rock remain
outside this comparison.

The numerical checks reproduced tabulated water properties,
melting pressure and Henry constants. After an initial density
interval missed the ice boundary, a wider search located it within
the pressure range. Refining the liquid profiles from 49 to 193
points and the integration step limit by a factor of four changed
the dissolved fraction by less than 2 × 10⁻¹⁰. Integration in depth
recovered the bottom pressure and liquid mass to within one part in
10¹¹. An extra bar of surface pressure changed liquid mass by less
than 0.008%. The oxygen budgets closed to within one part in 10¹⁵
across 150 combinations of size, temperature profile and mixing
depth. The six single-worker calculations on GEEKOM used 3.29 seconds
in total, including the initial search. The numerical record includes
the source identities, checksums and name of the research archive.
