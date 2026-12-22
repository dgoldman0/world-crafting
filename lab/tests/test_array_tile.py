"""The tile from its parts: film by colour, the roll and what it asks, and the sizing that joins them. The checks use
their own arithmetic: points counted on overlapping sheets, squares slid past each other, and frames differentiated."""
import copy
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

from protection.spectra import film_optics
from worldlab.array_film import film, film_push, films_ahead, table
from worldlab.array_hardware import build_types
from worldlab.array_roll import Roll, around, shake, turning
from worldlab.array_tile import Setting, TileFails, brightness, materials, size, tube_wall

ROOT = Path(__file__).resolve().parents[2]
GM, RADIUS = 4.9028e12, 1.9e7
RATE = math.sqrt(GM/RADIUS**3)
WINDOW, ANNULUS = dict(titania_um=1., silica_um=10., coated=True), dict(titania_um=.1, silica_um=4., coated=True)


def ten_km(film, share, gain, ballast_kg):
    """A tile of 10 km with one of the Open Moon's films."""
    support = dict(booms='carbon composite tube', cables='Kevlar 49', depth_m=184, bay_m=74, chord_radius_m=.4, hub_m=500,
                   edge_retreat_m=250, sag_m=40, give_m=5, taper=.06)
    return dict(side_m=10000, film=film, carrier=dict(material='carrier film', kg_m2=.001), support=support,
                patches=dict(share=share, gain=gain, kg_m2=.002, switch_J_m2=5, switches_per_orbit=20),
                store=dict(rim='rim composite', radius_m=36.8, rim_speed_m_s=1000, mount_share=.5, reserve=1.5),
                power=dict(housekeeping_W=1e4, round_trip=.8, cells_W_kg=200, converters_W_kg=2000, battery_J_kg=576000),
                avionics_kg=5000, growth=.2, ballast_kg=ballast_kg)


TILES = dict(window=ten_km(WINDOW, .25, .4, 8e5), annulus=ten_km(ANNULUS, .5, .35, 6e6))


def test_band_totals_match_the_film_product():
    for row in table()['films']:
        key = {k: row[k] for k in ('titania_um', 'silica_um', 'coated')}
        whole = film_optics.film(**key)
        reflected, absorbed = film(key).shares()
        assert reflected == pytest.approx(whole.reflectance, abs=1e-4)
        assert absorbed == pytest.approx(whole.absorptance, abs=1e-4)


def test_the_table_is_what_the_tool_writes_and_light_behind_a_film_matches_the_fine_spectrum():
    spec = importlib.util.spec_from_file_location('film_bands', ROOT/'lab/tools/film_bands.py')
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    if not (tool.SOURCES/'TSIS1_HSRS_stride100.csv').exists():
        pytest.skip('the solar spectrum is kept outside Git')
    made, kept = tool.compute(), table()
    assert made['films'] == kept['films'] and made['sunlight_share'] == kept['sunlight_share']
    wave = np.arange(210., 2500., .5)
    sun = np.interp(wave, *np.loadtxt(tool.SOURCES/'TSIS1_HSRS_stride100.csv', delimiter=',', skiprows=1)[:, :2].T)
    si, ti = tool.silica(wave/1000), tool.titania(wave/1000)
    front, through = tool.recursion(wave/1000, [ti, si], [.1, 4.])
    back, _ = tool.recursion(wave/1000, [si, ti], [4., .1])
    fine = [np.trapezoid(sun*x*through, wave)/np.trapezoid(sun, wave) for x in (front, back)]
    bare = film(dict(ANNULUS, coated=False))
    assert [bare.shares(1., f)[0] for f in ('outer', 'inner')] == pytest.approx(fine, rel=.06)


def test_a_film_behind_another_keeps_its_push_and_loses_its_heat():
    own = film(ANNULUS)
    (reflected, absorbed), (behind, warm) = own.shares(), own.shares(1.)
    assert .7 < behind/reflected < .8 and warm/absorbed < .15
    dimmed = own.dimmed(.05, 'reflected')
    assert sum(dimmed.shares())+dimmed.transmittance == pytest.approx(float(own.sunlight.sum()))
    assert dimmed.shares()[0]-reflected == pytest.approx(.05*own.transmittance)


@pytest.mark.parametrize('cos_u', [1., .6, .35, -1., -.5])
def test_films_ahead_counts_points_on_overlapping_sheets(cos_u):
    along, across, c = 1.12, 1.3, abs(cos_u)
    rng = np.random.default_rng(3)
    # Tiles of unit size: a row every 1/along, columns every c/across as the star sees the rings close up.
    x, y = rng.random(20000), rng.random(20000)
    shifts = np.arange(-40, 41)
    in_row = ((x[:, None]-shifts/along >= 0) & (x[:, None]-shifts/along < 1)).sum(1)
    in_column = ((y[:, None]-shifts*c/across >= 0) & (y[:, None]-shifts*c/across < 1)).sum(1)
    others = (in_row*in_column-1).mean()/2                              # half of the neighbours lie nearer the star
    whole_sheet = 0. if cos_u > 0 else along*across/c
    assert films_ahead(cos_u, along, across) == pytest.approx(others+whole_sheet, rel=.02, abs=.01)


def slid(u, free, radial, height, side, shingle):
    """Least distance between two parallel square tiles of neighbouring rings, slid along the track in 10 m steps."""
    chi = -free if math.cos(u) < 0 else free                              # tilt of the normal away from the pole's side
    n0 = np.array([math.cos(shingle), math.sin(shingle), 0.])             # radial, along, up
    a0, up = np.array([-math.sin(shingle), math.cos(shingle), 0.]), np.array([0., 0., 1.])
    motion = np.array([0., 1., 0.])

    def roll(v):                                                          # about the motion, radial toward up
        return v*math.cos(chi)+np.cross(v, motion)*math.sin(chi)+motion*(motion@v)*(1-math.cos(chi))

    axes = np.array([roll(a0), roll(up), roll(n0)])
    slip = np.arange(-2*side, 2*side+10, 10.)
    d = np.stack([0*slip+radial, slip, 0*slip+height*math.cos(u)], 1)@axes.T
    out = np.maximum(np.abs(d[:, :2])-side, 0.)
    return float(np.sqrt((out**2).sum(1)+d[:, 2]**2).min())


@pytest.mark.parametrize('roll', [Roll(night_deg=35.), Roll(day_deg=40.), Roll(night_back=.08), Roll()])
def test_the_free_side_keeps_clear(roll):
    side, shingle, radial, height = 1e4, math.radians(1.5), 1700., 8900.
    for u in np.radians([0., 30., 57., 85., 100., 130., 180.]):
        assert slid(u, float(roll.free(u)), radial, height, side, shingle) > 600


def test_a_large_roll_to_the_crowded_side_meets_the_next_ring():
    assert min(slid(math.pi, -x, 1700., 8900., 1e4, 0.) for x in np.radians(np.arange(0., 35., .5))) < 80


def test_the_back_roll_never_closes_more_than_its_share():
    u = around()
    closing = -np.sin(Roll(night_back=.08).free(u))*np.abs(np.cos(u))
    assert 0 <= closing.min() and .07 < closing.max() <= .08


def moving(roll, inertia, steps=20000):
    """Angular momentum and gravity's torque on the tile in space, from its axes at close times."""
    u = np.linspace(-np.pi, np.pi, steps+1)
    chi = roll.angle(u)
    radial = np.stack([np.cos(u), np.sin(u), 0*u], -1)
    motion, pole = np.stack([-np.sin(u), np.cos(u), 0*u], -1), np.tile([0., 0., 1.], (len(u), 1))
    normal = np.cos(chi)[:, None]*radial-np.sin(chi)[:, None]*pole
    axes = np.stack([motion, np.cross(normal, motion), normal], -1)
    t = u/RATE
    turn = np.einsum('tij,tkj->tik', np.gradient(axes, t, axis=0), axes)
    spin = np.stack([turn[:, 2, 1], turn[:, 0, 2], turn[:, 1, 0]], -1)
    body = np.einsum('tij,j,tkj->tik', axes, np.array(inertia)[[0, 0, 1]], axes)
    momentum = np.einsum('tij,tj->ti', body, spin)
    torque = 3*RATE**2*np.cross(radial, np.einsum('tij,tj->ti', body, radial))
    gained = np.concatenate([np.zeros((1, 3)), np.cumsum((torque[1:]+torque[:-1])/2*np.diff(t)[:, None], 0)])
    return t, axes, momentum, gained


@pytest.mark.parametrize('roll', [Roll(night_deg=35.), Roll(day_deg=25., night_back=.05), Roll(night_deg=80., day_deg=80.)])
def test_stored_spin_matches_momentum_followed_in_space(roll):
    inertia = (2.6e13, 5.1e13)
    t, _, momentum, gained = moving(roll, inertia)
    share = (t-t[0])/(t[-1]-t[0])
    held = gained-gained[-1]*share[:, None]-momentum
    held = held-(held.max(0)+held.min(0))/2
    found = turning(roll, *inertia, RATE)
    assert found['drift_N_m_s'] == pytest.approx(np.linalg.norm(gained[-1]), rel=2e-3)
    assert found['store_N_m_s'] == pytest.approx(np.linalg.norm(held, axis=1).max(), rel=5e-3)


def test_rolling_the_night_half_alone_stores_less_than_rolling_both():
    both, night = (turning(r, 5.2e13, 10.4e13, RATE) for r in (Roll(night_deg=80., day_deg=80.), Roll(night_deg=80.)))
    assert night['store_N_m_s'] < .8*both['store_N_m_s'] and night['drift_N_m_s'] < both['drift_N_m_s']


def test_light_takes_the_drift_out_within_its_grip():
    u = around()
    grip = 3e4*np.cos(u)**2
    found = turning(Roll(night_deg=35.), 2.6e13, 5.2e13, RATE, trim=grip)
    weaker = turning(Roll(night_deg=35.), 2.6e13, 5.2e13, RATE, trim=grip/2)
    assert 0 < found['trim_share'] < 1 and weaker['trim_share'] == pytest.approx(2*found['trim_share'])


def test_shaking_matches_corners_followed_through_space():
    roll, side = Roll(night_deg=35., day_deg=30.), 1e4
    t, axes, _, _ = moving(roll, (1., 2.))
    u, worst = t*RATE, 0.
    centre = RADIUS*np.stack([np.cos(u), np.sin(u), 0*u], -1)
    for corner in ((side/2, side/2, 0.), (side/2, -side/2, 0.)):
        place = np.einsum('tij,j->ti', axes, np.array(corner))
        full = centre+place
        felt = (np.gradient(np.gradient(place, t, axis=0), t, axis=0)
                + GM*(full/np.linalg.norm(full, axis=1)[:, None]**3-centre/RADIUS**3))
        worst = max(worst, np.abs(np.einsum('ti,ti->t', felt, axes[:, :, 2]))[5:-5].max())
    assert shake(roll, side, RATE) == pytest.approx(worst, rel=.02)


def setting(rolls=(Roll(night_deg=20.), Roll(day_deg=20., night_back=.05))):
    return Setting(GM, RADIUS, 1361., 9100., 8896., 1.5, rolls)


def test_a_sized_tile_adds_up_and_is_the_tile_the_builder_flies():
    supports, tiles, sized = {}, {}, {}
    for name in ('window', 'annulus'):
        t = sized[name] = size(name, TILES[name], setting())
        assert t.total_kg == pytest.approx(sum(t.mass_kg.values())) and t.effort['capacity_N_m_s'] == pytest.approx(
            TILES[name]['store']['reserve']*t.effort['store_N_m_s'])
        for whole, part in zip((supports, tiles), t.case(mesh_divisions=8)):
            whole.update(part)
    built = build_types(dict(supports=supports, tiles=tiles, groups=[]), 'annulus_film.json')
    for name, t in sized.items():
        assert built[name].loading == pytest.approx(t.loading_kg_m2, rel=1e-6)
        assert built[name].film.reflectance == pytest.approx(float(t.film.shares()[0]), abs=2e-4)
        spread = np.array(built[name].summary['inertia']['distributed_kg_m2'])
        # The builder holds the growth allowance of the frame at the hub, where the sizing spreads it with the frame.
        assert .8 < spread[0, 0]/t.inertia_kg_m2[0] <= 1.


def test_a_tiles_budget_adds_up_by_hand():
    spec, place = TILES['annulus'], setting()
    t, light = size('annulus', spec, place), 1361/299792458.
    grown, store, power, patch = 1+spec['growth'], spec['store'], spec['power'], spec['patches']
    spin, held = store['rim_speed_m_s']/store['radius_m'], store['reserve']*t.effort['store_N_m_s']
    # One rim for each axis carries momentum m r v, and its mounts add their share.
    assert t.mass_kg['spinning rims'] == pytest.approx(grown*3*held/(store['radius_m']*store['rim_speed_m_s'])*1.5)
    assert t.mass_kg['booms and hub'] == pytest.approx(grown*t.support['mass_kg'])
    swing, turn = held*spin/2, 2*np.pi/RATE
    switching = patch['share']*t.film_area_m2*patch['switch_J_m2']*patch['switches_per_orbit']/turn
    steady = power['housekeeping_W']+(1-power['round_trip'])*2*swing/turn+switching
    supply = (steady/power['cells_W_kg']+t.effort['torque_N_m']*spin/power['converters_W_kg']
              + swing/power['battery_J_kg'])
    assert t.mass_kg['power'] == pytest.approx(grown*supply)
    # Two facing edge strips, one on and one off, part their push by twice the gain of full light.
    strip = patch['share']*t.film_area_m2/4
    arm = (t.clear_m-strip/t.clear_m)/2
    assert t.effort['grip_N_m'] == pytest.approx(2*light*patch['gain']*strip*arm)
    # The leaning plate, and the push lost where the next tile shades one edge.
    flat, thick = t.inertia_kg_m2
    plate = 3*RATE**2*(thick-flat)*math.sin(math.radians(1.5))*math.cos(math.radians(1.5))
    side = math.sqrt(t.film_area_m2)
    (bright, warm), (dim, cool) = t.film.shares(), t.film.shares(1.)
    lost = light*(2*(bright-dim)+warm-cool)*(side-9100)*side*(side-(side-9100))/2/2
    assert t.effort['pitch_torque_N_m'] == pytest.approx(plate+lost)
    lit = min(float(np.mean(brightness(t.film, r, place, side/9100, side/8896))) for r in place.rolls)
    assert t.effort['pitch_share'] == pytest.approx((plate+lost)/(t.effort['grip_N_m']*lit))
    # Sunlight square on, doubled for its onset, bends the sheet and sets its tension.
    shaken = max(shake(r, spec['side_m'], RATE) for r in place.rolls)
    sheet = t.film.kg_m2+grown*(.001+patch['share']*patch['kg_m2'])
    assert t.loads['load_Pa'] == pytest.approx(2*(light*(2*bright+warm)+sheet*shaken))


def test_light_that_turns_a_tile_has_passed_the_films_ahead():
    own, u = film(ANNULUS), around()
    seen = brightness(own, Roll(), setting(), 1.08, 1.1)
    noon, midnight = seen[np.argmin(np.abs(u))], seen[np.argmax(np.abs(u))]
    ahead = [films_ahead(c, 1.08, 1.1) for c in (1., -1.)]
    passed = [float(np.sum(own.sunlight*own.passed**n)) for n in ahead]
    assert midnight/noon == pytest.approx(passed[1]/passed[0], rel=1e-3) and midnight < .95*noon


def test_the_tubes_of_a_frame_do_not_crumple():
    """Chords and posts carry twice their load under the lower bound of tests, by what their wound walls crumple by."""
    row = materials()['carbon composite tube']
    held = 1-row['wall']['poisson']**2*row['wall']['round_Pa']/row['youngs_modulus_Pa']
    # This layup crumples in rings or in stripes, where the equation needs its stiffness along and round alone.
    own = math.sqrt(row['youngs_modulus_Pa']*row['wall']['round_Pa']/held/3)/.605
    assert own == pytest.approx(tube_wall('carbon composite tube'), rel=1e-3) and own < .7*row['youngs_modulus_Pa']
    for name, spec in TILES.items():
        t = size(name, spec, setting())
        for part in ('radial_boom', 'hub_member'):
            member = t.support[part]
            radius = member['chord_radius_m']
            for tube in ('chord', 'post'):
                area, load = member[f'{tube}_area_m2'], member[f'maximum_{tube}_compression_N']
                ratio = 2*math.pi*radius**2/area                          # of the radius to the wall
                holds = .605*(1-.901*(1-math.exp(-math.sqrt(ratio)/16)))*own/ratio
                assert holds*area >= (2-1e-3)*load
    bare = copy.deepcopy(TILES['window'])
    bare['support']['booms'] = 'carbon composite M55J'                     # stated along its fibres alone
    with pytest.raises(ValueError, match='no tube'):
        size('bare', bare, setting())


def test_rolls_and_shallow_frames_cost_mass():
    spec = TILES['annulus']
    still, rolling = (size('a', spec, setting(r)) for r in ((Roll(),), (Roll(day_deg=40.), Roll(night_deg=35.))))
    assert rolling.loads['shake_m_s2'] > 3*still.loads['shake_m_s2']
    assert rolling.loading_kg_m2 > still.loading_kg_m2
    shallow = copy.deepcopy(spec)
    shallow['support'].update(depth_m=80, bay_m=60)
    assert size('a', shallow, setting()).loading_kg_m2 > size('a', spec, setting()).loading_kg_m2


def test_tapered_booms_and_ballast_at_the_hub_leave_a_tile_easy_to_turn():
    setting = Setting(GM, RADIUS, 1361., 9100., 8900., 1.5, (Roll(night_deg=20.),))
    spec = dict(copy.deepcopy(TILES['annulus']), ballast_kg=0.)
    del spec['support']['taper']
    plain = size('plain', spec, setting)
    spec['support']['taper'] = .25
    slim = size('slim', spec, setting)
    assert plain.tip_half_depth_m == pytest.approx(plain.half_depth_m, abs=2.)
    assert slim.tip_half_depth_m < .4*slim.half_depth_m
    heavy = size('heavy', dict(spec, ballast_kg=.03*slim.film_area_m2), setting)
    assert heavy.mass_kg['ballast'] == pytest.approx(.03*slim.film_area_m2)
    assert heavy.loading_kg_m2-slim.loading_kg_m2 == pytest.approx(.03, rel=.02)
    assert heavy.effort['trim_share'] < 1.05*slim.effort['trim_share']
    assert heavy.inertia_kg_m2[1]/slim.inertia_kg_m2[1] < 1.02


def test_patches_at_rest_dim_the_window_and_the_report_names_what_is_assumed():
    t = size('window', TILES['window'], setting())
    plain = film(TILES['window']['film'])
    assert t.film.transmittance == pytest.approx(.95*plain.transmittance)
    assert t.film.patch_share() == pytest.approx(.05*plain.transmittance)
    assert t.film.patch_share(2.) < t.film.patch_share(1.) < t.film.patch_share()
    assert any('rim composite' in x for x in t.assumed) and 'switched patches' in t.assumed


def test_definitions_are_refused_where_they_make_no_tile():
    spec = copy.deepcopy(TILES['annulus'])
    spec['support']['booms'] = 'Kevlar 49'
    with pytest.raises(ValueError, match='push'):
        size('a', spec, setting())
    spec = copy.deepcopy(TILES['annulus'])
    spec['colour'] = 'green'
    with pytest.raises(ValueError, match='colour'):
        size('a', spec, setting())
    with pytest.raises(ValueError):
        film(dict(titania_um=.3, silica_um=4., coated=True))
    heavy = copy.deepcopy(TILES['annulus'])
    heavy['support'].update(depth_m=8, bay_m=8, chord_radius_m=.15, hub_m=500)
    with pytest.raises(TileFails):
        size('a', heavy, setting())


def test_push_round_an_orbit_is_weaker_on_the_far_half():
    push = film_push(film(ANNULUS), 1.08, 1.1)
    assert push.shape[0] == 3 and push[0, 0] < push[0, -1] and push[1, 0] < .3*push[1, -1] and not push[2].any()
    patched = film_push(film(ANNULUS).patched(.04), 1.08, 1.1)
    assert patched[2, 0] < patched[2, -1] < .04 and (patched[0] > patched[2]).all()
