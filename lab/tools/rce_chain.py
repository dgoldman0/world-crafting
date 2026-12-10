"""A chain of CM1 boxes in radiative-convective equilibrium, run one at a time with the gates the rules fix
(lab/design/cold_cloud_step3.md, sections 4, 6 and 11; lab/validation/cold_cloud_rce_rules.json, `runs.gates`).

    <env>/bin/python lab/tools/rce_chain.py <plan.json> <work folder> [--plan]
                     [--after PID --exit-file FILE --start-on 0,10,11,12]

The plan names a study, its runs in order with each one's planned segments, and the decisions on record. The chain
runs from the code folder that holds this file, through the lab's own commands (`worldlab case`, `worldlab run ...
--threads N --segments M`), and reads the runs' output through the committed reader alone (worldlab.cm1_rce_read):

- after a run's planned segments the reader's equilibrium criterion; a run short of it goes on `more_segments` at a
  time to its longest;
- for a run whose plan says `"check": "gate"` the check against the intercomparison run; a miss stops the chain
  unless the plan's decisions hold a reading of the quantities missed (`check_read`, with its `missing`), and
  `"check": "report"` records the six values alone;
- for a run that others start from, each such case's start days in the study against the window the gate read:
  the cases start where they agree. Where they differ, since the study's days change by a commit, or where the run
  stands short of equilibrium at its longest and the decisions leave it undeclared (`declared_short`), the cases that
  start from it are held, with every case that starts from one of those; the chain goes on with the runs that
  start elsewhere and ends with that code;
- before each run or continuation the load and the free disk: it waits while the load stands above the plan's
  ceiling and stops where less than the plan's free space would stay.

With `--after` the chain first waits for another process to end and starts only where that process's exit file holds
one of the codes named and no STOP file stands in the work folder; otherwise it starts nothing.

The work folder holds status.json, which says at any moment what is under way and what each finished run gave,
chain.log with the commands' output, and STOP, a file that ends the chain at the next run's boundary. A signal to
the driver (SIGTERM, SIGHUP, Ctrl-C) ends the command under way and the chain with code 17.

Exit codes: 0 every run finished; 10 the check against the intercomparison missed; 11 a case's start days differ from
the window its source run was read over; 12 a run that others start from stands short of equilibrium at its
longest; 13 the disk would fall under the free space kept; 14 a lab command failed or a run ended short of its
segments; 15 the reader failed; 16 a STOP file (here, or in a run's folder through `worldlab stop`); 17 an error
of this driver or a signal to it; 18 the awaited process gave no leave to start (another code, no exit file, or a
STOP file), so nothing started.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import traceback
from pathlib import Path

CODE = Path(__file__).resolve().parents[2]
for entry in (CODE / 'python', CODE / 'lab'):
    if str(entry) not in sys.path:
        sys.path.insert(0, str(entry))

from worldlab import cm1, cm1_rce_read, jobs          # noqa: E402
from worldlab.roots import root                       # noqa: E402
from worldlab.spec import Library                     # noqa: E402

SCHEMA = 'worldlab.chain/0'
REASONS = {0: 'every run finished', 10: 'the check against the intercomparison missed',
           11: "a case's start days differ from the window its source run was read over",
           12: 'a run that others start from stands short of equilibrium at its longest',
           13: 'the disk would fall under the free space kept', 14: 'a lab command failed or a run ended short of its segments',
           15: 'the reader failed', 16: 'a STOP file', 17: 'an error of the driver or a signal to it',
           18: 'the awaited process gave no leave to start, so nothing started'}
HOLDING = (11, 12)                                   # the codes that hold a run's dependents and let the chain go on
POLL_S = 60.0


class Stop(Exception):
    def __init__(self, code: int, detail: str = ''):
        super().__init__(detail)
        self.code, self.detail = code, detail


def load_plan(path: Path) -> dict:
    """A chain's plan, held to its form: the study, the runs with their planned segments, and the decisions."""
    plan = json.loads(Path(path).read_text())
    if plan.get('schema') != SCHEMA or not isinstance(plan.get('study'), str) or not plan.get('runs'):
        raise ValueError(f'{path}: a plan states schema {SCHEMA!r}, a study and its runs')
    for run in plan['runs']:
        segments = run.get('planned_segments')
        if not isinstance(run.get('name'), str) or isinstance(segments, bool) or not isinstance(segments, int) \
                or segments < 1 or run.get('check') not in (None, 'gate', 'report'):
            raise ValueError(f'{path}: a run states its name, its planned segments and, where it has one, a check of '
                             f'"gate" or "report", where it states {run!r}')
    plan.setdefault('decisions', {})
    for name, default in (('threads', 8), ('more_segments', 6), ('load_ceiling', 20.0), ('free_gb', 100.0)):
        plan.setdefault(name, default)
    for name in ('threads', 'more_segments'):
        if isinstance(plan[name], bool) or not isinstance(plan[name], int) or plan[name] < 1:
            raise ValueError(f'{path}: a plan states {name} as a whole number from 1, where it states {plan[name]!r}')
    for name, found in plan['decisions'].get('check_read', {}).items():
        if not isinstance(found.get('missing'), list) or not found['missing']:
            raise ValueError(f"{path}: a reading of {name}'s missed check names the quantities missed (`missing`)")
    return plan


def dependents_of(library: Library, study: str, name: str) -> list[dict]:
    """The cases of the study that start from the named case's run, each with the days it names."""
    out = []
    for other, item in library.study(study).crm.items():
        source = item.settings.get('ideal', {}).get('start_from')
        if isinstance(source, dict) and source.get('case') == name:
            out.append(dict(name=other, days=[float(d) for d in source['days']]))
    return out


def after_gate(run: dict, done: int, longest: int, gate: dict, dependents: list[dict], decisions: dict,
               more: int = 6) -> tuple:
    """What follows a gate on a run that stands at `done` of its `longest` segments: ('more', target segments), the
    run goes on; ('next', the run's state), the chain goes on; or ('stop', code, detail). `gate` holds whether the run
    counts as in equilibrium, whether the check passes (None where none was made) and the window's days."""
    name, in_equilibrium = run['name'], bool(gate['equilibrium'])
    if not in_equilibrium and done < longest:
        return ('more', min(longest, done + more))
    planned = run['planned_segments']
    state = ('in equilibrium at its planned end' if in_equilibrium and done <= planned else
             'in equilibrium past its planned end' if in_equilibrium else 'short of equilibrium at its longest')
    read = decisions.get('check_read', {}).get(name, {}).get('missing', [])
    if run.get('check') == 'gate' and gate.get('check_passes') is False \
            and not set(gate.get('check_missing') or ['unnamed']) <= set(read):
        return ('stop', 10, f"{name}: missing {gate.get('check_missing')}, where the reading on record covers {read}")
    if dependents:
        if not in_equilibrium and name not in decisions.get('declared_short', {}):
            return ('stop', 12, f"{name} at day {gate['window_days'][1]:g}: {gate.get('failing')}")
        for other in dependents:
            if any(abs(a - b) > 1e-6 for a, b in zip(other['days'], gate['window_days'])):
                return ('stop', 11, f"{other['name']} starts from days {other['days']} of {name}, which was read over "
                                    f"days {gate['window_days']}")
    return ('next', state)


def may_start(code, allowed, stop_stands: bool) -> bool:
    """Whether a chain that waited on another process starts: that process's code is among those named, and no STOP
    file stands."""
    return code in allowed and not stop_stands


def held_by(blocked: dict, source) -> str | None:
    """The run whose stop holds a case that starts from `source`, or None where the case may start."""
    return blocked.get(source) if isinstance(source, str) else None


def _on_signal(signum, frame):
    raise KeyboardInterrupt(f'signal {signal.Signals(signum).name}')


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')


class Chain:
    def __init__(self, plan_path: Path, work: Path):
        self.plan_path, self.work = Path(plan_path).resolve(), Path(work).resolve()
        self.plan = load_plan(self.plan_path)
        self.work.mkdir(parents=True, exist_ok=True)
        self.status_path, self.log_path, self.stop_path = (self.work / n for n in ('status.json', 'chain.log', 'STOP'))
        self.library, self.store = Library(CODE / 'lab'), root('store', CODE / 'lab')
        sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
        checkout = CODE.parent / 'checkout.json'
        self.status = dict(
            pid=os.getpid(), started=None, updated=None, state='starting', current=None, exit=None,
            study=self.plan['study'], plan=self.plan_path.name, decisions=self.plan['decisions'],
            code_commit=json.loads(checkout.read_text())['commit'] if checkout.is_file() else None,
            sha256={'reader': sha(CODE / 'lab' / 'worldlab' / 'cm1_rce_read.py'), 'driver': sha(__file__),
                    'plan': sha(self.plan_path), 'study': sha(CODE / 'lab' / 'studies' / f"{self.plan['study']}.toml")},
            runs={r['name']: dict(state='waiting', planned_segments=r['planned_segments'], gates=[]) for r in self.plan['runs']})
        self.env = dict(os.environ, PYTHONPATH='lab:python', LC_ALL='en_US.UTF-8', OPENBLAS_NUM_THREADS='1')

    def save(self, **changes) -> None:
        self.status.update(changes, updated=now())
        tmp = self.status_path.with_suffix('.tmp')
        tmp.write_text(json.dumps(self.status, indent=1, allow_nan=True) + '\n')
        os.replace(tmp, self.status_path)

    def log(self, text: str) -> None:
        with open(self.log_path, 'a') as f:
            f.write(f'{now()} {text}\n')

    def command(self, *args) -> int:
        """One of the lab's commands, its output appended to the log; its exit status."""
        self.log('$ worldlab ' + ' '.join(args))
        with open(self.log_path, 'a') as f:
            return subprocess.run([sys.executable, '-m', 'worldlab', *args], cwd=CODE, env=self.env, stdout=f,
                                  stderr=subprocess.STDOUT).returncode

    def guard(self, need_bytes: float, name: str, action: str) -> None:
        """Wait while the load stands above the ceiling; stop where the disk would fall under the free space kept."""
        while True:
            if self.stop_path.exists():
                raise Stop(16, "the chain's STOP file")
            load, free = os.getloadavg()[0], shutil.disk_usage(self.store).free
            if free - need_bytes < self.plan['free_gb'] * 1e9:
                raise Stop(13, f'{free / 1e9:.1f} GB free before {name}, which needs about {need_bytes / 1e9:.1f} GB')
            if load <= self.plan['load_ceiling']:
                return
            self.save(state='waiting for the load', current=dict(run=name, action=action, load=load, since=now()))
            time.sleep(POLL_S)

    def measure(self, folder: Path, entry: dict, check: bool) -> dict:
        """The reader's gate on the run's window, kept in the run's entry; the gate as `after_gate` takes it."""
        self.save(current=dict(run=folder.name, action='reading its gate', since=now()))
        try:
            found = cm1_rce_read.gate(folder, check=check)
        except Exception as error:                    # the reader's refusals and any fault in a file
            self.log('reader: ' + traceback.format_exc())
            raise Stop(15, f'{type(error).__name__}: {error}') from None
        v, w = found['values'], found['window']
        days = [w['start_s'] / 86400.0, w['end_s'] / 86400.0]
        kept = dict(at=now(), segments=entry['segments_done'], window_days=days, amended=found.get('amended'),
                    equilibrium=found['equilibrium']['counts'], failing=found['equilibrium']['failing'],
                    criterion={k: p['value'] for k, p in found['equilibrium']['parts'].items()},
                    readings={k: v[k] for k in (
                        'longwave_cloud_effect_w_m2', 'shortwave_cloud_effect_w_m2', 'net_cloud_effect_w_m2',
                        'cold_ice_path_g_m2', 'peak_cloudy_share', 'rain_mm_day', 'rain_sampled_mm_day',
                        'precipitable_water_kg_m2', 'outgoing_infrared_w_m2', 'flux_residual_w_m2',
                        'layers_above_the_top_w_m2', 'column_storage_w_m2', 'storage_under_the_cloud_top_w_m2')})
        if check:
            kept['earth_check'] = found['earth_check']
        entry['gates'].append(kept)
        self.log(f"gate {folder.name}: window {days}, equilibrium {kept['equilibrium']}, failing {kept['failing']}"
                 + (f", check passes {found['earth_check']['passes']}, missing {found['earth_check']['missing']}"
                    if check else ''))
        return dict(equilibrium=kept['equilibrium'], failing=kept['failing'], window_days=days,
                    check_passes=found['earth_check']['passes'] if check else None,
                    check_missing=found['earth_check']['missing'] if check else None)

    def one(self, run: dict) -> None:
        name, study, entry = run['name'], self.plan['study'], self.status['runs'][run['name']]
        self.save(state='running', current=dict(run=name, action='writing its case', since=now()))
        if self.command('case', study, name) != 0:
            raise Stop(14, f'worldlab case {name}')
        keyed = cm1.case_key(self.library, study, name, store=self.store)
        v = keyed['values']
        folder = jobs.folder(self.store, keyed['key'])
        longest = int(round(v['length_s'] / v['run']['segment_s']))
        need = jobs.estimate(cm1.checked(self.store / 'cases' / f"cm1-{keyed['key'][:16]}"))['disk_bytes']
        entry.update(key=keyed['key'][:16], run_folder=f'runs/{folder.name}', longest_segments=longest,
                     gravity_m_s2=v['gravity_m_s2'], scheme=v['settings']['physics']['microphysics'])
        record = lambda: (json.loads((folder / jobs.RECORD).read_text()) if (folder / jobs.RECORD).is_file()
                          else dict(segments=[], state='no run yet'))

        def advance(target: int, action: str) -> None:
            done = len(record()['segments'])
            if done < target:
                self.guard(need, name, action)
                entry['state'] = action
                self.save(state='running', current=dict(run=name, action=action, from_segment=done, to_segment=target,
                                                        since=now()))
                code = self.command('run', study, name, '--threads', str(self.plan['threads']), '--segments',
                                    str(target - done))
                found = record()
                stopped = found.get('state') == 'stopped' or (folder / jobs.STOP).exists()
                if code != 0 or len(found['segments']) < target or stopped:
                    entry.update(state='stopped' if stopped else 'failed', segments_done=len(found['segments']))
                    raise Stop(16 if stopped else 14,
                               f"worldlab run {name}: exit {code}, state {found.get('state')!r}, "
                               f"{len(found['segments'])} of {target} segments")
            segments = record()['segments']
            wall, days = sum(s['wall_s'] for s in segments), segments[-1]['end_s'] / 86400.0
            entry.update(segments_done=len(segments), days_reached=days, wall_s=round(wall, 1),
                         wall_hours=round(wall / 3600.0, 3), wall_s_per_model_day=round(wall / days, 2))
            self.save()

        dependents = dependents_of(self.library, study, name)
        advance(min(run['planned_segments'], longest), 'running to its planned end')
        while True:
            gate = self.measure(folder, entry, run.get('check') is not None)
            step = after_gate(run, entry['segments_done'], longest, gate, dependents, self.plan['decisions'],
                              self.plan['more_segments'])
            if step[0] != 'more':
                break
            advance(step[1], 'going on, short of equilibrium')
        if step[0] == 'stop':
            entry['state'] = ('holds the cases that start from it' if step[1] in HOLDING else 'stopped the chain') \
                + f': {step[2]}'
            self.save()
            raise Stop(step[1], step[2])
        entry['state'] = step[1]
        if run.get('check') == 'gate' and gate['check_passes'] is False:
            entry['check'] = dict(missing=gate['check_missing'], read=self.plan['decisions']['check_read'][name])
        self.save()

    def run(self) -> int:
        self.save(started=now(), state='running')
        self.log(f"chain started, pid {os.getpid()}, code {self.status['code_commit']}, plan {self.plan_path.name}")
        code, detail, blocked = 0, '', {}             # blocked: each run whose dependents are held, with its holder
        try:
            for run in self.plan['runs']:
                if self.stop_path.exists():
                    raise Stop(16, "the chain's STOP file")
                name = run['name']
                source = cm1.values(self.library, self.plan['study'], name)['settings']['ideal']['start_from']
                holder = held_by(blocked, source.get('case') if isinstance(source, dict) else None)
                if holder is not None:
                    blocked[name] = holder
                    self.status['runs'][name]['state'] = f'held: its start waits on {holder}'
                    self.log(f'{name} is held: its start waits on {holder}')
                    self.save()
                    continue
                try:
                    self.one(run)
                except Stop as stop:
                    if stop.code not in HOLDING:
                        raise
                    blocked[name] = name
                    self.log(f'{name} holds the cases that start from it: {stop.code} {stop.detail}')
                    if code == 0:
                        code, detail = stop.code, stop.detail
        except Stop as stop:
            code, detail = stop.code, stop.detail
        except BaseException as error:                # a fault of the driver itself, a signal among them
            code, detail = 17, f'{type(error).__name__}: {error}'
            self.log('driver: ' + traceback.format_exc())
        return self.end(code, detail)

    def end(self, code: int, detail: str) -> int:
        self.save(state='finished' if code == 0 else 'stopped', current=None,
                  exit=dict(code=code, reason=REASONS[code], detail=detail, at=now()))
        self.log(f'chain ended with {code}: {REASONS[code]} {detail}')
        return code

    def wait_for(self, pid: int, exit_file: Path, allowed: set) -> bool:
        """Wait for the process to end, then say whether this chain starts. An exit file that stands while the process
        lives is another run's, and gives no leave."""
        stale = Path(exit_file).exists()
        self.status['awaited'] = dict(pid=pid, code=None)
        if pid < 1 or stale:
            self.log(f'the wait on process {pid} is refused: ' + ('its exit file stands already' if stale else 'no such process'))
            return False
        self.save(state='waiting for a process to end', current=dict(pid=pid, exit_file=str(exit_file), since=now(),
                                                                     starts_on=sorted(allowed)))
        while True:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                break
            except PermissionError:
                pass
            time.sleep(POLL_S)
        time.sleep(5.0)                               # the shell that held the process writes its exit file last
        try:
            code = int(Path(exit_file).read_text().split()[0])
        except (OSError, ValueError, IndexError):
            code = None
        self.log(f'the awaited process {pid} ended with {code}')
        self.status['awaited'] = dict(pid=pid, code=code)
        return may_start(code, allowed, self.stop_path.exists())


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    options = {}
    for name in ('--after', '--exit-file', '--start-on'):
        if name in args:
            at = args.index(name)
            options[name] = args[at + 1] if at + 1 < len(args) else None
            del args[at:at + 2]
    show = '--plan' in args
    args = [a for a in args if a != '--plan']
    try:
        after = None if '--after' not in options else int(options['--after'])
        allowed = {int(c) for c in (options.get('--start-on') or '0').split(',')}
    except (TypeError, ValueError):
        after, allowed, args = None, set(), []
    if len(args) != 2 or None in options.values() or (after is None) != ('--exit-file' not in options) \
            or ('--start-on' in options and after is None):
        print(__doc__.split('\n\n')[1], file=sys.stderr)
        return 2
    chain = Chain(Path(args[0]), Path(args[1]))
    if show:
        for run in chain.plan['runs']:
            v = cm1.values(chain.library, chain.plan['study'], run['name'])
            print(run['name'], run['planned_segments'], int(round(v['length_s'] / v['run']['segment_s'])), run.get('check'),
                  v['settings']['ideal']['start_from'], dependents_of(chain.library, chain.plan['study'], run['name']))
        print(chain.status['code_commit'], chain.status['sha256'], chain.plan['decisions'])
        return 0
    for number in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(number, _on_signal)
    try:
        if after is not None and not chain.wait_for(after, Path(options['--exit-file']), allowed):
            return chain.end(18, f"the awaited process's code was {chain.status['awaited']['code']}"
                                 + (', and a STOP file stands' if chain.stop_path.exists() else ''))
    except BaseException as error:                    # a signal or a fault while it waited
        chain.log('driver: ' + traceback.format_exc())
        return chain.end(17, f'{type(error).__name__}: {error}')
    return chain.run()


if __name__ == '__main__':
    sys.exit(main())
