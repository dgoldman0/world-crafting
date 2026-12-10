"""Tests of the ledger's builder as the lab holds it (climate/gcm/twilight.py, the port of 10 December 2026): the
design column by ground temperature, a stored case read outside the tree, the sharing of a ledger's terms among
another level set's layers, the table's terms in its two modes and the infrared of a column alone, on small cases
that run anywhere, with the design case's table rebuilt byte for byte from the ledger in the tree; and, where the
lab's store holds Terluna's ledger of the 301.0 K column and the stored case at 308 K, that column rebuilt, the
table the Open Moon runs read rebuilt byte for byte, and, where the line model's inputs stand as well, its sixteen
longwave rows returned from the line model.

The first test is Terluna's (climate/tests/test_twilight.py at 33652197), without its checks of the product's path
and of the sky model's register, which the port leaves out; the others are the lab's own.
"""
import hashlib
import json
import os
import shutil

import numpy as np
import pytest

from atmosphere.radiative_convective import fetch_inputs
from climate.gcm import curved_escape as ce
from climate.gcm import levels as lv
from climate.gcm import twilight as tw

# The Open Moon runs' fifteen levels, as their namelists state them.
OPEN_MOON_HALF = (0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666,
                  0.9883, 1.0)
TABLE_SHA256 = 'a74f3d641620aa522e1c0e56d01c708dacd6ccabd63f9ce669db3df1964d6646'     # twilight.dat of those runs
# Its two longwave rows: the escape of the fifteen layers, top first, and of the ground, W/m2, and their temperatures.
TABLE_ESCAPE = (1.107693, 1.749476, 4.932180, 4.637460, 2.853108, 2.205381, 1.296308, 0.4422430, 0.2265870, 0.1783827,
                0.05334160, 0.05257740, 0.03912737, 0.03316660, 0.01788240, 0.02629800)
TABLE_TEMPERATURE = (166.342, 195.346, 229.435, 252.775, 268.529, 279.602, 286.910, 291.848, 293.375, 293.775, 298.480,
                     298.480, 298.480, 298.480, 298.480, 301.0)
# The rebuilt rows stand within this of the table's. The ledger keeps six significant figures by shell, a layer sums
# up to thirty shells, and the optics are held in single precision: the rebuild of 10 December 2026 by the reading of
# the curved escape stood 0.000023 W/m2 off at the most (lab/validation/curved_escape.json, method_checks), so four
# times that bounds a row. This test's run of that day on the compute machine stood 0.0000081 W/m2 off at the most,
# and 0.0005 K in the layers' temperatures.
ROW_TOLERANCE_W_M2 = 1.0e-4
# A ledger's own layers, laid again from its six-figure shells, stand within these of its own, each bound two to
# three times the largest that the checks of the two ledgers give on the fifteen levels (levels_ledger, `check`):
# 0.000023 W/m2 for the infrared's rows, 0.0007 K for the layers' temperatures and, for the sunlight's terms, which
# are shares of the sunlight at the beam, 1.9 parts in 100,000 of the largest term.
LAID_W_M2, LAID_K, LAID_SHARE = 5.0e-5, 2.0e-3, 5.0e-5
# A ledger keeps six significant figures of its column: a figure rounded so stands within five parts in a million of
# the value it rounds, and one part in 100,000 bounds it.
SIX_FIGURES = 1.0e-5
needs_lines = pytest.mark.skipif(fetch_inputs.restore()['status'] != 'PASS',
                                 reason="the line model's inputs are absent (atmosphere/radiative_convective/inputs)")


def in_the_store(get):
    """What the lab's store holds for the builder, or a skip where the store is unset or lacks a file. A file the
    store holds with other bytes than its record fails the test."""
    from worldlab.data import DataError, Manifest
    try:
        status = Manifest().status(tw.STORE_ENTRIES)
    except DataError as unset:
        pytest.skip(f"the lab's store is unset: {unset}")
    assert status['changed'] == [], "the store's copies differ from their records"
    if status['missing']:
        pytest.skip(f"the lab's store lacks {', '.join(status['missing'])}")
    return get()


@pytest.fixture
def no_cases_elsewhere(monkeypatch):
    from illumination.surface_light import model as surface
    monkeypatch.setattr(surface, 'STORED_ELSEWHERE', {})
    return surface


def test_the_301_k_column_is_built_between_the_stored_cases_that_bracket_it():
    from illumination.surface_light import model as surface
    assert tw.design_column() is surface.COLUMNS[tw.WORLD]
    assert tw.design_column(surface.DESIGN_TS) is surface.COLUMNS[tw.WORLD]
    column = tw.design_column(301.0)
    assert column.name == 'moon_1.2atm_ts301' and column.surface_temperature_k == 301.0
    (lo, wlo), (hi, whi) = column.stored
    assert (lo, hi) == ('moon_1.2atm_titania_stack_ts298', 'moon_1.2atm_titania_stack_ts308')
    assert (wlo, whi) == pytest.approx((0.7, 0.3))
    # The design column's own weights come out of the same rule.
    again = tw.design_column(294.9000001)
    assert [w for _, w in again.stored] == pytest.approx([w for _, w in surface.COLUMNS[tw.WORLD].stored], abs=1e-6)
    with pytest.raises(ValueError):
        tw.design_column(312.0)
    assert tw.stored_case(288.0) == 'moon_1.2atm_titania_stack' and hi in tw.STORE_CASES


def test_a_stored_case_outside_the_tree_is_read_where_it_is_named(tmp_path, no_cases_elsewhere):
    surface = no_cases_elsewhere
    name = 'moon_1.2atm_titania_stack_ts298'
    own = surface.stored_case(name)
    profile, case = tmp_path / 'a' / 'table.csv', tmp_path / 'b' / 'summary.json'
    for target, source in ((profile, surface.MIDDLE / 'profiles' / f'{name}.csv'),
                           (case, surface.MIDDLE / 'cases' / f'{name}.json')):
        target.parent.mkdir()
        shutil.copy(source, target)
    assert surface.in_the_tree(name) and not surface.in_the_tree('a_case_kept_elsewhere')
    with pytest.raises(FileNotFoundError):
        surface.stored_case('a_case_kept_elsewhere')
    surface.register_stored_case('a_case_kept_elsewhere', profile, case)
    table, summary, digest = surface.stored_case('a_case_kept_elsewhere')
    assert digest == own[2] and summary == own[1] and np.array_equal(table['t_k'], own[0]['t_k'])
    # a case the tree holds keeps the tree's own: naming other files for it is refused
    with pytest.raises(ValueError, match='stands in this tree'):
        surface.register_stored_case(name, case, profile)
    assert name not in surface.STORED_ELSEWHERE and surface.stored_case(name)[2] == own[2]
    # the design column's cases stand in the tree, so the store is asked for none of them
    assert tw.stored_cases_from_the_store(tw.design_column(), store=tmp_path / 'an_empty_store') == []
    lost = tw.replace(tw.design_column(), stored=(('moon_1.2atm_titania_stack_ts999', 1.0),))
    with pytest.raises(FileNotFoundError, match='neither in this tree nor among'):
        tw.stored_cases_from_the_store(lost)


def test_a_case_the_store_lacks_is_refused_whatever_an_earlier_call_named(tmp_path, no_cases_elsewhere):
    """The column at 301.0 K takes the case at 308 K from the store: a store without it raises the store's own
    error at each call, an earlier call's naming aside."""
    from worldlab.data import DataError
    surface, column = no_cases_elsewhere, tw.design_column(301.0)
    with pytest.raises(DataError):
        tw.stored_cases_from_the_store(column, store=tmp_path)
    surface.STORED_ELSEWHERE['moon_1.2atm_titania_stack_ts308'] = (tmp_path / 'x.csv', tmp_path / 'x.json')
    with pytest.raises(DataError):                                                        # as an earlier call leaves it
        tw.stored_cases_from_the_store(column, store=tmp_path)


def test_the_stores_case_is_named_at_each_call(no_cases_elsewhere):
    surface, column = no_cases_elsewhere, tw.design_column(301.0)
    case = 'moon_1.2atm_titania_stack_ts308'
    assert in_the_store(lambda: tw.stored_cases_from_the_store(column)) == [case]
    assert tw.stored_cases_from_the_store(column) == [case] and list(surface.STORED_ELSEWHERE) == [case]


def test_the_shells_share_out_among_another_sets_layers():
    p_edges = np.exp(np.linspace(np.log(124478.0), np.log(0.1), 101))
    rng = np.random.default_rng(3)
    shells = rng.random((100, 4))
    ten = tw.onto_gcm_layers(shells, p_edges)
    assert np.allclose(ten, tw.onto_gcm_layers(shells, p_edges, lv.plasim_half()), rtol=1e-12)   # the ten by default
    fifteen = tw.onto_gcm_layers(shells, p_edges, OPEN_MOON_HALF)
    assert fifteen.shape == (15, 4) and np.allclose(fifteen.sum(0), shells.sum(0))
    assert np.allclose(ten.sum(0), shells.sum(0))
    assert np.allclose(fifteen[:6], ten[:6]) and np.allclose(fifteen[6:].sum(0), ten[6:].sum(0))   # six shared whole
    assert np.allclose(fifteen, ce.onto_layers(shells, p_edges, OPEN_MOON_HALF))            # the reading's own sharing


@pytest.fixture(scope='module')
def ledger():
    """The ledger in the lab's tree, on the design column at 294.9 K."""
    return json.loads(tw.OUT.read_text())


def test_a_ledgers_terms_come_back_on_its_own_ten_levels(ledger):
    again = tw.terms_on_levels(ledger, lv.plasim_half())
    for block, key in (('gcm_term', 'layers'), ('gcm_term_cone', 'layers')):
        own = np.array(ledger[block][key])
        assert np.abs(np.array(again[block][key]) - own).max() < LAID_SHARE * np.abs(own).max()
    assert again['gcm_term']['ground'] == ledger['gcm_term']['ground']
    alone = tw.infrared_on_levels(ledger, lv.plasim_half())['gcm_layers']
    for key, bound in (('cone', LAID_W_M2), ('curved', LAID_W_M2), ('temperature_k', LAID_K)):
        own = np.array(ledger['longwave']['gcm_layers'][key])
        assert np.abs(np.array(again['longwave']['gcm_layers'][key]) - own).max() < bound
        assert np.array_equal(again['longwave']['gcm_layers'][key], alone[key])


def test_a_ledger_laid_on_fifteen_levels_keeps_its_sums_and_its_shared_layers(ledger):
    laid = tw.levels_ledger(tw.OUT, OPEN_MOON_HALF, 'open-moon-15')
    assert laid['schema'] == tw.LEVELS_SCHEMA and laid['ledger'] == 'twilight.json'
    assert laid['ledger_sha256'] == hashlib.sha256(tw.OUT.read_bytes()).hexdigest()[:16]
    assert laid['levels']['name'] == 'open-moon-15' and laid['levels']['half_levels'] == list(OPEN_MOON_HALF)
    assert laid['levels']['shared_with_the_ten'] == 6 and len(laid['longwave']['gcm_layers']['curved']) == 15
    check = laid['check']
    assert max(check[f'longwave_{k}_ten_levels_largest_difference'] for k in ('cone', 'curved')) < LAID_W_M2
    assert check['longwave_temperature_k_ten_levels_largest_difference'] < LAID_K
    for k in ('curved_light', 'cone'):
        assert check[f'{k}_ten_levels_largest_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
        assert check[f'{k}_shared_layers_largest_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
        assert check[f'{k}_split_layers_sum_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
    assert max(check[f'longwave_{k}_split_layers_sum_difference'] for k in ('cone', 'curved')) < LAID_W_M2
    lw = laid['longwave']
    assert lw['ground_curved_w_m2'] == ledger['longwave']['ground_curved_w_m2']
    assert sum(lw['gcm_layers']['curved']) == pytest.approx(sum(ledger['longwave']['shells']['curved']), rel=1e-5)
    assert np.array(laid['gcm_term']['layers']).shape == (15, len(ledger['gcm_term']['elevation_deg']))
    # a set that shares no layer with the ten is laid all the same
    apart = tw.levels_ledger(tw.OUT, [0.2, 0.45, 0.7, 1.0], 'four')
    assert apart['levels']['shared_with_the_ten'] == 0
    assert apart['check']['cone_shared_layers_largest_difference'] == 0.0
    # a generated set keeps its own doubles in the product, which the writer reads within 1e-9 of the run's
    generated = lv.generate(**lv.TERLUNA_OPEN_MOON_LEVELS)
    assert generated[0] != OPEN_MOON_HALF[0] and np.allclose(generated, OPEN_MOON_HALF, atol=1e-12)
    own = tw.levels_ledger(tw.OUT, generated, 'generated')
    assert own['levels']['half_levels'] == generated.tolist() and own['levels']['shared_with_the_ten'] == 6
    assert own['longwave'] == laid['longwave'] and tw.table_terms(own)['half_levels'] == tuple(generated.tolist())


def product(elevations=(0.0, 5.0), layers=3):
    """A small ledger's GCM terms: each layer's sunlight and cone by elevation, and its infrared."""
    rise = np.arange(1, layers + 1)[:, None] * (1.0 + np.arange(len(elevations)))[None, :]
    return dict(gcm_term=dict(elevation_deg=list(elevations), ground=[0.25] * len(elevations),
                              layers=(0.01 * rise).tolist()),
                gcm_term_cone=dict(layers=(0.001 * rise).tolist()),
                longwave=dict(ground_curved_w_m2=0.03, ground_temperature_k=301.0,
                              gcm_layers=dict(curved=[0.3, 1.0, 0.1][:layers], cone=[0.8, 3.9, 0.01][:layers],
                                              temperature_k=[166.0, 230.0, 298.0][:layers])))


def test_the_tables_terms_take_the_cone_in_full_mode_alone():
    curved, full = tw.table_terms(product(), 'curved'), tw.table_terms(product())
    assert curved['elevation_deg'] == full['elevation_deg'] == (0.0, 5.0)
    assert curved['ground'] == full['ground'] == (0.25, 0.25)
    assert curved['layers'] == ((0.01, 0.02), (0.02, 0.04), (0.03, 0.06))
    assert np.allclose(full['layers'], 1.1 * np.array(curved['layers']))
    assert curved['escape_w_m2'] == (0.3, 1.0, 0.1, 0.03)
    assert full['escape_w_m2'] == pytest.approx((1.1, 4.9, 0.11, 0.03))
    assert curved['escape_temperature_k'] == full['escape_temperature_k'] == (166.0, 230.0, 298.0, 301.0)
    assert curved['half_levels'] is None
    stated = tw.table_terms(dict(product(), levels=dict(half_levels=[0.3, 0.7, 1.0])))
    assert stated['half_levels'] == (0.3, 0.7, 1.0)
    with pytest.raises(ValueError, match="one of \\('curved', 'full'\\)"):
        tw.table_terms(product(), 'path')


def test_the_lab_writes_the_table_from_the_terms():
    from worldlab import exoplasim as ex
    terms = tw.table_terms(product())
    text = ex.twilight_table(ex.Ledger(slant=(0.0, 0.0, 0.0), slant_air=(0.0, 0.0, 0.0), **terms), 3)
    rows = text.splitlines()
    assert rows[0] == '2' and len(rows) == 5
    assert rows[1].split() == ['0.000000e+00', '2.500000e-01', '1.100000e-02', '2.200000e-02', '3.300000e-02']
    assert [float(x) for x in rows[3].split()] == pytest.approx([1.1, 4.9, 0.11, 0.03])
    assert rows[4].split()[-1] == '3.010000e+02'


def test_the_design_cases_table_is_rebuilt_from_the_ledger_in_the_tree(ledger):
    """The ledger on the design column at 294.9 K, on its own ten levels and in full mode, written by the lab's
    writer, is the table of Terluna's design case A28_corrected_970, byte for byte; the curved mode gives another."""
    from worldlab import exoplasim as ex
    table = tw.ROOT.parent / 'models' / 'exoplasim' / 'design_case' / 'A28_corrected_970' / 'twilight.dat'
    written = {mode: ex.twilight_table(ex.Ledger(slant=(0.0, 0.0, 0.0), slant_air=(0.0, 0.0, 0.0),
                                                 **tw.table_terms(ledger, mode)), 10) for mode in tw.TABLE_MODES}
    assert written['full'] == table.read_text() and written['curved'] != written['full']
    assert hashlib.sha256(table.read_bytes()).hexdigest().startswith('33f11867ade29a40')


def test_the_infrared_alone_holds_a_ledgers_infrared_for_a_column(monkeypatch):
    """On the design column, with a coarse grey spectrum in the line model's place: the product's form, the escape
    as the shells' infrared less the flat layers', and its laying on fifteen levels."""
    from atmosphere.radiative_convective import optics

    asked = []

    def grey(col, cfg):
        asked.append(cfg)
        nu = np.linspace(100.0, 1500.0, 141)
        column = np.asarray(col['layer_column_cm2']) * (0.2 + np.asarray(col['layer_x_h2o']) * 2.0e3)
        return nu, np.outer(column / column.sum() * 3.0, 1.0 + 0.5 * np.sin(nu / 90.0))

    monkeypatch.setattr(optics, 'optical_depth', grey)
    found = tw.infrared_terms(processes=1)
    assert len(asked) == 1 and asked[0] == tw.replace(optics.LONGWAVE, processes=1)       # the line model's own grid
    assert found['schema'] == tw.INFRARED_SCHEMA != tw.SCHEMA and found['column_name'] == tw.WORLD
    source = found['column']['source']
    assert source['surface_temperature_k'] == 294.9 and set(source['stored_cases']) == set(source['stored_case_tables'])
    lw, shells = found['longwave'], found['shells_w_m2']
    assert len(shells['height_edges_km']) == len(shells['pressure_edges_pa']) == 101
    assert shells['height_edges_km'][0] == 0.0
    olr = lw['olr_w_m2']
    assert olr['sphere'] > olr['sphere_shallow'] > olr['flat'] > 0.0
    assert lw['cone_w_m2'] == pytest.approx(olr['sphere'] - olr['sphere_shallow'], rel=1e-4)
    assert lw['curved_w_m2'] == pytest.approx(olr['sphere_shallow'] - olr['flat'], rel=1e-4)
    by_shell = sum(lw['shells']['cone']) + sum(lw['shells']['curved']) + lw['ground_curved_w_m2']
    assert by_shell == pytest.approx(olr['sphere'] - olr['flat'], rel=1e-4)
    assert len(lw['gcm_layers']['curved']) == 10 and lw['ground_temperature_k'] == 294.9
    laid = tw.infrared_on_levels(found, OPEN_MOON_HALF)
    assert len(laid['gcm_layers']['cone']) == 15
    assert sum(laid['gcm_layers']['cone']) == pytest.approx(sum(lw['shells']['cone']), rel=1e-9)
    assert np.all(np.diff(laid['gcm_layers']['temperature_k'][2:]) >= -1e-9)                 # warmer toward the ground


def test_the_301_k_column_is_rebuilt_with_the_stores_case(no_cases_elsewhere):
    """The design column at 301.0 K, built with the stored case at 308 K from the lab's store, is the column of
    Terluna's ledger in the store, in each figure the ledger keeps: its surface pressure, vapour, tropopause, the
    hashes of its stored cases, and its shells' edges and temperatures."""
    surface, column = no_cases_elsewhere, tw.design_column(301.0)
    assert in_the_store(lambda: tw.stored_cases_from_the_store(column)) == ['moon_1.2atm_titania_stack_ts308']
    product = json.loads(tw.ledger_in_the_store().read_text())
    col, air, _, built_from = surface.build(column)
    recorded = product['column']
    assert built_from == recorded['source']['stored_case_tables']
    assert float(col['surface_pressure_pa']) == pytest.approx(recorded['surface_pressure_pa'], rel=SIX_FIGURES)
    assert float(col['tropopause_pa']) == pytest.approx(recorded['tropopause_pa'], rel=SIX_FIGURES)
    water = col['layer_mass_kg_m2'] * tw.water_fraction(col['layer_x_h2o'], air.molar_mass)
    assert float(water.sum()) == pytest.approx(recorded['water_kg_m2'], rel=SIX_FIGURES)
    shells = product['shells_w_m2']
    assert np.allclose(col['p_pa'], shells['pressure_edges_pa'], rtol=SIX_FIGURES)
    assert np.allclose(col['z_m'] / 1e3, shells['height_edges_km'], rtol=SIX_FIGURES, atol=1e-6)
    assert np.allclose(col['layer_t_k'], product['longwave']['shells']['temperature_k'], rtol=SIX_FIGURES)


def test_the_open_moons_table_is_rebuilt_from_terlunas_ledger_in_the_store():
    """Terluna's ledger of the 301.0 K column, laid on the runs' fifteen levels and written by the lab's writer in
    full mode, is the table the Open Moon runs read, byte for byte."""
    from worldlab import exoplasim as ex
    path = in_the_store(tw.ledger_in_the_store)
    laid = tw.levels_ledger(path, OPEN_MOON_HALF, 'open-moon-15')
    assert json.loads(path.read_text())['column']['source']['stored_cases'] == {
        'moon_1.2atm_titania_stack_ts298': 0.7, 'moon_1.2atm_titania_stack_ts308': 0.3}
    terms = tw.table_terms(laid, 'full')
    assert terms['half_levels'] == OPEN_MOON_HALF
    assert terms['escape_w_m2'] == pytest.approx(TABLE_ESCAPE, rel=1e-6)
    assert terms['escape_temperature_k'] == pytest.approx(TABLE_TEMPERATURE, rel=1e-6)
    text = ex.twilight_table(ex.Ledger(slant=(0.0, 0.0, 0.0), slant_air=(0.0, 0.0, 0.0), **terms), len(OPEN_MOON_HALF))
    assert hashlib.sha256(text.encode()).hexdigest() == TABLE_SHA256


@needs_lines
def test_the_301_k_columns_infrared_returns_the_tables_sixteen_rows(no_cases_elsewhere, record_property):
    """The design column at 301.0 K, built from the stored cases with the one at 308 K from the lab's store, its
    line optics computed anew and its infrared traced: laid on the fifteen levels, the cone and the curved escape
    together return the table's longwave rows within ROW_TOLERANCE_W_M2, and the layers' temperatures within 0.002
    K. About a minute on six processes."""
    column = tw.design_column(301.0)
    assert in_the_store(lambda: tw.stored_cases_from_the_store(column)) == ['moon_1.2atm_titania_stack_ts308']
    found = tw.infrared_terms(column, processes=min(6, os.cpu_count() or 1))
    assert found['column']['source']['stored_case_tables'] == {'moon_1.2atm_titania_stack_ts298': '2144c1b0f2818eb4',
                                                               'moon_1.2atm_titania_stack_ts308': '3ec5cfc5100f8902'}
    laid = tw.infrared_on_levels(found, OPEN_MOON_HALF)
    rows = [a + b for a, b in zip(laid['gcm_layers']['curved'], laid['gcm_layers']['cone'])]
    rows.append(laid['ground_curved_w_m2'])
    temperatures = list(laid['gcm_layers']['temperature_k']) + [laid['ground_temperature_k']]
    olr = found['longwave']['olr_w_m2']
    record_property('largest_row_difference_w_m2', float(np.abs(np.array(rows) - np.array(TABLE_ESCAPE)).max()))
    record_property('largest_temperature_difference_k',
                    float(np.abs(np.array(temperatures) - np.array(TABLE_TEMPERATURE)).max()))
    record_property('outgoing_infrared_flat_and_shells_w_m2', [olr['flat'], olr['sphere']])
    assert np.abs(np.array(rows) - np.array(TABLE_ESCAPE)).max() < ROW_TOLERANCE_W_M2
    assert np.abs(np.array(temperatures) - np.array(TABLE_TEMPERATURE)).max() < LAID_K
    assert (olr['flat'], olr['sphere']) == pytest.approx((239.843, 259.695), abs=2e-3)    # Terluna's ledger there
