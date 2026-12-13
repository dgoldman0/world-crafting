"""The finer-grid test of the Open Moon's damping, run unattended on the compute machine
(lab/design/gcm_finer_grid.md; lab/validation/finer_grid_rules.json, `the_chain`).

    <env>/bin/python lab/tools/finer_grid_chain.py <work folder> [--smoke]

The work folder is <research>/agents/finer_grid: the T21 runs' inputs are read from its sibling folders and the lab's
store and environment from lab/local.toml. The chain runs the Open Moon at T42 on fifteen levels under the physics'
step, at the shield's full light with the fitted table and the nonlocal boundary layer, in four stages:

1. the timing test: one model day from a cold start on 4, 8 and 16 processes, under PlaSim's conversion of the
   damping times; it gives the seconds a model day and the projection of the whole;
2. the spin-up: SPIN_YEARS model years from a cold start under PlaSim's conversion, on 16 processes, or on 8 where
   16 find no room within 90 minutes; the chain ends where its last year stands below 290 K at the surface;
3. the three forms, side by side from the spin-up's last restart to year 7, on 8 processes each where the load
   leaves room for 24 and on 4 each otherwise: PlaSim's
   conversion (each time of the diffusion acting over 27.32 times its statement), patch 23's conversion with each
   T42 time stated at ten times PlaSim's value, and patch 23's conversion at the stated T42 times;
4. the three forms on to year 10, left out where the projection after stage 1 puts the whole beyond 20 wall hours.

Every run takes the input files of the T21 run `pbl_dyn`, each held to its recorded hash, with three changes the
grid asks for: the step and its counts in plasim_namelist (14.4 minutes, 2,980 steps a model day, a record every 298);
the two surface files, the T21 runs' own carried onto the finer Gaussian grid area for area, with PlaSim's binary mask
keeping the T21 mask's water share; and no restart in the spin-up. The sunlight scale stays at 1.00.

Gates, each decided beforehand. A stage fails where a segment aborts, ends with another exit status than 0, or
holds a 71.5-hour mean wind above 90% of the advective limit of its step. A failed stage is started once more from
its own start at a step of 12 minutes (3,576 steps a model day), its folders renamed aside and kept, and the later
stages keep that step; a second failure of the chain ends it. Before each stage the driver waits while the
one-minute load with the stage's processes would pass 28, and before each segment it stops where less than 100 GB
of disk would stay free. A file named STOP in the work folder ends the chain at the next segment's boundary.

The work folder holds status.json, which says at any moment what is under way and what each finished segment gave,
chain.log, and the run folders under runs/. Nothing is deleted.

Exit codes: 0 every stage finished, the forms at year 10; 1 the forms finished at year 7 and stage 4 was left, the
projection standing beyond 20 hours; 2 a STOP file; 3 the disk would fall under 100 GB free; 4 a second failure of a
stage (abort or winds); 5 a build or the preparation failed; 6 an error of this driver or a signal to it; 8 the load
left no room within the longest wait; 9 the spin-up ended below 290 K at the surface, and the forms were left unrun.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

CODE = Path(__file__).resolve().parents[2]
for entry in (CODE / 'python', CODE / 'lab'):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from worldlab import builds, exoplasim as ex, geography     # noqa: E402
from worldlab.roots import root                               # noqa: E402

MEANINGS = {0: 'every stage finished, the forms at year 10', 1: 'the forms finished at year 7; stage 4 was left, the projection standing beyond 20 hours',
            2: 'a STOP file', 3: 'the disk would fall under 100 GB free', 4: 'a second failure of a stage (abort or winds)',
            5: 'a build or the preparation failed', 6: 'an error of this driver or a signal to it', 8: 'the load left no room within the longest wait',
            9: 'the spin-up ended below 290 K at the surface; the forms were left unrun'}
RADIUS_M, TRUNCATION, LEVELS = 1737400.0, 42, 15
MODEL_DAY_S = 27.321661 * 12 / 11 * 86400.0                   # PlaSim's solar day at twelve model days a year
STEPS = {14.4: 864, 12.0: 720}                                # minutes: seconds
RECORD_STEPS = 298                                            # ten records a model day at 14.4 minutes, twelve at 12
DAYS_A_YEAR, SPIN_YEARS, YEARS_3, YEARS_4 = 12, 20, 7, 10
SPIN_UP_AT_LEAST_K = 290.0                                    # Terluna's lunar cold start stood at 282 K in its year 4
WIND_SHARE, LOAD_CEILING, FREE_GB, LONGEST_WAIT_S, WHOLE_HOURS, SIDE_BY_SIDE = 0.9, 28.0, 100.0, 10 * 3600.0, 20.0, 1.17
FORMS = ('t42_plasim', 't42_ten', 't42_stated')
STATED_FRICTION = '47208960.0,236044800.0,' + ','.join(['0.0'] * 13)
TEN_TIMES = dict(TDISSD=51840.0, TDISSZ=259200.0, TDISST=656640.0, TDISSQ=86400.0)   # s: ten times T42's 0.06, 0.3, 0.76, 0.1 days
READER = r'''
import json, sys
import numpy as np
sys.path.insert(0, sys.argv[1])
import twin_common as tc
state = tc.grid_state(sys.argv[2], sys.argv[3])     # the postprocessor gives the winds with the temperature beside them alone
ua, va = state['ua'], state['va']
ts = np.asarray(tc.pc.read_output(sys.argv[2], [139])[139]['field'], float).reshape(-1, *ua.shape[-2:])
w = np.polynomial.legendre.leggauss(ts.shape[-2])[1][:, None] * np.ones((1, ts.shape[-1]))
print(json.dumps(dict(largest_wind_m_s=float(np.sqrt(ua ** 2 + va ** 2).max()), records=int(ts.shape[0]),
                      surface_k=float((ts * w).sum(axis=(-2, -1)).mean() / w.sum()))))
'''


class Ended(Exception):
    def __init__(self, code: int, why: str = ''):
        super().__init__(why)
        self.code, self.why = code, why


class Chain:
    def __init__(self, work: Path, smoke: bool):
        self.work, self.smoke = work, smoke
        self.agents = work.parent
        self.source = self.agents / 'settings_apart' / 'runs' / 'pbl_dyn'
        self.recorded = json.loads((self.agents / 'settings_apart' / 'out' / 'prepare.json').read_text())['pbl_dyn']['input_hashes']
        self.store, self.env = root('store'), root('env')
        self.python = self.env / 'bin' / 'python'
        self.step_min = 14.4
        self.children: list[subprocess.Popen] = []
        self.failures = 0
        self.executables: dict[int, Path] = {}
        self.day_s: dict[int, float] = {}
        commit = CODE.parent / 'checkout.json'
        self.state = dict(chain='the finer-grid test of the damping', smoke=smoke, pid=os.getpid(), started=now(),
                          code=json.loads(commit.read_text()) if commit.exists() else None, stage=None, doing='starting',
                          step_min=self.step_min, winds_unread=0, stages={})
        (work / 'runs').mkdir(parents=True, exist_ok=True)
        self.log_file = open(work / 'chain.log', 'a')

    # ---- the counts of a step
    def day_steps(self) -> int:
        return 20 if self.smoke else int(round(MODEL_DAY_S)) // STEPS[self.step_min]

    def year_steps(self) -> int:
        return (3 if self.smoke else DAYS_A_YEAR) * self.day_steps()

    def record_steps(self) -> int:
        return 20 if self.smoke else RECORD_STEPS

    # ---- the record
    def log(self, text: str) -> None:
        self.log_file.write(f'{now()} {text}\n')
        self.log_file.flush()

    def save(self, **update) -> None:
        self.state.update(update, updated=now(), step_min=self.step_min)
        tmp = self.work / 'status.json.tmp'
        tmp.write_text(json.dumps(self.state, indent=1) + '\n')
        tmp.replace(self.work / 'status.json')

    # ---- the gates before a stage and a segment
    def load(self) -> float:
        return float(Path('/proc/loadavg').read_text().split()[0])

    def room(self, processes: int, longest: float = LONGEST_WAIT_S, final: bool = True) -> bool:
        """Wait while the load with the processes would pass the ceiling; False where a wait that has another
        choice behind it runs out."""
        start = time.time()
        while True:
            if (self.work / 'STOP').exists():
                raise Ended(2)
            load = self.load()
            if load + processes <= LOAD_CEILING or self.smoke:
                return True
            if time.time() - start > longest:
                if final:
                    raise Ended(8, f'a load of {load} with {processes} processes to add')
                return False
            self.save(doing=f'waiting for the load: {load} with {processes} processes to add')
            time.sleep(60)

    def boundary(self) -> None:
        if (self.work / 'STOP').exists():
            raise Ended(2)
        free = shutil.disk_usage(self.work).free / 1e9
        if free < FREE_GB + 3.0:
            raise Ended(3, f'{free:.0f} GB free')

    # ---- builds, surface and folders
    def build(self, processes: int) -> Path:
        if processes not in self.executables:
            run = dict(resolution=f'T{TRUNCATION}', levels=LEVELS, ranks=processes, precision=8, patches='models/exoplasim/patches/series')
            self.save(doing=f'building for {processes} processes')
            folder = builds.build(run, store=self.store, env=self.env)
            self.executables[processes] = folder / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)
            self.log(f'build for {processes} processes: {self.executables[processes]} sha256 {sha(self.executables[processes])}')
        return self.executables[processes]

    def surface(self) -> dict:
        """The T21 runs' two surface files carried onto the Gaussian grid of 64 rows, area for area."""
        out = self.work / 'surface'
        names = {n: f'N064_surf_{code:04d}.sra' for n, code in (('mask', ex.LAND_MASK), ('geo', ex.GEOPOTENTIAL))}
        if (out / 'surface.json').exists():
            return json.loads((out / 'surface.json').read_text())
        out.mkdir(exist_ok=True)
        mask, geo = (read_sra(self.source / f'N032_surf_{code:04d}.sra') for code in (ex.LAND_MASK, ex.GEOPOTENTIAL))
        if mask.shape != (32, 64) or set(np.unique(mask)) - {0.0, 1.0}:
            raise ValueError('the T21 land mask is other than a binary field on 32 rows')
        edges_s, edges_t = geography.gaussian_latitudes(32)[1], geography.gaussian_latitudes(64)[1]
        lon = lambda n: np.arange(n + 1) * 360.0 / n - 180.0 / n                     # noqa: E731
        rows = geography._overlap(edges_s, edges_t)
        columns = sum(geography._overlap(lon(64) + shift, lon(128)) for shift in (-360.0, 0.0, 360.0))
        over = lambda field: rows @ field @ columns.T                              # noqa: E731
        one = over(np.ones(mask.shape))
        cells_s = np.abs(np.diff(edges_s))[:, None] * np.ones((1, 64))
        cells_s, cells = cells_s / cells_s.sum(), one / one.sum()
        share = 1.0 - float((mask * cells_s).sum())
        fine = ex.land_mask(over(mask) / one, cells, share)
        with np.errstate(invalid='ignore', divide='ignore'):
            land, water = over(geo * mask) / over(mask), over(geo * (1.0 - mask)) / over(1.0 - mask)
        whole = over(geo) / one
        height = np.where(fine > 0, np.where(np.isfinite(land), land, whole), np.where(np.isfinite(water), water, whole))
        (out / names['mask']).write_text(ex.sra(ex.LAND_MASK, fine))
        (out / names['geo']).write_text(ex.sra(ex.GEOPOTENTIAL, height))
        record = dict(files={v: sha(out / v) for v in names.values()}, t21_land_share=1.0 - share, t42_land_share=float((fine * cells).sum()),
                      t21_largest_geopotential=float(geo.max()), t42_largest_geopotential=float(height.max()),
                      t21_mean_geopotential=float((geo * cells_s).sum()), t42_mean_geopotential=float((height * cells).sum()))
        (out / 'surface.json').write_text(json.dumps(record, indent=1) + '\n')
        self.log(f'surface carried: {record}')
        return record

    def namelist(self, form: str, steps: int) -> str:
        text = (self.source / 'plasim_namelist').read_text()

        def put(key, value):
            nonlocal text
            if len(re.findall(rf'^ {key} = .*$', text, flags=re.M)) != 1:
                raise ValueError(f'plasim_namelist states {key} other than once')
            text = re.sub(rf'^ {key} = .*$', f' {key} = {value}', text, flags=re.M)
        put('MPSTEP', self.step_min)
        put('NSTPW', self.record_steps())
        put('N_RUN_STEPS', steps)
        if form in ('t42_ten', 't42_stated'):
            put('NDAMPTIME', 1)
            put('TFRC', STATED_FRICTION)
        if form == 't42_ten':
            lines = ''.join(f' {k} = ' + ','.join([repr(v)] * LEVELS) + '\n' for k, v in TEN_TIMES.items())
            if text.count(' /END') != 1 or 'TDISS' in text:
                raise ValueError('plasim_namelist has another form than expected')
            text = text.replace(' /END', lines + ' /END')
        return text

    def folder(self, name: str, form: str, steps: int, restart: Path | None = None) -> Path:
        folder = self.work / 'runs' / name
        folder.mkdir(parents=True)
        for f, recorded in self.recorded.items():
            if f.startswith('N032_surf') or f in ('MOST_REST.00000', 'plasim_restart', 'plasim_namelist'):
                continue
            shutil.copy2(self.source / f, folder / f)
            if sha(folder / f) != recorded:
                raise ValueError(f'{name}: {f} differs from the hash that `pbl_dyn` recorded')
        if sha(self.source / 'plasim_namelist') != self.recorded['plasim_namelist']:
            raise ValueError('the plasim_namelist of `pbl_dyn` differs from its recorded hash')
        for f in self.surface()['files']:
            shutil.copy2(self.work / 'surface' / f, folder / f)
        (folder / 'plasim_namelist').write_text(self.namelist(form, steps))
        if restart is not None:
            shutil.copy2(restart, folder / 'MOST_REST.00000')
        (folder / 'made.json').write_text(json.dumps(dict(form=form, step_min=self.step_min, steps=steps, record_steps=self.record_steps(),
                                                          restart=str(restart) if restart else 'none: a cold start',
                                                          plasim_namelist_sha256=sha(folder / 'plasim_namelist')), indent=1) + '\n')
        return folder

    def restep(self, folder: Path, form: str) -> None:
        """A folder's namelist written again for the chain's present step, its earlier one kept beside it."""
        old = folder / 'plasim_namelist'
        old.rename(folder / f'plasim_namelist.before_{now().replace(":", "")}')
        old.write_text(self.namelist(form, self.year_steps()))

    # ---- segments
    def segments(self, folders: dict[str, Path], tag: int, processes: int, limit_s: float) -> dict:
        """One segment of each folder, side by side, from the restart of the segment before; what each gave."""
        self.boundary()
        exe = self.build(processes)
        label = f'{tag:05d}'
        for folder in folders.values():
            for left in ('Abort_Message', 'plasim_output', 'plasim_diag', 'plasim_status'):
                if (folder / left).exists():
                    (folder / left).rename(folder / f'{left}.left_before_{label}_{now().replace(":", "")}')
            before = folder / f'MOST_REST.{tag - 1:05d}'
            if before.exists():
                shutil.copyfile(before, folder / 'plasim_restart')
            elif (folder / 'plasim_restart').exists():
                raise ValueError(f'{folder}: a restart lies in a folder whose segment {tag} starts cold')
        start = time.time()
        command = ['timeout', '-s', 'TERM', str(int(limit_s)), 'nice', '-n', '10', 'mpirun', '--bind-to', 'none', '-np', str(processes), str(exe)]
        self.children = [subprocess.Popen(command, cwd=folder, stdout=open(folder / f'run.{label}.log', 'a'),
                                          stderr=open(folder / f'run.{label}.err', 'a'), start_new_session=True) for folder in folders.values()]
        codes = [child.wait() for child in self.children]
        self.children = []
        wall = time.time() - start
        limit = RADIUS_M / (TRUNCATION * STEPS[self.step_min])
        out = {}
        for (name, folder), code in zip(folders.items(), codes):
            row = dict(segment=tag, exit=code, wall_s=round(wall, 1), step_min=self.step_min, processes=processes,
                       aborted=(folder / 'Abort_Message').exists() or not (folder / 'plasim_status').exists())
            row['failed'] = 'abort' if code != 0 or row['aborted'] else None
            if row['failed'] is None:
                for a, b in (('plasim_output', 'MOST'), ('plasim_diag', 'MOST_DIAG'), ('plasim_status', 'MOST_REST'), ('ice_output', 'MOST_ICE'),
                             ('ocean_output', 'MOST_OCEAN')):
                    target = folder / f'{b}.{label}'
                    if target.exists():                           # an earlier attempt's file of this segment is kept
                        target.rename(target.with_name(f'{target.name}.earlier_{now().replace(":", "")}'))
                    if (folder / a).exists():
                        (folder / a).rename(target)
                read = self.read(folder, label)
                if read is None:
                    self.state['winds_unread'] += 1
                    row['wind_share_of_limit'] = None
                else:
                    row.update(largest_wind_m_s=round(read['largest_wind_m_s'], 2), wind_share_of_limit=round(read['largest_wind_m_s'] / limit, 3),
                               surface_k=round(read['surface_k'], 3), records=read['records'])
                    if row['wind_share_of_limit'] > WIND_SHARE:
                        row['failed'] = 'winds'
            out[name] = row
            self.log(f'{name}: {row}')
        return out

    def read(self, folder: Path, label: str) -> dict | None:
        """The segment's largest 71.5-hour mean wind and mean surface temperature, by ExoPlaSim's own postprocessor as
        the twin runs' reductions load it; None where the reading fails, which the status counts."""
        try:
            done = subprocess.run([str(self.python), '-I', '-B', '-c', READER, str(self.agents / 'twin_runs' / 'scripts'), str(folder / f'MOST.{label}'),
                                   str(folder / f'reader.{label}.log')], capture_output=True, text=True, timeout=1800)
            return json.loads(done.stdout.strip().splitlines()[-1])
        except Exception as error:                                # the gate of the abort still stands
            self.log(f'{folder.name} {label}: the wind reading failed: {error!r}')
            return None

    def years(self, stage: str, folders: dict[str, Path], first: int, last: int, processes: int, limit_s: float) -> str | None:
        """The folders' segments from `first` to `last`; the first failure's kind, or None."""
        for tag in range(first, last + 1):
            self.save(stage=stage, doing=f'segment {tag} of {last}')
            rows = self.segments(folders, tag, processes, limit_s)
            for name, row in rows.items():
                self.state['stages'].setdefault(stage, {}).setdefault(name, []).append(row)
            self.save()
            failed = [f"{name}: {row['failed']}" for name, row in rows.items() if row['failed']]
            if failed:
                return '; '.join(failed)
        return None

    def aside(self, names) -> None:
        for name in names:
            folder = self.work / 'runs' / name
            if folder.exists():
                folder.rename(folder.with_name(f'{name}.failed_at_{self.step_min}_min_{now().replace(":", "")}'))

    def fail(self, stage: str, why: str) -> None:
        """The one restart at 12 minutes that the chain is allowed, or its end."""
        self.failures += 1
        self.log(f'{stage} failed at {self.step_min} minutes: {why}')
        self.state.setdefault('failures', []).append(dict(stage=stage, step_min=self.step_min, why=why, at=now()))
        if self.failures > 1 or self.step_min == 12.0:
            raise Ended(4, f'{stage}: {why}')
        self.step_min = 12.0
        self.save(doing=f'{stage} starts once more at 12 minutes')

    # ---- the stages
    def timing(self) -> None:
        while True:
            why = None
            self.day_s = {}
            for processes in (4, 8, 16):
                self.room(processes)
                name = f'timing_p{processes:02d}'
                folders = {name: self.folder(name, 't42_plasim', self.day_steps())}
                why = self.years('1 timing', folders, 1, 1, processes, 3600.0)
                if why:
                    break
                self.day_s[processes] = self.state['stages']['1 timing'][name][-1]['wall_s']
            if why is None:
                break
            self.aside(f'timing_p{p:02d}' for p in (4, 8, 16))
            self.state['stages'].pop('1 timing', None)
            self.fail('1 timing', why)
        days = self.year_steps() / self.day_steps()
        spin = SPIN_YEARS * days * self.day_s[16] / 3600.0
        forms = YEARS_4 * days * self.day_s[4] * SIDE_BY_SIDE / 3600.0
        self.fourth = spin + forms <= WHOLE_HOURS
        self.save(projection=dict(seconds_a_model_day=self.day_s, minutes_a_model_year={p: round(days * s / 60.0, 1) for p, s in self.day_s.items()},
                                  spin_up_hours=round(spin, 2), forms_hours_to_year_7=round(forms * YEARS_3 / YEARS_4, 2), forms_hours_to_year_10=round(forms, 2),
                                  whole_hours=round(spin + forms, 2), stage_4_runs=self.fourth))

    def limit(self, processes: int, side: float = 1.0) -> float:
        return max(1800.0, 3.0 * self.year_steps() / self.day_steps() * self.day_s[processes] * side * (14.4 / self.step_min))

    def spin_up(self) -> Path:
        years = 2 if self.smoke else SPIN_YEARS
        while True:
            processes = 16 if self.room(16, 5400.0, final=False) else 8
            self.room(processes)
            folders = {'spinup': self.folder('spinup', 't42_plasim', self.year_steps())}
            why = self.years('2 spin-up', folders, 1, years, processes, self.limit(processes))
            if why is None:
                last = self.state['stages']['2 spin-up']['spinup'][-1].get('surface_k')
                self.save(spin_up=dict(years=years, processes=processes, last_year_surface_k=last))
                if last is not None and last < SPIN_UP_AT_LEAST_K and not self.smoke:
                    raise Ended(9, f'{last} K in year {years}')
                return folders['spinup'] / f'MOST_REST.{years:05d}'
            self.aside(['spinup'])
            self.state['stages'].pop('2 spin-up', None)
            self.fail('2 spin-up', why)

    def forms(self, restart: Path) -> None:
        to_7, to_10 = (2, 3) if self.smoke else (YEARS_3, YEARS_4)
        if not self.smoke:
            time.sleep(120)                                       # the spin-up's own processes leave the load's mean
        each = 8 if self.load() + 8 * len(FORMS) <= LOAD_CEILING else 4
        self.save(forms=dict(processes_each=each, from_restart=str(restart)))
        while True:
            self.room(each * len(FORMS))
            folders = {name: self.folder(name, name, self.year_steps(), restart) for name in FORMS}
            why = self.years('3 the forms to year 7', folders, 1, to_7, each, self.limit(each, SIDE_BY_SIDE))
            if why is None:
                break
            self.aside(FORMS)
            self.state['stages'].pop('3 the forms to year 7', None)
            self.fail('3 the forms to year 7', why)
        if not self.fourth:
            raise Ended(1)
        first = to_7 + 1
        while True:
            self.room(each * len(FORMS))
            why = self.years('4 the forms to year 10', folders, first, to_10, each, self.limit(each, SIDE_BY_SIDE))
            if why is None:
                return
            done = [rows for rows in self.state['stages']['4 the forms to year 10'].values()]
            first = to_7 + 1 + min(sum(1 for row in rows if not row['failed']) for rows in done)   # the first year some form lacks
            self.fail('4 the forms to year 10', why)
            for name, folder in folders.items():
                self.restep(folder, name)

    def run(self) -> int:
        try:
            self.save(doing='preparing')
            try:
                self.surface()
                for processes in (4, 8, 16):
                    self.build(processes)
            except Ended:
                raise
            except Exception:
                self.log(traceback.format_exc())
                raise Ended(5, 'a build or the surface failed')
            self.timing()
            restart = self.spin_up()
            self.forms(restart)
            raise Ended(0)
        except Ended as end:
            code, why = end.code, end.why
        except Exception:
            self.log(traceback.format_exc())
            code, why = 6, traceback.format_exc().strip().splitlines()[-1]
        self.save(doing='ended', ended=dict(code=code, meaning=MEANINGS[code], why=why, at=now()))
        self.log(f'ended with code {code}: {MEANINGS[code]} {why}')
        return code

    def signalled(self, number, frame) -> None:
        for child in self.children:
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        self.save(doing='ended', ended=dict(code=6, meaning=MEANINGS[6], why=f'signal {number}', at=now()))
        self.log(f'ended by signal {number}')
        os._exit(6)


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_sra(path: Path) -> np.ndarray:
    """A PlaSim surface file's field, (rows, columns) from the north and from 0 E."""
    lines = path.read_text().split('\n')
    head = lines[0].split()
    return np.array(' '.join(lines[1:]).split(), float).reshape(int(head[5]), int(head[4]))


if __name__ == '__main__':
    chain = Chain(Path(sys.argv[1]).resolve(), '--smoke' in sys.argv[2:])
    for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(number, chain.signalled)
    sys.exit(chain.run())
