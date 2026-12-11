# The cold cloud's factors and a fit of them for the lab's climate

A reading study of 6 December 2026, made at the author's direction: what the cold cloud's factors of the lab's GCM
are (`ZICEWF` and `ZICERF`, patch 26 of the ExoPlaSim series), why the Open Moon's design configuration cooled under
them at the shield's full light ([gap_series.md](gap_series.md), section 29), and what a fit of them for the lab's
own climate takes. It rests on the patch and the pinned source, the lab's records, Terluna's code, products and
records, and published sources as read that day (section 7), with arithmetic on the lab's stored yearly means. The
lab ran no model for it, and each run named here waits on the author's word.

**Finding.** The factors are ratios from a model of rising air, and one quantity in them is fitted. For each of the
model's three top layers Terluna ran a slab of air that rises, freezes its haze and sheds its crystals, once at the
Moon's gravity and once at Earth's, and took the Moon's ice path and crystal radius over Earth's: 6.1, 36.6 and 42.1
on the path, 1.00, 1.68 and 1.60 on the radius. Both slabs rise at the pressure velocity at which Earth's holds the
water path that PlaSim's formula gives the layer; that match is the fit, and no radiative reference enters it. Patch
26 multiplies the water path and the radius that the ice optics take by these numbers on those three levels,
wherever the layer is colder than 235.15 K.

Under the factors a cloudy cold layer is black in the infrared and returns half of the sunlight that reaches it, on
each of the four lunar states examined [calc], so the climate's response is set by PlaSim's cover, which at σ 0.119
stood at 0.08 of the sky in the run's first year where the baseline holds 0.23. In that year, at the baseline's
surface temperature, the cloud took 8.3 W/m² more from the balance than the baseline's cloud, and the year's net
flux came as the earlier readings of the factors and of the three other settings had predicted. Terluna found the
earlier longwave table and its sunlight with the factors on, whereas the lab fitted the corrected table on the
baseline's cloud, and under it the baseline itself starts 4.6 W/m² short at full light. The run therefore started
11.2 W/m² short, and it cooled against a response of 0.57 W/m² per kelvin, a third of the baseline's 1.8 [calc].

The state on which the factors were made explains little of that start. The lab's held state stands within 2.1 K of
it at the bottoms of the three layers, and Terluna's own remake on a later state moved one factor by 11.5% and the
rest by under 2.5% [read], so a remake by the same method is expected to return nearly the same six numbers and the
same first year [exp]. The form fails as the state moves away: by the tenth year the bottoms of the three layers
stood 7 to 18 K below their fitted temperatures, and from the second year to the seventh a fourth layer's cloud
crossed 235.15 K and took ice optics at a factor of 1 beneath a layer at 42, which at first order removed 2.4 W/m²
of trapping [calc].

**Recommendation.** No remake of the factors by Terluna's method. First a bracket by namelist: one run of ten model
years at the shield's full light with the gravity ratio alone, 6.04 on the water path of the five upper levels and 1
on the radius, between the run without factors now under way and the run of section 29 (30 minutes, 2.7 GB). The
ratio is the part of Terluna's argument that needs no microphysics, the same ice mixing ratio in six times the mass
of air, and at first order it already brings the cold layers to emissivities of 0.76 to 0.88 [calc]; its run reads
how much of the cooling that part brings. The design run then goes without factors, with the cold cloud's ice at
the world's gravity stated as an open defect that the three runs bracket. A changed form, the slab model ported and
its ratio read by each layer's own temperature and pressure in each column, is 2 to 3 weeks of work, and follows
where the bracket shows that the factor's size beyond the gravity ratio moves the climate. PlaSim's cover, which
sets the sign of the response, is a question of its own (section 8).

**Read with the run without the factors (10 December 2026).** The run that takes the design configuration's inputs
with the factors left out was read after this study closed ([gap_series.md](gap_series.md), section 31), and three
statements of this note are revised by its readings. The first is the start. Of the 11.19 W/m² by which the run with
the factors started short, 4.61 W/m² is the baseline's own, 1.95 W/m² the three other settings' and 4.63 W/m² the
factors', whose cloud trapped 12.07 W/m² more infrared and returned 18.01 W/m² more sunlight in that year than the
cloud of the same configuration without them [calc on the three runs' first years]. The second is the size. The
factors' share of the surface grows to 3.35 K by the sixth year and holds between 3.07 and 3.35 K from there, the
size of their reading under the earlier table, so the bracket of decision 2 spans about 3 K in the tenth year, where
section 6 gave 6 to 7 K on the earlier reading of the three other settings. The third is the response. Both runs
that hold the three settings lose the humidity of the middle troposphere south of 30° S, the run without the factors
from its seventh year and the run with them a year later, and the clear sky then sends more infrared to space as the
surface cools. The response of 0.57 W/m² per kelvin in section 3, with the clear sky's smaller part that the section
left unread, therefore belongs to the factors and the three settings together. The order of the recommendation
stands as written. Further cold-cloud runs of the GCM are paused since 10 December 2026, so the bracket's middle run
waits on the author's word with the runs that section 31 names.

**Read with cold-cloud Step 3 (11 December 2026).** Eight boxes of CM1 in radiative–convective equilibrium over a
sea at 300 K set the Open Moon's air under the Moon's gravity beside the same air under Earth's, with Morrison's
microphysics and with stock NSSL's ([cold_cloud_step3.md](cold_cloud_step3.md), section 12;
`lab/validation/cold_cloud_rce.json`). The lunar cold layers hold 13.0 ± 0.8 times the twin's ice path under
Morrison and 25.1 ± 2.5 times under NSSL, between the gravity ratio and Terluna's 37 to 42, and nearly all of the
added ice is snow: the cloud ice path stands at 0.81 and 1.18 of the twin's. The cloud's longwave and shortwave
effects at the top both shrank on the lunar side, and its net effect fell by 3.0 ± 1.0 and 6.8 ± 3.0 W/m², an
outcome the study's rule names undecided, 0.06 W/m² short of cooling under Morrison [calc]. Terluna's factors
raised the two effects by 12.1 and 18.0 W/m² in the GCM's first year, so the box gives a thickened, black cold
cloud no support in direction, with the limit that its two sides differ in a clear sky that the GCM's runs share
[int]. For decision 4 the box meets both conditions its rules set for a change to PlaSim's cover: it holds its cold
cloud at 0.95 to 1.02 of ice saturation, and 0.55 to 0.90 of its columns hold more than 1 g/m² of ice in the third
to fifth layers, where PlaSim's tropical sea holds a cover of 0.17, 0.08 and 0.03 on the held state. The
recommendation stands, with no factor in the design run, and the options for Step 4, the first a reading on stored
output with no run, wait on the author's word. Each box is one realization, and the lunar NSSL run stands short of
equilibrium with 16.6 W/m² of its heat budget unaccounted for.

Tags: [read] a named source, at the reading level section 7 states for it; [calc] arithmetic here; [exp] an
expectation that no run or calculation has tested; [prop] a proposal.

## 1. What the factors are

| Matter | What the code does | Where [read] |
|---|---|---|
| The water factor, `ZICEWF`, one value a level | Multiplies the layer's in-cloud water path, `dql` times the layer's mass in g/m², as the ice optics take it: in sunlight inside the cap of 1,000 g/m², in the infrared uncapped | Patch 26, `ice_cloud_sw` and `ice_cloud_lw` |
| The radius factor, `ZICERF`, one value a level | Multiplies `ice_radius(T)`, the effective radius at the layer's temperature. In sunlight the radius sets the extinction, 0.00345 + 2.431/r m²/g, and the co-albedo and asymmetry of Ebert and Curry's five bands; in the infrared the grey absorption, 0.005 + 1/r m²/g | Patches 10 and 26 |
| Bands | PlaSim's two solar bands, the visible from Ebert and Curry's first band and the near infrared from their other four in the shares `ZICEW`; one grey band in the infrared | Patches 10 and 11 |
| Condition | `NICEOPT = 1` and the layer's temperature, in that column at that step, below `TICEOPT`, 235.15 K; in sunlight a sunlit column with cover in the layer; in the infrared a computed grayness (`clgray` ≤ 0) | Patch 10 |
| Layers | Any level. The lab's calibration states three, σ 0 to 0.0766, to 0.1616 and to 0.2601 (full levels at 0.038, 0.119 and 0.211; above 107 km, 81 to 107 km and 63 to 81 km), and the writer leaves 1 below; the ten-level and the fifteen-level set share these three layers | `models/exoplasim/README.md`, "The cold cloud's factors (patch 26)" |
| What is multiplied | The water is CCM3's profile, 0.21 g/m³ at the ground falling with height on a scale of 700 ln(1 + PW) m, with heights and PW counted at Earth's gravity under `earth_path`: Earth's in-cloud path at each pressure. The radius is Kristjánsson and Mitchell's table from 180 to 274 K, with its own trend below | `rainmod.f90`, `mkclouds`; patches 02 and 10; defect log B12, B19 |
| What stays | The cloud water itself, the rain, and the cover, which `mkclouds` diagnoses from each layer's humidity against saturation over liquid water and from the convective rain | `rainmod.f90`, `mkclouds`; `notes/exoplasim.md` |

The radius already follows each layer's temperature in each column, 2.0 µm at 161 K and 35 µm at 222 K, and the
formula's water follows the column's vapour and the layer's height. The factors follow neither: each is a constant
of its level. Of the patch's two registry entries, `exoplasim-cold-cloud-earth` warns where a run takes the ice
optics more than 10% from Earth's gravity without factors, and `exoplasim-cold-cloud-factors` asks for a refit
outside the calibration's envelope; the lab holds no envelope yet, so each run with the factors states an override.

## 2. How Terluna made them

Terluna's `climate/gcm/cold_cloud.py` reads one state, the mean column of `A28R_301k_s0897` over its years 5 to 14
(ten levels, a sunlight scale of 0.897, 301.25 K at the ground): the sigma levels, the mean surface pressure, the
mean temperature of each level, and from `high_cloud.py` the cover-weighted water path that PlaSim's formula gives
each of the three layers on the run's 3-day means. Through each layer it runs the slab of `atmosphere/snow/cirrus.py`
from ice saturation at the layer's bottom to its top, the top layer's to its full level. The slab cools at a steady
pressure velocity, freezes a haze of fixed number homogeneously, grows the crystals by deposition and loses them
through its base at their fall speed; it holds no aggregation, heterogeneous nuclei, waves or ice from above. The
Moon's slab and Earth's rise at one pressure velocity through one depth in pressure, so they condense alike per
kilogram, and gravity enters through the fall speed and the mass in each pascal [read].

The fit is the choice of that velocity: for each layer, the one at which Earth's slab of 4 kPa holds the formula's
water path, interpolated among seven values from 0.01 to 0.3 Pa/s. The factors are the Moon's in-cloud ice path and
effective radius over Earth's at that velocity [read: `cold_cloud_A28R_301k_s0897.json`]:

| Layer | Slab's bottom; formula's water | Matched ascent | Earth's slab: path; radius; ice fallen out | The Moon's | Water factor (range) | Radius factor (range) |
|---|---|---|---|---|---|---|
| 1 | 180.5 K; 1.16 g/m² | none; layer 2's | 0.32 g/m²; 1.4 µm; 0.8% | 1.97 g/m²; 1.4 µm; 0.02% | 6.09 (6.07 to 6.50) | 1.00 (1.00) |
| 2 | 208.2 K; 2.03 g/m² | 0.053 Pa/s | 2.11 g/m²; 18 µm; 97% | 77 g/m²; 31 µm; 30% | 36.6 (12.8 to 52.8) | 1.68 (0.98 to 3.05) |
| 3 | 233.8 K; 6.31 g/m² | 0.058 Pa/s | 6.14 g/m²; 51 µm; 98% | 258 g/m²; 82 µm; 92% | 42.1 (36.2 to 55.3) | 1.60 (1.44 to 1.79) |

In the two lower layers the match is made by construction and leaves no residual; in the top layer it fails, since
Earth's slab holds 0.33 g/m² at most where the formula gives 1.16. What the fit leaves is the range, taken over
slabs of 2 to 8 kPa at ascents within a factor of three, deposition coefficients of 0.1 and 1 and a fifth to five
times the haze, and three stated differences: at the matched ascent Earth's slab grows crystals 1.45 to 1.6 times
the table's, which the ratio is taken to cancel; the vapour's diffusivity, since corrected in Terluna, lowers the
second factor by 7.7%; and the processes left out. With the cover held the factors add 17.8 W/m² at the top at first
order. Terluna's own run of twenty years settled 2.8 K cooler: the cover at 81 to 107 km fell from 33.6% to 14.5%,
and the cloud's net effect stayed at +11.1 W/m² while its sunlight and infrared terms each grew by 19 W/m². Terluna
records that retreat as the run's least certain part and holds the cover question open [read].

## 3. Why the design configuration cooled

**The optics are saturated on each state** [calc]. A fully cloudy layer, by the lab's copy of the ice optics on the
stored yearly means, beside Terluna's fitted state:

| State | σ | Cover | Cloud's temperature | Formula's water; radius | Reflection; emissivity at factors of 1 | With the factors |
|---|---|---|---|---|---|---|
| Terluna's fitted state, 301.25 K | 0.119 | 0.336 | 192.0 K | 2.03 g/m²; 11.5 µm | 0.083; 0.27 | 0.557; 1.00 |
| | 0.211 | 0.115 | 221.7 K | 6.31 g/m²; 35.2 µm | 0.081; 0.30 | 0.566; 1.00 |
| `fixed`, years 9 and 10, 298.61 K | 0.119 | 0.251 | 188.2 K | 1.90 g/m²; 9.3 µm | 0.093; 0.30 | 0.586; 1.00 |
| | 0.211 | 0.177 | 216.2 K | 5.74 g/m²; 32.4 µm | 0.081; 0.29 | 0.564; 1.00 |
| Design configuration, years 9 and 10, 291.57 K | 0.119 | 0.064 | 182.8 K | 0.94 g/m²; 6.9 µm | 0.067; 0.21 | 0.509; 0.995 |
| | 0.211 | 0.157 | 204.5 K | 3.15 g/m²; 22.5 µm | 0.067; 0.23 | 0.532; 1.00 |
| | 0.317 | 0.072 | 227.5 K | 9.14 g/m²; 38.8 µm | 0.100; 0.37 | no factor on this level |

With the factors each unit of cover absorbs all of the infrared from below and reflects 51 to 59% of the sunlight
on it, in the design configuration's first year as in its last, so the cloud's two effects scale with the cover that
PlaSim draws.

**The first year** [calc on the runs' readings]. At 300.24 K against the baseline's 300.72 K, the cloud's longwave
effect stood 11.7 W/m² above that of `fixed` and its shortwave effect 20.0 W/m² below, 8.3 W/m² taken from the
balance, of which the clear sky returned 1.7. The two top levels stood 4.0 and 2.3 K warmer than in `fixed`, the
three other settings included, as in Terluna's run, where the thicker ice warmed them by 2 to 4 K; at σ 0.119 the
relative humidity stood at 0.41 against 0.55 and the cover at 0.078 against 0.233. Port 8's first year under the
earlier table gave a like loss of sunlight, 22.2 W/m² less absorbed against 20.1 here, and more trapping, 17.4 W/m²
less infrared sent against 13.5, with a cover of 0.138 on that level.

**The baseline the factors meet** [read; calc]. Under the earlier table the factors were part of the calibrated
state: Terluna fitted that table on design states made with them and found its sunlight scale with them, so the
lab's run with the factors stood level at 301.3 K where the run without them warmed to 305 K (port 8). The corrected
table was fitted on the held state of the baseline configuration, 300.24 K at a scale of 0.9925 without factors, and
under it the baseline starts 4.6 W/m² short at a scale of 1.00 and heads for 298.2 K (section 27). The factors, with
the three other settings, then take a further 6.6 W/m², and the scale has no room above 1.00.

**The response** [calc]. From year 1 to year 10, per kelvin of surface cooling:

| W/m² per kelvin | `fixed`, 2.17 K | Design configuration, 9.18 K |
|---|---|---|
| Clear sky's outgoing infrared | +1.55 | +0.85 |
| Clear sky's absorbed sunlight | −0.26 | −0.20 |
| Cloud's longwave effect | +1.20 | +0.29 |
| Cloud's shortwave effect | −0.70 | −0.37 |
| Net flux at the top | +1.79 | +0.57 |

The baseline's thin ice gains trapping as it cools, its cover at σ 0.119 and 0.211 rising by 0.017 and 0.035. The
design configuration's layers are black from the first year and have none to gain: the cover at σ 0.119 thins from
0.078 to 0.065, and the layer at σ 0.317 cools through the threshold, 6% of its cover below it in year 2, half in
year 4 and all of it from year 7. There its cloud passes from PlaSim's liquid optics, with an emissivity of 0.78, to
ice at a factor of 1, with 0.37, which removes 2.4 W/m² of trapping at first order with the cover held; at the third
layer's factors the same cloud would trap 1.3 W/m² more than the liquid. The clear sky's smaller response is unread
here.

**What a count of the three layers leaves** [calc]. Counted apart on each run's own cover, after Terluna's
`high_cloud.effect`, the three top layers return 8 to 15 W/m² more sunlight in the design configuration's years 9
and 10 than in those of `fixed`, with the planetary or the clear sky's albedo beneath them, and trap 14 W/m² more,
where the runs differ by 21.8 and 11.1 W/m². The other 7 to 14 W/m² of reflection lies in the cloud below them,
which holds more cover from σ 0.317 to 0.954 (section 29); the run without the factors separates the three other
settings' share of it.

## 4. Whether the form holds

| Evidence on how the factors change with the state | What it gives |
|---|---|
| Terluna's remake on its design run's years 10 to 19, fifteen levels, layer bottoms at 183.8, 209.4 and 234.1 K [read] | Water factors of 6.10, 32.40 and 43.10 at the same diffusivity, the second 11.5% lower; radius factors within 1% |
| The ascents of one product, layer 2 at a slab of 4 kPa [read] | 39 to 50 from 0.01 to 0.05 Pa/s, 22 at 0.1, 8.8 at 0.2 and 7.1 at 0.3: the factor falls toward the gravity ratio where faster ascent leaves Earth's slab its ice |
| The layers of one product [read] | 6.1 where the slab starts at 180 K and neither world's sheds ice, 37 from 208 K, 42 from 234 K; no slab starts between them |
| The lab's states, layer bottoms by Terluna's rule [calc] | Held state 180.1, 206.1 and 232.4 K; `fixed`, years 9 and 10, 178.8, 203.3 and 228.8 K; design configuration, year 1, 185.2, 207.6 and 231.4 K, and years 9 and 10, 174.0, 194.4 and 216.9 K, against the fitted 180.5, 208.2 and 233.8 K |
| The formula's water on the lab's states [calc] | 1.4, 2.3 and 6.7 g/m² on the held state and 0.42, 0.94 and 3.15 g/m² in the design configuration's years 9 and 10, against the fitted 1.16, 2.03 and 6.31: the matched ascent moves with the column's vapour |
| A second model [read] | Where the 45° N ring of Terluna's CM1 made ice of its own at 63 to 107 km, in air held to the GCM's vapour, it held 1.5 to 3.5 times PlaSim's water |
| The optics against the factor, `fixed`, σ 0.119 [calc] | Reflection; emissivity: 0.09; 0.30 at 1, 0.33; 0.88 at the gravity ratio, 0.37; 0.94 at the range's 12.8, 0.59; 1.00 at 36.6 and 0.65; 1.00 at 52.8 |

Near 300 K the six numbers are steady: the lab's held state lies as close to the fitted state as Terluna's later
design years do, and an interpolation in Terluna's grid at the held state's water puts the second factor near 34
[calc], inside the 11.5% of Terluna's own remake. Away from that state the form has three faults. The factors belong
to level numbers while the cold cloud is defined by temperature, so a layer that cools through the threshold enters
at 1 beneath a neighbour at 42, and a column near a pole takes the mean column's numbers. The layers' starting
temperatures enter each slab, and by its tenth year the design configuration's second layer starts at 194 K, between
the 180 K of a factor of 6 and the 208 K of a factor of 37, where no slab has been run. And the matched ascent rests
on PlaSim's formula, whose water halves as the column dries, while the factor spans 7 to 50 across ascents. On the
size of the effect the evidence is slight: the emissivity already stands at 0.88 at the gravity ratio, the one
estimate from a second model is 1.5 to 3.5, and the climate's response is the cover's.

| Other form | What follows the state | Source | What it leaves open |
|---|---|---|---|
| The gravity ratio on every layer below the threshold: g_Earth/g on the water path, 1 on the radius | The threshold: any layer, any level set, any climate | Patch 26 by namelist; the top layer's slab, where the ratio is the whole factor [read] | Fall-out's share, a further factor of 6 to 7 in Terluna's two lower layers; the cover |
| The slab's ratios by the layer's own temperature, pressure and thickness, from a table read in each column | Each column and layer; identity at Earth's gravity by construction | Terluna's slab model; a table file as patch 09 reads one [prop] | The ascent at which the table is made; the cover |
| The ice content from the model's own ascent, with deposition and sedimentation, after Heymsfield and Donner (1990), who report that sedimentation changes the content substantially from deposition alone [read: abstract] | Temperature, pressure and ascent in each column, gravity through the fall speed | A scheme to write for PlaSim [prop] | It replaces CCM3's formula for cold cloud and so changes the Earth control |

Three further works were read. Mitchell and co-authors (2008) report from two one-year runs of CAM3 that lower ice
fall speeds gave more cirrus ice, 5.5% more cover and an upper tropical troposphere over 3 K warmer [read: summary],
the direction of Terluna's argument on Earth's own cloud. Liu, Yang, Zhang and Tan (2022) find in a cloud-resolving
model of a small domain that a lower gravity gives a warmer sea surface at a given stellar flux, which they
attribute to more vapour and cloud, and Yang and co-authors (2024) find in a one-dimensional microphysical model
that gravity changes activation and vertical transport, with a weaker effect on the cloud's radiative effect than
surface pressure or stellar flux has [read: abstracts].

## 5. What each step takes

| | Bracket by namelist | Remake as the factors are | Changed form |
|---|---|---|---|
| What it is | The design configuration at a scale of 1.00 with `ZICEWF` 6.04 on levels 1 to 5 and `ZICERF` 1 | Terluna's method on a lab state: six numbers for three layers | The slab's ratios in a table by temperature, pressure and thickness, read by a new patch in each column for every layer below the threshold |
| Code | None: one run folder | A port of `cirrus.py` with the laws it takes from `flakes.py`, `cloud_water.py`, `high_cloud.py` and `cold_cloud.py`, about 750 lines; `drops.py`, the thermodynamics and the ice optics stand in the lab | The port; the table's builder; a patch with its Python copy; the writer and the calibration's schema |
| Reference and inputs, with their rights | None | No radiative reference: Earth's slab, matched to PlaSim's formula, is the one the ratio is taken against. Terluna's code at a named commit, entered in `PROVENANCE.md`; the microphysical laws are published formulas that the code states with their sources; no dataset | The same |
| States | None | The mean column and the top layers' formula water: the yearly reductions on the research drive hold them for the held state, `fixed`, `t4` and the design configuration (`agents/lunar_sweep`, `form_runs` and `design_at_bound`, each under `reduced/`). No stored state holds the factors at 300.3 K under the corrected table | None for the table; its test reads the 122,880 own-step columns of a snapshot year, on the compute machine |
| Tests | The diagnostic output echoes the values | Terluna's seven tests of the slab and the layer optics; the product for Terluna's column beside Terluna's, within a stated tolerance | A table of ones returns the build before byte for byte; Earth's gravity returns 1; the Python copy to nine figures; the Earth control unchanged |
| Work [prop] | An hour | 2 to 3 days | 2 to 3 weeks, the port included |
| Machine time | 30 minutes on 4 processes, 2.7 GB; 17 minutes and 16 GB more for the table's test [read: section 29] | 16 to 20 minutes on 4 workers for a state's 156 slabs [read: Terluna]; then a run of 30 minutes | About an hour on 4 workers for a table of 500 slabs [exp]; then the bracket's runs again |
| The lab decision it settles | Whether the certain part of the gravity argument already cools the design by kelvins, and so whether the factor's size or the cover's response is the matter | Whether the factors move with the lab's state, expected within 12% | Whether a cold cloud that follows the state changes the design configuration's level at full light |

**Beside the lab's other loops** [prop]. The factors read the state through the layers' temperatures and the
formula's water, and they change the upper air on which the longwave table's upper rows are fitted: the three top
levels stood 4.0 and 2.3 K warmer and 1.8 K colder than the baseline's in the first year, the three other settings
included [calc]. In a pass of the target stage's hold, fit and lock ([target_stage.md](target_stage.md), section 6)
a remake therefore comes before the table's fit: the world held at the target, the factors remade from a period's
means (20 minutes), the run continued, the snapshot year, the table fitted and tested (22 to 28 minutes), then the
lock. One or two passes are expected, since the six numbers move little near 300 K [exp]. Under the corrected table
the first step fails as the factors stand, since the tenth year implies a scale of 1.07 to 1.12 for 300.31 K: a
state with them at the target exists above the shield's light alone. The cover's loop of
[land_albedo.md](land_albedo.md) lies outside both, since it reads rain and drying power from a settled climate.

## 6. The case against the recommendation

**Against leaving the factors unmade.** That a remake returns the same numbers is an expectation from Terluna's grid
and one remake; nothing was run here. The port that a remake needs is also the first part of any changed form, and
with it a remake costs 20 minutes.

**Against the gravity ratio as the bracket's middle.** It gives the Moon's cold cloud Earth's ice mixing ratio where
Terluna's slabs have Earth's cirrus shed 97 to 98% of its ice, so it is a floor under Terluna's argument and no
estimate; and its run lays the ratio on a cover diagnosed from humidity, whose retreat under thicker ice it would
repeat without testing.

**Against a design run without factors.** Earth's cirrus on the Moon is an Earth value with a known direction, the
subject of the registry's own warning, and the run would report the warm end of a bracket that spans 6 to 7 K after
ten years, on the earlier reading of the three other settings, with the colder run still cooling. Terluna's design
climate carries the factors as its better treatment, so the lab's design run would differ from Terluna's in a part
of the physics worth 3.6 K under the earlier table.

**Against a changed form.** It removes the level numbers and the single state, and leaves what moved the run: a
black, half-reflecting cloud on PlaSim's cover. Across Terluna's range for the second layer the emissivity stays
at 0.94 or above on the baseline's state, so a better factor moves the reflection alone, from 0.37 to 0.65, and the
ascent at which the table is made is a choice across which that factor spans 7 to 50.

## 7. What was read, and the limits

Reading levels for published work: **abstract**, the abstract on an archive's record page, through a fetch tool's
paraphrase; **summary**, a search engine's summary, the weakest level. No paper or dataset entered the repository.

| Source | Level | Taken from it |
|---|---|---|
| Heymsfield and Donner 1990, "A scheme for parameterizing ice-cloud water content in general circulation models", J. Atmos. Sci. 47, 1865 | Abstract (NASA's technical reports record) | The scheme's inputs, deposition and sedimentation, the comparison with aircraft measurements |
| Mitchell, Rasch, Ivanova, McFarquhar and Nousiainen 2008, "Impact of small ice crystal assumptions on ice sedimentation rates in cirrus clouds and GCM simulations", Geophys. Res. Lett. 35, L09806 | Summary | The two CAM3 runs and their differences |
| Liu, Yang, Zhang and Tan 2022, "Convection and clouds under different planetary gravities simulated by a small-domain cloud-resolving model", arXiv:2212.02832, accepted by Astrophys. J. | Abstract | Gravity, sea surface temperature, vapour and cloud |
| Yang, Komacek, Toon, Wolf, Robinson, Chael and Abbot 2024, "Impact of planetary parameters on water clouds microphysics", Astrophys. J. 966, 152 | Abstract | Gravity's effect on the microphysics and on the cloud's radiative effect |

In the lab, at `3b69cb5`, the study read patches 10 and 26 in full and the patch table's rows for 02, 10, 11 and 26;
the README's section on patch 26; `notes/exoplasim.md` on patches 02, 10, 11 and 26; the defect log's B12, B18 and
B19 with the entry for section 29; gap_series.md, sections 27 and 29; `cold_cloud_factors.json` (the yearly series,
the last five years, the cover by level, the limits) and the outline of `design_at_bound.json`; target_stage.md
through section 3, the start of section 4 and section 6; land_albedo.md; the plan's entry on the design
configuration's run; and in the pinned archive `mkclouds` and the cloud settings of `radmod.f90`. On the research
drive it read the yearly reductions named in section 5 and `agents/design_at_bound/out/design_readings.json`. In
Terluna, on `domain/climate` at `33652197`, it read `climate/gcm/cold_cloud.py` (0f2d1b6b…f518), `high_cloud.py`,
`cloud_water.py` and `atmosphere/snow/cirrus.py` (ce8f971b…9766) in full; both cold-cloud products (db8132c9…e6f3
and 70abb0a7…64e9) with their high-cloud products; the GCM README's passage on the CM1 ring's ice (lines 836 to
848) and its sections on the high cloud's range, the cold cloud at lunar gravity and the factors under Massman's
diffusivity; the snow README's section on the high cloud's crystals; `research/decisions.md`, the rows of 17, 20
and 21 October and 1 November; `research/integration/four-branches.md`, the factors on the design years; and the
CM1 README's lines 1292 to 1298. It left unread `flakes.py` beyond its constants, the tests' bodies, Terluna's runner,
the fall law of the CM1 ring's ice, the lab's writer and registry files, gap_series.md outside the two sections, the
snapshots and every file on the compute machine, and the bodies of the four papers. The arithmetic is six scripts
with their output on the research drive (`agents/cold_cloud_scope/`).

Limits. No slab was run: every statement on what a remake or a table would return is an expectation from Terluna's
two products. The optics and the layers' temperatures come from yearly means of one or two years, where the model
applies the formula and the threshold at each step in each column. The first-order counts hold the cover, take the
layers apart and average day and night. The design configuration's run changed five settings together and ended
still cooling, one realization of ten years. The top layer's crystals, 2 to 4 µm, lie below the 10 µm from which
Ebert and Curry fitted. The days of work are estimates.

## 8. Decisions open for the author

1. **The bracket's middle run.** Open because the two runs at hand differ in the whole of Terluna's factors and
   leave the part that gravity alone brings unread. Options: the gravity ratio on levels 1 to 5; the same on
   Terluna's three layers alone; no run. Recommended: levels 1 to 5, once the run without factors is read, since a
   factor is inert in a layer warmer than the threshold and a fourth layer crossed it. Cost: 30 minutes of machine
   time and 2.7 GB, and 17 minutes and 16 GB more where its tenth year calls for the table's test.
2. **The cold cloud in the design run.** Open because the cloud's treatment moves the design configuration by 6 to
   7 K within ten years at full light. Options: none, with the defect stated and the bracket reported; the gravity
   ratio as a stated floor; Terluna's six numbers, under which the lock lies beyond the shield's light. Recommended:
   none, decided again on the middle run's reading. Cost: nothing beyond the runs made. With factors of any kind
   the registry's entry takes an envelope, proposed as layer bottoms within 5 K of the fitted ones and no cover
   below the threshold beneath the lowest factor's layer, which the run of section 29 left in its second year
   [prop].
3. **The port and the changed form.** Open because a form that follows the state needs the slab model, which stays
   in Terluna. Options: port now and remake on the held state (2 to 3 days, 20 minutes of machine time), which
   tests the expectation of section 4; port and change the form (2 to 3 weeks); wait for the bracket. Recommended:
   wait, and port where the middle run stands apart from the run with Terluna's factors.
4. **The cover.** Open because PlaSim's cover, drawn from humidity over liquid water, falls to a half or a third
   where the ice thickens, and that retreat sets the sign and most of the size of each reading here; Terluna holds
   the same question open. Proposed: a reading study of the cover's diagnosis for cold cloud, of the size of this
   one and without machine time, after the bracket.
