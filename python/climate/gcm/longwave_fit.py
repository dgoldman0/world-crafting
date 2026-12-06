"""The fit of the longwave correction by height (patch 09, `NLWCORR`, `lwcorr.dat`) on a run's own columns.

    python -m climate.gcm.longwave_fit RUN --snapshot plasim_snapshot --restart RUN/plasim_restart
        --dry-pressure 121590 --out OUT --processes 16               # OUT/lwcorr_own.json, .dat; lwcorr_lowest.*
        [--exponent 0]                                               # the table's rows held fixed (patch 27)
        [--tables STORE/products/gas-tables/KEY]                     # the gas tables, a named product of the store
        [--beyond-range hold --justification TEXT]                   # past the tables' range, each column reported

    states = ls.snapshot_states(run, settings=settings, start_step=start)          # longwave_state.py
    passed = reference_pass(states, half, world, settings, processes=16, tables=FOLDER)     # longwave_reference.py
    made = product(states, half, settings, world, passed, ground='own', source={...}, exponent=4)

What is fitted. For each column the off-line copy of lwr (plasim_longwave.py), without the curved air's escape and
without any correction, gives PlaSim's net infrared at each layer's top and at the ground, and the correlated-k model
on the reference column gives the same under the power lay-out. A layer's error is the copy's flux converging in the
layer less the reference's, W/m2, negative where PlaSim cools the layer more; the ground's error is the copy's net
flux at the ground less the reference's. The errors of a column sum to the copy's net flux at the top less the
reference's. Each term of the table is the weighted mean of its error over land or over sea divided by the weighted
mean of (T / T_ref)^n, T_ref the sample's mean temperature of the layer or of the surface, so that the table as
lw_correction applies it removes each mean error over land and over sea.

The exponent. n is the exponent under which a run is to apply the table, patch 27's `NLWCEXP`, an integer from 0 to
4: 4 where none is stated, patch 09's form, under which each row scales with its layer's temperature to the fourth
power, and 0 for rows held fixed, whose terms are the mean errors themselves. `fit`, `applied`, `residual` and
`product` take it, the command line as `--exponent`, and a product states it in its `calibration` and its `form`;
`applied` and `residual` read it from a table that states its own, so a calibration is applied as it was fitted.
At 4 the command line names its files as before, `lwcorr_own` and `lwcorr_lowest`, and under another exponent
`lwcorr_own_n0` and the like.
It is the table's own and independent of the exponent the fitted run ran under, which the reader of the run's state
takes from the run's namelist (longwave_state.py, `surface_temperature`) and the product states among the switches
of the state fitted on.

The ground. With `ground='own'` the ground takes its own term. With `ground='lowest'` the ground's term is zero and
its error joins the lowest layer's: the two sum to the copy's net flux at the lowest layer's top less the
reference's, a difference that the reference's flux at the ground leaves untouched, so that table takes nothing
from the reference at the ground and the outgoing infrared still meets the reference's. The surface then keeps
lwr's own net flux, with the reflected share of defect A16. On six lunar columns the correlated-k scheme stands
1.4 to 2.0 W/m2 below its line-by-line model at the lowest layer's top and 1.3 to 1.8 W/m2 below it at the ground
(lab/validation/longwave_fit_tool.json), so there the second table holds in its lowest layer about what the first
holds at the ground of the scheme's own offset.

Where the method departs from Terluna's routine (`fit_correction` and `refit` of its climate/gcm/plasim_longwave.py),
and why:

1. The reference column is laid out by `longwave_reference.power_layout`, which returns finely layered columns
   within 0.64 W/m2 on Earth and 1.2 W/m2 on the Open Moon, where gcm_column_levels reads 3 to 26 W/m2 low.
2. Each term is the mean error over the mean of (T / T_ref)^4, the form Terluna gives its top layer alone; its
   least squares on (T / T_ref)^4 leaves mean errors of up to 0.5 W/m2 in a layer on Earth's range of temperatures.
3. The ground takes a term or its error joins the lowest layer's; in Terluna's routine the ground's term is zero and
   the top layer's term carries the ground's error to space, 8 W/m2 over the Open Moon's sea.
4. The errors are differences of flux convergence, the quantity lw_correction adds; Terluna's were heating rates
   through each layer's mass with two heat capacities, 0.03 to 0.24 W/m2 from the convergence in a row.
5. The surface takes lwr's emissivity, 0.98 over sea, in the reference as in the copy; Terluna's was black.
6. The columns are a run's states at single steps whose humidity belongs to the step (longwave_state.py), every
   column of each snapshot or record under a clear sky in both codes, weighted by area unless `select` narrows
   them to columns free of cloud; Terluna's were cloud-free 3-day means with equal weights, whose humidity is the
   held field of defect A10.
7. The residuals are stated on a held-out half and by band of latitude beside the sample's own.

The gas tables and their range (2026-12-06). The reference reads the correlated-k model's gas tables from a named
product of the lab's store (`tables`, `--tables`: its folder, products/gas-tables/<key>; lab/worldlab/gas_tables.py)
or, where none is named, from the tool's cache, wherever the caller has turned it, as every fit before that day
did; a product states the key of the tables it rests on with the digest of their arrays (`reference.tables`). The tables span 0.1 Pa to 3.2e5 Pa,
100 to 375 K and water fractions up to 0.5. A pass first lays every column out and counts the sublayers beyond
that range, and it refuses a sample that holds any (gas_tables.OutsideRange, with the count by quantity and bound),
after the lab's rule for a calibration's envelope: a value held at a bound is an extrapolation of unmeasured error,
which the fit would take into its table. `beyond='hold'` with a `justification` is the override, under which the
bound's value is held; the pass then writes the count and the justification into its result, and `product` into
the fit's record (`reference_range`). `range_scan` gives the count alone, with no flux computed, before a pass is
asked for.

The product is a JSON file whose `calibration` holds what `worldlab.exoplasim.Longwave` takes (the two rows, the
temperatures, the half levels they are laid on and the exponent), with `lwcorr.dat` as the writer's `longwave_table`
writes it,
the state the table was fitted on, the lay-out, the reference's identity with the tables it read, the report of the
columns against the tables' range, the residuals, the inputs' hashes and the hashes of the four modules that made
it.

The lab's own module, written on 2026-12-05 from the script of the lab's Earth fit
(lab/validation/earth_longwave_fit.json).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
import time
from pathlib import Path

import numpy as np

from atmosphere.radiative_convective import gas_tables as gt
from climate.gcm import longwave_reference as lr
from climate.gcm import longwave_state as ls
from climate.gcm import plasim_longwave as pl

SCHEMA = 'worldlab.calibration.plasim-longwave/1'
BAND_DEG = 30.0                # the width of the latitude bands the residuals are stated in
CLOUD_FREE = 0.01              # a column counts as free of cloud where no level's cover reaches this
GROUND = ('own', 'lowest')
_PASS: dict = {}               # the model and the columns of a reference pass, shared with forked workers


def producer() -> dict:
    """The product's producer as a code identity: the sha256 of the four modules a fit runs."""
    here = Path(__file__).resolve().parent
    names = ('plasim_longwave.py', 'longwave_state.py', 'longwave_reference.py', 'longwave_fit.py')
    return dict(module='climate.gcm.longwave_fit',
                code_sha256={name: hashlib.sha256((here / name).read_bytes()).hexdigest() for name in names})


def errors(copy_net, reference_net) -> np.ndarray:
    """(columns, levels + 1): the copy's flux converging in each layer less the reference's, the top layer first,
    and the copy's net flux at the ground less the reference's last. Each row sums to the copy's net flux at the
    top less the reference's."""
    copy_net, reference_net = np.asarray(copy_net, float), np.asarray(reference_net, float)
    if copy_net.shape != reference_net.shape or copy_net.ndim != 2:
        raise ValueError(f'the copy holds {copy_net.shape} fluxes, where the reference holds {reference_net.shape}')
    diff = copy_net - reference_net
    return np.concatenate([diff[:, :-1] - diff[:, 1:], diff[:, -1:]], axis=1)


def exponent_note(exponent: int) -> str:
    """What a product states beside its exponent: how a run applies a table fitted under it."""
    if exponent == 0:
        return 'a run applies each row as it stands, at every temperature: NLWCEXP = 0 in radmod_namelist (patch 27)'
    return (f"a run applies each row times (T / T_ref)^{exponent} with its layer's own temperature: NLWCEXP = "
            f"{exponent} in radmod_namelist (patch 27), which a run at 4, patch 09's form, leaves unstated")


def temperatures(states: dict) -> np.ndarray:
    """(columns, levels + 1): each layer's temperature, then the surface's."""
    return np.concatenate([states['t'], states['ts'][:, None]], axis=1)


def fit(err, temps, land, weight, *, ground: str = 'own', places: int = 4, exponent: int = pl.FOURTH_POWER) -> dict:
    """The table from the errors and temperatures of the columns (columns, levels + 1), their land share and their
    weights: the reference temperatures, the weighted mean of each layer's and the surface's, rounded to three
    places; then over land and over sea each term the weighted mean error over the weighted mean of
    (T / T_ref)^n, rounded to `places`. `ground` is 'own' or 'lowest' and `exponent` the n a run is to apply the
    table with, 4 where unstated (the module's text)."""
    if ground not in GROUND:
        raise ValueError(f"the ground's share is fitted as one of {GROUND}, where it is {ground!r}")
    exponent = pl.exponent_of(exponent)
    err, temps = np.asarray(err, float), np.asarray(temps, float)
    land, weight = np.asarray(land, float), np.asarray(weight, float)
    if err.shape != temps.shape or land.shape != err.shape[:1] or weight.shape != land.shape:
        raise ValueError(f'the fit takes errors and temperatures of one shape with a land share and a weight for each '
                         f'column, where they hold {err.shape}, {temps.shape}, {land.shape} and {weight.shape}')
    if not np.all(np.isfinite(err)) or not np.all(temps > 0.0):
        raise ValueError('the fit takes finite errors and temperatures above 0 K')
    if ground == 'lowest':
        err = err.copy()
        err[:, -2] += err[:, -1]
        err[:, -1] = 0.0
    tref = ((temps * weight[:, None]).sum(axis=0) / weight.sum()).round(3)
    scale = (temps / tref) ** exponent
    out = dict(temperature_k=tref.tolist())
    for name, sel in (('land', land > 0.5), ('sea', land <= 0.5)):
        if not sel.any():
            raise ValueError(f'the sample holds no column over {name}, where the table holds a row for each')
        w = weight[sel][:, None]
        out[name] = ((w * err[sel]).sum(axis=0) / (w * scale[sel]).sum(axis=0)).round(places).tolist()
    return out


def applied(temps, land, table: dict, exponent: int | None = None) -> np.ndarray:
    """What the table adds on each column, (columns, levels + 1): lw_correction's terms at the columns' own
    temperatures, the row by the land share, under the exponent of T / T_ref the table is applied with: the one
    stated, else the table's own where it states one, as a product's calibration does, else 4
    (plasim_longwave.table_exponent)."""
    temps = np.asarray(temps, float)
    return pl.escape(temps[:, :-1], temps[:, -1], pl.correction_rows(land, table), table['temperature_k'],
                     pl.table_exponent(table, exponent))


def residual(err, temps, land, table: dict, *, ground: str = 'own', exponent: int | None = None) -> np.ndarray:
    """The errors the table leaves on the columns, in the form it was fitted in: with 'lowest' the ground's error
    stands in the lowest layer's column and the ground's own column reads zero; `exponent` is the one the table is
    applied with, as `applied` takes it."""
    err = np.asarray(err, float)
    if ground == 'lowest':
        err = err.copy()
        err[:, -2] += err[:, -1]
        err[:, -1] = 0.0
    return err - applied(temps, land, table, exponent)


def with_top(field) -> np.ndarray:
    """A field by layer and ground with its sum appended: the net flux at the top."""
    return np.concatenate([field, field.sum(axis=1, keepdims=True)], axis=1)


def bands(latitude, width: float = BAND_DEG) -> dict:
    """The latitude bands the residuals are stated in, from the south: name -> the columns inside."""
    latitude = np.asarray(latitude, float)
    out = {}
    for south in np.arange(-90.0, 90.0, width):
        north = south + width
        name = '{}-{}'.format(*(f'{abs(x):g}{"S" if x < 0 else "N" if x > 0 else ""}' for x in (south, north)))
        out[name] = (latitude >= south) & (latitude < north)
    return out


def means(field, land, weight, latitude) -> dict:
    """Weighted means of a field (columns, k) over every column, land, sea and each band of latitude; a group
    without columns is left out."""
    groups = dict(all=np.ones(len(land), bool), land=np.asarray(land) > 0.5, sea=np.asarray(land) <= 0.5)
    groups.update(bands(latitude))
    return {name: ((field[sel] * weight[sel, None]).sum(axis=0) / weight[sel].sum()).round(3).tolist()
            for name, sel in groups.items() if sel.any()}


def rms(field, land, weight) -> dict:
    """Weighted root mean squares by column of a field (columns, k) over every column, land and sea."""
    groups = dict(all=np.ones(len(land), bool), land=np.asarray(land) > 0.5, sea=np.asarray(land) <= 0.5)
    return {name: np.sqrt((field[sel] ** 2 * weight[sel, None]).sum(axis=0) / weight[sel].sum()).round(3).tolist()
            for name, sel in groups.items() if sel.any()}


def halves(states: dict) -> np.ndarray:
    """The held-out split: the sample's records or snapshots in the order of their steps, alternately in half A
    (True) and half B."""
    steps = np.asarray(states['step'])
    order = np.searchsorted(np.unique(steps), steps)
    return order % 2 == 0


def table_text(table: dict) -> str:
    """lwcorr.dat as patch 09 reads it and as worldlab.exoplasim.longwave_table writes it: three rows of the
    layers, top first, and the ground, the extra escape over land and over sea, W/m2, and the temperatures."""
    return ''.join(' '.join(f'{x:.6e}' for x in table[row]) + '\n' for row in ('land', 'sea', 'temperature_k'))


def select(states: dict, how: str = 'all', every: int = 1) -> np.ndarray:
    """The columns a fit takes: every `every`-th of the states' columns in the reader's order, and with 'cloud_free'
    those among them where no level's cover reaches `CLOUD_FREE`."""
    keep = np.zeros(states['ts'].size, bool)
    keep[::every] = True
    if how == 'cloud_free':
        if 'cloud_most' not in states:
            raise ValueError("the states hold no cloud cover (code 162), which 'cloud_free' reads")
        keep &= states['cloud_most'] < CLOUD_FREE
    elif how != 'all':
        raise ValueError(f"the columns are 'all' or 'cloud_free', where they are {how!r}")
    if not keep.any():
        raise ValueError('the selection leaves no column to fit on')
    return keep


def subset(states: dict, keep) -> dict:
    """The states of the columns `keep`; what holds one value for the whole sample passes as it is."""
    n = states['ts'].size
    return {k: (v[keep] if isinstance(v, np.ndarray) and v.shape[:1] == (n,) else v) for k, v in states.items()}


def join(parts: list) -> dict:
    """Several readers' states as one sample, in the order given: the years of a run's mean output."""
    n = [p['ts'].size for p in parts]
    out = {}
    for k, v in parts[0].items():
        if isinstance(v, np.ndarray) and v.shape[:1] == (n[0],):
            out[k] = np.concatenate([p[k] for p in parts])
        else:
            out[k] = v
    out['records'] = sum(p['records'] for p in parts)
    return out


def _chunk(bounds):
    lo, hi = bounds
    d = _PASS
    net, outgoing, down = [], [], []
    for c in range(lo, hi):
        o3 = None if d['ozone'] is None else d['ozone'][c]
        r = lr.reference(d['model'], d['world'], d['t'][c], d['ts'][c], d['q'][c], d['ps'][c], d['land'][c], d['half'],
                         layout=d['layout'], sublayers=d['sublayers'], ozone_cm=o3)
        net.append(r['net'])
        outgoing.append(r['outgoing'])
        down.append(r['ground_down'])
    return lo, np.array(net), np.array(outgoing), np.array(down)


def _scan(bounds):
    lo, hi = bounds
    d = _PASS
    ranges = []
    for c in range(lo, hi):
        o3 = None if d['ozone'] is None else d['ozone'][c]
        _, col, _ = lr.laid_column(d['world'], d['t'][c], d['q'][c], d['ps'][c], d['half'], layout=d['layout'],
                                   sublayers=d['sublayers'], ozone_cm=o3)
        ranges.append(lr.column_range(col, d['tables']))
    return lo, ranges


def _columns(states: dict, half, world: lr.World, settings: pl.Settings, layout: str, sublayers: int, **more) -> int:
    """The columns of a pass set out for its workers, with the ozone the copy holds; returns their count."""
    ozone = None
    if settings.ozone:
        ozone = pl.ozone(states['t'], states['sin_latitude'], states['step'], half, gravity=settings.gravity,
                         gas_constant=settings.gas_constant, steps_per_year=settings.steps_per_year,
                         profile=settings.ozone_profile)
    _PASS.clear()
    _PASS.update(world=world, half=np.asarray(half, float), layout=layout, sublayers=sublayers, ozone=ozone, **more,
                 **{k: np.asarray(states[k], float) for k in ('t', 'ts', 'q', 'ps', 'land')})
    return states['ts'].size


def _over(work, count: int, processes: int, chunk: int) -> list:
    """`work` on the columns in chunks, on `processes` processes, its parts in the columns' order."""
    jobs = [(lo, min(lo + chunk, count)) for lo in range(0, count, chunk)]
    if processes > 1:
        with mp.get_context('fork').Pool(processes) as pool:
            return sorted(pool.imap_unordered(work, jobs, chunksize=1), key=lambda part: part[0])
    return [work(job) for job in jobs]


def _tables(tables, model) -> dict | None:
    """The tables a pass or a scan reads: a product's, from its folder `tables`; a `model`'s own; None for the
    tool's cache. One of the two names them."""
    if tables is not None and model is not None:
        raise ValueError('the gas tables are named by a product\'s folder or by a model, where both are given')
    return gt.load(tables) if tables is not None else getattr(model, 'tables', None)


def range_scan(states: dict, half, world: lr.World, settings: pl.Settings, *, layout: str = 'power',
               sublayers: int = lr.SUBLAYERS, processes: int = 1, tables=None, model=None, chunk: int = 64) -> dict:
    """The report of every column of the states against the gas tables' range, the columns laid out as a pass lays
    them and no flux computed: gas_tables.merge's count of the columns and sublayers beyond each bound, with the
    furthest value. `tables` is a product's folder, as `reference_pass` takes it, or `model` a model whose tables
    are read; a product may leave nodes out, and the sublayers that take them are counted apart. With neither,
    the range is the node grid's bounds alone."""
    count = _columns(states, half, world, settings, layout, sublayers, tables=_tables(tables, model))
    try:
        parts = _over(_scan, count, processes, chunk)
    finally:
        _PASS.clear()
    return gt.merge([r for part in parts for r in part[1]], count)


def reference_pass(states: dict, half, world: lr.World, settings: pl.Settings, *, layout: str = 'power',
                   sublayers: int = lr.SUBLAYERS, processes: int = 1, model=None, chunk: int = 16, tables=None,
                   beyond: str = 'refuse', justification: str | None = None) -> dict:
    """The reference on every column of the states: its net flux at the GCM's half levels, (columns, levels + 1),
    its outgoing infrared and its downward flux at the ground, W/m2, with the seconds a column took. The columns
    hold the ozone the copy holds, mko3's on the same temperatures.

    The gas tables are those of `tables`, a product's folder in the lab's store, or the tool's own cache where none
    is named; a `model` given in its place is read through its own tables, a gas_tables.Longwave under its own
    setting. The
    pass first lays every column out and counts the sublayers beyond the tables' range, without a flux. With
    `beyond` 'refuse' it refuses a sample that holds any (gas_tables.OutsideRange, with that count); 'hold'
    with a `justification` holds the bound's value there, and a sublayer on a node a product leaves out is refused
    under either. The result holds the reference's identity with the tables read (longwave_reference.identity)
    and `range`: the range the tables state (`stated`), the setting (`policy`), the justification and the count of
    the columns as gas_tables.merge gives it."""
    start = time.time()
    read = _tables(tables, model)
    if isinstance(model, gt.Longwave):
        beyond = model.beyond
    else:
        model = gt.Longwave(read, beyond=beyond)
    if beyond == 'hold' and not (justification and justification.strip()):
        raise ValueError("a pass that holds a bound's value beyond the tables' range states its justification")
    count = _columns(states, half, world, settings, layout, sublayers, model=model, tables=model.tables)
    try:
        found = gt.merge([r for part in _over(_scan, count, processes, 64) for r in part[1]], count)
        if found['columns_outside'] and (beyond == 'refuse' or found['lacking']):
            raise gt.OutsideRange(found, 'the reference pass')
        parts = _over(_chunk, count, processes, chunk)
    finally:
        _PASS.clear()
    wall = time.time() - start
    product = model.tables.get('product')
    return dict(net=np.concatenate([p[1] for p in parts]), outgoing=np.concatenate([p[2] for p in parts]),
                ground_down=np.concatenate([p[3] for p in parts]), layout=layout, sublayers=sublayers,
                identity=lr.identity(model), seconds=wall, seconds_a_column_a_process=wall * processes / count,
                processes=processes,
                range=dict(stated=(product or {}).get('range') or gt.stated_range(), policy=beyond,
                           justification=justification if beyond == 'hold' else None, **found))


def envelope(states: dict, half, settings: pl.Settings, world: lr.World) -> dict:
    """The state a table was fitted on, as ranges a calibration's envelope tests (lab/design/architecture.md,
    "Calibrations, envelopes and loops"): the level set, the surface temperature, each layer's temperature, the
    vapour column, the surface pressure, the gravity, the air and the switches of the longwave in force, with the
    exponent under which the fitted run applied its own correction."""
    w = states['weight'] / states['weight'].sum()
    _, _, depth = pl.layers(half)
    vapour = (states['q'] * depth[None, :]).sum(axis=1) * states['ps'] / settings.gravity
    span = lambda v: dict(mean=round(float((v * w).sum()), 3), lowest=round(float(v.min()), 3),      # noqa: E731
                          highest=round(float(v.max()), 3))
    land = states['land'] > 0.5
    return dict(half_levels=[float(x) for x in half], levels=int(len(half)),
                surface_temperature_k=dict(span(states['ts']),
                                           land=round(float((states['ts'][land] * w[land]).sum() / w[land].sum()), 3),
                                           sea=round(float((states['ts'][~land] * w[~land]).sum() / w[~land].sum()), 3)),
                layer_temperature_k=dict(lowest=states['t'].min(axis=0).round(3).tolist(),
                                         highest=states['t'].max(axis=0).round(3).tolist()),
                vapour_column_kg_m2=span(vapour), surface_pressure_pa=span(states['ps']),
                land_share_by_area=round(float(w[land].sum()), 4), gravity_m_s2=settings.gravity,
                co2_ppmv=settings.co2_ppmv, dry_air=dict(surface_pressure_pa=world.air.surface_pressure_pa,
                                                         mole_fractions=dict(world.air.fractions)),
                switches=dict(settings.switches, TH2OC=settings.th2oc, TPOFMT=settings.tpofmt,
                              IRTOPDAY=settings.top_day, IRTOPNIGHT=settings.top_night,
                              NLWCEXP=settings.correction_exponent))


def product(states: dict, half, settings: pl.Settings, world: lr.World, passed: dict, *, ground: str = 'own',
            source: dict | None = None, exponent: int = pl.FOURTH_POWER) -> dict:
    """The fit on a sample and its record: the calibration, `lwcorr.dat`, the errors before and the residuals after
    on the sample, on each held-out half and by band of latitude, the table's effect at the top, the state fitted
    on, the lay-out and the reference's identity. `passed` is `reference_pass`'s result on the same states;
    `source` names the run, its files' hashes and how the columns were chosen; `exponent` is the one a run is to
    apply the table with, under which every table here is fitted and every residual formed, and which the
    calibration states. `reference_range` is the pass's report of the columns against the gas tables' range, with
    the justification of a pass that held a bound's value."""
    half = np.asarray(half, float)
    exponent = pl.exponent_of(exponent)
    if np.unique(states['step']).size < 2:
        raise ValueError('a held-out half takes a sample of two records or snapshots or more, where this one holds '
                         f"{np.unique(states['step']).size}")
    plain = pl.clear_sky(states, half, settings, curved_air=False, correction=None)['plain']
    err, temps = errors(plain, passed['net']), temperatures(states)
    land, weight, lat = states['land'], states['weight'], states['latitude']
    table = fit(err, temps, land, weight, ground=ground, exponent=exponent)
    a = halves(states)
    table_a, table_b = (fit(err[sel], temps[sel], land[sel], weight[sel], ground=ground, exponent=exponent)
                        for sel in (a, ~a))
    left = residual(err, temps, land, table, ground=ground, exponent=exponent)
    added = applied(temps, land, table, exponent)
    text = table_text(table)
    w = weight / weight.sum()
    mean = lambda v, sel: round(float((v[sel] * w[sel]).sum() / w[sel].sum()), 3)            # noqa: E731
    groups = dict(all=np.ones(land.size, bool), land=land > 0.5, sea=land <= 0.5)
    sigma = pl.layers(half)[0]
    return dict(
        schema=SCHEMA, producer=producer(),
        what="the longwave correction by height for patch 09 of the lab's ExoPlaSim series (NLWCORR, lwcorr.dat), "
             'fitted on the columns of one run against the correlated-k model; W/m2 and K',
        calibration=dict(land=table['land'], sea=table['sea'], temperature_k=table['temperature_k'],
                         half_levels=[float(x) for x in half], exponent=exponent),
        lwcorr_dat=dict(text=text, sha256=hashlib.sha256(text.encode()).hexdigest()),
        order=[f'sigma {s:.3f}' for s in sigma] + ['ground', 'top (sum)'],
        form=dict(term='the weighted mean of the error over land or over sea divided by the weighted mean of '
                       f'(T / T_ref)^{exponent}; T_ref the weighted mean temperature of the layer or the surface',
                  exponent=exponent,
                  exponent_note=exponent_note(exponent),
                  error="the copy's flux converging in the layer less the reference's; at the ground the copy's net "
                        "flux less the reference's; the copy without the curved air's escape and without a correction",
                  ground=ground,
                  ground_note=("the ground takes its own term" if ground == 'own' else
                               "the ground's term is zero and its error joins the lowest layer's, their sum being the "
                               "copy's net flux at the lowest layer's top less the reference's, which the reference's "
                               "flux at the ground leaves untouched; the surface keeps lwr's own net flux"),
                  weights='the area of each column on the Gaussian grid'),
        layout=dict(name=passed['layout'], sublayers_a_layer=passed['sublayers'], top_pa=lr.TOP_PA,
                    top_sublayers=lr.TOP_SUBLAYERS, power_bound=lr.POWER_MAX,
                    surface='the emissivity of lwr, 1 on land and 0.98 on sea and sea ice'),
        reference=passed['identity'], reference_range=passed.get('range'),
        fitted_on=dict(source or {}, columns=int(land.size), over_land=int(groups['land'].sum()),
                       over_sea=int(groups['sea'].sum()), records=int(np.unique(states['step']).size),
                       rule=states.get('rule'), **envelope(states, half, settings, world)),
        error_before=dict(mean=means(with_top(err), land, weight, lat), rms_by_column=rms(with_top(err), land, weight)),
        residual=dict(what='the errors the table leaves, in the form fitted; the last entry is the net flux at the top',
                      mean=means(with_top(left), land, weight, lat), rms_by_column=rms(with_top(left), land, weight)),
        held_out=dict(what="the sample's records or snapshots in the order of their steps, alternately in half A and "
                           'half B; a table fitted on one half, its residual on the other',
                      records=dict(a=int(np.unique(states['step'][a]).size), b=int(np.unique(states['step'][~a]).size)),
                      table_from_half_a=table_a, table_from_half_b=table_b,
                      on_half_b_of_half_a_table=means(with_top(residual(err[~a], temps[~a], land[~a], table_a,
                                                                        ground=ground, exponent=exponent)),
                                                      land[~a], weight[~a], lat[~a]),
                      on_half_a_of_half_b_table=means(with_top(residual(err[a], temps[a], land[a], table_b,
                                                                        ground=ground, exponent=exponent)),
                                                      land[a], weight[a], lat[a])),
        at_the_top={name: dict(outgoing_copy=mean(-plain[:, 0], sel), outgoing_reference=mean(-passed['net'][:, 0], sel),
                               the_table_adds=mean(added.sum(axis=1), sel),
                               net_ground_copy=mean(plain[:, -1], sel), net_ground_reference=mean(passed['net'][:, -1], sel),
                               the_table_takes_from_the_ground=mean(added[:, -1], sel),
                               applied_by_layer_and_ground=[mean(added[:, k], sel) for k in range(added.shape[1])])
                    for name, sel in groups.items() if sel.any()},
        reference_pass=dict(seconds=round(passed['seconds'], 1), processes=passed['processes'],
                            seconds_a_column_a_process=round(passed['seconds_a_column_a_process'], 4)))


def write(made: dict, folder, name: str) -> dict:
    """The product as <name>.json and its table as <name>.dat in `folder`; returns their sha256."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = {}
    for suffix, text in (('.json', json.dumps(made, indent=1) + '\n'), ('.dat', made['lwcorr_dat']['text'])):
        (folder / f'{name}{suffix}').write_text(text)
        out[f'{name}{suffix}'] = hashlib.sha256(text.encode()).hexdigest()
    return out


def file_sha256(path) -> str:
    """A file's sha256, read in blocks."""
    digest = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 24), b''):
            digest.update(block)
    return digest.hexdigest()


def run_inputs(folder, files=()) -> dict:
    """The sha256 of a run folder's namelists and tables, and of the named files beside them."""
    folder = Path(folder)
    names = sorted(p.name for p in folder.iterdir() if p.name.endswith('_namelist') or p.name in ('lwcorr.dat', 'twilight.dat'))
    return {name: file_sha256(folder / name) for name in [*names, *files]}


def source_record(run, files, restarts, starts, columns: str, every: int) -> dict:
    """What a product states of the run it was fitted on: the folder's name, the output files and the restarts
    by name, the step each segment started at, how the columns were chosen, and the sha256 of the folder's
    namelists and tables, of each output file and of each restart."""
    run = Path(run)
    hashes = run_inputs(run, files)
    hashes.update({Path(r).name: file_sha256(r) for r in restarts})
    return dict(run=run.name, files=list(files), restarts=[Path(r).name for r in restarts], start_steps=list(starts),
                columns_chosen=columns, every=every, inputs_sha256=hashes)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Fit the longwave correction by height on a run's own columns.")
    parser.add_argument('run', help="the run folder, with its namelists and tables")
    kind = parser.add_mutually_exclusive_group(required=True)
    kind.add_argument('--snapshot', help="the snapshot file's name in the run folder")
    kind.add_argument('--records', nargs='+', help='mean-output files in the run folder, each with its restart given')
    parser.add_argument('--restart', nargs='+', required=True,
                        help='the restart each file started from, in the same order')
    parser.add_argument('--dry-pressure', type=float, required=True, help="the dry air's surface pressure, Pa")
    parser.add_argument('--oxygen', type=float, default=21227.0, help="oxygen's partial pressure, Pa")
    parser.add_argument('--out', required=True)
    parser.add_argument('--ground', choices=(*GROUND, 'both'), default='both')
    parser.add_argument('--exponent', type=int, choices=pl.EXPONENTS, default=pl.FOURTH_POWER,
                        help="the exponent of T / T_ref a run applies the table with (NLWCEXP, patch 27): 4, patch "
                             "09's form, where unstated; 0 holds the rows fixed")
    parser.add_argument('--columns', choices=('all', 'cloud_free'), default='all')
    parser.add_argument('--every', type=int, default=1)
    parser.add_argument('--within', type=int, default=None, help='steps a humidity may lie from its step')
    parser.add_argument('--processes', type=int, default=1)
    parser.add_argument('--tables', help="the gas tables' product, its folder in the lab's store (products/gas-tables/"
                                         "KEY); the reference tool's own cache where omitted")
    parser.add_argument('--beyond-range', choices=gt.POLICIES, default='refuse',
                        help="a column with a sublayer beyond the tables' range: refused, or the bound's value held "
                             'and reported, with --justification')
    parser.add_argument('--justification', help="why the pass holds a bound's value, kept in the product")
    args = parser.parse_args(argv)
    run = Path(args.run)
    files = [args.snapshot] if args.snapshot else args.records
    if len(args.restart) != len(files):
        parser.error('each file takes the restart it started from')
    half = ls.half_levels(run, run / files[0])
    settings = pl.Settings.from_run(run, half.size)
    starts = [ls.start_step(Path(r)) for r in args.restart]
    if args.snapshot:
        states = ls.snapshot_states(run, settings=settings, start_step=starts[0], snapshot=args.snapshot,
                                    within=0 if args.within is None else args.within)
    else:
        states = join([ls.record_states(run / f, run, settings=settings, start_step=s,
                                        within=1 if args.within is None else args.within)
                       for f, s in zip(files, starts)])
    states = subset(states, select(states, args.columns, args.every))
    world = lr.World(gravity=settings.gravity, air=lr.td.earthlike_air(args.dry_pressure, settings.co2_ppmv, args.oxygen))
    passed = reference_pass(states, half, world, settings, processes=args.processes, tables=args.tables,
                            beyond=args.beyond_range, justification=args.justification)
    if (passed.get('range') or {}).get('columns_outside'):
        print('held beyond the range:', gt.describe(passed['range']))
    source = source_record(run, files, args.restart, starts, args.columns, args.every)
    for ground in (GROUND if args.ground == 'both' else (args.ground,)):
        made = product(states, half, settings, world, passed, ground=ground, source=source, exponent=args.exponent)
        name = f'lwcorr_{ground}' if args.exponent == pl.FOURTH_POWER else f'lwcorr_{ground}_n{args.exponent}'
        print(ground, write(made, args.out, name))
        print(' land', made['calibration']['land'])
        print(' sea ', made['calibration']['sea'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
