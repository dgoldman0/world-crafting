"""CM1's idealized case: dry air of constant stability and wind meeting a two-dimensional ridge, at any gravity
(lab/design/terrain.md, stage (a); architecture.md, "Model adapters").

    from worldlab import cm1
    case = cm1.write_case(Library(), 'ridge-similarity', 'moon_over', store=store)     # cases/cm1-<key>/

`worldlab.cm1` hands a case of kind 'ridge' to this module, so that the lab's commands, the job wrapper and the
store treat it as they treat a forced box.

What the case is. A slab in x and z (ny = 1) over a ridge h / (1 + (x/a)^2), the Witch of Agnesi, centred in the
domain. The air starts at rest relative to a uniform wind U along x, with a constant Brunt-Vaisala frequency N from a
stated temperature at the ground and the scenario's surface pressure, dry, in CM1's own gas constant and heat
capacity. The case runs no moisture, radiation, surface flux, boundary layer or rotation. Waves leave through open
lateral boundaries (CM1's Durran-Klemp radiation condition) and into a Rayleigh layer under the rigid top, which
relaxes the air toward its base state. The time step is fixed, so that a case and its twin take the same count of
steps, and the subgrid closure acts from the first step: CM1's mountain-wave sample ramps it up over 1,800 s
(`ramp_sgs`, `ramp_time`), a time in seconds that a twin's shorter run would feel for a larger share of its length.

What CM1 reads. CM1 r22.0 needs no patch for the case: with `terrain_flag` and `itern = 4` it reads the ground's
height at each column from `perts.dat`, a direct-access file of nx x ny four-byte reals (init_terrain.F), and with
`isnd = 7` it reads the base state and its wind from `input_sounding` and interpolates them to each column's levels
(base.F); the writer starts from CM1's own mountain-wave namelist (run/config_files/nh_mountain_waves). The gravity
reaches CM1 as every case's does, compiled into its build or through `world_g` (patch 06 of the lab's series).

The twin. A case states its lengths, times and rates as they apply under its scenario's world, and its table
`ideal` names its gravity: "world", the scenario's world's, or a number of m/s2. Under another gravity g the writer
makes the twin by exact similarity at equal temperature and gas: every length and time times g_world / g, every rate
times g / g_world, with the wind, the temperature and the pressure kept. N h / U, N a / U and each length over the
scale height are then the case's own, and the dry equations in scaled coordinates are the same on both worlds.

The registry. The CM1 entries are evaluated on what the case runs: its gravity, its build's compiled gravity
against it (B1) and the settings it states, whose physics are 'none'. The quantity `cm1_damping_clearance_m` is here
the height of the Rayleigh layer's base above the ridge's crest, the case holding no convection under that layer;
the quantities of the soil, of RRTMG's pressures and of the planet's curvature are absent, so the warnings that read
them are reported unevaluated.
"""
from __future__ import annotations

import copy
import math
from pathlib import Path

import numpy as np

from . import cm1, cm1_builds, derive, registry, stages
from .spec import LAB, Library, SpecError

KIND = 'ridge'
TEMPLATE = cm1_builds.TREE + 'run/config_files/nh_mountain_waves/namelist.input'   # CM1's own mountain-wave case
TERRAIN = 'perts.dat'                        # the name init_terrain.F opens for itern = 4
PHYSICS = dict(microphysics='none', radiation='none', surface_layer='none', pbl='none', twilight='none')
SHAPES = ('witch-of-agnesi',)
# The subgrid mixing: CM1's TKE scheme with separate horizontal and vertical lengths (cm1setup 1, sgsmodel 1,
# tconfig 2), or none (cm1setup 0, the Euler equations with the advection scheme's own diffusion).
TURBULENCE = {'tke': dict(cm1setup=1, sgsmodel=1, tconfig=2), 'none': dict(cm1setup=0)}
P00, CM1_RD, CM1_CP = 1.0e5, 287.04, 1005.7  # CM1's reference pressure, gas constant and heat capacity (constants.F)
LENGTHS = (('ridge', 'height_m'), ('ridge', 'half_width_m'), ('grid', 'column_m'), ('grid', 'level_m'),
           ('grid', 'top_m'), ('grid', 'damping_base_m'))
TIMES = (('grid', 'time_step_s'), ('run', 'length_s'), ('run', 'segment_s'), ('run', 'restart_s'),
         ('run', 'output_s'), ('run', 'stats_s'))
RATES = (('base', 'stability_per_s'), ('grid', 'damping_rate_per_s'))
KEPT = (('base', 'wind_m_s'), ('base', 'surface_temperature_k'))
TABLES = dict(ridge=('shape', 'height_m', 'half_width_m'), base=('wind_m_s', 'stability_per_s', 'surface_temperature_k'),
              grid=('column_m', 'level_m', 'top_m', 'damping_base_m', 'damping_rate_per_s', 'time_step_s'),
              run=('length_s', 'segment_s', 'restart_s', 'output_s', 'stats_s'))
# The wall time of one cell over one step, for the planner's estimate: three segments of 1,250 steps of the pair at
# N h / U = 2, 500 x 240 cells, took 175, 188 and 165 s on one thread each of the compute machine beside other work,
# on 3 December 2026 (lab/design/terrain.md, section 5); a segment on three threads took 90 s.
RATE = dict(seconds_per_cell_step=176.0 / (1250 * 500 * 240),
            basis='one thread of the compute machine, from three segments of the pair at N h / U = 2')
EDGE_HALF_WIDTHS = 10.0                      # the ridge's centre stands this many half-widths from each open boundary
OUTPUT = dict(output_format=1, output_filetype=2, output_interp=0, output_rain=0, output_hail=0, output_sws=0,
              output_svs=0, output_sps=0, output_srs=0, output_sgs=0, output_sus=0, output_shs=0, output_zs=1,
              output_zh=1, output_basestate=1, output_th=1, output_thpert=1, output_prs=1, output_prspert=1,
              output_tke=1, output_km=1, output_kh=0, output_qv=0, output_q=0, output_dbz=0, output_u=1,
              output_uinterp=1, output_v=0, output_vinterp=0, output_w=1, output_winterp=1)
PRODUCER = (Path(__file__), LAB / 'worldlab' / 'cm1.py', LAB / 'worldlab' / 'cm1_builds.py',
            LAB / 'worldlab' / 'derive.py', LAB / 'worldlab' / 'spec.py', LAB / 'worldlab' / 'stages.py')
EVIDENCE = ('the inputs of an idealized CM1 case, dry air of constant stability and wind over a two-dimensional ridge, '
            'written from the lab\'s specifications: a runnable set-up, checked by the tests of '
            'lab/tests/test_cm1_ridge.py; no physical validation')


def _number(value, where: str, what: str, *, positive: bool = True) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) \
            or (positive and value <= 0):
        raise SpecError(f'{where}: {what} is a {"positive " if positive else ""}number, where it is {value!r}')
    return float(value)


def checked_settings(item) -> dict:
    """A ridge case's resolved settings, refused where the writer cannot write them."""
    s = item.settings
    where = f'{item.study}:{item.name}'
    if s.get('kind') != KIND:
        raise SpecError(f'{where}: the idealized writer writes a {KIND!r}, where the case is a {s.get("kind")!r}')
    if s.get('variants'):
        raise SpecError(f'{where}: variants {s["variants"]} wait on stage 3\'s widening, their series unchecked after '
                        "the lab's")
    for name, value in PHYSICS.items():
        if s['physics'].get(name) != value:
            raise SpecError(f'{where}: a dry ridge runs physics.{name} = {value!r}, which the case states in its '
                            f'[set], where it states {s["physics"].get(name)!r}')
    if s['world_constants'] not in cm1_builds.WORLD_CONSTANTS:
        raise SpecError(f'{where}: world_constants is one of {cm1_builds.WORLD_CONSTANTS}, where the case states '
                        f'{s["world_constants"]!r}')
    for name in ('forced_by', 'forcing_run', 'site'):
        if s.get(name) is not None:
            raise SpecError(f'{where}: a ridge case takes no {name}: its base state is its own')
    columns = s.get('columns', {})
    if set(columns) != {'nx', 'ny'} or columns['ny'] != 1 or isinstance(columns['nx'], bool) \
            or not isinstance(columns['nx'], int) or columns['nx'] < 16 or columns['nx'] % 2:
        raise SpecError(f'{where}: columns states an even nx of 16 or more and ny = 1, a slab in x and z, where it '
                        f'states {columns!r}')
    ideal = s.get('ideal')
    if not isinstance(ideal, dict) or set(ideal) != {'gravity_m_s2', 'turbulence', *TABLES}:
        raise SpecError(f'{where}: a ridge case states its table `ideal`: gravity_m_s2, turbulence and the tables '
                        f'{tuple(TABLES)}, where it states {sorted(ideal) if isinstance(ideal, dict) else ideal!r}')
    if ideal['gravity_m_s2'] != 'world':
        _number(ideal['gravity_m_s2'], where, 'ideal.gravity_m_s2, "world" or m/s2,')
    if ideal['turbulence'] not in TURBULENCE:
        raise SpecError(f'{where}: ideal.turbulence is one of {tuple(TURBULENCE)}, where it is {ideal["turbulence"]!r}')
    for table, names in TABLES.items():
        if not isinstance(ideal[table], dict) or set(ideal[table]) != set(names):
            raise SpecError(f'{where}: ideal.{table} states {names}, where it states {ideal[table]!r}')
        for name in names:
            if name != 'shape':
                _number(ideal[table][name], where, f'ideal.{table}.{name}')
    if ideal['ridge']['shape'] not in SHAPES:
        raise SpecError(f'{where}: ideal.ridge.shape is one of {SHAPES}, where it is {ideal["ridge"]["shape"]!r}')
    keep = s.get('keep_restarts')
    if keep is not None and (isinstance(keep, bool) or not isinstance(keep, int) or keep < 0):
        raise SpecError(f'{where}: keep_restarts counts the newest restart sets a run keeps, 0 for every one, where it '
                        f'is {keep!r}')
    return s


def scaled_values(ideal: dict, factor: float) -> dict:
    """The case's values as CM1 takes them: lengths and times of `ideal` times `factor`, rates over it, the wind and
    the temperature kept."""
    out = {name: ideal[table][name] * factor for table, name in LENGTHS + TIMES}
    out.update({name: ideal[table][name] / factor for table, name in RATES})
    out.update({name: float(ideal[table][name]) for table, name in KEPT})
    return out


def numbers(scaled: dict, nx: int, gravity_m_s2: float) -> dict:
    """The case's numbers without dimension, which a twin shares, and the lengths they follow from."""
    u, n = scaled['wind_m_s'], scaled['stability_per_s']
    h, a = scaled['height_m'], scaled['half_width_m']
    wavelength = 2.0 * math.pi * u / n
    scale_height = CM1_RD * scaled['surface_temperature_k'] / gravity_m_s2
    return dict(n_h_over_u=n * h / u, n_a_over_u=n * a / u, slope_h_over_a=h / a,
                vertical_wavelength_m=wavelength, scale_height_m=scale_height,
                wavelength_over_scale_height=wavelength / scale_height, height_over_scale_height=h / scale_height,
                levels_per_wavelength=wavelength / scaled['level_m'], columns_per_half_width=a / scaled['column_m'],
                levels_under_crest=h / scaled['level_m'],
                half_domain_over_half_width=0.5 * nx * scaled['column_m'] / a,
                damping_base_over_wavelength=(scaled['damping_base_m'] - h) / wavelength,
                damping_depth_over_wavelength=(scaled['top_m'] - scaled['damping_base_m']) / wavelength,
                advective_times=scaled['length_s'] * u / a,
                isothermal_stability_per_s=gravity_m_s2 / math.sqrt(CM1_CP * scaled['surface_temperature_k']),
                damping_time_over_buoyancy_period=n / (2.0 * math.pi * scaled['damping_rate_per_s']))


def values(library: Library, study_id: str, name: str) -> dict:
    """Everything a ridge case's key and files follow from: the resolved item, its world and scenario, its gravity,
    its values scaled to that gravity, its grid, its numbers without dimension, its build's macros and its read set."""
    study = library.study(study_id)
    if name not in study.crm:
        raise SpecError(f'{study_id}: holds no CM1 case {name!r}')
    item = study.crm[name]
    s = checked_settings(item)
    where = f'{study_id}:{name}'
    world, scenario = library.world(study.scenario['world']), study.scenario
    ideal = s['ideal']
    world_g = derive.gravity(world)
    g = world_g if ideal['gravity_m_s2'] == 'world' else float(ideal['gravity_m_s2'])
    factor = 1.0 if ideal['gravity_m_s2'] == 'world' else world_g / g
    scaled = scaled_values(ideal, factor)
    nx = s['columns']['nx']
    levels = ideal['grid']['top_m'] / ideal['grid']['level_m']
    if abs(levels - round(levels)) > 1e-9 or round(levels) < 8:
        raise SpecError(f'{where}: the top at {ideal["grid"]["top_m"]} m holds no whole number of levels of '
                        f'{ideal["grid"]["level_m"]} m, 8 or more')
    nz = int(round(levels))
    found = numbers(scaled, nx, g)
    if found['half_domain_over_half_width'] < EDGE_HALF_WIDTHS:
        raise SpecError(f'{where}: the ridge\'s centre stands {found["half_domain_over_half_width"]:.1f} half-widths '
                        f'from the open boundaries, where the ground there falls below a hundredth of the crest from '
                        f'{EDGE_HALF_WIDTHS:g}')
    if found['damping_base_over_wavelength'] < 1.0 or found['damping_depth_over_wavelength'] < 1.0:
        raise SpecError(f'{where}: the Rayleigh layer begins {found["damping_base_over_wavelength"]:.2f} vertical '
                        f'wavelengths (2 pi U / N = {found["vertical_wavelength_m"]:.0f} m) above the crest and is '
                        f'{found["damping_depth_over_wavelength"]:.2f} deep, where each is one or more')
    run = dict(length_s=scaled['length_s'], segment_s=scaled['segment_s'], restart_s=scaled['restart_s'],
               output_s=scaled['output_s'], diagnostics_s=scaled['output_s'], stats_s=scaled['stats_s'])
    cm1.check_intervals(run, where)
    step = scaled['time_step_s']
    for label in ('restart_s', 'output_s', 'stats_s'):
        if not cm1._divides(step, run[label]):
            raise SpecError(f'{where}: ideal.run.{label} holds no whole number of time steps of '
                            f'{ideal["grid"]["time_step_s"]} s, which a fixed step needs')
    if not cm1._divides(run['restart_s'], run['length_s']):
        raise SpecError(f'{where}: the run of {ideal["run"]["length_s"]} s holds no whole number of restart '
                        f'intervals of {ideal["run"]["restart_s"]} s')
    fractions = derive.mole_fractions(scenario)
    build_gravity = g if s['world_constants'] == 'build' else derive.CM1_EARTH_G
    macros = cm1_builds.world_macros(g, fractions['CO2'], fractions['O2']) if s['world_constants'] == 'build' else {}
    pressure = float(scenario['air']['surface_pressure_pa'])
    read_set = dict(gravity_m_s2=g, world_gravity_m_s2=world_g, factor=factor, mole_fractions=fractions,
                    surface_pressure_pa=pressure, scaled=scaled, columns=dict(s['columns']), nz=nz,
                    turbulence=ideal['turbulence'], shape=ideal['ridge']['shape'],
                    world_constants=s['world_constants'])
    return dict(study=study, item=item, settings=s, where=where, world=world, scenario=scenario, gravity_m_s2=g,
                world_gravity_m_s2=world_g, factor=factor, scaled=scaled, numbers=found, fractions=fractions,
                surface_pressure_pa=pressure, nz=nz, zw=[k * scaled['level_m'] for k in range(nz + 1)],
                length_s=run['length_s'], restart_s=run['restart_s'], run=run, solar_days=None, macros=macros,
                build_gravity_m_s2=build_gravity, read_set=read_set)


def column_centres_m(nx: int, column_m: float) -> np.ndarray:
    """x at CM1's scalar points with the origin at the domain's centre (iorigin = 2)."""
    return (np.arange(nx) + 0.5 - 0.5 * nx) * column_m


def terrain_m(v: dict) -> np.ndarray:
    """The ground's height at each column, as four-byte reals: h / (1 + (x/a)^2) about the domain's centre."""
    x = column_centres_m(v['settings']['columns']['nx'], v['scaled']['column_m'])
    return (v['scaled']['height_m'] / (1.0 + (x / v['scaled']['half_width_m']) ** 2)).astype('<f4')


def theta_k(v: dict, z) -> np.ndarray:
    """The base state's potential temperature at heights z: theta at the ground times exp(N^2 z / g)."""
    ground = v['scaled']['surface_temperature_k'] * (P00 / v['surface_pressure_pa']) ** (CM1_RD / CM1_CP)
    return ground * np.exp(v['scaled']['stability_per_s'] ** 2 * np.asarray(z, float) / v['gravity_m_s2'])


def sounding(v: dict) -> str:
    """input_sounding (isnd = 7): the ground's pressure (hPa), potential temperature (K) and vapour (g/kg), then the
    height (m), potential temperature, vapour and wind (m/s) every half level to above the top, between which CM1
    interpolates linearly to each column's levels."""
    z = 0.5 * v['scaled']['level_m'] * np.arange(1, 2 * v['nz'] + 3)
    rows = [f"{v['surface_pressure_pa'] / 100.0:.6f} {float(theta_k(v, 0.0)):.6f} 0.0"]
    rows += [f"{zj:.9g} {th:.6f} 0.0 {v['scaled']['wind_m_s']:.9g} 0.0" for zj, th in zip(z, theta_k(v, z))]
    return '\n'.join(rows) + '\n'


def namelist_entries(v: dict) -> dict:
    """The case's entries by section, on CM1's mountain-wave namelist."""
    s, scaled = v['settings'], v['scaled']
    param3 = dict(rdalpha=scaled['damping_rate_per_s'], zd=scaled['damping_base_m'])
    if s['world_constants'] == 'namelist':
        param3.update(world_g=v['gravity_m_s2'], world_co2=v['fractions']['CO2'], world_o2=v['fractions']['O2'])
    return dict(
        param0=dict(nx=s['columns']['nx'], ny=1, nz=v['nz'], timeformat=1, timestats=1, terrain_flag=True),
        param1=dict(dx=scaled['column_m'], dy=scaled['column_m'], dz=scaled['level_m'], dtl=scaled['time_step_s'],
                    timax=v['length_s'], run_time=-999.9, tapfrq=scaled['output_s'], rstfrq=scaled['restart_s'],
                    statfrq=scaled['stats_s'], prclfrq=1.0e9),
        param2=dict(**TURBULENCE[s['ideal']['turbulence']], testcase=0, adapt_dt=0, irst=0, rstnum=1, iconly=0,
                    imoist=0, ipbl=0, bcturbs=1, horizturb=0, irdamp=1, hrdamp=0, psolver=3, icor=0, betaplane=0,
                    lspgrad=0, wbc=2, ebc=2, sbc=1, nbc=1, bbc=1, tbc=1, irbc=4, roflux=0, nudgeobc=0, isnd=7,
                    iwnd=0, itern=4, iinit=0, irandp=0, ibalance=0, iorigin=2, axisymm=0, imove=0, iptra=0, iprcl=0),
        param3=param3,
        param6=dict(stretch_z=0, ztop=scaled['top_m']),
        param9=dict(OUTPUT),
        param11=dict(radopt=0),
        param12=dict(isfcflx=0, sfcmodel=0, oceanmodel=0, initsfc=1, ramp_sgs=0),   # the closure acts from the first
                                                        # step: CM1's sample ramps it up over 1,800 s on every world
        param14=dict(dodomaindiag=False),
        param16=dict(restart_format=1, restart_filetype=2, restart_reset_frqtim=True))


def context(v: dict) -> dict:
    """What the registry tests for the case: its gravity, its build's compiled gravity against it, the height of its
    Rayleigh layer's base above the crest, its scenario's majority gas, share of nitrogen and oxygen and
    condensable, the world, the scenario and the case's resolved settings."""
    q = dict(gravity_m_s2=v['gravity_m_s2'],
             cm1_build_gravity_departure=abs(v['build_gravity_m_s2'] - v['gravity_m_s2']) / v['gravity_m_s2'],
             cm1_damping_clearance_m=v['scaled']['damping_base_m'] - v['scaled']['height_m'],
             air_majority_gas=derive.majority_gas(v['scenario']), air_n2_o2_share=derive.n2_o2_share(v['scenario']),
             air_condensable=derive.condensable(v['scenario']))
    return dict(q=q, world=copy.deepcopy(v['world']), scenario=copy.deepcopy(v['scenario']),
                settings=copy.deepcopy(v['settings']))


def case_key(library: Library, study_id: str, name: str, *, store: Path | None = None) -> dict:
    """The case's key and the inputs it hashes: its producer, its build's key, its settings' hash, its read set and
    the environment's class."""
    v = values(library, study_id, name)
    build_inputs, _ = cm1_builds.gather(v['settings'], macros=v['macros'])
    inputs = dict(producer=stages.producer(PRODUCER), build=cm1_builds.key(build_inputs),
                  settings=v['item'].settings_hash, read_set=v['read_set'], environment=stages.environment_class())
    return dict(key=stages.key(inputs), inputs=inputs, values=v, build_inputs=build_inputs)


def assess(library: Library, study_id: str, name: str, *, store: Path | None = None, overrides: dict | None = None,
           registry_entries: list | None = None) -> dict:
    """A case's key and the registry's checks on its context, before anything is written."""
    keyed = case_key(library, study_id, name, store=store)
    ctx = context(keyed['values'])
    entries = registry_entries if registry_entries is not None else library.registry()
    return dict(keyed=keyed, context=ctx, checks=registry.evaluate(entries, 'cm1', ctx, overrides))


def estimate(v: dict) -> dict:
    """A ridge case's steps and cells and its wall time (hours) at RATE."""
    steps = int(round(v['length_s'] / v['scaled']['time_step_s']))
    cells = v['settings']['columns']['nx'] * v['nz']
    return dict(steps=steps, cells=cells, cell_steps=steps * cells,
                hours=steps * cells * RATE['seconds_per_cell_step'] / 3600.0, basis=RATE['basis'])


def write_case(library: Library, study_id: str, name: str, *, store: Path, overrides: dict | None = None,
               registry_entries: list | None = None) -> Path:
    """The case's folder in the store, written where the store lacks it, and named in the index. Refused where the
    registry stops it without an override (registry.Refused)."""
    store = Path(store)
    a = assess(library, study_id, name, store=store, overrides=overrides, registry_entries=registry_entries)
    keyed, v, ctx = a['keyed'], a['keyed']['values'], a['context']
    k = keyed['key']
    target = store / 'cases' / f'cm1-{k[:16]}'
    if (target / 'case.json').is_file():
        cm1.checked(target, k)
        stages.name_link(store, study_id, name, target)
        return target
    checks = registry.require(a['checks'], v['where'])
    s, scaled = v['settings'], v['scaled']
    entries_ = namelist_entries(v)
    ground = terrain_m(v)
    texts = {'namelist.template': cm1.set_entries(cm1.template(member=TEMPLATE), entries_),
             'input_sounding': sounding(v), TERRAIN: ground.tobytes()}
    record = dict(
        study=study_id, case=name, kind=KIND, settings=s, settings_hash=v['item'].settings_hash, delta=v['item'].delta,
        world=v['world']['id'], scenario=v['scenario']['id'],
        build=dict(key=keyed['inputs']['build'], world_constants=s['world_constants'], macros=v['macros'],
                   compiled_gravity_m_s2=v['build_gravity_m_s2']),
        values=dict(gravity_m_s2=v['gravity_m_s2'], world_gravity_m_s2=v['world_gravity_m_s2'], factor=v['factor'],
                    rule='lengths and times of `ideal` times the factor g_world / g, rates over it, the wind, the '
                         'temperature and the surface pressure kept',
                    scaled=scaled, numbers=v['numbers'], surface_pressure_pa=v['surface_pressure_pa'],
                    surface_pressure_source="the scenario's air.surface_pressure_pa",
                    theta_ground_k=float(theta_k(v, 0.0)), gas_constant_j_kg_k=CM1_RD, heat_capacity_j_kg_k=CM1_CP),
        grid=dict(nx=s['columns']['nx'], ny=1, nz=v['nz'], dx_m=scaled['column_m'], dz_m=scaled['level_m'],
                  ztop_m=scaled['top_m'], zw_m=v['zw']),
        terrain=dict(file=TERRAIN, form='nx four-byte reals, little-endian, the height (m) at each column from west '
                                        'to east, as init_terrain.F reads them for itern = 4',
                     shape=s['ideal']['ridge']['shape'], crest_m=float(ground.max()),
                     edge_m=float(ground[0]), columns=int(ground.size)),
        run=dict(length_s=v['length_s'], solar_days=None, restart_s=v['restart_s'], segment_s=v['run']['segment_s'],
                 output_s=v['run']['output_s'], diagnostics_s=v['run']['diagnostics_s'], stats_s=v['run']['stats_s'],
                 read_solar_days=None, keep_restarts=int(s.get('keep_restarts') or 0), windows=None,
                 steps=estimate(v)['steps'], domain_means='none: the case writes fields and statistics alone, and '
                                                          'diagnostics_s repeats output_s for the wrapper\'s check'),
        namelist=entries_)
    header = stages.header(cm1.SCHEMA, k, producer_=keyed['inputs']['producer'],
                           inputs=dict(build=keyed['inputs']['build'], settings=keyed['inputs']['settings'],
                                       environment=keyed['inputs']['environment']),
                           read_set=v['read_set'], evidence=EVIDENCE, registry=checks,
                           overrides=dict(overrides or {}), registry_context=ctx)
    cm1._write(target, texts, header, record)
    stages.name_link(store, study_id, name, target)
    return target
