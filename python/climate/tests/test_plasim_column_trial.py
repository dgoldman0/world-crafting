"""Compile the two optional study patches and compare both modes to the Python prediction."""
from pathlib import Path
import shutil
import subprocess

import numpy as np
import pytest

from worldlab.cloud_particles import ParticleTable
from worldlab.cloud_water import Retention, parcel_loss
from worldlab.open_moon_optics import frozen_fraction


CONTROL = Path(__file__).resolve().parents[3] / 'lab/validation/open_moon_cloud_column.dat'
MODULE = """
module radmod
  implicit none
  integer, parameter :: nhor=7, nlev=15
  integer :: niceopt=1, phase_trial=0, cloud_recipe=-1
  real :: zicewf(nlev)=1., zicerf(nlev)=1., gascon=288.
  real :: dp(nhor)=98000., sigma(nlev)=.55, dsigma(nlev)=.07
  real :: dt(nhor,nlev), dq(nhor,nlev), dcc(nhor,nlev), dql(nhor,nlev)=1.e-5
  real :: supplied_ice(nhor,nlev)=0., supplied_radius(nhor,nlev)=0.
  real :: bulk_retained(0:5,0:31), frozen_moments(2,0:22,0:30)
end module radmod
"""
START = """
program column
  use radmod
  implicit none
  integer :: k
  do k=1,nlev
    dt(:,k)=[159.,212.5,250.16,261.66,272.,280.,318.]
    dq(:,k)=[1.e-5,0.,2.e-4,.003,.004,.012,.020]
    dcc(:,k)=[1.,.25,0.,.33,.6,.8,1.]
  enddo
  call radiate
  if(any(dql/=1.e-5)) error stop 'leak'
end program column
subroutine radiate
  use radmod
  implicit none
  integer :: i
"""
OBSERVE = """
  print *, cloud_recipe, phase_trial
  do i=1,nhor
    print '(6es26.17)',dt(i,1),dq(i,1),dcc(i,1),dql(i,1),supplied_ice(i,1),supplied_radius(i,1)
  enddo
"""


def test_column_trial(series_sources, tmp_path):
    if shutil.which('gfortran') is None:
        pytest.skip('gfortran is missing')
    src = tmp_path / 'plasim/src/radmod.f90'
    src.parent.mkdir(parents=True)
    src.write_text(series_sources.source(src.name, series_sources.names[-1]), encoding='latin-1')
    for name in ('studies/cloud-phase.patch', 'studies/cloud-column.patch'):
        assert name not in series_sources.names
        subprocess.run(['patch', '-s', '-p1', '-F0'], cwd=tmp_path,
                       input=(series_sources.folder / name).read_bytes(), check=True)
    s = src.read_text(encoding='latin-1')
    start = s.index('      real :: saved_condensate')
    entry = s[start:s.index('!     cpu time estimates', start)]
    restore = s[s.index('      if (cloud_recipe==2) dql'):s.index('      end subroutine radstep')]
    end = 'end subroutine cloud_trial_layers'
    procedures = s[s.index('      subroutine cloud_trial_init'):s.index(end)+len(end)]
    code = MODULE + START + entry + OBSERVE + restore + 'end subroutine radiate\n' + procedures
    (tmp_path / 'column.f90').write_text(code)
    subprocess.run(['gfortran', '-fdefault-real-8', '-fcheck=all', '-o', 'column', 'column.f90'],
                   cwd=tmp_path, check=True)

    rows = CONTROL.read_text().splitlines()
    assert rows[0] == '1 2' and len(rows) == 746
    retained = Retention(np.loadtxt(rows[1:33]))
    mass, area = np.loadtxt(rows[33:]).T.reshape(2, 31, 23)
    particles = ParticleTable(np.stack([np.maximum(0., 1.-mass), mass, mass*0., area, area*0.], axis=-1))
    path = tmp_path / 'cloud_column.dat'
    for mode in (0, 1, 2):
        if mode:
            path.write_text(retained.control(particles, diagnose=mode == 2))
        out = subprocess.check_output(['./column'], cwd=tmp_path, text=True).splitlines()
        assert list(map(int, out[-8].split())) == [mode, 2 if mode else 0]
        t, q, c, water, ice, radius = np.loadtxt(out[-7:]).T
        p, dp, rd = 98000.*.55, 98000.*.07, 288.
        source = parcel_loss(t, q, p, dp, rd)
        expected = np.where((mode == 2) & (c > 0.), retained.predict(t, c, source), 1.e-5)
        np.testing.assert_allclose(water, expected, rtol=1.e-12)
        fraction = np.where((mode > 0) & (c > 0.) & (expected > 0.), frozen_fraction(t), 0.)
        np.testing.assert_allclose(ice, fraction, atol=1.e-14)
        depth = rd*t*(1.+.608*q)*dp/(1.62*p)
        sizes = particles.predict(t, depth, expected*dp*1000./1.62, frozen_share=fraction)
        np.testing.assert_allclose(radius, sizes.radius, rtol=1.e-12)
    for i, value in [(0, "1 3"), (1, "2 0 0 0 0 0"), (33, "1 NaN")]:
        invalid = rows.copy()
        invalid[i] = value
        path.write_text("\n".join(invalid) + "\n")
        assert subprocess.run(['./column'], cwd=tmp_path, capture_output=True).returncode != 0
