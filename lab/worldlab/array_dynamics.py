"""How rings of the array drift: the pull of outside bodies, and the push of light on rolling tiles.

`Sky` holds the outside bodies and the star along the flight, from the pinned ephemeris or on stated circles. `carry`
flies many rings at once, one tile standing for each, from any step of a sky to any other. `fly` takes them through the
whole of it, and `measure` reads two things from the flight: how fast each ring's plane turns against the star, and the
eccentricity light holds it at. Every ring shares a yearly wobble, as the plane of the outside body's orbit swings
against the star's path. A straight line through one year takes that wobble for a drift and sets the two sides of a
stack apart, so the fit carries the wobble beside the trend. What one year still mixes of the two has opposite signs on
the two sides and leaves the mean of a ring and its mirror. A star that runs ahead of its even motion for half of a year
would look like a drift too, so planes are measured against its even place.

`light_per_turn` adds up what light does to an orbit in one turn, by the same law of light that the flights use, for the
film and for the patches on each quarter of the orbit. `settling` guesses from it the eccentricity a ring settles at, so
that its flight starts near it.

The shingle turns a little of the push along the motion, back by day and on by night. By night the films ahead have
weakened it, so a ring left alone spirals inward. A tile that leans further along its motion by night than by day stops
this by itself, and `steadying` finds by how much. The same push along the motion drives the far point toward the star
or from it. The orbit's axis turns against the star at a steady rate, which leaves a small rest aside of the line to the
star, and there the light that a film absorbs feeds the orbit a little. `steadying` counts that too.

Left out: the pull of one ring's tiles on another and their shadows beyond the count of array_film, outside bodies'
shadows, the origin's uneven gravity, and the heat a film radiates.
"""
from __future__ import annotations

import copy
import math
from types import SimpleNamespace

import numpy as np

from shared.constants import SPEED_OF_LIGHT
from .array_film import GRID
from .array_roll import free_roll

DAY = 86400.
RATES = np.radians([x for x in np.arange(-3., 3.01, .05) if abs(x) >= .4])     # turns a day of a circling, none slow


def _dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def _cross(a, b):
    return np.stack([a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]])


def _unit(a):
    return a/np.sqrt(_dot(a, a))


def _at(table, k):
    """Rows of a table of vectors as columns beside the rings: one row for all of them, or a row for each."""
    return table[k].T if np.ndim(k) else table[k][:, None]


class Sky:
    """The star, the outside bodies and the pole that leans are measured from, at every half step of a flight."""

    def __init__(self, times_s, star, bodies, pole, flux_w_m2, flux_at_m, star_radius_m):
        if len(times_s) % 2 == 0:
            raise ValueError('a sky holds whole steps and the points midway')
        self.times, self.star, self.pole = times_s, star, pole
        self.bodies = bodies                          # list of (GM, positions)
        self.step = float(times_s[2]-times_s[0])
        self.pressure = flux_w_m2/SPEED_OF_LIGHT*flux_at_m**2
        self.star_radius = star_radius_m

    @staticmethod
    def times(days, step_s):
        return np.arange(2*int(round(days*DAY/step_s))+1)*step_s/2

    @classmethod
    def ephemeris(cls, days, step_s, *, origin='moon', around='earth', star='sun', epoch='2026-10-04', flux_w_m2,
                  flux_at_m, star_radius_m):
        """Point masses from the pinned DE440s kernel. Leans are measured from the origin's orbit about `around`."""
        from contextlib import closing
        from protection.dynamics.ephemeris import BODY_GM, Ephemeris
        t = cls.times(days, step_s)
        with closing(Ephemeris(epoch=epoch)) as source:
            home, home_v = source.state(origin, t)
            main, main_v = source.state(around, t)
            sun = source.state(star, t)[0]-home
        pole = np.cross(home-main, home_v-main_v)
        return cls(t, sun, [(BODY_GM[around], main-home), (BODY_GM[star], sun)],
                   pole/np.linalg.norm(pole, axis=1)[:, None], flux_w_m2, flux_at_m, star_radius_m)

    @classmethod
    def circles(cls, days, step_s, *, star, bodies=(), flux_w_m2, flux_at_m, star_radius_m):
        """The star and outside bodies on circles in one plane. Each is dict(gm, distance_m, period_s, phase_deg)."""
        t = cls.times(days, step_s)

        def path(b):
            a = 2*np.pi*t/b['period_s']+math.radians(b.get('phase_deg', 0.))
            return b['distance_m']*np.stack([np.cos(a), np.sin(a), 0*a], -1)

        sun = path(star)
        return cls(t, sun, [(b['gm'], path(b)) for b in bodies]+[(star['gm'], sun)],
                   np.tile([0., 0., 1.], (len(t), 1)), flux_w_m2, flux_at_m, star_radius_m)

    def tide(self, k, q):
        total = 0.
        for gm, path in self.bodies:
            p = _at(path, k)
            d = p-q
            total = total+gm*(d/_dot(d, d)**1.5-p/_dot(p, p)**1.5)
        return total

    def tide_strength(self):
        """The mean of the bodies' summed GM/d^3, 1/s^2, and the star's mean rate round the pole, rad/s."""
        pull = sum(gm*float(np.mean(np.linalg.norm(p, axis=1)**-3.)) for gm, p in self.bodies)
        angle = self._longitude()
        return pull, float((angle[-1]-angle[0])/(self.times[-1]-self.times[0]))

    def _longitude(self):
        pole = self.pole
        across = self.star-np.sum(self.star*pole, 1)[:, None]*pole
        first = across[0]/np.linalg.norm(across[0])
        return np.unwrap(np.arctan2(np.sum(np.cross(first, across)*pole, 1), across@first))

    def season(self):
        """The star's angle round the pole from where its path crosses the plane that leans are measured from, which times
        the wobble of that plane. On a path within the plane, the angle from the star's first direction."""
        path = np.cross(self.star[0], self.star[len(self.star)//4])
        path = path/np.linalg.norm(path)*np.sign(path@self.pole[0])
        node = np.cross(path, self.pole)
        size = np.linalg.norm(node, axis=1)
        if size.min() < 1e-6:
            return self._longitude()
        node = node/size[:, None]
        return np.unwrap(np.arctan2(np.sum(np.cross(node, self.star)*self.pole, 1), np.sum(node*self.star, 1)))

    def uneven(self, steps):
        """How far the star stands ahead of an even motion round the origin, radians: Kepler's equation of the centre, with
        the shape of the star's path from its distance over the flight, which takes most of the star's year to show. A plane
        turns evenly and follows the even star."""
        gm, far = self.bodies[-1][0], np.linalg.norm(self.star, axis=1)
        turned = math.sqrt(gm/far.mean()**3)*self.times
        mean, c, s = np.linalg.lstsq(np.stack([1+0*turned, np.cos(turned), np.sin(turned)], 1), far, rcond=None)[0]
        e, m = math.hypot(c, s)/mean, math.atan2(s, -c)+turned[steps]
        return 2*e*np.sin(m)+1.25*e**2*np.sin(2*m)

    def waves(self, steps):
        """What swings an orbit about its trend, as columns to fit beside it: the season, once and twice round, and the
        first outside body's angle from the star, once and twice round."""
        angles, body = [self.season()[steps]], self.bodies[0][1][steps]
        star, pole = self.star[steps], self.pole[steps]
        if len(self.bodies) > 1:
            angles.append(np.arctan2(np.sum(np.cross(star, body)*pole, 1), np.sum(star*body, 1)-np.sum(star*pole, 1)
                                     * np.sum(body*pole, 1)))
        return [f(k*a) for a in angles for k in (1, 2) for f in (np.cos, np.sin)]


class Rings:
    """Settings of the rings of one flight, one entry a ring: the tile's loading, its shingle and how much steeper that
    gets by the middle of the night, its roll, and how far its patches are switched from rest: -1 is all off, 1 all on.
    The patches may be set for the sunward and the far half, or as `patches`, a level for each quarter of the orbit at
    even marks from the start of the sky to its end: an array (mark, ring, quarter), with straight lines between marks.
    The quarters are the sunward half on the way toward the star and away from it, and the far half likewise. `push` is
    the film's push round an orbit (array_film.film_push), or several of them: one for each ring, or any number with
    `kind` naming each ring's.

    A steering tile adds to these: `more_roll` to the angle of its roll, radians, away from the orbit's pole, and
    `more_patches` to every level."""

    ROWS = ('kind', 'lean', 'side', 'loading', 'night', 'day', 'back', 'shingle', 'steeper', 'more_roll', 'more_patches')

    def __init__(self, gm, radius_m, push, loading_kg_m2, lean_deg, *, kind=None, night_deg=0., day_deg=0., night_back=0.,
                 service_deg=25., shingle_deg=0., steeper_deg=0., day_patches=0., night_patches=0., patches=None):
        lean = np.atleast_1d(np.asarray(lean_deg, float))
        full = lambda x: np.broadcast_to(np.asarray(x, float), lean.shape)
        self.gm, self.radius = gm, radius_m
        self.lean, self.side = np.radians(lean), np.where(lean < 0, -1., 1.)
        self.push = np.asarray(push, float).reshape(-1, 3, GRID)
        if kind is None:
            kind = np.arange(len(self.push)) if len(self.push) > 1 else 0
        self.kind = np.broadcast_to(np.asarray(kind, int), lean.shape)
        if self.kind.min() < 0 or self.kind.max() >= len(self.push):
            raise ValueError('a ring names a film the flight lacks')
        self.loading = full(loading_kg_m2)
        self.night, self.day, self.back = np.radians(full(night_deg)), np.radians(full(day_deg)), full(night_back)
        self.shingle, self.steeper = np.radians(full(shingle_deg)), np.radians(full(steeper_deg))
        self.more_roll, self.more_patches = full(0.), full(0.)
        self.service = math.radians(service_deg)
        if patches is None:
            patches = np.stack([full(day_patches)]*2+[full(night_patches)]*2, -1)[None]
        self.patches = np.asarray(patches, float)
        if self.patches.ndim != 3 or self.patches.shape[1:] != (len(lean), 4):
            raise ValueError('patches come as a level for every mark, ring and quarter')

    def take(self, rows):
        """The same settings for a choice of the rings, each as often as it is named."""
        out = copy.copy(self)
        for name in self.ROWS:
            setattr(out, name, getattr(self, name)[rows])
        out.patches = self.patches[:, rows]
        return out

    def levels(self, part):
        """The patches' levels, one row a ring by quarter, at a part of the sky's length, one number or one a ring."""
        last = len(self.patches)-1
        x = np.clip(np.asarray(part, float), 0., 1.)*last
        i = np.minimum(x.astype(int), max(last-1, 0))
        f, ring = np.broadcast_to(x-i, self.lean.shape)[:, None], np.arange(len(self.lean))
        return (self.patches[i, ring]*(1-f)+self.patches[np.minimum(i+1, last), ring]*f)+self.more_patches[:, None]

    def light(self, sky, k, q, v, levels=None):
        """The push of light on each tile, m/s2, at half step k of the sky, one for all rings or one for each. The patches
        stand at `levels`, or where they are at that moment."""
        if levels is None:
            levels = self.levels(np.asarray(k)/max(len(sky.times)-1, 1))
        d = _at(sky.star, k)-q
        far2 = _dot(d, d)
        star = d/np.sqrt(far2)
        h, motion = _unit(_cross(q, v)), _unit(v)
        out = _cross(motion, h)
        r2 = _dot(q, q)
        up = _dot(star, q)                             # distance toward the star from the plane through the origin
        cos_u = np.clip(up/np.sqrt(r2*np.maximum(1-_dot(star, h)**2, 1e-12)), -1, 1)
        day = cos_u > 0
        free = free_roll(np.arccos(cos_u), self.night, self.day, self.back, self.service)
        chi = self.side*np.where(day, 1., -1.)*free+self.more_roll
        shingle = self.shingle+np.where(day, 0., self.steeper*cos_u**2)
        normal = np.sin(shingle)*motion+np.cos(shingle)*(np.cos(chi)*out-np.sin(chi)*h)
        mu = _dot(normal, star)
        x = (cos_u+1)*(GRID-1)/2
        i = np.minimum(x.astype(int), GRID-2)
        f = x-i
        reflected, absorbed, patches = (self.push[self.kind, s, i]*(1-f)+self.push[self.kind, s, i+1]*f for s in (0, 1, 2))
        # Patches switch where a tile crosses toward and away from the star, and the origin's shadow takes its light within
        # minutes. Both are averaged over the way it goes in a step, half to either side, or the light of a turn would hang
        # on where the steps fall.
        reach, nearing = np.sqrt(_dot(v, v))*sky.step/2, _dot(motion, star)
        ahead = np.clip(.5+nearing*np.sqrt(r2)/(2*reach), 0., 1.)
        ring, quarter = np.arange(len(day)), np.where(day, 0, 2)
        reflected = reflected+patches*(levels[ring, quarter]*ahead+levels[ring, quarter+1]*(1-ahead))
        clear = 1.
        if (up < 0).any():
            reach = np.maximum(reach, -up*sky.star_radius/np.sqrt(far2))                 # the star's disc blurs the edge too
            along = (_dot(q, motion)-up*nearing)/np.sqrt(np.maximum(1-nearing**2, 1e-12))
            inside = np.sqrt(np.maximum(self.radius*abs(self.radius)-np.maximum(r2-up**2-along**2, 0.), 0.))
            dark = np.maximum(np.minimum(along+reach, inside)-np.maximum(along-reach, -inside), 0.)/(2*reach)
            clear = np.where(up < 0, 1-dark, 1.)
        load = sky.pressure/far2/self.loading*np.abs(mu)*clear
        return -load*(absorbed*star+2*reflected*mu*normal)

    def start(self, sky, sunward_radius_m, eccentricity, sideways=0., tilt=0., aside=0., ahead=0.):
        """Retrograde states on orbits whose sunward crossing lies at this radius, each ring leaning by its angle from the
        sky's plane and by `tilt` more, radians. The far point of the orbit lies toward the star by `eccentricity` and
        along the motion there by `sideways`. The orbit's pole stands `aside` of the plane through the star and the sky's
        pole, radians, on the side to which the star moves, and the tile `ahead` of the crossing along its orbit."""
        pole, sun = sky.pole[0], sky.star[0]
        s = sun-(sun@pole)*pole
        s = s/np.linalg.norm(s)
        along = -np.cross(pole, s)
        up = np.cos(self.lean+tilt)*s[:, None]+np.sin(self.lean+tilt)*pole[:, None]
        r = np.broadcast_to(np.asarray(sunward_radius_m, float), self.lean.shape)
        speed = np.sqrt(self.gm*(1-np.asarray(eccentricity))/r)
        q, v = r*up, speed*along[:, None]+np.asarray(sideways)*self.gm/(r*speed)*up
        if np.any(aside):                              # about the line to the crossing
            v = v+np.sin(aside)*_cross(up, v)+(1-np.cos(aside))*(_dot(up, v)*up-v)
        if np.any(ahead):                              # along its own ellipse
            h = _cross(q, v)
            node, out = _dot(h, h)/self.gm, _unit(q)
            on, e = _cross(_unit(h), out), _cross(v, h)/self.gm-out
            there, on = np.cos(ahead)*out+np.sin(ahead)*on, np.cos(ahead)*on-np.sin(ahead)*out
            pace, near = np.sqrt(self.gm/node), 1+_dot(e, there)
            q, v = node/near*there, pace*(near*on-_dot(e, on)*there)
        return q, v


def carry(sky, rings, q, v, start=0, steps=None, keep=None):
    """Fly the rings by fourth-order Runge-Kutta steps, from step `start` of the sky, one for all rings or one for each,
    through `steps` steps or to the sky's end. Returns the places and speeds of every `keep`th step, the first among them,
    and the last place and speed. The steps drain an orbit's energy as the fifth power of their length: near 19,000 km
    from the Moon by 90 m of radius a day at 5,400 s and by 3 m at 2,700 s."""
    dt, whole, start = sky.step, (len(sky.times)-1)//2, np.asarray(start)
    steps = whole-int(start.max()) if steps is None else steps
    if start.min() < 0 or start.max()+steps > whole:
        raise ValueError('a flight stays within its sky')
    keep = keep or max(1, round(DAY/dt))
    places, speeds = [], []
    for j in range(steps):
        if j % keep == 0:
            places.append(q), speeds.append(v)
        k, levels = 2*(start+j), rings.levels((start+j+.5)/whole)
        pull = lambda k, x, w: -rings.gm*x/_dot(x, x)**1.5+sky.tide(k, x)+rings.light(sky, k, x, w, levels)
        a1 = pull(k, q, v)
        v2 = v+dt/2*a1
        a2 = pull(k+1, q+dt/2*v, v2)
        v3 = v+dt/2*a2
        a3 = pull(k+1, q+dt/2*v2, v3)
        v4 = v+dt*a3
        a4 = pull(k+2, q+dt*v3, v4)
        q, v = q+dt/6*(v+2*v2+2*v3+v4), v+dt/6*(a1+2*a2+2*a3+a4)
    return np.array(places), np.array(speeds), q, v


def fly(sky, rings, q, v, keep=None):
    """Fly the rings along the whole sky. Returns the kept steps, one a day unless `keep` says every how many, as half
    steps of the sky, with positions and speeds."""
    keep = keep or max(1, round(DAY/sky.step))
    places, speeds, _, _ = carry(sky, rings, q, v, keep=keep)
    return 2*keep*np.arange(len(places)), places, speeds


def fits(sky, steps):
    """What `measure` takes from the sky at the kept steps: the direction of the star's even place in the plane that leans
    are measured from, the direction across it, the weights that sum a quantity to its trend a day beside the shared
    wobble, and the circling of a ring's eccentricity at each of RATES."""
    pole, sun, ahead = sky.pole[steps], sky.star[steps], sky.uneven(steps)[:, None]
    toward = sun-np.sum(sun*pole, 1)[:, None]*pole
    toward = toward/np.linalg.norm(toward, axis=1)[:, None]
    toward = np.cos(ahead)*toward-np.sin(ahead)*np.cross(pole, toward)
    days = sky.times[steps]/DAY
    terms = np.stack([1+0*days, days, *sky.waves(steps)], 1)
    return toward, np.cross(pole, toward), np.linalg.pinv(terms, rtol=None)[1], np.exp(1j*np.outer(days, RATES))


def measure(sky, gm, steps, q, v):
    """For each ring, from its whole flight: the mean of its radius at the nodes and of its lean, how fast the lean grows
    and the plane turns against the star, how fast the orbit widens (`spiral_m_per_day`), and its eccentricity, counted
    toward the star (`eccentricity`) and along the motion (`sideways`) by where the far point lies. An outside body
    swings an orbit about its mean twice a month, so a ring is known by its means, and the radius at launch can lie 1 to
    2% off them. A ring launched off its resting eccentricity circles it for the whole flight. The fit parts the resting
    value from that circling: `loose` and `loose_sideways` are its value at the launch, and `swing` its size."""
    toward, along, weight, wave = fits(sky, steps)
    sun, h = sky.star[steps], np.cross(q, v, axis=1)
    size = np.linalg.norm(h, axis=1)
    h = h/size[:, None]
    on, off = np.einsum('tim,ti->tm', h, toward), np.einsum('tim,ti->tm', h, along)
    angle = np.unwrap(np.arctan2(off, on), axis=0)
    r = np.linalg.norm(q, axis=1)
    e = ((np.sum(v*v, 1)-gm/r)[:, None]*q-np.sum(q*v, 1)[:, None]*v)/gm
    across = sun[:, :, None]-np.einsum('tim,ti->tm', h, sun)[:, None]*h
    across = across/np.linalg.norm(across, axis=1)[:, None]
    path = -np.sum(e*across, 1)-1j*np.sum(e*np.cross(h, across, axis=1), 1)
    # Least squares of a rest and a circling about it, for every rate at once. The rate that explains most is kept.
    mean, slant = path.mean(0), wave.mean(0)
    found, free = wave.conj().T@path/len(steps)-np.outer(slant.conj(), mean), 1-np.abs(slant)**2
    best = np.argmax(np.abs(found)**2/free[:, None], 0)
    loose = found[best, np.arange(path.shape[1])]/free[best]
    rest = mean-loose*slant[best]
    lean = np.degrees(np.arcsin(np.clip(np.hypot(on, off), 0., 1.)))
    return dict(node_m=np.mean(size**2, 0)/gm, lean_deg=lean.mean(0), leaning_deg_per_year=365.25*(weight@lean),
                turning_deg_per_day=np.degrees(weight@angle), spiral_m_per_day=weight@(1/(2/r-np.sum(v*v, 1)/gm)),
                eccentricity=rest.real, sideways=rest.imag, loose=loose.real, loose_sideways=loose.imag,
                swing=np.abs(loose))


def flown(sky, rings, q, v, by=None):
    """The measurements of a flight, flown by this module or `by` compiled code (array_flights.Flights)."""
    return by.measure(sky, rings, q, v) if by else measure(sky, rings.gm, *fly(sky, rings, q, v))


class Launch:
    """The launch that puts each ring on a wanted mean orbit: its mean radius at the nodes and its mean lean, with its
    eccentricity at rest. Every flight shows by how much the launch missed, and `correct` takes that out of the next."""

    def __init__(self, node_m, guess):
        self.node = np.asarray(node_m, float)
        self.toward = np.broadcast_to(np.asarray(guess, float), self.node.shape).copy()
        self.sideways, self.scale, self.tilt = np.zeros_like(self.node), np.ones_like(self.node), np.zeros_like(self.node)

    def state(self, sky, rings):
        return rings.start(sky, self.node*self.scale/(1-self.toward), self.toward, self.sideways, self.tilt)

    def correct(self, rings, flown):
        self.scale *= self.node/flown['node_m']
        self.toward = np.clip(self.toward-flown['loose'], 0., .6)
        self.sideways = self.sideways-flown['loose_sideways']
        self.tilt = self.tilt+rings.side*(np.abs(rings.lean)-np.radians(flown['lean_deg']))


def light_per_turn(sky, rings, node_m, shape, height_deg=0., *, sideways=0., points=360, patches=True):
    """What light does to the orbits of rings in a second, as means over one turn, by the law of light the flights use.
    The far point lies toward the star by the eccentricity `shape` and along the motion there by `sideways`, and the star
    stands `height_deg` above the plane that leans count from, one number for all or one a ring. Returns the film's work
    with its patches at rest, an array (effect, ring), and that of the `patches` fully switched on by the quarter where
    they act, (effect, ring, quarter), or None where they are left out. The effects are the growth of the radius at the
    nodes, as a share of it, the drive of the far point toward the star and along the motion there, and the turning of the
    orbit's pole, radians: away from the stack's middle, and forward with the star."""
    n, u = len(rings.lean), 2*np.pi*(np.arange(points)+.5)/points-np.pi
    node, e, f, height = (np.broadcast_to(np.asarray(x, float), n)[:, None] for x in (node_m, shape, sideways,
                                                                                      np.radians(height_deg)))
    lean, c, sn = rings.lean[:, None], np.cos(u), np.sin(u)
    top = np.stack([np.cos(lean), 0*lean, np.sin(lean)])                 # the sunward crossing, the star along x
    ahead = np.array([0., -1., 0.])[:, None, None]                       # and the motion there
    out, on = c*top+sn*ahead, c*ahead-sn*top
    near = 1-e*c-f*sn
    r, pace = node/near, np.sqrt(rings.gm/node)
    q, v = r*out, pace*(near*on+(f*c-e*sn)*out)
    time = r**2/np.sum(r**2, 1, keepdims=True)
    far = float(np.mean(np.sum(sky.star**2, 1)**-1.)**-.5)
    still = SimpleNamespace(star=far*np.concatenate([np.cos(height), 0*height, np.sin(height)], 1), pressure=sky.pressure,
                            star_radius=sky.star_radius, step=sky.step)
    ring = np.repeat(np.arange(n), points)
    many, flat = rings.take(ring), lambda x: np.broadcast_to(x, (3, n, points)).reshape(3, -1)
    film, *lit = (many.light(still, ring, flat(q), flat(v), np.tile(on, (len(ring), 1))).reshape(3, n, points)
                  for on in np.eye(5 if patches else 1, 4, -1))
    pole, size = _cross(top, ahead+0*top), np.sqrt(rings.gm*node)

    def effects(push):
        spin = _cross(q, push)/size
        drive = -(2*_dot(push, v)*q-_dot(push, q)*v-_dot(q, v)*push)/rings.gm
        return time*np.stack([2*_dot(spin, pole), _dot(drive, top), _dot(drive, ahead),
                              rings.side[:, None]*_dot(spin, top), -rings.side[:, None]*_dot(spin, ahead)])

    return effects(film).sum(-1), np.stack([effects(x-film).sum(-1) for x in lit], -1) if lit else None


def steadying(sky, rings, node_m, shape):
    """How much steeper the shingle has to get by the middle of the night, radians, so that light leaves an orbit its size
    while the patches rest. The orbit's shape rests where the turning of its axis undoes what light drives it to, and the
    drive along the motion, which holds the far point toward the star, gives the rate of that turning."""
    trial, rate = rings.take(slice(None)), []
    for trial.steeper in (0*rings.shingle, rings.shingle):
        _, toward, along, *_ = light_per_turn(sky, trial, node_m, shape, patches=False)[0]
        rate.append(light_per_turn(sky, trial, node_m, shape, sideways=-shape*toward/along, patches=False)[0][0])
    return rings.shingle*rate[0]/(rate[0]-rate[1])


def settling(sky, rings, node_m, passes=3):
    """A starting guess for the eccentricity light holds a ring at. Near 20,000 km from the Moon it comes within a tenth
    of the flown one up to a lean of 16 degrees and falls a third short at 26. The push drives the far point round
    against the star at a steady rate; the star's motion and the turning of the ring's long axis by the outside bodies
    carry it on. For a retrograde ring whose period is a tenth of the outside body's, the higher terms of lunar theory
    (Delaunay's series for the apse, with the ratio of the periods reversed in sign) leave about a third of the
    first-order turning."""
    pull, rate = sky.tide_strength()
    carried, guess = rate+.35*.75*pull/np.sqrt(rings.gm/np.asarray(node_m, float)**3), 0*rings.lean
    for _ in range(passes):
        guess = -light_per_turn(sky, rings, node_m, guess, points=90)[0][2]/carried
    return guess
