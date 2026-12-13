"""Each film's broadband reflectance, absorptance and transmittance, for the faces of the flexible optics.

The flexible optics (protection/dynamics/flexible_optics.py) push each face by its own absorptivity and
reflectivity and pass the rest straight through, and Body.from_product takes the two as options. Terluna's ring,
keeping and attitude studies took every tile as a specular reflector of 13.795%, the whole of the light the window
stack and its dimmer take from the beam; the stack reflects about a third of that, and only reflected light pushes
along a tilted tile's normal (lab/design/array.md, section 2). This module gives a case each film's own coefficients
from the ported film products, on one of two spectral bases.

- annulus_film.json (this folder, Terluna's product, byte for byte): every film of its table, titania on silica,
  bare or with the stored anti-reflection layers, its shares weighted by WHI 2008 below 202 nm and TSIS-1 HSRS from
  202 to 2,500 nm, at normal incidence on the sunward face (each row's `bolometric`). Its `window_stack` row is the
  climate stack, 1 um of titania on 10 um of silica with the layers. `film` and `window_stack` read them.
- Terluna's glow.json (research/studies/solar_shield_array/results/glow.json at 0800daaf, read in place there):
  the annulus film and the window stack over the whole solar spectrum, the sunlight beyond 2.5 um a 5,772 K
  blackbody's shape scaled to the solar constant, on the outer face at normal incidence. The study's record stays in
  Terluna, and TERLUNA_GLOW_FILMS holds its four values with the file's hash; `glow_film` reads them. The tail
  beyond 2,500 nm, where the first basis ends, raises the window's reflectance by 0.354 point and the annulus
  film's by 0.368, and their absorptance by 0.012 and 0.009 point.

The dimmer takes 5% of the light the stack passes (Terluna's research/studies/solar_shield_array/design.md, "Optical
and power functions": 1,235 W/m2 after the filter and a wavelength-independent factor of 0.95; the 0.05 is
TERLUNA_DIMMER_SHARE), 4.54% of the sunlight with annulus_film.json's stack. Its form is open in Terluna's records.
annulus_film.json carries the stack alone; glow.json's window absorptance leaves the dimmer out and prices an
absorbing dimmer per point of absorptance beside it, and glow.md weighs one absorbing in the window films, one
reflecting from the window tiles and collectors that take the light only while they cross the window, its
recommendation asking for a form of its added dimming that does neither of the first two; research/decisions.md's row of 6 October 2026 names semitransparent photovoltaics as the direction and
keeps the dimmer's form an open choice; and the constraints review's estimates (finding 1, a drive of 0.274 and a
steering coefficient of 0.185 for the window) take it as reflected, TERLUNA_REVIEW_DIMMER_FORM. `with_dimmer`
therefore takes the form as a stated argument, 'reflected' or 'absorbed', and a dimmer carried on other hardware
leaves the tile's film as it is.
"""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRODUCT = HERE / 'annulus_film.json'
PRODUCT_SCHEMA = 'terluna.protection.annulus-film/1'
PRODUCT_BASIS = ('annulus_film.json bolometric: WHI 2008 below 202 nm and TSIS-1 HSRS to 2,500 nm, '
                 'normal incidence on the sunward face')

GLOW_PATH = 'research/studies/solar_shield_array/results/glow.json'
GLOW_SHA256 = 'ad1f44be15dd5afe64576b8b062b26dfef085a9a9947080d15a185625903bec1'   # the file at 0800daaf
GLOW_BASIS = ('Terluna glow.json: the whole solar spectrum, a 5,772 K blackbody scaled to the solar constant beyond '
              '2.5 um, normal incidence on the outer face')
# glow.json's results.films.<ring>: reflectance.solar_outer and solar_absorptance.normal_outer_face, as printed.
TERLUNA_GLOW_FILMS = {
    'annulus': dict(titania_um=0.1, silica_um=4.0, reflectance=0.0578919, absorptance=0.0303365),
    'window': dict(titania_um=1.0, silica_um=10.0, reflectance=0.050418, absorptance=0.0449892),
}
TERLUNA_DIMMER_SHARE = 0.05
TERLUNA_REVIEW_DIMMER_FORM = 'reflected'
DIMMER_FORMS = ('reflected', 'absorbed')
CLOSURE = 1e-12


@dataclass(frozen=True)
class FilmOptics:
    """A film's shares of the sunlight: reflected, absorbed and passed straight through, summing to one."""
    reflectance: float
    absorptance: float
    transmittance: float
    basis: str
    source: str

    def __post_init__(self):
        values = (self.reflectance, self.absorptance, self.transmittance)
        if any(not math.isfinite(v) or v < 0 or v > 1 for v in values):
            raise ValueError(f'Film shares must lie in [0, 1]: {values}')
        if abs(sum(values) - 1) > CLOSURE:
            raise ValueError(f'Film shares must sum to one: {values}')

    @property
    def pressure_coefficient(self) -> float:
        """2R + A: the light pressure at normal incidence over the sunlight's S/c."""
        return 2 * self.reflectance + self.absorptance

    def body_options(self) -> dict:
        """The keyword options of protection.dynamics.flexible_fleet.Body (and Body.from_product) for this film."""
        return dict(absorptivity=self.absorptance, reflectivity=self.reflectance)


def product(path: Path = PRODUCT) -> dict:
    data = json.loads(Path(path).read_text())
    if data.get('schema') != PRODUCT_SCHEMA:
        raise ValueError(f'{path}: expected schema {PRODUCT_SCHEMA}')
    return data


def _from_row(row: dict, source: str) -> FilmOptics:
    shares = row['bolometric']
    return FilmOptics(reflectance=shares['R'], absorptance=shares['A'], transmittance=shares['T'],
                      basis=PRODUCT_BASIS, source=source)


def film(titania_um: float, silica_um: float, coated: bool, *, path: Path = PRODUCT) -> FilmOptics:
    """One film of annulus_film.json's table, by its titania and silica thicknesses (um) and its coating."""
    rows = [row for row in product(path)['films']
            if row['titania_um'] == titania_um and row['silica_um'] == silica_um and row['coated'] is bool(coated)]
    if len(rows) != 1:
        raise ValueError(f'annulus_film.json holds no single film of {titania_um} um titania on {silica_um} um '
                         f'silica, coated {coated}')
    return _from_row(rows[0], f"annulus_film.json films: {titania_um} um titania, {silica_um} um silica, "
                              f"{'coated' if coated else 'bare'}")


def window_stack(*, path: Path = PRODUCT) -> FilmOptics:
    """The climate stack alone, annulus_film.json's window_stack row, its dimmer left to with_dimmer."""
    return _from_row(product(path)['window_stack'], 'annulus_film.json window_stack')


def glow_film(ring: str) -> FilmOptics:
    """The annulus film or the window stack on glow.json's whole-spectrum basis, from TERLUNA_GLOW_FILMS."""
    if ring not in TERLUNA_GLOW_FILMS:
        raise ValueError(f'glow.json records the films of {sorted(TERLUNA_GLOW_FILMS)}, where {ring!r} was asked')
    values = TERLUNA_GLOW_FILMS[ring]
    reflectance, absorptance = values['reflectance'], values['absorptance']
    return FilmOptics(reflectance=reflectance, absorptance=absorptance, transmittance=1 - reflectance - absorptance,
                      basis=GLOW_BASIS, source=f'Terluna {GLOW_PATH} results.films.{ring} at 0800daaf')


def with_dimmer(optics: FilmOptics, *, share: float, form: str) -> FilmOptics:
    """The film with a dimmer on the same face that takes `share` of the light the film passes, reflecting it or
    absorbing it as `form` states."""
    if form not in DIMMER_FORMS:
        raise ValueError(f'The dimmer reflects or absorbs ({DIMMER_FORMS}), where {form!r} was given')
    if not math.isfinite(share) or not 0 <= share <= 1:
        raise ValueError(f'The dimmer takes a share in [0, 1] of the passed light, where {share} was given')
    taken = share * optics.transmittance
    reflected = optics.reflectance + (taken if form == 'reflected' else 0.)
    absorbed = optics.absorptance + (taken if form == 'absorbed' else 0.)
    return FilmOptics(reflectance=reflected, absorptance=absorbed, transmittance=optics.transmittance - taken,
                      basis=optics.basis, source=f'{optics.source}, with a {form} dimmer of {share:g}')
