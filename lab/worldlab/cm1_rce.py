"""CM1's idealized case of radiative-convective equilibrium: a periodic box of moist air over a sea of fixed
temperature under a fixed Sun, with interactive radiation, started from a profile and left free of any forcing, at any
gravity (lab/design/cold_cloud_step3.md; architecture.md, "Model adapters").

    from worldlab import cm1
    case = cm1.write_case(Library(), 'cold-cloud-rce', 'moon_morrison', store=store)     # cases/cm1-<key>/

`worldlab.cm1` hands a case of kind 'rce' to this module, so that the lab's commands, the job wrapper and the store
treat it as they treat a forced box.

What the case is. A box periodic in x and y over water held at `ideal.sea_temperature_k`, with RRTMG, the MM5 surface
layer, CM1's simple boundary layer and Morrison's or stock NSSL's microphysics. No GCM forces it: it holds no
nudging, no large-scale wind and no rotation, its vapour is free at every level, and the Rayleigh layer under its top
relaxes the wind and the temperature toward their horizontal means (irdamp = 2). The Sun stands still: CM1's own
radiative-convective option (testcase = 8) gives every column the flux `ideal.sun.constant_w_m2` at the zenith angle
`ideal.sun.zenith_deg` at every step, and adds its random temperature perturbations to the five lowest levels.

What CM1 reads. The writer starts from CM1's radiative-convective namelist, as the forced box's writer does, and
writes the sounding (isnd = 7) and the grid's heights. The surface is CM1's own uniform one (initsfc = 1): water
(land use 16) at the sea's temperature, held (oceanmodel = 1). The gravity reaches CM1 as every case's does, compiled
into its build or through `world_g` (patch 06 of the lab's series).

The values and the twin. A case states its settings as a forced box does, and the lab scales the defaults' lengths,
times and rates to the scenario's world by rule 9 (`derive.cm1_factors`). Its table `ideal` names its gravity: "world",
the scenario's world's, or a number of m/s2. Under another gravity g the writer makes the twin of the same air: each
scaled length and time times g_world / g and each scaled rate times g / g_world, a value the study sets included, so
that the columns, the levels, the top, the boundary layer's length, the time step and the damping rate keep their
ratios to the scale height and to the time a sound wave takes across it. The intervals in seconds (the radiation's,
the outputs', the restarts' and the segments') and the run's length in days (`ideal.run_days`) are each case's own,
which a twin states for itself.

The start. The box starts from air given as potential temperature and vapour against the Earth-equivalent height
z g / 9.81, the height at which air of the same temperature holds the same pressure under CM1's Earth gravity; a
case and its twin that start alike therefore start from one state in pressure. `ideal.start` states the sounding,
`{ profile = "rcemip", surface_vapour_kg_kg = q }`: the analytic sounding of the radiative-convective intercomparison
(Wing et al. 2018), its virtual temperature falling 6.7 K/km from the sea's temperature to a tropopause at 15 km and
constant above, its specific humidity q exp(-z/4 km) exp(-(z/7.5 km)^2) below the tropopause and 1e-14 above, over the
scenario's surface pressure, in CM1's gas constant and heat capacity. CM1 reads a sounding's vapour under 1e-12 kg/kg
as a relative humidity of 0.01% over liquid water (base.F), a few parts in 10^9 by mass above this tropopause, the
same on a case and its twin, whose air there holds one temperature and pressure. `ideal.start_from` names what the
case takes:

- `"sounding"`: that sounding itself;
- `{ case = name, days = [first, last] }`: the domain mean of another case's run of the same study over those days
  of its own, its heights scaled by that case's gravity. The case waits on that run, whose files enter its key, and
  leaves the sounding unread.

The physics. `physics.microphysics` is "morrison" (ptype 5) or "nssl" (stock NSSL's two-moment scheme, ptype 26, or
27 with `ice.nssl_hail`), and the table `ice` holds the switches of patches 14 and 15 (`cm1.ice_entries`). Under
Morrison the rain's limits, fall law and warm-rain factors follow the case's physics as a box's do, computed for air
at the sea's temperature, the scenario's surface pressure and a relative humidity of 0.8. Under NSSL those three
settings and Morrison's droplet count are unread: NSSL takes its fall speeds at the run's gravity by
`physics.nssl_gravity = "world"` (nssl_gscale = 1), which the registry requires off Earth's gravity, and its base
count of condensation nuclei from the scenario's cloud droplets per cm3.

The output. The domain means that CM1 writes every `unscaled.diagnostics_s` hold what a reading of the cloud takes:
the fluxes at the top and the surface under the whole sky and the clear sky, each hydrometeor's mixing ratio and
cloudy share by level, the radiative heating by level, the temperature, the pressure and the rain. The fields in
three dimensions come every `unscaled.output_s`.

The registry. The CM1 entries are evaluated on what the case runs: its gravity, its build's compiled gravity against
it (B1), its surface pressure against RRTMG's tables (B22), the scale height of its air under its gravity against the
world's radius (B21) and its settings. The quantity `cm1_damping_clearance_m` is here the height of the Rayleigh
layer's base above the analytic sounding's tropopause, 15 km of Earth-equivalent height, under which the start holds
the convection; the soil's quantity is absent over a sea, so the warning that reads it is reported unevaluated.
"""
from __future__ import annotations

import copy
import math
from pathlib import Path

import numpy as np

from . import cm1, cm1_builds, derive, registry, stages
from .data import DataError
from .spec import LAB, Library, SpecError

KIND = 'rce'
PHYSICS = dict(radiation='rrtmg', surface_layer='mm5', pbl='cm1-simple', twilight='none')
P00, CM1_RD, CM1_CP = 1.0e5, 287.04, 1005.7   # CM1's reference pressure, gas constant and heat capacity (constants.F)
EARTH_G = derive.CM1_EARTH_G                  # the gravity of the Earth-equivalent height
VAPOUR_GAS_CONSTANT = derive.R_GAS / 0.01801528                          # J/kg/K
# The analytic sounding of the radiative-convective intercomparison (Wing et al. 2018, Geosci. Model Dev. 11, 793,
# section 3.3): the lapse rate of the virtual temperature, the tropopause, the two heights of the humidity's decay
# and the specific humidity above the tropopause.
RCEMIP = dict(lapse_k_m=0.0067, tropopause_m=15000.0, vapour_height_m=4000.0, vapour_height2_m=7500.0,
              vapour_above_kg_kg=1.0e-14)
SURFACE_RELATIVE_HUMIDITY = 0.8               # of the air the rain's entries are computed for
SEA_LAND_USE = cm1.SEA_LAND_USE
SCALED = dict(scaled_length='length', scaled_time='time', scaled_rate='rate')     # the tables the twin's factor acts on
STARTS = ('rcemip',)
# The fields in three dimensions: the state, every hydrometeor, the wind at the scalar points and the radiative
# tendencies, with the surface's fluxes and the columns' water. The domain means hold the readings. The fall speeds,
# the microphysical tendencies and the sedimentation's (output_fallvel, output_qdiags, output_sedtend) are written
# under Morrison alone: CM1 sets the three to zero under NSSL.
OUTPUT = dict(output_format=1, output_filetype=2, output_interp=0, output_rain=1, output_hail=0, output_sws=0,
              output_svs=0, output_sps=0, output_srs=0, output_sgs=0, output_sus=0, output_shs=0, output_coldpool=0,
              output_sfcflx=1, output_sfcparams=0, output_sfcdiags=1, output_psfc=1, output_zs=0, output_zh=0,
              output_basestate=0, output_th=1, output_thpert=0, output_prs=1, output_prspert=0, output_tke=0,
              output_km=0, output_kh=0, output_qv=1, output_q=1, output_dbz=0, output_u=0, output_uinterp=1,
              output_v=0, output_vinterp=1, output_w=0, output_winterp=1, output_fallvel=1, output_qdiags=1,
              output_sedtend=1, output_radten=1, output_cape=1, output_cin=1, output_lcl=0, output_lfc=0,
              output_pwat=1, output_lwp=1, output_thbudget=0, output_qvbudget=0)
PYTHON = LAB.parent / 'python'
PRODUCER = (Path(__file__), LAB / 'worldlab' / 'cm1.py', LAB / 'worldlab' / 'cm1_builds.py',
            LAB / 'worldlab' / 'cm1_read.py', LAB / 'worldlab' / 'derive.py', LAB / 'worldlab' / 'spec.py',
            LAB / 'worldlab' / 'stages.py',
            PYTHON / 'atmosphere' / 'rain' / 'fall_law.py', PYTHON / 'atmosphere' / 'rain' / 'breakup.py',
            PYTHON / 'atmosphere' / 'rain' / 'drops.py', PYTHON / 'atmosphere' / 'rain' / 'morrison.py',
            PYTHON / 'atmosphere' / 'rain' / 'warm_rain.py',
            PYTHON / 'atmosphere' / 'radiative_convective' / 'thermodynamics.py',
            PYTHON / 'shared' / 'constants.py', PYTHON / 'shared' / 'constants.json')   # what the rain's entries read
EVIDENCE = ('the inputs of an idealized CM1 case, a periodic box in radiative-convective equilibrium over a sea of '
            'fixed temperature, written from the lab\'s specifications: a runnable set-up, checked by the tests of '
            'lab/tests/test_cm1_rce.py; no physical validation')
# The wall time of one cell over one step of the case's own time step, for the planner's estimate, by scheme. CM1
# ran each timing test at twice that step, its ceiling, so a step of CM1's took twice the value here: 19.2 ms under
# Morrison and 25.5 ms under NSSL for 62,464 cells, with convection under way, on 8 threads of the compute machine on
# 10 December 2026 (lab/validation/cold_cloud_rce_timing.json).
RATE = dict(morrison=dict(seconds_per_cell_step=1.54e-7,
                          basis='8 threads of the compute machine, lab/validation/cold_cloud_rce_timing.json'),
            nssl=dict(seconds_per_cell_step=2.04e-7,
                      basis='8 threads of the compute machine, lab/validation/cold_cloud_rce_timing.json'))


def _number(value, where: str, what: str, *, positive: bool = True) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) \
            or (positive and value <= 0):
        raise SpecError(f'{where}: {what} is a {"positive " if positive else ""}number, where it is {value!r}')
    return float(value)


def checked_settings(item) -> dict:
    """A case's resolved settings, refused where the writer cannot write them."""
    s = item.settings
    where = f'{item.study}:{item.name}'
    if s.get('kind') != KIND:
        raise SpecError(f'{where}: this writer writes a {KIND!r}, where the case is a {s.get("kind")!r}')
    if s.get('variants'):
        raise SpecError(f'{where}: variants {s["variants"]} wait on stage 3\'s widening, their series unchecked after '
                        "the lab's")
    p = s['physics']
    for name, value in PHYSICS.items():
        if p.get(name) != value:
            raise SpecError(f'{where}: physics.{name} is {value!r} in a box of this kind, where the case states '
                            f'{p.get(name)!r}')
    checks = (('physics.gust_over_water', p['gust_over_water'], tuple(cm1.GUSTS)),
              ('world_constants', s['world_constants'], cm1_builds.WORLD_CONSTANTS))
    if p.get('microphysics') == 'morrison':
        checks += (('physics.rain_size_limits', p['rain_size_limits'], cm1.RAIN_LIMITS),
                   ('physics.rain_fall_law', p['rain_fall_law'], cm1.FALL_LAWS),
                   ('physics.warm_rain_rates', p['warm_rain_rates'], cm1.WARM_RAIN))
    for path, value, allowed in checks:
        if value not in allowed:
            raise SpecError(f'{where}: {path} is one of {allowed}, where the case states {value!r}')
    if not isinstance(p.get('pbl_per_mass'), bool):
        raise SpecError(f'{where}: physics.pbl_per_mass is true or false')
    if p.get('microphysics') == 'morrison' and p['rain_fall_law'] == 'world' and p['rain_size_limits'] != 'capillary':
        raise SpecError(f"{where}: the world's fall law takes the capillary limits, at whose balance its rate is "
                        'computed (models/cm1/README.md, the limits of patches 03 and 04)')
    cm1.ice_entries(s, where)
    for name in ('forced_by', 'forcing_run', 'site'):
        if s.get(name) is not None:
            raise SpecError(f'{where}: a box in radiative-convective equilibrium takes no {name}: no GCM forces it')
    columns = s.get('columns', {})
    if set(columns) != {'nx', 'ny'} or not all(isinstance(n, int) and not isinstance(n, bool) and n >= 4
                                                for n in columns.values()):
        raise SpecError(f'{where}: columns states whole nx and ny of 4 or more, where it states {columns!r}')
    keep = s.get('keep_restarts')
    if keep is not None and (isinstance(keep, bool) or not isinstance(keep, int) or keep < 0):
        raise SpecError(f'{where}: keep_restarts counts the newest restart sets a run keeps, 0 for every one, where it '
                        f'is {keep!r}')
    cm1.check_intervals(s['unscaled'], where)
    _number(s['unscaled']['radiation_s'], where, 'unscaled.radiation_s')
    ideal = s.get('ideal')
    names = {'gravity_m_s2', 'sea_temperature_k', 'run_days', 'sun', 'start', 'start_from'}
    if not isinstance(ideal, dict) or set(ideal) != names:
        raise SpecError(f'{where}: a case of this kind states its table `ideal`: {sorted(names)}, where it states '
                        f'{sorted(ideal) if isinstance(ideal, dict) else ideal!r}')
    if ideal['gravity_m_s2'] != 'world':
        _number(ideal['gravity_m_s2'], where, 'ideal.gravity_m_s2, "world" or m/s2,')
    _number(ideal['sea_temperature_k'], where, 'ideal.sea_temperature_k')
    _number(ideal['run_days'], where, 'ideal.run_days')
    sun = ideal['sun']
    if not isinstance(sun, dict) or set(sun) != {'constant_w_m2', 'zenith_deg'}:
        raise SpecError(f'{where}: ideal.sun states constant_w_m2 and zenith_deg, a Sun that stands still, where it '
                        f'states {sun!r}')
    _number(sun['constant_w_m2'], where, 'ideal.sun.constant_w_m2')
    if not 0.0 < _number(sun['zenith_deg'], where, 'ideal.sun.zenith_deg') < 90.0:
        raise SpecError(f'{where}: ideal.sun.zenith_deg lies between 0 and 90 degrees, a Sun above the horizon, where '
                        f'it is {sun["zenith_deg"]!r}')
    start, source = ideal['start'], ideal['start_from']
    if not isinstance(start, dict) or set(start) != {'profile', 'surface_vapour_kg_kg'}:
        raise SpecError(f'{where}: ideal.start states profile and surface_vapour_kg_kg, where it states {start!r}')
    if start['profile'] not in STARTS:
        raise SpecError(f'{where}: ideal.start.profile is one of {STARTS}, where it is {start["profile"]!r}')
    if not _number(start['surface_vapour_kg_kg'], where, 'ideal.start.surface_vapour_kg_kg') < 0.1:
        raise SpecError(f'{where}: ideal.start.surface_vapour_kg_kg is a specific humidity below 0.1')
    if isinstance(source, dict) and set(source) == {'case', 'days'}:
        days = source['days']
        if not isinstance(source['case'], str) or source['case'] == item.name:
            raise SpecError(f'{where}: ideal.start_from.case names another case of the study')
        if not (isinstance(days, list) and len(days) == 2 and all(isinstance(d, (int, float)) and
                                                                  not isinstance(d, bool) for d in days)
                and 0 <= days[0] < days[1]):
            raise SpecError(f'{where}: ideal.start_from.days names the first and last day read of that case\'s run, '
                            f'where it is {days!r}')
    elif source != 'sounding':
        raise SpecError(f'{where}: ideal.start_from is "sounding", or a table of case and days, where it is '
                        f'{source!r}')
    return s


def values(library: Library, study_id: str, name: str) -> dict:
    """Everything a case's key and files follow from but its start's air: the resolved item, its world and scenario,
    its gravity, its values scaled to its world and then to that gravity, its grid, its run, its build's macros and
    its read set."""
    study = library.study(study_id)
    if name not in study.crm:
        raise SpecError(f'{study_id}: holds no CM1 case {name!r}')
    item = study.crm[name]
    s = checked_settings(item)
    where = f'{study_id}:{name}'
    world, scenario = library.world(study.scenario['world']), study.scenario
    ideal, u = s['ideal'], s['unscaled']
    world_g = derive.gravity(world)
    g = world_g if ideal['gravity_m_s2'] == 'world' else float(ideal['gravity_m_s2'])
    factor = 1.0 if ideal['gravity_m_s2'] == 'world' else world_g / g
    factors = dict(derive.cm1_factors(world, scenario, library.defaults('cm1/defaults')),   # rule 9, at the world,
                   capillary=derive.capillary_factor(g))                                    # the drops at the gravity
    scaled = derive.cm1_values(s, factors, set_paths=item.set_paths)
    for table, kind in SCALED.items():                    # the twin: lengths and times by g_world / g, rates by g / g_world
        for field in s[table]:
            scaled[field] = scaled[field] / factor if kind == 'rate' else scaled[field] * factor
    zw = cm1.vertical_grid(scaled['dz0_m'], scaled['z_fine_m'], u['z_stretch'], scaled['dz_max_m'], scaled['ztop_m'])
    restart_s = float(u['restart_s'])
    length_s = math.floor(float(ideal['run_days']) * derive.DAY_S / restart_s + 1e-6) * restart_s
    if length_s < restart_s:
        raise SpecError(f'{where}: a run of {ideal["run_days"]} days holds no whole restart interval of {restart_s} s')
    run = dict(length_s=length_s, segment_s=float(u['segment_s']), restart_s=restart_s, output_s=float(u['output_s']),
               diagnostics_s=float(u['diagnostics_s']), stats_s=float(u['stats_s']))
    droplets = scenario['air'].get('cloud_droplets_per_cm3')
    if not isinstance(droplets, (int, float)) or isinstance(droplets, bool) or droplets <= 0:
        raise SpecError(f'{scenario["id"]}: air.cloud_droplets_per_cm3 is a positive number for the cloud\'s droplets')
    fractions = derive.mole_fractions(scenario)
    build_gravity = g if s['world_constants'] == 'build' else derive.CM1_EARTH_G
    macros = cm1_builds.world_macros(g, fractions['CO2'], fractions['O2']) if s['world_constants'] == 'build' else {}
    pressure = float(scenario['air']['surface_pressure_pa'])
    damping_base = u['damping_base_fraction'] * zw[-1]
    read_set = dict(gravity_m_s2=g, world_gravity_m_s2=world_g, factor=factor, factors=factors, scaled=scaled,
                    mole_fractions=fractions, surface_pressure_pa=pressure, cloud_droplets_per_cm3=float(droplets),
                    set_paths=sorted(item.set_paths))
    return dict(study=study, item=item, settings=s, where=where, world=world, scenario=scenario, gravity_m_s2=g,
                world_gravity_m_s2=world_g, factor=factor, factors=factors, scaled=scaled, fractions=fractions,
                surface_pressure_pa=pressure, sea_k=float(ideal['sea_temperature_k']), zw=zw,
                damping_base_m=damping_base, length_s=length_s, restart_s=restart_s, run=run, solar_days=None,
                macros=macros, build_gravity_m_s2=build_gravity, read_set=read_set)


# The start.

def rcemip_profile(zeta_m, sea_k: float, surface_pressure_pa: float, surface_vapour_kg_kg: float) -> dict:
    """The analytic sounding at Earth-equivalent heights zeta (m): its potential temperature (K), its vapour as a
    mixing ratio (kg/kg), its temperature (K) and its pressure (Pa), in CM1's gas constant and heat capacity."""
    zeta = np.asarray(zeta_m, float)
    lapse, top = RCEMIP['lapse_k_m'], RCEMIP['tropopause_m']
    below = zeta <= top
    q = np.where(below, surface_vapour_kg_kg * np.exp(-zeta / RCEMIP['vapour_height_m'])
                 * np.exp(-(zeta / RCEMIP['vapour_height2_m']) ** 2), RCEMIP['vapour_above_kg_kg'])
    tv0 = sea_k * (1.0 + 0.608 * surface_vapour_kg_kg)
    tv_top = tv0 - lapse * top
    tv = np.where(below, tv0 - lapse * zeta, tv_top)
    power = EARTH_G / (CM1_RD * lapse)
    p_top = surface_pressure_pa * (tv_top / tv0) ** power
    p = np.where(below, surface_pressure_pa * (tv / tv0) ** power,
                 p_top * np.exp(-EARTH_G * (zeta - top) / (CM1_RD * tv_top)))
    t = tv / (1.0 + 0.608 * q)
    return dict(theta_k=t * (P00 / p) ** (CM1_RD / CM1_CP), qv_kg_kg=q / (1.0 - q), temperature_k=t, pressure_pa=p)


def upstream(v: dict, library: Library, store: Path | None, seen: tuple = ()) -> dict | None:
    """A start from another case's run (`ideal.start_from` a table of case and days): that case's key and gravity,
    its run's folder and the files of its domain means over those days, by digest, for the key; None for a start from
    the sounding. `seen` names the cases whose starts led here, among which a start that leads back is refused."""
    start = v['settings']['ideal']['start_from']
    if start == 'sounding':
        return None
    if start['case'] in seen:
        raise SpecError(f"{v['where']}: its start leads back to itself through {' -> '.join(seen)}")
    if store is None:
        raise DataError(f"{v['where']}: its start is {start['case']}'s run, which the store holds")
    from . import cm1_read
    name = start['case']
    if name not in v['study'].crm or v['study'].crm[name].settings.get('kind') != KIND:
        raise SpecError(f"{v['where']}: ideal.start_from.case names {name!r}, where the study holds no such case of "
                        f'kind {KIND!r}')
    other = case_key(library, v['study'].id, name, store=store, seen=seen)
    run = Path(store) / 'runs' / f'cm1-{other["key"][:16]}'
    first, last = (float(d) * derive.DAY_S for d in start['days'])
    if last > other['values']['length_s'] + 1e-6:
        raise SpecError(f"{v['where']}: ideal.start_from.days ends at day {start['days'][1]}, past {name}'s run of "
                        f"{other['values']['length_s'] / derive.DAY_S:g} days")
    reached = cm1_read.reached_s(run)
    if reached is None or reached < last - 1.0:
        raise DataError(f"{v['where']}: its start is {name}'s domain mean over days {start['days'][0]}-"
                        f"{start['days'][1]}, which waits on that case's run to {last:.0f} s (it stands at "
                        f'{reached or 0:.0f} s)')
    every = other['values']['run']['diagnostics_s']
    files = [p for p in cm1_read.diag_files(run)
             if first < (int(cm1_read.DIAG_NUMBER.match(p.name).group(1)) - 1) * every <= last + 1e-6]
    if not files:
        raise DataError(f"{v['where']}: {name}'s run holds no domain means over days {start['days']}")
    files.append(run / cm1_read.DIAG_CTL)
    found = stages.digests(files, store)
    return dict(case=name, key=other['key'], gravity_m_s2=other['values']['gravity_m_s2'], run=run,
                days=[float(d) for d in start['days']], window_s=[first, last],
                files={p.name: found[str(p)] for p in files})


def start_air(v: dict, up: dict | None) -> dict:
    """The air the box starts from: Earth-equivalent heights (m), rising, with the potential temperature (K) and the
    vapour's mixing ratio (kg/kg) at each, the two at the surface, and their source."""
    start = v['settings']['ideal']['start']
    if up is None:
        zw = np.asarray(v['zw'], float)
        zeta = np.concatenate([0.5 * (zw[1:] + zw[:-1]), zw[-1:]]) * v['gravity_m_s2'] / EARTH_G
        found = rcemip_profile(np.concatenate([[0.0], zeta]), v['sea_k'], v['surface_pressure_pa'],
                               float(start['surface_vapour_kg_kg']))
        return dict(zeta_m=zeta, theta_k=found['theta_k'][1:], qv_kg_kg=found['qv_kg_kg'][1:],
                    surface_theta_k=float(found['theta_k'][0]), surface_qv_kg_kg=float(found['qv_kg_kg'][0]),
                    source="the intercomparison's analytic sounding (Wing et al. 2018) over the scenario's surface "
                           "pressure, at the Earth-equivalent heights of the case's levels; CM1 reads its vapour "
                           'above the tropopause, under 1e-12 kg/kg, as a relative humidity of 0.01%')
    from . import cm1_read
    means = cm1_read.domain_means(up['run'], names=('mtime', 'th', 'qv'))
    first, last = up['window_s']
    taken = (means['mtime'] > first) & (means['mtime'] <= last + 1e-6)
    if not taken.any():
        raise DataError(f"{v['where']}: {up['case']}'s run holds no domain means over days {up['days']}")
    theta, qv = means['th'][taken].mean(axis=0), means['qv'][taken].mean(axis=0)
    return dict(zeta_m=means['z_m'] * up['gravity_m_s2'] / EARTH_G, theta_k=theta, qv_kg_kg=qv,
                surface_theta_k=float(theta[0]), surface_qv_kg_kg=float(qv[0]),
                source=f"{up['case']}'s domain mean over days {up['days'][0]:g} to {up['days'][1]:g} of its run "
                       f'({int(taken.sum())} records), its heights scaled by its gravity; the surface takes the '
                       "lowest level's values")


def sounding(v: dict, air: dict) -> str:
    """input_sounding (isnd = 7): the surface's pressure (hPa), potential temperature (K) and vapour (g/kg), then at
    each scalar level and the top the height (m), potential temperature, vapour and a wind of zero, the start's air
    read at each height's Earth-equivalent."""
    zw = np.asarray(v['zw'], float)
    heights = np.concatenate([0.5 * (zw[1:] + zw[:-1]), zw[-1:]])
    zeta = heights * v['gravity_m_s2'] / EARTH_G
    theta = np.interp(zeta, air['zeta_m'], air['theta_k'])
    qv = np.interp(zeta, air['zeta_m'], air['qv_kg_kg'])
    rows = [f"{v['surface_pressure_pa'] / 100.0:12.4f} {air['surface_theta_k']:12.4f} "
            f"{air['surface_qv_kg_kg'] * 1000.0:12.5f}"]
    rows += [f'{z:12.3f} {th:12.4f} {q * 1000.0:12.5e} {0.0:8.3f} {0.0:8.3f}' for z, th, q in zip(heights, theta, qv)]
    return '\n'.join(rows) + '\n'


# The rain and the cloud's droplets.

def surface_air(v: dict) -> dict:
    """The air the rain's entries are computed for, in the form `cm1.rain` reads a GCM's site: the scenario's surface
    pressure, the sea's temperature and a relative humidity of SURFACE_RELATIVE_HUMIDITY over liquid water, in the
    scenario's dry air."""
    from atmosphere.rain import drops
    gas = derive.specific_gas_constant(derive.molar_mass_g_mol(v['fractions']))
    eps = gas / VAPOUR_GAS_CONSTANT
    p, t = v['surface_pressure_pa'], v['sea_k']
    e = SURFACE_RELATIVE_HUMIDITY * float(drops.liquid_saturation_pressure(t))
    return dict(surface=dict(pressure_pa=p, air_2m_k=t), profile=dict(specific_humidity_kg_kg=[eps * e / (p - (1.0 - eps) * e)]),
                gcm=dict(gas_constant_j_kg_k=gas, vapour_gas_constant_j_kg_k=VAPOUR_GAS_CONSTANT))


def microphysics(v: dict) -> dict:
    """The entries of the case's microphysics by section, with their record: under Morrison the droplet count and the
    rain's entries as a box takes them (`cm1.rain`), under NSSL its base count of condensation nuclei, and under
    either the ice's entries a case changes (`cm1.ice_entries`)."""
    s = v['settings']
    scheme = s['physics']['microphysics']
    ice = cm1.ice_entries(s, v['where'])
    entries = {section: dict(found) for section, found in ice['entries'].items()}
    droplets = v['read_set']['cloud_droplets_per_cm3']
    if scheme == 'morrison':
        rain = cm1.rain(v, surface_air(v))
        if 'air' in rain['record']:
            rain['record']['air']['source'] = ("the sea's temperature, the scenario's surface pressure and a relative "
                                               f'humidity of {SURFACE_RELATIVE_HUMIDITY}')
        entries['param3'] = dict(ndcnst=droplets, **rain['entries'], **entries['param3'])
        return dict(ptype=ice['ptype'], entries=entries, table=rain['table'],
                    record=dict(scheme=scheme, rain=rain['record'], ice=ice['entries']['param3']))
    entries[cm1.NSSL_SECTION] = dict(ccn=droplets * 1.0e6, **entries[cm1.NSSL_SECTION])
    return dict(ptype=ice['ptype'], entries=entries, table=None,
                record=dict(scheme=scheme, ccn_per_m3=droplets * 1.0e6,
                            ccn_source="the scenario's cloud droplets per cm3, as NSSL's base count of condensation "
                                       'nuclei', rain="NSSL's own; the settings of Morrison's rain are unread",
                            ice=ice['entries'][cm1.NSSL_SECTION]))


# The namelist.

def namelist_entries(v: dict, micro: dict) -> dict:
    """The case's entries by section, on CM1's radiative-convective namelist."""
    s, scaled, u, run = v['settings'], v['scaled'], v['settings']['unscaled'], v['run']
    zw = v['zw']
    nz = len(zw) - 1
    p, sun = s['physics'], s['ideal']['sun']
    param3 = dict(fcor=0.0, rdalpha=scaled['rayleigh_rate_per_s'], zd=v['damping_base_m'], l_inf=scaled['pbl_length_m'],
                  ipbl2_per_mass=int(p['pbl_per_mass']), gust_over_water=cm1.GUSTS[p['gust_over_water']],
                  solconrce=float(sun['constant_w_m2']), zenanglrce=float(sun['zenith_deg']))
    if s['world_constants'] == 'namelist':
        param3.update(world_g=v['gravity_m_s2'], world_co2=v['fractions']['CO2'], world_o2=v['fractions']['O2'])
    param3.update(micro['entries']['param3'])
    entries = dict(
        param0=dict(nx=s['columns']['nx'], ny=s['columns']['ny'], nz=nz, timeformat=3, timestats=1,
                    terrain_flag=False),
        param1=dict(dx=scaled['column_target_m'], dy=scaled['column_target_m'], dz=round(zw[-1] / nz, 1),
                    dtl=scaled['time_step_s'], cfl_limit=1.0, timax=v['length_s'], run_time=-999.9,
                    tapfrq=run['output_s'], rstfrq=run['restart_s'], statfrq=run['stats_s'], prclfrq=1.0e9),
        param2=dict(cm1setup=2, testcase=8, adapt_dt=1, irst=0, rstnum=1, ipbl=2, sgsmodel=0, tconfig=2, horizturb=0,
                    irdamp=2, psolver=3, ptype=micro['ptype'], ihail=0, icor=0, betaplane=0, lspgrad=0, eqtset=2,
                    idiss=1, wbc=1, ebc=1, sbc=1, nbc=1, bbc=3, tbc=1, isnd=7, iwnd=0, itern=0, iinit=0, irandp=1,
                    iorigin=1, apmasscon=1),
        param3=param3,
        param6=dict(stretch_z=4, ztop=zw[-1]),
        param9=dict(OUTPUT),
        param11=dict(radopt=2, dtrad=float(u['radiation_s']), ctrlat=0.0, ctrlon=0.0),
        param12=dict(isfcflx=1, sfcmodel=2, oceanmodel=1, initsfc=1, season=1, tsk0=round(v['sea_k'], 3),
                     tmn0=round(v['sea_k'], 3), xland0=2.0, lu0=SEA_LAND_USE),
        param14=dict(dodomaindiag=True, diagfrq=run['diagnostics_s']),
        param16=dict(restart_format=1, restart_filetype=2, restart_reset_frqtim=True))
    if micro['entries'][cm1.NSSL_SECTION]:
        entries[cm1.NSSL_SECTION] = dict(micro['entries'][cm1.NSSL_SECTION])
    return entries


# The registry, the key and the case.

def context(v: dict) -> dict:
    """What the registry tests for the case: its gravity, its build's compiled gravity against it, the height of its
    Rayleigh layer's base above the analytic sounding's tropopause, its surface pressure, the scale height of its air
    under its gravity over the world's radius, its scenario's majority gas, share of nitrogen and oxygen and
    condensable, the world, the scenario and the case's resolved settings."""
    height = derive.scale_height_m(derive.reference_temperature_k(v['scenario']),
                                   derive.molar_mass_g_mol(v['fractions']), v['gravity_m_s2'])
    q = dict(gravity_m_s2=v['gravity_m_s2'], scale_height_over_radius=height / v['world']['body']['radius_m'],
             cm1_build_gravity_departure=abs(v['build_gravity_m_s2'] - v['gravity_m_s2']) / v['gravity_m_s2'],
             cm1_damping_clearance_m=v['damping_base_m'] - RCEMIP['tropopause_m'] * EARTH_G / v['gravity_m_s2'],
             lowest_level_pressure_hpa=v['surface_pressure_pa'] / 100.0,
             air_majority_gas=derive.majority_gas(v['scenario']), air_n2_o2_share=derive.n2_o2_share(v['scenario']),
             air_condensable=derive.condensable(v['scenario']))
    return dict(q=q, world=copy.deepcopy(v['world']), scenario=copy.deepcopy(v['scenario']),
                settings=copy.deepcopy(v['settings']))


def case_key(library: Library, study_id: str, name: str, *, store: Path | None = None, seen: tuple = ()) -> dict:
    """The case's key and the inputs it hashes: its producer, its build's key, its settings' hash, its read set, the
    environment's class and, where it starts from another case's run, that case's key and the files it reads."""
    v = values(library, study_id, name)
    build_inputs, _ = cm1_builds.gather(v['settings'], macros=v['macros'])
    up = upstream(v, library, None if store is None else Path(store), seen + (name,))
    inputs = dict(producer=stages.producer(PRODUCER), build=cm1_builds.key(build_inputs),
                  upstream=None if up is None else dict(case=up['case'], key=up['key'], days=up['days'],
                                                         files=up['files']),
                  settings=v['item'].settings_hash, read_set=v['read_set'], environment=stages.environment_class())
    return dict(key=stages.key(inputs), inputs=inputs, values=v, build_inputs=build_inputs, upstream=up)


def assess(library: Library, study_id: str, name: str, *, store: Path | None = None, overrides: dict | None = None,
           registry_entries: list | None = None) -> dict:
    """A case's key and the registry's checks on its context, before anything is written."""
    keyed = case_key(library, study_id, name, store=store)
    ctx = context(keyed['values'])
    entries = registry_entries if registry_entries is not None else library.registry()
    return dict(keyed=keyed, context=ctx, checks=registry.evaluate(entries, 'cm1', ctx, overrides))


def estimate(v: dict) -> dict:
    """A case's cells, its steps of its own time step and its wall time (hours) at its scheme's RATE."""
    rate = RATE[v['settings']['physics']['microphysics']]
    steps = int(round(v['length_s'] / v['scaled']['time_step_s']))
    cells = v['settings']['columns']['nx'] * v['settings']['columns']['ny'] * (len(v['zw']) - 1)
    return dict(steps=steps, cells=cells, cell_steps=steps * cells,
                hours=steps * cells * rate['seconds_per_cell_step'] / 3600.0, basis=rate['basis'])


def write_case(library: Library, study_id: str, name: str, *, store: Path, overrides: dict | None = None,
               registry_entries: list | None = None) -> Path:
    """The case's folder in the store, written where the store lacks it, and named in the index. Refused where the
    registry stops it without an override (registry.Refused), and held where its start waits on another case's run."""
    store = Path(store)
    a = assess(library, study_id, name, store=store, overrides=overrides, registry_entries=registry_entries)
    keyed, v, ctx, up = a['keyed'], a['keyed']['values'], a['context'], a['keyed']['upstream']
    k = keyed['key']
    target = store / 'cases' / f'cm1-{k[:16]}'
    if (target / 'case.json').is_file():
        cm1.checked(target, k)
        stages.name_link(store, study_id, name, target)
        return target
    checks = registry.require(a['checks'], v['where'])
    s, scaled, zw = v['settings'], v['scaled'], v['zw']
    air = start_air(v, up)
    micro = microphysics(v)
    entries_ = namelist_entries(v, micro)
    texts = {'namelist.template': cm1.set_entries(cm1.template(), entries_), 'input_sounding': sounding(v, air),
             'input_grid_z': cm1.grid_text(zw)}
    if micro['table'] is not None:
        texts[cm1.RAIN_TABLE] = micro['table']
    sun = s['ideal']['sun']
    record = dict(
        study=study_id, case=name, kind=KIND, settings=s, settings_hash=v['item'].settings_hash, delta=v['item'].delta,
        world=v['world']['id'], scenario=v['scenario']['id'],
        build=dict(key=keyed['inputs']['build'], world_constants=s['world_constants'], macros=v['macros'],
                   compiled_gravity_m_s2=v['build_gravity_m_s2']),
        values=dict(gravity_m_s2=v['gravity_m_s2'], world_gravity_m_s2=v['world_gravity_m_s2'], factor=v['factor'],
                    rule="the defaults' lengths, times and rates scaled to the scenario's world by rule 9, then each "
                         'scaled length and time times the factor g_world / g and each scaled rate over it; the '
                         "intervals in seconds and the run's days as the case states them",
                    factors=v['factors'], scaled=scaled, mole_fractions=v['fractions'],
                    surface_pressure_pa=v['surface_pressure_pa'],
                    surface_pressure_source="the scenario's air.surface_pressure_pa", sea_k=v['sea_k'],
                    sunlight=dict(constant_w_m2=float(sun['constant_w_m2']), zenith_deg=float(sun['zenith_deg']),
                                  insolation_w_m2=float(sun['constant_w_m2'])
                                  * math.cos(math.radians(float(sun['zenith_deg']))),
                                  rule="the flux and the zenith angle at every column and step (CM1's testcase 8)"),
                    damping_base_m=v['damping_base_m']),
        grid=dict(nx=s['columns']['nx'], ny=s['columns']['ny'], nz=len(zw) - 1, dx_m=scaled['column_target_m'],
                  ztop_m=zw[-1], zw_m=zw),
        start=dict(sounding=s['ideal']['start'], start_from=s['ideal']['start_from'], source=air['source'], surface_theta_k=air['surface_theta_k'],
                   surface_qv_kg_kg=air['surface_qv_kg_kg'],
                   upstream=None if up is None else dict(case=up['case'], key=up['key'], days=up['days'],
                                                          gravity_m_s2=up['gravity_m_s2'])),
        run=dict(length_s=v['length_s'], solar_days=None, days=v['length_s'] / derive.DAY_S, restart_s=v['restart_s'],
                 segment_s=v['run']['segment_s'], output_s=v['run']['output_s'],
                 diagnostics_s=v['run']['diagnostics_s'], stats_s=v['run']['stats_s'], read_solar_days=None,
                 keep_restarts=int(s.get('keep_restarts') or 0), windows=None, steps=estimate(v)['steps']),
        microphysics=micro['record'], namelist=entries_)
    header = stages.header(cm1.SCHEMA, k, producer_=keyed['inputs']['producer'],
                           inputs=dict(build=keyed['inputs']['build'], upstream=keyed['inputs']['upstream'],
                                       settings=keyed['inputs']['settings'],
                                       environment=keyed['inputs']['environment']),
                           read_set=v['read_set'], evidence=EVIDENCE, registry=checks,
                           overrides=dict(overrides or {}), registry_context=ctx)
    cm1._write(target, texts, header, record)
    stages.name_link(store, study_id, name, target)
    return target
