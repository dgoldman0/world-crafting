"""Orbit averages of whole rings: the light absorbed, where its heat lands, and budgets held to them."""
from copy import deepcopy
import json
import math
from pathlib import Path

import numpy as np
import pytest

from protection.spectra import film_optics
from protection.spectra.film_optics import FilmOptics
from shared import constants as K
from worldlab.array import build, main
from worldlab.array_energy import check_energy
from worldlab.array_rings import landing, ring_heat, tie_budget

ARRAYS = Path(__file__).parents[1] / 'arrays'
R = K.MOON_RADIUS
FILM = FilmOptics(.1, .04, .86, 'test', 'grey')


def ring(**changes):
    return dict(dict(sunward_radius_m=2e7, eccentricity=0., star_elevation_deg=0., roll_deg=0.,
                     service_half_angle_deg=25., ramp_deg=30., light_share=dict(sunward=1., far=1.),
                     inward_share=.5), **changes)


def heat(**changes):
    return ring_heat(ring(**changes), FILM, 1000., R)


def fleet_case():
    return json.loads((ARRAYS / 'open_moon_fleet.json').read_text())


@pytest.mark.parametrize('distance', [2e6, 2e7])
@pytest.mark.parametrize('tilt', [0., .5])
def test_a_face_sees_the_whole_world_by_the_exact_view_factor(distance, tilt):
    normal = [[-math.cos(tilt), 0., math.sin(tilt)]]
    day, night = landing(R, [distance], normal, [[1., 0., 0.]])
    assert day[0] + night[0] == pytest.approx((R/distance)**2 * math.cos(tilt), rel=1e-5)


def test_heat_from_far_away_divides_between_day_and_night_as_the_lit_part_of_a_disc():
    for angle in (0., .7, math.pi/2, 2.5):
        day, night = landing(R, [1e10], [[-1., 0., 0.]], [[math.cos(angle), math.sin(angle), 0.]])
        assert day[0]/(day[0]+night[0]) == pytest.approx((1+math.cos(angle))/2, abs=.01)


def test_a_circular_ring_in_the_light_matches_its_integral():
    row = heat()
    shadow = R/2e7
    assert row['absorbed_w_m2'] == pytest.approx(.04*1000*(2-shadow)/math.pi, rel=2e-3)
    assert row['day'] + row['night'] == pytest.approx(row['absorbed_w_m2']*.5*shadow**2, rel=1e-6)
    assert row['day'] > row['night'] > 0
    half = heat(light_share=dict(sunward=1., far=0.))
    assert half['absorbed_w_m2'] == pytest.approx(.04*1000/math.pi, rel=1e-4)


def test_an_eccentric_ring_spends_its_time_by_equal_areas_and_a_tilted_one_is_symmetric():
    e = .2
    assert heat(eccentricity=e)['mean_radius_m'] == pytest.approx(2e7/(1+e)*(1+e*e/2), rel=1e-6)
    up, down = heat(star_elevation_deg=20.), heat(star_elevation_deg=-20.)
    assert up['day'] == pytest.approx(down['day'], rel=1e-9)
    assert up['absorbed_w_m2'] < heat()['absorbed_w_m2']
    up, down = heat(star_elevation_deg=20., roll_deg=80.), heat(star_elevation_deg=-20., roll_deg=80.)
    assert abs(up['absorbed_w_m2']/down['absorbed_w_m2'] - 1) > .1            # one roll meets the light on one lean


def test_rolling_away_from_the_world_takes_its_heat_off_the_night_side_most():
    flat, rolled = heat(), heat(roll_deg=80.)
    assert rolled['night']/flat['night'] < rolled['day']/flat['day'] < 1
    opaque = heat(inward_share=0.)
    assert opaque['day'] == opaque['night'] == 0. and opaque['absorbed_w_m2'] > 0
    low = heat(sunward_radius_m=2.5e6, roll_deg=90., inward_share=0.)         # edge-on, its outer face sees the ground
    assert low['day'] > 0 and low['night'] > 0


@pytest.mark.parametrize('bad', [dict(eccentricity=1.), dict(sunward_radius_m=1.8e6, eccentricity=.1),
                                 dict(inward_share=1.1), dict(light_share=dict(sunward=1.)), dict(roll_deg=95.),
                                 dict(star_elevation_deg=90.), dict(ramp_deg=0.), dict(tilt=1.)])
def test_impossible_rings_are_refused(bad):
    with pytest.raises(ValueError):
        heat(**bad)


# Terluna's glow.json (784a164e) on its films and 100 km2 tiles: the rings of its two layouts in four groups each
# (rings, sunward radius km, forced eccentricity, tilt to either side), the share of the unshaded light each half absorbs there, and
# the glow it gives the Moon over the whole surface, the day side and the night side, W/m2.
TERLUNA = dict(
    as_built=(0., (.852, .818), [(483, 19653, .1086, 3.27), (458, 19933, .1156, 9.54), (458, 20528, .1270, 15.33),
                                 (460, 21078, .1456, 21.02)], (67.6604, 9.37305, 9.70711, 9.03898), (.01, .01, .02)),
    rolled=(80., (.898, .434), [(483, 19275, .0544, 3.33), (458, 19554, .0585, 9.73), (458, 20108, .0659, 15.66),
                                (460, 20623, .0806, 21.51)], (38.3714, 3.59739, 6.71649, .478301), (.02, .03, .6)))


@pytest.mark.parametrize('case', TERLUNA)
def test_the_glow_of_terlunas_fleet_is_recovered_from_its_absorbed_heat(case):
    roll, (sunward, far), groups, (absorbed_pw, *glow), tolerance = TERLUNA[case]
    total = np.zeros(3)
    for i, (rings, radius, e, tilt) in enumerate(groups):
        for lean in (tilt, -tilt):
            row = ring_heat(ring(sunward_radius_m=radius*1e3, eccentricity=e, star_elevation_deg=lean, roll_deg=roll,
                                 light_share=dict(sunward=sunward, far=far), inward_share=.571),
                            film_optics.glow_film('annulus' if i else 'window'), K.SOLAR_CONSTANT, R)
            total += rings/2*15153.03*1e8*np.array([row['absorbed_w_m2'], row['day'], row['night']])
    assert total[0]/1e15 == pytest.approx(absorbed_pw, rel=.005)              # the light shares set this
    half = 2*math.pi*R**2
    for own, theirs, within in zip([(total[1]+total[2])/half/2, total[1]/half, total[2]/half], glow, tolerance):
        assert own == pytest.approx(theirs, rel=within)


def test_the_open_moon_fleet_sets_its_own_beam_and_glow():
    with build(fleet_case()) as model:
        fleet, energy = model.report['fleet'], model.report['energy']
        assert fleet['full_beam_normal_w_m2'] == pytest.approx(1236.12, abs=.05)    # the climate runs' full beam
        assert fleet['beam_scale'] == pytest.approx(.95) and energy['beam_check']['status'] == 'pass'
        whole, day, night = energy['budgets']
        assert whole['terms_w_m2']['beam'] == pytest.approx(1236.12*.72*.95/4, abs=.02)
        assert day['full_beam_w_m2'] == pytest.approx(2*whole['full_beam_w_m2']) and night['terms_w_m2']['beam'] == 0
        assert whole['terms_w_m2']['glow'] == pytest.approx((day['terms_w_m2']['glow']+night['terms_w_m2']['glow'])/2)
        assert whole['terms_w_m2']['glow'] == pytest.approx(fleet['glow_w_m2']['global'])
        assert whole['missing'] == ['redirected_starlight'] and whole['total_w_m2'] is None
        assert 'agree with the fleet' in model.report['energy_source']
        # The glow again from each population's average: tiles times membrane area, spread over the Moon.
        case, power = fleet_case()['fleet'], 0.
        for row in case['rings']:
            tile, settings = model.types[row['tile']], {k: v for k, v in row.items() if k not in ('tile', 'count', 'source')}
            own = ring_heat(settings, tile.film, K.SOLAR_CONSTANT, R)
            power += row['count']*tile.summary['membrane_area_m2']*(own['day']+own['night'])
        assert sum(row['count'] for row in case['rings']) == 1859*15153
        assert fleet['glow_w_m2']['global'] == pytest.approx(power/(4*math.pi*R**2), rel=1e-9)
        assert model.types['window'].summary['membrane_area_m2'] == pytest.approx(8.664e7, rel=1e-3)


def test_a_budget_that_disagrees_with_its_array_is_refused():
    case = fleet_case()
    case['energy']['beam_scale'] = .99                                       # its window film is dimmed by 5%
    with pytest.raises(ValueError, match='beam_scale is declared as 0.99, where the array gives 0.95'), build(case):
        pass


def test_declared_terms_are_held_to_the_agreement_stated_for_each():
    derived = dict(beam_scale=.95, full_beam_w_m2={'global': 100., 'day': 200., 'night': 0.}, world_absorbs=dict(
        starlight=.5, infrared=.9), glow_w_m2={'global': 4., 'day': 7., 'night': 1.},
        agreement={'beam': .02, 'global': .05, 'day': .1, 'night': .5})

    def energy(**row):
        return dict(beam_scale=.94, uses_propellant=False, budgets=[dict(dict(
            boundary='air', area='global', interval='orbit', basis='deposited', full_beam_w_m2='from-array',
            returns_w_m2=dict(glow='from-array'), limits_w_m2={}), **row)])
    own = tie_budget(energy(), derived)
    assert own['beam_scale'] == .94 and own['budgets'][0]['full_beam_w_m2'] == 50.
    assert check_energy(own)['budgets'][0]['terms_w_m2']['glow'] == pytest.approx(3.6)
    incident = tie_budget(energy(basis='incident', area='night', returns_w_m2=dict(glow=1.4)), derived)['budgets'][0]
    assert incident['full_beam_w_m2'] == 0. and incident['returns_w_m2']['glow'] == 1.4
    for bad in (dict(returns_w_m2=dict(glow=3.9)), dict(returns_w_m2=dict(glow=0.)), dict(full_beam_w_m2=100.), dict(area='night', full_beam_w_m2=1.)):
        with pytest.raises(ValueError, match='states an agreement within'):
            tie_budget(energy(**bad), derived)
    with pytest.raises(ValueError, match='area is one of'):
        tie_budget(energy(area='global mean'), derived)
    with pytest.raises(ValueError, match='states its glow'):
        tie_budget(energy(returns_w_m2={}), derived)


def test_a_fleet_names_known_tiles_and_a_filter_that_passes_light():
    for change, match in ((dict(filter='other'), 'filter'), (dict(rings=[]), 'at least one'),
                          (dict(agreement=dict(day=.1)), 'missing fields')):
        case = fleet_case()
        case['fleet'].update(change)
        with pytest.raises(ValueError, match=match), build(case):
            pass
    case = fleet_case()
    case['fleet']['rings'] = [r for r in case['fleet']['rings'] if r['tile'] != 'window']
    with pytest.raises(ValueError, match='carries the filter'), build(case):
        pass
    case = fleet_case()
    case['array']['tiles']['window']['dimmer']['share'] = .3
    case['energy']['beam_bounds'] = [.5, .7]
    with build(case) as model:
        assert model.report['energy']['beam_check']['status'] == 'pass'          # .7 meets a bound of .7
    case = fleet_case()
    case['fleet']['rings'][0]['tile'] = 'other'
    with pytest.raises(ValueError, match='tile type'), build(case):
        pass


def test_an_uncovered_receiver_or_a_close_pair_fails_the_command_when_the_energy_passes(tmp_path):
    case = json.loads((ARRAYS / 'open_moon.json').read_text())
    case['numerics'].update(duration_s=.005, max_step_s=.005, output_step_s=.005, source_rings=0)
    case['array']['groups'] = case['array']['groups'][:1]
    clear = deepcopy(case)
    clear['target'].update(receivers_m=[[0, 0, 0]])
    close = deepcopy(clear)
    ringed = close['array']['groups'][0]
    ringed['count'], ringed['ring']['spacing_deg'] = 2, .05
    close['target'].update(max_transmission=1, min_clearance_m=1e6)
    for name, spec, code in (('open', case, 1), ('covered', clear, 0), ('close', close, 1)):
        path = tmp_path/f'{name}.json'
        path.write_text(json.dumps(spec))
        assert main([str(path), '--out', str(tmp_path/f'{name}-report.json')]) == code
        report = json.loads((tmp_path/f'{name}-report.json').read_text())
        assert report['energy']['status'] == 'pass' and 'unchecked against the tiles' in report['energy_source']
        assert (report['flight']['transmission_status'] == 'exceeded') == (name == 'open')
        assert (report['flight']['clearance'] == 'unresolved') == (name == 'close')
