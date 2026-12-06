"""A stand-in for the kernel of the correlated-k tables (ck.py on spectroscopy.py), for the tests of the gas-tables
product and of the range's report, which then take no spectroscopic input: nodes of a closed form written under the
kernel's names where the kernel writes them, pairs of a closed form, and the kernel's key of the table as a stated
string. `install` puts it in the kernel's place for one test; `tables` gives its tables in memory and `filed` a
product's files with the least record the tool's reader takes."""
import json
from pathlib import Path

import numpy as np

from atmosphere.radiative_convective import ck, gas_tables as gt, spectroscopy as sp, thermodynamics as td

TABLE_KEY = '0123456789abcdef'
SCALE = dict(H2O=1.0e-22, CO2=3.0e-23, O3=1.0e-21)                 # cm2 per molecule at the lowest node
GIDS = (1, 7, 16)                                                  # an isotopologue of each gas, for the sums' files
EARTH = td.Planet('standin', 6.371e6, 9.80665 * 6.371e6 ** 2)
AIR = td.earthlike_air(101325.0, 400.0)


def k_of(molecule: str, ip: int, it: int, ix: int) -> np.ndarray:
    """A node's k, (bands, g): a product of factors in the band, the g-point and each index, each node its own."""
    band = 1.0 + np.arange(ck.NB)[:, None] / ck.NB
    g = 10.0 ** (4.0 * (ck.G[None, :] - 1.0))
    return SCALE[molecule] * band * g * (1.0 + 0.3 * ip) * (1.0 + 0.05 * it) * (1.0 + 0.5 * ix)


def node(args) -> Path:
    """ck._node's stand-in: the node's file under the kernel's cache, written whole where it is absent."""
    molecule, ip, it, ix = args
    path = ck.CACHE / ck.table_key() / f'{molecule}_p{ip:02d}_t{it:02d}_x{ix:d}.npy'
    if path.is_file():
        return path
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp.npy')
    np.save(tmp, k_of(molecule, ip, it, ix))
    tmp.replace(path)
    return path


class Pair:
    """A collision-induced pair whose coefficient rises with wavenumber and temperature, with the bands of its
    sets as the kernel's class states them: one within the tables' wavenumbers and one beyond them."""

    def __init__(self, scale: float):
        self.scale = scale
        self.bands = [dict(lo=0.0, hi=650.0, tmin=70.0, tmax=400.0), dict(lo=7450.0, hi=8491.0, tmin=193.0, tmax=353.0)]

    def coefficient(self, nu, t):
        return self.scale * (1.0 + np.asarray(nu, float) / 3000.0) * (t / 300.0)


class Sums:
    tables = {gid: None for gid in GIDS}


def install(monkeypatch, cache) -> None:
    """The stand-in in the kernel's place: its state, its node and its cache at `cache`."""
    pairs = {f'{a}-{b}': Pair(1.0e-46 * (n + 1)) for n, (a, b, _) in enumerate(sp.CIA_PAIRS)}
    monkeypatch.setattr(ck, '_STATE', dict(key=TABLE_KEY, lines={}, sums=Sums(), continuum=None, cia=pairs))
    monkeypatch.setattr(ck, '_node', node)
    monkeypatch.setattr(ck, 'CACHE', Path(cache))


def tables(nodes=None, product: bool = False) -> dict:
    """The stand-in's tables in memory, as the model reads them: every node, or `nodes` alone with the rest left
    out; with `product`, marked as a product's."""
    held = set(gt.declared('every') if nodes is None else gt.checked_nodes(nodes))
    gas = {m: np.full((ck.P_NODES.size, ck.T_NODES.size, ck.X_NODES.size if m == 'H2O' else 1, ck.NB, ck.NG), np.nan)
           for m in gt.GASES}
    for m, ip, it, ix in held:
        gas[m][ip, it, ix] = np.log(np.maximum(k_of(m, ip, it, ix), gt.FLOOR))
    out = dict(key=TABLE_KEY, gas=gas, cia=gt.pair_tables())
    if product:
        out['product'] = dict(stage=gt.STAGE, key='f' * 64, table_key=TABLE_KEY, nodes=len(held))
    return out


def column(p_levels, t_levels, x_levels) -> dict:
    """A column for the model from levels, the ground first, under Earth's gravity held with height."""
    return td.column_from_levels(EARTH, AIR, p_levels, t_levels, x_levels, constant_gravity=True)


def filed(folder, nodes, rule=None) -> dict:
    """A product's files in `folder`, computed by the stand-in, with the least record gas_tables.load reads (the
    lab's stage writes a product's whole header); returns the record."""
    folder = Path(folder)
    gt.compute(folder / gt.NODES, nodes)
    gt.write_pairs(folder)
    table = gt.table_record(nodes, ck.table_key(), rule)
    data = [(name, (folder / name).read_bytes()) for name in gt.product_files(table)]
    record = dict(schema=gt.SCHEMA, key='a' * 64, read_set=dict(settings=gt.settings()),
                  content_sha256=gt.content_sha256(data), **table)
    (folder / gt.RECORD).write_text(json.dumps(record))
    return record
