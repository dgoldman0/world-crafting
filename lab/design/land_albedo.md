# A map of the land's reflectivity for the Open Moon

A reading study of 6 December 2026, made at the author's direction: what it takes to give the GCM a map of the
land's albedo for the Open Moon, drawn from the true-colour ground of Terluna's globe, in place of the uniform 0.2
that every climate run of the lab and of Terluna uses. It rests on Terluna's code and records, the pinned
ExoPlaSim source, the lab's writer and published sources as read that day (section 7), with arithmetic on the lab's
stored yearly means. The lab ran no model for it, and each run named here waits on the author's word.

**Finding.** Terluna's true-colour ground is a rule set and a texture of display colour: reflectance in three
visible channels at 1.9 km, laid over six moisture classes on the GCM's own 170 km cells. Its reflectances stop at
700 nm, beyond which plants reflect three to five times as much as in the visible, and its dryland soils and cover
are guesses that Terluna's biome design has yet to replace. The model reads a map as it stands: under a star's
spectrum PlaSim's shortwave takes the land's albedo from two fields, below and above 0.75 µm, each filled from a
surface file at a cold start, and the lab's writer leaves both at the scenario's one value. On the lab's held state
the land receives 120 W/m² at the ground of the 292 W/m² at the top of its air, so each 0.01 of land albedo moves
the globe's absorbed sunlight by 0.30 to 0.46 W/m² and the surface by 0.16 to 0.24 K. Class albedos from a published
table put the land's mean between 0.13 and 0.24, which leaves the world between 1.6 K warmer and 0.9 K cooler than
the runs at 0.2, the central cases between 0.65 K warmer and 0.5 K cooler. The sign depends on the near-infrared
share of the light at the ground, unread in the model so far, and on the brightness of the dry soils, a design
choice. The darkest case makes up 1.6 K of the 2.1 K by which the baseline configuration falls short at the
shield's full light under rows held fixed, and the brightest deepens that shortfall to 3.0 K.

**Recommendation.** Bracket first: three runs of ten model years at the shield's full light, the land at 0.13 and
at 0.24 in both bands and a third with the near-infrared band alone raised, by namelist alone (about 35 minutes
side by side, 8 GB). They replace the estimate's factor of 1.5 with the model's own response, cloud included, and
read how much the near infrared counts. The smallest map (section 5: one pair of band albedos for each moisture
class on the model's grid, 2 to 3 days of work) is then built before the design run, since the span expected of
the bracket, 1.8 to 2.6 K, is as large as the shortfall the design run is to settle. The fuller version waits for
Terluna's biome design.

Tags: [read] a named source, at the reading level section 7 states for it; [calc] arithmetic here; [exp] an
expectation that no run has tested; [prop] a proposal.

## 1. What Terluna's true-colour ground holds

The ground was built on 17 November 2026 for the globe's appearance and rebuilt the next day on Terluna's design
climate [read: Terluna `research/decisions.md`; commit `1d9f67de` on `domain/geography`]. Its code is
`visualization/atlas/appearance.py`, and its product a texture of 16 pixels per degree, `out/textures/albedo.jpg`,
8-bit and sRGB-encoded, in a folder that Git ignores.

| Cover | Rule and input | Luminance of the reflectance [calc] |
|---|---|---|
| Plants | The share of ground under plants rises with aridity (rain over demand), 2.5% at 0.02, 46% at 0.2 and 97% at 1, with trees above 0.3 and herbs turning from straw to green. The aridity is the moisture map's: 1,421 land cells at T21 of a run at sunlight 0.936, carried by pattern scaling to 300.31 K | Forest 0.050, green herbs 0.081, dry herbs 0.171 |
| Bare ground | Dry Munsell colours of Earth's soils at three aridities on highland rock and on basalt; the rock from the LROC team's mare boundaries and Lunar Prospector's oxides, NASA data without redistribution limits by Terluna's manifest | Highland soil 0.29 in desert and 0.19 elsewhere; basalt soil 0.12 to 0.06, on 7.6% of the land |
| Waters | π times the remote-sensing reflectance of three designed waters | Unread here beyond their kind |
| Snow | None: the page states that the run holds neither snow nor sea ice | |

Over Terluna's design land the six classes hold 2.9% (hyper-arid), 21.2% (arid), 24.0% (semi-arid), 8.2% (dry
sub-humid), 14.6% (humid) and 29.2% (wet), and the colours' luminance averages 0.12 over them [read: the moisture
map; calc]. Every quantity is a reflectance in linear sRGB, three broad visible channels that the page lights with
its computed sunlight, and the source describes the land's values as "Earth's surfaces under the same dryness", "a
guesstimate".

For the climate model the ground therefore lacks four things. It holds no reflectance beyond 700 nm. Its channels
are weighted for a display, where a band albedo is weighted by the light that arrives at the ground. Its classes belong
to Terluna's design surface, 58% land in a frame turned 6.7°, and to that surface's climate under a land albedo of
0.2, whereas the lab's mask holds 61.6% land with its own lakes. Its cover curve and soils stand in for choices that
Terluna records as waiting: "the drylands' chosen soils and living crusts wait for the biome design" [read:
decisions, 17 November]. Elsewhere Terluna holds a canopy model (`biosphere/canopy/`) whose leaf optics run from
400 to 2,500 nm and whose record gives a closed canopy an albedo of 0.032 to 0.039 between 400 and 700 nm, where
the record stops.

## 2. What the model takes

| Matter | What the pinned source does | Where |
|---|---|---|
| The albedo the shortwave reads | With a star file `nstartemp` is 1, and `swr` takes `dsalb(1,:)` and `dsalb(2,:)`, the albedos below and above 0.75 µm | `radmod.f90`, 848–851, 2046–2071 |
| Over snow-free land | Both are the background fields `dalbcl1` and `dalbcl2`, preset from `DGROUNDALB` and read from `N032_surf_0175.sra` and `N032_surf_0176.sra` where those exist, one record serving every month | `landmod.f90`, 306–325, 553–563; `surfmod.f90`, 91–186, 244–246 |
| At a restart | The fields come from the restart file; `NEWSURF = 2` resets them to `DGROUNDALB`, and no setting reads the files again | `landmod.f90`, 462–464, 484–496 |
| ExoPlaSim's default ground | A built-in ground spectrum weighted by the star's: 0.184 below 0.75 µm and 0.233 above under the shield's light, which holds 50.4% of its energy below 0.75 µm | `radmod.f90`, 496–516; a run's diagnostic output |
| The Sun's height and snow | Land reflects beam and diffuse light alike, the zenith formulas applying to open water; the fields blend toward a snow albedo with depth, and the lunar runs hold no snow | `radmod.f90`, 2046–2060; `landmod.f90`, 540–559; gap_series.md, section 27 |
| Wet soil | `NWETSOIL` replaces the fields with a formula on the soil's water; ExoPlaSim calls it "a toy model of soil darkness" and turns it off under a star's temperature | `landmod.f90`, 1517–1537; `__init__.py`, 2163–2165, 2838–2845 |
| The vegetation module | SIMBA sets the broadband `dalb` alone, 0.30 on bare soil to 0.12 under full cover, which the shortwave leaves unread under a star file | `simba.f90`, 26–27, 454, 477 |

The lab's writer turns the scenario's `land.albedo` into `ALBLAND` and `DGROUNDALB = (a, a)` and makes surface
files for the land mask and the heights alone [read: `lab/worldlab/exoplasim.py`, 940–943, 1198–1214], so the Open
Moon's land reflects 0.2 in both bands.

**The Earth control's land is uniform as well** [read]. A lab-written Earth run reads Earth's albedo map (code 174)
and fills codes 175 and 176 internally, so under its star file the shortwave takes 0.203 over all snow-free land,
the built-in ground under the Sun's spectrum, and leaves the map unused: its diagnostic output prints "Read dalbcl
<N032_surf_0174.sra>", "Init dalbcl1 [code = 175] internally" and `DGROUNDALB = 2*0.2034`. What that does to the
control's absorbed sunlight is uncomputed here.

A map needs four things of the lab [prop]. The scenario's `land.albedo` accepts a pair of band values and a named
cover beside the single number, the cover's start pinned as `water.lakes_start` pins the lakes'. The writer adds
the two fields as codes 175 and 176 and records the land's mean by band. A run that starts from a stored state
takes the fields through its restart file, whose three records a small tool rewrites after the pattern of
`levels.carry_restart`; a cold start reads the files as they are. The curved air's ledger and CM1's land row, which
read the scenario's land albedo today (regeneration.md, cross-dependency 7), take the land's mean and the site's cell.

## 3. From a cover class to two band albedos

The table joins Terluna's cover rule to BATS version 1e, whose Table 2 lists an albedo below and above 0.7 µm for
eighteen cover types and whose Table 3 lists soils dry and saturated [read: Dickinson et al. 1993]. In the central
case trees take 0.05 and 0.22 (the evergreen broadleaf tree holds 0.04 and 0.20, mixed woodland 0.06 and 0.24),
green herbs 0.09 and 0.30 (short and tall grass), dry herbs 0.15 and 0.35 (semi-desert holds 0.17 and 0.34), and
the soil Terluna's luminance below 0.7 µm with twice that above, BATS's ratio for every soil; soil is dry in the
three driest classes, at three quarters of its dry value in the dry sub-humid class and at BATS's saturated half
in the humid and wet ones.

| Class | Share of Terluna's design land | Plant cover | Terluna's colour, luminance | Below 0.7 µm | Above 0.7 µm | At the ground, 70% of the light below 0.7 µm | 55% below |
|---|---|---|---|---|---|---|---|
| Hyper-arid | 2.9% | 0.03 | 0.29 | 0.29 | 0.58 | 0.38 | 0.42 |
| Arid | 21.2% | 0.22 | 0.23 | 0.22 | 0.46 | 0.29 | 0.33 |
| Semi-arid | 24.0% | 0.72 | 0.14 | 0.13 | 0.33 | 0.19 | 0.22 |
| Dry sub-humid | 8.2% | 0.89 | 0.09 | 0.09 | 0.27 | 0.14 | 0.17 |
| Humid | 14.6% | 0.95 | 0.07 | 0.07 | 0.24 | 0.12 | 0.15 |
| Wet | 29.2% | 0.99 | 0.05 | 0.05 | 0.22 | 0.10 | 0.13 |
| Land, by those shares | | | 0.12 | 0.12 | 0.32 | 0.18 | 0.21 |

All values [calc]. Terluna's plant colours agree with BATS's visible albedos within 0.02, and its desert soil, at
0.29, stands 0.06 above the lightest dry soil of BATS's table.

**What a visible colour leaves out.** A map made from the colours alone would put the humid and wet classes, 44%
of the land, at 0.05 to 0.07 where the two bands put them at 0.10 to 0.15. Published values that fill the gap are
of three kinds. Tables by cover type, such as BATS's, are facts that the lab types with their page. Gridded albedo
of Earth by band comes from MODIS (MCD43C3: black-sky and white-sky albedo in a visible, a near-infrared and a
shortwave band at 0.05°, whose products "have no restrictions on subsequent use, sale, or redistribution"), for
Earth's control and a check of class values. Spectra by material come from the ECOSTRESS library, whose page
states a copyright without a licence, so files fetched from it would stay in the store. The pinned ExoPlaSim
archive already ships twenty spectra drawn from that library, from 0.34 to 14 µm (`basespecs/`): split at 0.75 µm
under a 5,772 K spectrum, its aspen forest returns 0.045 and 0.23, its loam 0.17 and 0.37 and its yellow sand 0.22
and 0.43 [calc], each within 0.03 of BATS's values for a forest and for its lighter soils.

**The Open Moon's light.** A band albedo is the reflectance weighted by the light that reaches the ground in that
band, and the Moon's air removes more of the near infrared than Earth's. On the held state the air over land
absorbs 101 W/m² of the 292 W/m² at the top. PlaSim's band below 0.75 µm scatters, with ozone, absent here, as the
released code's one absorber in it (`radmod.f90`, 82–84, 1935–1984; oxygen's bands of patch 08 aside), so nearly
all of that leaves the upper band, which enters with 145 W/m². At most 55 W/m² of it reaches the ground, 46% of the
120 W/m² arriving there, less whatever the cloud returns to space in that band [calc; a bound]. The share below
0.75 µm at the ground is therefore 54% at the least and plausibly near two thirds, against half at the top, and it
is unread, since the model writes one net flux at the ground. A fuller version takes its weights by wavelength
from the lab's own tools, the surface-light port to 1,000 nm and the radiative–convective model's shortwave beyond.

**Wetness, canopy and the Sun's height.** BATS halves a soil's albedo between dry and saturated and notes that
under a cover of 0.80 or more "relatively little short-wave radiation reaches the ground", the case of the three
wettest classes; in the dry classes a fixed map omits the soil's darkening after rain. A canopy's near-infrared
albedo follows from transfer among its leaves (BATS, p. 22), which the fuller version computes. PlaSim's land
reflects alike at every Sun height, and under the Moon's air 35% of the visible light arrives diffuse with the Sun
overhead [read: Terluna's canopy record], which mutes the dependence.

## 4. The size of the effect

The estimate reads the held state, the confirming run's years 5 and 6 at 300.24 K and a sunlight scale of 0.9925,
from the lab's stored yearly means [calc on `agents/lunar_sweep/reduced/`; gap_series.md, section 24].

| Over land, 61.6% of the globe | W/m² |
|---|---|
| Sunlight at the top, by the cosine of latitude | 292 |
| Absorbed by air and ground; by the ground | 197; 96 |
| Arriving at the ground, the net over 0.8; reflected there | 120; 24 |
| Change of the land's absorbed sunlight for each unit of ground albedo, with every reflected watt escaping | 120 |
| The same, with the air reflecting and absorbing alike on each pass | 49 |
| The same, with the air absorbing on the first downward pass alone | 75 |

The last two rows apply the single-layer model of Donohoe and Battisti (2011), in which the planetary albedo
changes with the ground's by the square of the share of sunlight that reaches the ground, and the variant they
report of Taylor et al. (2007), derived here, in which that square is divided by the share that survives
absorption. Water vapour absorbs in bands that the downward pass has largely emptied, so the truth is expected
between the two [exp]. Over the globe they come to 30 and 46 W/m² for each unit of land albedo. With the lab's
measured 1.9 W/m² per kelvin near 300 K and 181 W/m² for each unit of sunlight scale (gap_series.md, sections 24
and 27), each 0.01 of land albedo is worth 0.16 to 0.24 K, or 0.0017 to 0.0026 of scale. The shortfall at full
light, 1.6 K under rows scaled with T⁴ and 2.1 K under rows held fixed, equals a land albedo 0.07 to 0.13 below
0.2.

The cloud over land, a cover of 0.48, is inside these numbers, since they use the fluxes under the run's own sky.
The light is unevenly spread: land within 30° of the equator is 41% of the land and holds 54% of the sensitivity,
and in a rough classing of the held state the wet class is 32% of the land and holds 40% of it, so the dark, wet
ground counts for more than its area.

| Case | Components | Land's mean albedo at the ground, with 70% and with 55% of the light below 0.7 µm | Surface against the runs at 0.2 |
|---|---|---|---|
| Central | As in section 3 | 0.17 to 0.19; 0.20 to 0.22 | +0.2 to +0.65 K; −0.05 to −0.5 K |
| Dark | Plants at the low end of BATS's types; soils of BATS's colour class 5 (0.16 and 0.32), damp from the semi-arid class on | 0.13 to 0.14; 0.16 to 0.17 | +0.9 to +1.6 K; +0.5 to +1.0 K |
| Bright | Plants at the high end, straw at 0.20 and 0.40; Terluna's soils, dry through the dry sub-humid class; cover at 0.8 of Terluna's rule | 0.19 to 0.21; 0.22 to 0.24 | +0.2 to −0.2 K; −0.3 to −0.9 K |

Each range spans three weightings (Terluna's shares, the held state's classes by area and by sensitivity) and the
two forms [calc]; basalt soils, left out, would lower each mean by about 0.01. The sign is therefore open: a warmer
Moon where the ground's light is mostly visible and the dry soils are of middling brightness, a cooler one where
the near infrared holds close to half of that light or the deserts are as bright as Terluna draws them. The
estimate holds the cloud, the rain and the cover fixed; how rain and cloud respond to a darker wet land beside a
brighter dry one is left to the runs.

## 5. The work

| | Bracket | Smallest map | Fuller map |
|---|---|---|---|
| What it is | Uniform land at 0.13 and at 0.24, and one run at 0.2 below 0.75 µm and 0.30 above | One pair of band albedos for each moisture class on the model's cells, the class from a lab run's own rain and demand | Band albedos from spectra under the Open Moon's ground light, with cover by share inside each cell |
| Code | None: `NEWSURF = 2`, `ALBLAND` and `DGROUNDALB` in three run folders | A classing of a run's yearly means; the writer's two fields and the scenario's forms; the restart tool; the ledger's and CM1's readings | A canopy model for the near infrared; the ground light by wavelength; rock and slope from the 16 pixel/degree surface averaged to cells; patches for damp soil and the Sun's height, each with its Earth control |
| Tests | The diagnostic output echoes the values | A map of 0.2 returns the scalar run's output byte for byte; the two files round-trip and the diagnostic output names both as read; the classing returns stated cells | Band means against BATS's types and MODIS's classes; each patch's identity default |
| Inputs and their rights | None | The lab's own run; BATS's table, typed with its pages; Terluna's cover rule and soil colours at a named commit, as stated inputs | The pinned archive's spectra first; PROSPECT-D's coefficients and further soil spectra, pinned in the manifest with licence and credit; the mare map and oxides, NASA data |
| Work | An hour | 2 to 3 days | 2 to 3 weeks |
| The run that tests it | Ten model years each at a scale of 1.00 from the full-light pair's start: 29 minutes a run on 4 processes, about 35 side by side, 2.7 GB each | Ten model years from the same start beside the uniform run that exists: 29 minutes, 2.7 GB; a cold start of thirty years takes 86 minutes | As the smallest, with a second round once the cover follows the new climate |

Costs follow from 172 s a lunar model year on 4 processes and 199 to 222 s side by side (`lab/README.md`); the
days of work are estimates [prop]. That `NEWSURF = 2` changes the albedo fields alone on the Moon, whose other
reset fields already hold their namelist values, is read from the code and awaits the first run's echo [exp]. The
smallest map's classes come from a run made at 0.2, and the map then shifts the ground's net radiation on which
the demand rests, so the cover is a chain like the lakes', stated with its first link.

**The loop between the climate and the cover** [prop]. A cover that follows the climate makes a loop: the run's rain
and drying power set each cell's class, the class sets the two band albedos, and the albedos move the run. The lab
closes it as it closes the lakes' and the calibrations' loops, by passes to a fixed point: a run under a starting map,
the classes read from that run, the map rewritten, and the same run continued under it, until the land's mean albedo
and the cells' classes hold from one pass to the next (proposed marks: under 0.002 in the mean and under 1% of the
land cells). Each pass is about ten model years, 29 minutes on 4 processes, and with 0.16 to 0.24 K for each 0.01 of
land albedo two to four passes are expected [exp]. The rule from class to cover is an input of the design, since on a
built world much of the cover is chosen, and it is recorded with the map. Bright dry ground can hold its own dryness,
so the loop may have more than one settled state: one search from a dark map and one from a bright map show whether it
has, and where they end apart the lab reports both, as the target stage reports a lock that depends on its start. The
bracket's dark and bright runs are those two starts. Evaporation and roughness, which the cover also changes, stay at
the model's defaults in this first form, and the loop finds a settled state, with the decades of a world's greening
outside it.

## 6. The case against the recommendation

**Against a bracket first.** A uniform change misses the pattern, dark ground where the light is strongest, and the
smallest map's own run beside the existing uniform run would measure a response as well, for 2 to 3 days of work.
The bracket earns its place by what it needs, an hour and no input, and by what it measures: the response with the
cloud free to respond and the weight of the near-infrared band. On a crafted world the ground's cover is also a
quantity of the design, so the bracket sizes one more reply to the question the full-light runs left with the
author, which quantity moves if the design falls short.

**Against the map before the design run.** Before the biome design the map holds a table from Earth's cover and one
project's display colours, a better-reasoned placeholder whose sign stays open. It couples the climate to a cover
that follows the climate, one more loop in the design run's bookkeeping, while the design run's longwave table,
cold cloud and boundary layer are already changing; a result at 0.2 stays comparable with every earlier run and
with Terluna's. For it stand the design run's purpose, to state whether the Open Moon holds 300.3 K within the
shield's light, which a placeholder with a plausible range of 2.5 K leaves conditional on 0.2, and the Earth
control, whose uniform land the same writer would serve.

## 7. What was read, and the limits

Reading levels: **pages**, those pages read as printed; **page**, a repository's or an archive's own web page;
**summary**, a search engine's summary, the weakest level. No paper or dataset entered the repository.

| Source | Level | Taken from it |
|---|---|---|
| Dickinson, Henderson-Sellers and Kennedy 1993, "Biosphere-Atmosphere Transfer Scheme (BATS) Version 1e as Coupled to the NCAR Community Climate Model", NCAR/TN-387+STR | Pages 17, 20–24 and 27 of a scanned copy of 80 | Cover types, albedos in two bands, soil albedos dry and saturated |
| Donohoe and Battisti 2011, "Atmospheric and surface contributions to planetary albedo", J. Climate 24 | Pages 1–9 of the authors' revised manuscript of November 2010 | The single-layer model, equations 4 to 8; Taylor et al. 2007 as they describe it |
| MODIS MCD43C3, version 6.1 (NASA LP DAAC, DOI 10.5067/MODIS/MCD43C3.061) | Page: a catalogue's copy of the product's description | Bands, resolution, terms of use |
| The ECOSTRESS spectral library (Meerdink et al. 2019; Baldridge et al. 2009) | Page | Contents, copyright notice |

In Terluna the study read, on `domain/geography` at `33652197`: `research/decisions.md`, rows 1105 to 1116;
`visualization/atlas/appearance.py` (sha256 5d0bb3a6…4901), lines 1 to 750 and 935 to 1087; the README's section on
the ground in true colour; the moisture map's record (fde70af4…9e08: producer, classes, shares, estimate and
limits) with its code's header and demand; `geography/surface_inputs.json`; the canopy model's README and record;
and on `main` at `0800daaf` the runner's and the GCM README's lines on the land albedo. In the pinned ExoPlaSim
archive it read the lines cited, the docstring of `surfacespecs.py` and the spectra of `basespecs/`, and beside it
the diagnostic output of two lab-written runs of 30 November 2026 on the research drive
(`tmp/lab-damping/verify/v4-earth` and `v4-moon`, sha256 b2ae3730… and 22ec73cb…). In the lab it read
gap_series.md, sections 23, 24 and 27, the writer's lines cited, the scenario and the plan's entry of 6 December.
Berdugo et al. 2020 and PROSPECT-D enter through Terluna's code alone. It left unread Terluna's `render.py`, the
close-view tiles, the sea-appearance study, the biome and soil studies and `domain/ecology`; the lab's
`worldlab/geography.py`, CM1's land table and the ledger's code; and BATS's canopy and snow sections. The
arithmetic is four scripts with their output on the research drive (`agents/land_albedo/`).

Limits. The sensitivities come from two years of one run through a model of one layer, with the top's sunlight set
by the cosine of latitude, which fails in the two rows nearest each pole (3% of the land, given the first form).
The band split at the ground is a bound. The class albedos join one table from Earth's cover types to one
project's cover rule, and the three cases are choices made here. The class shares are Terluna's, on another surface
and state; the held state's own classing, by Terluna's formula with the surface temperature in place of the air's,
puts 63% of the land in the four dry classes where Terluna's map puts 56%. The response of 1.9 W/m² per kelvin was
measured on runs cooling under a longwave table. The Earth control's finding rests on the source and on one run's
diagnostic output.

## 8. Decisions

Taken on 6 December 2026 (the author's decisions):

1. **The bracket runs first.** The three runs of section 5 are made once the design configuration's run at the
   shield's full light is read, and in that configuration, so that they bracket the state the design run starts from:
   about 35 minutes of machine time side by side and 8 GB. They settle whether the land's cover can move the design by
   as much as the shortfall, and with what sign for a given cover.
2. **The smallest map follows.** One pair of band albedos for each moisture class, before the design run where the
   bracket spans more than 0.5 K, as the estimate expects: 2 to 3 days of work, then 29 minutes of machine time. The
   loop between the climate and the cover is closed by passes to a fixed point (section 5).
3. **The Earth control's land is recorded** in the defect log (B51) and the gate stays as it stands.
4. **The map holds Terluna's cover rule as a stated input,** at a named commit, with BATS's band values, and the dry
   soils' brightness is given as a range of two maps, a dark and a bright, since that brightness is a design choice
   still to be made: 29 minutes of machine time for each map.
5. **The Earth control keeps its uniform land.** A probe ran the fixed-sea control for fifteen model years with the
   model's own map of Earth's albedo in both band fields, beside its twin under the uniform 0.203 (gap_series.md,
   section 30). By the criterion fixed beforehand little moved in the global means, and no mark against measurement
   changed its band, so the control's land stays as it is and its calibrations keep the state they were fitted on.
   Under those means the land's bands of latitude moved by several W/m² with opposite signs, the northern tropics'
   land cooling by 0.67 K and the southern land taking 11% more rain; that reading stays on record under B51, and it
   shows for the Open Moon that a map moves where the rain falls even where the global means hold.

## 9. The later climate and the turned surface, 11 December 2026

The [fixed-atmosphere comparison](settled_climate.md#4-cover-rock-and-the-two-solar-bands) used the climate's
own 2 m temperature, rain and net surface radiation to assign classes, with the parent rock in that climate's
orientation. The short band supplied 61.0% of the two-band light over land in the later design sample, compared
with 67.1% at the warm start. The central map changed global solar absorption by −1.05 W/m² in the later sample
and +0.54 W/m² at the start. The same canopy on darker soils changed the later result to +0.93 W/m². The following
test measured the response of temperature and precipitation.

## 10. Coupled surface comparisons, 11 December 2026

The [three uniform runs](open_moon_budgets.md#3-ground-cover-under-full-light) spanned 3.41 K in year 10.
Raising near-infrared reflectance alone from 0.20 to 0.30 cooled the globe by 1.14 K relative to uniform
0.20. With the initial plants held fixed, the darker soil prescription gave a 2.03 K warmer globe on
average in years 6–10 than the central prescription. The driest third of land warmed by 2.68 K and
received slightly less precipitation. Most of the extra land precipitation fell on the wettest third.

Updating the cover rule every ten years gave four climates spanning 5.25 K in years 31–40. Their
twenty-year temperature trends still indicated cooling. At year 40 the maps reclassified 21.9–30.0%
of land cells, compared with 18.4% for the same calculation under constant 0.20 land. Each exceeded
the 1% bound. Soil development, wetting and plant cover remain design choices. This motivated a comparison of fixed materials
across different starting climates.

## 11. Fixed materials from two cooler climates, 11 December 2026

The [fixed maps](open_moon_trials.md#3-soils-plants-and-reflectance) use a semi-arid plant share
of 46.67% from the proposed soil design. In the arid and semi-arid cells I assigned crust to 85% of
the gaps between plants. Giving it the reflectance of the ground underneath or 60% of that value
changed mean land reflectance from 0.126 and 0.300 to 0.106 and 0.259 in the two solar bands.
Across 33,144 land columns with the air held fixed, that change increased global solar absorption
by 1.42 W/m². In a separate calculation at the lower crust reflectance, choosing between two measured
clay loams moved absorption by 1.66 W/m².

With the same fixed vegetation and soils, darkening the crust warmed the global surface by 1.21 and
1.54 K relative to pale crust over years 6–10 after restarts at years 70 and 117 respectively. Against
uniform land reflectance of 0.20 the darker map gave 0.79 and 0.50 K of warming. These ten-year
comparisons sample adjustment from two states of one simulation.

Only the two prescribed maps entered the coupled tests. The measured wet and dry reflectances
constrain the next choice of surface by composition, crust cover and the duration of soil wetness in daylight.
