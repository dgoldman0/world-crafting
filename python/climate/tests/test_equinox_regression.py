"""Patch 25 of models/exoplasim/patches, the equinox's regression (notes/exoplasim.md), read from the series' sources, and
the copy of PlaSim's orbit in climate/gcm/precession.py that the runs are read against.

From the sources alone: the patch touches radmod.f90 and no other file; it declares the regression's period, the step
it is counted from and the angle, the period 0 by default, reads the first two through a second statement of
radmod_nl and broadcasts them once; the Sun's place takes the orbit's own two constants unless the period is other
than 0; the count enters a restart, and leaves one, only where the equinox regresses; and the patch removes two lines
of the source, the two calls of the orbit, which it restates with its two locals. The copy of the orbit holds the
fixed orbit's seasons, keeps the Sun's distance under the regression, turns the tilt's seasons once in the tilt's
year and hands the summers at perihelion from one pole to the other in half a period. The runs are in
lab/tests/test_equinox_regression.py.

The orbit's tests follow Terluna's climate/tests/test_precession.py (`43b14b38`); the rest is the lab's own."""
import re
import struct

import numpy as np
import pytest

from climate.gcm import levels as lv
from climate.gcm import precession as prc

PATCH = '25-equinox-regression.patch'
STEPS = 17532                                 # PlaSim's n_steps_per_year: the sidereal year in 30-minute steps
YEAR, NODE = 365.25636, 6798.38               # the lab's Moon: the orbit's sidereal year and the stated regression, days
RUN = dict(eccen=0.016715, mvelp_deg=102.7, obliq_deg=1.613)          # Terluna's turned design run's planet_namelist


def _code(line: str) -> str:
    """A source line without its comment and trailing blanks."""
    return line.split('!')[0].rstrip()


def _between(text: str, start: str, end: str) -> str:
    return text[text.index(start):text.index(end, text.index(start))]


# ==== the patch's source ==============================================================================================
def test_patch_25_declares_reads_and_broadcasts_the_regression_with_a_held_equinox_by_default(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PATCH))
    radmod = series_sources.source('radmod.f90', PATCH)
    assert re.findall(r'real :: precyears = ([-0-9.]+)', radmod) == ['0.0']
    assert re.findall(r'real :: precstep0 = ([-0-9.]+)', radmod) == ['-1.0']
    assert re.findall(r'real :: precang = ([-0-9.]+)', radmod) == ['0.0']
    # A second statement of the group names the two entries, and PlaSim's own statement stands as it was.
    statements = re.findall(r'^ *namelist/radmod_nl/(.*)$', radmod, flags=re.M)
    assert len(statements) == 2 and _code(statements[1]).replace(' ', '') == 'precyears,precstep0'
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    own = lambda text: _between(text, '      namelist/radmod_nl/ndcycle', '     namelist/aero_nl/')
    assert own(radmod).replace(statements[1], '').replace('      namelist/radmod_nl/\n', '') == own(earlier)
    assert len(re.findall(r'call mpbcr\(precyears\)', radmod)) == 1
    assert len(re.findall(r'call mpbcr\(precstep0\)', radmod)) == 1
    assert 'call mpbcr(precang)' not in radmod                  # each process finds the angle from its own step
    # The patch touches radmod.f90 alone.
    before = series_sources.before(PATCH)
    for name in ('plasim.f90', 'plasimmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90'):
        assert series_sources.source(name, PATCH) == series_sources.source(name, before), name


def test_the_suns_place_takes_the_orbits_own_constants_unless_the_equinox_regresses(series_sources):
    """solang copies the orbit's two constants into two locals and adds the angle to both only where the period is
    other than 0, so that at the default the two calls of the orbit receive the values PlaSim's own calls passed. The
    patch removes those two calls, which it restates with the locals, and no other line of the source. The angle is
    Terluna's expression, a turn in precyears years of n_steps_per_year steps since step precstep0."""
    radmod = series_sources.source('radmod.f90', PATCH)
    solang = _between(radmod, '      subroutine solang', '      end subroutine solang')
    codes = [_code(line).strip() for line in solang.splitlines() if _code(line).strip()]
    k = codes.index('zmvelpp = mvelpp')
    assert codes[k:k + 8] == ['zmvelpp = mvelpp', 'zlambm0 = lambm0', 'precang = 0.0', 'if (precyears /= 0.0) then',
                              'precang = TWOPI * (real(nstep) - precstep0) / (precyears * real(n_steps_per_year))',
                              'zmvelpp = mvelpp + precang', 'zlambm0 = lambm0 + precang', 'endif']
    assert codes[k + 8:k + 12] == [
        'if (ngenkeplerian == 0) then',
        'call orb_decl(zcday, eccen, zmvelpp, zlambm0, obliqr, orbnu, lambm, rasc, zdecl, eccf)', 'else',
        'call gen_orb_decl(zcday, eccen, obliqr, zmvelpp, orbnu, lambm, rasc, zdecl, eccf)']
    assigned = [line for line in radmod.splitlines() if re.match(r'\s*(zmvelpp|zlambm0|precang)\s*=', line)]
    assert len(assigned) == 6                                   # the six lines above and no other in the module
    removed = [_code(line[1:]).strip() for line in (series_sources.folder / PATCH).read_text().splitlines()
               if line.startswith('-') and not line.startswith('---')]
    assert removed == ['call orb_decl(zcday, eccen, mvelpp, lambm0, obliqr, orbnu, lambm, rasc, zdecl, eccf)',
                       'call gen_orb_decl(zcday, eccen, obliqr, mvelpp, orbnu, lambm, rasc, zdecl, eccf)']
    # The synthetic ozone's season follows the equinox, on the one line the patch adds to mko3, and only where the
    # equinox regresses.
    ozone = _between(radmod, '      subroutine mko3', '      end subroutine mko3')
    lines = [_code(line).strip() for line in ozone.splitlines()]
    at = lines.index('zcday = mod(nstep,n_steps_per_year) / real(n_steps_per_year)')
    assert lines[at + 1] == 'if (precyears /= 0.0) zcday = zcday + precang / TWOPI'
    assert radmod.index('if(nsol==1) call solang') < radmod.index('if(no3<3) call mko3')


def test_the_count_enters_and_leaves_a_restart_only_where_the_equinox_regresses(series_sources):
    """radini resolves the step the regression is counted from on the root, inside the test of the period: a stated
    step, from 0 up, stands; left below 0 it is the present step, and for a restarted run the restart's record, read
    by PlaSim's own get_restart_real, which stops a run whose restart holds none. radstop writes the record under the
    same test of the period, so a run with a held equinox writes the restart of the build before the patch."""
    radmod = series_sources.source('radmod.f90', PATCH)
    radini = _between(radmod, '      subroutine radini', '      end subroutine radini')
    codes = [_code(line).strip() for line in radini.splitlines() if _code(line).strip()]
    k = codes.index('if (precyears /= 0.0) then')
    assert codes[k + 1:k + 4] == ['if (precstep0 < 0.0) then', 'precstep0 = real(nstep)', 'if (nrestart > 0) then']
    assert codes[k + 5] == "call get_restart_real('precstep0',precstep0)" and codes[k + 6:k + 8] == ['endif', 'endif']
    assert radmod.count("get_restart_real('precstep0'") == 1 and radmod.count("put_restart_real('precstep0'") == 1
    # The root resolves the count before it broadcasts it.
    assert radini.index("call get_restart_real('precstep0',precstep0)") < radini.index('call mpbcr(precstep0)')
    radstop = _between(radmod, '      subroutine radstop', '      end subroutine radstop')
    assert "if (mypid==NROOT .and. precyears /= 0.0) call put_restart_real('precstep0',precstep0)" in radstop
    assert 'restartmod' not in radmod                           # the module's build keeps its two prerequisites


# ==== the copy of the orbit ===========================================================================================
def test_the_copy_of_the_orbit_holds_the_fixed_seasons():
    # Earth's orbit as orb_decl gives it: the equinox at day 80.5 of 365, the December solstice two days before
    # perihelion; and the turned design run's: the south's summer at perihelion
    steps = np.arange(STEPS)
    d, f = prc.sun(steps, STEPS, 0.016715, 102.7, 23.44)
    days = steps / STEPS * 365.0
    assert abs(np.degrees(d[np.argmin(np.abs(days - 80.5))])) < 0.02
    apart = abs(days[np.argmin(d)] - days[np.argmax(f)])
    assert min(apart, 365.0 - apart) < 15.0 and f.max() == pytest.approx(1.0342, abs=5e-4)    # across the year's end
    d, f = prc.sun(steps, STEPS, **RUN)
    assert np.degrees(d[np.argmax(f)]) < -1.55 and np.degrees(d.max()) == pytest.approx(1.613, abs=1e-6)


def test_the_regression_keeps_the_distance_and_turns_the_seasons_once_in_the_tilts_year():
    years = prc.period_years(NODE, YEAR)
    step0 = 2934936                            # the turned design run's first step
    steps = step0 + np.arange(0, 20 * STEPS, 4)
    fixed_d, fixed_f = prc.sun(steps, STEPS, **RUN)
    d, f = prc.sun(steps, STEPS, **RUN, years=years, step0=step0)
    assert np.allclose(f, fixed_f, rtol=0, atol=1e-14)                       # the distance keeps the orbit's year
    assert np.array_equal(d[:1], fixed_d[:1])                                # unbroken at the first step
    up = steps[1:][(d[:-1] < 0) & (d[1:] >= 0)]                              # the Sun crossing north over the equator
    tilt_year = np.diff(up).mean() * YEAR / STEPS                            # days, a step being a year over STEPS
    assert tilt_year == pytest.approx(prc.tilt_year_days(NODE, YEAR), abs=0.05)
    for year, sign in ((0.0, -1.0), (years / 2.0, 1.0), (years, -1.0)):      # whose summer the perihelion brings
        near = np.abs(steps - step0 - year * STEPS) < STEPS / 2
        at_perihelion = d[near][np.argmax(f[near])]
        assert np.sign(at_perihelion) == sign and abs(np.degrees(at_perihelion)) > 1.5
    # An equinox that advances turns the other way: the tilt's year outlasts the orbit's.
    d, f = prc.sun(steps, STEPS, **RUN, years=-years, step0=step0)
    up = steps[1:][(d[:-1] < 0) & (d[1:] >= 0)]
    assert np.diff(up).mean() * YEAR / STEPS == pytest.approx(prc.tilt_year_days(-NODE, YEAR), abs=0.05) and \
        prc.tilt_year_days(-NODE, YEAR) > YEAR and np.allclose(f, fixed_f, rtol=0, atol=1e-14)


def test_the_angle_is_nil_at_the_first_step_and_turns_once_a_period():
    assert prc.angle(2934936, 2934936, 18.6, STEPS) == 0.0
    assert prc.angle(2934936 + 18.6 * STEPS, 2934936, 18.6, STEPS) == pytest.approx(2 * np.pi)
    assert prc.angle(2934936 + 18.6 * STEPS, 2934936, -18.6, STEPS) == pytest.approx(-2 * np.pi)
    assert not np.any(prc.angle(np.arange(5), 0, 0.0, STEPS))                # PRECYEARS 0 holds the equinox


def test_the_period_and_the_tilts_year_for_the_moon_in_two_frames():
    """The stated 6,798.38 days in the orbit's sidereal years is Terluna's PRECYEARS. With the sidereal year it gives
    a tilt's year of 346.633 days, where the eclipse year is 346.620 days: the eclipse year comes from the sidereal
    year with the node's period against the stars, 6,793.48 days, and from the tropical year with 6,798.38 days, so
    the stated value is the node's period against the moving equinox."""
    assert prc.period_years(NODE, YEAR) == pytest.approx(18.612625937574368, rel=1e-15)
    assert prc.tilt_year_days(NODE, YEAR) == pytest.approx(346.6328, abs=1e-4)
    assert prc.tilt_year_days(6793.48, YEAR) == pytest.approx(346.6201, abs=1e-4)
    assert prc.tilt_year_days(NODE, 365.24219) == pytest.approx(346.6201, abs=1e-4)
    with pytest.raises(ValueError, match="the orbit's year is positive"):
        prc.period_years(NODE, 0.0)


def test_a_restarts_step_and_the_count_it_carries(tmp_path):
    held, regressing = tmp_path / 'held', tmp_path / 'regressing'
    lv.write_records(held, [('nstep', struct.pack('<i', 2934936)), ('seed', struct.pack('<4i', 1, 2, 3, 4))])
    lv.write_records(regressing, [('nstep', struct.pack('<i', 2952096)), ('fixedlon', struct.pack('<d', 0.0)),
                                  ('precstep0', struct.pack('<d', 2934936.0))])
    assert prc.restart_step(held) == 2934936 and prc.restart_count(held) is None
    assert prc.restart_step(regressing) == 2952096 and prc.restart_count(regressing) == 2934936.0
    lv.write_records(tmp_path / 'bare', [('seed', struct.pack('<4i', 1, 2, 3, 4))])
    with pytest.raises(ValueError, match='holds no nstep record'):
        prc.restart_step(tmp_path / 'bare')
