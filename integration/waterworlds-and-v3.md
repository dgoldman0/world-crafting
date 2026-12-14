# Fourth integration of the lab and ensemble paper

14 December 2026 · [Integration history](README.md) · [Research plan](../PLAN.md)

## Inputs and scope

The integration branch advanced from `03e15f6b9fa1f9a9d251f54daaa87df77fe8a296`
to the main decision on the [waterworld comparison](../lab/design/waterworlds.md#the-completed-comparison).
Two ordinary merges then joined the lab and manuscript revisions.

| Line | Exact input revision | Result |
|---|---|---|
| Main | `9d4b2300bc9466bc2620e3cb8effa42921c14d63` | Qualified reproduction and conditional scope of a separate waterworld paper |
| Lab | `425516445430c8fe6cc9b2845d361005acfc6e87` | `5e95ddee479dc9455813b3f2be7b68f6b520838c` |
| Ensemble paper | `0f524d5a22cd6bfdd37408a92833c1fd2558dcdb` | `6f6a1e3a32428bde1707fbb9cb54093e20907949` |

The two lines changed disjoint sets of files since their common ancestor. The lab supplied the ocean and
atmospheric comparisons, the steam calculations and automatic cleanup after successful remote checks.
The [defect inventory](../notes/defect_log.md) came from the paper branch alongside the version 3
manuscript, figures, claims and reviews. The manuscript tree matches the reviewed input revision.
This round leaves the release tags and the remaining [release review](../paper/review/v3_closing_review.md)
unchanged.

## Verification and review

The tested revision was `ad5d5371d8f7d4b3db4fa2bdfe6e0e28462f9164`.
A comparison against the lab revision found identical files under `lab/`, `python/` and
`models/`, as well as the notes on waterworlds and Cloud Model 1. The manuscript and defect
inventory matched the paper revision. The two branches required no conflict resolution.
The build logs, table destinations and selected page images are archived under
`agents/integration_four_20261214_E127qaHp` on the research drive.

### Manuscript

Both `make paper` and `make -C paper check` returned zero. The 45-page manuscript matched the
paper worktree’s build byte for byte, with SHA-256
`8c79dd724e6cac6c8c151f96fb86690b217a30f639ff3afd7a7a7df3617074b5`.
The source checks counted 15 TeX files, 109 of 187 bibliography keys cited and 156 of 165
registered claims cited. The warnings matched the earlier build.

* The offline check leaves the web source for claims H23 and N02 unchecked. Both cite
  [ExoPlaSim issue 69](https://github.com/alphaparrot/ExoPlaSim/issues/69).
  The nine uncited claims are G04, G23, G30, N06, N07, S01, V03, V14 and V15.
* The typesetter reported a 3.55997 pt overrun in the time and constants cell on page 12.
  The text remained legible in the rendered page. Duplicate destination warnings concerned
  tables 2, 4, 6, 7 and 8. All eight table destinations in the PDF agreed with the pages in
  the typesetter’s cross-reference file.
* The visual inspection covered pages 1, 11, 12, 21, 24, 30 and 33. The full visual review
  of the exact release build remains due before publication.

### Lab checks

On GEEKOM, `lab/tools/check_there.sh` ran `make check` in `branches/round-four-ad5d537`.
The pins and patch checks passed. In 727.26 s, pytest reported **1,576 passed, 9 skipped**
and 28 Python deprecation warnings about forking a multithreaded process. The local wait
ended early, while the detached runner continued through the tests and removed
`tmp/check-round-four-ad5d537`. Its saved exit status was zero. The checkout identity,
test log and exit file matched their remote copies by SHA-256. The test log digest is
`14da624bdcda6c91e4e50729523378ce16448e372ff7946e79b2a2ff18207705`.

### Independent review

One independent reviewer checked the merge parents, source trees, comparison criteria, conditional
scope of a separate waterworld paper, test results and manuscript evidence. Two historical passages
needed clarification. The [overview](../README.md#changes-since-the-first-version-of-the-paper)
now distinguishes the six defects in version 2 from the fourteen in the version 3 draft and dates
the 301 K case relative to the later 300.3 K target. The [plan](../PLAN.md) identifies the version 2
schedule as historical and records the local tag and the reading due on version 3.

A separate clarification in the plan distinguishes the previous lunar day’s estimates of ice
growth and transport from the lifetime of individual crystals. Changes after the tested revision
affect only the overview, plan and this record. The model, test and manuscript files are unchanged.
