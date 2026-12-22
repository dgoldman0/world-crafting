"""Rings flown many at once, their order in a stack and the whole design check. Flights are held against a separate
integration and against lunar theory, and the order against a linear programme."""
import copy
import json
import math
from pathlib import Path
import re
from types import SimpleNamespace

import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.optimize import linprog

from protection.dynamics.ephemeris import DEFAULT_KERNEL
from worldlab import array_design
from worldlab.array_dynamics import DAY, Launch, Rings, Sky, at_rest, fly, level_patches, measure, pushes, settling
from worldlab.array_film import GRID, film, film_push
from worldlab.array_flights import CannotFly, Flights
from worldlab.array_rings import ring_heat
from worldlab.array_roll import Roll, around
from worldlab.array_stack import SHAPE_TURNS, Bands, Chart, Stack, Steer, charts, lay, nesting, order, place, rows

ROOT = Path(__file__).resolve().parents[2]
DESIGN = json.loads((ROOT/'lab/arrays/open_moon_design.json').read_text())
GM, BODY, C = 4902800118000., 1737400., 299792458.
LIGHT = dict(flux_w_m2=1361., flux_at_m=1.496e11, star_radius_m=6.957e8)
STAR = dict(gm=1.327e20, distance_m=1.496e11, period_s=365.25*DAY)
PLANET = dict(gm=3.986e14, distance_m=3.844e8, period_s=27.32*DAY, phase_deg=40.)
PUSH = film_push(film(dict(titania_um=.1, silica_um=4., coated=True)).patched(.03), 1.08, 1.11)


def about(v, axis, angle):
    return v*math.cos(angle)+np.cross(axis, v)*math.sin(angle)+axis*(axis@v)*(1-math.cos(angle))


@pytest.mark.parametrize('lean, roll', [(16., dict(night_deg=35.)), (-9., dict(day_deg=30., night_back=.06))])
def test_a_ring_flies_as_a_separate_integration_says(lean, roll):
    days, step, loading, shingle = 12., 1350., .03, 2.
    air = Sky.circles(days, step, star=STAR, bodies=[PLANET], **LIGHT)
    rings = Rings(GM, BODY, PUSH, loading, lean, shingle_deg=shingle, day_patches=-.4, night_patches=.7, **roll)
    q, v = rings.start(air, np.array([2e7]), np.array([.05]))
    steps, places, _ = fly(air, rings, q, v, keep=1)
    law, grid = Roll(**roll), np.linspace(-1, 1, GRID)

    def where(body, t):
        a = 2*np.pi*t/body['period_s']+math.radians(body.get('phase_deg', 0.))
        return body['distance_m']*np.array([math.cos(a), math.sin(a), 0.])

    def pull(t, s):
        x, w = s[:3], s[3:]
        star, total = where(STAR, t), -GM*x/np.linalg.norm(x)**3
        for body in (STAR, PLANET):
            p = where(body, t)
            total = total+body['gm']*((p-x)/np.linalg.norm(p-x)**3-p/np.linalg.norm(p)**3)
        away = star-x
        to_star, pole, motion = away/np.linalg.norm(away), np.cross(x, w), w/np.linalg.norm(w)
        pole = pole/np.linalg.norm(pole)
        inplane = to_star-(to_star@pole)*pole
        cos_u = float(x@inplane/np.linalg.norm(x)/np.linalg.norm(inplane))
        # Free side: the normal leans away from the stack's middle, and by night the ring stands on its other side.
        chi = (1 if lean > 0 else -1)*(1 if cos_u > 0 else -1)*float(law.free(math.acos(np.clip(cos_u, -1, 1))))
        normal = about(about(np.cross(motion, pole), pole, math.radians(shingle)), motion, chi)
        mu = normal@to_star
        reflected, absorbed, patches = (np.interp(cos_u, grid, p) for p in PUSH)
        reflected += patches*(-.4 if cos_u > 0 else .7)
        behind = -(x@to_star)
        dark = behind > 0 and np.linalg.norm(x+behind*to_star) < BODY
        p0 = 0. if dark else LIGHT['flux_w_m2']/C*(LIGHT['flux_at_m']/np.linalg.norm(away))**2/loading*abs(mu)
        return np.concatenate([w, total-p0*(absorbed*to_star+2*reflected*mu*normal)])

    own = solve_ivp(pull, (0., air.times[steps[-1]]), np.concatenate([q[:, 0], v[:, 0]]), method='DOP853', rtol=1e-9,
                    atol=1e-3, max_step=3000.).y[:3, -1]
    dark_only = Rings(GM, BODY, 0*PUSH, loading, lean)
    unlit = fly(air, dark_only, *dark_only.start(air, np.array([2e7]), np.array([.05])), keep=1)[1][-1][:, 0]
    assert np.linalg.norm(places[-1][:, 0]-own) < .01*np.linalg.norm(unlit-own)
    assert np.linalg.norm(unlit-own) > 1e5


def test_an_unlit_ring_turns_as_lunar_theory_says():
    air = Sky.circles(365., 5400., star=dict(STAR, gm=1.), bodies=[PLANET], **LIGHT)
    rings = Rings(GM, BODY, 0*PUSH, 1., [10., -10., 20.])
    node = 1.8e7
    flown = at_rest(air, rings, np.full(3, node), 0.)
    assert flown['node_m'] == pytest.approx(node, rel=2e-3)
    assert flown['lean_deg'] == pytest.approx([10., 10., 20.], abs=.1)
    ring_rate, body_rate = math.sqrt(GM/node**3), 2*np.pi/PLANET['period_s']
    pull = PLANET['gm']/PLANET['distance_m']**3                          # here the body's mass sets no orbit of its own
    ratio = body_rate/ring_rate
    turns = np.degrees(.75*pull/ring_rate*np.cos(np.radians([10., 10., 20.]))*(1+.375*ratio))*DAY
    assert flown['turning_deg_per_day'] == pytest.approx(turns-360/365.25, abs=.012)


def test_a_launch_takes_back_what_the_last_flight_missed():
    air = Sky.circles(1., 5400., star=STAR, **LIGHT)
    rings, launch = Rings(GM, BODY, PUSH, .04, [10., -10.]), Launch(np.full(2, 1.9e7), .04)
    launch.correct(rings, dict(node_m=np.full(2, 1.919e7), lean_deg=np.array([10.2, 9.9]), loose=np.array([.003, 0.]),
                               loose_sideways=np.array([0., .002])))
    q, v = launch.state(air, rings)
    spin = np.cross(q, v, axis=0)
    size = np.linalg.norm(spin, axis=0)
    assert size**2/GM == pytest.approx(1.9e7/1.01, rel=1e-4)
    assert np.degrees(np.arcsin(q[2]/np.linalg.norm(q, axis=0))) == pytest.approx([9.8, -10.1])
    far = q/np.linalg.norm(q, axis=0)-np.cross(v, spin, axis=0)/GM       # toward the far point, as long as the eccentricity
    along = v/np.linalg.norm(v, axis=0)
    assert np.sum(far*q, 0)/np.linalg.norm(q, axis=0) == pytest.approx([.037, .04], abs=1e-4)
    assert np.sum(far*along, 0) == pytest.approx([0., -.002], abs=1e-4)


def test_launches_come_to_rest_wherever_they_start():
    air = Sky.circles(365., 5400., star=STAR, bodies=[PLANET], **LIGHT)
    rings = Rings(GM, BODY, PUSH, .04, [12.]*2)
    launch = Launch(np.full(2, 1.9e7), np.array([.01, .07]))
    for _ in range(3):
        flown = measure(air, GM, *fly(air, rings, *launch.state(air, rings)))
        launch.correct(rings, flown)
    assert flown['swing'].max() < .006
    assert flown['node_m'] == pytest.approx(1.9e7, rel=1e-3) and flown['lean_deg'] == pytest.approx(12., abs=.05)
    assert np.ptp(flown['turning_deg_per_day']) < .003 and np.ptp(flown['eccentricity']) < .002
    pull, rate = air.tide_strength()
    guess = settling(PUSH, .04, np.array([1.9e7]), GM, 1361/C, rate, pull)[0]
    assert guess == pytest.approx(flown['eccentricity'].mean(), rel=.25)


@pytest.mark.parametrize('lean', [9., -20.])
@pytest.mark.parametrize('roll', [{}, dict(night_deg=12.), dict(day_deg=20., night_back=.04)])
def test_the_push_along_the_motion_matches_a_sum_round_the_orbit(lean, roll):
    air, node, e, loading, shingle, count = Sky.circles(1., 5400., star=STAR, **LIGHT), 1.9e7, .045, .04, 1.5, 4000
    mean = 2*np.pi*(np.arange(count)+.5)/count                            # equal times on an ellipse, far point sunward
    true = mean
    for _ in range(40):
        true = true-(true-e*np.sin(true)-mean)/(1-e*np.cos(true))
    true = 2*np.arctan2(math.sqrt(1+e)*np.sin(true/2), math.sqrt(1-e)*np.cos(true/2))
    u, spin = true+np.pi, math.sqrt(GM*node)
    up = np.array([math.cos(math.radians(lean)), 0., math.sin(math.radians(lean))])[:, None]
    on = np.array([0., -1., 0.])[:, None]
    out, along = np.cos(u)*up+np.sin(u)*on, -np.sin(u)*up+np.cos(u)*on
    r = node/(1+e*np.cos(true))
    speed = GM/spin*e*np.sin(true)*out+spin/r*along
    place = dict(lean_deg=lean, body_over_node=BODY/node)
    level = level_patches(PUSH, 0., e, **place, **roll)[0]
    wide, still = 2*(node/(1-e*e))**2/GM*DAY, []
    for patches in ((0., 0.), level):
        rings = Rings(GM, BODY, PUSH, loading, np.full(count, lean), shingle_deg=shingle, day_patches=patches[0],
                      night_patches=patches[1], **roll)
        work = np.sum(rings.light(air, 0, r*out, speed)*speed, 0)*wide/count
        still.append([work[np.cos(u) > 0].sum(), work[np.cos(u) < 0].sum()])
    formula = pushes(PUSH, e, **place, **roll)['along'][0]*2*math.sin(math.radians(shingle))*DAY*LIGHT['flux_w_m2']/C/loading
    assert formula/math.sqrt(GM/(node/(1-e*e))**3) == pytest.approx(still[0], rel=3e-3)
    assert sum(still[0]) < -50 and abs(sum(still[1])) < 2


def test_a_ring_left_alone_spirals_in_and_its_patches_hold_it():
    air = Sky.circles(365., 2700., star=STAR, bodies=[PLANET], **LIGHT)
    place = dict(lean_deg=9., body_over_node=BODY/1.9e7)
    steady, larger = (level_patches(PUSH, x, .045, **place)[0] for x in (0., .1))
    level = np.array([[0., 0.], steady, larger, [0., 0.]])
    push = np.array([PUSH]*3+[0*PUSH])                                    # the last ring flies unlit
    rings = Rings(GM, BODY, push, .04, np.full(4, 9.), shingle_deg=1.5, day_patches=level[:, 0], night_patches=level[:, 1])
    launch = Launch(np.full(4, 1.9e7), [.045]*3+[0.])
    for _ in range(2):
        flown = measure(air, GM, *fly(air, rings, *launch.state(air, rings)))
        launch.correct(rings, flown)
    alone, held, _, unlit = flown['spiral_m_per_day']
    assert abs(unlit) < 25 and -300 < alone-unlit < -100 and abs(held-unlit) < .06*abs(alone-unlit)
    assert level[1, 0] < 0 < level[1, 1]                                  # less light turned away by day, more by night
    assert flown['eccentricity'][2]/flown['eccentricity'][1] == pytest.approx(1.1, abs=.03)


@pytest.mark.skipif(not DEFAULT_KERNEL.exists(), reason='the ephemeris is kept outside Git')
def test_the_two_sides_of_a_stack_turn_alike_once_the_shared_wobble_is_out():
    air = Sky.ephemeris(365., 5400., **LIGHT)
    rings = Rings(GM, BODY, PUSH, .04, [14., -14.])
    launch = Launch(np.full(2, 1.9e7), .04)
    for _ in range(2):
        path = fly(air, rings, *launch.state(air, rings))
        flown = measure(air, GM, *path)
        launch.correct(rings, flown)
    assert abs(np.subtract(*flown['turning_deg_per_day'])) < .008
    steps, q, v = path                                                   # a straight line through the same year
    pole, sun = air.pole[steps], air.star[steps]
    h = np.cross(q, v, axis=1)
    s = sun-np.sum(sun*pole, 1)[:, None]*pole
    angle = np.unwrap(np.arctan2(np.einsum('tim,ti->tm', h, np.cross(pole, s/np.linalg.norm(s, axis=1)[:, None])),
                                 np.einsum('tim,ti->tm', h, s/np.linalg.norm(s, axis=1)[:, None])), axis=0)
    straight = np.degrees(np.polyfit(air.times[steps]/DAY, angle, 1)[0])
    assert abs(np.subtract(*straight)) > .012


def test_a_share_of_steering_is_a_share_of_the_sideways_push():
    steer = Steer(dict(night_deg=35.), dict(day_deg=40., night_back=.08))
    even = np.stack([np.full(GRID, .05), np.zeros(GRID), np.zeros(GRID)])
    air = Sky.circles(1., 5400., star=STAR, **LIGHT)
    angles = np.linspace(-np.pi, np.pi, 1441)[:-1]
    place = 2e7*np.stack([np.cos(angles), -np.sin(angles), 0*angles])     # retrograde, in the star's plane
    speed = math.sqrt(GM/2e7)*np.stack([-np.sin(angles), -np.cos(angles), 0*angles])
    turns = []
    for share in (-1., -.5, -.25, .25, .5, 1.):
        rings = Rings(GM, 1., even, .03, np.full(len(angles), 1e-6), **{k: float(v) for k, v in steer.at(share).items()})
        push = rings.light(air, 0, place, speed)
        turns.append(np.mean(-push[2]*np.cos(angles)))                    # along the pole, which points down
    slow, fast = np.array(turns[:3]), np.array(turns[3:])
    assert slow[0]*fast[-1] < 0
    assert slow/slow[0] == pytest.approx([1., .5, .25], abs=.02) and fast/fast[-1] == pytest.approx([.25, .5, 1.], abs=.03)
    assert float(steer.at(-.5)['night_deg']) < 15.


def test_placing_agrees_with_a_linear_programme():
    rng, gap, found = np.random.default_rng(5), 4e4, 0
    node = np.tile(np.linspace(1.7e7, 2.1e7, 4000), (8, 1))
    for _ in range(60):
        n = len(node)
        middle, width = np.sort(rng.uniform(1.8e7, 1.9e7, n)), rng.uniform(5e4, 4e5, n)
        limit = rng.uniform(.2, 1.)
        found_at = place(Bands(node, (node-middle[:, None])/width[:, None], 0*node), limit, gap)
        low, high = middle-limit*width, middle+limit*width-gap
        apart = np.zeros((n-1, n))
        apart[np.arange(n-1), np.arange(n-1)], apart[np.arange(n-1), np.arange(1, n)] = 1, -1
        answer = linprog(np.zeros(n), A_ub=apart, b_ub=np.full(n-1, -2*gap), bounds=list(zip(low, high)))
        assert (found_at is not None) == answer.success
        if found_at is not None:
            found += 1
            assert np.diff(found_at).min() >= 2*gap-1 and (found_at >= low-1).all() and (found_at <= high+1).all()
    assert 10 < found < 50


def test_a_chart_gives_back_the_surfaces_it_was_flown_through():
    node, lean = (x.ravel() for x in np.meshgrid(np.linspace(1.7e7, 2.1e7, 7), [3., 8., 14., 20., 26.]))
    neutral = 1.89e7*(1+1.2e-4*lean**2)
    still = .08*(node-neutral)/1e6*np.sin(np.radians(lean))
    drifts = np.array([still-.004, still, still+.003])
    e = .04+np.array([-.004, 0., .003])[:, None]+1e-5*lean**2
    chart = Chart(np.tile(node, (3, 1)), np.tile(lean, (3, 1)), drifts/np.sin(np.radians(lean)), e)
    assert chart.miss < 2e-5
    at = np.array([1.89e7*(1+1.2e-4*144)+x for x in (-1e5, 0., 1e5)])
    share, own = (x[0] for x in chart.steering(at, 12.))
    size = .08*.1*math.sin(math.radians(12.))
    assert share == pytest.approx([size/.003, 0., -size/.004], abs=.01)
    assert own[2] == pytest.approx(.04+1e-5*144-.004*size/.004, abs=1e-4)
    rounder = chart.steering(at[1:2], 12., held=.02, star_deg_per_day=.9856)[0]
    assert rounder[0, 0] > 0                                      # a rounder ring turns slower and needs speeding up


def test_a_longer_orbit_turns_faster_as_the_chart_takes_it():
    """The tide of a body far out, averaged over its circle, on orbits through the same nodes: outward by half in the
    circle's plane and inward by the whole across it."""
    u, lean, rate = around(7200), math.radians(12.), []
    for e in (0., .05):
        q, v = conic(1.9e7, e, lean, u)
        time = np.sum(q*q, 1)/np.sum(q*q)
        torque = (np.cross(q, q*np.array([.5, .5, -1.]))*time[:, None]).sum(0)
        rate.append(np.linalg.norm(torque)/np.linalg.norm(np.cross(q[0], v[0])))
    assert rate[1]/rate[0]-1 == pytest.approx(SHAPE_TURNS*.05**2, rel=.02)


def test_nested_rings_keep_their_needs_and_share_a_change_between_them():
    count = np.arange(300)
    node = 1.8e7+1700.*count
    stack = lambda own: Stack(count/12., 0*count, node, 0.*count, own, .5)
    gentle = .04+1e-5*count
    held, share = nesting(stack(gentle), 900., 900.)
    assert held == pytest.approx(gentle) and share < 1e-9                 # nothing asks these rings to change
    steep = .04+.02*(count/300)**3
    held, share = nesting(stack(steep), 900., 900.)
    assert np.diff(node/(1+held)).min() > 899.9 and np.diff(node/(1-held)).min() > 899.9
    assert share == pytest.approx(np.max(np.abs(held/steep-1))) and held[-1] < steep[-1] and held[150] > steep[150]
    step = np.where(count < 150, .05, .046)
    held, share = nesting(stack(step), 900., 900.)
    assert .03 < share < .06 and held[149] < .05 and held[150] > .046
    assert nesting(stack(steep), 2000., 2000.) is None


def test_rows_keep_their_spacing_as_the_star_sees_them():
    far, shade, tilt = (lambda lean: 1.9e7+5e4*lean), (lambda r: 6.9e6+.0046*r), 5.6
    leans = rows(8900., far, shade, tilt)
    radius, across = np.array([far(x) for x in leans]), np.radians(leans+tilt)
    height, slant = radius*np.sin(across), 8900.*np.cos(across)              # with the star on the other side
    inside = height[1:] < shade(radius[1:])
    step = np.diff(height)/((slant[1:]+slant[:-1])/2)
    assert inside.sum() > 500 and step[inside] == pytest.approx(1., abs=1e-3) and (step[~inside] > .999).all()
    edge = radius*np.sin(np.radians(leans-tilt))+4450*np.cos(np.radians(leans-tilt))
    assert edge[-1] >= shade(radius[-1]) and edge[-2] < shade(radius[-2])


def test_a_stack_lays_order_and_shape_together():
    node, lean = (x.ravel() for x in np.meshgrid(np.linspace(1.7e7, 2.1e7, 9), [3., 8., 14., 20., 26.]))
    still = .08*(node-1.86e7*(1+1.5e-4*lean**2))/1e6*np.sin(np.radians(lean))
    turning = np.array([still-.005, still, still+.004])/np.sin(np.radians(lean))
    flown = np.array([np.tile(node, (3, 1)), np.tile(lean, (3, 1)), turning, np.tile(.04+6e-5*lean**2, (3, 1))])[:, None]
    chart = charts([flown], [1.7e7])
    leans, kinds = np.arange(.25, 25., .05), np.zeros(495, int)
    found = lay(chart, leans, kinds, 850., lambda s: (900.+400.*np.maximum(s.share, 0), 900.),
                lambda s, held: 50.+0*held, star=.9856, limit=.9)
    stack, held, _ = found
    assert np.diff(stack.node_m).min() >= 1799 and np.abs(stack.share).max() <= .9
    assert np.diff(stack.node_m/(1+held)).min() > 899.9
    again = np.array([chart[0].steering(np.array([p]), x, h, .9856)[0][0, 0] for p, x, h in zip(stack.node_m, leans, held)])
    assert stack.share[1:] == pytest.approx(again[1:], abs=.02)
    assert order(chart, leans, kinds, 6000.) is None


def small():
    """A quick array round a world with a planet and a star on circles."""
    spec = copy.deepcopy(DESIGN)
    spec['id'] = 'small'
    spec['world']['sky'] = dict(starts=[0.], days=365., step_s=5400., circles=dict(star=STAR, bodies=[PLANET]))
    spec['tiles'] = dict(annulus=spec['tiles']['annulus'])
    spec['stack'].update(node_gap_m=852, kinds=[dict(tile='annulus', shades_to_m=5.6e6, inmost_m=1.74e7)],
                         flown_nodes_m=[1.7e7, 1.78e7, 1.86e7, 1.94e7, 2.02e7])
    return spec


@pytest.fixture(scope='module')
def flown():
    """What a year of the small design's rings gives, which serves every variant of it below."""
    return array_design._fly((array_design.read(small()), 0., None))


@pytest.fixture(scope='module')
def laid(flown):
    """The small design with its rings in order, the star standing as far off its plane as the Moon's does."""
    case = array_design.read(small())
    flights, case.star_deg_per_day, _ = flown
    case.charts, case.star_rise_deg = charts([flights], [1.74e7]), 5.
    return case, *array_design.lay_out(case, 1.)[:2]


def conic(node, e, lean, u):
    """Places and velocities on retrograde rings at angles u from their sunward crossings, the star's plane as x and y."""
    node, e, lean, u = (x[:, None] for x in np.broadcast_arrays(*(np.atleast_1d(x) for x in (node, e, lean, u))))
    out, along = np.concatenate([np.cos(lean), 0*lean, np.sin(lean)], 1), np.array([0., -1., 0.])
    c, s, r, pull = np.cos(u), np.sin(u), node/(1-e*np.cos(u)), np.sqrt(GM/node)
    return r*(c*out+s*along), -pull*e*s*(c*out+s*along)+pull*node/r*(c*along-s*out)


def plate(q, v, shingle):
    """Normal, along and across of unrolled tiles square to their motion, but for the shingle."""
    motion, pole = v/np.linalg.norm(v, axis=1)[:, None], np.cross(q, v)
    pole = pole/np.linalg.norm(pole, axis=1)[:, None]
    out = np.cross(motion, pole)
    return math.sin(shingle)*motion+math.cos(shingle)*out, math.cos(shingle)*motion-math.sin(shingle)*out, pole


def test_no_ray_slips_between_the_rows_as_the_star_climbs(laid):
    case, stack, held = laid
    rng, count, half = np.random.default_rng(2), 4000, case.tiles[0].clear_m/2
    shingle, reach = math.radians(case.plan['shingle_deg']), 5.6e6
    for tilt in np.radians([0., 5., -5.]):
        star, up = np.array([math.cos(tilt), 0., math.sin(tilt)]), np.array([-math.sin(tilt), 0., math.cos(tilt)])
        size, turn = reach*np.sqrt(rng.random(count)), rng.uniform(0, 2*np.pi, count)
        across, height = size*np.cos(turn), size*np.sin(turn)
        ray, hit = across[:, None]*np.array([0., 1., 0.])+height[:, None]*up, np.zeros(count, bool)
        for side in (1, -1):
            lean = side*np.radians(stack.lean_deg)
            u = np.arcsin(-across[:, None]/(stack.node_m/(1-held)))
            for _ in range(4):
                u = np.arcsin(-across[:, None]*(1-held*np.cos(u))/stack.node_m)
            seen = stack.node_m/(1-held*np.cos(u))*np.cos(u)*np.sin(lean-tilt)
            which, ring = np.nonzero(np.abs(seen-height[:, None]) < 1.2*half)
            at, e, phase = u[which, ring], held[ring], rng.random(len(held))[ring]
            for step in (-1, 0, 1):                       # tiles follow each other at equal times, a pitch apart at u = 0
                slip = (phase+step-.5)*case.pitch_m*np.sqrt(1-2*e*np.cos(at)+e*e)/(1-e)
                q, v = conic(stack.node_m[ring], e, lean[ring], at+slip*(1-e*np.cos(at))/stack.node_m[ring])
                normal, along, pole = plate(q, v, shingle)
                miss = ray[which]+(np.sum((q-ray[which])*normal, 1)/(normal@star))[:, None]*star-q
                hit[which[(np.abs(np.sum(miss*along, 1)) < half) & (np.abs(np.sum(miss*pole, 1)) < half)]] = True
        assert hit.all(), f'{(~hit).sum()} of {count} rays pass with the star at {math.degrees(tilt):.0f} degrees'


def nearest(first, second, side):
    """The least distance from points spread over one square plate to another, each (place, normal, along, across)."""
    grid = np.linspace(-side/2, side/2, 11)
    a, b = (x.ravel() for x in np.meshgrid(grid, grid))
    best = np.inf
    for (q, _, along, across), (p, normal, t, w) in ((first, second), (second, first)):
        d = q+a[:, None]*along+b[:, None]*across-p
        inside = (np.abs(d@t) <= side/2+1) & (np.abs(d@w) <= side/2+1)
        if inside.any():
            best = min(best, np.abs(d[inside]@normal).min())
    return best


def test_crossing_tiles_keep_their_room_out_to_the_edge(laid):
    case, stack, held = laid
    shingle, slips = math.radians(case.plan['shingle_deg']), np.arange(-7500., 7501., 300.)
    gap = case.plan['node_gap_m']+array_design.lift(case, stack)+array_design.climb(case, stack, held)
    assert (np.diff(stack.node_m) >= 2*gap[:-1]-2).all()
    spare = case.plan['node_gap_m']-case.apart_m
    for k in (len(held)//4, len(held)//2, len(held)-1):
        for end in (np.pi/2, -np.pi/2):
            at, lean = end+slips/stack.node_m[k], math.radians(stack.lean_deg[k])
            inner, outer = conic(stack.node_m[k], held[k], lean, at), conic(stack.node_m[k]+gap[k], held[k], -lean, at)
            one, other = ([(q[i], *(x[i] for x in plate(q, v, shingle))) for i in range(len(slips))] for q, v in (inner, outer))
            least = min(nearest(a, b, case.side_m) for a in one for b in other)
            assert -3 < least-case.room_m-spare < 15, (k, end)


def test_each_kind_reaches_the_edge_of_its_own_shade():
    case = array_design.read(DESIGN)
    case.star_rise_deg = 5.1
    crossing = lambda lean: 1.92e7+6e4*np.asarray(lean)
    lean = rows(case.row_m, crossing, case.shade_m, case.tilt_deg)
    kind, radius = case.kinds(lean, crossing(lean)), crossing(lean)
    last, seen = int(np.flatnonzero(kind == 0)[-1]), np.radians(lean-case.tilt_deg)
    edge = radius*np.sin(seen)+case.row_m/2*np.cos(seen)
    moon = 1737400+radius*(6.957e8-1737400)/149597870700
    assert (np.diff(kind) >= 0).all() and set(kind) == {0, 1}
    assert edge[last] >= moon[last] and edge[last-1] < moon[last-1] and 10 < lean[last] < 12


def test_a_laid_stack_leaves_its_neighbours_the_room_the_design_names(laid):
    case, stack, held = laid
    plan, tile = case.plan, case.tiles[0]
    assert case.room_m == pytest.approx(plan['gate_m']+2*tile.half_depth_m+2*plan['keeping_error_m'])
    assert case.room_m-.05 < array_design.passing(case, stack, held) < case.room_m+20


def test_patches_make_up_for_a_ring_held_off_its_own_shape(laid):
    case, stack, held = laid
    pick = np.array([len(held)//2])
    ring = dict(lean_deg=stack.lean_deg[pick], body_over_node=BODY/stack.node_m[pick], service_deg=case.plan['service_deg'],
                **{k: v for k, v in case.steer.at(stack.share[pick]).items()})
    for change in (-.04, .06):
        shape = stack.eccentricity*(1+change)
        day, night = array_design.patch_levels(case, stack, shape, pick)[0]
        p = {k: x[0] for k, x in pushes(case.pushes[0], shape[pick], **ring).items()}
        drive = p['drive'].sum()+day*p['drive_patches'][0]+night*p['drive_patches'][1]
        assert drive == pytest.approx((1+change)*p['drive'].sum())
        assert p['along'].sum()+day*p['along_patches'][0]+night*p['along_patches'][1] == pytest.approx(0., abs=1e-9)


def test_tiles_follow_each_other_at_equal_times():
    case, node, e = array_design.read(DESIGN), 1.9e7, .06
    turn = 2*np.pi*math.sqrt((node/(1-e*e))**3/GM)
    _, v = conic(node, e, .2, 0.)
    assert array_design.tiles_in(case, node, e) == pytest.approx(turn*np.linalg.norm(v)/case.pitch_m, rel=1e-9)


def test_a_design_is_judged_line_by_line(monkeypatch, tmp_path, capsys, flown):
    spec = small()
    monkeypatch.setattr(array_design, '_fly', lambda job: flown)
    report = array_design.evaluate(spec, workers=1, fly_samples=False)
    assert report['flown_by'] == 'numpy'
    lines = {c['what']: c for c in report['checks']}
    assert report['closes'] and len(lines) == 7
    assert lines['steering that holds every ring']['needs'] < spec['stack']['steering_limit']
    patches = lines['annulus: patches turn it and hold its ring']
    turning, holding = (float(x) for x in re.findall(r'\d\.\d+', patches['note']))
    assert patches['needs'] == pytest.approx(turning+holding, abs=.011) and turning > .1 and holding > .3
    for change, failing in ((dict(node_gap_m=700.), 'gap between crossing rings'),
                            (dict(shingle_deg=1.), "gap between a ring's own tiles"),
                            (dict(ring_error_m=30.), "gap between a ring's own tiles"),
                            (dict(node_gap_m=2500.), 'steering that holds every ring')):
        worse = copy.deepcopy(spec)
        worse['stack'].update(change)
        found = array_design.evaluate(worse, workers=1, fly_samples=False)
        assert not found['closes'] and not {c['what']: c for c in found['checks']}[failing]['holds']
    by_compiled_code = lambda spec, workers=None, years=1, by=None: dict(report, closes=by == Flights('cpu', threads=3))
    monkeypatch.setattr(array_design, 'evaluate', by_compiled_code)
    compiled = ['--flights', 'cpu', '--threads', '3']
    path, kept = tmp_path/'design.json', tmp_path/'report.json'
    path.write_text(json.dumps(spec))
    assert array_design.main([str(path), *compiled, '--out', str(kept)]) == 0
    said = capsys.readouterr().out
    assert 'every check holds' in said and 'taken from assumed values: ' in said and 'power supply' in said
    assert json.loads(kept.read_text())['id'] == 'small'
    monkeypatch.setattr(array_design, 'evaluate', lambda *a, **k: pytest.fail('flown before the file was looked for'))
    with pytest.raises(SystemExit):
        array_design.main([str(path), '--out', str(kept)])
    monkeypatch.setattr(array_design, 'evaluate', by_compiled_code)
    assert array_design.main([str(path)]) == 1


def test_a_design_flies_its_rings_as_it_is_told(monkeypatch, tmp_path):
    spec, asked, pools = small(), [], []
    spec['world']['sky'].update(days=20., starts=[0., 1.])

    class Spy:
        def measure(self, sky, rings, q, v):
            asked.append(len(rings.lean))
            return measure(sky, rings.gm, *fly(sky, rings, q, v))

    class Pool:                                                           # runs the work here, and tells how it was set up
        def __init__(self, workers, context):
            pools.append((workers, context.get_start_method()))

        def __enter__(self):
            return self

        def __exit__(self, *error):
            return False

        map = staticmethod(map)

    monkeypatch.setattr(array_design, 'ProcessPoolExecutor', Pool)
    monkeypatch.setattr(array_design, 'asdict', lambda by: 'spy')
    real = array_design.sample_flight
    monkeypatch.setattr(array_design, 'sample_flight', lambda *job: real(*job, count=2, rounds=2))
    report = array_design.evaluate(spec, workers=2, by=Spy())
    assert report['flown_by'] == 'spy' and pools == [(2, 'forkserver')]
    assert len([n for n in asked if n > 100]) == 4 and len([n for n in asked if n <= 4]) == 4      # charts, then samples
    path, told = tmp_path/'design.json', []
    path.write_text(json.dumps(spec))
    monkeypatch.setattr(array_design, 'evaluate', lambda spec, by=None, **k: told.append(by) or dict(report, closes=True))
    for flights in ('numpy', 'cpu', 'gpu'):
        assert array_design.main([str(path), '--flights', flights]) == 0
    assert told == [None, Flights('cpu'), Flights('gpu', 4)]

    def lacking(*a, **k):
        raise CannotFly('no compiler here')

    monkeypatch.setattr(array_design, 'evaluate', lacking)
    with pytest.raises(SystemExit) as stop:
        array_design.main([str(path), '--flights', 'cpu'])
    assert stop.value.code == 2                                           # 1 is for a design that fails


def test_the_hardest_year_counts(monkeypatch, flown):
    spec, (rings, rate, rise) = small(), flown
    faster = rings.copy()
    faster[2] += .004                                                     # a year in which every plane turns faster

    def needs(years):
        spec['world']['sky']['starts'] = [float(i) for i in range(len(years))]
        monkeypatch.setattr(array_design, '_fly', lambda job: (years[int(job[1])], rate, rise))
        lines = {c['what']: c['needs'] for c in array_design.evaluate(spec, workers=1, fly_samples=False)['checks']}
        return lines['the same rings in their hardest year']-lines['steering that holds every ring']

    alike, one_of_two, one_of_four = needs([rings]), needs([rings, faster]), needs([rings, rings, rings, faster])
    assert abs(alike) < .02 and one_of_two > .02
    assert one_of_four > 1.3*one_of_two                                   # it stands further off the mean of the four


def test_sampled_rings_settle_where_the_stack_wants_them(laid):
    case, stack, held = laid
    pick, found = array_design.sample_flight(case, 0., stack, held, count=2, rounds=4)
    assert len(pick) == 2 and pick[-1] == len(held)-1
    assert found['steering_needed'] == pytest.approx(found['steering_set'], abs=.03)
    assert found['steering_needed'] == pytest.approx(found['steering_laid'], abs=.15)
    assert found['eccentricity'] == pytest.approx(found['held_at'], rel=.02)
    assert np.abs(found['node_missed_by_km']).max() < 15


def test_a_tile_that_cannot_carry_its_loads_fails_the_design(tmp_path, capsys):
    spec = small()
    spec['tiles']['annulus']['support'].update(depth_m=8, bay_m=8, chord_radius_m=.15)
    path = tmp_path/'weak.json'
    path.write_text(json.dumps(spec))
    assert array_design.main([str(path), '--out', str(tmp_path/'report.json')]) == 1
    assert 'every tile carries its loads' in capsys.readouterr().out
    assert not json.loads((tmp_path/'report.json').read_text())['closes']


@pytest.mark.parametrize('change, complaint', [
    (dict(overlap_across_m=9500), 'half of a tile'), (dict(heat_inward_share=5.), 'stops at 1'),
    (dict(kinds=[dict(tile='annulus', shades_to_m=0, inmost_m=1.74e7)]), 'further out')])
def test_a_design_that_makes_no_stack_is_refused(change, complaint):
    spec = small()
    spec['stack'].update(change)
    with pytest.raises(ValueError, match=complaint):
        array_design.read(spec)


def test_the_open_moon_design_is_read_and_its_tiles_hold_their_loads():
    case = array_design.read(DESIGN)
    assert case.names == ['window', 'annulus'] and all(c['holds'] for c in array_design._tile_checks(case))
    assert case.apart_m <= DESIGN['stack']['node_gap_m']
    wrong = copy.deepcopy(DESIGN)
    wrong['stack']['kinds'][0]['tile'] = 'mirror'
    with pytest.raises(ValueError, match='mirror'):
        array_design.read(wrong)


def test_heat_matches_the_ring_averages_for_tiles_that_do_not_roll():
    case = array_design.read(DESIGN)
    case.pushes = [np.stack([np.zeros(GRID), np.full(GRID, .03), np.zeros(GRID)])]*2
    n, node, e, lean = 48, 1.9e7, .05, 9.
    stack = Stack(np.full(n, lean), np.zeros(n, int), np.full(n, node), np.zeros(n), np.full(n, e), 0.)
    found = array_design.glow(case, stack, stack.eccentricity)
    ring = dict(sunward_radius_m=node/(1-e), eccentricity=e, star_elevation_deg=lean, roll_deg=0, service_half_angle_deg=25,
                ramp_deg=30, light_share=dict(sunward=1., far=1.), inward_share=case.plan['heat_inward_share'])
    own = ring_heat(ring, SimpleNamespace(absorptance=.03), 1361, BODY)
    area = 2*n*array_design.tiles_in(case, node, e)*case.tiles[0].film_area_m2
    assert found['day'] == pytest.approx(own['day']*area/(2*math.pi*BODY**2), rel=1e-3)
    assert found['whole'] == pytest.approx((own['day']+own['night'])*area/(4*math.pi*BODY**2), rel=1e-3)


def test_middle_rings_get_room_for_their_roll():
    case = array_design.read(DESIGN)
    lean = np.array([.0127, .038, .3, 6.])
    stack = Stack(lean, np.zeros(4, int), 1.8e7+np.arange(4)*1700., np.full(4, -.5), np.full(4, .04), .5)
    lift = array_design.lift(case, stack)
    assert lift[0] > lift[2] > lift[3] and lift[3] < 1.


def test_neighbours_that_roll_apart_lose_room():
    case = array_design.read(DESIGN)
    lean = np.array([8., 8.03, 8.06])
    alike = Stack(lean, np.zeros(3, int), 1.86e7+1800.*np.arange(3), np.array([.4, .4, .4]), np.full(3, .045), .4)
    apart = Stack(lean, alike.kind, alike.node_m, np.array([.5, .3, .3]), alike.eccentricity, .5)
    even, uneven = (array_design.passing(case, s, s.eccentricity) for s in (alike, apart))
    roll = [math.asin(float(case.steer.at(x)['night_back'])/(1+.3**3)) for x in (.4, .5, .3)]
    # At the far side the back roll takes its sine of the row, and a difference in roll half a tile's side of its own.
    gap, shingle = 1800/1.045, math.radians(case.plan['shingle_deg'])
    left = lambda x: (gap*math.cos(x)-case.row_m*math.sin(x))*math.cos(shingle)-1e4*math.sin(shingle)
    assert even == pytest.approx(left(roll[0]), abs=1.)
    assert uneven == pytest.approx(left(roll[1])-5e3*math.sin(roll[1]-roll[2]), abs=1.)
