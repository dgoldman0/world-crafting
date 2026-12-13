"""Tests of the gas tables' arrays as a product and of their range (atmosphere/radiative_convective/gas_tables.py),
on a stand-in for the kernel (gas_tables_standin.py), so that they take no spectroscopic input: the node sets and
names, the stated range, the report at each bound and over a pass, the model's refusal and its override, a product
that leaves nodes out, the cache's nodes on first use, the kernel's nodes computed into a folder, and a product's
arrays read back equal to the cache's."""
import hashlib
import json
import os
import pickle
import signal
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

import numpy as np
import pytest

from atmosphere.radiative_convective import ck, gas_tables as gt
from atmosphere.tests import gas_tables_standin as standin

INSIDE = dict(p=[2.0e4, 3.0e3, 40.0], t=[280.0, 230.0, 200.0], x=[0.02, 1.0e-3, 1.0e-5])


@pytest.fixture
def kernel(monkeypatch, tmp_path):
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    return tmp_path


def moist_column(ground_t=290.0, top_pa=10.0):
    p = np.geomspace(1.0e5, top_pa, 14)
    return standin.column(p, np.linspace(ground_t, 200.0, 14), np.geomspace(0.02, 1.0e-6, 14))


def test_the_nodes_bear_the_kernels_names_and_the_sets_are_the_kernels():
    assert gt.node_name('H2O', 3, 11, 4) == ck._path('H2O', 3, 11, 4).stem == 'H2O_p03_t11_x4'
    assert gt.node_of('CO2_p26_t00_x0') == ('CO2', 26, 0, 0)
    every, routine = gt.declared('every'), gt.declared('routine')
    assert len(every) == 27 * 12 * 5 + 2 * 27 * 12 == 2268 and len(set(every)) == 2268
    assert len(routine) == 1683 and set(routine) < set(every)
    assert [sum(1 for n in routine if n[0] == m) for m in gt.GASES] == [1065, 309, 309]
    assert all(ck.routine(*n) for n in routine) and not any(ck.routine(*n) for n in set(every) - set(routine))
    assert gt.checked_nodes([every[5], every[2], every[5]]) == [every[2], every[5]]
    with pytest.raises(ValueError, match='one of'):
        gt.declared('some')
    with pytest.raises(ValueError, match='hold no node'):
        gt.checked_nodes([('CO2', 0, 0, 1)])


def test_the_stated_range_is_the_node_axes_with_what_a_set_leaves_out():
    stated = gt.stated_range()
    assert stated['pressure_pa'] == [0.1, 10.0 ** 5.5] and stated['temperature_k'] == [100.0, 375.0]
    assert stated['water_fraction'] == [0.0, 0.5] and 'nodes' not in stated
    routine = gt.stated_range(gt.declared('routine'), 'routine')
    assert routine['nodes'] == dict(H2O=dict(held=1065, of=1620), CO2=dict(held=309, of=324), O3=dict(held=309, of=324))
    assert routine['left_out']['nodes'] == 585 and '0.05' in routine['left_out']['which']
    assert 'left_out' not in gt.stated_range(gt.declared('every'), 'every')
    made_on = gt.settings()
    assert len(made_on['bands_cm1']) == 16 and len(made_on['g']) == 16 and np.isclose(sum(made_on['weights']), 1.0)
    assert made_on['pairs'] == ['N2-N2', 'O2-N2', 'O2-O2', 'N2-H2O']


def test_a_products_range_states_the_temperatures_each_pairs_sets_span(kernel):
    """The stand-in's pairs each hold a band below 650 cm-1 over 70 to 400 K and one near 8000 cm-1: the range
    states the first, which lies within the tables' wavenumbers, for each of the four pairs."""
    spans = gt.pair_spans()
    assert [row['pair'] for row in spans] == gt.settings()['pairs']
    assert all(row['band_cm1'] == [0.0, 650.0] and row['temperature_k'] == [70.0, 400.0] for row in spans)
    assert gt.table_record(gt.declared('every')[:3], ck.table_key())['range']['pairs_data'] == spans


@pytest.mark.parametrize('quantity, bound, limit, value', (
    ('pressure_pa', 'lower', 0.1, 0.05),
    ('pressure_pa', 'upper', 10.0 ** 5.5, 4.0e5),
    ('temperature_k', 'lower', 100.0, 92.5),
    ('temperature_k', 'upper', 375.0, 381.0),
    ('water_fraction', 'lower', 0.0, -0.01),
    ('water_fraction', 'upper', 0.5, 0.62),
))
def test_the_report_names_the_quantity_the_bound_the_distance_and_the_layers(quantity, bound, limit, value):
    """A column with two layers beyond one bound: the report holds one row, for that quantity and bound, with the
    limit, the two layers, the further value and its distance; a layer at the bound itself lies inside."""
    layers = {k: list(v) for k, v in INSIDE.items()}
    name = dict(pressure_pa='p', temperature_k='t', water_fraction='x')[quantity]
    nearer = limit + 0.5 * (value - limit)
    layers[name][0], layers[name][2] = value, nearer
    report = gt.departures(layers['p'], layers['t'], layers['x'])
    assert (report['layers'], report['outside'], report['lacking']) == (3, 2, None)
    (row,) = report['beyond']
    assert (row['quantity'], row['bound'], row['limit'], row['layers']) == (quantity, bound, limit, 2)
    assert row['furthest'] == value and row['by'] == pytest.approx(abs(value - limit))
    if quantity == 'pressure_pa':
        assert row['factor'] == pytest.approx(max(value / limit, limit / value))
    words = gt.describe(report)
    assert ('below' if bound == 'lower' else 'above') in words and '2 layers' in words
    layers[name][0], layers[name][2] = limit, limit
    assert gt.departures(layers['p'], layers['t'], layers['x']) is None
    assert gt.departures(**INSIDE) is None


def test_a_pass_counts_its_columns_and_keeps_the_furthest_value():
    warm = gt.departures([1.0e5, 5.0e4], [380.0, 376.0], [0.02, 0.01])
    warmer = gt.departures([1.0e5, 5.0e4, 0.05], [390.0, 300.0, 200.0], [0.02, 0.01, 0.0])
    merged = gt.merge([None, warm, None, warmer])
    assert (merged['columns'], merged['columns_outside'], merged['layers_outside']) == (4, 2, 4)
    low, high = merged['beyond']
    assert (low['quantity'], low['bound'], low['columns'], low['layers'], low['furthest']) == \
        ('pressure_pa', 'lower', 1, 1, 0.05)
    assert (high['quantity'], high['bound'], high['columns'], high['layers']) == ('temperature_k', 'upper', 2, 3)
    assert high['furthest'] == 390.0 and high['by'] == 15.0 and merged['lacking'] is None
    assert '4 layers in 2 of 4 columns' in gt.describe(merged) and '3 layers of 2 columns' in gt.describe(merged)
    clear = gt.merge([None, None], columns=2)
    assert clear == dict(columns=2, columns_outside=0, layers_outside=0, beyond=[], lacking=None)


def test_within_the_range_the_model_gives_the_kernels_fluxes_to_the_bit(kernel):
    tables, col = standin.tables(), moist_column()
    ours, theirs = gt.Longwave(tables), ck.CKLongwave(tables)
    a, b = ours.fluxes(col), theirs.fluxes(col)
    assert np.array_equal(a['up'], b['up']) and np.array_equal(a['down'], b['down']) and ours.range is None
    assert a['olr'] > 0.0 and np.all(np.isfinite(a['up']))


def test_beyond_the_range_the_model_refuses_and_the_override_holds_the_bound_and_reports(kernel):
    """A ground layer at 385 K lies beyond the upper temperature bound: the model refuses the column and its error
    carries the report; under the override it gives the fluxes the kernel gives, which holds the bound's value,
    and keeps the report."""
    tables, col = standin.tables(), moist_column(ground_t=395.0)
    assert col['layer_t_k'][0] > 375.0 > col['layer_t_k'][1]
    with pytest.raises(gt.OutsideRange, match="temperature above 375 K in 1 layer.*beyond='hold'") as refused:
        gt.Longwave(tables).fluxes(col)
    (row,) = refused.value.report['beyond']
    assert (row['quantity'], row['bound'], row['layers']) == ('temperature_k', 'upper', 1)
    held = gt.Longwave(tables, beyond='hold')
    a, b = held.fluxes(col), ck.CKLongwave(tables).fluxes(col)
    assert np.array_equal(a['up'], b['up']) and np.array_equal(a['down'], b['down'])
    assert held.range['beyond'] == refused.value.report['beyond'] and held.range['outside'] == 1
    held.fluxes(moist_column())
    assert held.range is None                                   # the report is the last column's
    back = pickle.loads(pickle.dumps(refused.value))            # as a pool's worker hands it to the pass
    assert isinstance(back, gt.OutsideRange) and back.report == refused.value.report and str(back) == str(refused.value)
    with pytest.raises(ValueError, match='one of'):
        gt.Longwave(tables, beyond='warn')


def test_a_layer_on_a_node_a_product_leaves_out_is_refused_under_either_setting(kernel, monkeypatch):
    """The routine set leaves out water fractions above 0.05 below 1e4 Pa. A layer of 0.1 at 100 Pa takes four
    such nodes: a product refuses it under the override too, naming the nodes, and computes none."""
    monkeypatch.setattr(ck, '_node', lambda job: pytest.fail(f'a product computed the node {job}'))
    tables = standin.tables(gt.declared('routine'), product=True)
    col = standin.column([150.0, 70.0], [250.0, 250.0], [0.1, 0.1])
    for beyond in gt.POLICIES:
        with pytest.raises(gt.OutsideRange, match='the product leaves out') as refused:
            gt.Longwave(tables, beyond=beyond).fluxes(col)
        lacking = refused.value.report['lacking']
        assert lacking['layers'] == 1 and len(lacking['nodes']) == 4
        assert all(gt.node_of(n)[0] == 'H2O' and gt.node_of(n)[3] == 3 for n in lacking['nodes'])
        assert refused.value.report['beyond'] == []
    inside = gt.Longwave(tables)
    assert np.all(np.isfinite(inside.fluxes(moist_column())['up'])) and inside.range is None
    merged = gt.merge([gt.departures([102.0], [250.0], [0.1], tables), None])
    assert merged['lacking']['columns'] == 1 and merged['lacking']['nodes'] == lacking['nodes']


def test_the_cache_computes_a_node_on_first_use_as_before(kernel):
    """On the tool's own cache the kernel fills a node a column first asks for: the routine nodes stand in the
    cache, the model takes the same column, and the four nodes appear there."""
    for n in gt.declared('routine'):
        standin.node(n)
    model = gt.Longwave()
    assert model.tables.get('product') is None and np.isnan(model.tables['gas']['H2O'][12, 6, 3, 0, 0])
    col = standin.column([150.0, 70.0], [250.0, 250.0], [0.1, 0.1])
    assert np.all(np.isfinite(model.fluxes(col)['up'])) and model.range is None
    assert (ck.CACHE / ck.table_key() / 'H2O_p12_t06_x3.npy').is_file()
    assert np.isfinite(model.tables['gas']['H2O'][12, 6, 3, 0, 0])


@pytest.mark.parametrize('processes', (1, 2))
def test_the_kernels_nodes_are_computed_into_a_folder_where_it_lacks_them(kernel, processes):
    nodes = gt.declared('every')[::97]
    held = ck.CACHE
    first = gt.compute(kernel / 'made', nodes[:5], processes=processes, nice=0)
    assert first['folder'] == kernel / 'made' / standin.TABLE_KEY and len(first['computed']) == 5
    again = gt.compute(kernel / 'made', nodes, processes=processes, nice=0)
    assert sorted(again['computed']) == sorted(gt.node_name(*n) for n in nodes[5:])
    assert all(seconds >= 0.0 for seconds in again['computed'].values())
    assert ck.CACHE == held and not held.exists()                # the kernel's cache stands where it stood, unwritten
    for n in nodes:
        assert np.array_equal(np.load(first['folder'] / f'{gt.node_name(*n)}.npy'), standin.k_of(*n))


def _dies_on_the_third_pressure(job):
    if job[1] == 2:
        os.kill(os.getpid(), signal.SIGKILL)                     # as the machine's memory killer ends a worker
    return standin.node(job)


def test_a_worker_that_dies_ends_the_computation_with_its_pools_error(kernel, monkeypatch):
    """One of two workers is killed at a node: the computation ends with the pool's error, where a pool that
    waits for the lost node would hang the build under its lock, and the nodes already written stay."""
    monkeypatch.setattr(ck, '_node', _dies_on_the_third_pressure)
    nodes = [('CO2', ip, 0, 0) for ip in range(6)]
    with pytest.raises(BrokenProcessPool):
        gt.compute(kernel / 'made', nodes, processes=2, nice=0)
    assert ck.CACHE == kernel / 'cache' / 'ck'                   # the kernel's cache is turned back
    monkeypatch.setattr(ck, '_node', standin.node)
    again = gt.compute(kernel / 'made', nodes, processes=2, nice=0)
    assert 'CO2_p02_t00_x0' in again['computed'] and len(list(again['folder'].glob('CO2_*.npy'))) == 6


def test_a_node_cut_short_or_of_another_form_reads_as_unsound(kernel, tmp_path):
    path = standin.node(('O3', 4, 5, 0))
    assert gt.sound(path)
    for content in (b'', path.read_bytes()[:200], b'no array at all'):
        (tmp_path / 'node.npy').write_bytes(content)
        assert not gt.sound(tmp_path / 'node.npy')
    for arr in (np.ones((ck.NB, ck.NG - 1)), np.full((ck.NB, ck.NG), np.nan), -np.ones((ck.NB, ck.NG))):
        np.save(tmp_path / 'node.npy', arr)
        assert not gt.sound(tmp_path / 'node.npy')
    assert not gt.sound(tmp_path / 'absent.npy')


def test_the_kernel_stands_byte_for_byte_as_it_came_from_terluna():
    """ck.py, spectroscopy.py and optics.py hold the bytes python/provenance.json records for them from Terluna:
    the product's key hashes the first two as the kernel, and the sky's optics hash all three into their own key,
    so the change that added this module leaves them untouched."""
    python = Path(gt.__file__).resolve().parents[2]
    recorded = {f['path']: f for f in json.loads((python / 'provenance.json').read_text())['files']}
    for name in ('ck.py', 'spectroscopy.py', 'optics.py'):
        entry = recorded[f'atmosphere/radiative_convective/{name}']
        assert 'terluna_sha256' not in entry and 'modified' not in entry
        assert hashlib.sha256((python / entry['path']).read_bytes()).hexdigest() == entry['sha256']


def test_a_products_arrays_read_back_equal_the_caches(kernel):
    """A read through a product against a read through the present cache, on the routine set: the same arrays for
    each gas, node by node and NaN where the set leaves a node out, and the same tables of the pairs."""
    routine = gt.declared('routine')
    for n in routine:
        standin.node(n)                                          # the present cache, as the kernel fills it
    cache = ck.load()
    record = standin.filed(kernel / 'product', routine, 'routine')
    product = gt.load(kernel / 'product')
    assert product['key'] == cache['key'] == standin.TABLE_KEY
    for m in gt.GASES:
        assert np.array_equal(product['gas'][m], cache['gas'][m], equal_nan=True)
        assert np.isnan(product['gas'][m][:, :, :, 0, 0]).sum() == {'H2O': 555, 'CO2': 15, 'O3': 15}[m]
    assert list(product['cia']) == list(cache['cia'])
    assert all(np.array_equal(product['cia'][name], cache['cia'][name]) for name in cache['cia'])
    assert product['product'] == dict(stage='gas-tables', key='a' * 64, table_key=standin.TABLE_KEY,
                                      content_sha256=record['content_sha256'], nodes=1683, rule='routine',
                                      range=record['range'])
    col = moist_column()
    a, b = gt.Longwave.from_product(kernel / 'product').fluxes(col), ck.CKLongwave(cache).fluxes(col)
    assert np.array_equal(a['up'], b['up']) and np.array_equal(a['down'], b['down'])


def test_a_product_is_refused_where_its_record_or_its_arrays_differ(kernel):
    nodes = gt.declared('every')[::211]
    folder = kernel / 'product'
    with pytest.raises(FileNotFoundError, match='no record'):
        gt.load(folder)
    record = standin.filed(folder, nodes)
    assert gt.load(folder)['product']['rule'] == 'stated'
    path = folder / gt.RECORD
    for change, message in ((dict(schema='worldlab.product.gas-tables/0'), 'schema'),
                            (dict(content_sha256='0' * 64), "differ from its record's digest")):
        path.write_text(json.dumps(dict(record, **change)))
        with pytest.raises(ValueError, match=message):
            gt.load(folder)
    other = json.loads(json.dumps(record))
    other['read_set']['settings']['temperature_k'][0] = 90.0
    path.write_text(json.dumps(other))
    with pytest.raises(ValueError, match='temperature_k differ'):
        gt.load(folder)
    path.write_text(json.dumps(record))
    node = folder / gt.NODES / standin.TABLE_KEY / f'{gt.node_name(*nodes[0])}.npy'
    np.save(node, 2.0 * np.load(node))
    with pytest.raises(ValueError, match="differ from its record's digest"):
        gt.load(folder)
    # a node of another shape under a record that names its bytes: the reader refuses the array itself
    np.save(node, np.ones((ck.NB, 1)))
    data = [(name, (folder / name).read_bytes()) for name in gt.product_files(record)]
    path.write_text(json.dumps(dict(record, content_sha256=gt.content_sha256(data))))
    with pytest.raises(ValueError, match='holds an array of shape'):
        gt.load(folder)
