"""Small CPU checks of array construction, illumination and sampled flight."""
import json
import math
from pathlib import Path

import numpy as np
import pytest

from protection.dynamics.flexible_environment import lunar_environment
from protection.spectra.film_optics import FilmOptics
from shared import constants as K
from worldlab import array_benchmark as historical
from worldlab.array import build, main
from worldlab.array_environment import Environment
from worldlab.array_loading import _orbit

EXAMPLES = Path(__file__).parents[1] / 'arrays'


def example(name='open_moon'):
    return json.loads((EXAMPLES / (name + '.json')).read_text())


def small(name='open_moon'):
    spec = example(name)
    spec['numerics'].update(duration_s=.005, max_step_s=.005, output_step_s=.005, source_rings=0)
    spec['array']['groups'] = spec['array']['groups'][:1]
    return spec


def test_environment_matches_the_lunar_callbacks():
    spec = example()['environment']
    p = {k: np.array(body['state']['fixed_m']) for k, body in spec['bodies'].items()}

    class Fixed:
        def at(self, t):
            return dict(positions=p)

    old = lunar_environment(Fixed(), solar_disk_rings=2)(0.)
    new = Environment(spec, 10., 2).at(0.)
    for key in ('directions', 'weights', 'pressure_Pa'):
        np.testing.assert_array_equal(new[key], old[key])
    for key, legacy in [('perturbers', 'perturbing_bodies'), ('occluders', 'occluders')]:
        for actual, expected in zip(new[key], old[legacy], strict=True):
            for field, value in expected.items():
                np.testing.assert_array_equal(actual[field], value)


def test_origin_shift_interpolation_and_finite_star():
    spec = example('second_moon')['environment']
    for body in spec['bodies'].values():
        state = body['state']
        if 'fixed_m' in state:
            state['fixed_m'][1] += 400
        else:
            for row in state['samples_s_m']:
                row[2] += 400
    env = Environment(spec, 4, 1)
    sky = env.at(2.)
    assert len(sky['directions']) == 7
    np.testing.assert_array_equal(sky['perturbers'][1]['position_m'], [9998000, 20001000, 0])
    assert sky['pressure_Pa'] * (sky['weights'] @ sky['directions'][:, 0]) * K.SPEED_OF_LIGHT == pytest.approx(600)
    with pytest.raises(ValueError):
        env.at(5)
    with pytest.raises(ValueError, match='span'):
        Environment(spec, 5, 1)


@pytest.mark.parametrize('names', [['moon'], ['earth', 'earth'], ['other']])
def test_external_forces_are_explicit(names):
    world = example()['environment']
    world['perturbers'] = names
    with pytest.raises(ValueError, match='perturbers'):
        Environment(world, 2, 0)


def test_moon_support_and_pressure_recover_the_benchmark():
    with build(example()) as model:
        old = historical.structural_product(historical.reference(), 8, 6)
        tile = model.types['annulus']
        assert tile.product['model_sha256'] == old['model_sha256']
        assert tile.film == historical.reference()['optics']
        assert len(model.fleet.bodies) == 3
        assert model.report['fleet_mass_kg'] == pytest.approx(
            model.types['window'].body.mass_kg + 2 * tile.body.mass_kg)
        inertia = tile.summary['inertia']
        assert inertia['relative_error'] == pytest.approx(.2483, abs=.0001)
        for name in ['nodal', 'distributed']:
            np.testing.assert_allclose(np.array(inertia[name+'_kg_m2']) @ inertia[name+'_response_per_N_m'],
                                       np.eye(3), atol=1e-14)
        assert model.report['energy']['status'] == 'pass'


def test_radial_drive_matches_the_circular_limit_and_only_reflection_steers():
    for r, a in [(.1, 0.), (0., .1), (.05, .05)]:
        film = FilmOptics(r, a, 1-r-a, 'test', 'analytical')
        drive, turn = _orbit(film, 0., 0., .1, 4096, steering=False)
        assert drive == pytest.approx(8*(r+a)/(3*math.pi), rel=1e-6)
        np.testing.assert_array_equal(turn, [0., 0.])
        _, turn = _orbit(film, .5, .15, .2, 4096, steering=True)
        assert (np.linalg.norm(turn) > 0) == (r > 0)


def test_roll_and_optical_properties_change_the_loading_estimate():
    case = example()
    case['array']['loading'].update(roll_deg=0, required_turn_deg_per_day=.5)
    with build(case) as model:
        w, a = model.types['window'], model.types['annulus']
        screen = model.report['loading']
        expected = w.loading * (a.film.reflectance+a.film.absorptance)/(w.film.reflectance+w.film.absorptance)
        assert screen['matched_annulus_kg_m2'] == pytest.approx(expected, rel=1.e-6)
        baseline = screen['tiles']['window']
        assert baseline['turn_margin_deg_per_day'] < 0
        key = model.report['key']
    case['array']['tiles']['window']['dimmer']['form'] = 'absorbed'
    with build(case) as changed:
        assert changed.report['key'] != key
        assert changed.report['loading']['tiles']['window']['steering_turn_deg_per_day'] < baseline['steering_turn_deg_per_day']
    case['array']['loading']['roll_deg'] = 80
    with build(case) as rolled:
        assert abs(rolled.report['loading']['matched_annulus_kg_m2'] - expected) > .0001


def test_sampled_flight_keeps_heat_and_transmission_separate():
    for name, verdict in [('open_moon', 'pass'), ('second_moon', 'exceeded')]:
        scenario = small(name)
        with build(scenario) as model:
            result = model.analyse()
            assert result['energy']['status'] == verdict
            assert result['flight']['completed'] and result['flight']['clearance'] == 'single_member'
            start, end = result['flight']['samples']
            assert start['coverage'][0] == 1 and start['coverage'][-1] == 0
            assert start['transmission'][0] == pytest.approx(model.types['window'].film.transmittance)
            assert end['time_s'] == scenario['numerics']['duration_s']
            assert end['position_m'] != start['position_m']
            assert result['flight']['sampled_transmission_excess'] > 0
            if name == 'second_moon':
                assert result['energy']['budgets'][1]['checks_w_m2']['total']['excess'] == .2


def test_other_body_eclipse_is_separate_from_array_transmission():
    case = small()
    case['environment']['bodies']['earth']['state']['fixed_m'] = [384400000., 0., 0.]
    with build(case) as model:
        sample = model.analyse()['flight']['samples'][0]
        assert sample['transmission'][-1] == 1
        assert not any(sample['transmission_with_eclipses'])
        assert not any(sample['total_photon_force_N'])


def test_initial_cartesian_state_and_bounded_control():
    case = small()
    group = case['array']['groups'][0]
    del group['ring']
    group['state'] = dict(position_m=[2e7,0,0], velocity_m_s=[0,450,0])
    group['control'] = dict(torque_body_N_m=[1,0,0])
    case['array']['tiles']['window']['wheels'] = dict(
        rotor_inertia_kg_m2=[1]*3, torque_limit_N_m=[.1]*3, wheel_capacity_N_m_s=[1e6]*3)
    with build(case) as model:
        result = model.analyse()['flight']
        assert result['completed']
        assert result['samples'][0]['torque_residual_N_m'][0] > .85


def test_configuration_errors_do_not_supply_a_default_world_or_film():
    s = small('second_moon')
    s['array']['tiles']['window']['film']['spectrum'] = 'wrong'
    with pytest.raises(ValueError, match='spectrum'), build(s):
        pass
    with pytest.raises(ValueError, match='max_members'), build(example(), max_members=2):
        pass
    s = example()
    s['environment']['schema'] = 'unknown'
    with pytest.raises(ValueError, match='schema'), build(s):
        pass


def test_command_writes_complete_versioned_record_and_preserves_source(tmp_path):
    out = tmp_path/'report.json'
    assert main([str(EXAMPLES/'second_moon.json'), '--build-only', '--out', str(out)]) == 1
    record = json.loads(out.read_text())
    assert record['scenario'] == example('second_moon')
    assert record['flight'] is None and record['energy']['status'] == 'exceeded'
    assert record['schema'] == 'worldlab.array-analysis/1'
    with pytest.raises(SystemExit):
        main([str(EXAMPLES/'open_moon.json'), '--build-only', '--out', str(out)])
    bad = tmp_path/'duplicate.json'
    bad.write_text('{"id": 1, "id": 2}')
    with pytest.raises(SystemExit):
        main([str(bad)])


def test_blockers_beyond_source_and_partial_ephemerides():
    spec = example()['environment']
    spec['bodies']['earth']['state'] = dict(fixed_m=[2*K.AU, 0., 0.])
    sky = Environment(spec, 5., 0).at(0.)
    assert [body['name'] for body in sky['occluders']] == ['moon']
    spec['bodies']['earth']['state'] = dict(de440s='earth')
    with pytest.raises(ValueError, match='ICRF'):
        with build(dict(example(), environment=spec)):
            pass


def test_pinned_ephemeris_subtracts_the_reference_body():
    from protection.dynamics.ephemeris import DEFAULT_KERNEL
    if not DEFAULT_KERNEL.is_file():
        pytest.skip('pinned DE440s input absent')
    spec = small()
    world = spec['environment']
    world['frame'] = 'ICRF'
    for name, body in world['bodies'].items():
        body['state'] = dict(de440s=name)
    with build(spec) as model:
        sky = model.environment.at(0.)
        assert 3.4e8 < np.linalg.norm(sky['perturbers'][0]['position_m']) < 4.2e8
        assert 1250 < sky['irradiance_w_m2'] < 1500
        assert model.report['inputs']['kernel']


@pytest.mark.parametrize('film', [None, 'annulus'])
def test_malformed_catalogue_input_is_a_cli_error(tmp_path, capsys, film):
    case = small()
    case['array']['tiles']['window']['film'] = film
    spec = tmp_path/'bad-film.json'
    spec.write_text(json.dumps(case))
    with pytest.raises(SystemExit) as exc:
        main([str(spec), '--build-only'])
    assert exc.value.code == 2
    assert 'film' in capsys.readouterr().err


def test_second_world_night_and_global_exhaust_use_the_same_cycle():
    globe, night = example('second_moon')['energy']['budgets']
    assert globe['interval'] == night['interval']
    assert globe['returns_w_m2']['exhaust'] == night['returns_w_m2']['exhaust']/2


def test_opaque_endpoint_reaches_the_mesh_and_preserves_zero_transmission():
    spec = small('second_moon')
    tile = spec['array']['tiles']['window']
    tile['film'].update(reflectance=.1, absorptance=.9, transmittance=0)
    del tile['dimmer']
    with build(spec) as model:
        assert model.types['window'].film.reflectance == pytest.approx(.1)
        assert model.analyse()['flight']['samples'][0]['transmission'][0] == 0.
    tile['film']['reflectance'] = .2
    with pytest.raises(ValueError, match='sum'), build(spec):
        pass
