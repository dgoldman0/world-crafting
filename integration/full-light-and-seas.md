# The third integration: November–December lab ports, full-light studies, basin seas, and paper version 2, 13 December 2026

Three states of the repository joined on 13 December 2026 on `maintenance/integration`, in
`../world-crafting-integration`: `main` at `a204737` (the 13 December sea-budget decision following five weeks of
decisions committed on `main` since `0f7c6d3`), `lab` at `d28f626` (the November–December ports, orbital shield array
core, terrain and radiative-convective studies, full-light cloud and surface comparisons, basin-coupled MITgcm sea
runs, and pre-integration prose and living-document cleanup at `064c0c3`), and `paper/conclusion-development` at
`b272157` (the version 2 realignment, six-paragraph changes section, updated claims and figures, and review records).

## The commits

| Commit | What it does |
|---|---|
| `1123a7e` | Merges `lab` (`d28f626`, itself merging `lab-seas` at `064c0c3`, which contains `lab-settled-climate` at `235a6dd`) onto `main` (`a204737`) |
| `df58014` | Merges `paper/conclusion-development` (`b272157`), resolving the shared-file joins in `notes/cm1.md` and `notes/defect_log.md` |
| `1670519` | Updates `PLAN.md`, `README.md`, and `integration/README.md`, and opens this record ahead of remote verification and review |
| The follow-up commit | Folds all eight independent review findings into `notes/defect_log.md`, `PLAN.md`, and this record, and logs the compute-machine check results |

## How the shared files were joined

Five files changed on both `lab` and `paper/conclusion-development` since `0f7c6d3`:

- `AGENTS.md`: identical on both branches (`main` already included the updated branch-workflow wording).
- `lab/tests/test_derive.py`: Git merged cleanly, preserving `paper`'s update reading `REGIME['scale_height']['moon_T_K']` beside `lab`'s A14/A15 clock and damping, level-set, and air-class tests.
- `notes/exoplasim.md`: Git merged cleanly, preserving `lab`'s expanded patch notes beside `paper`'s section on simplified Betts–Miller closures and convective cover (claims N05 and N07).
- `notes/cm1.md`: one conflict hunk followed the wind-inside-means paragraph; preserving `lab`'s patch, thread-fix, and study updates alongside `paper`'s three claim-backed passages (claims G30, G25, and N06) retained every entry from both branches.
- `notes/defect_log.md`: eleven conflict blocks and five silent auto-merge duplicates (`A10` and `B36`–`B39`) were joined by retaining `lab`'s newer statuses and entries (`A11`–`A16`, `B35`, `B40`–`B51`, `C23`–`C32`, plus the 11–12 December C32 updates) while folding `paper`'s 11 November check notes (`A10`, `B21`, `B36`–`B39`, and `C22`), `A10`'s paper-numbers note, and `B39`'s Frierson range into each entry with zero duplicate headings (`107` distinct headings).

In the round's commit, `PLAN.md` records the completed 13 December sea-comparison outcomes, brings the summary of
`paper/sections/changes.tex` up to `b272157`'s six-paragraph version, and logs the new open items from the 11–13
December studies; root `README.md` removes the pre-integration qualifier on A10 and adds `models/mitgcm/` to the
layout table.

## Checks

On `1670519` (identical in code, tests, patches, and `paper/` to `df58014` and the follow-up commit),
`lab/tools/check_there.sh` ran `make check` on the compute machine (`exit 0`, `721.15 s`): `models/check_patches.sh`
verified all `12` upstream pins (including `MITgcm-fef697a5-seas.tar.gz`), the MITgcm `checkpoint69s` sea-exchange
patches, ExoPlaSim `3.4.2` patches 01–27 plus the optional cloud and sea trials, all nine Terluna CM1 `r22.0`
variants plus `lab_omp` and its optional condensate, transport, mixing, and precision trials, and SWAN `41.51`, and
pytest gave `1,575 passed` and `9 skipped`. On the same merged tree, `git diff b272157..HEAD -- paper/` is empty,
`make paper` compiled cleanly with `build/main.pdf` SHA-256 `d17b3155…f826` (`533,305` bytes), and
`make -C paper check` verified all `15` TeX files, `107` cited keys, and `146` cited claims with zero errors (the
two offline web-source notices for ExoPlaSim issue `#69` and two uncited registered claims `S01` and `V14` match
`b272157`). The follow-up commit folding the eight review findings touched only `notes/defect_log.md`, `PLAN.md`,
and this record.

## The review

One fresh independent reviewer audited the merge topology, exact heads, every shared-file join against three-way
diffs, `PLAN.md`, `README.md`, `integration/README.md`, and this record against `lab/validation/open_moon_seas.json`,
`paper/sections/changes.tex`, and the writing rules. It confirmed the branch topology, byte-identical paper tree,
every sea-comparison figure, and zero writing-rule violations, and raised eight findings (five blocking, three
minor), each answered in the follow-up commit:

| Finding | Answer |
|---|---|
| `notes/defect_log.md` kept a stale `paper`-branch placeholder for `B35` below `B51` after auto-merge | Deleted the stale placeholder; `### B35.` already stands in section `(b)` |
| `notes/defect_log.md` `B37` folded `paper`'s 11 November note reading `"where the estimate above gives two to four times"` below `lab`'s revised `"2.5 to 5 times"` | Reworded the folded note to state that the check revised the original two-to-four-times estimate to the 2.5 to 5 times stated above |
| `integration/full-light-and-seas.md` omitted `B21` from the list of folded 11 November check notes | Added `B21` to the list (`A10`, `B21`, `B36`–`B39`, and `C22`) |
| `integration/full-light-and-seas.md` cited `18` updates to `notes/cm1.md` on `lab` against `19` non-merge commits | Replaced the count with `"patch, thread-fix, and study updates"` |
| `integration/full-light-and-seas.md` phrased `d28f626` like a three-parent merge | Clarified that `d28f626` merged `lab-seas` (`064c0c3`), which already contains `lab-settled-climate` (`235a6dd`) |
| `notes/defect_log.md` `B36` placed the 11 November check note at the end of the entry, leaving `"the run's years 45–49"` ambiguous | Moved the check note directly under `Evidence (P)` and named `A28R_301k_design_l15_snow_s938_turned_refit_precession` |
| `integration/full-light-and-seas.md` named only `A14`/`A15` tests for `lab/tests/test_derive.py` | Added `lab`'s level-set and air-class tests |
| `PLAN.md` wrote that the large near-side basin `"supplied"` 64.3% of deep uptake | Changed `"supplied"` to `"accounted for"` |
