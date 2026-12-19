# Fifth integration of the lab, climate maps and ensemble paper

19 December 2026 · [Integration history](README.md) · [Research plan](../PLAN.md)

## The Open Moon warming question

**The eventual surface temperature remains open.** The [control](../lab/design/open_moon_control_window.md)
ended in model year 149. Between years 143 and 149 the global surface cooled by 0.18 K while
water below 243 m warmed by 0.23 K. The Moon still gained an average of 1.43 W/m² over the
final five years. Over all 20 years, the seas stored 97.8% of the global energy gain.

The [open questions](../PLAN.md#open-items) include whether the surface reversal marks an approach
to equilibrium, how much warming came from methane alone and whether the Moon can cross a
threshold into a tropical climate. At fixed temperatures and cloud properties, adding water vapour
[reduced infrared loss](../lab/design/open_moon_vapour.md). How much that changes the surface
temperature as clouds and the ocean respond remains uncertain. The integration used the saved
climate records through year 149.

In the control, [full sunlight](../lab/design/array.md#energy-limits-for-the-array) meant
1,236.12 W/m² perpendicular to the filtered beam, with zero prescribed infrared from space
by day and night. A direct sunlight scale of 1.00 still permits energy from reflection, thermal
emission and any exhaust that reaches the world. Checks on the individual contributions and
their sum remain a requirement for the generalised array.

## Source revisions

The integration branch advanced from `bb1abdd504cf90405ac5af26298a3d868326288b` to the decision
on energy from the orbital array. Three ordinary merges followed in order.

| Line | Exact input revision | Result on the integration branch |
|---|---|---|
| Main | `c6ea5d68d849ddbab242c47d4e2c5686e9b69384` | Fast-forward |
| Lab | `34133d015f30e3f725d2856660515daa136dc8ee` | `08373077cbd947b6af10b1f002527a392b06aa11` |
| Climate distributions | `d058e1291ba05d4a9052c1ee0dd5d0a91058a066` | `c505cddae5f581c3e1a48395a0d28c7794a58bd9` |
| Ensemble paper | `4929e2d0a51ce5e6fbeaaa7c4b827378f98cd9cf` | `cdd701f9ae51110b983e69b3070904ffc6cf313e` |

The lab had already incorporated the main decision. Its changes include the waterworld escape
and oxygen studies, wave mixing, the [falling water diagnostic](../lab/design/falling_water.md)
and [local gas absorption](../models/exoplasim/README.md#local-methane-and-nitrous-oxide-absorption-in-the-warm-open-moon-trial).
The [climate distribution study](../lab/design/climate_distributions.md) added a report, numerical
record and figure to the lab. It compared geographic assignments for two Open Moon climates.
Combining physical data from different worlds remains a separate question.

The manuscript changes were confined to `paper/`. The three merges required no conflict resolution.
A comparison by Git object and file mode matched all 952 paths in the merged tree to the inputs.
The [overview](../README.md#current-studies-and-manuscript) and plan then changed at the tested
revision `f72206195bf307c972d4a7834680f7b2af700346`.

## Verification

The private archive on the research drive is
`agents/integration_five_20261219_hoahc7Fn`.

### Lab records

The saved start records, outcomes, annual checks and 60 reduced files matched their recorded
digests for all 20 years. The atmospheric and ocean restarts and methane inventory agreed
across all 19 year boundaries. Converting the archived ocean temperatures to kelvin reproduced
the lab record exactly. Recalculation from the annual fields confirmed that
[all five measures](../lab/design/open_moon_control_window.md#tests-of-a-settled-climate)
exceeded their limits in absolute value.

For the separate vapour test, averaging saved flux differences over 32 night profiles per sample
reproduced the mean reductions in infrared loss to space at fixed temperatures and cloud properties.
With 15% more water vapour, the reduction averaged 1.50 W/m² in the cooler sample and 2.78 W/m²
in the warmer sample. For the map study, all 14 input digests, the eight digests for the analysis
files and the figure digest matched.

### Software

On GEEKOM, `lab/tools/check_there.sh` ran `make check` in `branches/round-five-f722061`.
The pinned inputs and patch series passed. In 761.46 seconds pytest reported **1,590 passed,
9 skipped** and 28 Python warnings about forking a multithreaded process. Both the local
command and the detached runner returned zero. The temporary test directory was removed.
The archived checkout identity, log and exit file matched their remote copies by SHA-256.
The test log digest is `32574ea3eb15b79e940f2ef726eccffabbf1dd00d901fac6cc9cb425febb4861`.

### Manuscript

Both `make paper` and `make -C paper check` returned zero. The clean build reproduced the 39-page
PDF in the paper worktree and the SHA-256 digest recorded in the unchanged `paper-v3` tag,
`ee78d617daa44e5ac22efd219956f8b9a16b3fc56e6e86751b4bb1f15df587c7`.

* The offline check counted 15 TeX files, 108 of 187 bibliography keys cited and 156 of 165
  registered claims cited. It left the web source for claims H23 and N02 unchecked. Both cite
  [ExoPlaSim issue 69](https://github.com/alphaparrot/ExoPlaSim/issues/69).
  The nine uncited claims were G04, G23, G30, N06, N07, S01, V03, V14 and V15.
* The typesetter warned of duplicate destinations for tables 2–8. All eight table and six figure
  destinations in the PDF matched the pages in the cross-reference file.
* Visual inspection covered a thumbnail overview of all 39 pages, enlarged views of the six
  figures and full pages 1, 9, 10 and 37. The `calcksquick` and `Time/Const` cells in table 2
  exceeded their widths by 1.50294 pt and 3.55997 pt on pages 9 and 10 respectively. Both
  remained legible. The loose spacing in the ExoPlaSim reference on page 37 also left the
  archive digest legible.

## Independent review

One independent reviewer checked the merge parents and source trees, the plan and overview,
the heat budget and methane calibration, the scope of the map comparison, the tagged manuscript
and the archived checks. The review found one ambiguity in the verification of the vapour results.
The account above now specifies that the check averaged saved flux differences for each sample.
Only this record and the [integration history](README.md) changed after the tested revision.
