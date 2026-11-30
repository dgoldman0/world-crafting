"""The nonlocal boundary layer in PlaSim's vertical diffusion, patch 24 of models/exoplasim/patches: PlaSim's vdiff with
the patch, taken from the series applied to the pinned source and compiled with ExoPlaSim's flags against a stub of
PlaSim's module, gives the Python copy's tendencies (climate/gcm/pbl_scheme.py) to 1e-10 on lunar and Earth-like
columns, unstable, calm, windy, stable, neutral and nearly dry, with either mixing length and with each of the scheme's
two parts on or off; it leaves each column's depth and scales in the common block labpbl as the copy gives them; it
keeps the column's heat, water and momentum; with the switch off it prints every digit the vdiff of the series before
it prints; the patch only adds lines but for the namelist's last, and declares, reads and broadcasts each name once;
and the patched fluxmod.f90 compiles with PlaSim's modules.

Brought from Terluna's climate/tests/test_pbl_fortran.py at 0800daaf (python/provenance.json): the Fortran comes from
the lab's patch series, where Terluna's came from its runner's edit lists; the tests of the two switches and of the
common block are the lab's; the tests of Terluna's runner, of its diagnostic of the convection's vapour and of its
dry adjustment stay in Terluna."""
import difflib
import re
import subprocess

import numpy as np
import pytest

from climate.gcm import pbl_scheme as ps
from climate.tests.test_surface_gust import (EARTH, FORTRAN, GCM_FLAGS, HALF15, LUNAR, compiles_with_plasims_modules,
                                             module_additions, num, plasim_half)

PBL_PATCH = '24-nonlocal-boundary-layer.patch'  # in models/exoplasim/patches; conftest.py's series_sources applies it
ALV = 2.5008e6
INTEGERS = ('npbl', 'npblcg', 'npblent')
REALS = ('pbl_a', 'pbl_betah', 'pbl_betas', 'pbl_ricrs', 'pbl_ent', 'pbl_entu')
DTIME = 3600.0


def routines(text, last='vdiff'):
    start = text.index('      subroutine vdiff\n')
    end = text.index(f'      end subroutine {last}\n') + len(f'      end subroutine {last}\n')
    return text[start:end]


# ------------------------------------------------------------------------------------------------------- columns

def sounding(c, half, theta, zi, lapse, q_bl, q_scale, wind, shear, seed, noise=0.05):
    """A column top first on half levels half: a mixed layer zi deep at potential temperature theta (referred to the
    surface), stable lapse K/m above, vapour q_bl falling with scale q_scale above it, wind wind + shear z, noise."""
    rng = np.random.default_rng(seed)
    sigma = ps.full_sigma(half)
    akap = c['gascon'] / c['acpd']
    z = -c['gascon'] * 280.0 / c['ga'] * np.log(sigma)
    th = np.where(z < zi, theta, theta + lapse * (z - zi)) + rng.normal(0.0, noise, z.size)
    t = np.maximum(th * sigma ** akap, 160.0)
    q = np.where(z < zi, q_bl, q_bl * np.exp(-(z - zi) / q_scale)) * (1.0 + rng.normal(0.0, 0.01, z.size))
    u = wind + shear * z / 1000.0 + rng.normal(0.0, 0.5, z.size)
    v = rng.normal(0.0, 1.5, z.size)
    return t, np.maximum(q, 1.0e-9), u, v


def cases():
    """(constants, half levels, columns): each column PlaSim's state (dt, dq, du, dv and the tendencies so far) and
    its surface fluxes as surflx leaves them (dshfl and devap downward, dust3), varied: lunar on fifteen levels and on
    forty equal ones, Earth-like on PlaSim's ten; unstable, calm, windy, stable, neutral, a dry column moistened hard,
    a moist one and a column with heat downward and vapour upward."""
    equal40 = np.linspace(1.0, 40.0, 40) / 40.0
    sets = []
    rng = np.random.default_rng(7)
    for c, half, ps_pa, kind in ((LUNAR, HALF15, 121500.0, 'lunar'), (LUNAR, equal40, 121500.0, 'lunar'),
                                 (EARTH, plasim_half(), 101325.0, 'earth')):
        cols = []
        zi = 4000.0 if kind == 'lunar' else 900.0
        lapse = 1.0e-3 if kind == 'lunar' else 4.0e-3
        q_scale = 3000.0 if kind == 'lunar' else 1500.0
        for j, (shf, lhf, ust, q_bl) in enumerate([(8.0, 100.0, 0.1, 0.012), (12.0, 150.0, 0.0, 0.014),
                                                   (5.0, 80.0, 0.6, 0.010), (-20.0, -2.0, 0.25, 0.008),
                                                   (0.0, 0.0, 0.2, 0.010), (15.0, 300.0, 0.1, 1.0e-9),
                                                   (3.0, 200.0, 0.05, 0.016), (-4.0, 30.0, 0.15, 0.011)]):
            t, q, u, v = sounding(c, half, 300.0 - j, zi * (0.6 + 0.15 * j), lapse, q_bl, q_scale, 3.0 + j,
                                  1.0e-3 * (j - 3), seed=j)
            n = t.size
            ts = t[-1] / ps.full_sigma(half)[-1] ** (c['gascon'] / c['acpd']) + shf / 10.0
            dq_old = np.maximum(q - rng.normal(0.0, 1.0e-6, n), 1.0e-9)
            cols.append(dict(dp=ps_pa + 300.0 * j, dt=np.r_[t, ts], dq=dq_old,
                             du=u, dv=v, dtdt=rng.normal(0.0, 2.0e-6, n), dqdt=(q - dq_old) / DTIME,
                             dudt=rng.normal(0.0, 1.0e-5, n), dvdt=rng.normal(0.0, 1.0e-5, n),
                             dshfl=-shf * max(1.0, 1.0 + c['ADV'] * dq_old[-1]), devap=-lhf / (ALV * 1000.0),
                             dust3=ust ** 3))
        sets.append((c, half, cols))
    return sets


STUB = """
      module fluxmod
      integer, parameter :: NHOR={nhor}, NLEV={nlev}, NLEP={nlev}+1, NLEM={nlev}-1
      real, parameter :: vonkarman=0.4
      real :: dt(NHOR,NLEP), dq(NHOR,NLEP), du(NHOR,NLEP), dv(NHOR,NLEP)
      real :: dtdt(NHOR,NLEP), dqdt(NHOR,NLEP), dudt(NHOR,NLEP), dvdt(NHOR,NLEP)
      real :: dp(NHOR), dshfl(NHOR), devap(NHOR), dust3(NHOR)
      real :: sigma(NLEV), sigmah(NLEV), dsigma(NLEV)
      real :: ga, gascon, akap, rdbrv, acpd, adv, deltsec2
      real :: dgp3d(NHOR,NLEV,21)
      real :: dentropy(NHOR,40), dentro(NHOR), dentrot(NHOR,NLEV), dentroq(NHOR,NLEV), dentrop(NHOR)
      real :: dentro3d(NHOR,NLEV,40), denergy(NHOR,40), dener3d(NHOR,NLEV,40)
      integer :: ndheat=1, ndiaggp=1, nentropy=0, nentro3d=0, nenergy=0, nener3d=0
      real :: zumin=1., vdiff_lamm=160., vdiff_b=5., vdiff_c=5., vdiff_d=5.
{declarations}      end module fluxmod
"""
HARNESS = """
      program harness
      use fluxmod
      implicit none
      integer :: jhor, jlev
      real :: zt0(NHOR,NLEP), zq0(NHOR,NLEP), zu0(NHOR,NLEP), zv0(NHOR,NLEP)
      real :: zpblran, zpblinfo(NHOR,12)
      common /labpbl/ zpblran, zpblinfo
      read(*,*) ga, gascon, akap, rdbrv, acpd, adv, deltsec2
      read(*,*) sigma, sigmah, dsigma
      read(*,*) vdiff_lamm, ndheat{switch}
      do jhor=1,NHOR
       read(*,*) dp(jhor), dshfl(jhor), devap(jhor), dust3(jhor)
       read(*,*) (dt(jhor,jlev), jlev=1,NLEP)
       read(*,*) (dq(jhor,jlev), jlev=1,NLEV)
       read(*,*) (du(jhor,jlev), jlev=1,NLEV)
       read(*,*) (dv(jhor,jlev), jlev=1,NLEV)
       read(*,*) (dtdt(jhor,jlev), jlev=1,NLEV)
       read(*,*) (dqdt(jhor,jlev), jlev=1,NLEV)
       read(*,*) (dudt(jhor,jlev), jlev=1,NLEV)
       read(*,*) (dvdt(jhor,jlev), jlev=1,NLEV)
      enddo
      zt0(:,:)=dtdt(:,:)
      zq0(:,:)=dqdt(:,:)
      zu0(:,:)=dudt(:,:)
      zv0(:,:)=dvdt(:,:)
      zpblran=0.
      zpblinfo(:,:)=-1.
      call vdiff
      do jhor=1,NHOR
       write(*,'(*(es25.16e3))') (dtdt(jhor,jlev)-zt0(jhor,jlev), jlev=1,NLEV)
       write(*,'(*(es25.16e3))') (dqdt(jhor,jlev)-zq0(jhor,jlev), jlev=1,NLEV)
       write(*,'(*(es25.16e3))') (dudt(jhor,jlev)-zu0(jhor,jlev), jlev=1,NLEV)
       write(*,'(*(es25.16e3))') (dvdt(jhor,jlev)-zv0(jhor,jlev), jlev=1,NLEV)
       write(*,'(*(es25.16e3))') (dgp3d(jhor,jlev,4), jlev=1,NLEV)
       write(*,'(*(es25.16e3))') (dgp3d(jhor,jlev,14), jlev=1,NLEV)
      enddo
      do jhor=1,NHOR
       write(*,'(*(es25.16e3))') zpblran, (zpblinfo(jhor,jlev), jlev=1,12)
      enddo
      end program harness
"""
OUTPUTS = ('dtdt', 'dqdt', 'dudt', 'dvdt', 'dgp4', 'dgp14')


def compile_vdiff(folder, code, nhor, nlev, declarations: str, with_switch: bool):
    """A harness of vdiff against the stub of PlaSim's module, with the series' own declarations of the module's
    additions; with the patch it reads the scheme's three switches."""
    folder.mkdir(parents=True, exist_ok=True)
    files = {'stub.f90': STUB.format(nhor=nhor, nlev=nlev, declarations=declarations), 'vdiff.f90': code,
             'harness.f90': HARNESS.replace('{switch}', ', npbl, npblcg, npblent' if with_switch else '')}
    for name, text in files.items():
        (folder / name).write_text(text)
    subprocess.run(['gfortran', *GCM_FLAGS, '-o', 'harness', *files], cwd=folder, check=True, capture_output=True)
    return folder / 'harness'


def harness_input(c, half, cols, lamm, switches=None):
    sigma = ps.full_sigma(half)
    akap = c['gascon'] / c['acpd']
    lines = [num([c['ga'], c['gascon'], akap, c['rdbrv'], c['acpd'], c['ADV'], DTIME]),
             num(np.r_[sigma, half, np.diff(np.r_[0.0, half])]),
             f'{lamm!r} 1' + ('' if switches is None else ''.join(f' {int(s)}' for s in switches))]
    for x in cols:
        lines.append(num([x['dp'], x['dshfl'], x['devap'], x['dust3']]))
        lines += [num(x[k]) for k in ('dt', 'dq', 'du', 'dv', 'dtdt', 'dqdt', 'dudt', 'dvdt')]
    return '\n'.join(lines) + '\n'


def run_harness(exe, text, ncols):
    """The harness's rows: six of tendencies a column, then one a column of the common block's mark and record."""
    rows = subprocess.run([str(exe)], input=text, capture_output=True, text=True, check=True).stdout.strip('\n')
    rows = rows.split('\n')
    assert len(rows) == 7 * ncols
    return rows[:6 * ncols], [np.array(row.split(), float) for row in rows[6 * ncols:]]


def parse(rows, ncols):
    return [{k: np.array(rows[6 * j + i].split(), float) for i, k in enumerate(OUTPUTS)} for j in range(ncols)]


def python_vdiff(c, half, x, lamm, npbl, npblcg=1, npblent=1):
    n = half.size
    t = x['dt'][:n] + x['dtdt'] * DTIME
    q = x['dq'][:n] + x['dqdt'] * DTIME
    u = x['du'] + x['dudt'] * DTIME
    v = x['dv'] + x['dvdt'] * DTIME
    surface = None
    if npbl:
        surface = ps.surface_from_plasim(x['dshfl'], x['devap'], x['dust3'], x['dt'][n], x['dp'], x['dq'][n - 1], c)
    r = ps.vdiff(t, q, u, v, ps.full_sigma(half), half, DTIME, c, lamm=lamm, q_heat=x['dq'][:n], surface=surface,
                 countergradient=bool(npblcg), entrainment=bool(npblent))
    dsig = np.diff(np.r_[0.0, half])
    return dict(dtdt=r['dtdt'], dqdt=r['dqdt'], dudt=r['dudt'], dvdt=r['dvdt'], dgp4=r['dtdt_diffusion'],
                dgp14=r['dqdt'] * x['dp'] * dsig / c['ga'] / 1000.0, pbl=r['pbl'])


def sources(series_sources):
    """The archive's own fluxmod.f90, the series' before patch 24 and with it."""
    return (series_sources.source('fluxmod.f90', None),
            series_sources.source('fluxmod.f90', series_sources.before(PBL_PATCH)),
            series_sources.source('fluxmod.f90', PBL_PATCH))


# ------------------------------------------------------------------------------------------------------- tests

@FORTRAN
def test_the_fortran_vdiff_gives_the_python_copys_tendencies_and_record(tmp_path, series_sources):
    pristine, _, patched = sources(series_sources)
    code, declarations = routines(patched, last='pblcol'), module_additions(patched, pristine)
    seen = set()
    for i, (c, half, cols) in enumerate(cases()):
        exe = compile_vdiff(tmp_path / f'set{i}', code, len(cols), half.size, declarations, True)
        for lamm in (ps.LAMBDA_EARTH_M, ps.stretched_length(c['ga'])):
            for switches in ((0, 1, 1), (1, 1, 1), (1, 0, 1), (1, 1, 0), (1, 0, 0)):
                rows, record = run_harness(exe, harness_input(c, half, cols, lamm, switches), len(cols))
                out = parse(rows, len(cols))
                py = [python_vdiff(c, half, x, lamm, *switches) for x in cols]
                # each output's scale over the set, so a column whose tendency is round-off about nil is held to it
                scale = {k: max(np.abs(np.asarray(p[k], float)).max() for p in py) for k in OUTPUTS}
                for j, (x, f, p, rec) in enumerate(zip(cols, out, py, record)):
                    for k in OUTPUTS:
                        b = np.asarray(p[k], float)
                        assert np.allclose(f[k], b, rtol=1e-10, atol=1e-10 * scale[k]), (i, lamm, switches, j, k)
                    if not switches[0]:
                        assert rec[0] == 0.0 and np.all(rec[1:] == -1.0)       # the scheme left the record alone
                        continue
                    pb = p['pbl']
                    assert rec[0] == 1.0 and np.allclose(rec[1:], ps.info(pb), rtol=1e-10, atol=1e-300), (i, j)
                    if switches != (1, 1, 1):
                        continue
                    seen.add((pb['unstable'], pb['ustar'] > 0.0, pb['vapour_kept'],
                              pb['inversion_interface'] is not None))
                    # in unstable air the whole scheme acts: the tendencies differ from the local diffusion's, the
                    # vapour's unless the explicit step would have left it negative
                    if pb['unstable']:
                        local = python_vdiff(c, half, x, lamm, 0)
                        assert not np.allclose(local['dtdt'], p['dtdt'], rtol=1e-6, atol=0.0), (i, j)
                        if not pb['vapour_kept']:
                            assert not np.allclose(local['dqdt'], p['dqdt'], rtol=1e-6, atol=0.0), (i, j)
    # the columns reach unstable air with and without u*, stable air, an entrainment flux and a kept vapour profile
    assert {(True, True, False, True), (True, False, False, True), (False, True, False, False)} <= seen
    assert any(s[2] for s in seen)


@FORTRAN
def test_each_part_of_the_scheme_changes_the_fortran_tendencies_where_it_acts(tmp_path, series_sources):
    """On the unstable lunar column the countergradient flux and the entrainment flux each move the tendencies of
    temperature and vapour, and neither moves the wind's, which the profile alone sets."""
    pristine, _, patched = sources(series_sources)
    c, half, cols = cases()[0]
    exe = compile_vdiff(tmp_path / 'parts', routines(patched, last='pblcol'), len(cols), half.size,
                        module_additions(patched, pristine), True)
    run = lambda switches: parse(run_harness(exe, harness_input(c, half, cols, 160.0, switches), len(cols))[0],
                                 len(cols))[0]
    whole, no_cg, no_ent, local = run((1, 1, 1)), run((1, 0, 1)), run((1, 1, 0)), run((0, 1, 1))
    for part in (no_cg, no_ent):
        assert not np.allclose(part['dtdt'], whole['dtdt'], rtol=1e-6, atol=0.0)
        assert not np.allclose(part['dqdt'], whole['dqdt'], rtol=1e-6, atol=0.0)
        assert np.array_equal(part['dudt'], whole['dudt']) and np.array_equal(part['dvdt'], whole['dvdt'])
    assert not np.allclose(local['dudt'], whole['dudt'], rtol=1e-6, atol=0.0)


@FORTRAN
def test_the_fortran_vdiff_keeps_the_columns_heat_water_and_momentum(tmp_path, series_sources):
    pristine, _, patched = sources(series_sources)
    c, half, cols = cases()[0]
    exe = compile_vdiff(tmp_path / 'keep', routines(patched, last='pblcol'), len(cols), half.size,
                        module_additions(patched, pristine), True)
    dsig = np.diff(np.r_[0.0, half])
    n = half.size
    for switches in ((1, 1, 1), (1, 0, 1), (1, 1, 0)):
        rows, _ = run_harness(exe, harness_input(c, half, cols, ps.stretched_length(c['ga']), switches), len(cols))
        for x, f in zip(cols, parse(rows, len(cols))):
            # the column keeps its sums of sigma-thickness times vapour, temperature and wind to round-off of their
            # content
            for k, content in (('dqdt', x['dq'][:n]), ('dgp4', x['dt'][:n]), ('dudt', x['du']), ('dvdt', x['dv'])):
                assert abs(np.sum(dsig * f[k])) <= 1e-12 * np.sum(dsig * np.abs(content)) / DTIME, (switches, k)


@FORTRAN
def test_with_the_switch_off_the_patched_vdiff_prints_every_digit_the_old_one_prints(tmp_path, series_sources):
    pristine, before, patched = sources(series_sources)
    old, new = routines(before), routines(patched, last='pblcol')
    assert old != new and routines(patched) != old
    for i, (c, half, cols) in enumerate(cases()):
        exe_old = compile_vdiff(tmp_path / f'old{i}', old, len(cols), half.size, module_additions(before, pristine), False)
        exe_new = compile_vdiff(tmp_path / f'new{i}', new, len(cols), half.size, module_additions(patched, pristine), True)
        for lamm in (ps.LAMBDA_EARTH_M, ps.stretched_length(c['ga'])):
            a, _ = run_harness(exe_old, harness_input(c, half, cols, lamm), len(cols))
            for parts in ((0, 1, 1), (0, 0, 0)):
                b, _ = run_harness(exe_new, harness_input(c, half, cols, lamm, parts), len(cols))
                assert a == b


def test_the_patch_adds_lines_and_declares_reads_and_broadcasts_each_name_once(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PBL_PATCH))
    pristine, before, text = sources(series_sources)
    # the patch changes fluxmod.f90 alone, and removes one line, the namelist's last, which it continues
    patch = (series_sources.folder / PBL_PATCH).read_text()
    assert re.findall(r'^\+\+\+ b/(\S+)', patch, flags=re.M) == ['plasim/src/fluxmod.f90']
    removed = [line[1:] for line in patch.splitlines() if line.startswith('-') and not line.startswith('---')]
    assert removed == ['     &                ,nsimw,simw_mub,simw_mus,nwind10']
    assert text.count('       call pblnl(zt,zq,zu,zv,zkdiffm,zkdiffh)') == 1
    assert text.count('      subroutine pblcol(') == 1 and text.count('      end subroutine pblcol') == 1
    assert text.count('      common /labpbl/ zpblran,zpblinfo') == 1
    # every statement the patch adds to vdiff stands behind the switch
    vdiff_added = [line[2:] for line in difflib.ndiff(routines(before).splitlines(), routines(text).splitlines())
                   if line.startswith('+ ') and not line[2:].lstrip().startswith('!')]
    assert not [line for line in difflib.ndiff(routines(before).splitlines(), routines(text).splitlines())
                if line.startswith('- ')]
    assert vdiff_added[0].startswith('      real zt0(NHOR,NLEV),zq0(NHOR,NLEV)')
    assert vdiff_added[1:] == ['      if(npbl == 1) then', '       zt0(:,:)=zt(:,:)', '       zq0(:,:)=zq(:,:)',
                               '       call pblnl(zt,zq,zu,zv,zkdiffm,zkdiffh)', '      endif',
                               '      if(npbl == 1) zdqdt(:,1:NLEV)=(zqn(:,1:NLEV)-zq0(:,1:NLEV))/deltsec2   ! Lab',
                               '      if(npbl == 1) zdtdt(:,1:NLEV)=(ztn(:,1:NLEV)-zt0(:,1:NLEV))/deltsec2   ! Lab']
    namelist = text[text.index('      namelist/fluxmod_nl/'):text.index('      if(mypid==NROOT) then')]
    for name in INTEGERS + REALS:
        assert len(re.findall(rf'(real|integer) :: {name} = ', text)) == 1
        assert len(re.findall(rf'call mpbc[ri]\({name}\)', text)) == 1
        assert len(re.findall(rf'\b{name}\b', namelist)) == 1
    assert all(f'call mpbci({name})' in text for name in INTEGERS)
    assert all(f'call mpbcr({name})' in text for name in REALS)
    # The defaults: the scheme off and its two parts on, and the Python copy's six constants beside the gust's five.
    values = dict(re.findall(r'(?:real|integer) :: (\w+) = ([-0-9.e]+)', module_additions(text, before)))
    assert set(values) == set(INTEGERS + REALS)
    assert {name: float(values[name]) for name in INTEGERS} == dict(npbl=0.0, npblcg=1.0, npblent=1.0)
    by_fortran = {fortran: ps.PARAMETERS[key] for key, fortran in ps.FORTRAN_NAMES.items()}
    assert {name: float(values[name]) for name in REALS} == {name: by_fortran[name] for name in REALS}
    gusts = dict(re.findall(r'(?:real|integer) :: (pbl_\w+) = ([-0-9.e]+)', module_additions(before, pristine)))
    assert {name: float(v) for name, v in gusts.items()} == {n: by_fortran[n] for n in by_fortran if n not in REALS}
    # the root refuses any other value of the three switches
    assert text.count("call mpabort('fluxmod_nl: NPBL is 0") == 1 and text.count("call mpabort('fluxmod_nl: NPBLCG") == 1


@FORTRAN
def test_the_patched_fluxmod_compiles_with_plasims_modules(tmp_path, series_sources):
    compiles_with_plasims_modules(tmp_path, series_sources, PBL_PATCH)
