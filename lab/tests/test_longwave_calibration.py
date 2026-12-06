"""The longwave fit's product against the lab's writer (python/climate/gcm/longwave_fit.py; worldlab.exoplasim):
the product's calibration is what `Longwave` takes, the writer's `longwave_table` returns the product's `lwcorr.dat`
byte for byte, and the writer reads the rows on the half levels the product states and on no others."""
import numpy as np
import pytest

from climate.gcm import levels as sets
from climate.gcm import longwave_fit as lf
from worldlab import exoplasim as ex
from worldlab.spec import SpecError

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
