"""The specification loader, on the lab's seed files and on small specifications written for a test."""
import re
import shutil
import textwrap

import pytest

from worldlab import derive
from worldlab.spec import LAB, Library, SpecError, get_path, spec_hash, unchosen

LIB = Library()
STUDY_HEAD = '''\
schema = "worldlab.study/0"
id = "probe"
scenario = "moon/open-moon"
'''


def _copy_lab(tmp_path):
    root = tmp_path / 'lab'
    for part in ('worlds', 'configs', 'studies', 'registry'):
        shutil.copytree(LAB / part, root / part)
    return root


def _probe(tmp_path, body, *, head=STUDY_HEAD):
    root = _copy_lab(tmp_path)
    (root / 'studies' / 'probe.toml').write_text(head + textwrap.dedent(body))
    return Library(root).study('probe')


def _refused(match):
    return pytest.raises(SpecError, match=re.escape(match))


# The seeds.

def test_every_seed_loads():
    for world in ('moon', 'earth', 'mars'):
        LIB.world(world)
    for scenario in ('moon/open-moon', 'moon/open-moon-1.0atm', 'earth/control', 'mars/breathable-1bar'):
        LIB.scenario(scenario)
    study = LIB.study('open-moon')
    assert set(study.gcm) == {'design', 'design_corrected', 'design_lw_ice'}
    assert set(study.crm) == {'ring_45n', 'ring_45n_twilight', 'box_jura'}
    assert {'A1', 'B1', 'B28', 'B30', 'B31', 'B34', 'B39', 'cm1-rain-limits-range', 'cm1-soil-day', 'cm1-equinox-sun',
            'exoplasim-ice-weights', 'exoplasim-rain-births', 'exoplasim-longwave-fit', 'cm1-damping-below-convection'} <= \
        {e['id'] for e in LIB.registry()}
    assert {'A9', 'A14', 'A15', 'B35', 'B45', 'exoplasim-nonlocal-layer-constants', 'exoplasim-cold-cloud-earth',
            'exoplasim-cold-cloud-factors'} <= {e['id'] for e in LIB.registry()}
    assert {'air-majority-gas', 'air-minor-gases', 'air-condensable'} <= {e['id'] for e in LIB.registry()}
    assert 'cm1-nssl-gravity' in {e['id'] for e in LIB.registry()}
    assert len(LIB.registry()) == 35


def test_a_moon_takes_its_hosts_orbit():
    moon, earth = LIB.world('moon'), LIB.world('earth')
    assert moon['orbit'] == {**earth['orbit'], 'from_host': 'earth'}


def test_the_1_atm_extension_changes_its_set_alone():
    base, extension = LIB.scenario('moon/open-moon'), LIB.scenario('moon/open-moon-1.0atm')
    assert extension['air'].pop('surface_pressure_pa') == 101325.0
    base['air'].pop('surface_pressure_pa')
    assert extension['air'] == base['air']
    assert extension['water'] == base['water'] and extension['sunlight'] == base['sunlight']
    assert extension['world'] == 'moon' and extension['kind'] == 'crafted'


def test_the_lw_ice_pair_differs_by_its_delta():
    study = LIB.study('open-moon')
    design, lw_ice = study.gcm['design'], study.gcm['design_lw_ice']
    assert design.settings['initial'] == 'model-default'
    assert lw_ice.settings['initial'] == {'from': 'design', 'model_year': 19}
    assert (design.settings['switches']['ice_optics'], lw_ice.settings['switches']['ice_optics']) == (False, True)
    assert set(lw_ice.delta['set']) == {'initial', 'switches.longwave_correction', 'switches.ice_optics',
                                        'heating_diagnostics'}
    assert lw_ice.parent == 'design' and design.parent == 'exoplasim/defaults'
    assert lw_ice.settings['purpose'] != design.settings['purpose']   # its own description, never its parent's
    assert design.settings_hash != lw_ice.settings_hash


def test_the_corrected_design_states_the_open_moons_three_settings_as_its_whole_delta():
    """The Open Moon's study states the corrected damping, the nonlocal boundary layer and the dynamics on the physics'
    step on a run of its own (PLAN.md, 30 November and 10 December 2026): `design_corrected` differs from `design` by
    four paths, the conversion of the damping times, the top friction's two times, the boundary layer, with the scheme
    whole, and patch 22's step. `design`, `design_lw_ice` and the model's defaults keep PlaSim's conversion, its preset
    friction, its diffusion alone and its step, the CM1 cases stay forced by `design`, and the coupling study runs no
    GCM of its own."""
    study = LIB.study('open-moon')
    design, corrected, lw_ice = (study.gcm[name] for name in ('design', 'design_corrected', 'design_lw_ice'))
    assert corrected.parent == 'design' and corrected.delta == {
        'set': {'switches.damping_times': 'stated', 'top_friction_days': [546.4, 2732.0],
                'switches.boundary_layer': 'nonlocal', 'switches.dynamics_step': 'physics'}, 'variants': []}
    a, b = design.settings, corrected.settings
    assert {key for key in set(a) | set(b) if a.get(key) != b.get(key)} == {'switches', 'top_friction_days', 'purpose'}
    assert {key for key, value in b['switches'].items() if a['switches'][key] != value} == {'damping_times',
                                                                                         'boundary_layer',
                                                                                         'dynamics_step'}
    assert (a['switches']['dynamics_step'], b['switches']['dynamics_step']) == ('plasim', 'physics')
    assert lw_ice.settings['switches']['dynamics_step'] == 'plasim' == LIB.defaults('exoplasim/defaults')['switches']['dynamics_step']
    assert b['nonlocal_boundary_layer'] == {'countergradient': True, 'entrainment': True}
    assert corrected.settings_hash not in (design.settings_hash, lw_ice.settings_hash)
    for run in (LIB.defaults('exoplasim/defaults'), design.settings, lw_ice.settings):
        assert run['top_friction_days'] == 'plasim'
        assert (run['switches']['damping_times'], run['switches']['boundary_layer']) == ('plasim', 'plasim')
    assert {case.settings['forced_by'] for case in study.crm.values()} == {'design'}
    assert LIB.study('open-moon-couplings').gcm == {}


def test_cm1_variants_add_their_series_in_the_builds_order():
    study = LIB.study('open-moon')
    ring, twilight, box = (study.crm[n] for n in ('ring_45n', 'ring_45n_twilight', 'box_jura'))
    assert ring.settings['physics']['twilight'] == 'none' and twilight.settings['physics']['twilight'] == 'full'
    assert twilight.settings['patches'] == ['series-core', 'series-lab', 'series-twilight']
    assert twilight.delta['variants'] == ['twilight']
    # The box's series apply after the core and the lab's in the order of models/cm1/builds.json: terrain, sea, then
    # twilight.
    assert box.settings['patches'] == ['series-core', 'series-lab', 'series-terrain', 'series-sea', 'series-twilight']


def test_the_study_runs_on_the_labs_own_values():
    study = LIB.study('open-moon')
    assert study.scenario['sunlight']['scale'] == 'to-reference-temperature'
    ring = study.crm['ring_45n'].settings
    assert ring['physics']['rain_size_limits'] == 'capillary' and ring['diurnal']['soil_top_layer_m'] == 0.01
    assert ring['forced_by'] == 'design' and study.crm['box_jura'].settings['site']['ring'] == 'ring_45n'


def test_the_mars_illustration_lists_its_unchosen_fields():
    assert set(unchosen(LIB.scenario('mars/breathable-1bar'))) == {
        'air.cloud_droplets_per_cm3', 'air.ozone', 'water.seas_share', 'land.albedo'}
    assert unchosen(LIB.world('mars')) == ['surface.geometry']
    assert unchosen({'a': [{'b': 'unchosen'}, 1]}) == ['a.0.b']


def test_the_registrys_field_paths_name_fields_a_seed_states():
    seeds = [LIB.world(p.parent.name) for p in (LAB / 'worlds').glob('*/world.toml')]
    seeds += [LIB.scenario(f'{p.parent.parent.name}/{p.stem}') for p in (LAB / 'worlds').glob('*/scenarios/*.toml')]
    for entry in LIB.registry():
        for test in entry['when']:
            if 'field' in test:
                assert any(_has(seed, test['field']) for seed in seeds), (entry['id'], test['field'])


def _has(tree: dict, path: str) -> bool:
    try:
        get_path(tree, path)
        return True
    except KeyError:
        return False


def test_the_raindrop_limits_warn_off_earths_gravity_and_below_the_moons():
    """B28 warns where Morrison's rain keeps Earth's limits off Earth's gravity, and names the switch of the lab's
    patch 03 as its repair; with the limits scaled, a second entry warns below 1.62 m/s2, under the gravities the
    scaling's density refinement was computed for (PLAN.md)."""
    entries = {e['id']: e for e in LIB.registry()}
    b28, low = entries['B28'], entries['cm1-rain-limits-range']
    assert (b28['state'], b28['action']) == ('repaired', 'warn') and 'planned' not in b28
    assert b28['repair']['patch'] == 'lab/03-raindrop-limits-at-the-builds-gravity'
    assert (b28['repair']['switch'], b28['repair']['value'], b28['repair']['default']) == ('brkup_gscale', 1, 0)
    assert (LAB.parent / 'models' / 'cm1' / 'patches' / (b28['repair']['patch'] + '.patch')).exists()
    assert {'config': 'cm1.physics.rain_size_limits', 'ne': 'capillary'} in b28['when']
    assert (low['state'], low['action']) == ('open', 'warn')
    assert low['when'] == [{'q': 'gravity_m_s2', 'lt': 1.62}, {'config': 'cm1.physics.microphysics', 'eq': 'morrison'},
                           {'config': 'cm1.physics.rain_size_limits', 'eq': 'capillary'}]
    # The Open Moon's gravity lies above the threshold, so its own cases draw the first warning alone.
    assert 1.62 < derive.planet(LIB.world('moon'), LIB.scenario('moon/open-moon'))['gravity_m_s2'] < 1.63


def test_the_warm_rains_earth_rates_warn_off_earths_gravity():
    """B38 warns where Morrison's cloud turns into rain at Earth's rates off Earth's gravity, and names the two factors
    of the lab's patch 05, each 1 by default. The entry stays open, the factors' effect being unmeasured, and the
    defaults keep Earth's rates, so the Open Moon's cases draw the warning."""
    b38 = {e['id']: e for e in LIB.registry()}['B38']
    assert (b38['state'], b38['action']) == ('open', 'warn') and 'planned' not in b38
    assert b38['repair']['patch'] == 'lab/05-factors-on-autoconversion-and-accretion'
    assert (b38['repair']['namelist'], b38['repair']['default']) == (['rain_autoconv_fac', 'rain_accr_fac'], 1.0)
    assert (LAB.parent / 'models' / 'cm1' / 'patches' / (b38['repair']['patch'] + '.patch')).exists()
    assert b38['when'] == [{'q': 'gravity_m_s2', 'ne': 9.81, 'rel_tolerance': 0.005},
                           {'config': 'cm1.physics.microphysics', 'eq': 'morrison'},
                           {'config': 'cm1.physics.warm_rain_rates', 'ne': 'gravity'}]
    assert LIB.defaults('cm1/defaults')['physics']['warm_rain_rates'] == 'earth'


def test_cm1s_world_entries_stand_in_the_registry_with_their_identity_defaults():
    """B1 names patch 06 of the lab's CM1 series beside the build constant: the patch reads the gravity from the
    namelist as world_g, whose default is the build's value, and the entry stays require-build, with the world's
    constants compiled in by default, until stage 3's check of one-day segments. The soil's and the Sun's entries name
    patches 07 and 08 with their entries and identity defaults and warn as before, and the schemes that hold Earth's
    gravity, or the build's at compile time, are refused off 9.81 m/s2."""
    entries = {e['id']: e for e in LIB.registry()}
    b1, soil, sun, schemes = (entries[name] for name in ('B1', 'cm1-soil-day', 'cm1-equinox-sun', 'cm1-earth-g-schemes'))
    patches = LAB.parent / 'models' / 'cm1' / 'patches'
    assert (b1['state'], b1['action']) == ('repaired', 'require-build')
    assert b1['repair']['patches'] == ['core/01-04', 'lab/06-gravity-co2-and-o2-from-the-namelist']
    assert (b1['repair']['build_constant'], b1['repair']['namelist']) == ('TERLUNA_G', ['world_g'])
    assert (patches / (b1['repair']['patches'][1] + '.patch')).exists()
    defaults = LIB.defaults('cm1/defaults')
    assert defaults['world_constants'] == 'build' and b1['repair']['setting'] == 'cm1.world_constants'
    for entry, patch, name, default, setting in (
            (soil, 'lab/07-the-soils-top-layer-from-the-namelist', 'soil_dz1', 0.05, 'cm1.diurnal.soil_top_layer_m'),
            (sun, 'lab/08-the-suns-declination-from-the-namelist', 'sun_decl', 0.0, 'cm1.physics.sun_declination')):
        assert (entry['state'], entry['action']) == ('repaired', 'warn') and 'planned' not in entry
        assert (entry['repair']['patch'], entry['repair']['namelist'], entry['repair']['default']) == (patch, [name], default)
        assert entry['repair']['setting'] == setting and (patches / (patch + '.patch')).exists()
    assert soil['when'] == [{'q': 'soil_layer_ratio', 'outside': [0.9, 1.1]}]
    assert sun['when'] == [{'field': 'rotation.obliquity_deg', 'gt': 5.0},
                           {'config': 'cm1.physics.sun_declination', 'eq': 'equinox'}]
    # The defaults ask for the world's own soil and season, which the two patches let a case hand to CM1.
    assert defaults['diurnal']['soil_top_layer_m'] == 0.01 and defaults['physics']['sun_declination'] == 'from-season'
    # On the Open Moon patch 08's 5 cm lies within a tenth of the day's depth, and the tilt is 1.54 degrees.
    moon = derive.planet(LIB.world('moon'), LIB.scenario('moon/open-moon'))
    assert 0.9 < 0.05 / (0.01 * derive.soil_factor(moon['solar_day_days'])) < 1.1
    assert LIB.world('moon')['rotation']['obliquity_deg'] < 5.0 < LIB.world('mars')['rotation']['obliquity_deg']
    assert schemes['action'] == 'refuse' and schemes['when'][0] == {'q': 'gravity_m_s2', 'ne': 9.81, 'rel_tolerance': 0.005}
    assert {'mynn', 'myj', 'gsfc-lfo', 'lfo', 'goddard'} <= set(schemes['when'][1]['any_in'])
    # Stock NSSL, which patch 15 wires to the run's gravity, has an entry of its own that requires the switch.
    nssl = next(e for e in LIB.registry() if e['id'] == 'cm1-nssl-gravity')
    assert 'nssl' not in schemes['when'][1]['any_in'] and nssl['action'] == 'require-switch'
    assert nssl['repair']['switch'] == 'nssl_gscale' and nssl['repair']['setting'] == 'cm1.physics.nssl_gravity'
    assert defaults['physics']['nssl_gravity'] == 'earth'


def test_plasims_rain_constant_warns_off_earths_gravity_and_the_births_keep_their_envelope():
    """B30 warns where PlaSim evaporates its rain by the constant gamma off Earth's gravity, and names the third value
    of NEVAPPREC, patch 14's, as its repair. With the drops' sizes a second entry asks for a refit where the births'
    calibration leaves its envelope. The defaults keep the constant, so the Open Moon's runs draw the first warning
    and Earth's control draws none."""
    entries = {e['id']: e for e in LIB.registry()}
    b30, births = entries['B30'], entries['exoplasim-rain-births']
    assert (b30['state'], b30['action']) == ('repaired', 'warn') and 'planned' not in b30
    assert (b30['repair']['switch'], b30['repair']['value'], b30['repair']['default']) == ('NEVAPPREC', 2, 1)
    assert b30['repair']['namelist'] == ['NRDROP_JOIN', 'RDROP_WARM', 'RDROP_MELT', 'RDROP_KSC', 'RDROP_RHOEXP',
                                         'RDROP_STEP']
    assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (b30['repair']['patch'] + '.patch')).exists()
    assert b30['when'] == [{'q': 'gravity_m_s2', 'ne': 9.80665, 'rel_tolerance': 1e-3},
                           {'config': 'exoplasim.switches.rain_evaporation', 'ne': 'drop_sizes'}]
    assert (births['state'], births['action']) == ('calibrated', 'require-refit')
    assert births['when'] == [{'config': 'exoplasim.switches.rain_evaporation', 'eq': 'drop_sizes'},
                              {'calibration': 'calibration:plasim-rain-births', 'outside_envelope': True}]
    defaults = LIB.defaults('exoplasim/defaults')
    assert defaults['switches']['rain_evaporation'] == 'gamma'
    assert defaults['calibration']['rain_births'] == 'calibration:plasim-rain-births'
    gravity = lambda world, scenario: derive.planet(LIB.world(world), LIB.scenario(scenario))['gravity_m_s2']
    assert abs(gravity('moon', 'moon/open-moon') / 9.80665 - 1.0) > 1e-3
    assert abs(gravity('earth', 'earth/control') / 9.80665 - 1.0) <= 1e-3


def test_the_betts_miller_schemes_earth_values_warn_off_earth():
    """B39 warns where a run of the simplified Betts-Miller scheme keeps Frierson's 2 h off Earth's gravity, as B30
    warns for gamma, and names the similarity as its repair, a setting of patch 18; it stays open, the scaling being
    untested on the scheme. B34 warns where a run of the scheme leaves PlaSim's 700 hPa top for its shallow clouds off
    Earth's surface pressure, a proposed threshold, and names patch 20's cap. The defaults keep Kuo's scheme, so neither
    entry reaches a default run, and with the scheme the Open Moon draws B39 alone."""
    entries = {e['id']: e for e in LIB.registry()}
    b39, b34 = entries['B39'], entries['B34']
    assert (b39['state'], b39['action']) == ('open', 'warn')
    assert b39['when'] == [{'q': 'gravity_m_s2', 'ne': 9.80665, 'rel_tolerance': 1e-3},
                           {'config': 'exoplasim.switches.convection', 'eq': 'betts_miller'},
                           {'config': 'exoplasim.betts_miller.relaxation_s', 'eq': 7200.0}]
    assert (b39['repair']['namelist'], b39['repair']['default'], b39['repair']['value']) == (['TAU_BM'], 7200.0,
                                                                                            'similarity')
    assert (b34['state'], b34['action']) == ('repaired', 'warn')
    assert b34['when'] == [{'field': 'air.surface_pressure_pa', 'outside': [91192.5, 111457.5]},
                           {'config': 'exoplasim.switches.convection', 'eq': 'betts_miller'},
                           {'config': 'exoplasim.betts_miller.shallow_cap', 'eq': False}]
    assert (b34['repair']['switch'], b34['repair']['value'], b34['repair']['default']) == ('NSHCAP_BM', 1, 0)
    for entry in (b39, b34):
        assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (entry['repair']['patch'] + '.patch')).exists()
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if 'air.surface_pressure_pa' in x)
    assert '# proposed' in line
    defaults = LIB.defaults('exoplasim/defaults')
    assert defaults['switches']['convection'] == 'kuo'
    assert defaults['betts_miller']['relaxation_s'] == 7200.0 and defaults['betts_miller']['shallow_cap'] is True
    assert 91192.5 <= LIB.scenario('earth/control')['air']['surface_pressure_pa'] <= 111457.5
    assert not 91192.5 <= LIB.scenario('moon/open-moon')['air']['surface_pressure_pa'] <= 111457.5


def test_plasims_levels_warn_where_the_lowest_stands_high_and_the_longwave_fit_keeps_its_level_set():
    """B31 warns where the run's lowest full level stands above 345 m at the scenario's scale height, a provisional threshold, and
    names the generated set, the table a study puts in place of the count, as its repair. The Earth control on the
    released ten stays silent; the Open Moon draws the warning on the ten, and Terluna's fifteen silence it. A
    longwave correction read outside its envelope, whose dimensions hold the level set, asks for a refit."""
    entries = {e['id']: e for e in LIB.registry()}
    b31, fit = entries['B31'], entries['exoplasim-longwave-fit']
    assert (b31['state'], b31['action']) == ('repaired', 'warn') and 'planned' not in b31
    assert b31['when'] == [{'q': 'exoplasim_lowest_level_m', 'gt': 345.0}]
    assert (b31['repair']['setting'], b31['repair']['default']) == ('exoplasim.levels', 10)
    assert b31['repair']['namelist'] == ['NEQSIG', 'SIGH', 'TFRC']
    defaults = LIB.defaults('exoplasim/defaults')
    assert defaults['levels'] == b31['repair']['default']
    height = lambda world, scenario, run: derive.planet(LIB.world(world), LIB.scenario(scenario),
                                                        exoplasim=run)['exoplasim_lowest_level_m']
    fifteen = {**defaults, 'levels': dict(scale_height_m=51000.0, upper=6, interfaces_m=[
        15500.0, 11500.0, 9000.0, 7000.0, 5000.0, 3100.0, 1730.0, 600.0])}
    assert height('earth', 'earth/control', defaults) < 345.0 < height('moon', 'moon/open-moon', defaults)
    assert height('waterworld-seed', 'waterworld-seed/gaean-1bar', defaults) > 345.0
    assert height('moon', 'moon/open-moon', fifteen) < 345.0
    assert (fit['state'], fit['action']) == ('calibrated', 'require-refit')
    assert fit['when'] == [{'config': 'exoplasim.switches.longwave_correction', 'eq': True},
                           {'calibration': 'calibration:plasim-longwave', 'outside_envelope': True}]
    assert defaults['calibration']['longwave'] == 'calibration:plasim-longwave'
    assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (fit['repair']['patch'] + '.patch')).exists()
    # The correction's rows are applied under the calibration's exponent, patch 27's entry, 4 by default.
    exponent = fit['repair']['exponent']
    assert (exponent['namelist'], exponent['default']) == (['NLWCEXP'], 4)
    assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (exponent['patch'] + '.patch')).exists()


def test_a_study_generates_a_runs_level_set_by_setting_a_table_in_place_of_the_count(tmp_path):
    """The defaults state the released model's count, and a study's [set] puts a generated set's table in its place:
    Terluna's values for the Open Moon give its fifteen levels, and the run's hash follows the table."""
    study = _probe(tmp_path, '''
        [gcm.ten]
        model = "exoplasim"
        extends = "exoplasim/defaults"
        model_years = 1

        [gcm.fifteen]
        extends = "ten"

        [gcm.fifteen.set.levels]
        scale_height_m = 51000.0
        upper = 6
        interfaces_m = [15500.0, 11500.0, 9000.0, 7000.0, 5000.0, 3100.0, 1730.0, 600.0]

        [gcm.at_the_scenarios]
        extends = "ten"
        set = { "levels" = { scale_height_m = "scenario", upper = 9, interfaces_m = [600] } }
        ''')
    ten, fifteen, scenarios = (study.gcm[name] for name in ('ten', 'fifteen', 'at_the_scenarios'))
    assert ten.settings['levels'] == 10 and derive.level_count(ten.settings) == 10
    assert fifteen.set_paths == {'levels'} and derive.level_count(fifteen.settings) == 15
    assert len({ten.settings_hash, fifteen.settings_hash, scenarios.settings_hash}) == 3
    found = derive.levels(fifteen.settings)
    assert [round(x, 4) for x in found['half_levels']] == [
        0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666, 0.9883, 1.0]
    moon, open_moon = LIB.world('moon'), LIB.scenario('moon/open-moon')
    eleven = derive.levels(scenarios.settings, moon, open_moon)
    assert eleven['count'] == 11 and eleven['half_levels'][9:] == (0.9886, 1.0) and eleven['interfaces_m'] == (600.0,)


def test_a_case_damped_below_the_gcms_convection_is_refused_by_a_proposed_rule():
    """The case writer's forcing refuses a case whose Rayleigh layer begins below the GCM's convection's top plus one
    layer (PLAN.md, proposed), and the registry states the rule as proposed, bounded and refusing, on the clearance the
    forcing computes (python/climate/crm/gcm_site.py, damping_clearance_m)."""
    from climate.crm import gcm_site
    entry = {e['id']: e for e in LIB.registry()}['cm1-damping-below-convection']
    assert (entry['state'], entry['action'], entry['model']) == ('bounded', 'refuse', 'cm1')
    assert entry['when'] == [{'q': 'cm1_damping_clearance_m', 'lt': 0.0}]
    text = (LAB / 'registry' / 'earth_assumptions.toml').read_text()
    line = next(x for x in text.splitlines() if 'cm1_damping_clearance_m' in x)
    assert '# proposed' in line and 'proposed' in entry['note']
    assert hasattr(gcm_site, 'damping_clearance_m') and hasattr(gcm_site, 'check_damping')


def test_the_registrys_config_paths_name_fields_of_the_defaults():
    for entry in LIB.registry():
        for test in entry['when']:
            if 'config' in test:
                model, _, path = test['config'].partition('.')
                get_path(LIB.defaults(f'{model}/defaults'), path)


# The hash.

def test_the_canonical_form_is_pinned():
    assert spec_hash({'b': [1.5, 'x'], 'a': 1, 'purpose': 'left out'}) == (
        '253252306831c7a53e616d2fac19ec1f21555d2c739d3366d5fa6399d3cce7be')


def test_the_hash_ignores_layout_comments_and_descriptions(tmp_path):
    root = _copy_lab(tmp_path)
    path = root / 'studies' / 'open-moon.toml'
    lines = [line.split('  #')[0].rstrip() for line in path.read_text().splitlines() if not line.startswith('#')]
    text = '\n'.join(lines).replace('purpose = "the 45 N ring on the design case"', 'purpose = "another"')
    path.write_text(text)
    before, after = LIB.study('open-moon').crm['ring_45n'], Library(root).study('open-moon').crm['ring_45n']
    assert after.settings['purpose'] == 'another' and after.settings_hash == before.settings_hash
    assert spec_hash({**before.settings, 'latitude_deg': 44.0}) != before.settings_hash


def test_variants_added_along_a_chain_resolve_as_variants_added_at_once(tmp_path):
    study = _probe(tmp_path, '''
        [crm.at_once]
        model = "cm1"
        extends = "cm1/defaults"
        variants = ["terrain", "sea", "twilight"]
        latitude_deg = 45.0

        [crm.first]
        model = "cm1"
        extends = "cm1/defaults"
        variants = ["twilight"]
        latitude_deg = 45.0

        [crm.then]
        extends = "first"
        variants = ["sea", "terrain"]
        ''')
    at_once, then = study.crm['at_once'], study.crm['then']
    assert then.settings['patches'] == at_once.settings['patches'] == [
        'series-core', 'series-lab', 'series-terrain', 'series-sea', 'series-twilight']
    assert then.settings_hash == at_once.settings_hash and then.delta['variants'] == ['terrain', 'sea']


def test_set_paths_gather_along_a_chain_and_descriptions_stay_with_their_item(tmp_path):
    study = _probe(tmp_path, '''
        [crm.c]
        model = "cm1"
        extends = "cm1/defaults"
        latitude_deg = 45.0
        purpose = "the parent"
        set = { "diurnal.soil_top_layer_m" = 0.05 }

        [crm.d]
        extends = "c"
        set = { "unscaled.damping_base_fraction" = 0.8 }
        ''')
    c, d = study.crm['c'], study.crm['d']
    assert c.set_paths == {'diurnal.soil_top_layer_m'}
    assert d.set_paths == {'diurnal.soil_top_layer_m', 'unscaled.damping_base_fraction'}
    assert c.settings['purpose'] == 'the parent' and 'purpose' not in d.settings


# Studies that extend studies.

def test_a_study_extending_open_moon_takes_its_runs_and_cases(tmp_path):
    study = _probe(tmp_path, '', head=STUDY_HEAD.replace('scenario = "moon/open-moon"\n', 'extends = "open-moon"\n'))
    own = LIB.study('open-moon')
    assert study.parent == 'open-moon' and study.scenario == own.scenario
    for table in ('gcm', 'crm'):
        mine, theirs = getattr(study, table), getattr(own, table)
        assert set(mine) == set(theirs)
        for name in mine:
            assert mine[name].settings_hash == theirs[name].settings_hash


# Refusals.

@pytest.mark.parametrize('body, message', [
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nvariants = ["sea"]\n', 'requires'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nvariants = ["glacier"]\n', 'not defined'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nset = { "physics.twilight_typo" = "full" }\n', 'names no field'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nthreads = 8\n', 'outside [set]'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\n[crm.d]\nextends = "c"\nsurface_output = true\n', 'adds'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nset = { "variants" = ["electrified"] }\n', 'structural'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nset = { "model" = "exoplasim" }\n', 'structural'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\n[crm.c.set]\nphysics.twilight = "full"\n', 'would drop'),
    ('[gcm.g]\nmodel = "exoplasim"\nextends = "exoplasim/defaults"\nmodel_years = 20\n'
     '[gcm.h]\nextends = "g"\nmodel_years = 20.0\n', 'changes its parent'),
    ('[crm.c]\nmodel = "cm1"\nextends = "c"\n', 'extends itself'),
    ('[crm.c]\nmodel = "cm1"\nextends = "exoplasim/defaults"\n', 'a cm1 item extends'),
    ('[gcm.g]\nmodel = "exoplasim"\nextends = "exoplasim/defaults"\nmodel_years = 20\n'
     '[gcm.h]\nextends = "g"\nset = { "initial" = { from = "nowhere", model_year = 1 } }\n', 'starts from'),
    ('[gcm.g]\nmodel = "exoplasim"\nextends = "exoplasim/defaults"\nmodel_years = 20\n'
     '[gcm.h]\nextends = "g"\nset = { "initial" = { from = "g", model_year = 20 } }\n', 'model year 20'),
    ('[gcm.g]\nmodel = "exoplasim"\nextends = "exoplasim/defaults"\nmodel_years = 20\n'
     '[gcm.h]\nextends = "g"\nset = { "initial" = { from = "i", model_year = 1 } }\n'
     '[gcm.i]\nextends = "g"\nset = { "initial" = { from = "h", model_year = 1 } }\n', 'in a loop'),
    ('[gcm.g]\nmodel = "exoplasim"\nextends = "exoplasim/defaults"\nmodel_years = 20\n'
     '[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nforced_by = "g"\nreference_model_years = [10, 20]\n', 'outside the 20'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nforced_by = "missing"\n', 'forced_by'),
    ('[crm.c]\nmodel = "cm1"\nextends = "cm1/defaults"\nkind = "box"\nsite = { ring = "c" }\n', 'not another ring'),
    ('[cases]\n', 'unknown top-level'),
    ('[compatibility]\ngravity = "gm-over-r2"\n', 'unknown top-level'),
])
def test_ill_formed_studies_are_refused(tmp_path, body, message):
    with _refused(message):
        _probe(tmp_path, body)


def test_a_variant_may_not_change_what_its_parent_set(tmp_path):
    with _refused('would change'):
        _probe(tmp_path, '''
            [crm.c]
            model = "cm1"
            extends = "cm1/defaults"
            set = { "physics.twilight" = "half" }

            [crm.d]
            extends = "c"
            variants = ["twilight"]
            ''')


def test_variants_that_disagree_or_reach_past_the_defaults_are_refused(tmp_path):
    root = _copy_lab(tmp_path)
    defaults = root / 'configs' / 'cm1' / 'defaults.toml'
    defaults.write_text(defaults.read_text() + textwrap.dedent('''
        [variants.dark]
        set = { "physics.twilight" = "none-at-all" }

        [variants.stray]
        set = { "physics.glow" = "on" }
        '''))
    for variants, message in ((['twilight', 'dark'], 'differently'), (['stray'], 'the defaults lack')):
        (root / 'studies' / 'probe.toml').write_text(STUDY_HEAD + textwrap.dedent(f'''
            [crm.c]
            model = "cm1"
            extends = "cm1/defaults"
            variants = {variants}
            '''.replace("'", '"')))
        with _refused(message):
            Library(root).study('probe')


@pytest.mark.parametrize('edit, call, message', [
    (('studies/open-moon.toml', 'id = "open-moon"', 'id = "open-sea"'), ('study', 'open-moon'), 'states id'),
    (('worlds/earth/world.toml', 'worldlab.world/0', 'worldlab.planet/0'), ('world', 'earth'), 'schema'),
    (('worlds/moon/scenarios/open-moon-1.0atm.toml', 'extends = "moon/open-moon"', 'extends = "moon/open-moon-1.0atm"'),
     ('scenario', 'moon/open-moon-1.0atm'), 'extends itself'),
    (('worlds/moon/world.toml', 'from_host = "earth"', 'from_host = "moon"'), ('world', 'moon'), 'from itself'),
    (('worlds/moon/world.toml', 'from_host = "earth"', 'from_host = "earth"\neccentricity = 0.05'),
     ('world', 'moon'), 'beside orbit.from_host'),
    (('registry/earth_assumptions.toml', 'id = "B1"', 'id = "A1"'), ('registry',), 'repeated'),
    (('registry/earth_assumptions.toml', 'action = "require-build"', 'action = "require-a-miracle"'), ('registry',), 'action'),
    (('worlds/earth/world.toml', 'radius_m = 6371000.0', 'radius_m = '), ('world', 'earth'), 'world.toml'),
])
def test_ill_formed_files_are_refused(tmp_path, edit, call, message):
    root = _copy_lab(tmp_path)
    path, old, new = edit
    target = root / path
    text = target.read_text()
    assert old in text
    target.write_text(text.replace(old, new, 1))
    with _refused(message):
        getattr(Library(root), call[0])(*call[1:])


def test_an_unquoted_dotted_key_in_a_scenarios_set_is_refused(tmp_path):
    root = _copy_lab(tmp_path)
    path = root / 'worlds' / 'moon' / 'scenarios' / 'open-moon-1.0atm.toml'
    path.write_text(path.read_text().replace('"air.surface_pressure_pa" = 101325.0', 'air.surface_pressure_pa = 101325.0'))
    with _refused('would drop'):
        Library(root).scenario('moon/open-moon-1.0atm')
