"""Patch 25 of models/exoplasim/patches, the equinox's regression (notes/exoplasim.md), on runs the lab's adapter writes
and builds the lab compiles, two processes each.

At its default the patch leaves the run of the build before it byte for byte, its restart among the files. With a
regressing equinox the Sun's place comes from the model itself: PlaSim's raw output holds the Sun's declination and
its distance at each write (outmod.f90, outsc; codes 52 and 53), and a run that writes at every step gives them step
by step, to be set beside the copy of PlaSim's orbit in python/climate/gcm/precession.py. The step the regression is
counted from comes from the model's own line in plasim_diag and from its restart's record. The world is Earth's
control with a regression of five days, the tests' own, so that two days of a run turn the equinox by 144 degrees.
The runs test the code's path; none of them is a climate."""
import hashlib
import re
import shutil
import struct
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_column as pc
from climate.gcm import precession as prc
from worldlab import builds, derive, exoplasim as ex
from worldlab.roots import root
from worldlab.spec import Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
PERIOD_DAYS = 5.0                           # the tests' regression: a whole turn of the equinox in five days
WORLD = {**EARTH, 'rotation': {**EARTH['rotation'], 'equinox_regression_days': PERIOD_DAYS}}
STEPS = 96                                  # two days of 30-minute steps
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")


def _run(count_from=None, patches=None, **switches) -> dict:
    run = {**DEFAULTS, 'ranks': RANKS}
    if patches is not None:
        run['patches'] = patches
    if count_from is not None:
        run['equinox_regression'] = {'count_from': count_from}
    return {**run, 'switches': {**run['switches'], **switches}}


def _executable(run):
    return builds.build(run, store=STORE, env=ENV) / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)


def _plasim(folder, executable, steps: int) -> subprocess.CompletedProcess:
    """PlaSim run for `steps` steps, writing its output at every step. Returns the finished process; `_ended` tells
    a run that ended from one PlaSim stopped."""
    text = (folder / 'plasim_namelist').read_text()
    for name, value in (('N_RUN_YEARS', 0), ('N_RUN_MONTHS', 0), ('N_RUN_DAYS', 0), ('N_RUN_STEPS', steps),
                        ('NSTPW', 1)):
        text, count = re.subn(rf'^ {name} = .*$', f' {name} = {value}', text, flags=re.M)
        assert count == 1, name
    (folder / 'plasim_namelist').write_text(text)
    for name in ('plasim_status', 'plasim_output', 'plasim_diag'):
        (folder / name).unlink(missing_ok=True)
    return subprocess.run(['nice', '-n', '10', 'mpirun', '-np', str(RANKS), str(executable)], cwd=folder,
                          capture_output=True, text=True, timeout=1800)


def _ended(folder, done) -> bool:
    """Whether the run reached its end: PlaSim's abort leaves mpirun's exit code at 0 (mpimod.f90:385), so the run's
    own files decide with it."""
    return done.returncode == 0 and 'MPI_ABORT' not in done.stdout + done.stderr \
        and not (folder / 'Abort_Message').exists() and (folder / 'plasim_status').is_file()


def _sha256(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _scalars(folder, code: int) -> dict:
    """A scalar of PlaSim's raw output by the steps since the run's start that its headers state (outmod.f90,
    writescalar: a header of eight integers and one real of the build's precision)."""
    raw = pc.iter_records(folder / 'plasim_output')
    found, header = {}, None
    for record in raw:
        if header is not None and len(record) in (4, 8) and header[0] == code:
            found[header[6]] = struct.unpack('<d' if len(record) == 8 else '<f', record)[0]
        header = struct.unpack('<8i', record) if len(record) == 32 else None
    assert found, f'{folder} holds no record of code {code}'
    return found


def _count(folder):
    """The regression as the model states it in plasim_diag: its period in orbital years and the step it is counted
    from, or None where the equinox is held and the model prints no such line."""
    line = re.search(r'\* The equinox regresses once in\s*([-+0-9.Ee]+)\s*orbital years, counted from step\s*([-0-9.]+)',
                     (folder / 'plasim_diag').read_text())
    return None if line is None else (float(line.group(1)), float(line.group(2)))


def _record(path, name: str):
    from climate.gcm import levels as lv
    return dict((n.strip(), data) for n, data in lv.read_records(path)).get(name)


def _orbit(folder) -> dict:
    """What the copy of the orbit takes from the run's files: the orbit's three constants and n_steps_per_year."""
    planet = (folder / 'planet_namelist').read_text()
    value = lambda text, key: float(re.search(rf'^\s*{key}\s*=\s*([-+0-9.eEdD]+)', text, re.M).group(1))
    step_min = value((folder / 'plasim_namelist').read_text(), 'MPSTEP')
    return dict(steps_per_year=int(np.rint(value(planet, 'SIDEREAL_YEAR') / (step_min * 60.0))),
                eccen=value(planet, 'ECCEN'), mvelp_deg=value(planet, 'MVELP'), obliq_deg=value(planet, 'OBLIQ'))


def _write(folder, run, world=WORLD):
    return ex.write_run(folder, world, CONTROL, run, calibrations=ex.Calibrations.identity(), store=STORE)


@needs_build
def test_patch_25_at_its_default_runs_byte_for_byte_and_a_regressing_equinox_moves_the_sun(tmp_path):
    """Earth's control over two days on two processes. The folder the adapter writes for the build of patches 01-24,
    whose radmod_namelist names no PRECYEARS, gives the same output and restart under the build of the series through
    patch 25, and so does the folder that states PRECYEARS 0; neither restart holds a count. With the equinox
    regressing once in five days the model states the count from its first step, its restart carries that step, and
    its Sun follows the copy of the orbit: the declination at every step, which the held equinox leaves by up to
    tens of degrees, and the held run's distance to rounding."""
    patches = list(ex.series(DEFAULTS))[:25]
    assert patches[-1] == ex.PATCH_25
    twenty_four = _run(patches=patches[:24])
    executables = {24: _executable(twenty_four), 25: _executable(_run(patches=patches))}
    written = {'twenty_four': twenty_four, 'quiet': _run(patches=patches),
               'regressing': _run(patches=patches, equinox='regressing')}
    for name, run in written.items():
        record = _write(tmp_path / name, run)
        assert record['switches']['equinox'] == ('regressing' if name == 'regressing' else 'held')
        assert ('equinox_regression' in record) == (name == 'regressing')
    lines = lambda name: [line.strip() for line in (tmp_path / name / 'radmod_namelist').read_text().splitlines()
                          if line.split() and line.split()[0] in ('PRECYEARS', 'PRECSTEP0')]
    years = PERIOD_DAYS / derive.year_days(EARTH)
    assert [lines(name) for name in written] == [[], ['PRECYEARS = 0.0'], [f'PRECYEARS = {years!r}']]
    out, sun, count, carried = {}, {}, {}, {}
    for name, build in (('twenty_four', 24), ('twenty_four', 25), ('quiet', 25), ('regressing', 25)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        assert _ended(folder, _plasim(folder, executables[build], STEPS))
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        sun[name, build] = (_scalars(folder, 52), _scalars(folder, 53))
        count[name, build] = _count(folder) if build == 25 else None
        carried[name, build] = _record(folder / 'plasim_status', 'precstep0')
        first = struct.unpack('<i', _record(folder / 'plasim_status', 'nstep'))[0] - STEPS
        orbit = _orbit(folder)
        if (name, build) != ('regressing', 25):
            shutil.rmtree(folder)
    assert out['twenty_four', 25] == out['twenty_four', 24] == out['quiet', 25]
    assert out['regressing', 25][0] != out['quiet', 25][0] and out['regressing', 25][1] != out['quiet', 25][1]
    assert carried['twenty_four', 24] is carried['twenty_four', 25] is carried['quiet', 25] is None
    assert count['quiet', 25] is None and count['twenty_four', 25] is None
    # The regressing run: the count from its first step, in the model's line and in its restart.
    assert count['regressing', 25] == (pytest.approx(years, rel=1e-7), float(first))
    assert struct.unpack('<d', carried['regressing', 25])[0] == float(first)
    # Its Sun beside the copy of the orbit, at the step each record's header states.
    held_decl, held_dist = sun['quiet', 25]
    decl, dist = sun['regressing', 25]
    assert sorted(decl) == sorted(held_decl) == list(range(STEPS)) or sorted(decl) == list(range(1, STEPS + 1))
    since = np.array(sorted(decl))
    steps = first + since
    found = np.array([decl[k] for k in since])
    offsets = {off: float(np.abs(found - np.degrees(prc.sun(steps + off, **orbit, years=years, step0=first)[0])).max())
               for off in (-1, 0)}
    assert min(offsets.values()) < 2e-5, offsets            # degrees: the output's single precision
    off = min(offsets, key=offsets.get)
    held = np.array([held_decl[k] for k in since])
    assert np.abs(held - np.degrees(prc.sun(steps + off, **orbit)[0])).max() < 2e-5
    assert np.abs(found - held).max() > 10.0                # the equinox has turned 144 degrees by the run's end
    assert np.allclose([dist[k] for k in since], [held_dist[k] for k in since], rtol=0, atol=1e-12)


@needs_build
def test_a_restart_carries_the_count_and_a_restart_without_one_takes_a_stated_step(tmp_path):
    """One day of a regressing run, then a second day from its restart: the restarted run reads the count its restart
    carries, states it in its own line and hands it on, and its Sun continues the copy of the orbit counted from the
    first run's first step, where a count begun again at the restart would hold it tens of degrees away. A held run's
    restart carries no count: a regressing run left to the state stops on it, PlaSim's own stop for a record its
    restart lacks, and one that states the restart's own step goes on, its equinox regressing from that step."""
    patches = list(ex.series(DEFAULTS))[:25]
    executable = _executable(_run(patches=patches))
    years = PERIOD_DAYS / derive.year_days(EARTH)
    half = STEPS // 2

    def restarted(source, folder, run):
        _write(folder, run)
        shutil.copy2(source / 'plasim_status', folder / 'plasim_restart')
        return _plasim(folder, executable, half)

    # A regressing run and its restart.
    one = tmp_path / 'one'
    _write(one, _run(patches=patches, equinox='regressing'))
    assert _ended(one, _plasim(one, executable, half))
    first = struct.unpack('<i', _record(one / 'plasim_status', 'nstep'))[0] - half
    assert _count(one)[1] == float(first)
    two = tmp_path / 'two'
    assert _ended(two, restarted(one, two, _run(patches=patches, equinox='regressing')))
    assert _count(two) == (pytest.approx(years, rel=1e-7), float(first))
    assert struct.unpack('<d', _record(two / 'plasim_status', 'precstep0'))[0] == float(first)
    orbit = _orbit(two)
    decl = _scalars(two, 52)
    since = np.array(sorted(decl))
    found = np.array([decl[k] for k in since])
    start = first + half
    carried = {off: float(np.abs(found - np.degrees(prc.sun(start + since + off, **orbit, years=years,
                                                            step0=first)[0])).max()) for off in (-1, 0)}
    assert min(carried.values()) < 2e-5, carried
    off = min(carried, key=carried.get)
    begun_again = np.degrees(prc.sun(start + since + off, **orbit, years=years, step0=start)[0])
    assert np.abs(found - begun_again).max() > 10.0

    # A held run's restart, which carries no count.
    held = tmp_path / 'held'
    _write(held, _run(patches=patches))
    assert _ended(held, _plasim(held, executable, half))
    assert _record(held / 'plasim_status', 'precstep0') is None
    stopped = tmp_path / 'stopped'
    done = restarted(held, stopped, _run(patches=patches, equinox='regressing'))
    assert not _ended(stopped, done)
    diag = (stopped / 'plasim_diag').read_text() if (stopped / 'plasim_diag').is_file() else ''
    said = diag + done.stdout + done.stderr
    assert "a restart without one takes PRECSTEP0" in said and 'was not found' in said
    stated = tmp_path / 'stated'
    held_step = struct.unpack('<i', _record(held / 'plasim_status', 'nstep'))[0]
    assert _ended(stated, restarted(held, stated, _run(patches=patches, equinox='regressing', count_from=held_step)))
    assert _count(stated) == (pytest.approx(years, rel=1e-7), float(held_step))
    decl = _scalars(stated, 52)
    since = np.array(sorted(decl))
    expected = np.degrees(prc.sun(held_step + since + off, **_orbit(stated), years=years, step0=held_step)[0])
    assert np.abs(np.array([decl[k] for k in since]) - expected).max() < 2e-5
