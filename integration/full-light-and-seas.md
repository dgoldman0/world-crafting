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
| `1123a7e` | Merges `lab` (`d28f626`, itself merging `lab-settled-climate` at `235a6dd` and `lab-seas` at `064c0c3`) onto `main` (`a204737`) |
| `df58014` | Merges `paper/conclusion-development` (`b272157`), resolving the shared-file joins in `notes/cm1.md` and `notes/defect_log.md` |
| The round's commit | Updates `PLAN.md`, `README.md`, and `integration/README.md`, and adds this record |

## How the shared files were joined

Five files changed on both `lab` and `paper/conclusion-development` since `0f7c6d3`:

- `AGENTS.md`: identical on both branches (`main` already included the updated branch-workflow wording).
- `lab/tests/test_derive.py`: Git merged cleanly, preserving `paper`'s update reading `REGIME['scale_height']['moon_T_K']` beside `lab`'s A14/A15 clock and damping tests.
- `notes/exoplasim.md`: Git merged cleanly, preserving `lab`'s expanded patch notes beside `paper`'s section on simplified Betts–Miller closures and convective cover (claims N05 and N07).
- `notes/cm1.md`: one conflict hunk followed the wind-inside-means paragraph; preserving `lab`'s 18 patch and thread-fix updates alongside `paper`'s three claim-backed passages (claims G30, G25, and N06) retained every entry from both branches.
- `notes/defect_log.md`: eleven conflict blocks and five silent auto-merge duplicates (`A10` and `B36`–`B39`) were joined by retaining `lab`'s newer statuses and entries (`A11`–`A16`, `B35`, `B40`–`B51`, `C23`–`C32`, plus the 11–12 December C32 updates) while folding `paper`'s 11 November check notes (`A10`, `B36`–`B39`, and `C22`), `A10`'s paper-numbers note, and `B39`'s Frierson range into each entry with zero duplicate headings (`107` distinct headings).

In the round's commit, `PLAN.md` records the completed 13 December sea-comparison outcomes, brings the summary of
`paper/sections/changes.tex` up to `b272157`'s six-paragraph version, and logs the new open items from the 11–13
December studies; root `README.md` removes the pre-integration qualifier on A10 and adds `models/mitgcm/` to the
layout table.

## Checks

On the merged tree (`df58014`), `git diff b272157..df58014 -- paper/` is empty, `make paper` compiled cleanly with
`build/main.pdf` SHA-256 `d17b3155…f826` (`533,305` bytes), and `make -C paper check` verified all `15` TeX files,
`107` cited keys, and `146` cited claims with zero errors (the two offline web-source notices for ExoPlaSim issue
`#69` and two uncited registered claims `S01` and `V14` match `b272157`). Remote `make check` results on the compute
machine and the independent integration review are recorded below once completed.

## The review

Pending the fresh independent reviewer's reading of this round.
