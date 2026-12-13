"""Run the particle cutoff from the study build of CM1 against the same inputs as the original."""
import shutil
import subprocess

import numpy as np
import pytest

SOURCE = 'module_mp_nssl_2mom.F'
PATCH = 'patches/studies/retain-condensate.patch'
# The same local arrays as in ziegfall1d. One species with mass, number and a separate vapor field.
CELL = """
program cell
  implicit none
  integer :: il, mgs, ipconc0, lhl, ios
  integer, parameter :: jgs=1, lv=1, l1=2, l2=2, ngscnt=1
  integer :: igs(1)=1, kgs(1)=1, ln(2)=3, lz(2)=0
  real :: qx(1,2), cx(1,2), an(1,1,1,3), xvmx(2), xdn0(2), rho0(1), qxmin(2), cxmin
  do
    read(*,*,iostat=ios) ipconc0,lhl,lz(2),an(1,1,1,2),an(1,1,1,3),rho0(1), &
      xvmx(2),xdn0(2),qxmin(2),cxmin,an(1,1,1,1)
    if (ios<0) exit
    if (ios>0) error stop
    qx(1,2)=max(0.,an(1,1,1,2))
    cx(1,2)=max(0.,an(1,1,1,3))
    ! cutoff
    write(*,'(5(es20.10e3,1x))') an(1,1,1,:),qx(1,2),cx(1,2)
  end do
end program cell
"""


def compile_cell(source, folder):
    """Compile the actual nested loop, including the gates on the particle moments."""
    i = source.index('      ! Vaporize tiny values', source.index('subroutine ziegfall1d('))
    j = source.index('        xdn(mgs,lc) = xdn0(lc)', i)
    code = source[i:source.rindex('      do mgs = 1,ngscnt', i, j)]
    driver = folder / 'cell.f90'
    driver.write_text(CELL.replace('    ! cutoff', code))
    exe = folder / 'cell'
    subprocess.run(['gfortran', '-O2', '-fcheck=all', '-ffpe-trap=invalid,zero,overflow',
                    str(driver), '-o', str(exe)], check=True)
    return exe


def run_cells(program, states):
    text = ''.join(' '.join(map(str, row)) + '\n' for row in states)
    done = subprocess.run([str(program)], input=text, text=True, check=True, capture_output=True)
    return np.fromstring(done.stdout, sep=' ', dtype=np.float32).reshape(-1, 5)


def check_cells(standard, repaired):
    # Reference density 1000 kg/m³ and maximum particle volume 1e-7 m³.
    def case(q, n, ip=5, hail=0, refl=0, rho=.5):
        return ip, hail, refl, q, n, rho, 1e-7, 1000, 1e-12, 1e-8, .01

    inputs = [case(.002, 0.), case(.002, 1e-8), case(.002, -1., rho=1.),
              case(1e-12, 0., rho=.01), case(1e-13, 3.), case(.002, 1200.),
              case(0., 42.), case(.002, 0., ip=6), case(.002, 0., hail=8),
              case(.002, 0., refl=4)]
    old, new = (run_cells(p, inputs) for p in (standard, repaired))
    assert old[0, 0] > .011 and old[0, 1] == 0.
    np.testing.assert_array_equal(new[:5, 0], np.full(5, .01, dtype=np.float32))
    np.testing.assert_array_equal(new[:5, 1], np.array([r[3] for r in inputs[:5]], dtype=np.float32))
    np.testing.assert_allclose(new[:3, 2], [10., 10., 20.], rtol=2e-7)
    np.testing.assert_array_equal(new[:4, 2], new[:4, 4])
    np.testing.assert_array_equal(new[4, 2:], [3., 0., 0.])
    assert new[3, 2] > np.float32(1.e-8)
    np.testing.assert_array_equal(old[5:], new[5:])


def test_retain_condensate(cm1_series, tmp_path):
    if shutil.which('gfortran') is None:
        pytest.skip('gfortran is missing')
    standard = cm1_series.tree[SOURCE]
    src = tmp_path / 'src'
    src.mkdir()
    file = src / SOURCE
    file.write_text(standard, encoding='latin-1')
    patch = cm1_series.folder / PATCH
    assert PATCH not in cm1_series.names
    subprocess.run(['patch', '-s', '-p1', '--fuzz=0'], cwd=tmp_path, input=patch.read_bytes(), check=True)
    check_cells(compile_cell(standard, tmp_path), compile_cell(file.read_text(encoding='latin-1'), src))
