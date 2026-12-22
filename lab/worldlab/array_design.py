"""Check a whole array from its tiles' parts: what closes, what fails and what stays open.

    PYTHONPATH=lab:python python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu

A design names its world, its kinds of tile (array_tile) and the stack they form. Kinds may differ in their films, sizes and
frames, and follow each other from the middle of the stack outward. The command sizes each tile for the rolls the stack
allows it, flies a year of its rings from each stated start date (array_dynamics), and lays the rings in an order that
gives each the room its neighbours take (array_stack). Then it flies a sample of the rings through each of those years as
they would be steered (array_keeping) and orders the stack again by the swings it sees. Once the order stands, all rings
fly that differ from a neighbour, and a part of the others. Each gap and each row gets the room that its own two rings ask
for, and they fly again until nothing falls short. A last flight judges the stack with tiles that are flawed: the sample
again, with the pairs that were seen to have the least room. What each part needs is compared with what it has. The command
returns 0 when every check holds and 1 when one fails.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, field, replace
import json
import math
from multiprocessing import get_context
import os
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from numpy.polynomial import legendre
from scipy.interpolate import PchipInterpolator

from . import array_keeping as keeping
from .array_dynamics import Rings, Sky, carry, steadying
from .array_energy import fields, number
from .array_film import GRID, film_push
from .array_flights import CannotFly, Flights
from .array_rings import landing
from .array_roll import Roll, free_roll, turning
from .array_stack import LEANS_DEG, ORDERS, Needs, Steer, charts, fly_kinds, follow, held, lay, reach, rows
from .array_tile import Setting, TileFails, brightness, size

OPEN = ('light and infrared of the world returned by the films, and starlight they redirect',
        'wrinkles, joints, unfolding, heat bending and vibration of the sheet and its frame',
        'ageing of the films, the carrier and the patches', 'a failed tile loose in the stack',
        'how a tile knows its place among its neighbours to a few metres',
        'the pull and the shadow of each single neighbour', 'many years on end, which six separate years stand for')
STACK_NUMBERS = ('swing_deg', 'joint_overlap_m', 'keeping_error_m', 'crossing_error_m', 'gate_m', 'service_deg',
                 'steering_limit')
KIND_NUMBERS = ('inmost_m', 'overlap_along_m', 'overlap_across_m', 'steeper_deg')
SCHEMA = 'worldlab.array-design/3'
REPORT = 'worldlab.array-design-report/3'
BEYOND = 3.                    # shares of the full rolls up to which a stack is laid that its rolls cannot hold
TILES = 3                      # flown for each ring of the sample, spread round it
ENDS_DAYS = 10.                # at either end of a flown year, where a schedule ends and an array's goes on, are not judged
MARGIN, SPARE_M = 1.2, 20.     # on the swings that a stack is laid for, against those that the sample shows
WIDE_MARGIN = 1.6              # the same where years differ the most: for rows across a run, and where the order jumps
JUMP_DEG = .3                  # from one side to the other between rings that lean further apart than this
STEERED_M = 20.                # what steering and the shadow take of a gap beside the paths that are planned without them
LEAST_SUM_M = 1000.            # of closing between two leans from which its share is told
SPARE_ROWS = 2                 # that each kind of tile goes on beyond its shade in a first layout
ROUNDS = 4                     # times at the most that the rings fly to have their gaps set, once their order stands
COMPANY_DEG = 1.               # the furthest from its own lean that a ring is brought to the swing of its company
PLAIN = 12                     # of the steps between rings that differ in nothing, at least one in so many flies
PARTS, BLOCK = 4, 4            # that these flights are dealt to, in blocks of neighbouring steps
WIDENS_M = 10.                 # a day, by which an orbit may grow or shrink: the steps of a flight take 3
PLACES = np.radians(np.arange(0, 360, 7.5))            # where the rings of the sample are watched, from the sunward crossing
NODES = np.abs(np.cos(PLACES)) < 1e-9
NEAREST = np.argsort(np.abs(np.angle(np.exp(1j*PLACES))), kind='stable')[:9]           # the sunward crossing is the first
ACROSS = np.linspace(-1, 1, 58)                        # where rows are watched over the wide shade, as shares of its radius
RIM_M = 5e4                    # beyond the shade, where rows are given room as within it, since a closer stack draws them in


def by_lean(setting, lean_deg):
    """A setting of the stack for rings of these leans: one number for all of them, or pairs of a lean, degrees, and its
    number, with a smooth course between."""
    lean = np.abs(np.asarray(lean_deg, float))
    if np.ndim(setting) == 0:
        return np.full(lean.shape, float(setting))
    at, number_there = np.asarray(setting, float).T
    return PchipInterpolator(at, number_there)(np.clip(lean, at[0], at[-1]))


@dataclass
class Case:
    """A design taken apart: its world, its stack's settings, its sized tiles and what follows from them. Lists and arrays
    count the kinds of tile from the middle of the stack outward."""
    world: dict
    plan: dict
    steer: Steer
    names: list
    tiles: list
    settings: list                                     # what each kind of tile was sized for
    shingle: np.ndarray                                # radians: enough to keep a ring's own tiles apart
    pitch_m: np.ndarray                                # between the tiles of a ring
    row_m: np.ndarray                                  # that a ring covers as the star sees it
    pushes: list = field(default_factory=list)         # each kind's reflected and absorbed shares round an orbit
    charts: list = field(default_factory=list)
    missed: list = field(default_factory=list)         # drift beside the chart's, deg/day, by lean: a pair a kind
    days: object = None                                # two days of the design's sky, for what light does in a turn
    star_rise_deg: float = 0.                          # the most the star stands off the plane that leans count from

    @property
    def side_m(self):
        return np.array([float(t.spec['side_m']) for t in self.tiles])

    @property
    def guards(self):
        """The kinds of tile that fly as far as the edge of a shade. The others hand it over to the next kind at a lean."""
        return [k for k, row in enumerate(self.plan['kinds']) if 'shades_to_m' in row]

    def of_kind(self, name):
        """A setting that each kind of tile states."""
        return np.array([float(row[name]) for row in self.plan['kinds']])

    def shape(self, lean_deg):
        """The eccentricity that rings of these leans are held at."""
        return by_lean(self.plan['shape'], lean_deg)

    def step_m(self, kind):
        """How far apart the star sees neighbours of one side, for each of these rings and the next one out."""
        return (self.row_m[kind[1:]]+self.row_m[kind[:-1]])/2

    def turned(self, kind, share):
        """The share of their patches that keeps tiles of these kinds turned as rings with these shares of steering need
        it. Gravity turns a rolled tile further with every orbit, and light on its patches has to take that back."""
        out, grid = np.zeros(len(kind)), np.linspace(-1.2, 1.2, 25)
        for k, (t, setting) in enumerate(zip(self.tiles, self.settings)):
            along, across = t.along_across(setting)
            grip, needs = t.effort['grip_N_m'], []
            for x in grid:
                roll = Roll(service_deg=self.plan['service_deg'], **{n: float(v) for n, v in self.steer.at(x).items()})
                light = grip*brightness(t.film, roll, setting, along, across)
                needs.append(turning(roll, *t.inertia_kg_m2, setting.rate, trim=light)['trim_share'] or 0.)
            own = np.asarray(kind) == k
            out[own] = np.maximum(np.interp(np.asarray(share)[own], grid, needs), t.effort['pitch_share'])
        return out

    @property
    def loading(self):
        """What each kind of tile weighs with all of its ballast, kg/m2."""
        return np.array([t.loading_kg_m2 for t in self.tiles])

    @property
    def weights(self):
        """The least and the most that each kind can weigh against that: without ballast and with all of it."""
        return [(1-t.mass_kg['ballast']/t.total_kg, 1.) for t in self.tiles]

    def part_m(self, kind, u=0., steeper_rad=0.):
        """A tile's part of the distance between two sheets that keeps their frames from touching, at the angle u from the
        sunward crossing, whatever the slip along the track. The frames are deepest at the hub. Toward the corners they
        get shallower, but there the shingle lifts one edge of a tile and lowers the other, by night more than by day. In
        between both change evenly, so the hub or the corners decide."""
        hub, tip = (np.array([getattr(t, name) for t in self.tiles])[kind] for name in ('half_depth_m', 'tip_half_depth_m'))
        night = np.where(np.cos(u) < 0, steeper_rad*np.cos(u)**2, 0.)
        return np.maximum(hub, tip+self.side_m[kind]/2*np.sin(self.shingle[kind]+night))

    def clear_m(self, places=PLACES):
        """What has to stay between two surfaces: the gate and both tiles' errors, which are smaller where rings cross."""
        crossing, elsewhere = self.plan['crossing_error_m'], self.plan['keeping_error_m']
        return self.plan['gate_m']+2*np.where(np.abs(np.cos(places)) < keeping.CROSSING, crossing, elsewhere)

    @property
    def tilt_deg(self):
        """How far to one side of the stack the star can stand: its own rise, and how far the planes stray."""
        return self.star_rise_deg+self.plan['swing_deg']

    def shade_m(self, distance_m, kind=-1):
        """The radius this kind of tile has to shade together with the kinds inside it: the body it guards, widened by
        the disc of the star. A kind that hands over at a lean guards what the next ones do."""
        kinds, star = self.plan['kinds'], self.world['star']
        guarded = next(row['shades_to_m'] for row in kinds[kind % len(kinds):] if 'shades_to_m' in row)
        return guarded+distance_m*(star['radius_m']-guarded)/star['flux_at_m']

    def sunward_m(self, stack):
        """The radii at which the rings of a stack cross toward the star, (side, ring)."""
        return stack.node_m/(1-self.shape(stack.lean_deg))

    def rows(self, sunward_m, spare):
        """The leans of one side's rings and the kind of tile each flies, for crossings toward the star at these radii."""
        shades = [lambda radius, k=k: self.shade_m(radius, k) for k in range(len(self.tiles))]
        return rows(self.row_m, sunward_m, shades, self.tilt_deg, self.plan['joint_overlap_m'], spare,
                    [row.get('to_deg') for row in self.plan['kinds']])

    def edges(self, stack):
        """How far the last ring of each kind of tile that guards an edge reaches beyond that edge on either side while the
        star stands far to its side, m, (guard, side)."""
        sunward, last = self.sunward_m(stack), last_rings(self, stack)
        return np.array([reach(np.radians(stack.lean_deg[:, i]), sunward[:, i], self.row_m[k], math.radians(self.tilt_deg))
                         - self.shade_m(sunward[:, i], k) for k, i in zip(self.guards, last)])

    def leans(self, stack, swings):
        """The leans of both sides' rings that cover the shade from the radii where they were laid. Once the rows have flown,
        each lies closer by its own number of `rows`. Until then those across a run of the other side do by the `opening`,
        distances by the number of rings in the run, since the two rings of such a row swing with the company each of them
        keeps, and those of two kinds by the stated overlap. The first rows of the two sides meet in the middle. They lie
        closer by `seam_m`, and by what a star to one side sees between them if one crosses further out."""
        sunward, run = self.sunward_m(stack), passed(stack)
        closer = swings.get('rows')
        if closer is None:
            closer = np.where(run > 0, np.interp(run, *swings['opening']), 0.)
            closer = closer+self.plan['joint_overlap_m']*(np.diff(stack.kind) > 0)
        aside = abs(sunward[0, 0]-sunward[1, 0])*math.tan(math.radians(self.tilt_deg))
        first, step = (self.row_m[0]-swings['seam_m']-aside)/2, self.step_m(stack.kind)
        return np.stack([follow(step-x, r, self.shade_m(r), self.tilt_deg, first) for r, x in zip(sunward, closer)])

    def opened(self, across_m, sunward_m, above_m, slants, row_m, needed=False, rim_m=0.):
        """How much further apart than their rows two neighbours of one side are seen by a star at any height while the inner
        one still has something to cover beyond it, m along the tiles, were the shade wider by `rim_m`. Where that is never
        so, they count as one upon the other, or as they are for the star furthest to their side where the row is said to be
        `needed`. The arguments hold both rings, the inner one first, where the star sees them `across_m` to the side of the
        middle: how far toward the star they lie there, how far above the plane that leans count from, how much their planes
        rise toward the star and across, and the rows of their tiles."""
        most, row, out = math.radians(self.tilt_deg), np.mean(row_m), []
        far = np.hypot(sunward_m[0], above_m[0])
        shade = np.sqrt(np.maximum((self.shade_m(np.hypot(far, across_m))+rim_m)**2-np.square(across_m), 0.))
        last = np.arcsin(np.minimum(shade/far, 1.))-np.arctan2(above_m[0], sunward_m[0])
        last = np.where(shade > 0, np.minimum(last, most), -np.inf)
        for tilt in (np.clip(x, -most, np.maximum(last, -most)) for x in (-most, 0., most)):
            up, on, cover = np.cos(tilt), np.sin(tilt), 0.
            for x, (toward, aside), own in zip(sunward_m, slants, row_m):
                # Half a row along the pole of the orbit. Where the plane tips across, that stands askew of the ring's track.
                track = aside*up-across_m/x*(toward*up+on)
                cover = cover+own/2*(up-toward*on+aside*track)/np.sqrt(1+toward**2+aside**2)
            out.append(((above_m[1]-above_m[0])*up+(sunward_m[1]-sunward_m[0])*on)*row/cover-row)
        return np.where((last < -most) & (not needed), -row, np.max(out, 0))

    def opened_as_laid(self, radius_m, lean_rad, row_m):
        """The same for two rings as they were laid, where they cross toward the star, for a row that is needed."""
        slants = [(math.tan(lean), 0.) for lean in lean_rad]
        return float(self.opened(0., radius_m*np.cos(lean_rad), radius_m*np.sin(lean_rad), slants, row_m, needed=True))

    def free(self, share, u):
        """The free-side roll of rings with these shares of steering at the angles u, radians, one row a ring."""
        rolls = {k: np.atleast_1d(v)[:, None] for k, v in self.steer.at(share).items()}
        night, day = (np.radians(rolls.get(k, 0.)) for k in ('night_deg', 'day_deg'))
        return free_roll(u, night, day, rolls.get('night_back', 0.), math.radians(self.plan['service_deg']))


def _course(setting, name, most=math.inf, positive=False):
    """A setting by lean, looked over: a number, or pairs that name ever higher leans."""
    pairs = [[0., setting]] if np.ndim(setting) == 0 else setting
    if not len(pairs) or any(np.shape(pair) != (2,) for pair in pairs) or np.any(np.diff([lean for lean, _ in pairs]) <= 0):
        raise ValueError(f'{name} is one number, or pairs of ever higher leans and their numbers')
    if len(pairs) == 1 and np.ndim(setting):
        raise ValueError(f'{name} by lean takes two pairs or more')
    for lean, value in pairs:
        number(lean, f'a lean of {name}')
        if number(value, name, positive=positive) > most:
            raise ValueError(f'{name} stops at {most:g}')


def read(spec):
    """The design with its tiles sized."""
    fields(spec, ('schema', 'id', 'world', 'tiles', 'stack'))
    if spec['schema'] != SCHEMA:
        raise ValueError('unsupported design schema')
    world, plan = spec['world'], spec['stack']
    fields(world, ('gm_m3_s2', 'radius_m', 'star', 'sky'))
    fields(world['star'], ('flux_w_m2', 'flux_at_m', 'radius_m'))
    fields(world['sky'], ('starts', 'days', 'step_s'), ('circles',))
    fields(plan, (*STACK_NUMBERS, 'shape', 'together', 'kinds', 'order', 'rolls', 'flaws', 'flown_nodes_m'),
           ('heat_inward_share',))
    if number(plan.get('heat_inward_share', 0.), 'heat_inward_share') > 1:
        raise ValueError('the share of the heat sent inward stops at 1')
    fields(plan['rolls'], ('slow', 'fast'))
    fields(plan['flaws'], ('heavier', 'uneven'))
    for k in STACK_NUMBERS:
        number(plan[k], k)
    for k, flaw in plan['flaws'].items():
        number(flaw, k)
    _course(plan['shape'], 'shape', .5, positive=True)
    _course(plan['together'], 'together', 1.)
    if plan['order'] not in ORDERS:
        raise ValueError(f"the rings come in one of these orders: {', '.join(ORDERS)}")
    if not world['sky']['starts'] or not 0 < plan['steering_limit'] <= 1:
        raise ValueError('a design needs a start and a steering limit up to 1')
    for row in plan['kinds']:
        fields(row, ('tile', *KIND_NUMBERS), ('shades_to_m', 'to_deg'))
        for k in KIND_NUMBERS:
            number(row[k], k, positive=k == 'inmost_m')
        if row['inmost_m'] >= max(plan['flown_nodes_m']):
            raise ValueError('no ring is flown as far out as the innermost that a kind of tile may have')
        if row['tile'] not in spec['tiles']:
            raise ValueError(f"no tile {row['tile']!r} in the design")
        if ('shades_to_m' in row) == ('to_deg' in row):
            raise ValueError('a kind of tile flies as far as the edge of a shade or up to a lean, one of the two')
        number(row.get('to_deg', 0.), 'to_deg')
    if not plan['kinds'] or 'to_deg' in plan['kinds'][-1]:
        raise ValueError('the last kind of tile flies as far as the edge of a shade')
    if len({row['tile'] for row in plan['kinds']}) < len(plan['kinds']):
        raise ValueError('each kind of tile flies a tile of its own')
    # The body itself sees the first shade, whose tiles pass the same light. Beyond it patches may differ from kind to kind.
    first = next(k for k, row in enumerate(plan['kinds']) if 'shades_to_m' in row)
    own = [spec['tiles'][row['tile']] for row in plan['kinds']]
    dims = [t['patches']['share']*t['patches']['gain'] for t in own]
    for k, row in enumerate(plan['kinds'][:-1]):
        if 'to_deg' in row and (own[k]['film'] != own[k+1]['film'] or k < first and abs(dims[k]-dims[k+1]) > 1e-9):
            raise ValueError('a kind of tile hands its shade over to one that passes the same light')
    for name, order in (('shades_to_m', 'shades further out'), ('to_deg', 'flies to a higher lean')):
        if np.any(np.diff([0., *(row[name] for row in plan['kinds'] if name in row)]) <= 0):
            raise ValueError(f'each kind of tile {order} than the one before')
    steer = Steer(plan['rolls']['slow'], plan['rolls']['fast'], plan['service_deg'])
    limit = plan['steering_limit']
    extremes = tuple(Roll(service_deg=plan['service_deg'], **{k: float(v) for k, v in steer.at(x).items()})
                     for x in (-limit, limit))
    # Each kind is shingled just enough to leave the gate and two errors where one tile's edge covers the next, which
    # depends on its frame. Against gravity a tile holds the mean of its shingle over the turn, to which the night adds a
    # quarter of what it gets steeper.
    names, tiles, settings, spacing = [row['tile'] for row in plan['kinds']], [], [], []
    apart = plan['gate_m']+2*plan['keeping_error_m']
    for k in plan['kinds']:
        side, angle = spec['tiles'][k['tile']]['side_m'], .02
        clear = side-2*spec['tiles'][k['tile']]['support']['edge_retreat_m']
        pitch, row = clear-k['overlap_along_m'], clear-k['overlap_across_m']
        if min(pitch, row) < clear/2:
            raise ValueError('the overlaps leave less than half of a tile to each row')
        for _ in range(4):
            setting = Setting(world['gm_m3_s2'], k['inmost_m'], world['star']['flux_w_m2'], pitch, row,
                              math.degrees(angle)+k['steeper_deg']/4, extremes)
            tile = size(k['tile'], spec['tiles'][k['tile']], setting)
            lap = 1-pitch/side
            angle = math.asin((apart+2*(tile.tip_half_depth_m+lap*(tile.half_depth_m-tile.tip_half_depth_m)))/pitch)
        tiles.append(tile)
        settings.append(setting)
        spacing.append((angle, pitch, row))
    pushes = [film_push(t.film, math.sqrt(t.film_area_m2)/pitch, math.sqrt(t.film_area_m2)/row)
              for t, (_, pitch, row) in zip(tiles, spacing)]
    return Case(world, plan, steer, names, tiles, settings, *(np.array(x) for x in zip(*spacing)), pushes)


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
    kinds = list(zip(case.pushes, case.loading))
    flown = fly_kinds(air, case.world['gm_m3_s2'], case.world['radius_m'], kinds, case.steer, case.plan['flown_nodes_m'],
                      case.shape(LEANS_DEG), service_deg=case.plan['service_deg'], shingle_deg=np.degrees(case.shingle),
                      by=by)
    rise = np.sum(air.star*air.pole, 1)/np.linalg.norm(air.star, axis=1)
    return flown, math.degrees(math.asin(np.abs(rise).max()))


def ringed(case, stack, side, ring, tiles=1):
    """The settings of rings of a stack, each named by its side and its place there, as often as it has tiles."""
    side, ring = (np.repeat(x, tiles) for x in (side, ring))
    kind = stack.kind[ring]
    return Rings(case.world['gm_m3_s2'], case.world['radius_m'], case.pushes, case.loading[kind]*stack.weight[side, ring],
                 np.where(side == 0, 1., -1.)*stack.lean_deg[side, ring], kind=kind, service_deg=case.plan['service_deg'],
                 shingle_deg=np.degrees(case.shingle[kind]), **case.steer.at(stack.share[side, ring]))


def company(stack):
    """The mean lean of the rings that lie about each one in the order, both sides together, degrees, (side, ring)."""
    place, at = np.linspace(-1, 1, len(stack.order)), tuple(stack.order.T)
    out = np.empty(stack.node_m.shape)
    out[at] = np.clip(legendre.Legendre.fit(place, stack.lean_deg[at], 8)(place), 0., stack.lean_deg.max())
    return out


def nights(case, stack):
    """How much steeper the shingle of every ring gets by the middle of the night, radians, (side, ring)."""
    n = len(stack.kind)
    side, ring = np.repeat([0, 1], n), np.tile(np.arange(n), 2)
    rings = ringed(case, stack, side, ring)
    rings.radius = keeping.NO_SHADOW
    some = np.unique(np.concatenate([np.linspace(0, 2*n-1, 60).astype(int), *(np.flatnonzero(np.diff(rings.kind))+i
                                                                             for i in (0, 1))]))
    case.days = case.days or sky(dict(case.world, sky=dict(case.world['sky'], days=2)), case.world['sky']['starts'][0])
    node, lean = (x[side, ring][some] for x in (stack.node_m, stack.lean_deg))
    found = steadying(case.days, rings.take(some), node, case.shape(lean))
    out = np.empty(2*n)
    for s in (0, 1):
        for k in range(len(case.tiles)):
            own, seen = (side == s) & (rings.kind == k), (side[some] == s) & (rings.kind[some] == k)
            if own.any():
                out[own] = np.interp(ring[own], ring[some][seen], found[seen])
    return out.reshape(2, n)


def lift(case, stack):
    """How far each ring's roll lifts the edges of its tiles, with those of its mirror ring on the other side, while the
    two still overlap. They part by twice their height, and overlap within a tile's diagonal of each other. Only the
    rings nearest the middle stay together long enough for it to matter."""
    u = np.linspace(0, np.pi, 181)
    apart = 2*stack.node_m.min(0)[:, None]*np.sin(np.radians(stack.lean_deg.min(0)))[:, None]*np.abs(np.cos(u))
    near = math.sqrt(2)*case.side_m[stack.kind][:, None]
    return np.max([np.where(apart < near, near*np.abs(np.sin(case.free(share, u))), 0.).max(1) for share in stack.share], 0)


def climb(case, lean_deg, kind):
    """How far the sheets of a ring and its mirror close in beyond their centres where they cross. There the tiles climb
    or sink by the eccentricity along tracks that part by twice the lean, so the sheets are out of parallel."""
    return case.side_m[kind]*case.shape(lean_deg)*np.tan(np.radians(lean_deg))


def between(case, u, radial_m, height_m, free, other, kinds, steeper_rad):
    """The least distance between the surfaces of neighbouring rings of one side, by their distance in radius and in height
    at the angle u from the sunward crossing, their rolls there, radians toward the free side, their kinds of tile and how
    much steeper the shingle of each gets by the middle of the night. Two sheets lie over each other no further across
    than the smaller one reaches."""
    near = np.min([radial_m*np.cos(roll)+height_m*np.sin(roll) for roll in (free, other)], 0)
    near = near-case.side_m[list(kinds)].min()/2*np.abs(np.sin(free-other))
    return near-sum(case.part_m(k, u, s) for k, s in zip(kinds, steeper_rad))


def room(case, lean, kind, swings, stack=None):
    """What rings of these leans need between them at the nodes. `swings` are those of the flown sample: how much a step to
    the next ring closes at each of PLACES, by lean for each kind of tile and at the joint of two kinds, how far the two
    sides part, and what share of all the closing between two leans shows where the sides change, the `sway`. Once every ring
    has flown in the order of the `stack`, they hold what each of its `steps` closes, too. The rolls and the shingle of the
    night come from the stack as it was laid before."""
    shape, n = case.shape(lean), len(lean)
    closing = np.empty((len(PLACES), n-1))
    for k in range(len(case.tiles)):
        seen, own = swings['kind'] == k, kind[:-1] == k
        if own.any():                                  # a kind that the sample has no pair of closes like the others
            seen = seen if seen.any() else ~seen
            closing[:, own] = [np.interp(lean[:-1][own], swings['lean_deg'][seen], row)
                               for row in swings['closing_m'][seen].T]
    for k, there in swings['joints'].items():
        closing[:, (kind[:-1] == k) & (kind[1:] != k)] = there[:, None]
    parting = np.interp(lean, swings['parted_deg'], swings['parting_m'])
    u, squared = PLACES[:, None, None], 1-shape*np.cos(PLACES)[:, None, None]
    steeper, free = np.radians(np.tile(case.of_kind('steeper_deg')[kind], (2, 1))), np.zeros((len(PLACES), 2, n))
    if stack:
        steeper, free = nights(case, stack), case.free(stack.share.ravel(), PLACES).T.reshape(len(PLACES), 2, n)
    # At every place round the orbit, on either side: the radial distance that leaves the frames, the gate and two errors.
    parts = case.part_m(np.broadcast_to(kind, (2, n)), u, steeper)
    level = np.minimum(free[..., 1:], free[..., :-1])
    height = case.step_m(kind)*(1-shape[1:])/squared[..., 1:]*np.abs(np.cos(u))
    smaller = np.minimum(case.side_m[kind[1:]], case.side_m[kind[:-1]])
    need = (case.clear_m()[:, None, None]+parts[..., 1:]+parts[..., :-1]+smaller/2*np.abs(np.sin(np.diff(free)))
            - height*np.sin(level))/np.cos(level)
    # An outer ring that is rounder than the inner one comes nearer to it by day, and one less round by night.
    node = stack.node_m[:, :-1] if stack else np.full((2, n-1), np.mean(case.plan['flown_nodes_m']))
    laid = lambda closes: (need+closes)*squared[..., 1:]+node*(squared[..., 1:]/squared[..., :-1]-1)
    along = laid(closing[:, None]).max((0, 1))
    part = case.clear_m(np.pi/2)/2+case.part_m(kind)+(climb(case, lean, kind)+(lift(case, stack) if stack else 0.))/2
    needs = Needs(along, part+parting/2, swings['sway']*np.concatenate(([0.], np.cumsum(closing[NODES].max(0)))))
    if 'steps' in swings:
        (s, k), (t, m) = stack.order[:-1].T, stack.order[1:].T
        own, closes = np.minimum(k, n-2), np.zeros((len(PLACES), 2, n-1))
        closes[:, s[s == t], own[s == t]] = swings['steps'][s == t].T
        crossing = part[k]+part[m]+swings['steps'][:, NODES].max(1)
        needs.steps = np.where(s == t, laid(closes).max(0)[s, own], crossing)
    return needs


def last_rings(case, stack):
    """The outermost ring of each kind of tile that flies as far as the edge of its shade."""
    return [int(np.flatnonzero(stack.kind == k)[-1]) for k in case.guards]


def passed(stack):
    """How many rings of the other side lie between each ring and the next one out of its own, (side, ring)."""
    place = np.empty(stack.node_m.shape, int)
    place[tuple(stack.order.T)] = np.arange(len(stack.order))
    return np.diff(place, axis=1)-1


def drift(case, lean, kind):
    """How much faster than the charts say each ring's plane was seen to turn past the star, deg/day of its pole."""
    out = np.zeros(np.shape(lean))
    for k, (at, seen) in enumerate(case.missed):
        out = np.where(kind == k, np.interp(lean, at, seen), out)
    return out


def lay_out(case, limit, swings, stack=None, keep=False):
    """The stack of a case, its rows closed as the star sees them, or None where none can be laid. The order comes from leans
    that both sides share. The rings are then spaced a few times more in that order, each side with the leans that its own
    radii ask for. Where the last rows of a kind clear the edge of their shade by less than the flights saw them fall back,
    and half a row more, that kind gets more of them, and the stack is laid again. A stack laid before may `keep` its
    order."""
    spare = [SPARE_ROWS]*len(case.tiles)
    for _ in range(1 if keep else 4):
        stack = _laid(case, limit, swings, stack, spare, keep)
        if stack is None:
            return None
        short = np.ceil((swings['short_m']-case.edges(stack).min(1))/case.row_m[case.guards]+.5).astype(int)
        if short.max() <= 0:
            break
        for k, more in zip(case.guards, short):
            spare[k] += max(int(more), 0)
    return stack


def _laid(case, limit, swings, stack, spare, keep):
    if not keep:
        # A ring's plane turns as its radius to the power 1.5 and as the cosine of its lean, and all of them turn alike.
        first = float(np.mean(case.plan['flown_nodes_m']))
        crossing = lambda lean: first*np.cos(np.radians(lean))**(-2/3)/(1-case.shape(lean))
        if stack is not None:
            sorted_leans, radii = np.maximum.accumulate(stack.lean_deg.mean(0)), case.sunward_m(stack).mean(0)
            crossing = lambda x: np.interp(x, sorted_leans, radii)
        for _ in range(4 if stack is None else 2):     # the leans follow from the radii and the radii from the leans
            lean, kind = case.rows(crossing, spare)
            if stack is not None and not np.array_equal(stack.kind, kind):
                old, at = stack, np.linspace(0, 1, len(lean))*(stack.node_m.shape[1]-1)
                carried = lambda x: np.stack([np.interp(at, np.arange(x.shape[1]), row) for row in x])
                stack = replace(old, kind=kind, **{name: carried(getattr(old, name)) for name in (
                    'lean_deg', 'node_m', 'share', 'weight', 'off_shape')})
            stack = lay(case.charts, lean, kind, room(case, lean, kind, swings, stack), case.plan['order'],
                        missed=drift(case, lean, kind), limit=limit, within=5e-3)
            if stack is None:
                return None
            crossing = lambda x, at=lean, r=case.sunward_m(stack).mean(0): np.interp(x, at, r)
    needs = None
    for turn in range(20):                             # until the rolls ask for the room that they were given
        lean, last = case.leans(stack, swings), needs
        needs = room(case, lean.mean(0), stack.kind, swings, stack)
        if last is not None:
            if turn > 6:                               # a ring whose roll changes sides back and forth gets room for both
                needs = needs.or_more(last)
            if needs.changed(last) < 2.:
                break
        stack = lay(case.charts, lean, stack.kind, needs, stack.order, missed=drift(case, lean, stack.kind), limit=limit)
        if stack is None:
            return None
    return stack


def sampled(stack, leans=11, changes=12):
    """Which rings are flown to judge a stack: neighbours that follow each other on one side, as (side, ring, ring), on
    either side in turn, spread over the leans of every kind of tile from its first ring to its last, and across every
    joint of two kinds on both sides; pairs that follow each other across a change of side, as (side, ring, side, ring);
    and neighbours of one side with a run of the other between them, as (side, ring, ring), the longest run among them.
    Where no ring follows another of its side, neighbours of a side stand in for the first of these, whatever lies
    between."""
    side, ring = stack.order.T
    kind, own_side, runs = stack.kind, side[1:] == side[:-1], passed(stack)
    pairs = [(int(side[m]), int(ring[m]), int(ring[m+1])) for m in np.flatnonzero(own_side)]
    pairs = pairs or [(s, k, k+1) for k in range(len(kind)-1) for s in (0, 1)]
    along = []
    for k in np.unique(kind):
        own, span = [p for p in pairs if kind[p[1]] == kind[p[2]] == k], stack.lean_deg.mean(0)[kind == k]
        for i, goal in enumerate(np.linspace(span[0], span[-1], max(2, round(leans*len(span)/len(kind))+1))):
            best = min(own, key=lambda p: abs(stack.lean_deg[p[0], p[1]]-goal)+.3*(p[0] != i % 2), default=None)
            if best and best not in along:
                along.append(best)
        along += [p for p in pairs if kind[p[1]] == k != kind[p[2]]]
    spread = lambda rows, count: [rows[i] for i in np.unique(np.linspace(0, len(rows)-1, count).astype(int))] if rows else []
    across = spread([(*map(int, stack.order[m]), *map(int, stack.order[m+1])) for m in np.flatnonzero(~own_side)], changes)
    jumps = sorted((int(runs[s, k]), int(s), int(k), int(k)+1) for s, k in np.argwhere((runs > 0) & (kind[1:] == kind[:-1])))
    return along, across, [row[1:] for row in spread(jumps[len(jumps)//2:], changes//2)]


def tight(case, stack, every, parts=8):
    """Which rings the wide flights, `every`, show to have the least room, named as `sampled` names them: of one side and of
    the two sides the pair with the smallest gap in each of so many parts of the stack, and the row across a run that opens
    the most."""
    left, one_side = np.where(np.isnan(every['left_m']), np.inf, every['left_m']), np.diff(stack.order[:, 0]) == 0
    least = lambda steps: [m[np.argmin(left[m])] for m in np.array_split(np.flatnonzero(steps), parts) if len(m)]
    along, across = ([(*map(int, stack.order[m]), *map(int, stack.order[m+1])) for m in least(steps)]
                     for steps in (one_side, ~one_side))
    laps, rows = case.of_kind('overlap_across_m'), np.argwhere(passed(stack) > 0)
    opens = every['opens_m']-(laps[stack.kind[1:]]+laps[stack.kind[:-1]])/2
    over = [max(part.tolist(), key=lambda row: opens[tuple(row)]) for part in np.array_split(rows, parts) if len(part)]
    return [(s, a, b) for s, a, _, b in along], across, [(s, k, k+1) for s, k in over]


def _planned(case, start, stack, by, names, tiles):
    """Rings of a stack, so many tiles for each, on paths they keep through the year from one start as though the world cast
    no shadow. Each ring is named by its side, its place there and the side of the ring whose company it keeps."""
    air, (side, ring, beside) = sky(case.world, start), np.array(names).T
    year, node, lean = keeping.Year(air), stack.node_m[side, ring], stack.lean_deg[side, ring]
    rings, tile, e = ringed(case, stack, side, ring, tiles), np.repeat(np.arange(len(names)), tiles), case.shape(lean)
    rings.radius = keeping.NO_SHADOW
    rings.steeper = steadying(air, rings, node[tile], e[tile])
    settled = keeping.settle(year, rings, node[tile], e[tile], ahead=np.tile(2*np.pi*np.arange(tiles)/tiles, len(names)),
                             by=by)
    near = lean+np.clip(company(stack)[beside, ring]-lean, -COMPANY_DEG, COMPANY_DEG)
    settled = keeping.gather(year, settled, tile, near[tile], share=by_lean(case.plan['together'], lean)[tile], by=by)
    q, v, *_ = (by.carry if by else carry)(air, settled.rings, *settled.state(air), keep=1)
    return year, settled, tile, keeping.Course(q, v)


class Flown:
    """Rings of a stack as they were seen through a year, named as in _planned, with what neighbours leave each other. The
    arguments a and b are the numbers of an inner and an outer ring among the names."""

    def __init__(self, case, stack, names, year, seen, steeper):
        self.case, self.stack, (side, ring, _) = case, stack, np.array(names).T
        self.where, self.side, self.ring, self.steeper = {name: i for i, name in enumerate(names)}, side, ring, steeper
        self.node, self.share, self.kind = stack.node_m[side, ring], stack.share[side, ring], stack.kind[ring]
        self.lean, self.shape = np.radians(stack.lean_deg[side, ring]), case.shape(stack.lean_deg[side, ring])
        judged = (seen.days > ENDS_DAYS) & (seen.days < year.last-ENDS_DAYS)
        # Heights count from the middle of the stack toward the ring's own side.
        own_side = np.where(side == 0, 1., -1.)[:, None, None]*np.where(np.cos(PLACES) > -1e-9, 1., -1.)[:, None]
        self.radius, self.height = seen.radius[..., judged], (own_side*seen.height)[..., judged]
        self.flow = None if seen.flow is None else seen.flow[..., judged]
        self.star_deg = np.interp(seen.days[judged], year.marks, year.height_deg)
        self.free, self.laid_m = case.free(self.share, PLACES), self.node[:, None]/(1-self.shape[:, None]*np.cos(PLACES))
        self.rises = lift(case, stack)+climb(case, stack.lean_deg.mean(0), stack.kind)
        self.across, self._tracks = ACROSS[:, None]*case.shade_m(self.radius[:, 0].max()), {}

    def closing(self, a, b):
        """The most by which the radii of two rings come nearer than they were laid, at each of PLACES, m."""
        return ((self.laid_m[b]-self.laid_m[a])[:, None]-(self.radius[b]-self.radius[a])).max(1)

    def beside(self, a, b):
        """The least that neighbours of one side leave between their sheets over the gate and both errors, m."""
        near = between(self.case, PLACES[:, None], self.radius[b]-self.radius[a], self.height[b]-self.height[a],
                       self.free[a][:, None], self.free[b][:, None], (self.kind[a], self.kind[b]),
                       (self.steeper[a], self.steeper[b]))
        return float((near-self.case.clear_m()[:, None]).min())

    def crossing(self, a, b):
        """The same for rings of the two sides, which meet at the nodes alone."""
        near = (self.radius[b]-self.radius[a])[NODES].min()-self.rises[self.ring[[a, b]]].sum()/2
        return float(near-self.case.part_m(self.kind[[a, b]]).sum()-self.case.clear_m(np.pi/2))

    def track(self, a):
        """Where the star sees a ring `self.across` to the side of the middle, by place and day: how far toward the star it
        lies there and how far above the plane that leans count from, on the curve through the nine places nearest the
        crossing. With it, by day, how much the ring's plane rises toward the star and across."""
        if a not in self._tracks:
            angle, height = np.angle(np.exp(1j*PLACES[NEAREST]))[:, None], self.height[a, NEAREST]
            flat = np.sqrt(self.radius[a, NEAREST]**2-height**2)
            x, y = flat*np.cos(angle), flat*np.sin(angle)
            share = 1/np.prod(y[:, None]-y+np.eye(len(y))[..., None], 1)/(self.across[:, None]-y)
            share /= share.sum(1, keepdims=True)
            toward = height[0]/x[0]
            aside = (height[-1]-height[-2]-toward*(x[-1]-x[-2]))/(y[-1]-y[-2])
            self._tracks[a] = *(np.einsum('pnd,nd->pd', share, values) for values in (x, height)), (toward, aside)
        return self._tracks[a]

    def row(self, a, b):
        """How far the row between neighbours of one side opens at the most, wherever across the shade, and what the swings
        add to it as laid, m, there and for some way beyond the rim. A row at the edge that has nothing to cover as laid may
        have it on a day of flight."""
        pair, rows = [a, b], self.case.row_m[self.kind[[a, b]]]
        opened, wider = (float(self.case.opened(self.across, *zip(self.track(a), self.track(b)), rows, rim_m=x).max())
                         for x in (0., RIM_M))
        return opened, wider-self.case.opened_as_laid(self.laid_m[pair, 0], self.lean[pair], rows)

    def seam(self):
        """The same for the first rows of the two sides, which meet in the middle. Seen from the first side, the other's
        first ring lies one row further in, below the middle."""
        up, down = self.where[0, 0, 0], self.where[1, 0, 1]
        x, height, (toward, aside) = self.track(down)
        below, rows = (x, -height, (-toward, -aside)), self.case.row_m[[0, 0]]
        opened = float(self.case.opened(self.across, *zip(below, self.track(up)), rows).max())
        return opened, opened-self.case.opened_as_laid(self.laid_m[[down, up], 0], self.lean[[down, up]]*[-1, 1], rows)

    def stretch(self):
        """How much further apart than it was laid each ring draws its tiles over the service arc at the most, m. They are
        spaced for their nominal speed where they cross toward the star, and have to overlap up to the first of the places
        beyond that arc."""
        serving = np.cos(PLACES) > math.cos(math.radians(self.case.plan['service_deg'])+PLACES[1]-PLACES[0])
        nominal = np.sqrt(self.case.world['gm_m3_s2']/self.node)*(1-self.shape)
        return self.case.pitch_m[self.kind]*(self.flow[:, serving].max((1, 2))/nominal-1)

    def beyond(self):
        """How far the last rings that guard each edge reach beyond it at the least, as the star stood, m, (guard, side)."""
        out = []
        for k, i in zip(self.case.guards, last_rings(self.case, self.stack)):
            for s in (0, 1):
                a, own = self.where[s, i, s], np.radians(self.star_deg)*(1 if s == 0 else -1)
                r, h = self.radius[a, 0], self.height[a, 0]
                seen = h*np.cos(own)-np.sqrt(r**2-h**2)*np.sin(own)+self.case.row_m[k]/2*np.cos(self.lean[a]-own)
                out.append((seen-self.case.shade_m(r, k)).min())
        return np.reshape(out, (-1, 2))


def plain(stack):
    """Which steps of the order lead between neighbours that differ in nothing but their place: of one side and one kind, and
    rolled to one side."""
    (s, k), (t, m) = stack.order[:-1].T, stack.order[1:].T
    return (s == t) & (stack.kind[k] == stack.kind[m]) & (stack.share[s, k]*stack.share[t, m] >= 0)


def stretches(stack):
    """The plain steps of a stack's order, an array for each stretch of them that nothing else interrupts."""
    steps = np.flatnonzero(plain(stack))
    return [x for x in np.split(steps, np.flatnonzero(np.diff(steps) > 1)+1) if len(x)]


def dealt(stack, one_in=PLAIN):
    """The steps of a stack's order that fly, and all its rows that run across others, dealt to PARTS flights in blocks, so
    that the rings of each spread over the whole stack: for every part the places in the order that steps start from, and
    (side, ring). Every step flies where the sides change, two kinds of tile meet or the roll changes sides. So do the
    first and the last of each stretch of plain steps between those, and of the rest one in `one_in`."""
    flies, rows = ~plain(stack), np.argwhere(passed(stack) > 0)
    for steps in stretches(stack):
        flies[np.concatenate([steps[::one_in], steps[-1:]])] = True
    steps = np.flatnonzero(flies)
    return [(steps[np.arange(len(steps))//BLOCK % PARTS == p], rows[p::PARTS]) for p in range(PARTS)]


def flown_together(job):
    """A part of a stack's rings through the year from one start, two tiles for each, on the paths they are planned to keep,
    with what every step of the order and every row between two of them shows, and what the patches of each do."""
    case, start, stack, by, (steps, rows) = job
    order, tup = stack.order, lambda place: tuple(int(x) for x in order[place])
    names = {tup(m+d) for m in steps for d in (0, 1)} | {(int(s), int(k)+d) for s, k in rows for d in (0, 1)}
    names |= {(s, k) for s in (0, 1) for k in (0, *last_rings(case, stack))}
    names = sorted((s, k, s) for s, k in names)
    year, settled, tile, course = _planned(case, start, stack, by, names, 2)
    f = Flown(case, stack, names, year, keeping.Field(year, course, tile, PLACES, flow=False), settled.rings.steeper[::2])
    out = dict(steps=steps, left_m=np.empty(len(steps)), closing_m=np.empty((len(steps), len(PLACES))), rows=[],
               names=[name[:2] for name in names], seam=f.seam(), beyond_m=f.beyond())
    for i, m in enumerate(steps):
        (s, k), (t, n) = tup(m), tup(m+1)
        a, b = f.where[s, k, s], f.where[t, n, t]
        out['closing_m'][i] = f.closing(a, b)
        out['left_m'][i] = f.beside(a, b) if s == t else f.crossing(a, b)
        if s == t:
            out['rows'].append((s, k, *f.row(a, b)))
    out['rows'] += [(int(s), int(k), *f.row(f.where[s, k, s], f.where[s, k+1, s])) for s, k in rows]
    patches = np.abs(settled.with_shadow(year, case.world['radius_m']).patches).max((0, 2))
    size = 1/(2/np.linalg.norm(course.q, axis=1)-np.sum(course.v**2, 1)/settled.rings.gm)
    widens = np.polyfit(np.arange(len(size))*year.sky.step/keeping.DAY, size, 1)[0]
    return dict(out, patches=patches.reshape(-1, 2).max(1), widens_m=widens.reshape(-1, 2).mean(1))


def flown_widely(case, stack, by, in_parts, one_in=PLAIN):
    """What the steps of a stack's order, its rows and its rings show through all years, the worst of the years for each and
    nothing, NaN, for those that `dealt` leaves out. What these close and swing is filled in from the ones that flew before
    and after them in the same stretch: a step's closing lies between theirs, and a row takes the larger swing, since near
    the rim of the shade a row that never has anything to cover may follow one that opens wide."""
    starts, n, nothing = case.world['sky']['starts'], len(stack.kind), lambda *shape: np.full(shape, np.nan)
    seen = list(in_parts(flown_together, [(case, s, stack, by, part) for s in starts for part in dealt(stack, one_in)]))
    out = dict(left_m=nothing(2*n-1), closing_m=nothing(2*n-1, len(PLACES)), opens_m=nothing(2, n-1),
               swings_m=nothing(2, n-1), patches=nothing(2, n), seam=np.max([x['seam'] for x in seen], 0),
               beyond_m=np.min([x['beyond_m'] for x in seen], 0))
    widens, count = np.zeros((2, n)), np.zeros((2, n))
    for x in seen:
        out['left_m'][x['steps']] = np.fmin(out['left_m'][x['steps']], x['left_m'])
        out['closing_m'][x['steps']] = np.fmax(out['closing_m'][x['steps']], x['closing_m'])
        side, ring, opens, swings = np.array(x['rows']).T
        at = side.astype(int), ring.astype(int)
        for name, x_there in (('opens_m', opens), ('swings_m', swings)):
            out[name][at] = np.fmax(out[name][at], x_there)
        at = tuple(np.array(x['names']).T)
        out['patches'][at] = np.fmax(out['patches'][at], x['patches'])
        widens[at] += x['widens_m']
        count[at] += 1
    side, ring = stack.order[:-1].T
    for steps in stretches(stack):
        told = steps[~np.isnan(out['left_m'][steps])]
        if len(told):
            out['closing_m'][steps] = np.stack([np.interp(steps, told, x) for x in out['closing_m'][told].T], 1)
            after, swings = np.searchsorted(told, steps), out['swings_m'][side[told], ring[told]]
            before = np.where(np.isin(steps, told), after, np.maximum(after-1, 0))
            out['swings_m'][side[steps], ring[steps]] = np.maximum(swings[before], swings[np.minimum(after, len(told)-1)])
    return dict(out, widens_m=np.divide(widens, count, out=nothing(2, n), where=count > 0))


def _steered(case, start, stack, by, names):
    """Rings of a stack steered through the year from one start, named as in _planned, and then tiles with the design's flaws
    held to the same paths."""
    plan, flight = case.plan, by.carry if by else carry
    year, settled, tile, course = _planned(case, start, stack, by, names, TILES)
    side, ring, _ = np.array(names).T
    turned, real = case.turned(stack.kind[ring], stack.share[side, ring]), settled.with_shadow(year, case.world['radius_m'])
    most = np.repeat(1-turned, TILES)
    # Left to themselves in the real light, the tiles show how their planes drift with the rolls as laid.
    free = flight(year.sky, real, *settled.state(year.sky), keep=keeping.EVERY)
    drifts = np.degrees(year.drift(year.mean_orbits(real.gm, real.side, *free[:2])[4])).reshape(-1, TILES).mean(1)
    path = keeping.steer(year, real, course, keeping.LIGHT_HAND, by=by, most_patches=most)
    one = np.arange(0, len(tile), TILES)               # of each ring, once too heavy and once too light
    pick, flaw = np.concatenate([one, one]), np.repeat([1., -1.], len(one))*plan['flaws']['heavier']
    kept = keeping.steer(year, real.take(pick), path.course.take(pick), keeping.FIRM_HAND, by=by, heavier=flaw,
                         uneven=plan['flaws']['uneven'], most_patches=most[pick], seed=1)
    flown = Flown(case, stack, names, year, keeping.Field(year, path.course, tile, PLACES), real.steeper[one])
    return flown, SimpleNamespace(drifts=drifts, turned=turned, kept=kept, planned=path.patches[one],
                                  left_m=settled.left_m.max(0)[one])


def flown_as_steered(job):
    """A sample of a stack's rings through the year from one start, steered as they would be, with what the flights show:
    how near neighbours come, how far a ring and its mirror ring part, how far rows open, how far the last rows reach, how
    far a ring stretches, and how well flawed tiles hold their places. The job may name pairs that fly `also`."""
    case, start, stack, by, *also = job
    along, across, over = sampled(stack)
    for rows, more in zip((along, across, over), also[0] if also else ()):
        rows += [row for row in more if row not in rows]
    # A mirror ring swings with the company of the ring it is held against, as the next one out would.
    names = {(s, k, s) for s, a, b in along+over for k in (a, b)} | {(1-s, a, s) for s, a, _ in along}
    names |= {(s, k, s) for pair in across for s, k in (pair[:2], pair[2:])}
    names |= {(s, k, s) for s in (0, 1) for k in (0, *last_rings(case, stack))}
    f, more = _steered(case, start, stack, by, sorted(names))
    out, where = dict(along=[], across=[], over=[], closing_m=[], parting_m=[], drift_deg_per_day=[]), f.where
    for s, first, second in along:
        a, b, c = where[s, first, s], where[s, second, s], where[1-s, first, s]
        apart = f.radius[c]-f.radius[a]-(f.laid_m[c]-f.laid_m[a])[:, None]
        out['closing_m'].append(f.closing(a, b))
        out['parting_m'].append(np.abs(apart)[NODES].max())
        out['drift_deg_per_day'].append((more.drifts[a]+more.drifts[c])/2)
        out['along'].append((s, first, second, f.beside(a, b), f.row(a, b)[0]))
    for s, first, second in over:
        out['over'].append((s, first, second, int(passed(stack)[s, first]), *f.row(where[s, first, s], where[s, second, s])))
    for s, k, t, m in across:
        a, b = where[s, k, s], where[t, m, t]
        out['across'].append((s, k, t, m, f.crossing(a, b), float(f.closing(a, b)[NODES].max())))
    worst, kept, beyond = lambda x: np.asarray(x).reshape(2, -1).max(0), more.kept, f.beyond()
    edge = np.tile(case.side_m[f.kind], 2)/2*(np.radians(kept.roll_added_deg)+np.radians(kept.shingle_added_deg))
    out.update({k: np.array(out[k]) for k in ('closing_m', 'parting_m', 'drift_deg_per_day')}, side=f.side, ring=f.ring,
               kind=f.kind, lean_deg=np.degrees([f.lean[where[s, a, s]] for s, a, _ in along]),
               ring_lean_deg=np.degrees(f.lean), seam=f.seam(), beyond_m=beyond, short_m=case.edges(stack)-beyond,
               stretch_m=f.stretch(), steeper_deg=np.degrees(f.steeper), planned_patches=more.planned,
               patches=worst(kept.patches), turned=more.turned, at_crossings_m=worst(kept.at_crossings_m+edge),
               off_path_m=worst(kept.in_radius_m+edge), across_m=worst(kept.across_m), along_m=worst(kept.along_m),
               slow_motion_left_m=more.left_m)
    return out


def glow(case, stack):
    """The heat the tiles send to the world, W/m2 over the whole of it, its day and its night side."""
    u = 2*np.pi*(np.arange(360)+.5)/360-np.pi
    grid, total = np.linspace(-1, 1, GRID), np.zeros(2)
    inward, body = case.plan['heat_inward_share'], case.world['radius_m']
    parts = [part for k in np.unique(stack.kind) for own in [np.flatnonzero(stack.kind == k)]
             for part in np.array_split(own, math.ceil(24*len(own)/len(stack.kind)))]
    for part in parts:
        k = part[len(part)//2]
        tilt, kind, node = stack.lean_deg[:, k].mean(), stack.kind[k], stack.node_m[:, k].mean()
        lean, r = math.radians(tilt), node/(1-case.shape(tilt)*np.cos(u))
        chi = np.where(np.cos(u) > 0, 1., -1.)*case.free(stack.share[:, k].mean(), u)[0]
        normal = np.stack([np.cos(chi), 0*u, -np.sin(chi)], -1)
        star = np.stack([np.cos(u)*math.cos(lean), -np.sin(u)*math.cos(lean), 0*u+math.sin(lean)], -1)
        dark = (star[:, 0] < 0) & (r*np.sqrt(1-star[:, 0]**2) < body)
        taken = np.interp(np.cos(u), grid, case.pushes[kind][1])
        heat = taken*case.world['star']['flux_w_m2']*np.abs(np.sum(normal*star, -1))*~dark
        time = r**2/np.sum(r**2)
        inner, outer = landing(body, r, -normal, star), landing(body, r, normal, star)
        area = 2*len(part)*tiles_in(case, node, tilt, kind)*case.tiles[kind].film_area_m2      # both sides' rings
        for side in (0, 1):
            total[side] += area*float(time@(heat*(inward*inner[side]+(1-inward)*outer[side])))
    half = 2*math.pi*body**2
    return dict(whole=float(total.sum()/(2*half)), day=float(total[0]/half), night=float(total[1]/half))


def tiles_in(case, node_m, lean_deg, kind):
    """Tiles of one ring. They follow each other at equal times, a pitch apart where they cross toward the star."""
    e = case.shape(lean_deg)
    return 2*np.pi*node_m/(1-e**2)*np.sqrt((1-e)/(1+e))/case.pitch_m[kind]


def check(what, needs, has, unit, note=''):
    """One comparison: `needs` has to stay at or below `has`."""
    return dict(what=what, needs=float(needs), has=float(has), unit=unit, note=note,
                holds=bool(needs <= has+1e-6*abs(has)))


def tightest(what, needs, has, unit, note=lambda i: ''):
    """Of many comparisons, the one that comes nearest to its limit. `note` names it by its place."""
    needs, has = np.broadcast_arrays(np.asarray(needs, float), np.asarray(has, float))
    i = int(np.argmax(needs/has))
    return check(what, needs[i], has[i], unit, note(i))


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
    With `looks` at 0 it stops at the charts' answer, for a stack laid with swings that are only guessed; otherwise that is
    how often the sample flies. Before each of these but the last the rings are ordered anew by the swings that were seen,
    and before the last the stack flies widely until each gap and row has the room that its own rings ask for, with
    `all_rings` all of it and otherwise as `dealt` has it. The rings are flown `by` compiled code where it is given
    (array_flights.Flights), those that are set by metres always in double precision on the processor. With two workers or
    more, a script that calls this keeps its own work behind `if __name__ == '__main__'`, since each worker reads the
    script again."""
    try:
        case = read(spec)
    except TileFails as error:
        failed = check('every tile carries its loads', 1., 0., 'share', str(error))
        return dict(schema=REPORT, id=spec['id'], tiles={}, checks=[failed], open=list(OPEN), closes=False)
    starts, by = len(case.world['sky']['starts']), settings.get('by')
    workers = min(workers or max(1, min(4, (os.cpu_count() or 2)//3)), starts)
    if workers < 2:
        return _evaluate(spec['id'], case, map, map, **settings)
    # A server started afresh forks the workers. A process that has flown rings by compiled code, on threads or on the
    # graphics processor, cannot safely fork ones that do the same. The wide flights come in many parts, one thread each.
    afresh, threads = get_context('forkserver'), workers*(by.threads if by else 1)
    with ProcessPoolExecutor(workers, afresh) as pool, ProcessPoolExecutor(threads, afresh) as wide:
        return _evaluate(spec['id'], case, pool.map, wide.map, **settings)


def guessed_swings(case):
    """What the flights of Open Moon stacks of 14 km tiles showed, for a first look at another: how much a row further out
    closes on the ring inside it, at each of PLACES, and how far the sides part, by lean, both for rings that are made to
    swing alike and for rings that keep their own swing. They grow with the shape, and closing with the tiles' size."""
    lean = np.array([0., 2., 4., 6., 8., 10., 12., 14., 16., 18., 20., 22., 24., 25.5])
    alike, own = np.array([[130, 85, 65, 80, 100, 120, 160, 195, 215, 230, 260, 290, 325, 345],
                           [85, 65, 65, 90, 140, 190, 235, 285, 330, 375, 420, 465, 505, 535]], float)
    parted, by_itself = np.array([[200, 650, 1400, 2600, 4600, 5600, 5700, 5850, 6000, 6100, 6600, 7100, 7600, 8000],
                                  [850, 700, 1600, 4150, 5900, 7700, 8100, 7300, 6800, 7500, 7500, 8100, 8800, 9200]], float)
    together, larger = by_lean(case.plan['together'], lean), case.shape(lean)/.046
    round_it = np.interp(np.degrees(PLACES), np.arange(0, 361, 45), [.8, .9, 1., 1., .5, .9, .9, .8, .8])
    closing = larger*(together*alike+(1-together)*own)
    kinds = np.arange(len(case.tiles))
    guards = np.degrees([math.asin(min(case.plan['kinds'][k]['shades_to_m']/np.mean(case.plan['flown_nodes_m']), 1.))
                         for k in case.guards])
    return dict(lean_deg=np.tile(lean, len(kinds)), kind=np.repeat(kinds, len(lean)),
                closing_m=MARGIN*np.concatenate([closing*row/12320 for row in case.row_m])[:, None]*round_it+SPARE_M,
                joints={int(k): MARGIN*600*round_it+SPARE_M for k in kinds[:-1]},
                opening=np.array([[1., 10., 30., 140.], [700., 1200., 6500., 12000.]]), seam_m=1500.,
                short_m=np.interp(guards+case.tilt_deg, [0., 11., 27.], [0., 15e3, 80e3]), sway=.5, parted_deg=lean,
                parting_m=MARGIN*larger*(together*parted+(1-together)*by_itself)+SPARE_M)


def wider(seen, margin=MARGIN):
    """What was seen, moved to the careful side by the margin's share of its size: more of what takes room, and less of what
    gives it, which stands below zero."""
    return seen+(margin-1)*np.abs(seen)


def seen_swings(case, stack, looks):
    """The widest swings of several years, with the margins that a stack is laid for."""
    kinds = np.array([[stack.kind[a], stack.kind[b]] for _, a, b in (row[:3] for row in looks[0]['along'])])
    lean, one = looks[0]['lean_deg'], kinds[:, 0] == kinds[:, 1]
    closing, parting = (np.max([x[k] for x in looks], 0) for k in ('closing_m', 'parting_m'))
    order = np.argsort(lean)

    def swings(margin, spare):
        more, apart = wider(closing, margin)+spare, wider(parting, margin)+spare
        joints = {int(k): more[~one & (kinds[:, 0] == k)].max(0) for k in np.unique(kinds[~one, 0])}    # of either side
        return dict(lean_deg=lean[one], closing_m=more[one], kind=kinds[one, 0], parted_deg=lean[order], sway=1.,
                    joints=joints, parting_m=apart[order])

    # Where the sides change, beside their parting, two rings that stand many leans apart: how much of the sum of all the
    # closing between those leans they show.
    bare, leans = swings(1., 0.), stack.lean_deg.mean(0)
    summed, apart = room(case, leans, stack.kind, bare, stack).swing, np.interp(leans, bare['parted_deg'], bare['parting_m'])
    sway = [(row[5]-(apart[row[1]]+apart[row[3]])/2)/max(abs(summed[row[1]]-summed[row[3]]), LEAST_SUM_M)
            for x in looks for row in x['across']]
    over = np.array(sorted((row[3], wider(max(x['over'][i][5] for x in looks), WIDE_MARGIN)+SPARE_M)
                           for i, row in enumerate(looks[0]['over'])))
    return dict(swings(MARGIN, SPARE_M), sway=float(np.clip(wider(max(sway, default=0.), WIDE_MARGIN)+.1, 0., 1.)),
                opening=np.maximum.accumulate(over.T, 1) if len(over) else np.zeros((2, 1)),
                seam_m=wider(max(x['seam'][1] for x in looks))+SPARE_M,
                short_m=wider(np.max([x['short_m'].max(1) for x in looks], 0)))


def seen_drift(case, stack, looks):
    """The drift beside the charts' of every kind's rings by lean, as `drift` takes it, from what was known when they were
    laid and what the years flown since then show together. The Moon's planes swing round in 18.6 years, and a year sees a
    part of that as drift. A ring and its mirror ring see it with opposite signs, which their mean leaves out."""
    side, first = np.array([row[:2] for row in looks[0]['along']]).T
    lean, kind = stack.lean_deg[side, first], stack.kind[first]
    now, out = drift(case, lean, kind)+np.mean([x['drift_deg_per_day'] for x in looks], 0), []
    for k in range(len(case.tiles)):
        own = np.flatnonzero(kind == k)
        own = own[np.argsort(lean[own])]
        out.append((np.concatenate([[0.], lean[own]]), np.concatenate([[0.], now[own]])))
    return out


def asked(case, stack, every, errors_m, before):
    """The swings that a stack in the same order is laid for once its rings have flown: by how much each step closes and each
    row opens, with the margins, and rows with the overlap that they have for it. Steps get what steering takes besides.
    Nothing asks for less than `before`."""
    run, laps = passed(stack) > 0, case.of_kind('overlap_across_m')
    lap = (laps[stack.kind[1:]]+laps[stack.kind[:-1]])/2
    spare = lambda swings, margin, lap: np.maximum(wider(swings, margin)+SPARE_M+2*errors_m-lap, 0.)
    side, lean = stack.order[:, 0], stack.lean_deg[tuple(stack.order.T)]
    jumps = (np.diff(side) != 0) & (np.abs(np.diff(lean)) > JUMP_DEG)
    margins = np.where(jumps, WIDE_MARGIN, MARGIN)[:, None]
    out = dict(steps=wider(every['closing_m'], margins)+SPARE_M+STEERED_M,
               rows=spare(every['swings_m'], np.where(run, WIDE_MARGIN, MARGIN), lap),
               seam_m=float(spare(every['seam'][1], MARGIN, laps[0])))
    return {k: np.maximum(x, before[k]) if 'steps' in before else x for k, x in out.items()}


def stands(case, stack, every, errors_m):
    """Whether every gap of a stack that flew leaves what steering takes, and every row and every edge holds."""
    laps = case.of_kind('overlap_across_m')
    lap = (laps[stack.kind[1:]]+laps[stack.kind[:-1]])/2-2*errors_m
    return bool(np.nanmin(every['left_m']) >= STEERED_M and not (every['opens_m'] > lap).any()
                and every['beyond_m'].min() >= 0 and every['seam'][0] <= laps[0]-2*errors_m)


def _evaluate(name, case, side_by_side, in_parts, *, looks=4, by=None, all_rings=False):
    plan, starts, limit = case.plan, case.world['sky']['starts'], case.plan['steering_limit']
    # Charts can be flown in single precision and on the graphics processor. Tiles that steer themselves are set by metres.
    steered_by = by if by is None or (by.device, by.real_bytes) == ('cpu', 8) else Flights('cpu', threads=by.threads)
    flights, rises = zip(*side_by_side(_fly, [(case, s, by) for s in starts]))
    case.missed, case.star_rise_deg = [(np.array([0.]), np.array([0.])) for _ in case.tiles], max(rises)
    case.charts = charts(flights, [row['inmost_m'] for row in plan['kinds']], case.weights)
    tiles = {t.name: dict(
        loading_g_m2=1e3*t.loading_kg_m2, parts_g_m2={k: 1e3*v/t.film_area_m2 for k, v in t.mass_kg.items()},
        shingle_deg=math.degrees(angle), half_depth_m=t.half_depth_m, tip_half_depth_m=t.tip_half_depth_m, effort=t.effort,
        loads={k: v for k, v in t.loads.items() if k != 'support'}, assumed=t.assumed)
        for t, angle in zip(case.tiles, case.shingle)}
    thinnest = min(t.loads['thinnest_wall_over_radius'] for t in case.tiles)
    untested = [f'tubes with walls of 1/{1/thinnest:.0f} of their radius, where the tests behind their rule reach 1/1500']
    left_open = [*OPEN, *(untested if thinnest < 1/1500 else [])]
    report = dict(schema=REPORT, id=name, tiles=tiles, flown_by=asdict(by) if by else 'numpy', looks=looks,
                  chart_miss_deg_per_day=[c.miss for c in case.charts], open=left_open)
    checks, swings, stack, seen, every = _tile_checks(case), guessed_swings(case), None, [], None
    # Past its limit a stack is laid all the same, and the report says how far.
    lays = lambda keep=False: lay_out(case, limit, swings, stack, keep) or lay_out(case, BEYOND, swings, stack, keep)
    sample = lambda *also: list(side_by_side(flown_as_steered, [(case, s, stack, steered_by, *also) for s in starts]))
    failed = check('steering that holds every ring', BEYOND, limit, 'share', 'no order of the rings fits')
    for look in range(max(looks, 1)):
        laid = lays()
        if laid is None:
            return dict(report, checks=[*checks, failed], closes=False)
        stack = laid
        if look < looks-1:
            seen = sample()
            case.missed, swings = seen_drift(case, stack, seen), seen_swings(case, stack, seen)
    for turn in range(ROUNDS if looks else 0):         # the order stands
        one_in = 1 if all_rings and turn else PLAIN
        every = flown_widely(case, stack, steered_by and Flights('cpu', threads=1), in_parts, one_in)
        errors = max((f['across_m'].max() for f in seen), default=plan['keeping_error_m'])
        if turn and stands(case, stack, every, errors) or turn == ROUNDS-1:
            break
        swings = dict(swings, **asked(case, stack, every, errors, swings))
        laid = lays(keep=True)
        if laid is None:
            return dict(report, checks=[*checks, failed], closes=False)
        stack = laid
    if looks:                                          # the last judges the stack, with the pairs that have the least room
        seen = sample(tight(case, stack, every))
        case.missed = seen_drift(case, stack, seen)
    steeper = np.degrees(nights(case, stack))
    lean, kinds, node = stack.lean_deg, stack.kind, stack.node_m
    checks += [check('steering that holds every ring', stack.steering_share, limit, 'share', 'of the full rolls'),
               tightest('how much steeper the shingle gets by night', steeper.max(0), case.of_kind('steeper_deg')[kinds],
                        'deg', lambda i: f'by the {case.names[kinds[i]]} tiles at a lean of {lean[:, i].mean():.1f}'),
               check('lean of the outermost rings', stack.lean_deg.max(), min(c.widest for c in case.charts), 'deg',
                     'the charts were flown no further')]
    if looks:
        checks += _flown_checks(case, stack, seen, every)
        needed = max(np.abs(held(case.charts, lean, stack.kind, node, drift(case, lean, stack.kind))[0]).max()
                     for lean, node in zip(stack.lean_deg, stack.node_m))
        checks.append(check('the same by the drift that was flown', needed, limit, 'share',
                            f'{2*len(seen[0]["along"])} rings through {len(starts)} years'))
    else:
        checks.append(_edge_check(case, stack, case.edges(stack)))
    area, loading = np.array([t.film_area_m2 for t in case.tiles])[kinds], case.loading[kinds]*stack.weight
    ballast = loading-np.array([t.loading_kg_m2-t.mass_kg['ballast']/t.film_area_m2 for t in case.tiles])[kinds]
    count, of = tiles_in(case, node, lean, kinds), [kinds == k for k in range(len(case.tiles))]
    mass = count*loading*area
    spread = np.linspace(0, len(kinds)-1, 13).astype(int)
    runs = np.diff(np.concatenate([[0], np.flatnonzero(np.diff(stack.order[:, 0]))+1, [len(stack.order)]]))
    report.update(stack=dict(
        rings=2*len(kinds), order=plan['order'], changes_of_side=stack.changes, star_rise_deg=case.star_rise_deg,
        kinds=[dict(tile=name, rings=2*int(own.sum()), pitch_m=float(pitch), row_m=float(row),
                    leans_deg=[float(f(lean[:, own])) for f in (np.min, np.max)] if own.any() else None,
                    tiles_million=float(count[:, own].sum()/1e6), mass_Gt=float(mass[:, own].sum()/1e12),
                    ballast_Gt=float((count*ballast*area)[:, own].sum()/1e12))
               for name, own, pitch, row in zip(case.names, of, case.pitch_m, case.row_m)],
        tiles_million=float(count.sum()/1e6), mass_Gt=float(mass.sum()/1e12),
        ballast_g_m2=(1e3*ballast[:, spread]).tolist(), shape=case.shape(lean[:, spread]).tolist(),
        node_km=[float(node.min()/1e3), float(node.max()/1e3)], longest_run=int(runs.max()),
        lean_deg=lean[:, spread].tolist(), tile=[case.names[k] for k in kinds[spread]],
        nodes_km=(node[:, spread]/1e3).tolist(), steering=stack.share[:, spread].tolist(),
        steeper_deg=steeper[:, spread].tolist(), off_shape=stack.off_shape[:, spread].tolist(),
        swings={k: {str(j): x.tolist() for j, x in v.items()} if isinstance(v, dict) else np.asarray(v).tolist()
                for k, v in swings.items()}),
        flown=[dict(start=s, **{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in f.items()})
               for s, f in zip(starts, seen)])
    if every:
        told = lambda x: [told(y) for y in x] if np.ndim(x) else None if np.isnan(x) else float(x)
        report['flown_widely'] = dict(order=stack.order.tolist(), rings=int(np.sum(~np.isnan(every['patches']))), **{
            k: told(every[name]) for k, name in dict(
                least_gap_over_the_errors_m='left_m', row_opens_m='opens_m', patches='patches', widens_m_per_day='widens_m',
                last_rows_beyond_the_edge_m='beyond_m').items()})
    if 'heat_inward_share' in plan:
        report['glow_w_m2'] = glow(case, stack)
    return dict(report, checks=checks, closes=looks > 0 and all(c['holds'] for c in checks))


def _edge_check(case, stack, beyond):
    """How far the last rows reach, by what they reach `beyond` the edges that kinds of tile guard, m, (guard, side)."""
    g, s = np.unravel_index(np.argmin(beyond), beyond.shape)
    k, i = case.guards[g], last_rings(case, stack)[g]
    edge = float(case.shade_m(case.sunward_m(stack)[s, i], k))
    return check('edge of the shade that the rows reach', edge/1e3, (edge+beyond[g, s])/1e3, 'km',
                 f'by the {case.names[k]} tiles, {beyond[g, s]/1e3:.1f} km beyond it at the least')


def _flown_checks(case, stack, seen, every):
    """What the wide flights, `every`, and those of the sample through all the years say of the stack."""
    plan, gate, lean = case.plan, case.plan['gate_m'], stack.lean_deg
    side, ring = stack.order.T
    same, count = side[1:] == side[:-1], f'{np.sum(~np.isnan(every["patches"]))} of {len(side)} rings, {len(seen)} years'
    out = []
    for what, steps, name in (('gap between neighbours of one side', same, 'along'),
                              ('gap between the two sides', ~same, 'across')):
        place = [m for m in np.argsort(every['left_m']) if steps[m] and not np.isnan(every['left_m'][m])][:1]
        at = lambda m: f'{lean[side[m], ring[m]]:.1f}'
        found = [(every['left_m'][m], f'leans of {at(m)} and {at(m+1)}') for m in place]
        found += [(row[-2], 'the sample, which meets the shadow and steers') for f in seen for row in f[name] if steps.any()]
        if found:
            least, where = min(found)
            out.append(check(what, gate, gate+least, 'm', f'the least that two keeping errors leave: {where}; {count}'))
    # Rows overlap by the mean of their two kinds' overlaps, and the first rows of the two sides by that of the first kind.
    lap, errors = case.of_kind('overlap_across_m'), 2*max(f['across_m'].max() for f in seen)
    laps = (lap[stack.kind[1:]]+lap[stack.kind[:-1]])/2
    pairs = [(every['opens_m'][s, k], laps[k], f'at a lean of {lean[s, k]:.1f}')
             for s, k in np.argwhere(~np.isnan(every['opens_m']))]
    pairs += [(row[4], laps[row[1]], f'at a lean of {lean[row[:2]]:.1f}') for f in seen for row in f['along']+f['over']]
    pairs += [(f['seam'][0], lap[0], 'between the first of the two sides') for f in [every, *seen]]
    opens, laps, where = zip(*pairs)
    out.append(tightest('how far the rows open', np.array(opens)+errors, laps, 'm', lambda i: (
        f'as the star sees them, {where[i]}: {opens[i]:.0f} m, and {errors:.0f} m of two errors; {count}')))
    out.append(_edge_check(case, stack, np.min([f['beyond_m'] for f in [every, *seen]], 0)))
    stretch, errors = np.broadcast_arrays(*(np.max([f[name] for f in seen], 0) for name in ('stretch_m', 'along_m')))
    kinds, laps = seen[0]['kind'], case.of_kind('overlap_along_m')
    out.append(tightest("how far a ring's own tiles part along it", stretch+2*errors, laps[kinds], 'm', lambda i: (
        f'{stretch[i]:.0f} m as a ring of {case.names[kinds[i]]} tiles stretches over the service arc, and '
        f'{2*errors[i]:.0f} m of two errors')))
    flaws = (f"{100*plan['flaws']['heavier']:g}% too heavy or too light and pushed unevenly by "
             f"{100*plan['flaws']['uneven']:g}% for {keeping.GUST_H:g} hours at a time")
    for what, name, limit in (('how far a flawed tile strays', 'off_path_m', 'keeping_error_m'),
                              ('the same where rings cross', 'at_crossings_m', 'crossing_error_m')):
        out.append(check(what, max(f[name].max() for f in seen), plan[limit], 'm', flaws))
    # A ring's patches follow its plan and turn its tiles, and flawed tiles and the shadow take what the sample shows beside
    # the plans of its own rings, the most for each kind.
    turned = case.turned(np.tile(stack.kind, 2), stack.share.ravel()).reshape(2, -1)
    for k, t in enumerate(case.tiles):
        own, planned = np.flatnonzero(stack.kind == k), every['patches']
        beside = np.concatenate([(f['patches']-planned[f['side'], f['ring']])[f['kind'] == k] for f in seen])
        beside = max(np.max(beside[~np.isnan(beside)], initial=0.), 0.)
        most, s, i = max((turned[s, i]+planned[s, i], s, i) for s in (0, 1) for i in own if not np.isnan(planned[s, i]))
        out.append(check(f'{t.name}: patches turn it and keep its path', most+beside, 1., 'share',
                         f'{turned[s, i]:.2f} to turn it, {planned[s, i]:.2f} to keep its path at a lean of '
                         f'{lean[s, i]:.1f}, {beside:.2f} for flaws and the shadow'))
    widens = [max(own[~np.isnan(own)], key=abs) for own in (every['widens_m'][:, stack.kind == k]
                                                            for k in range(len(case.tiles)))]
    out.append(tightest('how fast an orbit widens or shrinks', np.abs(widens), WIDENS_M, 'm/day', lambda i: (
        f'one of {case.names[i]} tiles, by {widens[i]:.1f} on the mean of the years; patches leave alone what rings share')))
    return out


def table(report):
    """The report in plain lines."""
    laid_only = not report.get('looks', 1) and all(c['holds'] for c in report['checks'])
    verdict = 'every check holds' if report['closes'] else 'laid by its charts, and nothing flown' if laid_only else 'fails'
    lines = [f"{report['id']}: {verdict}", '']
    for name, t in report['tiles'].items():
        parts = ', '.join(f'{k} {v:.1f}' for k, v in t['parts_g_m2'].items())
        lines.append(f"{name}: {t['loading_g_m2']:.1f} g/m2 ({parts})")
    if 'stack' in report:
        s = report['stack']
        lines.append(f"{s['rings']} rings of {s['tiles_million']:.1f} million tiles, {s['mass_Gt']:.0f} Gt, the side "
                     f"changing {s['changes_of_side']} times")
        for k in (k for k in s['kinds'] if k['rings']):
            low, high = k['leans_deg']
            lines.append(f"  {k['tile']}: leans of {low:.1f} to {high:.1f} deg, {k['rings']} rings, "
                         f"{k['tiles_million']:.1f} million tiles, {k['mass_Gt']:.0f} Gt, "
                         f"of it ballast {k['ballast_Gt']:.0f}")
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
    p.add_argument('--looks', type=int, default=4, help='times the sample is flown, the stack laid anew before each')
    p.add_argument('--flights', choices=('numpy', 'cpu', 'gpu'), default='numpy',
                   help='what flies the rings: NumPy, compiled code on the processor, or the graphics processor for the '
                        'charts and the processor for the tiles that steer themselves')
    p.add_argument('--threads', type=int, default=1, help='threads of each worker, for compiled flights')
    p.add_argument('--all-rings', action='store_true', help='let every ring of the finished stack fly, where otherwise '
                   'those do that differ from their neighbours and a part of the others')
    args = p.parse_args(argv)
    if args.out and args.out.exists():
        p.error(f'{args.out} is there already')
    try:
        by = {'numpy': lambda: None, 'cpu': lambda: Flights('cpu', threads=args.threads),
              'gpu': lambda: Flights('gpu', 4, args.threads)}
        report = evaluate(json.loads(args.design.read_text()), workers=args.workers, looks=args.looks,
                          by=by[args.flights](), all_rings=args.all_rings)
        if args.out:
            with args.out.open('x') as out:
                out.write(json.dumps(report, indent=1)+'\n')
    except (ValueError, KeyError, TypeError, OSError, CannotFly) as error:
        p.error(str(error))
    print(table(report))
    return 0 if report['closes'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
