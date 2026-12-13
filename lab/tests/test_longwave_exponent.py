"""Patch 27 of models/exoplasim/patches, the exponent of the longwave correction's rows (notes/exoplasim.md, "Longwave
by height"), on runs the lab's adapter writes and builds the lab compiles, two processes each.

Every run here reads the longwave correction with a table of the tests' own: 0.5 W/m² over land and 0.25 W/m² over
sea on each of the ten layers and the ground, at a reference temperature of 150 K, below every temperature of the
runs, so that rows scaled with the fourth power send more to space than the same rows held fixed on every column.
The runs start from a state the test spins up for ten days of Earth's control under the build before the patch.
With the exponent unstated, or stated as 4, the build of the whole series returns the run of the build before the
patch byte for byte. With the exponent 0 a step's net infrared at the top stands below the same step's without the
correction by the rows' sum of each column, 5.5 W/m² over land and 2.75 W/m² over sea, which the off-line copy
forms from the same table at any temperatures. An exponent outside 0 to 4 stops the run as it reads its namelist.
The runs test the code's path; none of them is a climate."""
import hashlib
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_column as pc
from climate.gcm import plasim_longwave as pl
from worldlab import builds, exoplasim as ex
from worldlab.roots import root
from worldlab.spec import Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
SPIN, STEPS, WRITE = 480, 96, 8             # ten days of spin-up; two days a run, written every four hours
LEVELS = 10
LAND_W_M2, SEA_W_M2, REFERENCE_K = 0.5, 0.25, 150.0          # the tests' table: each layer's row and the ground's
TOP, MASK = 179, 172                        # the net infrared at the top, W/m² downward, and the land mask
MESSAGE = 'radmod_nl: NLWCEXP is an integer from 0 to 4'
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")


def _table() -> dict:
    return dict(land=(LAND_W_M2,) * (LEVELS + 1), sea=(SEA_W_M2,) * (LEVELS + 1),
                temperature_k=(REFERENCE_K,) * (LEVELS + 1))


def _calibrations(exponent: int | None = None) -> ex.Calibrations:
    """PlaSim's own values stated as a calibration, with the tests' table: at the calibration's default of 4 where
    no exponent is given."""
    longwave = ex.Longwave(**_table()) if exponent is None else ex.Longwave(**_table(), exponent=exponent)
    return ex.Calibrations(rayleigh_scale=1.0, water_absorption_scale=1.0, water_continuum=ex.PLASIM_TH2OC,
                           longwave=longwave)


def _run(patches, correction: bool = True) -> dict:
    run = {**DEFAULTS, 'ranks': RANKS, 'patches': patches}
    return {**run, 'switches': {**run['switches'], 'twilight': 'none', 'gas_bands': False,
                                'longwave_correction': correction}}


def _executable(run):
    return builds.build(run, store=STORE, env=ENV) / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)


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


def _exponent_lines(folder) -> list:
    return [line.strip() for line in (folder / 'radmod_namelist').read_text().splitlines()
            if line.split() and line.split()[0] == 'NLWCEXP']


def _state(folder, source, exponent: int) -> None:
    """A copy of the folder `source` whose radmod_namelist states NLWCEXP as `exponent`, in place of the entry it
    holds or after NLWCORR where it holds none: the writer leaves the entry out at 4 and refuses one outside 0 to 4,
    so the tests state those by hand."""
    shutil.copytree(source, folder)
    path = folder / 'radmod_namelist'
    text = re.sub(r'^ NLWCEXP = .*\n', '', path.read_text(), flags=re.M)
    text, count = re.subn(r'^( NLWCORR = 1)$', rf'\1\n NLWCEXP = {exponent}', text, flags=re.M)
    assert count == 1
    path.write_text(text)


@needs_build
def test_patch_27_at_four_runs_byte_for_byte_and_rows_held_fixed_send_their_sum_to_space(tmp_path):
    """Earth's control on two processes with the longwave correction on, two days from a state spun up for ten. The
    folder the adapter writes for the build of patches 01-26 gives the same output and restart under the build of
    the whole series; so does the folder of the whole series, whose files are the same since the calibration's
    exponent of 4 is left unstated, and the folder that states NLWCEXP = 4. With the calibration's exponent at 0 the
    adapter states NLWCEXP = 0 and the run ends in another state. In the first step from the common state the net
    infrared at the top with the rows held fixed stands below the run without the correction by each column's rows'
    sum, as the off-line copy forms it; with the rows scaled it stands lower still on every column. An exponent of
    5 or of -1 stops the run as it reads its namelist."""
    patches = list(ex.series(DEFAULTS))[:27]
    assert patches[26] == ex.PATCH_27 and patches[25] == ex.PATCH_26
    executables = {26: _executable(_run(patches[:26])), 27: _executable(_run(patches))}
    spin = tmp_path / 'spin'
    ex.write_run(spin, EARTH, CONTROL, _run(patches[:26]), calibrations=_calibrations(), store=STORE)
    assert _ended(spin, _plasim(spin, executables[26], SPIN))
    restart = spin / 'plasim_status'
    written = {'twenty_six': (_run(patches[:26]), None), 'unstated': (_run(patches), None),
               'fixed': (_run(patches), 0), 'off': (_run(patches, correction=False), None)}
    records = {name: ex.write_run(tmp_path / name, EARTH, CONTROL, run, calibrations=_calibrations(exponent), store=STORE)
               for name, (run, exponent) in written.items()}
    assert records['twenty_six']['files'] == records['unstated']['files']          # every input file, by sha256
    assert _exponent_lines(tmp_path / 'unstated') == [] == _exponent_lines(tmp_path / 'off')
    assert _exponent_lines(tmp_path / 'fixed') == ['NLWCEXP = 0']
    assert records['fixed']['longwave_correction'] == {'exponent': 0} and 'longwave_correction' not in records['unstated']
    differing = {name for name, digest in records['fixed']['files'].items() if digest != records['unstated']['files'][name]}
    assert differing == {'radmod_namelist'}
    _state(tmp_path / 'stated', tmp_path / 'unstated', 4)
    assert _exponent_lines(tmp_path / 'stated') == ['NLWCEXP = 4']
    out = {}
    for name, build in (('twenty_six', 26), ('twenty_six', 27), ('unstated', 27), ('stated', 27), ('fixed', 27)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        assert _ended(folder, _plasim(folder, executables[build], STEPS, restart, WRITE)), name
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        shutil.rmtree(folder)
    assert out['twenty_six', 27] == out['twenty_six', 26] == out['unstated', 27] == out['stated', 27]
    assert out['fixed', 27][0] != out['unstated', 27][0] and out['fixed', 27][1] != out['unstated', 27][1]
    # The first step from the common state, written alone: the net infrared at the top of each column.
    top = {}
    for name in ('off', 'fixed', 'unstated'):
        folder = tmp_path / f'{name}-step'
        shutil.copytree(tmp_path / name, folder)
        assert _ended(folder, _plasim(folder, executables[27], 2, restart, 1)), name
        found = pc.read_output(folder / 'plasim_output', [TOP, MASK])
        assert found[TOP]['field'].shape == (2, 2048)
        top[name], land = found[TOP]['field'][0], (found[MASK]['field'][0] > 0.5).astype(float)
        shutil.rmtree(folder)
    assert 0.2 < land.mean() < 0.5 and np.all(top['off'] < -50.0)                 # W/m2, the infrared counted downward
    # The copy at the exponent 0: the table's terms on any temperatures, taken from a net flux of zero.
    anywhere = np.full((land.size, LEVELS), 250.0)
    terms = pl.escape(anywhere, anywhere[:, 0], pl.correction_rows(land, _table()), _table()['temperature_k'], 0)
    copy = pl.with_escape(np.zeros((land.size, LEVELS + 1)), terms)[:, 0]
    assert set(np.unique(copy)) == {-(LEVELS + 1) * LAND_W_M2, -(LEVELS + 1) * SEA_W_M2}
    held, scaled = top['fixed'] - top['off'], top['unstated'] - top['off']
    assert np.abs(held - copy).max() < 1e-3                  # the output holds single precision, 3e-5 W/m2 at 250 W/m2
    assert np.all(scaled < 1.5 * copy)                       # (T/150 K)^4 exceeds 1.5 on every layer of every column
    # An exponent outside 0 to 4 stops the run on the root, with the patch's message.
    for exponent in (5, -1):
        stopped = tmp_path / f'stopped{exponent}'
        _state(stopped, tmp_path / 'unstated', exponent)
        done = _plasim(stopped, executables[27], 2, restart)
        assert not _ended(stopped, done)
        said = done.stdout + done.stderr + ''.join((stopped / name).read_text() for name in ('Abort_Message', 'plasim_diag')
                                                   if (stopped / name).is_file())
        assert MESSAGE in said
