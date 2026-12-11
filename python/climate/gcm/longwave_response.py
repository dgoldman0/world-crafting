"""The parts of a change of the clear sky's outgoing infrared between two states of a run.

    from climate.gcm import longwave_fit as lf, longwave_response as lrs
    keep = lrs.cells_once(year_1, range(3, 119, 7))                  # each cell of the grid once, over 17 records
    first, second = lf.subset(year_1, keep), lf.subset(year_10, lrs.cells_once(year_10, range(3, 119, 7)))
    lrs.paired(first, second)                                        # the same cells in the same records
    warm = lrs.mixed(first, second, half, gas_constant, surface=True, temperature=range(15), pressure=True)
    moist = lrs.mixed(first, second, half, gas_constant, humidity=range(15))
    lrs.two_sided(f(first), f(second), f(warm), f(moist))            # the temperature's part and the humidity's

Two states of a run (longwave_state.py), a first and a second, differ in their surface temperature, in each layer's
temperature, in the surface pressure and in each layer's humidity. Passed through a radiation code, the off-line
copy of lwr or the reference, each gives an outgoing infrared, and the change between them is divided here among
those differences by columns that take named parts from one state and the rest from the other.

The humidity is carried as relative humidity. `relative_humidity` is the humidity over PlaSim's saturation value at
the layer's own temperature and pressure, over liquid at every temperature, as mkclouds reckons it (rainmod.f90 of
ExoPlaSim 3.4.2; defect log B20). In a mixed column a layer whose temperature or pressure comes from the other state
keeps its relative humidity, so its humidity follows the saturation value, and a layer whose relative humidity comes
from the other state keeps its temperature. A layer in which nothing is swapped keeps its humidity to the bit.

The two states are samples of the same cells at the same records of two years (`cells_once`, `paired`), so a mixed
column joins one year's weather with another's at one place and time of year. That loosens the tie between a
column's temperature and its humidity; `two_sided` forms a part from both ends and halves it, which keeps the two
parts' sum equal to the whole change, and `alone` states what parts taken one at a time leave of the whole.

The lab's own module, written on 2026-12-10 for the reading of lab/validation/clear_sky_response.json.
"""
from __future__ import annotations

import numpy as np

from climate.gcm import plasim_longwave as pl

RA1, RA2, RA4, TMELT = 610.78, 17.2693882, 35.86, 273.16      # PlaSim's saturation pressure over liquid, Pa and K
RV = 461.51                                                   # the gas constant of water vapour, J/kg/K
KAPPA = 0.286                                                 # PlaSim's AKAP, the dry adiabat's d ln T / d ln p
DROPPED = ('clear_top', 'clear_ground', 'cloud_most', 'vapour_column')      # a state's fields that a mixed column lacks


def saturation_humidity(t, p, gas_constant: float) -> np.ndarray:
    """The saturation humidity as mkclouds forms it, kg/kg: rdbrv e_s / p with e_s over liquid at every temperature,
    held at or below rdbrv = R / R_v, then divided by 1 - (1 / rdbrv - 1) of itself."""
    t, p = np.asarray(t, float), np.asarray(p, float)
    if not (np.all(t > RA4) and np.all(p > 0.0)):
        raise ValueError(f'the saturation formula takes temperatures above {RA4} K and pressures above 0 Pa')
    rdbrv = gas_constant / RV
    plain = np.minimum(rdbrv * RA1 * np.exp(RA2 * (t - TMELT) / (t - RA4)) / p, rdbrv)
    return plain / (1.0 - (1.0 / rdbrv - 1.0) * plain)


def _pressure(states: dict, half_levels) -> np.ndarray:
    """Each layer's pressure, (columns, levels): the full level's sigma times the surface pressure."""
    sigma = pl.layers(half_levels)[0]
    t = np.asarray(states['t'], float)
    if t.ndim != 2 or t.shape[1] != sigma.size:
        raise ValueError(f'the states hold {t.shape} temperatures, where the level set holds {sigma.size} levels')
    return np.asarray(states['ps'], float)[:, None] * sigma[None, :]


def relative_humidity(states: dict, half_levels, gas_constant: float) -> np.ndarray:
    """Each layer's relative humidity, (columns, levels): its humidity over `saturation_humidity` at its own
    temperature and pressure."""
    saturation = saturation_humidity(states['t'], _pressure(states, half_levels), gas_constant)
    return np.asarray(states['q'], float) / saturation


def _levels(chosen, count: int, what: str) -> np.ndarray:
    levels = np.unique(np.asarray(list(chosen), int))
    if levels.size and (levels[0] < 0 or levels[-1] >= count):
        raise ValueError(f"the {what} is swapped on layers from 0, the top, to {count - 1}, where it names "
                         f"{levels.tolist()}")
    return levels


def paired(first: dict, second: dict) -> None:
    """Refuses two samples that differ in their cells or their records: a mixed column joins the two states of one
    cell at one record."""
    for key in ('record', 'row', 'longitude_index', 'land'):
        if key not in first or key not in second:
            raise ValueError(f"the states lack `{key}`, by which two samples are paired")
        if np.shape(first[key]) != np.shape(second[key]) or not np.array_equal(first[key], second[key]):
            raise ValueError(f'the two samples differ in `{key}`, where a mixed column takes one cell at one record '
                             'from both')


def mixed(first: dict, second: dict, half_levels, gas_constant: float, *, surface: bool = False, temperature=(),
          pressure: bool = False, humidity=()) -> dict:
    """The first state's columns with named parts from the second's: the surface temperature (`surface`), the
    temperature of the layers `temperature` (indices from 0, the top), the surface pressure (`pressure`) and the
    relative humidity of the layers `humidity`. Each layer's humidity is its relative humidity, the first's or the
    second's, times the saturation value at the column's new temperature and pressure; a layer with nothing
    swapped keeps the first's humidity as it is. The run's own clear-sky fluxes, which belong to no mixed column,
    are left out."""
    paired(first, second)
    count = np.asarray(first['t']).shape[1]
    warm, moist = _levels(temperature, count, 'temperature'), _levels(humidity, count, 'relative humidity')
    out = {k: v for k, v in first.items() if k not in DROPPED}
    t = np.array(first['t'], float)
    t[:, warm] = np.asarray(second['t'], float)[:, warm]
    out['t'] = t
    out['ts'] = np.array(second['ts'] if surface else first['ts'], float)
    out['ps'] = np.array(second['ps'] if pressure else first['ps'], float)
    relative = relative_humidity(first, half_levels, gas_constant)
    relative[:, moist] = relative_humidity(second, half_levels, gas_constant)[:, moist]
    changed = np.arange(count) if pressure else np.union1d(warm, moist)
    q = np.array(first['q'], float)
    if changed.size:
        q[:, changed] = (relative * saturation_humidity(t, _pressure(out, half_levels), gas_constant))[:, changed]
    out['q'] = q
    return out


def cells_once(states: dict, records) -> np.ndarray:
    """The columns of a sample that takes each cell of the grid once over the named records: in the j-th record
    named, the cells whose index, by row from the north and then by longitude, leaves the remainder j on division
    by the count of records. `records` are indices as `longwave_state.record_states` gives them in `record`."""
    records = [int(r) for r in records]
    if not records or len(set(records)) != len(records):
        raise ValueError('the sample names one record or more, each once')
    nlat, nlon = states['grid']
    cell = np.asarray(states['row']) * nlon + np.asarray(states['longitude_index'])
    record = np.asarray(states['record'])
    keep = np.zeros(record.size, bool)
    for j, r in enumerate(records):
        here = record == r
        if not here.any():
            raise ValueError(f'the states hold no record {r}, which the sample names')
        keep |= here & (cell % len(records) == j)
    if int(keep.sum()) != nlat * nlon:
        raise ValueError(f'the sample holds {int(keep.sum())} columns, where the grid holds {nlat * nlon} cells')
    return keep


def two_sided(first: float, second: float, first_with_a: float, first_with_b: float) -> tuple[float, float]:
    """The change from `first` to `second` divided between two parts a and b that together make the whole
    difference of the states: `first_with_a` is the first state with a from the second, and `first_with_b` the
    first with b from the second, which is the second with a from the first. Each part is the mean of its effect
    from the first state's side and from the second's, and the two sum to `second - first`."""
    a = 0.5 * ((first_with_a - first) + (second - first_with_b))
    b = 0.5 * ((first_with_b - first) + (second - first_with_a))
    return a, b


def alone(first: float, with_each: dict, with_all: float) -> dict:
    """Parts taken one at a time from the first state: each `with_each` value less `first`, and `interaction`,
    what their sum leaves of `with_all - first`, the change with every named part swapped together."""
    parts = {name: value - first for name, value in with_each.items()}
    return dict(parts, interaction=(with_all - first) - sum(parts.values()))


def lapse(states: dict, half_levels) -> np.ndarray:
    """d ln T / d ln p between adjacent full levels, (columns, levels - 1), the highest interval first; a dry
    adiabat gives `KAPPA`."""
    sigma = pl.layers(half_levels)[0]
    t = np.asarray(states['t'], float)
    if t.ndim != 2 or t.shape[1] != sigma.size:
        raise ValueError(f'the states hold {t.shape} temperatures, where the level set holds {sigma.size} levels')
    return np.diff(np.log(t), axis=1) / np.diff(np.log(sigma))[None, :]


def first_stable_interval(states: dict, half_levels, bound: float = 0.5 * KAPPA) -> np.ndarray:
    """For each column, the lowest interval between full levels, counted from 0 at the highest, from which the lapse
    stays below `bound` up to the top; -1 where the highest interval's lapse reaches the bound, so that the levels
    hold no such air."""
    stable = lapse(states, half_levels) < bound
    upward = np.cumprod(stable, axis=1)                       # 1 while every interval from the top down is stable
    return upward.sum(axis=1) - 1
