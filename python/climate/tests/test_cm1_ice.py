"""Patch 14 of the lab's CM1 series: opt-in controls on Morrison's ice microphysics and nonspherical gravity fall-speed
exponents, each with CM1's own path as its default (`&param3` entries `ice_nmax_cm3`, `ice_dcs_um`,
`ice_instant_snow_dump`, `ice_fall_gexp` and `snow_fall_gexp`; `lab/design/cold_cloud_step1.md`, section 4).

The patch's texts keep CM1's statements and core patch 04's scaling for the defaults, and one column of the patched
Morrison scheme, compiled from the series before patch 14 and after it and stepped without dynamics, keeps its bits at
the defaults under both of the builds' flag sets (CM1's `-O2` and the lab's `-O3 -march=native`), scales cloud-ice and
snow fall speeds and caps to the exact nonspherical gravity power laws, lifts or lowers the total ice number ceiling
while leaving Cooper's 500/L primary nucleation cap intact, shifts Harrington's continuous autoconversion and the
maximum ice diameter `1/LAMMINI` with `DCS`, toggles the instant 100% cloud-ice-to-snow dump at `2*DCS`, and stops on
invalid values.
"""
import math
import os
import random
import re
import shutil
import struct
import subprocess

import numpy as np
import pytest

from shared.constants import MOON_SURFACE_GRAVITY
from climate.tests.test_cm1_rain import (
    CPP,
    EARTH_G,
    FLAGS,
    MOON_G,
    RD,
    level,
    printed,
    random_column,
    storm,
    unsigned_zeros,
    values,
)

PATCH_13 = 'patches/lab/13-each-threads-own-copies-in-three-threaded-loops.patch'
PATCH_14 = 'patches/lab/14-morrison-ice-microphysics-switches.patch'
FILES = ['cm1.F', 'input.F', 'morrison.F', 'param.F']
DEFAULTS = (0.3, 125.0, 1, 0.0, 0.0)
RHOI = 500.0                                     # morrison.F's cloud-ice density (kg/m3)
RHOSN = 100.0                                    # morrison.F's snow density (kg/m3)
RHOSU = 85000.0 / (RD * 273.15)                  # morrison.F's reference air density (kg/m3)
AI_EARTH, BI = 700.0, 1.0                        # Ikawa & Saito (1991) cloud-ice fall law in morrison.F
AS_EARTH, BS = 11.72, 0.41                       # Locatelli & Hobbs (1974) snow fall law in morrison.F
VCAP_ICE_EARTH, VCAP_SNOW_EARTH = 1.2, 1.2       # morrison.F's ice and snow mean fall-speed caps (m/s)

DRIVER = """
program ice_column
  ! One column of CM1's Morrison scheme, stepped without dynamics; the column and the ice settings come from stdin.
  use input
  use constants, only : set_constants, g
  use module_mp_graupel, only : graupel_init, mp_graupel
  implicit none
  integer :: n, k, steps, inum_flag, levels, idump_in, rad_in
  real :: gravity, step_s, nmax_in, dcs_in, igexp_in, sgexp_in
  logical :: do_rad
  real, allocatable, dimension(:,:,:) :: t3d, pii, qv, qc, qr, qi, qs, qg, nni, ns, nr, ng, nc, p, rho, ddz, w, rmh, rr
  real, allocatable, dimension(:,:,:) :: vtc, vtr, vti, vts, vtg, effc, effi, effs, effr, effg, effis
  real, allocatable, dimension(:,:,:) :: rainnc
  real, allocatable, dimension(:,:) :: prate
  real, allocatable, dimension(:,:,:,:) :: tdiag, qdiag, out3d
  real, allocatable, dimension(:) :: ruh, rvh
  double precision :: tcond, tevac, tevar, train

  read(*,*) levels, steps, step_s, gravity, rad_in
  read(*,*) nmax_in, dcs_in, idump_in, igexp_in, sgexp_in
  timestats = 0
  testcase = 0
  world_g = gravity
  call set_constants(testcase, world_g)
  dowr = .true.
  outfile = 6
  ib = 1; ie = 1; jb = 1; je = 1; kb = 1; ke = levels
  ni = 1; nj = 1; nk = levels
  ibr = 1; ier = 1; jbr = 1; jer = 1; kbr = 1; ker = levels
  ibdt = 1; iedt = 1; jbdt = 1; jedt = 1; kbdt = 1; kedt = 1; ntdiag = 1
  ibdq = 1; iedq = 1; jbdq = 1; jedq = 1; kbdq = 1; kedq = levels; nqdiag = 2
  ib3d = 1; ie3d = 1; jb3d = 1; je3d = 1; kb3d = 1; ke3d = 1; nout3d = 1
  dx = 1000.0; dy = 1000.0; dz = 100.0
  tsmall = 0.0001
  nrain = 1
  td_cond = 0; td_evac = 0; td_evar = 0; td_melt = 0; td_frz = 0; td_dep = 0; td_subl = 0
  qd_cond = 0; qd_evac = 0; qd_evar = 1; qd_dep = 0; qd_subl = 0; qd_dbz = 0
  qd_qcsed = 0; qd_qised = 0; qd_qssed = 0; qd_qrsed = 2; qd_qgsed = 0
  eqtset = 2
  axisymm = 0
  radopt = rad_in
  do_rad = (rad_in .gt. 0)
  ihail = 0
  ndcnst = 100.0
  brkup_db = 0.0
  brkup_gscale = 0; brkup_rhor = 1.0; brkup_rhoexp = 0.0
  rain_fall_law = 0; rain_selfcoll = 0.0
  rain_autoconv_fac = 1.0; rain_accr_fac = 1.0
!ICE_SETTINGS
  allocate(t3d(1,1,levels), pii(1,1,levels), qv(1,1,levels), qc(1,1,levels), qr(1,1,levels), qi(1,1,levels))
  allocate(qs(1,1,levels), qg(1,1,levels), nni(1,1,levels), ns(1,1,levels), nr(1,1,levels), ng(1,1,levels))
  allocate(nc(1,1,levels), p(1,1,levels), rho(1,1,levels), ddz(1,1,levels), w(1,1,levels+1), rmh(1,1,levels))
  allocate(rr(1,1,levels), vtc(1,1,levels), vtr(1,1,levels), vti(1,1,levels), vts(1,1,levels), vtg(1,1,levels))
  allocate(effc(1,1,levels), effi(1,1,levels), effs(1,1,levels), effr(1,1,levels), effg(1,1,levels), effis(1,1,levels))
  allocate(rainnc(1,1,1), prate(1,1), tdiag(1,1,1,1), qdiag(1,1,levels,2), out3d(1,1,1,1), ruh(1), rvh(1))
  do k = 1, levels
    read(*,*) t3d(1,1,k), p(1,1,k), rho(1,1,k), ddz(1,1,k), qv(1,1,k), qc(1,1,k), qr(1,1,k), qi(1,1,k), qs(1,1,k), &
              qg(1,1,k), nni(1,1,k), ns(1,1,k), nr(1,1,k), ng(1,1,k)
  enddo
  pii = (p*1.0e-5)**(287.04/1005.7)
  nc = 0.0; w = 0.0; rmh = 1.0; rr = rho; ruh = 1.0; rvh = 1.0
  vtc = 0.0; vtr = 0.0; vti = 0.0; vts = 0.0; vtg = 0.0
  effc = 0.0; effi = 0.0; effs = 0.0; effr = 0.0; effg = 0.0; effis = 0.0
  rainnc = 0.0; prate = 0.0; tdiag = 0.0; qdiag = 0.0; out3d = 0.0
  tcond = 0.0d0; tevac = 0.0d0; tevar = 0.0d0; train = 0.0d0
  inum_flag = 1
  call graupel_init(cm1hail=ihail, cm1inum=inum_flag, cm1ndcnst=ndcnst, cm1db=brkup_db)
  write(*,'(a)') 'COLUMN'
  do n = 1, steps
    call mp_graupel(n, t3d, pii, qv, qc, qr, qi, qs, qg, nni, ns, nr, ng, nc, p, rho, step_s, ddz, w, rainnc, prate, &
                    effc, effi, effs, effr, effg, effis, tcond, tevac, tevar, train, ruh, rvh, rmh, rr, .false.,    &
                    vtc, vtr, vti, vts, vtg, .true., .true., .true., do_rad, .false., .true., tdiag, qdiag, out3d)
  enddo
  call show('t', t3d(1,1,:)); call show('qv', qv(1,1,:)); call show('qc', qc(1,1,:)); call show('qr', qr(1,1,:))
  call show('qi', qi(1,1,:)); call show('qs', qs(1,1,:)); call show('qg', qg(1,1,:)); call show('ni', nni(1,1,:))
  call show('ns', ns(1,1,:)); call show('nr', nr(1,1,:)); call show('ng', ng(1,1,:)); call show('vti', vti(1,1,:))
  call show('vtr', vtr(1,1,:)); call show('vts', vts(1,1,:)); call show('vtg', vtg(1,1,:))
  call show('effi', effi(1,1,:)); call show('effs', effs(1,1,:))
  call show('evap', qdiag(1,1,:,1)); call show('qrsed', qdiag(1,1,:,2))
  call show('rain', rainnc(1,1,:)); call show('prate', prate(1,:))
contains
  subroutine show(name, values)
    character(len=*), intent(in) :: name
    real, intent(in) :: values(:)
    write(*,'(a,*(1x,z8.8))') name, values
  end subroutine show
end program ice_column

subroutine stopcm1
  stop 'stopcm1'
end subroutine stopcm1
"""

ICE_ASSIGN = (
    '  ice_nmax_cm3 = nmax_in; ice_dcs_um = dcs_in; ice_instant_snow_dump = idump_in\n'
    '  ice_fall_gexp = igexp_in; snow_fall_gexp = sgexp_in'
)


@pytest.fixture(scope='module')
def ice_columns(cm1_series, tmp_path_factory):
    """The column executable from the series after patch 13 and after patch 14, under each flag set."""
    if shutil.which('gfortran') is None or shutil.which('cpp') is None:
        pytest.skip('gfortran or cpp is missing')
    built = {}
    for through, assign in ((PATCH_13, ''), (PATCH_14, ICE_ASSIGN)):
        for name, flags in FLAGS.items():
            folder = tmp_path_factory.mktemp('ice_col')
            for source in ('input', 'constants', 'morrison'):
                (folder / f'{source}.F').write_text(cm1_series.source(f'{source}.F', through), encoding='latin-1')
                text = subprocess.run([*CPP, f'{source}.F'], cwd=folder, check=True, capture_output=True,
                                      encoding='latin-1').stdout
                (folder / f'{source}.f90').write_text(text, encoding='latin-1')
            (folder / 'driver.f90').write_text(DRIVER.replace('!ICE_SETTINGS', assign))
            subprocess.run(['gfortran', *flags, 'input.f90', 'constants.f90', 'morrison.f90', 'driver.f90', '-o',
                            'column'], cwd=folder, check=True, capture_output=True)
            built[through, name] = folder / 'column'
    return built


def run(exe, rows, steps, step_s, gravity, settings=DEFAULTS, radopt=2):
    """Run the Morrison column driver and return (init_stdout, field_hex_dict)."""
    def fmt(x):
        if isinstance(x, int):
            return str(x)
        if isinstance(x, float) and math.isnan(x):
            return 'NaN'
        return repr(float(x))
    text = (f'{len(rows)} {steps} {step_s!r} {gravity!r} {radopt}\n'
            + ' '.join(fmt(x) for x in settings) + '\n'
            + ''.join(' '.join(repr(float(x)) for x in row) + '\n' for row in rows))
    done = subprocess.run([str(exe)], input=text, capture_output=True, text=True, cwd=exe.parent,
                          env={**os.environ, 'OMP_NUM_THREADS': '1'})
    if done.returncode or 'COLUMN\n' not in done.stdout:
        raise RuntimeError(done.stdout[-600:] + done.stderr[-600:])
    head, _, body = done.stdout.partition('COLUMN\n')
    return head, {line.split()[0]: line.split()[1:] for line in body.splitlines()}


def ice_saturation(t):
    """Morrison's ice saturation vapour pressure EIS (Pa) at temperature t (K)."""
    return 611.2 * math.exp(21.8745584 * (t - 273.15) / (t - 7.66))


def ice_level(t, p, rhi, dz=500.0, qc=0.0, qi=0.0, qs=0.0, ni=0.0, ns=0.0, ice_mean_m=None, snow_mean_m=None):
    """One cold level with vapour specified by relative humidity over ice, and optional cloud ice or snow by mean
    diameter 1/lambda (exponential spectrum: N = q / (pi rho_x (1/lambda)^3) since CONS = pi rho_x)."""
    e = min(0.5 * p, rhi * ice_saturation(t))
    qv = 0.622 * e / (p - e)
    rho = p / (RD * t * (1.0 + 0.608 * qv))
    if ice_mean_m is not None and qi > 0.0:
        ni = qi / (math.pi * RHOI * ice_mean_m**3)
    if snow_mean_m is not None and qs > 0.0:
        ns = qs / (math.pi * RHOSN * snow_mean_m**3)
    return (t, p, rho, dz, qv, qc, 0.0, qi, qs, 0.0, ni, ns, 0.0, 0.0)


def cold_anvil():
    """Twenty cold upper-tropospheric levels spanning 210 to 248 K with supersaturated layers, supercooled cloud
    water that freezes homogeneously at <= 233.15 K, cloud ice straddling 2*DCS (150 to 300 um), and snow."""
    rows = []
    for k in range(20):
        t = 248.0 - 2.0 * k
        p = 35000.0 * math.exp(-k * 0.06)
        rhi = 1.30 if k >= 12 else 1.15 if k >= 5 else 0.95
        qc = 3.0e-4 if 7 <= k <= 10 else 0.0
        qi = 1.0e-4 if k >= 3 else 0.0
        qs = 2.0e-4 if k <= 12 else 0.0
        ice_d = 280.0e-6 if 4 <= k <= 6 else 140.0e-6
        rows.append(ice_level(t, p, rhi, dz=1000.0, qc=qc, qi=qi, qs=qs,
                              ice_mean_m=ice_d if qi else None,
                              snow_mean_m=600.0e-6 if qs else None))
    return rows


# The patch's texts.

def test_the_ice_patch_ends_the_labs_series(cm1_series):
    assert cm1_series.names[-1] == PATCH_14 and cm1_series.before(PATCH_14) == PATCH_13
    text = (cm1_series.folder / PATCH_14).read_text(encoding='latin-1')
    assert re.findall(r'^\+\+\+ b/src/(\S+)', text, flags=re.M) == FILES
    for line in cm1_series.added(PATCH_14):
        assert len(line) <= 120, line
        for mark in ('TERLUNA_', '//', '/*', '#'):
            assert mark not in line, line
        assert 'terluna' not in line.lower().split('!')[0], line


def test_each_entry_is_declared_defaulted_read_broadcast_and_printed(cm1_series):
    cm1, inputs, param = (cm1_series.source(name, PATCH_14) for name in ('cm1.F', 'input.F', 'param.F'))
    for default in ('      ice_nmax_cm3 = 0.3 ', '      ice_dcs_um = 125.0 ', '      ice_instant_snow_dump = 1 ',
                    '      ice_fall_gexp = 0.0 ', '      snow_fall_gexp = 0.0 '):
        assert cm1.count(default) == 1, default
        assert cm1.index(default) < cm1.index("file='namelist.input'"), default
    for decl in ('      real :: ice_nmax_cm3 ', '      real :: ice_dcs_um ', '      integer :: ice_instant_snow_dump ',
                 '      real :: ice_fall_gexp,snow_fall_gexp '):
        assert inputs.count(decl) == 1, decl
    assert ('                        lsw_stab_min, &\n'
            '                        ice_nmax_cm3,ice_dcs_um,ice_instant_snow_dump,ice_fall_gexp,snow_fall_gexp, &\n'
            '                        csound,cstar,solconrce,zenanglrce\n') in inputs
    for name, mpi_type in (('ice_nmax_cm3', 'MPI_REAL'), ('ice_dcs_um', 'MPI_REAL'),
                           ('ice_instant_snow_dump', 'MPI_INTEGER'), ('ice_fall_gexp', 'MPI_REAL'),
                           ('snow_fall_gexp', 'MPI_REAL')):
        assert param.count(f'      call MPI_BCAST({name},1,{mpi_type},0,MPI_COMM_WORLD,ierr)') == 1, name
        assert param.count(f"      if(dowr) write(outfile,*) '{name} =',{name}  ! Lab\n") == 1, name


def test_the_ice_patch_keeps_cm1s_statements(cm1_series):
    before, after = (cm1_series.source('morrison.F', patch) for patch in (PATCH_13, PATCH_14))
    # Core patch 04's spherical scaling, Morrison's default DCS/LAMMINI/CONS21/CONS22, Cooper's 500/L cap,
    # and RRTMG's 140 um EFFI clamp remain intact.
    for line in ('\n         DCS = 125.E-6\n', '\n         LAMMINI = 1./(2.*DCS+100.E-6)\n',
                 '\n         AI = AI*(G/9.81)**((BI+1.)/3.)\n', '\n         AS = AS*(G/9.81)**((BS+1.)/3.)\n',
                 '\n         VCAPS = 1.2*(G/9.81)**((BS+1.)/3.)\n', '\n         VCAPI = 1.2*(G/9.81)**((BI+1.)/3.)\n',
                 '\n         CONS21=4./(DCS*RHOI)\n', '\n         CONS22=PI*RHOI*DCS**3/6.\n',
                 '\n      kc2 = min(kc2,500.e3)\n', '\n            EFFI(i,j,k) = min( 140.0 , EFFI1D(k) )*1.0e-6\n'):
        assert before.count(line) == 1 and after.count(line) == 1, line
    # The Lab ice block updates DCS before CONS21 and CONS22 are evaluated.
    start = after.index('         ! Lab: five opt-in controls on Morrison\'s ice and snow')
    assert start < after.index('         CONS21=4./(DCS*RHOI)\n')
    block = after[start:after.index('\n\n', start)]
    for stop in ("STOP 'Lab ice: ice_nmax_cm3 must be positive'",
                 "STOP 'Lab ice: ice_dcs_um must be positive'",
                 "STOP 'Lab ice: ice_instant_snow_dump must be 0 or 1'",
                 "STOP 'Lab ice: ice_fall_gexp must be zero or positive'",
                 "STOP 'Lab ice: snow_fall_gexp must be zero or positive'"):
        assert stop in block, stop
    # Instant dump body is wrapped without editing any of its lines; only the 0.3E6 ceiling line changes.
    assert before.count('          NI3D(K) = MIN(NI3D(K),0.3E6/RHO(K))\n') == 1
    assert '0.3E6/RHO(K)' not in after
    assert after.count('          NI3D(K) = MIN(NI3D(K),LAB_NIMAX/RHO(K))   ! Lab') == 1
    kept = set(after.splitlines())
    assert {line for line in before.splitlines() if line not in kept} == {'          NI3D(K) = MIN(NI3D(K),0.3E6/RHO(K))'}


# One column of the patched scheme.

def test_a_column_keeps_its_bits_at_the_defaults(ice_columns):
    """The storm column, a cold anvil column exercising freezing/autoconversion/instant-dump/ceiling, and twelve random
    columns return every field bit for bit after patch 14 at the defaults, at lunar and Earth gravity, under CM1's
    `-O2` and the lab's `-O3 -march=native`."""
    rng = random.Random(20261210)
    cases = [(storm(), 100, 6.0), (cold_anvil(), 25, 10.0)] + [(random_column(rng), 20, 10.0) for _ in range(12)]
    rest = lambda fields: {name: words for name, words in fields.items() if name != 'evap'}
    for flags in FLAGS:
        for gravity in (MOON_G, EARTH_G):
            for rows, steps, step_s in cases:
                before = run(ice_columns[PATCH_13, flags], rows, steps, step_s, gravity)[1]
                after = run(ice_columns[PATCH_14, flags], rows, steps, step_s, gravity)[1]
                assert rest(after) == rest(before), (flags, gravity)
                assert unsigned_zeros(after['evap']) == unsigned_zeros(before['evap']), (flags, gravity)
    # Confirm each switch actively moves the cold anvil column when toggled away from default.
    base = run(ice_columns[PATCH_14, 'cm1'], cold_anvil(), 25, 10.0, MOON_G, DEFAULTS)[1]
    for changed in ((10.0, 125.0, 1, 0.0, 0.0), (0.3, 250.0, 1, 0.0, 0.0), (0.3, 125.0, 0, 0.0, 0.0),
                    (0.3, 125.0, 1, 0.81, 0.0), (0.3, 125.0, 1, 0.0, 0.665)):
        alt = run(ice_columns[PATCH_14, 'cm1'], cold_anvil(), 25, 10.0, MOON_G, changed)[1]
        assert alt != base, changed


def test_nonspherical_fall_exponents_scale_ice_and_snow_speeds_and_caps(ice_columns):
    """At lunar gravity, `ice_fall_gexp` and `snow_fall_gexp` rescale AI, VCAPI, AS, VCAPS and the actual returned
    sedimentation speeds `vti` and `vts` to `(g/9.81)**p`, matching cold_cloud_step1.md section 2.3 (1.29x to 1.82x
    extra ice slowdown for p = 0.81 to 1.00; 1.42x to 1.44x extra snow slowdown for p = 0.665 to 0.671)."""
    exe = ice_columns[PATCH_14, 'cm1']
    gr = MOON_G / EARTH_G
    p_ice_sph, p_snow_sph = (BI + 1.0) / 3.0, (BS + 1.0) / 3.0
    # Check echoed AI, VCAPI, AS, VCAPS across habits.
    for igexp, sgexp in ((0.0, 0.0), (0.81, 0.665), (1.0, 0.671), (0.952, 0.588)):
        pi_eff = igexp if igexp > 0.0 else p_ice_sph
        ps_eff = sgexp if sgexp > 0.0 else p_snow_sph
        head = run(exe, cold_anvil()[:2], 1, 1.0, MOON_G, (0.3, 125.0, 1, igexp, sgexp))[0]
        got = printed(head, 'Lab ice fall: AI')
        want = [AI_EARTH * gr**pi_eff, VCAP_ICE_EARTH * gr**pi_eff,
                AS_EARTH * gr**ps_eff, VCAP_SNOW_EARTH * gr**ps_eff]
        assert got == pytest.approx(want, rel=2e-6), (igexp, sgexp)
    # Verify actual single-step fall speeds `vti` and `vts` in both uncapped power-law and capped regimes.
    ice_means = [20.0e-6, 60.0e-6, 150.0e-6, 220.0e-6]
    snow_means = [80.0e-6, 300.0e-6, 900.0e-6, 1800.0e-6]
    rows = [ice_level(230.0, 25000.0, 1.0, dz=500.0, qi=1.0e-4, qs=2.0e-4, ice_mean_m=di, snow_mean_m=ds)
            for di, ds in zip(ice_means, snow_means)]
    rho = np.array([r[2] for r in rows])
    f_ice_rho = (RHOSU / rho)**0.35
    f_snow_rho = (RHOSU / rho)**0.54
    cons28, cons3 = math.gamma(4.0 + BI) / 6.0, math.gamma(4.0 + BS) / 6.0
    sph_fields = run(exe, rows, 1, 1.0e-4, MOON_G, DEFAULTS)[1]
    for igexp, sgexp, want_ice_slow, want_snow_slow in (
        (0.81, 0.665, 1.293, 1.421),
        (1.00, 0.671, 1.821, 1.436),
    ):
        fields = run(exe, rows, 1, 1.0e-4, MOON_G, (0.3, 125.0, 1, igexp, sgexp))[1]
        ai = AI_EARTH * gr**igexp
        vcapi = VCAP_ICE_EARTH * gr**igexp
        as_ = AS_EARTH * gr**sgexp
        vcaps = VCAP_SNOW_EARTH * gr**sgexp
        lam_i = 1.0 / np.array(ice_means)
        lam_s = 1.0 / np.array(snow_means)
        want_vti = np.minimum(f_ice_rho * ai * cons28 / lam_i**BI, vcapi * f_ice_rho)
        want_vts = np.minimum(f_snow_rho * as_ * cons3 / lam_s**BS, vcaps * f_snow_rho)
        assert values(fields['vti']) == pytest.approx(want_vti, rel=2e-5)
        assert values(fields['vts']) == pytest.approx(want_vts, rel=2e-5)
        # Confirm both uncapped and capped snow levels are exercised.
        assert np.any(f_snow_rho * as_ * cons3 / lam_s**BS > vcaps * f_snow_rho)
        assert np.any(f_snow_rho * as_ * cons3 / lam_s**BS < vcaps * f_snow_rho)
        # Extra slowdown over spherical core/04 baseline.
        assert values(sph_fields['vti']) / values(fields['vti']) == pytest.approx(want_ice_slow, rel=2e-3)
        assert values(sph_fields['vts']) / values(fields['vts']) == pytest.approx(want_snow_slow, rel=2e-3)
    # Also exercise the capped cloud-ice regime (`UMI = VCAPI * (RHOSU/rho)**0.35`) by widening `ice_dcs_um` to 250 um
    # (`1/LAMMINI = 600 um`) so `ice_mean_m = 500 um` exceeds the 428.6 um power-law ceiling.
    cap_rows = [ice_level(230.0, 25000.0, 1.0, dz=500.0, qi=1.0e-4, ice_mean_m=500.0e-6) for _ in range(3)]
    cap_f_rho = (RHOSU / cap_rows[0][2])**0.35
    for igexp in (0.0, 0.81, 1.00):
        pi_eff = igexp if igexp > 0.0 else p_ice_sph
        vcapi_eff = VCAP_ICE_EARTH * gr**pi_eff
        ai_eff = AI_EARTH * gr**pi_eff
        assert cap_f_rho * ai_eff * cons28 * 500.0e-6 > vcapi_eff * cap_f_rho
        cap_fields = run(exe, cap_rows, 1, 1.0e-4, MOON_G, (10.0, 250.0, 0, igexp, 0.0))[1]
        assert values(cap_fields['vti'])[:2] == pytest.approx(vcapi_eff * cap_f_rho, rel=2e-5), igexp
    # At Earth gravity (9.81 m/s2), any positive exponent returns the exact default bits.
    earth_default = run(exe, cold_anvil(), 10, 10.0, EARTH_G, DEFAULTS)[1]
    earth_nonsph = run(exe, cold_anvil(), 10, 10.0, EARTH_G, (0.3, 125.0, 1, 1.0, 0.665))[1]
    assert earth_nonsph == earth_default


def test_ice_nmax_cm3_controls_the_ice_number_ceiling(ice_columns):
    """Homogeneous freezing of 100 cm-3 cloud droplets at 230 K populates NI3D, which `ice_nmax_cm3` bounds at
    `ice_nmax_cm3 * 1e6 / rho`. Meanwhile, primary Cooper nucleation without cloud droplets remains bounded by
    Cooper's untouched 500 L-1 (0.5 cm-3) cap when `ice_nmax_cm3 > 0.5`."""
    exe = ice_columns[PATCH_14, 'cm1']
    # Homogeneous freezing of cloud droplets at 230 K over a short step so droplet number reaches ~100 cm-3 before cap.
    frz_rows = [ice_level(230.0, 30000.0, 1.0, dz=500.0, qc=5.0e-4) for _ in range(4)]
    rho = frz_rows[0][2]
    for cap_cm3 in (0.05, 0.3, 10.0, 50.0):
        fields = run(exe, frz_rows, 1, 1.0e-3, MOON_G, (cap_cm3, 125.0, 1, 0.0, 0.0))[1]
        assert values(fields['ni'])[:3] == pytest.approx(cap_cm3 * 1.0e6 / rho, rel=2e-5), cap_cm3
    # Raising the ceiling above ndcnst (200 cm-3 > 100 cm-3) preserves the full frozen droplet concentration.
    f_uncapped = run(exe, frz_rows, 1, 1.0e-3, MOON_G, (200.0, 125.0, 1, 0.0, 0.0))[1]
    assert values(f_uncapped['ni'])[:3] == pytest.approx(100.0e6 / rho, rel=5e-3)
    # Over two steps with radiation on, lifting the ceiling shrinks effective radius as ni**(-1/3).
    f_def = run(exe, frz_rows, 2, 1.0, MOON_G, (0.3, 125.0, 1, 0.0, 0.0))[1]
    f_high = run(exe, frz_rows, 2, 1.0, MOON_G, (10.0, 125.0, 1, 0.0, 0.0))[1]
    effi_def, effi_high = values(f_def['effi'])[1], values(f_high['effi'])[1]
    assert effi_high < effi_def and (effi_def / effi_high) == pytest.approx((10.0 / 0.3)**(1.0 / 3.0), rel=5e-3)
    # Cooper primary nucleation (qc = 0, T = 220 K, RH_i = 1.35): capped at 0.3 cm-3 at default, 0.5 cm-3 (500 L-1)
    # when ice_nmax_cm3 is raised to 10 cm-3 because Cooper's own cap stays untouched.
    nuc_rows = [ice_level(220.0, 25000.0, 1.35, dz=500.0) for _ in range(4)]
    rho_n = nuc_rows[0][2]
    n_def = values(run(exe, nuc_rows, 1, 1.0, MOON_G, (0.3, 125.0, 1, 0.0, 0.0))[1]['ni'])[1]
    n_lifted = values(run(exe, nuc_rows, 1, 1.0, MOON_G, (10.0, 125.0, 1, 0.0, 0.0))[1]['ni'])[1]
    assert n_def == pytest.approx(0.3e6 / rho_n, rel=2e-4)
    assert n_lifted == pytest.approx(0.5e6 / rho_n, rel=2e-4)


def test_ice_dcs_um_shifts_autoconversion_lammini_and_dump_threshold(ice_columns):
    """`ice_dcs_um` sets DCS before CONS21 and CONS22 are formed and updates `LAMMINI = 1/(2*DCS + 100 um)`:
    raising DCS slows Harrington continuous autoconversion `PRCI` by the exact analytical ratio, raises the instant
    dump diameter `2*DCS`, and widens `1/LAMMINI` while RRTMG's `effi` stays clamped at 140 um."""
    exe = ice_columns[PATCH_14, 'cm1']
    # Echoed DCS and 1/LAMMINI.
    for dcs_um in (60.0, 125.0, 250.0, 500.0):
        head = run(exe, cold_anvil()[:2], 1, 1.0, MOON_G, (0.3, dcs_um, 1, 0.0, 0.0))[0]
        got = printed(head, 'Lab ice: nmax')
        dcs_m = dcs_um * 1.0e-6
        assert got[:3] == pytest.approx([0.3e6, dcs_m, 2.0 * dcs_m + 100.0e-6], rel=1e-6), dcs_um
    # Continuous Harrington autoconversion PRCI with instant dump off:
    # PRCI = CONS22 * CONS21 * (...) * exp(-LAMI * DCS) = (2/3) * pi * DCS^2 * (...) * exp(-LAMI * DCS),
    # so for identical air and ice spectrum, PRCI(d2) / PRCI(d1) = (d2/d1)^2 * exp(-LAMI * (d2 - d1)).
    # Use d_mean = 50 um (peak 2*d_mean = 100 um < 125 um) so raising DCS from 125 to 200 um slows PRCI by 43%.
    d_mean = 50.0e-6
    lam_i = 1.0 / d_mean
    auto_rows = [ice_level(235.0, 30000.0, 1.15, dz=500.0, qi=1.0e-4, ice_mean_m=d_mean) for _ in range(6)]
    qs_125 = values(run(exe, auto_rows, 1, 1.0, MOON_G, (10.0, 125.0, 0, 0.0, 0.0))[1]['qs'])[2]
    qs_200 = values(run(exe, auto_rows, 1, 1.0, MOON_G, (10.0, 200.0, 0, 0.0, 0.0))[1]['qs'])[2]
    want_ratio = (200.0 / 125.0)**2 * math.exp(-lam_i * (200.0e-6 - 125.0e-6))
    assert qs_125 > 0.0 and qs_200 > 0.0 and want_ratio < 0.60
    assert (qs_200 / qs_125) == pytest.approx(want_ratio, rel=2e-3)
    # Instant dump threshold 2*DCS: 300 um ice dumps at DCS = 125 um (2*DCS = 250 um) and stays cloud ice at 200 um.
    # Slightly below ice saturation (rhi = 0.999) so Harrington PRCI stays strictly zero.
    dump_rows = [ice_level(235.0, 30000.0, 0.999, dz=500.0, qi=1.0e-4, ice_mean_m=300.0e-6) for _ in range(4)]
    f_dump = run(exe, dump_rows, 1, 0.1, MOON_G, (0.3, 125.0, 1, 0.0, 0.0))[1]
    f_keep = run(exe, dump_rows, 1, 0.1, MOON_G, (0.3, 200.0, 1, 0.0, 0.0))[1]
    assert values(f_dump['qi'])[1] == 0.0 and values(f_dump['qs'])[1] == pytest.approx(1.0e-4, rel=1e-4)
    assert values(f_keep['qi'])[1] == pytest.approx(1.0e-4, rel=1e-4) and values(f_keep['qs'])[1] == 0.0
    # Very large ice (600 um) with instant dump off clamps to 1/LAMMINI = 2*DCS + 100 um (350 um at DCS = 125 um,
    # 600 um at DCS = 250 um) while RRTMG effi stays clamped at 140 um (1.4e-4 m).
    big_rows = [ice_level(235.0, 30000.0, 0.999, dz=500.0, qi=1.0e-4, ice_mean_m=600.0e-6) for _ in range(4)]
    for dcs_um, want_d_m in ((125.0, 350.0e-6), (250.0, 600.0e-6)):
        f_big = run(exe, big_rows, 1, 1.0e-4, MOON_G, (10.0, dcs_um, 0, 0.0, 0.0), radopt=2)[1]
        got_d = (values(f_big['qi'])[1] / (math.pi * RHOI * values(f_big['ni'])[1]))**(1.0 / 3.0)
        assert got_d == pytest.approx(want_d_m, rel=2e-4), dcs_um
        assert values(f_big['effi'])[1] == pytest.approx(140.0e-6, rel=1e-6), dcs_um


def test_ice_instant_snow_dump_toggles_transfer_at_two_dcs(ice_columns):
    """Just below ice saturation (rhi = 0.999, so Harrington PRCI = 0 strictly) with mean ice diameter 280 um
    (> 2*DCS = 250 um and < 1/LAMMINI = 350 um), `ice_instant_snow_dump = 1` transfers 100% of cloud ice into snow
    whereas `0` retains cloud ice. Below 2*DCS (150 um), `0` and `1` return identical bits."""
    exe = ice_columns[PATCH_14, 'cm1']
    large = [ice_level(235.0, 30000.0, 0.999, dz=500.0, qi=1.0e-4, ice_mean_m=280.0e-6) for _ in range(4)]
    dumped = run(exe, large, 1, 0.1, MOON_G, (0.3, 125.0, 1, 0.0, 0.0))[1]
    kept = run(exe, large, 1, 0.1, MOON_G, (0.3, 125.0, 0, 0.0, 0.0))[1]
    assert values(dumped['qi'])[1] == 0.0 and values(dumped['ni'])[1] == 0.0
    assert values(dumped['qs'])[1] == pytest.approx(1.0e-4, rel=1e-4)
    assert values(dumped['ns'])[1] == pytest.approx(large[1][10], rel=1e-4)
    assert values(kept['qi'])[1] == pytest.approx(1.0e-4, rel=1e-4) and values(kept['qs'])[1] == 0.0
    assert values(kept['ni'])[1] == pytest.approx(large[1][10], rel=1e-4) and values(kept['ns'])[1] == 0.0
    # Below 2*DCS (150 um): toggle leaves every bit identical.
    small = [ice_level(235.0, 30000.0, 0.999, dz=500.0, qi=1.0e-4, ice_mean_m=150.0e-6) for _ in range(4)]
    assert run(exe, small, 5, 10.0, MOON_G, (0.3, 125.0, 0, 0.0, 0.0))[1] == \
        run(exe, small, 5, 10.0, MOON_G, (0.3, 125.0, 1, 0.0, 0.0))[1]


def test_invalid_ice_settings_stop_the_run(ice_columns):
    exe = ice_columns[PATCH_14, 'cm1']
    rows = cold_anvil()[:2]
    cases = [
        ((0.0, 125.0, 1, 0.0, 0.0), 'ice_nmax_cm3 must be positive'),
        ((-0.3, 125.0, 1, 0.0, 0.0), 'ice_nmax_cm3 must be positive'),
        ((float('nan'), 125.0, 1, 0.0, 0.0), 'ice_nmax_cm3 must be positive'),
        ((0.3, 0.0, 1, 0.0, 0.0), 'ice_dcs_um must be positive'),
        ((0.3, -10.0, 1, 0.0, 0.0), 'ice_dcs_um must be positive'),
        ((0.3, float('nan'), 1, 0.0, 0.0), 'ice_dcs_um must be positive'),
        ((0.3, 125.0, -1, 0.0, 0.0), 'ice_instant_snow_dump must be 0 or 1'),
        ((0.3, 125.0, 2, 0.0, 0.0), 'ice_instant_snow_dump must be 0 or 1'),
        ((0.3, 125.0, 1, -0.1, 0.0), 'ice_fall_gexp must be zero or positive'),
        ((0.3, 125.0, 1, float('nan'), 0.0), 'ice_fall_gexp must be zero or positive'),
        ((0.3, 125.0, 1, 0.0, -0.1), 'snow_fall_gexp must be zero or positive'),
        ((0.3, 125.0, 1, 0.0, float('nan')), 'snow_fall_gexp must be zero or positive'),
    ]
    for bad, match in cases:
        with pytest.raises(RuntimeError, match=match):
            run(exe, rows, 1, 1.0, MOON_G, bad)
