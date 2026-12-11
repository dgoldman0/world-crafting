"""The settled climate of the Open Moon's design configuration, run unattended on the compute machine
(lab/validation/settled_climate_rules.json).

    <env>/bin/python -B lab/tools/settled_climate_chain.py <work folder> [--smoke] [--resume]

The work folder is <research>/agents/settled_climate; the earlier runs' folders are read from its siblings and the
lab's store and environment from lab/local.toml. The chain runs two runs side by side from one restart, the end of
year 10 of the run `nofactors_dyn` (agents/clock_test), at T21 on fifteen levels and the shield's full light:

- `nofactors_dyn`, that run continued, every input at its recorded hash and every namelist line as it was;
- `factors_dyn`, the same with one file replaced, radmod_namelist, by that of the run `design`
  (agents/design_at_bound), which adds the six lines of the cold cloud's factors.

Each model year is one segment of 17,160 steps on 8 processes for each run. After a year the driver reduces it by the
routine of years 1 to 10 (agents/clock_test/scripts/reduce_year.py at its recorded hash), reads the year's global
means from that reduction and tests the criterion itself: a run is settled where, over the 20 model years that end
with the year, the least-squares trends of the yearly global surface temperature and of the yearly net flux at the top
are at most 0.005 K and 0.02 W/m2 a year in size. The test is made from year 30 on, and a run ends at the first year
that meets it or at the end of year 160. The sunlight scale stays at 1.00 and no year-end rule acts.

Gates, each decided beforehand. A run ends where its segment aborts, ends with another exit status than 0 or leaves
no restart, or where its reduction holds a field that is no number; the other run goes on. Before each year the chain
ends for both runs where a file named STOP lies in the work folder or where the year's output would leave less than
100 GB of the disk free. Snow or sea ice in a cell's yearly mean is recorded by year and stops nothing. Before the
first year the driver waits, for an hour at most, while the one-minute load with its processes would pass 28.

The work folder holds status.json, which states at any moment the stage, each run's year, its last year's surface
temperature and net flux, its last test and every finished year's row; chain.log; <run>.exit for each run that has
ended; the run folders under runs/ and the reductions under reduced/. Nothing is deleted. With --resume the chain
goes on from the last finished year of each run in an existing work folder; --smoke runs segments of one model day
with a window of three, a first test at segment 13 and a ceiling at segment 15, for a trial in a scratch folder.

Exit codes, for each run and, as the larger of the two, for the chain: 0 settled; 1 year 160 reached with the
criterion unmet; 2 a STOP file; 3 the disk would fall under 100 GB free; 4 a segment aborted or a field is no number;
5 the preparation failed (an input, the restart or the executable away from its hash, or the two folders differing by
other lines than the six); 6 an error of this driver, a reduction that failed or a signal; 8 the load left no room.
"""
from __future__ import annotations

import datetime
import difflib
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

CODE = Path(__file__).resolve().parents[2]

MEANINGS = {0: 'settled: the criterion is met, and the window that ends with the last year is the sample',
            1: 'the ceiling: the last year reached with the criterion unmet', 2: 'a STOP file',
            3: 'the disk would fall under 100 GB free', 4: 'a segment aborted, or a field of its reduction is no number',
            5: 'the preparation failed', 6: 'an error of this driver, a reduction that failed or a signal to it',
            8: 'the load left no room within the longest wait'}
RUNS = ('nofactors_dyn', 'factors_dyn')
WINDOW, FIRST_YEAR, FIRST_TEST, LAST_YEAR = 20, 11, 30, 160
BOUND_K, BOUND_W = 0.005, 0.02                                 # K and W/m2 a year: twice the baseline's yearly spread across the window
FREE_GB, YEAR_GB, LOAD_CEILING, LONGEST_WAIT_S = 100.0, 0.3, 28.0, 3600.0
PROCESSES, YEAR_STEPS, SMOKE_STEPS, SEGMENT_LIMIT_S = 8, 17160, 1430, 1800
RESTART = 'MOST_REST.00010'
RESTART_SHA = '00e623f65a41c2dd0e1c2a562fb26b9113eb82267a878a7f8da64449888a70c5'
EXECUTABLE_SHA = 'c7fa1104427198327624b7dcdf24be6c0d9a2767cbd7637defd1f67463fb34d1'
EARLIER_BUILD = 'exoplasim-95cf55a571f4e73a'                   # the build of years 1 to 10, on 4 processes
REDUCER_SHA = '4d1d43f06007d0bbb50db54fd78ef02ddafeef06d7c74c27fca21f02a290249c'
PREPARED_SHA = '6ed50db446cb4283aba4cddd3615168badd1a275f7cbbe923062b93d3b79b3e2'   # agents/clock_test/out/prepare.json
INPUTS, REDUCTION_LIMIT_S = 23, 1800
FACTORS_SHA = '8171f50b4ab8a3c4a110b724a7c191f38de2005029a8730d654f8ffbd374b514'
FACTOR_LINES = (' ZICEWF(1) = 6.088986', ' ZICERF(1) = 1.000651', ' ZICEWF(2) = 36.612346', ' ZICERF(2) = 1.680425',
                ' ZICEWF(3) = 42.066985', ' ZICERF(3) = 1.604935')
OUTPUTS = (('plasim_output', 'MOST'), ('plasim_diag', 'MOST_DIAG'), ('plasim_status', 'MOST_REST'), ('ice_output', 'MOST_ICE'),
           ('ocean_output', 'MOST_OCEAN'))
REDUCER = r'''
import json, sys
from pathlib import Path
import numpy as np
scripts, folder, year, target = sys.argv[1], Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
if not target.exists():
    sys.path.insert(0, scripts)
    import reduce_year
    part = target.with_name(target.name + '.part.npz')
    np.savez_compressed(part, **reduce_year.reduce(folder, year))
    part.replace(target)
d = np.load(target)
w = d['weight'] / d['weight'].sum()
mean = lambda field: float((field * w).sum())
sigma, lat, land = d['sigma'], d['lat'], d['land'] > 0.5
level = lambda s: int(np.argmin(np.abs(sigma - s)))
def place(field, i, j):
    return dict(lat=float(lat[i]), lon=float(j * 360.0 / field.shape[1]), on_land=bool(land[i, j]))
def ice(field):
    there = field > 0.0
    i, j = np.unravel_index(int(field.argmax()), field.shape)
    return dict(cells=int(there.sum()), cells_on_land=int((there & land).sum()), share_of_area=float(w[there].sum()),
                largest=float(field.max()), largest_at=place(field, i, j))
ts = d['m_ts']
i, j = np.unravel_index(int(ts.argmin()), ts.shape)
print(json.dumps(dict(
    surface_k=mean(ts), net_flux_w_m2=mean(d['m_top_sw'] + d['m_top_lw']), absorbed_sunlight_w_m2=mean(d['m_top_sw']),
    outgoing_infrared_w_m2=-mean(d['m_top_lw']), rain_mm_day=mean(d['m_rain']), cloud_cover=mean(d['m_clt']),
    vapour_kg_m2=mean(d['m_prw']), relative_humidity_sigma_0437=mean(d['m_rh'][level(0.437)]),
    cover_sigma_0119=mean(d['m_cl'][level(0.119)]), temperature_sigma_0317_k=mean(d['m_ta'][level(0.317)]),
    coldest_record_of_a_cell_k=float(d['coldest_surface_k']), coldest_yearly_cell_k=float(ts.min()),
    coldest_yearly_cell_at=place(ts, i, j), snow_depth=ice(d['m_snd']), sea_ice_cover=ice(d['m_sic']),
    finite=bool(d['finite']), records=int(d['records']))))
'''


# ---- the criterion and the gates, in plain Python
def trend(values) -> float:
    """The least-squares slope of yearly values, for each year."""
    n = len(values)
    middle, mean = (n - 1) / 2.0, sum(values) / n
    return sum((i - middle) * (v - mean) for i, v in enumerate(values)) / sum((i - middle) ** 2 for i in range(n))


def criterion(surface, flux, window: int = WINDOW, bound_k: float = BOUND_K, bound_w: float = BOUND_W) -> dict:
    """The criterion on the last `window` yearly values of the global surface temperature and the net flux at the top."""
    s, f = list(surface)[-window:], list(flux)[-window:]
    if len(s) != window or len(f) != window:
        raise ValueError(f'the criterion takes {window} years, where {len(s)} and {len(f)} stand')
    out = dict(years=window, surface_trend_k_a_year=trend(s), net_flux_trend_w_m2_a_year=trend(f),
               surface_mean_k=sum(s) / window, net_flux_mean_w_m2=sum(f) / window, bound_k_a_year=bound_k, bound_w_m2_a_year=bound_w)
    out['settled'] = abs(out['surface_trend_k_a_year']) <= bound_k and abs(out['net_flux_trend_w_m2_a_year']) <= bound_w
    return out


def after_year(year: int, surface, flux, *, window: int = WINDOW, first_test: int = FIRST_TEST, last_year: int = LAST_YEAR,
               bound_k: float = BOUND_K, bound_w: float = BOUND_W) -> tuple[str, dict | None]:
    """What follows a finished year, from the continuation's yearly values up to it: 'settled' where the criterion is
    met, 'ceiling' where the last year is reached with it unmet, 'on' otherwise; and the test, where one was made."""
    tested = None
    if year >= first_test and len(surface) >= window:
        tested = criterion(surface, flux, window, bound_k, bound_w)
        if tested['settled']:
            return 'settled', tested
    return ('ceiling' if year >= last_year else 'on'), tested


def gate(free_gb: float, stop: bool, runs: int, free_at_least: float = FREE_GB, year_gb: float = YEAR_GB) -> int | None:
    """The code that ends the chain before a year, or None: a STOP file, then the disk after the year's output."""
    if stop:
        return 2
    if free_gb - runs * year_gb < free_at_least:
        return 3
    return None


def overall(codes) -> int:
    """The chain's code: the larger of the runs' codes."""
    return max(codes)


def lines_changed(first: str, second: str) -> tuple[list[str], list[str]]:
    """The lines that only the first text holds and the lines that only the second holds."""
    gone, added = [], []
    for line in difflib.ndiff(first.splitlines(), second.splitlines()):
        if line.startswith('- '):
            gone.append(line[2:])
        elif line.startswith('+ '):
            added.append(line[2:])
    return gone, added


class Chain:
    def __init__(self, work: Path, smoke: bool, resume: bool):
        self.work, self.smoke, self.resume = work, smoke, resume
        self.agents = work.parent
        self.source = self.agents / 'clock_test' / 'runs' / 'nofactors_dyn'
        self.scripts = self.agents / 'clock_test' / 'scripts'
        self.window, self.first_test, self.last_year = (3, 13, 15) if smoke else (WINDOW, FIRST_TEST, LAST_YEAR)
        self.children: list[subprocess.Popen] = []
        self.history: list[dict] = []
        self.walls: list[float] = []
        self.python = Path(sys.executable)
        self.runs = {name: dict(state='waiting', next_year=FIRST_YEAR, last=None, last_test=None, first_year_with_snow=None,
                                first_year_with_sea_ice=None, ended=None, rows=[]) for name in RUNS}
        commit = CODE.parent / 'checkout.json'
        self.state = dict(chain='the settled climate of the design configuration, with and without the cold cloud\'s factors',
                          smoke=smoke, resumed=resume, pid=os.getpid(), started=now(),
                          code=json.loads(commit.read_text()) if commit.exists() else None, driver_sha256=sha(__file__),
                          criterion=dict(window_years=self.window, first_test_at_year=self.first_test, last_year=self.last_year,
                                         bound_k_a_year=BOUND_K, bound_w_m2_a_year=BOUND_W),
                          processes_each=PROCESSES, stage='starting', executable=None, pace=None, runs=self.runs)
        (work / 'runs').mkdir(parents=True, exist_ok=True)
        (work / 'reduced').mkdir(exist_ok=True)
        self.log_file = open(work / 'chain.log', 'a')

    # ---- the record
    def log(self, text: str) -> None:
        self.log_file.write(f'{now()} {text}\n')
        self.log_file.flush()

    def save(self, **update) -> None:
        self.state.update(update, updated=now())
        tmp = self.work / 'status.json.tmp'
        tmp.write_text(json.dumps(self.state, indent=1) + '\n')
        tmp.replace(self.work / 'status.json')

    def active(self) -> list[str]:
        return [name for name in RUNS if self.runs[name]['ended'] is None]

    def end(self, name: str, code: int, why: str = '') -> None:
        run = self.runs[name]
        run.update(state='ended', ended=dict(code=code, meaning=MEANINGS[code], why=why, at=now()))
        (self.work / f'{name}.exit').write_text(f'{code}\n')
        self.log(f'{name} ended with code {code}: {MEANINGS[code]}; {why}')

    # ---- the preparation
    def prepare(self) -> None:
        """The two folders, each input held to its recorded hash, differing by the six lines of the factors alone."""
        prepared = self.agents / 'clock_test' / 'out' / 'prepare.json'
        recorded = json.loads(prepared.read_text())['nofactors_dyn']['input_hashes']
        inputs = sorted(f for f in recorded if f not in ('MOST_REST.00000', 'plasim_restart'))
        if len(inputs) != INPUTS:
            raise ValueError(f'{prepared} records {len(inputs)} inputs, where the rules state {INPUTS}')
        factors = self.agents / 'design_at_bound' / 'runs' / 'design' / 'radmod_namelist'
        steps = f' N_RUN_STEPS = {SMOKE_STEPS if self.smoke else YEAR_STEPS}'
        for path, want in ((prepared, PREPARED_SHA), (self.source / RESTART, RESTART_SHA), (factors, FACTORS_SHA),
                           (self.scripts / 'reduce_year.py', REDUCER_SHA)):
            if sha(path) != want:
                raise ValueError(f'{path} differs from its recorded hash')
        for name in RUNS:
            folder = self.work / 'runs' / name
            fresh = not folder.exists()
            if fresh == self.resume:
                raise ValueError(f'{folder}: a new chain takes a folder that is absent, and a resumed one a folder that stands')
            if fresh:
                folder.mkdir()
                for f in inputs:
                    shutil.copy2(factors if (name, f) == ('factors_dyn', 'radmod_namelist') else self.source / f, folder / f)
                shutil.copy2(self.source / RESTART, folder / RESTART)
                if self.smoke:
                    text = (folder / 'plasim_namelist').read_text()
                    if len(re.findall(r'^ N_RUN_STEPS = .*$', text, flags=re.M)) != 1:
                        raise ValueError('plasim_namelist states N_RUN_STEPS other than once')
                    (folder / 'plasim_namelist').write_text(re.sub(r'^ N_RUN_STEPS = .*$', f' N_RUN_STEPS = {SMOKE_STEPS}', text, flags=re.M))
            for f in inputs:
                want = FACTORS_SHA if (name, f) == ('factors_dyn', 'radmod_namelist') else recorded[f]
                if sha(folder / f) != want and not (self.smoke and f == 'plasim_namelist'):
                    raise ValueError(f'{name}: {f} differs from its recorded hash')
            if sha(folder / RESTART) != RESTART_SHA:
                raise ValueError(f'{name}: {RESTART} differs from its recorded hash')
            if steps not in (folder / 'plasim_namelist').read_text().splitlines():
                raise ValueError(f'{name}: plasim_namelist lacks the line `{steps}` of a {"trial" if self.smoke else "chain"}')
            if fresh:
                (folder / 'made.json').write_text(json.dumps(dict(
                    run=name, inputs_from=str(self.source), inputs=len(inputs), restart=RESTART, restart_sha256=RESTART_SHA,
                    radmod_namelist_from=str(factors if name == 'factors_dyn' else self.source / 'radmod_namelist'),
                    radmod_namelist_sha256=sha(folder / 'radmod_namelist'), plasim_namelist_sha256=sha(folder / 'plasim_namelist'),
                    made=now()), indent=1) + '\n')
        first, second = (self.work / 'runs' / name for name in RUNS)
        differing = [f for f in inputs if (first / f).read_bytes() != (second / f).read_bytes()]
        gone, added = lines_changed((first / 'radmod_namelist').read_text(), (second / 'radmod_namelist').read_text())
        if differing != ['radmod_namelist'] or gone or tuple(added) != FACTOR_LINES:
            raise ValueError(f'the two folders differ by other lines than the six: files {differing}, lines gone {gone}, lines added {added}')
        self.log(f'prepared: {len(inputs)} inputs in each folder at their hashes; the folders differ in radmod_namelist by {added}')

    def build(self) -> Path:
        """The lab's build for the chain's processes, its inputs those of the build of years 1 to 10 but for the count."""
        for entry in (CODE / 'python', CODE / 'lab'):
            if str(entry) not in sys.path:
                sys.path.insert(0, str(entry))
        from worldlab import builds                               # the lab's builder, on the compute machine alone
        from worldlab.roots import root
        store = root('store')
        run = dict(resolution='T21', levels=15, ranks=PROCESSES, precision=8, patches='models/exoplasim/patches/series')
        folder = builds.build(run, store=store, env=root('env'))
        exe = folder / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)
        new = json.loads((folder / 'build.json').read_text())['inputs']
        old = json.loads((store / 'builds' / EARLIER_BUILD / 'build.json').read_text())['inputs']
        new['grid']['ranks'] = old['grid']['ranks'] = None
        if new != old:
            raise ValueError(f'{folder}: the build\'s inputs differ from those of {EARLIER_BUILD} in more than the count of processes')
        if sha(exe) != EXECUTABLE_SHA:
            raise ValueError(f'{exe} differs from the hash the rules state')
        self.log(f'build for {PROCESSES} processes: {exe} sha256 {EXECUTABLE_SHA}')
        self.state['executable'] = dict(path=str(exe), sha256=EXECUTABLE_SHA, build=folder.name)
        return exe

    # ---- reductions
    def reduction(self, folder: Path, year: int, target: Path, log: Path) -> subprocess.Popen:
        """The year's reduction by the routine of years 1 to 10, written where it is absent, and the year's readings."""
        return subprocess.Popen([str(self.python), '-I', '-B', '-c', REDUCER, str(self.scripts), str(folder), str(year), str(target)],
                                stdout=subprocess.PIPE, stderr=open(log, 'a'), text=True, env=dict(os.environ, OPENBLAS_NUM_THREADS='1'))

    @staticmethod
    def readings(process: subprocess.Popen) -> dict:
        try:
            out = process.communicate(timeout=REDUCTION_LIMIT_S)[0]
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            raise ValueError(f'the reduction passed {REDUCTION_LIMIT_S} s')
        if process.returncode != 0:
            raise ValueError(f'the reduction ended with status {process.returncode}')
        return {k: round(v, 5) if isinstance(v, float) else v for k, v in json.loads(out.strip().splitlines()[-1]).items()}

    def earlier_years(self) -> None:
        """Years 1 to 10 from their stored reductions, and on a resumed chain each run's finished years."""
        log = self.work / 'reduced' / 'reduce.log'
        for year in range(1, FIRST_YEAR):
            target = self.agents / 'clock_test' / 'reduced' / f'nofactors_dyn.{year:05d}.npz'
            if not target.exists():
                raise ValueError(f'{target} is missing')
            self.history.append(dict(year=year, **self.readings(self.reduction(self.source, year, target, log))))
        self.state['years_1_to_10'] = [dict(year=r['year'], surface_k=r['surface_k'], net_flux_w_m2=r['net_flux_w_m2']) for r in self.history]
        for name in RUNS:
            folder, run = self.work / 'runs' / name, self.runs[name]
            while (folder / f'MOST_REST.{run["next_year"]:05d}').exists():
                year = run['next_year']
                try:
                    read = self.readings(self.reduction(folder, year, self.work / 'reduced' / f'{name}.{year:05d}.npz', log))
                except Exception as error:
                    self.end(name, 6, f'the reduction of year {year} failed: {error!r}')
                    break
                self.finished(name, year, read, None)
                if run['ended'] is not None:
                    break

    def finished(self, name: str, year: int, read: dict, wall: float | None) -> None:
        """A finished year's row, its record of snow and sea ice, and the test of the criterion."""
        run = self.runs[name]
        before = run['rows'][-1] if run['rows'] else self.history[-1]
        row = dict(year=year, wall_s=wall, cooling_from_the_year_before_k=round(before['surface_k'] - read['surface_k'], 5), **read)
        run['rows'].append(row)
        run.update(next_year=year + 1, last=dict(year=year, surface_k=read['surface_k'], net_flux_w_m2=read['net_flux_w_m2']))
        self.log(f'{name} year {year}: {read["surface_k"]} K, {read["net_flux_w_m2"]} W/m2, snow in {read["snow_depth"]["cells"]} cells, '
                 f'sea ice in {read["sea_ice_cover"]["cells"]}, wall {wall} s')
        if not read['finite']:
            return self.end(name, 4, f'a field of year {year} is no number')
        for key, field in (('first_year_with_snow', 'snow_depth'), ('first_year_with_sea_ice', 'sea_ice_cover')):
            if run[key] is None and read[field]['cells'] > 0:
                run[key] = year
                self.log(f'{name}: {field} above zero in a cell\'s yearly mean for the first time in year {year}: {read[field]}')
        what, tested = after_year(year, [r['surface_k'] for r in run['rows']], [r['net_flux_w_m2'] for r in run['rows']],
                                  window=self.window, first_test=self.first_test, last_year=self.last_year)
        if tested is not None:
            run['last_test'] = dict(year=year, **{k: round(v, 6) if isinstance(v, float) else v for k, v in tested.items()})
        if what == 'settled':
            self.end(name, 0, f'the sample is years {year - self.window + 1} to {year}')
        elif what == 'ceiling':
            self.end(name, 1, f'year {year} ended with the criterion unmet')

    # ---- a year of each run still under way
    def year(self, exe: Path) -> None:
        active = self.active()
        code = gate(shutil.disk_usage(self.work).free / 1e9, (self.work / 'STOP').exists(), len(active))
        if code is not None:
            for name in active:
                self.end(name, code, f'before year {self.runs[name]["next_year"]}')
            return
        limit = 600 if self.smoke else SEGMENT_LIMIT_S
        command = ['timeout', '-s', 'TERM', str(limit), 'nice', '-n', '10', 'mpirun', '--bind-to', 'none', '-np', str(PROCESSES), str(exe)]
        for name in active:                                       # every file of the year is free before a segment starts
            standing = [b for _, b in OUTPUTS if (self.work / 'runs' / name / f'{b}.{self.runs[name]["next_year"]:05d}').exists()]
            if standing:
                raise ValueError(f'{name}: {standing} of year {self.runs[name]["next_year"]} stand before the year has run')
        started, self.children = {}, []
        for name in active:
            folder, year = self.work / 'runs' / name, self.runs[name]['next_year']
            label = f'{year:05d}'
            for left in ('Abort_Message', *(a for a, _ in OUTPUTS)):
                if (folder / left).exists():                      # an earlier attempt's file is kept under another name
                    (folder / left).rename(folder / f'{left}.left_before_{label}_{now().replace(":", "")}')
            shutil.copyfile(folder / f'MOST_REST.{year - 1:05d}', folder / 'plasim_restart')
            self.runs[name]['state'] = f'year {year} under way'
            started[name] = subprocess.Popen(command, cwd=folder, stdout=open(folder / f'run.{label}.log', 'a'),
                                             stderr=open(folder / f'run.{label}.err', 'a'), start_new_session=True)
            self.children.append(started[name])
        self.save(stage='a year under way: ' + ', '.join(f'{name} year {self.runs[name]["next_year"]}' for name in active))
        start = time.time()
        codes = {name: child.wait() for name, child in started.items()}
        wall = round(time.time() - start, 1)
        self.children = []
        reducing = {}
        for name in active:
            folder, year = self.work / 'runs' / name, self.runs[name]['next_year']
            label = f'{year:05d}'
            if codes[name] != 0 or (folder / 'Abort_Message').exists() or not (folder / 'plasim_status').exists():
                message = (folder / 'Abort_Message').read_text(errors='replace')[:400] if (folder / 'Abort_Message').exists() else ''
                self.end(name, 4, f'year {year}: exit status {codes[name]}; {" ".join(message.split())}')
                continue
            for a, b in OUTPUTS:
                target = folder / f'{b}.{label}'
                if target.exists():
                    raise ValueError(f'{target} stands before year {year} is filed')
                if (folder / a).exists():
                    (folder / a).rename(target)
            self.runs[name]['state'] = f'the reduction of year {year}'
            reducing[name] = (year, self.reduction(folder, year, self.work / 'reduced' / f'{name}.{label}.npz',
                                                   self.work / 'reduced' / 'reduce.log'))
        self.save(stage='a year\'s reduction: ' + ', '.join(f'{name} year {year}' for name, (year, _) in reducing.items()))
        for name, (year, process) in reducing.items():
            try:
                read = self.readings(process)
            except Exception as error:
                self.end(name, 6, f'the reduction of year {year} failed: {error!r}')
                continue
            self.finished(name, year, read, wall)
            if self.runs[name]['ended'] is None:
                self.runs[name]['state'] = f'year {year} finished'
        self.walls.append(wall)
        mean = sum(self.walls[-5:]) / len(self.walls[-5:])
        left = max((self.last_year - self.runs[name]['next_year'] + 1 for name in self.active()), default=0)
        self.state['pace'] = dict(seconds_a_model_year=round(mean, 1), years_to_the_ceiling=left,
                                  the_ceiling_by=(datetime.datetime.now(datetime.timezone.utc)
                                                  + datetime.timedelta(seconds=left * mean)).strftime('%Y-%m-%dT%H:%MZ'))

    def room(self) -> None:
        """Wait while the load with the chain's processes would pass the ceiling."""
        start, processes = time.time(), PROCESSES * len(self.active())
        while self.active() and not self.smoke:
            load = float(Path('/proc/loadavg').read_text().split()[0])
            if load + processes <= LOAD_CEILING:
                return
            if (self.work / 'STOP').exists() or time.time() - start > LONGEST_WAIT_S:
                code = 2 if (self.work / 'STOP').exists() else 8
                for name in self.active():
                    self.end(name, code, f'a load of {load} with {processes} processes to add')
                return
            self.save(stage=f'waiting for the load: {load} with {processes} processes to add')
            time.sleep(60)

    def run(self) -> int:
        exe = None
        try:
            self.save(stage='preparing')
            try:
                self.prepare()
                exe = self.build()
                self.earlier_years()
            except Exception:
                self.log(traceback.format_exc())
                for name in self.active():
                    self.end(name, 5, traceback.format_exc().strip().splitlines()[-1])
            self.room()
            while self.active():
                self.year(exe)
                self.save()
        except Exception:
            self.log(traceback.format_exc())
            self.stop_children()
            for name in self.active():
                self.end(name, 6, traceback.format_exc().strip().splitlines()[-1])
        code = overall(self.runs[name]['ended']['code'] for name in RUNS)
        self.save(stage='ended', ended=dict(code=code, runs={name: self.runs[name]['ended']['code'] for name in RUNS}, at=now()))
        self.log(f'the chain ended with code {code}')
        return code

    def stop_children(self) -> None:
        for child in self.children:
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    def signalled(self, number, frame) -> None:
        self.stop_children()
        for name in self.active():
            self.end(name, 6, f'signal {number}')
        code = overall(self.runs[name]['ended']['code'] for name in RUNS)
        self.save(stage='ended', ended=dict(code=code, runs={name: self.runs[name]['ended']['code'] for name in RUNS}, at=now()))
        self.log(f'ended by signal {number} with code {code}')
        os._exit(code)


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sha(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(arguments) -> int:
    """The chain in a work folder. A new chain takes a folder without a status file; a resumed one keeps the earlier
    chain's status and exit files under time-stamped names."""
    if not arguments or arguments[0].startswith('--') or set(arguments[1:]) - {'--smoke', '--resume'}:
        print(__doc__.split('\n\n')[1], file=sys.stderr)
        return 6
    work, smoke, resume = Path(arguments[0]).resolve(), '--smoke' in arguments[1:], '--resume' in arguments[1:]
    earlier = [work / 'status.json', *(work / f'{name}.exit' for name in RUNS)]
    if resume:
        for path in earlier:
            if path.exists():
                path.rename(path.with_name(f'{path.name}.before_{now().replace(":", "")}'))
    elif any(path.exists() for path in earlier):
        print(f'{work} holds an earlier chain\'s status: a resumed chain takes --resume', file=sys.stderr)
        return 6
    chain = Chain(work, smoke, resume)
    for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(number, chain.signalled)
    return chain.run()


if __name__ == '__main__':
    try:
        code = main(sys.argv[1:])
    except Exception:                                             # a crash outside the chain's own record takes the driver's code
        traceback.print_exc()
        code = 6
    sys.exit(code)
