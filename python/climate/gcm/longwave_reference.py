"""The reference column for a column of the GCM, and the correlated-k model's clear-sky infrared on it.

    from climate.gcm import longwave_reference as lr
    model = lr.gt.Longwave.from_product(FOLDER)                      # the gas tables, a product of the lab's store
    world = lr.World(gravity=1.6242, air=lr.td.earthlike_air(121590.0, 400.0))
    found = lr.reference(model, world, t, ts, q, ps, land, half_levels)
    found['net'], found['range']                                     # at the GCM's half levels; the range's report

A GCM column states one temperature and one humidity for each layer, and the correlated-k model
(atmosphere/radiative_convective/ck.py) takes layers between levels, so the reference's fluxes depend on how each
GCM layer is laid out inside. `power_layout` is the lay-out the lab fits against.

- **Sublayers.** Each layer below the top one becomes `sublayers` sublayers, 8 by default, half of them on each side
  of the full level and spaced evenly in the logarithm of pressure.
- **Temperature.** The GCM's at the full levels and a straight line in ln p between them, continued to the ground
  from the lowest two.
- **Humidity.** Inside a layer the specific humidity follows a power of pressure, q proportional to p^s, with s
  from the layers above and below (from the layer itself and the one above in the lowest layer), held between 0
  and 8, and scaled so that the layer's mass-weighted mean stays the GCM's. `within='even'` holds the layer's
  humidity evenly, the lay-out of the lab's first Earth reading.
- **The top.** The top layer holds its humidity evenly and its temperature from the top full level up to `TOP_PA`,
  1 Pa, in `TOP_SUBLAYERS` sublayers; the 1 Pa above is left out.
- **Ozone.** Each layer's ozone, in cm at STP, is spread through its sublayers by mass.
- **Surface.** The GCM's surface temperature and emissivity, 1 on land and 0.98 on sea and sea ice, the reflected
  share of the downward radiance returned at each angle.

On finely layered columns the power lay-out on 8 sublayers returns the outgoing infrared within 0.64 W/m2 for Earth
from 260 to 300 K and within 1.2 W/m2 for the Open Moon from 270 to 316 K, the net flux at every half level within
0.64 and 1.4 W/m2 (lab/validation/earth_clear_sky_infrared.json, checks.ten_levels_on_a_known_column;
lunar_longwave_layout.json, known_column). `terluna_layout` is the lay-out of Terluna's gcm_column_levels, kept as a
named comparison alone: it carries the humidity to the half levels along straight lines in ln p, after which each
reference layer takes the mean of its two levels, so the upper layers hold several times the GCM's vapour, and it
reads the outgoing infrared 3 to 13 W/m2 low on those Earth columns and 6 to 26 W/m2 low on the lunar ones. Every
table of the longwave correction made before December 2026 was fitted against it.

The reference holds the gases the GCM's scheme holds: water, CO2 at the dry air's share and ozone. Gravity is one
value at every height, as in the GCM. `line_by_line` runs the tool's line-by-line model on the same column, the
check of the correlated-k scheme that a fit's record carries; its whole-spectrum form holds water, CO2 and the
collision-induced absorption and lacks ozone.

The tables and their range (2026-12-06). The model is `gas_tables.Longwave` on a named product of the lab's store
(atmosphere/radiative_convective/gas_tables.py; lab/worldlab/gas_tables.py), or on the tool's cache, which every
reading before that day read where its work had turned it, and whose results at the same tables stay as they were
to the bit. The tables span
0.1 Pa to 3.2e5 Pa, 100 to 375 K and water fractions up to 0.5; the model refuses a column with a sublayer beyond
them unless it was made with `beyond='hold'`, and `reference` returns each column's report as `range`, None for a
column within the range. `identity` states the tables a model read: the product's key and the digest of its arrays,
or the cache.

The lab's own module, written on 2026-12-05 from the wrapper of the readings behind the two records named above.
"""
from __future__ import annotations

import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from atmosphere.radiative_convective import ck, gas_tables as gt, longwave as lw, thermodynamics as td
from climate.gcm import plasim_longwave as pl
from shared.constants import AVOGADRO

SUBLAYERS = 8                 # a layer's sublayers, half on each side of its full level
TOP_PA = 1.0                  # the pressure the top layer is carried up to
TOP_SUBLAYERS = 6             # the sublayers between the top full level and TOP_PA
POWER_MAX = 8.0               # the bound on the power of pressure the humidity follows inside a layer
POWER_FLOOR = 1.0e-9          # a layer drier than this, kg/kg, or beside one, keeps its humidity even
M_O3 = 0.0479982              # kg/mol
# molecules per cm2 in 1 cm of ozone at the STP density PlaSim takes
O3_PER_CM = 0.01 * pl.O3_DENSITY / M_O3 * AVOGADRO * 1.0e-4
TOOL = Path(td.__file__).resolve().parent


@dataclass(frozen=True)
class World:
    """What the reference takes from the world beside the column: the gravity the GCM runs with, held at every
    height, and the dry air (thermodynamics.DryAir: the surface's dry pressure and the mole fractions of N2, O2, Ar
    and CO2, as thermodynamics.earthlike_air builds them for a pressure and a CO2 amount)."""
    gravity: float
    air: td.DryAir

    @property
    def planet(self) -> td.Planet:
        return td.Planet('gcm', 1.0, self.gravity)            # GM over R^2 with R of 1 m: the gravity alone


def mole_fraction(q, dry_molar_mass: float):
    """The vapour's mole fraction from the specific humidity, for dry air of the given molar mass."""
    w = np.asarray(q, float) / (1.0 - np.asarray(q, float))
    return (w / td.MOLAR_MASS['H2O']) / (w / td.MOLAR_MASS['H2O'] + 1.0 / dry_molar_mass)


def humidity_powers(q, half_levels) -> np.ndarray:
    """The power of pressure that the humidity follows inside each layer, from the top: the slope of ln q against
    ln p between the layers above and below, one-sided in the lowest layer, held between 0 and `POWER_MAX`; 0 in the
    top layer and wherever one of the three layers holds less than `POWER_FLOOR`."""
    sigma, _, _ = pl.layers(half_levels)
    q = np.maximum(np.asarray(q, float), 0.0)
    n = sigma.size
    powers = np.zeros(n)
    with np.errstate(divide='ignore'):
        lq, lp = np.log(q), np.log(sigma)
    for j in range(1, n):
        lo, hi = j - 1, min(j + 1, n - 1)
        if min(q[lo], q[hi], q[j]) > POWER_FLOOR:
            powers[j] = min(POWER_MAX, max(0.0, (lq[hi] - lq[lo]) / (lp[hi] - lp[lo])))
    return powers


def power_layout(t, q, ps: float, half_levels, *, sublayers: int = SUBLAYERS, within: str = 'power', ozone_cm=None,
                 top_pa: float = TOP_PA, top_sublayers: int = TOP_SUBLAYERS) -> dict:
    """The reference's levels and sublayers for one GCM column (`t`, `q` and `ozone_cm` on the full levels from the
    top): the levels' pressures and temperatures from the ground upward, each sublayer's specific humidity, ozone
    in cm at STP and GCM layer, and `marks`, the indices of the levels that are the GCM's half levels, the top of
    the column first and the ground last."""
    if within not in ('power', 'even'):
        raise ValueError(f"the humidity inside a layer follows 'power' or 'even', where it is {within!r}")
    if sublayers < 2 or sublayers % 2:
        raise ValueError(f'a layer takes an even count of sublayers from 2 up, half on each side of its full level, '
                         f'where it is {sublayers}')
    sigma, edges, _ = pl.layers(half_levels)
    t, q = np.asarray(t, float), np.maximum(np.asarray(q, float), 0.0)
    n = sigma.size
    if t.shape != (n,) or q.shape != (n,):
        raise ValueError(f'a column holds {n} levels, where it holds {t.shape} temperatures and {q.shape} humidities')
    o3 = np.zeros(n) if ozone_cm is None else np.asarray(ozone_cm, float)
    pf, ph = sigma * ps, edges * ps
    if not top_pa < pf[0]:
        raise ValueError(f"the column's top, {top_pa} Pa, lies above its top full level at {pf[0]:.3g} Pa")
    lpf = np.log(pf)
    th = np.empty(n + 1)                                      # the temperature at the half levels below the top
    for j in range(1, n):
        th[j] = t[j - 1] + (math.log(ph[j]) - lpf[j - 1]) / (lpf[j] - lpf[j - 1]) * (t[j] - t[j - 1])
    th[n] = t[n - 1] + (math.log(ps) - lpf[n - 1]) / (lpf[n - 1] - lpf[n - 2]) * (t[n - 1] - t[n - 2])
    powers = humidity_powers(q, half_levels) if within == 'power' else np.zeros(n)
    p_lev, t_lev, q_sub, o3_sub, layer, marks = [ps], [th[n]], [], [], [], {n: 0}

    def span(p0, p1, t0, t1, count, j, depth):
        bounds = np.exp(np.linspace(math.log(p0), math.log(p1), count + 1))
        s = powers[j]
        mean = (ph[j + 1] ** (s + 1) - ph[j] ** (s + 1)) / ((s + 1) * (ph[j + 1] - ph[j])) if s > 0 else 1.0
        for a, b in zip(bounds[:-1], bounds[1:]):
            share = (math.log(b) - math.log(p0)) / (math.log(p1) - math.log(p0))
            p_lev.append(b)
            t_lev.append(t0 + share * (t1 - t0))
            part = (a ** (s + 1) - b ** (s + 1)) / ((s + 1) * (a - b)) if s > 0 else 1.0
            q_sub.append(q[j] * part / mean)
            o3_sub.append(o3[j] * (a - b) / depth)
            layer.append(j)

    half_count = sublayers // 2
    for j in range(n - 1, 0, -1):                             # the layers below the top one, from the ground
        depth = ph[j + 1] - ph[j]
        span(ph[j + 1], pf[j], th[j + 1], t[j], half_count, j, depth)
        span(pf[j], ph[j], t[j], th[j], half_count, j, depth)
        marks[j] = len(p_lev) - 1
    depth = ph[1] - top_pa
    span(ph[1], pf[0], th[1], t[0], half_count, 0, depth)
    span(pf[0], top_pa, t[0], t[0], top_sublayers, 0, depth)
    marks[0] = len(p_lev) - 1
    return dict(p=np.array(p_lev), t=np.array(t_lev), q=np.array(q_sub), ozone_cm=np.array(o3_sub),
                layer=np.array(layer), marks=np.array([marks[j] for j in range(n + 1)]), powers=powers,
                sublayers=sublayers, top_sublayers=top_sublayers, top_pa=top_pa, within=within)


def column(layout: dict, world: World) -> tuple[dict, dict | None]:
    """The correlated-k model's column for a lay-out, with each sublayer's own vapour, and its ozone as the model's
    `extra` columns, molecules per cm2."""
    x = mole_fraction(layout['q'], world.air.molar_mass)
    col = td.column_from_levels(world.planet, world.air, layout['p'], layout['t'], np.r_[x, x[-1]],
                                constant_gravity=True)
    col['layer_x_h2o'] = x
    molar = world.air.molar_mass * (1.0 - x) + td.MOLAR_MASS['H2O'] * x
    col['layer_column_cm2'] = col['layer_mass_kg_m2'] / molar * AVOGADRO * 1.0e-4
    extra = {'O3': layout['ozone_cm'] * O3_PER_CM} if np.any(layout['ozone_cm'] > 0.0) else None
    return col, extra


def terluna_layout(t, q, ps: float, half_levels, *, top_pa: float = TOP_PA, top_levels: int = 8) -> dict:
    """The lay-out of Terluna's gcm_column_levels (climate/crm/gcm_heating.py at 0800daaf), the named comparison:
    levels at the GCM's half levels from the ground to the top layer's base, then `top_levels` + 1 levels from the
    top full level to `top_pa` at that level's temperature and humidity. The temperature and the mixing ratio are
    carried to the half levels along straight lines in ln p between full levels, the temperature continued to the
    ground and the lowest level's humidity held there. Returns the levels' pressures, temperatures and mixing
    ratios, the ground first, and the marks of the GCM's half levels."""
    sigma, edges, _ = pl.layers(half_levels)
    t, q = np.asarray(t, float), np.asarray(q, float)
    n = sigma.size
    mixing = q / (1.0 - q)
    p_half = edges[::-1] * ps                                 # the ground first, the top's 0 last
    lp_full, t_full, w_full = np.log(sigma[::-1] * ps), t[::-1], mixing[::-1]
    lp = np.log(np.maximum(p_half[:-1], 1e-9))
    tl = np.interp(lp[::-1], lp_full[::-1], t_full[::-1])[::-1]
    wl = np.interp(lp[::-1], lp_full[::-1], w_full[::-1])[::-1]
    tl[0] = t_full[0] + (lp[0] - lp_full[0]) / (lp_full[1] - lp_full[0]) * (t_full[1] - t_full[0])
    above = np.exp(np.linspace(lp_full[-1], np.log(top_pa), top_levels + 1))
    return dict(p=np.concatenate([p_half[:-1], above]), t=np.concatenate([tl, np.full(above.size, t_full[-1])]),
                mixing=np.concatenate([wl, np.full(above.size, w_full[-1])]),
                marks=np.concatenate([[n + top_levels], np.arange(n - 1, -1, -1)]))


def terluna_column(layout: dict, world: World) -> dict:
    """The correlated-k model's column for Terluna's lay-out: each layer takes the mean of its two levels."""
    moles = layout['mixing'] / td.MOLAR_MASS['H2O']
    x = moles / (moles + 1.0 / world.air.molar_mass)
    return td.column_from_levels(world.planet, world.air, layout['p'], layout['t'], x, constant_gravity=True)


def fluxes(model, col: dict, t_surface: float, emissivity: float, extra=None, n_angles: int = 4):
    """Upward and downward fluxes, W/m2, at the column's levels, the ground first: the arithmetic of
    ck.CKLongwave.fluxes with a surface of the given emissivity, which returns the rest of the downward radiance at
    each angle."""
    tau = model.optical_depth(col, extra)
    nl = tau.shape[0]
    b = ck.band_planck(col['t_k'])
    bs = ck.band_planck(np.array([t_surface]))[0]
    mu, wmu = lw.angles(n_angles)
    up = np.zeros((nl + 1, ck.NB, ck.NG))
    down = np.zeros((nl + 1, ck.NB, ck.NG))
    for m, wt in zip(mu, wmu):
        weight = 2 * math.pi * wt * m
        i_down = np.zeros((ck.NB, ck.NG))
        dl, terms = [i_down], []
        for k in range(nl - 1, -1, -1):
            e, a, c = lw._linear_source_terms(tau[k] / m)
            terms.append((e, a, c))
            i_down = i_down * e + b[k][:, None] * a - (b[k] - b[k + 1])[:, None] * c
            dl.append(i_down)
        terms.reverse()
        dl.reverse()
        i_up = emissivity * np.broadcast_to(bs[:, None], (ck.NB, ck.NG)) + (1.0 - emissivity) * dl[0]
        up[0] += weight * i_up
        for k in range(nl):
            e, a, c = terms[k]
            i_up = i_up * e + b[k + 1][:, None] * a - (b[k + 1] - b[k])[:, None] * c
            up[k + 1] += weight * i_up
        for k in range(nl + 1):
            down[k] += weight * dl[k]
    return (up * ck.W).sum(axis=(1, 2)), (down * ck.W).sum(axis=(1, 2))


def laid_column(world: World, t, q, ps: float, half_levels, *, layout: str = 'power', sublayers: int = SUBLAYERS,
                ozone_cm=None) -> tuple:
    """One GCM column laid out for the model under `layout`, 'power', 'even' or 'terluna': the lay-out, the model's
    column and its ozone as `extra`."""
    if layout == 'terluna':
        if ozone_cm is not None and np.any(np.asarray(ozone_cm) > 0.0):
            raise ValueError("Terluna's lay-out holds no ozone; it is kept as a comparison on columns without it")
        laid = terluna_layout(t, q, ps, half_levels)
        return laid, terluna_column(laid, world), None
    laid = power_layout(t, q, ps, half_levels, sublayers=sublayers, within=layout, ozone_cm=ozone_cm)
    return (laid, *column(laid, world))


def column_range(col: dict, tables: dict | None = None) -> dict | None:
    """The report of a laid column's sublayers against the gas tables' range (gas_tables.departures): None within
    it; `tables` are the model's, whose product may leave nodes out."""
    return gt.departures(col['layer_p_pa'], col['layer_t_k'], col['layer_x_h2o'], tables)


def reference(model, world: World, t, ts: float, q, ps: float, land: float, half_levels, *, layout: str = 'power',
              sublayers: int = SUBLAYERS, ozone_cm=None) -> dict:
    """The reference's clear-sky infrared on one GCM column: the net flux, positive downward, at the GCM's half
    levels, the top of the column first and the ground last, with the outgoing infrared and the downward flux at
    the ground, W/m2, and `range`, the report of the column's sublayers against the tables' range, None within it.
    `layout` is 'power', 'even' or 'terluna'; `land` is the land share, which sets the emissivity as lwr sets it.
    A `gas_tables.Longwave` refuses a column beyond the range unless it holds the bound's value (the module's
    text); the kernel's own ck.CKLongwave holds it for every caller, and the report states where."""
    emissivity = land + pl.EPS_SEA * (1.0 - land)
    laid, col, extra = laid_column(world, t, q, ps, half_levels, layout=layout, sublayers=sublayers, ozone_cm=ozone_cm)
    up, down = fluxes(model, col, float(ts), float(emissivity), extra)
    return dict(net=(down - up)[laid['marks']], outgoing=float(up[-1]), ground_down=float(down[0]),
                layers=int(col['layer_p_pa'].size), range=column_range(col, getattr(model, 'tables', None)))


def line_by_line(col: dict, t_surface: float, emissivity: float, processes: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """The tool's line-by-line model on a column (optics.LONGWAVE: water lines with the MT_CKD continuum, CO2 and
    the collision-induced absorption, 1 to 3000 cm-1 at 0.01 cm-1, without ozone): upward and downward fluxes,
    W/m2, at the column's levels, the ground first, with the layers' optical depths on `processes` processes."""
    from dataclasses import replace

    from atmosphere.radiative_convective import optics
    nu, tau = optics.optical_depth(col, replace(optics.LONGWAVE, processes=processes))
    up, down = lw.fluxes(nu, tau, col['t_k'], t_surface, emissivity=emissivity)
    return lw.integrate(nu, up), lw.integrate(nu, down)


def table_present() -> bool:
    """Whether a correlated-k table stands in the tool's cache, read from the folder's names alone; the model
    checks the table's key against the lab's inputs when it loads."""
    return any(ck.CACHE.glob('*/H2O_p*.npy'))


def identity(model=None) -> dict:
    """What a fit records of its reference: the tables the model read, a product of the lab's store by its key
    with the digest of its arrays and its count of nodes, or the tool's cache; the kernel's key of the table, which
    hashes the line lists and the table's settings; the bands and quadrature; and the hashes of the tool's code and
    of its record of inputs. Without a model the tables are the cache's."""
    sha = lambda name: hashlib.sha256((TOOL / name).read_bytes()).hexdigest()       # noqa: E731
    inputs = json.loads((TOOL / 'inputs.json').read_text())
    tables = getattr(model, 'tables', None)
    product = None if tables is None else tables.get('product')
    table_key = ck.table_key() if tables is None else tables['key']
    read = ({k: v for k, v in product.items() if k != 'range'} if product is not None else
            dict(source="the reference tool's cache, its nodes computed on first use", table_key=table_key))
    return dict(model='atmosphere/radiative_convective/ck.py, the correlated-k scheme: water lines with the MT_CKD '
                      'continuum, CO2, O3 and the collision-induced absorption of N2 and O2',
                table_key=table_key, tables=read, bands=ck.NB, g_points=ck.NG, table_version=ck.TABLE_VERSION,
                code_sha256={name: sha(name) for name in ('ck.py', 'spectroscopy.py', 'longwave.py',
                                                          'thermodynamics.py', 'optics.py', 'gas_tables.py')},
                inputs_json_sha256=sha('inputs.json'), inputs_retrieved=inputs.get('retrieved'))
