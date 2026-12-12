"""Layer production, mask-weighted retention and the optical control file."""
import numpy as np
import pytest

from worldlab.cloud_particles import ParticleTable
from worldlab.cloud_water import Retention, parcel_loss


def test_saturated_loss_and_vapour_limit():
    t, p, dp, rd = 280., 70000., 1000., 288.
    es = 611.2*np.exp(2.5e6/461.5*(1./273.16-1./t))
    qs = (rd/461.5)*es/(p-(1.-rd/461.5)*es)
    x = parcel_loss(t, [0., qs/2., qs, 1.5*qs], p, dp, rd)
    np.testing.assert_allclose(x, x[2]*np.array([0., .5, 1., 1.]))
    np.testing.assert_allclose(parcel_loss(t, qs, p, 2.*dp, rd), 2.*x[2])
    assert 0. < x[2] < qs


def test_measured_area_and_omitted_clear_bins():
    # One bin, 20 g/m² available over one quarter and 5 g/m² over one half.
    table = Retention.fit(250., [.6, .6, 0.], [20., 5., 100.], [.25, .50, 1.], [1., 2., 90.])
    np.testing.assert_allclose(table.predict(250., [.6, 0.], 25.), [10., 0.])
    # For a cloud missed at the layer midpoint, supply its measured occurrence separately.
    np.testing.assert_allclose(table.predict(250., [.6, 0.], 25., extend_clear=True), [10., 10.])
    capped = Retention.fit(250., .6, 20., .25, 12.)
    assert capped.predict(250., .6, 25.) == 25.
    with pytest.raises(ValueError):
        Retention.fit(230., .3, 20., [0., 1.], [5., 20.])
    with pytest.raises(ValueError):
        Retention.fit(230., 0., 0., 0., 0.)


def test_interpolation_bounds_and_control():
    f = np.zeros((32, 6))
    f[0, 0], f[-1, -1] = 1., .5
    table = Retention(f)
    np.testing.assert_allclose(table.predict([155., 162.5, 320.], [.1, .1, 1.], 1.), [.5, .25, .5])
    with pytest.raises(ValueError):
        Retention(f.T)
    with pytest.raises(ValueError):
        Retention(f + .1)
    with pytest.raises(ValueError):
        table.predict(250., np.nan, 1.)
    for p in (0., -1., np.inf):
        with pytest.raises(ValueError):
            parcel_loss(230., .01, p, 100., 288.)
    moments = np.broadcast_to([.25, .25, .5, .01, .005], (31, 23, 5))
    for mode in (1, 2):
        rows = table.control(ParticleTable(moments), diagnose=mode == 2).splitlines()
        assert rows[0] == f'1 {mode}' and len(rows) == 1+32+31*23
        np.testing.assert_array_equal(np.loadtxt(rows[1:33]), f)
        np.testing.assert_allclose(np.loadtxt(rows[33:]), np.tile([.75, .015], (713, 1)))
    with pytest.raises(ValueError):
        table.control(ParticleTable(np.zeros_like(moments)), diagnose=True)
