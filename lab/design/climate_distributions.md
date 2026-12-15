# Combining the climate distributions of two worlds

15 December 2026 · [Numerical record](../validation/climate_distributions.json) · [Source simulations](../validation/lunar_sunlight_sweep.json)

**Two maps with identical climate distributions differed almost
twofold in local rainfall error.** Both estimates combined the
cooler and warmer Open Moon runs by matching cells with similar
climates. Assigning the resulting states to locations by geographic
distance gave a mean absolute precipitation error of 1.046 mm/day.
Placing those same states where they most closely resembled the
local climate reduced the error to 0.560 mm/day. Simply averaging
the original maps in place gave 0.525 mm/day.

A climate distribution describes how much area experiences each
combination of conditions. A map also specifies where those
conditions occur. For an estimate of the area warm enough and
wet enough for a process, even the first question can have many
answers consistent with the same two input distributions.

![Two placements of the same climate states have equal joint discrepancy and different local rain errors. The possible warm and wet area expands as the allowable pair distance grows.](../validation/climate_distributions.svg)

## What a merger means

* **Uncertainty between possible worlds.** Pool the distributions
  using the probability assigned to each world. For an entire
  weather sequence, sample a world first and keep its sequence
  together. Sampling the world anew in every cell would discard
  dependencies between distant regions.
* **An intermediate world.** Specify the physical quantity between
  the endpoints and choose which conditions correspond across
  them. The experiment below interpolates in sunlight. An equal
  blend in atmospheric pressure and one in the logarithm of
  pressure would describe different targets.
* **Two measurements of the same world.** Specify what each
  instrument measures and the uncertainty they share. For example,
  two Gaussian estimates of a common scalar with equal error
  variance V and correlation r give an average with error variance
  V(1 + r)/2. Duplicating the same estimate leaves V unchanged.
  A spatial distribution of temperatures is a separate quantity
  from uncertainty in a temperature estimate.

[Le Coz and colleagues](https://arxiv.org/pdf/2310.17933)
compare pooling with Gaussian approximations to Wasserstein
barycentres for weather ensembles. Here the samples are areas on
a world. Using discrete samples preserves the ability to test
geographical restrictions and rare combinations directly.

## A test with known intermediate climates

The [December sunlight comparison](../validation/lunar_sunlight_sweep_rules.json)
used the same initial state, geography, radiative correction and
atmospheric model at different fractions of the filtered solar
flux of 1,236.12 W/m². This analysis uses the 93.8% and 100%
runs to estimate the separate 97% run in years 1 and 2. A third
test uses 99.1% in year 1 of the confirming run, before its
sunlight changed. Its original protocol selected that fraction
using the earlier study. These tests share data and a common start.

Each map uses the same 32 latitude rows, 64 equally spaced
longitudes and land mask. The model year
comprises 120 intervals of 71.5 hours, or 357.5 Earth days. Each
cell contributes its fraction of total area and four annual means
together, surface temperature in K, precipitation and evaporation
in mm per 24 hours, and cloud fraction. Net radiation into the
atmosphere and surface, measured at the top of the atmosphere
in W/m², serves as a fifth diagnostic outside the matching cost. These
early, transient climates come from the older 23-patch configuration.
The comparison measures interpolation of those simulations.
Today's full-sun climate, long-term equilibrium, observed weather
and the frequency of storms each require separate evidence.

The upper endpoint receives weight t = (s − 0.938)/(1 − 0.938)
at sunlight fraction s, or 16/31 at 97%. Only the endpoint maps
determine the estimates. The original global means were already
known. The event thresholds and three distance scales were chosen
before scoring the intermediate maps. Placement by local climate,
metric sensitivity and event bounds followed the first scores.
The comparison is exploratory.

### How cells correspond

Divide each map into 64 groups by latitude row and land or water.
All cells in each group have equal area. Use the original Gaussian
grid weights across groups. Scale each of the four matching variables
by its spatial standard deviation across the two equally weighted
endpoint distributions within that model year.

1. **Pool alternatives.** Retain both sets of states with weights
   1 − t and t. For local errors use the conditional mean at each
   location, which equals the next method's estimate.
2. **Average in place.** Blend the two vectors at a shared location
   with those same weights. A patch of rain displaced between the
   runs can leave two patches of weaker rain.
3. **Match each variable.** Sort each variable within each group
   at both endpoints and average corresponding ranks. This gives
   the one-dimensional squared-Wasserstein barycentre for that
   variable. Place the results in the rank order of its local
   average, using longitude order to break ties. This adapts
   [ensemble copula coupling](https://arxiv.org/pdf/1302.7149)
   to cells. Each variable can draw on different donors.
4. **Match whole states.** For each group, find the one-to-one
   assignment π minimizing the sum of squared distances between
   standardized climate vectors. Blend each state x with its
   partner y as (1 − t)x + ty. Under squared Euclidean cost the
   distribution along these straight paths gives a two-input
   [Wasserstein barycentre](https://optimaltransport.github.io/book/)
   in the four matching variables, conditional on the group.
   The assignment preserves which measurements came from one
   donor cell. It can pair distant regions along a latitude.

Whole-state matching determines the new vectors. A second assignment
places them back into the group's grid cells. **Placement by distance**
minimizes the sum of squared great-circle angles from each destination
to both donors weighted by 1 − t and t. **Placement by local climate**
minimizes the sum of squared standardized distances from the new
vectors to the map averaged in place. Both use each vector once.
The second procedure makes the smallest possible change to that local
map in this metric while keeping the full transported distribution.

### What the saved maps reveal

The table compares year 2 at 97%. The joint discrepancy measures
the whole distribution of the four variables, ignoring location.
The rain distribution error is the area-weighted mean absolute gap
between sorted rainfall quantiles. Local errors average absolute
differences at corresponding cells. Lower values indicate closer
agreement in each column.

| Method | Joint discrepancy × 1,000 | Rain distribution error (mm/day) | Local rain error (mm/day) | Local temperature error (K) |
|---|---:|---:|---:|---:|
| Pool alternatives | 2.467 | 0.045 | 0.525 | 0.200 |
| Average in place | 0.763 | 0.072 | 0.525 | 0.200 |
| Match each variable | 0.585 | 0.050 | 0.549 | 0.209 |
| Match states, place by distance | 0.596 | 0.050 | 1.046 | 0.633 |
| Match states, place by local climate | 0.596 | 0.050 | 0.560 | 0.274 |

All five methods gave 300.220 K against 300.253 K in the saved
run and 2.379 against 2.369 mm/day of precipitation. They conserve
the weighted means by construction. The difference appears in the
joint distribution and the locations. For example, 28.0% of the
surface missed local rain by more than 1 mm/day with placement
by distance, compared with 15.9% when placed by local climate and
15.4% when averaged in place.

Among the five methods in the table, the smallest error depended
on the target and the diagnostic. Joint discrepancy was smallest for whole-state matching at 97% in year 1,
separate ranks at 97% in year 2, and pooling at 99.1% in year 1.
Averaging in place gave the smallest local rain error in these
three tests, tied with the pooled mean. The difference between
the two new placements persisted in both year-1 comparisons.

| Target | Joint discrepancy × 1,000, local average → matched states | Local rain error (mm/day), distance → local climate |
|---|---:|---:|
| 97%, year 1 | 0.512 → 0.488 | 0.846 → 0.480 |
| 97%, year 2 | 0.763 → 0.596 | 1.046 → 0.560 |
| 99.1%, year 1 | 0.551 → 0.531 | 0.647 → 0.503 |

At 97% in year 2, whole-state matching paired 63.4% of the
surface with a different location. The area-weighted mean separation
over all cells was 23.15°. Adding the squared ratio of great-circle
angle to 15° to each matching cost reduced mean separation to 0.69°
and gave a joint discrepancy of 0.675 on the table's scale. Doubling
the standardized size of one variable at a time in both assignments
gave local rain errors of 0.555–0.587 mm/day with placement by local
climate. That range describes sensitivity to four metric choices.

## What the two inputs leave undetermined

Consider a place with annual means of at least 300 K and at least
5 mm/day of precipitation. These illustrative thresholds select
a combination of conditions. They say little about whether rain
falls during the warm hours. Under the year-2 conditions at 97%,
averaging in place puts 0.88% of the surface in this category.
The simulation gives **1.25%**.

Compute the event indicator for every possible pair of cells in
each group after interpolating the two states. Solve the assignment
twice, first minimizing and then maximizing the number of qualifying
pairs. A limit on great-circle separation excludes distant matches
before either solve. This is a finite version of the
[extremal dependence problem](https://sas.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf#page=27).

| Allowed separation between paired cells | Minimum surface share | Maximum surface share |
|---|---:|---:|
| Same cell | 0.88% | 0.88% |
| 5° | 0.88% | 0.94% |
| 15° | 0.15% | 1.61% |
| 45° | 0.00% | 3.03% |
| Any longitude in the group | 0.00% | 4.96% |

The endpoints are attainable even under one-to-one matching.
Allowing a cell's weight to split preserves the same extremes.
After dividing by cell area, each group's array of matched
weights has rows and columns summing to one. By the
[Birkhoff decomposition](https://arxiv.org/pdf/2411.10707#page=4)
it is a mixture of permutations. A forbidden edge with zero
weight remains absent in every permutation of positive weight,
and the event area is linear in the array.

Consequently **every pairing within 5° misses the simulated
warm and wet fraction** under this interpolation rule. At 15°
the simulation falls inside the feasible interval. Both
year-1 maps followed the same pattern. At 97% the simulated share
decreased from 2.14% in year 1 to 1.25% in year 2. Grid spacing
affects the limits. With 5.625° between longitudes, 48.7% of the
surface can pair only with itself at a 5° limit, falling to 2.7%
at 15°. The bounds apply to direct interpolation between
whole vectors on this grid. Pooling and matching each variable
separately fall outside that guarantee. Actual climate variability
and its causes remain open.

## How to use the comparison

For two runs sharing a grid, keep the local average as a reference
for maps. Test the four-variable distribution separately and
compare event bounds before interpreting a rare combination.
Where the distribution matters and a map is also needed, compare
placement by local climate against that reference on another
held-out run. The present three tests leave substantial uncertainty
about other climates.

For worlds with different radii, rotation or geography, define
common conditions such as absorbed flux, local solar phase, surface
class and pressure level. Compare only conditions with support in
both inputs and report the unmatched area. Unequal cell areas
require a transport plan permitting split weights. A joint
distribution can then characterize an analogue. A particular
coastline, connected basin or moving storm also requires spatial
or temporal constraints. Global means of precipitation minus
evaporation and top-of-atmosphere net flux interpolate exactly,
while consistency with local storage, currents and atmospheric
transport remains untested.

## Scores and checks

For two distributions of standardized vectors X and Y, the
[energy discrepancy](https://pages.stat.wisc.edu/~wahba/stat860public/pdf4/Energy/JSPI5102.pdf#page=4)
is twice the expected distance between X and Y minus the expected
distance within X and the expected distance within Y. Each
expectation uses independent draws from the indicated empirical
distributions. The calculation sums the weighted Euclidean
distances over all pairs, including self-pairs. A separate
conditional score averages this discrepancy within the 64 groups
by area. The two scores measure agreement at different spatial
scales.

The [numerical record](../validation/climate_distributions.json)
identifies all seven saved annual maps and the archive
`agents/climate_distributions_20261215_H3AX6RDu` on the lab
research drive. The original reduction script, integrity log,
input comparisons and global summaries matched the digests in
the study record. The annual grid weights, record counts,
temperature and radiation means agreed with their references.
Each whole-state assignment used both sets of cells exactly once,
preserving their area weights. The extreme-area assignments
respected every distance limit. Enumeration in groups of up to
six cells reproduced both extremes.
The map digests here identify the reduced inputs directly.
The comparison used zero new simulation hours.
