"""Patch 22 of models/exoplasim/patches, the dynamics on the physics' step (defect log A14), read from the series'
sources alone: the patch declares, reads and broadcasts NDYNSTEP once, 0 by default; each of master's two
settings of delt, the initial short steps' and the run's, keeps PlaSim's 2 pi/ntspd and takes ww times deltsec with the
switch, before delt2 and the semi-implicit matrices follow from it; and the column of PlaSim's physics sets its step as
master does, from the GCM's entry, which column_namelist hands it under a name of its own. The runs are in
lab/tests/test_dynamics_step.py.

The lab's own file."""
import re

from climate.gcm import plasim_column as pc

PATCH = '22-dynamics-step-from-physics.patch'


def _master(text: str) -> str:
    start = text.index('      subroutine master')
    return text[start:text.index('\n      end\n', start)]


def test_patch_22_declares_reads_and_broadcasts_its_switch_once_at_a_default_of_plasims_step(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PATCH))
    module = series_sources.source('plasimmod.f90', PATCH)
    main = series_sources.source('plasim.f90', PATCH)
    assert re.findall(r'integer :: ndynstep\s+= (\d+)', module) == ['0']
    assert len(re.findall(r'call mpbci\(ndynstep ?\)', main)) == 1
    namelist = main[main.index('      namelist /plasim_nl/'):main.index('!     preset namelist parameter')]
    assert len(re.findall(r'\bndynstep\b', namelist)) == 1
    # The patch touches plasimmod.f90 and plasim.f90 alone, and leaves every other source of the series as it was.
    before = series_sources.before(PATCH)
    for name in ('radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90'):
        assert series_sources.source(name, PATCH) == series_sources.source(name, before), name


def test_each_setting_of_delt_takes_the_physics_step_with_the_switch_and_plasims_without(series_sources):
    """master sets delt twice, in the initial short steps and before the run's loop; each line of PlaSim's stays, and
    the next line alone replaces it with ww times deltsec where NDYNSTEP is 1, so that delt2 / ww equals deltsec2. The
    semi-implicit matrices, makebm, follow delt in both places, and no other statement of the series assigns delt."""
    main = series_sources.source('plasim.f90', PATCH)
    lines = [line.strip() for line in _master(main).splitlines()]
    plasims = [k for k, line in enumerate(lines) if re.match(r'delt\s+= \(?TWOPI\s+/ ntspd', line)]
    assert len(plasims) == 2
    for k in plasims:
        assert lines[k + 1].startswith('if (ndynstep == 1) delt = ww * deltsec')
        assert lines[k + 2].startswith('delt2    = delt + delt')
    assert 'call makebm' in lines[plasims[0]:plasims[1]] and 'call makebm' in lines[plasims[1]:plasims[1] + 4]
    every = [line for name in ('plasim.f90', 'plasimmod.f90', 'radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90')
             for line in series_sources.source(name, PATCH).splitlines()
             if re.match(r'\s*(if \(.*\)\s*)?delt\s*=', line)]
    assert len(every) == 4
    # Before patch 22 the same two lines of PlaSim's stand alone.
    earlier = [line.strip() for line in _master(series_sources.source('plasim.f90', series_sources.before(PATCH))).splitlines()]
    assert [lines[k] for k in plasims] == [line for line in earlier if re.match(r'delt\s+= \(?TWOPI\s+/ ntspd', line)]
    # A value other than 0 or 1 stops the run as it reads its namelist.
    read = main[main.index('      read (11,plasim_nl)'):main.index('      read (11,plasim_nl)') + 300]
    assert 'if (ndynstep /= 0 .and. ndynstep /= 1)' in read and 'call mpabort(' in read


def test_the_column_sets_its_step_as_master_does_from_the_gcms_entry(series_sources, tmp_path):
    """The column's master keeps PlaSim's step and takes the physics' step where its ndynclock is 1, the statement of
    patch 22's master with the column's own name; column_nl reads ndynclock, 0 or 1; and prepare writes it from the
    GCM run's plasim_namelist, 0 where the namelist states no NDYNSTEP."""
    driver = (pc.HERE / pc.DRIVER).read_text()
    lines = [line.strip() for line in driver.splitlines()]
    k = lines.index('delt     = TWOPI / ntspd')
    assert lines[k + 1] == 'if (ndynclock == 1) delt = ww * deltsec' and lines[k + 2] == 'delt2    = delt + delt'
    main = series_sources.source('plasim.f90', PATCH)
    assert 'if (ndynstep == 1) delt = ww * deltsec' in main
    layer = (pc.HERE / pc.MPI_LAYER).read_text()
    assert re.search(r'namelist /column_nl/ nrow, nsteps, nmode, nscheme, ndynclock', layer)
    assert "if (ndynclock /= 0 .and. ndynclock /= 1)" in layer
    namelist = tmp_path / 'plasim_namelist'
    for text, found in ((' &plasim_nl\n NCOLDUMP = 3\n /END\n', 0), (' &plasim_nl\n NDYNSTEP = 1\n /END\n', 1),
                        (' &plasim_nl\n ndynstep=0\n /END\n', 0)):
        namelist.write_text(text)
        assert pc.dynamics_step(namelist) == found
    for text in (' &plasim_nl\n NDYNSTEP = 2\n /END\n', ' &plasim_nl\n NDYNSTEP = 1\n NDYNSTEP = 0\n /END\n'):
        namelist.write_text(text)
        try:
            pc.dynamics_step(namelist)
        except ValueError:
            continue
        raise AssertionError(text)
