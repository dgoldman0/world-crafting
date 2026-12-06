"""The longwave fit's product against the lab's writer (python/climate/gcm/longwave_fit.py; worldlab.exoplasim):
the product's calibration is what `Longwave` takes, its exponent among its fields, the writer's `longwave_table`
returns the product's `lwcorr.dat` byte for byte, and the writer reads the rows on the half levels the product
states and on no others. The fit under rows held fixed is set beside the reading of the correction's form on
three lunar states (lab/validation/longwave_correction_form.json)."""
import json

import numpy as np
import pytest

from climate.gcm import levels as sets
from climate.gcm import longwave_fit as lf
from climate.gcm import plasim_longwave as pl
from worldlab import exoplasim as ex
from worldlab.spec import LAB, SpecError

LEVELS = 15
HALF = [0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666, 0.9883, 1.0]
TABLE = dict(land=[round(0.37 * k - 2.0, 4) for k in range(LEVELS + 1)],
             sea=[round(-0.91 * k + 5.0, 4) for k in range(LEVELS + 1)],
             temperature_k=[round(165.0 + 9.123 * k, 3) for k in range(LEVELS + 1)])


def test_the_writer_returns_the_products_table_byte_for_byte():
    calibration = dict(TABLE, half_levels=HALF)
    longwave = ex.Longwave(**calibration)
    assert ex.longwave_table(longwave, LEVELS) == lf.table_text(TABLE)
    assert lf.table_text(TABLE).splitlines()[1].split()[0] == '5.000000e+00'


def test_the_calibrations_exponent_is_the_writers_and_leaves_the_table_as_it_is():
    """A product's calibration states the exponent its table was fitted with, which `Longwave` takes as a field: 4
    where a calibration made before patch 27 states none. The writer and the fit tool hold the same range, and the
    table's three rows are the same text under every exponent."""
    assert ex.Longwave(**dict(TABLE, half_levels=HALF)).exponent == 4 == pl.FOURTH_POWER == ex.LONGWAVE_FOURTH_POWER
    assert ex.LONGWAVE_EXPONENTS == pl.EXPONENTS
    for exponent in pl.EXPONENTS:
        longwave = ex.Longwave(**dict(TABLE, half_levels=HALF, exponent=exponent))
        assert longwave.exponent == exponent and ex.longwave_table(longwave, LEVELS) == lf.table_text(TABLE)
    with pytest.raises(SpecError, match='an integer from 0 to 4'):
        ex.Longwave(**dict(TABLE, half_levels=HALF, exponent=5))


def test_rows_held_fixed_leave_the_form_readings_residuals_of_the_warmest_states_table():
    """Section 25 of lab/design/gap_series.md, by its record: the rows fitted on the 305.2 K state and held fixed
    leave 1.509 W/m2 over land and 1.752 W/m2 over sea at the top of the 300.2 K state. Under the exponent 0 a row
    is the mean error of its state and adds the same at every temperature, so the fit and the residual follow from
    the two states' mean errors alone, which the record states to three places; here the tool forms both on
    columns that hold those means with temperatures and errors scattered about them. Under the exponent 4 the
    record's 5.962 and 6.280 W/m2 depend on each column's temperatures, which the record leaves on the compute
    machine (lab/validation/longwave_exponent_patch.json holds the tool's return of them there)."""
    form = json.loads((LAB / 'validation' / 'longwave_correction_form.json').read_text())
    pair = form['forms']['by_exponent']['0']['by_pair']['base on held']
    assert (pair['at_the_top']['land'], pair['at_the_top']['sea']) == (1.509, 1.752)
    rng = np.random.default_rng(25)

    def columns(state, count=600):
        recorded = form['states']['by_state'][state]
        land = (np.arange(count) % 5 < 3).astype(float)
        weight = 0.5 + rng.random(count)
        mean_t = np.array(recorded['layer_temperature_k'] + [recorded['surface_temperature_k']['mean']])
        temps = mean_t[None, :] + 9.0 * rng.standard_normal((count, LEVELS + 1))
        err = 5.0 * rng.standard_normal((count, LEVELS + 1))
        for name, sel in (('land', land > 0.5), ('sea', land <= 0.5)):
            mean = (weight[sel, None] * err[sel]).sum(axis=0) / weight[sel].sum()
            err[sel] += np.array(recorded['error_of_the_scheme_w_m2'][name][:LEVELS + 1]) - mean
        return err, temps, land, weight

    base, held = columns('base'), columns('held')
    table = lf.fit(*base, ground='lowest', exponent=0)
    for name in ('land', 'sea'):
        rows = form['states']['by_state']['base']['error_of_the_scheme_w_m2'][name][:LEVELS + 1]
        assert np.allclose(table[name], rows, rtol=0.0, atol=1e-4)
    err, temps, land, weight = held
    left = lf.means(lf.with_top(lf.residual(err, temps, land, table, ground='lowest', exponent=0)), land, weight,
                    np.zeros(land.size))
    # The record states each mean to three places, half a unit of the third on each state's error and on the
    # residual: 0.0015 W/m2 in a layer, and 0.0155 W/m2 at the top, the sum of the fifteen layers' means.
    for name in ('land', 'sea'):
        assert np.allclose(left[name][:-1], pair['by_layer'][name][:-1], rtol=0.0, atol=0.0016)
        assert abs(left[name][-1] - pair['at_the_top'][name]) <= 0.0155
    # scaled with the fourth power, the same rows leave another residual on these columns
    fourth = lf.means(lf.with_top(lf.residual(err, temps, land, table, ground='lowest')), land, weight,
                      np.zeros(land.size))
    assert abs(fourth['land'][-1] - left['land'][-1]) > 0.1


def test_the_writer_reads_the_rows_on_the_half_levels_the_product_states():
    longwave = ex.Longwave(**dict(TABLE, half_levels=HALF))
    own = dict(basis='generated', half_levels=tuple(HALF), count=LEVELS)
    ex.laid_on(longwave.half_levels, own, "the longwave correction's rows")
    other = dict(own, half_levels=tuple(HALF[:6] + [0.74] + HALF[7:]))
    with pytest.raises(SpecError, match="other half levels than the run's"):
        ex.laid_on(longwave.half_levels, other, "the longwave correction's rows")


def test_a_table_on_the_released_levels_states_them_in_the_models_doubles():
    released = sets.plasim_half(10)
    table = {k: v[:11] for k, v in TABLE.items()}
    longwave = ex.Longwave(**dict(table, half_levels=[float(x) for x in released]))
    ex.laid_on(longwave.half_levels, dict(basis='released', half_levels=tuple(float(x) for x in released), count=10),
               "the longwave correction's rows")
    assert ex.longwave_table(longwave, 10) == lf.table_text(table)
    with pytest.raises(SpecError, match='10 layers and the ground'):
        ex.longwave_table(ex.Longwave(**dict(TABLE, half_levels=HALF)), 10)
    assert np.isclose(released[-1], 1.0)
