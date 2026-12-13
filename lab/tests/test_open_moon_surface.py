"""Spectral means, vegetation and the two prescribed surface maps."""
from pathlib import Path

import numpy as np
import pytest

from worldlab import open_moon_surface as land


def test_both_intervals_share_the_band_edge():
    with pytest.raises(ValueError):
        land.spectrum_bands([], [])
    assert np.allclose(land.spectrum_bands([.4, .75, 2.], [.3]*3), .3)
    bands = land.spectrum_bands([.4, .75, 1.], [0., 0., 1.])
    assert bands[0] == 0. and 0 < bands[1] < 1.
    with pytest.raises(ValueError):
        land.spectrum_bands([.4, .76, 1.], [.4]*3)


def test_pinned_earth_analogues():
    source = Path(__file__).resolve().parents[2] / 'upstream/exoplasim-3.4.2.tar.gz'
    if not source.is_file():
        pytest.skip('Missing ExoPlaSim archive')
    bands = land.sample_bands(source)
    np.testing.assert_allclose(bands['USGSaspenforest'], [.04497, .23291], atol=1.e-5)
    np.testing.assert_allclose(bands['yellowloam'], [.17142, .36877], atol=1.e-5)
    np.testing.assert_allclose(bands['yellowsand'], [.22355, .43333], atol=1.e-5)


def test_crust_and_water_change_the_exposed_soil_only():
    ids = np.arange(6)
    cover, _, _ = land.cover_fractions()
    assert np.isclose(cover[2], 7/15)
    data = {key: np.array([.24, .36]) for key in land.SAMPLES}
    data['basaltsolid'] *= .5
    def mix(rock, crust, wet=0.):
        return land.fixed_bands(ids, np.full(6, rock), data, crust_ratio=crust,
                                saturation=np.full(6, wet))
    bare = mix(0., 1.)
    delta = bare - mix(0., .6)
    np.testing.assert_array_equal(delta[[0, 3, 4, 5]], 0.)
    substrate = (1-cover[:, None])*data['yellowsand']
    np.testing.assert_allclose(delta[1:3], .85*.4*substrate[1:3])
    np.testing.assert_allclose(bare - mix(0., 1., 1.), .5*substrate)
    np.testing.assert_allclose(bare - mix(.2, 1.), .1*substrate)
    with pytest.raises(ValueError):
        mix(1.01, .6)
    with pytest.raises(ValueError):
        mix(.5, .6, np.nan)
