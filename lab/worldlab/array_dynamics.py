"""How rings of the array drift: the pull of outside bodies, and the push of light on rolling tiles.

`Sky` holds the outside bodies and the star along the flight, from the pinned ephemeris or on stated circles. `fly`
carries many rings at once, one tile standing for each, and `measure` reads two things from the flight: how fast each
ring's plane turns against the star, and the eccentricity light holds it at. Every ring shares a yearly wobble, as the
plane of the outside body's orbit swings against the star's path. A straight line through one year takes that wobble for
a drift and sets the two sides of a stack apart, so the fit carries the wobble beside the trend. What one year still
mixes of the two has opposite signs on the two sides and leaves the mean of a ring and its mirror.

`settling` guesses the eccentricity a ring settles at, so that its flight starts near it.

The shingle turns a little of the push along the motion, back by day and on by night. By night the films ahead have
weakened it, so a ring left alone spirals inward. `level_patches` finds the switching of the patches that stops this and
that holds the ring's eccentricity where the stack wants it.

Left out: the pull of one ring's tiles on another and their shadows beyond the count of array_film, outside bodies'
shadows, the origin's uneven gravity, and the heat a film radiates.
"""
from __future__ import annotations

import math

import numpy as np

from shared.constants import SPEED_OF_LIGHT
from .array_film import GRID
from .array_roll import around, free_roll

DAY = 86400.
RATES = np.radians([x for x in np.arange(-3., 3.01, .05) if abs(x) >= .4])     # turns a day of a circling, none slow


def _dot(a, b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def _cross(a, b):
    return np.stack([a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]])


def _unit(a):
    return a/np.sqrt(_dot(a, a))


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
            p = path[k][:, None]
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
    """Settings of the rings of one flight, one entry a ring: the tile's loading, its roll, and how far its patches are
    switched from rest on the sunward and the far half: -1 is all off, 1 all on. `push` is the film's push round an orbit
    (array_film.film_push), or several of them: one for each ring, or any number with `kind` naming each ring's."""

    def __init__(self, gm, radius_m, push, loading_kg_m2, lean_deg, *, kind=None, night_deg=0., day_deg=0., night_back=0.,
                 service_deg=25., shingle_deg=0., day_patches=0., night_patches=0.):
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
        self.loading, self.patches = full(loading_kg_m2), (full(day_patches), full(night_patches))
        self.night, self.day, self.back = np.radians(full(night_deg)), np.radians(full(day_deg)), full(night_back)
        self.service, self.shingle = math.radians(service_deg), math.radians(shingle_deg)

    def light(self, sky, k, q, v):
        """The push of light on each tile, m/s2."""
        d = sky.star[k][:, None]-q
        far2 = _dot(d, d)
        star = d/np.sqrt(far2)
        h, motion = _unit(_cross(q, v)), _unit(v)
        out = _cross(motion, h)
        r2 = _dot(q, q)
        up = _dot(star, q)                             # distance toward the star from the plane through the origin
        cos_u = np.clip(up/np.sqrt(r2*np.maximum(1-_dot(star, h)**2, 1e-12)), -1, 1)
        free = free_roll(np.arccos(cos_u), self.night, self.day, self.back, self.service)
        chi = self.side*np.where(cos_u > 0, 1., -1.)*free
        normal = math.sin(self.shingle)*motion+math.cos(self.shingle)*(np.cos(chi)*out-np.sin(chi)*h)
        mu = _dot(normal, star)
        x = (cos_u+1)*(GRID-1)/2
        i = np.minimum(x.astype(int), GRID-2)
        f = x-i
        reflected, absorbed, patches = (self.push[self.kind, s, i]*(1-f)+self.push[self.kind, s, i+1]*f for s in (0, 1, 2))
        reflected = reflected+patches*np.where(cos_u > 0, *self.patches)
        clear = 1.
        if (up < 0).any():                             # the origin's shadow, its edge blurred by the star's disc
            blur = np.maximum(-up*sky.star_radius/np.sqrt(far2), 1.)
            clear = np.where(up < 0, np.clip((np.sqrt(np.maximum(r2-up**2, 0.))-self.radius)/(2*blur)+.5, 0., 1.), 1.)
        load = sky.pressure/far2/self.loading*np.abs(mu)*clear
        return -load*(absorbed*star+2*reflected*mu*normal)

    def start(self, sky, sunward_radius_m, eccentricity, sideways=0., tilt=0.):
        """Retrograde states at the sunward crossing, each ring leaning by its angle from the sky's plane and by `tilt`
        more, radians. The far point of the orbit lies toward the star by `eccentricity` and along the motion there by
        `sideways`."""
        pole, sun = sky.pole[0], sky.star[0]
        s = sun-(sun@pole)*pole
        s = s/np.linalg.norm(s)
        along = -np.cross(pole, s)
        up = np.cos(self.lean+tilt)*s[:, None]+np.sin(self.lean+tilt)*pole[:, None]
        r = np.broadcast_to(np.asarray(sunward_radius_m, float), self.lean.shape)
        speed = np.sqrt(self.gm*(1-np.asarray(eccentricity))/r)
        return r*up, speed*along[:, None]+np.asarray(sideways)*self.gm/(r*speed)*up


def fly(sky, rings, q, v, keep=None):
    """Fly the rings along the sky by fourth-order Runge-Kutta steps. Returns the kept steps, one a day unless `keep`
    says every how many, with positions and speeds. The steps drain an orbit's energy as the fifth power of their length:
    near 19,000 km from the Moon by 90 m of radius a day at 5,400 s and by 3 m at 2,700 s."""
    dt = sky.step
    keep = keep or max(1, round(DAY/dt))
    pull = lambda k, x, w: -rings.gm*x/_dot(x, x)**1.5+sky.tide(k, x)+rings.light(sky, k, x, w)
    steps, places, speeds = [], [], []
    for j in range((len(sky.times)-1)//2):
        if j % keep == 0:
            steps.append(2*j), places.append(q), speeds.append(v)
        a1 = pull(2*j, q, v)
        v2 = v+dt/2*a1
        a2 = pull(2*j+1, q+dt/2*v, v2)
        v3 = v+dt/2*a2
        a3 = pull(2*j+1, q+dt/2*v2, v3)
        v4 = v+dt*a3
        a4 = pull(2*j+2, q+dt*v3, v4)
        q, v = q+dt/6*(v+2*v2+2*v3+v4), v+dt/6*(a1+2*a2+2*a3+a4)
    return np.array(steps), np.array(places), np.array(speeds)


def fits(sky, steps):
    """What `measure` takes from the sky at the kept steps: the star's direction in the plane that leans are measured from,
    the direction across it, the weights that sum a quantity to its trend a day beside the shared wobble, and the circling
    of a ring's eccentricity at each of RATES."""
    pole, sun = sky.pole[steps], sky.star[steps]
    toward = sun-np.sum(sun*pole, 1)[:, None]*pole
    toward = toward/np.linalg.norm(toward, axis=1)[:, None]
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


def at_rest(sky, rings, node_m, guess, passes=2, by=None):
    """Fly rings on the wanted mean orbits, once from the guess and again with each launch corrected. Returns the last
    flight's measurements."""
    launch = Launch(node_m, guess)
    for _ in range(passes):
        found = flown(sky, rings, *launch.state(sky, rings), by)
        launch.correct(rings, found)
    return found


def pushes(push, eccentricity=0., *, lean_deg=0., body_over_node=0., night_deg=0., day_deg=0., night_back=0.,
           service_deg=25.):
    """What light on each half of an orbit does to a ring, one row a ring, as orbit means against light pressure over
    loading: how hard it drives the far point round, and how hard, for each radian of shingle, it speeds the tiles on.
    Each comes for the film and for its resting patches: arrays of (sunward, far) by ring. `body_over_node` is the
    origin's radius over the ring's at the nodes, for its shadow."""
    u = around()
    column = lambda x: np.atleast_1d(np.asarray(x, float))[:, None]
    e, lean, c, sunward = column(eccentricity), np.radians(np.abs(column(lean_deg))), np.cos(u), np.cos(u) > 0
    free = free_roll(u, np.radians(column(night_deg)), np.radians(column(day_deg)), column(night_back),
                     math.radians(service_deg))
    chi = np.where(sunward, 1., -1.)*free
    r = 1/(1-e*c)                                       # against the radius at the nodes
    time = r**2/np.sum(r**2, 1, keepdims=True)
    reflected, absorbed, patches = (np.interp(c, np.linspace(-1, 1, GRID), p) for p in push)
    speed = np.sqrt(1-2*e*c+e*e)                        # against its mean; a tile stands square to its motion
    mu = np.cos(chi)*np.cos(lean)*(c-e)/speed-np.sin(chi)*np.sin(lean)
    lit = sunward | (r*np.sqrt(1-(c*np.cos(lean))**2) > column(body_over_node))
    size = np.abs(mu)*lit
    halves = lambda x: np.stack([np.sum(x*time*half, 1) for half in (sunward, ~sunward)], 1)
    # de/dt = (2 f_t r - f_r t)/v, its part along the motion at the sunward crossing. Along the motion the push of
    # reflected light is the shingle's sine of the push along the normal, back by day and on by night, and it widens the
    # orbit as the speed there. Absorbed light pushes away from the star, and a shingled tile catches more of it while
    # it flies toward the star than while it flies away, or less by night.
    outward, along = 2*size*mu*np.cos(chi)*c, -2*size*mu*speed
    caught = -np.sign(mu)*lit*absorbed*(np.sin(u)*np.cos(lean))**2/speed
    return dict(drive=halves(size*absorbed*np.cos(lean)*(1+np.sin(u)**2)+reflected*outward),
                drive_patches=halves(patches*outward), along=halves(reflected*along+caught),
                along_patches=halves(patches*along))


def level_patches(push, change=0., eccentricity=0., **ring):
    """How far to switch a ring's patches on the sunward and on the far half, one row a ring, so that its orbit neither
    widens nor shrinks and its eccentricity comes out `change` of itself larger than at rest. `ring` as in `pushes`."""
    p = pushes(push, eccentricity, **ring)
    change = np.broadcast_to(np.asarray(change, float), p['drive'][:, 0].shape)
    rows = np.stack([p['along_patches'], p['drive_patches']], 1)
    return np.linalg.solve(rows, np.stack([-p['along'].sum(1), change*p['drive'].sum(1)], 1)[..., None])[..., 0]


def settling(push, loading_kg_m2, radius_m, gm, pressure_Pa, star_rate_rad_s, tide_s2, **ring):
    """A starting guess for the eccentricity light holds a ring at. Near 20,000 km from the Moon it comes within a tenth
    of the flown one up to a lean of 16 degrees and falls a third short at 26. The push drives the far point round
    against the star at a steady rate; the star's motion and the turning of the ring's long axis by the outside bodies
    carry it on. For a retrograde ring whose period is a tenth of the outside body's, the higher terms of lunar theory
    (Delaunay's series for the apse, with the ratio of the periods reversed in sign) leave about a third of the
    first-order turning."""
    drive = pushes(push, **ring)['drive'].sum(1)
    motion = np.sqrt(gm/np.asarray(radius_m, float)**3)
    return drive*pressure_Pa/loading_kg_m2/(motion*radius_m)/(star_rate_rad_s+.35*.75*tide_s2/motion)
