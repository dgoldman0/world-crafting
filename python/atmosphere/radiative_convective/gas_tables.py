"""The gas tables of the correlated-k scheme as a product: its nodes, its stated range and the report of each layer
that leaves the range.

    from atmosphere.radiative_convective import gas_tables as gt
    model = gt.Longwave.from_product(FOLDER)        # a product of the lab's store, products/gas-tables/<key>/
    model = gt.Longwave()                           # the tool's own cache, as ck.load reads it
    model = gt.Longwave(tables, beyond='hold')      # the bound's value held beyond the range, each column reported
    report = gt.departures(p, t, x, tables)         # one column's layers against the range; None inside it

The tables. For water vapour (its lines with the MT_CKD continuum, by vapour fraction), CO2 and O3, ck.py computes
the k-distribution of each of 16 bands at 16 g-points on nodes of 27 pressures from 0.1 Pa to 3.2e5 Pa, 12
temperatures from 100 to 375 K and, for water, five vapour fractions from 0 to 0.5; the collision-induced pairs
N2-N2, O2-N2, O2-O2 and N2-H2O enter as tables by temperature. ck.py and spectroscopy.py are the kernel that computes
a node, and they stay as they came from Terluna, byte for byte, so that the nodes of a product are the nodes the
kernel has always written. This module files the kernel's nodes as a product, reads a product back, and holds what
the kernel leaves out: the range and its report. The pairs' tables are the one part computed here (`pair_tables`),
by the lines ck.load computes them with, since the kernel makes them only as it loads a whole cache; the stage
holds them equal to ck.load's own at each build whose nodes the kernel can load (`kernel_pairs`).

A product is a folder that holds `tables.json`, its record; `nodes/<table key>/<gas>_pNN_tNN_xN.npy`, a file for
each declared node as ck.py writes it; and `pairs/<pair>.npy`, each pair's table by temperature. The lab's stage
(lab/worldlab/gas_tables.py) keys the product, files it in the store and writes the record; `load` reads the arrays
back as ck.load returns the cache's, checked against the record's digest, without the spectroscopic inputs. A
product holds its declared nodes alone: `routine` is ck.routine's set, which leaves out water fractions above 0.05
below 1e4 Pa and temperatures of 150 K or less above 3e4 Pa, and `every` is the whole grid.

The range. The scheme interpolates between nodes, linearly in ln p, T and the vapour fraction, and ck.py holds the
value at a bound for a layer beyond it, in silence. Here each such layer is counted: `departures` names the
quantity (pressure, temperature, water fraction), the bound, the furthest value with its distance from the bound,
and the layers; `merge` joins the columns of a pass and counts columns as well. A layer whose interpolation takes a
node that a product leaves out is counted apart, since the product holds no value for it. Inside the range one
hold remains, which a product's record states (`pair_spans`): HITRAN's sets for a collision-induced pair span fewer
temperatures in some bands than the tables do, and the kernel holds the nearest set's coefficient beyond them.

The default. `Longwave` refuses a column with a layer beyond the range (OutsideRange, whose `report` is the count),
after the lab's rule for a calibration's envelope (lab/design/architecture.md, Principles, "Refusal with a reason"):
a value held at a bound is an extrapolation whose error no check has measured, and a fit would take it into its
table unseen. `beyond='hold'` is the override: the bound's value is held, as ck.py holds it, and the column's report
stays on the model as `range` for the caller to record with its justification. A layer that takes a node the
product leaves out is refused under either setting. On the tool's own cache (`tables=None`) the kernel still
computes such a node on first use, as it did for every caller before this module.
"""
from __future__ import annotations

import contextlib
import ctypes
import hashlib
import io
import json
import multiprocessing as mp
import os
import signal
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

from atmosphere.radiative_convective import ck, spectroscopy as sp

SCHEMA = 'worldlab.product.gas-tables/1'
STAGE = 'gas-tables'
RECORD = 'tables.json'
NODES, PAIRS = 'nodes', 'pairs'
GASES = tuple(ck.S_MIN)                                   # H2O, CO2, O3: the gases whose nodes a product holds
RULES = ('routine', 'every')
POLICIES = ('refuse', 'hold')
FLOOR = 1e-60                                             # ck.load's floor under a node's k before its logarithm
PAIR_STEP_CM1 = 0.5                                       # ck.load's sampling of a pair's coefficient within a band
ROUTINE_LEAVES_OUT = ('water fractions above 0.05 at pressures below 1e4 Pa, and temperatures of 150 K or less at '
                      'pressures above 3e4 Pa (ck.routine)')
AXES = (('pressure_pa', ck.P_NODES), ('temperature_k', ck.T_NODES), ('water_fraction', ck.X_NODES))
UNITS = dict(pressure_pa='Pa', temperature_k='K', water_fraction='')
WORDS = dict(pressure_pa='pressure', temperature_k='temperature', water_fraction='water fraction')


class OutsideRange(ValueError):
    """Layers beyond the tables' range, or on nodes a product leaves out; `report` is `departures`' or `merge`'s."""

    def __init__(self, report: dict, where: str = 'the column'):
        self.report, self.where = report, where
        lacking = report.get('lacking')
        ending = ('the product holds no value there, and a product whose declared nodes cover the layers takes them'
                  if lacking else "beyond='hold' holds the bound's value there and reports each column, an override "
                  'that its caller records with a justification')
        super().__init__(f'{where}: {describe(report)}; {ending}')

    def __reduce__(self):                                 # so that a pool's worker can hand the refusal back
        return OutsideRange, (self.report, self.where)


# The nodes.

def node_name(molecule: str, ip: int, it: int, ix: int) -> str:
    """A node's name, its file's in the kernel's cache without the suffix."""
    return f'{molecule}_p{int(ip):02d}_t{int(it):02d}_x{int(ix):d}'


def node_of(name: str) -> tuple:
    """The node a name states: the gas and its indices on the pressure, temperature and water-fraction axes."""
    molecule, p, t, x = name.split('_')
    return molecule, int(p[1:]), int(t[1:]), int(x[1:])


def declared(rule: str = 'routine') -> list:
    """The nodes of a named set, in the tables' order: `every` node of the three gases, or the `routine` ones."""
    if rule not in RULES:
        raise ValueError(f'a named set of nodes is one of {RULES}, where it is {rule!r}')
    return [(m, ip, it, ix) for m in GASES for ip in range(ck.P_NODES.size) for it in range(ck.T_NODES.size)
            for ix in (range(ck.X_NODES.size) if m == 'H2O' else (0,))
            if rule == 'every' or ck.routine(m, ip, it, ix)]


def checked_nodes(nodes) -> list:
    """Stated nodes in the tables' order, each once; a node outside the grid is refused."""
    order = {node: n for n, node in enumerate(declared('every'))}
    nodes = [tuple(node) for node in nodes]
    strangers = [node for node in nodes if node not in order]
    if strangers:
        raise ValueError(f'the tables hold no node {strangers[0]} ({len(strangers)} such among those stated)')
    return sorted(set(nodes), key=order.__getitem__)


def settings() -> dict:
    """What the kernel computes the tables on: the bands, the g-points and their weights, the three axes, each gas's
    line floor and the versions the table's key holds, with the pairs and their sampling."""
    return dict(bands_cm1=[list(b) for b in ck.BANDS], g=ck.G.tolist(), weights=ck.W.tolist(),
                pressure_pa=ck.P_NODES.tolist(), temperature_k=ck.T_NODES.tolist(), water_fraction=ck.X_NODES.tolist(),
                line_floor_cm_per_molecule_296k=dict(ck.S_MIN), table_version=ck.TABLE_VERSION,
                kernel_version=sp.KERNEL_VERSION, voigt_core=sp.VOIGT_CORE,
                pairs=[f'{a}-{b}' for a, b, _ in sp.CIA_PAIRS], pair_step_cm1=PAIR_STEP_CM1)


# The range and its report.

def stated_range(nodes=None, rule: str | None = None) -> dict:
    """The range the tables state: each axis's bounds, how the scheme reads between nodes and beyond a bound, and,
    for tables that hold `nodes` alone, each gas's count with the part of the grid left out."""
    out = {name: [float(axis[0]), float(axis[-1])] for name, axis in AXES}
    out.update(between_nodes="a gas's ln k, linear in ln p, T and the water fraction",
               beyond_a_bound="refused; under the override the bound's value is held and the layer reported",
               pairs="each pair's coefficient by temperature alone, linear in T between the same bounds")
    if nodes is not None:
        held, whole = checked_nodes(nodes), declared('every')
        out['nodes'] = {m: dict(held=sum(1 for n in held if n[0] == m), of=sum(1 for n in whole if n[0] == m))
                        for m in GASES}
        if len(held) < len(whole):
            which = ROUTINE_LEAVES_OUT if rule == 'routine' else 'the grid less the declared nodes'
            out['left_out'] = dict(nodes=len(whole) - len(held), which=which,
                                   a_layer_that_takes_one='refused: the product holds no value for it')
    return out


def _lacking(p, t, x, gas: dict) -> tuple:
    """The layers whose interpolation takes a node the tables hold no value for, and those nodes' names: the
    corners CKLongwave.ensure asks for, every one of which gas_k reads."""
    ip, _ = ck._weights(p, ck.P_NODES, log=True)
    it, _ = ck._weights(t, ck.T_NODES)
    ix, _ = ck._weights(x, ck.X_NODES)
    layers, names = np.zeros(p.size, bool), set()
    for m, table in gas.items():
        held = ~np.isnan(table[:, :, :, 0, 0])
        for dp in (0, 1):
            for dt in (0, 1):
                for dx in ((0, 1) if table.shape[2] > 1 else (None,)):
                    jx = np.zeros_like(ix) if dx is None else ix + dx
                    miss = ~held[ip + dp, it + dt, jx]
                    if miss.any():
                        layers |= miss
                        names.update(node_name(m, a, b, c)
                                     for a, b, c in zip((ip + dp)[miss], (it + dt)[miss], jx[miss]))
    return layers, sorted(names)


def departures(p, t, x, tables: dict | None = None) -> dict | None:
    """What one column's layers take from beyond the tables' range; None where every layer lies within it.

    `p`, `t` and `x` are the layers' pressure (Pa), temperature (K) and water-vapour mole fraction, as the model
    interpolates on them. The report holds the column's `layers` and how many lie `outside`; `beyond`, a row for
    each quantity and bound passed, with the bound's `limit`, the count of `layers`, the `furthest` value and its
    distance `by` from the limit (for pressure also the `factor` between them); and, for a product's `tables`,
    `lacking`: the layers that take a node the product leaves out, with those nodes."""
    p, t, x = (np.atleast_1d(np.asarray(v, float)) for v in (p, t, x))
    outside, rows = np.zeros(p.size, bool), []
    for (name, axis), values in zip(AXES, (p, t, x)):
        for bound, limit, out in (('lower', axis[0], values < axis[0]), ('upper', axis[-1], values > axis[-1])):
            if not out.any():
                continue
            outside |= out
            furthest = float(values[out].min() if bound == 'lower' else values[out].max())
            row = dict(quantity=name, bound=bound, limit=float(limit), layers=int(out.sum()), furthest=furthest,
                       by=abs(furthest - float(limit)))
            if name == 'pressure_pa':
                row['factor'] = (max(furthest / float(limit), float(limit) / furthest) if furthest > 0.0
                                 else float('inf'))
            rows.append(row)
    lacking = None
    if tables is not None and tables.get('product') is not None:
        layers, names = _lacking(p, t, x, tables['gas'])
        if layers.any():
            outside |= layers
            lacking = dict(layers=int(layers.sum()), nodes=names)
    if not outside.any():
        return None
    return dict(layers=int(p.size), outside=int(outside.sum()), beyond=rows, lacking=lacking)


def merge(reports, columns: int | None = None) -> dict:
    """The reports of a pass's columns as one: `reports` holds `departures`' result for each column, None for a
    column within the range. The result counts the columns and those outside, the layers outside, and for each
    quantity and bound the columns and layers beyond it with the furthest value of all; `lacking` joins the nodes."""
    reports = list(reports)
    found = [r for r in reports if r is not None]
    rows, lacking = {}, None
    for r in found:
        for row in r['beyond']:
            held = rows.setdefault((row['quantity'], row['bound']), dict(row, columns=0, layers=0))
            held['columns'] += 1
            held['layers'] += row['layers']
            if row['by'] >= held['by']:
                held.update({k: row[k] for k in ('furthest', 'by', 'factor') if k in row})
        if r['lacking']:
            lacking = lacking or dict(columns=0, layers=0, nodes=set())
            lacking['columns'] += 1
            lacking['layers'] += r['lacking']['layers']
            lacking['nodes'].update(r['lacking']['nodes'])
    if lacking:
        lacking['nodes'] = sorted(lacking['nodes'])
    order = [(name, bound) for name, _ in AXES for bound in ('lower', 'upper')]
    return dict(columns=len(reports) if columns is None else int(columns), columns_outside=len(found),
                layers_outside=sum(r['outside'] for r in found),
                beyond=[rows[k] for k in order if k in rows], lacking=lacking)


def describe(report: dict) -> str:
    """A report in words, a column's or a pass's."""
    count = lambda n, noun: f'{n} {noun}' + ('' if n == 1 else 's')                               # noqa: E731
    over = lambda row: (f' of {count(row["columns"], "column")}' if 'columns' in row else '')    # noqa: E731
    parts = []
    for row in report['beyond']:
        unit = UNITS[row['quantity']]
        value = lambda v: f'{v:.6g}' + (f' {unit}' if unit else '')                               # noqa: E731
        side = 'below' if row['bound'] == 'lower' else 'above'
        reach = f', a factor of {row["factor"]:.3g}' if 'factor' in row else ''
        parts.append(f'{WORDS[row["quantity"]]} {side} {value(row["limit"])} in '
                     f'{count(row["layers"], "layer")}{over(row)}, as far as '
                     f'{value(row["furthest"])} ({value(row["by"])} beyond{reach})')
    lacking = report.get('lacking')
    if lacking:
        shown = ', '.join(lacking['nodes'][:4]) + (' and others' if len(lacking['nodes']) > 4 else '')
        parts.append(f'{count(lacking["layers"], "layer")}{over(lacking)} on {count(len(lacking["nodes"]), "node")} '
                     f'the product leaves out ({shown})')
    if 'columns_outside' in report:
        head = (f'{count(report["layers_outside"], "layer")} in {report["columns_outside"]} of '
                f'{count(report["columns"], "column")} outside the tables\' range')
    else:
        head = f'{report["outside"]} of {count(report["layers"], "layer")} outside the tables\' range'
    return f'{head}: ' + '; '.join(parts)


def check(p, t, x, tables: dict | None = None, beyond: str = 'refuse', where: str = 'the column') -> dict | None:
    """A column's layers against the range: its report, None inside the range. OutsideRange where a layer lies
    beyond a bound and `beyond` is 'refuse', and under either setting where a layer takes a node a product leaves
    out."""
    if beyond not in POLICIES:
        raise ValueError(f'beyond the range the model takes one of {POLICIES}, where it is {beyond!r}')
    report = departures(p, t, x, tables)
    if report is not None and (beyond == 'refuse' or report['lacking']):
        raise OutsideRange(report, where)
    return report


# The model.

class Longwave(ck.CKLongwave):
    """The correlated-k model on stated tables, each column's layers checked against their range.

    `tables` are a product's, as `load` returns them, or None for the tool's own cache, read as ck.load reads it
    and filled on first use as before. `beyond` is 'refuse', the default, or 'hold' (the module's text). After a
    column's optical depth, `range` holds that column's report, None for a column within the range. The fluxes of a
    column within the range are those of ck.CKLongwave on the same tables, to the bit."""

    def __init__(self, tables: dict | None = None, *, beyond: str = 'refuse'):
        if beyond not in POLICIES:
            raise ValueError(f'beyond the range the model takes one of {POLICIES}, where it is {beyond!r}')
        if tables is None:
            super().__init__()                            # the kernel's state and the cache's nodes
        else:
            self.tables = tables                          # a product's arrays stand alone, the inputs unread
        self.beyond, self.range = beyond, None

    @classmethod
    def from_product(cls, folder, *, beyond: str = 'refuse') -> 'Longwave':
        """The model on a product's tables, read from its folder and checked against its record."""
        return cls(load(folder), beyond=beyond)

    def ensure(self, p, t, x):
        """The cache computes a node on first use; a product holds its declared nodes alone, and `check` has
        refused a layer that takes another."""
        if self.tables.get('product') is None:
            super().ensure(p, t, x)

    def optical_depth(self, col, extra=None):
        self.range = check(col['layer_p_pa'], col['layer_t_k'], col['layer_x_h2o'], self.tables, self.beyond)
        return super().optical_depth(col, extra)


# A product's files.

def content_sha256(parts) -> str:
    """One digest over a product's arrays: `parts` gives each file's name within the product and its bytes, in the
    record's order."""
    digest = hashlib.sha256()
    for name, data in parts:
        digest.update(name.encode() + b'\0' + len(data).to_bytes(8, 'big'))
        digest.update(data)
    return digest.hexdigest()


def product_files(record: dict) -> list:
    """The names of a product's array files within its folder, in the order its digest takes them."""
    return ([f'{NODES}/{record["table_key"]}/{name}.npy' for name in record['nodes']['declared']['names']]
            + [f'{PAIRS}/{name}.npy' for name in record['pairs']])


def table_record(nodes, table_key: str, rule: str | None = None) -> dict:
    """What a product's record states of its tables: the gases and pairs, the bands and g-points, the three axes
    with the declared nodes, the range, and the kernel's key of the table."""
    nodes, made_on = checked_nodes(nodes), settings()
    stated = dict(stated_range(nodes, rule), pairs_data=pair_spans())
    return dict(stage=STAGE, table_key=table_key, gases=list(GASES), pairs=made_on['pairs'],
                bands=dict(count=ck.NB, edges_cm1=made_on['bands_cm1']),
                g_points=dict(count=ck.NG, g=made_on['g'], weights=made_on['weights']),
                nodes=dict(pressure_pa=made_on['pressure_pa'], temperature_k=made_on['temperature_k'],
                           water_fraction=made_on['water_fraction'],
                           declared=dict(rule=rule or 'stated', count=len(nodes),
                                         by_gas={m: sum(1 for n in nodes if n[0] == m) for m in GASES},
                                         names=[node_name(*n) for n in nodes])),
                range=stated)


def load(folder) -> dict:
    """A product's tables as the model reads them: ck.load's `key`, `gas` (ln k on the node grid, NaN where the
    product leaves a node out) and `cia`, with `product`, what a caller records of them. The record's bands,
    g-points and axes must be this code's, and the files' bytes the record's digest; the spectroscopic inputs stay
    unread."""
    folder = Path(folder)
    path = folder / RECORD
    if not path.is_file():
        raise FileNotFoundError(f'{folder}: no record of gas tables ({RECORD}); a product is complete once its record '
                                'is written')
    record = json.loads(path.read_text())
    if record.get('schema') != SCHEMA:
        raise ValueError(f'{path}: schema {record.get("schema")!r}, where this code reads {SCHEMA!r}')
    made_on, now = record['read_set']['settings'], settings()
    for name in ('bands_cm1', 'g', 'weights', 'pressure_pa', 'temperature_k', 'water_fraction', 'pairs'):
        same = (made_on[name] == now[name] if name == 'pairs' else
                np.shape(made_on[name]) == np.shape(now[name]) and np.allclose(made_on[name], now[name], rtol=1e-12))
        if not same:
            raise ValueError(f"{path}: the product's {name} differ from those this code interpolates on")
    names = product_files(record)
    data = [(name, (folder / name).read_bytes()) for name in names]
    if content_sha256(data) != record['content_sha256']:
        raise ValueError(f"{folder}: its arrays differ from its record's digest")
    arrays = {}
    for name, blob in data:
        shape = (ck.NB, ck.NG) if name.startswith(f'{NODES}/') else (ck.T_NODES.size, ck.NB, ck.NG)
        try:
            arrays[name] = np.load(io.BytesIO(blob))
        except (OSError, ValueError, EOFError) as error:
            raise ValueError(f'{folder}: {name} holds no array ({error})') from None
        if arrays[name].shape != shape or not np.all(np.isfinite(arrays[name])):
            raise ValueError(f'{folder}: {name} holds an array of shape {arrays[name].shape} or a value that is no '
                             f'finite number, where the tables take {shape} finite values')
    gas = {m: np.full((ck.P_NODES.size, ck.T_NODES.size, ck.X_NODES.size if m == 'H2O' else 1, ck.NB, ck.NG), np.nan)
           for m in GASES}
    for name in record['nodes']['declared']['names']:
        m, ip, it, ix = node_of(name)
        gas[m][ip, it, ix] = np.log(np.maximum(arrays[f'{NODES}/{record["table_key"]}/{name}.npy'], FLOOR))
    cia = {name: arrays[f'{PAIRS}/{name}.npy'] for name in record['pairs']}
    declared_ = record['nodes']['declared']
    return dict(key=record['table_key'], gas=gas, cia=cia,
                product=dict(stage=STAGE, key=record['key'], table_key=record['table_key'],
                             content_sha256=record['content_sha256'], nodes=declared_['count'],
                             rule=declared_['rule'], range=record['range']))


# Computing a product's arrays with the kernel.

@contextlib.contextmanager
def _kernel_writes_to(folder):
    """The kernel's node cache turned to `folder` for the block, so that ck._node writes `folder/<table key>/`."""
    held, ck.CACHE = ck.CACHE, Path(folder)
    try:
        yield Path(folder) / ck.table_key()
    finally:
        ck.CACHE = held


def _timed(job):
    start = time.monotonic()
    ck._node(job)
    return job, time.monotonic() - start


def _worker_start(nice: int, parent: int):
    """A worker's start: its priority lowered to `nice` where it stands above it, and its end tied to its
    parent's (PR_SET_PDEATHSIG, where the system has it), so that a computation that is killed leaves no worker
    behind holding what it inherited, a build's lock among it; a worker whose parent died before the tie exits."""
    os.nice(max(0, nice - os.nice(0)))
    try:
        ctypes.CDLL(None, use_errno=True).prctl(1, signal.SIGKILL)
    except (OSError, AttributeError):
        pass
    if os.getppid() != parent:
        os._exit(70)


def sound(path) -> bool:
    """Whether a file holds a node as the kernel writes it: an array of (bands, g) finite values, none below
    zero. A file cut short, as a stopped machine leaves it, reads as unsound."""
    try:
        arr = np.load(path)
    except (OSError, ValueError, EOFError):
        return False
    return arr.shape == (ck.NB, ck.NG) and bool(np.all(np.isfinite(arr)) and np.all(arr >= 0.0))


def compute(folder, nodes, *, processes: int = 1, nice: int = 10, report=None) -> dict:
    """The kernel's nodes for `nodes`, written into `folder/<table key>/` where the folder lacks them, on
    `processes` processes at priority `nice`, the costly low pressures first as ck.build orders them. Returns the
    folder of the nodes, the names computed with each one's seconds, and the wall time. A worker that dies ends
    the computation with its pool's error, and the nodes already written stay."""
    nodes = checked_nodes(nodes)
    start = time.monotonic()
    with _kernel_writes_to(folder) as target:
        jobs = sorted((n for n in nodes if not (target / f'{node_name(*n)}.npy').is_file()), key=lambda n: n[1])
        done = {}
        if processes > 1 and len(jobs) > 1:
            pool = ProcessPoolExecutor(min(processes, len(jobs)), mp_context=mp.get_context('fork'),
                                       initializer=_worker_start, initargs=(nice, os.getpid()))
            try:
                futures = [pool.submit(_timed, job) for job in jobs]
                for n, future in enumerate(as_completed(futures), 1):
                    job, seconds = future.result()
                    done[node_name(*job)] = round(seconds, 2)
                    if report is not None and (n % 50 == 0 or n == len(jobs)):
                        report(f'gas tables: {n}/{len(jobs)} nodes')
            finally:
                pool.shutdown(wait=True, cancel_futures=True)     # a failure leaves no node waiting to start
        else:
            for job in jobs:
                done[node_name(*job)] = round(_timed(job)[1], 2)
    return dict(folder=target, computed=done, wall_s=round(time.monotonic() - start, 1), processes=processes)


def pair_tables() -> dict:
    """Each collision-induced pair's table by temperature, (temperatures, bands, g), as ck.load computes it from
    the HITRAN files: the k-distribution of the pair's coefficient sampled every 0.5 cm-1 within each band."""
    ck._load_state()
    out = {}
    for name, table in ck._STATE['cia'].items():
        arr = np.empty((ck.T_NODES.size, ck.NB, ck.NG))
        for it, t in enumerate(ck.T_NODES):
            for b, (lo, hi) in enumerate(ck.BANDS):
                arr[it, b] = ck._kdist(table.coefficient(np.arange(lo, hi, PAIR_STEP_CM1), float(t)))
        out[name] = arr
    return out


def kernel_pairs(folder) -> dict | None:
    """The pairs' tables as the kernel itself computes them, by ck.load on the nodes of `folder/<table key>/`: the
    check of `pair_tables` at a build. None where the folder lacks a node of the kernel's routine set, without
    which ck.load reads no cache."""
    with _kernel_writes_to(folder):
        try:
            return ck.load()['cia']
        except FileNotFoundError:
            return None


def pair_spans() -> list:
    """The temperatures that each pair's HITRAN sets span, band by band within the tables' wavenumbers. Beyond a
    span the kernel holds the nearest set's coefficient (spectroscopy.CollisionInduced.coefficient), so a pair's
    table at a node temperature outside it repeats the span's end; a product's range states the spans."""
    ck._load_state()
    low, high = ck.BANDS[0][0], ck.BANDS[-1][1]
    return [dict(pair=name, band_cm1=[float(band['lo']), float(band['hi'])],
                 temperature_k=[float(band['tmin']), float(band['tmax'])])
            for name, table in ck._STATE['cia'].items() for band in getattr(table, 'bands', ())
            if band['hi'] > low and band['lo'] < high]


def write_pairs(folder, tables: dict | None = None) -> list:
    """The pairs' tables, `pair_tables`' where none are given, written into `folder/pairs/`; returns their names."""
    target = Path(folder) / PAIRS
    target.mkdir(parents=True, exist_ok=True)
    tables = pair_tables() if tables is None else tables
    for name, arr in tables.items():
        np.save(target / f'{name}.npy', arr)
    return list(tables)
