"""Check a whole array from its tiles' parts: what closes, what fails and what stays open.

    PYTHONPATH=lab:python python -m worldlab.array_design lab/arrays/open_moon_design.json --flights cpu

A design names its world, its kinds of tile (array_tile) and the stack they form. The command sizes each tile for the
rolls the stack allows it, flies a year of its rings from each stated start date (array_dynamics), and lays the rings in
an order that gives each the room its neighbours take (array_stack). Then it flies a sample of the rings through each of
those years as they would be steered (array_keeping), lays the stack again with the swings it sees, and flies the sample
once more. What each part needs is compared with what it has. The command returns 0 when every check holds and 1 when one
fails.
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

from . import array_keeping as keeping
from .array_dynamics import Rings, Sky, carry, steadying
from .array_energy import fields, number
from .array_film import GRID, film_push
from .array_flights import CannotFly, Flights
from .array_rings import landing
from .array_roll import Roll, free_roll, turning
from .array_stack import ORDERS, Needs, Steer, bands, charts, fly_kinds, follow, lay, reach, rows
from .array_tile import Setting, TileFails, brightness, size

OPEN = ('light and infrared of the world returned by the films, and starlight they redirect',
        'wrinkles, joints, unfolding, heat bending and vibration of the sheet and its frame',
        'ageing of the films, the carrier and the patches', 'a failed tile loose in the stack',
        'how a tile knows its place among its neighbours to a few metres',
        'the pull and the shadow of each single neighbour', 'many years on end, which six separate years stand for')
STACK_NUMBERS = ('shape', 'swing_deg', 'overlap_along_m', 'overlap_across_m', 'joint_overlap_m', 'steeper_deg',
                 'keeping_error_m', 'crossing_error_m', 'gate_m', 'service_deg', 'steering_limit')
REPORT = 'worldlab.array-design-report/2'
BEYOND = 3.                    # shares of the full rolls up to which a stack is laid that its rolls cannot hold
TILES = 3                      # flown for each ring of the sample, spread round it
ENDS_DAYS = 10.                # at either end of a flown year, where a schedule ends and an array's goes on, are not judged
MARGIN, SPARE_M = 1.2, 20.     # on the swings that a stack is laid for, against those that the sample shows
OPENING_MARGIN = 1.6           # the same for rows across a run, whose swing differs the most from year to year
LEAST_SUM_M = 1000.            # of closing between two leans from which its share is told
SPARE_ROWS = 2                 # that each kind of tile goes on beyond its shade in a first layout
FREE_LOOKS = 3                 # times the rings are ordered, once by a guess and then by what their flights showed
PLACES = np.radians(np.arange(0, 360, 7.5))            # where the rings of the sample are watched, from the sunward crossing
NODES = np.abs(np.cos(PLACES)) < 1e-9


@dataclass
class Case:
    """A design taken apart: its world, its stack's settings, its sized tiles and what follows from them."""
    world: dict
    plan: dict
    steer: Steer
    names: list
    tiles: list
    settings: list                                     # what each kind of tile was sized for
    shingle: np.ndarray                                # of each kind, radians: enough to keep a ring's own tiles apart
    pitch_m: float
    row_m: float
    pushes: list = field(default_factory=list)         # each kind's reflected and absorbed shares round an orbit
    charts: list = field(default_factory=list)
    missed: list = field(default_factory=list)         # drift beside the chart's, deg/day, by lean: a pair a kind
    days: object = None                                # two days of the design's sky, for what light does in a turn
    star_rise_deg: float = 0.                          # the most the star stands off the plane that leans count from

    @property
    def side_m(self):
        return max(t.spec['side_m'] for t in self.tiles)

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
        return np.maximum(hub, tip+self.side_m/2*np.sin(self.shingle[kind]+night))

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
        the disc of the star."""
        guarded, star = self.plan['kinds'][kind]['shades_to_m'], self.world['star']
        return guarded+distance_m*(star['radius_m']-guarded)/star['flux_at_m']

    def rows(self, sunward_m, spare):
        """The leans of one side's rings and the kind of tile each flies, for crossings toward the star at these radii."""
        shades = [lambda radius, k=k: self.shade_m(radius, k) for k in range(len(self.tiles))]
        return rows(self.row_m, sunward_m, shades, self.tilt_deg, self.plan['joint_overlap_m'], spare)

    def edges(self, stack):
        """How far the last ring of each kind of tile on either side reaches beyond the edge of that kind's shade while the
        star stands far to its side, m, (kind, side)."""
        sunward, last = stack.node_m/(1-self.plan['shape']), last_rings(stack)
        return np.array([reach(np.radians(stack.lean_deg[:, i]), sunward[:, i], self.row_m, math.radians(self.tilt_deg))
                         - self.shade_m(sunward[:, i], k) for k, i in enumerate(last)])

    def leans(self, stack, opening, seam_m):
        """The leans of both sides' rings that cover the shade from the radii where they were laid. The rows across a run of
        the other side lie closer by the `opening`, distances by the number of rings in the run, since the two rings of such
        a row swing with the company each of them keeps. The first rows of the two sides meet in the middle. They lie closer
        by `seam_m`, and by what a star to one side sees between them if one crosses further out."""
        sunward, run = stack.node_m/(1-self.plan['shape']), passed(stack)
        closer = self.plan['joint_overlap_m']*np.diff(stack.kind)+np.where(run > 0, np.interp(run, *opening), 0.)
        first = (self.row_m-seam_m-abs(sunward[0, 0]-sunward[1, 0])*math.sin(math.radians(self.tilt_deg)))/2
        return np.stack([follow(self.row_m, r, self.shade_m(r), self.tilt_deg, x, first) for r, x in zip(sunward, closer)])

    def seam(self, radial_m, height_m):
        """How much further apart than a row the first rows of the two sides are seen, by a star at any height. The arguments
        are the distances from the origin and from the plane that leans count from, of one side's ring and the other's."""
        most, flat = math.radians(self.tilt_deg), [np.sqrt(r**2-h**2) for r, h in zip(radial_m, height_m)]
        return np.max([(height_m[0]-height_m[1])*np.cos(tilt)-(flat[0]-flat[1])*np.sin(tilt) for tilt in (-most, 0., most)],
                      0)-self.row_m

    def opened(self, lean_rad, radial_m, height_m):
        """How much further apart than a row two neighbours of one side are seen where they cross toward the star, by a star
        at any height while the inner one still has something to cover beyond it. Where that is never so, they count as one
        upon the other. The arguments are the inner ring's lean, and the distances from the origin and from the plane that
        leans count from, of the inner ring and of the outer."""
        most, out = math.radians(self.tilt_deg), []
        flat = [np.sqrt(r**2-h**2) for r, h in zip(radial_m, height_m)]
        last = np.minimum(most, np.arcsin(np.minimum(self.shade_m(radial_m[0])/radial_m[0], 1.))-lean_rad)
        for tilt in (np.minimum(x, last) for x in (-most, 0., most)):
            step = (height_m[1]-height_m[0])*np.cos(tilt)+(flat[1]-flat[0])*np.sin(tilt)
            out.append(step/np.cos(lean_rad+tilt)-self.row_m)
        return np.where(last < -most, -self.row_m, np.max(out, 0))

    def free(self, share, u):
        """The free-side roll of rings with these shares of steering at the angles u, radians, one row a ring."""
        rolls = {k: np.atleast_1d(v)[:, None] for k, v in self.steer.at(share).items()}
        night, day = (np.radians(rolls.get(k, 0.)) for k in ('night_deg', 'day_deg'))
        return free_roll(u, night, day, rolls.get('night_back', 0.), math.radians(self.plan['service_deg']))


def read(spec):
    """The design with its tiles sized."""
    fields(spec, ('schema', 'id', 'world', 'tiles', 'stack'))
    if spec['schema'] != 'worldlab.array-design/2':
        raise ValueError('unsupported design schema')
    world, plan = spec['world'], spec['stack']
    fields(world, ('gm_m3_s2', 'radius_m', 'star', 'sky'))
    fields(world['star'], ('flux_w_m2', 'flux_at_m', 'radius_m'))
    fields(world['sky'], ('starts', 'days', 'step_s'), ('circles',))
    fields(plan, (*STACK_NUMBERS, 'kinds', 'order', 'rolls', 'flaws', 'flown_nodes_m'), ('heat_inward_share',))
    if number(plan.get('heat_inward_share', 0.), 'heat_inward_share') > 1:
        raise ValueError('the share of the heat sent inward stops at 1')
    fields(plan['rolls'], ('slow', 'fast'))
    fields(plan['flaws'], ('heavier', 'uneven'))
    for k in STACK_NUMBERS:
        number(plan[k], k)
    for k, flaw in plan['flaws'].items():
        number(flaw, k)
    if plan['order'] not in ORDERS:
        raise ValueError(f"the rings come in one of these orders: {', '.join(ORDERS)}")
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
    # Each kind is shingled just enough to leave the gate and two errors where one tile's edge covers the next, which
    # depends on its frame. Against gravity a tile holds the mean of its shingle over the turn, to which the night adds a
    # quarter of what it gets steeper.
    tiles, settings, shingle, apart = [], [], [], plan['gate_m']+2*plan['keeping_error_m']
    for k in plan['kinds']:
        side, angle = spec['tiles'][k['tile']]['side_m'], .02
        for _ in range(4):
            setting = Setting(world['gm_m3_s2'], k['inmost_m'], world['star']['flux_w_m2'], pitch, row,
                              math.degrees(angle)+plan['steeper_deg']/4, extremes)
            tile = size(k['tile'], spec['tiles'][k['tile']], setting)
            lap = 1-pitch/side
            angle = math.asin((apart+2*(tile.tip_half_depth_m+lap*(tile.half_depth_m-tile.tip_half_depth_m)))/pitch)
        tiles.append(tile)
        settings.append(setting)
        shingle.append(angle)
    return Case(world, plan, steer, names, tiles, settings, np.array(shingle), pitch, row,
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
    kinds = list(zip(case.pushes, case.loading))
    flown = fly_kinds(air, case.world['gm_m3_s2'], case.world['radius_m'], kinds, case.steer, case.plan['flown_nodes_m'],
                      case.plan['shape'], service_deg=case.plan['service_deg'], shingle_deg=np.degrees(case.shingle), by=by)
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
    found = steadying(case.days, rings.take(some), stack.node_m[side, ring][some], case.plan['shape'])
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
    near = math.sqrt(2)*case.side_m
    return np.max([np.where(apart < near, near*np.abs(np.sin(case.free(share, u))), 0.).max(1) for share in stack.share], 0)


def climb(case, lean_deg):
    """How far the sheets of a ring and its mirror close in beyond their centres where they cross. There the tiles climb
    or sink by the eccentricity along tracks that part by twice the lean, so the sheets are out of parallel."""
    return case.side_m*case.plan['shape']*np.tan(np.radians(lean_deg))


def between(case, u, radial_m, height_m, free, other, kinds, steeper_rad):
    """The least distance between the surfaces of neighbouring rings of one side, by their distance in radius and in height
    at the angle u from the sunward crossing, their rolls there, radians toward the free side, their kinds of tile and how
    much steeper the shingle of each gets by the middle of the night."""
    near = np.min([radial_m*np.cos(roll)+height_m*np.sin(roll) for roll in (free, other)], 0)
    near = near-case.side_m/2*np.abs(np.sin(free-other))
    return near-sum(case.part_m(k, u, s) for k, s in zip(kinds, steeper_rad))


def room(case, lean, kind, swings, stack=None):
    """What rings of these leans need between them at the nodes. `swings` are those of the flown sample: how much a step to
    the next ring closes at each of PLACES, by lean for each kind of tile and at the joint of two kinds, how far the two
    sides part, and what share of all the closing between two leans shows where the sides change, the `sway`. The rolls
    and the shingle of the night come from the `stack` as it was laid before."""
    e, n = case.plan['shape'], len(lean)
    closing = np.empty((len(PLACES), n-1))
    for k in range(len(case.tiles)):
        seen = swings['kind'] == k if 'kind' in swings else np.ones(len(swings['lean_deg']), bool)
        own = kind[:-1] == k
        if own.any():
            seen = seen if seen.any() else ~seen
            closing[:, own] = [np.interp(lean[:-1][own], swings['lean_deg'][seen], row)
                               for row in swings['closing_m'][seen].T]
    for k, there in swings.get('joints', {}).items():
        closing[:, (kind[:-1] == k) & (kind[1:] != k)] = there[:, None]
    parting = np.interp(lean, swings['parted_deg'], swings['parting_m'])
    u, squared = PLACES[:, None, None], 1-e*np.cos(PLACES)[:, None, None]
    steeper, free = np.full((2, n), math.radians(case.plan['steeper_deg'])), np.zeros((len(PLACES), 2, n))
    if stack:
        steeper, free = nights(case, stack), case.free(stack.share.ravel(), PLACES).T.reshape(len(PLACES), 2, n)
    # At every place round the orbit, on either side: the radial distance that leaves the frames, the gate and two errors.
    parts = case.part_m(np.broadcast_to(kind, (2, n)), u, steeper)
    level = np.minimum(free[..., 1:], free[..., :-1])
    height = case.row_m*(1-e)/squared*np.abs(np.cos(u))
    need = (case.clear_m()[:, None, None]+parts[..., 1:]+parts[..., :-1]+case.side_m/2*np.abs(np.sin(np.diff(free)))
            - height*np.sin(level))/np.cos(level)
    along = ((need+closing[:, None])*squared).max((0, 1))
    across = case.clear_m(np.pi/2)/2+case.part_m(kind)+(parting+climb(case, lean)+(lift(case, stack) if stack else 0.))/2
    return Needs(along, across, swings['sway']*np.concatenate(([0.], np.cumsum(closing[NODES].max(0)))))


def last_rings(stack):
    """The outermost ring that flies each kind of tile."""
    return [int(np.flatnonzero(stack.kind == k)[-1]) for k in np.unique(stack.kind)]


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
        short = np.ceil((swings['short_m']-case.edges(stack).min(1))/case.row_m+.5).astype(int)
        if short.max() <= 0:
            break
        spare = [a+max(int(b), 0) for a, b in zip(spare, short)]
    return stack


def _laid(case, limit, swings, stack, spare, keep):
    if not keep:
        # A ring's plane turns as its radius to the power 1.5 and as the cosine of its lean, and all of them turn alike.
        first = float(np.mean(case.plan['flown_nodes_m']))/(1-case.plan['shape'])
        crossing = lambda lean: first*np.cos(np.radians(lean))**(-2/3)
        if stack is not None:
            sorted_leans, radii = np.maximum.accumulate(stack.lean_deg.mean(0)), stack.node_m.mean(0)/(1-case.plan['shape'])
            crossing = lambda x: np.interp(x, sorted_leans, radii)
        for _ in range(4 if stack is None else 2):     # the leans follow from the radii and the radii from the leans
            lean, kind = case.rows(crossing, spare)
            if stack is not None and stack.node_m.shape[1] != len(lean):
                old, at = stack, np.linspace(0, 1, len(lean))*(stack.node_m.shape[1]-1)
                carried = lambda x: np.stack([np.interp(at, np.arange(x.shape[1]), row) for row in x])
                stack = replace(old, kind=kind, **{name: carried(getattr(old, name)) for name in (
                    'lean_deg', 'node_m', 'share', 'weight', 'off_shape')})
            stack = lay(case.charts, lean, kind, room(case, lean, kind, swings, stack), case.plan['order'],
                        missed=drift(case, lean, kind), limit=limit, within=5e-3)
            if stack is None:
                return None
            sunward = stack.node_m.mean(0)/(1-case.plan['shape'])
            crossing = lambda x, at=lean, r=sunward: np.interp(x, at, r)
    needs = None
    for _ in range(12):                                # until the rolls ask for the room that they were given
        lean, last = case.leans(stack, swings['opening'], swings['seam_m']), needs
        needs = room(case, lean.mean(0), stack.kind, swings, stack)
        if last is not None and np.abs(needs.along-last.along).max() < 2.:
            break
        stack = lay(case.charts, lean, stack.kind, needs, stack.order, missed=drift(case, lean, stack.kind), limit=limit)
        if stack is None:
            return None
    return stack


def sampled(stack, leans=11, changes=12):
    """Which rings are flown to judge a stack: neighbours that follow each other on one side, as (side, ring, ring), on
    either side in turn, spread over the leans of every kind of tile from its first ring to its last, and across every
    joint of two kinds; pairs that follow each other across a change of side, as (side, ring, side, ring); and neighbours of
    one side with a run of the other between them, as (side, ring, ring), the longest run among them. Where no ring
    follows another of its side, neighbours of a side stand in for the first of these, whatever lies between."""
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
        along += [p for p in pairs if kind[p[1]] == k != kind[p[2]]][:1]
    spread = lambda rows, count: [rows[i] for i in np.unique(np.linspace(0, len(rows)-1, count).astype(int))] if rows else []
    across = spread([(*map(int, stack.order[m]), *map(int, stack.order[m+1])) for m in np.flatnonzero(~own_side)], changes)
    jumps = sorted((int(runs[s, k]), int(s), int(k), int(k)+1) for s, k in np.argwhere((runs > 0) & (kind[1:] == kind[:-1])))
    return along, across, [row[1:] for row in spread(jumps[len(jumps)//2:], changes//2)]


def _steered(case, start, stack, by, names):
    """Rings of a stack steered through the year from one start, each named by its side, its place there and the side of the
    ring whose company it keeps, and then tiles with the design's flaws held to the same paths."""
    air, plan, e = sky(case.world, start), case.plan, case.plan['shape']
    year, flight = keeping.Year(air), by.carry if by else carry
    side, ring, beside = np.array(names).T
    node, share, kind = stack.node_m[side, ring], stack.share[side, ring], stack.kind[ring]
    rings, tile = ringed(case, stack, side, ring, TILES), np.repeat(np.arange(len(names)), TILES)
    rings.radius = keeping.NO_SHADOW
    rings.steeper = steadying(air, rings, node[tile], e)
    settled = keeping.settle(year, rings, node[tile], e, ahead=np.tile(2*np.pi*np.arange(TILES)/TILES, len(names)), by=by)
    settled = keeping.gather(year, settled, tile, company(stack)[beside, ring][tile], by=by)
    q, v, *_ = flight(air, settled.rings, *settled.state(air), keep=1)
    turned, real = case.turned(kind, share), settled.with_shadow(year, case.world['radius_m'])
    most = np.repeat(1-turned, TILES)
    # Left to themselves in the real light, the tiles show how their planes drift with the rolls as laid.
    free = flight(air, real, *settled.state(air), keep=keeping.EVERY)
    drifts = np.degrees(year.drift(year.mean_orbits(rings.gm, rings.side, *free[:2])[4])).reshape(-1, TILES).mean(1)
    path = keeping.steer(year, real, keeping.Course(q, v), keeping.LIGHT_HAND, by=by, most_patches=most)
    seen = keeping.Field(year, path.course, tile, PLACES)
    judged = (seen.days > ENDS_DAYS) & (seen.days < year.last-ENDS_DAYS)
    # Heights count from the middle of the stack toward the ring's own side.
    own_side = np.where(side == 0, 1., -1.)[:, None, None]*np.where(np.cos(PLACES) > -1e-9, 1., -1.)[:, None]
    one = np.arange(0, len(tile), TILES)               # of each ring, once too heavy and once too light
    pick, flaw = np.concatenate([one, one]), np.repeat([1., -1.], len(one))*plan['flaws']['heavier']
    kept = keeping.steer(year, real.take(pick), path.course.take(pick), keeping.FIRM_HAND, by=by, heavier=flaw,
                         uneven=plan['flaws']['uneven'], most_patches=most[pick], seed=1)
    return SimpleNamespace(
        where={name: i for i, name in enumerate(names)}, side=side, ring=ring, kind=kind, node=node, share=share,
        drifts=drifts, lean=np.radians(stack.lean_deg[side, ring]), steeper=rings.steeper[::TILES], turned=turned, kept=kept,
        planned=path.patches[one], left_m=settled.left_m.max(0)[one], radius=seen.radius[..., judged],
        height=(own_side*seen.height)[..., judged], flow=seen.flow[..., judged],
        star_deg=np.interp(seen.days[judged], year.marks, year.height_deg))


def flown_as_steered(job):
    """A sample of a stack's rings through the year from one start, steered as they would be, with what the flights show:
    how near neighbours come, how far a ring and its mirror ring part, how far rows open, how far the last rows reach, how
    far a ring stretches, and how well flawed tiles hold their places."""
    case, start, stack, by = job
    along, across, over = sampled(stack)
    # A mirror ring swings with the company of the ring it is held against, as the next one out would.
    names = {(s, k, s) for s, a, b in along+over for k in (a, b)} | {(1-s, a, s) for s, a, _ in along}
    names |= {(s, k, s) for pair in across for s, k in (pair[:2], pair[2:])}
    names |= {(s, k, s) for s in (0, 1) for k in (0, *last_rings(stack))}
    f = _steered(case, start, stack, by, sorted(names))
    where, node, lean, kind = f.where, f.node, f.lean, f.kind
    free, squared = case.free(f.share, PLACES), 1/(1-case.plan['shape']*np.cos(PLACES))
    out = dict(along=[], across=[], over=[], closing_m=[], parting_m=[], drift_deg_per_day=[])
    opened = lambda a, b: case.opened(lean[a], f.radius[[a, b], 0], f.height[[a, b], 0]).max()
    for s, first, second in along:
        a, b, c = where[s, first, s], where[s, second, s], where[1-s, first, s]
        radial = f.radius[b]-f.radius[a]
        near = between(case, PLACES[:, None], radial, f.height[b]-f.height[a], free[a][:, None], free[b][:, None],
                       (kind[a], kind[b]), (f.steeper[a], f.steeper[b]))-case.clear_m()[:, None]
        apart = f.radius[c]-f.radius[a]-(node[c]-node[a])*squared[:, None]
        out['closing_m'].append(((node[b]-node[a])*squared[:, None]-radial).max(1))
        out['parting_m'].append(np.abs(apart)[NODES].max())
        out['drift_deg_per_day'].append((f.drifts[a]+f.drifts[c])/2)
        out['along'].append((s, first, second, float(near.min()), float(opened(a, b))))
    # Across a run of the other side, and between the first rows of the two sides: how far the row opens, and how much of
    # that the swings add to it as laid.
    flat = node*squared[0]
    for s, first, second in over:
        a, b = where[s, first, s], where[s, second, s]
        laid = case.opened(lean[a], flat[[a, b]], flat[[a, b]]*np.sin(lean[[a, b]]))
        out['over'].append((s, first, second, int(passed(stack)[s, first]), float(opened(a, b)), float(opened(a, b)-laid)))
    a, b = where[0, 0, 0], where[1, 0, 1]
    middle = case.seam(f.radius[[a, b], 0], f.height[[a, b], 0]*np.array([1., -1.])[:, None]).max()
    laid = case.seam(flat[[a, b]], flat[[a, b]]*np.sin(lean[[a, b]])*np.array([1., -1.]))
    # The last rings of each kind, as the star stood through the year: how far they reach beyond the edge of their shade, and
    # by how much that falls short of what the layout counts on.
    beyond = []
    for k, i in enumerate(last_rings(stack)):
        for s in (0, 1):
            a, own = where[s, i, s], np.radians(f.star_deg)*(1 if s == 0 else -1)
            r, h = f.radius[a, 0], f.height[a, 0]
            seen = h*np.cos(own)-np.sqrt(r**2-h**2)*np.sin(own)+case.row_m/2*np.cos(lean[a]-own)
            beyond.append((seen-case.shade_m(r, k)).min())
    beyond = np.reshape(beyond, (-1, 2))
    raised, reached = lift(case, stack), climb(case, stack.lean_deg.mean(0))
    for s, k, t, m in across:
        a, b = where[s, k, s], where[t, m, t]
        near = (f.radius[b]-f.radius[a])[NODES].min()-(reached[k]+reached[m]+raised[k]+raised[m])/2
        near = near-case.part_m(kind[a])-case.part_m(kind[b])-case.clear_m(np.pi/2)
        closes = node[b]-node[a]-(f.radius[b]-f.radius[a])[NODES].min()
        out['across'].append((s, k, t, m, float(near), float(closes)))
    # Tiles are spaced for their nominal speed where they cross toward the star, and have to overlap over the service arc, up
    # to the first of the places beyond it.
    serving = np.cos(PLACES) > math.cos(math.radians(case.plan['service_deg'])+PLACES[1]-PLACES[0])
    nominal = np.sqrt(case.world['gm_m3_s2']/node)*(1-case.plan['shape'])
    stretch = case.pitch_m*(f.flow[:, serving].max((1, 2))/nominal-1)
    worst, kept = lambda x: np.asarray(x).reshape(2, -1).max(0), f.kept
    edge = case.side_m/2*(np.radians(kept.roll_added_deg)+np.radians(kept.shingle_added_deg))
    out.update({k: np.array(out[k]) for k in ('closing_m', 'parting_m', 'drift_deg_per_day')}, side=f.side, ring=f.ring,
               kind=kind, lean_deg=np.degrees([lean[where[s, a, s]] for s, a, _ in along]), ring_lean_deg=np.degrees(lean),
               seam=(float(middle), float(middle-laid)), beyond_m=beyond, short_m=case.edges(stack)-beyond,
               stretch_m=stretch, steeper_deg=np.degrees(f.steeper), planned_patches=f.planned, patches=worst(kept.patches),
               turned=f.turned, at_crossings_m=worst(kept.at_crossings_m+edge), off_path_m=worst(kept.in_radius_m+edge),
               across_m=worst(kept.across_m), along_m=worst(kept.along_m), slow_motion_left_m=f.left_m)
    return out


def glow(case, stack):
    """The heat the tiles send to the world, W/m2 over the whole of it, its day and its night side."""
    u = 2*np.pi*(np.arange(360)+.5)/360-np.pi
    grid, total, e = np.linspace(-1, 1, GRID), np.zeros(2), case.plan['shape']
    inward, body = case.plan['heat_inward_share'], case.world['radius_m']
    for part in np.array_split(np.arange(len(stack.kind)), 24):
        k = part[len(part)//2]
        lean, kind, node = math.radians(stack.lean_deg[:, k].mean()), stack.kind[k], stack.node_m[:, k].mean()
        r = node/(1-e*np.cos(u))
        chi = np.where(np.cos(u) > 0, 1., -1.)*case.free(stack.share[:, k].mean(), u)[0]
        normal = np.stack([np.cos(chi), 0*u, -np.sin(chi)], -1)
        star = np.stack([np.cos(u)*math.cos(lean), -np.sin(u)*math.cos(lean), 0*u+math.sin(lean)], -1)
        dark = (star[:, 0] < 0) & (r*np.sqrt(1-star[:, 0]**2) < body)
        taken = np.interp(np.cos(u), grid, case.pushes[kind][1])
        heat = taken*case.world['star']['flux_w_m2']*np.abs(np.sum(normal*star, -1))*~dark
        time = r**2/np.sum(r**2)
        inner, outer = landing(body, r, -normal, star), landing(body, r, normal, star)
        area = 2*len(part)*tiles_in(case, node)*case.tiles[kind].film_area_m2                  # both sides' rings
        for side in (0, 1):
            total[side] += area*float(time@(heat*(inward*inner[side]+(1-inward)*outer[side])))
    half = 2*math.pi*body**2
    return dict(whole=float(total.sum()/(2*half)), day=float(total[0]/half), night=float(total[1]/half))


def tiles_in(case, node_m):
    """Tiles of one ring. They follow each other at equal times, a pitch apart where they cross toward the star."""
    e = case.plan['shape']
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
    With `looks` at 0 it stops at the charts' answer, for a stack laid with swings that are only guessed; each look flies
    the sample and lays the stack anew with the swings and the drift it saw, and the last one judges it. The rings are
    flown `by` compiled code where it is given (array_flights.Flights), those that steer themselves always in double
    precision on the processor. With two workers or more, a script that calls this keeps its own work behind
    `if __name__ == '__main__'`, since each worker reads the script again."""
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


def guessed_swings(case):
    """What the flights of a first Open Moon stack of 14 km tiles showed, for a first look at another: how much a row
    further out closes on the ring inside it, at each of PLACES, and how far the sides part, by lean."""
    round_it = np.interp(np.degrees(PLACES), np.arange(0, 361, 45), [.8, .9, 1., 1., .5, .9, .9, .8, .8])
    closing = np.array([130., 60., 110., 180., 230., 300., 345.])[:, None]*round_it
    return dict(lean_deg=np.array([0., 3., 9., 13., 18., 23., 25.5]), closing_m=MARGIN*closing*case.row_m/12320+SPARE_M,
                opening=np.array([[1., 10., 30., 140.], [700., 1200., 6500., 12000.]]), seam_m=1500.,
                short_m=np.array([15e3, 80e3])[-len(case.tiles):], sway=.5,
                parted_deg=np.array([0., 3.4, 5.3, 9., 18., 23., 25.5]),
                parting_m=MARGIN*np.array([200., 1100., 2000., 5500., 6100., 7300., 8000.])*case.plan['shape']/.046+SPARE_M)


def seen_swings(case, stack, looks):
    """The widest swings of several years, with the margins that a stack is laid for."""
    kinds = np.array([[stack.kind[a], stack.kind[b]] for _, a, b in (row[:3] for row in looks[0]['along'])])
    lean, one = looks[0]['lean_deg'], kinds[:, 0] == kinds[:, 1]
    closing, parting = (np.max([x[k] for x in looks], 0) for k in ('closing_m', 'parting_m'))
    order = np.argsort(lean)

    def swings(margin, spare):
        more, apart = margin*closing+spare, margin*parting+spare
        return dict(lean_deg=lean[one], closing_m=more[one], kind=kinds[one, 0], parted_deg=lean[order], sway=1.,
                    joints={int(a): row for (a, b), row in zip(kinds[~one], more[~one])}, parting_m=apart[order])

    # Where the sides change, beside their parting, two rings that stand many leans apart: how much of the sum of all the
    # closing between those leans they show.
    bare, leans = swings(1., 0.), stack.lean_deg.mean(0)
    summed, apart = room(case, leans, stack.kind, bare, stack).swing, np.interp(leans, bare['parted_deg'], bare['parting_m'])
    sway = [(row[5]-(apart[row[1]]+apart[row[3]])/2)/max(abs(summed[row[1]]-summed[row[3]]), LEAST_SUM_M)
            for x in looks for row in x['across']]
    over = np.array(sorted((row[3], OPENING_MARGIN*max(x['over'][i][5] for x in looks)+SPARE_M)
                           for i, row in enumerate(looks[0]['over'])))
    return dict(swings(MARGIN, SPARE_M), sway=float(np.clip(MARGIN*max(sway, default=0.)+.1, 0., 1.)),
                opening=np.maximum.accumulate(over.T, 1) if len(over) else np.zeros((2, 1)),
                seam_m=MARGIN*max(x['seam'][1] for x in looks)+SPARE_M,
                short_m=MARGIN*np.max([x['short_m'].max(1) for x in looks], 0))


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


def _evaluate(name, case, side_by_side, *, looks=4, by=None):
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
    report = dict(schema=REPORT, id=name, tiles=tiles, flown_by=asdict(by) if by else 'numpy', looks=looks,
                  chart_miss_deg_per_day=[c.miss for c in case.charts], open=list(OPEN))
    checks = _tile_checks(case)
    swings, stack, seen = guessed_swings(case), None, []
    for look in range(max(looks, 1)):
        # Once the stack was laid by its own flights twice, the order and the rows stay, so that the last flights judge the
        # stack they were flown for. Past its limit, the report says how far.
        keep = look >= FREE_LOOKS
        laid = lay_out(case, limit, swings, stack, keep) or lay_out(case, BEYOND, swings, stack, keep)
        if laid is None:
            failed = check('steering that holds every ring', BEYOND, limit, 'share', 'no order of the rings fits')
            return dict(report, checks=[*checks, failed], closes=False)
        stack = laid
        if looks:
            seen = list(side_by_side(flown_as_steered, [(case, s, stack, steered_by) for s in starts]))
            case.missed = seen_drift(case, stack, seen)
            if look < looks-1:
                rows_as_laid = {k: swings[k] for k in ('opening', 'seam_m', 'short_m')} if look+1 >= FREE_LOOKS else {}
                swings = dict(seen_swings(case, stack, seen), **rows_as_laid)
    steeper = np.degrees(nights(case, stack))
    checks += [check('steering that holds every ring', stack.steering_share, limit, 'share', 'of the full rolls'),
               check('how much steeper the shingle gets by night', steeper.max(), plan['steeper_deg'], 'deg'),
               check('lean of the outermost rings', stack.lean_deg.max(), min(c.widest for c in case.charts), 'deg',
                     'the charts were flown no further')]
    if looks:
        checks += _flown_checks(case, stack, seen)
        needed = max(np.abs(bands(case.charts, lean, stack.kind, drift(case, lean, stack.kind)).at(node)[0]).max()
                     for lean, node in zip(stack.lean_deg, stack.node_m))
        checks.append(check('the same by the drift that was flown', needed, limit, 'share',
                            f'{2*len(seen[0]["along"])} rings through {len(starts)} years'))
    else:
        checks.append(_edge_check(case, stack, case.edges(stack)))
    lean, kinds, node = stack.lean_deg, stack.kind, stack.node_m
    area, loading = np.array([t.film_area_m2 for t in case.tiles])[kinds], case.loading[kinds]*stack.weight
    ballast = loading-np.array([t.loading_kg_m2-t.mass_kg['ballast']/t.film_area_m2 for t in case.tiles])[kinds]
    count = np.array([np.sum(tiles_in(case, node[:, kinds == k])) for k in range(len(case.tiles))])
    spread = np.linspace(0, len(kinds)-1, 13).astype(int)
    runs = np.diff(np.concatenate([[0], np.flatnonzero(np.diff(stack.order[:, 0]))+1, [len(stack.order)]]))
    report.update(stack=dict(
        rings=2*len(kinds), order=plan['order'], changes_of_side=stack.changes, star_rise_deg=case.star_rise_deg,
        pitch_m=case.pitch_m, row_m=case.row_m, tiles_million=(count/1e6).tolist(),
        mass_Gt=float(np.sum(tiles_in(case, node)*loading*area)/1e12), ballast_g_m2=(1e3*ballast[:, spread]).tolist(),
        node_km=[float(node.min()/1e3), float(node.max()/1e3)], longest_run=int(runs.max()),
        lean_deg=lean[:, spread].tolist(), tile=[case.names[k] for k in kinds[spread]],
        nodes_km=(node[:, spread]/1e3).tolist(), steering=stack.share[:, spread].tolist(),
        steeper_deg=steeper[:, spread].tolist(), off_shape=stack.off_shape[:, spread].tolist(),
        swings={k: {str(j): x.tolist() for j, x in v.items()} if isinstance(v, dict) else np.asarray(v).tolist()
                for k, v in swings.items()}),
        flown=[dict(start=s, **{k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in f.items()})
               for s, f in zip(starts, seen)])
    if 'heat_inward_share' in plan:
        report['glow_w_m2'] = glow(case, stack)
    return dict(report, checks=checks, closes=looks > 0 and all(c['holds'] for c in checks))


def _edge_check(case, stack, beyond):
    """How far the last rows reach, by what they reach `beyond` the edge of each kind's shade, m, (kind, side)."""
    k, s = np.unravel_index(np.argmin(beyond), beyond.shape)
    edge = float(case.shade_m(stack.node_m[s, last_rings(stack)[k]]/(1-case.plan['shape']), k))
    return check('edge of the shade that the rows reach', edge/1e3, (edge+beyond[k, s])/1e3, 'km',
                 f'by the {case.names[k]} tiles, {beyond[k, s]/1e3:.1f} km beyond it at the least')


def _flown_checks(case, stack, seen):
    """What the sample's flights through all the years say of the stack."""
    plan, gate = case.plan, case.plan['gate_m']
    count = f'{len(seen[0]["ring"])} rings, {len(seen)} years'
    at = lambda f, row: f['lean_deg'][[r[:3] for r in f['along']].index(row[:3])]
    along, f = min(((row, f) for f in seen for row in f['along']), key=lambda x: x[0][3])
    out = [check('gap between neighbours of one side', gate, gate+along[3], 'm',
                 f'the least that two keeping errors leave, at a lean of {at(f, along):.1f}; {count}')]
    out.append(check('gap between the two sides', gate, gate+min(row[4] for f in seen for row in f['across']), 'm',
                     f'where a run of one side meets one of the other, {len(seen[0]["across"])} of them'))
    rows_open, middle = max(row[4] for f in seen for row in f['along']+f['over']), max(f['seam'][0] for f in seen)
    out.append(check('how far the rows open', max(rows_open, middle)+2*max(f['across_m'].max() for f in seen),
                     plan['overlap_across_m'], 'm', f'as the star sees them, with two errors: {rows_open:.0f} m between '
                     f'neighbours, some across a run of the other side, {middle:.0f} m between the first of the two sides'))
    out.append(_edge_check(case, stack, np.min([f['beyond_m'] for f in seen], 0)))
    stretch, errors = max(f['stretch_m'].max() for f in seen), 2*max(f['along_m'].max() for f in seen)
    out.append(check("how far a ring's own tiles part along it", stretch+errors, plan['overlap_along_m'], 'm',
                     f'{stretch:.0f} m as the ring stretches over the service arc, and {errors:.0f} m of two errors'))
    flaws = (f"{100*plan['flaws']['heavier']:g}% too heavy or too light and pushed unevenly by "
             f"{100*plan['flaws']['uneven']:g}% for {keeping.GUST_H:g} hours at a time")
    for what, name, limit in (('how far a flawed tile strays', 'off_path_m', 'keeping_error_m'),
                              ('the same where rings cross', 'at_crossings_m', 'crossing_error_m')):
        out.append(check(what, max(f[name].max() for f in seen), plan[limit], 'm', flaws))
    for k, t in enumerate(case.tiles):
        used = [(f['turned'][i]+f['patches'][i], f['turned'][i], f['patches'][i]) for f in seen
                for i in np.flatnonzero(f['kind'] == k)]
        if used:
            most, turned, held = max(used)
            out.append(check(f'{t.name}: patches turn it and keep its path', most, 1., 'share',
                             f'{turned:.2f} to turn it, {held:.2f} to keep its path'))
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
        lines.append(f"{s['rings']} rings of {sum(s['tiles_million']):.1f} million tiles, {s['mass_Gt']:.0f} Gt, the side "
                     f"changing {s['changes_of_side']} times")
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
    args = p.parse_args(argv)
    if args.out and args.out.exists():
        p.error(f'{args.out} is there already')
    try:
        by = {'numpy': lambda: None, 'cpu': lambda: Flights('cpu', threads=args.threads),
              'gpu': lambda: Flights('gpu', 4, args.threads)}
        report = evaluate(json.loads(args.design.read_text()), workers=args.workers, looks=args.looks,
                          by=by[args.flights]())
        if args.out:
            with args.out.open('x') as out:
                out.write(json.dumps(report, indent=1)+'\n')
    except (ValueError, KeyError, TypeError, OSError, CannotFly) as error:
        p.error(str(error))
    print(table(report))
    return 0 if report['closes'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
