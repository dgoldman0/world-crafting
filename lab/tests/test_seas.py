"""Grid, forcing file and budget checks for the optional lunar sea experiment."""
import numpy as np
import pytest

from worldlab import seas
from worldlab.sea_results import Exchange, density, hour_angle, mixed_depth


def test_connected_across_seam_and_after_coarsening():
    original = np.array([[3, 0, 0, 3], [0, 3, 4, 0], [0, 3, 0, 0]])
    b = seas.components(original)
    assert b[0, 0] == b[0, -1] != b[1, 1]
    assert b[1, 1] == b[2, 1] != b[1, 2]
    assert len(np.unique(b)) == 4
    np.testing.assert_array_equal(b == 0, original == 0)


def test_water_projection_rotation_and_conservation():
    wet = np.ones((32, 64), dtype=bool)
    sea = np.zeros((180, 360), dtype=bool)
    sea[:, :180] = True
    water = np.where(sea, 50., 9.)
    quarter = np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])
    p = seas.project(water, sea, quarter, wet)
    assert np.all(p['body'][:, 32] > 0) and np.all(p['body'][:, 0] < 0)
    assert p['depth_m'][10, 0] == 16 and p['raw_m'][10, 0] == pytest.approx(9.)
    assert np.min(p['share']) >= .49
    w = np.polynomial.legendre.leggauss(32)[1][:, None]/128
    assert (p['wet_fraction']*w).sum() == pytest.approx(1., abs=1.e-12)
    assert (p['raw_m']*p['wet_fraction']*w).sum() == pytest.approx(29.5, abs=1.e-11)
    with pytest.raises(ValueError, match='frame'):
        seas.project(water, sea, -quarter, wet)
    with pytest.raises(ValueError, match='lacks depth'):
        seas.project(0.*water, np.zeros_like(sea), quarter, wet)


@pytest.mark.parametrize('isolated', [True, False])
def test_layout_walls_depth_and_clock(tmp_path, isolated):
    b = np.zeros((32, 64), dtype=int)
    b[0, [63, 0, 1]] = [1, 1, 2]
    b[1, :2] = [3, 2]
    b[-1, 0] = 4
    t = np.full(b.shape, 12.)
    t[0, 0] = -.4
    seas.grid_inputs(tmp_path, (b > 0)*75., b, t, isolated)
    seas.configure(tmp_path, 17160, columns=isolated)

    def read(name):
        return np.fromfile(tmp_path / (name+'.bin'), '>f8').reshape(-1, 34, 64)

    g = read('groups')[0]
    assert np.max(g[[0, -1]]) == 0
    np.testing.assert_array_equal(g[-2:0:-1], b)
    assert read('west')[0, 32, 0] == int(isolated)
    assert read('west')[0, 32, 1] == read('south')[0, 32, 0] == 1
    assert read('south')[0, 32, 1] == int(isolated)
    assert read('south')[0, 1, 0] == 0
    initial = read('initial')
    assert initial[0, 32, 0] == pytest.approx(-.4) and initial[1, 32, 0] == 0.
    assert 4. < initial[8, 31, 1] < 12.
    assert read('bottom')[0, 1, 0] == -75.
    assert np.all(np.diff(seas.edges()) > 0)
    data = (tmp_path/'data').read_text()
    assert 'nIter0=17160' in data and 'pChkPtFreq=30888000.' in data
    with pytest.raises(ValueError, match='mismatch'):
        seas.configure(tmp_path, 0, columns=not isolated)


def test_density_inversion_and_first_threshold():
    assert density(0.) == pytest.approx(999.842594, abs=1.e-7)
    assert density(4.) > max(density(0.), density(10.))
    assert density(0., 35.) > density(4., 35.)
    assert density(0., 35.) == pytest.approx(1028.106331, abs=1.e-5)
    with pytest.raises(ValueError, match='water'):
        density([0., 4.], -1.)
    t = np.array([[0., 1., 4., 1.], [4., 4., 4., 4.]])[:, :, None, None]
    h = np.array([4., 5., 7., 2.])[:, None, None]
    np.testing.assert_array_equal(mixed_depth(t, h).ravel(), [4., 18.])
    np.testing.assert_array_equal(mixed_depth(t, h, .08).ravel(), [9., 18.])


def test_phase_recovers_subsolar_meridian():
    x = np.arange(64)*np.pi/32
    beam = np.maximum(0., np.cos(x - np.array([0., np.pi/2])[:, None, None]))
    a = hour_angle(beam)
    np.testing.assert_allclose(a[[0, 1], [0, 16]], 0., atol=1.e-12)
    assert a[1, 17] > 0. and a[1, 15] < 0.
    with pytest.raises(ValueError, match='undefined'):
        hour_angle(beam*0.)


def test_budget_signs_and_initial_record(tmp_path):
    values = np.zeros((17+28*2, 32, 64), dtype='>f8')
    for i in range(2):
        start = 17+i*28
        for k, v in [(0, -7.), (5, 1.e-9), (6, 1.), (7, 4.)]:
            values[start+k] = v
        values[start+11] = -2.*(i+1)*143*1800
        values[start+12] = 1.e-9*(i+1)*143*1800
    file = tmp_path/'sea.series'
    values.tofile(file)
    b = Exchange.read(file, 2).balances()
    np.testing.assert_array_equal(b['storage_w_m2'], -2.)
    np.testing.assert_array_equal(b['remainder_w_m2'], 0.)
    np.testing.assert_allclose(b['water_remainder_m_s'], 0., atol=1.e-22)
    with pytest.raises(ValueError, match='incomplete'):
        Exchange.read(file, 3)


def test_native_ice_heat_and_penetration(tmp_path):
    """Count a single pulse in melting, freezing and snow, then check shortwave penetration."""
    import hashlib
    import subprocess
    import tarfile
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    src = root/'models/exoplasim'
    name = 'exoplasim-3.4.2.tar.gz'
    expected = {line.split()[1]: line.split()[0] for line in (root/'models/pins.sha256').read_text().splitlines()}
    archive = root/'upstream'/name
    if not archive.exists():
        pytest.skip('ExoPlaSim source unavailable')
    with archive.open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == expected[name]
    work = tmp_path/'plasim/src'
    work.mkdir(parents=True)
    with tarfile.open(archive) as f:
        for stem in ('icemod.f90', 'oceanmod.f90'):
            data = f.extractfile('exoplasim-3.4.2/exoplasim/plasim/src/'+stem).read()
            (work/stem).write_bytes(data)
    with (src/'patches/studies/sea-exchange.patch').open('rb') as f:
        subprocess.run(['patch', '-F0', '-p1'], cwd=tmp_path, stdin=f, check=True)
    (work/'resmod.f90').write_text(
        'module resmod\ninteger,parameter::NLAT_ATM=32,NPRO_ATM=8\nend module resmod\n')
    subprocess.run(['gfortran', '-fdefault-real-8', '-fcheck=all', '-ffunction-sections', '-Wl,--gc-sections',
                    'resmod.f90', 'icemod.f90', src/'check_ice.f90', '-o', 'ice_test'], cwd=work, check=True)
    subprocess.run([work/'ice_test'], cwd=work, check=True)
