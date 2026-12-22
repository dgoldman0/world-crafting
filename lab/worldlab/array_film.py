"""A tile's film by colour band, so that light other films have already filtered pushes and heats it by the right amount.

The bands come from lab/arrays/film_bands.json, written by lab/tools/film_bands.py. A film may carry a dimmer, which
turns away or absorbs an equal share of every band it passes, and patches at rest, half switched, that turn away an equal
share too and can add as much again or take it back. `films_ahead` counts the films light has crossed before it
reaches a tile, from how far the tiles of a sheet overlap: on the sunward half of an orbit, part of the ring's own sheet;
on the far half, the whole sunward sheet as well.

The tables hold normal incidence. Averaging over a band smooths the fringes of a thin film, which raises the reflected
share behind one like film by 2% and behind three by 5%. Films of other kinds ahead are counted as like films.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import json
from pathlib import Path

import numpy as np

from .array_energy import fields, number

BANDS = Path(__file__).resolve().parents[1]/'arrays/film_bands.json'
SCHEMA = 'worldlab.film-bands/1'
GRID = 401                     # even steps of cos u at which a film's push round an orbit is tabled


@lru_cache(maxsize=1)
def table(path=BANDS):
    data = json.loads(Path(path).read_text())
    if data.get('schema') != SCHEMA:
        raise ValueError(f'{path}: expected schema {SCHEMA}')
    return data


@dataclass(frozen=True)
class Film:
    """Shares of each band reflected from the outer and the inner face and passed either way."""
    sunlight: np.ndarray
    outer: np.ndarray
    inner: np.ndarray
    passed: np.ndarray
    kg_m2: float
    name: str
    patches: np.ndarray | float = 0.                   # the part of `outer` and `inner` that the resting patches turn away

    def shares(self, layers=0., face='outer'):
        """The reflected and absorbed shares of full sunlight, for a film lit on `face` behind `layers` films like it.
        `layers` may be an array, and a fraction stands for an average number of films ahead."""
        if face not in ('outer', 'inner'):
            raise ValueError('a film is lit on its outer or its inner face')
        left = self.sunlight*self.passed**np.asarray(layers, float)[..., None]
        reflected = getattr(self, face)
        return left@reflected, left@(1-reflected-self.passed)

    def patch_share(self, layers=0.):
        """The share of full sunlight the patches turn away at rest, behind `layers` films like this one."""
        return (self.sunlight*self.passed**np.asarray(layers, float)[..., None])@(self.patches+0*self.passed)

    @property
    def transmittance(self):
        return float(self.sunlight@self.passed)

    def dimmed(self, share, form):
        """The film with a dimmer that takes `share` of the light it passes, 'reflected' or 'absorbed'."""
        if form not in ('reflected', 'absorbed') or number(share, 'dimmer share') > 1:
            raise ValueError("a dimmer takes a share up to 1, 'reflected' or 'absorbed'")
        back = share*self.passed*(form == 'reflected')
        return replace(self, outer=self.outer+back, inner=self.inner+back, passed=self.passed*(1-share),
                       name=f'{self.name}, {form} dimmer {share:g}')

    def patched(self, resting):
        """The film with patches that turn away `resting` of the light it passes while half of them are on."""
        return replace(self.dimmed(resting, 'reflected'), patches=resting*self.passed,
                       name=f'{self.name}, patches {resting:g}')


def film(spec):
    """The film of a tile definition: a row of the band table by its layers, with a dimmer where one is stated."""
    fields(spec, ('titania_um', 'silica_um', 'coated'), ('dimmer',))
    data = table()
    rows = [f for f in data['films'] if all(f[k] == spec[k] for k in ('titania_um', 'silica_um', 'coated'))]
    if len(rows) != 1:
        raise ValueError(f'the band table holds no film {spec}')
    row, seen = rows[0], data['sunlight_share']
    # The light below the first band makes one more, all of it absorbed.
    faces = (np.array([0., *row[k]]) for k in ('reflected_outer', 'reflected_inner', 'passed'))
    name = f"{row['titania_um']:g} um titania on {row['silica_um']:g} um silica{', coated' if row['coated'] else ''}"
    out = Film(np.array([1-sum(seen), *seen]), *faces, row['kg_m2'], name)
    if 'dimmer' in spec:
        fields(spec['dimmer'], ('share', 'form'))
        out = out.dimmed(**spec['dimmer'])
    return out


def films_ahead(cos_u, along, across):
    """The mean number of films between the star and a tile. `along` and `across` are the film's length over the
    spacing of tiles along a ring and of rings at the sunward crossing, both at least 1."""
    cos_u = np.asarray(cos_u, float)
    c = np.maximum(np.abs(cos_u), .02)

    def seen(m):                       # films over a point of a film, itself counted, for a row overlapping m-fold
        k = np.floor(m)
        return 2*k+1-k*(k+1)/m

    if min(along, across) < 1:
        raise ValueError('the films of a sheet leave gaps')
    own = (seen(along)*seen(across/c)-1)/2
    return own + np.where(cos_u > 0, 0., along*across/c)


def film_push(film, along, across):
    """The reflected and absorbed shares of full sunlight round an orbit, and the part of the first that resting patches
    turn away, on an even grid of cos u from -1 to 1."""
    c = np.linspace(-1, 1, GRID)
    layers = films_ahead(c, along, across)
    lit = [film.shares(layers, face) for face in ('inner', 'outer')]
    return np.stack([*(np.where(c > 0, lit[1][k], lit[0][k]) for k in (0, 1)), film.patch_share(layers)])
