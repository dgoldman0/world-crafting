"""Tests of the pieces that set the curved air's longwave escape on a column of the GCM beside patch 07's value
(climate/gcm/curved_escape.py): the shells' edges, the temperature at them, the humidity that keeps each layer's
vapour, the column's heights under the planet's gravity, the sharing among layers against the committed ledger's
own, the escape from a tracing, the scaled term and the exponent that carries one state's terms to another's sum."""
import json
from pathlib import Path

import numpy as np
import pytest

from atmosphere.radiative_convective import thermodynamics as td
from climate.gcm import curved_escape as ce
from climate.gcm import levels as sets
from climate.gcm import longwave_reference as lr
from climate.gcm import plasim_longwave as pl
from shared.constants import MOON_RADIUS

HALF = np.array([0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666,
                 0.9883, 1.0])                                  # the Open Moon runs' fifteen levels
SIGMA, EDGES, DEPTH = pl.layers(HALF)
PS = 117400.0
T = np.array([166.7, 190.6, 219.2, 243.6, 261.7, 274.1, 281.7, 286.0, 288.7, 290.8, 292.8, 294.8, 296.7, 298.3, 299.1])
Q = np.array([2e-6, 4e-6, 4e-5, 3e-4, 1.2e-3, 3.2e-3, 5.6e-3, 7.7e-3, 9.0e-3, 9.9e-3, 1.1e-2, 1.25e-2, 1.4e-2, 1.5e-2,
              1.6e-2])
AIR = td.earthlike_air(121590.0, 400.0)
LEDGER = Path(ce.__file__).resolve().parents[1] / 'results' / 'gcm' / 'twilight.json'


def test_the_shells_edges_are_even_in_the_logarithm_of_pressure():
    p = ce.shell_edges(PS)
    assert p.size == 101 and p[0] == pytest.approx(PS) and p[-1] == pytest.approx(0.1)
    assert np.allclose(np.diff(np.log(p)), np.log(0.1 / PS) / 100)
    four = ce.shell_edges(1000.0, shells=4, top_pa=10.0)
    assert four.tolist() == pytest.approx([1000.0, 316.227766, 100.0, 31.6227766, 10.0])
    with pytest.raises(ValueError, match='up to a lower one'):
        ce.shell_edges(PS, top_pa=2 * PS)


def test_the_temperature_follows_the_full_levels_and_is_held_above_the_top_one():
    full = SIGMA * PS
    assert np.allclose(ce.edge_temperatures(T, PS, HALF, full), T)                     # the levels' own values
    between = np.sqrt(full[4] * full[5])                                               # midway in ln p
    assert ce.edge_temperatures(T, PS, HALF, [between])[0] == pytest.approx(0.5 * (T[4] + T[5]))
    assert np.allclose(ce.edge_temperatures(T, PS, HALF, [full[0] / 3, 10.0, 0.1]), T[0])     # held above the top
    slope = (T[-1] - T[-2]) / np.log(full[-1] / full[-2])
    assert ce.edge_temperatures(T, PS, HALF, [PS])[0] == pytest.approx(T[-1] + slope * np.log(PS / full[-1]))
    # another column's upper air is read above the top full level alone
    upper = (np.array([1e5, 5e3, 100.0, 0.1]), np.array([300.0, 180.0, 170.0, 165.0]))
    found = ce.edge_temperatures(T, PS, HALF, [full[3], 100.0, 0.1], upper=upper)
    assert found.tolist() == pytest.approx([T[3], 170.0, 165.0])
    with pytest.raises(ValueError, match='two at the least'):
        ce.edge_temperatures(T[:3], PS, HALF, [PS])


def test_the_shells_keep_each_layers_vapour():
    # shells whose edges hold the model's half levels: each layer's mass mean comes back
    marks = EDGES[1:] * PS
    p = np.unique(np.r_[ce.shell_edges(PS, 400), marks])[::-1]
    q = ce.shell_humidity(Q, PS, HALF, p)
    dp = p[:-1] - p[1:]
    for j in range(1, SIGMA.size):
        inside = (p[:-1] <= EDGES[j + 1] * PS * (1 + 1e-12)) & (p[1:] >= EDGES[j] * PS * (1 - 1e-12))
        assert (q[inside] * dp[inside]).sum() / dp[inside].sum() == pytest.approx(Q[j], rel=1e-10)
    assert np.allclose(q[p[:-1] <= marks[0] * (1 + 1e-12)], Q[0])                      # the top layer, held evenly
    # on the ledger's own 100 shells the column's vapour is the model's, less the top layer's share above 0.1 Pa
    coarse = ce.shell_edges(PS)
    column = (ce.shell_humidity(Q, PS, HALF, coarse) * (coarse[:-1] - coarse[1:])).sum()
    assert column == pytest.approx((Q * DEPTH).sum() * PS - Q[0] * 0.1, rel=1e-12)
    assert np.allclose(ce.shell_humidity(np.full(15, 3e-3), PS, HALF, coarse), 3e-3)   # an even column stays even
    powers = lr.humidity_powers(Q, HALF)
    assert powers[0] == 0.0 and np.all(powers[1:] > 0.0)                               # the lay-out's powers are in play
    with pytest.raises(ValueError, match='15 levels'):
        ce.shell_humidity(Q[:4], PS, HALF, coarse)


def test_a_column_of_shells_holds_the_moons_gravity_by_height_and_each_shells_own_vapour():
    col = ce.shell_column(td.MOON, AIR, T, Q, PS, HALF)
    assert col['layer_t_k'].size == 100 and col['z_m'][0] == 0.0 and np.all(np.diff(col['z_m']) > 0.0)
    assert np.allclose(col['layer_t_k'], 0.5 * (col['t_k'][1:] + col['t_k'][:-1]))
    x = col['layer_x_h2o']
    assert np.allclose(x, lr.mole_fraction(ce.shell_humidity(Q, PS, HALF, col['p_pa']), AIR.molar_mass))
    flat = td.column_from_levels(td.MOON, AIR, col['p_pa'], col['t_k'], np.r_[x, x[-1]], constant_gravity=True)
    assert col['z_m'][-1] > 1.3 * flat['z_m'][-1] > 3.0e5                    # the Moon's gravity falls with height
    assert col['layer_mass_kg_m2'].sum() > 1.05 * PS / td.MOON.surface_gravity
    water = (col['layer_column_cm2'] * x).sum()                              # molecules per cm2
    kept = (Q * DEPTH).sum() * PS / td.MOON.surface_gravity
    assert water * td.MOLAR_MASS['H2O'] / 6.02214076e23 * 1e4 == pytest.approx(kept, rel=0.05)
    held = ce.shell_column(td.MOON, AIR, T, Q, PS, HALF, upper=(col['p_pa'], col['t_k'] + 5.0))
    top = col['p_pa'] < SIGMA[0] * PS
    assert np.allclose(held['t_k'][top], col['t_k'][top] + 5.0) and np.allclose(held['t_k'][~top], col['t_k'][~top])


def test_the_sharing_among_layers_returns_the_committed_ledgers_own_layers():
    """The ledger in the lab's tree, on its design column at 294.9 K: its escape by shell, shared among PlaSim's ten
    levels, and its shells' temperatures, averaged by mass, come back as the product's own layers within its six
    figures."""
    product = json.loads(LEDGER.read_text())
    lw, shells = product['longwave'], product['shells_w_m2']
    p, z = np.array(shells['pressure_edges_pa']), 1e3 * np.array(shells['height_edges_km'])
    ten = sets.plasim_half(10)
    for key in ('cone', 'curved'):
        found = ce.onto_layers(np.array(lw['shells'][key]), p, ten)
        assert np.abs(found - np.array(lw['gcm_layers'][key])).max() < 5e-5
        assert found.sum() == pytest.approx(sum(lw['shells'][key]), rel=1e-12)          # the sharing keeps the sum
    means = ce.layer_means(np.array(lw['shells']['temperature_k']), p, z, MOON_RADIUS, ten)
    assert np.abs(means - np.array(lw['gcm_layers']['temperature_k'])).max() < 2e-3
    both = ce.onto_layers(np.c_[lw['shells']['cone'], lw['shells']['curved']], p, HALF)   # two quantities at once
    assert both.shape == (15, 2)
    assert both.sum() == pytest.approx(sum(lw['shells']['cone']) + sum(lw['shells']['curved']))
    with pytest.raises(ValueError, match='100 shells'):
        ce.onto_layers(np.ones(7), p, ten)


def test_the_escape_is_the_shells_infrared_less_the_flat_layers():
    found = dict(layers=dict(sphere=np.array([1.5, 2.5, 4.0]), flat=np.array([1.0, 2.0, 3.0]),
                             sphere_shallow=np.array([1.2, 2.2, 3.4])), ground=dict(sphere=0.75, flat=0.5))
    shells, ground = ce.escape(found)
    assert shells.tolist() == [0.5, 0.5, 1.0] and ground == 0.25


def test_the_scaled_term_is_patch_07s_and_takes_another_exponent():
    w, at = np.array([1.0, 4.0, 0.5]), np.array([200.0, 250.0, 300.0])                 # two layers and the ground
    t, ts = np.array([190.0, 255.0]), 294.0
    assert ce.scaled(w, at, at[:2], at[2]).tolist() == w.tolist()                      # the table's own temperatures
    found = ce.scaled(w, at, t, ts)
    assert found.tolist() == pytest.approx([(190 / 200) ** 4, 4 * (255 / 250) ** 4, 0.5 * (294 / 300) ** 4])
    assert ce.scaled(w, at, t, ts, exponent=0.0).tolist() == w.tolist()
    assert ce.scaled(w, at, t, ts, exponent=1.0)[0] == pytest.approx(0.95)
    with pytest.raises(ValueError, match='3 terms'):
        ce.scaled(w, at, np.array([190.0]), ts)


def test_the_exponent_that_carries_one_states_terms_to_anothers_sum():
    terms, ratios = np.array([1.1, 4.0, 2.5, 0.3]), np.array([0.953, 0.949, 0.962, 0.980])
    for n in (0.0, 1.0, 2.7, 4.0, 9.5):
        assert ce.exponent_for(terms, ratios, float((terms * ratios ** n).sum())) == pytest.approx(n, abs=1e-9)
    assert ce.exponent_for(terms, 1.0 / ratios, float((terms / ratios ** 3).sum())) == pytest.approx(3.0, abs=1e-9)
    with pytest.raises(ValueError, match='no exponent between'):
        ce.exponent_for(terms, ratios, 1e9)
    with pytest.raises(ValueError, match='all below 1 or all above'):
        ce.exponent_for(terms, np.array([0.9, 1.1, 0.9, 0.9]), 5.0)
