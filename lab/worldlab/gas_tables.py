"""The gas tables of the lab's reference radiation as a standing product of its toolkit (PLAN.md, the decision of
6 December 2026; lab/design/architecture.md, "The gas tables of the reference radiation").

    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables                        # the key, and whether it stands
    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build                  # the routine nodes
    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build --nodes every    # the whole grid
    PYTHONPATH=lab:python <env>/bin/python -m worldlab tables build --adopt CACHE/ck/<table key>

The product. The correlated-k tables of water vapour, CO2 and O3, with the collision-induced pairs' tables, as
python/atmosphere/radiative_convective/gas_tables.py lays a product out, filed in the store at
products/gas-tables/<the key's first 16 hex digits>/, read-only, its record `tables.json` written last, so that a
folder holding its record is complete. The record is a product's header (architecture.md, Principles) with the
gases, the bands and g-points, the node axes and the declared nodes, the range the tables state, the spectroscopic
files with their hashes, the kernel's modules with theirs, the digest of the arrays, and how the nodes came to be.

The key hashes five things, as every product's does: the producer, the kernel's modules that compute a node's
values (ck.py and spectroscopy.py with the modules they import); the outside files the kernel reads, each read here
and checked against the tool's record of inputs; the kernel's own key of the table, which hashes the line lists as
parsed with the table's settings; the read set, those settings and the declared nodes by name; and the
environment's class. This module and the tool's gas_tables.py file and read the nodes and leave their values as the
kernel wrote them, so they stay out of the key, and a change to the range's report leaves a product current.

A build computes the declared nodes on the budget's threads at its priority, into a partial folder that keeps its
name, so that a build stopped midway resumes from the nodes it holds; the pairs' tables, the digest and the record
follow, and the folder moves into place whole.

Adoption. `--adopt` takes nodes that the kernel computed earlier into a cache, from that table's folder, named by
the kernel's key of the table. The folder's name must be the key the lab's inputs give, and a sample of the adopted
nodes, spread through the tables' order, is computed anew here and must equal the folder's files byte for byte:
equal bytes on the sample are the evidence that the folder's nodes are this kernel's, on these inputs, in this
environment. The folder is read and left as it is, and the record states its path, the nodes taken, the times its
files were written and the sample.

A reader finds the product of the key its own code and inputs give, or one named by its key: a calibration records
the key of the tables it was fitted against, and that product stays in the store under it.
"""
from __future__ import annotations

import datetime
import fcntl
import os
import shutil
from pathlib import Path

from atmosphere.radiative_convective import ck, fetch_inputs, gas_tables as gt, spectroscopy as sp

from . import builds as common, jobs, stages
from .data import DataError
from .spec import LAB

STAGE = gt.STAGE
PYTHON = LAB.parent / 'python'
TOOL = PYTHON / 'atmosphere' / 'radiative_convective'
# The kernel: the modules whose code computes a node's values, ck.py and spectroscopy.py with those they import.
PRODUCER = (TOOL / 'ck.py', TOOL / 'spectroscopy.py', TOOL / 'longwave.py', TOOL / 'thermodynamics.py',
            TOOL / 'fetch_inputs.py', PYTHON / 'shared' / 'external_inputs.py', PYTHON / 'shared' / 'constants.py',
            PYTHON / 'shared' / 'constants.json')
CONTINUUM = 'mt_ckd_4.3_absco-ref_wv-mt-ckd.nc'           # the file spectroscopy.WaterContinuum reads
EVIDENCE = ("correlated-k tables computed by the reference radiation's kernel from the HITRAN and MT_CKD files named "
            "under inputs.sources, each checked against the tool's record of inputs: a runnable calculation, pinned by "
            "this key. The reduction's agreement with the tool's line-by-line model is recorded in "
            'notes/reference_radiation.md, section 1.4, and no measurement of an atmosphere validates the tables')
# A node's cost, from the build of 6 December 2026 on the compute machine: 1,659 routine nodes in 870.3 s on 16
# processes (lab/validation/longwave_fit_tool.json, reference_table), and its 2,176 bytes on disk.
SECONDS_A_NODE, BYTES_A_NODE = 8.4, 2176
RECOMPUTE = 16                                            # the nodes an adoption computes anew, by default


def sources(store: Path | None = None) -> dict:
    """The outside files the tables are computed from, each by name with its sha256 as read here: the line lists
    of the three gases, the partition sums of their isotopologues, the continuum and the pairs' files. Each is
    checked against the tool's record of inputs (inputs.json), and a file that differs from it is refused. The
    store's cache of digests serves a file whose size and time are unchanged."""
    try:
        ck._load_state()
        names = [name for m in gt.GASES for name in sp.LINE_FILES[m]]
        names += [f'hitran_q{gid}.txt' for gid in sorted(ck._STATE['sums'].tables)]
        names += [CONTINUUM, *(name for _, _, name in sp.CIA_PAIRS)]
        recorded = {f['name']: f['sha256'] for f in fetch_inputs.manifest()['files']}
        paths = {name: fetch_inputs.path(name) for name in names}
    except (FileNotFoundError, KeyError) as error:
        raise DataError(f"the reference radiation's spectroscopic inputs are incomplete: {error}") from None
    found = stages.digests(paths.values(), store)
    out = {}
    for name, path in paths.items():
        if found[str(path)] != recorded[name]:
            raise DataError(f"{path}: its bytes give {found[str(path)][:16]}, where the tool's record of inputs holds "
                            f'{recorded[name][:16]}')
        out[name] = found[str(path)]
    return out


def gather(nodes='routine', *, store: Path | None = None) -> tuple:
    """What a product's key hashes, for a named set of nodes (`routine`, `every`) or a stated list of them: the
    key's inputs, the nodes in the tables' order and the set's name, None for a stated list."""
    rule = nodes if isinstance(nodes, str) else None
    stated = gt.declared(rule) if rule else gt.checked_nodes(nodes)
    if not stated:
        raise DataError('a product of gas tables declares at least one node')
    inputs = dict(producer=stages.producer(PRODUCER), sources=sources(store), table_key=ck.table_key(),
                  read_set=dict(settings=gt.settings(), nodes=[gt.node_name(*n) for n in stated]),
                  environment=stages.environment_class())
    return inputs, stated, rule


def key(inputs: dict) -> str:
    return stages.key(inputs)


def folder(store: Path, k: str) -> Path:
    return Path(store) / 'products' / STAGE / k[:16]


def checked(target: Path, k: str | None = None) -> Path:
    """A product found in the store, once its record names the key and its arrays give the record's digest."""
    target = Path(target)
    path = target / gt.RECORD
    if not path.is_file():
        raise DataError(f'{target}: no record of gas tables')
    record = stages.read_json(path)
    if k is not None and record.get('key') != k:
        raise DataError(f'{target}: its record names key {record.get("key")}, where its inputs give {k}')
    try:
        parts = [(name, (target / name).read_bytes()) for name in gt.product_files(record)]
    except OSError as error:
        raise DataError(f'{target}: an array its record names is absent ({error})') from None
    if gt.content_sha256(parts) != record.get('content_sha256'):
        raise DataError(f"{target}: its arrays differ from its record's digest")
    return target


def find(store: Path, *, key_: str | None = None, nodes='routine') -> Path:
    """The folder of the product a reader takes: the one named by `key_`, 16 hex digits or more of it, or the one
    whose key this code, these inputs and the named set of nodes give. A product the store lacks is refused with
    the command that builds it."""
    if key_ is not None:
        if len(key_) < 16:
            raise DataError(f'a product is named by 16 hex digits of its key or more, where it is {key_!r}')
        target = checked(folder(store, key_))
        whole = stages.read_json(target / gt.RECORD)['key']
        if not whole.startswith(key_):
            raise DataError(f'{target}: its record names key {whole}, where the reader names {key_}')
        return target
    inputs, stated, _ = gather(nodes, store=store)
    k = key(inputs)
    target = folder(store, k)
    if not (target / gt.RECORD).is_file():
        raise DataError(f'the store holds no gas tables under the key {k[:16]} that this code and these inputs give '
                        f'for {len(stated)} nodes ({target}); `python -m worldlab tables build` computes them, about '
                        f'{price(len(stated))["minutes_on_16"]:.0f} minutes on 16 processes')
    return checked(target, k)


def model(store: Path, *, key_: str | None = None, nodes='routine', beyond: str = 'refuse'):
    """The correlated-k model on the store's product (`find`), refusing a column beyond its range unless `beyond`
    is 'hold'."""
    return gt.Longwave.from_product(find(store, key_=key_, nodes=nodes), beyond=beyond)


def price(count: int) -> dict:
    """What computing `count` nodes takes, from the build of 6 December 2026: process-seconds, minutes on 16
    processes and bytes."""
    return dict(nodes=count, process_seconds=round(count * SECONDS_A_NODE), bytes=count * BYTES_A_NODE,
                minutes_on_16=count * SECONDS_A_NODE / 16 / 60,
                basis='1,659 routine nodes in 870.3 s on 16 processes (lab/validation/longwave_fit_tool.json)')


def show(store: Path, *, nodes='routine') -> dict:
    """The key this code and these inputs give for a set of nodes, its folder and whether the product stands."""
    inputs, stated, rule = gather(nodes, store=store)
    k = key(inputs)
    target = folder(store, k)
    partial = _partial(target)
    held = sum(1 for n in stated if (partial / gt.NODES / inputs['table_key'] / f'{gt.node_name(*n)}.npy').is_file())
    return dict(key=k, table_key=inputs['table_key'], rule=rule or 'stated', nodes=len(stated), folder=target,
                stands=(target / gt.RECORD).is_file(), partial_nodes=held, price=price(len(stated) - held),
                range=gt.stated_range(stated, rule))


def _partial(target: Path) -> Path:
    return target.parent / f'.{target.name}.partial'


def _lock(path: Path) -> int:
    """A build's lock: an exclusive flock, taken without waiting, on a file beside the partial folder."""
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        os.close(fd)
        raise jobs.JobError(f'{path}: another build of these tables holds its lock') from None
    return fd


def _stamp(seconds: float) -> str:
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).isoformat(timespec='seconds')


def _adopt(source: Path, names: list, nodes_dir: Path, table_key: str, *, recompute: int, processes: int,
           nice: int) -> dict:
    """Nodes taken from a folder of the kernel's cache (the module's text): the declared nodes it holds that the
    partial product lacks, copied once a sample of them, computed anew, equals the folder's bytes."""
    source = Path(source)
    if not (isinstance(recompute, int) and recompute >= 1):
        raise DataError(f'an adoption computes a whole number of nodes anew, from 1, where it is given {recompute!r}')
    if source.name != table_key:
        raise DataError(f"{source}: a folder of the kernel's nodes bears its table's key as its name, where the lab's "
                        f'inputs give {table_key}')
    taken = [n for n in names if (source / f'{n}.npy').is_file() and not (nodes_dir / f'{n}.npy').is_file()]
    if not taken:
        raise DataError(f'{source}: the folder holds none of the declared nodes that the product still lacks')
    sample = taken[::max(1, len(taken) // recompute)][:recompute]
    scratch = nodes_dir.parent.parent / '.recomputed'
    shutil.rmtree(scratch, ignore_errors=True)            # a stopped adoption's own scratch
    try:
        anew = gt.compute(scratch, [gt.node_of(n) for n in sample], processes=processes, nice=nice)['folder']
        differing = [n for n in sample if (anew / f'{n}.npy').read_bytes() != (source / f'{n}.npy').read_bytes()]
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    if differing:
        raise DataError(f"{source}: {len(differing)} of the {len(sample)} nodes computed anew differ from the folder's "
                        f'({", ".join(differing[:4])}); its nodes come from another kernel, other inputs or another '
                        'environment, and a build without --adopt computes the lab\'s own')
    for n in taken:
        tmp = nodes_dir / f'{n}.tmp.npy'
        shutil.copyfile(source / f'{n}.npy', tmp)
        os.replace(tmp, nodes_dir / f'{n}.npy')
    times = [(source / f'{n}.npy').stat().st_mtime for n in taken]
    return dict(folder=str(source), nodes=len(taken), written_from=_stamp(min(times)), written_to=_stamp(max(times)),
                computed_anew=sample, equal_byte_for_byte=True)


def build(store: Path, *, nodes='routine', processes: int | None = None, adopt: Path | None = None,
          recompute: int = RECOMPUTE, report=print) -> Path:
    """The product for a set of nodes in the store, computed where the store lacks it, on `processes` processes
    (the budget's threads where unstated) at the budget's priority; with `adopt`, nodes of a cache's table folder
    are taken first (the module's text). Returns the product's folder."""
    plan = jobs.budget()
    processes = plan['threads'] if processes is None else processes
    if not (isinstance(processes, int) and 1 <= processes <= plan['threads']):
        raise jobs.JobError(f"a build takes from 1 to the budget's {plan['threads']} processes, where it is given "
                            f'{processes!r}')
    inputs, stated, rule = gather(nodes, store=store)
    k = key(inputs)
    target = folder(store, k)
    if (target / gt.RECORD).is_file():
        return checked(target, k)
    names = [gt.node_name(*n) for n in stated]
    reason, _ = jobs._check_budget(plan, processes, 0.0, Path(store), len(names) * BYTES_A_NODE)
    if reason:
        raise jobs.JobError(f'the build waits: {reason}')
    partial = _partial(target)
    nodes_dir = partial / gt.NODES / inputs['table_key']
    nodes_dir.mkdir(parents=True, exist_ok=True)
    lock_path = target.parent / f'.{target.name}.lock'
    lock = _lock(lock_path)
    try:
        if (target / gt.RECORD).is_file():                # a build that landed while this one waited for the lock
            return checked(target, k)
        resumed = sum(1 for n in names if (nodes_dir / f'{n}.npy').is_file())
        adopted = None
        if adopt is not None:
            adopted = _adopt(adopt, names, nodes_dir, inputs['table_key'], recompute=recompute, processes=processes,
                             nice=plan['nice'])
        made = gt.compute(partial / gt.NODES, stated, processes=processes, nice=plan['nice'], report=report)
        for stray in nodes_dir.glob('*.tmp.npy'):          # a node a stopped build left half written
            stray.unlink()
        gt.write_pairs(partial)
        table = gt.table_record(stated, inputs['table_key'], rule)
        files = gt.product_files(table)
        data = [(name, (partial / name).read_bytes()) for name in files]
        seconds = [s for s in made['computed'].values() if s is not None]
        slowest = max(made['computed'], key=made['computed'].get) if seconds else None
        record = stages.header(
            gt.SCHEMA, k, producer_=inputs['producer'],
            inputs=dict(sources=inputs['sources'], table_key=inputs['table_key']), read_set=inputs['read_set'],
            evidence=EVIDENCE, environment_class=inputs['environment'], **table,
            content_sha256=gt.content_sha256(data), files=len(files), bytes=sum(len(blob) for _, blob in data),
            build=dict(computed=len(made['computed']), adopted=adopted, resumed=resumed, processes=processes,
                       nice=plan['nice'], wall_s=made['wall_s'], node_seconds=round(sum(seconds), 1),
                       slowest=None if slowest is None else dict(node=slowest, seconds=made['computed'][slowest])))
        stages.write_json(partial / gt.RECORD, record)
        common._read_only(partial)
        os.replace(partial, target)
    finally:
        os.close(lock)
        lock_path.unlink(missing_ok=True)
    return checked(target, k)
