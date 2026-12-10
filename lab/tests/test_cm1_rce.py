"""The writer of CM1's boxes in radiative-convective equilibrium (worldlab.cm1_rce): the analytic sounding, a case's
values and its twin's under another gravity, the start from another case's run, the microphysics' and the ice's
entries, the registry's checks, the case's files and record, and a tiny box run by the lab's own CM1 build where the
store holds it."""
import json
import math
import shutil
import struct
import textwrap

import numpy as np
import pytest

from worldlab import cm1, cm1_builds, cm1_rce, cm1_ridge, derive, jobs, registry
from worldlab.data import DataError
from worldlab.roots import root
from worldlab.spec import LAB, Library, SpecError

LIB = Library()
STORE = root('store')
HEAD = 'schema = "worldlab.study/0"\nid = "probe"\nscenario = "moon/open-moon"\n'
# A pair for the tests: the lunar box on the defaults' grid and its twin under CM1's Earth gravity, each with its own
# intervals and length, and a lunar box that starts from the twin's run.
PAIR = '''
[crm.moon]
model = "cm1"
extends = "cm1/defaults"
kind = "rce"
columns = { nx = 32, ny = 32 }
keep_restarts = 2

[crm.moon.ideal]
gravity_m_s2 = "world"
sea_temperature_k = 300.0
run_days = 300.0
sun = { constant_w_m2 = 551.58, zenith_deg = 42.05 }
start = { profile = "rcemip", surface_vapour_kg_kg = 0.01553 }
start_from = "sounding"

[crm.moon.set]
"unscaled.segment_s" = 864000.0
"unscaled.restart_s" = 864000.0
"unscaled.output_s" = 432000.0
"physics.gust_over_water" = "beljaars"
"physics.rain_fall_law" = "world"

[crm.earth]
extends = "moon"

[crm.earth.set]
"ideal.gravity_m_s2" = 9.81
"ideal.run_days" = 50.0
"unscaled.segment_s" = 144000.0
"unscaled.restart_s" = 144000.0
"unscaled.output_s" = 72000.0
"unscaled.diagnostics_s" = 1800.0
"unscaled.stats_s" = 1800.0
"unscaled.radiation_s" = 300.0

[crm.moon_after]
extends = "moon"

[crm.moon_after.set]
"ideal.start_from" = { case = "earth", days = [40.0, 50.0] }
'''
NSSL = '''
[crm.moon_nssl]
extends = "moon"

[crm.moon_nssl.set]
"physics.microphysics" = "nssl"
"physics.nssl_gravity" = "world"
'''


def _probe(tmp_path, body) -> Library:
    """A study of the lab's worlds, defaults and registry with the cases of `body`."""
    root_ = tmp_path / 'lab'
    for part in ('worlds', 'configs', 'studies', 'registry', 'data'):
        shutil.copytree(LAB / part, root_ / part)
    (root_ / 'studies' / 'probe.toml').write_text(HEAD + textwrap.dedent(body))
    return Library(root_)


@pytest.fixture(scope='module')
def lib(tmp_path_factory):
    return _probe(tmp_path_factory.mktemp('rce'), PAIR + NSSL)


# The analytic sounding.

def test_the_analytic_sounding_is_the_intercomparisons_over_the_cases_surface_pressure():
    """Wing et al. (2018): the virtual temperature falls 6.7 K/km from the sea's to 15 km and stays, the specific
    humidity decays to the tropopause and is 1e-14 above, and the pressure is the hydrostatic one of that virtual
    temperature under CM1's Earth gravity."""
    zeta = np.linspace(0.0, 30000.0, 3001)
    found = cm1_rce.rcemip_profile(zeta, 300.0, 121590.0, 0.01553)
    q = found['qv_kg_kg'] / (1.0 + found['qv_kg_kg'])
    tv = found['temperature_k'] * (1.0 + 0.608 * q)
    assert found['temperature_k'][0] == pytest.approx(300.0) and q[0] == pytest.approx(0.01553)
    assert found['theta_k'][0] == pytest.approx(300.0 * (1.0e5 / 121590.0) ** (287.04 / 1005.7))
    assert tv[1000] == pytest.approx(300.0 * (1.0 + 0.608 * 0.01553) - 67.0)             # at 10 km
    assert np.allclose(tv[1500:], tv[1500]) and tv[1500] == pytest.approx(tv[0] - 100.5)
    assert q[750] == pytest.approx(0.01553 * math.exp(-7500.0 / 4000.0) * math.exp(-1.0))
    assert np.all(q[1501:] == pytest.approx(1.0e-14)) and q[1500] > 1.0e-6
    slope = np.gradient(np.log(found['pressure_pa']), zeta)                              # d ln p / dz = -g / (R Tv)
    assert np.allclose(slope[1:-1], -9.81 / (287.04 * tv[1:-1]), rtol=2.0e-4)
    # At Earth's own surface pressure and the intercomparison's 18.65 g/kg the tropopause stands near 130 hPa.
    earth = cm1_rce.rcemip_profile([15000.0], 300.0, 101480.0, 0.01865)
    assert 12500.0 < earth['pressure_pa'][0] < 13500.0


# The values and the twin.

def test_a_case_takes_the_defaults_at_its_world_and_its_own_intervals_and_days(lib):
    v = cm1.values(lib, 'probe', 'moon')
    assert cm1._ideal(lib, 'probe', 'moon') is cm1_rce and cm1._ideal(lib, 'probe', 'moon') is not cm1_ridge
    assert v['factor'] == 1.0 and v['gravity_m_s2'] == derive.gravity(lib.world('moon'))
    assert v['scaled']['column_target_m'] == pytest.approx(6000.0, rel=1e-4)
    assert v['scaled']['time_step_s'] == pytest.approx(40.0, rel=1e-4)
    assert len(v['zw']) - 1 == 111 and v['zw'][-1] == pytest.approx(150000.0, rel=1e-4)
    assert v['damping_base_m'] == pytest.approx(0.77 * v['zw'][-1])
    assert v['length_s'] == 300.0 * 86400.0 and v['solar_days'] is None
    assert v['run'] == dict(length_s=25920000.0, segment_s=864000.0, restart_s=864000.0, output_s=432000.0,
                            diagnostics_s=10800.0, stats_s=3600.0)
    assert v['macros'] == cm1.values(LIB, 'ridge-similarity', 'moon_nh05')['macros']     # the Moon's own build


def test_the_twin_scales_each_length_and_time_by_the_gravities_and_states_its_own_run(lib):
    """Under 9.81 m/s2 every scaled length and time is the lunar case's times g_moon / 9.81 and the damping rate its
    inverse, the levels' count and their ratios stay, and the intervals in seconds and the days are the twin's own."""
    moon, earth = cm1.values(lib, 'probe', 'moon'), cm1.values(lib, 'probe', 'earth')
    f = derive.gravity(lib.world('moon')) / 9.81
    assert earth['gravity_m_s2'] == 9.81 and earth['factor'] == pytest.approx(f) and f == pytest.approx(0.16557, rel=1e-4)
    for name in ('column_target_m', 'dz0_m', 'z_fine_m', 'dz_max_m', 'ztop_m', 'pbl_length_m', 'time_step_s'):
        assert earth['scaled'][name] == pytest.approx(moon['scaled'][name] * f, rel=1e-12), name
    assert earth['scaled']['rayleigh_rate_per_s'] == pytest.approx(moon['scaled']['rayleigh_rate_per_s'] / f, rel=1e-12)
    assert earth['scaled']['pbl_length_m'] == pytest.approx(75.0, rel=1e-3)             # CM1's own length on Earth
    assert earth['scaled']['rayleigh_rate_per_s'] == pytest.approx(1.0 / 300.0, rel=1e-3)
    assert len(earth['zw']) == len(moon['zw'])
    assert np.allclose(np.asarray(earth['zw']), np.asarray(moon['zw']) * f, rtol=1e-9)
    assert earth['length_s'] == 50.0 * 86400.0 and earth['run']['segment_s'] == 144000.0
    assert earth['macros']['TERLUNA_G'] == '9.81'
    assert earth['macros'] == cm1.values(LIB, 'ridge-similarity', 'earth_nh05')['macros']   # the ridge twins' build
    # The raindrops' limits follow each case's own gravity: Morrison's 300 um under 9.81 m/s2, 2.46 times it on the Moon.
    assert earth['scaled']['breakup_diameter_m'] == pytest.approx(3.0e-4, rel=1e-12)
    assert moon['scaled']['breakup_diameter_m'] == pytest.approx(3.0e-4 * math.sqrt(9.81 / moon['gravity_m_s2']), rel=1e-12)
    assert earth['read_set']['factors']['capillary'] == 1.0 and moon['read_set']['factors']['capillary'] == pytest.approx(2.4576, rel=1e-4)
    # A length the study sets stands at the world as set, and the twin's factor acts on it too.
    wide = _probe(lib.root.parent / 'wide', PAIR.replace('"physics.rain_fall_law" = "world"',
                                                         '"physics.rain_fall_law" = "world"\n'
                                                         '"scaled_length.dz_max_m" = 3000.0'))
    assert cm1.values(wide, 'probe', 'moon')['scaled']['dz_max_m'] == 3000.0
    assert cm1.values(wide, 'probe', 'earth')['scaled']['dz_max_m'] == pytest.approx(3000.0 * f)
    assert len(cm1.values(wide, 'probe', 'moon')['zw']) == len(cm1.values(wide, 'probe', 'earth')['zw']) < 111


def test_a_case_and_its_twin_start_from_one_state_in_pressure(lib):
    """The sounding gives both the same potential temperature and vapour at each level, the twin's heights the lunar
    ones times the gravities' ratio, so that CM1's hydrostatic balance gives both the same pressures."""
    rows = {}
    for name in ('moon', 'earth'):
        v = cm1.values(lib, 'probe', name)
        text = cm1_rce.sounding(v, cm1_rce.start_air(v, None))
        lines = [[float(x) for x in line.split()] for line in text.splitlines()]
        assert lines[0] == pytest.approx([1215.9, 300.0 * (1.0e5 / 121590.0) ** (287.04 / 1005.7), 15.53 / (1 - 0.01553)],
                                         rel=1e-5)
        assert len(lines) == len(v['zw']) + 1 and all(row[3:] == [0.0, 0.0] for row in lines[1:])
        rows[name] = np.array(lines[1:])
    f = derive.gravity(lib.world('moon')) / 9.81
    assert np.allclose(rows['earth'][:, 0], rows['moon'][:, 0] * f, rtol=1e-6, atol=2e-3)
    assert np.allclose(rows['earth'][:, 1:3], rows['moon'][:, 1:3], rtol=2e-6, atol=1e-12)
    tropopause = 15000.0 * 9.81 / derive.gravity(lib.world('moon'))                     # 90.6 km on the Moon
    above = rows['moon'][:, 0] > tropopause
    assert above.sum() > 20 and np.all(rows['moon'][above, 2] < 1.0e-9)                 # dry above the tropopause


# The namelist, the microphysics and the ice.

def test_the_namelist_is_cm1s_radiative_convective_case_with_a_fixed_sun_and_a_held_sea(lib):
    v = cm1.values(lib, 'probe', 'moon')
    micro = cm1_rce.microphysics(v)
    n = cm1_rce.namelist_entries(v, micro)
    assert n['param2']['testcase'] == 8 and n['param2']['ptype'] == 5 and n['param2']['irdamp'] == 2
    assert (n['param2']['wbc'], n['param2']['ebc'], n['param2']['sbc'], n['param2']['nbc']) == (1, 1, 1, 1)
    assert n['param2']['icor'] == 0 and n['param3']['fcor'] == 0.0
    assert n['param3']['solconrce'] == 551.58 and n['param3']['zenanglrce'] == 42.05
    assert n['param3']['ndcnst'] == 100.0 and n['param3']['ipbl2_per_mass'] == 1 and n['param3']['gust_over_water'] == 1
    assert n['param3']['rain_fall_law'] == 1 and n['param3']['brkup_gscale'] == 1 and micro['table'] is not None
    assert n['param3']['zd'] == pytest.approx(0.77 * v['zw'][-1])
    assert 'world_g' not in n['param3'] and not any(name.startswith('ice_') for name in n['param3'])
    assert n['param11'] == dict(radopt=2, dtrad=1800.0, ctrlat=0.0, ctrlon=0.0)
    assert n['param12'] == dict(isfcflx=1, sfcmodel=2, oceanmodel=1, initsfc=1, season=1, tsk0=300.0, tmn0=300.0,
                                xland0=2.0, lu0=16)
    assert n['param14'] == dict(dodomaindiag=True, diagfrq=10800.0) and cm1.NSSL_SECTION not in n
    assert n['param1']['timax'] == 25920000.0 and n['param1']['rstfrq'] == 864000.0
    text = cm1.set_entries(cm1.template(), n)
    read = cm1.entries_of(text)
    assert read['param2']['testcase'] == '8' and read['param8']['var19'] == '0.0'        # the Sun's clock stays off
    assert read['param9']['output_radten'] == '1' and read['param9']['output_fallvel'] == '1'
    assert 'ice_nmax_cm3' not in text and 'nssl_gscale' not in text
    # The rain's air is the sea's temperature at the scenario's pressure and a relative humidity of 0.8.
    air = micro['record']['rain']['air']
    assert air['pressure_pa'] == 121590.0 and air['temperature_k'] == 300.0
    assert air['relative_humidity'] == pytest.approx(0.8, rel=1e-9) and 'relative humidity of 0.8' in air['source']


def test_stock_nssl_takes_the_runs_gravity_and_the_scenarios_droplets(lib):
    v = cm1.values(lib, 'probe', 'moon_nssl')
    micro = cm1_rce.microphysics(v)
    n = cm1_rce.namelist_entries(v, micro)
    assert n['param2']['ptype'] == 26 and micro['table'] is None
    assert n[cm1.NSSL_SECTION] == dict(ccn=1.0e8, nssl_gscale=1)
    assert 'ndcnst' not in n['param3'] and 'rain_fall_law' not in n['param3'] and 'brkup_gscale' not in n['param3']
    read = cm1.entries_of(cm1.set_entries(cm1.template(), n))
    assert read[cm1.NSSL_SECTION]['ccn'] == '100000000.0' and read[cm1.NSSL_SECTION]['nssl_gscale'] == '1'
    assert read[cm1.NSSL_SECTION]['alphah'].startswith('0')                              # the template's own stay


@pytest.mark.parametrize('case, changes, ptype, section, entries', [
    ('moon', {'ice.fall_exponent_ice': 1.0, 'ice.fall_exponent_snow': 0.67}, 5, 'param3',
     dict(ice_fall_gexp=1.0, snow_fall_gexp=0.67)),
    ('moon', {'ice.morrison_number_cap_per_cm3': 10, 'ice.morrison_instant_snow': False,
              'ice.morrison_snow_diameter_um': 150.0}, 5, 'param3',
     dict(ice_nmax_cm3=10.0, ice_instant_snow_dump=0, ice_dcs_um=150.0)),
    ('moon_nssl', {'ice.fall_exponent_ice': 0.775, 'ice.fall_exponent_snow': 0.67, 'ice.nssl_hail': True}, 27,
     'nssl2mom_params', dict(nssl_gscale=1, nssl_ice_gexp=0.775, nssl_snow_gexp=0.67)),
    ('moon_nssl', {'ice.nssl_nucleation': 2, 'ice.nssl_initiation_cap_per_m3': 3.0e5, 'ice.nssl_ice_fall_law': 2,
                   'ice.nssl_snow_fall_law': 1, 'ice.nssl_ice_fall_factor': 0.5, 'ice.nssl_snow_fall_factor': 2.0},
     26, 'nssl2mom_params', dict(nssl_gscale=1, icenucopt=2, ciintmx=3.0e5, icefallopt=2, isnowfall=1,
                                 icefallfac=0.5, snowfallfac=2.0)),
])
def test_the_ice_a_case_changes_reaches_its_schemes_namelist(tmp_path, case, changes, ptype, section, entries):
    sets = ''.join(f'"{path}" = {json.dumps(value)}\n' for path, value in changes.items())
    lib = _probe(tmp_path, PAIR + NSSL + f'\n[crm.changed]\nextends = "{case}"\n\n[crm.changed.set]\n{sets}')
    found = cm1.ice_entries(cm1.values(lib, 'probe', 'changed')['settings'], 'probe:changed')
    assert found['ptype'] == ptype and found['entries'][section] == entries
    assert found['entries']['param3' if section != 'param3' else 'nssl2mom_params'] == {}
    n = cm1_rce.namelist_entries(cm1.values(lib, 'probe', 'changed'), cm1_rce.microphysics(cm1.values(lib, 'probe', 'changed')))
    assert entries.items() <= n[section].items() and n['param2']['ptype'] == ptype


def test_the_ice_at_cm1s_own_values_gives_no_entry_and_matches_the_defaults_file():
    defaults = LIB.defaults('cm1/defaults')
    assert defaults['ice'] == {name: own for name, (_, own, _) in cm1.ICE.items()}
    assert defaults['physics']['nssl_gravity'] == 'earth'
    settings = dict(physics=dict(defaults['physics']), ice=dict(defaults['ice']))
    assert cm1.ice_entries(settings, 'probe') == dict(ptype=5, entries={'param3': {}, 'nssl2mom_params': {}})
    settings['physics']['microphysics'] = 'nssl'                                         # CM1's own NSSL, on Earth
    assert cm1.ice_entries(settings, 'probe') == dict(ptype=26, entries={'param3': {}, 'nssl2mom_params': {}})


@pytest.mark.parametrize('case, change, match', [
    ('moon', '"ice.nssl_nucleation" = 2', "acts under \\('nssl',\\)"),
    ('moon', '"ice.nssl_hail" = true', "acts under \\('nssl',\\)"),
    ('moon', '"physics.nssl_gravity" = "world"', "acts under physics.microphysics = 'nssl'"),
    ('moon_nssl', '"ice.morrison_number_cap_per_cm3" = 1.0', "acts under \\('morrison',\\)"),
    ('moon_nssl', '"physics.nssl_gravity" = "earth"\n"ice.fall_exponent_ice" = 0.775', "takes physics.nssl_gravity"),
    ('moon_nssl', '"physics.nssl_gravity" = "moon"', 'nssl_gravity is one of'),
    ('moon', '"ice.fall_exponent_ice" = -0.5', 'number from zero'),
    ('moon', '"ice.morrison_number_cap_per_cm3" = 0.0', 'positive number'),
    ('moon', '"ice.morrison_instant_snow" = 0', 'true or false'),
    ('moon_nssl', '"ice.nssl_nucleation" = 5', 'one of \\(1, 2, 3, 4\\)'),
    ('moon', '"physics.microphysics" = "thompson"', 'microphysics is one of'),
    ('moon', '"physics.radiation" = "none"', "physics.radiation is 'rrtmg'"),
    ('moon', '"physics.rain_size_limits" = "earth"', 'capillary limits'),
    ('moon', '"ideal.sun" = { constant_w_m2 = 551.58, zenith_deg = 95.0 }', 'between 0 and 90'),
    ('moon', '"ideal.run_days" = 5.0', 'no whole restart interval'),
    ('moon', '"ideal.start_from" = "rest"', 'start_from is "sounding"'),
    ('moon', '"ideal.start_from" = { case = "changed", days = [1.0, 2.0] }', 'names another case'),
    ('moon', '"ideal.start_from" = { case = "earth", days = [2.0, 1.0] }', 'first and last day'),
    ('moon', '"ideal.start" = { profile = "isothermal", surface_vapour_kg_kg = 0.01 }', 'profile is one of'),
    ('moon', '"unscaled.output_s" = 500000.0', 'divides no segment'),
])
def test_what_the_writer_cannot_write_is_refused(tmp_path, case, change, match):
    lib = _probe(tmp_path, PAIR + NSSL + f'\n[crm.changed]\nextends = "{case}"\n\n[crm.changed.set]\n{change}\n')
    with pytest.raises(SpecError, match=match):
        cm1.values(lib, 'probe', 'changed')


def test_a_case_of_this_kind_takes_no_forcing_run_and_states_its_whole_table(tmp_path):
    with pytest.raises(SpecError, match='takes no forcing_run'):
        cm1.values(_probe(tmp_path / 'a', PAIR.replace('kind = "rce"', 'kind = "rce"\nforcing_run = "terluna-drive:x"')),
                   'probe', 'moon')
    with pytest.raises(SpecError, match='states its table `ideal`'):
        cm1.values(_probe(tmp_path / 'b', PAIR.split('[crm.moon_after]')[0].replace('start_from = "sounding"\n', '')),
                   'probe', 'moon')
    with pytest.raises(SpecError, match='whole nx and ny'):
        cm1.values(_probe(tmp_path / 'c', PAIR.replace('nx = 32, ny = 32', 'nx = 32, ny = 1')), 'probe', 'moon')


# The registry.

def test_the_registry_requires_nssls_gravity_off_earth_and_passes_the_pair(lib, tmp_path):
    for name in ('moon', 'earth', 'moon_nssl'):
        checks = cm1.assess(lib, 'probe', name, store=tmp_path)['checks']
        assert checks['stops'] == [] and [u['id'] for u in checks['unevaluated']] == ['cm1-soil-day'], name
        assert 'B22' in [w['id'] for w in checks['warnings']]                 # 1,215.9 hPa under RRTMG's tables, on both
        assert {'B1', 'B22', 'cm1-nssl-gravity', 'cm1-earth-g-schemes', 'cm1-damping-below-convection'} \
            <= set(checks['checked'])
    moon = cm1.assess(lib, 'probe', 'moon', store=tmp_path)
    assert {'B21', 'B38'} <= {w['id'] for w in moon['checks']['warnings']}     # a deep air; the warm rain's rates Earth's
    assert moon['context']['q']['scale_height_over_radius'] == pytest.approx(
        derive.planet(lib.world('moon'), lib.scenario('moon/open-moon'))['scale_height_over_radius'])
    assert not {'B28', 'B35'} & {w['id'] for w in moon['checks']['warnings']}
    assert moon['context']['q']['cm1_damping_clearance_m'] == pytest.approx(
        0.77 * 150000.0 - 15000.0 * 9.81 / derive.gravity(lib.world('moon')), rel=1e-3)   # 24.9 km
    earth = cm1.assess(lib, 'probe', 'earth', store=tmp_path)
    assert earth['context']['q']['gravity_m_s2'] == 9.81 and earth['context']['q']['cm1_build_gravity_departure'] == 0.0
    assert not {'B21', 'B28', 'B35', 'B38'} & {w['id'] for w in earth['checks']['warnings']}
    # Stock NSSL at CM1's own gravity is refused on the Moon and passes on the twin.
    stock = _probe(tmp_path / 'stock', PAIR + NSSL.replace('"physics.nssl_gravity" = "world"\n', '') + '''
        [crm.earth_nssl]
        extends = "earth"
        [crm.earth_nssl.set]
        "physics.microphysics" = "nssl"
        ''')
    assert [s['id'] for s in cm1.assess(stock, 'probe', 'moon_nssl', store=tmp_path)['checks']['stops']] == \
        ['cm1-nssl-gravity']
    with pytest.raises(registry.Refused, match='cm1-nssl-gravity'):
        cm1.write_case(stock, 'probe', 'moon_nssl', store=tmp_path / 'store')
    assert cm1.assess(stock, 'probe', 'earth_nssl', store=tmp_path)['checks']['stops'] == []
    # A case that takes its world from the namelist meets B1 on the Moon, as every case does.
    told = _probe(tmp_path / 'told', PAIR.replace('"physics.rain_fall_law" = "world"',
                                                  '"physics.rain_fall_law" = "world"\n"world_constants" = "namelist"'))
    v = cm1.values(told, 'probe', 'moon')
    assert v['macros'] == {} and cm1_rce.namelist_entries(v, cm1_rce.microphysics(v))['param3']['world_g'] == \
        v['gravity_m_s2']
    assert [s['id'] for s in cm1.assess(told, 'probe', 'moon', store=tmp_path)['checks']['stops']] == ['B1']


# The case.

@pytest.fixture(scope='module')
def written(lib, tmp_path_factory):
    store = tmp_path_factory.mktemp('store')
    return store, {name: dict(cm1.checked(cm1.write_case(lib, 'probe', name, store=store)),
                              folder=cm1.write_case(lib, 'probe', name, store=store))
                   for name in ('moon', 'earth', 'moon_nssl')}


def test_the_case_holds_its_files_its_record_and_the_forms_the_wrapper_reads(lib, written, tmp_path):
    store, cases = written
    moon, earth, nssl = cases['moon'], cases['earth'], cases['moon_nssl']
    assert sorted(moon['header']['files']) == ['input_grid_z', 'input_sounding', 'lab_rain_law.txt', 'namelist.template']
    assert sorted(nssl['header']['files']) == ['input_grid_z', 'input_sounding', 'namelist.template']
    assert (store / 'index' / 'probe' / 'moon').resolve() == moon['folder']
    record = moon['record']
    assert record['kind'] == 'rce' and record['world'] == 'moon' and record['scenario'] == 'moon/open-moon'
    assert record['run'] == dict(length_s=25920000.0, solar_days=None, days=300.0, restart_s=864000.0,
                                 segment_s=864000.0, output_s=432000.0, diagnostics_s=10800.0, stats_s=3600.0,
                                 read_solar_days=None, keep_restarts=2, windows=None, steps=record['run']['steps'])
    assert record['run']['steps'] == round(25920000.0 / record['values']['scaled']['time_step_s'])
    assert record['grid']['nz'] == 111 and len(record['grid']['zw_m']) == 112
    assert record['values']['sunlight']['insolation_w_m2'] == pytest.approx(409.6, abs=0.05)
    assert record['start']['start_from'] == 'sounding' and record['start']['upstream'] is None
    assert record['microphysics']['scheme'] == 'morrison' and nssl['record']['microphysics']['ccn_per_m3'] == 1.0e8
    assert moon['header']['inputs']['upstream'] is None and moon['header']['registry']['stops'] == []
    cm1.check_intervals(record['run'], 'probe:moon')
    assert jobs.estimate(moon)['disk_bytes'] > 0 and jobs.estimate(earth)['restarts'] == 30
    grid = np.loadtxt(moon['folder'] / 'input_grid_z')
    assert grid.shape == (112,) and grid[-1] == pytest.approx(record['grid']['ztop_m'], abs=1e-3)
    # The three keys differ, and a case written again lands on its folder, in another store too.
    assert len({c['header']['key'] for c in cases.values()}) == 3
    assert cm1.write_case(lib, 'probe', 'earth', store=tmp_path).name == earth['folder'].name
    # A twin's namelist states its own gravity's values, and both builds compile their gravity in.
    read = {name: cm1.entries_of((case['folder'] / 'namelist.template').read_text()) for name, case in cases.items()}
    f = derive.gravity(lib.world('moon')) / 9.81
    assert float(read['earth']['param1']['dx']) == pytest.approx(float(read['moon']['param1']['dx']) * f, rel=1e-6)
    assert float(read['earth']['param1']['dtl']) == pytest.approx(float(read['moon']['param1']['dtl']) * f, rel=1e-6)
    assert float(read['earth']['param11']['dtrad']) == 300.0 and float(read['moon']['param11']['dtrad']) == 1800.0
    assert earth['record']['build']['compiled_gravity_m_s2'] == 9.81 != moon['record']['build']['compiled_gravity_m_s2']


def _stand_in_run(store, key, heights_km, theta, qv, *, every_s, records, reached_s):
    """A run's folder holding what the writer reads of it: the record's reach and the domain means' files, each with
    the time, the potential temperature plus a tenth of a kelvin a record, and the vapour."""
    run = store / 'runs' / f'cm1-{key[:16]}'
    run.mkdir(parents=True)
    (run / 'run.json').write_text(json.dumps(dict(segments=[dict(end_s=reached_s)])))
    n = len(heights_km)
    (run / 'cm1out_diag_s.ctl').write_text(
        f'zdef {n} levels\n' + ' '.join(f'{z:.6f}' for z in heights_km) + '\ntdef 1 linear 00Z01JAN2000 1hr\n'
        f'vars 3\nmtime 0 99 time\nth {n} 99 theta\nqv {n} 99 vapour\nendvars\n')
    for k in range(records):
        values = [k * every_s, *(np.asarray(theta) + 0.1 * k), *qv]
        (run / f'cm1out_diag_{k + 1:06d}_s.dat').write_bytes(struct.pack(f'<{len(values)}f', *values))
    return run


def test_a_case_that_starts_from_another_cases_run_waits_on_it_and_takes_its_air_by_pressure(tmp_path):
    """The lunar box that starts from the twin's days 40 to 50 waits until that run stands at day 50; it then starts
    from the mean of the records past day 40 to day 50, each level's air placed at the twin's height times the
    gravities' ratio, and its key follows the files it read."""
    lib = _probe(tmp_path, PAIR.replace('"unscaled.diagnostics_s" = 1800.0', '"unscaled.diagnostics_s" = 72000.0'))
    store = tmp_path / 'store'
    with pytest.raises(DataError, match="waits on that case's run"):
        cm1.case_key(lib, 'probe', 'moon_after', store=store)
    with pytest.raises(DataError, match='which the store holds'):
        cm1.case_key(lib, 'probe', 'moon_after', store=None)
    earth = cm1.case_key(lib, 'probe', 'earth', store=store)
    zw = np.asarray(earth['values']['zw'])
    zh = 0.5 * (zw[1:] + zw[:-1])
    theta, qv = 300.0 + 0.004 * zh, 0.015 * np.exp(-zh / 3000.0)
    day = 86400.0
    run = _stand_in_run(store, earth['key'], zh / 1000.0, theta, qv, every_s=72000.0, records=61, reached_s=45 * day)
    with pytest.raises(DataError, match='it stands at 3888000 s'):
        cm1.case_key(lib, 'probe', 'moon_after', store=store)
    (run / 'run.json').write_text(json.dumps(dict(segments=[dict(end_s=50 * day)])))
    keyed = cm1.case_key(lib, 'probe', 'moon_after', store=store)
    up = keyed['upstream']
    assert up['case'] == 'earth' and up['key'] == earth['key'] and up['gravity_m_s2'] == 9.81
    assert sorted(up['files']) == [f'cm1out_diag_{k:06d}_s.dat' for k in range(50, 62)] + ['cm1out_diag_s.ctl']
    assert keyed['inputs']['upstream']['files'] == up['files'] and keyed['key'] != cm1.case_key(lib, 'probe', 'moon',
                                                                                             store=store)['key']
    folder = cm1.write_case(lib, 'probe', 'moon_after', store=store)
    case = cm1.checked(folder)
    assert case['record']['start']['upstream'] == dict(case='earth', key=earth['key'], days=[40.0, 50.0],
                                                       gravity_m_s2=9.81)
    assert '12 records' in case['record']['start']['source']
    rows = np.array([[float(x) for x in line.split()] for line in (folder / 'input_sounding').read_text().splitlines()[1:]])
    moon_zw = np.asarray(case['record']['grid']['zw_m'])
    assert np.allclose(rows[:-1, 0], 0.5 * (moon_zw[1:] + moon_zw[:-1]), atol=1e-3)
    mean = theta + 0.1 * np.mean(np.arange(49, 61))                                     # the records past day 40 to day 50
    assert np.allclose(rows[:-1, 1], mean, atol=2e-3) and np.allclose(rows[:-1, 2], qv * 1000.0, rtol=2e-5)
    first = [float(x) for x in (folder / 'input_sounding').read_text().splitlines()[0].split()]
    assert first == pytest.approx([1215.9, mean[0], qv[0] * 1000.0], rel=2e-5)
    # A record of the window that changes gives the case another key; one outside it leaves the key.
    (run / 'cm1out_diag_000010_s.dat').write_bytes(b'outside the window')
    assert cm1.case_key(lib, 'probe', 'moon_after', store=store)['key'] == keyed['key']
    (run / 'cm1out_diag_000055_s.dat').write_bytes(b'inside the window')
    assert cm1.case_key(lib, 'probe', 'moon_after', store=store)['key'] != keyed['key']


def test_a_lunar_case_that_starts_from_a_lunar_run_takes_each_levels_air_at_its_own_level(tmp_path):
    """From a run under its own gravity a case takes each level's air at that level: the run's heights are scaled by
    the run's gravity and the case's by its own, and the two factors are one."""
    lib = _probe(tmp_path, PAIR.replace('"physics.gust_over_water" = "beljaars"',
                                        '"unscaled.diagnostics_s" = 864000.0\n"physics.gust_over_water" = "beljaars"')
                 + '''
        [crm.moon_again]
        extends = "moon"
        [crm.moon_again.set]
        "ideal.start_from" = { case = "moon", days = [280.0, 300.0] }
        ''')
    store = tmp_path / 'store'
    moon = cm1.case_key(lib, 'probe', 'moon', store=store)
    zw = np.asarray(moon['values']['zw'])
    zh = 0.5 * (zw[1:] + zw[:-1])
    theta, qv = 300.0 + 0.0007 * zh, 0.015 * np.exp(-zh / 18000.0)
    _stand_in_run(store, moon['key'], zh / 1000.0, theta, qv, every_s=864000.0, records=31, reached_s=300 * 86400.0)
    keyed = cm1.case_key(lib, 'probe', 'moon_again', store=store)
    assert keyed['upstream']['gravity_m_s2'] == moon['values']['gravity_m_s2'] != 9.81
    air = cm1_rce.start_air(keyed['values'], keyed['upstream'])
    assert np.allclose(air['zeta_m'], zh * moon['values']['gravity_m_s2'] / 9.81, rtol=1e-6, atol=1e-3)
    rows = np.array([[float(x) for x in line.split()]
                     for line in cm1_rce.sounding(keyed['values'], air).splitlines()[1:]])
    mean = theta + 0.1 * np.mean([29, 30])                                             # the records of days 290 and 300
    assert np.allclose(rows[:-1, 0], zh, atol=1e-3) and np.allclose(rows[:-1, 1], mean, atol=2e-3)
    assert np.allclose(rows[:-1, 2], qv * 1000.0, rtol=2e-5)


def test_a_start_that_leads_back_to_itself_or_past_the_other_runs_end_is_refused(tmp_path):
    loop = _probe(tmp_path / 'loop', PAIR.replace('"unscaled.radiation_s" = 300.0',
                                                  '"unscaled.radiation_s" = 300.0\n'
                                                  '"ideal.start_from" = { case = "moon_after", days = [1.0, 2.0] }'))
    with pytest.raises(SpecError, match='leads back to itself'):
        cm1.case_key(loop, 'probe', 'moon_after', store=tmp_path / 'store')
    late = _probe(tmp_path / 'late', PAIR.replace('days = [40.0, 50.0]', 'days = [40.0, 60.0]'))
    with pytest.raises(SpecError, match='past earth\'s run of 50 days'):
        cm1.case_key(late, 'probe', 'moon_after', store=tmp_path / 'store')
    other = _probe(tmp_path / 'other', PAIR.replace('case = "earth"', 'case = "absent"'))
    with pytest.raises(SpecError, match='holds no such case'):
        cm1.case_key(other, 'probe', 'moon_after', store=tmp_path / 'store')


def test_the_planner_lists_a_case_with_its_steps_and_cost(lib, tmp_path, monkeypatch, capsys):
    from worldlab import __main__ as commands
    monkeypatch.setenv('WORLDLAB_STORE', str(tmp_path))
    monkeypatch.setattr(commands, 'Library', lambda: lib)
    assert commands.main(['plan', 'probe']) == 0
    out = capsys.readouterr().out
    out = ' '.join(out.split())
    est = cm1_rce.estimate(cm1.values(lib, 'probe', 'moon'))
    assert est['cells'] == 32 * 32 * 111 and est['hours'] == pytest.approx(est['cell_steps'] * 1.54e-7 / 3600.0)
    assert 'lab/validation/cold_cloud_rce_timing.json' in est['basis']
    assert cm1_rce.RATE['nssl']['seconds_per_cell_step'] > cm1_rce.RATE['morrison']['seconds_per_cell_step']
    # `read` serves a forced box's solar days and says so for a case of this kind.
    assert commands.main(['read', 'probe', 'moon', '1', '2']) == 2
    assert est['steps'] == round(25920000.0 / cm1.values(lib, 'probe', 'moon')['scaled']['time_step_s'])
    assert f"probe:moon rce at 1.624 m/s2 under morrison, 300 days in {est['steps']} steps of 40 s, 32 x 32 x 111" in out
    assert 'probe:earth rce at 9.81 m/s2 under morrison, 50 days' in out
    assert "probe:moon_after rce" in out and "waits: probe:moon_after: its start is earth's domain mean" in out


# The lab's own CM1 build on a small box.

SMALL = '''
[crm.box]
model = "cm1"
extends = "cm1/defaults"
kind = "rce"
columns = { nx = 8, ny = 8 }

[crm.box.ideal]
gravity_m_s2 = "world"
sea_temperature_k = 300.0
run_days = 0.05
sun = { constant_w_m2 = 551.58, zenith_deg = 42.05 }
start = { profile = "rcemip", surface_vapour_kg_kg = 0.01553 }
start_from = "sounding"

[crm.box.set]
"unscaled.segment_s" = 2160.0
"unscaled.restart_s" = 2160.0
"unscaled.output_s" = 2160.0
"unscaled.diagnostics_s" = 1080.0
"unscaled.stats_s" = 1080.0
"unscaled.radiation_s" = 1080.0
"physics.gust_over_water" = "beljaars"
"physics.rain_fall_law" = "world"
'''
SMALL_NSSL = '"physics.microphysics" = "nssl"\n"physics.nssl_gravity" = "world"\n"physics.rain_fall_law" = "morrison"\n' \
             '"ice.fall_exponent_ice" = 0.775\n'
READINGS = ('prate', 'pwat', 'lwupt', 'lwuptc', 'swupt', 'swuptc', 'swdnt', 'lwdnb', 'lwupb', 'swdnb', 'swupb',
            'lwdnbc', 'swdnbc', 'swupbc', 'lwcf', 'swcf', 'iwp', 'swp', 'gwp', 'cwp', 'th', 't', 'prs', 'rho', 'qv',
            'qc', 'qi', 'qs', 'qicefrac', 'qtotfrac', 'cldfra', 'cli', 'pli', 'clw', 'swten', 'lwten', 'swtenc',
            'lwtenc', 'rh', 'rhi', 'thflux', 'qvflux')


@pytest.mark.parametrize('scheme', ['morrison', 'nssl'])
def test_the_labs_build_runs_a_small_box_from_the_writers_files(tmp_path, scheme):
    """Two segments of 36 minutes of a box of 8 x 8 columns at the Moon's gravity, on the store's build: CM1 reads the
    entries the writer gives it, holds the Sun still and the sea at its temperature, restarts from the first
    segment's restart, and its domain means hold each quantity the cloud's readings take."""
    body = SMALL if scheme == 'morrison' else SMALL.replace('"physics.rain_fall_law" = "world"\n', SMALL_NSSL)
    lib = _probe(tmp_path, body)
    v = cm1.values(lib, 'probe', 'box')
    build = None if STORE is None else cm1_builds.folder(STORE, cm1_builds.key(cm1_builds.gather(v['settings'],
                                                                                                 macros=v['macros'])[0]))
    if build is None or not (build / 'build.json').exists():
        pytest.skip("the lab's store holds no build for the case; `python -m worldlab build` makes it")
    from worldlab import cm1_read
    store = tmp_path / 'store'
    folder = cm1.write_case(lib, 'probe', 'box', store=store)
    record = jobs.run_case(folder, store=store, threads=2, segments=2, build_folder=build, library=lib)
    assert record['state'] == 'complete'
    assert [(s['start_s'], s['end_s'], s['windows']) for s in record['segments']] == [(0.0, 2160.0, None),
                                                                                      (2160.0, 4320.0, None)]
    read = record['segments'][0]['read']['values']
    assert (read['testcase'], read['radopt'], read['isnd'], read['oceanmodel']) == ('8', '2', '7', '1')
    assert float(read['solconrce']) == pytest.approx(551.58) and float(read['zenanglrce']) == pytest.approx(42.05)
    assert float(read['world_g']) == pytest.approx(v['gravity_m_s2'], rel=1e-6)
    run = jobs.folder(store, record['key'])
    log = (run / record['segments'][0]['log']).read_text()
    assert any(line.split()[-1].startswith('551.58') for line in log.splitlines() if line.strip().startswith('solcon ='))
    lines = record['segments'][0]['read']['lines']
    if scheme == 'nssl':
        assert read['ptype'] == '26' and any(line.startswith('Lab nssl:') for line in lines)
        assert any(line.startswith('Lab nssl fall:') for line in lines)
    else:
        assert read['ptype'] == '5' and any(line.startswith('Lab ice:') for line in lines)
    names = [name for name, _ in cm1_read.control(run / cm1_read.DIAG_CTL)['variables']]
    assert [name for name in READINGS if name not in names] == []
    means = cm1_read.domain_means(run, names=('mtime', 'th', 'qv', 'lwupt', 'swdnt', 'prs'))
    assert means['mtime'].tolist() == [0.0, 1080.0, 2160.0, 3240.0, 4320.0]
    assert np.all(np.isfinite(means['th'])) and means['z_m'].shape == (len(v['zw']) - 1,)
    assert means['swdnt'][-1] == pytest.approx(551.58 * math.cos(math.radians(42.05)), rel=2e-3)   # 409.6 W/m2
    assert 150.0 < means['lwupt'][-1] < 350.0
    assert means['prs'][-1, 0] == pytest.approx(121590.0, rel=0.01)                      # the scenario's surface pressure
    assert sorted(jobs.restart_sets(run)) == [1, 2]


# The study of cold-cloud Step 3 (lab/studies/cold-cloud-rce.toml; lab/design/cold_cloud_step3.md).

STUDY = 'cold-cloud-rce'
PAIRS = (('earth_morrison', 'moon_morrison'), ('earth_nssl', 'moon_nssl'))
SENSITIVITIES = dict(moon_morrison_habit={'ice.fall_exponent_ice': 1.0, 'ice.fall_exponent_snow': 0.67},
                     moon_morrison_open={'ice.morrison_number_cap_per_cm3': 10.0, 'ice.morrison_instant_snow': False},
                     moon_morrison_warm_rain={'physics.warm_rain_rates': 'gravity'})
CLOCK = {'ideal.run_days', 'unscaled.radiation_s', 'unscaled.segment_s', 'unscaled.restart_s', 'unscaled.output_s',
         'unscaled.diagnostics_s', 'unscaled.stats_s'}


def _flat(tree: dict, prefix: str = '') -> dict:
    out = {}
    for key, value in tree.items():
        out.update(_flat(value, f'{prefix}{key}.') if isinstance(value, dict) and not key == 'start_from'
                   else {f'{prefix}{key}': value})
    return out


def _differences(a: dict, b: dict) -> set:
    """The settings two cases state differently, their purposes aside."""
    a, b = _flat(a), _flat(b)
    return {k for k in set(a) | set(b) if a.get(k) != b.get(k)} - {'purpose'}


def test_each_pair_of_the_cold_cloud_study_differs_in_gravity_its_start_and_its_clock_alone():
    """The Earth side and the lunar side of a pair share the air, the surface pressure, the sea, the Sun, the sounding,
    the physics and the ice; the lunar side takes the Moon's gravity, starts from the Earth side's days 60 to 70 and
    states its own intervals and days, each six times the Earth side's; and the two take the same grid in ratio and
    the same count of steps within 1% to days 50 and 300 as to their longest at 70 and 420. Since the amendment of
    10 December 2026 the Earth side runs its 70 days whole and is read over days 60 to 70."""
    assert set(LIB.study(STUDY).crm) == {name for pair in PAIRS for name in pair} | set(SENSITIVITIES)
    f = derive.gravity(LIB.world('moon')) / 9.81
    for earth, moon in PAIRS:
        e, m = cm1.values(LIB, STUDY, earth), cm1.values(LIB, STUDY, moon)
        assert _differences(e['settings'], m['settings']) == CLOCK | {'ideal.gravity_m_s2', 'ideal.start_from'}
        assert e['settings']['ideal']['start_from'] == 'sounding'
        assert m['settings']['ideal']['start_from'] == dict(case=earth, days=[60.0, 70.0])
        assert (e['gravity_m_s2'], m['gravity_m_s2']) == (9.81, derive.gravity(LIB.world('moon')))
        assert e['surface_pressure_pa'] == m['surface_pressure_pa'] == 121590.0 and e['sea_k'] == m['sea_k'] == 300.0
        assert len(e['zw']) == len(m['zw']) == 62 and np.allclose(e['zw'], np.asarray(m['zw']) * f, rtol=1e-9)
        for name in ('column_target_m', 'time_step_s', 'pbl_length_m'):
            assert e['scaled'][name] == pytest.approx(m['scaled'][name] * f, rel=1e-12)
        assert m['scaled']['column_target_m'] == pytest.approx(6000.0, rel=1e-4) and m['scaled']['time_step_s'] == 60.0
        for name in CLOCK - {'ideal.run_days'}:
            field = name.split('.')[1]
            assert m['settings']['unscaled'][field] == 6.0 * e['settings']['unscaled'][field], name
        assert (e['length_s'], m['length_s']) == (70.0 * 86400.0, 420.0 * 86400.0)
        assert 30 * e['run']['segment_s'] == 50.0 * 86400.0 and 30 * m['run']['segment_s'] == 300.0 * 86400.0
        steps = [cm1_rce.estimate(v)['steps'] for v in (e, m)]
        assert abs(steps[0] / steps[1] - 1.0) < 0.01
        scheme = e['settings']['physics']['microphysics']
        assert scheme == m['settings']['physics']['microphysics'] == earth.split('_')[1]
        if scheme == 'nssl':
            assert e['settings']['physics']['nssl_gravity'] == m['settings']['physics']['nssl_gravity'] == 'world'
    # The schemes' Earth sides differ in the scheme and NSSL's gravity alone.
    assert _differences(cm1.values(LIB, STUDY, 'earth_morrison')['settings'],
                        cm1.values(LIB, STUDY, 'earth_nssl')['settings']) == {'physics.microphysics',
                                                                             'physics.nssl_gravity'}


def test_each_lunar_sensitivity_changes_what_it_names_and_starts_from_the_lunar_sides_last_days():
    base = cm1.values(LIB, STUDY, 'moon_morrison')
    for name, changes in SENSITIVITIES.items():
        v = cm1.values(LIB, STUDY, name)
        assert _differences(base['settings'], v['settings']) == set(changes) | {'ideal.run_days', 'ideal.start_from'}
        assert {path: _flat(v['settings'])[path] for path in changes} == changes
        assert v['settings']['ideal']['start_from'] == dict(case='moon_morrison', days=[240.0, 300.0])
        assert v['length_s'] == 240.0 * 86400.0 and v['zw'] == base['zw'] and v['macros'] == base['macros']
        assert 18 * v['run']['segment_s'] == 180.0 * 86400.0
    habit = cm1.ice_entries(cm1.values(LIB, STUDY, 'moon_morrison_habit')['settings'], 'habit')['entries']['param3']
    opened = cm1.ice_entries(cm1.values(LIB, STUDY, 'moon_morrison_open')['settings'], 'open')['entries']['param3']
    assert habit == dict(ice_fall_gexp=1.0, snow_fall_gexp=0.67)
    assert opened == dict(ice_nmax_cm3=10.0, ice_instant_snow_dump=0)
    v = cm1.values(LIB, STUDY, 'moon_morrison_warm_rain')
    rain = cm1_rce.microphysics(v)['entries']['param3']
    g = v['gravity_m_s2']
    assert rain['rain_autoconv_fac'] == pytest.approx(g / 9.81) and rain['rain_accr_fac'] == pytest.approx((g / 9.81) ** 0.6)
    assert 'rain_autoconv_fac' not in cm1_rce.microphysics(base)['entries']['param3']


def test_the_cold_cloud_study_passes_the_registry_on_the_builds_the_store_may_hold(tmp_path):
    """Nothing stops a case; each draws B22 at 1,215.9 hPa, the lunar ones B21 and, under Morrison at Earth's
    warm-rain rates, B38; and the builds are the Moon's own and the one the ridge study's twins compile."""
    ridge = [cm1.values(LIB, 'ridge-similarity', name)['macros'] for name in LIB.study('ridge-similarity').crm]
    for name in ('earth_morrison', 'earth_nssl'):
        a = cm1.assess(LIB, STUDY, name, store=tmp_path)
        assert a['checks']['stops'] == [] and {w['id'] for w in a['checks']['warnings']} == {'B22'}
        assert a['keyed']['values']['macros'] in ridge
    for name in ('moon_morrison', 'moon_nssl', *SENSITIVITIES):
        v = cm1.values(LIB, STUDY, name)
        checks = registry.evaluate(LIB.registry(), 'cm1', cm1_rce.context(v))
        expected = {'B21', 'B22'} | ({'B38'} if name in ('moon_morrison', 'moon_morrison_habit', 'moon_morrison_open')
                                    else set())
        assert checks['stops'] == [] and {w['id'] for w in checks['warnings']} == expected, name
        assert v['macros'] in ridge
        with pytest.raises(DataError, match="waits on that case's run"):
            cm1.case_key(LIB, STUDY, name, store=tmp_path)


# The Earth-air control of cold-cloud Step 3 (lab/studies/cold-cloud-rce-control.toml).

def test_the_earth_air_control_is_the_earth_sides_box_under_the_intercomparisons_air(tmp_path):
    """The control holds the grid, the step, the intervals, the Sun, the sea and the physics of `earth_morrison`, to
    the digit, under Earth's air at 1,014.8 hPa and 348 ppm of CO2 at Earth's own gravity; it starts from the
    intercomparison's own sounding, and nothing in the registry stops or warns it."""
    lib = LIB
    e, c = cm1.values(lib, STUDY, 'earth_morrison'), cm1.values(lib, 'cold-cloud-rce-control', 'earth_air_morrison')
    assert c['zw'] == e['zw'] and c['run'] == e['run'] and c['length_s'] == e['length_s'] == 70.0 * 86400.0
    for name in ('column_target_m', 'dz0_m', 'z_fine_m', 'dz_max_m', 'ztop_m', 'pbl_length_m', 'time_step_s',
                 'rayleigh_rate_per_s'):
        assert c['scaled'][name] == e['scaled'][name], name
    assert c['factor'] == 1.0 and c['gravity_m_s2'] == 9.80665 and abs(c['gravity_m_s2'] / e['gravity_m_s2'] - 1.0) < 4e-4
    assert (c['surface_pressure_pa'], e['surface_pressure_pa']) == (101480.0, 121590.0)
    assert c['fractions']['CO2'] == pytest.approx(348e-6) and c['fractions']['O2'] == 0.2095
    assert c['settings']['physics'] == e['settings']['physics'] and c['settings']['ice'] == e['settings']['ice']
    assert c['settings']['ideal']['sun'] == e['settings']['ideal']['sun'] and c['sea_k'] == e['sea_k'] == 300.0
    assert c['settings']['ideal']['start'] == dict(profile='rcemip', surface_vapour_kg_kg=0.01865)
    assert c['settings']['unscaled']['radiation_s'] == e['settings']['unscaled']['radiation_s'] == 300.0
    a = cm1.assess(lib, 'cold-cloud-rce-control', 'earth_air_morrison', store=tmp_path)
    assert a['checks']['stops'] == [] and a['checks']['warnings'] == []
    assert [u['id'] for u in a['checks']['unevaluated']] == ['cm1-soil-day']
    air = cm1_rce.start_air(c, None)
    assert air['surface_qv_kg_kg'] == pytest.approx(0.01865 / (1.0 - 0.01865))
    assert air['surface_theta_k'] == pytest.approx(300.0 * (1.0e5 / 101480.0) ** (287.04 / 1005.7))
