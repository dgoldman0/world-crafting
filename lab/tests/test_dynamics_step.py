"""Patch 22 of models/exoplasim/patches, the dynamics on the physics' step (defect log A14), on runs the lab's adapter
writes and builds the lab compiles, two processes each.

At its default the patch leaves the run of the build before it byte for byte. With NDYNSTEP 1 the dynamics advance
the physics' 1,800 s a step, read from the model itself: the humidity fixer changes the vapour by an increment and
hands the spectral step that increment over the dynamics' two steps, gqdt = dq dp / (delt2 psurf), so the increment
over the rate the dump's gqdt holds returns twice the dynamics' step in seconds, delt / ww. The ground's step comes
from the slab sea: over open water PlaSim's skin scheme sets a step's surface temperature to the sea's after the step
before, so the sea's warming between two steps over the heat it took returns its step. The runs test the code's path;
none of them is a climate."""
import json
import re
import shutil
import subprocess

import numpy as np
import pytest

from climate.gcm import plasim_column as pc
from worldlab import builds, derive, exoplasim as ex
from worldlab.roots import root
from worldlab.spec import LAB, Library

LIB = Library()
DEFAULTS = LIB.defaults('exoplasim/defaults')
EARTH, CONTROL = LIB.world('earth'), LIB.scenario('earth/control')
STORE, ENV = root('store'), root('env')
RANKS = 2                                   # the machine budget for these runs
SEA_HEAT = 1030.0 * 4180.0                  # the slab sea's density times its heat capacity (oceanmod.f90), J m-3 K-1
needs_build = pytest.mark.skipif(STORE is None or ENV is None or not ex.ARCHIVE.exists() or shutil.which('mpif90') is None,
                                 reason="a build needs the lab's store and environment, the pinned archive and MPI")


def _run(**switches) -> dict:
    run = {**DEFAULTS, 'ranks': RANKS}
    return {**run, 'switches': {**run['switches'], **switches}}


def _executable(run):
    return builds.build(run, store=STORE, env=ENV) / 'exoplasim' / 'plasim' / 'run' / builds.executable_name(run)


def _plasim(folder, executable, steps: int, restart=None) -> None:
    """PlaSim run for `steps` steps; refused where PlaSim aborts, which mpirun reports with its own exit code of 0
    (mpimod.f90:385)."""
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


def _write(folder, run) -> dict:
    return ex.write_run(folder, EARTH, CONTROL, run, calibrations=ex.Calibrations.identity(), store=STORE)


@needs_build
def test_patch_22_at_its_default_runs_byte_for_byte_and_on_changes_the_run(tmp_path):
    """Earth's control over two days on two processes. The folder the adapter writes for the build of patches 01-21,
    whose plasim_namelist names no NDYNSTEP, gives the same output and restart under the build of the series through
    patch 22, and so does the folder that states NDYNSTEP 0. With NDYNSTEP 1 the run ends in another state."""
    patches = list(ex.series(DEFAULTS))[:22]
    assert patches[-1] == ex.PATCH_22
    upto = lambda count, **switches: {**_run(**switches), 'patches': patches[:count]}
    twenty_one = upto(21)
    executables = {21: _executable(twenty_one), 22: _executable(upto(22))}
    written = {'twenty_one': twenty_one, 'quiet': upto(22), 'physics': upto(22, dynamics_step='physics')}
    for name, run in written.items():
        record = _write(tmp_path / name, run)
        assert record['switches']['dynamics_step'] == ('physics' if name == 'physics' else 'plasim')
    lines = lambda name: [line for line in (tmp_path / name / 'plasim_namelist').read_text().splitlines()
                          if line.split()[0] == 'NDYNSTEP']
    assert [lines(name) for name in written] == [[], [' NDYNSTEP = 0'], [' NDYNSTEP = 1']]
    out = {}
    for name, build in (('twenty_one', 21), ('twenty_one', 22), ('quiet', 22), ('physics', 22)):
        folder = tmp_path / f'{name}-{build}'
        shutil.copytree(tmp_path / name, folder)
        _plasim(folder, executables[build], 96)
        out[name, build] = tuple(_sha256(folder / p) for p in ('plasim_output', 'plasim_status'))
        shutil.rmtree(folder)
    assert out['twenty_one', 22] == out['twenty_one', 21] == out['quiet', 22]
    assert out['physics', 22][0] != out['quiet', 22][0] and out['physics', 22][1] != out['quiet', 22][1]


def _steps(folder, mixed_layer_m: float) -> dict:
    """The air's step from the humidity fixer's hand-off at every level the fixer changed, and the ground's from the
    slab sea at every ice-free sea point, over the steps a dump holds; with PlaSim's scale ww from the levels the fixer
    left alone and the steps plasim_diag prints."""
    dump = pc.read_dump(folder / 'plasim_column')
    from climate.crm import gcm_site as gs
    land = gs.read_sra(folder / 'N032_surf_0172.sra').ravel() > 0.5
    air, ground, scales = [], [], []
    for k, s in enumerate(dump):
        i, o = s['inputs'], s['outputs']
        lev = s['levels']
        before, after = i['q'][:lev], o['q'][:lev]
        ps, psurf = i['ps'][None, :], i['psurf']
        alone = np.all(after == before, axis=0)[None, :] & (np.abs(o['dqdt']) > 1e-9)
        ww = np.median((o['dqdt'] * ps / (o['gqdt'] * psurf))[alone])
        scales.append(ww)
        fixer = o['gqdt'] * ww * psurf / ps - o['dqdt']           # the fixer's rate, per second of the dynamics
        used = (np.abs(after - before) > 1e-12) & (np.abs(fixer) > 1e-6 * np.abs(o['dqdt']))
        air.append((after - before)[used] / (2.0 * fixer[used]))
        if k + 1 < len(dump):
            t0, t1 = o['t'][lev], dump[k + 1]['outputs']['t'][lev]
            heat = o['sensible_heat'] + o['latent_heat'] + o['surface_solar'] + o['surface_thermal']
            sea = ~land & (t0 > 272.0) & (t1 > 272.0) & (np.abs(heat) > 1.0)
            ground.append((t1 - t0)[sea] * SEA_HEAT * mixed_layer_m / heat[sea])
    diag = (folder / 'plasim_diag').read_text()
    printed = {name: float(re.search(r'\* ' + label + r'\s*:\s*([-0-9.]+)', diag).group(1))
               for name, label in (('dynamics', 'Dynamics step'), ('physics', 'Physics step'))}
    return dict(air=np.concatenate(air), ground=np.concatenate(ground), ww=np.array(scales), printed=printed)


@needs_build
def test_with_the_physics_step_the_air_advances_the_seconds_the_ground_advances(tmp_path):
    """Earth's control, a day from a cold start and three steps from its restart with every step's physics written
    out, under PlaSim's step and under the physics' step. Read from the dump, the dynamics advance 1,795.068 s a step,
    86,400 s times 364/365 over 48 steps, under PlaSim's step and 1,800 s under the physics', at every level the
    humidity fixer changed, while the slab sea advances 1,800 s under both; PlaSim's scale ww, 2 pi over the sidereal
    day, stays as it was, and plasim_diag prints the two steps."""
    cal = derive.calendar(EARTH, _run())
    mixed = CONTROL['water']['ocean']['mixed_layer_m']
    found = {}
    for setting in ('plasim', 'physics'):
        run = _run(dynamics_step=setting, column_dump_steps=3)
        executable = _executable(run)
        for name, steps, restart in (('spin', 48, None), ('steps', 3, tmp_path / f'{setting}-spin' / 'plasim_status')):
            _write(tmp_path / f'{setting}-{name}', run)
            _plasim(tmp_path / f'{setting}-{name}', executable, steps, restart)
        found[setting] = _steps(tmp_path / f'{setting}-steps', mixed)
    assert cal['dynamics_step_s'] == pytest.approx(86400.0 * 364 / 365 / 48, rel=1e-15)
    for setting, step in (('plasim', cal['dynamics_step_s']), ('physics', cal['step_s'])):
        f = found[setting]
        assert f['air'].size > 1000 and f['ground'].size > 1000, setting
        assert np.abs(f['air'] / step - 1.0).max() < 1e-8, setting
        assert np.median(f['ground']) == pytest.approx(1800.0, rel=1e-8), setting
        assert np.all(f['ww'] == pytest.approx(2 * np.pi / (86400.0 * 364 / 365), rel=1e-9)), setting
        assert f['printed'] == {'dynamics': round(step, 3), 'physics': 1800.0}, setting
