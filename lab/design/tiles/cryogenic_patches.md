# Cryogenic switchable optical patches

22 December 2026 · [Tile science hub](README.md) · [Designing an array from its tiles' parts](../array_tiles.md) ·
[Material table](../../arrays/materials.json) · [Open Moon design](../../arrays/open_moon_design.json)

The Open Moon four-family tile baseline (`bfcf99c`) relies on switchable reflective patches along all four edges of
every tile to generate attitude torque, shape orbital eccentricity, and supply the `5%` resting solar dimmer on window
tiles. Those patches remain unbuilt design targets (`2.0 g/m²`, `gain = 0.35–0.40`, `5 J/m²` switching energy, `20`
budgeted switches per orbit, zero hold power). Standard solar-sail reflectivity control devices (polymer-dispersed
liquid crystals and ionic electrochromics) freeze or absorb excessive sunlight near the shell's `~175 K` operating
temperature.

This study screens five physical switching families against the committed `bfcf99c` requirements and runs pure-Python
sizing sensitivities with `worldlab.array_design.read` (`array_tile.size`) and `worldlab.array_design.glow`. Replacing
low-contrast (`ΔR = 0.35–0.40`) thin-film coatings with **high-contrast (`ΔR = 0.80`) in-plane retracting specular
mirror shutters** — primarily mechanical roll-up or pleated reflective blinds along perimeter bays, with electrostatic
roll-up or sliding micro-shutters as a lighter long-term option — avoids cryogenic freeze-out, preserves open-state
transmission across oblique orbital angles and tapered corner clearances (where fixed `0°–90°` rotating slats
self-shadow), halves covered patch area, raises attitude grip by `3.1–5.2%`, reduces switching power `~100–115×`, and
fits `5–10 g/m²` hardware below the sampled ballast floors of all four tile families (and `20 g/m²` below the sampled
floors and family means of both annulus families, with full ring-by-ring floor closure deferred to a complete stack
run).

## 1. Requirements from the `bfcf99c` Open Moon baseline

In [open_moon_design.json](../../arrays/open_moon_design.json) and
[array_design.json](../../validation/array_design.json) (`bfcf99c`), patches operate under seven coupled constraints
`[calc; target]`:

1. **Thermal and radiation environment:** In Terluna's optical-thermal calculation (`results/glow.json`), sunlit
   single-layer films equilibrate at `172.9–174.5 K` (annulus) and `175.8–177.3 K` (window), warming to `191–207 K` in
   two-layer sunward overlaps and cooling further under oblique light or during lunar eclipses on inner rings, all in
   hard vacuum under unattenuated solar VUV and charged-particle flux.
2. **Reflectance-area product (`share × gain`):** Resting patches stay half-switched to add or subtract radiation
   pressure symmetrically. Required `share × gain` equals `0.100` on inner and outer window tiles (producing the `5%`
   resting solar dimmer via `0.5 × 0.100`), `0.070` on inner annulus tiles, and `0.1155` on outer annulus tiles
   (`28.2`, `39.4`, `74.7`, and `123.2 km²` of baseline patch area per tile).
3. **Solar-absorption ceiling:** Switching modulates **reflectance against transmission** (or specular direction),
   holding added broadband solar absorptance near zero. Baseline `bfcf99c` film absorptance (`4.49%` window, `3.02%`
   annulus) concentrates in the ultraviolet (`< 400 nm`), which upstream films strip out before sunlight reaches
   overlapping or night-side tiles, holding whole-Moon infrared glow to `1.70 W/m²` (`2.73 W/m²` day, `0.67 W/m²`
   night). By contrast, visible and near-infrared absorbers pass through upstream tiles at `~86–88%`: running
   `array_design.glow` with `+1%` fleet-wide broadband solar absorptance raises lunar glow by **`+2.28 W/m²`
   whole-Moon (`1.70 → 3.98 W/m²`), `+2.46 W/m²` day (`2.73 → 5.19 W/m²`), and `+2.10 W/m²` night (`0.67 → 2.77 W/m²`)**,
   reaching `12.6–22.1 W/m²` whole-Moon at `+5–10%` `[calc]`.
4. **Switching cadence and lifetime:** Across nodal radii `p = 17,761–19,898 km` at eccentricity `e = 0.050`
   (semi-major axes `a = p / (1 − e²) = 17,806–19,948 km`, `GM = 4.9028 × 10¹² m³/s²`), one lunar orbit spans
   `59.2–70.2 h` (`125–148` orbits/year), while `array_tile.size` evaluates the conservative inner sizing radius
   `17,400 km` (`57.2 h` period, `153` orbits/year) `[calc]`. The active regulator
   ([array_keeping.py](../../worldlab/array_keeping.py)) updates commands `24` times per orbit (`~3,000–3,550`
   updates/year, or `~3.0–3.6 × 10⁴` updates per decade), while `open_moon_design.json` budgets `20` full-area switches
   per `57.2 h` orbit for power sizing. Actuation over seconds to minutes suffices, and steady holding power must stay
   negligible.
5. **Oblique incidence and tapered corner depth:** Tiles follow orbital axes across orbital longitude `u ∈ [−π, π]`
   while leaning up to `25.7°` (plus `5.1°` solar rise) and rolling `30°–35°` ([array_tiles.md](../array_tiles.md)). Any
   shutter mechanism must preserve clear open-state transmission at large incidence angles and remain thin near the tile
   corners, where `bfcf99c` tapers boom half-depth (`tip_half_depth_m`) to `8.1–10.5 m`.
6. **Local pressure loading:** A patch strip switched fully on receives `3–4×` the mean solar pressure that sizes the
   bare carrier membrane ([array_tiles.md](../array_tiles.md#what-stays-open)).
7. **Optical uniformity at the Moon:** Window tiles (`0°–11°`) cross sunward at apolune `r = p / (1 − e) =
   18,696–19,825 km` (`16,958 km` above the sub-solar lunar surface, Moon radius `1,737.4 km`, reaching `~19,825 km`
   toward the limb). At those distances, the Sun's `0.533°` angular diameter blurs features smaller than `~158–184 km`
   across the lunar disc `[calc]`. Since `11–13 km` window tiles span under a twelfth of that penumbra disc,
   concentrating patches into narrower, higher-contrast perimeter strips leaves lunar illumination smooth.

## 2. Candidate mechanisms at ~175 K

| Mechanism | Operating basis | Cryogenic `~175 K` status | Typical `ΔR` (solar) | Added broadband absorption / glow risk | Switching energy | Key engineering risk |
|---|---|---|---|---|---|---|
| **1. Liquid-crystal RCD (PDLC)** | Electric field aligns LC droplets (specular vs diffuse) `[flight: IKAROS 2010, warm 14 m sail]` | **Fails unheated:** nematic viscosity diverges into freeze-out below `~210–240 K` `[lab]` | `~0.1–0.2` effective force swing (diffuse scatter) | Moderate (polymer + ITO absorption) | Low (`~mJ–J/m²` capacitive, plus heater power) `[target]` | Freeze-out at `175 K`; heating `28.2–123.2 km²`/tile demands `6.6–20.6 GW` and adds heavy glow |
| **2. Ionic electrochromics (`WO₃`, polymers)** | Ion intercalation toggles optical state `[lab]` | **Fails unheated:** Arrhenius ion conductivity collapses near `175–200 K` `[lab]` | `0.3–0.6` (often absorptive) | **High:** dark state absorbs visible sunlight (`+2.3 W/m²` glow per `+1%`) | `~10–100 J/m²` `[target]` | Ionic freeze-out plus severe lunar infrared glow from broadband solar absorption |
| **3. Non-volatile chalcogenide PCM (`Sb₂S₃`, `Sb₂Se₃`, `GSST`)** | Thermal pulse switches amorphous ↔ crystalline `[lab: Delaney et al. 2020; Zhang et al. 2019]` | **Bistable cold:** zero hold power once latched at `175 K` `[lab]` | `Δn = 0.60–0.77` (`Sb₂S₃`/`Sb₂Se₃`) or `~2.0` (`GSST`) in NIR `[lab]` | **High in visible:** strong visible-band solar absorption `[lab]` | **`200–500 J/m²`** (`20–50 mJ/cm²` pulse thresholds) `[lab]` | MW-scale switching power per tile (`0.55–5.98 MW` full toggle); visible absorption heats film |
| **4. Electrostatic sliding / roll-up micro-shutters** | Capacitive pull-in or comb drive slides or unrolls metallized foil in-plane `[flight: ST5 2006 sliding MEMS, warm 10 cm; JWST NIRSpec 38 K electrostatic latch + magnetic sweep; lab: roll-up blinds]` | **Operates cold:** electrostatic latching flown at `38 K` on JWST; dry flexures operate at `4–100 K` `[flight; lab]` | **`0.80–0.85`** (specular mirror vs open aperture) | **Low:** reflective metallized foil (`Al`/`Ag` on thin film) | **`< 0.1 J/m²`** capacitive (`½ C V²`) `[calc]` | `50–200+ V` vacuum breakdown / plasma arcing (why JWST used magnetic sweep actuation); UV flexure embrittlement; stiction |
| **5. Perimeter mechanical retracting blinds (in-plane roll-up / pleated) vs rotating slats** | Motorized/spring rollers or accordion folds retract metallized mirror foil in-plane along perimeter bays `[flight: ROSA/ACS3 rolled deployment, one-time warm; lab: dry-lube cryo drives]` | **Operates cold:** metals, composites, flexures and dry-lube (`MoS₂`/`WS₂`) drives `[lab]` | **`0.80–0.85`** (deployed mirror vs retracted clear bay) | **Low:** specular reflection against open vacuum bay | **`~10⁻⁴–0.1 J/m²`** (ideal retraction KE `1.4–5.6 × 10⁻⁴ J/m²`; `0.1 J/m²` with losses) `[calc]` | Roller/drive wear and cold-welding across `~3–4 × 10⁴` cycles/decade; film creasing at `175 K`; edge-concentrated inertia (rotating `0°–90°` slats fail oblique transmission) |

### Limits of fluid, ionic, thermal-switching and fixed-slat concepts

- **Liquid crystals and ionic electrochromics:** JAXA's IKAROS mission (`2010`; Funase et al. `2010`, Tsuda et al. `2013`,
  Chujo et al. `2018`) flew edge-mounted PDLC reflectivity control devices for fuel-free steering on a `14 × 14 m`,
  `7.5 µm` polyimide sail at warm `~1 AU` temperatures over its months-long primary demonstration `[flight]` — orders of
  magnitude smaller, warmer and shorter-lived than the Open Moon shell. Below `~210–240 K`, nematic liquid crystals
  freeze and ionic electrochromics lose electrolyte mobility exponentially `[lab]`. Holding `glow.json`'s `~175 K`
  two-sided normal emissivities constant as a grey approximation (`1.13` window → `232.4 W/m²`, `0.81` annulus →
  `167.3 W/m²`), warming each family's baseline perimeter patches from `175 K` to `260 K` in vacuum demands `6.6–9.2 GW`
  on window tiles (`28.2–39.4 km²`) and `12.5–20.6 GW` on annulus tiles (`74.7–123.2 km²`) — `6.6–20.6 GW` of
  continuous heater power per tile `[calc]`, leaving heated fluid or ionic devices unviable.
- **Chalcogenide phase-change films (`Sb₂S₃`, `Sb₂Se₃`, `GSST`):** While `VO₂` requires continuous heating above its
  `~340 K` transition, chalcogenides latch into either structural phase at `175 K` with zero hold power, and capped
  `Sb₂Se₃` devices from the Southampton/Muskens/Lawson/Rios groups have exceeded `10⁶–10⁷` optical cycles and
  `1.4 × 10⁸` integrated ITO-heater cycles `[lab]`. High switching energy and visible-band solar absorption weigh
  against direct adoption: (1) amorphization pulse fluences of `20–50 mJ/cm²` equal `200–500 J/m²` (`40–100×` the
  baseline `5 J/m²`), driving `0.55–5.98 MW` of continuous switching power per tile at `20` full switches per `57.2 h`
  orbit (`55–239 kW` at `200 J/m²`, or `137–598 kW` at `500 J/m²`, even when incremental steps toggle only `10%` of
  patch area) `[calc]`; and (2) `Sb₂S₃`, `Sb₂Se₃` (Delaney et al. `2020`) and `GSST` (Zhang, Hu et al. `2019`) achieve
  low loss in telecom and thermal infrared (`1–18.5 µm`, `k < 10⁻⁵` at `1,550 nm`) while absorbing strongly across the
  visible solar band `[lab]`, conflicting with the `+2.28 W/m²` per `+1%` broadband lunar glow penalty.
- **Why fixed `0°–90°` rotating louvre slats fail oblique incidence and corner depth:** Closely packed Venetian-blind
  slats (width `w`, pitch `w`) latched at `90°` perpendicular to the tile look clear only near normal incidence. Because
  tiles follow orbital axes across `u ∈ [−π, π]` with leans up to `25.7°` and rolls to `35°`, cross-track slats block
  `~|tan u|` (`100%` blocked for all `|u| ≥ 45°`), while along-track slats block `48%` even at `u = 0°, roll = 0°` on
  `outer annulus` (`25.7°` lean), `70%` during a `35°` day roll, and `100%` for `|u| ≥ 61.3°`, adding stray oblique
  reflections `[calc]`. Rotating `10 m` slats `90°` out of plane also adds `5 m` (centre-hinged) or `10 m` (edge-hinged)
  depth along the perimeter, encroaching directly on `bfcf99c`'s tapered corner half-depth (`tip_half_depth_m =
  8.1–10.5 m`). Avoiding self-shadowing therefore favours **in-plane area retraction** (roll-up blinds, pleated shades,
  or sliding panels) over out-of-plane `0°–90°` slats unless slats track the Sun continuously at wide spacing.

### Advantages of high-contrast in-plane retracting shutters

Replacing molecular switching with **in-plane geometric retraction** of a high-reflectance mirror foil (`R ≈ 0.85–0.90`,
wound onto slender perimeter rollers, folded in-plane like a pleated shade, or slid behind compact perimeter mullions)
brings four coupled gains:

1. **Cold operation, flat profile and minimal absorption:** Aluminized or silvered thin films reflect effectively at
   `175 K`, stay flat inside `tip_half_depth_m` when open or closed, preserve clear open-state transmission at all
   orbital longitudes `u`, leans and rolls, and add negligible solar absorption.
2. **Half the covered area and longer lever arm:** Raising `gain` from `0.35–0.40` to `0.80` cuts required patch
   `share` from `25%` to `12.5%` on window tiles (`14.1` and `19.7 km²`) and from `20–33%` to `8.75–14.44%` on annulus
   tiles (`32.7` and `53.9 km²`) at identical `share × gain` (`0.070–0.1155`) and identical `5%` resting window dimming.
   Narrower strips shift closer to the tile edge, raising torque `grip` by `3.1–5.2%` (`125.3 → 129.6`,
   `206.8 → 213.9`, `534.4 → 550.8`, and `850.5 → 895.1 kN·m`) `[calc]`.
3. **Minimal actuation work:** Retracting a `10 g/m²` mirror strip in-plane across a `10 m` perimeter bay in `60 s`
   requires `1.4 × 10⁻⁴ J/m²` (constant speed) to `5.6 × 10⁻⁴ J/m²` (triangular speed profile) of translational kinetic
   energy and does zero work against normal solar radiation pressure `[calc]` (for comparison, rotating a `10 m` slat
   `90°` in `60 s` requires `2.9 × 10⁻⁵` to `1.1 × 10⁻⁴ J/m²` centre-hinged with zero net SRP torque, or `1.1 × 10⁻⁴`
   to `4.6 × 10⁻⁴ J/m²` edge-hinged plus `3.6 × 10⁻⁵ J/m²` normal-incidence specular SRP work `[calc]`). Even allowing
   `~200–700×` roller friction, guide-cable tension, or converter losses (`0.1 J/m²`), switching power falls `~100–115×`,
   from `13.7–59.8 kW` to `0.14–0.52 kW` per tile `[calc]`.
4. **Decoupling local pressure from the fragile carrier sheet:** Mounting perimeter roll-up cassettes or pleated bays on
   dedicated outer truss bays or perimeter tension cables transfers full-on solar pressure directly into the booms and
   cables, offloading the `3–4×` local patch pressure spike from the `~0.7 µm` carrier film.

## 3. Sensitivity on the committed `bfcf99c` tile sizing

Running `worldlab.array_design.read` (`array_tile.size`) directly on [open_moon_design.json](../../arrays/open_moon_design.json)
(`bfcf99c`) while holding `share × gain` fixed measures how much hardware mass and switching energy each tile family
accommodates within its ballast budget. In `bfcf99c` ([array_design.json](../../validation/array_design.json)), hub
ballast caps are `6.20`, `6.53`, `21.67`, and `37.69 g/m²`; family-wide mean ballast (`ballast_Gt / (tiles × area)`) is
`2.29`, `2.74`, `8.59`, and `19.61 g/m²`; and the 13 sampled rings per side span `1.43–3.23`, `1.80–3.71`,
`3.99–16.91`, and `17.52–33.18 g/m²` `[calc]`:

| Case (`share × gain` held at baseline) | Inner window dry (`g/m²`) | Outer window dry (`g/m²`) | Inner annulus dry (`g/m²`) | Outer annulus dry (`g/m²`) | Outer annulus steady power | Outer annulus grip |
|---|---:|---:|---:|---:|---:|---:|
| **Baseline `bfcf99c`** (`gain 0.35–0.40`, `2 g/m²`, `5 J/m²`) | `40.95` | `43.41` | `42.23` | `63.31` | `409.4 kW` (`59.8 kW` sw) | `850.5 kN·m` |
| **Shutter `ΔR = 0.80`, `5 g/m²`, `0.1 J/m²`** | `41.12` (`+0.17`) | `43.58` (`+0.17`) | `42.31` (`+0.08`) | `63.49` (`+0.18`) | `351.0 kW` (`0.52 kW` sw) | `895.1 kN·m` |
| **Shutter `ΔR = 0.80`, `10 g/m²`, `0.1 J/m²`** | `42.02` (`+1.07`) | `44.44` (`+1.03`) | `43.33` (`+1.10`) | `65.52` (`+2.21`) | `361.7 kW` (`0.52 kW` sw) | `895.1 kN·m` |
| **Shutter `ΔR = 0.80`, `20 g/m²`, `0.1 J/m²`** | `43.80` (`+2.85`) | `46.15` (`+2.74`) | `45.35` (`+3.12`) | `69.58` (`+6.27`) | `383.1 kW` (`0.52 kW` sw) | `895.1 kN·m` |
| **Shutter `ΔR = 0.80`, `30 g/m²`, `0.1 J/m²`** | `45.59` (`+4.64`) | `47.86` (`+4.45`) | `47.38` (`+5.15`) | `73.64` (`+10.33`) | `404.6 kW` (`0.52 kW` sw) | `895.1 kN·m` |
| **PCM `20 J/m²` eff.** (`10%` area toggled/step, `2 g/m²`) | `40.95` | `43.41` | `42.23` | `63.32` | `588.8 kW` (`239.3 kW` sw) | `850.5 kN·m` |
| **PCM `200 J/m²`** (full toggle, `2 g/m²`) | `40.98` | `43.44` | `42.25` | `63.35` | `2,742 kW` (`2,393 kW` sw) | `850.5 kN·m` |
| **PCM `500 J/m²`** (full toggle, `2 g/m²`) | `41.02` | `43.48` | `42.28` | `63.41` | `6,331 kW` (`5,982 kW` sw) | `850.5 kN·m` |

Through `30 g/m²`, the governing part-load check remains the spinning rims at `0.80` of admissible stress,
`carrier_stress_share` stays below `0.019`, and `scalloped_support` sizes booms and cables within their structural
limits `[calc]`. Because `array_design.json` stores only 13 sampled rings per side (omitting the innermost 51 rings/side
of `outer annulus`, 29 rings/side of `inner annulus`, 11 rings/side of `outer window`, and the trough near `1.5°` in
`inner window`), unsampled inner-edge rings hold less ballast than the sampled floors (for example, `outer annulus`
mean ballast is `19.61 g/m²` while its upper-half samples span `17.5–33.2 g/m²`, implying inner-edge rings well below
`17.5 g/m²`). Within that caveat, **`5–10 g/m²` shutters (`+0.08` to `+2.21 g/m²` dry loading)** stay below the sampled
ballast floors and family means across all four tile families, while **`20 g/m²` shutters (`+3.12` and `+6.27 g/m²` dry
on annulus)** stay below the sampled floors and family means of both annulus families (and inside window ballast caps of
`6.20–6.53 g/m²` while exceeding the lightest sampled window rings). Checking exact ring-by-ring floor closure and testing whether `20–30 g/m²`
annulus hardware requires shifting the family transition angle belongs to a full `worldlab.array_design` run (Check 2).

### Perimeter inertia caveat in `array_tile.size`

`array_tile.size` currently combines patch mass (including the `20%` growth allowance) into `sheet` and multiplies by
the uniform-membrane radius of gyration (`spread`, near `M L² / 12` for a square of side `L`), omitting outer-edge
concentration. Mass distributed along all four perimeter edges of a square has roughly `2×` the in-sheet moment of
inertia per kilogram (`M L² / 6` versus `M L² / 12`) `[calc]`. Placing the `ΔR = 0.80` patch mass along the `clear_m`
(`0.95 L`) perimeter raises total in-sheet tile inertia (and `about_normal` inertia proportionally) by `+2.3% to +3.4%`
at `10 g/m²` (`1.05–1.73 g/m²` tile-average patch mass with growth), `+4.4% to +6.5%` at `20 g/m²`, and
`+6.4% to +9.3%` at `30 g/m²` (or `+2.9% to +11.4%` if placed at full side `L`) `[calc]`. Updating `array_tile.size` to
account for perimeter inertia across both axes is required before locking final spinning-rim mass for `20–30 g/m²`
hardware.

## 4. Recommended architecture and next lab steps

1. **Primary near-term candidate — in-plane mechanical roll-up or pleated reflective blinds (`10–20 g/m²` target, `ΔR = 0.80`):**
   Deploy aluminized or silvered thin-film strips in-plane across dedicated perimeter bays using slender composite
   rollers, accordion pleats, or overlapping sliding panels driven by latched cryogenic actuators with dry-lubricated
   bearings (`MoS₂`/`WS₂`) or compliant flexure couplings across `~3–4 × 10⁴` updates per decade. Staying in-plane
   preserves clear transmission across all orbital longitudes `u`, leans and rolls while staying well inside the
   `8.1–10.5 m` tapered corner half-depth (`tip_half_depth_m`). On annulus tiles, `15–20 g/m²` mechanical hardware
   trades against hub ballast; on window tiles, `5–10 g/m²` stays inside the sampled ballast floor and family mean.
2. **Secondary lightweight candidate — electrostatic roll-up or in-plane sliding micro-shutters (`5–10 g/m²`, `ΔR = 0.80`):**
   Suited for the mass-sensitive `11 km` and `13 km` window tiles once high-voltage (`50–200 V`) vacuum-breakdown and
   plasma-charging mitigation (the hazard that motivated magnetic sweep actuation beside electrostatic latching on
   JWST NIRSpec), radiation-tolerant dielectric insulation, and cryogenic flexure fatigue are qualified.
3. **Concrete follow-up checks for this workspace:**
   - **Check 1 (code, pure Python):** Add a perimeter-inertia option or correction in `array_tile.py` (updating both
     `in_sheet` and `about_normal` inertias for edge-strip patch mass) so spinning-rim sizing reflects edge-mounted
     shutters accurately.
   - **Check 2 (GEEKOM, ~7–8 min):** Run `worldlab.array_design` on a `ΔR = 0.80` shutter specification (`10 g/m²`
     window, `20 g/m²` annulus, `0.1 J/m²`) to test full six-year stack closure, ring-by-ring ballast floors across all
     `1,388` rings, and total fleet mass.
   - **Check 3 (parts breakdown):** Size an in-plane roll-up or pleated perimeter bay (roller diameter, composite shaft
     stiffness, dry-lube bearing life, film bend radius at `175 K`, and actuator mass) to replace the `10–20 g/m²`
     estimate with a parts-level budget.

## Sources

- Local committed code and records `[calc]`: `bfcf99c` (`lab/arrays/open_moon_design.json`,
  `lab/validation/array_design.json`, `lab/worldlab/array_tile.py`, `lab/worldlab/array_design.py`,
  `lab/design/array_tiles.md`) and Terluna `research/studies/solar_shield_array/results/glow.json` (`172.9–177.3 K`
  single-layer sunlit equilibrium; `0.8125` annulus and `1.1284` window two-sided normal emissivities).
- External hardware and material literature (drawn from published mission descriptions and web literature summaries;
  archiving primary PDFs remains future work if a candidate advances to detailed design):
  - **IKAROS PDLC Reflectivity Control Devices `[flight]`:** Funase, Mori, Tsuda et al. (`2010`, 61st IAC), Tsuda et
    al. (`2013`, *Acta Astronautica* 82:183–188), and Chujo et al. (`2018`, *J. Spacecraft and Rockets* 55:1509–1518);
    `14 × 14 m`, `7.5 µm` polyimide sail operating warm near `1 AU` for months.
  - **Chalcogenide optical phase-change materials `[lab]`:** Delaney, Zeimpekis, Lawson, Hewak & Muskens (`2020`, *Adv.
    Funct. Mater.*, `Sb₂S₃` `Δn = 0.60`, `Sb₂Se₃` `Δn = 0.77`, `k < 10⁻⁵` at `1,550 nm`, visible absorption); Zhang,
    Hu et al. (`2019`, *Nat. Commun.* 10:4279, `GSST` `Δn ≈ 2.0`, `1–18.5 µm` IR transparency); Southampton / Muskens /
    Lawson / Rios follow-on `Sb₂Se₃` endurance studies (`> 10⁶–10⁷` optical cycles; `> 1.4 × 10⁸` ITO-heater cycles).
  - **Space microshutters and rolled thin-film deployment `[flight; lab]`:** NASA GSFC JWST NIRSpec Microshutter Array
    (Moseley, Kutyrev et al.; `~38 K`, `~250,000` `100 × 200 µm` SiN shutters on a rigid Si wafer using magnetic sweep
    actuation and electrostatic latching); NASA ST5 (`2006`, Osiander, Farrar, Swanson et al., JHU APL / NASA GSFC;
    `10 cm` warm Earth-orbit electrostatic comb-drive in-plane sliding MEMS shutters, `~0.03` emittance swing); ISS
    ROSA and NASA ACS3 (`2024`) rolled space thin-film/boom deployments (warm, one-time deployment).
