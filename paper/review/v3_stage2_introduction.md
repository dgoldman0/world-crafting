# Version 3 — Stage 2 Light Editorial Review (`introduction.tex`)

- **Snapshot reviewed:** `0f1295d` (`paper/conclusion-development` in `/home/kir/Documents/Projects/world-crafting-paper`)
- **Reviewer:** Fresh independent reviewer agent (`Stage 2 Introduction Reviewer`, read-only)
- **Scope:** Editorial, prose-gate (G1–G5), and synthesis verification of `paper/sections/introduction.tex` against the author's verbatim direction, approved Version 3 decisions, and the settled Stage 1 body.

## Author's Verbatim Direction (Checked First)
> "Remember, the paper itself informs on the CURRENT understanding. History is tracked in repos and paper versions. The paper is thelab's paper. Continue to limit mention of Terluna, etc. except as impetus as we do. Only place where we discuss how the paper changes is in that one section near the end which is dedicated to that."

## Findings and Dispositions

### Blocking Findings (12 — all 12 folded)

1. **`L126–130` — Inverted MITgcm baseline (`50 m slab` vs `isolated columns`) and salinity attribution.**
   - **Disposition:** Fixed. Stated explicitly that `4.31 -> 2.88 K` water diurnal range, `16.83 -> 18.53 K` land range, and `1.734 -> 1.430 mm day^-1` rainfall compare circulating basins against paired isolated columns in year 62, and that seawater salinity leaves South Pole–Aitken `0.82 °C` warmer than in an all-fresh circulating control.
2. **`L136–140` — Mars/Titan observational-check contradiction, standing tables vs planned reduced correlated-$k$ scheme, and causal mismatch.**
   - **Disposition:** Fixed. Removed Mars from observational checks, scoped Titan to its optional Huygens dry-dynamics damping check, distinguished the standing correlated-$k$ gas tables from the planned reduced correlated-$k$ GCM radiation scheme, and replaced `"Because Earth supplies..."` with `"With Earth supplying..."`.
3. **`L133–136` — 2 km fine-grid result misattributed to self-ascent boxes and overgeneralised high-side self-ascent rain.**
   - **Disposition:** Fixed. Attached the `0 of 118` low-cloud result on the 2 km repeat explicitly to the imposed-ascent raining sea box and scoped self-ascent rain excess to land and sea.
4. **`L98–101` — Three of eight patched defects named the repair instead of the defect.**
   - **Disposition:** Fixed. Named the actual defects (`sidereal solar clock that skips back each model day`, `per-model-day convective cover`, `24-hour damping conversion on sidereal time`, `post-restart nudging window resets`) and noted seven in the standard patch series plus thin sea-ice heating in an optional study patch.
5. **`L103–106` — Stock NSSL blurred against the 14-defect boundary and omitted `8.8–11.7 W m^-2` settling heating.**
   - **Disposition:** Fixed. Labelled stock NSSL explicitly as a `"scalar-transport fault under study"`, separated `8.8–11.7 W m^-2` spurious heating from the `+16.6 W m^-2` column heat residual, and noted PlaSim's lone cold-lowest-level fault of unestablished cause (`\claim{H27}`).
6. **`L63` — Semantic slip (`"all four ratios err together"`).**
   - **Disposition:** Fixed (`"the Earth values tied to all four ratios err together"`).
7. **`L70, L94` — All five models called `"adapted"` despite unmodified SWASH.**
   - **Disposition:** Fixed (`"Five community models---four adapted and one run unmodified---"`, `"Across these five codes"`, and `"unmodified SWASH 12.01"`).
8. **`L83` — Misplaced `\autocite{edman2015self}` on whole-column nudging.**
   - **Disposition:** Fixed. Removed from `L83`; retained accurately on the self-consistency test in the closing paragraph.
9. **`L88–90` — Stale v1 spectroscopy citation (`mlawer2012development`) and omitted CIA/standing tables.**
   - **Disposition:** Fixed. Updated to HITRAN 2020 (`gordon2022hitran2020`), MT_CKD 4.3 (`mlawer2023inclusion`), collision-induced absorption (`karman2019update`), and standing correlated-$k$ gas tables.
10. **`L97` — Misattached `\claim{H52}` on the 14-defect sentence.**
    - **Disposition:** Fixed. Replaced `\claim{H52}` with `\claim{H07}\claim{H23}\claim{H24}\claim{H25}\claim{H48}` alongside `H34, H42, H49, H50`.
11. **`L122–126` — Cold-cloud RCE blurred `"Earth twin"` into `"Earth's"` and merged Morrison/stock NSSL.**
    - **Disposition:** Fixed. Named both Morrison and stock NSSL against the gravity-scaled Earth twin's ice water path, retained Morrison's `0.06 W m^-2` undecided cooling threshold, and replaced generic `"show"` with `"trace"`.
12. **`L121–122` — Ambiguous baseline for biological-crust warming (`1.21` and `1.54 K`).**
    - **Disposition:** Fixed (`"switching arid biological crust from pale to dark warms the original-cloud slab by 1.21 and 1.54 K across two restarts"`).

### Non-Blocking / Polish Suggestions (all folded)
- Replaced `"grew out of"` with `"derives from"`, harmonised `"Solar System"` capitalisation, broke fivefold `"retain"` repetition and kept the Open Moon's `1.2 atm` explicitly as a design (`"its design is built to maintain"`).
- Harmonised `"the standalone lab"` and `"the lab ensemble"`, added `"about"` to `23 times`, replaced dead metaphor `"reaches about 7"` with `"yield a horizon air mass of 7.1"`, used `MITgcm~checkpoint69s` and `JMD95Z seawater equation of state`, noted optional study status for mixed-phase optics and mapped land reflectance, replaced generic `"reflect"` and `"demonstrates"` (`"were sized to"`, `"quantify"`), used `"defects"` over `"bugs"`, added `"fixed-row longwave tables"`, varied repeated `"leaving..."` participial tails, and split the CM1–GCM coupling and next-steps synthesis into a crisp closing eighth paragraph.

## Verification After Folding
Verified with `make -C paper check`, `paper/tools/lint.py` (screening only), and `make -C paper pdf` before committing Stage 2.
