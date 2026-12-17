"""Test the optional falling-water diagnostic and its binary interface."""
import struct
import subprocess

import numpy as np
import pytest

from climate.gcm.falling_water import intervals
from climate.tests.test_surface_gust import FORTRAN, GCM_FLAGS


def sample(rank, *, step=15, corrupt=False):
    header = struct.pack('<8s7id2d', b'WCFALL01', 4, 2, 2, 2, rank, 2, step, 600., .3, .8)
    vals = np.zeros((9, 2, 1, 4), dtype='<f8')
    # Frozen source, part sublimates, the rest melts and evaporates or arrives.
    vals[1, 0] = 4.
    vals[5, 0] = 1.
    vals[7, 0] = 3.
    vals[2, 1] = 2. if corrupt else 3.
    vals[4, 1] = rank
    vals[6, 1] = 3.-rank
    vals[:8] /= 86400.
    vals[8] = 8000.
    return header + struct.pack('<i', 2) + vals.tobytes() + bytes(2*4*8)


def test_multiprocess_rows_height_and_fluxes(tmp_path):
    for rank in range(2):
        (tmp_path/f'fall_{rank}.bin').write_bytes(sample(rank))
    b, = intervals(tmp_path, expected_steps=2)
    np.testing.assert_allclose(b.surface[:, 0], [3., 2.])
    np.testing.assert_allclose(b.height_m[:, 0, 1], -8000.*np.log([.3, .8]))
    np.testing.assert_allclose(b.snow_out[:, 1, 2], [3., 0.])
    assert b.first_step == 15 and b.seconds_per_step == 600.
    assert max(b.residuals().values()) < 1.e-12


@pytest.mark.parametrize('bad,reason', [
    (sample(1, corrupt=True), 'balance'), (sample(1, step=3), 'inconsistent'),
    (sample(0), 'rank'), (sample(1)[:-1], 'truncated'), (sample(1)*2, 'extra'),
    (sample(1)[:-8]+struct.pack('<d', np.nan), 'nonfinite'),
    (sample(1)[:-8]+struct.pack('<d', .25), 'counts'),
    # Positive surface flux despite a claim of complete loss on both steps.
    (sample(1)[:-40]+struct.pack('<5d', 1./86400., 0., 0., 0., 1.), 'counts'),
])
def test_reject_damaged_or_mismatched_streams(tmp_path, bad, reason):
    (tmp_path/'fall_0.bin').write_bytes(sample(0))
    (tmp_path/'fall_1.bin').write_bytes(bad)
    with pytest.raises(ValueError, match=reason):
        list(intervals(tmp_path, expected_steps=2))


def test_missing_rank_or_whole_interval(tmp_path):
    (tmp_path/'fall_0.bin').write_bytes(sample(0))
    with pytest.raises(ValueError, match='process set'):
        list(intervals(tmp_path, expected_steps=2))
    (tmp_path/'fall_1.bin').write_bytes(sample(1))
    with pytest.raises(ValueError, match='truncated'):
        list(intervals(tmp_path, expected_steps=4))


@FORTRAN
def test_dry_column_double_phase_change_and_final_partial_block(tmp_path, series_sources):
    work = tmp_path/'plasim/src'
    work.mkdir(parents=True)
    (work/'resmod.f90').write_text('module resmod\nparameter(NLAT_ATM=4,NLEV_ATM=3,NPRO_ATM=1)\nend module\n')
    for name in ('plasimmod.f90', 'rainmod.f90'):
        (work/name).write_text(series_sources.source(name, series_sources.names[-1]), encoding='latin-1')
    patch = series_sources.folder/'studies/falling-water.patch'
    subprocess.run(['patch', '-F0', '-p1'], input=patch.read_bytes(), cwd=tmp_path, check=True)
    subprocess.run(['gfortran', *GCM_FLAGS, '-ffunction-sections', '-Wl,--gc-sections',
                    'resmod.f90', 'plasimmod.f90', 'rainmod.f90', series_sources.folder.parent/'check_fall.f90',
                    '-o', 'check_fall'], cwd=work, check=True)
    subprocess.run([work/'check_fall'], cwd=work, check=True)
    wet, dry = intervals(work, expected_steps=3)
    assert (wet.first_step, wet.steps, dry.first_step, dry.steps) == (11, 2, 13, 1)
    np.testing.assert_allclose(wet.snow_formed[:, 0, 0], [1., 0., 0.])
    np.testing.assert_allclose(wet.rain_formed[:, 0, 0], [0., 2., 0.])
    np.testing.assert_allclose(wet.melted[:, 0, 0], [0., 1., 3.])
    np.testing.assert_allclose(wet.frozen[:, 0, 0], [0., 0., 3.])
    np.testing.assert_allclose(wet.snow_out[-1, 0, :2], [0., 3.])
    np.testing.assert_allclose(wet.surface, 3.)
    np.testing.assert_allclose(dry.evaporated.sum(axis=0), .002)
    np.testing.assert_allclose(dry.sublimated.sum(axis=0), .001)
    np.testing.assert_allclose(dry.vanished, .003)
    np.testing.assert_array_equal(dry.vanished_step_fraction, 1.)
    np.testing.assert_array_equal(dry.surface, 0.)
