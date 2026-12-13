"""Patch 27 of models/exoplasim/patches, the exponent of the longwave correction's rows (notes/exoplasim.md, "Longwave
by height"), read from the series' sources, and its routine compiled alone beside the off-line copy.

From the sources alone: the patch touches radmod.f90 and no other file; it declares the exponent as an integer, 4 by
default, reads it through a statement of radmod_nl of its own, stops a run whose namelist states one outside 0 to 4
and broadcasts it once; lw_correction takes it as the power of each temperature ratio in its two statements, the
ground's and the layers', and is the earlier source otherwise; twilight_lw keeps its fourth power. The patch removes
two lines, the two statements it restates.

Compiled alone under ExoPlaSim's flags, in double and in single precision, lw_correction from the patched source
returns at the default, and at a stated 4, the bits of the routine before the patch, on columns of 150 to 330 K. At
each exponent from 0 to 4 it returns what the off-line copy forms (climate/gcm/plasim_longwave.py, `escape` and
`with_escape`), and at 0 each row leaves its layer as lwcorr.dat states it, whatever the temperatures. The model's
runs are in lab/tests/test_longwave_exponent.py.

The lab's own file."""
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_longwave as pl

PATCH = '27-longwave-exponent.patch'
STATEMENTS = {   # the two statements before the patch and after it
    'zsum = (zland*lwcl(NLEP) + (1.-zland)*lwcs(NLEP)) * (dt(jhor,NLEP) / lwct(NLEP))**4':
        'zsum = (zland*lwcl(NLEP) + (1.-zland)*lwcs(NLEP)) * (dt(jhor,NLEP) / lwct(NLEP))**nlwcexp',
    'zsum = zsum + (zland*lwcl(jlev) + (1.-zland)*lwcs(jlev)) * (dt(jhor,jlev) / lwct(jlev))**4':
        'zsum = zsum + (zland*lwcl(jlev) + (1.-zland)*lwcs(jlev)) * (dt(jhor,jlev) / lwct(jlev))**nlwcexp',
}
MESSAGE = 'radmod_nl: NLWCEXP is an integer from 0 to 4'
# ExoPlaSim's own compile flags (most_compiler's MOST_F90_OPTS), with compile.sh's double precision and without it
GCM_FLAGS = ('-O3', '-cpp', '-fcheck=all', '-ffpe-trap=invalid,zero,overflow', '-ffpe-summary=none', '-finit-real=zero')
PRECISIONS = {8: ('-fdefault-real-8',), 4: ()}
FORTRAN = pytest.mark.skipif(shutil.which('gfortran') is None, reason='the test takes gfortran')
NHOR, NLEV = 48, 15
STUB = """
      module radmod
      integer, parameter :: NHOR = {nhor}, NLEV = {nlev}, NLEP = NLEV + 1
      real :: dls(NHOR), dt(NHOR,NLEP), dftu(NHOR,NLEP), dlwfl(NHOR,NLEP)
      real :: lwcl(NLEP), lwcs(NLEP), lwct(NLEP)
{declaration}
      end module radmod
"""
HARNESS = """
      program harness
      use radmod
      implicit none
      integer :: jhor, jlev
      {read}
      read(*,*) (lwcl(jlev), jlev=1,NLEP)
      read(*,*) (lwcs(jlev), jlev=1,NLEP)
      read(*,*) (lwct(jlev), jlev=1,NLEP)
      do jhor=1,NHOR
       read(*,*) dls(jhor)
       read(*,*) (dt(jhor,jlev), jlev=1,NLEP)
       read(*,*) (dlwfl(jhor,jlev), jlev=1,NLEP)
      enddo
      dftu(:,:) = 0.0
      call lw_correction
      do jhor=1,NHOR
       write(*,'(*(es26.17e3))') (dftu(jhor,jlev), jlev=1,NLEP), (dlwfl(jhor,jlev), jlev=1,NLEP)
      enddo
      end program harness
"""


def _code(line: str) -> str:
    """A source line without its comment and trailing blanks."""
    return line.split('!')[0].rstrip()


def _between(text: str, start: str, end: str) -> str:
    return text[text.index(start):text.index(end, text.index(start)) + len(end)]


def _routine(radmod: str, name: str) -> str:
    return _between(radmod, f'      subroutine {name}\n', f'      end subroutine {name}') + '\n'


def test_patch_27_declares_reads_checks_and_broadcasts_an_exponent_of_four(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PATCH))
    radmod = series_sources.source('radmod.f90', PATCH)
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    assert re.findall(r'^ *integer :: nlwcexp = (\S+)', radmod, flags=re.M) == ['4']
    statements = [_code(x).replace(' ', '') for x in re.findall(r'^ *namelist/radmod_nl/(.*)$', radmod, flags=re.M)]
    assert statements.count('nlwcexp') == 1 and len(statements) == 4     # PlaSim's, patches 25's and 26's, this one
    own = lambda text: _between(text, '      namelist/radmod_nl/ndcycle', '      namelist/radmod_nl/zicewf,zicerf')
    assert own(radmod) == own(earlier)
    assert len(re.findall(r'call mpbci\(nlwcexp\)', radmod)) == 1
    # An exponent outside 0 to 4 stops the run on the root, as it reads the namelist and before it is broadcast.
    radini = _between(radmod, '      subroutine radini', '      end subroutine radini')
    codes = [_code(line).strip() for line in radini.splitlines() if _code(line).strip()]
    k = codes.index('if (nlwcexp < 0 .or. nlwcexp > 4) then')
    assert codes[k + 1] == f"call mpabort('{MESSAGE}')" and codes[k + 2] == 'endif'
    assert len(MESSAGE) <= 60                                    # what mpabort's line holds of a message
    assert radini.index('read(11,radmod_nl)') < radini.index('nlwcexp < 0') < radini.index('call mpbci(nlwcexp)')
    assert radini.index('nlwcexp < 0') < radini.index('endif ! (mypid==NROOT)')
    # The patch touches radmod.f90 alone, and patch 09's own file stays as it was written.
    before = series_sources.before(PATCH)
    for name in ('plasim.f90', 'plasimmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90'):
        assert series_sources.source(name, PATCH) == series_sources.source(name, before), name
    assert before == '26-cold-cloud-factors.patch'
    assert 'nlwcexp' not in (series_sources.folder / '09-longwave-by-height.patch').read_text()


def test_the_correction_takes_the_exponent_in_its_two_statements_and_is_the_earlier_source_otherwise(series_sources):
    """Each of the two statements stands once with the exponent where the source before the patch holds it once with
    the literal 4, both in lw_correction; the patch removes those two lines and no other; the exponent appears in no
    statement of the series besides these, its declaration, its namelist, its check and its broadcast; and
    twilight_lw, whose escape shares the form, is the earlier routine with its fourth power."""
    radmod = series_sources.source('radmod.f90', PATCH)
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    codes = [_code(line).strip() for line in radmod.splitlines()]
    before = [_code(line).strip() for line in earlier.splitlines()]
    for old, new in STATEMENTS.items():
        assert codes.count(new) == 1 and codes.count(old) == 0 and before.count(old) == 1, old
    removed = [_code(line[1:]).strip() for line in (series_sources.folder / PATCH).read_text().splitlines()
               if line.startswith('-') and not line.startswith('---')]
    assert sorted(removed) == sorted(STATEMENTS)
    routine = _routine(radmod, 'lw_correction')
    assert all(new in routine for new in STATEMENTS.values()) and '**4' not in routine
    drop = lambda text: [_code(line) for line in text.splitlines() if _code(line).strip()]
    assert [line.replace('**nlwcexp', '**4') for line in drop(routine)] == drop(_routine(earlier, 'lw_correction'))
    uses = [line for name in ('radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'plasim.f90', 'plasimmod.f90', 'outmod.f90')
            for line in series_sources.source(name, PATCH).splitlines() if re.search(r'\bnlwcexp\b', _code(line))]
    assert len(uses) == 1 + 1 + 1 + 1 + 2       # declared, named, checked, broadcast, and the two statements
    assert _routine(radmod, 'twilight_lw') == _routine(earlier, 'twilight_lw')
    assert _routine(radmod, 'twilight_lw').count('**4') == 2
    # The routine runs with the correction on alone, after lwr has formed its fluxes, as before the patch.
    assert radmod.count('if (nlwcorr == 1) call lw_correction') == 1 == earlier.count('if (nlwcorr == 1) call lw_correction')


def _harness(folder, radmod: str, precision: int, declared: bool, reads: bool):
    """lw_correction from a source, compiled alone against a stub of radmod's arrays: with the source's own
    declaration of the exponent where it has one, and the exponent read from the input where `reads`."""
    folder.mkdir(parents=True, exist_ok=True)
    declaration = ''
    if declared:
        declaration = re.search(r'^ *integer :: nlwcexp = 4[^\n]*$', radmod, flags=re.M).group(0)
    files = {'stub.f90': STUB.format(nhor=NHOR, nlev=NLEV, declaration=declaration),
             'routine.f90': _routine(radmod, 'lw_correction'),
             'harness.f90': HARNESS.format(read='read(*,*) nlwcexp' if reads else '')}
    for name, text in files.items():
        (folder / name).write_text(text)
    subprocess.run(['gfortran', *GCM_FLAGS, *PRECISIONS[precision], '-o', 'harness', *files], cwd=folder, check=True,
                   capture_output=True)
    return folder / 'harness'


def _columns(seed: int = 27) -> dict:
    """Columns of the Open Moon's fifteen levels: temperatures of 150 to 330 K, a land share of 0 or 1, a net flux
    for the correction to act on, and a table whose rows change sign with height and from land to sea."""
    rng = np.random.default_rng(seed)
    t = np.linspace(165.0, 300.0, NLEV)[None, :] + rng.uniform(-15.0, 30.0, (NHOR, NLEV))
    ts = 255.0 + 70.0 * rng.random(NHOR)
    table = dict(land=np.round(rng.uniform(-14.0, 19.0, NLEV + 1), 4), sea=np.round(rng.uniform(-14.0, 19.0, NLEV + 1), 4),
                 temperature_k=np.round(np.r_[np.linspace(160.0, 300.0, NLEV), 301.0], 3))
    return dict(t=t, ts=ts, land=(np.arange(NHOR) % 3 == 0).astype(float), net=rng.uniform(-260.0, 60.0, (NHOR, NLEV + 1)),
                table=table)


def _input(c: dict, exponent=None) -> str:
    num = lambda values: ' '.join(repr(float(x)) for x in values)                      # noqa: E731
    lines = ([] if exponent is None else [str(exponent)]) + [num(c['table'][k]) for k in ('land', 'sea', 'temperature_k')]
    for k in range(NHOR):
        lines += [repr(float(c['land'][k])), num(np.r_[c['t'][k], c['ts'][k]]), num(c['net'][k])]
    return '\n'.join(lines) + '\n'


def _run(exe, text: str) -> tuple[str, np.ndarray, np.ndarray]:
    out = subprocess.run([str(exe)], input=text, capture_output=True, text=True, check=True).stdout
    values = np.array([[float(x) for x in row.split()] for row in out.strip('\n').split('\n')])
    assert values.shape == (NHOR, 2 * (NLEV + 1))
    return out, values[:, :NLEV + 1], values[:, NLEV + 1:]


@FORTRAN
@pytest.mark.parametrize('precision', sorted(PRECISIONS))
def test_at_the_default_the_patched_routine_returns_the_bits_of_the_routine_before_it(tmp_path, series_sources, precision):
    """The literal 4 of patch 09 compiles to two multiplications, and the integer exponent of patch 27 to the
    library's power by squaring, which at 4 multiplies the same two squares: the upward flux and the net flux come
    out digit for digit, in the 17 significant digits that hold a double, with the exponent unstated and stated."""
    radmod = series_sources.source('radmod.f90', PATCH)
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    c = _columns()
    before = _run(_harness(tmp_path / 'before', earlier, precision, declared=False, reads=False), _input(c))
    unstated = _run(_harness(tmp_path / 'unstated', radmod, precision, declared=True, reads=False), _input(c))
    stated = _harness(tmp_path / 'stated', radmod, precision, declared=True, reads=True)
    assert before[0] == unstated[0] == _run(stated, _input(c, 4))[0]
    assert np.abs(before[1]).max() > 10.0                               # the routine acted: W/m2 carried upward
    for other in (0, 1, 2, 3):
        assert _run(stated, _input(c, other))[0] != before[0]


@FORTRAN
def test_at_each_exponent_the_patched_routine_returns_what_the_copy_forms(tmp_path, series_sources):
    radmod = series_sources.source('radmod.f90', PATCH)
    exe = _harness(tmp_path / 'stated', radmod, 8, declared=True, reads=True)
    c = _columns()
    rows = pl.correction_rows(c['land'], c['table'])
    for exponent in pl.EXPONENTS:
        _, up, net = _run(exe, _input(c, exponent))
        terms = pl.escape(c['t'], c['ts'], rows, c['table']['temperature_k'], exponent)
        copy = pl.with_escape(c['net'], terms)
        assert np.allclose(net, copy, rtol=0.0, atol=1e-11) and np.allclose(up, copy - c['net'], rtol=0.0, atol=1e-11)
    # Rows held fixed: each column gives up its rows' sums from the ground upward, on these temperatures and on
    # temperatures 60 K lower.
    _, up, _ = _run(exe, _input(c, 0))
    assert np.allclose(up, -np.cumsum(rows[:, ::-1], axis=1)[:, ::-1], rtol=0.0, atol=1e-11)
    colder = dict(c, t=c['t'] - 60.0, ts=c['ts'] - 60.0)
    assert _run(exe, _input(colder, 0))[0] == _run(exe, _input(c, 0))[0]
    assert _run(exe, _input(colder, 4))[0] != _run(exe, _input(c, 4))[0]
