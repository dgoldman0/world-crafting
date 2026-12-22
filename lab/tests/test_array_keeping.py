"""Rings kept on their paths through a year, and tiles that steer themselves. The parts are held against orbits known in
closed form and against the same problem solved in one piece."""
import math

import numpy as np
import pytest

from worldlab import array_keeping as keeping
from worldlab.array_dynamics import DAY, Rings, Sky, light_per_turn, steadying
from worldlab.array_film import film, film_push
from worldlab.array_flights import Flights, Missing, library
from worldlab.array_keeping import Course, Field, Hand, Light, Year, off_path, settle, steer

GM, BODY = 4902800118000., 1737400.
LIGHT = dict(flux_w_m2=1361., flux_at_m=1.496e11, star_radius_m=6.957e8)
STAR = dict(gm=1.327e20, distance_m=1.496e11, period_s=365.25*DAY)
PLANET = dict(gm=3.986e14, distance_m=3.844e8, period_s=27.32*DAY, phase_deg=40.)
PUSH = film_push(film(dict(titania_um=.1, silica_um=4., coated=True)).patched(.045), 1.08, 1.11)


@pytest.fixture(scope='module')
def by():
    """Compiled flights where this machine has the compiler, and NumPy's where it lacks it."""
    try:
        library('cpu', 8)
    except Missing:
        return None
    return Flights('cpu', threads=2)


@pytest.fixture(scope='module')
def year():
    return Year(Sky.circles(365., 2700., star=STAR, bodies=[PLANET], **LIGHT))


def ellipses(year, node, shape, lean, aside=0., every=1, steps=None, gravity=GM):
    """Courses on ellipses that keep their size and shape and turn evenly with the star, the far point toward it."""
    n, dt = len(node), year.sky.step
    k = 2*np.arange(0, steps or (len(year.sky.times)-1)//2, every)
    t, star = year.sky.times[k], year.sky.star[k]
    turned = np.arctan2(star[:, 1], star[:, 0])
    q, v = np.empty((len(k), 3, n)), np.empty((len(k), 3, n))
    for j in range(n):
        a, e, s = node[j]/(1-shape[j]**2), shape[j], np.sign(lean[j])
        mean = np.sqrt(gravity/a**3)*t+np.pi+.7*j                       # from the near point, which lies on the night side
        anomaly = mean
        for _ in range(30):
            anomaly = anomaly-(anomaly-e*np.sin(anomaly)-mean)/(1-e*np.cos(anomaly))
        true = 2*np.arctan2(math.sqrt(1+e)*np.sin(anomaly/2), math.sqrt(1-e)*np.cos(anomaly/2))
        tipped = s*math.sin(abs(lean[j]))
        pole = np.array([tipped*math.cos(aside), tipped*math.sin(aside), -math.cos(lean[j])])
        near = -np.array([1., 0., 0.])+pole*pole[0]
        near /= np.linalg.norm(near)
        ahead, r, pace = np.cross(pole, near), node[j]/(1+e*np.cos(true)), math.sqrt(gravity/node[j])
        place = r*(np.outer(near, np.cos(true))+np.outer(ahead, np.sin(true)))
        speed = pace*(-np.outer(near, np.sin(true))+np.outer(ahead, e+np.cos(true)))
        c, sn = np.cos(turned), np.sin(turned)
        for out, x in ((q, place), (v, speed)):
            out[:, :, j] = np.stack([c*x[0]-sn*x[1], sn*x[0]+c*x[1], x[2]], 1)
    return q, v


def test_what_is_slow_in_a_year_is_told_from_the_months(year):
    t, turn = year.days, 2*np.pi/29.53
    slow = 3.+2.*(t/365)-4.*(t/365)**3
    month = 5.*np.cos(turn*t+.4)+7.*np.sin(2*turn*t)
    season = 1.5*np.cos(year.sky.season()[year.k]+.3)
    found = year.slow((slow+month)[:, None])
    days = np.linspace(5, 360, 50)
    assert (year.basis(days)@found)[:, 0] == pytest.approx(3.+2.*(days/365)-4.*(days/365)**3, abs=.02)
    assert (year.basis(days, 1)@found)[:, 0] == pytest.approx((2.-12.*(days/365)**2)/365, abs=3e-3)
    level = 3.+2.*(t/365-.5)
    assert year.middle((level+season+month)[:, None])[0] == pytest.approx(3., abs=.02)
    assert year.drift((level+season+month)[:, None])[0] == pytest.approx(2./365, abs=1e-4)
    assert year.slowly((slow+month)[:, None])[year.inside, 0] == pytest.approx(slow[year.inside], abs=.02)


def test_a_mean_orbit_is_the_orbit_where_nothing_disturbs_it(year):
    node, shape, lean = np.array([1.8e7, 1.95e7]), np.array([.045, .06]), np.array([.2, -.35])
    q, v = ellipses(year, node, shape, lean, every=keeping.EVERY)
    size, toward, sideways, x, y, off = year.mean_orbits(GM, np.sign(lean), q, v)
    middle = slice(300, -300)
    assert size[middle] == pytest.approx(np.broadcast_to(node, size[middle].shape), rel=1e-12)
    assert toward[middle] == pytest.approx(np.broadcast_to(shape, toward[middle].shape), abs=1e-6)
    assert np.abs(sideways[middle]).max() < 1e-6
    assert x[middle] == pytest.approx(np.broadcast_to(np.sin(np.abs(lean)), x[middle].shape), abs=1e-6)
    assert np.abs(y[middle]).max() < 1e-6
    assert off[middle] == pytest.approx(np.broadcast_to(lean, off[middle].shape), abs=1e-6)


def test_a_field_gives_a_ring_back_where_it_is_watched(year):
    node, shape = np.repeat([1.8e7, 1.9e7], 3), np.repeat([.045, .06], 3)
    lean = np.repeat([.2, -.3], 3)
    course = Course(*ellipses(year, node, shape, lean))
    places = np.radians([0., 60., 90., 180., 250.])
    seen = Field(year, course, np.repeat([0, 1], 3), places)
    for ring, (p, e, tilt) in enumerate(((1.8e7, .045, .2), (1.9e7, .06, -.3))):
        # A direction in the star's plane stands this far round the leaning orbit from its highest point.
        round_it = np.arctan2(np.sin(places), np.cos(places)/math.cos(tilt)) % (2*np.pi)
        radius = p/(1-e*np.cos(round_it))
        assert np.abs(seen.radius[ring]-radius[:, None]).max() < 5.
        assert np.abs(seen.height[ring]-(radius*np.cos(round_it)*math.sin(tilt))[:, None]).max() < 5.


def test_two_tiles_tell_how_a_ring_swings(year):
    """A circle that widens and narrows by 57 km every week, with a pass of either tile every 1.35 days. Curves of the third
    order miss it by hundreds of metres."""
    radius = lambda t: 1.9e7*(1+.003*np.cos(2*np.pi/(7.4*DAY)*t))
    k = 2*np.arange((len(year.sky.times)-1)//2)
    t, star = year.sky.times[k], year.sky.star[k]
    angle = np.arctan2(star[:, 1], star[:, 0])[:, None]-np.pi*np.arange(2)-2*np.pi/(2.7*DAY)*t[:, None]
    q = radius(t)[:, None, None]*np.stack([np.cos(angle), np.sin(angle), 0*angle], 1)
    seen = Field(year, Course(q, q), np.zeros(2, int), np.radians([0., 90.]), flow=False)
    inside = (seen.days > 10) & (seen.days < 355)
    assert np.abs(seen.radius[0]-radius(seen.days*DAY))[:, inside].max() < 60.


def test_a_field_knows_how_a_ring_stretches(year):
    """On a circle whose tiles crowd together and draw apart as they go: the one launched at p stands at p+n t+s sin(p+w t),
    and next to it tiles keep 1+s cos(p+w t) of their even distance."""
    radius, n, w, s = 1.9e7, 2*np.pi/(2.6*DAY), 2*np.pi/(14.7*DAY), .02
    k = 2*np.arange((len(year.sky.times)-1)//2)
    t, star = year.sky.times[k], year.sky.star[k]
    launched = 2*np.pi*np.arange(3)/3+np.array([0., .01, -.02])           # and a little unevenly
    angle = np.arctan2(star[:, 1], star[:, 0])[:, None]-launched-n*t[:, None]-s*np.sin(launched+w*t[:, None])
    q = radius*np.stack([np.cos(angle), np.sin(angle), 0*angle], 1)
    v = np.gradient(q, year.sky.step, axis=0, edge_order=2)
    seen = Field(year, Course(q, v), np.zeros(3, int), np.radians([0., 100.]))
    inside = (seen.days > 10) & (seen.days < 355)
    for place, flow in zip(seen.places, seen.flow[0]):
        p = place-n*seen.days*DAY
        for _ in range(50):
            p = place-n*seen.days*DAY-s*np.sin(p+w*seen.days*DAY)
        there = np.linalg.norm(np.gradient(q, year.sky.step, axis=0), axis=1).mean()                # the mean speed
        assert flow[inside]/there == pytest.approx((1+s*np.cos(p+w*seen.days*DAY))[inside], abs=3e-3)


def test_a_place_off_a_path_comes_apart_into_radius_along_and_across(year):
    q, v = ellipses(year, np.array([1.9e7]), np.array([.05]), np.array([.2]), steps=200)
    out, along, across = keeping._axes(q, v)
    later = (q[2:]-q[:-2])/2                                               # a step further along the same path
    r, s, c = off_path(q[1:-1]+.01*later, q[1:-1], v[1:-1])
    assert np.abs(r).max() < 20. and np.abs(c).max() < 30. and s.min() > 1e4
    moved = q+300.*out-40.*across
    r, s, c = off_path(moved, q, v)
    assert r == pytest.approx(np.full(r.shape, 300.), abs=.01) and c == pytest.approx(np.full(c.shape, -40.), abs=.01)


def test_patches_are_set_so_that_light_does_what_is_wanted(year):
    rings = Rings(GM, BODY, PUSH, .05, [4., -15.], shingle_deg=1.2, steeper_deg=.5, night_deg=[0., 10.])
    node, shape = np.array([1.85e7, 1.9e7]), np.array([.045, .045])
    light = Light(year.sky, rings, node, shape, 6.)
    rng, marks = np.random.default_rng(4), 5
    height = rng.uniform(-6, 6, (marks, 2))
    rest = light_per_turn(year.sky, rings, node, shape)[0][:3]
    wanted = rest[:, None]*(1+rng.uniform(-.1, .1, (3, marks, 2)))
    levels = light.levels(wanted, height)
    assert levels.shape == (marks, 2, 4) and np.abs(levels).max() < 1.
    for m in range(marks):
        film, quarters = light_per_turn(year.sky, rings, node, shape, height[m])
        done = film[:3]+np.einsum('erq,rq->er', quarters[:3], levels[m])
        assert np.abs(done-wanted[:, m]).max() < .01*np.abs(rest).max()


def test_the_regulator_finds_the_best_that_there_is():
    """Against the whole flight solved at once: every trim of every piece as one unknown of a least-squares problem."""
    rng, pieces, n = np.random.default_rng(6), 7, 2
    turned = np.eye(6)+.2*rng.normal(size=(pieces, n, 6, 6))
    trimmed, heavier, missed = (rng.normal(size=(pieces, n, 6, *more)) for more in ((3,), (), ()))
    root = rng.normal(size=(pieces+1, n, 3, 6))
    weight, effort = np.swapaxes(root, -1, -2)@root, np.diag([.5, 1., 2.])
    gain, known = keeping._regulator(turned, trimmed, heavier, missed, weight, effort)
    first, more = rng.normal(size=(n, 6)), .3
    for tile in range(n):
        state, by_gain = first[tile], []
        for j in range(pieces):
            trims = -gain[j, tile]@state-known[j, tile]@np.array([more, 1.])
            by_gain.append(trims)
            state = turned[j, tile]@state+trimmed[j, tile]@trims+heavier[j, tile]*more+missed[j, tile]
        # State after each piece as a constant and what every trim adds.
        level, slope, rows, sides = first[tile], np.zeros((6, 3*pieces)), [], []
        for j in range(pieces):
            slope = turned[j, tile]@slope
            slope[:, 3*j:3*j+3] += trimmed[j, tile]
            level = turned[j, tile]@level+heavier[j, tile]*more+missed[j, tile]
            rows.append(root[j+1, tile]@slope)
            sides.append(-root[j+1, tile]@level)
        rows.append(np.kron(np.eye(pieces), np.sqrt(effort)))
        sides.append(np.zeros(3*pieces))
        best = np.linalg.lstsq(np.concatenate(rows), np.concatenate(sides), rcond=None)[0]
        assert np.concatenate(by_gain) == pytest.approx(best, abs=1e-8)


@pytest.fixture(scope='module')
def settled(year, by):
    """Rings of both sides, three of them in the shadow's way, on paths they keep through a year."""
    lean = np.array([3., 10., 18., -3., -10., -18.])
    rings = Rings(GM, BODY, PUSH, .055, lean, shingle_deg=1.2)
    rings.radius, node = keeping.NO_SHADOW, np.array([1.856e7, 1.87e7, 1.91e7]*2)
    rings.steeper = steadying(year.sky, rings, node, .045)
    told = []
    out = settle(year, rings, node, .045, ahead=np.arange(6.), by=by, tell=lambda turn, left, *a: told.append(left.max()))
    return out, told


def test_rings_settle_onto_one_slow_motion(year, by, settled):
    out, told = settled
    assert len(told) == 13 and told[-1] < 60. and told[-1] < .02*told[5]
    assert np.abs(out.rings.patches).max() < .6
    q, v, *_ = (by.carry if by else keeping.carry)(year.sky, out.rings, *out.state(year.sky), keep=keeping.EVERY)
    size, toward, _, x, y, _ = year.mean_orbits(GM, out.rings.side, q, v)
    assert size.mean(0) == pytest.approx(out.node_m, rel=1e-3) and toward.mean(0) == pytest.approx(out.shape, abs=2e-3)
    assert year.middle(x) == pytest.approx(np.sin(np.abs(out.rings.lean)), abs=1e-4)
    assert np.abs(year.middle(y)).max() < 1e-4 and np.abs(year.drift(size)).max() < 12.


def test_light_leaves_the_orbits_their_size_and_the_rest_is_shared(year, by):
    """A planet whose path is no circle widens and narrows all orbits, by less where they lean more. Rings leave that to it,
    and hold their patches for what light does amiss: here the shingle of one of them is too steep by night."""
    air, e, sizes, patches = year.sky, .055, [], []
    mean = 2*np.pi*air.times/PLANET['period_s']
    eccentric = mean
    for _ in range(20):
        eccentric = mean+e*np.sin(eccentric)
    path = PLANET['distance_m']*np.stack([np.cos(eccentric)-e, math.sqrt(1-e*e)*np.sin(eccentric), 0*mean], 1)
    year = Year(Sky(air.times, air.star, [(PLANET['gm'], path), air.bodies[1]], air.pole, *LIGHT.values()))
    lean, node = np.array([6., 12., 18., -6., -12., -18.]), np.array([1.86e7, 1.875e7, 1.91e7]*2)
    rings = Rings(GM, BODY, PUSH, .055, lean, shingle_deg=1.2)
    rings.radius, even = keeping.NO_SHADOW, steadying(year.sky, rings, node, .045)
    for more in (0., .3):
        rings.steeper = even+np.radians(more)*(np.arange(6) == 1)
        out = settle(year, rings, node, .045, by=by)
        q, v, *_ = (by.carry if by else keeping.carry)(year.sky, out.rings, *out.state(year.sky), keep=keeping.EVERY)
        sizes.append(year.slowly(year.mean_orbits(GM, out.rings.side, q, v)[0]))
        patches.append(out.rings.patches)
    for size in sizes:
        assert np.ptp(size, 0).min() > 1e4 and np.abs(size-node-(size-node).mean(1)[:, None])[year.inside].max() < 2500.
    moved = np.abs(patches[1]-patches[0]).max((0, 2))
    assert moved[1] > .1 and moved[[0, 2, 3, 4, 5]].max() < .1*moved[1]
    assert np.abs(patches[0][:, [1, 4]]).max() < .15                       # these weigh nearly what rests them at the shape


def test_a_change_of_the_shape_is_taken_back_with_what_becomes_of_it(year):
    """On a made-up answer to changes, which turns them round and swaps them for their mirror image twice a month."""
    t, tiles = year.days, 2
    turn, swap = .02*t[:, None]*np.array([1., 1.3]), .3*np.sin(.43*t[:, None]+np.array([0., 1.]))
    grown = np.stack([np.stack([np.cos(turn)+swap, swap-np.sin(turn)], -1),
                      np.stack([np.sin(turn)+swap, np.cos(turn)-swap], -1)], -2)
    off = np.stack([1e-4*np.sin(.05*t)[:, None]*np.ones(tiles), 2e-3*np.cos(.21*t)[:, None]*np.ones(tiles), 1e-3+0*turn])
    start = dict(scale=np.ones(2), toward=np.zeros(2), sideways=np.zeros(2), tilt=3.)
    more, launch = keeping._undone(year, off, grown, start)
    marks = year.marks
    put = np.stack([np.stack([np.interp(marks, t, grown[:, i, a, b]) for b in (0, 1)], -1) for i in (0, 1) for a in (0, 1)])
    for i in range(tiles):
        g = np.moveaxis(put.reshape(2, 2, len(marks), 2)[i], 0, 1)                        # (mark, part, part of the change)
        rate = np.linalg.solve(g, more[1:, :, i].T[..., None])[..., 0]*DAY             # what each day adds, as at the launch
        kept = np.array([launch['toward'][i], launch['sideways'][i]])+np.concatenate(
            [[[0., 0.]], np.cumsum((rate[1:]+rate[:-1])/2*np.diff(marks)[:, None], 0)])
        left = np.einsum('dab,db->da', g, kept)+np.stack([np.interp(marks, t, off[a, :, i]) for a in (1, 2)], -1)
        assert np.abs(left[5:-5]).max() < 6e-5                                            # of 2e-3
    assert launch['tilt'] == 3. and launch['scale'] == pytest.approx(1.)
    assert more[0].max() == pytest.approx(5e-6/DAY, rel=.01)


def test_rings_that_lie_together_are_made_to_swing_alike(year, by):
    # The planet's path tilts by half a degree against the plane that leans count from, which parts the two sides.
    air, tilt = year.sky, math.radians(.5)
    (gm, path), star = air.bodies
    x, y, _ = path.T
    path = np.stack([x, y*math.cos(tilt), y*math.sin(tilt)], 1)
    year = Year(Sky(air.times, air.star, [(gm, path), star], air.pole, *LIGHT.values()))
    lean, tiles = np.array([9., 9.05, 16., -9., -16.]), 3
    tile, node = np.repeat(np.arange(5), tiles), np.array([1.87e7, 1.8701e7, 1.905e7, 1.87e7, 1.905e7])
    rings = Rings(GM, BODY, PUSH, .055, lean[tile], shingle_deg=1.2)
    rings.radius = keeping.NO_SHADOW
    rings.steeper = steadying(year.sky, rings, node[tile], .045)
    apart = settle(year, rings, node[tile], .045, ahead=np.tile(2*np.pi*np.arange(tiles)/tiles, 5), by=by)
    near = np.array([9., 9., 16., 9., 16.])
    together, halfway = (keeping.gather(year, apart, tile, near[tile], share=share, by=by) for share in (1., .5))
    places, fly = 2*np.pi*np.arange(8)/8, by.carry if by else keeping.carry
    radius = []
    for x in (apart, together, halfway):
        q, v, *_ = fly(year.sky, x.rings, *x.state(year.sky), keep=1)
        seen = Field(year, Course(q, v), tile, places)
        radius.append(seen.radius[..., (seen.days > 10) & (seen.days < 355)])
    toward = lambda x: np.einsum('p,pt->t', np.cos(places)/4, x)          # what a far point toward the star does, and along
    along = lambda x: (x[2]-x[6])/2
    for a, b in ((0, 3), (2, 4)):                                         # a ring and its mirror ring
        before, after, half = ([np.abs(f(x[a]-x[b])).max() for f in (toward, along)] for x in radius)
        assert max(before) > 600. and max(after) < .12*max(before)
        assert max(half) == pytest.approx(.5*max(before), rel=.12)         # who gives up half of a swing keeps half of it
    close = [np.ptp(x[1]-x[0], axis=-1).max() for x in radius]            # neighbours of one side
    assert close[1] < .8*close[0]
    most = [np.abs(x.rings.patches).max() for x in (apart, halfway, together)]
    assert most[0] < most[1] < most[2] < .7


def test_rings_brought_together_keep_the_shapes_they_are_held_at(year, by):
    """Two rings of other shapes, which the swing that they are brought to leaves alone."""
    lean, shape, node = np.array([12., 18., -12., -18.]), np.array([.045, .052]*2), np.array([1.875e7, 1.91e7]*2)
    rings = Rings(GM, BODY, PUSH, .055, lean, shingle_deg=1.2)
    rings.radius = keeping.NO_SHADOW
    rings.steeper = steadying(year.sky, rings, node, shape)
    apart = settle(year, rings, node, shape, by=by)
    together = keeping.gather(year, apart, np.arange(4), np.full(4, 15.), by=by)
    q, v, *_ = (by.carry if by else keeping.carry)(year.sky, together.rings, *together.state(year.sky), keep=keeping.EVERY)
    assert year.middle(year.mean_orbits(GM, together.rings.side, q, v)[1]) == pytest.approx(shape, abs=2e-4)


def test_a_flawed_tile_keeps_to_its_path_by_steering(year, by, settled):
    out, _ = settled
    fly = by.carry if by else keeping.carry
    q, v, *_ = fly(year.sky, out.rings, *out.state(year.sky), steps=3000, keep=1)
    real = out.with_shadow(year, BODY)
    plan = steer(year, real, Course(q, v), keeping.LIGHT_HAND, by=by)
    assert plan.in_radius_m[[1, 2, 4, 5]].max() < 20. < plan.in_radius_m[[0, 3]].min()      # the shadow kicks the inner ones
    assert plan.in_radius_m.max() < 1500. and plan.patches.max() < .9
    assert plan.course.trims.shape == ((len(q)-1)//plan.course.piece, 6, 3)
    held = steer(year, real, plan.course, keeping.FIRM_HAND, by=by, heavier=.01, uneven=.003, seed=2)
    loose = steer(year, real, plan.course, Hand((1e9, 1e9, 1e9), (1e-9,)*3), by=by, heavier=.01, uneven=.003, seed=2)
    assert held.in_radius_m.max() < 50. and held.at_crossings_m.max() < 30. and held.across_m.max() < 20.
    assert loose.in_radius_m.min() > 10*held.in_radius_m.max() and loose.patches_added.max() < 1e-6
    assert held.patches.max() <= 1.+1e-9 and .02 < held.patches_added.max() < 1.
    short = steer(year, real, plan.course, keeping.FIRM_HAND, by=by, heavier=.01, uneven=.003, seed=2, most_patches=.3)
    assert short.patches.max() < max(.3, plan.patches.max())+1e-6 and short.in_radius_m.max() > held.in_radius_m.max()
    few = plan.course.take([1, 4])
    again = steer(year, real.take([1, 4]), few, keeping.FIRM_HAND, by=by)
    assert again.in_radius_m.max() < 1. and few.trims.shape[1] == 2
