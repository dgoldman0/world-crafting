"""CM1's idealized ridge case (worldlab.cm1_ridge): its values as they apply under its world and as its twin under
another gravity takes them, the three pairs of the ridge study, the files and entries the writer gives CM1, its
refusals, the registry's checks on what it runs, and a tiny ridge run by the lab's own CM1 build where the store holds
it."""
import json
import math
import shutil
import textwrap

import numpy as np
import pytest

from worldlab import cm1, cm1_builds, cm1_ridge, derive, jobs
from worldlab.roots import root
from worldlab.spec import LAB, Library, SpecError

LIB = Library()
STORE = root('store')
STUDY = 'ridge-similarity'
PAIRS = (('moon_nh05', 'earth_nh05', 0.5), ('moon_nh10', 'earth_nh10', 1.0), ('moon_nh20', 'earth_nh20', 2.0))
HEAD = 'schema = "worldlab.study/0"\nid = "probe"\nscenario = "moon/open-moon"\n'
# A small ridge for the tests: 32 columns of 500 m and 24 levels of 250 m, N = 0.01 per second and U = 2.5 m/s, so
# that the vertical wavelength is 1,571 m, with two segments of ten steps.
SMALL = '''
[crm.ridge]
model = "cm1"
extends = "cm1/defaults"
kind = "ridge"
columns = { nx = 32, ny = 1 }

[crm.ridge.ideal]
gravity_m_s2 = "world"
turbulence = "tke"

[crm.ridge.ideal.ridge]
shape = "witch-of-agnesi"
height_m = 100.0
half_width_m = 800.0

[crm.ridge.ideal.base]
wind_m_s = 2.5
stability_per_s = 0.01
surface_temperature_k = 300.0

[crm.ridge.ideal.grid]
column_m = 500.0
level_m = 250.0
top_m = 6000.0
damping_base_m = 3500.0
damping_rate_per_s = 0.00055
time_step_s = 5.0

[crm.ridge.ideal.run]
length_s = 100.0
segment_s = 50.0
restart_s = 50.0
output_s = 50.0
stats_s = 50.0

[crm.ridge.set]
"physics.microphysics" = "none"
"physics.radiation" = "none"
"physics.surface_layer" = "none"
"physics.pbl" = "none"
'''


def _probe(tmp_path, body) -> Library:
    """A study of the lab's worlds, defaults and registry with the cases of `body`."""
    root_ = tmp_path / 'lab'
    for part in ('worlds', 'configs', 'studies', 'registry', 'data'):
        shutil.copytree(LAB / part, root_ / part)
    (root_ / 'studies' / 'probe.toml').write_text(HEAD + textwrap.dedent(body))
    return Library(root_)


def _flat(tree: dict, prefix: str = '') -> dict:
    out = {}
    for key, value in tree.items():
        out.update(_flat(value, f'{prefix}{key}.') if isinstance(value, dict) else {f'{prefix}{key}': value})
    return out


# The values.

def test_a_ridge_case_states_its_values_as_they_apply_under_its_world():
    v = cm1.values(LIB, STUDY, 'moon_nh05')
    moon = LIB.world('moon')
    assert v['gravity_m_s2'] == derive.gravity(moon) and v['factor'] == 1.0
    ideal = v['settings']['ideal']
    for table, name in cm1_ridge.LENGTHS + cm1_ridge.TIMES + cm1_ridge.RATES + cm1_ridge.KEPT:
        assert v['scaled'][name] == ideal[table][name]
    n = v['numbers']
    assert n['n_h_over_u'] == pytest.approx(0.5) and n['n_a_over_u'] == pytest.approx(10.0)
    assert n['vertical_wavelength_m'] == pytest.approx(2.0 * math.pi * 2.5 / 0.002)
    assert n['isothermal_stability_per_s'] == pytest.approx(derive.gravity(moon) / math.sqrt(1005.7 * 300.0))
    assert v['nz'] == 240 and v['zw'][1] == 125.0 and v['zw'][-1] == 30000.0
    air = derive.mole_fractions(LIB.scenario('moon/open-moon'))
    assert v['macros'] == cm1_builds.world_macros(derive.gravity(moon), air['CO2'], air['O2'])
    assert v['build_gravity_m_s2'] == derive.gravity(moon)
    assert v['surface_pressure_pa'] == LIB.scenario('moon/open-moon')['air']['surface_pressure_pa']
    assert cm1_ridge.estimate(v)['steps'] == 12500


@pytest.mark.parametrize('moon, earth, ratio', PAIRS)
def test_the_twin_scales_lengths_and_times_by_the_gravities_and_keeps_every_number(moon, earth, ratio):
    """Under 9.81 m/s2 each length and time takes g_Moon / 9.81 and each rate its inverse, with the wind and the
    temperature kept, so that each number without dimension is the lunar case's and the two take the same steps."""
    a, b = cm1.values(LIB, STUDY, moon), cm1.values(LIB, STUDY, earth)
    factor = derive.gravity(LIB.world('moon')) / 9.81
    assert b['gravity_m_s2'] == 9.81 and b['factor'] == factor
    for _, name in cm1_ridge.LENGTHS + cm1_ridge.TIMES:
        assert b['scaled'][name] == a['scaled'][name] * factor
    for _, name in cm1_ridge.RATES:
        assert b['scaled'][name] == a['scaled'][name] / factor
    for _, name in cm1_ridge.KEPT:
        assert b['scaled'][name] == a['scaled'][name]
    with_dimension = {'vertical_wavelength_m', 'scale_height_m', 'isothermal_stability_per_s'}
    for name, value in a['numbers'].items():
        if name not in with_dimension:
            assert b['numbers'][name] == pytest.approx(value, rel=1e-12), name
    assert a['numbers']['n_h_over_u'] == pytest.approx(ratio)
    assert b['numbers']['vertical_wavelength_m'] == pytest.approx(a['numbers']['vertical_wavelength_m'] * factor)
    assert cm1_ridge.estimate(a)['steps'] == cm1_ridge.estimate(b)['steps'] and a['nz'] == b['nz']
    assert b['macros']['TERLUNA_G'] == '9.81' and b['build_gravity_m_s2'] == 9.81
    # The pair's settings differ in the twin's gravity alone, and the three lunar cases in the ridge's height alone.
    flat_a, flat_b = _flat(a['settings']), _flat(b['settings'])
    assert {k for k in flat_a if flat_a[k] != flat_b[k]} == {'ideal.gravity_m_s2', 'purpose'}
    first = _flat(cm1.values(LIB, STUDY, 'moon_nh05')['settings'])
    assert {k for k in flat_a if flat_a[k] != first[k]} <= {'ideal.ridge.height_m', 'purpose'}


def test_the_control_differs_from_its_lunar_case_by_one_unit_in_the_last_place_of_the_ground_temperature():
    a, b = cm1.values(LIB, STUDY, 'moon_nh20'), cm1.values(LIB, STUDY, 'moon_nh20_control')
    flat_a, flat_b = _flat(a['settings']), _flat(b['settings'])
    assert {k for k in flat_a if flat_a[k] != flat_b[k]} == {'ideal.base.surface_temperature_k', 'purpose'}
    low, high = np.float32(a['scaled']['surface_temperature_k']), np.float32(b['scaled']['surface_temperature_k'])
    assert high - low == np.spacing(low) and b['gravity_m_s2'] == a['gravity_m_s2']
    assert cm1_ridge.sounding(a).splitlines()[0] != cm1_ridge.sounding(b).splitlines()[0]
    assert cm1.case_key(LIB, STUDY, 'moon_nh20', store=None)['key'] != cm1.case_key(LIB, STUDY, 'moon_nh20_control',
                                                                                    store=None)['key']


# The files and the entries.

@pytest.fixture(scope='module')
def written(tmp_path_factory):
    store = tmp_path_factory.mktemp('store')
    return {name: cm1.checked(cm1.write_case(LIB, STUDY, name, store=store)) | dict(
        folder=cm1.write_case(LIB, STUDY, name, store=store)) for name in ('moon_nh10', 'earth_nh10')}


def test_the_writer_gives_cm1_the_ridge_at_each_column(written):
    case = written['moon_nh10']
    assert sorted(p.name for p in case['folder'].iterdir()) == ['case.json', 'input_sounding', 'namelist.template',
                                                                'perts.dat']
    ground = np.fromfile(case['folder'] / 'perts.dat', dtype='<f4')
    x = (np.arange(500) + 0.5 - 250.0) * 1000.0
    assert ground.size == 500 and np.allclose(ground, 1250.0 / (1.0 + (x / 12500.0) ** 2), rtol=1e-6)
    assert np.array_equal(ground, ground[::-1]) and ground[249] == ground.max() and ground[0] < 0.01 * ground.max()
    record = case['record']
    assert record['terrain']['crest_m'] == pytest.approx(1250.0 / (1.0 + 0.04 ** 2), rel=1e-6)
    twin = np.fromfile(written['earth_nh10']['folder'] / 'perts.dat', dtype='<f4')
    assert np.allclose(twin, ground * derive.gravity(LIB.world('moon')) / 9.81, rtol=1e-6)


def test_the_sounding_holds_a_constant_stability_and_wind_from_the_ground_to_above_the_top(written):
    for name, gravity in (('moon_nh10', derive.gravity(LIB.world('moon'))), ('earth_nh10', 9.81)):
        case = written[name]
        scaled = case['record']['values']['scaled']
        rows = (case['folder'] / 'input_sounding').read_text().splitlines()
        pressure, theta0, vapour = (float(x) for x in rows[0].split())
        assert pressure == pytest.approx(1215.9) and vapour == 0.0
        assert theta0 == pytest.approx(300.0 * (1000.0 / 1215.9) ** (287.04 / 1005.7), abs=1e-6)
        table = np.array([[float(x) for x in row.split()] for row in rows[1:]])
        z, theta = table[:, 0], table[:, 1]
        assert z[0] == pytest.approx(0.5 * scaled['level_m']) and z[-1] > scaled['top_m'] and len(z) == 2 * 240 + 2
        assert np.allclose(np.log(theta / theta0) * gravity / z, scaled['stability_per_s'] ** 2, rtol=2e-4)
        assert np.all(table[:, 2] == 0.0) and np.all(table[:, 3] == 2.5) and np.all(table[:, 4] == 0.0)
    # The potential temperature at each level of the twin is the lunar case's: N^2 z / g is a number of the pair.
    moon, earth = ([row.split()[1] for row in (written[n]['folder'] / 'input_sounding').read_text().splitlines()]
                   for n in ('moon_nh10', 'earth_nh10'))
    assert np.allclose(np.array(moon, float), np.array(earth, float), atol=2e-6)


def test_the_namelist_is_cm1s_mountain_wave_case_with_the_cases_entries(written):
    case = written['earth_nh10']
    scaled = case['record']['values']['scaled']
    found = cm1.entries_of((case['folder'] / 'namelist.template').read_text())
    expected = dict(param0=dict(nx='500', ny='1', nz='240', terrain_flag='.true.'),
                    param2=dict(cm1setup='1', sgsmodel='1', tconfig='2', adapt_dt='0', imoist='0', ipbl='0', irdamp='1',
                                hrdamp='0', psolver='3', icor='0', lspgrad='0', wbc='2', ebc='2', sbc='1', nbc='1',
                                bbc='1', tbc='1', irbc='4', isnd='7', itern='4', iinit='0', irandp='0', iorigin='2'),
                    param6=dict(stretch_z='0'), param11=dict(radopt='0'),
                    param12=dict(isfcflx='0', sfcmodel='0', oceanmodel='0', ramp_sgs='0'),
                    param14=dict(dodomaindiag='.false.'),
                    param16=dict(restart_filetype='2', restart_reset_frqtim='.true.'),
                    param9=dict(output_zs='1', output_zh='1', output_thpert='1', output_prspert='1',
                                output_uinterp='1', output_winterp='1', output_interp='0'))
    for section, entries in expected.items():
        for name, value in entries.items():
            assert found[section][name] == value, (section, name)
    for section, name, value in (('param1', 'dx', scaled['column_m']), ('param1', 'dz', scaled['level_m']),
                                 ('param1', 'dtl', scaled['time_step_s']), ('param1', 'timax', scaled['length_s']),
                                 ('param1', 'tapfrq', scaled['output_s']), ('param1', 'rstfrq', scaled['restart_s']),
                                 ('param1', 'statfrq', scaled['stats_s']), ('param3', 'rdalpha',
                                                                           scaled['damping_rate_per_s']),
                                 ('param3', 'zd', scaled['damping_base_m'])):
        assert float(found[section][name]) == value, (section, name)
    assert not {'world_g', 'world_co2', 'world_o2'} & set(found['param3'])       # compiled into the build
    assert found == cm1.entries_of(cm1.set_entries(cm1.template(member=cm1_ridge.TEMPLATE), case['record']['namelist']))


def test_the_case_records_its_key_its_run_and_the_registrys_checks(written, tmp_path):
    moon, earth = written['moon_nh10'], written['earth_nh10']
    assert moon['header']['key'] != earth['header']['key']
    assert moon['record']['build']['key'] != earth['record']['build']['key']       # each gravity its own build
    for case, gravity in ((moon, derive.gravity(LIB.world('moon'))), (earth, 9.81)):
        header, record = case['header'], case['record']
        assert header['schema'] == cm1.SCHEMA and set(header['inputs']) == {'build', 'settings', 'environment'}
        assert set(header['producer']) == {'lab/worldlab/cm1_ridge.py', 'lab/worldlab/cm1.py',
                                           'lab/worldlab/cm1_builds.py', 'lab/worldlab/derive.py',
                                           'lab/worldlab/spec.py', 'lab/worldlab/stages.py'}
        assert set(header['files']) == {'namelist.template', 'input_sounding', 'perts.dat'}
        assert header['registry_context']['q'] == dict(gravity_m_s2=gravity, cm1_build_gravity_departure=0.0,
                                                        cm1_damping_clearance_m=record['values']['scaled'][
                                                            'damping_base_m'] - record['values']['scaled']['height_m'],
                                                        air_majority_gas='N2', air_condensable='H2O',
                                                        air_n2_o2_share=derive.n2_o2_share(
                                                            header['registry_context']['scenario']))
        assert 0.98 < header['registry_context']['q']['air_n2_o2_share'] < 1.0
        checks = header['registry']
        assert checks['stops'] == [] and checks['warnings'] == [] and checks['holding'] == []
        assert sorted(u['id'] for u in checks['unevaluated']) == ['B21', 'B22', 'cm1-soil-day']
        run = record['run']
        assert run['windows'] is None and run['steps'] == 12500 and run['keep_restarts'] == 2
        cm1.check_intervals(run, 'the record')
        assert record['kind'] == 'ridge' and record['grid']['nz'] == 240 and record['grid']['ny'] == 1
        assert record['values']['scaled']['time_step_s'] == run['length_s'] / 12500
        assert jobs.estimate(case, keep_restarts=2)['restarts_kept'] == 2
        assert cm1.recheck(case, entries=LIB.registry())['stops'] == []
    json.dumps(moon['record'], allow_nan=False)
    # The key follows the case's settings: written again it lands on the same folder, and under another store too.
    again = cm1.write_case(LIB, STUDY, 'moon_nh10', store=tmp_path)
    assert again.name == moon['folder'].name and cm1.case_key(LIB, STUDY, 'moon_nh10', store=tmp_path)['key'] == \
        moon['header']['key']


def test_the_namelist_carries_the_gravity_where_the_build_compiles_none_and_b1_stops_the_lunar_case(tmp_path):
    lib = _probe(tmp_path, SMALL + '"world_constants" = "namelist"\n' + '''
        [crm.twin]
        extends = "ridge"
        [crm.twin.set]
        "ideal.gravity_m_s2" = 9.81
        ''')
    v = cm1.values(lib, 'probe', 'ridge')
    air = derive.mole_fractions(lib.scenario('moon/open-moon'))
    assert v['macros'] == {} and v['build_gravity_m_s2'] == 9.81
    assert cm1_ridge.namelist_entries(v)['param3'] == dict(
        rdalpha=0.00055, zd=3500.0, world_g=derive.gravity(lib.world('moon')), world_co2=air['CO2'], world_o2=air['O2'])
    assert [s['id'] for s in cm1.assess(lib, 'probe', 'ridge', store=tmp_path)['checks']['stops']] == ['B1']
    assert cm1.assess(lib, 'probe', 'twin', store=tmp_path)['checks']['stops'] == []


# The refusals.

@pytest.mark.parametrize('change, match', [
    (('"physics.pbl" = "none"\n', ''), 'physics.pbl'),
    (('columns = { nx = 32, ny = 1 }', 'columns = { nx = 32, ny = 2 }'), 'ny = 1'),
    (('columns = { nx = 32, ny = 1 }', 'columns = { nx = 30, ny = 1 }'), 'half-widths'),
    (('damping_base_m = 3500.0', 'damping_base_m = 1500.0'), 'vertical'),
    (('top_m = 6000.0', 'top_m = 4500.0'), 'vertical'),
    (('top_m = 6000.0', 'top_m = 6100.0'), 'whole number of levels'),
    (('output_s = 50.0', 'output_s = 12.5'), 'time steps'),
    (('length_s = 100.0', 'length_s = 125.0'), 'restart'),
    (('turbulence = "tke"', 'turbulence = "smagorinsky"'), 'ideal.turbulence'),
    (('shape = "witch-of-agnesi"', 'shape = "gaussian"'), 'ideal.ridge.shape'),
    (('wind_m_s = 2.5', 'wind_m_s = 0.0'), 'ideal.base.wind_m_s'),
    (('stats_s = 50.0\n', ''), 'ideal.run'),
    (('kind = "ridge"', 'kind = "ridge"\nforcing_run = "terluna-drive:gcm-runs/x"'), 'forcing_run'),
    (('gravity_m_s2 = "world"', 'gravity_m_s2 = "earth"'), 'ideal.gravity_m_s2'),
])
def test_what_the_ridge_writer_cannot_write_is_refused(tmp_path, change, match):
    assert change[0] in SMALL
    with pytest.raises(SpecError, match=match):
        cm1.values(_probe(tmp_path, SMALL.replace(*change)), 'probe', 'ridge')


def test_a_box_and_a_ridge_each_reach_their_own_writer(tmp_path):
    lib = _probe(tmp_path, SMALL)
    assert cm1._ideal(lib, 'probe', 'ridge') is cm1_ridge and cm1._ideal(LIB, 'open-moon-couplings', 'sea_imposed') is None
    with pytest.raises(SpecError, match='holds no CM1 case'):
        cm1.values(lib, 'probe', 'absent')


# The lab's own CM1 build on a small ridge.

def test_the_labs_build_runs_a_small_ridge_from_the_writers_files(tmp_path):
    """Two segments of ten steps over a ridge of 32 columns, on the store's build for the Moon's gravity: CM1 reads the
    ground from perts.dat and the entries the writer gives it, and restarts from the first segment's restart."""
    lib = _probe(tmp_path, SMALL)
    v = cm1.values(lib, 'probe', 'ridge')
    build = None if STORE is None else cm1_builds.folder(STORE, cm1_builds.key(cm1_builds.gather(v['settings'],
                                                                                                 macros=v['macros'])[0]))
    if build is None or not (build / 'build.json').exists():
        pytest.skip("the lab's store holds no build for the case; `python -m worldlab build` makes it")
    store = tmp_path / 'store'
    folder = cm1.write_case(lib, 'probe', 'ridge', store=store)
    record = jobs.run_case(folder, store=store, threads=1, segments=2, build_folder=build, library=lib)
    assert record['state'] == 'complete'
    assert [(s['start_s'], s['end_s'], s['windows']) for s in record['segments']] == [(0.0, 50.0, None),
                                                                                      (50.0, 100.0, None)]
    read = record['segments'][0]['read']['values']
    assert (read['itern'], read['isnd'], read['imoist'], read['terrain_flag']) == ('4', '7', '0', 'T')
    assert float(read['world_g']) == pytest.approx(v['gravity_m_s2'], rel=1e-6)
    run = jobs.folder(store, record['key'])
    log = (run / record['segments'][0]['log']).read_text()
    assert 'Terrain included!' in log
    crest = [float(line.split()[-1]) for line in log.splitlines() if line.strip().startswith('zs at nj/2:')]
    assert max(crest) == pytest.approx(100.0 / (1.0 + (250.0 / 800.0) ** 2), rel=1e-5)
    assert sorted(jobs.restart_sets(run)) == [1, 2]
