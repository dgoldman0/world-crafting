# Version 3 — Closing Full Whole-Paper Editorial Review

- **Snapshot reviewed:** `02e592e` (`paper/conclusion-development` in `/home/kir/Documents/Projects/world-crafting-paper`)
- **Reviewer:** Fresh independent reviewer agent (`Closing Full-Paper Reviewer`, read-only)
- **Scope:** Full end-to-end editorial, cross-section consistency (Pass 10), factual/source verification, and writing-gate (G1–G5) inspection of all 15 TeX files (`main.tex` + 14 section files), `paper/data/{repairs,coupled_seas}.json`, `paper/claims.json`, figures, and lab validation records.

## Author's Verbatim Direction (Checked First)
> "Remember, the paper itself informs on the CURRENT understanding. History is tracked in repos and paper versions. The paper is thelab's paper. Continue to limit mention of Terluna, etc. except as impetus as we do. Only place where we discuss how the paper changes is in that one section near the end which is dedicated to that."

## Whole-Paper Checks Passed Before Final Fixes
- Standalone lab framing, Terluna restraint, current-understanding history boundary (`changes.tex` only), and author-approved Conclusion ending (`conclusions.tex:130-136`).
- Approved Version 3 decisions: `Version 3` banner on title page, local `paper-v2` tag at `b272157`, 13 December lab state with ocean equilibrium and initial-profile sensitivity explicitly open, `14` confirmed defects tally (`8` ExoPlaSim, `5` CM1, `1` SWAN) plus stock NSSL (`C32`) separate under study and PlaSim `A4` separate as unestablished cause, `27` ExoPlaSim + `15` CM1 lab patches, `1,575` tests (`9` skipped), refreshed `fig_repairs.pdf` and new `fig_coupled_seas.pdf`.
- Mechanical gates: zero banned words (`not`, `rather than`, `instead of`, contractions), zero Unicode dashes or `~` approximation signs, zero broken references, consistent UK house spelling.

## Findings and Dispositions

### Blocking Findings (9 — all 9 folded)

1. **`results.tex:181-183` & `claims.json#G34` — All-fresh ocean trough stated as `7.54 °C in year 5` contradicting `coupled_seas.json` and `fig_coupled_seas.pdf` (`7.48 °C` in year 6).**
   - **Disposition:** Fixed in both `results.tex` and `claims.json#G34` (`rebounded from its year-6 minimum of 7.48 °C to 8.69 °C in year 20`).
2. **`introduction.tex:138-144`, `results.tex:75-77`, `next.tex:13-14`, `changes.tex:25,62-66` — Missing `per unit wet area` denominator and unexplained coupling-year vs model-year numbering.**
   - **Disposition:** Fixed across all five sites (appended `per unit wet area`, added `$+$` to `11.09` in `next.tex`, and stated explicitly `year 2 after coupling (model year 62, started from year 60 of the mixed-phase slab)` and `year 20 after coupling`).
3. **`next.tex:57`, `appendix.tex:121`, `verification.tex:68-78`, `claims.json#V18` — Orphaned back-reference to an unstated `2.0 W m^-2` SOCRATES self-continuum gap.**
   - **Disposition:** Fixed. Added the exact `2.0 W m^-2` lunar-surface downward-longwave gap (between SOCRATES's 350-band MT_CKD 3.0 file and line-by-line with MT_CKD 4.1.1 and zero CIA) to `verification.tex` and `claims.json#V18`.
4. **`next.tex:27` — Orphaned back-reference to unexplained `"cover retreat"`.**
   - **Disposition:** Fixed (`will test whether correcting cold-cloud onset aligns PlaSim's upper-level cloud cover and radiative response with CM1's radiative--convective columns`).
5. **`repairs.tex:200-201` — Technically imprecise `"reaches freezing"` on the `0 °C` saline coupler halt.**
   - **Disposition:** Fixed (`whenever any saline cell cools to or below 0 °C`).
6. **`results.tex:57-59` — Prose-vs-figure discrepancy on ten-level cloud-setting sensitivities (`+2.2, -5.9, -3.5 K` settled vs `+1.71, -4.98, -3.21 K` window means in `fig_repairs.pdf`).**
   - **Disposition:** Fixed. Explicitly gave both settled values and window means matching `fig_repairs.pdf`.
7. **`abstract.tex:26-27` & `introduction.tex:134-135` — Missing uncertainty bounds in Introduction and `"threshold undecided"` wording.**
   - **Disposition:** Fixed. Added `± 1.0` and `± 3.0 W m^-2` in `introduction.tex` and updated both sections to `"cooling verdict undecided by 0.06 W m^-2"`.
8. **Gate G4 tense/dead-metaphor/personification fixes (`results.tex:140,201`, `assumptions.tex:7-8,73`, `changes.tex:43-46,82`, `availability.tex:4`, `results.tex:134`, `next.tex:24`).**
   - **Disposition:** Fixed all ten sites (`zeroed`, `running all five ... identifies`, `as lab audits located ... caught ... and identified`, `are consolidated`, `are archived in`, `requiring`, and replacing `wait/waited/waits` on clouds and PlaSim).
9. **`availability.tex:14-17` & `repairs.tex:11-12` — Self-contradictory phrasing implying all twelve pinned upstream archives receive patches.**
   - **Disposition:** Fixed (`All ensemble builds and offline benchmarks draw from twelve checksum-pinned upstream archives and source files` and `The integrated patch series and verification checks in the code repository cover every current component and offline radiation benchmark across twelve checksum-pinned upstream archives and source files`).

### Non-Blocking / Minor Polish (all 4 clusters folded)
- Replaced remaining mild dead-metaphor and generic verbs across `worlds.tex`, `assumptions.tex`, `repairs.tex`, `verification.tex`, `results.tex`, `next.tex`, and `changes.tex`.
- Tightened six chronological phrases outside `changes.tex` (`slab-derived cold-cloud factors`, `PlaSim's split clock`, `at the 9.4-year period`, explicit description of `six slab-derived upper-level ice-factor multipliers`, `eliminating the multithread divergence of released CM1`, `Alongside PyRADS`, `shield dimming masked`).
- Registered `V19` in `paper/claims.json` anchored to `repo:lab/studies/ridge-similarity.toml` and `repo:lab/validation/terrain_ridge_sizing.json`, attached `\claim{V19}` in `verification.tex` and `\claim{G18}` / `\claim{G27}` in `results.tex` (`tab:states`).
- Replaced unintroduced `TERLUNA_G` macro in `reach.tex:56` with plain `compile-time gravity`.

## Verification After Final Fixes
Verified with `make -C paper check`, `paper/tools/lint.py` (reported as screening only), `make -C paper pdf` (checking `paper/build/main.log` for overfull boxes or warnings), and visual spot-check of rendered PNG pages (`Title/Abstract`, `fig_repairs`, `fig_coupled_seas`, and `Conclusion`) via `pdftoppm`. Full page-by-page G7 visual review remains for final release sign-off ahead of tagging `paper-v3` and Zenodo upload.
