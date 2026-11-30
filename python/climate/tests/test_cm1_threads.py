"""Patch 13 of the lab's CM1 series: each thread's own copy of the variables that three of CM1's threaded loops set for
their own iteration and CM1 r22.0 left shared, the fix of defect log A6. In RRTMG's longwave driver the loop over
rows sets the three module variables that space a column's layers above the model's top, and the compiled loop reads
the spacing back from the shared variable, so a column took another column's spacing whenever two threads met there;
runs on several threads then parted from one another. The patch lengthens four private lists and adds no statement:
the longwave driver's, the shortwave driver's and those of the two loops of calcksquick that left tem4 shared.

The patch's texts put the names in the lists. A screen of the threaded loops, the reading that found the fault, lists
those variables in the series before the patch and none after it. A row of columns of unlike depth, run through both
drivers on one thread and on eight, returns the same bits with the patch; before it the row is the reproduction,
whose runs on several threads differ from the run on one in most trials (models/cm1/README.md, patch 13).

The lab's own file: Terluna recorded the parting (its defect A6) and left its cause open.
"""
import os
import re
import subprocess

import pytest

from climate.tests.test_cm1_world import FLAGS, MOON, MOON_COLUMN, SHOW, build, column, needs_compiler

PATCH_12 = 'patches/lab/12-the-nudging-window-held-by-the-steps-time.patch'
PATCH_13 = 'patches/lab/13-each-threads-own-copies-in-three-threaded-loops.patch'
FILES = ['misclibs.F', 'module_ra_rrtmg_lw.F', 'module_ra_rrtmg_sw.F']
# What the patch makes each thread's own, by the routine whose threaded loop sets it.
LONGWAVE = ('minpres', 'ptop', 'deltapnew', 'dzsum', 'hgt', 'plwp', 'uflxcln', 'dflxcln')
SHORTWAVE = ('dzsum', 'hgt', 'qndrop1d', 'swuflxcln', 'swdflxcln', 'swdkdirc')
CPP = ('cpp', '-C', '-P', '-traditional', '-Wno-invalid-pp-token', '-ffreestanding', '-DOPENMP')
IDENT = r'[a-z_]\w*'
WORDS = ('do', 'if', 'call', 'end', 'enddo', 'endif', 'else', 'elseif', 'print', 'write', 'read', 'where', 'forall',
         'select', 'case', 'return', 'stop', 'goto', 'continue', 'cycle', 'exit', 'allocate', 'deallocate', 'open',
         'close', 'format')


# The screen: a reading of each `!$omp parallel do` for variables its iterations set and its lists leave shared.

def uncommented(line):
    quote = None
    for i, c in enumerate(line):
        if quote:
            quote = None if c == quote else quote
        elif c in '\'"':
            quote = c
        elif c == '!':
            return line[:i]
    return line


def statements(text):
    """(line number, 'omp' or 'code', text) for each directive and statement, continuations joined, in lower case."""
    out, held, start, kind = [], '', None, None
    for n, raw in enumerate(text.splitlines(), 1):
        low = raw.strip().lower()
        directive = low.startswith('!$omp')
        piece = uncommented(low[5:]).strip() if directive else uncommented(raw).strip().lower()
        if not piece:
            continue
        now = 'omp' if directive else 'code'
        if kind != now:
            if held:
                out.append((start, kind, held))
            held, start, kind = '', n, now
        held = (held + ' ' + piece.rstrip('&').strip().lstrip('&').strip()).strip()
        if not piece.endswith('&'):
            out.append((start, kind, held))
            held, start, kind = '', None, None
    return out


def within(text, start):
    """The index after the parenthesis that closes the one opened just before `start`."""
    depth, i = 1, start
    while depth and i < len(text):
        depth += (text[i] == '(') - (text[i] == ')')
        i += 1
    return i


def scoped(directive):
    """The names a directive's private, firstprivate, lastprivate and reduction clauses give each thread."""
    names = set()
    for clause in ('private', 'firstprivate', 'lastprivate', 'reduction'):
        for m in re.finditer(r'(?<![a-z])' + clause + r'\s*\(', directive):
            inner = directive[m.end():within(directive, m.end()) - 1]
            names.update(x.strip() for x in inner.split(':', 1)[-1].split(',') if x.strip())
    return names


def guarded(statement):
    """The statement a one-line `if (...)` guards, or the statement itself."""
    m = re.match(r'(?:\w+\s*:\s*)?(?:else\s*)?if\s*\(', statement)
    if not m:
        return statement
    rest = statement[within(statement, m.end()):].strip()
    return '' if rest.startswith('then') or not rest else guarded(rest)


def assigned(statement):
    """(name, subscripts or None) where a statement assigns to a variable."""
    s = guarded(statement)
    m = re.match(r'(' + IDENT + r')\s*', s)
    if not m or m.group(1) in WORDS:
        return None
    i, subscripts = m.end(), None
    while i < len(s) and s[i] in '(%':
        if s[i] == '(':
            j = within(s, i + 1)
            subscripts, i = (subscripts or '') + s[i:j], j
        else:
            part = re.match(r'%\s*' + IDENT + r'\s*', s[i:])
            if not part:
                return None
            i += part.end()
        while i < len(s) and s[i] == ' ':
            i += 1
    return (m.group(1), subscripts) if s[i:i + 1] == '=' and s[i + 1:i + 2] != '=' else None


def threaded_loops(text):
    """Each `!$omp parallel do` of a preprocessed source: its line, the loop's index, the names its clauses scope, the
    scalars its nest assigns outside those names and its loops' indices, and the arrays it assigns outside those
    names with subscripts that leave the threaded index out."""
    found, lines, i = [], statements(text), 0
    while i < len(lines):
        n, kind, s = lines[i]
        if kind != 'omp' or not re.match(r'parallel\s+do\b', s):
            i += 1
            continue
        names = scoped(s)
        j = i + 1
        while j < len(lines) and lines[j][1] == 'omp':
            j += 1
        head = re.match(r'(?:\w+\s*:\s*)?do\s+(?:\d+\s+)?(' + IDENT + r')\s*=', lines[j][2])
        assert head, (n, lines[j][2][:60])
        index, depth, labels, indices, scalars, arrays = head.group(1), 0, [], set(), {}, {}
        k = j
        while k < len(lines):
            line, what, body = lines[k]
            k += 1
            if what == 'omp':
                continue
            numbered = re.match(r'(\d+)\s+(.*)', body)
            label, body = (numbered.group(1), numbered.group(2)) if numbered else (None, body)
            opens = re.match(r'(?:\w+\s*:\s*)?do\b\s*(?:(\d+)\s*,?\s*)?(?:(' + IDENT + r')\s*=|while\b|$)', body)
            if opens and not re.match(r'do\w', body):
                depth += 1
                labels.append(opens.group(1))
                if opens.group(2):
                    indices.add(opens.group(2))
            elif re.match(r'end\s*do\b', body):
                depth -= 1
                labels.pop()
            else:
                target = assigned(body)
                if target and target[1] is None:
                    scalars.setdefault(target[0], line)
                elif target and not re.search(r'(?<![a-z_0-9])' + index + r'(?![a-z_0-9])', target[1]):
                    arrays.setdefault(target[0], line)
            while label and labels and labels[-1] == label:              # a labelled loop ends at its label
                depth -= 1
                labels.pop()
            if depth == 0:
                break
        found.append(dict(line=n, index=index, scoped=names,
                          scalars=sorted(set(scalars) - names - indices), arrays=sorted(set(arrays) - names)))
        i = k
    return found


def preprocessed(text, folder, name):
    """A source file's text as the model's makefile hands it to the compiler."""
    (folder / name).write_text(text, encoding='latin-1')
    return subprocess.run([*CPP, name], cwd=folder, check=True, capture_output=True, encoding='latin-1').stdout


def loops_of(text, routine, folder, name):
    """The threaded loops of one routine of a source file."""
    lines = preprocessed(text, folder, name).splitlines()
    low = [line.strip().lower() for line in lines]
    start = next(n for n, line in enumerate(low) if re.match(r'subroutine\s+' + routine + r'\b', line))
    end = next(n for n in range(start, len(low)) if re.match(r'end\s*subroutine\b', low[n]))
    return threaded_loops('\n'.join(lines[start:end + 1]))


# The patch's texts.

def test_the_threads_patch_ends_the_labs_series(cm1_series):
    """The patch follows patch 12 and changes three files. Each line it removes is the last line of a private list,
    which it gives back with names added; every other line it adds is a comment; so it adds no statement."""
    assert cm1_series.names[-1] == PATCH_13 and cm1_series.before(PATCH_13) == PATCH_12
    text = (cm1_series.folder / PATCH_13).read_text(encoding='latin-1')
    assert re.findall(r'^\+\+\+ b/src/(\S+)', text, flags=re.M) == FILES
    removed = [line[1:] for line in text.splitlines() if line.startswith('-') and not line.startswith('---')]
    added = cm1_series.added(PATCH_13)
    assert len(removed) == 4
    for line in removed:
        assert line.strip().lower().startswith('!$omp') and line.rstrip().endswith(')')
        assert [new for new in added if new.startswith(line.rstrip()[:-1] + ',')], line
    for line in added:
        assert len(line) <= 120, line
        assert line.strip().startswith('!'), line                        # a directive or a comment
        for mark in ('TERLUNA_', '//', '/*', '#'):
            assert mark not in line, line
    directives = [uncommented(line.strip()[5:]) for line in added if line.strip().lower().startswith('!$omp')]
    assert len(directives) == 6 and not [d for d in directives if re.search(r'\b(parallel|do|shared)\b', d)]


def test_the_lists_name_what_each_loop_sets_for_its_own_iteration(cm1_series, tmp_path):
    """The screen, on the sources as the makefile preprocesses them. Before the patch it lists, in the longwave
    driver's loop, the three module variables of the layers above the model's top with the height sum, its array and
    the old cloud path's rain; in the shortwave driver's, the height sum, its array and the droplet numbers; and tem4
    in two of calcksquick's three loops. After the patch it lists none, and the lists also name the clean-sky and
    clear-sky fluxes that the drivers hand to rrtmg_lw and rrtmg_sw to fill, which the screen cannot see."""
    needs_compiler()
    misclibs_before = cm1_series.source('misclibs.F', PATCH_12)
    before = dict(
        lw=loops_of(cm1_series.source('module_ra_rrtmg_lw.F', PATCH_12), 'rrtmg_lwrad', tmp_path, 'lw.F'),
        sw=loops_of(cm1_series.source('module_ra_rrtmg_sw.F', PATCH_12), 'rrtmg_swrad', tmp_path, 'sw.F'),
        ks=loops_of(misclibs_before, 'calcksquick', tmp_path, 'misclibs.F'))
    after = dict(
        lw=loops_of(cm1_series.source('module_ra_rrtmg_lw.F', PATCH_13), 'rrtmg_lwrad', tmp_path, 'lw.F'),
        sw=loops_of(cm1_series.source('module_ra_rrtmg_sw.F', PATCH_13), 'rrtmg_swrad', tmp_path, 'sw.F'),
        ks=loops_of(cm1_series.source('misclibs.F', PATCH_13), 'calcksquick', tmp_path, 'misclibs.F'))
    assert [len(found) for found in before.values()] == [1, 1, 3] == [len(found) for found in after.values()]
    (lw,), (sw,), ks = before['lw'], before['sw'], before['ks']
    assert (lw['index'], sw['index']) == ('j', 'j') and [loop['index'] for loop in ks] == ['k', 'k', 'k']
    assert lw['scalars'] == ['deltapnew', 'dzsum', 'minpres', 'ptop'] and lw['arrays'] == ['hgt', 'plwp']
    assert sw['scalars'] == ['dzsum'] and sw['arrays'] == ['hgt', 'qndrop1d']
    assert [loop['scalars'] for loop in ks] == [[], ['tem4'], ['tem4']] and not any(loop['arrays'] for loop in ks)
    for loop in (*after['lw'], *after['sw'], *after['ks']):
        assert not loop['scalars'] and not loop['arrays'], loop
    assert set(LONGWAVE) <= after['lw'][0]['scoped'] and not set(LONGWAVE) & lw['scoped']
    assert set(SHORTWAVE) <= after['sw'][0]['scoped'] and not set(SHORTWAVE) & sw['scoped']
    assert all('tem4' in loop['scoped'] for loop in after['ks'])


def test_the_three_module_variables_are_read_in_the_loop_alone(cm1_series):
    """The longwave module declares minpres, ptop and deltapnew for all its routines, and only the driver's loop reads
    or sets them, so a thread's own copy takes nothing from the rest of the module."""
    text = cm1_series.source('module_ra_rrtmg_lw.F', PATCH_13)
    lines = [uncommented(line).lower() for line in text.splitlines()]
    declared = [n for n, line in enumerate(lines) if re.match(r'\s*real\s*::\s*minpres\s*,\s*ptop\s*,\s*deltapnew', line)]
    assert len(declared) == 1
    start = next(n for n, line in enumerate(lines) if re.match(r'\s*subroutine\s+rrtmg_lwrad\b', line))
    end = next(n for n in range(start, len(lines)) if re.match(r'\s*end\s*subroutine\b', lines[n]))
    for name in ('minpres', 'ptop', 'deltapnew'):
        uses = [n for n, line in enumerate(lines) if re.search(r'(?<![a-z_0-9])' + name + r'(?![a-z_0-9])', line)]
        assert uses[0] == declared[0] and all(start < n < end for n in uses[1:]) and len(uses) >= 3, name


# A row of columns through both drivers, on one thread and on several.

ROW_DRIVER = """
program rrtmg_row
  ! A row of columns of CM1's RRTMG, longwave and shortwave, called as radiation_driver.F calls them: the column of
  ! standard input in every place of the row, its pressures scaled from 1 at the first to `least` at the last, so that
  ! the model's top stands at a different pressure in each. The drivers thread the row.
  use module_ra_rrtmg_lw, only : rrtmg_lwinit, rrtmg_lwrad
  use module_ra_rrtmg_sw, only : rrtmg_swinit, rrtmg_swrad
  implicit none
  integer, parameter :: cldovrlp = 2, calc_clean_atm_diag = 0
  real, parameter :: rd = 287.04, cp = 1005.7, degrad = 3.1415926535897932384626433/180.0
  integer :: nk, ny, j, k, yr, julday, icloud, mp_physics, o3input, aer_opt, no_src_types, sf_surface_physics
  integer :: has_reqc, has_reqi, has_reqs
  logical :: warm_rain, is_cammgmp_used
  real :: gravity, co2, o2, skin_k, emissivity, albedo, cosz, sunlight, p_top, co2out, julian, xtime, gmt
  real :: radt_min, declin, least, factor
  real, allocatable, dimension(:,:,:) :: p3d, p8w, t3d, t8w, pi3d, dz8w, rho3d, qv, qc, qr, qi, qs, qg, cldfra
  real, allocatable, dimension(:,:,:) :: lwten, lwtenc, swten, swtenc, effc, effi, effs, o3
  real, allocatable, dimension(:,:) :: glw, olr, lwcf, emiss, tsk, xland, xice, snow, lwupt, lwuptc, lwdnt, lwdntc
  real, allocatable, dimension(:,:) :: lwupb, lwupbc, lwdnb, lwdnbc, swupt, swuptc, swdnt, swdntc, swupb, swupbc
  real, allocatable, dimension(:,:) :: swdnb, swdnbc, swcf, gsw, xlat, xlong, albd, coszr, coszen, swddir, swddni
  real, allocatable, dimension(:,:) :: swddif, swdownc, swddnic, swddirc
  real, dimension(:,:,:,:), pointer :: tauaer_sw => null(), ssaaer_sw => null(), asyaer_sw => null()

  read(*,*) ny, least
  read(*,*) nk, gravity, co2, o2
  read(*,*) skin_k, emissivity, albedo, cosz, sunlight
  allocate(p3d(1,ny,nk+1), p8w(1,ny,nk+1), t3d(1,ny,nk+1), t8w(1,ny,nk+1), pi3d(1,ny,nk+1), dz8w(1,ny,nk+1))
  allocate(rho3d(1,ny,nk+1), qv(1,ny,nk+1), qc(1,ny,nk+1), qr(1,ny,nk+1), qi(1,ny,nk+1), qs(1,ny,nk+1))
  allocate(qg(1,ny,nk+1), cldfra(1,ny,nk+1), lwten(1,ny,nk+1), lwtenc(1,ny,nk+1), swten(1,ny,nk+1))
  allocate(swtenc(1,ny,nk+1), effc(1,ny,nk+1), effi(1,ny,nk+1), effs(1,ny,nk+1), o3(1,ny,nk+1))
  allocate(glw(1,ny), olr(1,ny), lwcf(1,ny), emiss(1,ny), tsk(1,ny), xland(1,ny), xice(1,ny), snow(1,ny))
  allocate(lwupt(1,ny), lwuptc(1,ny), lwdnt(1,ny), lwdntc(1,ny), lwupb(1,ny), lwupbc(1,ny), lwdnb(1,ny))
  allocate(lwdnbc(1,ny), swupt(1,ny), swuptc(1,ny), swdnt(1,ny), swdntc(1,ny), swupb(1,ny), swupbc(1,ny))
  allocate(swdnb(1,ny), swdnbc(1,ny), swcf(1,ny), gsw(1,ny), xlat(1,ny), xlong(1,ny), albd(1,ny), coszr(1,ny))
  allocate(coszen(1,ny), swddir(1,ny), swddni(1,ny), swddif(1,ny), swdownc(1,ny), swddnic(1,ny), swddirc(1,ny))
  p3d = 0.0; t3d = 0.0; dz8w = 0.0; qv = 0.0; qc = 0.0; qr = 0.0; qi = 0.0; qs = 0.0; qg = 0.0; cldfra = 0.0
  do k = 1, nk
    read(*,*) p3d(1,1,k), t3d(1,1,k), dz8w(1,1,k), qv(1,1,k), qc(1,1,k), qi(1,1,k), qs(1,1,k), cldfra(1,1,k)
  enddo
  do k = 1, nk+1
    read(*,*) p8w(1,1,k), t8w(1,1,k)
  enddo
  p3d(1,1,nk+1) = p8w(1,1,nk+1); t3d(1,1,nk+1) = t8w(1,1,nk+1)
  do j = 2, ny
    factor = 1.0 - (1.0 - least)*real(j-1)/real(ny-1)
    p3d(1,j,:) = factor*p3d(1,1,:); p8w(1,j,:) = factor*p8w(1,1,:)
    t3d(1,j,:) = t3d(1,1,:); t8w(1,j,:) = t8w(1,1,:); dz8w(1,j,:) = dz8w(1,1,:)
    qv(1,j,:) = qv(1,1,:); qc(1,j,:) = qc(1,1,:); qi(1,j,:) = qi(1,1,:); qs(1,j,:) = qs(1,1,:)
    cldfra(1,j,:) = cldfra(1,1,:)
  enddo
  pi3d = (p3d*1.0e-5)**(rd/cp)
  rho3d = p3d/(rd*t3d*(1.0+0.608*qv))
  effc = 10.0e-6; effi = 40.0e-6; effs = 120.0e-6; o3 = 1.0e-12
  lwten = 0.0; lwtenc = 0.0; swten = 0.0; swtenc = 0.0
  glw = 0.0; olr = 0.0; lwcf = 0.0; gsw = 0.0; swcf = 0.0
  emiss = emissivity; tsk = skin_k; albd = albedo; coszen = cosz; coszr = cosz
  xland = 1.0; xice = 0.0; snow = 0.0; xlat = 0.0; xlong = 0.0
  p_top = p8w(1,1,nk+1)
  icloud = 1; warm_rain = .false.; is_cammgmp_used = .false.; mp_physics = 10; o3input = 0
  has_reqc = 1; has_reqi = 1; has_reqs = 1
  yr = 2014; julian = 181.0; julday = 182; xtime = 0.0; gmt = 0.0; radt_min = 30.0; declin = 0.0
  aer_opt = 0; no_src_types = 6; sf_surface_physics = 1

  call rrtmg_lwinit(p_top=p_top, allowed_to_read=.true., myid=0,                 &
                    ids=1, ide=2, jds=1, jde=ny+1, kds=1, kde=nk+1,              &
                    ims=1, ime=1, jms=1, jme=ny, kms=1, kme=nk+1,                &
                    its=1, ite=1, jts=1, jte=ny, kts=1, kte=nk, grv=gravity)
  call rrtmg_swinit(allowed_to_read=.true., myid=0,                              &
                    ids=1, ide=2, jds=1, jde=ny+1, kds=1, kde=nk+1,              &
                    ims=1, ime=1, jms=1, jme=ny, kms=1, kme=nk+1,                &
                    its=1, ite=1, jts=1, jte=ny, kts=1, kte=nk, grv=gravity)
  call rrtmg_lwrad(rthratenlw=lwten, lwtenc=lwtenc,                              &
                   lwupt=lwupt, lwuptc=lwuptc, lwdnt=lwdnt, lwdntc=lwdntc,       &
                   lwupb=lwupb, lwupbc=lwupbc, lwdnb=lwdnb, lwdnbc=lwdnbc,       &
                   glw=glw, olr=olr, lwcf=lwcf, emiss=emiss,                     &
                   p8w=p8w, p3d=p3d, pi3d=pi3d, dz8w=dz8w, tsk=tsk, t3d=t3d,     &
                   t8w=t8w, rho3d=rho3d, r=rd, g=gravity,                        &
                   icloud=icloud, warm_rain=warm_rain, cldfra3d=cldfra,          &
                   cldovrlp=cldovrlp, is_cammgmp_used=is_cammgmp_used,           &
                   xland=xland, xice=xice, snow=snow,                            &
                   qv3d=qv, qc3d=qc, qr3d=qr, qi3d=qi, qs3d=qs, qg3d=qg,         &
                   o3input=o3input, o33d=o3,                                     &
                   f_qv=.true., f_qc=.true., f_qr=.true., f_qi=.true., f_qs=.true., f_qg=.true., &
                   re_cloud=effc, re_ice=effi, re_snow=effs,                     &
                   has_reqc=has_reqc, has_reqi=has_reqi, has_reqs=has_reqs,      &
                   yr=yr, julian=julian, calc_clean_atm_diag=calc_clean_atm_diag, &
                   ids=1, ide=2, jds=1, jde=ny+1, kds=1, kde=nk+1,               &
                   ims=1, ime=1, jms=1, jme=ny, kms=1, kme=nk+1,                 &
                   its=1, ite=1, jts=1, jte=ny, kts=1, kte=nk,                   &
                   mp_physics=mp_physics, co2out=co2out, lab_co2=co2, lab_o2=o2)
  call rrtmg_swrad(rthratensw=swten, swtenc=swtenc,                              &
                   swupt=swupt, swuptc=swuptc, swdnt=swdnt, swdntc=swdntc,       &
                   swupb=swupb, swupbc=swupbc, swdnb=swdnb, swdnbc=swdnbc,       &
                   swcf=swcf, gsw=gsw,                                           &
                   xtime=xtime, gmt=gmt, xlat=xlat, xlong=xlong,                 &
                   radt=radt_min, degrad=degrad, declin=declin,                  &
                   coszr=coszr, julday=julday, solcon=sunlight,                  &
                   albedo=albd, t3d=t3d, t8w=t8w, tsk=tsk,                       &
                   p3d=p3d, p8w=p8w, pi3d=pi3d, rho3d=rho3d, dz8w=dz8w,          &
                   cldfra3d=cldfra, is_cammgmp_used=is_cammgmp_used,             &
                   r=rd, g=gravity, icloud=icloud, warm_rain=warm_rain,          &
                   cldovrlp=cldovrlp, xland=xland, xice=xice, snow=snow,         &
                   qv3d=qv, qc3d=qc, qr3d=qr, qi3d=qi, qs3d=qs, qg3d=qg,         &
                   o3input=o3input, o33d=o3, aer_opt=aer_opt, no_src=no_src_types, &
                   sf_surface_physics=sf_surface_physics,                        &
                   f_qv=.true., f_qc=.true., f_qr=.true., f_qi=.true., f_qs=.true., f_qg=.true., &
                   re_cloud=effc, re_ice=effi, re_snow=effs,                     &
                   has_reqc=has_reqc, has_reqi=has_reqi, has_reqs=has_reqs,      &
                   calc_clean_atm_diag=calc_clean_atm_diag,                      &
                   ids=1, ide=2, jds=1, jde=ny+1, kds=1, kde=nk+1,               &
                   ims=1, ime=1, jms=1, jme=ny, kms=1, kme=nk+1,                 &
                   its=1, ite=1, jts=1, jte=ny, kts=1, kte=nk,                   &
                   tauaer3d_sw=tauaer_sw, ssaaer3d_sw=ssaaer_sw, asyaer3d_sw=asyaer_sw, &
                   swddir=swddir, swddni=swddni, swddif=swddif,                  &
                   swdownc=swdownc, swddnic=swddnic, swddirc=swddirc,            &
                   xcoszen=coszen, yr=yr, julian=julian, mp_physics=mp_physics, co2out=co2out, &
                   lab_co2=co2, lab_o2=o2)
  write(*,'(a)') 'VALUES'
  do j = 1, ny
    call show('lwten', lwten(1,j,1:nk)); call show('lwtenc', lwtenc(1,j,1:nk))
    call show('swten', swten(1,j,1:nk)); call show('swtenc', swtenc(1,j,1:nk))
    call show('fluxes', (/ olr(1,j), glw(1,j), lwupt(1,j), lwuptc(1,j), lwdnb(1,j), lwdnbc(1,j), lwupb(1,j),   &
                           gsw(1,j), swcf(1,j), swdnt(1,j), swupt(1,j), swuptc(1,j), swdnb(1,j), swdnbc(1,j),  &
                           swupb(1,j), swddir(1,j), swddif(1,j), swdownc(1,j), swddirc(1,j) /))
  enddo
contains
""" + SHOW + """
end program rrtmg_row
"""
ROW = dict(columns=96, least=0.6)        # the last column's pressures are 0.6 of the first's


def row(exe, threads):
    """The row's rows of bits, in the order the driver prints them: five for each column. Each thread has the stack
    the lab's runner gives it, which holds the drivers' private arrays."""
    text = f'{ROW["columns"]} {ROW["least"]!r}\n' + column(MOON, **MOON_COLUMN)
    done = subprocess.run([str(exe)], input=text, capture_output=True, text=True, cwd=exe.parent,
                          env={**os.environ, 'OMP_NUM_THREADS': str(threads), 'OMP_DYNAMIC': 'false',
                               'OMP_STACKSIZE': '512M'})
    if done.returncode or 'VALUES\n' not in done.stdout:
        raise RuntimeError(done.stdout[-600:] + done.stderr[-600:])
    return [line.split() for line in done.stdout.partition('VALUES\n')[2].splitlines()]


@pytest.fixture(scope='module')
def rows(cm1_series, tmp_path_factory):
    """The row's driver on the series' end under the lab's flags: module_ra_etc.F and RRTMG's two files, about 1.7 MB
    beside the two tables."""
    needs_compiler()
    folder = tmp_path_factory.mktemp('row')
    names = ('module_ra_etc.F', 'module_ra_rrtmg_lw.F', 'module_ra_rrtmg_sw.F')
    exe = build(folder, [(name, cm1_series.source(name, PATCH_13)) for name in names], ROW_DRIVER, FLAGS['native'])
    for name, content in cm1_series.data.items():
        (folder / name).write_bytes(content)
    return exe


def test_a_row_of_unlike_columns_returns_the_one_thread_bits_on_eight_threads(rows):
    """Ninety-six columns whose tops stand at pressures from 1 to 0.6 of the first's, through the longwave and the
    shortwave driver. Each column's heating rates, all-sky and clear-sky, and its fluxes at the top and the ground
    are the same bits on eight threads as on one, in each of three runs; the columns differ from one another, so a
    column given another's layers above the top would show."""
    one = row(rows, 1)
    assert len(one) == 5 * ROW['columns'] and [line[0] for line in one[:5]] == ['lwten', 'lwtenc', 'swten', 'swtenc',
                                                                                 'fluxes']
    longwave = {tuple(line[1:]) for line in one if line[0] == 'lwtenc'}
    assert len(longwave) == ROW['columns']                               # no two columns alike
    for trial in range(3):
        assert row(rows, 8) == one, trial
