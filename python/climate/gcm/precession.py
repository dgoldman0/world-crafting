"""The equinox's regression in PlaSim's orbit: a copy of the model's arithmetic for the Sun's place, with the angle
that patch 25 of the lab's ExoPlaSim series adds (models/exoplasim/patches/25-equinox-regression.patch).

A spin axis that precesses carries its equinox, where the equator crosses the orbit's plane, backward around the
orbit. The Moon keeps Cassini's state 2: its axis precesses with its orbit's node, once in 18.6 years, so the Sun's
tilt seasons follow the eclipse year, 346.6 days, and drift through the year of the Sun's distance once a nodal
period; each pole has the summers nearer the Sun for half of every 18.6 years. A planet's equinoxes regress in the
same sense, far more slowly. PlaSim as released holds the equinox at one place in the orbit.

PlaSim's orbit (radmod.f90, orb_decl, from CCSM) places the Sun by the mean longitude at the equinox, lambm0, and the
longitude of perihelion from the equinox plus pi, mvelpp. The patch adds to both the angle the equinox has regressed by
since step PRECSTEP0, a whole turn in PRECYEARS orbital years of n_steps_per_year steps. The mean anomaly, lambm -
mvelpp, and with it the Sun's distance keep the orbit's year, while the Sun's longitude from the equinox, and so its
declination, gains a turn each period. PRECYEARS 0, the default, adds nothing.

The functions of the orbit and of the angle are Terluna's (climate/gcm/precession.py at `43b14b38`, after `39ac7f0c`),
whose patch this port follows statement for statement in the Sun's place. The lab's own are the period from a
world's stated regression, the year of the tilt's seasons, and the reading of the count that a restart of the patched
model carries: where Terluna's runner hands a branch its parent's first step through the namelist, the lab's patch
writes the step the regression is counted from into each restart of a run whose equinox regresses, and a restarted
run reads it there.

Reference tool: a copy of the model's arithmetic for tests and readings, with no claim about a climate."""
from __future__ import annotations

import struct

import numpy as np

from climate.gcm import levels as lv

VERNAL_EQUINOX = 80.5 / 365.0          # orb_decl's place of the equinox in the orbit's year
RECORD = 'precstep0'                   # the restart's record of the step the regression is counted from (radstop)


# ==== the setting =====================================================================================================
def period_years(regression_days: float, year_days: float) -> float:
    """PRECYEARS: the period of the equinox's regression in the orbit's years, which PlaSim counts in
    n_steps_per_year steps whatever the length of a run's output years."""
    if year_days <= 0.0:
        raise ValueError(f"the orbit's year is positive, where it is {year_days} d")
    return float(regression_days) / float(year_days)


def tilt_year_days(regression_days: float, year_days: float) -> float:
    """The year of the tilt's seasons, from one passage of the Sun north through the equator to the next: the orbit's
    year shortened by an equinox that regresses to meet the Sun, 1/(1/year + 1/period). For the Moon it is the
    eclipse year, 346.620 days, which the sidereal year takes with the node's period against the stars, 6,793.48
    days; Terluna's 6,798.38 days, the node's period against the moving equinox, gives 346.633 days with it."""
    return 1.0 / (1.0 / float(year_days) + 1.0 / float(regression_days))


def restart_step(path) -> int:
    """The step a PlaSim restart stands at, its nstep record."""
    for name, data in lv.read_records(path):
        if name.strip() == 'nstep':
            return int(struct.unpack('<q' if len(data) == 8 else '<i', data)[0])
    raise ValueError(f'{path} holds no nstep record')


def restart_count(path) -> float | None:
    """The step from which a restart's run counted its equinox's regression, the record patch 25 writes for a run
    whose equinox regresses, or None for a restart that carries none: the state of a run that held its equinox, or of
    a build before the patch."""
    for name, data in lv.read_records(path):
        if name.strip() == RECORD:
            return float(struct.unpack('<d' if len(data) == 8 else '<f', data)[0])
    return None


# ==== PlaSim's orbit ==================================================================================================
def orbit_constants(eccen, mvelp_deg):
    """orb_params's mvelpp and lambm0 (radians) for a fixed orbit of eccentricity eccen and longitude of perihelion
    mvelp_deg."""
    mvelpp = np.radians(mvelp_deg + 180.0)
    beta = np.sqrt(1.0 - eccen ** 2)
    lambm0 = 2.0 * ((0.5 * eccen + 0.125 * eccen ** 3) * (1.0 + beta) * np.sin(mvelpp)
                    - 0.25 * eccen ** 2 * (0.5 + beta) * np.sin(2.0 * mvelpp)
                    + 0.125 * eccen ** 3 * (1.0 / 3.0 + beta) * np.sin(3.0 * mvelpp))
    return float(mvelpp), float(lambm0)


def orb_decl(calday, eccen, mvelpp, lambm0, obliqr):
    """PlaSim's orb_decl: the Sun's declination (rad) and distance factor (1 AU / r)^2 at the fraction calday of the
    orbit's year."""
    lambm = lambm0 + (np.asarray(calday, float) - VERNAL_EQUINOX) * 2.0 * np.pi
    lmm = lambm - mvelpp
    sinl = np.sin(lmm)
    lamb = lambm + eccen * (2.0 * sinl + eccen * (1.25 * np.sin(2.0 * lmm)
                                                  + eccen * ((13.0 / 12.0) * np.sin(3.0 * lmm) - 0.25 * sinl)))
    invrho = (1.0 + eccen * np.cos(lamb - mvelpp)) / (1.0 - eccen ** 2)
    return np.arcsin(np.sin(obliqr) * np.sin(lamb)), invrho ** 2


def angle(nstep, step0, years, steps_per_year):
    """The patch's precang: the angle (rad) the equinox has regressed by at step nstep, a turn in `years` orbital
    years of steps_per_year steps; nil where years is 0, the held equinox, and negative for an equinox that
    advances."""
    nstep = np.asarray(nstep, float)
    if years == 0.0:
        return np.zeros_like(nstep)
    return 2.0 * np.pi * (nstep - step0) / (years * steps_per_year)


def sun(nstep, steps_per_year, eccen, mvelp_deg, obliq_deg, years=0.0, step0=0):
    """The Sun's declination (rad) and distance factor at step nstep as solang finds them, with the patch's
    regression; steps_per_year is PlaSim's n_steps_per_year."""
    nstep = np.asarray(nstep)
    mvelpp, lambm0 = orbit_constants(eccen, mvelp_deg)
    a = angle(nstep, step0, years, steps_per_year)
    return orb_decl(np.mod(nstep, steps_per_year) / steps_per_year, eccen, mvelpp + a, lambm0 + a,
                    np.radians(obliq_deg))
