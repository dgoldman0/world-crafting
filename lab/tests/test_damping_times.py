"""Patch 23 of models/exoplasim/patches, the damping times at their stated lengths (defect log A15), on runs the lab's
adapter writes and builds the lab compiles, two processes each.

At its default the patch leaves the run of the build before it byte for byte. The days over which each damping acts
come from the model itself: as it starts, the patched initpm prints, from each rate as converted, the 24-hour days
over which that rate e-folds, sidereal_day/(2 pi rate), the unit of PlaSim's scaled time being sidereal_day/2 pi
seconds. PlaSim's own line of the diffusion coefficient in m2/s, the rate times ww and the radius squared, gives the
same change a second time. With PlaSim's conversion each of the seven times acts over its stated length times
sidereal_day/86,400 s; with NDAMPTIME 1 over its stated length. The runs test the code's path; none of them is a
climate."""
import re
import shutil
import subprocess

import pytest

from worldlab import builds, derive, exoplasim as ex, geography
from worldlab.data import DataError, Manifest
from worldlab.roots import root
from worldlab.spec import Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
MOON, OPEN_MOON = LIB.world('moon'), LIB.scenario('moon/open-moon')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
# The stated days: PlaSim's presets at T21 for the diffusion of divergence, vorticity, temperature and humidity and for
# the friction on the top two of ten levels, and the test's own for the Newtonian cooling and the top sponge.
DIFFUSION = {'tdissd': 0.2, 'tdissz': 1.1, 'tdisst': 5.6, 'tdissq': 0.1}
FRICTION = {1: 20.0, 2: 100.0}
COOLING, SPONGE = 15.0, 2.0
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")


def _stored(pin) -> bool:
    try:
        return STORE is not None and bool(Manifest().paths(pin, store=STORE))
    except DataError:
        return False


def _run(base=DEFAULTS, **switches) -> dict:
    run = {**base, 'ranks': RANKS}
    return {**run, 'switches': {**run['switches'], **switches}}


def _executable(run):
    return builds.build(run, store=STORE, env=ENV) / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)


def _plasim(folder, executable, steps: int) -> None:
    """PlaSim run for `steps` steps; refused where PlaSim aborts, which mpirun reports with its own exit code of 0
    (mpimod.f90:385)."""
    text = (folder / 'plasim_namelist').read_text()
    for name, value in (('N_RUN_YEARS', 0), ('N_RUN_MONTHS', 0), ('N_RUN_DAYS', 0), ('N_RUN_STEPS', steps)):
        text, count = re.subn(rf'^ {name} = .*$', f' {name} = {value}', text, flags=re.M)
        assert count == 1, name
    (folder / 'plasim_namelist').write_text(text)
    done = subprocess.run(['nice', '-n', '10', 'mpirun', '-np', str(RANKS), str(executable)], cwd=folder,
                          capture_output=True, text=True, timeout=1800)
    assert done.returncode == 0 and 'MPI_ABORT' not in done.stdout + done.stderr, done.stderr[-2000:]
    assert not (folder / 'Abort_Message').exists() and (folder / 'plasim_status').is_file()


def _sha256(path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


@needs_build
def test_patch_23_at_its_default_runs_byte_for_byte_and_on_changes_the_run(tmp_path):
    """Earth's control over two days on two processes. The folder the adapter writes for the build of patches 01-22,
    whose plasim_namelist names no NDAMPTIME, gives the same output and restart under the build of the series through
    patch 23, and so does the folder that states NDAMPTIME 0. With NDAMPTIME 1 the run ends in another state."""
    patches = list(ex.series(DEFAULTS))[:23]
    assert patches[-1] == ex.PATCH_23
    upto = lambda count, **switches: {**_run(**switches), 'patches': patches[:count]}
    twenty_two = upto(22)
    executables = {22: _executable(twenty_two), 23: _executable(upto(23))}
    written = {'twenty_two': twenty_two, 'quiet': upto(23), 'stated': upto(23, damping_times='stated')}
    for name, run in written.items():
        record = ex.write_run(tmp_path / name, EARTH, CONTROL, run, calibrations=ex.Calibrations.identity(), store=STORE)
        assert record['switches']['damping_times'] == ('stated' if name == 'stated' else 'plasim')
    lines = lambda name: [line for line in (tmp_path / name / 'plasim_namelist').read_text().splitlines()
                          if line.split()[0] == 'NDAMPTIME']
    assert [lines(name) for name in written] == [[], [' NDAMPTIME = 0'], [' NDAMPTIME = 1']]
    out = {}
    for name, build in (('twenty_two', 22), ('twenty_two', 23), ('quiet', 23), ('stated', 23)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        _plasim(folder, executables[build], 96)
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        shutil.rmtree(folder)
    assert out['twenty_two', 23] == out['twenty_two', 22] == out['quiet', 23]
    assert out['stated', 23][0] != out['quiet', 23][0] and out['stated', 23][1] != out['quiet', 23][1]


def _acting(folder) -> dict:
    """The lines of plasim_diag that state the damping: the conversion's day, the 24-hour days over which each rate
    acts, PlaSim's stated time of the temperature's diffusion and its diffusion coefficient in m2/s."""
    diag = (folder / 'plasim_diag').read_text()
    number = r'([-+0-9.Ee]+)'
    out = {'day': re.search(r'\* Damping times converted by the (sidereal|24-hour) day', diag).group(1)}
    for name in DIFFUSION:
        out[name] = tuple(float(x) for x in re.search(rf'\* {name}\s+{number}\s+to\s+{number}', diag).groups())
    for name in ('tfrc', 'restim'):
        out[name] = {int(k): float(v) for k, v in re.findall(rf'\* {name}\s+at level\s+(\d+)\s+{number}', diag)}
    out['dampsp'] = float(re.search(rf'\* dampsp\s+{number}', diag).group(1))
    out['stated_days'] = float(re.search(r'e-folding time for smallest scale =\s*([0-9.]+) days', diag).group(1))
    out['coefficient_m2_s'] = float(re.search(rf'Diffusion coefficient =\s*{number}', diag).group(1))
    return out


def _started(folder, world, scenario, run, surface=None) -> dict:
    """A two-step run of `run`, its plasim_namelist given the Newtonian cooling's time on every level and the top
    sponge's, so that all seven conversions run; the sponge itself stays off (NSPONGE 0)."""
    ex.write_run(folder, world, scenario, run, calibrations=ex.Calibrations.identity(), surface=surface, store=STORE)
    path = folder / 'plasim_namelist'
    text = path.read_text()
    assert not re.search(r'^\s*(RESTIM|DAMPSP|TFRC|TDISS[DZTQ])\b', text, flags=re.M)
    end = text.rindex('/')
    path.write_text(text[:end] + f' RESTIM = {run["levels"]}*{COOLING}\n DAMPSP = {SPONGE}\n ' + text[end:])
    _plasim(folder, _executable(run), 2)
    return _acting(folder)


def _check(found: dict, stretch: float, levels: int) -> None:
    """Each of the seven times acts over its stated days times `stretch`, to the six digits the lines hold."""
    near = lambda days: pytest.approx(days * stretch, rel=1e-5)
    for name, days in DIFFUSION.items():
        assert found[name] == (near(days), near(days)), name
    assert found['tfrc'] == {level: near(days) for level, days in FRICTION.items()}
    assert found['restim'] == {level: near(COOLING) for level in range(1, levels + 1)}
    assert found['dampsp'] == near(SPONGE) and found['stated_days'] == DIFFUSION['tdisst']


@needs_build
def test_on_earth_each_time_acts_as_stated_with_the_switch_and_364_365ths_of_it_without(tmp_path):
    """Earth's control, whose sidereal day PlaSim sets to 364/365 of 86,400 s: PlaSim's conversion makes each time act
    0.27% short, and the sidereal day's makes it act as stated, under PlaSim's step of the dynamics and under patch
    22's alike, the rates being those of the scaled time whichever step spans it. PlaSim's coefficient of the
    diffusion falls by the same share, to the four digits its line holds."""
    cal = derive.calendar(EARTH, _run())
    stretch = cal['sidereal_day_s'] / 86400.0
    assert stretch == pytest.approx(364 / 365, rel=1e-15) and cal['damping_time_factor'] == 1.0 / stretch
    found = {name: _started(tmp_path / name, EARTH, CONTROL, _run(**switches))
             for name, switches in (('plasim', {}), ('stated', dict(damping_times='stated')),
                                    ('both', dict(damping_times='stated', dynamics_step='physics')))}
    assert [found[name]['day'] for name in ('plasim', 'stated', 'both')] == ['24-hour', 'sidereal', 'sidereal']
    _check(found['plasim'], stretch, 10)
    _check(found['stated'], 1.0, 10)
    assert found['both'] == found['stated']
    assert found['stated']['coefficient_m2_s'] / found['plasim']['coefficient_m2_s'] == pytest.approx(stretch, rel=1e-3)


@needs_build
@pytest.mark.skipif(not (_stored(MOON['surface']['geometry']) and _stored(OPEN_MOON['water']['lakes_start'])),
                    reason="the store lacks the Moon's heights or the Open Moon's first runoff (lab/worldlab/data.py)")
def test_on_the_moon_each_time_acts_as_stated_with_the_switch_and_27_times_longer_without(tmp_path):
    """The Open Moon's design settings over its own surface: PlaSim's conversion makes the diffusion's 0.2, 1.1, 5.6
    and 0.1 days act over 5.46, 30.05, 153.0 and 2.73, and the friction's 20 and 100 days over 546 and 2,732, each
    27.32 times its stated length; the sidereal day's makes each act as stated, and PlaSim's coefficient of the
    diffusion rises 27.32 times."""
    design = dict(LIB.study('open-moon').gcm['design'].settings)
    assert design['levels'] == 10 and design['switches']['damping_times'] == 'plasim'
    cal = derive.calendar(MOON, _run(design))
    stretch = cal['sidereal_day_s'] / 86400.0
    assert stretch == pytest.approx(27.321661, rel=1e-12) and cal['damping_time_factor'] == pytest.approx(0.036601, abs=5e-7)
    heights = geography.heights(MOON, LIB, store=STORE)
    surface = geography.model_surface(geography.water(MOON, OPEN_MOON, heights, LIB, store=STORE), heights, 32)
    found = {name: _started(tmp_path / name, MOON, OPEN_MOON, _run(design, **switches), surface)
             for name, switches in (('plasim', {}), ('stated', dict(damping_times='stated')))}
    assert (found['plasim']['day'], found['stated']['day']) == ('24-hour', 'sidereal')
    _check(found['plasim'], stretch, 10)
    _check(found['stated'], 1.0, 10)
    assert [round(found['plasim'][name][0], 2) for name in DIFFUSION] == [5.46, 30.05, 153.0, 2.73]
    assert [round(days, 1) for days in found['plasim']['tfrc'].values()] == [546.4, 2732.2]
    assert found['stated']['coefficient_m2_s'] / found['plasim']['coefficient_m2_s'] == pytest.approx(stretch, rel=1e-3)
