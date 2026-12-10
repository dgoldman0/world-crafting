"""Tests of the curved-air ledger as a product of the lab (worldlab/curved_air.py): the plan a world and a scenario
of the lab give, what the plan refuses, the key, a product found and checked in a store, and the terms the writer
takes on a run's levels, on small cases that run anywhere; a stand-in product holds the ledger in the tools' tree,
and the build's filing is run with the tools' computations stubbed.
"""
import copy
import json
import shutil

import numpy as np
import pytest

from climate.gcm import levels as lv
from climate.gcm import twilight as tw
from worldlab import curved_air as ca
from worldlab import derive, exoplasim as ex, stages
from worldlab.data import DataError
from worldlab.spec import LAB, Library, SpecError

LIB = Library()
MOON, OPEN_MOON = LIB.world('moon'), LIB.scenario('moon/open-moon')
DEFAULTS = LIB.defaults('exoplasim/defaults')
FIFTEEN = {**DEFAULTS, 'levels': {**lv.TERLUNA_OPEN_MOON_LEVELS,
                                  'interfaces_m': list(lv.TERLUNA_OPEN_MOON_LEVELS['interfaces_m'])}}
TS = 301.0                                     # the ground temperature of the ledger the Open Moon's runs read


def test_the_open_moons_plan_is_the_design_column_from_the_labs_world():
    """The lab's description of the Moon and of the Open Moon gives the column that the tools' design_column builds
    at 301.0 K, with the case at 298 K read in the tree and the case at 308 K the lab's to solve."""
    from atmosphere.radiative_convective import thermodynamics as th
    plan = ca.plan(MOON, OPEN_MOON, TS)
    assert plan.column == tw.design_column(TS) and plan.column.planet == th.MOON
    assert (plan.world, plan.scenario, plan.ts_k) == ('moon', 'moon/open-moon', 301.0)
    (cool, w_cool, where_cool), (warm, w_warm, where_warm) = plan.cases
    assert (cool.name, where_cool) == ('moon_1.2atm_titania_stack_ts298', 'tree')
    assert (warm.name, where_warm) == ('moon_1.2atm_titania_stack_ts308', 'solve')
    assert (w_cool, w_warm) == pytest.approx((0.7, 0.3)) and plan.to_solve == (warm,)
    assert (warm.shield, warm.kzz_scale, warm.co2_ppm, warm.dry_pressure_pa) == ('titania_stack', 36.0, 400.0, 121590.0)
    assert warm.day_days == pytest.approx(29.53059) and warm.surface_temperature_k == 308.0
    # each case is the runner's own definition, the one the tree's cases were solved from
    from atmosphere.middle_atmosphere import run as runner
    assert runner.cases()[cool.name] == cool and runner.cases()[warm.name] == warm
    # without a temperature the ledger stands at the scenario's reference, 295.0 K, between two cases of the tree
    reference = ca.plan(MOON, OPEN_MOON)
    assert reference.ts_k == 295.0 and [where for _, _, where in reference.cases] == ['tree', 'tree']
    assert [w for _, w, _ in reference.cases] == pytest.approx([0.3, 0.7])


def test_the_stored_temperatures_bracket_a_ledgers_and_the_mixing_follows_gravity():
    flat = lambda pairs: [x for pair in pairs for x in pair]
    assert flat(ca.stored_temperatures(301.0)) == pytest.approx([298.0, 0.7, 308.0, 0.3])
    assert ca.stored_temperatures(298.0) == ((298.0, 1.0),)
    assert flat(ca.stored_temperatures(283.0)) == pytest.approx([278.0, 0.5, 288.0, 0.5])
    assert ca.mixing_scale(1.6242188765608128) == 36.0 and ca.mixing_scale(9.80665) == 1.0
    assert ca.mixing_scale(3.72) == pytest.approx(6.9)


def test_the_plan_refuses_a_sunlight_an_air_or_a_temperature_the_tools_leave_out():
    star = copy.deepcopy(MOON)
    star['star']['id'] = 'trappist-1'
    with pytest.raises(SpecError, match="sunlight is the Sun's"):
        ca.plan(star, OPEN_MOON, TS)
    named = copy.deepcopy(MOON)
    named['id'] = 'titan'
    with pytest.raises(SpecError, match='waits for the sunlight as an input'):
        ca.plan(named, OPEN_MOON, TS)
    bare = copy.deepcopy(OPEN_MOON)
    bare['sunlight']['filter'] = 'none'
    with pytest.raises(SpecError, match='passes the titania stack'):
        ca.plan(MOON, bare, TS)
    rich = copy.deepcopy(OPEN_MOON)
    rich['air']['o2_partial_pressure_pa'] = 30000.0
    with pytest.raises(SpecError, match="Earth's oxygen pressure and argon share"):
        ca.plan(MOON, rich, TS)
    for ts in (260.0, 310.0):
        with pytest.raises(SpecError, match="beyond the upper-air cases' span"):
            ca.plan(MOON, OPEN_MOON, ts)
    # a case of the tree's name on another planet would read two airs under one name
    heavy = copy.deepcopy(MOON)
    heavy['body']['gm_m3_s2'] = 2.0 * MOON['body']['gm_m3_s2']
    with pytest.raises(SpecError, match='the tree holds a case of that name solved from another definition'):
        ca.plan(heavy, OPEN_MOON, TS)
    # more CO2 is carried into the column and its cases, which take names of their own and are the lab's to solve
    carbon = copy.deepcopy(OPEN_MOON)
    carbon['air']['co2_ppm'] = 800.0
    richer = ca.plan(MOON, carbon, TS)
    assert richer.column.co2_ppm == 800.0 and richer.column.name == 'moon_1.2atm_co2_800_ts301'
    assert [(case.name, case.co2_ppm, where) for case, _, where in richer.cases] == [
        ('moon_1.2atm_co2_800_titania_stack_ts298', 800.0, 'solve'),
        ('moon_1.2atm_co2_800_titania_stack_ts308', 800.0, 'solve')]


def test_the_key_follows_the_plan_and_holds_on_the_same_plan():
    plan = ca.plan(MOON, OPEN_MOON, TS)
    gathered = ca.gather(plan)
    assert ca.key(plan) == stages.key(gathered) == ca.key(ca.plan(MOON, OPEN_MOON, TS))
    assert ca.key(ca.plan(MOON, OPEN_MOON, 300.0)) != ca.key(plan)
    assert gathered['read_set']['planet'] == dict(radius_m=1737400.0, gm_m3_s2=4.902800118e12)
    assert [c['source'] for c in gathered['read_set']['upper_air']] == ['tree', 'solve']
    assert 'python/climate/gcm/twilight.py' in gathered['producer']
    assert 'lab/worldlab/curved_air.py' not in gathered['producer']          # the filing module stays out of the key
    # the tree's case that the plan reads is an input by its two files; the case to solve is none
    held = [name for name in gathered['inputs'] if 'moon_1.2atm_titania_stack' in name]
    assert sorted(held) == ['python/atmosphere/middle_atmosphere/results/cases/moon_1.2atm_titania_stack_ts298.json',
                            'python/atmosphere/middle_atmosphere/results/profiles/moon_1.2atm_titania_stack_ts298.csv']
    assert all((LAB.parent / name).is_file() for name in [*gathered['producer'], *gathered['inputs']])


def stand_in(store, plan):
    """A product folder under the plan's key that holds the ledger in the tools' tree, on the design column at 294.9
    K, in the lab's ledger's place: the terms' arithmetic is the same on either."""
    target = ca.folder(store, ca.key(plan))
    target.mkdir(parents=True)
    shutil.copy(tw.OUT, target / ca.LEDGER)
    gathered = ca.gather(plan)
    record = stages.header(ca.SCHEMA, ca.key(plan), producer_=gathered['producer'], inputs=gathered['inputs'],
                           read_set=gathered['read_set'], evidence='a stand-in for a test',
                           files={ca.LEDGER: dict(sha256=stages.sha256_file(target / ca.LEDGER),
                                                  bytes=(target / ca.LEDGER).stat().st_size)})
    stages.write_json(target / ca.RECORD, record)
    return target


def test_a_product_is_found_by_its_key_and_checked_against_its_record(tmp_path):
    plan = ca.plan(MOON, OPEN_MOON, TS)
    with pytest.raises(DataError, match='worldlab.curved_air build moon/open-moon --ts 301'):
        ca.find(tmp_path, MOON, OPEN_MOON, TS)
    target = stand_in(tmp_path, plan)
    assert ca.find(tmp_path, MOON, OPEN_MOON, TS) == target == ca.checked(target, ca.key(plan))
    assert ca.show(tmp_path, MOON, OPEN_MOON, TS)['stands'] and not ca.show(tmp_path, MOON, OPEN_MOON, 300.0)['stands']
    with pytest.raises(DataError, match='where its inputs give'):
        ca.checked(target, 'f' * 64)
    with pytest.raises(DataError, match='holds no curved-air ledger'):
        ca.find(tmp_path, MOON, OPEN_MOON, 300.0)                           # another temperature, another product
    with (target / ca.LEDGER).open('a') as handle:
        handle.write(' ')
    with pytest.raises(DataError, match='ledger.json is absent or differs from its record'):
        ca.find(tmp_path, MOON, OPEN_MOON, TS)


def test_the_writer_takes_the_ledger_on_the_runs_levels_with_its_slant_factors(tmp_path):
    """The product laid on a run's level set gives the fields of the writer's Ledger: the layers the run holds, the
    half levels the writer checks a calibration against, the full mode's cone in each layer, and the slant factors
    of the product's own column."""
    stand_in(tmp_path, ca.plan(MOON, OPEN_MOON, TS))
    product = json.loads(tw.OUT.read_text())
    level_set = derive.levels(FIFTEEN, MOON, OPEN_MOON)
    ledger = ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS)
    assert isinstance(ledger, ex.Ledger) and len(ledger.layers) == level_set['count'] == 15
    assert ledger.half_levels == tuple(level_set['half_levels'])
    ex.laid_on(ledger.half_levels, level_set, "the ledger's terms")
    assert ledger.slant == tuple(product['magnification'][k] for k in 'abc')
    assert ledger.slant_air == tuple(product['magnification_air'][k] for k in 'abc')
    laid = tw.levels_ledger(tw.OUT, level_set['half_levels'], 'fifteen')
    assert ledger.escape_w_m2 == tw.table_terms(laid, 'full')['escape_w_m2'] and len(ledger.escape_w_m2) == 16
    curved = ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS, mode='curved')
    assert sum(curved.escape_w_m2) < sum(ledger.escape_w_m2) and curved.ground == ledger.ground
    text = ex.twilight_table(ledger, 15)
    assert len(text.splitlines()) == len(ledger.elevation_deg) + 3
    # on the released ten the run reads the product's own layers
    ten = ca.ledger(tmp_path, MOON, OPEN_MOON, DEFAULTS, ts_k=TS)
    assert len(ten.layers) == 10 and np.allclose(ten.half_levels, lv.plasim_half())
    lw = product['longwave']['gcm_layers']
    assert np.allclose(ten.escape_w_m2[:10], np.add(lw['curved'], lw['cone']), atol=5e-5)


def test_a_build_files_the_cases_the_ledger_and_the_record_read_only(tmp_path, monkeypatch):
    """The build's own steps, with the tools' computations stubbed: the solved case and the ledger land in the
    product with a record that names each file's hash, the folder is read-only, the product is found by its key,
    the column builder reads the case from the product, and a second build returns the product as it stands."""
    from illumination.surface_light import model as surface
    monkeypatch.setattr(surface, 'STORED_ELSEWHERE', {})
    monkeypatch.setattr(surface, 'COLUMNS', dict(surface.COLUMNS))
    monkeypatch.delenv(tw.CACHE_VARIABLE, raising=False)
    monkeypatch.setattr(tw, 'PROCESSES', tw.PROCESSES)
    calls = []

    def solve_case(case, out, *, store, processes, log=print):
        calls.append(('case', case.name, processes))
        name = 'moon_1.2atm_titania_stack_ts298'                            # the tree's case stands in for the solve
        for sub, ext in (('profiles', 'csv'), ('cases', 'json')):
            (out / sub).mkdir(parents=True, exist_ok=True)
            shutil.copy(surface.MIDDLE / sub / f'{name}.{ext}', out / sub / f'{case.name}.{ext}')
        return dict(gas_tables='0' * 64, seconds=1.0)

    monkeypatch.setattr(ca, 'solve_case', solve_case)
    for name in ('near_infrared_optics', 'longwave_optics'):
        monkeypatch.setattr(tw, name, lambda column, name=name: calls.append((name, column.name)))
    monkeypatch.setattr(tw, 'fine_inputs', lambda column: ({}, {}))
    monkeypatch.setattr(tw, 'channels', lambda fine: {})
    monkeypatch.setattr(tw, 'sky_batches',
                        lambda ch, solve=False, column=None: calls.append(('sky', solve, column.name)))
    product = json.loads(tw.OUT.read_text())
    monkeypatch.setattr(tw, 'ledger', lambda column: calls.append(('ledger', column.name)) or product)
    target = ca.build(tmp_path, MOON, OPEN_MOON, TS, processes=2, log=lambda *a: None)
    assert [c[0] for c in calls] == ['case', 'near_infrared_optics', 'longwave_optics', 'sky', 'ledger']
    assert calls[0] == ('case', 'moon_1.2atm_titania_stack_ts308', 2) and calls[3] == ('sky', True, 'moon_1.2atm_ts301')
    assert tw.cache_folder() == tmp_path / 'caches' / 'curved-air' and tw.PROCESSES == 2
    assert target == ca.find(tmp_path, MOON, OPEN_MOON, TS) and target.name == ca.key(ca.plan(MOON, OPEN_MOON, TS))[:16]
    record = stages.read_json(target / ca.RECORD)
    assert sorted(record['files']) == ['ledger.json', 'upper_air/cases/moon_1.2atm_titania_stack_ts308.json',
                                       'upper_air/profiles/moon_1.2atm_titania_stack_ts308.csv']
    assert record['schema'] == ca.SCHEMA and record['upstream'] == dict(gas_tables=['0' * 64])
    assert record['read_set'] == ca.read_set(ca.plan(MOON, OPEN_MOON, TS))
    assert 'lab/worldlab/curved_air.py' in record['filed_by']
    assert set(record['solver']) == {'numba', 'llvmlite', 'threads'}
    assert set(record['seconds']) == {'upper_air', 'optics', 'sky', 'ledger', 'processes'}
    lw = product['longwave']
    assert record['summary']['curved_escape_w_m2'] == pytest.approx(lw['olr_w_m2']['sphere'] - lw['olr_w_m2']['flat'],
                                                                    abs=2e-3)       # six-figure fluxes
    assert stages.read_json(target / ca.LEDGER) == product
    assert all(path.stat().st_mode & 0o222 == 0 for path in [target, *target.rglob('*')])
    assert not list(target.parent.glob('.*.partial'))
    # the column builder reads the solved case from the product, and a second build computes nothing
    assert surface.STORED_ELSEWHERE['moon_1.2atm_titania_stack_ts308'][0].parent == target / 'upper_air' / 'profiles'
    assert surface.build(ca.plan(MOON, OPEN_MOON, TS).column)[3]['moon_1.2atm_titania_stack_ts308']
    calls.clear()
    assert ca.build(tmp_path, MOON, OPEN_MOON, TS, processes=2) == target and calls == []
    for path in [target, *target.rglob('*')]:                               # so that pytest clears its folder
        path.chmod(0o755 if path.is_dir() else 0o644)
