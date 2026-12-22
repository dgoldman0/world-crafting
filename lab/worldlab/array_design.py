"""Check a whole array from its tiles' parts: what closes, what fails and what stays open.

    PYTHONPATH=lab:python python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu

A design names its world, its kinds of tile (array_tile) and the stack they form. The command sizes each tile for the
rolls the stack allows it, flies a year of its rings from each stated start date (array_dynamics), orders the rings
(array_stack) and compares what each part needs with what it has. It ends by flying a sample of the ordered rings, each
with its own roll, to see that their planes keep up with the star. It returns 0 when every check holds and 1 when one
fails.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, field
import json
import math
from multiprocessing import get_context
import os
from pathlib import Path

import numpy as np

from .array_dynamics import DAY, Launch, Rings, Sky, flown as fly_and_measure, level_patches, pushes
from .array_energy import fields, number
from .array_film import GRID, film_push
from .array_flights import CannotFly, Flights
from .array_rings import landing
from .array_roll import Roll, closest, free_roll
from .array_stack import Steer, bands, charts, fly_kinds, lay, order, reach, rows, widest_gap
from .array_tile import Setting, TileFails, size

OPEN = ('holding each tile in its place among its neighbours, to the errors the design states',
        'holding a ring and its mirror ring to one shape while the star climbs to one side and then the other, and the '
        'patches that takes', 'the swing of gaps and rows as the outside body passes twice a month',
        'light and infrared of the world returned by the films, and starlight they redirect',
        'wrinkles, joints, unfolding, heat bending and vibration of the sheet and its frame',
        'ageing of the films, the carrier and the patches', 'a failed tile loose in the stack')
STACK_NUMBERS = ('swing_deg', 'overlap_along_m', 'overlap_across_m', 'shingle_deg', 'node_gap_m', 'keeping_error_m',
                 'ring_error_m', 'gate_m', 'service_deg', 'steering_limit')


REPORT = 'worldlab.array-design-report/1'
BEYOND = 3.                    # shares of the full rolls up to which a stack is laid that its rolls cannot hold


@dataclass
class Case:
    """A design taken apart: its world, its stack's settings, its sized tiles and what follows from them."""
    world: dict
    plan: dict
    steer: Steer
    names: list
    tiles: list
    pitch_m: float
    row_m: float
    pushes: list = field(default_factory=list)         # each kind's reflected and absorbed shares round an orbit
    charts: list = field(default_factory=list)
    star_deg_per_day: float = 0.
    star_rise_deg: float = 0.                          # the most the star stands off the plane that leans count from

    @property
    def side_m(self):
        return max(t.spec['side_m'] for t in self.tiles)

    @property
    def room_m(self):
        """What two sheets of neighbouring rings keep between them: the gate, two frames and two keeping errors."""
        return self.plan['gate_m']+2*max(t.half_depth_m for t in self.tiles)+2*self.plan['keeping_error_m']

    @property
    def apart_m(self):
        """The radial distance that leaves that room between unrolled tiles at any slip along the track: the shingle
        lifts one edge of a tile and lowers the other (array_roll.closest)."""
        shingle = math.radians(self.plan['shingle_deg'])
        return (self.room_m+self.side_m*math.sin(shingle))/math.cos(shingle)

    @property
    def tilt_deg(self):
        """How far to one side of the stack the star can stand: its own rise, and how far the planes stray."""
        return self.star_rise_deg+self.plan['swing_deg']

    def shade_m(self, distance_m, kind=-1):
        """The radius this kind of tile has to shade together with the kinds inside it: the body it guards, widened by
        the disc of the star."""
        guarded, star = self.plan['kinds'][kind]['shades_to_m'], self.world['star']
        return guarded+distance_m*(star['radius_m']-guarded)/star['flux_at_m']

    def kinds(self, lean_deg, sunward_m):
        """Which kind each ring flies, counted from the middle: the first whose rings inside this one leave part of its
        shade open when the star stands furthest to their side."""
        reached = reach(np.radians(lean_deg), sunward_m, self.row_m, math.radians(self.tilt_deg))
        inside, kind = np.concatenate(([-np.inf], np.maximum.accumulate(reached)[:-1])), np.zeros(len(reached), int)
        for k in range(len(self.tiles)-1):
            kind += inside >= self.shade_m(sunward_m, k)
        return kind

    def free(self, share, u):
        """The free-side roll of rings with these shares of steering at the angles u, radians, one row a ring."""
        rolls = {k: np.atleast_1d(v)[:, None] for k, v in self.steer.at(share).items()}
        night, day = (np.radians(rolls.get(k, 0.)) for k in ('night_deg', 'day_deg'))
        return free_roll(u, night, day, rolls.get('night_back', 0.), math.radians(self.plan['service_deg']))


def read(spec):
    """The design with its tiles sized."""
    fields(spec, ('schema', 'id', 'world', 'tiles', 'stack'))
    if spec['schema'] != 'worldlab.array-design/1':
        raise ValueError('unsupported design schema')
    world, plan = spec['world'], spec['stack']
    fields(world, ('gm_m3_s2', 'radius_m', 'star', 'sky'))
    fields(world['star'], ('flux_w_m2', 'flux_at_m', 'radius_m'))
    fields(world['sky'], ('starts', 'days', 'step_s'), ('circles',))
    fields(plan, (*STACK_NUMBERS, 'kinds', 'rolls', 'flown_nodes_m'), ('heat_inward_share',))
    if number(plan.get('heat_inward_share', 0.), 'heat_inward_share') > 1:
        raise ValueError('the share of the heat sent inward stops at 1')
    fields(plan['rolls'], ('slow', 'fast'))
    for k in STACK_NUMBERS:
        number(plan[k], k)
    if not world['sky']['starts'] or not 0 < plan['steering_limit'] <= 1:
        raise ValueError('a design needs a start and a steering limit up to 1')
    for row in plan['kinds']:
        fields(row, ('tile', 'shades_to_m', 'inmost_m'))
        if row['tile'] not in spec['tiles']:
            raise ValueError(f"no tile {row['tile']!r} in the design")
    steer = Steer(plan['rolls']['slow'], plan['rolls']['fast'], plan['service_deg'])
    limit = plan['steering_limit']
    extremes = tuple(Roll(service_deg=plan['service_deg'], **{k: float(v) for k, v in steer.at(x).items()})
                     for x in (-limit, limit))
    names = [row['tile'] for row in plan['kinds']]
    clear = min(spec['tiles'][n]['side_m']-2*spec['tiles'][n]['support']['edge_retreat_m'] for n in names)
    if np.any(np.diff([0., *(row['shades_to_m'] for row in plan['kinds'])]) <= 0):
        raise ValueError('each kind of tile shades further out than the one before')
    pitch, row = clear-plan['overlap_along_m'], clear-plan['overlap_across_m']
    if min(pitch, row) < clear/2:
        raise ValueError('the overlaps leave less than half of a tile to each row')
    tiles = [size(k['tile'], spec['tiles'][k['tile']],
                  Setting(world['gm_m3_s2'], k['inmost_m'], world['star']['flux_w_m2'], pitch, row, plan['shingle_deg'],
                          extremes))
             for k in plan['kinds']]
    return Case(world, plan, steer, names, tiles, pitch, row,
                [film_push(t.film, math.sqrt(t.film_area_m2)/pitch, math.sqrt(t.film_area_m2)/row) for t in tiles])


def sky(world, start):
    """The star and the outside bodies from one start: a date of the ephemeris, or an angle every body is moved on by."""
    star, plan = world['star'], world['sky']
    light = dict(flux_w_m2=star['flux_w_m2'], flux_at_m=star['flux_at_m'], star_radius_m=star['radius_m'])
    if 'circles' in plan:
        fields(plan['circles'], ('star', 'bodies'))
        bodies = [dict(b, phase_deg=b.get('phase_deg', 0.)+start) for b in plan['circles']['bodies']]
        return Sky.circles(plan['days'], plan['step_s'], star=plan['circles']['star'], bodies=bodies, **light)
    return Sky.ephemeris(plan['days'], plan['step_s'], epoch=start, **light)


def _fly(job):
    case, start, by = job
    air = sky(case.world, start)
    kinds = [(p, t.loading_kg_m2) for p, t in zip(case.pushes, case.tiles)]
    flown = fly_kinds(air, case.world['gm_m3_s2'], case.world['radius_m'], kinds, case.steer, case.plan['flown_nodes_m'],
                      service_deg=case.plan['service_deg'], shingle_deg=case.plan['shingle_deg'], by=by)
    rise = np.sum(air.star*air.pole, 1)/np.linalg.norm(air.star, axis=1)
    return flown, math.degrees(air.tide_strength()[1])*DAY, math.degrees(math.asin(np.abs(rise).max()))


def _sample(job):
    return sample_flight(*job)


def lift(case, stack):
    """How far each ring's roll lifts the edges of its tiles, with those of its mirror ring on the other side, while the
    two still overlap. They part by twice their height, and overlap within a tile's diagonal of each other. Only the
    rings nearest the middle stay together long enough for it to matter."""
    u = np.linspace(0, np.pi, 181)
    apart = 2*stack.node_m[:, None]*np.sin(np.radians(stack.lean_deg))[:, None]*np.abs(np.cos(u))
    reach = math.sqrt(2)*case.side_m
    return np.where(apart < reach, reach*np.abs(np.sin(case.free(stack.share, u))), 0.).max(1)


def climb(case, stack, held):
    """How far the sheets of a ring and its mirror close in beyond their centres where they cross. There the tiles climb
    or sink by the eccentricity along tracks that part by twice the lean, so the sheets are out of parallel."""
    return case.side_m*held*np.tan(np.radians(stack.lean_deg))


def twist(case, free):
    """How far the edges of neighbouring tiles come together where one rolls more than the next, one row a pair."""
    return case.side_m/2*np.abs(np.sin(np.diff(free, axis=0)))


def passing(case, stack, held):
    """The closest a tile comes to the next ring out on its side anywhere round the orbit, sheet to sheet, with the roll
    each place asks for."""
    u = np.linspace(0, np.pi, 361)
    r = stack.node_m[:, None]/(1-held[:, None]*np.cos(u))
    free = case.free(stack.share, u)
    level = np.minimum(free[:-1], free[1:])                      # of the two rolls, the one that leaves less room
    near = closest(u, level, np.diff(r, axis=0), case.row_m, case.side_m, math.radians(case.plan['shingle_deg']))
    return float((near-twist(case, free)).min())


def lay_out(case, limit):
    """The stack of a case, its rings a row apart where they cross toward the star, with what `lay` returns."""
    gap = case.plan['node_gap_m']
    first = float(np.mean(case.plan['flown_nodes_m']))
    crossing = lambda lean: np.interp(lean, [0., 90.], [first, first])

    def ring_leans():
        lean = rows(case.row_m, crossing, case.shade_m, case.tilt_deg)
        return lean, case.kinds(lean, crossing(lean))

    for _ in range(3):                                 # the leans follow from the radii and the radii from the leans
        lean, kind = ring_leans()
        stack = order(case.charts, lean, kind, gap, limit=limit)
        if stack is None:
            return None
        sunward = stack.node_m/(1-stack.eccentricity)
        crossing = lambda x, at=lean, r=sunward: np.interp(x, at, r)
    lean, kind = ring_leans()

    def needs(found):
        # On the far side a back roll closes on the next ring and tilts the gap that is left.
        roll = case.free(found.share, np.array([np.pi]))
        pair = np.minimum(np.minimum(roll[1:], roll[:-1])[:, 0], 0.)
        far = (case.apart_m-case.row_m*np.sin(pair)+twist(case, roll)[:, 0])/np.cos(pair)+.1      # a hair to spare
        return np.concatenate(([0.], far)), case.apart_m

    return lay(case.charts, lean, kind, gap, needs, lambda found, held: lift(case, found)+climb(case, found, held),
               star=case.star_deg_per_day, limit=limit)


def patch_levels(case, stack, held, pick):
    """How far the patches of these rings are switched on the sunward and the far half to keep each orbit's size and hold
    its eccentricity."""
    level = np.empty((len(pick), 2))
    rolls = {k: np.broadcast_to(v, len(pick)) for k, v in case.steer.at(stack.share[pick]).items()}
    for k, push in enumerate(case.pushes):
        own = stack.kind[pick] == k
        if own.any():
            change = held[pick][own]/stack.eccentricity[pick][own]-1
            level[own] = level_patches(push, change, held[pick][own], service_deg=case.plan['service_deg'],
                                       lean_deg=stack.lean_deg[pick][own],
                                       body_over_node=case.world['radius_m']/stack.node_m[pick][own],
                                       **{name: x[own] for name, x in rolls.items()})
    return level


def sample_flight(case, start, stack, held, years=1, by=None, count=10, rounds=6):
    """Fly rings spread over the ordered stack for a year, each with its mirror ring on the other side and the roll and
    the patches its place asks for, and correct both from what the pair did, together with the launches. Where a flight's
    mean orbit missed the wanted one, the chart gives the drift that miss explains, and only the rest is steered. The
    settings found are then flown once more, for `years`. Rings within 3 degrees of the middle are left out: their planes
    hardly lean, and the yearly wobble hides their drift."""
    pick = np.unique(np.linspace(np.searchsorted(stack.lean_deg, 3.), len(stack.node_m)-1, count).astype(int))
    both, one = np.concatenate([pick, pick]), slice(0, len(pick))
    side = np.repeat([1., -1.], len(pick))
    lean, node, shape, kinds = stack.lean_deg[both], stack.node_m[both], held[both], stack.kind[both]
    share, level, launch = stack.share[both].copy(), patch_levels(case, stack, held, both), Launch(node, shape)
    drift = lambda n, l, e: np.array([case.charts[k].at(np.array([x]), y, z, case.star_deg_per_day)[0][:, 0, 0]
                                      for k, x, y, z in zip(kinds, n, l, e)]).T
    pair = lambda x: np.tile((x[one]+x[len(pick):])/2, 2)
    slow, still, fast = drift(node, lean, shape)
    loading = np.array([case.tiles[k].loading_kg_m2 for k in kinds])
    light = [pushes(case.pushes[k], e, lean_deg=l, body_over_node=case.world['radius_m']/n,
                    service_deg=case.plan['service_deg'], **case.steer.at(x))
             for k, e, l, n, x in zip(kinds, shape, lean, node, share)]
    # An orbit widens at 2/n of the mean push along the motion.
    speed = 2*math.sin(math.radians(case.plan['shingle_deg']))*DAY/np.sqrt(case.world['gm_m3_s2']/node**3)
    air = sky(case.world, start)
    speed = speed*air.pressure/float(np.mean(np.sum(air.star**2, 1)))/loading

    def flight(air):
        rings = Rings(case.world['gm_m3_s2'], case.world['radius_m'], case.pushes, loading, side*lean, kind=kinds,
                      day_patches=level[:, 0], night_patches=level[:, 1], service_deg=case.plan['service_deg'],
                      shingle_deg=case.plan['shingle_deg'], **case.steer.at(share))
        flown = fly_and_measure(air, rings, *launch.state(air, rings), by)
        left = flown['turning_deg_per_day']*np.sin(np.radians(flown['lean_deg']))
        own = left-(drift(flown['node_m'], flown['lean_deg'], flown['eccentricity'])[1]-still)
        return rings, flown, own, share-pair(own)/np.where(share < 0, still-slow, fast-still)

    for turn in range(rounds):
        rings, flown, own, needed = flight(air)
        found = dict(lean_deg=lean[one], steering_laid=stack.share[pick], steering_set=share[one],
                     steering_needed=needed[one],
                     patches_day=level[one, 0], patches_night=level[one, 1], held_at=shape[one],
                     eccentricity=pair(flown['eccentricity'])[one], node_missed_by_km=(pair(flown['node_m'])-node)[one]/1e3,
                     spiral_km_per_year=pair(flown['spiral_m_per_day'])[one]*.36525,
                     sides_apart_deg_per_day=own[one]-own[len(pick):])
        if turn == rounds-1:
            break
        launch.correct(rings, flown)
        if turn:                                       # the first flight only settles the launch
            share = np.clip((share+needed)/2, -1., 1.)
            for j, p in enumerate(light):
                miss = [-pair(flown['spiral_m_per_day'])[j]/speed[j],
                        (shape[j]/pair(flown['eccentricity'])[j]-1)*p['drive'].sum()]
                level[j] += np.linalg.solve([p['along_patches'][0], p['drive_patches'][0]], miss)/2
    if years > 1:
        _, flown, _, needed = flight(sky(dict(case.world, sky=dict(case.world['sky'], days=365.25*years)), start))
        found.update(years=np.full(len(pick), years), steering_needed_over_years=needed[one],
                     leaning_over_years_deg_per_year=pair(flown['leaning_deg_per_year'])[one],
                     spiral_over_years_km_per_year=pair(flown['spiral_m_per_day'])[one]*.36525)
    return pick, found


def glow(case, stack, held):
    """The heat the tiles send to the world, W/m2 over the whole of it, its day and its night side."""
    u = 2*np.pi*(np.arange(360)+.5)/360-np.pi
    grid, total = np.linspace(-1, 1, GRID), np.zeros(2)
    inward, body = case.plan['heat_inward_share'], case.world['radius_m']
    for part in np.array_split(np.arange(len(stack.node_m)), 24):
        k = part[len(part)//2]
        e, lean, kind = held[k], math.radians(stack.lean_deg[k]), stack.kind[k]
        r = stack.node_m[k]/(1-e*np.cos(u))
        chi = np.where(np.cos(u) > 0, 1., -1.)*case.free(stack.share[k], u)[0]
        normal = np.stack([np.cos(chi), 0*u, -np.sin(chi)], -1)
        star = np.stack([np.cos(u)*math.cos(lean), -np.sin(u)*math.cos(lean), 0*u+math.sin(lean)], -1)
        dark = (star[:, 0] < 0) & (r*np.sqrt(1-star[:, 0]**2) < body)
        taken = np.interp(np.cos(u), grid, case.pushes[kind][1])
        heat = taken*case.world['star']['flux_w_m2']*np.abs(np.sum(normal*star, -1))*~dark
        time = r**2/np.sum(r**2)
        inner, outer = landing(body, r, -normal, star), landing(body, r, normal, star)
        area = 2*len(part)*tiles_in(case, stack.node_m[k], e)*case.tiles[kind].film_area_m2       # both sides' rings
        for side in (0, 1):
            total[side] += area*float(time@(heat*(inward*inner[side]+(1-inward)*outer[side])))
    half = 2*math.pi*body**2
    return dict(whole=float(total.sum()/(2*half)), day=float(total[0]/half), night=float(total[1]/half))


def tiles_in(case, node_m, e):
    """Tiles of one ring. They follow each other at equal times, a pitch apart where they cross toward the star."""
    return 2*np.pi*node_m/(1-e**2)*np.sqrt((1-e)/(1+e))/case.pitch_m


def check(what, needs, has, unit, note=''):
    """One comparison: `needs` has to stay at or below `has`."""
    return dict(what=what, needs=float(needs), has=float(has), unit=unit, note=note,
                holds=bool(needs <= has+1e-6*abs(has)))


def _tile_checks(case):
    """What each tile needs on its own."""
    out = []
    for t in case.tiles:
        parts = {'carrier film': t.loads['carrier_stress_share'], 'spinning rims': t.effort['rim_stress_share'],
                 'frame walls': t.loads['wall_over_radius']/.1}
        worst = max(parts, key=parts.get)
        out.append(check(f'{t.name}: load on its parts', parts[worst], 1., 'share', f'the {worst} nearest their limit'))
    return out


def evaluate(spec, *, workers=None, **settings):
    """The whole check, its start dates flown side by side by so many `workers`. Returns the report as a dictionary.
    Without `fly_samples` it stops at the chart's answer. With `years` above 1 the sample is flown that long at the end.
    The rings are flown `by` compiled code where it is given (array_flights.Flights). With two workers or more, a script
    that calls this keeps its own work behind `if __name__ == '__main__'`, since each worker reads the script again."""
    try:
        case = read(spec)
    except TileFails as error:
        failed = check('every tile carries its loads', 1., 0., 'share', str(error))
        return dict(schema=REPORT, id=spec['id'], tiles={}, checks=[failed], open=list(OPEN), closes=False)
    starts = len(case.world['sky']['starts'])
    workers = min(workers or max(1, min(4, (os.cpu_count() or 2)//3)), starts)
    if workers < 2:
        return _evaluate(spec['id'], case, map, **settings)
    # A server started afresh forks the workers. A process that has flown rings by compiled code, on threads or on the
    # graphics processor, cannot safely fork ones that do the same.
    with ProcessPoolExecutor(workers, get_context('forkserver')) as pool:
        return _evaluate(spec['id'], case, pool.map, **settings)


def _evaluate(name, case, side_by_side, *, fly_samples=True, years=1, by=None):
    plan, starts, limit = case.plan, case.world['sky']['starts'], case.plan['steering_limit']
    flights, rates, rises = zip(*side_by_side(_fly, [(case, s, by) for s in starts]))
    inmost = [row['inmost_m'] for row in plan['kinds']]
    case.star_deg_per_day, case.star_rise_deg, case.charts = float(np.mean(rates)), max(rises), charts(flights, inmost)
    depth = 2*max(t.half_depth_m for t in case.tiles)
    report = dict(schema=REPORT, id=name, tiles={t.name: dict(
        loading_g_m2=1e3*t.loading_kg_m2, parts_g_m2={k: 1e3*v/t.film_area_m2 for k, v in t.mass_kg.items()},
        half_depth_m=t.half_depth_m, effort=t.effort, loads={k: v for k, v in t.loads.items() if k != 'support'},
        assumed=t.assumed) for t in case.tiles}, flown_by=asdict(by) if by else 'numpy',
        chart_miss_deg_per_day=[c.miss for c in case.charts], open=list(OPEN))
    crossing = check('gap between crossing rings', case.apart_m, plan['node_gap_m'], 'm',
                     'room for the gate, two frames, two keeping errors and the rise of the shingle; rings get more on '
                     'top for their roll near the middle and for their climb toward the edge')
    laid = lay_out(case, limit) or lay_out(case, BEYOND)              # past its limit, the report says how far
    if laid is None:
        failed = check('steering that holds every ring', BEYOND, limit, 'share', 'no order of the rings fits')
        return dict(report, checks=[crossing, *_tile_checks(case), failed], closes=False)
    stack, held, _ = laid
    lean, kinds = stack.lean_deg, stack.kind
    # Tiles bunch up toward the star's side by (1-e)/(1+e) of their spacing opposite, a pitch apart there.
    own_gap = case.pitch_m*math.sin(math.radians(plan['shingle_deg']))-depth
    checks = [check('gap between a ring\'s own tiles', plan['gate_m']+2*plan['ring_error_m'], own_gap, 'm',
                    'surface to surface at the closest: the gate and two errors against their neighbours in the ring'),
              crossing, check('gap between neighbours as they roll', case.room_m, passing(case, stack, held), 'm',
                              'sheet to sheet: the gate, two frames and two keeping errors'), *_tile_checks(case),
              check('steering that holds every ring', stack.steering_share, limit, 'share', 'of the full rolls')]
    yearly = [np.abs(bands(charts([f], inmost), lean, kinds, held, case.star_deg_per_day).at(stack.node_m)[0]).max()
              for f in flights]
    checks.append(check('the same rings in their hardest year', max(yearly), limit, 'share'))
    samples = list(side_by_side(_sample, [(case, s, stack, held, years, by) for s in starts])) if fly_samples else []
    switched = np.abs(patch_levels(case, stack, held, np.arange(len(lean)))).max(1)
    for pick, flown in samples:                        # a flight shows better than the chart what a ring needs
        switched[pick] = np.maximum(switched[pick], np.maximum(np.abs(flown['patches_day']), np.abs(flown['patches_night'])))
    for k, t in enumerate(case.tiles):
        turns = max(t.effort['trim_share'], t.effort['pitch_share'])
        holds = switched[kinds == k].max()
        checks.append(check(f'{t.name}: patches turn it and hold its ring', turns+holds, 1., 'share',
                            f'{turns:.2f} to turn it, {holds:.2f} to hold its orbit\'s size and shape'))
    if samples:
        checks.append(check('sample rings flown: steering needed',
                            max(np.abs(f['steering_needed']).max() for _, f in samples), limit, 'share',
                            f'{len(samples[0][0])} pairs of rings a year, {len(samples)} years, none within 3 degrees '
                            'of the middle'))
    if samples and years > 1:
        checks.append(check(f'the same pairs left alone for {years} years: steering needed',
                            max(np.abs(f['steering_needed_over_years']).max() for _, f in samples), limit, 'share'))
    count = np.array([2*np.sum(tiles_in(case, stack.node_m, held)[kinds == k]) for k in range(len(case.tiles))])
    spread = np.linspace(0, len(lean)-1, 13).astype(int)
    report.update(stack=dict(
        rings=2*len(lean), star_rise_deg=case.star_rise_deg, pitch_m=case.pitch_m, row_m=case.row_m,
        tiles_million=(count/1e6).tolist(),
        mass_Gt=float(sum(n*t.total_kg for n, t in zip(count, case.tiles))/1e12),
        widest_gap_m=widest_gap(case.charts, lean, kinds, limit=limit, held=held, star=case.star_deg_per_day),
        climb_m=climb(case, stack, held)[spread].tolist(),
        lean_deg=lean[spread].tolist(), tile=[case.names[k] for k in kinds[spread]],
        node_km=(stack.node_m[spread]/1e3).tolist(),
        steering=stack.share[spread].tolist(), eccentricity=held[spread].tolist()),
        flown=[dict(start=s, **{k: v.tolist() for k, v in f.items()}) for s, (_, f) in zip(starts, samples)])
    if 'heat_inward_share' in plan:
        report['glow_w_m2'] = glow(case, stack, held)
    return dict(report, checks=checks, closes=all(c['holds'] for c in checks))


def table(report):
    """The report in plain lines."""
    lines = [f"{report['id']}: {'every check holds' if report['closes'] else 'fails'}", '']
    for name, t in report['tiles'].items():
        parts = ', '.join(f'{k} {v:.1f}' for k, v in t['parts_g_m2'].items())
        lines.append(f"{name}: {t['loading_g_m2']:.1f} g/m2 ({parts})")
    if 'stack' in report:
        s = report['stack']
        lines.append(f"{s['rings']} rings of {sum(s['tiles_million']):.1f} million tiles, {s['mass_Gt']:.0f} Gt")
    lines += ['', f"{'check':<52}{'needs':>10}{'has':>10}"]
    for c in report['checks']:
        verdict = '' if c['holds'] else 'FAILS'
        lines.append(f"{c['what']:<52}{c['needs']:>10.3g}{c['has']:>10.3g} {c['unit']:<6}{verdict}".rstrip())
    if 'glow_w_m2' in report:
        g = report['glow_w_m2']
        lines += ['', f"heat sent to the world: {g['whole']:.1f} W/m2 over all of it, {g['day']:.1f} by day, "
                      f"{g['night']:.1f} by night"]
    assumed = sorted({x for t in report['tiles'].values() for x in t['assumed']})
    if assumed:
        lines += ['', 'taken from assumed values: '+', '.join(assumed)]
    return '\n'.join(lines+['', 'still open:', *('  '+x for x in report['open'])])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('design', type=Path)
    p.add_argument('--out', type=Path, help='new file for the full report')
    p.add_argument('--workers', type=int, help='start dates flown side by side')
    p.add_argument('--years', type=int, default=1, help='fly the sample rings this long at the end')
    p.add_argument('--flights', choices=('numpy', 'cpu', 'gpu'), default='numpy',
                   help='what flies the rings: NumPy, or compiled code on the processor in double precision or on the '
                        'graphics processor in single')
    p.add_argument('--threads', type=int, default=1, help='threads of each worker, for --flights cpu')
    args = p.parse_args(argv)
    if args.out and args.out.exists():
        p.error(f'{args.out} is there already')
    try:
        by = {'numpy': lambda: None, 'cpu': lambda: Flights('cpu', threads=args.threads), 'gpu': lambda: Flights('gpu', 4)}
        report = evaluate(json.loads(args.design.read_text()), workers=args.workers, years=args.years, by=by[args.flights]())
        if args.out:
            with args.out.open('x') as out:
                out.write(json.dumps(report, indent=1)+'\n')
    except (ValueError, KeyError, TypeError, OSError, CannotFly) as error:
        p.error(str(error))
    print(table(report))
    return 0 if report['closes'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
