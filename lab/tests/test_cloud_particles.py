"""Cloud moments, phase and the held-out atmospheric input to the column calculation."""
import numpy as np
import pytest

from worldlab.cloud_particles import ParticleTable, CloudAnalogues


def test_species_mass_and_area():
    # Two identical thermodynamic states, different condensate fractions, masks and radii.
    fit = ParticleTable.fit([245., 245.], [100., 100.], [1., .5], [[0., 2., 2.], [2., 2., 0.]],
                            [[20., 100.], [40., 80.]])
    result = fit.predict([245., 245.], 100., [6., 0.])
    np.testing.assert_allclose(result.paths, [[1., 3., 2.], [0., 0., 0.]])
    np.testing.assert_allclose(result.areas, [[.125, .02], [0., 0.]])
    np.testing.assert_allclose(result.fraction, [5./6., 0.])
    np.testing.assert_allclose(result.radius, [5./.145, 0.])
    result = fit.predict(245., 100., 4., frozen_share=.75)
    np.testing.assert_allclose(result.paths, [1., 1.8, 1.2])
    np.testing.assert_allclose(result.areas, [.075, .012])


def test_extremes_and_bad_samples():
    fit = ParticleTable.fit([200., 270.], 100., 1., [[0., .4, .6], [.9, 0., .1]],
                            [[12., 100.], [30., 130.]])
    for t, p in [(140., .001), (265., 9.), (330., 101.)]:
        pred = fit.predict(t, 100., p)
        assert np.all(pred.paths >= 0.) and np.all(pred.areas >= 0.)
        assert 12.-1.e-8 <= pred.radius <= 130.+1.e-8
        np.testing.assert_allclose(pred.paths.sum(), p)
    assert fit.predict(200., 100., 1.).fraction > fit.predict(270., 100., 1.).fraction
    for x in (np.nan, -1, np.inf):
        with pytest.raises(ValueError):
            fit.predict(245., 100., x)
    with pytest.raises(ValueError):
        fit.predict(245., 0., 2.)
    with pytest.raises(ValueError):
        fit.predict(245., 100., 2., frozen_share=1.01)
    with pytest.raises(ValueError):
        ParticleTable.fit([200.], 100., 0., [[1., 0., 0.]], [[40., 125.]])
    with pytest.raises(ValueError):
        ParticleTable.fit([200.], 100., 1., [[0., 1., 0.]], [[0., 125.]])


def test_analogue_water_is_per_cloudy_area():
    t = np.array([[210., 260.], [215., 263.]])
    q = np.array([[.001, .01], [.002, .012]])
    cover = np.array([[.25, 0.], [.75, 0.]])
    path = np.array([[.5, 0.], [1.5, 0.]])
    atlas = CloudAnalogues(t, q, cover, path)
    c, p = atlas.predict(t, q, neighbours=2)
    np.testing.assert_allclose(c, [[.5, 0.], [.5, 0.]])
    np.testing.assert_allclose(p, [[2., 0.], [2., 0.]])
    np.testing.assert_allclose(atlas.predict(t, q, neighbours=1)[0], cover)
    with pytest.raises(ValueError):
        atlas.predict(t, q, neighbours=3)
