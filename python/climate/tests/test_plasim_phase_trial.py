"""Single-layer tests of the optional solar and infrared treatment on the patched source."""
import shutil
import subprocess

import numpy as np
import pytest


STAND_IN = """
module radmod
  implicit none
  integer, parameter :: nhor=5, nlev=1
  real :: dcc(nhor,nlev)=.6, dt(nhor,nlev), dql(nhor,nlev)=1.e-6
  real :: dp(nhor)=100000., dsigma(nlev)=.1, ga=1.62, ticeopt=235.15
  real :: zicewf(nlev)=1., zicerf(nlev)=1., zicew(4)=[.62,.22,.08,.08]
  integer :: phase_trial=0
  real :: supplied_ice(nhor,nlev)=0., supplied_radius(nhor,nlev)=0.
end module radmod
"""
DRIVER = """
program layer
  use radmod
  implicit none
  real :: mu(nhor)=.5, clear(nhor)=.8, z(nhor,7), fraction, radius
  logical :: sun(nhor)=.true.
  integer :: i, mode
  dt(:,1)=[230.,250.16,261.66,273.16,280.]
  do mode=0,5
    phase_trial=min(mode,2)
    if(mode==3) supplied_ice=1.
    if(mode==4) supplied_radius=30.
    if(mode==5) supplied_ice=.4
    do i=1,7
      z(:,i)=.05*i
    enddo
    call ice_cloud_sw(1,mu,clear,sun,z(:,1),z(:,2),z(:,3),z(:,4),z(:,5),z(:,6))
    call ice_cloud_lw(1,z(:,7))
    do i=1,nhor
      call trial_optics(i,1,fraction,radius)
      print '(9es26.17)', fraction,radius,z(i,:)
    enddo
  enddo
end program layer
"""


def test_mixed_layer(series_sources, tmp_path):
    if shutil.which('gfortran') is None:
        pytest.skip('gfortran is missing')
    patch = 'studies/cloud-phase.patch'
    assert patch not in series_sources.names
    folder = tmp_path / 'plasim/src'
    folder.mkdir(parents=True)
    path = folder / 'radmod.f90'
    path.write_text(series_sources.source(path.name, series_sources.names[-1]), encoding='latin-1')
    subprocess.run(['patch', '-s', '-p1', '-F0'], cwd=tmp_path,
                   input=(series_sources.folder / patch).read_bytes(), check=True)
    source = path.read_text(encoding='latin-1')
    end = 'end subroutine ice_pifm'
    code = source[source.index('      subroutine trial_optics('):source.index(end)+len(end)]
    (tmp_path / 'layer.f90').write_text(STAND_IN + code + DRIVER)
    subprocess.run(['gfortran', '-fdefault-real-8', '-ffree-line-length-none', '-fcheck=all',
                    '-o', 'layer', 'layer.f90'], cwd=tmp_path, check=True)
    rows = subprocess.check_output(['./layer'], cwd=tmp_path, text=True)
    standard, trial, liquid, ice, sizes, mixed = np.fromstring(rows, sep=' ').reshape(6, 5, 9)
    np.testing.assert_array_equal(standard[:, 0], [1., 0., 0., 0., 0.])
    np.testing.assert_allclose(trial[:, 0], [1., 1., .75, 0., 0.], atol=1.e-14)
    np.testing.assert_allclose(liquid[:, 2:], np.tile(.05*np.arange(1, 8), (5, 1)))
    np.testing.assert_allclose(mixed[:, 0], .4, atol=1.e-14)
    np.testing.assert_array_equal(mixed[:, 1], 30.)
    np.testing.assert_allclose(mixed[:, 2:], .6*liquid[:, 2:] + .4*sizes[:, 2:], atol=1.e-13, rtol=0.)
    np.testing.assert_array_equal(sizes[:, 1], 30.)
    assert np.all((ice[:, 2:] >= 0.) & (ice[:, 2:] <= 1.))
    assert np.all(abs(sizes[:, 8] - ice[:, 8]) > 1.e-5)
    for run in (standard, trial):
        f = run[:, :1]
        np.testing.assert_allclose(run[:, 2:], (1-f)*liquid[:, 2:] + f*ice[:, 2:], atol=1.e-13, rtol=0.)
