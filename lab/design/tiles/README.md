# Tile science and hardware design

22 December 2026 · [Array programme](../array.md) · [Designing an array from its tiles' parts](../array_tiles.md) ·
[Material table](../../arrays/materials.json) · [Open Moon design](../../arrays/open_moon_design.json) ·
[Limits of the core](../../../notes/array.md)

This directory collects component-level science and engineering studies for orbital shield tiles. Each study examines an
unbuilt hardware target or material assumption listed in [array_tiles.md](../array_tiles.md#what-stays-open), screens
candidate physical mechanisms against the orbital environment, and produces grounded sizing inputs for
[array_tile.py](../../worldlab/array_tile.py) and [materials.json](../../arrays/materials.json).

## Current baseline (`bfcf99c`, 22 December 2026)

The Open Moon four-family design ([open_moon_design.json](../../arrays/open_moon_design.json), recorded in
[array_design.json](../../validation/array_design.json)) closes across all orbital, clearance and structural checks with
`1,388` rings at `17,761–19,898 km` nodal radius (semi-major axis `17,806–19,948 km` at eccentricity `0.050`),
`11.8 million` tiles and `139 Gt` total mass (`21 Gt` of hub ballast), sending the Moon `1.70 W/m²` whole-Moon average
infrared glow (`2.73 W/m²` day, `0.67 W/m²` night):

| Family | Side | Sky zone | Film | Dry loading | Mean / sampled ring ballast (cap) | Patch `share × gain` |
|---|---:|---|---|---:|---:|---:|
| Inner window | `11 km` | `0°–6°` | `1.0 µm` TiO₂ / `10 µm` SiO₂, coated | `40.95 g/m²` | `2.29` / `1.4–3.2 g/m²` (`6.20`) | `0.25 × 0.40 = 0.100` |
| Outer window | `13 km` | `6°–11°` | `1.0 µm` TiO₂ / `10 µm` SiO₂, coated | `43.41 g/m²` | `2.74` / `1.8–3.7 g/m²` (`6.53`) | `0.25 × 0.40 = 0.100` |
| Inner annulus | `20 km` | `11°–21°` | `0.1 µm` TiO₂ / `4 µm` SiO₂, coated | `42.23 g/m²` | `8.59` / `4.0–16.9 g/m²` (`21.67`) | `0.20 × 0.35 = 0.070` |
| Outer annulus | `20 km` | `21°–26°` | `0.1 µm` TiO₂ / `4 µm` SiO₂, coated | `63.31 g/m²` | `19.61` / `17.5–33.2 g/m²` (`37.69`) | `0.33 × 0.35 = 0.1155` |

Family-wide mean ballast comes from `ballast_Gt / (tiles × area)`, whereas sampled ring ballast lists the 13 rings per
side stored in `array_design.json` (which omit the innermost rings of each annulus and outer-window zone). In Terluna's
optical-thermal calculation (`results/glow.json`), sunlit single-layer films equilibrate at `172.9–177.3 K` (warming to
`191–207 K` in two-layer sunward overlaps and cooling further under oblique light or during lunar eclipses) in hard
vacuum under unattenuated solar vacuum-ultraviolet and charged-particle flux.

## Studies

| Study | Component | Status | Key finding |
|---|---|---|---|
| [Cryogenic switchable optical patches](cryogenic_patches.md) | Edge reflectance modulators | First study (`2026-12-22`) | Liquid-crystal and ionic electrochromic films freeze near `175 K`, broadband absorption raises lunar glow `~2.3 W/m²` per `+1%`, and fixed `0°–90°` louvres self-shadow across orbital angles; high-contrast (`ΔR = 0.80`) **in-plane mechanical roll-up/pleated blinds** or electrostatic shutters halve patch area, cut switching power `~100–115×`, and fit `5–10 g/m²` hardware inside all four families' sampled ballast floors (with `20 g/m²` inside annulus sampled floors and means) |

## Open tile-science backlog

Each item tracks an open point from [array_tiles.md](../array_tiles.md#what-stays-open) so studies target the lab
decisions they settle:

| Priority | Topic | Current assumption in `bfcf99c` | Decision a study must settle |
|---:|---|---|---|
| 1 | **Cryogenic switchable optical patches** | `2.0 g/m²`, `gain 0.35–0.40`, `5 J/m²`, zero hold power (`assumed`) | Which physical mechanism operates at `~175 K` with minimal solar absorption and clear oblique transmission, and what areal mass, perimeter inertia and switching-power inputs replace the assumed patch fields in `array_tile.py` ([first study](cryogenic_patches.md)) |
| 2 | **Sub-micron UV and cryogenic carrier sheet** | `1.0 g/m²` (`~0.7 µm`), `1,400 kg/m³`, `100 MPa` (`assumed`) | Whether orbital flat-cast polyimides shielded behind TiO₂ survive multi-decade VUV at `~175 K`, or whether an inorganic silica mesh or flexible glass carrier replaces polymer |
| 3 | **High-speed composite spinning rims** | `1,000 m/s`, `1,600 kg/m³`, `2.0 GPa` allowable (`assumed`) | Cryogenic fatigue margin of Toray T1000G/T1100G hoops versus derating to `700–800 m/s` commercial flywheel stresses inside the ballast margin |
| 4 | **Thin-walled truss posts, joints and local sheet loads** | M55J/cyanate tube layup (`published`), post `t/r` down to `1/3,243` (thinner than SP-8007's `1/1,500` test limit); sheet sized for `2×` mean light load | Validated buckling knockdown below `t/r = 1/1,500`, orbital pultrusion joint mass, and offloading the `3–4×` active-patch local pressure from the main carrier membrane |
| 5 | **Metre-scale relative navigation** | Exact instantaneous position and velocity (`assumed`) | Cislunar optical or RF ranging architecture (building on Proba-3 and GRACE-FO heritage) achieving `~2–5 m` relative precision across `11.8 million` tiles and its mass and power budget |
| 6 | **Power supply and storage at `~175 K`** | `200 W/kg` cells, `2,000 W/kg` converters, `576 kJ/kg` battery, `0.80` round trip (`assumed`) | Cryogenic battery versus rim-coupled electrical regeneration, radiator sizing and lunar glow accounting |
| 7 | **Thermal bending, wrinkling and failed-tile disposal** | Outside current sizing | Coupled optical-thermal distortion of `11–20 km` tensioned frames and collision-safe disposal of failed tiles |

## Evidence practice for tile studies

Every study in this directory separates four evidence states beside its claims:

- `[flight]` — performance flown in space hardware, naming the mission and how its temperature, scale and duration
  differ from the Open Moon shell.
- `[lab]` — measured coupon or benchtop data from published literature, naming the source and test conditions and
  distinguishing literature summaries from primary-PDF audits.
- `[calc]` — first-principles calculations or sensitivity runs on committed `worldlab` code, naming the exact module
  and commit.
- `[target]` — unbuilt design assumptions retained until measured data replace them.
