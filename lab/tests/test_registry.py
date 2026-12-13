"""The registry's checks (worldlab.registry): each comparison on its own, a field a world leaves out, and the CM1 entries a
sea box on the Open Moon meets, evaluated as the case writer and the job wrapper evaluate them."""
import json

import pytest

from worldlab import registry
from worldlab.spec import LAB, Library, SpecError, get_path

LIB = Library()
ENTRIES = LIB.registry()


def test_each_comparison_holds_as_its_name_says():
    assert registry.holds({'q': 'g', 'eq': 9.81, 'rel_tolerance': 1e-3}, 9.80665)
    assert not registry.holds({'q': 'g', 'eq': 9.81}, 9.80665)
    assert registry.holds({'q': 'g', 'ne': 9.81, 'rel_tolerance': 1e-6}, 1.62)
    assert registry.holds({'q': 'x', 'lt': 1.62}, 1.6) and not registry.holds({'q': 'x', 'lt': 1.62}, 1.6242)
    assert registry.holds({'q': 'x', 'gt': 0.01}, 0.03)
    assert registry.holds({'q': 'x', 'outside': [0.9, 1.1]}, 5.0) and not registry.holds({'q': 'x', 'outside': [0.9, 1.1]}, 1.0)
    assert registry.holds({'config': 'cm1.physics', 'any_in': ['mynn']}, {'pbl': 'mynn', 'radiation': 'rrtmg'})
    assert not registry.holds({'config': 'cm1.physics', 'any_in': ['mynn']}, {'pbl': 'cm1-simple'})
    assert registry.holds({'config': 'cm1.x', 'ne': True}, False) and not registry.holds({'config': 'cm1.x', 'ne': True}, True)
    assert registry.holds({'config': 'cm1.x', 'ne': True}, 1)            # 1 is no logical: a bool is matched as a bool
    # A field the world leaves out holds no value: ne holds, every other comparison fails.
    assert registry.holds({'field': 'rotation.locked_to', 'ne': 'star'}, registry.MISSING)
    assert not registry.holds({'field': 'rotation.locked_to', 'eq': 'star'}, registry.MISSING)
    with pytest.raises(SpecError):
        registry.holds({'q': 'x', 'gt': 1.0, 'lt': 2.0}, 1.5)
    with pytest.raises(SpecError):
        registry.holds({'q': 'x', 'gt': 1.0}, 'text')


def _context(**changes) -> dict:
    """A sea box's context on the Open Moon: CM1's defaults with Beljaars's gust over water, as the coupling study's
    boxes take it, and the box's quantities."""
    settings = json.loads(json.dumps({k: v for k, v in LIB.defaults('cm1/defaults').items() if k not in ('schema', 'id')}))
    settings['physics']['gust_over_water'] = 'beljaars'
    q = dict(gravity_m_s2=1.6242107, scale_height_over_radius=0.0302, chapman_horizon=7.2, soil_layer_ratio=1.0,
             cm1_damping_clearance_m=20800.0, lowest_level_pressure_hpa=1214.6, cm1_build_gravity_departure=0.0,
             air_majority_gas='N2', air_n2_o2_share=0.9898, air_condensable='H2O')
    for path, value in changes.items():
        if path in q:
            q[path] = value
        else:
            node = settings
            parts = path.split('.')
            for part in parts[:-1]:
                node = node[part]
            node[parts[-1]] = value
    return dict(q=q, world=LIB.world('moon'), scenario=LIB.scenario('moon/open-moon'), settings=settings)


def test_a_sea_box_on_the_open_moon_draws_its_warnings_and_nothing_stops_it():
    """On the Open Moon the box draws B21 (H/R 0.03), B22 (its ground at 1,215 hPa beyond RRTMG's tables) and B38
    (Earth's warm rain); A9, B1, B28, B35, the soil, the Sun, the rain's range and the damping stay silent, the case
    taking each repair or lying within each bound. ExoPlaSim's entries are left to ExoPlaSim's runs."""
    checks = registry.evaluate(ENTRIES, 'cm1', _context())
    assert [w['id'] for w in checks['warnings']] == ['B21', 'B22', 'B38']
    assert checks['stops'] == [] and checks['unevaluated'] == [] and checks['unused_overrides'] == []
    assert {'A9', 'B1', 'B28', 'B35', 'B38', 'cm1-damping-below-convection', 'cm1-rain-limits-range', 'cm1-soil-day',
            'cm1-equinox-sun', 'cm1-earth-g-schemes', 'cm1-nssl-gravity', 'air-majority-gas', 'air-minor-gases',
            'air-condensable'} <= set(checks['checked'])
    assert 'A1' not in checks['checked'] and 'B30' not in checks['checked']
    assert registry.require(checks, 'probe') is checks


@pytest.mark.parametrize('changes, stops, warns', [
    (dict(**{'physics.pbl_per_mass': False}), ['A9'], []),
    (dict(cm1_build_gravity_departure=(9.81 - 1.6242107) / 1.6242107), ['B1'], []),
    (dict(cm1_damping_clearance_m=-500.0), ['cm1-damping-below-convection'], []),
    (dict(**{'physics.gust_over_water': 'mm5'}), [], ['B35']),
    (dict(**{'physics.rain_size_limits': 'earth'}), [], ['B28']),
    (dict(soil_layer_ratio=0.2), [], ['cm1-soil-day']),
    (dict(gravity_m_s2=1.5), [], ['cm1-rain-limits-range']),
    (dict(**{'physics.pbl': 'mynn'}), ['cm1-earth-g-schemes'], []),
    (dict(**{'physics.microphysics': 'nssl'}), ['cm1-nssl-gravity'], []),
    (dict(**{'physics.microphysics': 'nssl', 'physics.nssl_gravity': 'world'}), [], []),
    (dict(**{'physics.microphysics': 'nssl', 'gravity_m_s2': 9.81}), [], []),
    (dict(**{'physics.microphysics': 'wsm6', 'physics.nssl_gravity': 'world'}), ['cm1-earth-g-schemes'], []),
])
def test_each_cm1_entry_acts_where_its_condition_holds(changes, stops, warns):
    checks = registry.evaluate(ENTRIES, 'cm1', _context(**changes))
    assert [s['id'] for s in checks['stops']] == stops
    assert set(warns) <= {w['id'] for w in checks['warnings']}
    if stops:
        with pytest.raises(registry.Refused, match=stops[0]):
            registry.require(checks, 'probe')


def test_an_override_lets_a_run_past_an_entry_and_is_kept_with_its_justification():
    checks = registry.evaluate(ENTRIES, 'cm1', _context(**{'physics.pbl_per_mass': False}),
                               {'A9': 'a test', 'B28': 'an override that stops nothing'})
    assert checks['stops'] == [] and checks['overridden'][0]['id'] == 'A9'
    assert checks['overridden'][0]['justification'] == 'a test' and checks['unused_overrides'] == ['B28']


def test_an_entry_whose_quantity_the_run_lacks_is_reported_unevaluated():
    ctx = _context()
    del ctx['q']['soil_layer_ratio']
    checks = registry.evaluate(ENTRIES, 'cm1', ctx)
    assert checks['unevaluated'] == [dict(id='cm1-soil-day', lacks='quantity soil_layer_ratio')]


def test_a9_and_b35_stand_with_their_repairs_and_the_defaults_hold_their_settings():
    """A9 requires the boundary layer's fix wherever the simple boundary layer runs, so CM1's defaults take it on;
    B35 warns of the MM5 gust over water off Earth's gravity, the fix opt-in until the Earth control's test. B1 tests
    the build's compiled gravity against the world's, so a build that compiles the world's in passes, and a build told
    the world by its namelist stays refused until plan stage 3's checks make it require-switch."""
    entries = {e['id']: e for e in ENTRIES}
    a9, b35, b1 = entries['A9'], entries['B35'], entries['B1']
    patches = LAB.parent / 'models' / 'cm1' / 'patches'
    assert (a9['state'], a9['action']) == ('repaired', 'require-switch')
    assert (b35['state'], b35['action']) == ('repaired', 'warn')
    for entry, switch in ((a9, 'ipbl2_per_mass'), (b35, 'gust_over_water')):
        assert entry['repair']['switch'] == switch and (patches / (entry['repair']['patch'] + '.patch')).exists()
        assert (entry['repair']['value'], entry['repair']['default']) == (1, 0)
    defaults = LIB.defaults('cm1/defaults')
    assert get_path(defaults, 'physics.pbl_per_mass') is True and get_path(defaults, 'physics.gust_over_water') == 'mm5'
    assert b1['when'][1] == {'q': 'cm1_build_gravity_departure', 'gt': 1e-6} and b1['action'] == 'require-build'


def test_a_stopping_entry_the_context_cannot_evaluate_stops_the_run_unless_overridden():
    """A refusing or requiring entry whose quantity the context lacks, or holds as NaN, stops the run as one that holds
    would, since the lab can show neither that it holds nor that it fails; an override lets the run past it, and a
    test that fails decides the entry whatever another test lacks."""
    ctx = _context()
    del ctx['q']['cm1_damping_clearance_m']
    checks = registry.evaluate(ENTRIES, 'cm1', ctx)
    assert [(s['id'], s['lacks']) for s in checks['stops']] == [('cm1-damping-below-convection',
                                                                  'quantity cm1_damping_clearance_m')]
    with pytest.raises(registry.Refused, match='unevaluated, lacking quantity cm1_damping_clearance_m'):
        registry.require(checks, 'probe')
    assert registry.evaluate(ENTRIES, 'cm1', ctx, {'cm1-damping-below-convection': 'a test'})['stops'] == []
    nan = _context(cm1_build_gravity_departure=float('nan'))
    assert [s['id'] for s in registry.evaluate(ENTRIES, 'cm1', nan)['stops']] == ['B1']
    # B1's first test fails at Earth's gravity, so the entry holds nothing whatever its second lacks.
    earth = _context(gravity_m_s2=9.81, cm1_build_gravity_departure=float('nan'))
    assert registry.evaluate(ENTRIES, 'cm1', earth)['stops'] == []


def _air(scenario: str, **air) -> dict:
    """A scenario with fields of its air restated; a field given None is left out."""
    made = json.loads(json.dumps(LIB.scenario(scenario)))
    for name, value in air.items():
        if value is None:
            made['air'].pop(name, None)
        else:
            made['air'][name] = value
    return made


def test_an_air_outside_nitrogen_oxygen_air_with_water_is_refused_for_both_models(tmp_path):
    """The three entries on the air's class refuse ExoPlaSim and CM1 for a dry air whose largest gas is other than
    nitrogen or oxygen, for one in which nitrogen and oxygen together hold less than 0.95 of the mole fractions, a
    proposed bound, and for an air whose condensable is other than water. Every seed scenario lies inside the
    class, near 0.99, and stops on none. An air of CO2, as Mars's own, and one of argon are refused by the first
    two; an air of 40% nitrogen and 39% CO2, whose largest gas is nitrogen, by the second alone; an air mostly of
    oxygen passes; and a nitrogen air that rains methane, as Titan's, is refused by the third alone. An override
    with its justification lets a run past, and a context without the quantities stops, unevaluated. CM1 meets
    the entries on its case's context, and ExoPlaSim's run writer evaluates the three before it makes a file."""
    from worldlab import derive
    entries = {e['id']: e for e in ENTRIES}
    majority, minor, condensable = entries['air-majority-gas'], entries['air-minor-gases'], entries['air-condensable']
    for entry in (majority, minor, condensable):
        assert (entry['state'], entry['action']) == ('open', 'refuse') and registry.models(entry) == {'exoplasim', 'cm1'}
    assert majority['when'] == [{'q': 'air_majority_gas', 'ne': 'N2'}, {'q': 'air_majority_gas', 'ne': 'O2'}]
    assert minor['when'] == [{'q': 'air_n2_o2_share', 'lt': 0.95}]
    assert condensable['when'] == [{'q': 'air_condensable', 'ne': 'H2O'}]
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if 'air_n2_o2_share' in x and 'lt' in x)
    assert '# proposed' in line
    ours = {'air-majority-gas', 'air-minor-gases', 'air-condensable'}
    stopped = lambda model, ctx, **kw: {s['id'] for s in registry.evaluate(ENTRIES, model, ctx, **kw)['stops']} & ours

    shares = {}
    for world, scenario in (('moon', 'moon/open-moon'), ('moon', 'moon/open-moon-1.0atm'), ('earth', 'earth/control'),
                            ('mars', 'mars/breathable-1bar'), ('waterworld-seed', 'waterworld-seed/gaean-1bar')):
        ctx = _plasim_context(world, scenario)
        assert (ctx['q']['air_majority_gas'], ctx['q']['air_condensable']) == ('N2', 'H2O')
        assert stopped('exoplasim', ctx) == set() and 'condensable' not in ctx['scenario']['air']
        shares[scenario] = ctx['q']['air_n2_o2_share']
    assert {name: round(share, 4) for name, share in shares.items()} == {
        'moon/open-moon': 0.9898, 'moon/open-moon-1.0atm': 0.9903, 'earth/control': 0.9903,
        'mars/breathable-1bar': 0.9903, 'waterworld-seed/gaean-1bar': 0.9903}
    assert stopped('cm1', _context()) == set()

    def plasim(scenario: dict) -> dict:
        settings = json.loads(json.dumps({k: v for k, v in LIB.defaults('exoplasim/defaults').items()
                                          if k not in ('schema', 'id')}))
        mars = LIB.world('mars')
        return dict(q=derive.planet(mars, scenario, exoplasim=settings), world=mars, scenario=scenario, settings=settings)

    thin = dict(o2_partial_pressure_pa=None, ar_per_n2=None)
    co2 = plasim(_air('mars/breathable-1bar', co2_ppm=953000.0, o2_mole_fraction=0.0013, ar_mole_fraction=0.016, **thin))
    assert co2['q']['air_majority_gas'] == 'CO2' and co2['q']['air_n2_o2_share'] == pytest.approx(0.031)
    assert stopped('exoplasim', co2) == {'air-majority-gas', 'air-minor-gases'}
    argon = plasim(_air('mars/breathable-1bar', o2_mole_fraction=0.1, ar_mole_fraction=0.6, **thin))
    assert argon['q']['air_majority_gas'] == 'Ar' and stopped('exoplasim', argon) == {'air-majority-gas', 'air-minor-gases'}
    oxygen = plasim(_air('mars/breathable-1bar', o2_mole_fraction=0.6, ar_mole_fraction=0.01, **thin))
    assert oxygen['q']['air_majority_gas'] == 'O2' and oxygen['q']['air_n2_o2_share'] == pytest.approx(0.9896)
    assert stopped('exoplasim', oxygen) == set()
    # the air the largest gas alone let through: 40% nitrogen, 39% CO2, 20% oxygen and 1% argon
    mixed = plasim(_air('mars/breathable-1bar', co2_ppm=390000.0, o2_mole_fraction=0.2, ar_mole_fraction=0.01, **thin))
    assert mixed['q']['air_majority_gas'] == 'N2' and mixed['q']['mole_fractions']['N2'] == pytest.approx(0.40)
    assert mixed['q']['air_n2_o2_share'] == pytest.approx(0.60) and stopped('exoplasim', mixed) == {'air-minor-gases'}
    # the bound's edge: the entry holds below 0.95, so an air at the bound passes and one a hair below is refused
    assert stopped('cm1', _context(air_n2_o2_share=0.95)) == set()
    assert stopped('cm1', _context(air_n2_o2_share=0.95 - 1e-9)) == {'air-minor-gases'}
    assert stopped('cm1', _context(air_n2_o2_share=0.60)) == {'air-minor-gases'}
    for argon_share, refused in ((0.04, set()), (0.06, {'air-minor-gases'})):      # 0.9596 and 0.9396 of N2 and O2
        ctx = plasim(_air('mars/breathable-1bar', o2_mole_fraction=0.2, ar_mole_fraction=argon_share, **thin))
        assert ctx['q']['air_n2_o2_share'] == pytest.approx(1.0 - 0.0004 - argon_share)
        assert stopped('exoplasim', ctx) == refused
    methane = plasim(_air('mars/breathable-1bar', condensable='CH4'))
    assert (methane['q']['air_majority_gas'], methane['q']['air_condensable']) == ('N2', 'CH4')
    assert stopped('exoplasim', methane) == {'air-condensable'}
    with pytest.raises(SpecError, match="the air's condensable is a substance by name"):
        derive.condensable(_air('mars/breathable-1bar', condensable=2))

    # CM1 meets the same three entries on its case's context
    assert stopped('cm1', _context(air_majority_gas='CO2')) == {'air-majority-gas'}
    assert stopped('cm1', _context(air_condensable='CH4')) == {'air-condensable'}
    with pytest.raises(registry.Refused, match='air-majority-gas'):
        registry.require(registry.evaluate(ENTRIES, 'cm1', _context(air_majority_gas='CO2')), 'probe')
    with pytest.raises(registry.Refused, match='air-minor-gases'):
        registry.require(registry.evaluate(ENTRIES, 'cm1', _context(air_n2_o2_share=0.60)), 'probe')
    past = registry.evaluate(ENTRIES, 'cm1', _context(air_majority_gas='CO2'),
                             {'air-majority-gas': "a test of the models' reach in an air of CO2"})
    assert past['stops'] == [] and [o['id'] for o in past['overridden']] == ['air-majority-gas']
    past = registry.evaluate(ENTRIES, 'cm1', _context(air_n2_o2_share=0.60),
                             {'air-minor-gases': 'a test of the models in an air two fifths CO2'})
    assert past['stops'] == [] and [o['id'] for o in past['overridden']] == ['air-minor-gases']
    assert past['overridden'][0]['justification'] == 'a test of the models in an air two fifths CO2'
    # ExoPlaSim's run writer holds a run to the three entries, the rest of its entries waiting for plan stage 6
    from worldlab import exoplasim as ex
    assert ex.AIR_CLASS == ('air-majority-gas', 'air-minor-gases', 'air-condensable')
    assert ex.air_class(LIB.scenario('earth/control'))['checked'] == list(ex.AIR_CLASS)
    with pytest.raises(registry.Refused, match='air-majority-gas'):
        ex.air_class(co2['scenario'])
    with pytest.raises(registry.Refused, match='air-minor-gases') as refused:
        ex.air_class(mixed['scenario'])
    assert [e['id'] for e in refused.value.entries] == ['air-minor-gases']
    with pytest.raises(registry.Refused, match='air-minor-gases'):      # an override of one entry leaves the other
        ex.air_class(co2['scenario'], overrides={'air-majority-gas': 'a test of the writer'})
    held = ex.air_class(co2['scenario'], overrides={'air-majority-gas': 'a test of the writer',
                                                    'air-minor-gases': 'a test of the writer'})
    assert [o['id'] for o in held['overridden']] == ['air-majority-gas', 'air-minor-gases'] and held['stops'] == []
    held = ex.air_class(mixed['scenario'], overrides={'air-minor-gases': 'a test of the writer'})
    assert [o['id'] for o in held['overridden']] == ['air-minor-gases'] and held['stops'] == []
    with pytest.raises(registry.Refused, match='air-condensable'):
        ex.write_run(tmp_path / 'run', LIB.world('mars'), methane['scenario'], {}, calibrations=None)
    with pytest.raises(registry.Refused, match='air-minor-gases'):
        ex.write_run(tmp_path / 'run', LIB.world('mars'), mixed['scenario'], {}, calibrations=None)
    assert not (tmp_path / 'run').exists()
    bare = _context()
    del bare['q']['air_majority_gas'], bare['q']['air_n2_o2_share'], bare['q']['air_condensable']
    lacking = registry.evaluate(ENTRIES, 'cm1', bare)
    assert {(s['id'], s['lacks']) for s in lacking['stops']} == {('air-majority-gas', 'quantity air_majority_gas'),
                                                                  ('air-minor-gases', 'quantity air_n2_o2_share'),
                                                                  ('air-condensable', 'quantity air_condensable')}


def _plasim_context(world: str, scenario: str, **switches) -> dict:
    """An ExoPlaSim run's context: its defaults with `switches`, and the planet record under them."""
    settings = json.loads(json.dumps({k: v for k, v in LIB.defaults('exoplasim/defaults').items()
                                      if k not in ('schema', 'id')}))
    settings['switches'].update(switches)
    w, s = LIB.world(world), LIB.scenario(scenario)
    from worldlab import derive
    return dict(q=derive.planet(w, s, exoplasim=settings), world=w, scenario=s, settings=settings)


def test_a14_warns_where_plasims_dynamics_step_departs_from_the_physics_step_and_the_run_keeps_it():
    """A14 warns where PlaSim's own step of the dynamics, sidereal_day/ntspd, departs more than 1% from the physics'
    step, a proposed threshold, and the run keeps that step: the Open Moon, 8.3% short, and the seed waterworld locked
    to its star, alike; the Earth control's 0.27% and Mars's 0.50% stay silent. With patch 22's physics' step the Moon
    draws no warning. The entry names patch 22's switch with its identity default."""
    entry = {e['id']: e for e in ENTRIES}['A14']
    assert (entry['state'], entry['action']) == ('repaired', 'warn')
    assert entry['when'] == [{'q': 'exoplasim_dynamics_step_departure', 'outside': [-0.01, 0.01]},
                             {'config': 'exoplasim.switches.dynamics_step', 'ne': 'physics'}]
    assert (entry['repair']['switch'], entry['repair']['value'], entry['repair']['default']) == ('NDYNSTEP', 1, 0)
    assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (entry['repair']['patch'] + '.patch')).exists()
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if 'exoplasim_dynamics_step_departure' in x and 'outside' in x)
    assert '# proposed' in line
    warned = lambda *case, **switches: 'A14' in {w['id'] for w in registry.evaluate(
        ENTRIES, 'exoplasim', _plasim_context(*case, **switches))['warnings']}
    assert warned('moon', 'moon/open-moon') and warned('waterworld-seed', 'waterworld-seed/gaean-1bar')
    assert not warned('moon', 'moon/open-moon', dynamics_step='physics')
    assert not warned('earth', 'earth/control') and not warned('mars', 'mars/breathable-1bar')
    checks = registry.evaluate(ENTRIES, 'exoplasim', _plasim_context('moon', 'moon/open-moon'))
    assert 'A14' in checks['checked'] and 'A14' not in {s['id'] for s in checks['stops']}
    # A CM1 case leaves the entry to ExoPlaSim's runs.
    assert 'A14' not in registry.evaluate(ENTRIES, 'cm1', _context())['checked']


def test_a15_warns_where_a_damping_time_acts_far_from_its_stated_length_and_the_run_keeps_plasims_conversion():
    """A15 warns where PlaSim's conversion by the 24-hour day makes a damping time act over a length more than 10% from
    its statement, a proposed threshold, and the run keeps that conversion: the Open Moon, where each time acts over
    27.3 times its length, and the seed waterworld locked to its star, alike; the Earth control's 0.27% and Mars's 2.6%
    stay silent. With patch 23's stated lengths the Moon draws no warning, whichever step its dynamics take, and A14's
    warning stands or falls by its own switch. The entry names patch 23's switch with its identity default."""
    entry = {e['id']: e for e in ENTRIES}['A15']
    assert (entry['state'], entry['action']) == ('repaired', 'warn')
    assert entry['when'] == [{'q': 'exoplasim_damping_time_departure', 'outside': [-0.1, 0.1]},
                             {'config': 'exoplasim.switches.damping_times', 'ne': 'stated'}]
    assert (entry['repair']['switch'], entry['repair']['value'], entry['repair']['default']) == ('NDAMPTIME', 1, 0)
    assert (LAB.parent / 'models' / 'exoplasim' / 'patches' / (entry['repair']['patch'] + '.patch')).exists()
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if 'exoplasim_damping_time_departure' in x and 'outside' in x)
    assert '# proposed' in line
    warnings = lambda *case, **switches: {w['id'] for w in registry.evaluate(
        ENTRIES, 'exoplasim', _plasim_context(*case, **switches))['warnings']} & {'A14', 'A15'}
    assert warnings('moon', 'moon/open-moon') == {'A14', 'A15'} == warnings('waterworld-seed', 'waterworld-seed/gaean-1bar')
    assert warnings('moon', 'moon/open-moon', damping_times='stated') == {'A14'}
    assert warnings('moon', 'moon/open-moon', dynamics_step='physics') == {'A15'}
    assert warnings('moon', 'moon/open-moon', damping_times='stated', dynamics_step='physics') == set()
    assert warnings('earth', 'earth/control') == set() == warnings('mars', 'mars/breathable-1bar')
    checks = registry.evaluate(ENTRIES, 'exoplasim', _plasim_context('moon', 'moon/open-moon'))
    assert 'A15' in checks['checked'] and 'A15' not in {s['id'] for s in checks['stops']}
    # A CM1 case leaves the entry to ExoPlaSim's runs.
    assert 'A15' not in registry.evaluate(ENTRIES, 'cm1', _context())['checked']


def test_the_open_moons_corrected_design_leaves_a14_and_a15_silent_and_draws_the_nonlocal_layers_warning():
    """The Open Moon's `design_corrected` (PLAN.md, 30 November and 10 December 2026) against the registry, beside
    `design`: with the damping times converted as stated A15 falls silent, with the dynamics on the physics' step A14
    falls silent, and the nonlocal layer's constants warn at lunar gravity, which the study's file states with the
    decision that carries them there. `design` keeps PlaSim's conversion and step and draws both warnings. Every other
    warning and every stop is the design's."""
    from worldlab import derive
    study, moon, open_moon = LIB.study('open-moon'), LIB.world('moon'), LIB.scenario('moon/open-moon')
    found = {}
    for name in ('design', 'design_corrected'):
        settings = study.gcm[name].settings
        found[name] = registry.evaluate(ENTRIES, 'exoplasim', dict(
            q=derive.planet(moon, open_moon, exoplasim=settings), world=moon, scenario=open_moon, settings=settings))
    warnings = {name: {w['id'] for w in checks['warnings']} for name, checks in found.items()}
    ours = {'A14', 'A15', 'exoplasim-nonlocal-layer-constants'}
    assert warnings['design'] & ours == {'A14', 'A15'}
    assert warnings['design_corrected'] & ours == {'exoplasim-nonlocal-layer-constants'}
    assert warnings['design'] - ours == warnings['design_corrected'] - ours
    assert [s['id'] for s in found['design']['stops']] == [s['id'] for s in found['design_corrected']['stops']]
    text = (LAB / 'studies' / 'open-moon.toml').read_text()
    assert 'exoplasim-nonlocal-layer-constants' in text and 'A14' in text


def test_the_nonlocal_layers_constants_warn_off_earths_gravity_where_a_run_takes_the_scheme():
    """The entry of the nonlocal boundary layer's eleven constants warns where a run takes the scheme at a gravity more
    than 10% from Earth's, a proposed threshold: the Open Moon and Mars; the Earth control with the scheme stays
    silent, and so does every run that keeps PlaSim's diffusion, the default. The entry is open, names the scheme's
    switch in its test and stops no run."""
    name = 'exoplasim-nonlocal-layer-constants'
    entry = {e['id']: e for e in ENTRIES}[name]
    assert (entry['state'], entry['action'], entry['form']) == ('open', 'warn', 'fit beyond its range')
    assert entry['when'] == [{'q': 'gravity_m_s2', 'outside': [8.83, 10.79]},
                             {'config': 'exoplasim.switches.boundary_layer', 'eq': 'nonlocal'}]
    low, high = entry['when'][0]['outside']
    assert low == pytest.approx(0.9 * 9.81, abs=0.005) and high == pytest.approx(1.1 * 9.81, abs=0.005)
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if "gravity_m_s2" in x and 'outside' in x)
    assert '# proposed' in line
    for constant in ('pbl_b', 'pbl_a', 'pbl_eps', 'pbl_betam', 'pbl_betah', 'pbl_betas', 'pbl_ricrs', 'pbl_ricru',
                     'pbl_bu', 'pbl_ent', 'pbl_entu'):
        assert constant in entry['where']
    warned = lambda *case, **switches: name in {w['id'] for w in registry.evaluate(
        ENTRIES, 'exoplasim', _plasim_context(*case, **switches))['warnings']}
    assert warned('moon', 'moon/open-moon', boundary_layer='nonlocal')
    assert warned('mars', 'mars/breathable-1bar', boundary_layer='nonlocal')
    assert not warned('earth', 'earth/control', boundary_layer='nonlocal')
    assert not warned('moon', 'moon/open-moon') and not warned('earth', 'earth/control')
    checks = registry.evaluate(ENTRIES, 'exoplasim',
                               _plasim_context('moon', 'moon/open-moon', boundary_layer='nonlocal'))
    assert name in checks['checked'] and name not in {s['id'] for s in checks['stops']}
    # A CM1 case leaves the entry to ExoPlaSim's runs.
    assert name not in registry.evaluate(ENTRIES, 'cm1', _context())['checked']


def test_the_held_equinox_warns_where_a_world_states_a_short_regression_and_the_run_holds_it():
    """The entry of PlaSim's held equinox warns where a world states that its equinox regresses within 100,000 days,
    a proposed threshold, and the run keeps PlaSim's equinox, the default: the Moon, whose spin axis precesses with
    its orbit's node in 6,798.38 days. A run that lets the equinox regress falls silent, and so does every world that
    states no period, Earth and Mars among them. The entry stands repaired by patch 25, names the switch in its test
    and stops no run."""
    name = 'B45'
    entry = {e['id']: e for e in ENTRIES}[name]
    assert (entry['state'], entry['action'], entry['form']) == ('repaired', 'warn', 'geometry')
    assert entry['when'] == [{'field': 'rotation.equinox_regression_days', 'lt': 100000.0},
                             {'config': 'exoplasim.switches.equinox', 'ne': 'regressing'}]
    line = next(x for x in (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
                if 'rotation.equinox_regression_days' in x and 'lt' in x)
    assert '# proposed' in line
    assert entry['repair']['patch'] == '25-equinox-regression' and entry['repair']['namelist'] == ['PRECYEARS', 'PRECSTEP0']
    assert entry['repair']['setting'] == 'exoplasim.switches.equinox'
    assert LIB.defaults('exoplasim/defaults')['switches']['equinox'] == 'held'
    assert LIB.world('moon')['rotation']['equinox_regression_days'] == 6798.38
    assert all('equinox_regression_days' not in LIB.world(w)['rotation'] for w in ('earth', 'mars'))
    warned = lambda *case, **switches: name in {w['id'] for w in registry.evaluate(
        ENTRIES, 'exoplasim', _plasim_context(*case, **switches))['warnings']}
    assert warned('moon', 'moon/open-moon') and warned('moon', 'moon/open-moon', equinox='held')
    assert not warned('moon', 'moon/open-moon', equinox='regressing')
    assert not warned('earth', 'earth/control') and not warned('mars', 'mars/breathable-1bar')
    checks = registry.evaluate(ENTRIES, 'exoplasim', _plasim_context('moon', 'moon/open-moon'))
    assert name in checks['checked'] and name not in {s['id'] for s in checks['stops']}
    # A CM1 case leaves the entry to ExoPlaSim's runs.
    assert name not in registry.evaluate(ENTRIES, 'cm1', _context())['checked']


def test_the_cold_clouds_earth_values_warn_off_earths_gravity_where_the_ice_optics_run_without_the_factors():
    """The entry of the cold cloud's Earth water and crystals warns where a run takes the ice optics at a gravity
    more than 10% from Earth's, a proposed threshold, and leaves the cold cloud's factors off, the default: the Open
    Moon and Mars. A run that takes the factors falls silent, and so does Earth's control and every run that leaves
    the ice optics off. The entry stands calibrated by patch 26 and stops no run."""
    name = 'exoplasim-cold-cloud-earth'
    entry = {e['id']: e for e in ENTRIES}[name]
    assert (entry['state'], entry['action'], entry['form']) == ('calibrated', 'warn', 'fit beyond its range')
    assert entry['when'] == [{'q': 'gravity_m_s2', 'outside': [8.83, 10.79]},
                             {'config': 'exoplasim.switches.ice_optics', 'eq': True},
                             {'config': 'exoplasim.switches.cold_cloud', 'ne': True}]
    lines = (LAB / 'registry' / 'earth_assumptions.toml').read_text().splitlines()
    at = lines.index(f'id = "{name}"')
    assert '# proposed' in next(x for x in lines[at:] if 'gravity_m_s2' in x and 'outside' in x)
    assert entry['repair']['patch'] == '26-cold-cloud-factors' and entry['repair']['namelist'] == ['ZICEWF', 'ZICERF']
    assert entry['repair']['setting'] == 'exoplasim.switches.cold_cloud'
    assert LIB.defaults('exoplasim/defaults')['switches']['cold_cloud'] is False
    warned = lambda *case, **switches: name in {w['id'] for w in registry.evaluate(
        ENTRIES, 'exoplasim', _plasim_context(*case, **switches))['warnings']}
    assert warned('moon', 'moon/open-moon', ice_optics=True)
    assert warned('mars', 'mars/breathable-1bar', ice_optics=True)
    assert not warned('moon', 'moon/open-moon', ice_optics=True, cold_cloud=True)
    assert not warned('earth', 'earth/control', ice_optics=True)
    assert not warned('moon', 'moon/open-moon') and not warned('earth', 'earth/control')
    checks = registry.evaluate(ENTRIES, 'exoplasim', _plasim_context('moon', 'moon/open-moon', ice_optics=True))
    assert name in checks['checked'] and name not in {s['id'] for s in checks['stops']}
    assert name not in registry.evaluate(ENTRIES, 'cm1', _context())['checked']


def test_the_cold_clouds_factors_ask_for_a_refit_outside_the_envelope_they_were_made_in():
    """The entry of the factors themselves asks for a refit where a run takes them outside their calibration's
    envelope. The lab holds no envelope for that calibration yet, so a run that switches the factors on meets the
    entry unevaluated, which stops it as an entry that holds would, and an override with its justification lets it
    past; a run that leaves the factors off, the default, fails the entry's first test and passes."""
    name = 'exoplasim-cold-cloud-factors'
    entry = {e['id']: e for e in ENTRIES}[name]
    assert (entry['state'], entry['action'], entry['form']) == ('calibrated', 'require-refit', 'fit beyond its range')
    assert entry['when'] == [{'config': 'exoplasim.switches.cold_cloud', 'eq': True},
                             {'calibration': 'calibration:plasim-cold-cloud', 'outside_envelope': True}]
    assert LIB.defaults('exoplasim/defaults')['calibration']['cold_cloud'] == 'calibration:plasim-cold-cloud'
    on = _plasim_context('moon', 'moon/open-moon', ice_optics=True, cold_cloud=True)
    stops = registry.evaluate(ENTRIES, 'exoplasim', on)['stops']
    assert (name, 'calibration calibration:plasim-cold-cloud') in [(s['id'], s.get('lacks')) for s in stops]
    past = registry.evaluate(ENTRIES, 'exoplasim', on, {name: "Terluna's factors on the layers and the world they "
                                                                'were made for'})
    assert name not in {s['id'] for s in past['stops']}
    off = registry.evaluate(ENTRIES, 'exoplasim', _plasim_context('moon', 'moon/open-moon', ice_optics=True))
    assert name not in {s['id'] for s in off['stops']} and name not in {w['id'] for w in off['warnings']}
