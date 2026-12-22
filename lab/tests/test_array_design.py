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


def small(**change):
    """The Open Moon design round a world with a star and a planet on circles."""
    spec = copy.deepcopy(DESIGN)
    spec['id'] = 'small'
    spec['world']['sky'] = dict(starts=[0.], days=365., step_s=2700., circles=dict(star=STAR, bodies=[PLANET]))
    spec['stack'].update(change)
    return spec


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


@pytest.fixture(scope='module')
def laid():
    """The design with its rings in order, the star standing as far off its plane as the Moon's does."""
    case = design.read(small())
    case.charts, case.missed, case.star_rise_deg = made_up(case), NONE, 5.
    stack = None
    for _ in range(2):
        stack = design.lay_out(case, design.BEYOND, design.guessed_swings(case), stack)
    return case, stack


def depth(tile, x):
    """How far a tile's hardware reaches from its sheet at x along it, from the hub to the corners."""
    return tile.half_depth_m+(tile.tip_half_depth_m-tile.half_depth_m)*np.abs(x)/(tile.spec['side_m']/2)


def test_a_rings_own_tiles_keep_the_gate_between_their_frames():
    case = design.read(DESIGN)
    need = case.plan['gate_m']+2*case.plan['keeping_error_m']
    for tile, angle in zip(case.tiles, case.shingle):
        side = tile.spec['side_m']
        x = np.linspace(case.pitch_m-side/2, side/2, 400)                   # on this tile, where the next one laps it
        room = case.pitch_m*math.sin(angle)-depth(tile, x)-depth(tile, x-case.pitch_m)
        assert room == pytest.approx(need, abs=1.)
        assert tile.tip_half_depth_m < tile.half_depth_m and .3 < math.degrees(angle) < 3.


def test_frames_of_two_rings_touch_no_sooner_than_their_parts_say():
    case = design.read(DESIGN)
    steeper = np.radians([.8, 1.1])
    for u in (0., np.pi/2, .8*np.pi, np.pi):
        for a, b in ((0, 0), (0, 1), (1, 1)):
            reach = []
            for kind, extra in ((a, steeper[0]), (b, steeper[1])):
                x = np.linspace(-.5, .5, 401)*case.tiles[kind].spec['side_m']
                night = extra*math.cos(u)**2 if math.cos(u) < 0 else 0.
                rise = x*math.sin(case.shingle[kind]+night)
                reach.append(((rise+depth(case.tiles[kind], x)).max(), (rise-depth(case.tiles[kind], x)).min()))
            parts = [case.part_m(np.array([k]), u, np.array([s]))[0] for k, s in zip((a, b), steeper)]
            assert parts[0]+parts[1] == pytest.approx(reach[0][0]-reach[1][1], abs=1e-6)            # at the worst slip


def test_rolled_neighbours_come_as_near_as_points_on_their_sheets():
    case, half = design.read(DESIGN), design.read(DESIGN).side_m/2
    parts = sum(case.part_m(np.array([0, 0]), 0.))
    for radial, height, one, other in ((1200., 12000., .1, .1), (1500., 9000., .2, .05), (900., 3000., 0., .15),
                                       (1000., 0., 0., 0.)):
        normal = lambda f: np.array([math.cos(f), math.sin(f)])           # outward and away from the stack's middle
        across = np.linspace(-half, half, 2001)[:, None]
        points = np.array([radial, height])+across*np.array([-math.sin(other), math.cos(other)])
        back = across*np.array([-math.sin(one), math.cos(one)])
        near = min((points@normal(one)).min(), ((np.array([radial, height])-back)@normal(other)).min())
        found = design.between(case, 0., radial, height, one, other, (np.array(0), np.array(0)), (0., 0.))
        assert found == pytest.approx(near-parts, abs=1e-6)


def test_no_ray_slips_between_the_rows_as_the_star_climbs(laid):
    """Rays aimed between every two rows of a side and between the first rows of the two sides, and rays at random."""
    case, stack = laid
    rng, e, shade = np.random.default_rng(2), case.plan['shape'], case.plan['kinds'][-1]['shades_to_m']
    half, shingle = np.array([t.clear_m/2 for t in case.tiles])[stack.kind], case.shingle[stack.kind]
    for tilt in np.radians([0., 5., -5.]):
        star, up = np.array([math.cos(tilt), 0., math.sin(tilt)]), np.array([-math.sin(tilt), 0., math.cos(tilt)])

        def rows_at(across):                                              # by side, the height and angle of every ring there
            out = []
            for s, side in enumerate((1, -1)):
                lean, node = side*np.radians(stack.lean_deg[s]), stack.node_m[s]
                u = np.arcsin(-across[:, None]/(node/(1-e)))
                for _ in range(4):
                    u = np.arcsin(-across[:, None]*(1-e*np.cos(u))/node)
                out.append((node/(1-e*np.cos(u))*np.cos(u)*np.sin(lean-tilt), u, lean, node))
            return out

        across, height = [], []
        for _ in range(3):
            x = rng.uniform(-shade, shade, len(stack.kind))
            for seen, *_ in rows_at(x):
                k = np.arange(len(x)-1)
                across.append(x[:-1]), height.append((seen[k, k]+seen[k, k+1])/2)
        x = rng.uniform(-shade, shade, 200)
        first = [seen[:, 0] for seen, *_ in rows_at(x)]
        size, turn = shade*np.sqrt(rng.random(2000)), rng.uniform(0, 2*np.pi, 2000)
        across = np.concatenate([*across, x, size*np.cos(turn)])
        height = np.concatenate([*height, sum(first)/2, size*np.sin(turn)])
        inside = np.hypot(across, height) < shade
        across, height = across[inside], height[inside]
        ray, hit = across[:, None]*np.array([0., 1., 0.])+height[:, None]*up, np.zeros(len(across), bool)
        for seen, u, lean, node in rows_at(across):
            which, ring = np.nonzero(np.abs(seen-height[:, None]) < 1.2*half)
            at, phase = u[which, ring], rng.random(len(node))[ring]
            for step in (-1, 0, 1):                       # tiles follow each other at equal times, a pitch apart at u = 0
                slip = (phase+step-.5)*case.pitch_m*np.sqrt(1-2*e*np.cos(at)+e*e)/(1-e)
                x = at+slip*(1-e*np.cos(at))/node[ring]
                c, sn = np.cos(x)[:, None], np.sin(x)[:, None]
                top = np.stack([np.cos(lean[ring]), 0*x, np.sin(lean[ring])], 1)
                out, along = top*c+np.array([0., -1., 0.])*sn, np.array([0., -1., 0.])*c-top*sn
                q, v = (node[ring]/(1-e*np.cos(x)))[:, None]*out, along*(1-e*np.cos(x))[:, None]-e*sn*out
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
    kind = stack.kind
    assert (np.diff(kind) >= 0).all() and set(kind) == {0, 1}
    last = int(np.flatnonzero(kind == 0)[-1])
    for lean, node in zip(stack.lean_deg, stack.node_m):
        radius, seen = node/(1-case.plan['shape']), np.radians(lean-case.tilt_deg)
        edge = radius*np.sin(seen)+case.row_m/2*np.cos(seen)
        moon = BODY+radius*(695.7e6-BODY)/149597870700
        assert edge[last] >= moon[last] and edge[last-5] < moon[last-5] and 10 < lean[last] < 12.5
        shade = 6949600+radius*(695.7e6-6949600)/149597870700             # and the rows that the flights saw fall back
        assert .4 < (edge[-1]-shade[-1]-design.guessed_swings(case)['short_m'][1])/case.row_m < 6


def test_a_laid_stack_gives_every_ring_the_room_it_needs(laid):
    case, stack = laid
    swings = design.guessed_swings(case)
    needs = design.room(case, stack.lean_deg.mean(0), stack.kind, swings, stack)
    all_of_it = design.room(case, stack.lean_deg.mean(0), stack.kind, dict(swings, sway=1.), stack)
    assert needs.swing == pytest.approx(swings['sway']*all_of_it.swing) and (np.diff(all_of_it.swing) > 0).all()
    side, ring = stack.order.T
    step, same = np.diff(stack.node_m[side, ring]), side[1:] == side[:-1]
    e, u = case.plan['shape'], design.PLACES
    # Neighbours of one side, with the closing that was guessed for them and the errors of both.
    for m in np.flatnonzero(same)[::97]:
        s, a, b = side[m], ring[m], ring[m+1]
        closing = [np.interp(stack.lean_deg[s, a], swings['lean_deg'], x) for x in swings['closing_m'].T]
        steeper, free = design.nights(case, stack)[s], case.free(stack.share[s, [a, b]], u)
        radial = step[m]/(1-e*np.cos(u))-closing
        height = case.row_m*(1-e)/(1-e*np.cos(u))*np.abs(np.cos(u))
        near = design.between(case, u, radial, height, *free, (stack.kind[a], stack.kind[b]), (steeper[a], steeper[b]))
        assert (near-case.clear_m()).min() > -5.
    change = np.flatnonzero(~same)
    one, other = ring[change], ring[change+1]
    across = needs.across[one]+needs.across[other]+np.abs(needs.swing[one]-needs.swing[other])
    assert (step[change] >= across-15.).all() and stack.changes == len(change) > 20
    assert np.abs(stack.share).max() <= stack.steering_share+.01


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
    assert design.last_rings(stack) == [int(np.sum(stack.kind == 0))-1, len(stack.kind)-1]
    kinds = {(stack.kind[a], stack.kind[b]) for _, a, b in along}
    assert kinds == {(0, 0), (0, 1), (1, 1)} and {s for s, _, _ in along} == {0, 1} and len(across) == 12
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
    case = design.read(DESIGN)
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
        ring=ring, kind=stack.kind[ring], ring_lean_deg=stack.lean_deg[0, ring], turned=np.full(len(ring), .2),
        patches=np.full(len(ring), .5+.1*y), planned_patches=np.full(len(ring), .4), at_crossings_m=np.full(len(ring), 15.),
        off_path_m=np.full(len(ring), 28.), across_m=np.full(len(ring), 10.), along_m=np.full(len(ring), 90.))
    return [one(y) for y in range(years)]


def test_what_the_years_show_goes_into_the_next_layout(laid):
    case, stack = laid
    seen = looks(stack, drift=1e-4)
    swings = design.seen_swings(case, stack, seen)
    lean, closing = seen[0]['lean_deg'], design.MARGIN*(110+np.arange(len(seen[0]['along']))[:, None]
                                                        + .1*np.arange(len(design.PLACES)))+design.SPARE_M
    joint = [stack.kind[a] != stack.kind[b] for _, a, b in design.sampled(stack)[0]].index(True)
    assert swings['joints'][0] == pytest.approx(closing[joint]) and set(swings['joints']) == {0}
    assert swings['lean_deg'] == pytest.approx(np.delete(lean, joint))
    assert swings['closing_m'] == pytest.approx(np.delete(closing, joint, 0))
    assert swings['seam_m'] == pytest.approx(design.MARGIN*450+design.SPARE_M)
    assert .1+design.MARGIN*.15 < swings['sway'] < .1+design.MARGIN*.26    # of sums that count the joint and every margin
    assert swings['short_m'] == pytest.approx(design.MARGIN*np.array([-1e4, 4e4]))
    assert swings['parting_m'] == pytest.approx(design.MARGIN*3000+design.SPARE_M)
    assert (np.diff(swings['parted_deg']) >= 0).all()
    assert swings['opening'][1] == pytest.approx(design.OPENING_MARGIN*500+design.SPARE_M)
    assert (np.diff(swings['opening'][0]) >= 0).all() and swings['opening'][0, -1] == design.passed(stack).max()
    case = copy.copy(case)
    case.missed = design.seen_drift(case, stack, seen)
    once = design.drift(case, stack.lean_deg, stack.kind)
    assert once[stack.lean_deg > 3.] == pytest.approx(1.5e-4, rel=.02)
    case.missed = design.seen_drift(case, stack, seen)                     # a second look adds to what the first one found
    assert design.drift(case, stack.lean_deg, stack.kind)[1, -1] == pytest.approx(3e-4)
    moved = design.lay_out(case, design.BEYOND, swings, stack)
    assert moved.steering_share != pytest.approx(stack.steering_share, abs=.005)


def judged(monkeypatch, spec, laid, change=lambda f: None, lay=False, **told):
    """The report on a design whose flights are made up. It is laid anew where `lay` says so."""
    case, stack = laid
    with monkeypatch.context() as patch:
        if not lay:
            patch.setattr(design, 'lay_out', lambda *a: stack)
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


def test_a_design_is_judged_line_by_line(monkeypatch, laid):
    report = judged(monkeypatch, small(steering_limit=.8), laid, lay=True)
    lines = {c['what']: c for c in report['checks']}
    assert report['closes'] and report['flown_by'] == 'numpy' and len(lines) == 15, design.table(report)
    assert lines['gap between neighbours of one side']['has'] == pytest.approx(155.)
    assert lines['window: patches turn it and keep its path']['needs'] == pytest.approx(.8)
    assert abs(report['stack']['rings']-2*len(laid[1].kind)) < 20 and len(report['flown']) == 2 and report['looks'] == 2
    assert lines["how far a ring's own tiles part along it"]['needs'] == pytest.approx(300.+180.)
    json.dumps(report)
    share = lines['steering that holds every ring']['needs']
    assert 0 < share <= .8 and lines['the same by the drift that was flown']['needs'] == pytest.approx(share, abs=.03)

    def fails(name, spec=None, **told):                                    # a stack that is laid needs no more than it has
        checks = judged(monkeypatch, spec or small(steering_limit=.8), laid, **told)['checks']
        found = {c['what'] for c in checks if not c['holds']}
        assert name in found, found

    set_to = lambda **x: lambda f: f.update(x)
    fails('gap between neighbours of one side', change=lambda f: f['along'].__setitem__(3, (*f['along'][3][:3], -1., 300.)))
    fails('gap between the two sides', change=lambda f: f['across'].__setitem__(0, (*f['across'][0][:4], -3., 0.)))
    fails('how far the rows open', change=set_to(across_m=np.array([500.])))
    fails('how far the rows open', change=lambda f: f['over'].__setitem__(0, (*f['over'][0][:4], 990., 990.)))
    fails('how far the rows open', change=set_to(seam=(990., 400.)))
    fails('edge of the shade that the rows reach', change=set_to(beyond_m=np.array([[9e3, 8e3], [-100., 6e3]])))
    fails("how far a ring's own tiles part along it", change=set_to(along_m=np.array([400.])))
    fails("how far a ring's own tiles part along it", change=set_to(stretch_m=np.array([500.])))
    fails('how far a flawed tile strays', change=set_to(off_path_m=np.array([DESIGN['stack']['keeping_error_m']+1.])))
    fails('the same where rings cross', change=set_to(at_crossings_m=np.array([DESIGN['stack']['crossing_error_m']+1.])))
    fails('annulus: patches turn it and keep its path', change=lambda f: f.update(patches=f['patches']+.35))
    fails('the same by the drift that was flown', drift=3e-3)
    fails('how much steeper the shingle gets by night', small(steering_limit=.8, steeper_deg=.01))
    fails('steering that holds every ring', small(steering_limit=.02))
    none = judged(monkeypatch, small(steering_limit=.8, gate_m=9000.), laid, lay=True)
    assert not none['closes'] and none['checks'][-1]['note'] == 'no order of the rings fits' and 'stack' not in none


def test_one_kind_of_tile_and_sides_that_take_turns_are_judged_too(monkeypatch, laid):
    case, _ = laid
    spec = small(steering_limit=1., steeper_deg=2., order='alternate',
                 kinds=[dict(tile='annulus', shades_to_m=1.9e6, inmost_m=1.74e7)])
    spec['world']['sky']['starts'] = [0., 1.]
    monkeypatch.setattr(design, '_fly', lambda job: (None, 1.))
    monkeypatch.setattr(design, 'charts', lambda *a: case.charts[1:])

    def flown(job):
        year = looks(job[2])[0]
        return dict(year, beyond_m=year['beyond_m'][1:], short_m=year['short_m'][1:])

    monkeypatch.setattr(design, 'flown_as_steered', flown)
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


def test_a_few_rings_steer_themselves_through_a_year(laid, by, monkeypatch):
    case, stack = copy.copy(laid[0]), laid[1]
    case.world = dict(case.world, sky=dict(case.world['sky'], days=365.))
    whole = design.sampled(stack)
    lean = lambda p: stack.lean_deg[p[0], p[1]]
    middle = [p for p in whole[0] if 5 < lean(p) < 10][:2]+[p for p in whole[0] if lean(p) > 14][:1]
    monkeypatch.setattr(design, 'sampled', lambda s: (middle, whole[1][3:4], whole[2][2:3]))
    seen = design.flown_as_steered((case, 0., stack, by))
    assert len(seen['along']) == 3 and len(seen['across']) == 1 and seen['closing_m'].shape == (3, len(design.PLACES))
    (_, _, _, passed, opened, swung), = seen['over']
    assert passed > 0 and opened < case.plan['overlap_across_m'] and -500. < swung < 3000.
    assert seen['seam'][0] < case.plan['overlap_across_m'] and -200. < seen['seam'][1] < 2000.
    assert seen['beyond_m'].shape == (2, 2) and np.abs(case.edges(stack)-seen['beyond_m']-seen['short_m']).max() < 1e-6
    assert 60. < seen['stretch_m'].min() < seen['stretch_m'].max() < 600.   # tiles go a little faster off the crossing
    assert len(seen['ring']) == len({(s, k) for s, k in zip(seen['side'], seen['ring'])}) >= 9
    assert 0 < seen['closing_m'].max() < 600. and 100. < seen['parting_m'].min() < seen['parting_m'].max() < 9000.
    assert seen['off_path_m'].max() < 60. and seen['at_crossings_m'].max() < 40. and seen['patches'].max() < 1.
    assert np.abs(seen['drift_deg_per_day']).max() < .02
    # The least gap over the errors is the nominal one less what was seen to close, wherever along the orbit that is.
    for (s, a, b, near, opened), closing in zip(seen['along'], seen['closing_m']):
        gap = stack.node_m[s, b]-stack.node_m[s, a]-closing.max()
        assert near < gap and opened < case.plan['overlap_across_m']


def test_a_design_flies_its_rings_as_it_is_told(monkeypatch, laid):
    case, stack = laid
    pools, charted, steered = [], [], []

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
    monkeypatch.setattr(design, 'flown_as_steered', lambda job: steered.append(job[3]) or looks(job[2])[0])
    spec = small(steering_limit=.8)
    spec['world']['sky']['starts'] = [0., 1., 2.]
    # Tiles that steer themselves take double precision, whatever flies the charts.
    for by, own in ((None, None), (Flights('cpu', threads=3), Flights('cpu', threads=3)),
                    (Flights('gpu', 4, 3), Flights('cpu', threads=3)), (Flights('cpu', 4, 2), Flights('cpu', threads=2))):
        charted.clear(), steered.clear()
        report = design.evaluate(spec, workers=2, looks=1, by=by)
        assert charted == [by]*3 and steered == [own]*3 and len(report['flown']) == 3
    assert pools == [(2, 'forkserver')]*4 and report['flown_by'] == dict(device='cpu', real_bytes=4, threads=2)
    steered.clear()
    report = design.evaluate(spec, workers=1, looks=0)
    assert not steered and len(pools) == 4 and report['flown_by'] == 'numpy'
    assert report['flown'] == [] and report['looks'] == 0
    assert all(c['holds'] for c in report['checks']) and not report['closes']                    # nothing closes unflown
    assert 'nothing flown' in design.table(report)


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
    assert told[0]['looks'] == 4 and told[1]['looks'] == 1 and told[1]['workers'] == 2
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
    (dict(kinds=[dict(tile='annulus', shades_to_m=0, inmost_m=1.74e7)]), 'further out'),
    (dict(kinds=[dict(tile='mirror', shades_to_m=2e6, inmost_m=1.74e7)]), 'mirror')])
def test_a_design_that_makes_no_stack_is_refused(change, complaint):
    with pytest.raises(ValueError, match=complaint):
        design.read(small(**change))


def test_the_open_moon_design_is_read_and_its_tiles_hold_their_loads():
    case = design.read(DESIGN)
    assert case.names == ['window', 'annulus'] and all(c['holds'] for c in design._tile_checks(case))
    assert case.clear_m(np.array([0., np.pi/2])) == pytest.approx(
        [150+2*DESIGN['stack']['keeping_error_m'], 150+2*DESIGN['stack']['crossing_error_m']])
    for tile, (least, most) in zip(case.tiles, case.weights):
        assert most == 1. and least*tile.loading_kg_m2 == pytest.approx(
            (tile.total_kg-tile.mass_kg['ballast'])/tile.film_area_m2)


def test_tiles_follow_each_other_at_equal_times():
    case, node = design.read(DESIGN), 1.9e7
    e = case.plan['shape']
    turn, speed = 2*np.pi*math.sqrt((node/(1-e*e))**3/GM), math.sqrt(GM/node)*(1-e)
    assert design.tiles_in(case, node) == pytest.approx(turn*speed/case.pitch_m, rel=1e-9)


def test_heat_matches_the_ring_averages_for_tiles_that_do_not_roll():
    case = design.read(DESIGN)
    case.pushes = [np.stack([np.zeros(GRID), np.full(GRID, .03), np.zeros(GRID)])]*2
    n, node, e, lean = 48, 1.9e7, case.plan['shape'], 9.
    flat = np.zeros((2, n))
    stack = Stack(flat+lean, np.zeros(n, int), flat+node, flat, flat+1, flat, np.zeros((2*n, 2), int), 0.)
    found = design.glow(case, stack)
    ring = dict(sunward_radius_m=node/(1-e), eccentricity=e, star_elevation_deg=lean, roll_deg=0, service_half_angle_deg=25,
                ramp_deg=30, light_share=dict(sunward=1., far=1.), inward_share=case.plan['heat_inward_share'])
    own = ring_heat(ring, SimpleNamespace(absorptance=.03), 1361, BODY)
    area = 2*n*design.tiles_in(case, node)*case.tiles[0].film_area_m2
    assert found['day'] == pytest.approx(own['day']*area/(2*math.pi*BODY**2), rel=1e-3)
    assert found['whole'] == pytest.approx((own['day']+own['night'])*area/(4*math.pi*BODY**2), rel=1e-3)


def test_a_row_opens_only_where_it_has_something_to_cover():
    case = design.read(DESIGN)
    case.star_rise_deg = 5.1
    radius, tilt = 2e7, math.radians(case.tilt_deg)
    edge = math.asin(case.shade_m(radius)/radius)

    def opened(lean, step_m, out_m=0.):                                   # by a ring `out_m` further out, a wider row away
        outer = lean+(case.row_m+step_m)/radius
        r = np.array([radius, radius+out_m])
        return float(case.opened(lean, r, r*np.sin([lean, outer])))

    assert opened(.1, 300.) == pytest.approx(300., abs=30.)
    assert opened(.1, 300., 2000.) == pytest.approx(300.+2000*math.sin(.1+tilt), abs=40.)     # a star to the other side
    assert opened(edge, 300., 2000.) == pytest.approx(300.+2000*math.sin(edge), abs=60.)      # which sees no need beyond
    assert opened(edge+tilt-.001, 300., 2000.) > 300.
    assert opened(edge+tilt+.001, 300., 2000.) == -case.row_m


def test_middle_rings_get_room_for_their_roll():
    case, lean = design.read(DESIGN), np.array([.0127, .038, .3, 6.])
    flat = np.zeros((2, 4))
    stack = Stack(flat+lean, np.zeros(4, int), flat+1.8e7, flat-.5, flat+1, flat, np.zeros((8, 2), int), .5)
    lift = design.lift(case, stack)
    assert lift[0] > lift[2] > lift[3] and lift[3] < 1.
