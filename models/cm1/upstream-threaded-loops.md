# Three of CM1's threaded loops share variables that each iteration sets for itself

A draft report to CM1's developer, George Bryan (NSF NCAR), for the author to review; nothing sends it. Before any
report goes, the CM1 forum's threads on OpenMP and on RRTMG and the notes of any release after cm1r22.0 are read, and
the author decides whether to send it. The world-crafting lab found the defect on 2026-11-30 in cm1r22.0, the archive
whose sha256 begins `05f990bb`, while tracing why its runs on several threads parted from one another; the lab's
patch 13 fixes it (`models/cm1/README.md`, "Each thread's own copies in three threaded loops"; defect log A6).

## Summary

In `RRTMG_LWRAD` the loop over rows runs under `!$omp parallel do default(shared)`, and its `private` list leaves out
three module variables that the loop sets for each column: `minpres`, `ptop` and `deltapnew`, the spacing in pressure
of the layers that the driver adds between the model's top and the top of the atmosphere. With gfortran the compiled
loop stores `deltapnew` in the shared variable and reads it back while it builds the column's layers, so a thread
subtracts another column's spacing whenever a second thread stores its own in between. The column's longwave heating
and fluxes then differ from those of a run on one thread, by the last bits where the model's top stands at nearly one
pressure in every column and by tens of percent where the tops differ. A run on several threads therefore parts from
a run on one thread and from its own repeats, at a time that follows the threads' timing.

The same loop and its shortwave counterpart share further variables that an iteration sets for itself, and two of
the three loops of `calcksquick` share `tem4`. In the cases the lab ran these changed nothing: the radiation's feed
options that CM1 leaves off or diagnostics that it leaves unread, and `tem4` is exposed for a few instructions,
which no run of the lab was seen to meet.

## Where, in cm1r22.0

- `module_ra_rrtmg_lw.F`, line 11482: `real :: minpres,ptop,deltapnew`, in the module's specification part.
- Lines 11930 to 11940: the directive of the loop over rows (`j_loop`, line 11941), whose `private` list names none
  of the three.
- Lines 12326 to 12330: `minpres = deltap`, `ptop = plev(ncol,kte+1)`, `deltapnew = (ptop - minpres)/(...)` and, in
  the loop over the added layers, `plev(ncol,L+1) = plev(ncol,L) - deltapnew`, under the comment "Bug fix from Julian
  Schima, Penn State, Sept 2025".
- The same loop: `dzsum` and `hgt` (lines 12274 to 12278, 12332 and 12333), which the exponential cloud overlaps
  read where `radiation_driver.F` sets overlap 2; `plwp` (line 12445), in the cloud optics of `inflglw = 0`, where
  line 12146 sets 2; and `uflxcln` and `dflxcln`, which `rrtmg_lw` fills (call at line 12780) for the clean-sky
  diagnostics.
- `module_ra_rrtmg_sw.F`, directive at lines 10379 to 10390: `dzsum` and `hgt` (lines 10737 to 10764), `qndrop1d`
  (line 10426, which the longwave list names), and `swuflxcln`, `swdflxcln` and `swdkdirc`, which `rrtmg_sw` fills
  (call at line 11229); line 11276 reads `swdkdirc` into the clear-sky direct flux at the ground, `swddirc`.
- `misclibs.F`, `calcksquick`: the directive at line 2592 names `tem4`, and those at lines 2623 and 2643 leave it
  out while their loops set it (lines 2634 and 2650) before `ks(k) = max( ks(k) , tem1 , tem2 , tem3 , tem4 )`.

## Evidence

- **A row of columns.** A driver calls `rrtmg_lwinit`, `rrtmg_swinit`, `RRTMG_LWRAD` and `RRTMG_SWRAD` as
  `radiation_driver.F` calls them, on 96 columns in one row whose pressures are scaled from 1 to 0.6, so that the
  model's top stands at a different pressure in each (`python/climate/tests/test_cm1_threads.py`, with the lab's
  arguments for gravity and air removed). On the released sources under gfortran 13.3.0, the run on one thread repeats
  to the bit; of 20 runs on 8 threads under CM1's own OpenMP flags 15 returned other longwave heating rates and fluxes
  and 5 stopped on a segmentation fault, and of 20 under `-O3 -march=native` 16 differed and 4 stopped. The shortwave
  rates kept their bits in every run.
- **A box of the whole model.** A lunar box of 32 × 32 columns on 111 levels with RRTMG every 1,800 s, run for six
  model hours on 16 threads under gfortran 15.2.0, parted from the run on 4 threads in 12 of 12 runs, between 3,778 s
  and 20,080 s, in 10 of them first in the artificial source of cloud ice among the statistics (`asqi`), and
  within a few steps in the winds and the pressure. With the three module variables in the `private` list, 6 of 6
  such runs wrote the bytes of the run on 4 threads.
- **The compiled loop.** In the unchanged build the loop's object code stores `deltapnew` and loads it three times
  from the shared variable; with the list lengthened it keeps the value in a register.
- **A thread sanitizer.** gfortran's `-fsanitize=thread` reports both accesses of each variable named above inside
  the one threaded loop.

## Suggested fix and check

Add the names to the three `private` lists: `minpres,ptop,deltapnew,dzsum,hgt,plwp,uflxcln,dflxcln` to the longwave
driver's, `dzsum,hgt,qndrop1d,swuflxcln,swdflxcln,swdkdirc` to the shortwave driver's, and `tem4` to the two of
`calcksquick`. Each is set in the iteration before it is read and is read nowhere after the loop. A row of unlike
columns then returns the bits of one thread on any number of threads.

A reading of the other threaded loops for variables set outside their lists names four more places, which no run of
the lab reaches and which are therefore read from the source alone: `tem` in the loop over rows of `turbsmag` under
`tconfig = 2` (`turb.F`, line 3668) and in the surface loop of `sfcmodel = 7` (line 1181), `tmp1d` in the YSU loop
(line 2010), and `r1` and `r2` in the loop of `misclibs.F` at line 1483, which runs with terrain or with the
potential vorticity in the output.
