"""Tests of the reference column for a column of the GCM (climate/gcm/longwave_reference.py): the power lay-out
keeps each layer's mean humidity and ozone, the temperature's line and the top; Terluna's lay-out, the named
comparison, holds more vapour aloft; on a stand-in for the tables' kernel, each column's report against the gas
tables' range and the tables a model read; and, where the correlated-k table stands in the tool's cache, the
surface's emissivity and the lay-outs' fluxes."""
import numpy as np
import pytest

from atmosphere.radiative_convective import thermodynamics as td
from atmosphere.tests import gas_tables_standin as standin
from climate.gcm import longwave_reference as lr
from climate.gcm import plasim_longwave as pl
from shared.constants import AVOGADRO

HALF10 = np.array([0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7651, 0.8816, 0.9666, 1.0])
HALF15 = np.array([0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666,
                   0.9883, 1.0])
MOON = lr.World(gravity=1.62421067065339, air=td.earthlike_air(121590.0, 400.0))
EARTH = lr.World(gravity=9.80665, air=td.earthlike_air(101325.0, 400.0))
needs_table = pytest.mark.skipif(not lr.table_present(), reason="the correlated-k table is absent from the reference "
                                 "tool's cache; lab/validation/longwave_fit_tool.json states what building it takes")


def moist(half, ps=121590.0, surface_q=0.02, power=3.0):
    sigma = pl.layers(half)[0]
    return np.linspace(170.0, 300.0, sigma.size), surface_q * sigma ** power, ps


@pytest.mark.parametrize('half', (HALF10, HALF15))
def test_the_power_layout_keeps_each_layers_mean_humidity(half):
    t, q, ps = moist(half)
    laid = lr.power_layout(t, q, ps, half)
    _, edges, _ = pl.layers(half)
    depth = laid['p'][:-1] - laid['p'][1:]                              # each sublayer's pressure depth
    n = q.size
    assert laid['sublayers'] == 8 and laid['q'].size == (n - 1) * 8 + 4 + 6 == laid['p'].size - 1
    for j in range(1, n):
        own = laid['layer'] == j
        assert own.sum() == 8 and np.isclose(depth[own].sum(), (edges[j + 1] - edges[j]) * ps)
        assert np.isclose((laid['q'][own] * depth[own]).sum() / depth[own].sum(), q[j], rtol=1e-12)
        assert np.all(np.diff(laid['q'][own]) < 0.0)                    # drier upward inside the layer
    top = laid['layer'] == 0
    assert top.sum() == 10 and np.all(laid['q'][top] == q[0]) and np.isclose(depth[top].sum(), edges[1] * ps - 1.0)
    # the column the model receives holds the state's vapour, less the top layer's last pascal
    col, extra = lr.column(laid, MOON)
    vapour = (td.species_column(col, 'H2O') * td.MOLAR_MASS['H2O'] / AVOGADRO * 1.0e4).sum()
    state = (q * np.diff(edges)).sum() * ps / MOON.gravity - q[0] * 1.0 / MOON.gravity
    assert np.isclose(vapour, state, rtol=1e-12) and extra is None


def test_the_humidity_follows_the_power_of_pressure_between_its_neighbours():
    t, q, ps = moist(HALF10, power=3.0)
    powers = lr.humidity_powers(q, HALF10)
    assert powers[0] == 0.0 and np.allclose(powers[1:], 3.0)
    steep = lr.humidity_powers(0.01 * pl.layers(HALF10)[0] ** 12, HALF10)       # its upper layers lie below the floor
    assert steep.tolist() == [0.0] * 4 + [lr.POWER_MAX] * 6
    assert np.all(lr.humidity_powers(q[::-1], HALF10) == 0.0)           # more humid upward: held even
    dry = q.copy()
    dry[4] = 0.0
    assert lr.humidity_powers(dry, HALF10)[3:6].tolist() == [0.0, 0.0, 0.0] and np.isclose(lr.humidity_powers(dry, HALF10)[7], 3.0)
    laid = lr.power_layout(t, q, ps, HALF10)
    sub = laid['layer'] == 5                                            # inside a layer q is proportional to p^3
    mid = np.sqrt(laid['p'][:-1] * laid['p'][1:])[sub]
    assert np.allclose(laid['q'][sub] / laid['q'][sub][0], (mid / mid[0]) ** 3, rtol=2e-3)


def test_the_temperature_is_the_gcms_at_full_levels_and_a_line_in_log_pressure_between():
    t, q, ps = moist(HALF10)
    laid = lr.power_layout(t, q, ps, HALF10, sublayers=4)
    sigma, edges, _ = pl.layers(HALF10)
    for j in range(10):
        at = np.argmin(np.abs(laid['p'] - sigma[j] * ps))
        assert np.isclose(laid['p'][at], sigma[j] * ps) and np.isclose(laid['t'][at], t[j])
    assert np.allclose(laid['p'][laid['marks']], np.r_[1.0, edges[1:] * ps])       # the top, the half levels, the ground
    j = 6
    expect = t[j - 1] + (np.log(edges[j]) - np.log(sigma[j - 1])) / (np.log(sigma[j]) - np.log(sigma[j - 1])) * (t[j] - t[j - 1])
    assert np.isclose(laid['t'][laid['marks'][j]], expect)
    ground = t[9] + (0.0 - np.log(sigma[9])) / (np.log(sigma[9]) - np.log(sigma[8])) * (t[9] - t[8])
    assert np.isclose(laid['t'][0], ground) and laid['p'][0] == ps
    above = laid['p'] < sigma[0] * ps * (1.0 - 1e-9)                    # one temperature from the top full level up
    assert above.sum() == 6 and np.all(laid['t'][above] == t[0])


def test_the_even_layout_holds_each_layers_humidity_and_ozone_is_spread_by_mass():
    t, q, ps = moist(HALF10, ps=101325.0)
    o3 = np.linspace(0.2, 0.001, 10)
    laid = lr.power_layout(t, q, ps, HALF10, sublayers=2, within='even', ozone_cm=o3)
    assert laid['q'].size == 9 * 2 + 1 + 6
    for j in range(10):
        own = laid['layer'] == j
        assert np.all(laid['q'][own] == q[j]) and np.isclose(laid['ozone_cm'][own].sum(), o3[j])
    col, extra = lr.column(laid, EARTH)
    assert np.isclose(extra['O3'].sum(), o3.sum() * lr.O3_PER_CM)
    assert np.isclose(lr.O3_PER_CM, 2.687e19 * 2.14 / 2.1415, rtol=2e-3)   # near Loschmidt's number per cm at STP


def test_terlunas_layout_carries_the_humidity_to_the_half_levels_and_holds_more_vapour_aloft():
    t, q, ps = moist(HALF15)
    laid = lr.terluna_layout(t, q, ps, HALF15)
    sigma, edges, _ = pl.layers(HALF15)
    assert laid['p'].size == 15 + 9 and np.allclose(laid['p'][:15], edges[:0:-1] * ps)
    assert np.allclose(laid['p'][laid['marks']], np.r_[1.0, edges[1:] * ps])
    assert np.all(laid['t'][15:] == t[0]) and np.isclose(laid['mixing'][0], q[-1] / (1 - q[-1]))
    col = lr.terluna_column(laid, MOON)
    layer_vapour = td.species_column(col, 'H2O')[::-1] * td.MOLAR_MASS['H2O'] / AVOGADRO * 1.0e4     # from the top
    state = q * np.diff(edges) * ps / MOON.gravity
    # nine layers stand above sigma 0.0766; the next, to sigma 0.1616, holds twice the state's vapour, and those
    # above it five times, while the whole column holds 3% more
    assert 1.9 < layer_vapour[9] / state[1] < 2.2 and 5.0 < layer_vapour[:9].sum() / state[0] < 6.0
    assert 1.02 < layer_vapour.sum() / state.sum() < 1.04


@pytest.mark.parametrize('kw, message', (
    (dict(within='linear'), "'power' or 'even'"),
    (dict(sublayers=3), 'even count of sublayers'),
    (dict(top_pa=1.0e4), 'lies above its top full level'),
))
def test_a_layout_the_reference_lacks_is_refused(kw, message):
    t, q, ps = moist(HALF10)
    with pytest.raises(ValueError, match=message):
        lr.power_layout(t, q, ps, HALF10, **kw)
    with pytest.raises(ValueError, match='a column holds 10 levels'):
        lr.power_layout(t[:9], q[:9], ps, HALF10)


def test_the_worlds_gravity_sets_the_columns_mass():
    t, q, ps = moist(HALF10)
    col, _ = lr.column(lr.power_layout(t, q, ps, HALF10), MOON)
    assert np.isclose(col['layer_mass_kg_m2'].sum(), (ps - 1.0) / MOON.gravity) and np.all(col['g'] == MOON.gravity)


def test_the_reference_states_each_columns_range_and_the_tables_it_read(monkeypatch, tmp_path):
    """On the stand-in's tables: a column within the range reads `range` None; one whose lowest layer stands at
    400 K is refused by the model, and under the override gives the fluxes the kernel's own class gives, which
    holds the bound's value in silence, each with the report of the sublayers above 375 K. The identity states a
    product by its key and the cache as the cache."""
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    tables = standin.tables()
    t, q, ps = moist(HALF15)
    inside = lr.reference(lr.gt.Longwave(tables), MOON, t, 305.0, q, ps, 0.0, HALF15)
    assert inside['range'] is None and np.all(np.isfinite(inside['net'])) and inside['layers'] == 14 * 8 + 4 + 6
    hot = t.copy()
    hot[-1] = 400.0
    with pytest.raises(lr.gt.OutsideRange, match='temperature above 375 K'):
        lr.reference(lr.gt.Longwave(tables), MOON, hot, 305.0, q, ps, 0.0, HALF15)
    held = lr.reference(lr.gt.Longwave(tables, beyond='hold'), MOON, hot, 305.0, q, ps, 0.0, HALF15)
    kernel = lr.reference(lr.ck.CKLongwave(tables), MOON, hot, 305.0, q, ps, 0.0, HALF15)
    assert np.array_equal(held['net'], kernel['net']) and held['range'] == kernel['range']
    (row,) = held['range']['beyond']
    assert (row['quantity'], row['bound'], row['limit']) == ('temperature_k', 'upper', 375.0)
    assert 0 < row['layers'] == held['range']['outside'] <= 8 and 375.0 < row['furthest'] < 440.0
    laid, col, extra = lr.laid_column(MOON, hot, q, ps, HALF15)
    assert lr.column_range(col) == held['range'] and extra is None and laid['sublayers'] == 8
    ident = lr.identity(lr.gt.Longwave(standin.tables(product=True)))
    assert ident['tables'] == dict(stage='gas-tables', key='f' * 64, table_key=standin.TABLE_KEY, nodes=2268)
    assert ident['table_key'] == standin.TABLE_KEY and len(ident['code_sha256']['gas_tables.py']) == 64
    cache = lr.identity(lr.ck.CKLongwave(tables))['tables']
    assert cache['table_key'] == standin.TABLE_KEY and cache['source'].startswith("the reference tool's cache")


@needs_table
def test_a_black_surface_gives_the_models_own_fluxes_and_a_grey_one_returns_the_rest():
    model = lr.ck.CKLongwave()
    t, q, ps = moist(HALF15)
    col, extra = lr.column(lr.power_layout(t, q, ps, HALF15), MOON)
    up, down = lr.fluxes(model, col, 305.0, 1.0, extra)
    own = model.fluxes(col, t_surface=305.0)
    assert np.allclose(up, own['up']) and np.allclose(down, own['down'])
    grey_up, grey_down = lr.fluxes(model, col, 305.0, 0.98, extra)
    assert np.allclose(grey_down, down)
    assert np.isclose(grey_up[0], 0.98 * up[0] + 0.02 * down[0], rtol=1e-12)
    # the ground's net flux: the grey surface emits 2% less and absorbs 2% less
    assert np.isclose((grey_down - grey_up)[0], 0.98 * (down - up)[0], rtol=1e-12)


@needs_table
def test_the_reference_returns_fluxes_at_the_gcms_half_levels_under_each_layout():
    model = lr.ck.CKLongwave()
    t, q, ps = moist(HALF15)
    out = {name: lr.reference(model, MOON, t, 305.0, q, ps, 0.0, HALF15, layout=name) for name in ('power', 'even', 'terluna')}
    for name, r in out.items():
        assert r['net'].shape == (16,) and np.isclose(-r['net'][0], r['outgoing']) and r['net'][-1] < 0.0
    assert out['power']['layers'] == 14 * 8 + 4 + 6 and out['terluna']['layers'] == 23
    # Terluna's lay-out holds more vapour aloft and so reads the outgoing infrared lowest; the even one lies between
    assert out['terluna']['outgoing'] < out['even']['outgoing'] < out['power']['outgoing']
    assert 1.0 < out['power']['outgoing'] - out['terluna']['outgoing'] < 40.0
    with pytest.raises(ValueError, match="Terluna's lay-out holds no ozone"):
        lr.reference(model, MOON, t, 305.0, q, ps, 0.0, HALF15, layout='terluna', ozone_cm=np.full(15, 0.01))
    ident = lr.identity()
    assert len(ident['table_key']) == 16 and ident['bands'] == 16 and ident['g_points'] == 16
