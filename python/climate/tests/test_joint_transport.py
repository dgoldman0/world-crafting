"""Run the final-stage carrier and particle fluxes in a small periodic box."""
import os
import shutil
import subprocess

import numpy as np
import pytest

PATCH = 'patches/studies/joint-transport.patch'
DRIVER = """
program example
  implicit none
  integer, parameter :: nx=4,ny=3,nz=3
  real :: wind(nx,ny,nz,3),flux(nx,ny,nz,3),state(nx,ny,nz,3),out(nx,ny,nz,3)
  real(8) :: base(nz),step(3,nz),air(0:6,nx,ny,nz),move(0:6,nx,ny,nz),mass(nx,ny,nz)
  integer :: k
  read(*,*) base,step,wind,flux,state
  call packet_air(base,step,wind(:,:,:,1),wind(:,:,:,2),wind(:,:,:,3),air,mass)
  call packet_flux(base,step,flux(:,:,:,1),flux(:,:,:,2),flux(:,:,:,3),state(:,:,:,1),air,move)
  do k=1,3
    call packet_apply(mass,move,state(:,:,:,k),out(:,:,:,k))
  enddo
  write(*,'(es25.15e3)') mass,out
contains
! routines
end program
"""


def compile_transport(source, tmp_path):
    a = source.index('  subroutine packet_air(')
    b = source.index('  end subroutine packet_apply', a) + len('  end subroutine packet_apply')
    driver = tmp_path / 'test.f90'
    driver.write_text(DRIVER.replace('! routines', source[a:b]))
    exe = tmp_path / 'test'
    subprocess.run(['gfortran', '-O2', '-fopenmp', '-fcheck=all', '-ffpe-trap=invalid,zero,overflow',
                    str(driver), '-o', str(exe)], check=True)
    return exe


def exercise(exe):
    shape = (4, 3, 3)
    levels = np.array([3., 2., 1.])
    step = np.array([[.3, .2, .1], [.6, .4, .2], [.5, .5, .5]])
    masses = np.broadcast_to(levels, shape)

    def run(wind, flux, state, nt=1):
        inp = ' '.join(' '.join(map(str, a.ravel(order='F'))) for a in [levels, step, wind, flux, state])
        result = subprocess.run([str(exe)], text=True, input=inp+'\n', capture_output=True,
                                env=dict(os.environ, OMP_NUM_THREADS=str(nt)), check=True)
        data = np.fromstring(result.stdout, sep=' ')
        d = data[:masses.size].reshape(shape, order='F')
        v = data[masses.size:].reshape(state.shape, order='F')
        assert np.all(d > 0) and np.all(v >= 0) and np.isfinite(v).all()
        np.testing.assert_allclose(d.sum(), masses.sum(), rtol=1.e-12)
        total = lambda w, s: np.einsum('ijk,ijkl->l', w, s)
        np.testing.assert_allclose(total(d, v), total(masses, state), rtol=2.e-7)
        return d, v

    z = np.zeros(shape+(3,))
    s = z.copy()
    s[-1, 1, 0] = [1., 100., .25]
    np.testing.assert_array_equal(run(z, z, s)[1], s)
    # A WENO estimate of 2 carried across the periodic seam by 0.3 units of air.
    x = z.copy()
    x[0, 1, 0, 0] = 1.
    d, v = run(x, 2*x, s)
    np.testing.assert_allclose(v[0, 1, 0]*d[0, 1, 0], [.6, 60., .15])
    np.testing.assert_allclose(v[-1, 1, 0]*d[-1, 1, 0], [2.4, 240., .6])
    # Independent estimates through three faces request more condensate than exists.
    x[-1, 1, 0, 1] = -1.
    x[-1, 1, 1, 2] = 1.
    d, v = run(x, 4*x, s)
    assert np.all((v[..., 0] > 0) == (v[..., 1] > 0))
    np.testing.assert_allclose(v[..., 0]*100, v[..., 1], rtol=1.e-7)
    np.testing.assert_allclose(v[..., 0]*.25, v[..., 2])
    np.testing.assert_allclose((v*d[..., None])[-1, 1, 1], np.array([1, 100, .25])*3*.5*(1.-1.e-6)/1.4)
    rng = np.random.default_rng(901)
    x = rng.uniform(-4, 4, z.shape)
    # Uniform concentrations survive compressible flow, including a donor over its air budget.
    u = z + [2., 4., 1.]
    np.testing.assert_allclose(run(x, 2*x, u)[1], u, rtol=2.e-6)
    f = rng.normal(size=x.shape)
    state = rng.uniform(size=x.shape)
    a = run(x, f, state)
    b = run(x, f, state, nt=2)
    for one, two in zip(a, b):
        np.testing.assert_array_equal(one, two)


def test_particle_flux(cm1_series, tmp_path):
    if shutil.which('gfortran') is None:
        pytest.skip('gfortran is missing')
    src = tmp_path / 'src'
    src.mkdir()
    path = src / 'solve2.F'
    path.write_text(cm1_series.tree[path.name], encoding='latin-1')
    assert PATCH not in cm1_series.names
    subprocess.run(['patch', '-s', '-p1', '--fuzz=0'], cwd=tmp_path,
                   input=(cm1_series.folder / PATCH).read_bytes(), check=True)
    exercise(compile_transport(path.read_text(encoding='latin-1'), tmp_path))
    # The series fixture holds only the Fortran files. The patch check also applies the Makefile hunk.
    mixing = 'patches/studies/cloud-mixing.patch'
    assert mixing not in cm1_series.names
    (src / 'turb.F').write_text(cm1_series.tree['turb.F'], encoding='latin-1')
    changes = (cm1_series.folder / mixing).read_bytes()
    subprocess.run(['patch', '-s', '-p1', '--fuzz=0'], cwd=tmp_path,
                   input=changes[changes.index(b'--- a/src/turb.F'):], check=True)
    exercise_mixing(path.read_text(encoding='latin-1'), tmp_path)


def exercise_mixing(source, tmp_path):
    a = source.index('  subroutine packet_mix(')
    b = source.index('  end subroutine packet_mix', a) + len('  end subroutine packet_mix')
    driver = tmp_path / 'mix.f90'
    driver.write_text("""program vertical
  implicit none
  real(8) :: weight(2,1,4),face(2,1,4)
  real :: q(2,1,4)
  read(*,*) weight,face,q
  call packet_mix(weight,face,0.5,q)
  write(*,'(es25.15e3)') q
contains
""" + source[a:b] + "\nend program\n")
    exe = tmp_path / 'mix'
    subprocess.run(['gfortran', '-O2', '-fopenmp', '-fcheck=all', '-ffpe-trap=invalid,zero,overflow',
                    str(driver), '-o', str(exe)], check=True)
    weight = np.array([[1., 2., 3., .125], [2., .125, .125, 1.]])
    face = np.array([[0., .25, 0., .25], [0., 12., 1., 50.]])
    field = np.array([[1., 0., 0., 0.], [0., 1., 0., 0.]])

    def run(q):
        inp = ' '.join(' '.join(map(str, a.ravel(order='F'))) for a in [weight, face, q])
        result = subprocess.run([str(exe)], input=inp+'\n', text=True, capture_output=True,
                                env=dict(os.environ, OMP_NUM_THREADS='2'), check=True)
        value = np.fromstring(result.stdout, sep=' ').reshape(q.shape, order='F')
        for m, f, src, dst in zip(weight, face, q, value):
            diff = np.diff(np.eye(4), axis=0)
            matrix = np.diag(m) + .5*diff.T @ np.diag(f[1:]) @ diff
            np.testing.assert_allclose(dst, np.linalg.solve(matrix, m*src), rtol=1.e-7)
            np.testing.assert_allclose(dst @ m, src @ m, rtol=1.e-7)
        assert np.all(value >= 0)
        return value

    mixed = run(field)
    assert mixed[0, 1] > 0 and np.all(mixed[0, 2:] == 0)
    np.testing.assert_allclose(run(1000.*field), 1000.*mixed, rtol=1.e-7)
    np.testing.assert_array_equal(run(np.ones_like(field)), 1.)
