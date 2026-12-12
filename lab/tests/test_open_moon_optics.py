"""Reference values for phase, size and the two radius limits."""
import numpy as np
import pytest

from worldlab.open_moon_optics import frozen_fraction, ice_radius_um


def test_frozen_fractions_and_size_bounds():
    np.testing.assert_allclose(frozen_fraction([200., 250.16, 261.66, 273.16, 290.]),
                               [1., 1., .75, 0., 0.], atol=1.e-14)
    np.testing.assert_allclose(ice_radius_um(233.15, [0., .01, 1., 100.]),
                               [13., 36.6851447615502, .838167*.8151*(45.8966+.7957*150), 130.])
    with pytest.raises(ValueError):
        ice_radius_um(230., -1.)
    with pytest.raises(ValueError):
        frozen_fraction(np.nan)
