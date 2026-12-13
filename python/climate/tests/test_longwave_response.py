"""Tests of the parts of a change of the clear sky's outgoing infrared (climate/gcm/longwave_response.py): PlaSim's
saturation humidity by hand, the relative humidity, the mixed columns and what each swap keeps, the sample that takes
each cell once, the pairing, the two-sided split and the parts taken one at a time on functions whose parts are
known, the lapse of an adiabat, and each refusal."""
import math

import numpy as np
import pytest

from climate.gcm import longwave_response as lrs
from climate.gcm import plasim_longwave as pl

GAS = 288.38                                                  # the Open Moon's air, J/kg/K
HALF = np.array([0.2, 0.5, 0.8, 1.0])
SIGMA = pl.layers(HALF)[0]
NLAT, NLON = 4, 8


def state(records, t_top: float, moisture: float, seed: int) -> dict:
    """A sample of every cell of a small grid in each of `records`, as longwave_state.record_states lays it out:
    temperatures that fall upward from a surface near 300 K, and humidities at a share of saturation that varies by
    column and level."""
    rng = np.random.default_rng(seed)
    count = len(records) * NLAT * NLON
    ts = 295.0 + 10.0 * rng.random(count)
    t = ts[:, None] - (ts[:, None] - t_top) * (1.0 - SIGMA[None, :]) + rng.normal(0.0, 1.0, (count, SIGMA.size))
    ps = 120000.0 + 2000.0 * rng.random(count)
    share = moisture * (0.2 + 0.7 * rng.random((count, SIGMA.size)))
    q = share * lrs.saturation_humidity(t, ps[:, None] * SIGMA[None, :], GAS)
    row = np.tile(np.repeat(np.arange(NLAT), NLON), len(records))
    lon = np.tile(np.tile(np.arange(NLON), NLAT), len(records))
    return dict(t=t, ts=ts, ps=ps, q=q, land=(row % 2).astype(float), row=row, longitude_index=lon,
                record=np.repeat(np.asarray(records), NLAT * NLON), grid=(NLAT, NLON), clear_top=-ts, clear_ground=ts,
                weight=np.full(count, 1.0 / (NLAT * NLON)), share=share)


FIRST, SECOND = state([2, 5, 9], 210.0, 1.0, 1), state([2, 5, 9], 195.0, 0.7, 2)


def test_the_saturation_humidity_is_mkclouds_by_hand():
    rdbrv = GAS / 461.51
    plain = rdbrv * 610.78 * math.exp(17.2693882 * (290.0 - 273.16) / (290.0 - 35.86)) / 90000.0
    by_hand = plain / (1.0 - (1.0 / rdbrv - 1.0) * plain)
    assert lrs.saturation_humidity(290.0, 90000.0, GAS) == pytest.approx(by_hand, rel=1e-14)
    # at PlaSim's melting point, Earth's air and 1,000 hPa: 0.621958 x 610.78 / 1e5 = 0.00379880, over 0.997691
    assert lrs.saturation_humidity(273.16, 100000.0, 287.04) == pytest.approx(0.0038076, rel=1e-5)
    # where the vapour pressure passes the air's own, the plain value is held at rdbrv and the humidity reads 1
    assert lrs.saturation_humidity(380.0, 1000.0, GAS) == pytest.approx(1.0, rel=1e-14)
    with pytest.raises(ValueError, match='temperatures above 35.86 K'):
        lrs.saturation_humidity(30.0, 1000.0, GAS)


def test_the_relative_humidity_returns_the_share_a_state_was_built_with():
    assert np.allclose(lrs.relative_humidity(FIRST, HALF, GAS), FIRST['share'], rtol=1e-13)
    with pytest.raises(ValueError, match='where the level set holds 3 levels'):
        lrs.relative_humidity(FIRST, HALF[1:], GAS)


def test_a_column_with_nothing_swapped_is_the_first_to_the_bit_and_with_all_swapped_the_second():
    same = lrs.mixed(FIRST, SECOND, HALF, GAS)
    assert all(np.array_equal(same[k], FIRST[k]) for k in ('t', 'ts', 'ps', 'q'))
    assert 'clear_top' not in same and 'clear_ground' not in same and same['record'] is FIRST['record']
    other = lrs.mixed(FIRST, SECOND, HALF, GAS, surface=True, temperature=range(4), pressure=True, humidity=range(4))
    assert all(np.array_equal(other[k], SECOND[k]) for k in ('t', 'ts', 'ps'))
    assert np.allclose(other['q'], SECOND['q'], rtol=1e-13)


def test_a_swapped_temperature_keeps_the_layers_relative_humidity_and_the_other_layers_humidity():
    warm = lrs.mixed(FIRST, SECOND, HALF, GAS, temperature=[1])
    rest = [0, 2, 3]
    assert np.array_equal(warm['t'][:, 1], SECOND['t'][:, 1])
    assert np.array_equal(warm['t'][:, rest], FIRST['t'][:, rest])
    assert np.array_equal(warm['q'][:, rest], FIRST['q'][:, rest])
    assert np.allclose(lrs.relative_humidity(warm, HALF, GAS), FIRST['share'], rtol=1e-13)
    assert not np.allclose(warm['q'][:, 1], FIRST['q'][:, 1], rtol=1e-3)
    ground = lrs.mixed(FIRST, SECOND, HALF, GAS, surface=True)
    assert np.array_equal(ground['ts'], SECOND['ts']) and np.array_equal(ground['q'], FIRST['q'])


def test_a_swapped_relative_humidity_keeps_the_temperature():
    moist = lrs.mixed(FIRST, SECOND, HALF, GAS, humidity=[0, 3])
    assert np.array_equal(moist['t'], FIRST['t']) and np.array_equal(moist['ps'], FIRST['ps'])
    found = lrs.relative_humidity(moist, HALF, GAS)
    assert np.allclose(found[:, [0, 3]], SECOND['share'][:, [0, 3]], rtol=1e-13)
    assert np.array_equal(moist['q'][:, [1, 2]], FIRST['q'][:, [1, 2]])


def test_a_swapped_surface_pressure_keeps_every_layers_relative_humidity():
    pressed = lrs.mixed(FIRST, SECOND, HALF, GAS, pressure=True)
    assert np.array_equal(pressed['ps'], SECOND['ps']) and np.array_equal(pressed['t'], FIRST['t'])
    assert np.allclose(lrs.relative_humidity(pressed, HALF, GAS), FIRST['share'], rtol=1e-13)


def test_a_dry_layer_stays_dry_under_every_swap():
    dry = dict(FIRST, q=FIRST['q'].copy())
    dry['q'][:, 0] = 0.0
    assert np.all(lrs.mixed(dry, SECOND, HALF, GAS, temperature=range(4), pressure=True)['q'][:, 0] == 0.0)


def test_layers_outside_the_set_and_unpaired_samples_are_refused():
    with pytest.raises(ValueError, match='names \\[4\\]'):
        lrs.mixed(FIRST, SECOND, HALF, GAS, temperature=[4])
    with pytest.raises(ValueError, match='differ in `record`'):
        lrs.mixed(FIRST, dict(SECOND, record=SECOND['record'] + 1), HALF, GAS)
    with pytest.raises(ValueError, match='lack `row`'):
        lrs.paired({k: v for k, v in FIRST.items() if k != 'row'}, SECOND)
    assert lrs.paired(FIRST, SECOND) is None


def test_the_sample_takes_each_cell_once_over_its_records():
    keep = lrs.cells_once(FIRST, [2, 5, 9])
    cell = FIRST['row'][keep] * NLON + FIRST['longitude_index'][keep]
    assert keep.sum() == NLAT * NLON and np.array_equal(np.sort(cell), np.arange(NLAT * NLON))
    assert np.array_equal(cell % 3, np.searchsorted([2, 5, 9], FIRST['record'][keep]))
    assert FIRST['weight'][keep].sum() == pytest.approx(1.0)
    assert np.array_equal(keep, lrs.cells_once(SECOND, [2, 5, 9]))
    one = lrs.cells_once(FIRST, [5])
    assert np.array_equal(one, FIRST['record'] == 5)
    with pytest.raises(ValueError, match='hold no record 7'):
        lrs.cells_once(FIRST, [2, 7])
    with pytest.raises(ValueError, match='each once'):
        lrs.cells_once(FIRST, [2, 2])


def test_the_two_sided_split_sums_to_the_change_and_returns_the_parts_of_a_sum():
    f = lambda t, h: 3.0 * t + 5.0 * h                           # noqa: E731
    a, b = lrs.two_sided(f(1.0, 2.0), f(4.0, 6.0), f(4.0, 2.0), f(1.0, 6.0))
    assert (a, b) == pytest.approx((9.0, 20.0))
    g = lambda t, h: t * h                                       # noqa: E731
    a, b = lrs.two_sided(g(1.0, 2.0), g(4.0, 6.0), g(4.0, 2.0), g(1.0, 6.0))
    assert a + b == pytest.approx(g(4.0, 6.0) - g(1.0, 2.0))
    assert a == pytest.approx(0.5 * (3.0 * 2.0 + 3.0 * 6.0)) and b == pytest.approx(0.5 * (4.0 * 1.0 + 4.0 * 4.0))


def test_parts_taken_alone_leave_the_interaction():
    g = lambda x, y, z: x + 2.0 * y + x * z                      # noqa: E731
    each = dict(x=g(3.0, 1.0, 1.0), y=g(1.0, 4.0, 1.0), z=g(1.0, 1.0, 5.0))
    found = lrs.alone(g(1.0, 1.0, 1.0), each, g(3.0, 4.0, 5.0))
    assert found == pytest.approx(dict(x=4.0, y=6.0, z=4.0, interaction=8.0))
    assert sum(found.values()) == pytest.approx(g(3.0, 4.0, 5.0) - g(1.0, 1.0, 1.0))


def test_the_lapse_of_a_dry_adiabat_is_kappa_and_the_stable_air_is_found_from_the_top():
    adiabat = dict(t=300.0 * SIGMA[None, :] ** lrs.KAPPA * np.ones((2, 1)))
    assert np.allclose(lrs.lapse(adiabat, HALF), lrs.KAPPA)
    assert np.array_equal(lrs.first_stable_interval(adiabat, HALF), [-1, -1])
    t = adiabat['t'].copy()
    t[0, 0] = t[0, 1] * (SIGMA[0] / SIGMA[1]) ** 0.05          # one column's highest interval nearly isothermal
    t[1, :2] = t[1, 2]                                         # the other's two highest intervals isothermal
    assert np.array_equal(lrs.first_stable_interval(dict(t=t), HALF), [0, 1])
    with pytest.raises(ValueError, match='where the level set holds 3 levels'):
        lrs.lapse(adiabat, HALF[1:])
