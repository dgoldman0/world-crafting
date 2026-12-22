"""The order of the rings in a stack: where each can hold its plane with the star, and whether they all fit.

A retrograde ring's plane turns with the star at one radius, and a ring that leans further needs a larger one. The
rolls that clearance leaves a tile move that radius a little either way, so each ring has a band of radii it can hold.
All the rings of a stack cross on one line, at the nodes, where each needs a radius of its own. `fly_kinds` flies each
kind of tile over radii and leans, unrolled and with its two rolls `slow` and `fast` in part and in full, and `charts`
fits the result. `rows` spaces the leans of one side so that the star finds no gap.

Every ring is held at a stated shape, the same as its neighbours' or nearly so. The outside body swings an orbit in measure
of its eccentricity, so rings of one shape swing nearly alike, and none has to give its neighbour room for a difference.
Light stretches a light tile's ring further than a heavy one's, so each ring's tiles carry the ballast with which it rests
at that shape by itself, and the charts are flown with it. An orbit with its long axis across the line of nodes turns
faster by 6 e^2 of the rate itself, at one node radius, which takes out what is left of a chart's flight off that shape.

`Needs` says how much room neighbours take at the nodes. Rings of one side drift together and need little. Rings of the
two sides swing apart by kilometres, so each change from one side to the other costs far more than a step to the next ring.
`blocks` finds the order that uses the least of the steering, ring after ring of one side and then of the other in runs
whose lengths come out of the search. `alternate` lets the sides take turns.

Radii here are at the nodes, a(1-e^2), unless named otherwise. A share of steering is -1 at the full slow roll, +1 at
the full fast roll and 0 for tiles kept unrolled.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
import math

import numpy as np
from numpy.polynomial.polynomial import polygrid2d, polyval2d

from .array_dynamics import DAY, Launch, Rings, flown, settling, steadying
from .array_roll import around, free_roll

LEANS_DEG = (3., 6., 9., 12., 15., 18., 21., 24., 26.)
SHAPE_TURNS = 6.               # (1 + 4 e^2)/(1 - e^2)^2, the tide's turning of a plane at one node radius, to first order
ROLLS = (-1., -.5, 0., .5, 1.)                         # the shares of steering that are flown


@dataclass(frozen=True)
class Steer:
    """The two extreme rolls of a stack's tiles, as the keyword settings of a roll, and the settings between."""
    slow: dict
    fast: dict
    service_deg: float = 25.

    PARTS = np.linspace(0., 1., 101)

    @cached_property
    def _turns(self):
        """For the slow and the fast roll, the steering with the roll's settings cut to each of PARTS, against the full
        roll. Light pushes a tile sideways as sin(x) cos(x)^2 of its roll x, and that push steers as the cube of cos u, so
        the first part of a roll does the most."""
        u, part, out = around(720), self.PARTS[:, None], []
        for roll in (self.slow, self.fast):
            night, day = (math.radians(roll.get(k, 0.)) for k in ('night_deg', 'day_deg'))
            chi = free_roll(u, night*part, day*part, roll.get('night_back', 0.)*part, math.radians(self.service_deg))
            side = np.sum(np.sin(chi)*np.cos(chi)**2*np.abs(np.cos(u))**3*np.where(np.cos(u) > 0, 1., -1.), 1)
            out.append(side/side[-1] if side[-1] else self.PARTS)
        return out

    def at(self, share):
        """The settings that give a share of the steering: from the slow roll at -1, through none, to the fast at +1."""
        share = np.asarray(share, float)
        slow, fast = (np.interp(np.clip(sign*share, 0., 1.), turn, self.PARTS) for sign, turn in zip((-1., 1.), self._turns))
        return {k: slow*self.slow.get(k, 0.)+fast*self.fast.get(k, 0.) for k in sorted({*self.slow, *self.fast})}


class Chart:
    """One kind of tile on rings held at one shape: by node radius and lean, the drift of their planes and the weight at
    which they rest at that shape by themselves, for each of ROLLS. Smooth surfaces are fitted through the flown rings at
    their mean radii and leans. A ring that turns fast leaves the star behind within its flight, so the slow turners count
    most: they lie where a stack is laid. Rings of both sides enter alike, which averages away what one year's wobble adds
    to one side and takes from the other. The pole of an unrolled ring without lean stays put, and its fit holds that.
    Weights count against the one that the kind was named with, and `limits` are the least and the most a tile can have."""

    ORDERS = (3, 4)                                    # of the fit in the radius and in the lean
    SCALE_DEG_PER_DAY = .04

    def __init__(self, node_m, lean_deg, turning, weight, inmost_m=0., limits=(1., 1.)):
        self.limits = limits
        self.low, self.high = max(float(np.min(node_m)), inmost_m), float(np.max(node_m))
        self.middle, self.widest = (self.low+self.high)/2, float(np.max(lean_deg))
        self.fits, self.miss = [], 0.
        for roll, node, lean, turn, rests in zip(ROLLS, node_m, lean_deg, turning, weight):
            count = 1/(1+(turn/self.SCALE_DEG_PER_DAY)**2)
            drift = turn*np.sin(np.radians(lean))
            near, pair = np.abs(turn) < self.SCALE_DEG_PER_DAY, []
            for value, first in ((drift, int(roll == 0)), (rests, 0)):
                x, y = self._scaled(node, lean)
                powers = [(i, j) for i in range(self.ORDERS[0]) for j in range(first, self.ORDERS[1]+1)]
                terms = np.stack([x**i*y**j for i, j in powers], -1)
                found = np.linalg.lstsq(terms*count[:, None], value*count, rcond=None)[0]
                surface = np.zeros((self.ORDERS[0], self.ORDERS[1]+1))
                surface[tuple(np.transpose(powers))] = found
                pair.append(surface)
                if value is drift and near.any():
                    self.miss = max(self.miss, float(np.sqrt(np.mean((terms@found-value)[near]**2))))
            self.fits.append(pair)

    def _scaled(self, node, lean):
        return (np.asarray(node, float)-self.middle)/1e6, np.asarray(lean, float)/10

    def at(self, node_m, lean_deg, missed=0., paired=False):
        """For rings of these leans at these node radii, one row a lean, with each of ROLLS: the drift of the pole against
        the star, deg/day, and the weight that rests them. Where they are `paired`, each ring has a radius of its own.
        `missed` is the drift that later flights found beside the chart's, one number or one a lean."""
        lean = np.minimum(np.abs(np.atleast_1d(np.asarray(lean_deg, float))), self.widest)
        surface = polyval2d if paired else lambda x, y, c: polygrid2d(x, y, c).T
        drift, weight = (np.array([surface(*self._scaled(node_m, lean), pair[k]) for pair in self.fits]) for k in (0, 1))
        missed = np.broadcast_to(np.asarray(missed, float), lean.shape)
        return drift+(missed if paired else missed[:, None]), weight

    def steering(self, node_m, lean_deg, missed=0., paired=False):
        """As `at`: the share of steering that stops each drift, the weight of the tiles, and by how much the shape their
        ring rests at by itself is off the held one, as a share, where that weight is out of their reach."""
        drift, weight = self.at(node_m, lean_deg, missed, paired)
        # Between two rolls, and beyond the last ones, the drift changes evenly with the share.
        k = np.clip(np.sum(drift < 0, 0)-1, 0, len(ROLLS)-2)
        of = lambda x, i: np.take_along_axis(x, i[None], 0)[0]
        part = -of(drift, k)/np.maximum(of(drift, k+1)-of(drift, k), 1e-9)
        share = np.array(ROLLS)[k]+np.diff(ROLLS)[k]*part
        rests = of(weight, k)+(of(weight, k+1)-of(weight, k))*np.clip(part, 0., 1.)
        weight = np.clip(rests, *self.limits)
        return share, weight, rests/weight-1


def fly_kinds(sky, gm, body_radius_m, kinds, steer, nodes_m, shape, *, service_deg, shingle_deg, leans_deg=LEANS_DEG,
              passes=3, by=None):
    """Rings of each kind of tile, given as (push, loading), at every node radius and lean with each of ROLLS, all in one
    flight, on both sides of the stack. `shingle_deg` is one number or one a kind, and `shape` one number or one for each
    of `leans_deg`. Every flight shows by how much the tiles are too light or too heavy for their ring to rest at its
    shape, and the next one flies them so. Their patches rest, and by night they lean as far along their motion as keeps
    their orbits the same size. Returns node radius, lean, turning at that shape and weight, each by kind, roll and ring."""
    grid = (np.arange(len(kinds)), np.array(ROLLS), np.array([1., -1.]), np.asarray(nodes_m, float),
            np.arange(len(leans_deg)))
    kind, turn, side, r, at = (x.ravel() for x in np.meshgrid(*grid, indexing='ij'))
    lean, shape = (np.broadcast_to(np.asarray(x, float), len(leans_deg))[at] for x in (leans_deg, shape))
    named = np.array([k[1] for k in kinds])[kind]
    rings = Rings(gm, body_radius_m, np.array([k[0] for k in kinds]), named, side*lean, kind=kind, service_deg=service_deg,
                  shingle_deg=np.broadcast_to(shingle_deg, len(kinds))[kind], **steer.at(turn))
    weight, launch = settling(sky, rings, r)/shape, Launch(r, shape)
    for _ in range(passes):
        rings.loading = named*weight
        rings.steeper = steadying(sky, rings, r, shape)
        found = flown(sky, rings, *launch.state(sky, rings), by)
        launch.correct(rings, found)
        weight = weight*found['eccentricity']/shape
    star = math.degrees(sky.tide_strength()[1])*DAY
    turning = found['turning_deg_per_day']+SHAPE_TURNS*star*(shape**2-found['eccentricity']**2)
    return np.array([found['node_m'], found['lean_deg'], turning, weight]).reshape(4, len(kinds), len(ROLLS), -1)


def charts(flights, inmost_m, limits=None):
    """A chart of each kind from the flights of one or more start dates together. No ring is laid inside the radius
    `inmost_m` its kind of tile was sized for. `limits` as in Chart, one pair a kind."""
    together, limits = np.concatenate(flights, -1), limits or [(1., 1.)]*len(inmost_m)
    return [Chart(*together[:, k], inmost, limit) for k, (inmost, limit) in enumerate(zip(inmost_m, limits))]


@dataclass
class Stack:
    """Both sides of a stack. The rings of either count from the middle outward, a side to a row, and fly the same kinds of
    tile."""
    lean_deg: np.ndarray           # (side, ring)
    kind: np.ndarray               # which chart each ring flies, one for both sides
    node_m: np.ndarray             # radius at the nodes, (side, ring)
    share: np.ndarray              # steering used
    weight: np.ndarray             # of its tiles, against the one that the chart's kind was named with
    off_shape: np.ndarray          # by how much its own shape is off the held one, as a share
    order: np.ndarray              # side and ring from the innermost to the outermost, (place, 2)
    steering_share: float          # the least that holds every ring

    @property
    def changes(self):
        """How often a ring of one side follows one of the other."""
        return int(np.sum(np.diff(self.order[:, 0]) != 0))


@dataclass
class Needs:
    """The room rings take at the nodes, m. A ring needs `along` to the next one out on its side. To a ring of the other
    side it needs its own part of `across` and the other's, and beside that what a run of rings between their leans swings:
    the difference of their `swing`, a sum from the middle outward. For an order that is kept, `steps` states the room from
    each ring to the next in the order, in place of all these."""
    along: np.ndarray
    across: np.ndarray
    swing: np.ndarray
    steps: np.ndarray = None

    def changed(self, other):
        """The most by which these ask for more or less room than others."""
        name = 'along' if self.steps is None or other.steps is None else 'steps'
        return float(np.abs(getattr(self, name)-getattr(other, name)).max())

    def or_more(self, other):
        """The larger room of the two everywhere."""
        steps = None if self.steps is None or other.steps is None else np.maximum(self.steps, other.steps)
        return Needs(np.maximum(self.along, other.along), np.maximum(self.across, other.across), self.swing, steps)


@dataclass
class Bands:
    """For each ring, one row, along even steps of its node radius: the share of steering that holds it there."""
    node: np.ndarray
    share: np.ndarray


def bands(charts, leans, kinds, missed=0., samples=500):
    """The bands of rings with these leans and kinds of tile. `missed` as in Chart.at, one number or one a ring."""
    leans, kinds = np.asarray(leans, float), np.asarray(kinds)
    missed = np.broadcast_to(np.asarray(missed, float), leans.shape)
    node, share = (np.empty((len(leans), samples)) for _ in range(2))
    for k, chart in enumerate(charts):
        own = kinds == k
        if own.any():
            node[own] = np.linspace(chart.low, chart.high, samples)
            share[own], *_ = chart.steering(node[own][0], leans[own], missed[own])
    return Bands(node, share)


def held(charts, leans, kinds, node_m, missed=0.):
    """The share of steering that holds each ring at its own radius, the weight of its tiles and how far off the held shape
    it would rest, straight from its chart. The share turns a corner where the slow roll gives way to the fast one, which
    works a third as well. A table of even steps cuts that corner, and a ring whose roll is out by a few hundredths turns
    away from its neighbours by kilometres in a year."""
    leans, kinds = np.asarray(leans, float), np.asarray(kinds)
    missed, out = np.broadcast_to(np.asarray(missed, float), leans.shape), np.empty((3, len(leans)))
    for k, chart in enumerate(charts):
        own = kinds == k
        if own.any():
            out[:, own] = chart.steering(np.asarray(node_m)[own], leans[own], missed[own], paired=True)
    return out


def reach(lean_rad, radius_m, row_m, tilt_rad):
    """How far from the line to the star a ring's tiles reach, half a row beyond its middle, where it crosses toward the
    star and the star stands `tilt_rad` to the ring's own side."""
    seen = lean_rad-tilt_rad
    return radius_m*np.sin(seen)+row_m/2*np.cos(seen)


def rows(row_m, sunward_m, shades_m, tilt_deg, lap_m=0., spare=None, to_deg=None):
    """The leans of one side's rings, up to the one that still reaches the edge of the shade when the star stands
    `tilt_deg` to their own side, and the kind of tile each flies. `row_m` is what a ring of a kind covers as the star sees
    it, one number a kind, and neighbours lie half a row of each apart, less the slant of a tile's width. A ring also
    crosses further out than the one inside it, and to a star on the other side that step opens the row, so rings follow
    each other the closer the higher they stand. `sunward_m` gives the radius of the crossing from a lean in degrees, and
    each of `shades_m` the radius of a kind's shade from that. The rings of a kind follow those of the last from where these
    have filled their own shade and gone on for so many `spare` rows, one number a kind, or from the lean `to_deg` where one
    is given in place of None. They follow `lap_m` closer than a row, since tiles of two kinds roll and stray differently."""
    count = len(shades_m)
    spare, to_deg, leans, kinds = spare or [0]*count, to_deg or [None]*count, [], []
    lean, tilt, kind, beyond = .5*row_m[0]/sunward_m(0.), math.radians(tilt_deg), 0, 0
    while True:
        leans.append(math.degrees(lean))
        kinds.append(kind)
        radius, own, closer = sunward_m(leans[-1]), row_m[kind], 0.
        if to_deg[kind] is not None:
            done = leans[-1] >= to_deg[kind]
            if reach(lean, radius, own, tilt) >= shades_m[kind](radius):
                raise ValueError('a kind of tile hands its shade over beyond the edge of it')
        else:
            done = reach(lean, radius, own, tilt) >= shades_m[kind](radius)
            if done and beyond < spare[kind]:
                done, beyond = False, beyond+1
        if done:
            if kind == count-1:
                return np.array(leans), np.array(kinds)
            kind, closer, beyond = kind+1, lap_m, 0
        if lean > 1.4:
            raise ValueError('the rings lean over before they shade what they have to')
        step = (sunward_m(leans[-1]+.1)-sunward_m(max(leans[-1]-.1, 0.)))/math.radians(min(.2, leans[-1]+.1))
        seen = min(lean+tilt, math.asin(min(shades_m[-1](radius)/radius, 1.)))       # beyond the edge nothing needs covering
        lean += ((own+row_m[kind])/2-closer)/(radius+max(step, 0.)*math.tan(seen))


def follow(step_m, sunward_m, edge_m, tilt_deg, first_m):
    """The leans of one side's rings that cross toward the star at these radii, ring after ring from the middle, degrees.
    The first one lies `first_m` off the line to the star. Each is seen `step_m` beyond the last, one number a step, by a
    star that stands `tilt_deg` to the other side, or as far to it as that ring still has something to cover: the shade
    ends at `edge_m`, one number a ring. A ring that lies far out for its place, beyond a run of the other side, needs a
    smaller lean for that."""
    lean, tilt = np.empty(len(sunward_m)), math.radians(tilt_deg)
    lean[0] = first_m/sunward_m[0]
    for k in range(len(lean)-1):
        turned = min(tilt, math.asin(min(edge_m[k]/sunward_m[k], 1.))-lean[k])
        seen = lean[k]+turned
        lean[k+1] = math.asin((sunward_m[k]*math.sin(seen)+step_m[k]*math.cos(seen))/sunward_m[k+1])-turned
    return np.degrees(lean)


def _span(band, limit):
    """The radii each ring can hold with so much of its steering, or None where a ring finds none. A plane turns faster
    further out, so the share falls with the radius."""
    slower = np.maximum.accumulate(-band.share, 1)
    if (slower[:, 0] > limit).any() or (slower[:, -1] < -limit).any():
        return None
    return tuple(np.array([np.interp(x, *row) for row in zip(slower, band.node)]) for x in (-limit, limit))


def _least_radii(low, high, needs):
    """The least radius at which the last ring can lie when so many rings of one side and so many of the other are placed,
    each inside its band, (side, ring): two tables over both numbers, for a last ring of either side. None where they do
    not all fit."""
    n = low.shape[1]
    last = [np.full((n+1, n+1), np.inf) for _ in range(2)]
    last[0][1, 0], last[1][0, 1] = low[:, 0]
    for placed in range(2, 2*n+1):
        i = np.arange(max(0, placed-n), min(n, placed)+1)
        found = []
        for side, own in enumerate((i, placed-i)):
            m = own >= 1
            k, others = own[m]-1, placed-own[m]
            before = lambda table: table[k, others] if side == 0 else table[others, k]
            step = np.where(k > 0, needs.along[np.maximum(k-1, 0)], 0.)
            o = np.maximum(others-1, 0)
            change = np.where(others > 0, needs.across[k]+needs.across[o]+np.abs(needs.swing[k]-needs.swing[o]), 0.)
            at = np.maximum(np.minimum(before(last[side])+step, before(last[1-side])+change), low[side, k])
            row = np.full(len(i), np.inf)
            row[m] = np.where(at <= high[side, k], at, np.inf)
            found.append(row)
        if not np.isfinite(found).any():
            return None
        last[0][i, placed-i], last[1][i, placed-i] = found
    return last if min(last[0][n, n], last[1][n, n]) < np.inf else None


def _traced(last, needs):
    """The order that led to the least radii: side and ring, from the innermost outward."""
    n = len(last[0])-1
    placed, side, out = [n, n], int(last[1][n, n] < last[0][n, n]), []
    while True:
        k, others = placed[side]-1, placed[1-side]
        out.append((side, k))
        if sum(placed) == 1:
            return np.array(out[::-1])
        placed[side] -= 1
        at = tuple(placed)
        same = last[side][at]+(needs.along[k-1] if k > 0 else np.inf)
        o = others-1
        change = last[1-side][at]+(needs.across[k]+needs.across[o]+abs(needs.swing[k]-needs.swing[o]) if others else np.inf)
        side = side if same <= change else 1-side


def _steps(order, needs):
    """The room each ring of an order needs beyond the one before it."""
    if needs.steps is not None:
        return needs.steps
    (s, k), (t, m) = order[:-1].T, order[1:].T
    return np.where(s == t, needs.along[np.maximum(m-1, 0)],
                    needs.across[k]+needs.across[m]+np.abs(needs.swing[k]-needs.swing[m]))


def _settled(order, low, high, needs):
    """Radii for an order. Packing from the inside and from the outside bounds every ring; the middle of the two keeps all
    the room and leaves some on both sides. None where the bands are too narrow for that."""
    at, steps = tuple(order.T), np.concatenate(([0.], np.cumsum(_steps(order, needs))))
    inner = np.maximum.accumulate(low[at]-steps)+steps
    outer = np.minimum.accumulate((high[at]-steps)[::-1])[::-1]+steps
    return (inner+outer)/2 if (inner <= outer).all() else None


def blocks(needs, low, high):
    """Rings in runs of one side and then the other, by dynamic programming over how many of each are placed."""
    last = _least_radii(low, high, needs)
    return None if last is None else _traced(last, needs)


def alternate(needs, low, high):
    """The sides taking turns, each ring of one followed by its mirror ring of the other."""
    n = low.shape[1]
    order = np.stack([np.tile([0, 1], n), np.repeat(np.arange(n), 2)], 1)
    return None if _settled(order, low, high, needs) is None else order


ORDERS = dict(blocks=blocks, alternate=alternate)


def lay(charts, leans_deg, kinds, needs, order, *, missed=0., limit=1., within=1e-3):
    """The stack that uses the least share of the steering, `within` so much, or None where even `limit` of it cannot hold
    every ring. The leans come by side and ring, or once for both sides, and so does `missed`, as in bands. `order` is one
    of ORDERS, or a sequence of sides and rings to keep, as Stack.order."""
    n, alike = len(kinds), np.ndim(leans_deg) == 1 and np.ndim(missed) < 2
    leans, missed = (np.broadcast_to(np.asarray(x, float), (2, n)) for x in (leans_deg, missed))
    sides = [bands(charts, leans[s], kinds, missed[s]) for s in range(1 if alike else 2)]*(2 if alike else 1)

    def trial(share):
        spans = [_span(band, share) for band in sides]
        if None in spans:
            return None
        span = tuple(np.stack(x) for x in zip(*spans))
        found = ORDERS[order](needs, *span) if isinstance(order, str) else order
        return None if found is None or _settled(found, *span, needs) is None else (found, span)

    best, low, high = trial(limit), 0., limit
    if best is None:
        return None
    while high-low > within:
        middle = (low+high)/2
        found = trial(middle)
        if found is None:
            low = middle
        else:
            high, best = middle, found
    placed, span = best
    node = np.empty((2, n))
    node[placed[:, 0], placed[:, 1]] = _settled(placed, *span, needs)
    share, weight, off = np.stack([held(charts, leans[s], kinds, node[s], missed[s]) for s in (0, 1)], 1)
    return Stack(leans.copy(), np.asarray(kinds), node, share, weight, off, placed, high)
