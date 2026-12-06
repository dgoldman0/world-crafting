"""The gas tables as a product of the lab's store (worldlab.gas_tables), on the stand-in for the kernel
(python/atmosphere/tests/gas_tables_standin.py) and stand-in spectroscopic files, so that the tests take no
spectroscopic input and build no real node: the key's dependence on each input, the sources' check against the
tool's record, the record's content, a read through the product against a read through the present cache, a build
resumed after each kind of stop, nodes adopted from a cache, the product a reader finds, the budget, the lock and
the command."""
import hashlib
import json
import os
import stat

import numpy as np
import pytest

from atmosphere.radiative_convective import ck, fetch_inputs, gas_tables as gt, spectroscopy as sp
from atmosphere.tests import gas_tables_standin as standin
from worldlab import __main__ as commands, builds, gas_tables, jobs, stages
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


def key_of(nodes=FEW) -> str:
    return gas_tables.key(gas_tables.gather(nodes)[0])


def stopped_build(store, monkeypatch, after: int, **kw):
    """A build whose kernel stops once it has written `after` nodes; returns the partial folder it leaves."""
    done = []

    def stops(job):
        if len(done) == after:
            raise RuntimeError('the build is stopped')
        done.append(job)
        return standin.node(job)

    with monkeypatch.context() as m:
        m.setattr(ck, '_node', stops)
        with pytest.raises(RuntimeError, match='stopped'):
            gas_tables.build(store, processes=1, report=None, **kw)
    return gas_tables._partial(gas_tables.folder(store, key_of(kw.get('nodes', FEW))))


def test_the_key_follows_each_of_its_inputs(lab, monkeypatch, tmp_path):
    """Gathered anew after one input alone has changed, the key changes: a module of the kernel, a source file's
    digest, the kernel's key of the table, a setting of the kernel, the pairs' sampling, the declared nodes, the
    environment's class and the record's schema. The modules that file and read the nodes stay out of it, and the
    order in which nodes are stated leaves it as it was."""
    inputs, stated, rule = gas_tables.gather(FEW)
    assert rule is None and stated == FEW
    assert set(inputs) == {'schema', 'producer', 'sources', 'table_key', 'read_set', 'environment'}
    base = gas_tables.key(inputs)
    assert base == stages.key(inputs) == key_of(list(reversed(FEW)))
    kernel = 'python/atmosphere/radiative_convective/'
    assert {kernel + 'ck.py', kernel + 'spectroscopy.py', 'python/shared/constants.json'} <= set(inputs['producer'])
    assert kernel + 'gas_tables.py' not in inputs['producer'] and 'lab/worldlab/gas_tables.py' not in inputs['producer']
    assert inputs['table_key'] == standin.TABLE_KEY and inputs['read_set']['settings'] == gt.settings()
    assert inputs['read_set']['nodes'] == [gt.node_name(*n) for n in FEW] and inputs['schema'] == gt.SCHEMA
    keys = [base]
    copy = tmp_path / 'ck.py'                                     # the kernel's module with one line more
    copy.write_bytes((gas_tables.TOOL / 'ck.py').read_bytes() + b'\n# a changed kernel\n')
    with monkeypatch.context() as m:
        m.setattr(gas_tables, 'PRODUCER', (copy, *gas_tables.PRODUCER[1:]))
        m.setattr(stages, 'producer', lambda paths: {p.name: stages.sha256_file(p) for p in paths})
        keys.append(key_of())
        m.setattr(gas_tables, 'PRODUCER', gas_tables.PRODUCER[1:])
        keys.append(key_of())
    for change in (lambda m: m.setattr(gas_tables, 'sources', lambda store=None: dict(SOURCES, extra='c' * 64)),
                   lambda m: m.setattr(gas_tables, 'sources', lambda store=None: {**SOURCES, 'hitran_h2o_0-3500.par': '0' * 64}),
                   lambda m: m.setitem(ck._STATE, 'key', 'fedcba9876543210'),
                   lambda m: m.setattr(sp, 'KERNEL_VERSION', sp.KERNEL_VERSION + 1),
                   lambda m: m.setattr(ck, 'TABLE_VERSION', ck.TABLE_VERSION + 1),
                   lambda m: m.setattr(gt, 'PAIR_STEP_CM1', 0.25),
                   lambda m: m.setattr(stages, 'environment_class', lambda: dict(inputs['environment'], numpy='9.9')),
                   lambda m: m.setattr(gt, 'SCHEMA', 'worldlab.product.gas-tables/2')):
        with monkeypatch.context() as m:
            change(m)
            keys.append(key_of())
    keys += [key_of(FEW[:-1]), key_of('routine'), key_of('every')]
    assert len(set(keys)) == len(keys) == 14
    assert key_of() == base                                       # and each change undone gives the key back
    with pytest.raises(DataError, match='at least one node'):
        gas_tables.gather([])


def test_the_sources_are_read_here_and_checked_against_the_tools_record(lab, monkeypatch, tmp_path):
    """The key's sources are the line lists of the three gases, the partition sums of their isotopologues, the
    continuum and the pairs' files, each hashed as read; a file whose bytes differ from the tool's record of
    inputs is refused, an absent one reported, and the store's cache of digests serves an unchanged file."""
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

    def path(name):
        if not (inputs / name).is_file():
            raise FileNotFoundError(f'Missing input {inputs / name}')
        return inputs / name

    monkeypatch.setattr(fetch_inputs, 'manifest', lambda: manifest)
    monkeypatch.setattr(fetch_inputs, 'path', path)
    found = gas_tables.sources(lab)
    assert found == {name: digest(name) for name in names} and len(found) == 13
    assert 'hitran_o2_0-20000.par' not in found                  # oxygen's lines enter no table
    assert (lab / stages.DIGESTS).is_file() and gas_tables.sources(lab) == found
    (inputs / gas_tables.CONTINUUM).write_text('other bytes, of another length\n')
    with pytest.raises(DataError, match="where the tool's record of inputs holds"):
        gas_tables.sources(lab)
    (inputs / gas_tables.CONTINUUM).unlink()
    with pytest.raises(DataError, match='spectroscopic inputs are incomplete'):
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
    assert [row['pair'] for row in stated['pairs_data']] == record['pairs']
    made = record['build']
    assert (made['computed'], made['adopted'], made['resumed'], made['processes']) == (len(FEW), None, 0, 1)
    assert made['slowest']['node'] in axes['declared']['names']
    assert record['pairs_check'].startswith('unchecked')         # fourteen nodes: ck.load reads no such cache
    assert set(record['filed_by']) == {'python/atmosphere/radiative_convective/gas_tables.py', 'lab/worldlab/gas_tables.py'}
    assert not set(record['filed_by']) & set(record['producer'])
    files = sorted(str(p.relative_to(target)) for p in target.rglob('*') if p.is_file())
    assert files == sorted([gt.RECORD] + gt.product_files(record)) and record['files'] == len(files) - 1
    assert record['bytes'] == sum((target / name).stat().st_size for name in gt.product_files(record))
    assert all(not (p.stat().st_mode & 0o222) for p in [target, *target.rglob('*')])     # read-only throughout
    assert sorted(p.name for p in target.parent.iterdir()) == [f'.{k[:16]}.lock', k[:16]]   # the partial folder gone
    # a product that stands is found whole and computed no more
    monkeypatch.setattr(ck, '_node', lambda job: pytest.fail(f'a standing product computed the node {job}'))
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target


def test_a_read_through_the_product_equals_a_read_through_the_present_cache(lab, monkeypatch):
    """The routine set built into the store and the same set in the kernel's cache, as existing callers read it:
    equal arrays for each gas and each pair, and equal fluxes on a column, to the bit. The build holds the pairs'
    tables against ck.load's own, and one whose copy of the kernel's lines has parted from the kernel files
    nothing."""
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
    assert record['pairs_check'] == "equal to ck.load's own on these nodes, to the bit"
    assert product['product']['key'] == record['key'] and product['product']['content_sha256'] == record['content_sha256']
    p = np.geomspace(1.0e5, 10.0, 14)
    col = standin.column(p, np.linspace(290.0, 200.0, 14), np.geomspace(0.02, 1.0e-6, 14))
    through_product = gas_tables.model(lab).fluxes(col)
    through_cache = ck.CKLongwave(cache).fluxes(col)
    assert np.array_equal(through_product['up'], through_cache['up'])
    assert np.array_equal(through_product['down'], through_cache['down'])
    parted = {name: 1.000001 * arr for name, arr in gt.pair_tables().items()}
    monkeypatch.setattr(gt, 'pair_tables', lambda: parted)
    with pytest.raises(DataError, match="differ from ck.load's own"):
        gas_tables.build(lab, nodes='every', processes=2, report=None)
    assert not gas_tables.folder(lab, key_of('every')).exists()


def test_a_build_stopped_midway_resumes_from_the_nodes_it_holds(lab, monkeypatch):
    partial = stopped_build(lab, monkeypatch, 5, nodes=FEW)
    target = gas_tables.folder(lab, key_of())
    assert not target.exists() and gas_tables.show(lab, nodes=FEW)['partial_nodes'] == 5
    assert len(list(partial.rglob('*.npy'))) == 5
    with pytest.raises(DataError, match='holds no gas tables under the key'):
        gas_tables.find(lab, nodes=FEW)
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target
    made = record_of(target)['build']
    assert (made['resumed'], made['computed']) == (5, len(FEW) - 5)


def test_a_resumed_build_computes_a_node_cut_short_again_and_files_no_leftover(lab, monkeypatch):
    """A stopped build's partial folder as a stopped machine may leave it: one node's file cut to nothing, a
    half-written temporary of a node and of the record, the scratch of an adoption, and the folder read-only, as
    a stop between its closing and its move leaves it. The next build opens it, computes the cut node again and
    files a product that holds its record's files alone and reads back whole."""
    partial = stopped_build(lab, monkeypatch, 6, nodes=FEW)
    nodes_dir = partial / gt.NODES / standin.TABLE_KEY
    cut = sorted(nodes_dir.glob('*.npy'))[2]
    cut.write_bytes(b'')
    assert not gt.sound(cut) and gt.sound(sorted(nodes_dir.glob('*.npy'))[0])
    (nodes_dir / 'CO2_p00_t00_x0.tmp.npy').write_bytes(b'half a node')
    (partial / f'.{gt.RECORD}.x1y2z3').write_text('{"half": "a record"')
    (partial / gas_tables.SCRATCH / standin.TABLE_KEY).mkdir(parents=True)
    (partial / gas_tables.SCRATCH / standin.TABLE_KEY / 'H2O_p00_t00_x0.npy').write_bytes(b'scratch')
    builds._read_only(partial)
    target = gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    record = record_of(target)
    assert (record['build']['resumed'], record['build']['computed']) == (5, len(FEW) - 5)
    files = sorted(str(p.relative_to(target)) for p in target.rglob('*') if p.is_file())
    assert files == sorted([gt.RECORD] + gt.product_files(record))
    assert sorted(p.name for p in target.iterdir()) == [gt.NODES, gt.PAIRS, gt.RECORD]
    loaded = gt.load(target)
    for n in FEW:
        assert np.allclose(np.exp(loaded['gas'][n[0]][n[1], n[2], n[3]]), standin.k_of(*n), rtol=1e-12)


def test_nodes_are_adopted_from_a_cache_once_a_sample_computed_anew_equals_them(lab, monkeypatch):
    """A cache's table folder holds every declared node: the build takes them all, computes four anew, the first
    and the last written among them, finds them equal byte for byte, records the folder, the count, the files'
    times and the sample, and leaves the folder as it was. A folder under another name, an adoption without a
    sample and a folder whose node differs are each refused; a folder that holds part of the nodes gives that
    part, a node cut short left to the kernel; and a build resumed after an adoption keeps its record of it."""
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
    (adoption,) = made['adopted']
    assert made['computed'] == 0 and adoption['nodes'] == len(FEW) and adoption['folder'] == str(source)
    assert adoption['equal_byte_for_byte'] is True and adoption['unsound'] == 0 and len(adoption['computed_anew']) == 4
    written = sorted(before, key=lambda name: ((source / name).stat().st_mtime_ns, name))
    assert adoption['computed_anew'][0] == written[0][:-4] and adoption['computed_anew'][-1] == written[-1][:-4]
    assert adoption['written_from'] <= adoption['written_to']
    assert {p.name: p.read_bytes() for p in source.iterdir()} == before
    assert sorted(p.name for p in target.iterdir()) == [gt.NODES, gt.PAIRS, gt.RECORD]   # the scratch and the note gone
    for n in FEW:
        name = f'{gt.node_name(*n)}.npy'
        assert (target / gt.NODES / standin.TABLE_KEY / name).read_bytes() == before[name]
    # a node of another kernel in the folder: with every node in the sample it is found, and nothing is filed
    more = FEW + [gt.declared('every')[1]]
    np.save(source / f'{gt.node_name(*FEW[3])}.npy', 1.0000001 * standin.k_of(*FEW[3]))
    with pytest.raises(DataError, match='computed anew differ'):
        gas_tables.build(lab, nodes=more, processes=1, adopt=source, recompute=len(more), report=None)
    assert not gas_tables.folder(lab, key_of(more)).exists()
    # a folder holding part of the declared nodes, one of them cut short: that one and the absent one are computed
    np.save(source / f'{gt.node_name(*FEW[3])}.npy', standin.k_of(*FEW[3]))
    (source / f'{gt.node_name(*FEW[7])}.npy').write_bytes(b'')
    part = record_of(gas_tables.build(lab, nodes=more, processes=1, adopt=source, recompute=2, report=None))['build']
    assert (part['adopted'][0]['nodes'], part['adopted'][0]['unsound'], part['computed']) == (len(FEW) - 1, 1, 2)
    # a build stopped after its adoption, then resumed without it and with it: the record keeps the adoption
    np.save(source / f'{gt.node_name(*FEW[7])}.npy', standin.k_of(*FEW[7]))
    most = FEW + gt.declared('every')[2:5]
    for again in (dict(), dict(adopt=source, recompute=4)):
        most = most + [gt.declared('every')[len(most)]]
        stopped_build(lab, monkeypatch, 3 + 1, nodes=most, adopt=source, recompute=3)   # the sample, then a node
        kept = record_of(gas_tables.build(lab, nodes=most, processes=1, report=None, **again))['build']
        (adoption,) = kept['adopted']
        assert adoption['nodes'] == len(FEW) and len(adoption['computed_anew']) == 3
        assert (kept['resumed'], kept['computed']) == (len(FEW) + 1, len(most) - len(FEW) - 1)


def test_a_reader_finds_the_product_of_its_own_key_or_one_named_by_key(lab, monkeypatch):
    with pytest.raises(DataError, match='python -m worldlab tables build'):
        gas_tables.find(lab, nodes=FEW)
    target = gas_tables.build(lab, nodes=FEW, processes=1, report=None)
    k = record_of(target)['key']
    assert gas_tables.find(lab, nodes=FEW) == gas_tables.find(lab, key_=k) == gas_tables.find(lab, key_=k[:16]) == target
    with pytest.raises(DataError, match='16 hex digits'):
        gas_tables.find(lab, key_=k[:8])
    with pytest.raises(DataError, match='where the reader names'):
        gas_tables.find(lab, key_=k[:16] + ('f' if k[16] != 'f' else '0') * 8)
    with pytest.raises(DataError, match='no record of gas tables'):
        gas_tables.find(lab, key_='0' * 16)
    model = gas_tables.model(lab, nodes=FEW, beyond='hold')
    assert isinstance(model, gt.Longwave) and model.beyond == 'hold' and model.tables['product']['key'] == k
    found = gas_tables.show(lab, nodes=FEW)
    assert found['stands'] and found['key'] == k and found['folder'] == target and found['nodes'] == len(FEW)
    # a record of another schema: the key this code gives names another folder, and the old product is refused by key
    with monkeypatch.context() as m:
        m.setattr(gt, 'SCHEMA', 'worldlab.product.gas-tables/2')
        assert gas_tables.show(lab, nodes=FEW)['stands'] is False
        with pytest.raises(DataError, match="its record is of schema 'worldlab.product.gas-tables/1'"):
            gas_tables.find(lab, key_=k)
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
    assert not (lab / 'products').exists()                       # a build refused leaves the store as it was
    assert gas_tables.price(1659) == dict(nodes=1659, process_seconds=round(1659 * 8.4), bytes=1659 * 2176,
                                          minutes_on_16=1659 * 8.4 / 16 / 60, basis=gas_tables.price(1)['basis'])


def test_a_second_build_of_the_same_key_is_refused_while_the_first_holds_its_lock(lab):
    target = gas_tables.folder(lab, key_of())
    target.parent.mkdir(parents=True)
    path = target.parent / f'.{target.name}.lock'
    held = gas_tables._lock(path)
    try:
        with pytest.raises(jobs.JobError, match='another build of these tables holds its lock'):
            gas_tables.build(lab, nodes=FEW, processes=1, report=None)
        assert not gas_tables._partial(target).exists()          # the refused build made no folder
    finally:
        os.close(held)
    assert gas_tables.build(lab, nodes=FEW, processes=1, report=None) == target
    assert path.is_file()                                        # the lock file stays, one inode for every builder


def test_the_command_states_the_key_the_range_and_the_cost_and_builds(lab, monkeypatch, capsys):
    monkeypatch.setattr(commands, '_store', lambda: lab)
    assert commands.main(['tables']) == 0
    shown = capsys.readouterr().out
    key = key_of('routine')
    assert f'the routine set of 1683 nodes: key {key[:16]}' in shown and standin.TABLE_KEY in shown
    assert '0.1 to 3.162e+05 Pa, 100 to 375 K, water fraction 0 to 0.5' in shown and 'left out: water fractions' in shown
    assert 'to build: 1683 nodes, about 15 minutes on 16 processes and 3.7 MB' in shown
    assert commands.main(['tables', 'build', '--processes', '2']) == 0
    assert f"stands in the store: {gas_tables.folder(lab, key)}" in capsys.readouterr().out
    assert commands.main(['tables', 'build', '--processes', '9']) == 2
    assert "the budget's 2 processes" in capsys.readouterr().err
