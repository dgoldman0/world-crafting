"""Warm trial only. Check the calibrated source, cloud masks, sign and optional model call."""
import shutil
import subprocess
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from worldlab import trace_paths as tp

ROOT = Path(__file__).resolve().parents[2]
HALF = np.linspace(1./15, 1., 15)
SIGMA = HALF - 1./30


def example():
    # Distinguishable, positive changes for every path, pressure and humidity.
    r = np.random.default_rng(71)
    p = r.uniform(105000., 122000., 40)
    t = np.linspace(151., 294., 15)[None] + r.normal(0., 1.5, size=(40, 15))
    q = np.linspace(1.e-7, .01, 15)[None] * r.uniform(.7, 1.3, (40, 15))
    d = (tp.BOTTOM - tp.TOP + 1.)[None, :, None] * (tp.KNOTS/300.)**3
    spectra = d * (p[:, None, None]/120000. - 5.*q[:, tp.BOTTOM, None])
    return t, q, p, np.stack([spectra, spectra*.02], axis=1)


@pytest.fixture(scope='module')
def model():
    return tp.fit(HALF, SIGMA, *example())


def test_paths_and_masks(model):
    # Exact linear source with a distinct factor on each of the 120 paths.
    curve = np.zeros_like(model.curve)
    coef = (np.arange(120)+1.)/1000.
    curve[:, 0] = coef[:, None]*tp.SOURCES
    curve[:, 4] = curve[:, 0]*.02
    linear = replace(model, curve=curve)
    t, q, p, _ = example()
    t[0, 0] = 140.
    skin = np.linspace(290., 330., len(p))
    tr = np.ones_like(t)
    tr[1] = 0.
    tr[2:, 2:8] = .7
    up, down = linear.increments(t, q, p, skin, tr, 22.6)
    temp = np.column_stack([t, skin])
    expected_up = np.zeros_like(up)
    expected_down = np.zeros_like(down)
    k = 0
    for i in range(15):
        mask = np.ones_like(p)
        for j in range(i, 15):
            mask *= tr[:, j]
            f = coef[k]*mask*(1.+.02*(22.6-tp.PIVOT))
            expected_up[:, i] += f*(temp[:, j+1]-temp[:, j])
            expected_down[:, j+1] += f*(temp[:, i]-(temp[:, i-1] if i else 0.))
            k += 1
    np.testing.assert_allclose(up, expected_up, atol=1.e-12, rtol=0)
    np.testing.assert_allclose(down, expected_down, atol=1.e-12, rtol=0)
    assert np.all(up[1] == 0.) and np.all(down[1] == 0.)


def test_weather_response_and_guards(model, tmp_path):
    t, q, p, integrals = example()
    tr = np.ones_like(t)
    top = lambda humidity: model.increments(t, humidity, p, p*0.+300., tr, tp.PIVOT)[0][:, 0]
    assert np.mean(top(.9*q)) > np.mean(top(1.1*q))
    np.testing.assert_array_equal(top(q*0.), top(-q))
    for value in (22.58, 22.62, np.nan):
        with pytest.raises(ValueError, match='methane'):
            model.increments(t, q, p, p*0.+300., tr, value)
    with pytest.raises(ValueError, match='cloud'):
        model.increments(t, q, p, p*0.+300., tr*1.01, tp.PIVOT)
    with pytest.raises(ValueError, match='profile'):
        model.increments(t, q, -p, p*0.+300., tr, tp.PIVOT)
    with pytest.raises(ValueError, match='grid'):
        tp.fit(HALF, HALF, t, q, p, integrals)
    with pytest.raises(ValueError, match='spectral'):
        tp.fit(HALF, SIGMA, t, q, p, integrals[..., ::-1])
    with pytest.raises(ValueError, match='positive'):
        replace(model, curve=-model.curve)
    path = tmp_path/'fit'
    model.write(path)
    assert path.read_bytes()[:8] == b'WCPATH01'
    with pytest.raises(FileExistsError):
        model.write(path)


@pytest.mark.skipif(shutil.which('gfortran') is None, reason='requires Fortran')
def test_native_call_and_default(model, tmp_path):
    src = ROOT/'models/exoplasim'
    subprocess.run(['gfortran', '-O3', '-fdefault-real-8', '-fcheck=all',
                    src/'trace_paths.f90', src/'check_trace.f90', '-o', 'probe'], cwd=tmp_path, check=True)
    t, q, p, _ = example()
    skin = np.linspace(290., 300., len(t))
    tr = np.random.default_rng(22).random(t.shape)
    tr[0], tr[1] = 1., 0.
    rows = np.column_stack([t, skin, q, p, tr])
    np.savetxt(tmp_path/'profiles', rows, fmt='%.17g')

    def run(ok=True):
        result = subprocess.run([tmp_path/'probe'], cwd=tmp_path, text=True, capture_output=True)
        if ok:
            assert result.returncode == 0, result.stderr
            return np.fromstring(result.stdout, sep=' ').reshape(len(t), 2, 16)
        assert result.returncode != 0

    # With the namelist absent the full trial adapter calls the original routine.
    result = run()
    assert np.all(result[:, 0] == -1.) and np.all(result[:, 1] == 2.)
    namelist = tmp_path/'trial_namelist'
    namelist.write_text('&trace_trial use_local=.false. /\n')
    np.testing.assert_array_equal(run(), result)
    namelist.write_text('&trace_trial use_local=.true., methane=22.607 /\n')
    fit = tmp_path/'trace_fit.bin'
    model.write(fit)
    up, down = model.increments(t, q, p, skin, tr, 22.607)
    np.testing.assert_allclose(run(), np.stack([up, down], axis=1), atol=1.e-11, rtol=0.)
    (tmp_path/'trace_check_0.bin').unlink()
    old = tmp_path/'trace_table.dat'
    old.touch()
    run(ok=False)
    old.unlink()
    with fit.open('ab') as stream:
        stream.write(b'!')
    run(ok=False)
