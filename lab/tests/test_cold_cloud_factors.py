"""Patch 26 of models/exoplasim/patches, the cold cloud's factors (notes/exoplasim.md), on runs the lab's adapter
writes and builds the lab compiles, two processes each.

The factors scale what the ice optics take, so every run here has the ice optics on. A run from rest holds no air
colder than the ice optics' threshold for weeks, so the runs start from a state the test spins up itself, thirty
days of Earth's control, and state a threshold of 400 K in their namelists, the tests' own, under which the ice
optics, and with them the factors, act on every cloud. With factors of 1, unstated or stated, the patch leaves the
run of the build before it byte for byte. With a thicker cloud of larger crystals on every level the air takes in
less sunlight and sends less infrared to space, by the model's own output of the two at the top (codes 178 and
179). The runs test the code's path; none of them is a climate."""
import hashlib
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_column as pc
from worldlab import builds, derive, exoplasim as ex
from worldlab.roots import root
from worldlab.spec import Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
SPIN, STEPS, WRITE = 1440, 96, 8            # thirty days of spin-up; two days a run, written every four hours
THRESHOLD_K = 400.0                         # the tests' TICEOPT: every cloud takes the ice optics
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")


def _half() -> tuple:
    """The half levels that bound every layer of the runs' ten levels, the top's 0 first."""
    return (0.0,) + tuple(derive.levels({**DEFAULTS, 'ranks': RANKS}, EARTH, CONTROL)['half_levels'])


def _cold(water: float, radius: float) -> ex.ColdCloud:
    """One water factor and one radius factor on every layer of the ten, the tests' own."""
    half = _half()
    return ex.ColdCloud((water,) * (len(half) - 1), (radius,) * (len(half) - 1), half, source='the test')


def _calibrations(cold: ex.ColdCloud | None = None) -> ex.Calibrations:
    """PlaSim's own values stated as a calibration, so that a run may read the cold cloud's factors beside them."""
    return ex.Calibrations(rayleigh_scale=1.0, water_absorption_scale=1.0, water_continuum=ex.PLASIM_TH2OC,
                           cold_cloud=cold)


def _run(patches, **switches) -> dict:
    run = {**DEFAULTS, 'ranks': RANKS, 'patches': patches}
    return {**run, 'switches': {**run['switches'], 'twilight': 'none', 'gas_bands': False, 'ice_optics': True,
                                'ice_weights': 'patch-10', **switches}}


def _executable(run):
    return builds.build(run, store=STORE, env=ENV) / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)


def _write(folder, run, cold=None) -> dict:
    record = ex.write_run(folder, EARTH, CONTROL, run, calibrations=_calibrations(cold), store=STORE)
    path = folder / 'radmod_namelist'
    text, count = re.subn(r'^ TICEOPT = .*$', f' TICEOPT = {THRESHOLD_K}', path.read_text(), flags=re.M)
    assert count == 1
    path.write_text(text)
    return record


def _plasim(folder, executable, steps: int, restart=None, write: int | None = None) -> subprocess.CompletedProcess:
    """PlaSim run for `steps` steps, from `restart` where one is given, its output every `write` steps where stated."""
    text = (folder / 'plasim_namelist').read_text()
    entries = [('N_RUN_YEARS', 0), ('N_RUN_MONTHS', 0), ('N_RUN_DAYS', 0), ('N_RUN_STEPS', steps)]
    for name, value in entries + ([('NSTPW', write)] if write else []):
        text, count = re.subn(rf'^ {name} = .*$', f' {name} = {value}', text, flags=re.M)
        assert count == 1, name
    (folder / 'plasim_namelist').write_text(text)
    if restart is not None:
        shutil.copy2(restart, folder / 'plasim_restart')
    return subprocess.run(['nice', '-n', '10', 'mpirun', '-np', str(RANKS), str(executable)], cwd=folder,
                          capture_output=True, text=True, timeout=1800)


def _ended(folder, done) -> bool:
    """Whether the run reached its end: PlaSim's abort leaves mpirun's exit code at 0 (mpimod.f90:385), so the run's
    own files decide with it."""
    return done.returncode == 0 and 'MPI_ABORT' not in done.stdout + done.stderr \
        and not (folder / 'Abort_Message').exists() and (folder / 'plasim_status').is_file()


def _sha256(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _factor_lines(folder) -> list:
    return [line.strip() for line in (folder / 'radmod_namelist').read_text().splitlines()
            if line.split() and line.split()[0].split('(')[0] in ('ZICEWF', 'ZICERF')]


def _top(folder) -> tuple:
    """The run's means of the net sunlight and the net infrared at the top of the air, W/m², over its outputs and
    over the globe by the Gaussian grid's weights."""
    found = pc.read_output(folder / 'plasim_output', [178, 179])
    nlat = 32
    weights = (np.polynomial.legendre.leggauss(nlat)[1][:, None] * np.ones((1, 2 * nlat))).ravel()
    mean = lambda code: float((found[code]['field'] @ (weights / weights.sum())).mean())
    assert found[178]['field'].shape == (STEPS // WRITE, weights.size)
    return mean(178), mean(179)


@needs_build
def test_patch_26_with_factors_of_one_runs_byte_for_byte_and_a_thicker_cold_cloud_changes_the_top(tmp_path):
    """Earth's control on two processes, the ice optics on at the tests' threshold, two days from a state spun up
    for thirty. The folder the adapter writes for the build of patches 01-25 gives the same output and restart under
    the build of the series through patch 26; so does the folder of that series with the factors off, which states
    none, and the folder that states a factor of 1 on every level. With five times the water path and crystals half
    again as large on every level the run ends in another state, the air takes in less sunlight, and it sends less
    infrared to space. A radius factor of 0 stops the run as it reads its namelist."""
    patches = list(ex.series(DEFAULTS))[:26]
    assert patches[-1] == ex.PATCH_26
    executables = {25: _executable(_run(patches[:25])), 26: _executable(_run(patches))}
    spin = tmp_path / 'spin'
    _write(spin, _run(patches))
    assert _ended(spin, _plasim(spin, executables[26], SPIN))
    restart = spin / 'plasim_status'
    written = {'twenty_five': (_run(patches[:25]), None), 'quiet': (_run(patches), None),
               'ones': (_run(patches, cold_cloud=True), _cold(1.0, 1.0)),
               'thick': (_run(patches, cold_cloud=True), _cold(5.0, 1.5))}
    for name, (run, cold) in written.items():
        record = _write(tmp_path / name, run, cold)
        assert record['switches']['cold_cloud'] is (cold is not None) and ('cold_cloud' in record) == (cold is not None)
    assert _factor_lines(tmp_path / 'twenty_five') == [] == _factor_lines(tmp_path / 'quiet')
    levels = len(_half()) - 1
    assert sorted(_factor_lines(tmp_path / 'ones')) == sorted(
        [f'ZICEWF({k}) = 1.0' for k in range(1, levels + 1)] + [f'ZICERF({k}) = 1.0' for k in range(1, levels + 1)])
    assert 'ZICEWF(1) = 5.0' in _factor_lines(tmp_path / 'thick') and 'ZICERF(10) = 1.5' in _factor_lines(tmp_path / 'thick')
    out, top = {}, {}
    for name, build in (('twenty_five', 25), ('twenty_five', 26), ('quiet', 26), ('ones', 26), ('thick', 26)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        assert _ended(folder, _plasim(folder, executables[build], STEPS, restart, WRITE)), name
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        top[name, build] = _top(folder)
        shutil.rmtree(folder)
    assert out['twenty_five', 26] == out['twenty_five', 25] == out['quiet', 26] == out['ones', 26]
    assert out['thick', 26][0] != out['quiet', 26][0] and out['thick', 26][1] != out['quiet', 26][1]
    (sun, infrared), (thick_sun, thick_infrared) = top['quiet', 26], top['thick', 26]
    assert 150.0 < sun < 350.0 and -350.0 < infrared < -150.0          # W/m2, the infrared counted downward
    assert thick_sun < sun - 1.0 and thick_infrared > infrared + 1.0
    # A crystal radius of nothing stops the run on the root, with the patch's message.
    stopped = tmp_path / 'stopped'
    shutil.copytree(tmp_path / 'thick', stopped)
    path = stopped / 'radmod_namelist'
    text, count = re.subn(r'^ ZICERF\(1\) = .*$', ' ZICERF(1) = 0.0', path.read_text(), flags=re.M)
    assert count == 1
    path.write_text(text)
    done = _plasim(stopped, executables[26], 2, restart)
    assert not _ended(stopped, done)
    said = done.stdout + done.stderr + ''.join((stopped / name).read_text() for name in ('Abort_Message', 'plasim_diag')
                                               if (stopped / name).is_file())
    assert 'ZICEWF is 0 or more, ZICERF more than 0' in said
