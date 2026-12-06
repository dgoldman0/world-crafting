"""The gas tables as a product of the lab's store (worldlab.gas_tables), on the stand-in for the kernel
(python/atmosphere/tests/gas_tables_standin.py) and stand-in spectroscopic files, so that the tests take no
spectroscopic input and build no real node: the key's dependence on each input, the sources' check against the
tool's record, the record's content, a read through the product against a read through the present cache, a build
resumed, nodes adopted from a cache, the product a reader finds, the budget and the command."""
import hashlib
import json
import os
import stat

import numpy as np
import pytest

from atmosphere.radiative_convective import ck, fetch_inputs, gas_tables as gt, spectroscopy as sp
from atmosphere.tests import gas_tables_standin as standin
from worldlab import __main__ as commands, gas_tables, jobs, stages
from worldlab.data import DataError

FEW = gt.declared('every')[::173]                                # 14 nodes across the three gases
SOURCES = {'hitran_h2o_0-3500.par': 'a' * 64, 'hitran_cia_N2-N2_2021.cia': 'b' * 64}


@pytest.fixture
def lab(monkeypatch, tmp_path):
    """The stand-in kernel, a store, stated sources and a budget that any machine's load and disk pass."""
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    monkeypatch.setattr(gas_tables, 'sources', lambda store=None: dict(SOURCES))
    monkeypatch.setattr(jobs, 'budget', lambda lab=None: dict(jobs.BUDGET, threads=2, load_ceiling=1.0e9,
                                                             min_free_gb=0.0))
    store = tmp_path / 'store'
    store.mkdir()
    return store


def record_of(folder) -> dict:
    return json.loads((folder / gt.RECORD).read_text())


def test_the_key_follows_each_of_its_inputs(lab, monkeypatch, tmp_path):
    """The key changes with a module of the kernel, a source file's digest, the kernel's key of the table, a
    setting of the tables, the declared nodes and the environment's class, each alone; the modules that file and
    read the nodes stay out of it."""
    inputs, stated, rule = gas_tables.gather(FEW)
    assert rule is None and stated == FEW and set(inputs) == {'producer', 'sources', 'table_key', 'read_set', 'environment'}
    base = gas_tables.key(inputs)
    assert base == stages.key(inputs) == gas_tables.key(gas_tables.gather(list(reversed(FEW)))[0])
    kernel = 'python/atmosphere/radiative_convective/'
    assert {kernel + 'ck.py', kernel + 'spectroscopy.py', 'python/shared/constants.json'} <= set(inputs['producer'])
    assert kernel + 'gas_tables.py' not in inputs['producer'] and 'lab/worldlab/gas_tables.py' not in inputs['producer']
    assert inputs['table_key'] == standin.TABLE_KEY and inputs['read_set']['settings'] == gt.settings()
    assert inputs['read_set']['nodes'] == [gt.node_name(*n) for n in FEW]

    def changed(path, value):
        other = json.loads(json.dumps(inputs))
        node = other
        for part in path[:-1]:
            node = node[part]
        node[path[-1]] = value
        return gas_tables.key(other)

    keys = {base,
            changed(('producer', kernel + 'ck.py'), '0' * 64),
            changed(('producer', kernel + 'spectroscopy.py'), '0' * 64),
            changed(('sources', 'hitran_h2o_0-3500.par'), '0' * 64),
            changed(('table_key',), 'fedcba9876543210'),
            changed(('read_set', 'settings', 'kernel_version'), 4),
            changed(('read_set', 'settings', 'temperature_k'), [90.0] + gt.settings()['temperature_k'][1:]),
            changed(('read_set', 'nodes'), inputs['read_set']['nodes'][:-1]),
            changed(('environment', 'numpy'), '9.9')}
    assert len(keys) == 9
    # and gather itself reads each of them: a module's bytes, the sources, the kernel's key, the nodes, the class
    copy = tmp_path / 'ck_copy.py'
    copy.write_bytes((gas_tables.TOOL / 'ck.py').read_bytes() + b'\n# a changed kernel\n')
    with monkeypatch.context() as m:
        m.setattr(gas_tables, 'PRODUCER', (copy, *gas_tables.PRODUCER[1:]))
        m.setattr(stages, 'producer', lambda paths: {p.name: stages.sha256_file(p) for p in paths})
        swapped = gas_tables.key(gas_tables.gather(FEW)[0])
        m.setattr(gas_tables, 'PRODUCER', gas_tables.PRODUCER[1:])
        assert swapped != gas_tables.key(gas_tables.gather(FEW)[0])
    with monkeypatch.context() as m:
        m.setattr(gas_tables, 'sources', lambda store=None: dict(SOURCES, extra='c' * 64))
        assert gas_tables.key(gas_tables.gather(FEW)[0]) not in keys
    with monkeypatch.context() as m:
        m.setitem(ck._STATE, 'key', 'fedcba9876543210')
        assert gas_tables.key(gas_tables.gather(FEW)[0]) == changed(('table_key',), 'fedcba9876543210')
    with monkeypatch.context() as m:
        m.setattr(stages, 'environment_class', lambda: dict(inputs['environment'], numpy='9.9'))
        assert gas_tables.key(gas_tables.gather(FEW)[0]) == changed(('environment', 'numpy'), '9.9')
    assert gas_tables.key(gas_tables.gather(FEW[:-1])[0]) == changed(('read_set', 'nodes'), inputs['read_set']['nodes'][:-1])
    assert gas_tables.key(gas_tables.gather('routine')[0]) != gas_tables.key(gas_tables.gather('every')[0])
    with pytest.raises(DataError, match='at least one node'):
        gas_tables.gather([])


def test_the_sources_are_read_here_and_checked_against_the_tools_record(lab, monkeypatch, tmp_path):
    """The key's sources are the line lists of the three gases, the partition sums of their isotopologues, the
    continuum and the pairs' files, each hashed as read; a file whose bytes differ from the tool's record of
    inputs is refused, and the store's cache of digests serves an unchanged file."""
    monkeypatch.undo()                                           # the fixture's stated sources give way to the files
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    inputs = tmp_path / 'inputs'
    inputs.mkdir()
    names = [name for m in gt.GASES for name in sp.LINE_FILES[m]] + [f'hitran_q{gid}.txt' for gid in standin.GIDS] \
        + [gas_tables.CONTINUUM] + [name for _, _, name in sp.CIA_PAIRS]
    for name in names + ['hitran_o2_0-20000.par']:
        (inputs / name).write_text(f'the bytes of {name}\n')
    digest = lambda name: hashlib.sha256((inputs / name).read_bytes()).hexdigest()               # noqa: E731
    manifest = dict(files=[dict(name=p.name, sha256=digest(p.name)) for p in sorted(inputs.iterdir())])
    monkeypatch.setattr(fetch_inputs, 'manifest', lambda: manifest)
    monkeypatch.setattr(fetch_inputs, 'path', lambda name: inputs / name)
    found = gas_tables.sources(lab)
    assert found == {name: digest(name) for name in names} and len(found) == 13
    assert 'hitran_o2_0-20000.par' not in found                  # oxygen's lines enter no table
    assert (lab / stages.DIGESTS).is_file() and gas_tables.sources(lab) == found
    (inputs / gas_tables.CONTINUUM).write_text('other bytes, of another length\n')
    with pytest.raises(DataError, match="where the tool's record of inputs holds"):
        gas_tables.sources(lab)


def test_a_build_files_the_product_read_only_with_its_record_written_last(lab, monkeypatch):
    target = gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    inputs = gas_tables.gather(FEW)[0]
    k = gas_tables.key(inputs)
    assert target == lab / 'products' / 'gas-tables' / k[:16] and gas_tables.checked(target, k) == target
    record = record_of(target)
    assert record['schema'] == 'worldlab.product.gas-tables/1' and record['key'] == k and record['stage'] == 'gas-tables'
    assert record['producer'] == inputs['producer'] and record['read_set'] == inputs['read_set']
    assert record['inputs'] == dict(sources=SOURCES, table_key=standin.TABLE_KEY)
    assert record['environment_class'] == stages.environment_class() and record['environment']['numpy'] == np.__version__
    assert 'runnable calculation' in record['evidence'] and record['made'].endswith('+00:00')
    assert record['gases'] == ['H2O', 'CO2', 'O3'] and record['pairs'] == ['N2-N2', 'O2-N2', 'O2-O2', 'N2-H2O']
    assert record['bands']['count'] == 16 and record['bands']['edges_cm1'][0] == [1.0, 350.0]
    assert record['g_points']['count'] == 16 and len(record['g_points']['weights']) == 16
    axes = record['nodes']
    assert (len(axes['pressure_pa']), len(axes['temperature_k']), axes['water_fraction']) == (27, 12, [0.0, 0.01, 0.05, 0.2, 0.5])
    assert axes['declared'] == dict(rule='stated', count=len(FEW), names=[gt.node_name(*n) for n in FEW],
                                    by_gas={m: sum(1 for n in FEW if n[0] == m) for m in gt.GASES})
    stated = record['range']
    assert stated['pressure_pa'] == [0.1, 10.0 ** 5.5] and stated['temperature_k'] == [100.0, 375.0]
    assert stated['water_fraction'] == [0.0, 0.5] and stated['left_out']['nodes'] == 2268 - len(FEW)
    made = record['build']
    assert (made['computed'], made['adopted'], made['resumed'], made['processes']) == (len(FEW), None, 0, 1)
    assert made['slowest']['node'] in axes['declared']['names']
    files = sorted(str(p.relative_to(target)) for p in target.rglob('*') if p.is_file())
    assert files == sorted([gt.RECORD] + gt.product_files(record)) and record['files'] == len(files) - 1
    assert record['bytes'] == sum((target / name).stat().st_size for name in gt.product_files(record))
    assert all(not (p.stat().st_mode & 0o222) for p in [target, *target.rglob('*')])     # read-only throughout
    assert [p.name for p in target.parent.iterdir()] == [k[:16]]                         # the partial and the lock gone
    # a product that stands is found whole and computed no more
    monkeypatch.setattr(ck, '_node', lambda job: pytest.fail(f'a standing product computed the node {job}'))
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target


def test_a_read_through_the_product_equals_a_read_through_the_present_cache(lab):
    """The routine set built into the store and the same set in the kernel's cache, as existing callers read it:
    equal arrays for each gas and each pair, and equal fluxes on a column, to the bit."""
    target = gas_tables.build(lab, nodes='routine', processes=2, report=None)
    for n in gt.declared('routine'):
        standin.node(n)
    cache, product = ck.load(), gt.load(target)
    for m in gt.GASES:
        assert np.array_equal(product['gas'][m], cache['gas'][m], equal_nan=True)
    assert all(np.array_equal(product['cia'][name], cache['cia'][name]) for name in cache['cia'])
    record = record_of(target)
    assert record['nodes']['declared']['rule'] == 'routine' and record['nodes']['declared']['count'] == 1683
    assert '0.05' in record['range']['left_out']['which'] and record['build']['processes'] == 2
    assert product['product']['key'] == record['key'] and product['product']['content_sha256'] == record['content_sha256']
    p = np.geomspace(1.0e5, 10.0, 14)
    col = standin.column(p, np.linspace(290.0, 200.0, 14), np.geomspace(0.02, 1.0e-6, 14))
    through_product = gas_tables.model(lab).fluxes(col)
    through_cache = ck.CKLongwave(cache).fluxes(col)
    assert np.array_equal(through_product['up'], through_cache['up'])
    assert np.array_equal(through_product['down'], through_cache['down'])


def test_a_build_stopped_midway_resumes_from_the_nodes_it_holds(lab, monkeypatch):
    done = []

    def stops_after_five(job):
        if len(done) == 5:
            raise RuntimeError('the build is stopped')
        done.append(job)
        return standin.node(job)

    with monkeypatch.context() as m:
        m.setattr(ck, '_node', stops_after_five)
        with pytest.raises(RuntimeError, match='stopped'):
            gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    k = gas_tables.key(gas_tables.gather(FEW)[0])
    target = gas_tables.folder(lab, k)
    assert not target.exists() and gas_tables.show(lab, nodes=FEW)['partial_nodes'] == 5
    with pytest.raises(DataError, match='holds no gas tables under the key'):
        gas_tables.find(lab, nodes=FEW)
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target
    made = record_of(target)['build']
    assert (made['resumed'], made['computed']) == (5, len(FEW) - 5)


def test_nodes_are_adopted_from_a_cache_once_a_sample_computed_anew_equals_them(lab, monkeypatch):
    """A cache's table folder holds every declared node: the build takes them all, computes four anew and finds
    them equal byte for byte, records the folder, the count, the files' times and the sample, and leaves the folder
    as it was. A folder under another name, an adoption without a sample and a folder whose node differs are each
    refused, and a folder that holds part of the nodes gives that part, the rest computed."""
    for n in FEW:
        standin.node(n)
    source = ck.CACHE / standin.TABLE_KEY
    before = {p.name: p.read_bytes() for p in source.iterdir()}
    with pytest.raises(DataError, match="bears its table's key as its name"):
        gas_tables.build(lab, nodes=FEW, processes=1, adopt=source.parent, report=None)
    with pytest.raises(DataError, match='from 1'):
        gas_tables.build(lab, nodes=FEW, processes=1, adopt=source, recompute=0, report=None)
    target = gas_tables.build(lab, nodes=FEW, processes=1, adopt=source, recompute=4, report=None)
    made = record_of(target)['build']
    assert made['computed'] == 0 and made['adopted']['nodes'] == len(FEW) and made['adopted']['folder'] == str(source)
    assert made['adopted']['equal_byte_for_byte'] is True and len(made['adopted']['computed_anew']) == 4
    assert made['adopted']['computed_anew'][0] == gt.node_name(*FEW[0])
    assert made['adopted']['written_from'] <= made['adopted']['written_to']
    assert {p.name: p.read_bytes() for p in source.iterdir()} == before
    assert sorted(p.name for p in target.iterdir()) == [gt.NODES, gt.PAIRS, gt.RECORD]   # the scratch is gone
    for n in FEW:
        assert (target / gt.NODES / standin.TABLE_KEY / f'{gt.node_name(*n)}.npy').read_bytes() == before[f'{gt.node_name(*n)}.npy']
    # a node of another kernel in the folder: the sample differs, and nothing is filed
    more = FEW + [gt.declared('every')[1]]
    np.save(source / f'{gt.node_name(*FEW[0])}.npy', 1.0000001 * standin.k_of(*FEW[0]))
    with pytest.raises(DataError, match='computed anew differ'):
        gas_tables.build(lab, nodes=more, processes=1, adopt=source, recompute=4, report=None)
    assert not gas_tables.folder(lab, gas_tables.key(gas_tables.gather(more)[0])).exists()
    # a folder holding part of the declared nodes
    np.save(source / f'{gt.node_name(*FEW[0])}.npy', standin.k_of(*FEW[0]))
    part = record_of(gas_tables.build(lab, nodes=more, processes=1, adopt=source, recompute=2, report=None))['build']
    assert (part['adopted']['nodes'], part['computed']) == (len(FEW), 1)


def test_a_reader_finds_the_product_of_its_own_key_or_one_named_by_key(lab):
    with pytest.raises(DataError, match='python -m worldlab tables build'):
        gas_tables.find(lab, nodes=FEW)
    target = gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    k = record_of(target)['key']
    assert gas_tables.find(lab, nodes=FEW) == gas_tables.find(lab, key_=k) == gas_tables.find(lab, key_=k[:16]) == target
    with pytest.raises(DataError, match='16 hex digits'):
        gas_tables.find(lab, key_=k[:8])
    with pytest.raises(DataError, match='where the reader names'):
        gas_tables.find(lab, key_=k[:16] + '0' * 8 if not k[16:24] == '0' * 8 else k[:16] + 'f' * 8)
    with pytest.raises(DataError, match='no record of gas tables'):
        gas_tables.find(lab, key_='0' * 16)
    model = gas_tables.model(lab, nodes=FEW, beyond='hold')
    assert isinstance(model, gt.Longwave) and model.beyond == 'hold' and model.tables['product']['key'] == k
    found = gas_tables.show(lab, nodes=FEW)
    assert found['stands'] and found['key'] == k and found['folder'] == target and found['nodes'] == len(FEW)
    # an array that differs from the record: the product is refused wherever it is read
    node = target / gt.NODES / standin.TABLE_KEY / f'{gt.node_name(*FEW[0])}.npy'
    for path in (node.parent, node):
        path.chmod(path.stat().st_mode | stat.S_IWUSR)
    np.save(node, 2.0 * np.load(node))
    with pytest.raises(DataError, match="differ from its record's digest"):
        gas_tables.find(lab, nodes=FEW)
    with pytest.raises(ValueError, match="differ from its record's digest"):
        gt.load(target)


def test_a_build_keeps_to_the_machines_budget(lab, monkeypatch):
    with pytest.raises(jobs.JobError, match="the budget's 2 processes"):
        gas_tables.build(lab, nodes=FEW, processes=3, report=None)
    monkeypatch.setattr(jobs, 'budget', lambda lab=None: dict(jobs.BUDGET, threads=2, load_ceiling=0.0, min_free_gb=0.0))
    with pytest.raises(jobs.JobError, match='the build waits: the load average'):
        gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    monkeypatch.setattr(jobs, 'budget', lambda lab=None: dict(jobs.BUDGET, threads=2, load_ceiling=1.0e9, min_free_gb=1.0e9))
    with pytest.raises(jobs.JobError, match='the build waits: the store'):
        gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    assert gas_tables.price(1659) == dict(nodes=1659, process_seconds=round(1659 * 8.4), bytes=1659 * 2176,
                                          minutes_on_16=1659 * 8.4 / 16 / 60, basis=gas_tables.price(1)['basis'])


def test_a_second_build_of_the_same_key_is_refused_while_the_first_holds_its_lock(lab):
    k = gas_tables.key(gas_tables.gather(FEW)[0])
    target = gas_tables.folder(lab, k)
    target.parent.mkdir(parents=True)
    held = gas_tables._lock(target.parent / f'.{target.name}.lock')
    try:
        with pytest.raises(jobs.JobError, match='another build of these tables holds its lock'):
            gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    finally:
        os.close(held)
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target


def test_the_command_states_the_key_the_range_and_the_cost_and_builds(lab, monkeypatch, capsys):
    monkeypatch.setattr(commands, '_store', lambda: lab)
    assert commands.main(['tables']) == 0
    shown = capsys.readouterr().out
    key = gas_tables.key(gas_tables.gather('routine')[0])
    assert f'the routine set of 1683 nodes: key {key[:16]}' in shown and standin.TABLE_KEY in shown
    assert '0.1 to 3.162e+05 Pa, 100 to 375 K, water fraction 0 to 0.5' in shown and 'left out: water fractions' in shown
    assert 'to build: 1683 nodes, about 15 minutes on 16 processes and 3.7 MB' in shown
    assert commands.main(['tables', 'build', '--processes', '2']) == 0
    assert f"stands in the store: {gas_tables.folder(lab, key)}" in capsys.readouterr().out
    assert commands.main(['tables', 'build', '--processes', '9']) == 2
    assert "the budget's 2 processes" in capsys.readouterr().err
