"""Derived quantities: what the models need, computed from a world, its scenario and a model's defaults.

`planet()` gathers them into the planet record, under the names the registry's tests use (world_spec.md, "The
first derived quantities"), with each stated value beside its derivation. The functions it calls are the
derivations, one for each quantity, each written in its plainest form. ExoPlaSim's calendar follows the model's
own rounding, as its configure and plasim.f90 count it, since the lab predicts the days and steps the model will
take.
"""
from __future__ import annotations

import math

from .spec import SpecError, unchosen

DAY_S = 86400.0
AU_M = 1.495978707e11                    # the astronomical unit, m (IAU 2012 Resolution B2)
R_GAS = 8.314462618                      # J mol-1 K-1, CODATA 2018
MOLAR_MASS = {'N2': 28.0134, 'O2': 31.9988, 'Ar': 39.948, 'CO2': 44.0095}             # g/mol
CM1_EARTH_G = 9.81                       # CM1's and Morrison's Earth gravity
STANDARD_G = 9.80665
WATER = 'H2O'                            # the condensable of a scenario that states none: the one the models hold
# A stated value must lie this close to its derivation (world_spec.md, rule 2), relatively; a breach refuses.
TOLERANCE = {'gravity_m_s2': 2e-3, 'solar_day_days': 1e-5, 'sidereal_year_days': 1e-4, 'sidereal_period_days': 1e-6}


# The planet record.

def planet(world: dict, scenario: dict, *, exoplasim: dict | None = None) -> dict:
    """The planet record: the quantities of world_spec.md's table that the world and scenario fix, under the
    registry's names, and ExoPlaSim's calendar where its defaults are given, with the height of the run's lowest
    full level where the scenario states a reference temperature. `stated` holds each stated value beside its
    derivation. The sunlight at the top and the ice-optics weights come from `worldlab.sunlight`, and the pressure
    at the surface's lowest point from stage 2's geography producer."""
    g = gravity(world)
    stated = {}
    if world['body'].get('gravity_m_s2') is not None:
        stated['gravity_m_s2'] = dict(stated=world['body']['gravity_m_s2'], derived=gravity_derived(world))
    if world['rotation'].get('solar_day_days') is not None:
        stated['solar_day_days'] = dict(stated=world['rotation']['solar_day_days'], derived=solar_day_derived(world))
    day = solar_day_days(world)                  # None for a world locked to its star, whose star stands still
    fractions = mole_fractions(scenario)
    pressures, molar_mass = partial_pressures_bar(scenario), molar_mass_g_mol(fractions)
    record = dict(gravity_m_s2=g, rotation_rate_rad_s=rotation_rate(world), solar_day_days=day,
                  exoplasim_rotationperiod_days=exoplasim_rotationperiod_days(world),
                  partial_pressures_bar=pressures, mole_fractions=fractions, molar_mass_g_mol=molar_mass,
                  air_majority_gas=majority_gas(scenario), air_n2_o2_share=n2_o2_share(scenario),
                  air_condensable=condensable(scenario),
                  zgasw=zgasw(fractions), specific_gas_constant=specific_gas_constant(molar_mass),
                  capillary_factor=capillary_factor(g), soil_factor=None if day is None else soil_factor(day),
                  stated=stated)
    if scenario['air']['reference_temperature_k'] != 'settled':
        radius = world['body']['radius_m']
        h = scale_height_m(reference_temperature_k(scenario), molar_mass, g)
        record.update(scale_height_m=h, scale_height_over_radius=h / radius, chapman_horizon=chapman_horizon(radius, h),
                      column_mass_kg_m2=column_mass_kg_m2(scenario['air']['surface_pressure_pa'], g))
    if exoplasim is not None:
        cal = calendar(world, exoplasim)
        record.update(calendar=cal, model_day_days=cal['model_day_s'] / DAY_S,
                      exoplasim_dynamics_step_departure=cal['dynamics_step_departure'],
                      exoplasim_damping_time_departure=cal['damping_time_departure'])
        if 'scale_height_m' in record:
            half = levels(exoplasim, world, scenario)['half_levels']
            record['exoplasim_lowest_level_m'] = lowest_level_m(half, record['scale_height_m'])
    return record


# The body.

def gravity(world: dict, *, rule: str = 'with-spin') -> float:
    """Surface gravity: GM/R² less the spin term (2/3)Ω²R, the area mean, unless the world states it with its
    basis. `rule` 'gm-over-r2' gives GM/R² alone, the basis of the paper's regime data."""
    body = world['body']
    if rule == 'gm-over-r2':
        return body['gm_m3_s2'] / body['radius_m'] ** 2
    if rule != 'with-spin':
        raise SpecError(f'gravity rule {rule!r}: "with-spin" or "gm-over-r2"')
    return _checked(body.get('gravity_m_s2'), gravity_derived(world), 'gravity_m_s2', world['id'])


def gravity_derived(world: dict) -> float:
    body = world['body']
    return body['gm_m3_s2'] / body['radius_m'] ** 2 - (2.0 / 3.0) * rotation_rate(world) ** 2 * body['radius_m']


def rotation_rate(world: dict) -> float:
    """Ω, rad/s, from the sidereal period."""
    return 2.0 * math.pi / (sidereal_period_days(world) * DAY_S)


def sidereal_period_days(world: dict) -> float:
    """The rotation against the stars: stated, or, for a world locked to its star, the orbit's period, against which
    a stated period is checked."""
    rotation = world['rotation']
    locked = rotation.get('locked_to')
    if locked is None:
        if rotation.get('sidereal_period_days') is None:
            raise SpecError(f'{world["id"]}: the rotation states its sidereal period, or rotation.locked_to')
        return rotation['sidereal_period_days']
    if locked != 'star':
        raise SpecError(f'{world["id"]}: rotation.locked_to is "star", where the world states {locked!r}')
    return _checked(rotation.get('sidereal_period_days'), year_days(world), 'sidereal_period_days', world['id'])


def year_days(world: dict) -> float:
    """The orbit's sidereal period: stated, and checked against Kepler's third law where the star states its GM, or
    derived from it; a moon takes its host's stated year."""
    orbit, star = world['orbit'], world.get('star', {})
    stated, gm_star = orbit.get('sidereal_year_days'), star.get('gm_m3_s2')
    if 'from_host' in orbit:                      # a moon's year is its host's, as the host's file states it
        gm_star = None
    if gm_star is None:
        if stated is None:
            raise SpecError(f'{world["id"]}: the orbit states its sidereal year, or the star its GM')
        return stated
    derived = kepler_period_days(orbit['semi_major_axis_au'], gm_star + world['body']['gm_m3_s2'])
    return _checked(stated, derived, 'sidereal_year_days', world['id'])


def kepler_period_days(semi_major_axis_au: float, gm_total_m3_s2: float) -> float:
    """2π (a³/GM)^½, the two bodies' GM together."""
    return 2.0 * math.pi * math.sqrt((semi_major_axis_au * AU_M) ** 3 / gm_total_m3_s2) / DAY_S


def solar_day_days(world: dict) -> float | None:
    """The solar day: stated with its basis and checked against its derivation, or derived; None for a world locked
    to its star, whose star stands still in its sky."""
    if world['rotation'].get('locked_to') is not None:
        sidereal_period_days(world)              # refuses a lock other than to the star
        if world['rotation'].get('solar_day_days') is not None:
            raise SpecError(f'{world["id"]}: a world locked to its star has no solar day to state')
        return None
    return _checked(world['rotation'].get('solar_day_days'), solar_day_derived(world), 'solar_day_days', world['id'])


def solar_day_derived(world: dict) -> float:
    return synodic_period_days(sidereal_period_days(world), year_days(world))


def synodic_period_days(sidereal_days: float, year_days_: float) -> float:
    """1/(1/P_rot − 1/P_year), for prograde rotation."""
    if sidereal_days == year_days_:
        raise SpecError('a rotation locked to the year has no solar day; a world locked to its star states '
                        'rotation.locked_to')
    return 1.0 / (1.0 / sidereal_days - 1.0 / year_days_)


def _checked(stated, derived: float, name: str, where: str) -> float:
    if stated is None:
        return derived
    gap = abs(stated - derived) / abs(derived)
    if gap > TOLERANCE[name]:
        raise SpecError(f'{where}: stated {name} {stated} lies {gap:.3g} from its derivation, {derived:.10g}, '
                        f'beyond the tolerance of {TOLERANCE[name]:.3g}')
    return stated


# The air.

def _air(scenario: dict) -> dict:
    """The scenario's air, refused where a field it needs is unchosen, its balance other than N2, or a gas given
    in two forms."""
    air = scenario['air']
    missing = [k for k in ('surface_pressure_pa', 'co2_ppm') if k not in air]
    if missing:
        raise SpecError(f'{scenario["id"]}: the air states no {missing}')
    if air.get('balance') != 'N2':
        raise SpecError(f'{scenario["id"]}: the balance gas is {air.get("balance")!r}; the lab builds N2-balanced air')
    for gas, forms in (('O2', ('o2_partial_pressure_pa', 'o2_mole_fraction')), ('Ar', ('ar_per_n2', 'ar_mole_fraction'))):
        given = [f for f in forms if f in air]
        if len(given) != 1:
            raise SpecError(f'{scenario["id"]}: {gas} is given as {given or "nothing"}; give exactly one of {forms}')
    needed = [k for k in air if k in {'surface_pressure_pa', 'co2_ppm', 'o2_partial_pressure_pa', 'o2_mole_fraction',
                                      'ar_per_n2', 'ar_mole_fraction'}]
    unset = unchosen({k: air[k] for k in needed})
    if unset:
        raise SpecError(f'{scenario["id"]}: the air needs {unset}, which are unchosen')
    return air


def mole_fractions(scenario: dict) -> dict:
    """The dry air's mole fractions: CO2 as ppm of the total, O2 as given, and the rest N2 and Ar, split by
    their ratio or with Ar as given and N2 the balance. Stated gases beyond the total are refused."""
    air = _air(scenario)
    co2 = air['co2_ppm'] / 1e6
    o2 = (air['o2_partial_pressure_pa'] / air['surface_pressure_pa'] if 'o2_partial_pressure_pa' in air
          else air['o2_mole_fraction'])
    rest = 1.0 - o2 - co2
    if 'ar_per_n2' in air:
        n2 = rest / (1.0 + air['ar_per_n2'])
        ar = n2 * air['ar_per_n2']
    else:
        ar = air['ar_mole_fraction']
        n2 = rest - ar
    fractions = dict(N2=n2, O2=o2, Ar=ar, CO2=co2)
    if min(fractions.values()) < 0.0:
        raise SpecError(f'{scenario["id"]}: the stated gases exceed the total pressure, leaving {fractions}')
    return fractions


def majority_gas(scenario: dict) -> str:
    """The dry air's majority gas: the one of N2, O2, Ar and CO2 with the largest mole fraction (registry entry
    air-majority-gas)."""
    fractions = mole_fractions(scenario)
    return max(fractions, key=fractions.get)


def n2_o2_share(scenario: dict) -> float:
    """The share of nitrogen and oxygen together in the dry air's mole fractions, the rest being its minor gases,
    argon and CO2 (registry entry air-minor-gases)."""
    fractions = mole_fractions(scenario)
    return fractions['N2'] + fractions['O2']


def condensable(scenario: dict) -> str:
    """The air's principal condensable: `air.condensable` where the scenario states it, and water, 'H2O', where it
    leaves the field out, water being the one condensable the lab's models hold (registry entry air-condensable)."""
    value = scenario['air'].get('condensable', WATER)
    if not isinstance(value, str) or not value or value == 'unchosen':
        raise SpecError(f'{scenario["id"]}: the air\'s condensable is a substance by name, such as "H2O", where the '
                        f'scenario states {value!r}')
    return value


def partial_pressures_bar(scenario: dict) -> dict:
    """The dry air's partial pressures, bar: each gas's mole fraction of the total."""
    fractions = mole_fractions(scenario)
    total = scenario['air']['surface_pressure_pa'] / 1e5
    return {f'p{gas}': x * total for gas, x in fractions.items()}


def molar_mass_g_mol(fractions: dict) -> float:
    return (fractions['N2'] * MOLAR_MASS['N2'] + fractions['O2'] * MOLAR_MASS['O2']
            + fractions['Ar'] * MOLAR_MASS['Ar'] + fractions['CO2'] * MOLAR_MASS['CO2'])


def zgasw(fractions: dict) -> dict:
    """The mass fractions of CO2 and O2 that PlaSim's ZGASW takes (patch 08): x_i M_i / Σ x_j M_j."""
    molar_mass = molar_mass_g_mol(fractions)
    return {gas: fractions[gas] * MOLAR_MASS[gas] / molar_mass for gas in ('CO2', 'O2')}


def specific_gas_constant(molar_mass: float) -> float:
    """J kg-1 K-1."""
    return R_GAS / (molar_mass / 1000)


def reference_temperature_k(scenario: dict) -> float:
    value = scenario['air']['reference_temperature_k']
    if value == 'settled':
        raise SpecError(f'{scenario["id"]}: its reference temperature is the fixpoint\'s settled global mean, '
                        'which no derivation gives before the GCM has run')
    if value == 'unchosen':
        raise SpecError(f'{scenario["id"]}: its reference temperature is unchosen')
    return value


def scale_height_m(temperature_k: float, molar_mass: float, gravity_m_s2: float) -> float:
    """H = RT/(Mg)."""
    return R_GAS * temperature_k / (molar_mass / 1000 * gravity_m_s2)


def column_mass_kg_m2(pressure_pa: float, gravity_m_s2: float) -> float:
    return pressure_pa / gravity_m_s2


def chapman_horizon(radius_m: float, scale_height: float) -> float:
    """√(πR/2H): the horizon's air mass in an exponential atmosphere, 35 for Earth's air in PlaSim."""
    return math.sqrt(math.pi * radius_m / (2 * scale_height))


# ExoPlaSim's calendar (exoplasim/__init__.py:2609-2622; plasim.f90:1287-1348).

def exoplasim_rotationperiod_days(world: dict) -> float:
    """1 for a world whose solar day is stated as exactly one day, which keeps PlaSim's 24-hour path, and the
    sidereal period otherwise (world_spec.md, rule 7). A sidereal period of exactly one day would take that
    path unasked, and is refused."""
    stated = world['rotation'].get('solar_day_days')
    if stated == 1.0 and solar_day_days(world) == 1.0:
        return 1.0
    period = sidereal_period_days(world)
    if period == 1.0:
        raise SpecError(f'{world["id"]}: a sidereal period of exactly 1 d takes ExoPlaSim\'s 24-hour path; '
                        'state the solar day as 1 d with its basis, or give the period its own digits')
    return period


def days_per_year(rotationperiod: float, year_days: float) -> int:
    """N_DAYS_PER_YEAR as ExoPlaSim's configure writes it."""
    if rotationperiod == 1.0:
        return int(year_days)
    return max(int(360.0 / rotationperiod / 12 + 0.5), 1) * 12


def model_day_days(rotationperiod: float, n_days: int) -> float:
    """PlaSim's solar_day, in days: one day at a rotation period of 1, otherwise P·N/(N − 1), or P where N is 1
    (plasim.f90:1287-1300)."""
    if rotationperiod == 1.0:
        return 1.0
    return rotationperiod * n_days / (n_days - 1) if n_days != 1 else rotationperiod


def plasim_sidereal_day_s(rotationperiod: float, n_days: int) -> float:
    """PlaSim's sidereal day, s, the day whose share `ww` scales the dynamics' time: the rotation period in days of
    86,400 s, or at a rotation period of 1 the 24-hour day times (N − 1)/N (plasim.f90, readnl)."""
    if rotationperiod == 1.0:
        return DAY_S * (n_days - 1) / n_days
    return DAY_S / (1.0 / rotationperiod)


def dynamics_step_departure(sidereal_day_s: float, steps_per_model_day: int, step_s: float) -> float:
    """The share by which PlaSim's own step of the dynamics departs from the physics' step (defect log A14): the
    dynamics advance 2π/ntspd of the rotation, sidereal_day/ntspd seconds, in each step of the physics' `step_s`, so
    the share is sidereal_day/(ntspd·step_s) − 1. The sidereal day's shortfall from the solar day makes it negative,
    and ntspd's rounding down of the solar day's steps adds a positive part, which can cancel it or outweigh it.
    Patch 22's NDYNSTEP 1 steps the dynamics by the physics' step, a share of 0."""
    return sidereal_day_s / (steps_per_model_day * step_s) - 1.0


def damping_time_factor(sidereal_day_s: float) -> float:
    """The factor that turns PlaSim's rate of a damping time into the rate of the time as stated (defect log A15):
    PlaSim converts a time τ with the 24-hour day, day_24hr/(2π τ), into a rate of its scaled time, whose unit is
    sidereal_day/2π seconds, so the time acts over τ·sidereal_day/day_24hr; the stated time takes the sidereal day,
    sidereal_day/(2π τ). The factor is day_24hr/sidereal_day, by which a study that keeps PlaSim's conversion
    multiplies a time for it to act as stated, and whose inverse multiplies each rate under patch 23's NDAMPTIME 1."""
    return DAY_S / sidereal_day_s


def damping_time_departure(sidereal_day_s: float) -> float:
    """The share by which a damping time's length as it acts departs from its stated length under PlaSim's conversion
    (defect log A15): sidereal_day/day_24hr − 1, −0.27% on Earth's control, +2.6% on Mars and +26.3, 27.3 times the
    stated length, on the Moon. Patch 23's NDAMPTIME 1 converts with the sidereal day, a share of 0."""
    return sidereal_day_s / DAY_S - 1.0


def tilt_year_days(equinox_regression_days: float, year_days: float) -> float:
    """The year of the tilt's seasons, from one passage of the star north through the equator to the next, on a world
    whose equinox regresses once around the orbit in equinox_regression_days: 1/(1/year + 1/period), shorter than the
    orbit's year for a regressing equinox and longer for one that advances (a negative period). For the Moon, whose
    spin axis precesses with its orbit's node, it is the eclipse year: 346.633 days by the stated 6,798.38 days and
    the sidereal year, where the eclipse year is 346.620 days, which the node's period against the stars, 6,793.48
    days, returns (defect log B45)."""
    return 1.0 / (1.0 / year_days + 1.0 / equinox_regression_days)


def plasim_step_s(timestep_min: float) -> float:
    """The time step PlaSim runs: it rounds the steps of a 24-hour day to an even count and divides the day by
    them (plasim.f90:1343-1347)."""
    per_day = _nint(DAY_S) // _nint(timestep_min * 60)
    per_day += per_day % 2
    return DAY_S / per_day


def steps_per_model_day(model_day_s: float, timestep_min: float) -> int:
    """ntspd = nint(solar_day) ÷ nint(mpstep·60), as an integer division (plasim.f90:1348)."""
    steps = _nint(model_day_s) // _nint(plasim_step_s(timestep_min))
    if steps < 1:
        raise SpecError(f'a model day of {model_day_s} s holds no time step of {timestep_min} min')
    return steps


def configure_year_steps(timestep_min: float) -> int:
    """The run steps ExoPlaSim's configure writes for a rotation period other than 1: a 360-day year."""
    return max(1, int(round(360.0 * 1440.0 / timestep_min + 0.49999)))


def output_steps(mean_interval_days: float, model_day_s: float, steps: int, n_days: int) -> int:
    """NSTPW, so that whole means fill each model day and each year: below a model day, the divisor of the
    model day's steps whose mean lies nearest the interval; from a model day up, the divisor of the year's
    model days nearest it, the shorter at a tie."""
    interval = mean_interval_days * DAY_S
    if interval < model_day_s:
        means = min((m for m in range(1, steps + 1) if steps % m == 0), key=lambda m: (abs(model_day_s / m - interval), m))
        return steps // means
    days = min((d for d in range(1, n_days + 1) if n_days % d == 0), key=lambda d: (abs(d * model_day_s - interval), d))
    return steps * days


def calendar(world: dict, defaults: dict) -> dict:
    """ExoPlaSim's calendar for a world under its defaults."""
    rotationperiod = exoplasim_rotationperiod_days(world)
    n_days = days_per_year(rotationperiod, year_days(world))
    day_s = model_day_days(rotationperiod, n_days) * DAY_S
    step_s = plasim_step_s(defaults['timestep_min'])
    steps = steps_per_model_day(day_s, defaults['timestep_min'])
    per_mean = output_steps(defaults['mean_interval_days'], day_s, steps, n_days)
    if defaults['whole_model_days']:
        run_steps = n_days * steps
    elif rotationperiod != 1.0:
        run_steps = configure_year_steps(defaults['timestep_min'])
    else:
        raise SpecError(f'{world["id"]}: the lab runs a one-day rotation in whole model days')
    # In whole model days the output rule makes the means fill the year; configure's 360-day year slips
    # against them, as the paper's calendar records, and its means then fall short of a whole count.
    sidereal_s = plasim_sidereal_day_s(rotationperiod, n_days)
    return dict(rotationperiod=rotationperiod, n_days_per_year=n_days, model_day_s=day_s, step_s=step_s,
                steps_per_model_day=steps, stepped_model_day_s=steps * step_s, steps_per_mean=per_mean,
                run_steps_per_year=run_steps, means_per_year=run_steps / per_mean,
                whole_means=run_steps % per_mean == 0, sidereal_day_s=sidereal_s,
                dynamics_step_s=sidereal_s / steps,
                dynamics_step_departure=dynamics_step_departure(sidereal_s, steps, step_s),
                damping_time_factor=damping_time_factor(sidereal_s),
                damping_time_departure=damping_time_departure(sidereal_s))


# ExoPlaSim's levels (python/climate/gcm/levels.py; plasim.f90, initpm).

LEVEL_FIELDS = ('scale_height_m', 'upper', 'interfaces_m')     # a generated set's table, a run's `levels`
SCENARIO_SCALE_HEIGHT = 'scenario'       # a generated set whose heights are counted at the scenario's own scale height


def level_count(run: dict) -> int:
    """The count of sigma levels a run's build compiles for. A run's `levels` is that count where the run keeps the
    released model's own levels, or a table of `scale_height_m`, `upper` and `interfaces_m` where its set is
    generated: the released half levels it keeps, one for each stated height, and the ground's."""
    stated = run['levels']
    if isinstance(stated, dict):
        upper, heights = stated.get('upper'), stated.get('interfaces_m')
        if set(stated) != set(LEVEL_FIELDS) or isinstance(upper, bool) or not isinstance(upper, int) or upper < 1 \
                or not isinstance(heights, (list, tuple)) or not heights:
            raise SpecError(f'a generated level set states {", ".join(LEVEL_FIELDS[:2])} and {LEVEL_FIELDS[2]}: a '
                            f'scale height, a whole number from 1 up and a list of heights, where the run states '
                            f'{stated!r}')
        return upper + len(heights) + 1
    if isinstance(stated, bool) or not isinstance(stated, int) or stated < 1:
        raise SpecError("levels is the released model's count of levels, a whole number from 1 up, or the table of a "
                        f'generated set, where the run states {stated!r}')
    return stated


def levels(run: dict, world: dict | None = None, scenario: dict | None = None) -> dict:
    """A run's level set: its count, its half levels, the top first and the ground's 1 last, and its basis. An
    integer keeps the released model's own levels of that count, which PlaSim computes from its formula. A table
    generates the set from the heights it states (python/climate/gcm/levels.py, `generate`), counted at the scale
    height it states in metres, or with "scenario" at the scenario's own, at its reference temperature."""
    from climate.gcm import levels as sets                 # the level tools load with the first set resolved
    count, stated = level_count(run), run['levels']
    if not isinstance(stated, dict):
        return dict(count=count, half_levels=tuple(float(x) for x in sets.plasim_half(count)), basis='released')
    height, basis = stated['scale_height_m'], 'stated'
    if height == SCENARIO_SCALE_HEIGHT:
        if world is None or scenario is None:
            raise SpecError("a level set counted at the scenario's scale height takes the world and its scenario")
        height, basis = scale_height_m(reference_temperature_k(scenario), molar_mass_g_mol(mole_fractions(scenario)),
                                       gravity(world)), SCENARIO_SCALE_HEIGHT
    try:
        half = sets.generate(height, stated['interfaces_m'], stated['upper'])
    except ValueError as error:
        raise SpecError(f'levels: {error}') from None
    return dict(count=count, half_levels=tuple(float(x) for x in half), basis='generated',
                scale_height_m=float(height), scale_height_basis=basis, upper=stated['upper'],
                interfaces_m=tuple(float(z) for z in stated['interfaces_m']))


def lowest_level_m(half_levels, scale_height: float) -> float:
    """The height of a set's lowest full level at a scale height, m: the height at which PlaSim takes its surface
    fluxes, which registry entry B31 tests."""
    from climate.gcm import levels as sets
    return sets.summary(half_levels, scale_height)['lowest_level_m']


def sun_clock_sweep_deg(stepped_model_day_days: float, rotationperiod: float) -> float:
    """The turn PlaSim's own Sun clock makes in a model day: 360 × model day / rotation period (defect log A1)."""
    return 360 * stepped_model_day_days / rotationperiod


def sun_clock_skip_deg(n_days: int) -> float:
    """The clock's skip back each model day, 1/(N − 1) of a turn."""
    return 360.0 / (n_days - 1)


def advective_limit_wind_m_s(radius_m: float, truncation: int, timestep_s: float) -> float:
    """The wind above which u·Δt·N/a exceeds 1, the guard on ExoPlaSim's time step."""
    return radius_m / (truncation * timestep_s)


TRUNCATION_BY_LATITUDES = {32: 21, 64: 42, 96: 63, 128: 85, 160: 106, 192: 127, 256: 170}   # ExoPlaSim's grids


def truncation(resolution: str) -> int:
    """The spectral truncation N of an ExoPlaSim resolution, one of its grids from "T21" to "T170"."""
    grids = sorted(TRUNCATION_BY_LATITUDES.values())
    if not (isinstance(resolution, str) and resolution[:1] == 'T' and resolution[1:].isdigit()
            and int(resolution[1:]) in grids):
        raise SpecError(f'resolution {resolution!r}: one of ExoPlaSim\'s grids, {", ".join(f"T{n}" for n in grids)}')
    return int(resolution[1:])


def time_step_guard(largest_wind_m_s: float, radius_m: float, defaults: dict) -> dict:
    """The guard on a run's time step: its largest wind's share of the advective limit, and whether that share
    passes the defaults' `guards.wind_share_of_limit`, where the guard warns."""
    step = plasim_step_s(defaults['timestep_min'])
    limit = advective_limit_wind_m_s(radius_m, truncation(defaults['resolution']), step)
    share = largest_wind_m_s / limit
    return dict(limit_m_s=limit, share_of_limit=share, warns=share > defaults['guards']['wind_share_of_limit'])


def _nint(x: float) -> int:
    """Fortran's nint: the nearest integer, halves away from zero."""
    return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)


# CM1.

SCALED_TABLES = {'scaled_length': 'length', 'scaled_time': 'time', 'scaled_rate': 'rate',
                 'capillary': 'capillary', 'diurnal': 'soil'}


def similarity(world: dict, scenario: dict, reference: dict, *, temperature_k: float | None = None,
               label: str = 'the reference state') -> dict:
    """The factors of rule 9 (world_spec.md) from a reference state to the world and scenario: lengths by H/H_ref,
    times by (H/c)/(H/c)_ref and rates by its inverse, with H = RT/(Mg) and c = (RT/M)^½ at the scenario's reference
    temperature, or at `temperature_k`, the fixpoint's, where given. The reference states its gravity, temperature
    and air, from which H_ref and c_ref are derived as a scenario's are, so that a world at that state scales by 1."""
    m_ref = molar_mass_g_mol(mole_fractions({'id': label, 'air': reference['air']}))
    h_ref = scale_height_m(reference['temperature_k'], m_ref, reference['gravity_m_s2'])
    c_ref = math.sqrt(R_GAS * reference['temperature_k'] / (m_ref / 1000))
    t = reference_temperature_k(scenario) if temperature_k is None else temperature_k
    m = molar_mass_g_mol(mole_fractions(scenario))
    h, c = scale_height_m(t, m, gravity(world)), math.sqrt(R_GAS * t / (m / 1000))
    time = (h / c) / (h_ref / c_ref)
    return dict(length=h / h_ref, time=time, rate=1.0 / time)


def cm1_factors(world: dict, scenario: dict, defaults: dict, *, temperature_k: float | None = None) -> dict:
    """The factors on CM1's scaled values (world_spec.md, rule 9): lengths, times and rates by `similarity` from the
    defaults' [reference], the state at which they were given, so that a case at that state scales by 1; raindrop
    limits by the capillary factor, soil layers by the soil factor."""
    factors = similarity(world, scenario, defaults['reference'], temperature_k=temperature_k,
                         label='cm1/defaults [reference]')
    day = solar_day_days(world)
    if day is None:
        raise SpecError(f'{world["id"]}: a world locked to its star has no solar day for CM1\'s soil layers; its '
                        'fixed-star patch comes with plan stage 12')
    return dict(**factors, capillary=capillary_factor(gravity(world)), soil=soil_factor(day))


def cm1_values(settings: dict, factors: dict, *, set_paths: frozenset = frozenset()) -> dict:
    """A case's scaled values: each field of its scaled tables times its factor, unless the case's chain sets it,
    when it stands as set (rule 9). The raindrop limits follow the case's
    `physics.rain_size_limits`: `earth` keeps Morrison's own, `breakup-only` scales the breakup diameter alone."""
    limits = settings['physics']['rain_size_limits']
    out = {}
    for table, factor_name in SCALED_TABLES.items():
        for name, value in settings[table].items():
            if name in out:
                raise SpecError(f'{name!r} appears in two of the scaled tables')
            factor = factors[factor_name]
            if table == 'capillary' and (limits == 'earth' or (limits == 'breakup-only' and name != 'breakup_diameter_m')):
                factor = 1.0
            out[name] = value if f'{table}.{name}' in set_paths else value * factor
    return out


def capillary_factor(gravity_m_s2: float, earth_gravity: float = CM1_EARTH_G) -> float:
    """(g_Earth/g)^½: the largest stable raindrop's size against Earth's, at the Earth gravity Morrison's
    values were set at, CM1's 9.81 m/s²."""
    return math.sqrt(earth_gravity / gravity_m_s2)


def soil_factor(solar_day: float) -> float:
    """(solar day in days)^½: the depth the day's heat reaches, against Earth's."""
    return math.sqrt(solar_day)


def declination_deg(obliquity_deg: float, solar_longitude_deg: float) -> float:
    return math.degrees(math.asin(math.sin(math.radians(obliquity_deg)) * math.sin(math.radians(solar_longitude_deg))))


def sunrise_hour_angle_deg(latitude_deg: float, declination: float) -> float:
    """−acos(−tan φ tan δ): −90° at the equinox. In polar day and polar night the Sun neither rises nor sets,
    and a case that starts at sunrise is refused there."""
    x = -math.tan(math.radians(latitude_deg)) * math.tan(math.radians(declination))
    if not -1.0 < x < 1.0:
        raise SpecError(f'at latitude {latitude_deg} and declination {declination} the Sun neither rises nor sets')
    return -math.degrees(math.acos(x)) + 0.0


def ring_grid(radius_m: float, latitude_deg: float, column_target_m: float, ranks: int) -> dict:
    """A ring on a circle of latitude: its length, and its columns, a multiple of the ranks
    (Terluna climate/crm/cm1_run.py:2051-2056)."""
    length = 2.0 * math.pi * radius_m * math.cos(math.radians(latitude_deg))
    nx = int(round(length / column_target_m / ranks)) * ranks
    if nx < ranks:
        raise SpecError(f'a ring at {latitude_deg}° holds fewer columns of {column_target_m} m than its {ranks} ranks')
    return dict(length_m=length, nx=nx, dx_m=length / nx)


def coriolis(omega: float, latitude_deg: float) -> float:
    return 2.0 * omega * math.sin(math.radians(latitude_deg))
