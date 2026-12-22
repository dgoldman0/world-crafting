"""Rings kept on their paths through a year by light alone, and the room that leaves between them.

Three things pull at a stack that was laid out for a star in its plane. The star stands some degrees to one side and then
to the other, which lights the two sides of the stack unequally and dips the inner rings into the world's shadow for a
season. The outside body swings every orbit about its mean once and twice a month, neighbours a little differently. And
the stack as a whole tilts a little against the body's plane, since the planes cannot follow its slow turning, so the two
sides swing apart.

`settle` finds how each ring is launched and how its patches follow the seasons, so that the mean orbits of all rings
drift slowly together and none drifts from the others. It takes the light's effect from array_dynamics.light_per_turn,
sets the patches by the day against it, and corrects from what the flights show. `gather` lets the patches follow the
months too, so that rings lying next to each other swing alike, as far as the stack asks for it. That covers the part of the
swing that moves an orbit's far point. The rest would take far more light to stop, and the stack leaves it room.

The paths are planned as though the world cast no shadow, whose sudden kicks would set every tile of a ring on a path of
its own. `Field` then follows each ring as a whole, from several tiles spread round it, and gives its radius and its
height wherever a neighbour passes.

`steer` flies tiles along given paths in the light with its shadows, each setting its patches, its roll and its shingle a
little anew many times a turn by the gains of a linear regulator. With a light hand and perfect tiles it makes the plan:
paths that live with the shadow's kick, the same for every tile of a ring, and the settings that go with them. With a
firm hand it keeps tiles to that plan that are heavier than they believe and pushed unevenly.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
import math

import numpy as np
from numpy.polynomial import legendre
from scipy.interpolate import CubicSpline, make_interp_spline

from .array_dynamics import DAY, carry, light_per_turn, _cross, _dot, _unit

EVERY = 6                      # steps between the states that a mean orbit is taken from
DEGREE = 8                     # of the polynomial that stands for the slow part of a year's series
ALONG = 3                      # of the polynomial in the lean that the rings of a stack drift along together
SHAPE = slice(0, 3)            # the effects of light that patches answer: the radius at the nodes and the far point's drive
SWINGS = 5                     # powers of the lean that stand for how an outside body swings rings of every lean
NO_SHADOW = -1e9               # a radius that leaves the world without one, m
PIECES = 24                    # times a turn that a steering tile sets itself anew
GUST_H = 8.                    # how long an uneven push on a tile lasts before another takes its place
CROSSING = .1                  # cosine from the crossings of the rings within which a tile counts as at one
UNIT_M = 100.                  # of a tile's place off its path, in the regulator
UNITS = np.array([.1, .002, .002])                     # of its three trims: patches, roll and shingle, radians


@dataclass(frozen=True)
class Hand:
    """How hard a tile steers: the distances off its path that count as much as the trims beside them, in radius, along and
    across, m, against patches, roll and shingle, degrees, and the most it may add to its roll and its shingle."""
    aim_m: tuple
    effort: tuple
    most_deg: tuple = (.3, .3)


LIGHT_HAND = Hand((300., 3000., 100.), (.15, .1, .1))
FIRM_HAND = Hand((30., 300., 20.), (.3, .1, .1))


def _mean_rate(angle, days):
    return float(np.polyfit(days, np.unwrap(angle), 1)[0])


class Year:
    """What a sky means for every ring: how the months swing an orbit, how high the star stands, and how far it stands
    ahead of its own even motion."""

    def __init__(self, sky, longest_day=3.):
        self.sky, steps = sky, (len(sky.times)-1)//2
        self.k = 2*np.arange(0, steps, EVERY)
        t = self.days = sky.times[self.k]/DAY
        self.step_days, self.last = EVERY*sky.step/DAY, float(sky.times[-1]/DAY)
        self.pole, self.star = sky.pole[self.k], sky.star[self.k]
        waves = self._months(t)
        inside = (t > 1.5*longest_day) & (t < t[-1]-1.5*longest_day)     # clear of the ends an average round the orbit lacks
        x = lambda d: 2*np.asarray(d)/self.last-1
        self.basis = lambda d, order=0: np.stack([legendre.legval(x(d), legendre.legder(np.eye(DEGREE+1)[j], order)
                                                                 if order else np.eye(DEGREE+1)[j])
                                                  * (2/self.last)**order for j in range(DEGREE+1)], -1)
        terms = np.concatenate([self.basis(t), waves], 1)[inside]
        self.inside, self._slow = inside, np.linalg.pinv(terms)[:DEGREE+1]
        season = sky.season()[self.k]
        steady = np.stack([1+0*t, t/self.last-.5, *(f(j*season) for j in (1, 2) for f in (np.cos, np.sin))], 1)
        self._steady = np.linalg.pinv(np.concatenate([steady, waves], 1)[inside])[:2]
        self.star_ahead = sky.uneven(self.k)           # of its own even motion, radians: the planes turn evenly
        self.marks = np.linspace(0., self.last, int(round(self.last))+1)
        at = np.minimum(2*np.round(self.marks*DAY/sky.step).astype(int), 2*steps)
        star = sky.star[at]/np.linalg.norm(sky.star[at], axis=1)[:, None]
        self.height_deg = np.degrees(np.arcsin(np.sum(star*sky.pole[at], 1)))

    def _around(self, body):
        """Parts of a direction toward the star's first one and across it, in the plane that leans count from."""
        flat = body-np.sum(body*self.pole, 1)[:, None]*self.pole
        first = flat[0]-(flat[0]@self.pole.T)[:, None]*self.pole
        first = first/np.linalg.norm(first, axis=1)[:, None]
        return np.sum(flat*first, 1), np.sum(flat*np.cross(self.pole, first), 1)

    def _months(self, t):
        """The swings an outside body gives an orbit, as columns: from its angle off the star and, where its own orbit
        is no circle, from the phase of its distance."""
        if len(self.sky.bodies) < 2:
            return np.empty((len(t), 0))
        body = self.sky.bodies[0][1][self.k]
        x, y = self._around(body)
        a, b = self._around(self.star)
        month = _mean_rate(np.arctan2(y*a-x*b, x*a+y*b), t)
        pairs, far = [(1, 0), (2, 0), (3, 0), (4, 0)], np.linalg.norm(body, axis=1)
        phase = 0.
        if np.ptp(far) > 1e-3*far.mean():
            around, left = _mean_rate(np.arctan2(y, x), t), []
            tries = around*np.linspace(.97, 1.01, 81)
            for rate in tries:
                fit = np.stack([1+0*t, np.cos(rate*t), np.sin(rate*t)], 1)
                left.append(np.linalg.lstsq(fit, far, rcond=None)[1][0])
            phase = tries[int(np.argmin(left))]
            pairs += [(0, 1), (0, 2), (2, -1), (2, 1), (4, -1), (1, 1)]
        return np.stack([f((i*month+j*phase)*t) for i, j in pairs for f in (np.cos, np.sin)], 1)

    def slow(self, series):
        """The slow part of a series, time on its second axis from the last, as the terms of its polynomial."""
        return np.einsum('st,...tj->...sj', self._slow, series[..., self.inside, :])

    def slowly(self, series):
        """The slow part of a series as a series."""
        return np.einsum('ts,...sj->...tj', self.basis(self.days), self.slow(series))

    def middle(self, series):
        """The mean of a series beside its drift, the seasons and the months."""
        return self._steady[0]@series[..., self.inside, :]

    def drift(self, series):
        """How far a series drifts in a day beside the seasons and the months. One year tells a drift from its yearly wobble
        only on the mean of a ring and its mirror ring, on which the wobble takes opposite signs."""
        return self._steady[1]@series[..., self.inside, :]/self.last

    def mean_orbits(self, gm, side, q, v):
        """The orbits tiles are on, from states EVERY steps apart, averaged over the turn about each moment: the radius at
        the nodes, the far point toward the star and along the motion, the parts of the orbit's pole toward the star's even
        place, on the ring's own side, and aside of it where the star moves to, and the star's angle off the orbit's plane,
        radians. Arrays of (time, tile)."""
        pole, star = self.pole.T[:, :, None], self.star.T[:, :, None]
        q, v = np.moveaxis(q, 1, 0), np.moveaxis(v, 1, 0)
        h = _cross(q, v)
        size2 = _dot(h, h)
        up, far = h/np.sqrt(size2), _unit(q)-_cross(v, h)/gm
        sun, ahead = _unit(star-_dot(star, pole)*pole), self.star_ahead[:, None]
        even = np.cos(ahead)*sun-np.sin(ahead)*_cross(pole, sun)
        x, y = _dot(up, even)*side, _dot(up, _cross(pole, even))*side
        toward = _unit(star-_dot(star, up)*up)
        found = np.stack([size2/gm, _dot(far, toward), _dot(far, _cross(up, toward)), x, y,
                          np.arcsin(_dot(_unit(star), up))])
        a = (size2/gm/(1-_dot(far, far))).mean(0)
        turn = 2*np.pi*np.sqrt(a**3/gm)/DAY/self.step_days               # in samples
        for _ in range(3):
            found = _over_a_turn(found, turn)
        return found


def _over_a_turn(x, width):
    """Series averaged over the `width` samples about each moment, with straight lines between samples. The ends repeat
    the first and the last whole average."""
    n, j = x.shape[-2], np.arange(x.shape[-1])
    total = np.concatenate([0*x[..., :1, :], np.cumsum((x[..., 1:, :]+x[..., :-1, :])/2, -2)], -2)
    at = np.clip(np.arange(n)[:, None], width/2+1e-6, n-1-width/2-1e-6)

    def upto(u):
        i = np.minimum(u.astype(int), n-2)
        f = u-i
        a, b = x[..., i, j], x[..., i+1, j]
        return total[..., i, j]+f*a+f*f/2*(b-a)

    return (upto(at+width/2)-upto(at-width/2))/width


@dataclass
class Settled:
    """Tiles on paths they keep in a light without shadows: their settings and their launch, what light has to do to each
    orbit by the day, and how the star then stands to it. `left_m` is what is left of the slow motion that sets each apart
    from the others, as the most over the year, for the radius at the nodes and for both parts of the shape. `grown` is how
    each shape answers a change (_undone), and `light` what the light does to it."""
    rings: object
    node_m: np.ndarray
    shape: np.ndarray
    launch: dict
    wanted: np.ndarray = None
    height_deg: np.ndarray = None
    left_m: np.ndarray = None
    grown: np.ndarray = None
    light: object = None

    def state(self, sky):
        x = self.launch
        return self.rings.start(sky, self.node_m*x['scale']/(1-x['toward']), x['toward'], x['sideways'], x['tilt'],
                                x['aside'], x['ahead'])

    def with_shadow(self, year, radius_m):
        """The same rings in the light as it is. Their patches make up for the light that the world's shadow takes."""
        rings = self.rings.take(slice(None))
        rings.radius = radius_m
        light = Light(year.sky, rings, self.node_m, self.shape, np.abs(self.height_deg).max())
        rings.patches = light.levels(self.wanted, self.height_deg)
        return rings


class Light:
    """What light does to each orbit by the star's height over the plane that leans count from: the first three effects of
    light_per_turn, for the film and for the patches of each quarter, on an even grid of heights."""

    def __init__(self, sky, rings, node_m, shape, widest_deg, step_deg=.5):
        settings = np.stack([node_m, shape, *(getattr(rings, name) for name in rings.ROWS)])
        _, first, same = np.unique(settings, axis=1, return_index=True, return_inverse=True)
        self._same, own = same.ravel(), rings.take(first)
        self.grid = step_deg*np.arange(-math.ceil(widest_deg/step_deg), math.ceil(widest_deg/step_deg)+1)
        film, patches = zip(*(light_per_turn(sky, own, node_m[first], shape[first], h) for h in self.grid))
        self.film, self.patches = np.array(film)[:, SHAPE], np.array(patches)[:, SHAPE]  # by height, effect, ring, quarter

    def levels(self, wanted, height_deg):
        """The patches' levels, (mark, ring, quarter), with which light does what is `wanted` to each orbit, (effect,
        mark, ring), while the star stands at these heights, (mark, ring). Of all the ways it takes the least switching."""
        x = np.clip((height_deg-self.grid[0])/(self.grid[1]-self.grid[0]), 0., len(self.grid)-1.000001)
        i, ring = x.astype(int), self._same[None]
        f = (x-i)[..., None]
        film, rows = (y[i, :, ring]*(1-g)+y[i+1, :, ring]*g for y, g in ((self.film, f), (self.patches, f[..., None])))
        miss = np.moveaxis(wanted, 0, -1)-film                            # by mark, ring, effect
        return np.einsum('mreq,mre->mrq', rows, np.linalg.solve(rows@np.swapaxes(rows, -1, -2), miss[..., None])[..., 0])


def answer(year, first, second, nudge):
    """How fast each orbit's shape circles its rest, radians a day, from two flights that differ by a nudge of the far
    point toward the star at the launch."""
    apart = year.slow(second[1]-first[1])+1j*year.slow(second[2]-first[2])
    days = np.linspace(6., min(year.last-6., 150.), 60)
    angle = np.unwrap(np.angle(np.einsum('ds,sj->dj', year.basis(days), apart)/nudge), axis=0)
    return np.sum(angle*days[:, None], 0)/np.sum(days**2)


def _undone(year, off, grown, launch):
    """What light has to do besides, by the day, and the launch, to take back a motion of the radius at the nodes, as a
    share, and of both parts of the shape, (part, time, tile). A change of the shape does not last: the outside body turns
    it round and, twice a month, swaps it for its mirror image. `grown` says what each change has become, (time, tile,
    part, part of the change): for a slow motion the slow part of that, since the rest does no harm and takes far more
    light to stop."""
    due, by_mark = np.linalg.solve(grown, np.moveaxis(off[1:], 0, -1)[..., None])[..., 0], lambda x, order=0: CubicSpline(
        year.days, x)(year.marks, order)
    push = np.einsum('...ab,...b->...a', by_mark(grown), by_mark(due, 1))
    return -np.stack([by_mark(off[0], 1), push[..., 0], push[..., 1]])/DAY, dict(
        launch, scale=launch['scale']*(1-off[0, 0]), toward=launch['toward']-due[0, :, 0],
        sideways=launch['sideways']-due[0, :, 1])


def settle(year, rings, node_m, shape, *, ahead=0., by=None, rounds=(5, 7), tell=None):
    """Launches and patches that keep each tile's mean orbit at its radius, shape and lean through a year without shadows.

    Each round flies the year. The first rounds take out what a tile's own launch and steady settings cause: the circling
    of its shape about its rest, the growth of its orbit beside that of the others, and the miss of its lean and of its
    highest point. What is slow and left is the outside body's doing, nearly the same for rings that lean alike. Where its
    own path is no circle, the orbits also widen and narrow in about 400 days, by some kilometres where they lean little and
    by less where they lean more, and a single year sees a part of that as growth. In the last rounds the patches bring all
    tiles onto the mean of their slow motions, so that the stack drifts as one. Two flights with a nudge at the launch show
    how a shape answers. The rolls stay as they are: one year cannot tell the drift of a plane from its yearly wobble."""
    sky, gm, n = year.sky, rings.gm, len(rings.lean)
    full = lambda x: np.broadcast_to(np.asarray(x, float), n).copy()
    node_m, shape, lean, side = full(node_m), full(shape), np.abs(rings.lean), rings.side
    rings, flight = rings.take(slice(None)), by.carry if by else carry
    rings.radius = NO_SHADOW
    # What a smooth course over the leans takes of values at the rings, both sides alike.
    x = (lean-lean.mean())/max(np.ptp(lean)/2, .01)
    powers = np.stack([x**j for j in range(min(ALONG+1, len(np.unique(lean.round(3)))))], 1)
    smooth = np.linalg.pinv(powers).T@powers.T
    launch, nudge = dict(scale=full(1.), toward=shape.copy(), sideways=.02*shape, tilt=full(0.),
                         aside=-side*np.sin(lean)*year.star_ahead[0], ahead=full(ahead)), 2e-3
    light = Light(sky, rings, node_m, shape, np.abs(year.height_deg).max()+2.)
    rest, tipped = (light_per_turn(sky, rings, node_m, shape, sideways=x, patches=False)[0][SHAPE] for x in (0., nudge))
    fed = (tipped[0]-rest[0])/nudge                    # what light adds to an orbit whose far point rests aside of the star
    own, extra = np.zeros((3, n)), np.zeros((3, len(year.marks), n))                      # wanted beside the light at rest
    height = np.repeat(year.height_deg[:, None], n, 1)
    days = np.linspace(0., year.last, 120)
    curve, circling, grown, slowly = year.basis(days), None, None, None

    def flown(launch):
        q, v, *_ = flight(sky, rings, *Settled(rings, node_m, shape, launch).state(sky), keep=EVERY)
        return year.mean_orbits(gm, side, q, v)

    for turn in range(sum(rounds)+1):
        rest[0] = fed*shape*rest[1]/(rest[2]+own[2])   # so that light leaves the orbit its size where its shape rests
        wanted = (rest+own)[:, None]+extra
        rings.patches = light.levels(wanted, height)
        found = flown(launch)
        if turn == 0:
            circling = answer(year, found, flown(dict(launch, toward=launch['toward']+nudge)), nudge)
        if turn == rounds[0]:
            grown = np.stack([flown(dict(launch, **{k: launch[k]+nudge}))[1:3]-found[1:3]
                              for k in ('toward', 'sideways')])/nudge
            grown, slowly = (np.einsum('batn->tnab', x) for x in (grown, year.slowly(grown)))
        slow = year.slow(np.stack([found[0]/node_m-1, found[1]-shape, found[2]]))
        missed_lean, missed_aside = year.middle(found[3:5])
        apart = slow-slow@smooth
        left = np.abs(np.einsum('ds,csj->cdj', curve, apart)*node_m).max(1)
        if tell:
            tell(turn, left, launch, rings)
        if turn == sum(rounds):
            return Settled(rings, node_m, shape, launch, wanted, height, left, grown, light)
        # How the star stands to each orbit as flown, which sways with its lean.
        off = np.degrees(rings.lean-found[5])
        x = np.clip(year.marks/year.step_days, 0., len(off)-1.000001)
        i, f = x.astype(int), (x-x.astype(int))[:, None]
        height = off[i]*(1-f)+off[i+1]*f
        launch = dict(launch, tilt=launch['tilt']-side*(missed_lean-np.sin(lean))/np.cos(lean),
                      aside=launch['aside']-side*missed_aside)
        if turn < rounds[0]:                           # what the tile's own launch and steady settings do
            size, x, y = np.einsum('ds,csj->cdj', curve, slow)
            mean, growth = size.mean(0), np.polynomial.polynomial.polyfit(days, size, 1)[1]
            growth = growth-growth@smooth              # what all share, none has to give up
            # The resting shape and the circling about it, by least squares.
            z, waves = x+1j*y, np.exp(1j*circling*days[:, None])
            loose = (np.mean(waves.conj()*z, 0)-waves.mean(0).conj()*z.mean(0))/(1-np.abs(waves.mean(0))**2)
            resting = (z.mean(0)-loose*waves.mean(0)).real
            launch.update(scale=launch['scale']*(1-mean+growth*days.mean()), toward=launch['toward']-loose.real,
                          sideways=launch['sideways']-loose.imag)
            own[0] -= growth/DAY
            own[2] += (rest[2]+own[2])*np.clip(-resting/shape, -.5, .5)
        else:                                          # what sets it apart from the others
            more, launch = _undone(year, np.einsum('ds,csj->cdj', year.basis(year.days), apart), slowly, launch)
            extra = extra+more


class Field:
    """Rings followed as wholes, from the courses of several tiles spread round each: the radius, the height above the plane
    that leans count from, and the `flow`, by ring, place and day, where a ring crosses stated directions. Tiles stand as
    far apart there as their mean lag, their period over their number, times the flow: the speed they pass at, times what
    their lag there is of the mean one. It is None where it is not asked for. Directions are counted along the motion from
    the star's even place, in radians, and turn with it. `ring` numbers the ring of every tile.

    A ring that takes some days to turn swings within weeks, so few tiles pass a place just often enough. Curves of the
    fifth order through the passes of two tiles stand 5 to 10 m off the ring that twelve tiles show, and up to 100 m at
    times where it leans the most. Rings launched alike are off by the same, so what one closes on another comes out within
    10 m. One tile a ring misses its swing by kilometres."""

    def __init__(self, year, course, ring, places, flow=True):
        self.places, sky, q = np.asarray(places, float), year.sky, course.q
        k = 2*np.arange(len(q))
        t = sky.times[k]/DAY
        pole, star = sky.pole[k], sky.star[k]
        sun = star-np.sum(star*pole, 1)[:, None]*pole
        sun = sun/np.linalg.norm(sun, axis=1)[:, None]
        c, s = np.cos(sky.uneven(k))[:, None], np.sin(sky.uneven(k))[:, None]
        first = c*sun-s*np.cross(pole, sun)
        second = -np.cross(pole, first)                # along the motion of a retrograde ring at the star's side
        x, y, z = (np.einsum('tin,ti->tn', q, a) for a in (first, second, pole))
        self._angle = np.unwrap(np.arctan2(y, x), axis=0)
        self._seen = np.stack([np.broadcast_to(t[:, None], x.shape), np.linalg.norm(q, axis=1), z,
                               np.linalg.norm(course.v, axis=1)])
        rings = [np.flatnonzero(ring == j) for j in range(int(ring.max())+1)]
        self.days = np.arange(4., t[-1]-4., .5)
        shape = len(rings), len(self.places), len(self.days)
        self.radius, self.height, self.flow = np.empty(shape), np.empty(shape), np.empty(shape) if flow else None
        for j, tiles in enumerate(rings):
            passes = [self._passes(i) for i in tiles]
            for p in range(len(self.places)):
                found = np.concatenate([x[p] for x in passes], 1)
                who = np.repeat(np.arange(len(tiles)), [x[p].shape[1] for x in passes])
                order = np.argsort(found[0])
                found, who = found[:, order], who[order]
                if flow:
                    self.flow[j, p] = CubicSpline(found[0], found[3]*self._lag(found[0], who))(self.days)
                self.radius[j, p], self.height[j, p] = make_interp_spline(found[0], found[1:3], k=5, axis=1)(self.days)

    def _passes(self, i):
        """When tile i passes each of the directions, and its radius, height and speed there, by the curve through the six
        states about it."""
        angle, turn = self._angle[:, i], 2*np.pi
        turns = np.arange(math.floor((angle[3]-self.places.max())/turn), math.ceil((angle[-4]-self.places.min())/turn)+1)
        goal = (self.places[:, None]+turn*turns).ravel()
        at = np.clip(np.searchsorted(angle, goal), 3, len(angle)-3)[:, None]+np.arange(-3, 3)
        x, terms = angle[at], []
        for a in range(6):
            others = [b for b in range(6) if b != a]
            terms.append(np.prod([(goal-x[:, b])/(x[:, a]-x[:, b]) for b in others], 0))
        found = np.einsum('ga,rga->rg', np.stack(terms, 1), self._seen[:, at, i]).reshape(4, len(self.places), -1)
        inside = ((goal >= angle[3]) & (goal <= angle[-4])).reshape(len(self.places), -1)
        return [found[:, p, inside[p]] for p in range(len(self.places))]

    @staticmethod
    def _lag(time, who):
        """What the lag between tiles that follow each other is of its mean, at each of these passes, from the few tiles that
        pass in turn. How evenly those were launched drops out with the mean of each."""
        place = np.arange(len(time))/(who.max()+1)
        slope, level = np.polyfit(place, time, 1)
        off = time-level-slope*place
        for i in range(who.max()+1):
            off[who == i] -= off[who == i].mean()
        return CubicSpline(place, slope*place+off)(place, 1)/slope


def gather(year, settled, ring, near_deg, *, share=1., by=None, rounds=4, tell=None):
    """The same tiles with patches that also make rings lying next to each other swing alike. The outside body swings the
    shape of every orbit by its lean, and those of the two sides apart. Each ring gives up its own swing for the one that
    rings of both sides have on the average at the lean `near_deg`, one number a tile: that of the rings about its place in
    the stack. Where a stack has room to spare, rings may keep a part of their own swing, which spares their patches:
    `share` is the part they give up, one number or one a tile. Patches can shift where the far point lies. What a ring
    swings beside that they leave as it is. After the shift, each round takes out what is slow and left, so that the tiles
    of a ring stay on one curve."""
    sky, rings = year.sky, settled.rings
    flight, places = by.carry if by else carry, 2*np.pi*np.arange(8)/8
    q, v, *_ = flight(sky, rings, *settled.state(sky), keep=1)
    seen, one = Field(year, Course(q, v), ring, places, flow=False), np.unique(ring, return_index=True)[1]
    # A far point along the motion parts the radii at the two crossings of the rings, and one toward the star those round
    # the orbit as the cosine. What a ring swings is counted from the shape it is held at.
    own = np.einsum('p,jpt->jt', np.cos(places)*2/len(places), seen.radius)+.5j*(seen.radius[:, 2]-seen.radius[:, 6])
    own = own/settled.node_m[one][:, None]-settled.shape[one][:, None]
    lean, side = np.abs(rings.lean[one]), rings.side[one]
    x, near = lean/lean.max(), np.radians(np.asarray(near_deg)[one])/lean.max()
    many = min(SWINGS, len(np.unique(x.round(6))))
    alike = np.stack([x**j for j in range(many)], 1)
    apart = np.stack([side*x**j for j in range(1, many)], 1)
    common = np.linalg.lstsq(np.concatenate([alike, apart], 1), own, rcond=None)[0][:many]
    shift = CubicSpline(seen.days, own-np.stack([near**j for j in range(many)], 1)@common, axis=1)
    shift = shift(np.clip(year.days, seen.days[0], seen.days[-1])).T[:, ring]*share
    off = np.stack([0*shift.real, shift.real, shift.imag])                  # what each ring gives up

    def orbits(q, v):
        found = year.mean_orbits(rings.gm, rings.side, q, v)
        return np.concatenate([found[:1]/settled.node_m, found[1:3]])

    # All tiles of a ring get one schedule.
    of_ring = (ring == np.arange(len(one))[:, None])/np.bincount(ring)[:, None]
    grown = np.einsum('tnab,rn->trab', settled.grown, of_ring)[:, ring]
    goal = orbits(q[::EVERY], v[::EVERY])-off
    for turn in range(rounds+1):
        more, launch = _undone(year, off, grown, settled.launch)
        wanted, rings = settled.wanted+more, rings.take(slice(None))
        rings.patches = settled.light.levels(wanted, settled.height_deg)
        settled = replace(settled, rings=rings, launch=launch, wanted=wanted)
        if turn == rounds:
            return settled
        off = year.slowly(orbits(*flight(sky, rings, *settled.state(sky), keep=EVERY)[:2])-goal)
        if tell:
            tell(turn, np.abs(off*settled.node_m).max(1), launch, rings)
        if turn == 0:
            grown = np.einsum('abtn->tnab', year.slowly(np.einsum('tnab->abtn', grown)))


def _axes(q, v):
    """Outward, along and across directions at each state, arrays (time, 3, tile)."""
    q, v = np.moveaxis(q, 1, 0), np.moveaxis(v, 1, 0)
    out, across = _unit(q), _unit(_cross(q, v))
    return tuple(np.moveaxis(x, 0, 1) for x in (out, _cross(across, out), across))


def off_path(q, path_q, path_v):
    """How far tiles stand from their paths, m: in radius at the angle where each is, along the path and across its plane.
    All are arrays (time, 3, tile)."""
    out, along, across = _axes(path_q, path_v)
    a, b, c = (np.sum(q*x, 1) for x in (out, along, across))
    r, ahead = np.linalg.norm(path_q, axis=1), np.arctan2(b, a)
    climb = r*np.sum(path_v*out, 1)/np.sum(path_v*along, 1)
    return np.hypot(a, b)-r-climb*ahead, ahead*r, c


def _regulator(turned, trimmed, heavier, missed, weight, effort):
    """Gains that bring a tile back to its path at the least cost, piece by piece from the last. The arguments are how a
    piece turns a tile's place and speed off its path into those at its end, (piece, tile, 6, 6), what each trim adds,
    (.., 6, 3), and what a heavier tile and the plan itself add, (.., 6). Returns the trims for each number of the state,
    for being heavier and for what the plan misses, with all that is still to come in view."""
    pieces, n = turned.shape[:2]
    gain, known = np.empty((pieces, n, 3, 6)), np.empty((pieces, n, 3, 2))
    cost, slope = weight[-1], np.zeros((n, 6, 2))
    push = np.stack([heavier, missed], -1)
    for j in range(pieces-1, -1, -1):
        a, b = turned[j], trimmed[j]
        back = np.swapaxes(b, -1, -2)
        ahead = cost@push[j]+slope
        solved = np.linalg.solve(effort+back@cost@b, np.concatenate([back@cost@a, back@ahead], -1))
        gain[j], known[j] = solved[..., :6], solved[..., 6:]
        held = np.swapaxes(a-b@gain[j], -1, -2)
        cost, slope = weight[j]+np.swapaxes(a, -1, -2)@cost@(a-b@gain[j]), held@ahead
        cost = (cost+np.swapaxes(cost, -1, -2))/2
    return gain, known


@dataclass
class Course:
    """Where tiles go: their places and speeds at every step of the sky, (step, 3, tile). A course that was steered has its
    trims too, in UNITS, (piece, tile, 3), and the steps of a piece."""
    q: np.ndarray
    v: np.ndarray
    trims: np.ndarray = None
    piece: int = None

    def take(self, tiles):
        trims = None if self.trims is None else self.trims[:, tiles]
        return Course(self.q[:, :, tiles], self.v[:, :, tiles], trims, self.piece)


@dataclass
class Steered:
    """Flights that steered themselves: the course they flew, and one number a tile: the largest distances from the course
    they were given where rings cross and anywhere, m, and the most of the patches and of each trim that was used."""
    course: Course
    at_crossings_m: np.ndarray
    in_radius_m: np.ndarray
    along_m: np.ndarray
    across_m: np.ndarray
    patches: np.ndarray
    patches_added: np.ndarray
    roll_added_deg: np.ndarray
    shingle_added_deg: np.ndarray


def steer(year, rings, course, hand, *, by=None, heavier=0., uneven=0., most_patches=1., learning=.2, seed=0):
    """Fly tiles along a course and let each steer itself. A tile is `heavier` than it believes, as a share, one number or
    one a tile, and the push on it is `uneven` by a random share that lasts for GUST_H. Its patches may be switched as far as
    `most_patches`, one number or one a tile."""
    q, v = course.q, course.v
    sky, gm, n, flight = year.sky, rings.gm, q.shape[2], by.carry if by else carry
    whole = (len(sky.times)-1)//2
    a = 1/np.mean(2/np.linalg.norm(q, axis=1)-np.sum(v*v, 1)/gm, 0)
    rate = np.sqrt(gm/a**3)
    m = course.piece or int(round(float(np.mean(2*np.pi/rate))/PIECES/sky.step))
    pieces = (len(q)-1)//m
    at = m*np.arange(pieces+1)
    plan = np.zeros((pieces, n, 3)) if course.trims is None else course.trims
    axes = _axes(q[at], v[at])
    basis = np.stack(axes, -1)                                           # (piece, 3, tile, axis)
    scale = np.stack([np.full(n, UNIT_M)]*3+[UNIT_M*rate]*3, -1)

    def off(place, speed, j):                          # a tile's place and speed off its path at the start of piece j
        return np.concatenate([np.einsum('it,ita->ta', x-y[at[j]], basis[j]) for x, y in ((place, q), (speed, v))], -1)/scale

    levels = np.stack([rings.levels((m*j+m/2)/whole) for j in range(pieces)])             # (piece, tile, quarter)
    bare = rings.take(slice(None))
    bare.patches = levels[:1]                          # each piece sets its own

    def set_to(tile, levels, trims, load):
        out = bare.take(tile)
        out.patches, out.more_patches = levels[None], trims[..., 0]*UNITS[0]
        out.more_roll, out.shingle = trims[..., 1]*UNITS[1], out.shingle+trims[..., 2]*UNITS[2]
        out.loading = out.loading*load
        return out

    # What a piece makes of a small change at its start: none, six of the state, three trims and one of the weight.
    kinds, dense = 11, 1e-2
    ends, size = np.empty((pieces, kinds, n, 6)), max(1, 60000//(kinds*n))
    for low in range(0, pieces, size):
        some = np.arange(low, min(low+size, pieces))
        rows = np.meshgrid(some, np.arange(kinds), np.arange(n), indexing='ij')
        j, kind, tile = (x.ravel() for x in rows)
        place, speed = q[at[j], :, tile], v[at[j], :, tile]
        for axis in range(3):
            place = place+(kind == 1+axis)[:, None]*UNIT_M*basis[j, :, tile, axis]
            speed = speed+(kind == 4+axis)[:, None]*(UNIT_M*rate[tile])[:, None]*basis[j, :, tile, axis]
        trims = plan[j, tile]+np.stack([kind == 7+t for t in range(3)], -1)
        *_, place, speed = flight(sky, set_to(tile, levels[j, tile], trims, 1+dense*(kind == 10)), place.T, speed.T,
                                  start=at[j], steps=m, keep=m)
        place, speed = (x.reshape(3, *rows[0].shape) for x in (place, speed))
        for i, k in enumerate(some):
            for c in range(kinds):
                ends[k, c] = off(place[:, i, c], speed[:, i, c], k+1)
    missed = ends[:, 0]
    turned, trimmed = (np.moveaxis(ends[:, i]-missed[:, None], 1, -1) for i in (slice(1, 7), slice(7, 10)))
    weighed = (ends[:, 10]-missed)/dense
    # The path itself climbs or sinks, so that a tile ahead of its place is off in radius at its angle.
    climb = np.sum(v[at]*axes[0], 1)/np.sum(v[at]*axes[1], 1)
    rows = np.zeros((pieces+1, n, 3, 6))
    rows[..., 0, 0], rows[..., 0, 1], rows[..., 1, 1], rows[..., 2, 2] = 1., -climb, 1., 1.
    rows = rows*(UNIT_M/np.array(hand.aim_m))[:, None]
    turns = np.array([1., math.radians(1.), math.radians(1.)])
    gain, known = _regulator(turned, trimmed, weighed, missed, np.swapaxes(rows, -1, -2)@rows,
                             np.diag((UNITS/(np.array(hand.effort)*turns))**2))

    draw, most = np.random.default_rng(seed), np.broadcast_to(np.asarray(most_patches, float), n)
    load, believed, state = 1+np.broadcast_to(np.asarray(heavier, float), n), np.zeros(n), np.zeros((n, 6))
    place, speed, limit = q[0], v[0], np.radians(hand.most_deg)/UNITS[1:]
    out_q, out_v, used = np.empty((at[-1]+1, 3, n)), np.empty((at[-1]+1, 3, n)), np.empty((pieces, n, 3))
    gusts = 1+uneven*draw.standard_normal((int(len(q)*sky.step/3600/GUST_H)+1, n))
    for j in range(pieces):
        trims = -np.einsum('tua,ta->tu', gain[j], state)-known[j, ..., 0]*believed[:, None]-known[j, ..., 1]
        there = plan[j, :, 0]*UNITS[0]
        trims[:, 0] = np.clip(trims[:, 0], np.minimum(-most-levels[j].min(-1)-there, 0.)/UNITS[0],
                              np.maximum(most-levels[j].max(-1)-there, 0.)/UNITS[0])
        trims[:, 1:] = np.clip(trims[:, 1:], -limit, limit)
        expected = (np.einsum('tab,tb->ta', turned[j], state)+np.einsum('tau,tu->ta', trimmed[j], trims)+missed[j]
                    + weighed[j]*believed[:, None])
        gust = gusts[int((at[j]+m/2)*sky.step/3600/GUST_H)]
        now = set_to(np.arange(n), levels[j], plan[j]+trims, load/gust)
        there = slice(at[j], at[j]+m)
        out_q[there], out_v[there], place, speed = flight(sky, now, place, speed, start=at[j], steps=m, keep=1)
        state, used[j] = off(place, speed, j+1), trims
        believed = believed+learning*np.sum(weighed[j]*(state-expected), -1)/np.sum(weighed[j]**2, -1)
    out_q[-1], out_v[-1] = place, speed
    path = q[:at[-1]+1]
    away = np.abs(off_path(out_q, path, v[:at[-1]+1]))
    pole = sky.pole[2*np.arange(len(path))]
    height = np.abs(np.einsum('si,sit->st', pole, path))/np.linalg.norm(path, axis=1)
    crossing = height < CROSSING*np.sin(np.abs(rings.lean))
    added = np.abs(used*UNITS).max(0)
    full = np.abs(levels+((plan+used)[..., :1]*UNITS[0])).max((0, 2))
    return Steered(Course(out_q, out_v, plan+used, m), np.where(crossing, away[0], 0.).max(0), *(x.max(0) for x in away),
                   full, added[:, 0], *np.degrees(added[:, 1:]).T)
