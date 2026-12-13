"""Patch 24 of models/exoplasim/patches, the nonlocal boundary layer beneath PlaSim's vertical diffusion (defect log
B32), on runs the lab's adapter writes and builds the lab compiles, two processes each.

At its default the patch leaves the run of the build before it byte for byte. With the scheme a run ends in another
state, on Earth's control and on the Open Moon, and the column of PlaSim's physics, compiled from the same series and
given each step's state, gives the GCM's physics with the scheme bit for bit and writes the scheme's record of each
step. The Fortran against its Python copy, the scheme's limits and its conservation are tested on single columns in
python/climate/tests/test_pbl_fortran.py and test_pbl_scheme.py. The runs test the code's path; none of them is a
climate."""
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_column as pc
from worldlab import builds, exoplasim as ex, geography
from worldlab.data import DataError, Manifest
from worldlab.roots import root
from worldlab.spec import Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
MOON, OPEN_MOON = LIB.world('moon'), LIB.scenario('moon/open-moon')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")
needs_column = pytest.mark.skipif(shutil.which('objcopy') is None, reason='the column takes objcopy')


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


def _plasim(folder, executable, steps: int, restart=None) -> None:
    """PlaSim run for `steps` steps, from `restart` where one is given; refused where PlaSim aborts, which mpirun
    reports with its own exit code of 0 (mpimod.f90:385)."""
    text = (folder / 'plasim_namelist').read_text()
    for name, value in (('N_RUN_YEARS', 0), ('N_RUN_MONTHS', 0), ('N_RUN_DAYS', 0), ('N_RUN_STEPS', steps)):
        text, count = re.subn(rf'^ {name} = .*$', f' {name} = {value}', text, flags=re.M)
        assert count == 1, name
    (folder / 'plasim_namelist').write_text(text)
    if restart is not None:
        shutil.copy2(restart, folder / 'plasim_restart')
    done = subprocess.run(['nice', '-n', '10', 'mpirun', '-np', str(RANKS), str(executable)], cwd=folder,
                          capture_output=True, text=True, timeout=1800)
    assert done.returncode == 0 and 'MPI_ABORT' not in done.stdout + done.stderr, done.stderr[-2000:]
    assert not (folder / 'Abort_Message').exists() and (folder / 'plasim_status').is_file()


def _sha256(path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _entries(folder) -> list:
    return [line for line in (folder / 'fluxmod_namelist').read_text().splitlines()
            if line.split() and line.split()[0] in ('NPBL', 'NPBLCG', 'NPBLENT')]


@needs_build
def test_patch_24_at_its_default_runs_byte_for_byte_and_on_changes_the_run(tmp_path):
    """Earth's control over two days on two processes. The folder the adapter writes for the build of patches 01-23,
    whose fluxmod_namelist names no NPBL, gives the same output and restart under the build of the series through
    patch 24, and so does the folder that states NPBL 0. With the nonlocal scheme the run ends in another state, and
    with its entrainment off in a third."""
    patches = list(ex.series(DEFAULTS))[:24]
    assert patches[-1] == ex.PATCH_24
    upto = lambda count, **switches: {**_run(**switches), 'patches': patches[:count]}
    twenty_three = upto(23)
    executables = {23: _executable(twenty_three), 24: _executable(upto(24))}
    bare = {**upto(24, boundary_layer='nonlocal'),
            'nonlocal_boundary_layer': {'countergradient': True, 'entrainment': False}}
    written = {'twenty_three': twenty_three, 'quiet': upto(24), 'nonlocal': upto(24, boundary_layer='nonlocal'),
               'bare': bare}
    for name, run in written.items():
        record = ex.write_run(tmp_path / name, EARTH, CONTROL, run, calibrations=ex.Calibrations.identity(),
                              store=STORE)
        assert record['switches']['boundary_layer'] == ('nonlocal' if name in ('nonlocal', 'bare') else 'plasim')
        assert ('nonlocal_boundary_layer' in record) == (name in ('nonlocal', 'bare'))
    assert [_entries(tmp_path / name) for name in written] == [
        [], [' NPBL = 0'], [' NPBL = 1', ' NPBLCG = 1', ' NPBLENT = 1'], [' NPBL = 1', ' NPBLCG = 1', ' NPBLENT = 0']]
    out = {}
    for name, build in (('twenty_three', 23), ('twenty_three', 24), ('quiet', 24), ('nonlocal', 24), ('bare', 24)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        _plasim(folder, executables[build], 96)
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        shutil.rmtree(folder)
    assert out['twenty_three', 24] == out['twenty_three', 23] == out['quiet', 24]
    for k in (0, 1):
        assert len({out['quiet', 24][k], out['nonlocal', 24][k], out['bare', 24][k]}) == 3


@needs_build
@needs_column
def test_with_the_scheme_the_column_gives_the_gcms_physics_bit_for_bit_and_writes_its_record(tmp_path):
    """Earth's control with the nonlocal boundary layer: a day from a cold start, then three steps from its restart
    with each step's physics written out. The column, compiled from the same series and given each step's state, reads
    NPBL 1 from the GCM's fluxmod_namelist and gives every field of the GCM's physics bit for bit at rows from pole to
    pole, so the scheme runs in the column as it runs in the GCM. Beside its output the column writes the scheme's
    record of each step and grid point: a depth above the lowest level, a convective velocity, a velocity scale and a
    Prandtl number wherever the surface's buoyancy flux is upward, and none of them where it is downward. With the
    scheme off in the column's copy of the namelist, the column leaves the GCM's physics and writes no record."""
    run = _run(column_dump_steps=3, boundary_layer='nonlocal')
    executable = _executable(run)
    for name, steps, restart in (('spin', 48, None), ('steps', 3, tmp_path / 'spin' / 'plasim_status')):
        ex.write_run(tmp_path / name, EARTH, CONTROL, run, calibrations=ex.Calibrations.identity(), store=STORE)
        _plasim(tmp_path / name, executable, steps, restart)
    gcm, restart = tmp_path / 'steps', tmp_path / 'spin' / 'plasim_status'
    assert ' NPBL = 1' in (gcm / 'fluxmod_namelist').read_text()
    column = pc.build([builds.PATCHES / name for name in ex.series(DEFAULTS)], 10, archive=ex.ARCHIVE,
                      configured=builds.package(ENV), folder=STORE / 'builds') / pc.EXECUTABLE
    dump = pc.read_dump(gcm / 'plasim_column')
    nlon = int(round(np.sqrt(2 * dump[0]['points'])))
    unstable_seen = stable_seen = 0
    for row in (1, 9, 16, 17, 32):
        given = [pc.start(gcm, row, k) for k in range(3)]
        work = pc.prepare(tmp_path / f'column-{row}', gcm, restart, row=row, steps=3, start=given[0], given=given)
        pc.run(work, column)
        col = pc.read_dump(work / 'column_output')
        gcm_field = lambda k, part, name: dump[k][part][name] if name == 'psurf' \
            else pc.row_of(dump[k][part][name], row, nlon)
        bad = [(k, part, name) for k in range(3) for part in ('inputs', 'outputs') for name, a in col[k][part].items()
               if not np.array_equal(a, gcm_field(k, part, name))]
        assert bad == [], row
        record = pc.read_pbl(work / 'column_pbl')
        assert [r['nstep'] for r in record] == [s['nstep'] for s in col] and all(r['row'] == row for r in record)
        for r in record:
            assert r['points'] == nlon and set(pc.PBL_RECORD) <= set(r)
            unstable = r['unstable'] == 1.0
            assert np.all((r['unstable'] == 0.0) | unstable) and np.all(r['h'] > 0.0) and np.all(r['ustar'] >= 0.0)
            assert np.all(r['wstar'][unstable] > 0.0) and np.all(r['wm'][unstable] > 0.0)
            assert np.all(r['pr'][unstable] > 0.0)
            assert np.all(r['buoyancy'][unstable] > 0.0) and np.all(r['buoyancy'][~unstable] <= 0.0)
            assert not np.any(r['wstar'][~unstable]) and not np.any(r['entrainment_velocity'][~unstable])
            assert np.all(r['pr'][~unstable] == 1.0)
            assert np.all(r['inversion_interface'] == np.round(r['inversion_interface']))
            assert np.all((r['inversion_interface'] >= 0.0) & (r['inversion_interface'] < 10.0))
            unstable_seen += int(unstable.sum())
            stable_seen += int((~unstable).sum())
        shutil.rmtree(work)
    assert unstable_seen > 50 and stable_seen > 50
    # the scheme off in the column alone: its physics leaves the GCM's, and no record is written
    given = [pc.start(gcm, 16, 0)]
    work = pc.prepare(tmp_path / 'column-off', gcm, restart, row=16, steps=1, start=given[0], given=given,
                      changes={'fluxmod_namelist': {'NPBL': 0}})
    pc.run(work, column)
    off = pc.read_dump(work / 'column_output')[0]
    differ = {name for name, a in off['outputs'].items()
              if not np.array_equal(a, pc.row_of(dump[0]['outputs'][name], 16, nlon))}
    assert {'dtdt', 'dqdt', 'dudt', 'dvdt'} <= differ and not (work / 'column_pbl').exists()


@needs_build
@pytest.mark.skipif(not (_stored(MOON['surface']['geometry']) and _stored(OPEN_MOON['water']['lakes_start'])),
                    reason="the store lacks the Moon's heights or the Open Moon's first runoff (lab/worldlab/data.py)")
def test_on_the_open_moon_the_scheme_runs_two_days_from_a_cold_start_and_changes_the_run(tmp_path):
    """The Open Moon's design settings over its own surface at the Moon's gravity, two model days from a cold start on
    two processes: with the nonlocal scheme the run reaches its end with no abort, PlaSim's floating-point traps armed
    as in every build, and ends in another state than the run with PlaSim's diffusion alone. The states are compared
    by the restart, since the Moon's first output falls after these steps."""
    design = dict(LIB.study('open-moon').gcm['design'].settings)
    assert design['switches']['boundary_layer'] == 'plasim'
    heights = geography.heights(MOON, LIB, store=STORE)
    surface = geography.model_surface(geography.water(MOON, OPEN_MOON, heights, LIB, store=STORE), heights, 32)
    status = {}
    for name, switches in (('plasim', {}), ('nonlocal', dict(boundary_layer='nonlocal'))):
        run = _run(design, **switches)
        ex.write_run(tmp_path / name, MOON, OPEN_MOON, run, calibrations=ex.Calibrations.identity(), surface=surface,
                     store=STORE)
        assert _entries(tmp_path / name)[0] == f' NPBL = {int(name == "nonlocal")}'
        _plasim(tmp_path / name, _executable(run), 96)
        status[name] = _sha256(tmp_path / name / 'plasim_status')
    assert status['plasim'] != status['nonlocal']
