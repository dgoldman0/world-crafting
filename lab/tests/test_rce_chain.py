"""The chain of boxes in radiative-convective equilibrium (lab/tools/rce_chain.py): what follows each gate, the plan
of cold-cloud Step 3 with its decisions, and the cases that start from each run."""
import importlib.util
import json

import pytest

from worldlab.spec import LAB, Library

spec = importlib.util.spec_from_file_location('rce_chain', LAB / 'tools' / 'rce_chain.py')
chain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chain)
PLAN = LAB / 'validation' / 'cold_cloud_rce_chain.json'
SETTLED = dict(equilibrium=True, failing=[], window_days=[60.0, 70.0], check_passes=None, check_missing=None)
SHORT = dict(SETTLED, equilibrium=False, failing=['energy_w_m2'])


def test_a_run_short_of_equilibrium_goes_on_to_its_longest_and_a_settled_one_lets_the_chain_go_on():
    run = dict(name='moon_nssl', planned_segments=30)
    assert chain.after_gate(run, 30, 42, SHORT, [], {}) == ('more', 36)
    assert chain.after_gate(run, 40, 42, SHORT, [], {}) == ('more', 42)
    assert chain.after_gate(run, 30, 42, SHORT, [], {}, more=3) == ('more', 33)
    assert chain.after_gate(run, 30, 42, SETTLED, [], {}) == ('next', 'in equilibrium at its planned end')
    assert chain.after_gate(run, 36, 42, SETTLED, [], {}) == ('next', 'in equilibrium past its planned end')
    assert chain.after_gate(run, 42, 42, SHORT, [], {}) == ('next', 'short of equilibrium at its longest')


def test_a_missed_check_stops_the_chain_unless_its_reading_is_on_record():
    run = dict(name='earth_morrison', planned_segments=42, check='gate')
    missed = dict(SETTLED, check_passes=False, check_missing=['peak_temperature_k'])
    assert chain.after_gate(run, 42, 42, missed, [], {})[:2] == ('stop', 10)
    read = dict(check_read=dict(earth_morrison=dict(missing=['peak_temperature_k'], reading='the pair goes on')))
    assert chain.after_gate(run, 42, 42, missed, [], read) == ('next', 'in equilibrium at its planned end')
    # The reading covers the quantities it names: a second miss beside the first stops the chain.
    wider = dict(missed, check_missing=['peak_temperature_k', 'rain_mm_day'])
    assert chain.after_gate(run, 42, 42, wider, [], read)[:2] == ('stop', 10)
    assert chain.after_gate(run, 42, 42, dict(SETTLED, check_passes=True), [], {})[0] == 'next'
    # A reading on record for one run lets no other run's miss through, and a reported check gates nothing.
    assert chain.after_gate(dict(run, name='other'), 42, 42, missed, [], read)[:2] == ('stop', 10)
    assert chain.after_gate(dict(run, check='report'), 42, 42, missed, [], {})[0] == 'next'
    # The run goes on to its longest before its check is weighed.
    assert chain.after_gate(dict(run, planned_segments=30), 30, 42, dict(missed, equilibrium=False), [], {}) == ('more', 36)


def test_a_case_starts_only_from_the_window_its_source_was_read_over():
    run = dict(name='earth_morrison', planned_segments=42)
    agrees, differs = [dict(name='moon_morrison', days=[60.0, 70.0])], [dict(name='moon_morrison', days=[40.0, 50.0])]
    assert chain.after_gate(run, 42, 42, SETTLED, agrees, {}) == ('next', 'in equilibrium at its planned end')
    step = chain.after_gate(run, 42, 42, SETTLED, differs, {})
    assert step[:2] == ('stop', 11) and 'moon_morrison starts from days [40.0, 50.0]' in step[2]
    assert chain.after_gate(run, 42, 42, SHORT, agrees, {})[:2] == ('stop', 12)
    declared = dict(declared_short=dict(earth_morrison=dict(reading='declared')))
    assert chain.after_gate(run, 42, 42, SHORT, agrees, declared) == ('next', 'short of equilibrium at its longest')
    assert chain.after_gate(run, 42, 42, SHORT, differs, declared)[:2] == ('stop', 11)
    # A lunar run that went on past its planned end is read over later days than its sensitivities name.
    moon, later = dict(name='moon_morrison', planned_segments=30), dict(SETTLED, window_days=[300.0, 360.0])
    assert chain.after_gate(moon, 36, 42, later, [dict(name='moon_morrison_open', days=[240.0, 300.0])], {})[:2] == ('stop', 11)


def test_a_chain_that_waited_starts_on_the_codes_named_and_no_stop_file():
    allowed = {0, 10, 11, 12}
    assert all(chain.may_start(code, allowed, False) for code in allowed)
    assert not any(chain.may_start(code, allowed, False) for code in (13, 14, 15, 16, 17, None))
    assert not chain.may_start(0, allowed, True)
    assert sorted(chain.REASONS) == [0, 10, 11, 12, 13, 14, 15, 16, 17, 18]


def test_the_plan_of_cold_cloud_step_3_holds_the_studys_runs_in_order_with_the_decisions_on_record():
    plan = chain.load_plan(PLAN)
    lib = Library()
    assert plan['study'] == 'cold-cloud-rce' and (plan['threads'], plan['more_segments']) == (8, 6)
    assert (plan['load_ceiling'], plan['free_gb']) == (20.0, 100.0)
    assert [r['name'] for r in plan['runs']] == list(lib.study('cold-cloud-rce').crm)
    assert {r['name']: (r['planned_segments'], r.get('check')) for r in plan['runs']} == dict(
        earth_morrison=(42, 'gate'), moon_morrison=(30, None), earth_nssl=(42, 'report'), moon_nssl=(30, None),
        moon_morrison_habit=(18, None), moon_morrison_open=(18, None), moon_morrison_warm_rain=(18, None))
    read = plan['decisions']['check_read']
    assert list(read) == ['earth_morrison'] and (LAB.parent / read['earth_morrison']['record']).is_file()
    assert read['earth_morrison']['missing'] == ['peak_temperature_k']
    assert plan['decisions']['declared_short'] == {}
    # Each run that others start from is read over the days those cases name, at its planned end.
    assert chain.dependents_of(lib, 'cold-cloud-rce', 'earth_morrison') == [dict(name='moon_morrison', days=[60.0, 70.0])]
    assert chain.dependents_of(lib, 'cold-cloud-rce', 'earth_nssl') == [dict(name='moon_nssl', days=[60.0, 70.0])]
    assert chain.dependents_of(lib, 'cold-cloud-rce', 'moon_morrison') == [
        dict(name=n, days=[240.0, 300.0]) for n in ('moon_morrison_habit', 'moon_morrison_open', 'moon_morrison_warm_rain')]
    assert chain.dependents_of(lib, 'cold-cloud-rce', 'moon_nssl') == []
    from worldlab import cm1
    for r in plan['runs']:
        v = cm1.values(lib, 'cold-cloud-rce', r['name'])
        longest, days = round(v['length_s'] / v['run']['segment_s']), r['planned_segments'] * v['run']['segment_s'] / 86400.0
        assert r['planned_segments'] <= longest
        for other in chain.dependents_of(lib, 'cold-cloud-rce', r['name']):
            assert other['days'][1] == days and other['days'][0] == days - (10.0 if v['gravity_m_s2'] == 9.81 else 60.0)


def test_the_controls_plan_holds_its_one_run_read_as_the_earth_sides_are():
    plan = chain.load_plan(LAB / 'validation' / 'cold_cloud_rce_control_chain.json')
    assert plan['study'] == 'cold-cloud-rce-control' and plan['decisions'] == {}
    assert plan['runs'] == [dict(name='earth_air_morrison', planned_segments=42, check='report')]
    assert list(Library().study('cold-cloud-rce-control').crm) == ['earth_air_morrison']
    assert chain.dependents_of(Library(), 'cold-cloud-rce-control', 'earth_air_morrison') == []


@pytest.mark.parametrize('change', [dict(schema='x'), dict(runs=[]), dict(runs=[dict(name='a', planned_segments=0)]),
                                    dict(runs=[dict(name='a', planned_segments=3, check='pass')]),
                                    dict(more_segments=0), dict(threads=True),
                                    dict(decisions=dict(check_read=dict(a=dict(reading='read'))))])
def test_a_plan_out_of_form_is_refused(tmp_path, change):
    path = tmp_path / 'plan.json'
    path.write_text(json.dumps({**json.loads(PLAN.read_text()), **change}))
    with pytest.raises(ValueError, match='a plan states|a run states|names the quantities missed'):
        chain.load_plan(path)


class _Stub(chain.Chain):
    """A chain whose commands write a run's record in place of CM1, and whose gates are told beforehand."""

    def __init__(self, tmp_path, runs, gates, sources, decisions=None, fail=None):
        self.plan = dict(study='s', runs=runs, decisions=decisions or {}, threads=8, more_segments=6, load_ceiling=1e9,
                         free_gb=0.0)
        tmp_path.mkdir(parents=True, exist_ok=True)
        self.work, self.store, self.library = tmp_path, tmp_path, None
        self.status_path, self.log_path, self.stop_path = (tmp_path / n for n in ('status.json', 'chain.log', 'STOP'))
        self.status = dict(code_commit=None, runs={r['name']: dict(state='waiting', planned_segments=r['planned_segments'],
                                                                   gates=[]) for r in runs})
        self.plan_path, self.commands, self.gates, self.sources, self.fail = tmp_path / 'plan.json', [], gates, sources, fail

    def folder(self, name):
        return self.store / 'runs' / f'cm1-{name}'

    def command(self, *args):
        self.commands.append(args)
        if args[0] == 'run':
            if self.fail == args[2]:
                return 2
            path = self.folder(args[2]) / 'run.json'
            path.parent.mkdir(parents=True, exist_ok=True)
            record = json.loads(path.read_text()) if path.exists() else dict(segments=[])
            n = len(record['segments'])
            record['segments'] += [dict(end_s=864000.0 * (k + 1), wall_s=10.0) for k in range(n, n + int(args[-1]))]
            path.write_text(json.dumps(record))
        return 0

    def measure(self, folder, entry, check):
        gate = dict(self.gates[folder.name[4:]].pop(0))
        gate.setdefault('window_days', [entry['days_reached'] - 60.0, entry['days_reached']])
        return dict(dict(failing=[], check_passes=None, check_missing=None), **gate)


@pytest.fixture
def stubbed(monkeypatch):
    def make(tmp_path, runs, gates, sources, **more):
        stub = _Stub(tmp_path, runs, gates, sources, **more)
        values = lambda library, study, name: dict(length_s=42 * 864000.0, run=dict(segment_s=864000.0), gravity_m_s2=1.62,
                                                   settings=dict(physics=dict(microphysics='morrison'),
                                                                 ideal=dict(start_from=sources.get(name, 'sounding'))))
        monkeypatch.setattr(chain.cm1, 'values', values)
        monkeypatch.setattr(chain.cm1, 'case_key', lambda library, study, name, store: dict(key=name, values=values(0, 0, name)))
        monkeypatch.setattr(chain.cm1, 'checked', lambda folder: {})
        monkeypatch.setattr(chain.jobs, 'folder', lambda store, key: stub.folder(key))
        monkeypatch.setattr(chain.jobs, 'estimate', lambda case: dict(disk_bytes=0.0))
        monkeypatch.setattr(chain, 'dependents_of', lambda library, study, name: [
            dict(name=n, days=s['days']) for n, s in sources.items() if isinstance(s, dict) and s['case'] == name])
        return stub
    return make


def test_the_chain_runs_what_is_left_of_each_run_goes_on_where_short_and_holds_what_starts_from_a_moved_window(tmp_path, stubbed):
    """A run complete in the store starts nothing; a run short of equilibrium at its planned end goes on by six
    segments; its window has then moved, so the case that starts from it is held while a run that starts elsewhere
    goes on; and the chain ends with code 11."""
    runs = [dict(name='a', planned_segments=30), dict(name='b', planned_segments=30), dict(name='c', planned_segments=18),
            dict(name='d', planned_segments=18)]
    sources = dict(c=dict(case='b', days=[240.0, 300.0]), d=dict(case='a', days=[240.0, 300.0]))
    gates = dict(a=[dict(equilibrium=True)], b=[dict(equilibrium=False, failing=['energy_w_m2']), dict(equilibrium=True)],
                 d=[dict(equilibrium=True)])
    stub = stubbed(tmp_path, runs, gates, sources)
    stub.command('run', 's', 'a', '--threads', '8', '--segments', '30')          # a stands complete beforehand
    stub.commands.clear()
    assert stub.run() == 11
    assert [c for c in stub.commands if c[0] == 'run'] == [
        ('run', 's', 'b', '--threads', '8', '--segments', '30'), ('run', 's', 'b', '--threads', '8', '--segments', '6'),
        ('run', 's', 'd', '--threads', '8', '--segments', '18')]
    found = json.loads(stub.status_path.read_text())
    states = {name: entry['state'] for name, entry in found['runs'].items()}
    assert states['a'] == 'in equilibrium at its planned end' and states['d'] == 'in equilibrium at its planned end'
    assert states['b'].startswith('holds the cases that start from it: c starts from days [240.0, 300.0] of b')
    assert states['c'] == 'held: its start waits on b' and ('case', 's', 'c') not in stub.commands
    assert found['runs']['b']['segments_done'] == 36 and found['runs']['b']['wall_s'] == 360.0
    assert found['exit']['code'] == 11 and found['state'] == 'stopped' and found['current'] is None


def test_a_missed_check_a_failed_command_and_a_stop_file_end_the_chain_with_their_codes(tmp_path, stubbed):
    runs = [dict(name='a', planned_segments=30, check='gate'), dict(name='b', planned_segments=30)]
    missed = dict(equilibrium=True, check_passes=False, check_missing=['rain_mm_day'])
    stub = stubbed(tmp_path / 'check', runs, dict(a=[dict(missed)]), {})
    assert stub.run() == 10 and not any(c[2] == 'b' for c in stub.commands)
    read = dict(check_read=dict(a=dict(missing=['rain_mm_day'])))
    stub = stubbed(tmp_path / 'read', runs, dict(a=[dict(missed)], b=[dict(equilibrium=True)]), {}, decisions=read)
    assert stub.run() == 0 and json.loads(stub.status_path.read_text())['runs']['a']['check']['missing'] == ['rain_mm_day']
    stub = stubbed(tmp_path / 'fail', runs, dict(a=[dict(equilibrium=True)]), {}, fail='a')
    assert stub.run() == 14 and json.loads(stub.status_path.read_text())['runs']['a']['state'] == 'failed'
    stub = stubbed(tmp_path / 'stop', runs, dict(a=[dict(equilibrium=True)]), {})
    stub.stop_path.write_text('')
    assert stub.run() == 16 and stub.commands == []
    assert chain.held_by(dict(b='b'), 'b') == 'b' and chain.held_by(dict(b='b'), 'a') is None and chain.held_by({}, None) is None
