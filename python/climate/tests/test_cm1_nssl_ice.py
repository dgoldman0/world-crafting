"""Patch 15 of the lab's CM1 series: stock non-electrified NSSL two-moment microphysics (`module_mp_nssl_2mom.F`,
`ptype = 26` and `27`, plus single-moment `ptype = 28`) wired to `world_g` behind opt-in `nssl_gscale = 1`, with
nonspherical gravity fall-speed exponents (`nssl_ice_gexp`, `nssl_snow_gexp`) and NSSL's built-in ice controls
(`icefallopt`, `isnowfall`, `icenucopt`, `ciintmx`, `icefallfac`, `snowfallfac`) exposed in `&nssl2mom_params`
(`lab/design/cold_cloud_step1.md`, section 4).

The patch's texts keep CM1's stock defaults and `re_ice <= 125 um` cap intact, introduce zero shared writes inside
NSSL's OpenMP loop, and broadcast and echo every new entry in `param.F`. Compiled standalone from the series before
patch 15 and after it under both flag sets (CM1's `-O2` and the lab's `-O3 -march=native`), the scheme preserves
bit-for-byte identity at `nssl_gscale = 0` across mixed-phase storm, cold-anvil and random columns for both
`ptype = 26` (graupel-only) and `ptype = 27` (graupel and hail); scales cloud-droplet Stokes fall speeds, rain, cloud
ice, snow, graupel (`icdx = 6` and drag-law `icdx = 1`) and hail (`icdxhl = 6`) fall speeds analytically under
`nssl_gscale = 1`; applies nonspherical `nssl_ice_gexp` and `nssl_snow_gexp` consistently to fall speeds and
ventilation (`cireyn`/`civent` and `swvent`); scales rain ventilation (`rwvent` across `imurain = 1/3` and
`iferwisventr = 1/2`) and graupel ventilation (`hwvent`); activates every exposed NSSL ice selector; and stops at
startup on invalid entries.
"""
from concurrent.futures import ThreadPoolExecutor
import math
import os
import random
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.tests.test_cm1_rain import CPP, EARTH_G, FLAGS, MOON_G, RD, printed, values

PATCH_14 = 'patches/lab/14-morrison-ice-microphysics-switches.patch'
PATCH_15 = 'patches/lab/15-nssl-gravity-and-ice-switches.patch'
FILES = ['module_mp_nssl_2mom.F', 'param.F']
# (nssl_gscale, nssl_ice_gexp, nssl_snow_gexp, icefallopt, isnowfall, icenucopt, ciintmx, icefallfac, snowfallfac)
DEFAULTS = (0, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0)
# (hail_on, ipconc, icdx, icdxhl, imurain, iferwisventr, izwisventr, isedonly_mod, isedonly_arg)
MODES_26 = (0, 5, 6, 6, 1, 2, 2, 0, 0)
MODES_27 = (1, 5, 6, 6, 1, 2, 2, 0, 0)

DRIVER = """
program nssl_column
  ! One or more columns of CM1's stock NSSL scheme stepped without dynamics after one nssl_2mom_init call.
  use module_mp_nssl_2mom
  implicit none
  integer :: icase, ncases, n, k, levels, steps, hail_in, ipconc_in, icdx_in, icdxhl_in
  integer :: imurain_in, ifer_in, izwis_in, sedmod_in, sedarg_in, gscale_in
  integer :: icefall_in, snowfall_in, icenuc_in, has_r
  real :: step_s, gravity, igexp_in, sgexp_in, ciintmx_in, ifac_in, sfac_in
  logical :: hail_flag, do_rad
  real, allocatable, dimension(:,:,:) :: th, pii, p, w, dn, dz, qv, qc, qr, qi, qs, qh, qhl
  real, allocatable, dimension(:,:,:) :: cn, cna, cni, ccw, crw, cci, csw, chw, chl, vhw, vhl
  real, allocatable, dimension(:,:,:) :: rmh, rr, effc, effi, effs, dbz, out3d, rain, hail
  real, allocatable, dimension(:,:) :: prate, snownc, snowncv, grplnc, grplncv, hailnc, hailncv
  real, allocatable, dimension(:) :: ruh, rvh
  real :: t_in
  double precision :: tcond, tevac, tevar, train

  read(*,*) ncases, gravity
  read(*,*) hail_in, ipconc_in, icdx_in, icdxhl_in, imurain_in, ifer_in, izwis_in, sedmod_in, sedarg_in
  read(*,*) gscale_in, igexp_in, sgexp_in, icefall_in, snowfall_in, icenuc_in, ciintmx_in, ifac_in, sfac_in
  icdx = icdx_in
  icdxhl = icdxhl_in
  imurain = imurain_in
  iferwisventr = ifer_in
  izwisventr = izwis_in
  isedonly = sedmod_in
  icefallopt = icefall_in
  isnowfall = snowfall_in
  icenucopt = icenuc_in
  icefallfac = ifac_in
  snowfallfac = sfac_in
!PATCH15_SET
  hail_flag = (hail_in /= 0)
  call nssl_2mom_init(ipctmp=ipconc_in, mixphase=0, nssl_hail_on=hail_flag, nssl_density_on=.true., &
                      eqtset_tmp=2!PATCH15_INIT)

  write(*,'(a)') 'COLUMN'
  do icase = 1, ncases
    read(*,*) levels, steps, step_s
    allocate(th(1,1,levels), pii(1,1,levels), p(1,1,levels), w(1,1,levels), dn(1,1,levels), dz(1,1,levels))
    allocate(qv(1,1,levels), qc(1,1,levels), qr(1,1,levels), qi(1,1,levels), qs(1,1,levels), qh(1,1,levels), qhl(1,1,levels))
    allocate(cn(1,1,levels), cna(1,1,levels), cni(1,1,levels), ccw(1,1,levels), crw(1,1,levels), cci(1,1,levels))
    allocate(csw(1,1,levels), chw(1,1,levels), chl(1,1,levels), vhw(1,1,levels), vhl(1,1,levels))
    allocate(rmh(1,1,levels), rr(1,1,levels), effc(1,1,levels), effi(1,1,levels), effs(1,1,levels))
    allocate(dbz(1,1,levels), out3d(1,1,1), rain(1,1,1), hail(1,1,1))
    allocate(prate(1,1), snownc(1,1), snowncv(1,1), grplnc(1,1), grplncv(1,1), hailnc(1,1), hailncv(1,1))
    allocate(ruh(1), rvh(1))

    do k = 1, levels
      read(*,*) t_in, p(1,1,k), dn(1,1,k), dz(1,1,k), w(1,1,k), qv(1,1,k), qc(1,1,k), qr(1,1,k), qi(1,1,k), &
                qs(1,1,k), qh(1,1,k), qhl(1,1,k), ccw(1,1,k), crw(1,1,k), cci(1,1,k), csw(1,1,k), chw(1,1,k), chl(1,1,k)
      pii(1,1,k) = (p(1,1,k)*1.0e-5)**(287.04/1005.7)
      th(1,1,k) = t_in / pii(1,1,k)
      vhw(1,1,k) = qh(1,1,k) / 500.0
      vhl(1,1,k) = qhl(1,1,k) / 800.0
    enddo
    cn = qccn
    cna = 0.0; cni = 0.0; rmh = 1.0; rr = dn; ruh = 1.0; rvh = 1.0
    effc = 0.0; effi = 0.0; effs = 0.0; dbz = 0.0; out3d = 0.0
    rain = 0.0; hail = 0.0; prate = 0.0
    snownc = 0.0; snowncv = 0.0; grplnc = 0.0; grplncv = 0.0; hailnc = 0.0; hailncv = 0.0
    tcond = 0.0d0; tevac = 0.0d0; tevar = 0.0d0; train = 0.0d0
    has_r = 1; do_rad = .true.

    do n = 1, steps
      if (hail_flag) then
        call nssl_2mom_driver(th=th, qv=qv, qc=qc, qr=qr, qi=qi, qs=qs, qh=qh, qhl=qhl, &
                              cn=cn, cna=cna, cni=cni, ccw=ccw, crw=crw, cci=cci, csw=csw, chw=chw, chl=chl, &
                              vhw=vhw, vhl=vhl, pii=pii, p=p, w=w, dn=dn, dz=dz, dtp=step_s, itimestep=n, &
                              rain=rain, hail=hail, nrain=1, prate=prate, &
                              snownc=snownc, snowncv=snowncv, grplnc=grplnc, grplncv=grplncv, &
                              hailnc=hailnc, hailncv=hailncv, dbz=dbz, ruh=ruh, rvh=rvh, rmh=rmh, &
                              dx=1000.0, dy=1000.0, tcond=tcond, tevac=tevac, tevar=tevar, train=train, rr=rr, &
                              re_cloud=effc, re_ice=effi, re_snow=effs, &
                              has_reqc=has_r, has_reqi=has_r, has_reqs=has_r, dorad=do_rad, diagflag=.false., &
                              isedonly_in=sedarg_in, &
                              ib3d=1, ie3d=1, jb3d=1, je3d=1, kb3d=1, ke3d=1, nout3d=1, out3d=out3d, &
                              ims=1, ime=1, jms=1, jme=1, kms=1, kme=levels, &
                              its=1, ite=1, jts=1, jte=1, kts=1, kte=levels)
      else
        call nssl_2mom_driver(th=th, qv=qv, qc=qc, qr=qr, qi=qi, qs=qs, qh=qh, &
                              cn=cn, cna=cna, cni=cni, ccw=ccw, crw=crw, cci=cci, csw=csw, chw=chw, &
                              vhw=vhw, pii=pii, p=p, w=w, dn=dn, dz=dz, dtp=step_s, itimestep=n, &
                              rain=rain, hail=hail, nrain=1, prate=prate, &
                              snownc=snownc, snowncv=snowncv, grplnc=grplnc, grplncv=grplncv, &
                              dbz=dbz, ruh=ruh, rvh=rvh, rmh=rmh, &
                              dx=1000.0, dy=1000.0, tcond=tcond, tevac=tevac, tevar=tevar, train=train, rr=rr, &
                              re_cloud=effc, re_ice=effi, re_snow=effs, &
                              has_reqc=has_r, has_reqi=has_r, has_reqs=has_r, dorad=do_rad, diagflag=.false., &
                              isedonly_in=sedarg_in, &
                              ib3d=1, ie3d=1, jb3d=1, je3d=1, kb3d=1, ke3d=1, nout3d=1, out3d=out3d, &
                              ims=1, ime=1, jms=1, jme=1, kms=1, kme=levels, &
                              its=1, ite=1, jts=1, jte=1, kts=1, kte=levels)
      endif
    enddo
    write(*,'(a)') 'CASE'
    call show('th', th(1,1,:)); call show('qv', qv(1,1,:)); call show('qc', qc(1,1,:)); call show('qr', qr(1,1,:))
    call show('qi', qi(1,1,:)); call show('qs', qs(1,1,:)); call show('qh', qh(1,1,:)); call show('qhl', qhl(1,1,:))
    call show('ccw', ccw(1,1,:)); call show('crw', crw(1,1,:)); call show('cci', cci(1,1,:))
    call show('csw', csw(1,1,:)); call show('chw', chw(1,1,:)); call show('chl', chl(1,1,:))
    call show('effc', effc(1,1,:)); call show('effi', effi(1,1,:)); call show('effs', effs(1,1,:))
    call show('rain', rain(1,1,:)); call show('snownc', snownc(1,:))
    call show('grplnc', grplnc(1,:)); call show('hailnc', hailnc(1,:))
    deallocate(th, pii, p, w, dn, dz, qv, qc, qr, qi, qs, qh, qhl)
    deallocate(cn, cna, cni, ccw, crw, cci, csw, chw, chl, vhw, vhl)
    deallocate(rmh, rr, effc, effi, effs, dbz, out3d, rain, hail)
    deallocate(prate, snownc, snowncv, grplnc, grplncv, hailnc, hailncv, ruh, rvh)
  enddo
contains
  subroutine show(name, vals)
    character(len=*), intent(in) :: name
    real, intent(in) :: vals(:)
    write(*,'(a,*(1x,z8.8))') name, vals
  end subroutine show
end program nssl_column
"""

PATCH15_SET = (
    '  nssl_gscale = gscale_in\n'
    '  nssl_ice_gexp = igexp_in\n'
    '  nssl_snow_gexp = sgexp_in\n'
    '  ciintmx = ciintmx_in'
)
PATCH15_INIT = ', outfile=6, grv_in=gravity, dowr_in=.true.'


@pytest.fixture(scope='module')
def nssl_columns(cm1_series, tmp_path_factory):
    """Compile stock NSSL before patch 15 and after patch 15 under CM1's -O2 and the lab's -O3 -march=native."""
    if shutil.which('gfortran') is None or shutil.which('cpp') is None:
        pytest.skip('gfortran or cpp is missing')

    def one(job):
        through, name, flags, pset, pinit, folder = job
        (folder / 'namelist.input').write_text('')
        (folder / 'module_mp_nssl_2mom.F').write_text(
            cm1_series.source('module_mp_nssl_2mom.F', through), encoding='latin-1'
        )
        done = subprocess.run([*CPP, 'module_mp_nssl_2mom.F'], cwd=folder, check=True, capture_output=True,
                              encoding='latin-1')
        (folder / 'module_mp_nssl_2mom.f90').write_text(done.stdout, encoding='latin-1')
        driver = DRIVER.replace('!PATCH15_SET', pset).replace('!PATCH15_INIT', pinit)
        (folder / 'driver.f90').write_text(driver)
        res = subprocess.run(['gfortran', *flags, 'module_mp_nssl_2mom.f90', 'driver.f90', '-o', 'column'],
                             cwd=folder, capture_output=True, text=True)
        if res.returncode:
            raise RuntimeError(res.stderr[-1200:])
        return (through, name), folder / 'column'

    jobs = [(through, name, flags, pset, pinit, tmp_path_factory.mktemp('nssl_col'))
            for through, pset, pinit in ((PATCH_14, '', ''), (PATCH_15, PATCH15_SET, PATCH15_INIT))
            for name, flags in FLAGS.items()]
    with ThreadPoolExecutor(4) as pool:
        return dict(pool.map(one, jobs))


def _fmt(x):
    if isinstance(x, int):
        return str(x)
    if isinstance(x, float) and math.isnan(x):
        return 'NaN'
    return repr(float(x))


def run_batch(exe, cases, gravity, settings=DEFAULTS, modes=MODES_26):
    """Run one or more `(rows, steps, step_s)` columns after one `nssl_2mom_init` call."""
    parts = [f'{len(cases)} {_fmt(gravity)}\n',
             ' '.join(str(x) for x in modes) + '\n',
             ' '.join(_fmt(x) for x in settings) + '\n']
    for rows, steps, step_s in cases:
        parts.append(f'{len(rows)} {steps} {_fmt(step_s)}\n')
        parts.extend(' '.join(repr(float(x)) for x in row) + '\n' for row in rows)
    done = subprocess.run([str(exe)], input=''.join(parts), capture_output=True, text=True, cwd=exe.parent,
                          env={**os.environ, 'OMP_NUM_THREADS': '1'})
    if done.returncode or 'COLUMN\n' not in done.stdout:
        raise RuntimeError(done.stdout[-600:] + done.stderr[-600:])
    head, _, body = done.stdout.partition('COLUMN\n')
    chunks = [c.strip() for c in body.split('CASE\n') if c.strip()]
    parsed = [{line.split()[0]: line.split()[1:] for line in chunk.splitlines()} for chunk in chunks]
    return head, parsed


def run(exe, rows, steps, step_s, gravity, settings=DEFAULTS, modes=MODES_26):
    head, batch = run_batch(exe, [(rows, steps, step_s)], gravity, settings, modes)
    return head, batch[0]


def qvs_bolton(t, p):
    """NSSL default Bolton liquid saturation mixing ratio (iqvsopt = 1, module_mp_nssl_2mom.F:1000-1002, 1659, 3100)."""
    es = 611.2 * math.exp(17.67 * (t - 273.15) / (t - 29.65))
    return 0.622 * es / (p - es)


def qvi_nssl(t, p):
    """NSSL ice saturation mixing ratio (module_mp_nssl_2mom.F:995, 997, 3054, 3102)."""
    return (380.0 / p) * math.exp(21.87455 * (t - 273.15) / (t - 7.66))


def nssl_level(t, p, *, rhw=None, rhi=None, dz=500.0, w=0.0, qc=0.0, qr=0.0, qi=0.0, qs=0.0, qh=0.0, qhl=0.0,
               ccw=0.0, crw=0.0, cci=0.0, csw=0.0, chw=0.0, chl=0.0):
    """One NSSL column level with number mixing ratios (#/kg) for all six hydrometeor species."""
    if rhi is not None:
        qv = rhi * qvi_nssl(t, p)
    elif rhw is not None:
        qv = rhw * qvs_bolton(t, p)
    else:
        qv = qvi_nssl(t, p) if t < 273.15 else qvs_bolton(t, p)
    rho = p / (RD * t * (1.0 + 0.608 * qv))
    return (t, p, rho, dz, w, qv, qc, qr, qi, qs, qh, qhl, ccw, crw, cci, csw, chw, chl)


def storm_column():
    """Forty mixed-phase levels spanning 215 to 295 K with cloud water, rain, cloud ice, snow, graupel and hail."""
    rows = []
    for k in range(40):
        t = 295.0 - 2.0 * k
        p = 95000.0 * math.exp(-k * 0.055)
        qc = 8.0e-4 if 4 <= k <= 18 else 0.0
        qr = 1.2e-3 if k <= 14 else 0.0
        qi = 2.0e-4 if k >= 18 else 0.0
        qs = 6.0e-4 if 12 <= k <= 30 else 0.0
        qh = 8.0e-4 if 6 <= k <= 24 else 0.0
        qhl = 5.0e-4 if 4 <= k <= 18 else 0.0
        rows.append(nssl_level(t, p, rhw=1.01 if 5 <= k <= 16 else 0.80, dz=400.0, w=1.5 if k < 25 else 0.2,
                               qc=qc, qr=qr, qi=qi, qs=qs, qh=qh, qhl=qhl,
                               ccw=1.0e8 if qc else 0.0, crw=2.0e3 if qr else 0.0,
                               cci=2.0e5 if qi else 0.0, csw=5.0e3 if qs else 0.0,
                               chw=2.0e2 if qh else 0.0, chl=2.0e1 if qhl else 0.0))
    return rows


def cold_anvil_column():
    """Twenty cold upper-tropospheric levels spanning 210 to 248 K with droplets, supersaturation, ice and snow."""
    rows = []
    for k in range(20):
        t = 248.0 - 2.0 * k
        p = 35000.0 * math.exp(-k * 0.06)
        rhi = 1.25 if k >= 8 else 0.92
        qc = 3.0e-4 if 5 <= k <= 9 else 0.0
        qi = 1.5e-4 if k >= 3 else 0.0
        qs = 2.0e-4 if k <= 12 else 0.0
        rows.append(nssl_level(t, p, rhi=rhi, dz=800.0, w=0.8,
                               qc=qc, qi=qi, qs=qs,
                               ccw=8.0e7 if qc else 0.0,
                               cci=3.0e5 if qi else 0.0,
                               csw=4.0e3 if qs else 0.0))
    return rows


def random_nssl_column(rng, levels=20):
    rows = []
    for k in range(levels):
        t = 292.0 - 4.0 * k + rng.uniform(-2.0, 2.0)
        p = 92000.0 * math.exp(-k * 0.08)
        qc = rng.uniform(0.0, 6.0e-4) if t > 235.0 and rng.random() < 0.5 else 0.0
        qr = rng.uniform(0.0, 1.0e-3) if t > 265.0 and rng.random() < 0.5 else 0.0
        qi = rng.uniform(0.0, 2.0e-4) if t < 268.0 and rng.random() < 0.6 else 0.0
        qs = rng.uniform(0.0, 5.0e-4) if t < 275.0 and rng.random() < 0.6 else 0.0
        qh = rng.uniform(0.0, 5.0e-4) if rng.random() < 0.4 else 0.0
        qhl = rng.uniform(0.0, 3.0e-4) if rng.random() < 0.3 else 0.0
        rows.append(nssl_level(t, p, rhw=rng.uniform(0.55, 1.02), dz=500.0, w=rng.uniform(-0.5, 2.5),
                               qc=qc, qr=qr, qi=qi, qs=qs, qh=qh, qhl=qhl,
                               ccw=rng.uniform(2.0e7, 2.0e8) if qc else 0.0,
                               crw=rng.uniform(5.0e2, 5.0e3) if qr else 0.0,
                               cci=rng.uniform(5.0e4, 5.0e5) if qi else 0.0,
                               csw=rng.uniform(1.0e3, 1.0e4) if qs else 0.0,
                               chw=rng.uniform(5.0e1, 5.0e2) if qh else 0.0,
                               chl=rng.uniform(5.0, 5.0e1) if qhl else 0.0))
    return rows


# 1. Static patch structure, namelist wiring, and OpenMP thread-safety checks.

def test_the_nssl_patch_ends_the_labs_series(cm1_series):
    assert cm1_series.names[-1] == PATCH_15 and cm1_series.before(PATCH_15) == PATCH_14
    text = (cm1_series.folder / PATCH_15).read_text(encoding='latin-1')
    assert re.findall(r'^\+\+\+ b/src/(\S+)', text, flags=re.M) == FILES
    for line in cm1_series.added(PATCH_15):
        assert len(line) <= 120, line
        for mark in ('TERLUNA_', '//', '/*', '#'):
            assert mark not in line, line
        assert 'terluna' not in line.lower().split('!')[0], line


def test_each_nssl_entry_is_declared_exposed_broadcast_and_wired(cm1_series):
    nssl, param = (cm1_series.source(name, PATCH_15) for name in FILES)
    for decl in ('  integer, public :: nssl_gscale = 0 ', '  real,    public :: nssl_ice_gexp = 0.0 ',
                 '  real,    public :: nssl_snow_gexp = 0.0 ', '  integer, public :: icefallopt = 3 ',
                 '  integer, public :: isnowfall = 2 ', '  integer, public :: icenucopt = 1 ',
                 '  real   , public  :: ciintmx = 1.0e6 ', '  real, public    :: icefallfac = 1.0 ',
                 '  real, public    :: snowfallfac = 1.0 '):
        assert nssl.count(decl) == 1, decl
    assert '      real :: gr = 9.8   ! Lab' in nssl
    assert '      real, parameter :: lab_g_earth = 9.81   ! Lab' in nssl
    assert '      gr = 9.8\n' not in nssl
    # Stock re_ice <= 125 um cap (clear of RRTMG's 140 um Fu table limit, defect B23) stays untouched.
    assert nssl.count('re_ice(ix,jy,kz)   = MAX(10.01E-6, MIN(t2(ix,1,kz), 125.E-6))') == 1
    for msg in ("STOP 'Lab nssl: nssl_gscale must be 0 or 1'",
                "STOP 'Lab nssl: nssl_ice_gexp must be zero or positive'",
                "STOP 'Lab nssl: nssl_snow_gexp must be zero or positive'",
                "STOP 'Lab nssl: nssl_ice_gexp and nssl_snow_gexp require nssl_gscale = 1'",
                "STOP 'Lab nssl: icefallopt must be 1, 2 or 3'",
                "STOP 'Lab nssl: isnowfall must be 1, 2 or 3'",
                "STOP 'Lab nssl: icenucopt must be 1, 2, 3 or 4'",
                "STOP 'Lab nssl: ciintmx must be positive'",
                "STOP 'Lab nssl: icefallfac must be positive'",
                "STOP 'Lab nssl: snowfallfac must be positive'",
                "STOP 'Lab nssl: grv_in must be positive'"):
        assert nssl.count(msg) == 1, msg
    nml_block = param[param.index('      NAMELIST /nssl2mom_params/'):
                      param.index('!--------------------------------------------------------------\n\n#ifdef MPI')]
    use_block = param[param.index('      use module_mp_nssl_2mom, only:'):param.index('      use goddard_module')]
    for name, mpi_type in (('icefallopt', 'MPI_INTEGER'), ('isnowfall', 'MPI_INTEGER'), ('icenucopt', 'MPI_INTEGER'),
                           ('ciintmx', 'MPI_REAL'), ('icefallfac', 'MPI_REAL'), ('snowfallfac', 'MPI_REAL'),
                           ('nssl_gscale', 'MPI_INTEGER'), ('nssl_ice_gexp', 'MPI_REAL'),
                           ('nssl_snow_gexp', 'MPI_REAL')):
        assert re.search(rf'\b{name}\b', use_block), name
        assert re.search(rf'\b{name}\b', nml_block), name
        assert re.search(rf'call MPI_BCAST\({name} *,1,{mpi_type} *,0,MPI_COMM_WORLD,ierr\)', param), name
    assert param.count('write(outfile,NML=nssl2mom_params)') == 1
    assert param.count('outfile=outfile,grv_in=g,dowr_in=dowr)') == 3


def test_nssl_openmp_loop_stays_free_of_new_shared_writes(cm1_series):
    """Every module variable added or made mutable by patch 15 is assigned inside nssl_2mom_init alone and stays
    strictly read-only inside nssl_2mom_driver's OpenMP parallel region."""
    nssl = cm1_series.source('module_mp_nssl_2mom.F', PATCH_15)
    init_start = nssl.index('       SUBROUTINE nssl_2mom_init(')
    init_end = nssl.index('END SUBROUTINE nssl_2mom_init')
    outside_init = nssl[init_end:]
    module_vars = ('gr', 'lab_g', 'lab_gratio', 'lab_ice_gexp', 'lab_snow_gexp', 'lab_gfac_r', 'lab_gfac_i',
                   'lab_gfac_s', 'lab_ar', 'lab_axr', 'lab_cs_vent', 'lab_zw_vent',
                   'nssl_gscale', 'nssl_ice_gexp', 'nssl_snow_gexp')
    gam_start = outside_init.index('        SUBROUTINE GAMMADP(')
    gam_end = outside_init.index('        END SUBROUTINE GAMMADP')
    checked = outside_init[:gam_start] + outside_init[gam_end:]
    for line in checked.splitlines():
        code = line.split('!')[0].strip().lower()
        if not code:
            continue
        for var in module_vars:
            assert not re.match(rf'^{var}\s*=(?!=)', code), (var, line)
    assert init_start < init_end


# 2. Bit-for-byte identity at defaults (nssl_gscale = 0).

def test_a_column_keeps_its_bits_at_the_defaults(nssl_columns):
    """Mixed-phase storm, cold-anvil and random columns match patch 14 bit for bit at nssl_gscale = 0 for both
    ptype = 26 (graupel-only) and ptype = 27 (graupel and hail), at lunar and Earth gravity, under CM1's -O2 and the
    lab's -O3 -march=native, while keeping re_ice <= 125 um."""
    rng = random.Random(20261210)
    cases = [(storm_column(), 20, 6.0), (cold_anvil_column(), 20, 10.0)] + [
        (random_nssl_column(rng), 10, 8.0) for _ in range(4)
    ]
    for flags in FLAGS:
        for modes in (MODES_26, MODES_27):
            for gravity in (MOON_G, EARTH_G):
                before = run_batch(nssl_columns[PATCH_14, flags], cases, gravity, DEFAULTS, modes)[1]
                after = run_batch(nssl_columns[PATCH_15, flags], cases, gravity, DEFAULTS, modes)[1]
                assert after == before, (flags, modes[0], gravity)
    # Confirm re_ice stays within stock [10.01, 125.0] um bounds on the cold anvil column.
    anvil = run(nssl_columns[PATCH_15, 'cm1'], cold_anvil_column(), 20, 10.0, MOON_G, DEFAULTS, MODES_26)[1]
    effi = values(anvil['effi'])
    assert np.all(effi >= 10.0e-6) and np.all(effi <= 125.01e-6)
    # Confirm nssl_gscale = 1 at lunar gravity actively changes the storm column.
    base = run(nssl_columns[PATCH_15, 'cm1'], storm_column(), 10, 6.0, MOON_G, DEFAULTS, MODES_27)[1]
    scaled = run(nssl_columns[PATCH_15, 'cm1'], storm_column(), 10, 6.0, MOON_G,
                 (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MODES_27)[1]
    assert scaled != base


# 3. Analytical gravity fall-speed scaling across all six hydrometeor species and nonspherical exponents.

def test_nssl_gscale_scales_all_hydrometeor_fall_speeds_analytically(nssl_columns):
    """At lunar gravity, nssl_gscale = 1 matches closed-form (g/9.81)**p in echoed initialization diagnostics and in
    single-step pure sedimentation fluxes across cloud droplets (Stokes ~ g), rain (0.6), cloud ice (icefallopt 1-3
    and nonspherical nssl_ice_gexp), snow (isnowfall 1-3 and nonspherical nssl_snow_gexp), graupel (icdx = 6 and
    drag-law icdx = 1), and hail (icdxhl = 6). At 9.81 m/s2, nonspherical exponents match spherical bits identically."""
    exe = nssl_columns[PATCH_15, 'cm1']
    gr_moon = MOON_G / EARTH_G

    # (a) Echoed init factors across icefallopt, isnowfall, and nonspherical exponents.
    echo_rows = [nssl_level(250.0, 50000.0, rhi=1.0, dz=500.0) for _ in range(3)]
    for icefall, isnow, igexp, sgexp, want_pi, want_ps in (
        (3, 2, 0.0, 0.0, (0.55 + 1.0) / 3.0, (0.42 + 1.0) / 3.0),
        (2, 1, 0.0, 0.0, (0.6635 + 1.0) / 3.0, (0.25 + 1.0) / 3.0),
        (1, 3, 0.0, 0.0, (1.415 + 1.0) / 3.0, (3.0 * 0.2635 + 1.0) / 3.0),
        (3, 2, 0.627, 0.670, 0.627, 0.670),
        (3, 2, 0.775, 0.676, 0.775, 0.676),
    ):
        head = run(exe, echo_rows, 1, 1.0, MOON_G,
                   (1, igexp, sgexp, icefall, isnow, 1, 1.0e6, 1.0, 1.0), MODES_26)[0]
        assert re.search(rf'Lab nssl: gscale\s+1\s+gr\s+\S+\s+icefallopt\s+{icefall}\s+isnowfall\s+{isnow}\s+icenucopt\s+1\b',
                         head)
        got_main = printed(head, 'Lab nssl: gscale')  # floats on line: [gr, ciintmx]
        got_fall = printed(head, 'Lab nssl fall: gfac_r')
        assert got_main == pytest.approx([MOON_G, 1.0e6], rel=2e-6)
        want_fall = [gr_moon**0.6, gr_moon**want_pi, gr_moon**want_ps, want_pi, want_ps, 1.0, 1.0]
        assert got_fall == pytest.approx(want_fall, rel=2e-6), (icefall, isnow, igexp, sgexp)

    # (b) Pure sedimentation (isedonly = 1, isedonly_in = 0) from level k=2 into empty k=1 (exact flux ~ vtxbar).
    def species_rows(species):
        t = 280.0 if species in ('qc', 'qr') else 235.0
        p = 80000.0 if species in ('qc', 'qr') else 30000.0
        kw_top = dict(dz=500.0)
        if species == 'qc':
            kw_top.update(qc=5.0e-4, ccw=5.0e5)
            return [nssl_level(t, p, rhw=0.0, dz=500.0), nssl_level(t, p, **kw_top), nssl_level(t, p, dz=500.0)]
        elif species == 'qr':
            kw_top.update(qr=5.0e-4, crw=1.0e3)
        elif species == 'qi':
            kw_top.update(qi=2.0e-4, cci=2.0e5)
        elif species == 'qs':
            kw_top.update(qs=4.0e-4, csw=3.0e3)
        elif species == 'qh':
            kw_top.update(qh=5.0e-4, chw=2.0e2)
        elif species == 'qhl':
            kw_top.update(qhl=5.0e-4, chl=2.0e1)
        return [nssl_level(t, p, dz=500.0), nssl_level(t, p, **kw_top), nssl_level(t, p, dz=500.0)]

    def sed_batch(species_list, settings, gravity=MOON_G, modes=(1, 5, 6, 6, 1, 2, 2, 1, 0)):
        cases = [(species_rows(sp), 1, 0.5) for sp in species_list]
        outs = run_batch(exe, cases, gravity, settings, modes)[1]
        fluxes = {}
        for sp, (rows, _, _), out in zip(species_list, cases, outs):
            if sp == 'qc':
                # Total water (qc + qv) gained by k=1 cancels any 1e-9 NUCOND saturation rounding identically.
                fluxes[sp] = float(values(out['qc'])[0] + values(out['qv'])[0] - rows[0][5])
            else:
                fluxes[sp] = float(values(out[sp])[0])
        return fluxes

    all_sp = ('qc', 'qr', 'qi', 'qs', 'qh', 'qhl')
    stock_all = sed_batch(all_sp, DEFAULTS)
    moon_all = sed_batch(all_sp, (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), gravity=MOON_G)
    earth981_qc = sed_batch(('qc',), (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), gravity=EARTH_G)['qc']

    # Cloud droplets (Stokes: v ~ gr), rain (0.6), default cloud ice (0.517), default snow (0.473), graupel & hail icdx=6.
    b_graup = 0.5 * (0.60572 + 0.60066)
    b_hail = 0.5 * (0.59330 + 0.59048)
    assert stock_all['qc'] > 0.0 and (moon_all['qc'] / stock_all['qc']) == pytest.approx(MOON_G / 9.8, rel=5e-4)
    assert (earth981_qc / stock_all['qc']) == pytest.approx(EARTH_G / 9.8, rel=5e-4)
    assert (moon_all['qr'] / stock_all['qr']) == pytest.approx(gr_moon**0.6, rel=2e-4)
    assert (moon_all['qi'] / stock_all['qi']) == pytest.approx(gr_moon**((0.55 + 1.0) / 3.0), rel=2e-4)
    assert (moon_all['qs'] / stock_all['qs']) == pytest.approx(gr_moon**((0.42 + 1.0) / 3.0), rel=2e-4)
    assert (moon_all['qh'] / stock_all['qh']) == pytest.approx(gr_moon**((b_graup + 1.0) / 3.0), rel=2e-4)
    assert (moon_all['qhl'] / stock_all['qhl']) == pytest.approx(gr_moon**((b_hail + 1.0) / 3.0), rel=2e-4)

    # Other icefallopt (1, 2) and isnowfall (1, 3) spherical branches.
    for icefall, bi, isnow, bs in ((1, 1.415, 1, 0.25), (2, 0.6635, 3, 3.0 * 0.2635)):
        st = sed_batch(('qi', 'qs'), (0, 0.0, 0.0, icefall, isnow, 1, 1.0e6, 1.0, 1.0))
        sc = sed_batch(('qi', 'qs'), (1, 0.0, 0.0, icefall, isnow, 1, 1.0e6, 1.0, 1.0))
        assert (sc['qi'] / st['qi']) == pytest.approx(gr_moon**((bi + 1.0) / 3.0), rel=2e-4), icefall
        assert (sc['qs'] / st['qs']) == pytest.approx(gr_moon**((bs + 1.0) / 3.0), rel=2e-4), isnow

    # Nonspherical Table 2.3 habits for default icefallopt = 3 and isnowfall = 2.
    for igexp, want_i_extra, sgexp, want_s_extra in ((0.627, 1.22, 0.670, 1.42), (0.775, 1.59, 0.676, 1.44)):
        ns = sed_batch(('qi', 'qs'), (1, igexp, sgexp, 3, 2, 1, 1.0e6, 1.0, 1.0))
        assert (ns['qi'] / stock_all['qi']) == pytest.approx(gr_moon**igexp, rel=2e-4), igexp
        assert (moon_all['qi'] / ns['qi']) == pytest.approx(want_i_extra, rel=5e-3), igexp
        assert (ns['qs'] / stock_all['qs']) == pytest.approx(gr_moon**sgexp, rel=2e-4), sgexp
        assert (moon_all['qs'] / ns['qs']) == pytest.approx(want_s_extra, rel=5e-3), sgexp

    # Drag-law graupel icdx = 1 (v ~ sqrt(gr)): scales as (MOON_G / 9.8)**0.5 without double-scaling.
    modes_drag = (0, 5, 1, 1, 1, 2, 2, 1, 0)
    qh_drag_0 = sed_batch(('qh',), DEFAULTS, modes=modes_drag)['qh']
    qh_drag_1 = sed_batch(('qh',), (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), modes=modes_drag)['qh']
    assert qh_drag_0 > 0.0 and (qh_drag_1 / qh_drag_0) == pytest.approx((MOON_G / 9.8)**0.5, rel=2e-4)

    # At Earth gravity (9.81 m/s2), positive nonspherical exponents return bit-identical output to spherical, and a
    # droplet-free column with icdx = 6 returns bit-identical output between nssl_gscale = 0 and 1.
    dry_ice_rows = [nssl_level(235.0, 30000.0, rhi=1.15, dz=500.0, qi=1.0e-4, qs=2.0e-4, qh=2.0e-4,
                               cci=2.0e5, csw=3.0e3, chw=1.0e2) for _ in range(4)]
    earth_g0 = run(exe, dry_ice_rows, 5, 10.0, EARTH_G, DEFAULTS, MODES_26)[1]
    earth_g1 = run(exe, dry_ice_rows, 5, 10.0, EARTH_G, (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MODES_26)[1]
    earth_ns = run(exe, dry_ice_rows, 5, 10.0, EARTH_G, (1, 0.775, 0.676, 3, 2, 1, 1.0e6, 1.0, 1.0), MODES_26)[1]
    assert earth_g1 == earth_g0 and earth_ns == earth_g0


# 4. Ventilation scaling across rain (rwvent), cloud ice (cireyn), snow (swvent), and graupel (hwvent).

def test_nssl_gscale_scales_rain_ice_snow_and_graupel_ventilation(nssl_columns):
    """With sedimentation disabled (isedonly_in = 1), single-step evaporation/deposition/sublimation verifies that
    nssl_gscale = 1 scales rain ventilation rwvent (across imurain=1 iferwisventr=2, imurain=1 iferwisventr=1, and
    imurain=3 izwisventr=2), cloud-ice ventilation cireyn/civent (including nonspherical nssl_ice_gexp), snow
    ventilation swvent (including nonspherical nssl_snow_gexp), and graupel ventilation hwvent (both icdx=6 and
    drag-law icdx=1)."""
    exe = nssl_columns[PATCH_15, 'cm1']
    gr_moon = MOON_G / EARTH_G

    # (a) Rain evaporation in subsaturated air across all three two-moment rwvent branches.
    rain_rows = [nssl_level(290.0, 90000.0, rhw=0.65, dz=500.0, qr=1.0e-3, crw=5.0e2) for _ in range(4)]
    for imurain, ifer, izwis in ((1, 2, 2), (1, 1, 2), (3, 2, 2)):
        modes = (0, 5, 6, 6, imurain, ifer, izwis, 0, 1)
        qr_0 = values(run(exe, rain_rows, 1, 1.0, MOON_G, DEFAULTS, modes)[1]['qr'])[1]
        qr_1 = values(run(exe, rain_rows, 1, 1.0, MOON_G, (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), modes)[1]['qr'])[1]
        evap_0, evap_1 = 1.0e-3 - qr_0, 1.0e-3 - qr_1
        ratio = evap_1 / evap_0
        assert evap_0 > 0.0 and (gr_moon**0.3) < ratio < 0.85, (imurain, ifer, izwis, ratio)

    # (b) Cloud-ice deposition (cireyn/civent), snow sublimation (swvent), and graupel sublimation (icdx=6 hwvent)
    # batched per settings so nssl_2mom_init runs only 3 times across all three species.
    ice_rows = [nssl_level(230.0, 30000.0, rhi=1.20, dz=500.0, qi=2.0e-4, cci=2.5e4) for _ in range(4)]
    snow_rows = [nssl_level(255.0, 50000.0, rhi=0.70, dz=500.0, qs=5.0e-4, csw=2.0e3) for _ in range(4)]
    graup_rows = [nssl_level(260.0, 60000.0, rhi=0.70, dz=500.0, qh=6.0e-4, chw=1.0e2) for _ in range(4)]
    vent_cases = [(ice_rows, 1, 0.2), (snow_rows, 1, 1.0), (graup_rows, 1, 1.0)]
    modes_nosed = (0, 5, 6, 6, 1, 2, 2, 0, 1)
    out_0 = run_batch(exe, vent_cases, MOON_G, DEFAULTS, modes_nosed)[1]
    out_sph = run_batch(exe, vent_cases, MOON_G, (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), modes_nosed)[1]
    out_ns = run_batch(exe, vent_cases, MOON_G, (1, 0.775, 0.670, 3, 2, 1, 1.0e6, 1.0, 1.0), modes_nosed)[1]

    # Cloud-ice deposition matches analytical civent(cireyn * lab_gfac_i) / civent(cireyn).
    dep_0 = (values(out_0[0]['qi'])[1] + values(out_0[0]['qs'])[1]) - 2.0e-4
    dep_sph = (values(out_sph[0]['qi'])[1] + values(out_sph[0]['qs'])[1]) - 2.0e-4
    dep_ns = (values(out_ns[0]['qi'])[1] + values(out_ns[0]['qs'])[1]) - 2.0e-4
    rho_i = ice_rows[1][2]
    d_i = 0.1871 * (8.0e-9 ** 0.3429)
    cireyn_0 = (1.258e4 * d_i**2.331 + 5.662e4 * d_i**2.373) / (0.8241 * d_i**(-0.042) + 1.70)
    advisc = 1.832e-5 * (416.16 / (230.0 + 120.0)) * ((230.0 / 296.16) ** 1.5)
    akvisc = advisc / rho_i
    wvdf = 2.11e-5 * ((230.0 / 273.15) ** 1.94) * (101325.0 / 30000.0)
    schm = akvisc / wvdf
    def civent_fn(fac):
        x = (schm ** (1.0 / 3.0)) * ((cireyn_0 * fac / akvisc) ** 0.5)
        return 1.0 + 0.14 * x**2 if x < 1.0 else 0.86 + 0.28 * x
    want_sph = civent_fn(gr_moon ** ((0.55 + 1.0) / 3.0)) / civent_fn(1.0)
    want_ns = civent_fn(gr_moon ** 0.775) / civent_fn(1.0)
    assert dep_0 > 0.0 and want_ns < want_sph < 0.90
    assert (dep_sph / dep_0) == pytest.approx(want_sph, rel=2e-2)
    assert (dep_ns / dep_0) == pytest.approx(want_ns, rel=2e-2)

    # Snow sublimation slows with spherical and slows further with nssl_snow_gexp = 0.670.
    sub_s0 = 5.0e-4 - values(out_0[1]['qs'])[1]
    sub_ssph = 5.0e-4 - values(out_sph[1]['qs'])[1]
    sub_sns = 5.0e-4 - values(out_ns[1]['qs'])[1]
    assert sub_s0 > sub_ssph > sub_sns > 0.0
    assert (sub_ssph / sub_s0) < 0.88 and (sub_sns / sub_ssph) < 0.95

    # Graupel sublimation slows for icdx = 6 (scaled axx) and for drag-law icdx = 1 (module gr).
    sub_g6_0 = 6.0e-4 - values(out_0[2]['qh'])[1]
    sub_g6_1 = 6.0e-4 - values(out_sph[2]['qh'])[1]
    assert sub_g6_0 > 0.0 and 0.55 < (sub_g6_1 / sub_g6_0) < 0.85
    modes_g1 = (0, 5, 1, 1, 1, 2, 2, 0, 1)
    qh_1_0 = values(run(exe, graup_rows, 1, 1.0, MOON_G, DEFAULTS, modes_g1)[1]['qh'])[1]
    qh_1_1 = values(run(exe, graup_rows, 1, 1.0, MOON_G, (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), modes_g1)[1]['qh'])[1]
    assert (6.0e-4 - qh_1_0) > 0.0 and 0.55 < ((6.0e-4 - qh_1_1) / (6.0e-4 - qh_1_0)) < 0.85


# 5. Exposed NSSL built-in ice controls (icenucopt, ciintmx, icefallopt, isnowfall, icefallfac, snowfallfac).

def test_exposed_nssl_ice_controls_take_effect(nssl_columns):
    exe = nssl_columns[PATCH_15, 'cm1']
    # (a) icenucopt = 1, 2, 3, 4 produce distinct ice initiation counts in a supercooled updraft column with droplets.
    nuc_rows = [nssl_level(252.0 - 4.0 * k, 40000.0 * math.exp(-k * 0.05), rhw=1.02, dz=400.0, w=10.0,
                           qc=4.0e-4, ccw=1.0e8) for k in range(5)]
    modes_nosed = (0, 5, 6, 6, 1, 2, 2, 0, 1)
    cci_by_opt = {}
    for opt in (1, 2, 3, 4):
        out = run(exe, nuc_rows, 1, 5.0, MOON_G, (1, 0.0, 0.0, 3, 2, opt, 1.0e6, 1.0, 1.0), modes_nosed)[1]
        cci_by_opt[opt] = float(values(out['cci'])[2])
    assert all(v > 0.0 for v in cci_by_opt.values()), cci_by_opt
    assert len({round(v, 2) for v in cci_by_opt.values()}) == 4, cci_by_opt

    # (b) ciintmx caps icenucopt = 1 primary ice nucleation at 100 m-3 against ~1,828 m-3 at the 1e6 m-3 default.
    rho_mid = nuc_rows[2][2]
    cci_low = values(run(exe, nuc_rows, 1, 5.0, MOON_G, (1, 0.0, 0.0, 3, 2, 1, 100.0, 1.0, 1.0), modes_nosed)[1]['cci'])[2]
    cci_def = cci_by_opt[1]
    assert cci_low * rho_mid == pytest.approx(100.0, rel=1e-2)
    assert cci_def * rho_mid > 1.0e3

    # (c) icefallopt (1, 2, 3), isnowfall (1, 2, 3), icefallfac, and snowfallfac directly govern sedimentation fluxes.
    sed_modes = (0, 5, 6, 6, 1, 2, 2, 1, 0)
    ice_rows = [nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0),
                nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0, qi=2.0e-4, cci=2.0e5),
                nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0)]
    snow_rows = [nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0),
                 nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0, qs=4.0e-4, csw=3.0e3),
                 nssl_level(235.0, 30000.0, rhi=1.0, dz=500.0)]
    qi_opts, qs_opts = [], []
    for opt in (1, 2, 3):
        outs = run_batch(exe, [(ice_rows, 1, 0.5), (snow_rows, 1, 0.5)], MOON_G,
                         (1, 0.0, 0.0, opt, opt, 1, 1.0e6, 1.0, 1.0), sed_modes)[1]
        qi_opts.append(float(values(outs[0]['qi'])[0]))
        qs_opts.append(float(values(outs[1]['qs'])[0]))
    assert all(v > 0.0 for v in qi_opts) and len({round(v, 10) for v in qi_opts}) == 3
    assert all(v > 0.0 for v in qs_opts) and len({round(v, 10) for v in qs_opts}) == 3
    half_outs = run_batch(exe, [(ice_rows, 1, 0.5), (snow_rows, 1, 0.5)], MOON_G,
                          (1, 0.0, 0.0, 3, 2, 1, 1.0e6, 0.5, 0.5), sed_modes)[1]
    assert float(values(half_outs[0]['qi'])[0]) == pytest.approx(0.5 * qi_opts[2], rel=2e-4)
    assert float(values(half_outs[1]['qs'])[0]) == pytest.approx(0.5 * qs_opts[1], rel=2e-4)


# 6. Startup validation stops on invalid entries (ahead of lookup-table initialization).

def test_invalid_nssl_settings_stop_the_run(nssl_columns):
    exe = nssl_columns[PATCH_15, 'cm1']
    rows = [nssl_level(250.0, 50000.0, rhi=1.0, dz=500.0) for _ in range(3)]
    cases = [
        ((-1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_gscale must be 0 or 1'),
        ((2, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_gscale must be 0 or 1'),
        ((1, -0.1, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_ice_gexp must be zero or positive'),
        ((1, float('nan'), 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_ice_gexp must be zero or positive'),
        ((1, 0.0, -0.1, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_snow_gexp must be zero or positive'),
        ((1, 0.0, float('nan'), 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_snow_gexp must be zero or positive'),
        ((0, 0.775, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_ice_gexp and nssl_snow_gexp require nssl_gscale = 1'),
        ((0, 0.0, 0.670, 3, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'nssl_ice_gexp and nssl_snow_gexp require nssl_gscale = 1'),
        ((0, 0.0, 0.0, 0, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'icefallopt must be 1, 2 or 3'),
        ((0, 0.0, 0.0, 4, 2, 1, 1.0e6, 1.0, 1.0), MOON_G, 'icefallopt must be 1, 2 or 3'),
        ((0, 0.0, 0.0, 3, 0, 1, 1.0e6, 1.0, 1.0), MOON_G, 'isnowfall must be 1, 2 or 3'),
        ((0, 0.0, 0.0, 3, 4, 1, 1.0e6, 1.0, 1.0), MOON_G, 'isnowfall must be 1, 2 or 3'),
        ((0, 0.0, 0.0, 3, 2, 0, 1.0e6, 1.0, 1.0), MOON_G, 'icenucopt must be 1, 2, 3 or 4'),
        ((0, 0.0, 0.0, 3, 2, 5, 1.0e6, 1.0, 1.0), MOON_G, 'icenucopt must be 1, 2, 3 or 4'),
        ((0, 0.0, 0.0, 3, 2, 1, 0.0, 1.0, 1.0), MOON_G, 'ciintmx must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, -1.0, 1.0, 1.0), MOON_G, 'ciintmx must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, float('nan'), 1.0, 1.0), MOON_G, 'ciintmx must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, 0.0, 1.0), MOON_G, 'icefallfac must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, -0.5, 1.0), MOON_G, 'icefallfac must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, float('nan'), 1.0), MOON_G, 'icefallfac must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 0.0), MOON_G, 'snowfallfac must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, -0.5), MOON_G, 'snowfallfac must be positive'),
        ((0, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, float('nan')), MOON_G, 'snowfallfac must be positive'),
        ((1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), 0.0, 'grv_in must be positive'),
        ((1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), -1.0, 'grv_in must be positive'),
        ((1, 0.0, 0.0, 3, 2, 1, 1.0e6, 1.0, 1.0), float('nan'), 'grv_in must be positive'),
    ]
    for bad, grav, match in cases:
        with pytest.raises(RuntimeError, match=match):
            run(exe, rows, 1, 1.0, grav, bad, MODES_26)
