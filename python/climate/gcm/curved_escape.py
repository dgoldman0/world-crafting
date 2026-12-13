"""The curved air's longwave escape on a column of the GCM, beside the value that patch 07 gives the model.

    from climate.gcm import curved_escape as ce, twilight as tw
    col = ce.shell_column(td.MOON, air, t, q, ps, half_levels)                       # the ledger's 100 shells
    nu, tau = optics.optical_depth(col, optics.LONGWAVE)                             # the tool's line model
    found = tw.outgoing_infrared(nu, tau, td.MOON.radius_m + col['z_m'], col['layer_t_k'], ts)
    shells, ground = ce.escape(found)
    on_layers = ce.onto_layers(shells, col['p_pa'], half_levels)                     # beside ce.scaled(...)

The curved-air ledger (twilight.py) traces the infrared that leaves the top of one design column through flat
layers and through the same layers as spherical shells. Their difference, the shells' widening and the escape
below the horizontal past the limb, is the escape that patch 07 adds to PlaSim's flat longwave: each layer's and the
ground's term at the design column's temperatures (the last two rows of twilight.dat), times the fourth power of
the model's own temperature over the design's. This module forms the pieces that set the two side by side on a
column of the model itself (lab/validation/curved_escape.json; lab/design/gap_series.md, section 38).

- `shell_column` lays a GCM column on the ledger's grid, 100 shells evenly spaced in the logarithm of pressure from
  the surface pressure to 0.1 Pa. The temperature at the shells' edges follows straight lines in ln p between the
  full levels, continued to the ground from the lowest two and held above the top full level, or read there from
  another column given as `upper`. Each shell's humidity is the mass mean over the shell of the reference's lay-out
  (longwave_reference.humidity_powers), so each layer keeps its vapour. Heights follow with the planet's gravity by
  height, as the ledger's column has them, where the reference column of longwave_reference holds one gravity.
- `onto_layers` shares a quantity by shell among the model's layers by their overlap in sigma, as the ledger
  shares its own among PlaSim's ten and Terluna's terms_on_levels among another set's; `layer_means` gives each
  layer the mean of its shells weighted by their mass in it.
- `escape` takes the escape by shell and the ground's from the ledger's tracing; `scaled` is patch 07's term on a
  column, under the fourth power or another exponent; `exponent_for` finds the exponent that carries one state's
  terms to a later sum.

The line optics and the tracing stay the tools' own (atmosphere/radiative_convective/optics.py; twilight.py,
outgoing_infrared), so this module computes no flux.
"""
from __future__ import annotations

import math

import numpy as np

from atmosphere.radiative_convective import thermodynamics as td
from climate.gcm import longwave_reference as lr
from climate.gcm import plasim_longwave as pl
from shared.constants import AVOGADRO

SHELLS = 100                    # the ledger's count of shells
TOP_PA = 0.1                    # and the pressure of its top
FOURTH_POWER = 4.0              # patch 07's exponent


def shell_edges(ps: float, shells: int = SHELLS, top_pa: float = TOP_PA) -> np.ndarray:
    """The shells' pressure edges from the ground upward, evenly spaced in the logarithm of pressure."""
    if not 0.0 < top_pa < ps or shells < 2:
        raise ValueError(f'the shells run from the surface pressure, {ps} Pa, up to a lower one, where the top is '
                         f'{top_pa} Pa')
    return np.exp(np.linspace(math.log(ps), math.log(top_pa), shells + 1))


def edge_temperatures(t, ps: float, half_levels, p_edges, upper=None) -> np.ndarray:
    """The temperature at the shells' edges for a column on the model's full levels, from the top: straight lines in
    ln p between the full levels, continued to the ground from the lowest two, and held at the top full level's
    value above it. `upper` gives another column's pressures and temperatures, which are read above the top full
    level in place of the held value."""
    sigma, _, _ = pl.layers(half_levels)
    t = np.asarray(t, float)
    if t.shape != sigma.shape or t.size < 2:
        raise ValueError(f'a column holds {sigma.size} levels, two at the least, where it holds {t.shape} temperatures')
    lpf, lp = np.log(sigma * ps), np.log(np.asarray(p_edges, float))
    out = np.interp(lp, lpf, t)                                           # held beyond both ends
    below = lp > lpf[-1]
    out[below] = t[-1] + (lp[below] - lpf[-1]) / (lpf[-1] - lpf[-2]) * (t[-1] - t[-2])
    if upper is not None:
        p_upper, t_upper = (np.asarray(v, float) for v in upper)
        order = np.argsort(p_upper)
        above = lp < lpf[0]
        out[above] = np.interp(lp[above], np.log(p_upper[order]), t_upper[order])
    return out


def shell_humidity(q, ps: float, half_levels, p_edges) -> np.ndarray:
    """Each shell's specific humidity, the mass mean over the shell of the reference's lay-out of the column: inside
    a layer the humidity follows a power of pressure whose mass mean is the layer's own, and the top layer holds its
    humidity evenly, up to the shells' top."""
    _, edges, _ = pl.layers(half_levels)
    q = np.maximum(np.asarray(q, float), 0.0)
    if q.shape != (edges.size - 1,):
        raise ValueError(f'a column holds {edges.size - 1} levels, where it holds {q.shape} humidities')
    powers = lr.humidity_powers(q, half_levels)
    ph = edges * ps
    p = np.asarray(p_edges, float)
    out = np.zeros(p.size - 1)
    for k, (a, b) in enumerate(zip(p[:-1], p[1:])):                      # a shell from a, below, to b
        for j, s in enumerate(powers):
            lo, hi = max(b, ph[j]), min(a, ph[j + 1])
            if hi <= lo:
                continue
            if s > 0.0:
                mean = (ph[j + 1] ** (s + 1) - ph[j] ** (s + 1)) / ((s + 1) * (ph[j + 1] - ph[j]))
                out[k] += q[j] * (hi ** (s + 1) - lo ** (s + 1)) / ((s + 1) * mean)
            else:
                out[k] += q[j] * (hi - lo)
        out[k] /= a - b
    return out


def shell_column(planet: td.Planet, air: td.DryAir, t, q, ps: float, half_levels, *, shells: int = SHELLS,
                 top_pa: float = TOP_PA, upper=None) -> dict:
    """A GCM column (`t` and `q` on the full levels from the top) as the ledger's column of shells, the ground
    first: the tool's column (thermodynamics.column_from_levels) with the planet's gravity by height, each shell
    holding the mean of its edges' temperatures and its own vapour."""
    p = shell_edges(ps, shells, top_pa)
    x = lr.mole_fraction(shell_humidity(q, ps, half_levels, p), air.molar_mass)
    col = td.column_from_levels(planet, air, p, edge_temperatures(t, ps, half_levels, p, upper), np.r_[x, x[-1]])
    col['layer_x_h2o'] = x
    molar = air.molar_mass * (1.0 - x) + td.MOLAR_MASS['H2O'] * x
    col['layer_column_cm2'] = col['layer_mass_kg_m2'] / molar * AVOGADRO * 1.0e-4
    return col


def onto_layers(values, p_edges, half_levels) -> np.ndarray:
    """A quantity by shell (from the ground, first axis) shared among the model's layers (top first) by their
    overlap in sigma, each edge's share of the column's surface pressure."""
    values = np.asarray(values, float)
    s = np.asarray(p_edges, float) / p_edges[0]
    if values.shape[0] != s.size - 1:
        raise ValueError(f'{s.size - 1} shells lie between the edges, where the quantity holds {values.shape[0]}')
    half = np.r_[0.0, np.asarray(half_levels, float)]
    lo, hi = s[1:], s[:-1]
    out = np.zeros((half.size - 1,) + values.shape[1:])
    for k in range(half.size - 1):
        overlap = np.clip(np.minimum(hi, half[k + 1]) - np.maximum(lo, half[k]), 0.0, None) / (hi - lo)
        out[k] = np.tensordot(overlap, values, axes=(0, 0))
    return out


def layer_means(values, p_edges, z_edges, radius_m: float, half_levels) -> np.ndarray:
    """Each layer's mean of a quantity by shell, weighted by the shells' mass in the layer per square metre of
    ground: their pressure depth times the square of their mid-radius over the ground's, as the ledger weights its
    layers' temperatures."""
    p, z = np.asarray(p_edges, float), np.asarray(z_edges, float)
    mid = radius_m + 0.5 * (z[1:] + z[:-1])
    weights = onto_layers(np.diag(-np.diff(p) * (mid / radius_m) ** 2), p, half_levels)
    return (weights @ np.asarray(values, float)) / weights.sum(axis=1)


def escape(found: dict) -> tuple[np.ndarray, float]:
    """The escape by shell, from the ground, and the ground's own, W/m2 per square metre of ground, from the
    ledger's tracing (twilight.outgoing_infrared): the infrared through spherical shells less through flat layers,
    the shells' widening and the curved escape together, as the rows of twilight.dat hold them."""
    layers = np.asarray(found['layers']['sphere'], float) - np.asarray(found['layers']['flat'], float)
    return layers, float(found['ground']['sphere'] - found['ground']['flat'])


def scaled(term_w_m2, term_temperature_k, t, ts: float, exponent: float = FOURTH_POWER) -> np.ndarray:
    """Patch 07's escape on a column: each layer's term, top first, and the ground's last, at the temperatures the
    table gives them, times the column's own temperature over the table's to `exponent`, the fourth power in the
    patch (twilight_lw)."""
    w, at = np.asarray(term_w_m2, float), np.asarray(term_temperature_k, float)
    own = np.r_[np.asarray(t, float), float(ts)]
    if not w.shape == at.shape == own.shape:
        raise ValueError(f'the table holds {w.size} terms at {at.size} temperatures, where the column holds '
                         f'{own.size - 1} levels and the ground')
    return w * (own / at) ** exponent


def exponent_for(terms, ratios, target: float, span: tuple = (-40.0, 40.0)) -> float:
    """The exponent n for which `terms`, each times its own `ratios` to the n, sum to `target`: with the terms of one
    state and the ratios of a later state's temperatures to its own, the one exponent that carries the first state's
    escape to the later one's sum. Positive terms and ratios on one side of 1 make the sum monotonic; a target
    outside the span is refused."""
    terms, ratios = np.asarray(terms, float), np.asarray(ratios, float)
    if np.any(terms <= 0.0) or not (np.all(ratios < 1.0) or np.all(ratios > 1.0)):
        raise ValueError('the exponent is sought for positive terms whose ratios lie all below 1 or all above it')
    total = lambda n: float((terms * ratios ** n).sum())                 # noqa: E731
    lo, hi = span
    if not min(total(lo), total(hi)) <= target <= max(total(lo), total(hi)):
        raise ValueError(f'no exponent between {lo} and {hi} carries the terms to {target}')
    rising = total(hi) > total(lo)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if (total(mid) < target) == rising:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)
