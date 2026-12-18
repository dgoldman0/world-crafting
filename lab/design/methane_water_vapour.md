# Methane forcing and water vapour feedback

18 December 2026 · First results and proposed experiments for the [World-crafting lab](../README.md)

**Test whether water vapour amplifies methane warming and how the effect
varies with gravity and atmospheric mass.** After an increase in methane,
a warming atmosphere may gain enough water vapour to reduce infrared loss
further. Yet where the two gases absorb at the same wavelengths, the extra
vapour may reduce the effect of a further increase in methane.
Both effects can occur in the same column. A radiation table calculated for
the original humidity could then overestimate methane's contribution as the
climate warms.

## First results from the lab

In [64 Open Moon night profiles](open_moon_vapour.md), two effects
occurred together. With temperatures and cloud properties fixed, 15% more
water vapour reduced emission to space by 1.50 W/m² in the cooler sample
and 2.78 W/m² in the warmer one. The same increase in humidity reduced
the additional effect of methane by 0.18 and 0.26 W/m² respectively.
The warmer profiles gained more than twice as much water per square metre.

In 16 of those profiles, each successive equal addition of water reduced
infrared loss by a smaller amount, both in clear air and with reconstructed
clouds. Whether warming changes the supply of vapour abruptly remains
a question for the [climate experiments](#test-amplification-in-a-changing-climate).
The [test of a fixed absorption table](open_moon_trace_gases.md) uses
weather from Terluna as a separate comparison.

In [two five-year lab continuations](open_moon_deep_trial.md), the
calculation of gas absorption followed the local weather. Where water
below 243 m began 1 K warmer on average, the global surface averaged
0.08 K warmer than in the control. Both oceans kept gaining heat.

In the [full 20 years of the control](open_moon_control_window.md), the
surface averaged 295.73 K and the Moon gained 2.13 W/m² globally.
Below 243 m the seas warmed by 0.87 K, compared with the 1 K added
at the start of the shorter trial. In the Near-side Sea the deep water
warmed by 0.92 K, more than twice the original 0.39 K addition
there. In South Pole–Aitken the deep water warmed by 1.01 K,
compared with the imposed 1.19 K. The two trials used the same
methane budget, so separating methane warming from its amplification
by water vapour still requires experiments that vary the gases
independently.
Experiments varying gravity and pressure remain proposals.

## A comparison from Terluna

In [Terluna's full-sunlight experiment](https://github.com/dgoldman0/Terluna/tree/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock),
methane and nitrous oxide began to affect radiation together in year 30,
at 22.562 and 0.10 parts per million of dry air (ppm), respectively. The
model used the year 29 absorption profile to calculate the extra infrared
heating from those gases as the temperature and clouds changed. On the
clear year 29 mean profile, its table predicted a reduction in outgoing
infrared of 11.49 W/m². The
[detailed calculation](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/water_lock/clear_columns.json)
gave 11.52 W/m² with both gases, against 3.23 W/m² for
[nitrous oxide alone](https://github.com/dgoldman0/Terluna/blob/cf18ea4ff54f235f7dad8a00ba8dde48d75944d1/research/studies/greenhouse_gases/annual.json)
on the same profile. Subtracting the unrounded values gives **8.30 W/m²**
for adding methane at fixed nitrous oxide.

Over 100 model years methane rose to 22.597 ppm while the mean water
vapour column grew from 67.3 to 174.5 kg/m². The surface warmed from
284.52 to 295.62 K as the seas continued to absorb heat. On the clear
mean profile for year 129, the original table gave 14.76 W/m² of additional heat retention
from the gas pair. Recomputing absorption for that atmosphere gave 10.49 W/m².
The **4.27 W/m²** discrepancy measures the error for the gas pair on one
profile. In [320 profiles from years 110–129](open_moon_trace_gases.md),
the corresponding differences from detailed radiation calculations
averaged 3.49 W/m² with clouds removed and 2.92 W/m² with the
clouds reconstructed. Recalculating absorption while retaining the
original treatment of cloud transmission and layer emission gave an
excess of 2.84 W/m² with clouds. Separating the contributions of
temperature, pressure and humidity to that excess requires further tests.

## Separate the three effects

Start with the lab's own Earth control and Open Moon columns, then vary
gravity at fixed surface pressure and pressure at fixed gravity. Record the
dry gas mass, water path and vertical humidity distribution for each case.
Sample warm and cool air over land and ocean, including both dry and moist
upper layers. Reserve independent columns for testing any revised
[calibration](architecture.md#calibrations-envelopes-and-loops).

For each temperature profile, choose two methane abundances and two physically
admissible specific humidity profiles. Evaluate all four combinations at the
same pressure levels, air and surface temperatures, surface emissivity and
other dry gas mixing ratios. Start with clear skies, then prescribe identical
cloud optical properties across each set of four. Use the
[gas absorption routines](../../python/atmosphere/radiative_convective/reduced_gases.py)
to recompute optical depths at each humidity. For the table comparison,
freeze only the background absorption used to calculate the increment from
the trace gases. Both methods recalculate the underlying water vapour
absorption for each humidity profile.

Measure differences in net downward infrared flux at the top of the
atmosphere in W/m². Positive changes mean less energy escaping to space.

| Quantity | Difference to measure |
|---|---|
| Direct methane effect | Higher minus lower methane at each humidity |
| Water vapour effect | Moister minus drier profile at each methane abundance |
| Interaction | Methane effect in moist air minus its effect in dry air |
| Approximation error | Table estimate minus recomputed value of each difference |

A positive water vapour effect can coexist with a negative interaction.
At fixed pressure and methane abundance in dry air, extra vapour also
displaces dry molecules. To isolate spectral overlap, repeat the humidity
comparison at each methane abundance with the layer optical depths of
each dry gas fixed across the two humidities. Vary only water absorption.
Repeat with nitrous oxide absent to assess its contribution.

Check that changing the gases in either order gives the same total flux
change. Resolve the differences by spectral band, at the surface and in
layer heating rates. Report resolution sensitivity and the spread across
columns before interpreting a sign. Weight local flux differences by area
and time to estimate a global effect.

## Test amplification in a changing climate

Start two runs from the same climate state with identical sunlight, ocean
physics and surface properties. Increase methane in one run and retain
the original abundance in the control.
Prescribe methane in both runs to separate the radiative response from
changes in emissions and uptake.

For each warming stage, recompute radiation on the perturbed weather twice,
first with its own humidity and then with humidity from the control matched
by location, pressure, season and local time. Use the same temperatures,
methane and clouds in both calculations. Subtract the second flux from the
first. Repeat the pair with prescribed, identical surface temperatures to
estimate the rapid humidity response to methane before the surface warms.

Subtract that rapid contribution from the global humidity effect and divide
by the paired surface warming in kelvin. A positive infrared feedback in
W/m²/K above the numerical and sampling uncertainties would support
amplification. If only the fixed table produces that result, revisit the
calibration. To measure the extra warming in kelvin, repeat the coupled
pair with control humidity prescribed only for radiation, leaving water
free to circulate and condense. Compare the two warming responses, checking
solar absorption, clouds, temperature structure and ocean heat storage
separately. Report adjustment over matched intervals until each climate
passes the [settlement checks](settled_climate.md) and the ocean heat
budget approaches balance.
