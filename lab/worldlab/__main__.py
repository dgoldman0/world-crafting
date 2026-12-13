"""The lab's commands for CM1's cases, the site boxes of the thin path of plan stages 3, 4, 6 and 7 and the idealized
cases beside them, the ridge (lab/design/terrain.md) and the box in radiative-convective equilibrium
(lab/design/cold_cloud_step3.md):

    PYTHONPATH=lab:python <env>/bin/python -m worldlab build <study> <case>       # the case's CM1 build, in the store
    PYTHONPATH=lab:python <env>/bin/python -m worldlab case <study> <case>        # its case's folder, from its forcing
    PYTHONPATH=lab:python <env>/bin/python -m worldlab plan <study>               # its boxes: keys, cost, checks
    PYTHONPATH=lab:python <env>/bin/python -m worldlab run <study> <case> --segments 1      # a model day; again resumes
    PYTHONPATH=lab:python <env>/bin/python -m worldlab status <study> <case>
    PYTHONPATH=lab:python <env>/bin/python -m worldlab stop <study> <case>        # after the segment under way
    PYTHONPATH=lab:python <env>/bin/python -m worldlab read <study> <case> 2 4    # a forced box's rain and ascent
                                                                                  # over solar days 2-4

<env> is the lab's Python environment (lab/local.toml, [roots] env), which holds netCDF4 for the forcing. `case` and
`run` take `--override ID=justification` for a registry entry that stops the case, recorded with it.

The gas tables of the reference radiation, a standing product of the toolkit (lab/worldlab/gas_tables.py):

    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables                     # the key, the range, the cost
    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build [--nodes every] [--processes N] [--adopt FOLDER]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import cm1, cm1_builds, cm1_read, jobs, registry
from .data import DataError
from .roots import root
from .spec import Library, SpecError


def _store() -> Path:
    store = root('store', allow_empty=True)
    if store is None:
        raise DataError("the lab's store is absent: lab/local.toml's [roots] store, or $WORLDLAB_STORE")
    return store


def _overrides(items) -> dict:
    out = {}
    for item in items or []:
        name, sep, why = item.partition('=')
        if not sep or not why.strip():
            raise SpecError(f'an override reads ID=justification, where it is {item!r}')
        out[name.strip()] = why.strip()
    return out


def _gb(n: float) -> str:
    return f'{n / 1e9:.1f} GB'


def build(args) -> int:
    v = cm1.values(Library(), args.study, args.case)
    path = cm1_builds.build(v['settings'], store=_store(), macros=v['macros'], jobs=args.jobs)
    record = cm1_builds.record(path)
    print(f"{path}: {record['inputs']['flags']}, macros {record['inputs']['macros'] or 'none'}, compiled in "
          f"{record['seconds']} s; sources {record['sources']['digest'][:16]}")
    return 0


def case(args) -> int:
    path = cm1.write_case(Library(), args.study, args.case, store=_store(), overrides=_overrides(args.override))
    found = cm1.checked(path)
    checks = found['header']['registry']
    print(f"{args.study}:{args.case}: {path}")
    print(f"  key {found['header']['key'][:16]}; warnings {[w['id'] for w in checks['warnings']] or 'none'}; "
          f"overridden {[o['id'] for o in checks['overridden']] or 'none'}")
    return 0


def plan(args) -> int:
    library, store = Library(), _store()
    study = library.study(args.study)
    total_h, total_disk = 0.0, 0.0
    for name in study.crm:
        line = [f'{args.study}:{name}']
        try:
            v = cm1.values(library, args.study, name)
        except (SpecError, DataError) as error:
            print(f'{line[0]}: refused: {error}')
            continue
        s = v['settings']
        g = s['columns']
        ideal = s['kind'] in cm1.IDEAL_KINDS
        times = v['run'] if ideal else s['unscaled']      # an idealized case states its own intervals
        est = jobs.estimate_for(g['nx'], g['ny'], len(v['zw']) - 1, v['scaled']['time_step_s'], v['length_s'],
                                float(times['output_s']), v['restart_s'],
                                diagnostics_s=float(times['diagnostics_s']),
                                keep_restarts=int(s.get('keep_restarts') or 0))
        if ideal:                                         # an idealized case, at its own measured rate
            own = cm1._ideal(library, args.study, name).estimate(v)
            est['four_thread_hours'] = own['hours']
        total_h += est['four_thread_hours']
        total_disk += est['disk_bytes']
        if s['kind'] == 'rce':
            line.append(f"{s['kind']} at {v['gravity_m_s2']:.4g} m/s2 under {s['physics']['microphysics']}, "
                        f"{v['length_s'] / 86400.0:g} days in {own['steps']} steps of {v['scaled']['time_step_s']:.3g} s, "
                        f"{g['nx']} x {g['ny']} x {len(v['zw']) - 1}; about {own['hours']:.2f} hours ({own['basis']}) "
                        f"and about {_gb(est['disk_bytes'])}")
        elif ideal:
            n = v['numbers']
            line.append(f"{s['kind']} at {v['gravity_m_s2']:.4g} m/s2, N h / U = {n['n_h_over_u']:.3g}, "
                        f"{v['length_s']:g} s in {own['steps']} steps, {g['nx']} x {g['ny']} x {len(v['zw']) - 1}; "
                        f"about {own['hours']:.2f} hours ({own['basis']}) and about {_gb(est['disk_bytes'])}")
        else:
            line.append(f"{s['coupling']['vertical_wind']}, {v['solar_days']:g} solar days, "
                        f"{g['nx']} x {g['ny']} x {len(v['zw']) - 1}; about {est['four_thread_hours']:.1f} "
                        f"four-thread hours and {_gb(est['disk_bytes'])}")
        try:
            a = cm1.assess(library, args.study, name, store=store, overrides=_overrides(args.override))
        except (SpecError, DataError, ValueError) as error:
            line.append(f'waits: {error}')
            print('\n  '.join(line))
            continue
        k = a['keyed']['key']
        from climate.crm import gcm_site as gs
        if not ideal and s['coupling']['vertical_wind'] not in gs.COUPLINGS:
            line.append(f"waits: gcm_site takes the couplings {gs.COUPLINGS}; '{s['coupling']['vertical_wind']}' joins "
                        'with its patch')
        written = (store / 'cases' / f'cm1-{k[:16]}' / 'case.json').is_file()
        built = (cm1_builds.folder(store, a['keyed']['inputs']['build']) / 'build.json').is_file()
        run = jobs.folder(store, k)
        state = jobs.status(run) if (run / jobs.RECORD).exists() else 'no run yet'
        c = a['checks']
        line.append(f"key {k[:16]}; build {a['keyed']['inputs']['build'][:16]} {'built' if built else 'to build'}; "
                    f"case {'written' if written else 'to write'}; {state}")
        line.append(f"registry: warns {[w['id'] for w in c['warnings']] or 'nothing'}; stops "
                    f"{[w['id'] for w in c['stops']] or 'nothing'}"
                    + (f"; overridden {[o['id'] for o in c['overridden']]}" if c['overridden'] else '')
                    + (f"; unevaluated {[u['id'] for u in c['unevaluated']]}" if c['unevaluated'] else ''))
        print('\n  '.join(line))
    print(f'{args.study}: about {total_h:.1f} hours of runs and {_gb(total_disk)} for every case run whole')
    return 0


def run(args) -> int:
    library, store = Library(), _store()
    path = cm1.write_case(library, args.study, args.case, store=store, overrides=_overrides(args.override))
    found = cm1.checked(path)
    build = cm1_builds.folder(store, found['record']['build']['key'])
    if not (build / 'build.json').is_file():
        raise DataError(f'{build}: the case\'s build is absent; `python -m worldlab build {args.study} {args.case}` '
                        'makes it')
    record = jobs.run_case(path, store=store, threads=args.threads, segments=args.segments, hours=args.hours,
                           overrides=_overrides(args.override), keep_restarts=args.keep_restarts, library=library)
    print(jobs.status(jobs.folder(store, record['key'])))
    if record.get('held_back') and record['state'] == 'paused':
        print(f"  held back: {record['held_back'][-1]['reason']}")
    return 0


def _run_folder(args) -> Path:
    """The case's run in the store, found by the case's key as this worktree's specifications and code compute it, as
    `run` finds it; the store's shared index of names, which every worktree's `case` and `run` repoint, is left aside."""
    store = _store()
    key = cm1.case_key(Library(), args.study, args.case, store=store)['key']
    run = jobs.folder(store, key)
    if not (run / jobs.RECORD).is_file():
        raise DataError(f'{args.study}:{args.case} has no run in the store under its key {key[:16]} ({run})')
    return run


def status(args) -> int:
    print(jobs.status(_run_folder(args)))
    return 0


def stop(args) -> int:
    print(jobs.stop(_run_folder(args)))
    return 0


def read(args) -> int:
    item = Library().study(args.study).crm.get(args.case)
    if item is not None and item.settings.get('kind') in cm1.IDEAL_KINDS:
        raise SpecError(f"{args.study}:{args.case}: `read` gives a forced box's rain and ascent by solar day, and a "
                        f"case of kind {item.settings['kind']!r} runs under no solar day")
    print(json.dumps(cm1_read.summary(_run_folder(args), (args.first, args.last)), indent=1))
    return 0


def tables(args) -> int:
    from . import gas_tables                              # the reference radiation's tools load with the command
    store = _store()
    if args.action == 'build':
        gas_tables.build(store, nodes=args.nodes, processes=args.processes, adopt=args.adopt,
                         recompute=args.recompute)
    found = gas_tables.show(store, nodes=args.nodes)
    bounds = found['range']
    print(f"gas tables, the {found['rule']} set of {found['nodes']} nodes: key {found['key'][:16]}, the kernel's table "
          f"{found['table_key']}")
    print(f"  range: {bounds['pressure_pa'][0]:g} to {bounds['pressure_pa'][1]:.4g} Pa, {bounds['temperature_k'][0]:g} "
          f"to {bounds['temperature_k'][1]:g} K, water fraction {bounds['water_fraction'][0]:g} to "
          f"{bounds['water_fraction'][1]:g}" + (f"; left out: {bounds['left_out']['which']}" if 'left_out' in bounds
                                                else ''))
    if found['stands']:
        print(f"  stands in the store: {found['folder']}")
    else:
        cost = found['price']
        print(f"  to build: {cost['nodes']} nodes, about {cost['minutes_on_16']:.0f} minutes on 16 processes and "
              f"{cost['bytes'] / 1e6:.1f} MB ({cost['basis']}); the partial folder holds {found['partial_nodes']}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog='python -m worldlab', description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest='command', required=True)
    for name, fn in (('build', build), ('case', case), ('run', run), ('status', status), ('stop', stop),
                     ('read', read)):
        p = sub.add_parser(name)
        p.add_argument('study')
        p.add_argument('case')
        p.set_defaults(fn=fn)
        if name == 'build':
            p.add_argument('--jobs', type=int, default=4)
        if name in ('case', 'run'):
            p.add_argument('--override', action='append', metavar='ID=JUSTIFICATION')
        if name == 'run':
            p.add_argument('--threads', type=int, default=4)
            p.add_argument('--segments', type=int)
            p.add_argument('--hours', type=float)
            p.add_argument('--keep-restarts', type=int, default=None,
                           help="the newest restart sets kept, the case's keep_restarts where omitted; 0 keeps all")
        if name == 'read':
            p.add_argument('first', type=float)
            p.add_argument('last', type=float)
    p = sub.add_parser('plan')
    p.add_argument('study')
    p.add_argument('--override', action='append', metavar='ID=JUSTIFICATION')
    p.set_defaults(fn=plan)
    p = sub.add_parser('tables')
    p.add_argument('action', nargs='?', choices=('show', 'build'), default='show')
    p.add_argument('--nodes', choices=('routine', 'every'), default='routine')
    p.add_argument('--processes', type=int, help="the build's processes, the budget's threads where omitted")
    p.add_argument('--adopt', type=Path, metavar='FOLDER',
                   help="a table's folder of the kernel's cache, named by its key, whose nodes the build takes")
    p.add_argument('--recompute', type=int, default=16, help='the adopted nodes computed anew as the check')
    p.set_defaults(fn=tables)
    args = parser.parse_args(argv)
    try:
        return args.fn(args)
    except registry.Refused as error:
        print(f'refused: {error}', file=sys.stderr)
        return 3
    except jobs.Interrupted as error:
        print(f'interrupted: {error}; the run resumes from its last segment', file=sys.stderr)
        return 130
    except (SpecError, DataError, jobs.JobError, ValueError) as error:
        print(f'stopped: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
