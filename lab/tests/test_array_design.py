"""The check of a whole array. Rooms and frames are held against distances found point by point, the shade against rays
through a laid stack, and the judgement against swings that are made up to fail one line at a time."""
import copy
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from worldlab import array_design as design
from worldlab.array_dynamics import DAY
from worldlab.array_film import GRID
from worldlab.array_flights import CannotFly, Flights, Missing, library
from worldlab.array_rings import ring_heat
from worldlab.array_stack import ROLLS, Stack, charts

ROOT = Path(__file__).resolve().parents[2]
DESIGN = json.loads((ROOT/'lab/arrays/open_moon_design.json').read_text())
GM, BODY = 4902800118000., 1737400.
STAR = dict(gm=1.327e20, distance_m=1.496e11, period_s=365.25*DAY)
PLANET = dict(gm=3.986e14, distance_m=3.844e8, period_s=27.32*DAY, phase_deg=40.)
NONE = [(np.array([0.]), np.array([0.]))]*2


FILMS = dict(window=dict(titania_um=1, silica_um=10, coated=True), annulus=dict(titania_um=.1, silica_um=4, coated=True))
PATCHES = dict(window=dict(share=.25, gain=.4), annulus=dict(share=.5, gain=.35))
SHADES = dict(window=1737400., annulus=6949600.)


def tile(job, side, ballast_g_m2):
    """A tile with the film of one of the Open Moon's two jobs, its frame in proportion to its side."""
    support = dict(booms='carbon composite tube', cables='Kevlar 49', depth_m=.0184*side, bay_m=.0074*side,
                   chord_radius_m=3.6e-5*side, hub_m=.05*side, edge_retreat_m=.025*side, sag_m=.004*side, give_m=5e-4*side,
                   taper=.06)
    return dict(
        side_m=side, film=FILMS[job], carrier=dict(material='carrier film', kg_m2=.001), support=support,
        patches=dict(PATCHES[job], kg_m2=.002, switch_J_m2=5, switches_per_orbit=20),
        store=dict(rim='rim composite', radius_m=3.68e-3*side, rim_speed_m_s=1000, mount_share=.5, reserve=1.5),
        power=dict(housekeeping_W=1e4, round_trip=.8, cells_W_kg=200, converters_W_kg=2000, battery_J_kg=576000),
        avionics_kg=5000, growth=.2, ballast_kg=ballast_g_m2/1e3*.97*side**2)


def small(sizes=((14e3, None),)*2, **change):
    """A stack round a world with a star and a planet on circles: a window and an annulus of 14 km tiles. What each kind of
    tile states of its own is changed for all of them alike. `sizes` gives other tiles, half of them for either job, by
    their sides and the leans at which they hand over."""
    jobs, tiles, kinds = ['window']*(len(sizes)//2)+['annulus']*(len(sizes)//2), {}, []
    for job, (side, to_deg) in zip(jobs, sizes):
        name = job if len(sizes) == 2 else f'{job} {side/1e3:.0f}'
        tiles[name] = tile(job, side, dict(window=10., annulus=110.)[job])
        end = dict(shades_to_m=SHADES[job]) if to_deg is None else dict(to_deg=to_deg)
        kinds.append(dict(tile=name, **end, inmost_m=1.74e7, overlap_along_m=.04*side, overlap_across_m=.07*side,
                          steeper_deg=1.1*14e3/side))
    own = {k: change.pop(k) for k in design.KIND_NUMBERS if k in change}
    stack = dict(order='blocks', shape=.042, together=1, swing_deg=.5, joint_overlap_m=1200, keeping_error_m=40,
                 crossing_error_m=30, gate_m=150, service_deg=25, rolls=dict(slow=dict(night_deg=30), fast=dict(day_deg=35)),
                 steering_limit=.6, flaws=dict(heavier=.01, uneven=.003), heat_inward_share=.571,
                 flown_nodes_m=[1.7e7, 1.76e7, 1.82e7, 1.88e7, 1.94e7, 2e7, 2.06e7])
    stack.update(change, kinds=[{**{k: kinds[-1][k] for k in design.KIND_NUMBERS}, **row, **own}
                                for row in change.get('kinds', kinds)])
    sky = dict(starts=[0.], days=365., step_s=2700., circles=dict(star=STAR, bodies=[PLANET]))
    return dict(schema=design.SCHEMA, id='small', tiles=tiles, stack=stack, world=dict(
        gm_m3_s2=GM, radius_m=BODY, star=dict(flux_w_m2=1361, flux_at_m=149597870700, radius_m=695700000), sky=sky))


def mixed(**change):
    """Four kinds of tile of three sizes, the smallest near the middle and the largest at the edge. The shape grows toward
    the edge, where rings keep a part of their own swing."""
    return small([(12e3, 6.), (14e3, None), (14e3, 17.), (18e3, None)], **dict(
        dict(shape=[[0, .042], [14, .042], [26, .046]], together=[[0, 1], [12, 1], [24, .6]]), **change))


def made_up(case):
    """Charts as flights of the design's tiles might give them: for each kind the drift by radius, lean and roll, which is
    still at a radius that grows with the lean, and the weight that rests a ring."""
    node, lean = (x.ravel() for x in np.meshgrid(np.linspace(1.7e7, 2.06e7, 9), [2., 6., 10., 15., 20., 26.]))
    tilt, out = np.radians(lean), []
    for low, high in case.weights:
        still = .9856*((node/1.855e7)**1.5*np.cos(tilt)-1)*np.sin(tilt)
        drift = np.array([still+x*(.007 if x < 0 else .002)*np.cos(2.4*tilt) for x in ROLLS])
        weight = low+(high-low)*(.2+.6*lean/26)-.03*np.abs(ROLLS)[:, None]
        out.append([np.tile(node, (5, 1)), np.tile(lean, (5, 1)), drift/np.sin(tilt), weight])
    return charts([np.moveaxis(np.array(out), 0, 1)], [k['inmost_m'] for k in case.plan['kinds']], case.weights)


@pytest.fixture(scope='module', params=['one size', 'mixed'])
def laid(request):
    """The design with its rings in order, the star standing as far off its plane as the Moon's does: tiles of one size, and
    a mix of sizes."""
    case = design.read(small() if request.param == 'one size' else mixed())
    case.charts, case.missed, case.star_rise_deg = made_up(case), NONE*(len(case.tiles)//2), 5.
    stack = None
    for _ in range(2):
        stack = design.lay_out(case, design.BEYOND, design.guessed_swings(case), stack)
    return case, stack


def depth(tile, x):
    """How far a tile's hardware reaches from its sheet at x along it, from the hub to the corners."""
    return tile.half_depth_m+(tile.tip_half_depth_m-tile.half_depth_m)*np.abs(x)/(tile.spec['side_m']/2)


@pytest.mark.parametrize('spec', [small(), mixed()], ids=['one size', 'mixed'])
def test_a_rings_own_tiles_keep_the_gate_between_their_frames(spec):
    case = design.read(spec)
    need = case.plan['gate_m']+2*case.plan['keeping_error_m']
    for tile, angle, pitch in zip(case.tiles, case.shingle, case.pitch_m):
        side = tile.spec['side_m']
        x = np.linspace(pitch-side/2, side/2, 400)                          # on this tile, where the next one laps it
        room = pitch*math.sin(angle)-depth(tile, x)-depth(tile, x-pitch)
        assert room == pytest.approx(need, abs=1.)
        assert tile.tip_half_depth_m < tile.half_depth_m and .3 < math.degrees(angle) < 3.


@pytest.mark.parametrize('spec', [small(), mixed()], ids=['one size', 'mixed'])
def test_frames_of_two_rings_touch_no_sooner_than_their_parts_say(spec):
    case = design.read(spec)
    steeper = np.radians([.8, 1.1])
    for u in (0., np.pi/2, .8*np.pi, np.pi):
        for a, b in ((0, 0), (0, 1), (1, 1), (len(case.tiles)-1, 0)):
            reach = []
            for kind, extra in ((a, steeper[0]), (b, steeper[1])):
                x = np.linspace(-.5, .5, 401)*case.tiles[kind].spec['side_m']
                night = extra*math.cos(u)**2 if math.cos(u) < 0 else 0.
                rise = x*math.sin(case.shingle[kind]+night)
                reach.append(((rise+depth(case.tiles[kind], x)).max(), (rise-depth(case.tiles[kind], x)).min()))
            parts = [case.part_m(np.array([k]), u, np.array([s]))[0] for k, s in zip((a, b), steeper)]
            assert parts[0]+parts[1] == pytest.approx(reach[0][0]-reach[1][1], abs=1e-6)            # at the worst slip


def test_rolled_neighbours_come_as_near_as_points_on_their_sheets():
    """For two tiles of one size the least distance of either sheet from the plane of the other. Of two sizes, where the
    sheets lie over each other no nearer than the bound says, and as near where they are centred on each other."""
    case, sides = design.read(mixed()), design.read(mixed()).side_m
    normal = lambda f: np.array([math.cos(f), math.sin(f)])               # outward and away from the stack's middle
    slope = lambda f: np.array([-math.sin(f), math.cos(f)])
    for a, b in ((0, 0), (0, 3), (3, 0)):
        parts = case.part_m(a)+case.part_m(b)
        for radial, height, one, other in ((1200., 12000., .1, .1), (1500., 9000., .2, .05), (900., 3000., 0., .15),
                                           (1000., 0., 0., 0.), (1400., 0., .1, .02)):
            half, out = min(sides[a], sides[b])/2, np.array([radial, height])
            across = np.linspace(-half, half, 2001)[:, None]
            near = min(((out+across*slope(other))@normal(one)).min(), ((out-across*slope(one))@normal(other)).min())
            found = design.between(case, 0., radial, height, one, other, (a, b), (0., 0.))
            assert found == pytest.approx(near-parts, abs=1e-6)
            y = np.linspace(-sides[a]/2, sides[a]/2, 4001)                 # where a line across one sheet meets the other
            meets = (out@normal(one)+(y-out@slope(one))*math.sin(other-one)/math.cos(other-one)*-1.)
            place = np.array([radial, height])[:, None]
            there = (y*slope(one)[:, None]+meets*normal(one)[:, None]-place)
            on = np.abs(slope(other)@there) <= sides[b]/2
            if on.any():
                assert found <= np.abs(meets[on]).min()-parts+1e-6


def test_no_ray_slips_between_the_rows_as_the_star_climbs(laid):
    """Rays aimed between every two rows of a side and between the first rows of the two sides, and rays at random."""
    case, stack = laid
    rng, shape, shade = np.random.default_rng(2), case.shape(stack.lean_deg), case.plan['kinds'][-1]['shades_to_m']
    half, shingle = np.array([t.clear_m/2 for t in case.tiles])[stack.kind], case.shingle[stack.kind]
    apart = case.pitch_m[stack.kind]
    for tilt in np.radians([0., 5., -5.]):
        star, up = np.array([math.cos(tilt), 0., math.sin(tilt)]), np.array([-math.sin(tilt), 0., math.cos(tilt)])

        def rows_at(across):                                              # by side, the height and angle of every ring there
            out = []
            for s, side in enumerate((1, -1)):
                lean, node, e = side*np.radians(stack.lean_deg[s]), stack.node_m[s], shape[s]
                u = np.arcsin(-across[:, None]/(node/(1-e)))
                for _ in range(4):
                    u = np.arcsin(-across[:, None]*(1-e*np.cos(u))/node)
                out.append((node/(1-e*np.cos(u))*np.cos(u)*np.sin(lean-tilt), u, lean, node, e))
            return out

        across, height, k = [], [], np.arange(len(stack.kind)-1)
        k = np.concatenate([k, np.repeat(np.flatnonzero(np.diff(stack.kind)), 40)])             # and often where kinds meet
        for _ in range(3):
            x, part = rng.uniform(-shade, shade, len(k)), rng.random(len(k))                    # anywhere between two rows
            for seen, *_ in rows_at(x):
                across.append(x), height.append(seen[np.arange(len(k)), k]*part+seen[np.arange(len(k)), k+1]*(1-part))
        x = rng.uniform(-shade, shade, 200)
        first = [seen[:, 0] for seen, *_ in rows_at(x)]
        size, turn = shade*np.sqrt(rng.random(2000)), rng.uniform(0, 2*np.pi, 2000)
        across = np.concatenate([*across, x, size*np.cos(turn)])
        height = np.concatenate([*height, sum(first)/2, size*np.sin(turn)])
        inside = np.hypot(across, height) < shade
        across, height = across[inside], height[inside]
        ray, hit = across[:, None]*np.array([0., 1., 0.])+height[:, None]*up, np.zeros(len(across), bool)
        for seen, u, lean, node, shapes in rows_at(across):
            which, ring = np.nonzero(np.abs(seen-height[:, None]) < 1.2*half)
            at, phase, e = u[which, ring], rng.random(len(node))[ring], shapes[ring]
            for step in (-1, 0, 1):                       # tiles follow each other at equal times, a pitch apart at u = 0
                slip = (phase+step-.5)*apart[ring]*np.sqrt(1-2*e*np.cos(at)+e*e)/(1-e)
                x = at+slip*(1-e*np.cos(at))/node[ring]
                c, sn = np.cos(x)[:, None], np.sin(x)[:, None]
                top = np.stack([np.cos(lean[ring]), 0*x, np.sin(lean[ring])], 1)
                out, along = top*c+np.array([0., -1., 0.])*sn, np.array([0., -1., 0.])*c-top*sn
                q, v = (node[ring]/(1-e*np.cos(x)))[:, None]*out, along*(1-e*np.cos(x))[:, None]-e[:, None]*sn*out
                motion, pole = v/np.linalg.norm(v, axis=1)[:, None], np.cross(q, v)
                pole = pole/np.linalg.norm(pole, axis=1)[:, None]
                lifted = np.cross(motion, pole)
                cs, si = np.cos(shingle[ring])[:, None], np.sin(shingle[ring])[:, None]
                normal, length = si*motion+cs*lifted, cs*motion-si*lifted
                miss = ray[which]+(np.sum((q-ray[which])*normal, 1)/(normal@star))[:, None]*star-q
                on = (np.abs(np.sum(miss*length, 1)) < half[ring]) & (np.abs(np.sum(miss*pole, 1)) < half[ring])
                hit[which[on]] = True
        assert hit.all(), f'{(~hit).sum()} of {len(hit)} rays pass with the star at {math.degrees(tilt):.0f} degrees'


def test_each_kind_reaches_the_edge_of_its_own_shade(laid):
    case, stack = laid
    kind, sunward = stack.kind, case.sunward_m(stack)
    assert (np.diff(kind) >= 0).all() and set(kind) == set(range(len(case.tiles)))
    window = max(k for k, name in enumerate(case.names) if name.startswith('window'))
    last, own = int(np.flatnonzero(kind == window)[-1]), case.row_m[kind]
    assert case.guards == [window, len(case.tiles)-1] and design.last_rings(case, stack) == [last, len(kind)-1]
    for lean, radius in zip(stack.lean_deg, sunward):
        seen = np.radians(lean-case.tilt_deg)
        edge = radius*np.sin(seen)+own/2*np.cos(seen)
        moon = BODY+radius*(695.7e6-BODY)/149597870700
        assert edge[last] >= moon[last] and edge[last-5] < moon[last-5] and 10 < lean[last] < 12.5
        shade = 6949600+radius*(695.7e6-6949600)/149597870700             # and the rows that the flights saw fall back
        assert .4 < (edge[-1]-shade[-1]-design.guessed_swings(case)['short_m'][1])/own[-1] < 6
    for k, row in enumerate(case.plan['kinds']):                          # a kind that hands over does so at its lean
        if 'to_deg' in row:
            joint = stack.lean_deg.mean(0)[np.flatnonzero(kind == k)[-1]]
            assert joint == pytest.approx(row['to_deg'], abs=.4) and case.shade_m(2e7, k) == case.shade_m(2e7, k+1)


def test_a_laid_stack_gives_every_ring_the_room_it_needs(laid):
    case, stack = laid
    swings = design.guessed_swings(case)
    needs = design.room(case, stack.lean_deg.mean(0), stack.kind, swings, stack)
    all_of_it = design.room(case, stack.lean_deg.mean(0), stack.kind, dict(swings, sway=1.), stack)
    assert needs.swing == pytest.approx(swings['sway']*all_of_it.swing) and (np.diff(all_of_it.swing) > 0).all()
    side, ring = stack.order.T
    step, same = np.diff(stack.node_m[side, ring]), side[1:] == side[:-1]
    e, u, kind = case.shape(stack.lean_deg), design.PLACES, stack.kind
    # Neighbours of one side, with the closing that was guessed for them and the errors of both, every pair of them.
    nights, mean = design.nights(case, stack), stack.lean_deg.mean(0)
    for m in np.flatnonzero(same):
        s, a, b = side[m], ring[m], ring[m+1]
        own, joint = swings['kind'] == kind[a], kind[a] != kind[b]
        closing = swings['joints'][kind[a]] if joint else [
            np.interp(mean[a], swings['lean_deg'][own], x) for x in swings['closing_m'][own].T]
        steeper, free = nights[s], case.free(stack.share[s, [a, b]], u)
        inner, outer = (stack.node_m[s, x]/(1-e[s, x]*np.cos(u)) for x in (a, b))
        radial = outer-inner-closing
        height = case.row_m[kind[[a, b]]].mean()*(1-e[s, b])/(1-e[s, b]*np.cos(u))*np.abs(np.cos(u))
        near = design.between(case, u, radial, height, *free, (stack.kind[a], stack.kind[b]), (steeper[a], steeper[b]))
        assert (near-case.clear_m()).min() > -10., (s, a)                  # half of what every step has to spare
    change = np.flatnonzero(~same)
    one, other = ring[change], ring[change+1]
    across = needs.across[one]+needs.across[other]+np.abs(needs.swing[one]-needs.swing[other])
    assert (step[change] >= across-15.).all() and stack.changes == len(change) > 20
    assert np.abs(stack.share).max() <= stack.steering_share+.01


def test_every_step_that_differs_flies_and_all_of_them_where_asked(laid):
    _, stack = laid
    (s, k), (t, m) = stack.order[:-1].T, stack.order[1:].T
    runs = {tuple(x) for x in np.argwhere(design.passed(stack) > 0).tolist()}
    for one_in in (design.PLAIN, 1):
        parts = design.dealt(stack, one_in)
        steps = np.sort(np.concatenate([steps for steps, _ in parts]))
        assert len(set(steps)) == len(steps) and len(parts) == design.PARTS
        assert {(x, y) for _, rows in parts for x, y in rows.tolist()} == runs
        left = np.setdiff1d(np.arange(len(s)), steps)                      # these lead on within one side, kind and roll
        assert (s[left] == t[left]).all() and (stack.kind[k[left]] == stack.kind[m[left]]).all()
        assert (stack.share[s[left], k[left]]*stack.share[t[left], m[left]] >= 0).all()
        for part, _ in parts:                                              # each flight spreads over the whole stack
            assert len(part) < 1.2*len(steps)/design.PARTS+design.BLOCK and np.diff(np.searchsorted(steps, part)).max() < 20
        # What is left out lies between ones that fly, with nothing but plain steps from the one to the other.
        flies = np.isin(np.arange(len(s)), steps)
        for step in left:
            before, after = step-np.argmax(flies[step::-1]), step+np.argmax(flies[step:])
            assert design.plain(stack)[before:after+1].all() and 1 < after-before <= one_in
    assert len(left) == 0 and len(steps) == len(stack.order)-1


def test_a_kept_order_gives_each_step_and_row_what_its_own_rings_ask(laid):
    case, stack = laid
    n, order = len(stack.kind), stack.order
    side, ring = order.T
    swings = dict(design.guessed_swings(case), rows=np.zeros((2, n-1)), steps=np.full((2*n-1, len(design.PLACES)), 100.))
    same = side[1:] == side[:-1]
    tight, wide = (int(np.flatnonzero(same & (ring[:-1] > n//2))[i]) for i in (0, 40))
    swings['steps'][~same] = 4000.
    swings['steps'][wide, 5] = 900.
    swings['rows'][0, n//2] = 700.
    again = design.lay_out(case, design.BEYOND, swings, stack, keep=True)
    assert (again.order == order).all()
    step = np.diff(again.node_m[side, ring])
    assert step[wide]-step[tight] == pytest.approx(800., abs=130.)         # what it closes more, and where on the orbit
    needs = design.room(case, again.lean_deg.mean(0), again.kind, swings, again)
    assert (step-needs.steps).min() > -5. and needs.steps[~same].min() > 4000.
    sunward, tipped = case.sunward_m(again)[0], np.radians(again.lean_deg[0])
    opened = [case.opened_as_laid(sunward[[k, k+1]], tipped[[k, k+1]], case.row_m[again.kind[[k, k+1]]])
              for k in (n//2-3, n//2)]
    assert opened == pytest.approx([0., -700.], abs=15.)


def test_the_sample_takes_rings_that_follow_each_other(laid):
    case, stack = laid
    along, across, over = design.sampled(stack)
    order = [tuple(x) for x in stack.order]
    for s, a, b in along:
        assert b == a+1 and order.index((s, b)) == order.index((s, a))+1
    for s, a, t, b in across:
        assert s != t and order.index((t, b)) == order.index((s, a))+1
    runs = design.passed(stack)
    for s, a, b in over:
        assert b == a+1 and order.index((s, b))-order.index((s, a))-1 == runs[s, a] > 0
    assert len(over) == 6 and runs.max() in [runs[s, a] for s, a, _ in over]
    kinds, last = {(stack.kind[a], stack.kind[b]) for _, a, b in along}, stack.kind[-1]
    assert kinds == {(k, k) for k in range(last+1)} | {(k, k+1) for k in range(last)}
    assert {s for s, _, _ in along} == {0, 1} and len(across) == 12
    lean = stack.lean_deg[tuple(np.array([p[:2] for p in along]).T)]
    assert lean.min() < .5 and lean.max() > stack.lean_deg.max()-1. and len(along) >= 11
    beside = design.company(stack)
    away = beside-stack.lean_deg
    assert np.abs(away).max() < 4. and np.abs(away.mean()) < .02
    assert beside.min() >= 0 and beside.max() <= stack.lean_deg.max()
    side, ring = stack.order.T                                             # rings next to each other keep the same company
    assert np.abs(np.diff(beside[side, ring])).max() < .1


def test_sides_that_take_turns_are_sampled_too(laid):
    case, stack = laid
    n = len(stack.kind)
    turns = copy.copy(stack)
    turns.order = np.stack([np.tile([0, 1], n), np.repeat(np.arange(n), 2)], 1)
    along, across, over = design.sampled(turns)
    assert len(along) >= 11 and len(across) == 12 and all(b == a+1 for _, a, b in along+over)
    assert (design.passed(turns) == 1).all()


def test_turning_a_tile_takes_the_share_of_its_patches_that_the_sizing_found():
    case = design.read(small())
    limit = case.plan['steering_limit']
    for k, tile in enumerate(case.tiles):
        still, slow, fast = case.turned([k]*3, [0., -limit, limit])
        assert max(slow, fast) == pytest.approx(max(tile.effort['trim_share'], tile.effort['pitch_share']), rel=.02)
        assert tile.effort['pitch_share'] <= still <= max(slow, fast)


def test_a_kept_order_is_only_spaced_anew(laid):
    case, stack = laid
    swings = design.guessed_swings(case)
    again = design.lay_out(case, design.BEYOND, dict(swings, closing_m=.8*swings['closing_m']), stack, keep=True)
    assert (again.order == stack.order).all() and np.abs(again.lean_deg-stack.lean_deg).max() < .05
    assert again.steering_share < stack.steering_share


def test_margins_move_every_swing_to_the_careful_side(laid):
    case, stack = laid
    n, places = len(stack.kind), len(design.PLACES)
    assert design.wider(np.array([100., -100.])) == pytest.approx([120., -80.])
    every = dict(closing_m=np.full((2*n-1, places), 200.), swings_m=np.full((2, n-1), 300.), seam=(200., 400.))
    change, apart = np.diff(stack.order[:, 0]) != 0, np.abs(np.diff(stack.lean_deg[tuple(stack.order.T)]))
    (one, still, *_), other = np.flatnonzero(~change), np.flatnonzero(change & (apart < .1))[0]
    jump = np.flatnonzero(change & (apart > .5))[0]
    every['closing_m'][still] = -50.
    run, laps = np.argwhere(design.passed(stack) > 0)[0], case.of_kind('overlap_across_m')
    every['swings_m'][tuple(run)] = 2000.
    out = design.asked(case, stack, every, 10., {})
    assert out['steps'][one] == pytest.approx(260.+design.STEERED_M)
    assert out['steps'][still] == pytest.approx(-20.+design.STEERED_M)
    assert out['steps'][other] == pytest.approx(260.+design.STEERED_M)
    assert out['steps'][jump] == pytest.approx(340.+design.STEERED_M)      # which differs more from year to year
    assert out['rows'][tuple(run)] == pytest.approx(1.6*2000+20+20-laps[stack.kind[run[1]:run[1]+2]].mean())
    assert out['seam_m'] == 0. and np.count_nonzero(out['rows']) == 1      # the others stay within their overlap
    every['closing_m'][one] = 100.
    more = design.asked(case, stack, every, 10., out)                      # a second flight takes no room back
    assert (more['steps'][one] == out['steps'][one]).all() and (more['rows'] == out['rows']).all()


@pytest.mark.parametrize('laid', ['mixed'], indirect=True)
def test_the_wide_flights_show_what_the_sample_shows(laid, by, monkeypatch):
    """The same few pairs clear of the shadow, two tiles a ring on the paths that are planned, and three tiles that steer."""
    case, stack = copy.copy(laid[0]), laid[1]
    case.world = dict(case.world, sky=dict(case.world['sky'], days=365.))
    side, lean = stack.order[:, 0], stack.lean_deg[tuple(stack.order.T)]
    same = side[1:] == side[:-1]
    steps = np.array([int(np.flatnonzero(kind & (lean[:-1] > low))[0]) for low in (13., 19.) for kind in (same, ~same)])
    rows = np.array([row for row in np.argwhere(design.passed(stack) > 0) if stack.lean_deg[tuple(row)] > 14.][:1])
    stretch = max(design.stretches(stack), key=len)
    steps = np.union1d(steps, stretch[[2, 8]])
    monkeypatch.setattr(design, 'dealt', lambda s, one_in: [(steps, rows)])
    every = design.flown_widely(case, stack, by, map)
    pairs = [m for m in steps if lean[m] > 13. and same[m]]
    crossings = [m for m in steps if lean[m] > 13. and not same[m]]
    pair = lambda m: (*map(int, stack.order[m]), *map(int, stack.order[m+1]))
    monkeypatch.setattr(design, 'sampled', lambda s: ([(pair(m)[0], pair(m)[1], pair(m)[3]) for m in pairs], [
        pair(m) for m in crossings], [(int(s), int(k), int(k)+1) for s, k in rows]))
    seen = design.flown_as_steered((case, 0., stack, by))
    for m, closing, row in zip(pairs, seen['closing_m'], seen['along']):
        assert every['closing_m'][m] == pytest.approx(closing, abs=30.)
        assert every['left_m'][m] == pytest.approx(row[3], abs=30.)
        assert every['opens_m'][row[0], row[1]] == pytest.approx(row[4], abs=30.)
    # Each flight leads its rings to the slow motion and the swing that they share. The few that fly here share them loosely,
    # and what the two sides part by moves with that. Whole stacks agree within some 20 m where gaps are tight.
    within = lambda swing: dict(abs=60.+.2*swing)
    for m, row in zip(crossings, seen['across']):
        assert every['left_m'][m] == pytest.approx(row[4], **within(row[5]))
        assert every['closing_m'][m][design.NODES].max() == pytest.approx(row[5], **within(row[5]))
    (s, k, _, _, opens, swings), = seen['over']
    assert [every[name][s, k] for name in ('opens_m', 'swings_m')] == pytest.approx([opens, swings], **within(swings))
    # What did not fly is left out, and plain steps get their swings from those that flew in the same stretch.
    assert np.isnan(every['left_m']).sum() == len(every['left_m'])-len(steps)
    assert every['closing_m'][stretch[5]] == pytest.approx(every['closing_m'][stretch[[2, 8]]].mean(0))
    swings = every['swings_m'][tuple(stack.order[stretch].T)]
    assert (swings[3:8] == swings[[2, 8]].max()).all() and swings[2] != swings[8]                  # the careful side
    for others in design.stretches(stack):
        assert np.isnan(every['closing_m'][others]).any() != np.isin(others, steps).any()
    planned = np.array([every['patches'][x, y] for x, y in zip(seen['side'], seen['ring'])])
    assert np.nanmax(np.abs(planned-seen['planned_patches'])[seen['ring_lean_deg'] > 12.]) < .1
    assert np.abs(np.nanmean(every['widens_m'])) < 25.


def test_the_last_flight_takes_the_pairs_with_the_least_room(laid):
    case, stack = laid
    every, side = flight_of_all(case, stack), stack.order[:, 0]
    same, runs = side[1:] == side[:-1], np.argwhere(design.passed(stack) > 0)
    one, other = np.flatnonzero(same)[100], np.flatnonzero(~same)[9]
    every['left_m'][[one, other]], every['left_m'][np.flatnonzero(same)[0]] = 3., np.nan
    every['opens_m'][tuple(runs[5])] = 700.
    along, across, over = design.tight(case, stack, every)
    pair = lambda m: (*map(int, stack.order[m]), *map(int, stack.order[m+1]))
    assert (pair(one)[0], pair(one)[1], pair(one)[3]) in along and pair(other) in across
    assert (*map(int, runs[5]), int(runs[5][1])+1) in over and len(along) == len(across) == len(over) == 8
    # Each comes from its own part of the stack.
    place = {tuple(x): i for i, x in enumerate(stack.order.tolist())}
    assert all(place[s, a] in part for (s, a, _), part in zip(along, np.array_split(np.flatnonzero(same), 8)))


def looks(stack, years=2, closing=100., parting=3000., drift=0.):
    """What `years` of flights of the sample might show, each pair and place with a closing of its own."""
    along, across, over = design.sampled(stack)
    n, ring = len(along), np.array(sorted({k for _, a, b in along for k in (a, b)}))
    crossed = lambda s, k, t, m: parting+.25*closing*abs(k-m)              # a quarter of all the closing between their leans
    lean = stack.lean_deg[tuple(np.array([p[:2] for p in along]).T)]
    one = lambda y: dict(
        along=[(s, a, b, 5.+y, 300.) for s, a, b in along], across=[(*x, 40., crossed(*x)) for x in across], lean_deg=lean,
        over=[(s, a, b, int(design.passed(stack)[s, a]), 350., 400.+100*y) for s, a, b in over],
        closing_m=closing+10*y+np.arange(n)[:, None]+.1*np.arange(len(design.PLACES)), parting_m=np.full(n, parting-100*y),
        seam=(300., 400.+50*y), beyond_m=np.array([[9e3, 8e3], [7e3, 6e3]]), stretch_m=np.full(len(ring), 300.),
        short_m=np.array([[-2e4, -1e4], [3e4, 2e4+2e4*y]]),
        drift_deg_per_day=np.full(n, drift)*(1+y),
        side=np.zeros(len(ring), int), ring=ring, kind=stack.kind[ring], ring_lean_deg=stack.lean_deg[0, ring],
        turned=np.full(len(ring), .2), patches=np.full(len(ring), .5+.1*y), planned_patches=np.full(len(ring), .4),
        at_crossings_m=np.full(len(ring), 15.), off_path_m=np.full(len(ring), 28.), across_m=np.full(len(ring), 10.),
        along_m=np.full(len(ring), 90.))
    return [one(y) for y in range(years)]


def test_what_the_years_show_goes_into_the_next_layout(laid):
    case, stack = laid
    seen = looks(stack, drift=1e-4)
    kinds = [(stack.kind[a], stack.kind[b]) for _, a, b in design.sampled(stack)[0]]
    joints = [i for i, (a, b) in enumerate(kinds) if a != b]
    seen[0]['closing_m'][joints[0]] += 200.                                # on one side more than on the other
    swings = design.seen_swings(case, stack, seen)
    lean, closing = seen[0]['lean_deg'], design.MARGIN*(110+np.arange(len(seen[0]['along']))[:, None]
                                                        + .1*np.arange(len(design.PLACES)))+design.SPARE_M
    closing[joints[0]] += design.MARGIN*190.
    assert set(swings['joints']) == {kinds[i][0] for i in joints} == set(range(len(case.tiles)-1))
    for k, found in swings['joints'].items():
        assert found == pytest.approx(np.max([closing[i] for i in joints if kinds[i][0] == k], 0))
    assert swings['lean_deg'] == pytest.approx(np.delete(lean, joints))
    assert swings['closing_m'] == pytest.approx(np.delete(closing, joints, 0))
    assert (swings['kind'] == np.delete([a for a, _ in kinds], joints)).all()
    assert swings['seam_m'] == pytest.approx(design.MARGIN*450+design.SPARE_M)
    assert .1+design.WIDE_MARGIN*.15 < swings['sway'] < .1+design.WIDE_MARGIN*.26              # of sums with every margin
    # Rows that reached further than laid are trusted for less of that, and rows that fell short are given more.
    assert swings['short_m'] == pytest.approx([-(2-design.MARGIN)*1e4, design.MARGIN*4e4])
    assert swings['parting_m'] == pytest.approx(design.MARGIN*3000+design.SPARE_M)
    assert (np.diff(swings['parted_deg']) >= 0).all()
    assert swings['opening'][1] == pytest.approx(design.WIDE_MARGIN*500+design.SPARE_M)
    assert (np.diff(swings['opening'][0]) >= 0).all() and swings['opening'][0, -1] == design.passed(stack).max()
    case = copy.copy(case)
    case.missed = design.seen_drift(case, stack, seen)
    once = design.drift(case, stack.lean_deg, stack.kind)
    assert once[stack.lean_deg > 3.] == pytest.approx(1.5e-4, rel=.02)
    case.missed = design.seen_drift(case, stack, seen)                     # a second look adds to what the first one found
    assert design.drift(case, stack.lean_deg, stack.kind)[1, -1] == pytest.approx(3e-4)
    moved = design.lay_out(case, design.BEYOND, swings, stack)
    assert moved.steering_share != pytest.approx(stack.steering_share, abs=.005)


def flight_of_all(case, stack):
    """What the wide flights might show where every ring flies and nothing falls short."""
    n = len(stack.kind)
    return dict(left_m=np.full(2*n-1, 32.), closing_m=np.full((2*n-1, len(design.PLACES)), 80.), seam=(200., 400.),
                opens_m=np.full((2, n-1), 310.), swings_m=np.full((2, n-1), 300.), patches=np.full((2, n), .42),
                widens_m=np.full((2, n), -3.), beyond_m=np.array([[9e3, 8e3], [7e3, 6e3]]))


def judged(monkeypatch, spec, laid, change=lambda f: None, lay=False, every=lambda x: None, **told):
    """The report on a design whose flights are made up. It is laid anew where `lay` says so. `change` acts on every year of
    the sample, and `every` on the wide flights."""
    case, stack = laid
    with monkeypatch.context() as patch:
        if not lay:
            patch.setattr(design, 'lay_out', lambda *a: stack)

        def all_of_them(case, stack, by, in_parts, one_in):
            out = flight_of_all(case, stack)
            every(out)
            return out

        patch.setattr(design, 'flown_widely', all_of_them)
        return _judged(patch, spec, case, change, told)


def _judged(monkeypatch, spec, case, change, told):
    monkeypatch.setattr(design, '_fly', lambda job: (None, 5.))
    monkeypatch.setattr(design, 'charts', lambda flights, inmost, weights: case.charts)

    def flown(job):
        year = looks(job[2], **told)[int(job[1])]
        change(year)
        return year

    monkeypatch.setattr(design, 'flown_as_steered', flown)
    spec['world']['sky']['starts'] = [0., 1.]
    return design.evaluate(spec, workers=1, looks=2)


@pytest.mark.parametrize('laid', ['mixed'], indirect=True)
def test_a_design_is_judged_line_by_line(monkeypatch, laid):
    report = judged(monkeypatch, mixed(steering_limit=.8), laid, lay=True)
    lines = {c['what']: c for c in report['checks']}
    assert report['closes'] and report['flown_by'] == 'numpy' and len(lines) == 20, design.table(report)
    assert lines['gap between neighbours of one side']['has'] == pytest.approx(155.)
    turned = laid[0].tiles[0].effort['pitch_share']                        # .42 as planned, .18 for flaws and the shadow
    assert lines['window 12: patches turn it and keep its path']['needs'] == pytest.approx(turned+.6, abs=.03)
    assert len(report['flown_widely']['least_gap_over_the_errors_m']) == report['stack']['rings']-1
    assert any('tubes with walls of 1/' in x for x in report['open'])       # thinner than the tests behind the rule
    assert abs(report['stack']['rings']-2*len(laid[1].kind)) < 20 and len(report['flown']) == 2 and report['looks'] == 2
    assert lines["how far a ring's own tiles part along it"]['needs'] == pytest.approx(300.+180.)
    json.dumps(report)
    kinds, stack = report['stack']['kinds'], report['stack']
    assert [k['tile'] for k in kinds] == ['window 12', 'window 14', 'annulus 14', 'annulus 18']
    for name in ('rings', 'tiles_million', 'mass_Gt'):
        assert sum(k[name] for k in kinds) == pytest.approx(stack[name]) and min(k[name] for k in kinds) > 0
    assert all(0 < k['ballast_Gt'] < k['mass_Gt'] for k in kinds) and all(name in design.table(report) for name in (
        'annulus 18: leans of', 'Gt, of it ballast'))
    share = lines['steering that holds every ring']['needs']
    assert 0 < share <= .8 and lines['the same by the drift that was flown']['needs'] == pytest.approx(share, abs=.03)

    def fails(name, spec=None, **told):                                    # a stack that is laid needs no more than it has
        checks = judged(monkeypatch, spec or mixed(steering_limit=.8), laid, **told)['checks']
        found = {c['what'] for c in checks if not c['holds']}
        assert name in found, found

    set_to = lambda **x: lambda f: f.update(x)
    fails('gap between neighbours of one side', change=lambda f: f['along'].__setitem__(3, (*f['along'][3][:3], -1., 300.)))
    fails('gap between the two sides', change=lambda f: f['across'].__setitem__(0, (*f['across'][0][:4], -3., 0.)))
    fails('how far the rows open', change=set_to(across_m=np.array([500.])))
    # Rows of small tiles overlap by less than those of large ones, so they fail first.
    side, ring = next((s, k) for s, k, *_ in looks(laid[1])[0]['over'] if laid[1].kind[k] == 0)
    fails('how far the rows open', change=lambda f: f['over'].__setitem__(0, (side, ring, ring+1, 2, 830., 830.)))
    fails('how far the rows open', change=set_to(seam=(830., 400.)))
    fails('edge of the shade that the rows reach', change=set_to(beyond_m=np.array([[9e3, 8e3], [-100., 6e3]])))
    fails("how far a ring's own tiles part along it", change=set_to(along_m=np.array([400.])))
    fails("how far a ring's own tiles part along it", change=set_to(stretch_m=np.array([500.])))
    fails('how far a flawed tile strays', change=set_to(off_path_m=np.array([41.])))
    fails('the same where rings cross', change=set_to(at_crossings_m=np.array([31.])))
    fails('annulus 18: patches turn it and keep its path', change=lambda f: f.update(patches=f['patches']+.35))
    # One ring of them all is enough, wherever it lies.
    side = laid[1].order[:, 0]
    same, other = (int(np.flatnonzero(kind)[37]) for kind in (side[1:] == side[:-1], side[1:] != side[:-1]))
    one = lambda name, at, value: lambda f: f[name].__setitem__(at, value)
    fails('gap between neighbours of one side', every=one('left_m', same, -1.))
    fails('gap between the two sides', every=one('left_m', other, -1.))
    fails('how far the rows open', every=one('opens_m', (1, 60), 830.))
    fails('how far the rows open', every=lambda f: f.update(seam=(830., 400.)))
    fails('edge of the shade that the rows reach', every=one('beyond_m', (1, 0), -50.))
    fails('window 14: patches turn it and keep its path', every=one('patches', (1, int(np.sum(laid[1].kind == 0))+9), .7))
    fails('how fast an orbit widens or shrinks', every=one('widens_m', (1, 60), -14.))
    fails('the same by the drift that was flown', drift=3e-3)
    fails('how much steeper the shingle gets by night', mixed(steering_limit=.8, steeper_deg=.01))
    fails('steering that holds every ring', mixed(steering_limit=.02))
    none = judged(monkeypatch, mixed(steering_limit=.8, gate_m=9000.), laid, lay=True)
    assert not none['closes'] and none['checks'][-1]['note'] == 'no order of the rings fits' and 'stack' not in none


@pytest.mark.parametrize('laid', ['one size'], indirect=True)
def test_one_kind_of_tile_and_sides_that_take_turns_are_judged_too(monkeypatch, laid):
    case, _ = laid
    spec = small(steering_limit=1., steeper_deg=2., order='alternate', kinds=[dict(tile='annulus', shades_to_m=1.9e6)])
    spec['world']['sky']['starts'] = [0., 1.]
    monkeypatch.setattr(design, '_fly', lambda job: (None, 1.))
    monkeypatch.setattr(design, 'charts', lambda *a: case.charts[1:])

    def flown(job):
        year = looks(job[2])[0]
        return dict(year, beyond_m=year['beyond_m'][1:], short_m=year['short_m'][1:])

    def all_of_them(case, stack, by, in_parts, one_in):
        out = flight_of_all(case, stack)
        return dict(out, beyond_m=out['beyond_m'][1:])

    monkeypatch.setattr(design, 'flown_as_steered', flown)
    monkeypatch.setattr(design, 'flown_widely', all_of_them)
    report = design.evaluate(spec, workers=1, looks=3)
    stack = report['stack']
    assert stack['order'] == 'alternate' and stack['longest_run'] == 1 and stack['changes_of_side'] == stack['rings']-1
    assert report['closes'], design.table(report)


@pytest.fixture(scope='module')
def by():
    try:
        library('cpu', 8)
    except Missing:
        pytest.skip('a steered year takes compiled flights')
    return Flights('cpu', threads=4)


def test_rings_give_up_the_share_of_their_swing_that_the_stack_states(laid, monkeypatch):
    case, stack = laid
    asked, still = {}, np.ones((2, 3, 1))
    settled = SimpleNamespace(rings=None, state=lambda air: ())
    monkeypatch.setattr(design, 'steadying', lambda *a: 0.)
    monkeypatch.setattr(design.keeping, 'settle', lambda *a, **k: settled)
    monkeypatch.setattr(design.keeping, 'gather', lambda year, s, tile, near, share, by: (
        asked.update(near=near, share=share) or s))
    n = len(stack.kind)
    names = [(0, k, 0) for k in (3, n//2, n-1)]
    design._planned(case, 0., stack, SimpleNamespace(carry=lambda *a, keep: (still, still)), names, 2)
    lean = np.repeat(stack.lean_deg[0, [3, n//2, n-1]], 2)
    assert asked['share'] == pytest.approx(design.by_lean(case.plan['together'], lean))
    assert np.abs(asked['near']-lean).max() <= design.COMPANY_DEG


def test_a_steered_year_is_read_by_kind_and_by_ring(laid, monkeypatch):
    """Tiles draw apart by the pitch of their own kind, and an edge rises with the roll that the same ring's tile adds."""
    case, stack = laid

    def steered(case, start, stack, by, names):
        (side, ring, _), n, days = np.array(names).T, len(names), np.arange(0., 365., 5.)
        node, lean = stack.node_m[side, ring], stack.lean_deg[side, ring]
        shape, flat = case.shape(lean), np.ones(len(days))
        radius = (node[:, None]/(1-shape[:, None]*np.cos(design.PLACES)))[..., None]*flat
        height = radius*(np.sin(np.radians(lean))*np.where(side == 0, 1., -1.))[:, None, None]*np.cos(design.PLACES)[:, None]
        flow = (1.05*np.sqrt(GM/node)*(1-shape))[:, None, None]*np.ones(radius.shape)
        year = SimpleNamespace(last=365., marks=np.array([0., 365.]), height_deg=np.zeros(2))
        seen, none = SimpleNamespace(radius=radius, height=height, flow=flow, days=days), np.zeros(2*n)
        kept = SimpleNamespace(roll_added_deg=.001*np.arange(2*n), shingle_added_deg=none, patches=none, at_crossings_m=none,
                               in_radius_m=none+3., across_m=none, along_m=none)
        return design.Flown(case, stack, names, year, seen, none[:n]), SimpleNamespace(
            drifts=none[:n], turned=none[:n], kept=kept, planned=none[:n], left_m=none[:n])

    monkeypatch.setattr(design, '_steered', steered)
    seen = design.flown_as_steered((case, 0., stack, None))
    n, side = len(seen['ring']), case.side_m[seen['kind']]
    assert seen['stretch_m'] == pytest.approx(.05*case.pitch_m[seen['kind']])
    # The second half of the kept tiles are the light ones of the same rings, which add more roll here.
    assert seen['at_crossings_m'] == pytest.approx(side/2*np.radians(.001*(n+np.arange(n))))
    assert seen['off_path_m'] == pytest.approx(3.+seen['at_crossings_m'])
    assert np.abs(seen['closing_m']).max() < 1e-6 and np.abs(seen['drift_deg_per_day']).max() == 0.


def test_a_few_rings_steer_themselves_through_a_year(laid, by, monkeypatch):
    case, stack = copy.copy(laid[0]), laid[1]
    case.world = dict(case.world, sky=dict(case.world['sky'], days=365.))
    whole = design.sampled(stack)
    lean = lambda p: stack.lean_deg[p[0], p[1]]
    middle = [p for p in whole[0] if 5 < lean(p) < 10][:2]+[p for p in whole[0] if lean(p) > 14][:1]
    monkeypatch.setattr(design, 'sampled', lambda s: (middle, whole[1][3:4], whole[2][2:3]))
    seen = design.flown_as_steered((case, 0., stack, by))
    assert len(seen['along']) == 3 and len(seen['across']) == 1 and seen['closing_m'].shape == (3, len(design.PLACES))
    lap = case.of_kind('overlap_across_m').min()
    (_, _, _, passed, opened, swung), = seen['over']
    assert passed > 0 and opened < lap and -500. < swung < 3000.
    assert seen['seam'][0] < lap and -200. < seen['seam'][1] < 2000.
    assert seen['beyond_m'].shape == (2, 2) and np.abs(case.edges(stack)-seen['beyond_m']-seen['short_m']).max() < 1e-6
    assert 60. < seen['stretch_m'].min() < seen['stretch_m'].max() < 600.   # tiles go a little faster off the crossing
    assert len(seen['ring']) >= len({(s, k) for s, k in zip(seen['side'], seen['ring'])}) >= 9     # some in two companies
    assert 0 < seen['closing_m'].max() < 600. and 100. < seen['parting_m'].min() < seen['parting_m'].max() < 9000.
    assert seen['off_path_m'].max() < 60. and seen['at_crossings_m'].max() < 40. and seen['patches'].max() < 1.
    assert np.abs(seen['drift_deg_per_day']).max() < .02
    # The least gap over the errors is the nominal one less what was seen to close, wherever along the orbit that is.
    for (s, a, b, near, opened), closing in zip(seen['along'], seen['closing_m']):
        gap = stack.node_m[s, b]-stack.node_m[s, a]-closing.max()
        assert near < gap and opened < lap


@pytest.mark.parametrize('laid', ['one size'], indirect=True)
def test_a_design_flies_its_rings_as_it_is_told(monkeypatch, laid):
    case, stack = laid
    pools, charted, steered, whole = [], [], [], []

    class Pool:                                                            # runs the work here, and tells how it was set up
        def __init__(self, workers, context):
            pools.append((workers, context.get_start_method()))

        def __enter__(self):
            return self

        def __exit__(self, *error):
            return False

        map = staticmethod(map)

    monkeypatch.setattr(design, 'ProcessPoolExecutor', Pool)
    monkeypatch.setattr(design, '_fly', lambda job: charted.append(job[2]) or (None, 5.))
    monkeypatch.setattr(design, 'charts', lambda *a: case.charts)
    monkeypatch.setattr(design, 'lay_out', lambda *a: stack)
    monkeypatch.setattr(design, 'flown_as_steered', lambda job: steered.append(job[3:]) or looks(job[2])[0])
    monkeypatch.setattr(design, 'flown_widely', lambda case, stack, by, in_parts, one_in: (
        whole.append((by, one_in)) or flight_of_all(case, stack)))
    spec = small(steering_limit=.8)
    spec['world']['sky']['starts'] = [0., 1., 2.]
    # Tiles that steer themselves take double precision, whatever flies the charts.
    for by, own in ((None, None), (Flights('cpu', threads=3), Flights('cpu', threads=3)),
                    (Flights('gpu', 4, 3), Flights('cpu', threads=3)), (Flights('cpu', 4, 2), Flights('cpu', threads=2))):
        charted.clear(), steered.clear(), whole.clear(), pools.clear()
        report = design.evaluate(spec, workers=2, looks=1, by=by)
        # The one flight of the sample here is the last, which takes the pairs with the least room besides.
        assert charted == [by]*3 and [job[0] for job in steered] == [own]*3 and len(report['flown']) == 3
        assert [len(job) for job in steered] == [2]*3 and len(steered[0][1]) == 3
        # The stack flies widely twice, before and after it is spaced by that, on a thread for each part.
        assert whole == [(own and Flights('cpu', threads=1), design.PLAIN)]*2
        assert pools == [(2, 'forkserver'), (2*(by.threads if by else 1), 'forkserver')]
    assert report['flown_by'] == dict(device='cpu', real_bytes=4, threads=2)
    steered.clear(), whole.clear(), pools.clear()
    report = design.evaluate(spec, workers=1, looks=0)
    assert not steered and not whole and not pools and report['flown_by'] == 'numpy' and 'flown_widely' not in report
    assert report['flown'] == [] and report['looks'] == 0
    assert all(c['holds'] for c in report['checks']) and not report['closes']                    # nothing closes unflown
    assert 'nothing flown' in design.table(report)
    design.evaluate(spec, workers=1, looks=1, all_rings=True)
    assert [one_in for _, one_in in whole] == [design.PLAIN, 1]            # at first those that differ, and then all of them


def test_the_command_says_what_holds_and_leaves_a_report_alone(monkeypatch, tmp_path, capsys):
    path, kept, told = tmp_path/'design.json', tmp_path/'report.json', []
    path.write_text(json.dumps(small()))
    tile = dict(loading_g_m2=54., parts_g_m2=dict(film=27.), assumed=['power supply'])
    report = dict(id='small', tiles=dict(window=tile), checks=[design.check('a line', 1., 2., 'm')], open=['a thing'],
                  closes=True)
    monkeypatch.setattr(design, 'evaluate', lambda spec, **k: told.append(k) or report)
    assert design.main([str(path), '--flights', 'cpu', '--threads', '3', '--out', str(kept)]) == 0
    said = capsys.readouterr().out
    assert 'every check holds' in said and 'taken from assumed values: power supply' in said and 'a thing' in said
    assert json.loads(kept.read_text())['id'] == 'small'
    for flights in ('numpy', 'gpu'):
        design.main([str(path), '--flights', flights, '--looks', '1', '--workers', '2'])
    assert [k['by'] for k in told] == [Flights('cpu', threads=3), None, Flights('gpu', 4)]
    assert told[0]['looks'] == 4 and told[1]['looks'] == 1 and told[1]['workers'] == 2 and not told[0]['all_rings']
    design.main([str(path), '--all-rings'])
    assert told.pop()['all_rings']
    monkeypatch.setattr(design, 'evaluate', lambda *a, **k: pytest.fail('flown before the file was looked for'))
    with pytest.raises(SystemExit):
        design.main([str(path), '--out', str(kept)])
    monkeypatch.setattr(design, 'evaluate', lambda *a, **k: dict(report, closes=False))
    assert design.main([str(path)]) == 1

    def lacking(*a, **k):
        raise CannotFly('no compiler here')

    monkeypatch.setattr(design, 'evaluate', lacking)
    with pytest.raises(SystemExit) as stop:
        design.main([str(path), '--flights', 'cpu'])
    assert stop.value.code == 2                                            # 1 is for a design that fails


def test_a_tile_that_cannot_carry_its_loads_fails_the_design(tmp_path, capsys):
    spec = small()
    spec['tiles']['annulus']['support'].update(depth_m=8, bay_m=8, chord_radius_m=.15)
    path = tmp_path/'weak.json'
    path.write_text(json.dumps(spec))
    assert design.main([str(path), '--out', str(tmp_path/'report.json')]) == 1
    assert 'every tile carries its loads' in capsys.readouterr().out
    assert not json.loads((tmp_path/'report.json').read_text())['closes']


@pytest.mark.parametrize('change, complaint', [
    (dict(overlap_across_m=9500), 'half of a tile'), (dict(heat_inward_share=5.), 'stops at 1'),
    (dict(order='spiral'), 'one of these orders'), (dict(steering_limit=1.2), 'steering limit up to 1'),
    (dict(kinds=[dict(tile='annulus', shades_to_m=0)]), 'further out'),
    (dict(kinds=[dict(tile='mirror', shades_to_m=2e6)]), 'mirror'),
    (dict(kinds=[dict(tile='window', to_deg=5., shades_to_m=2e6)]), 'one of the two'),
    (dict(kinds=[dict(tile='window', to_deg=5.)]), 'the last kind'),
    (dict(sizes=[(12e3, None), (14e3, 5.), (14e3, 17.), (18e3, None)]), 'the same light'),
    (dict(kinds=[dict(tile='annulus', to_deg=9.), dict(tile='annulus', shades_to_m=2e6)]), 'a tile of its own'),
    (dict(inmost_m=2.1e7), 'as far out'), (dict(inmost_m=0.), 'positive'), (dict(shape=0.), 'positive'),
    (dict(shape=[]), 'one number'),
    (dict(shape=[[0, .042], [14, .042], [9, .046]]), 'ever higher leans'), (dict(shape=[[0, .042]]), 'two pairs'),
    (dict(shape=.7), 'shape stops at 0.5'), (dict(together=1.5), 'together stops at 1')])
def test_a_design_that_makes_no_stack_is_refused(change, complaint):
    with pytest.raises(ValueError, match=complaint):
        design.read(small(**change))


def test_window_tiles_pass_the_same_light_and_a_kind_ends_within_its_shade():
    spec = mixed()
    spec['tiles']['window 14']['patches']['share'] = .3                    # its patches at rest are the dimmer
    with pytest.raises(ValueError, match='the same light'):
        design.read(spec)
    spec = mixed()
    spec['tiles']['annulus 18']['patches']['share'] = .3                   # beyond the first shade kinds may differ in that
    case = design.read(spec)
    case.star_rise_deg, case.plan['kinds'][0]['to_deg'] = 5., 14.
    with pytest.raises(ValueError, match='beyond the edge'):
        case.rows(lambda lean: 1.95e7, [2]*4)


def test_the_open_moon_design_is_read_and_its_tiles_hold_their_loads():
    case = design.read(DESIGN)
    assert case.names == [row['tile'] for row in DESIGN['stack']['kinds']]
    assert all(c['holds'] for c in design._tile_checks(case))
    assert case.clear_m(np.array([0., np.pi/2])) == pytest.approx(
        [150+2*DESIGN['stack']['keeping_error_m'], 150+2*DESIGN['stack']['crossing_error_m']])
    for one, (least, most) in zip(case.tiles, case.weights):
        assert most == 1. and least*one.loading_kg_m2 == pytest.approx(
            (one.total_kg-one.mass_kg['ballast'])/one.film_area_m2)


def test_tiles_follow_each_other_at_equal_times():
    case, node, lean = design.read(mixed()), 1.9e7, 24.
    e = float(case.shape(lean))
    assert .042 < e < .046 and case.shape(5.) == pytest.approx(.042)
    turn, speed = 2*np.pi*math.sqrt((node/(1-e*e))**3/GM), math.sqrt(GM/node)*(1-e)
    for kind, pitch in enumerate(case.pitch_m):
        assert design.tiles_in(case, node, lean, kind) == pytest.approx(turn*speed/pitch, rel=1e-9)


def test_heat_matches_the_ring_averages_for_tiles_that_do_not_roll():
    case = design.read(small())
    case.pushes = [np.stack([np.zeros(GRID), np.full(GRID, .03), np.zeros(GRID)])]*2
    n, node, e, lean = 48, 1.9e7, case.plan['shape'], 9.
    flat, kind = np.zeros((2, n)), np.repeat([0, 1], [n-10, 10])
    stack = Stack(flat+lean, kind, flat+node, flat, flat+1, flat, np.zeros((2*n, 2), int), 0.)
    found = design.glow(case, stack)
    ring = dict(sunward_radius_m=node/(1-e), eccentricity=e, star_elevation_deg=lean, roll_deg=0, service_half_angle_deg=25,
                ramp_deg=30, light_share=dict(sunward=1., far=1.), inward_share=case.plan['heat_inward_share'])
    own = ring_heat(ring, SimpleNamespace(absorptance=.03), 1361, BODY)
    area = 2*design.tiles_in(case, node, lean, kind)@np.array([t.film_area_m2 for t in case.tiles])[kind]
    assert found['day'] == pytest.approx(own['day']*area/(2*math.pi*BODY**2), rel=1e-3)
    assert found['whole'] == pytest.approx((own['day']+own['night'])*area/(4*math.pi*BODY**2), rel=1e-3)


def test_a_row_opens_only_where_it_has_something_to_cover():
    case, row = design.read(small()), 1.2e4
    case.star_rise_deg = 5.1
    radius, tilt = 2e7, math.radians(case.tilt_deg)
    edge = math.asin(case.shade_m(radius)/radius)

    def opened(lean, step_m, out_m=0., **more):                           # by a ring `out_m` further out, a wider row away
        r, leans = np.array([radius, radius+out_m]), np.array([lean, lean+(row+step_m)/radius])
        slants = [(math.tan(x), 0.) for x in leans]
        return float(case.opened(0., r*np.cos(leans), r*np.sin(leans), slants, (row, row), **more))

    assert opened(.1, 300.) == pytest.approx(300., abs=30.)
    assert opened(.1, 300., 2000.) == pytest.approx(300.+2000*math.sin(.1+tilt), abs=40.)     # a star to the other side
    assert opened(edge, 300., 2000.) == pytest.approx(300.+2000*math.sin(edge), abs=60.)      # which sees no need beyond
    assert opened(edge+tilt-.001, 300., 2000.) > 300.
    assert opened(edge+tilt+.001, 300., 2000.) == -row
    # A row that comes to have something to cover by a hair's breadth opens by no leap, and one just beyond the rim of the
    # shade is spaced as though the shade reached a little further.
    assert opened(edge+tilt+.001, 300., 2000., needed=True) == pytest.approx(opened(edge+tilt-.001, 300., 2000.), abs=20.)
    assert opened(edge+tilt+.001, 300., 2000., rim_m=5e4) == pytest.approx(opened(edge+tilt-.001, 300., 2000.), abs=20.)
    assert opened(edge+tilt+.01, 300., 2000., rim_m=5e4) == -row


class Tipped:
    """A ring on a plane that rises toward the star and tips across, and what its tiles cover as the star sees them."""

    def __init__(self, crossing_m, shape, lean, aside, clear_m):
        self.crossing_m, self.shape, self.clear_m = crossing_m, shape, clear_m
        self.slants = toward, across = math.tan(lean), math.tan(aside)
        self.pole = np.array([-toward, -across, 1.])/math.sqrt(1+toward**2+across**2)

    def at(self, angle):
        """Places by their direction in the plane that leans count from, m: toward the star, across and above."""
        toward, across = np.cos(angle), np.sin(angle)
        above = self.slants[0]*toward+self.slants[1]*across
        radius = self.crossing_m*(1-self.shape)/(1-self.shape*toward)
        return radius/np.sqrt(1+above**2)*np.stack([toward, across, above])

    def seen(self, across_m, half=0., tilt=0.):
        """How high a star at this tilt sees the ring's middle, or the line half a tile along the pole from it."""
        angle, edge = np.linspace(-.6, .6, 4001), half*self.clear_m/2*self.pole[:, None]
        x, y, z = self.at(angle)+edge
        return np.interp(across_m, y, z*math.cos(tilt)+x*math.sin(tilt))


def test_rows_open_as_the_strips_of_two_tipped_rings_part():
    """The formula against the edges of what tiles cover, for rings that swing apart in radius, lean and tip, across the
    whole shade. A row that a star sees closed where the rings cross toward it may stand open beside that."""
    case = design.read(small())
    case.star_rise_deg = 5.1
    clear, row = case.tiles[1].clear_m, case.row_m[1]
    lap, most, y = clear-row, math.radians(case.tilt_deg), np.linspace(-1, 1, 41)*6.6e6
    beside = 0
    for lean, aside, out, step, tips in ((.08, .01, 9e4, -200., .0), (.2, -.02, 6e4, 0., 3e-5),
                                         (.3, .015, -5e4, 300., 0.), (.21, .012, 1.2e5, -500., -5e-5)):
        inner = Tipped(1.98e7, .045, lean, aside, clear)
        outer = Tipped(1.98e7+out, .047, lean+(row+step)/2e7, aside+tips, clear)
        places = []
        for ring in (inner, outer):                                       # where a star sees them at y, by their own curves
            angle = np.linspace(-.6, .6, 4001)
            x, across, z = ring.at(angle)
            places.append((np.interp(y, across, x), np.interp(y, across, z)))
        (xa, za), (xb, zb) = places
        found = case.opened(y, (xa, xb), (za, zb), (inner.slants, outer.slants), (row, row))
        far = np.hypot(xa, za)
        worst = np.full(len(y), -np.inf)
        for tilt in np.linspace(-most, most, 1001):
            inside = y**2+(za*math.cos(tilt)+xa*math.sin(tilt))**2 < case.shade_m(np.hypot(far, y))**2
            parted = outer.seen(y, -1, tilt)-inner.seen(y, 1, tilt)       # above zero a ray passes
            slant = (inner.pole+outer.pole)@[math.sin(tilt), 0., math.cos(tilt)]/2
            worst = np.where(inside, np.maximum(worst, parted/slant+lap), worst)
        need = np.isfinite(worst)
        assert need.sum() > 20 and (found[~need] == -row).all()
        assert (np.abs(found-worst)[need] < 30.+.03*np.abs(worst[need])).all()
        beside += found.max() > found[20]+50.
    assert beside >= 1


def test_a_ring_is_followed_between_the_places_where_it_is_watched():
    """The curve through nine places against rings known in closed form, and the rows and the seam that follow from it."""
    case = design.read(small())
    case.star_rise_deg = 5.1
    flat, leans = np.zeros((2, 4)), np.array([.02, 9., 9.04, 23.])
    stack = Stack(flat+leans, np.array([0, 0, 0, 1]), flat+1.88e7, flat, flat+1, flat, np.zeros((8, 2), int), 0.)
    names = [(0, 0, 0), (0, 1, 0), (0, 2, 0), (0, 3, 0), (1, 0, 1)]
    rings = [Tipped(1.9e7+out, .05, math.radians(lean), aside, 1.) for out, lean, aside in (
        (0., .02, .004), (0., 9., .01), (9e4, 9.04, .012), (0., 23., -.01), (4e3, .019, -.00398))]
    seen = [ring.at(design.PLACES) for ring in rings]
    radius = np.stack([np.linalg.norm(q, axis=0) for q in seen])[..., None]*np.ones(3)
    height = np.stack([(-1 if side else 1)*q[2] for q, (side, _, _) in zip(seen, names)])[..., None]*np.ones(3)
    year = SimpleNamespace(last=365., marks=np.array([0., 365.]), height_deg=np.zeros(2))
    watched = SimpleNamespace(radius=radius, height=height, flow=None, days=np.array([20., 21., 22.]))
    f = design.Flown(case, stack, names, year, watched, np.zeros(5))
    for a, ring in enumerate(rings):
        x, above, (toward, aside) = f.track(a)
        angle = np.linspace(-.6, .6, 40001)
        q = ring.at(angle)
        for found, true in ((x, q[0]), (above, q[2])):
            assert found[:, 0] == pytest.approx(np.interp(f.across[:, 0], q[1], true), abs=4.)
        assert (toward[0], aside[0]) == pytest.approx(ring.slants, abs=1e-6)
    opens, swings = f.row(1, 2)
    pair = [f.track(a) for a in (1, 2)]
    rows = case.row_m[[0, 0]]
    whole, wider = (case.opened(f.across, *zip(*pair), rows, rim_m=x) for x in (0., design.RIM_M))
    at_the_crossing = whole[np.abs(f.across[:, 0]).argmin()].max()
    assert opens == whole.max() > at_the_crossing+50. and wider.max() >= opens
    assert swings == pytest.approx(wider.max()-case.opened_as_laid(f.laid_m[[1, 2], 0], np.radians([9., 9.04]), rows))
    # The first rows of the two sides, against the edges of what their tiles cover.
    top, low = rings[0], Tipped(1.9e7+4e3, .05, math.radians(-.019), .00398, 1.)
    top.clear_m = low.clear_m = case.tiles[0].clear_m
    y, tilts = f.across[:, 0], np.radians([-case.tilt_deg, 0., case.tilt_deg])
    parted = max((top.seen(y, -1, tilt)-low.seen(y, 1, tilt)).max() for tilt in tilts)
    assert f.seam()[0] == pytest.approx(parted+top.clear_m-case.row_m[0], abs=15.) and 800. < f.seam()[0] < 1500.


def test_middle_rings_get_room_for_their_roll():
    case, lean = design.read(small()), np.array([.0127, .038, .3, 6.])
    flat = np.zeros((2, 4))
    stack = Stack(flat+lean, np.zeros(4, int), flat+1.8e7, flat-.5, flat+1, flat, np.zeros((8, 2), int), .5)
    lift = design.lift(case, stack)
    assert lift[0] > lift[2] > lift[3] and lift[3] < 1.
