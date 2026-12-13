# Version 3 Stage 1 Light Review (Body Sections)

- **Date:** 2026-12-13
- **Snapshot reviewed:** `de4345f` on `paper/conclusion-development`
- **Reviewer:** Fresh independent subagent (`Stage 1 Paper Reviewer`, conversation `fcac8d34-bb46-4540-bad0-9a5cef4522d4`), read-only pass
- **Scope:** `paper/main.tex`, `paper/sections/{worlds,assumptions,repairs,verification,results,reach,next,changes,appendix,availability}.tex`, `notes/defect_log.md`, `paper/claims.json`, checked against `lab/design/`, `models/*/README.md`, and `lab/validation/`.

## Verified Clean Passes
- Zero occurrences of excluded words (`not`, contractions, `rather than`, `instead of`) across all 11 files.
- Exact 14-defect inventory alignment (`8` ExoPlaSim, `5` CM1, `1` SWAN `D` rows in `Table tab:inventory`, `1` `S` row for NSSL scalar transport, `1` `?` row for PlaSim cold lowest level) across prose, tables, and `notes/defect_log.md`.
- Terluna restricted to impetus/provenance; version-to-version history confined to `changes.tex`; deep-ocean transient uptake (`+36.44 W/m²` below `243 m` into `4.50 °C` water) and ocean equilibrium stated explicitly as open.

## Blocking Findings and Dispositions (15 of 15 Folded)

| # | Location | Finding | Disposition |
|---|---|---|---|
| 1 | `repairs.tex:43` | Patched defect count read "Nine" against 8 patched (`7` standard + `1` study + `3` avoided/reader + `1` open + `2` diagnostics = `14`). | **Folded:** Revised to `"Eight of the fourteen confirmed released-code defects are patched directly (seven in the standard lab patch series and one in an optional study patch)."` |
| 2 | `results.tex:195–196` | Double-negative inversion (`"zero cloud ... in 0 of 118 outputs"`). | **Folded:** Revised to `"produced cloud at the saturation level or anywhere below 12 km in 0 of 118 outputs on either grid"`. |
| 3 | `results.tex:118–124` | Omitted the 8th RCE box (`earth_air_morrison`) and wrote `"0.06 W/m² inside the predeclared cooling criterion"` instead of stating the verdict is undecided (`0.06 W/m²` short of `-2 W/m²`). | **Folded:** Added `"and an Earth-air control"` and stated `"leaving the predeclared verdict undecided because Morrison's upper bound of -1.94 W/m² stopped 0.06 W/m² short of the -2 W/m² cooling threshold"`. |
| 4 | `changes.tex:59–61` | Attributed South Pole–Aitken `0.82 °C` warming over fresh control to `"Currents"` instead of seawater salinity. | **Folded:** Separated ocean currents from seawater salinity (`"while seawater salinity left circulating South Pole–Aitken 0.82 °C warmer than an all-fresh circulating control"`). |
| 5 | `changes.tex:26, 51` | Described `13–25×` total cold-layer ice water path as snow mass alone (snow-only ratios are `20×` and `99×`). | **Folded:** Corrected to `"13–25× cold-layer ice path (mostly snow)"` / `"13–25 times the cold-layer ice water path (almost wholly snow)"`. |
| 6 | `changes.tex:55–56` | Equated `+16.6 W/m²` column residual with settling vaporisation heating (`8.8–11.7` → `7.08e-7 W/m²`). | **Folded:** Separated settling vaporisation heating (`8.8–11.7` → `7.08e-7 W/m²` over days 410–470) from the column heat residual (`+16.6` → `+0.75 W/m²` by days 770–830). |
| 7 | `verification.tex:34–38`, `appendix.tex:111` | Conflated the 18 ten-day boxes (`<= 3.41e-6 W/m²` cutoff heating) with days 410–470 of the 430-day joint-mixing run (`7.08e-7 W/m²`). | **Folded:** Separated both suites explicitly in `verification.tex`, `appendix.tex`, and `claims.json` (`H51`). |
| 8 | `repairs.tex:96–97`, `claims.json#R19` | Stale v2 fixed Earth viscosity claim contradicting lab ExoPlaSim patch 13 (Sutherland column kinematic viscosity). | **Folded:** Updated `repairs.tex`, `appendix.tex`, and `claims.json` (`R19`) to state Sutherland dynamic viscosity divided by column density. |
| 9 | `repairs.tex:34–35, 154–157`, `results.tex:33, 36`, `reach.tex:16–17` | Misstated `nsnowsub` as active in the 27-patch lab series (lab series uses `gamma` for snow sublimation while McSnow supplied `2.95 mm` melted-snow drop diameters). | **Folded:** Clarified across `repairs.tex`, `Table tab:states`, and `reach.tex`. |
| 10 | `verification.tex:53–54` | Presented unexecuted `ridge-similarity` suite as completed verification (Gate G5). | **Folded:** Stated that only a two-segment sizing pair at `Nh/U = 2` (10 of 50 crossing times) ran while the full similarity runs remain unexecuted. |
| 11 | `assumptions.tex:151, 233`, `results.tex:134`, `notes/defect_log.md`, `claims.json#H51` | Named `sediment1d` instead of `ziegfall1d` (called from `sediment1d`) for line 8615 of `module_mp_nssl_2mom.F`. | **Folded:** Harmonised all five locations to `ziegfall1d` (called from `sediment1d`). |
| 12 | `verification.tex:68`, `appendix.tex:121`, `claims.json#V18` | SOCRATES OLR range read `0.15–0.73 W/m²`, omitting the `+0.09 W/m²` 12-band column. | **Folded:** Revised to `"within 0.73 W/m² (-0.45 to +0.73 W/m² across default 9-band and 12-band files)"`. |
| 13 | `verification.tex:114–116`, `next.tex:35–36`, `appendix.tex:111`, `claims.json#H51` | Attributed all `+0.343` to `+1.068 W/m²` excess to single-precision rounding (rounding accounts arithmetically for `+0.235` to `+0.991 W/m²`). | **Folded:** Distinguished total excess (`+0.343` to `+1.068 W/m²`) from single-precision rounding share (`+0.235` to `+0.991 W/m²`). |
| 14 | `appendix.tex:37` | Wrote `"180–840 lunar days"` for fixed-Sun 86,400 s RCEMIP model days. | **Folded:** Revised to `"50–70 model days (Earth twin) and 180–840 model days (lunar gravity; 86,400 s each)"`. |
| 15 | `appendix.tex:107, 122`, `reach.tex:89, 114` | LaTeX tilde rendering (`~9~d`, `~5~W`), `Bett--Miller` typo, and undefined bare `defect~A15`. | **Folded:** Replaced with `roughly 9~d`, `about 5~W\,m$^{-2}$`, `Betts--Miller`, and `PlaSim's 24-hour damping conversion`. |

## Editorial / Polish Findings and Dispositions (All Folded)
- Replaced dead-metaphor verbs across `worlds.tex`, `assumptions.tex`, `results.tex`, `reach.tex`, `next.tex`, and `changes.tex`.
- Added explicit upstream credit sentence at the opening of `assumptions.tex`.
- Harmonised stock vs WRF-ELEC NSSL gravity scope (`assumptions.tex`, `reach.tex`), `"twelve checksum-pinned upstream archives and source files"`, curved-air `0.0 W/m²` table vs `3.57e-10 W/m²` upper-air case, `"warm-layer condensate (>= 235.15 K)"`, `solarini` 5,772 K mechanics, `Rayleigh damping rate`, 2 km `13.33–26.67 s` adaptive step, `Table tab:config` box durations, Titan `on four processes`, saline `"at or below 0 °C"`, `"Two prior tagged versions"`, UK spelling (`vaporisation`/`vaporised`/`realisation`/`zeroes`), math-mode `$+$` signs, `Table tab:repairs` switch defaults, and cleaned internal workflow phrasing in `availability.tex`.
- Split the long defect-inventory sentence in `reach.tex` and the long closing sentence in `changes.tex`.
