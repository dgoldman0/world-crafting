"""Tests of the curved-air ledger as a product of the lab (worldlab/curved_air.py): the plan a world and a scenario
of the lab give, what the plan refuses, the key, a product found and checked in a store, and the terms the writer
takes on a run's levels, on small cases that run anywhere; a stand-in product holds the ledger in the tools' tree,
and the build's filing is run with the tools' computations stubbed. Where the store holds the lab's own product of
the Open Moon at 301.0 K under this code's key, the product and the table the writer forms from it are read against
their record (lab/validation/curved_air_table.json), and where Terluna's checkout stands as well, the table and the
case are set beside Terluna's within the tolerances of lab/validation/curved_air_table_rules.json.
"""
import copy
import hashlib
import json
import shutil

import numpy as np
import pytest

from climate.gcm import levels as lv
from climate.gcm import twilight as tw
from worldlab import curved_air as ca
from worldlab import derive, exoplasim as ex, stages
from worldlab.data import DataError
from worldlab.roots import root
from worldlab.spec import LAB, Library, SpecError

LIB = Library()
MOON, OPEN_MOON = LIB.world('moon'), LIB.scenario('moon/open-moon')
DEFAULTS = LIB.defaults('exoplasim/defaults')
FIFTEEN = {**DEFAULTS, 'levels': {**lv.TERLUNA_OPEN_MOON_LEVELS,
                                  'interfaces_m': list(lv.TERLUNA_OPEN_MOON_LEVELS['interfaces_m'])}}
TS = 301.0                                     # the ground temperature of the ledger the Open Moon's runs read
SLANT_TS = 294.9                               # the column whose slant factors their shortwave calibration holds for
RECORD = LAB / 'validation' / 'curved_air_table.json'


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
    ledger = ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS, slant_ts_k=None)
    with pytest.raises(TypeError, match='slant_ts_k'):                    # every caller states whose slant factors
        ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS)
    assert isinstance(ledger, ex.Ledger) and len(ledger.layers) == level_set['count'] == 15
    assert ledger.half_levels == tuple(level_set['half_levels'])
    ex.laid_on(ledger.half_levels, level_set, "the ledger's terms")
    assert ledger.slant == tuple(product['magnification'][k] for k in 'abc')
    assert ledger.slant_air == tuple(product['magnification_air'][k] for k in 'abc')
    laid = tw.levels_ledger(tw.OUT, level_set['half_levels'], 'fifteen')
    assert ledger.escape_w_m2 == tw.table_terms(laid, 'full')['escape_w_m2'] and len(ledger.escape_w_m2) == 16
    # the slant factors of another column, the one a run's shortwave calibration was fitted with
    other = ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS, slant_ts_k=294.9)
    assert (other.slant, other.slant_air) == tuple(ca.slant_factors(None, MOON, OPEN_MOON, 294.9).values())
    assert other.layers == ledger.layers and other.escape_w_m2 == ledger.escape_w_m2
    curved = ca.ledger(tmp_path, MOON, OPEN_MOON, FIFTEEN, ts_k=TS, slant_ts_k=None, mode='curved')
    assert sum(curved.escape_w_m2) < sum(ledger.escape_w_m2) and curved.ground == ledger.ground
    text = ex.twilight_table(ledger, 15)
    assert len(text.splitlines()) == len(ledger.elevation_deg) + 3
    # on the released ten the run reads the product's own layers
    ten = ca.ledger(tmp_path, MOON, OPEN_MOON, DEFAULTS, ts_k=TS, slant_ts_k=None)
    assert len(ten.layers) == 10 and np.allclose(ten.half_levels, lv.plasim_half())
    lw = product['longwave']['gcm_layers']
    assert np.allclose(ten.escape_w_m2[:10], np.add(lw['curved'], lw['cone']), atol=5e-5)


def test_the_slant_factors_of_a_column_are_the_labs_to_compute(tmp_path):
    """The column at 294.9 K that the lab's description gives returns the slant factors of the ledger in the tools'
    tree, to the six figures a product states, from the column alone; a column on a case the lab solves reads that
    case from its product."""
    found = ca.slant_factors(None, MOON, OPEN_MOON, 294.9)
    product = json.loads(tw.OUT.read_text())
    assert found == dict(slant=tuple(product['magnification'][k] for k in 'abc'),
                         slant_air=tuple(product['magnification_air'][k] for k in 'abc'))
    assert found['slant'] == (0.184013, 0.170061, 0.0135932)
    mu = np.array(ca.SLANT_MU)
    water, air = ca.slant_factor(found['slant'], mu), ca.slant_factor(found['slant_air'], mu)
    assert water[-1] == pytest.approx(1.0, abs=2e-3) and air[-1] == pytest.approx(1.0, abs=2e-3)   # 1 overhead
    assert water[0] == pytest.approx(13.537, abs=1e-3) and air[0] == pytest.approx(7.142, abs=1e-3)   # the horizon
    with pytest.raises(DataError, match='the store is unset'):
        ca.slant_factors(None, MOON, OPEN_MOON, TS)
    with pytest.raises(DataError, match='holds no curved-air ledger'):
        ca.slant_factors(tmp_path, MOON, OPEN_MOON, TS)


def test_two_tables_are_set_beside_each_other_by_the_rules(tmp_path):
    """A ledger beside itself differs in nothing and meets every tolerance; one whose escape by shell is a tenth
    of a per cent larger, whose stated temperatures are a kelvin warmer and whose water path is 2% longer fails
    the escape's, the temperatures' and the slant's and meets the sunlight's."""
    half = derive.levels(FIFTEEN, MOON, OPEN_MOON)['half_levels']
    same = ca.table_differences(tw.OUT, tw.OUT, half)
    assert all(same['within'].values()) and max(same['largest'].values()) == 0.0
    assert same['twilight_dat_sha256']['mine'] == same['twilight_dat_sha256']['theirs']
    assert same['rows'][0] == 'ground' and len(same['rows']) == 16 == len(same['escape']['rows'])
    assert set(same['within']) == {k for k in ca.TOLERANCES if not k.startswith('case_')}
    product = json.loads(tw.OUT.read_text())
    shells = product['longwave']['shells']
    shells['cone'] = [1.001 * x for x in shells['cone']]
    shells['curved'] = [1.001 * x for x in shells['curved']]
    shells['temperature_k'] = [x + 1.0 for x in shells['temperature_k']]
    product['magnification']['a'] *= 1.02
    other = tmp_path / 'other.json'
    other.write_text(json.dumps(product))
    apart = ca.table_differences(other, tw.OUT, half)
    lw = apart['escape']
    assert lw['sum']['mine'] == pytest.approx(1.001 * (lw['sum']['theirs'] - lw['theirs_w_m2'][-1])
                                              + lw['theirs_w_m2'][-1], rel=1e-6)       # six-figure terms
    assert apart['largest']['temperature_k'] == pytest.approx(1.0, abs=1e-9)
    assert lw['sum']['as_applied'] < -0.1                                  # the warmer rows, applied at the cooler
    assert apart['within'] == dict(escape_term_w_m2=False, escape_sum_w_m2=False, sunlight_term_w_m2=True,
                                   sunlight_sum_w_m2=True, net_w_m2=False, shape_share=True, temperature_k=False,
                                   slant_share=False, covered_share=True)
    assert apart['twilight_dat_sha256']['mine'] != apart['twilight_dat_sha256']['theirs']
    assert apart['slant']['slant_air']['relative'] == [0.0] * len(ca.SLANT_MU)
    # the sunlight's side: the curved light by shell half a per cent larger, and the covered sunlight 0.2% larger
    product = json.loads(tw.OUT.read_text())
    product['cm1_term']['shells'] = [[1.005 * x for x in row] for row in product['cm1_term']['shells']]
    product['sunlight']['covered_w_m2'] *= 1.002
    other.write_text(json.dumps(product))
    lit = ca.table_differences(other, tw.OUT, half)
    assert lit['sunlight']['sum']['difference'] > 0.02 and lit['sunlight']['difference_w_m2'][0] == 0.0   # the ground's
    assert 0.004 < lit['largest']['shape_share'] <= 0.005            # the layers' share of the curved light's 0.5%
    assert lit['largest']['covered_share'] == pytest.approx(0.002, rel=1e-6)
    assert lit['within'] == dict(escape_term_w_m2=True, escape_sum_w_m2=True, sunlight_term_w_m2=True,
                                 sunlight_sum_w_m2=False, net_w_m2=False, shape_share=True, temperature_k=True,
                                 slant_share=True, covered_share=False)


def test_two_solves_of_a_case_are_set_beside_each_other_by_the_rules(tmp_path):
    from illumination.surface_light import model as surface
    name = 'moon_1.2atm_titania_stack_ts298'
    same = ca.case_differences(surface.MIDDLE, surface.MIDDLE, name)
    assert all(same['within'].values()) and same['levels'] == 100 and same['levels_above_the_tropopause'] > 50
    for sub in ('profiles', 'cases'):
        (tmp_path / sub).mkdir()
    summary = json.loads((surface.MIDDLE / 'cases' / f'{name}.json').read_text())
    lines = (surface.MIDDLE / 'profiles' / f'{name}.csv').read_text().splitlines()
    head = lines[0].split(',')
    p, t = head.index('p_pa'), head.index('t_k')
    warmed = [lines[0]]
    for line in lines[1:]:
        cells = line.split(',')
        if float(cells[p]) < summary['tropopause_pa']:
            cells[t] = f'{float(cells[t]) + 0.3:.6g}'
        warmed.append(','.join(cells))
    (tmp_path / 'profiles' / 'warmed.csv').write_text('\n'.join(warmed) + '\n')
    (tmp_path / 'cases' / 'warmed.json').write_text(json.dumps(dict(summary, olr=summary['olr'] + 0.01)))
    apart = ca.case_differences(tmp_path, surface.MIDDLE, 'warmed', name)
    assert apart['temperature']['largest_difference_k'] == pytest.approx(0.3, abs=2e-3)
    assert apart['temperature']['largest_below_the_tropopause_k'] == 0.0
    assert apart['within'] == dict(case_temperature_k=False, case_tropopause_share=True, case_tropopause_k=True,
                                   case_water_share=True, case_flux_w_m2=True)
    assert apart['summary']['olr']['difference'] == pytest.approx(0.01)


def test_a_build_files_the_cases_the_ledger_and_the_record_read_only(tmp_path, monkeypatch):
    """The build's own steps, with the tools' computations stubbed: the solved case and the ledger land in the
    product with a record that names each file's hash, the folder is read-only, the product is found by its key,
    the column builder reads the case from the product, and a second build returns the product as it stands."""
    from illumination.surface_light import model as surface
    monkeypatch.setattr(surface, 'STORED_ELSEWHERE', {})
    monkeypatch.setattr(surface, 'COLUMNS', dict(surface.COLUMNS))
    monkeypatch.setenv(tw.CACHE_VARIABLE, str(tmp_path / 'elsewhere'))      # restored once the test ends, as is
    monkeypatch.setenv('NUMBA_NUM_THREADS', '2')                             # the solver's count of threads
    monkeypatch.setattr(tw, 'PROCESSES', tw.PROCESSES)
    monkeypatch.setattr(ca, '_solver_versions', lambda: dict(numba='stub', llvmlite='stub', threads=2))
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


# The lab's own product of the Open Moon, in this machine's store.

def the_product():
    """The store and the folder of the Open Moon's product under this code's key, or a skip where the store is unset
    or holds no product of that key. A product that fails its record's check fails the test."""
    store = root('store')
    if store is None:
        pytest.skip('the store is unset (lab/local.example.toml)')
    try:
        return store, ca.find(store, MOON, OPEN_MOON, TS)
    except DataError as refused:
        if 'holds no curved-air ledger' in str(refused):
            pytest.skip("the store holds no curved-air ledger of the Open Moon at 301.0 K under this code's key")
        raise


@pytest.fixture
def registrations(monkeypatch):
    """The column builder's registrations of cases and columns, restored once a test that reads a product ends."""
    from illumination.surface_light import model as surface
    monkeypatch.setattr(surface, 'STORED_ELSEWHERE', {})
    monkeypatch.setattr(surface, 'COLUMNS', dict(surface.COLUMNS))


def test_the_tolerances_in_the_code_are_the_records():
    assert json.loads(RECORD.read_text())['rules']['tolerances'] == ca.TOLERANCES


def test_the_open_moons_product_and_its_table_stand_as_recorded(registrations):
    """The product that the lab built on 10 December 2026: its files as its record and the validation record state
    them, a ledger of the lab's own column with every sky batch converged, and the table that the writer forms from
    it on the fifteen levels, with the slant factors of the column at 294.9 K, byte for byte the lab's own of
    record."""
    store, target = the_product()
    stated = json.loads(RECORD.read_text())
    record = stages.read_json(target / ca.RECORD)
    if record['key'] != stated['product']['key']:
        pytest.skip('the validation record was read on a product of another key, built by other code')
    assert record['files'] == stated['product']['files'] and record['schema'] == ca.SCHEMA
    assert [c['source'] for c in record['read_set']['upper_air']] == ['tree', 'solve']
    product = stages.read_json(target / ca.LEDGER)
    assert product['schema'] == tw.SCHEMA and product['column_name'] == 'moon_1.2atm_ts301'
    assert product['column']['planet']['radius_m'] == 1737400.0 and product['channels']['orders_converged'] is True
    assert set(product['column']['source']['stored_cases']) == {c['case'] for c in record['read_set']['upper_air']}
    ledger = ca.ledger(store, MOON, OPEN_MOON, FIFTEEN, ts_k=TS, slant_ts_k=SLANT_TS)
    text = ex.twilight_table(ledger, 15)
    written = stated['the_writer']['twilight_dat']['the_labs']
    assert hashlib.sha256(text.encode()).hexdigest() == written['sha256'] and len(text.encode()) == written['bytes']
    assert sum(ledger.escape_w_m2) == pytest.approx(stated['the_table']['escape']['sum']['mine'], rel=1e-6)
    runs = stated['the_writer']['slant_factors']                           # the factors the runs read, as recorded
    assert list(ledger.slant) == runs['slant']['the_runs'] and list(ledger.slant_air) == runs['slant_air']['the_runs']
    assert product['column']['source']['stored_case_tables']['moon_1.2atm_titania_stack_ts308'] == record['files'][
        'upper_air/profiles/moon_1.2atm_titania_stack_ts308.csv']['sha256'][:16]
    own = ca.slant_factors(store, MOON, OPEN_MOON, TS)                     # the product's own column, on its case
    assert own == dict(slant=tuple(product['magnification'][k] for k in 'abc'),
                       slant_air=tuple(product['magnification_air'][k] for k in 'abc'))


def test_the_labs_table_and_case_stand_within_the_rules_beside_terlunas(registrations):
    """The comparison of record, made again where Terluna's checkout stands: each tolerance of the rules holds for
    the table on the fifteen levels and for the upper-air case at 308 K."""
    _, target = the_product()
    terluna = root('terluna')
    theirs = None if terluna is None else terluna / 'climate' / 'results' / 'gcm' / 'twilight_301k.json'
    if theirs is None or not theirs.is_file():
        pytest.skip("Terluna's checkout, with its ledger on the 301.0 K column, is absent (lab/local.example.toml)")
    half = derive.levels(FIFTEEN, MOON, OPEN_MOON)['half_levels']
    table = ca.table_differences(target / ca.LEDGER, theirs, half)
    assert all(table['within'].values()), table['largest']
    assert table['ledger_sha256']['mine'] != table['ledger_sha256']['theirs']      # two files, two calculations
    case = ca.case_differences(target / ca.UPPER_AIR, terluna / 'atmosphere' / 'middle_atmosphere' / 'results',
                               'moon_1.2atm_titania_stack_ts308')
    assert all(case['within'].values()), case['largest']
    stated = json.loads(RECORD.read_text())
    if stated['product']['key'] == stages.read_json(target / ca.RECORD)['key']:
        assert stated['verdict']['table_within'] == table['within']
        assert stated['verdict']['case_within'] == case['within']
