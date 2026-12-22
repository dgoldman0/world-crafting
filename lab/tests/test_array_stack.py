"""Rings flown many at once, what light does to them and their order in a stack. Flights are held against a separate
integration and against lunar theory, and the order against every other one."""
import itertools
import math

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from protection.dynamics.ephemeris import DEFAULT_KERNEL
from worldlab.array_dynamics import (DAY, Launch, Rings, Sky, carry, flown, fly, light_per_turn, measure, settling,
                                     steadying)
from worldlab.array_film import GRID, film, film_push
from worldlab.array_flights import Flights, Missing, library
from worldlab.array_roll import Roll, around
from worldlab.array_stack import (ROLLS, SHAPE_TURNS, Chart, Needs, Steer, _least_radii, _settled, _steps, _traced, charts,
                                  fly_kinds, follow, lay, rows)

GM, BODY, C = 4902800118000., 1737400., 299792458.
LIGHT = dict(flux_w_m2=1361., flux_at_m=1.496e11, star_radius_m=6.957e8)
STAR = dict(gm=1.327e20, distance_m=1.496e11, period_s=365.25*DAY)
PLANET = dict(gm=3.986e14, distance_m=3.844e8, period_s=27.32*DAY, phase_deg=40.)
PUSH = film_push(film(dict(titania_um=.1, silica_um=4., coated=True)).patched(.03), 1.08, 1.11)


@pytest.fixture(scope='module')
def by():
    """Compiled flights where this machine has the compiler, and NumPy's where it lacks it."""
    try:
        library('cpu', 8)
    except Missing:
        return None
    return Flights('cpu', threads=2)


def at_rest(sky, rings, node, shape, passes=2, by=None):
    """The measurements of rings on the wanted mean orbits, flown with every launch corrected by the flight before."""
    launch = Launch(node, shape)
    for _ in range(passes):
        found = flown(sky, rings, *launch.state(sky, rings), by)
        launch.correct(rings, found)
    return found


def about(v, axis, angle):
    return v*math.cos(angle)+np.cross(axis, v)*math.sin(angle)+axis*(axis@v)*(1-math.cos(angle))


@pytest.mark.parametrize('lean, roll', [(16., dict(night_deg=35.)), (-9., dict(day_deg=30., night_back=.06))])
def test_a_ring_flies_as_a_separate_integration_says(lean, roll):
    days, step, loading, shingle, steeper = 12., 1350., .03, 2., 1.
    air = Sky.circles(days, step, star=STAR, bodies=[PLANET], **LIGHT)
    marks = np.array([[-.4, .1, .7, .3], [.2, -.1, .5, -.6]])             # by quarter, at the start and at the end
    rings = Rings(GM, BODY, PUSH, loading, lean, shingle_deg=shingle, steeper_deg=steeper, patches=marks[:, None], **roll)
    rings.more_roll, rings.more_patches = np.array([.02]), np.array([-.15])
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
        chi = (1 if lean > 0 else -1)*(1 if cos_u > 0 else -1)*float(law.free(math.acos(np.clip(cos_u, -1, 1))))+.02
        ahead = shingle+(0. if cos_u > 0 else steeper*cos_u**2)
        normal = about(about(np.cross(motion, pole), pole, math.radians(ahead)), motion, chi)
        mu = normal@to_star
        reflected, absorbed, patches = (np.interp(cos_u, grid, p) for p in PUSH)
        level = marks[0]+(marks[1]-marks[0])*t/air.times[-1]
        reflected += patches*(level[(0 if cos_u > 0 else 2)+(0 if w@to_star > 0 else 1)]-.15)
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
    assert settling(air, rings, 1.9e7)[0] == pytest.approx(flown['eccentricity'].mean(), rel=.25)


@pytest.mark.parametrize('height, sideways', [(0., 0.), (4., 0.), (0., .02)])
@pytest.mark.parametrize('patches', [(0., 0., 0., 0.), (.6, 0., 0., 0.), (0., -.5, 0., .8)])
def test_what_light_does_in_a_turn_matches_a_flight_through_one(height, sideways, patches):
    """Six rings, each alone with a weak star that stands still, through one whole turn of its own."""
    lean, node, shape = [2., -4., 12., -16., 9., 24.], np.linspace(1.76e7, 2e7, 6), np.array([.03, .05, .04, .06, .05, .02])
    roll = dict(night_deg=[0., 35., 20., 0., 0., 10.], day_deg=[0., 0., 0., 40., 15., 0.],
                night_back=[0., 0., 0., .08, .03, 0.])
    star = 1.496e11*np.array([math.cos(math.radians(height)), 0., math.sin(math.radians(height))])
    ahead, faint = np.array([0., -1., 0.]), dict(LIGHT, flux_w_m2=.1361)
    whole = lambda q, v: (np.cross(q[:, 0], v[:, 0]), q[:, 0], v[:, 0])
    for i in range(6):
        turn, steps = 2*np.pi*math.sqrt((node[i]/(1-shape[i]**2))**3/GM), 720
        t = np.arange(2*steps+1)*turn/steps/2
        sky = Sky(t, np.tile(star, (len(t), 1)), [], np.tile([0., 0., 1.], (len(t), 1)), **faint)
        rings = Rings(GM, BODY, PUSH, .05, lean[i], shingle_deg=1.5, steeper_deg=.7, patches=np.array(patches)[None, None],
                      **{k: x[i] for k, x in roll.items()})
        q, v = rings.start(sky, node[i]/(1-shape[i]), shape[i], sideways)
        *_, q1, v1 = carry(sky, rings, q, v, keep=steps)
        (h, a, b), (h1, a1, b1) = whole(q, v), whole(q1, v1)
        far = lambda h, q, v: q/np.linalg.norm(q)-np.cross(v, h)/GM
        moved, tipped = far(h1, a1, b1)-far(h, a, b), h1/np.linalg.norm(h1)-h/np.linalg.norm(h)
        top, side = a/np.linalg.norm(a), math.copysign(1., lean[i])
        flown = np.array([h1@h1/(h@h)-1, moved@top, moved@ahead, side*(tipped@top), -side*(tipped@ahead)])
        film, quarters = light_per_turn(sky, rings, node[i], shape[i], height, sideways=sideways)
        found = (film+quarters@np.array(patches))[:, 0]*turn
        assert found == pytest.approx(flown, abs=8e-3*np.abs(flown[2]))
        assert found[2] < 0                                               # the far point is driven against the motion
        alone, none = light_per_turn(sky, rings, node[i], shape[i], height, sideways=sideways, patches=False)
        assert none is None and (alone == film).all()


def test_the_light_of_a_turn_does_not_hang_on_where_the_steps_fall():
    """Tiles start a fraction of a step apart, so each switches its patches and meets the shadow at other points of its
    steps. Against steps a quarter as long, all of them miss by the same."""
    ahead, levels = np.linspace(0., .075, 8), np.array([.8, -.8, -.8, .8])
    for lean, apart_m, lit_m in ((8., 100., 1e5), (1., 300., 1e5)):       # clear of the shadow, and through it
        ends = []
        for step in (2700., 675.):
            air = Sky.circles(20., step, star=dict(STAR, gm=1.), **LIGHT)
            rings = Rings(GM, BODY, PUSH, .05, np.full(8, lean), shingle_deg=1.2, patches=np.tile(levels, (1, 8, 1)))
            q, v = rings.start(air, np.full(8, 1.9e7), .045, ahead=ahead)
            *_, q, v = carry(air, rings, q, v)
            ends.append(1.9e7*(q/np.linalg.norm(q, axis=0)-np.cross(v, np.cross(q, v, axis=0), axis=0)/GM))
        assert np.ptp(ends[0]-ends[1], axis=1).max() < apart_m
        assert np.linalg.norm(ends[1].mean(1)-1.9e7*.045*np.array([1., 0., 0.])) > lit_m


def test_the_star_runs_ahead_of_its_even_place_as_kepler_says():
    days, e, first = 365., .0167, 1.3
    a = STAR['distance_m']
    rate = math.sqrt(STAR['gm']/a**3)
    t = Sky.times(days, 5400.)
    mean = first+rate*t
    eccentric = mean
    for _ in range(20):
        eccentric = mean+e*np.sin(eccentric)
    true = 2*np.arctan2(math.sqrt(1+e)*np.sin(eccentric/2), math.sqrt(1-e)*np.cos(eccentric/2))
    r = a*(1-e*np.cos(eccentric))
    path = np.stack([r*np.cos(true), r*np.sin(true), 0*t], -1)
    sky = Sky(t, path, [(STAR['gm'], path)], np.tile([0., 0., 1.], (len(t), 1)), *LIGHT.values())
    steps = np.arange(0, len(t), 200)
    ahead = np.angle(np.exp(1j*(true-mean)))[steps]
    assert np.degrees(np.abs(ahead).max()) > 1.8 and np.degrees(np.abs(sky.uneven(steps)-ahead).max()) < .01
    assert np.abs(Sky.circles(days, 5400., star=STAR, bodies=[PLANET], **LIGHT).uneven(steps)).max() < 1e-9


def test_a_steeper_night_keeps_an_orbit_its_size(by):
    """A ring that barely leans faces a star that is alone all year, and its growth shows without the swings of a month."""
    air, shape = Sky.circles(365., 2700., star=STAR, **LIGHT), .051
    rings = Rings(GM, BODY, np.array([PUSH, PUSH, 0*PUSH]), .05, np.full(3, .5), shingle_deg=1.5)     # the last flies unlit
    rings.steeper = np.where(np.arange(3) == 1, steadying(air, rings.take(slice(0, 1)), 1.92e7, shape), 0.)
    found = at_rest(air, rings, np.full(3, 1.92e7), np.array([shape, shape, 0.]), 3, by)
    assert found['eccentricity'][:2] == pytest.approx(shape, abs=2e-4) and 0 < math.degrees(rings.steeper[1]) < 2.
    spiral = found['spiral_m_per_day']-found['spiral_m_per_day'][2]
    assert spiral[0] < -100 and abs(spiral[1]) < .01*abs(spiral[0])
    # The shingle drives the far point aside, too, by what the turning of the orbit's axis against the star leaves of it.
    lit, aside = rings.take(slice(0, 2)), found['sideways'][:2]
    _, toward, along, *_ = light_per_turn(air, lit, 1.92e7, shape, sideways=aside, patches=False)[0]
    assert aside == pytest.approx(-shape*toward/along, abs=2e-4) and aside[1] > .0015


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


def test_the_order_is_the_best_of_all_that_there_are():
    rng, fits = np.random.default_rng(1), 0
    for _ in range(120):
        n = rng.integers(2, 5)
        needs = Needs(rng.uniform(.5, 1.5, n-1), rng.uniform(.5, 3., n), np.cumsum(rng.uniform(0., .6, n)))
        low = np.sort(rng.uniform(0., 4*n, n))+rng.uniform(0., .5, (2, n))                          # by side and ring
        high, best = low+rng.uniform(3., 6*n, (2, n)), np.inf
        for first in itertools.combinations(range(2*n), n):               # every way to merge the two sides
            side = np.ones(2*n, int)
            side[list(first)] = 0
            ring = np.where(side == 0, np.cumsum(side == 0), np.cumsum(side == 1))-1
            steps, at, ok = _steps(np.stack([side, ring], 1), needs), 0., True
            for m, k in enumerate(ring):
                at = max(at+(steps[m-1] if m else 0.), low[side[m], k])
                ok &= at <= high[side[m], k]
            best = min(best, at) if ok else best
        last = _least_radii(low, high, needs)
        assert (last is None) == np.isinf(best)
        if last is not None:
            fits += 1
            assert min(last[0][n, n], last[1][n, n]) == pytest.approx(best)
            order = _traced(last, needs)
            radii = _settled(order, low, high, needs)
            assert (np.diff(radii) >= _steps(order, needs)-1e-9).all()
            assert (radii >= low[tuple(order.T)]-1e-9).all() and (radii <= high[tuple(order.T)]+1e-9).all()
    assert 20 < fits < 119


def made_up(node, lean, neutral, slow=.004, fast=.003):
    """What flights of one kind of tile would give, (quantity, kind, roll, ring): a drift that is still at the radius
    `neutral` and takes on evenly with the roll, and the weight that rests each ring."""
    still = .08*(node-neutral)/1e6*np.sin(np.radians(lean))
    drift = np.array([still+x*(slow if x < 0 else fast) for x in ROLLS])
    weight = 1.+1e-4*lean**2-.1*np.abs(ROLLS)[:, None]
    many = (len(ROLLS), 1)
    return np.array([np.tile(node, many), np.tile(lean, many), drift/np.sin(np.radians(lean)), weight])[:, None]


def test_a_chart_gives_back_the_surfaces_it_was_flown_through():
    node, lean = (x.ravel() for x in np.meshgrid(np.linspace(1.7e7, 2.1e7, 7), [3., 8., 14., 20., 26.]))
    chart = Chart(*made_up(node, lean, 1.89e7*(1+1.2e-4*lean**2))[:, 0], limits=(0., 9.))
    assert chart.miss < 2e-5
    at = np.array([1.89e7*(1+1.2e-4*144)+x for x in (-1e5, 0., 5e4, 1e5, 4e5)])
    share, weight, off = (x[0] for x in chart.steering(at, 12.))
    size = .08*.1*math.sin(math.radians(12.))
    assert share == pytest.approx([size/.003, 0., -size/.008, -size/.004, -size/.001], abs=.01)      # past the full roll too
    assert weight == pytest.approx(1.+1e-4*144-.1*np.minimum(np.abs(share), 1.), abs=1e-3) and np.abs(off).max() < 1e-12
    late = chart.steering(at[1:2], 12., missed=-.0015)[0]                 # planes that turn slower than the chart says
    assert late[0, 0] == pytest.approx(.5, abs=.01)
    chart.limits = (1.05, 1.5)                                            # tiles that weigh too much for their ring
    share, weight, off = (x[0, 1] for x in chart.steering(at, 12.))
    assert weight == 1.05 and off == pytest.approx(1.0144/1.05-1, abs=1e-3)


def test_tiles_are_flown_at_the_weight_that_rests_their_ring_at_the_shape(by):
    air = Sky.circles(365., 5400., star=STAR, bodies=[PLANET], **LIGHT)
    steer, shape = Steer(dict(night_deg=30.), dict(day_deg=35.)), .045
    node, lean, turning, weight = fly_kinds(air, GM, BODY, [(PUSH, .03)], steer, [1.85e7, 1.95e7], shape, service_deg=25.,
                                            shingle_deg=1.2, leans_deg=(8., 16.), by=by)
    assert node.shape == (1, len(ROLLS), 8) and lean == pytest.approx(np.broadcast_to([8., 16.]*4, lean.shape), abs=.1)
    k, ring = 1, 6                                                        # the slow roll in part, on the far side, 8 degrees
    r = lambda heavier: Rings(GM, BODY, PUSH, .03*weight[0, k, ring]*heavier, -8., shingle_deg=1.2, **steer.at(ROLLS[k]))
    for heavier, wide in ((1., .02), (1.2, .1)):
        rings = r(heavier)
        rings.steeper = steadying(air, rings, 1.95e7, shape)
        found = at_rest(air, rings, np.array([1.95e7]), shape, 4, by)
        assert found['eccentricity'][0]*heavier == pytest.approx(shape, rel=wide)
        if heavier == 1.:
            assert found['turning_deg_per_day'][0] == pytest.approx(turning[0, k, ring], abs=2e-3)
    turns = turning[0].reshape(len(ROLLS), 2, 2, 2).mean(1)                # of both sides
    assert (np.diff(turns, axis=0) > 0).all()                             # from the slow roll to the fast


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


@pytest.mark.parametrize('sizes', [(8900., 8900.), (8900., 12400.)])
def test_rows_keep_their_spacing_as_the_star_sees_them(sizes):
    far, tilt = (lambda lean: 1.9e7+5e4*lean), 5.6
    inner, shade = (lambda r: 1.75e6+.0046*r), (lambda r: 6.9e6+.0046*r)
    leans, kinds = rows(sizes, far, [inner, shade], tilt, lap_m=700.)
    radius, across, own = np.array([far(x) for x in leans]), np.radians(leans+tilt), np.array(sizes)[kinds]
    height, slant = radius*np.sin(across), np.cos(across)                    # with the star on the other side
    inside, joint = height[1:] < shade(radius[1:]), np.diff(kinds) != 0
    apart = (own[1:]+own[:-1])/2                                             # half of a row of either
    step = np.diff(height)/(apart*(slant[1:]+slant[:-1])/2)
    assert inside.sum() > 400 and step[inside & ~joint] == pytest.approx(1., abs=1e-3) and (step[~inside] > .999).all()
    assert joint.sum() == 1 and step[joint] == pytest.approx(1-700/apart[joint], abs=2e-3)
    edge = radius*np.sin(np.radians(leans-tilt))+own/2*np.cos(np.radians(leans-tilt))
    last = int(np.flatnonzero(joint)[0])                                     # each kind fills its own shade and stops there
    assert edge[last] >= inner(radius[last]) and edge[last-1] < inner(radius[last-1])
    assert edge[-1] >= shade(radius[-1]) and edge[-2] < shade(radius[-2])
    more, longer = rows(sizes, far, [inner, shade], tilt, lap_m=700., spare=[2, 0])
    assert (longer == 0).sum() == (kinds == 0).sum()+2 and abs(len(more)-len(leans)) < 2
    # A kind that hands over at a lean stops at the first ring there, and the next one fills the shade that both serve.
    handed, three = rows([7000., *sizes], far, [inner, inner, shade], tilt, 700., None, [5., None, None])
    first = handed[three == 0]
    assert first[-2] < 5. <= first[-1] and set(three) == {0, 1, 2}
    end = int(np.flatnonzero(three == 1)[-1])
    reached = [far(x)*math.sin(math.radians(x-tilt))+sizes[0]/2*math.cos(math.radians(x-tilt)) for x in handed[[end-1, end]]]
    assert reached[1] >= inner(far(handed[end])) and reached[0] < inner(far(handed[end-1]))


def test_rows_stay_closed_where_a_ring_lies_far_out_beyond_a_run_of_the_other_side():
    row, tilt, count = 9000., 5.6, 700
    radius = 1.85e7+1200.*np.arange(count)
    radius[300:] += 90e3                                                     # eighty rings of the other side
    edge = np.full(count, 6.9e6)
    closer = np.where(np.arange(count-1) == 299, 1500., 0.)
    lean = np.radians(follow(row-closer, radius, edge, tilt, .4*row))
    assert lean[0] == pytest.approx(.4*row/radius[0]) and lean[300] < lean[299] and (np.delete(np.diff(lean), 299) > 0).all()
    for star in np.radians([tilt, 0., -tilt]):
        height, slant = radius*np.sin(lean+star), row*np.cos(lean+star)
        needed = height[:-1] < edge[:-1]
        step = np.diff(height)/slant[:-1]
        assert step[needed].max() < 1.+2e-3                                  # never open, wherever the star stands
        if star > 0:
            assert step[needed][:290] == pytest.approx(1., abs=2e-3) and step[299] == pytest.approx(1-1500/row, abs=2e-3)


def test_a_stack_gives_every_ring_its_room_with_the_least_steering():
    node, lean = (x.ravel() for x in np.meshgrid(np.linspace(1.7e7, 2.1e7, 9), [3., 8., 14., 20., 26.]))
    flown = made_up(node, lean, 1.86e7*(1+1.5e-4*lean**2), slow=.005, fast=.004)
    chart, leans = charts([flown], [1.7e7], [(.5, 2.)]), np.arange(.25, 25., .05)
    n = len(leans)
    needs, found = Needs(np.full(n-1, 1000.), 450.+20.*leans, 100.*np.arange(n)), {}
    for order in ('blocks', 'alternate'):
        stack = found[order] = lay(chart, leans, np.zeros(n, int), needs, order)
        radii = stack.node_m[stack.order[:, 0], stack.order[:, 1]]
        assert (np.diff(radii) >= _steps(stack.order, needs)-.1).all()
        assert np.abs(stack.share).max() <= stack.steering_share+.01
        # Every ring gets the very roll that stops its drift by the chart, where one roll gives way to the other as well.
        for node_m, share, weight in zip(stack.node_m, stack.share, stack.weight):
            drift, rests = chart[0].at(node_m, leans, paired=True)
            assert max(abs(np.interp(x, ROLLS, d)) for x, d in zip(share, drift.T)) < 1e-12
            assert weight == pytest.approx([np.interp(x, ROLLS, w) for x, w in zip(share, rests.T)])
        alone = [x[0, 0] for x in chart[0].steering(np.array([stack.node_m[1, 200]]), leans[200])]
        assert alone == pytest.approx([x[1, 200] for x in (stack.share, stack.weight, stack.off_shape)], abs=1e-12)
    assert found['alternate'].changes == 2*n-1 and 10 < found['blocks'].changes < n
    assert found['blocks'].steering_share < found['alternate'].steering_share and found['blocks'].lean_deg.shape == (2, n)
    kept = lay(chart, leans, np.zeros(n, int), needs, found['blocks'].order)                 # the same order, spaced anew
    assert (kept.order == found['blocks'].order).all() and kept.steering_share <= found['blocks'].steering_share+.01
    wide = Needs(9*needs.along, 9*needs.across, needs.swing)
    assert all(lay(chart, leans, np.zeros(n, int), wide, order) is None for order in ('blocks', kept.order))


def conic(node, e, lean, u):
    """Places and velocities on retrograde rings at angles u from their sunward crossings, the star's plane as x and y."""
    node, e, lean, u = (x[:, None] for x in np.broadcast_arrays(*(np.atleast_1d(x) for x in (node, e, lean, u))))
    out, along = np.concatenate([np.cos(lean), 0*lean, np.sin(lean)], 1), np.array([0., -1., 0.])
    c, s, r, pull = np.cos(u), np.sin(u), node/(1-e*np.cos(u)), np.sqrt(GM/node)
    return r*(c*out+s*along), -pull*e*s*(c*out+s*along)+pull*node/r*(c*along-s*out)
