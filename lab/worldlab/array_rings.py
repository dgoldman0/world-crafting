"""Whole rings averaged over an orbit: the sunlight their tiles absorb and the heat they send to the world.

A fleet is a few populations of tiles, each sharing one orbit shape and one roll law. An orbit's plane passes through
the world's centre with its apoapsis on the star's side, where radiation pressure holds a ring's forced eccentricity,
and the star stands at a stated elevation above the plane. A tile's normal starts radial and rolls about the direction
of motion by the law the loading comparison uses (array_loading.roll_law).

At each step in time round the orbit a tile absorbs its film's share of the light crossing it, less the light the
tiles ahead of it take (`light_share`, stated for the sunward and the far half, 1 where none is taken) and none in
the world's shadow. It
returns that heat at once, `inward_share` of it from the face toward the world, each face a Lambertian emitter. The
heat reaching the world is integrated over the part of the sphere the face sees, its day and night sides kept apart.

Left out: how absorptance varies with incidence, the storage of heat round the orbit, the star's angular size at the
shadow's edge, and what the films return of the world's own light and infrared.
"""
from __future__ import annotations

import math

import numpy as np

from .array_energy import fields, number
from .array_environment import count, label
from .array_loading import roll_law

STEPS = 360                    # samples round an orbit; finer grids move the averages by 0.3% at 20,000 km, 1.5% at 3,000 km
ZENITH, AZIMUTH = 16, 48       # nodes over the part of the sphere a tile sees
AREAS = {'global': ('day', 'night'), 'day': ('day',), 'night': ('night',)}


def landing(radius_m, distance_m, normal, star, *, zenith=ZENITH, azimuth=AZIMUTH):
    """The shares of one face's emission that land on the world's day and night sides, for faces at `distance_m`
    from its centre. Axes are the tile's own: x radially outward, y along the motion, z normal to the orbit. `normal`
    is the emitting face's outward normal and `star` the direction to the star, one row a face."""
    distance_m, normal, star = np.asarray(distance_m, float), np.atleast_2d(normal), np.atleast_2d(star)
    x, w = np.polynomial.legendre.leggauss(zenith)
    horizon = radius_m/distance_m
    c = horizon[:, None] + (1-horizon[:, None])*(x+1)/2                      # cosine from the point beneath the tile
    dc = (1-horizon[:, None])*w/2
    s = np.sqrt(1-c**2)
    az = 2*np.pi*(np.arange(azimuth)+.5)/azimuth
    shape = c.shape + (azimuth,)
    point = np.stack([np.broadcast_to(c[..., None], shape), s[..., None]*np.cos(az), s[..., None]*np.sin(az)], -1)
    d = distance_m[:, None]
    gap = np.sqrt(radius_m**2 + d**2 - 2*radius_m*d*c)
    arriving = (d*c-radius_m)/gap
    path = radius_m*point
    path[..., 0] -= distance_m[:, None, None]
    leaving = np.maximum(np.einsum('nzac,nc->nza', path, normal), 0.)/gap[..., None]
    share = leaving*(arriving*dc*radius_m**2/gap**2)[..., None]/np.pi*(2*np.pi/azimuth)
    lit = np.einsum('nzac,nc->nza', point, star) > 0
    return (share*lit).sum((1, 2)), (share*~lit).sum((1, 2))


def ring_heat(ring, film, flux, radius_m, *, steps=STEPS):
    """One population's orbit averages for each square metre of film: the heat absorbed and the parts of it that land
    on the world's day and night sides, W/m2 of film."""
    fields(ring, ('sunward_radius_m', 'eccentricity', 'star_elevation_deg', 'roll_deg', 'service_half_angle_deg',
                  'ramp_deg', 'light_share', 'inward_share'), ('tile', 'count', 'source'))
    apo, e = (number(ring[k], k) for k in ('sunward_radius_m', 'eccentricity'))
    if e >= 1 or apo*(1-e)/(1+e) <= radius_m:
        raise ValueError('a ring needs an eccentricity below 1 and a near point above the world')
    if type(ring['star_elevation_deg']) not in (int, float) or not abs(ring['star_elevation_deg']) < 90:
        raise ValueError('star_elevation_deg must lie between -90 and 90')
    beta = math.radians(ring['star_elevation_deg'])
    fields(ring['light_share'], ('sunward', 'far'))
    light = [number(ring['light_share'][k], f'light_share {k}') for k in ('sunward', 'far')]
    inward = number(ring['inward_share'], 'inward_share')
    if max(*light, inward) > 1:
        raise ValueError('light_share and inward_share are fractions')
    u = 2*np.pi*(np.arange(steps)+.5)/steps - np.pi                          # from the sunward crossing
    r = apo*(1-e)/(1-e*np.cos(u))
    time = r**2/np.sum(r**2)                                                 # equal areas in equal times
    chi = roll_law(u, ring['roll_deg'], ring['service_half_angle_deg'], ring['ramp_deg'])
    normal = np.stack([np.cos(chi), 0*u, -np.sin(chi)], -1)
    star = np.stack([np.cos(u)*math.cos(beta), -np.sin(u)*math.cos(beta), 0*u+math.sin(beta)], -1)
    shadowed = (star[:, 0] < 0) & (r*np.sqrt(np.maximum(1-star[:, 0]**2, 0)) < radius_m)
    ahead = np.where(np.cos(u) > 0, light[0], light[1])
    absorbed = film.absorptance*flux*np.abs(np.sum(normal*star, -1))*ahead*~shadowed
    inner, outer = landing(radius_m, r, -normal, star), landing(radius_m, r, normal, star)
    return dict(absorbed_w_m2=float(time @ absorbed), mean_radius_m=float(time @ r), **{
        side: float(time @ (absorbed*(inward*inner[i] + (1-inward)*outer[i]))) for i, side in enumerate(('day', 'night'))})


def fleet_heat(fleet, types, flux, radius_m):
    """The beam through the filter's film and the glow of every population, on the terms of an energy budget."""
    fields(fleet, ('filter', 'world_absorbs', 'agreement', 'rings'))
    name = label(fleet['filter'], 'filter')
    if name not in types:
        raise ValueError(f'unknown filter tile {name}')
    clear, dimmed = types[name].undimmed.transmittance, types[name].film.transmittance
    if clear <= 0:
        raise ValueError('the filter passes no beam to the world')
    fields(fleet['world_absorbs'], ('starlight', 'infrared'))
    takes = {k: number(v, f'world_absorbs {k}') for k, v in fleet['world_absorbs'].items()}
    fields(fleet['agreement'], ('beam', *AREAS))
    agreement = {k: number(v, f'agreement {k}') for k, v in fleet['agreement'].items()}
    if max(*takes.values(), *agreement.values()) > 1:
        raise ValueError('world_absorbs and agreement are fractions')
    if not isinstance(fleet['rings'], list) or not fleet['rings']:
        raise ValueError('a fleet needs at least one ring population')
    if not any(isinstance(ring, dict) and ring.get('tile') == name for ring in fleet['rings']):
        raise ValueError(f'no ring population carries the filter tile {name}')
    rows, surface = [], 4*math.pi*radius_m**2
    for ring in fleet['rings']:
        if not isinstance(ring, dict) or ring.get('tile') not in types:
            raise ValueError('each ring population names a tile type')
        tile, n = types[ring['tile']], count(ring.get('count'), 'count')
        heat = ring_heat(ring, tile.film, flux, radius_m)
        area = n*tile.summary['membrane_area_m2']
        rows.append(dict(tile=ring['tile'], count=n, film_area_m2=area, mass_kg=n*tile.body.mass_kg,
                         absorbed_w=heat['absorbed_w_m2']*area, mean_radius_m=heat['mean_radius_m'],
                         day_w=heat['day']*area, night_w=heat['night']*area))
    total = {k: sum(row[k] for row in rows) for k in ('film_area_m2', 'mass_kg', 'absorbed_w', 'day_w', 'night_w')}
    glow = {area: sum(total[side+'_w'] for side in sides)/(surface*len(sides)/2) for area, sides in AREAS.items()}
    normal_beam = flux*clear
    beam = {'global': normal_beam/4, 'day': normal_beam/2, 'night': 0.}
    return dict(filter=name, full_beam_normal_w_m2=normal_beam, beam_scale=round(dimmed/clear, 12), full_beam_w_m2=beam,
                glow_w_m2=glow, world_absorbs=takes, agreement=agreement, rings=rows, total=total,
                unresolved=['the world\'s own light and infrared returned by the films', 'starlight redirected by the films',
                            'absorptance at oblique incidence', 'change in the world\'s cross-section with height'])


def tie_budget(energy, derived):
    """The scenario's energy section with each row's beam and glow taken from the fleet. A row names its `area` as
    global, day or night. `from-array` takes the derived value. A number is refused unless it agrees with the derived
    one within the fleet's stated `agreement`: one share for the beam, which the film fixes, and one for the glow of
    each area. Every other return stays as the row states it."""
    near = derived['agreement']

    def settle(value, own, name, within):
        if value == 'from-array':
            return own
        if abs(number(value, name) - own) > within*own:
            raise ValueError(f'{name} is declared as {value:g}, where the array gives {own:.4g}; the fleet states an '
                             f'agreement within {within:g} of it')
        return value

    if not isinstance(energy, dict) or not isinstance(energy.get('budgets'), list):
        raise ValueError('energy needs a list of budgets')
    out = dict(energy, budgets=[],
               beam_scale=settle(energy.get('beam_scale'), derived['beam_scale'], 'beam_scale', near['beam']))
    for row in energy['budgets']:
        area = row.get('area') if isinstance(row, dict) else None
        if not isinstance(area, str) or area not in AREAS:
            raise ValueError(f"with a fleet, a budget's area is one of {sorted(AREAS)}, where {area!r} was given")
        takes = derived['world_absorbs'] if row.get('basis') == 'deposited' else dict(starlight=1., infrared=1.)
        full = derived['full_beam_w_m2'][area]*takes['starlight']
        glow = derived['glow_w_m2'][area]*takes['infrared']
        returns = row.get('returns_w_m2')
        if not isinstance(returns, dict) or returns.get('glow') is None:
            raise ValueError(f'the {area} budget states its glow, or from-array, beside a fleet')
        out['budgets'].append(dict(
            row, full_beam_w_m2=settle(row.get('full_beam_w_m2'), full, f'{area} full_beam_w_m2', near['beam']),
            returns_w_m2=dict(returns, glow=settle(returns['glow'], glow, f'{area} glow', near[area]))))
    return out
