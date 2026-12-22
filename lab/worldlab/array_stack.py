"""The order of the rings in a stack: where each can hold its plane with the star, and whether they all fit.

A retrograde ring's plane turns with the star at one radius, and a ring that leans further needs a larger one. The
rolls that clearance leaves a tile move that radius a little either way, so each ring has a band of radii it can hold.
All the rings of a stack cross on one line, at the nodes, where each needs a radius of its own. `fly_kinds` flies each
kind of tile over radii and leans, unrolled and with its two extreme rolls, `slow` and `fast`, and `charts` fits the
result. `order` then places the rings from the middle outward, the two sides taking turns, a stated gap apart at the
nodes, and finds the least share of the steering that holds them all.

Neighbours on one side also have to share their shape closely, or their near sides meet. `nesting` finds the
eccentricity each ring is held at, by a little more or less light, and that changes how fast its plane turns: an orbit
with its long axis across the line of nodes turns faster by 6 e^2 of the rate itself, at one node radius. `lay` goes round
the two until they agree.

Radii here are at the nodes, a(1-e^2), unless named otherwise. A share of steering is -1 at the full slow roll, +1 at
the full fast roll and 0 for tiles kept unrolled.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
import math

import numpy as np
from numpy.polynomial.polynomial import polygrid2d

from .array_dynamics import Rings, at_rest, level_patches, settling
from .array_roll import around, free_roll

LEANS_DEG = (3., 6.5, 10., 14., 18., 22., 26.)
SHAPE_TURNS = 6.               # (1 + 4 e^2)/(1 - e^2)^2, the tide's turning of a plane at one node radius, to first order
ROLLS = (-1., 0., 1.)          # the shares of steering that are flown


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
    """One kind of tile: the drift of its rings' planes and their eccentricity by node radius and lean, unrolled and with
    either extreme roll. Smooth surfaces are fitted through the flown rings at their mean radii and leans. A ring that
    turns fast leaves the star behind within its flight, so the slow turners count most: they lie where a stack is laid.
    Rings of both sides enter alike, which averages away what one year's wobble adds to one side and takes from the other.
    The pole of an unrolled ring without lean stays put, and its fit holds that."""

    ORDERS = (3, 4)                                    # of the fit in the radius and in the lean
    SCALE_DEG_PER_DAY = .04

    def __init__(self, node_m, lean_deg, turning, eccentricity, inmost_m=0.):
        self.low, self.high = max(float(np.min(node_m)), inmost_m), float(np.max(node_m))
        self.middle, self.widest = (self.low+self.high)/2, float(np.max(lean_deg))
        self.fits, self.miss = [], 0.
        for roll, node, lean, turn, e in zip(ROLLS, node_m, lean_deg, turning, eccentricity):
            weight = 1/(1+(turn/self.SCALE_DEG_PER_DAY)**2)
            drift = turn*np.sin(np.radians(lean))
            near, pair = np.abs(turn) < self.SCALE_DEG_PER_DAY, []
            for value, first in ((drift, int(roll == 0)), (e, 0)):
                x, y = self._scaled(node, lean)
                powers = [(i, j) for i in range(self.ORDERS[0]) for j in range(first, self.ORDERS[1]+1)]
                terms = np.stack([x**i*y**j for i, j in powers], -1)
                found = np.linalg.lstsq(terms*weight[:, None], value*weight, rcond=None)[0]
                surface = np.zeros((self.ORDERS[0], self.ORDERS[1]+1))
                surface[tuple(np.transpose(powers))] = found
                pair.append(surface)
                if value is drift and near.any():
                    self.miss = max(self.miss, float(np.sqrt(np.mean((terms@found-value)[near]**2))))
            self.fits.append(pair)

    def _scaled(self, node, lean):
        return (np.asarray(node, float)-self.middle)/1e6, np.asarray(lean, float)/10

    def at(self, node_m, lean_deg, held=None, star_deg_per_day=0.):
        """For rings of these leans at these node radii, one row a lean, with the slow, the still and the fast tile: the
        drift of the pole against the star, deg/day, and the eccentricity. With `held`, an eccentricity for each lean, the
        rings are kept at it whatever their roll."""
        lean = np.minimum(np.abs(np.atleast_1d(np.asarray(lean_deg, float))), self.widest)
        drift, e = (np.array([polygrid2d(*self._scaled(node_m, lean), pair[k]).T for pair in self.fits]) for k in (0, 1))
        if held is not None:
            held = np.broadcast_to(np.asarray(held, float), lean.shape)[:, None]
            drift = drift+SHAPE_TURNS*star_deg_per_day*np.sin(np.radians(lean))[:, None]*(held**2-e**2)
        return drift, e

    def steering(self, node_m, lean_deg, held=None, star_deg_per_day=0.):
        """As `at`: the share of steering that stops each drift, and the ring's own eccentricity then."""
        (slow, still, fast), (e_slow, e_still, e_fast) = self.at(node_m, lean_deg, held, star_deg_per_day)
        share = np.where(still > 0, -still/np.maximum(still-slow, 1e-9), -still/np.maximum(fast-still, 1e-9))
        part = np.clip(np.abs(share), 0., 1.)
        return share, e_still+part*np.where(share < 0, e_slow-e_still, e_fast-e_still)


def fly_kinds(sky, gm, body_radius_m, kinds, steer, nodes_m, *, service_deg, shingle_deg, leans_deg=LEANS_DEG, passes=2,
              by=None):
    """Rings of each kind of tile, given as (push, loading), at every node radius and lean with each of ROLLS, all in one
    flight, on both sides of the stack, their patches set so that the orbits keep their size. Returns node radius, lean,
    turning and eccentricity, each by kind, roll and ring."""
    grid = (np.arange(len(kinds)), np.array(ROLLS), np.array([1., -1.]), np.asarray(nodes_m, float),
            np.asarray(leans_deg, float))
    kind, turn, side, r, lean = (x.ravel() for x in np.meshgrid(*grid, indexing='ij'))
    rolls = steer.at(turn)
    pull, rate = sky.tide_strength()
    pressure = sky.pressure/float(np.mean(np.sum(sky.star**2, 1)))
    push, loading = np.array([k[0] for k in kinds]), np.array([k[1] for k in kinds])[kind]
    guess, level = np.empty(len(r)), np.empty((len(r), 2))
    for k, (light, weight) in enumerate(kinds):
        own = kind == k
        ring = dict({name: x[own] for name, x in rolls.items()}, service_deg=service_deg, lean_deg=lean[own],
                    body_over_node=body_radius_m/r[own])
        guess[own] = settling(light, weight, r[own], gm, pressure, rate, pull, **ring)
        level[own] = level_patches(light, 0., guess[own], **ring)
    rings = Rings(gm, body_radius_m, push, loading, side*lean, kind=kind, service_deg=service_deg, shingle_deg=shingle_deg,
                  day_patches=level[:, 0], night_patches=level[:, 1], **rolls)
    flown = at_rest(sky, rings, r, guess, passes, by)
    return np.array([flown[k] for k in ('node_m', 'lean_deg', 'turning_deg_per_day', 'eccentricity')]).reshape(
        4, len(kinds), len(ROLLS), -1)


def charts(flights, inmost_m):
    """A chart of each kind from the flights of one or more start dates together. No ring is laid inside the radius
    `inmost_m` its kind of tile was sized for."""
    together = np.concatenate(flights, -1)
    return [Chart(*together[:, k], inmost_m=inmost) for k, inmost in enumerate(inmost_m)]


@dataclass
class Stack:
    """One side of a stack, from the middle outward. The other side's rings lie a gap further out, ring by ring."""
    lean_deg: np.ndarray
    kind: np.ndarray               # which chart each ring flies
    node_m: np.ndarray             # radius at the nodes
    share: np.ndarray              # steering used
    eccentricity: np.ndarray       # the ring's own, before it is held
    steering_share: float          # the least that holds every ring


@dataclass
class Bands:
    """For each ring, one row, along even steps of its node radius: the share of steering that holds it there and the
    eccentricity it has by itself."""
    node: np.ndarray
    share: np.ndarray
    eccentricity: np.ndarray

    def at(self, node_m):
        """The share and the eccentricity of each ring at its own radius."""
        step = (self.node[:, 1]-self.node[:, 0])
        x = np.clip((node_m-self.node[:, 0])/step, 0, self.node.shape[1]-1.000001)
        i, row = x.astype(int), np.arange(len(x))
        return tuple(v[row, i]*(1-(x-i))+v[row, i+1]*(x-i) for v in (self.share, self.eccentricity))


def bands(charts, leans, kinds, held=None, star=0., samples=600):
    """The bands of rings with these leans and kinds of tile, kept at the eccentricities `held` where they are given."""
    leans, kinds = np.asarray(leans, float), np.asarray(kinds)
    node, share, e = (np.empty((len(leans), samples)) for _ in range(3))
    for k, chart in enumerate(charts):
        own = kinds == k
        if own.any():
            node[own] = np.linspace(chart.low, chart.high, samples)
            share[own], e[own] = chart.steering(node[own][0], leans[own], None if held is None else held[own], star)
    return Bands(node, share, e)


def reach(lean_rad, radius_m, row_m, tilt_rad):
    """How far from the line to the star a ring's tiles reach, half a row beyond its middle, where it crosses toward the
    star and the star stands `tilt_rad` to the ring's own side."""
    seen = lean_rad-tilt_rad
    return radius_m*np.sin(seen)+row_m/2*np.cos(seen)


def rows(row_m, sunward_m, shade_m, tilt_deg):
    """The leans of one side's rings, up to the one that still reaches the edge of the shade when the star stands
    `tilt_deg` to their own side. Seen from the star, neighbours lie a row apart, less the slant of a tile's width. A ring
    also crosses further out than the one inside it, and to a star on the other side that step opens the row, so rings
    follow each other the closer the higher they stand. `sunward_m` gives the radius of the crossing from a lean in
    degrees, and `shade_m` the shade's radius from that."""
    leans, lean, tilt = [], .5*row_m/sunward_m(0.), math.radians(tilt_deg)
    while True:
        leans.append(math.degrees(lean))
        radius = sunward_m(leans[-1])
        shade = shade_m(radius)
        if reach(lean, radius, row_m, tilt) >= shade:
            return np.array(leans)
        if lean > 1.4:
            raise ValueError('the rings lean over before they shade what they have to')
        step = (sunward_m(leans[-1]+.1)-sunward_m(max(leans[-1]-.1, 0.)))/math.radians(min(.2, leans[-1]+.1))
        seen = min(lean+tilt, math.asin(min(shade/radius, 1.)))       # beyond the shade's edge nothing needs covering
        lean += row_m/(radius+max(step, 0.)*math.tan(seen))


def place(band, limit, gap_m):
    """Rings from the middle outward, each at least two gaps beyond the one before, with the gap between for the other
    side's ring. Packing from the inside and from the outside bounds every ring; the middle of the two keeps all the
    gaps and leaves room on both sides. None where the bands are too narrow for that. A gap may be given for each ring."""
    size, row = np.abs(band.share), np.arange(len(band.share))
    gap, open_to = np.broadcast_to(np.asarray(gap_m, float), len(row)), size <= limit
    if not open_to.any(1).all():
        return None

    def edge(at, beyond):                              # where the share passes the limit, between two samples
        inside, outside = size[row, at], size[row, beyond]
        part = np.where(outside > inside, (limit-inside)/np.where(outside > inside, outside-inside, 1.), 0.)
        return band.node[row, at]+part*(band.node[row, beyond]-band.node[row, at])

    first, last = open_to.argmax(1), size.shape[1]-1-open_to[:, ::-1].argmax(1)
    inner, outer = edge(first, np.maximum(first-1, 0)), edge(last, np.minimum(last+1, size.shape[1]-1))-gap
    steps = 2*np.concatenate(([0.], np.cumsum(gap[:-1])))
    inner = np.maximum.accumulate(inner-steps)+steps
    outer = np.minimum.accumulate((outer-steps)[::-1])[::-1]+steps
    return (inner+outer)/2 if (inner <= outer).all() else None


def order(charts, leans_deg, kinds, gap_m, *, limit=1., held=None, star=0.):
    """The stack that uses the least share of its steering, or None where even `limit` of it cannot hold every ring.
    `held` gives the eccentricities the rings are kept at and `star` the star's motion, deg/day."""
    band = bands(charts, leans_deg, kinds, held, star)
    best = place(band, limit, gap_m)
    if best is None:
        return None
    low, high = 0., limit
    while high-low > 1e-3:
        middle = (low+high)/2
        trial = place(band, middle, gap_m)
        if trial is None:
            low = middle
        else:
            high, best = middle, trial
    share, e = band.at(best)
    share[0] = 0.                                      # the middle pair has a neighbour outside on both sides: no roll
    return Stack(np.asarray(leans_deg, float), np.asarray(kinds), best, share, e, high)


def widest_gap(charts, leans_deg, kinds, *, limit=1., most_m=4000., held=None, star=0.):
    """The largest gap at the nodes that `limit` of the steering holds, in metres; 0 where none does."""
    band = bands(charts, leans_deg, kinds, held, star)
    low, high = 0., most_m
    while high-low > 1.:
        middle = (low+high)/2
        low, high = (middle, high) if place(band, limit, middle) is not None else (low, middle)
    return low


def nesting(stack, far_need_m, sunward_need_m):
    """The eccentricities the rings are held at so that each passes the next one out on its side by the stated needs,
    on the far side and at the sunward crossing. Returns them with the largest share by which light has to move one
    from its own value, or None where two neighbours cannot be parted.

    An eccentricity that grows outward brings the far sides together, and one that shrinks the sunward sides. Going
    outward from the middle, and again inward from the edge, each ring keeps its own value or the nearest one the ring
    before allows. The mean of the two passes shares a change between the rings on both sides of it."""
    node, own = stack.node_m, stack.eccentricity
    far_need, sun_need = (np.broadcast_to(np.asarray(x, float), len(node)) for x in (far_need_m, sunward_need_m))

    def outward(k, inner):
        return (1-node[k]/(node[k-1]/(1-inner)+sun_need[k]), node[k]/(node[k-1]/(1+inner)+far_need[k])-1)

    def inward(k, outer):                              # for the ring k-1, inside ring k
        return (node[k-1]/(node[k]/(1+outer)-far_need[k])-1, 1-node[k-1]/(node[k]/(1-outer)-sun_need[k]))

    out, back = own.copy(), own.copy()
    for k in range(1, len(node)):
        least, most = outward(k, out[k-1])
        if least > most:
            return None
        out[k] = min(max(own[k], least), most)
    for k in range(len(node)-1, 0, -1):
        least, most = inward(k, back[k])
        back[k-1] = min(max(own[k-1], least), most)
    held = (out+back)/2
    for k in range(1, len(node)):                      # the bounds curve a little: settle the mean onto them
        least, most = outward(k, held[k-1])
        held[k] = min(max(held[k], least), most)
    return held, float(np.max(np.abs(held-own)/own))


def lay(charts, leans_deg, kinds, gap_m, needs, extra, *, star, limit=1., rounds=12):
    """Order and nesting together: the stack, the eccentricities it is held at and the share of push that holds them.
    `needs` gives, from a stack, the far and the sunward distance neighbours on one side need, and `extra`, from a stack
    and the eccentricities it is held at, the room each ring needs beyond the gap where it crosses its mirror ring."""
    stack, held = order(charts, leans_deg, kinds, gap_m, limit=limit), None
    for _ in range(rounds):
        if stack is None:
            return None
        found = nesting(stack, *needs(stack))
        if found is None:
            return None
        settled = held is not None and np.max(np.abs(found[0]-held)) < 2e-5
        if settled:
            break
        held = found[0] if held is None else (held+found[0])/2
        stack = order(charts, leans_deg, kinds, gap_m+extra(stack, held), limit=limit, held=held, star=star)
    if stack is None:
        return None
    found = nesting(stack, *needs(stack))
    return None if found is None else (stack, *found)
