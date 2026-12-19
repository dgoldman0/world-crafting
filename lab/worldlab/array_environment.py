"""Versioned point-mass and finite-source environments for the flexible fleet."""
from __future__ import annotations

from functools import lru_cache
import math

import numpy as np

from protection.dynamics.flexible_optics import solar_disk_quadrature
from shared.constants import SPEED_OF_LIGHT
from .array_energy import fields, number


def vector(value, name, size=3):
    if (not isinstance(value, list) or len(value) != size
            or any(type(x) not in (float, int) or not math.isfinite(x) for x in value)):
        raise ValueError(f'{name} needs {size} finite numbers')
    return np.array(value, dtype=float)


def label(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name} needs a nonempty name')
    return value


def count(n, name, minimum=1):
    if type(n) is not int or n < minimum:
        raise ValueError(f'{name} must be an integer of at least {minimum}')
    return n


def _provider(state, duration, ephemeris):
    """All positions have a common, nonrotating frame and epoch before subtraction."""
    if not isinstance(state, dict):
        raise ValueError('a position provider must be an object')
    if ephemeris is not None:
        fields(state, ('de440s',))
        body = label(state['de440s'], 'de440s')
        return lambda t: ephemeris.state(body, t)[0]
    if 'fixed_m' in state:
        fields(state, ('fixed_m',))
        p = vector(state['fixed_m'], 'fixed_m')
        return lambda t: p
    fields(state, ('samples_s_m',))
    rows = state['samples_s_m']
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError('a position table needs at least two [second, x, y, z] rows')
    samples = np.array([vector(r, 'samples_s_m', 4) for r in rows])
    times = samples[:, 0]
    if times[0] > 0 or times[-1] < duration or not (np.diff(times) > 0).all():
        raise ValueError('position times must increase and span the full scenario')

    def at(t):
        if not times[0] <= t <= times[-1]:
            raise ValueError('position extrapolation')
        return np.array([np.interp(t, times, component) for component in samples[:, 1:].T])
    return at


class Environment:
    """An origin, a finite uniform star and explicitly selected perturbations and eclipses."""

    def __init__(self, spec, duration, rings, *, ephemeris=None):
        fields(spec, ('schema', 'frame', 'epoch_tdb', 'origin', 'bodies', 'star',
                      'perturbers', 'occluders'))
        if spec['schema'] != 'worldlab.array-environment/1':
            raise ValueError('unsupported array environment schema')
        self.frame = label(spec['frame'], 'frame')
        self.epoch = label(spec['epoch_tdb'], 'epoch_tdb')
        self.duration = number(duration, 'duration_s', positive=True)
        self.rings = count(rings, 'source_rings', 0)
        bodies = spec['bodies']
        if not isinstance(bodies, dict) or not bodies:
            raise ValueError('bodies must be a nonempty mapping')
        self.origin = label(spec['origin'], 'origin')
        star = spec['star']
        fields(star, ('body', 'spectrum', 'reference_distance_m', 'irradiance_w_m2'))
        self.star = label(star['body'], 'star body')
        if self.star == self.origin or not {self.star, self.origin} <= bodies.keys():
            raise ValueError('star and origin must name distinct bodies')
        self.spectrum = label(star['spectrum'], 'spectrum')
        self.distance = number(star['reference_distance_m'], 'reference_distance_m', positive=True)
        self.flux = number(star['irradiance_w_m2'], 'irradiance_w_m2', positive=True)
        self.positions, self.radii, self.gravity = {}, {}, {}
        for name, body in bodies.items():
            label(name, 'body')
            fields(body, ('gm_m3_s2', 'radius_m', 'state'))
            self.radii[name] = number(body['radius_m'], 'radius_m', positive=True)
            self.gravity[name] = float(number(body['gm_m3_s2'], 'gm_m3_s2', positive=True))
            self.positions[name] = _provider(body['state'], duration, ephemeris)
        if self.distance <= self.radii[self.star]:
            raise ValueError('flux reference must be outside the star')
        for group, forbidden in [('perturbers', self.origin), ('occluders', self.star)]:
            names = spec[group]
            if (not isinstance(names, list) or any(not isinstance(k, str) or k not in bodies for k in names)
                    or len(names) != len(set(names)) or forbidden in names):
                raise ValueError(f'invalid {group}')
        self.perturbers = tuple(spec['perturbers'])
        self.occluders = tuple(spec['occluders'])
        self.gm = self.gravity[self.origin]
        self.at = lru_cache(maxsize=16)(self._evaluate)

    def _evaluate(self, t):
        if not 0 <= t <= self.duration:
            raise ValueError('time outside scenario')
        centre = self.positions[self.origin](t)
        positions = {name: state(t) - centre for name, state in self.positions.items()}
        for name, pos in positions.items():
            if name != self.origin and np.linalg.norm(pos) <= self.radii[name] + self.radii[self.origin]:
                raise ValueError(f'{name} overlaps the origin body')
        r = positions[self.star]
        d = float(np.linalg.norm(r))
        # The ray tracer uses forward half-lines. Exclude spheres behind the source.
        blockers = [k for k in self.occluders if np.linalg.norm(positions[k]) < d]
        unit = r/d
        rays, weights = solar_disk_quadrature(unit, math.asin(self.radii[self.star]/d), self.rings)
        flux = self.flux*(self.distance/d)**2
        pressure = (self.flux/SPEED_OF_LIGHT*(self.distance/d)**2 / float(weights @ (rays @ unit)))
        return dict(directions=rays, weights=weights, pressure_Pa=pressure, irradiance_w_m2=flux,
                    perturbers=[dict(name=k, position_m=positions[k], gm_m3_s2=self.gravity[k])
                                for k in self.perturbers],
                    occluders=[dict(name=k, position_m=positions[k], radius_m=self.radii[k])
                               for k in blockers])

    def fleet_options(self):
        return dict(source=self.at, gravitational_parameter_m3_s2=self.gm,
                    perturbing_bodies=lambda t: self.at(t)['perturbers'],
                    occluders=lambda t: self.at(t)['occluders'])
