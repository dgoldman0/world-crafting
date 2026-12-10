"""The curved-air ledger as a product of the lab's toolkit: the table of what a world's tall, curved air does to its
sunlight and its infrared against flat columns, which patch 07 of the lab's ExoPlaSim series reads as twilight.dat
(lab/design/curved_air.md; PLAN.md on main, the direction of 10 December 2026).

    PYTHONPATH=lab:python <env>/bin/python -m worldlab.curved_air show moon/open-moon --ts 301
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=6 PYTHONPATH=lab:python \
        <env>/bin/python -m worldlab.curved_air build moon/open-moon --ts 301 --processes 6

A build runs its line optics on `--processes` processes and the sky's solver on $NUMBA_NUM_THREADS threads; the
three variables ahead of it hold each process's linear algebra to one thread, as the lab's jobs do.

The lab makes the table for a world from its own description of it. `plan` reads the world's radius and GM, the
scenario's pressure, CO2 and filter, and the ground temperature a study states for its ledger, and forms the two
things the reference tools compute on: the upper-air cases of the middle atmosphere (python/atmosphere/
middle_atmosphere), one at each stored ground temperature that brackets the ledger's, and the clear column that the
ledger's builder lays between them (python/illumination/surface_light/model.py, python/climate/gcm/twilight.py). A
case that the tools' tree holds under the plan's name, with the plan's planet, pressure, filter and mixing, is read
there; every other case is solved here, on the lab's gas tables (worldlab.gas_tables). `build` solves those cases,
computes the column's line optics, the sky model's multiple scattering and the ledger, and files the result in the
store at products/curved-air/<the key's first 16 hex digits>/, read-only: `ledger.json`, the tool's product; the
solved cases under `upper_air/`; and `record.json`, the product's header, written last, so that a folder holding its
record is complete. `ledger` lays the product on a run's level set and gives the terms the lab's writer takes
(worldlab.exoplasim.Ledger): the curved light by solar elevation, the curved escape by layer with its temperatures,
and the two slant factors, all from the one product.

The key hashes the producer, the reference tools' modules along the chain; the tools' records of their outside
files, which state each file's sha256 and which the build checks the files against; the tree's cases that the plan
reads; the read set, the world's and the scenario's values by name with the cases and their weights; and the
environment's class. It holds no file of the store, so a reader computes it on a machine that holds the code alone
and finds the product by it. This module forms the plan, whose every value stands in the read set, and files what
the tools compute, so it stays out of the key, and the record states its hash beside it (`filed_by`), as the gas
tables' record does. The gas tables the cases were solved on are named in the record by their own key.

What the plan refuses, each with its reason: a star other than the Sun, a filter other than the titania stack and
a world whose name the sky's optics would give unfiltered sunlight, since the tools' sunlight is the Sun's through
that stack, chosen by a column's name; an air whose oxygen or argon departs from the tools' Earth-like recipe; and a
ground temperature beyond the stored temperatures' span. lab/design/curved_air.md states
what each of those needs for another world.
"""
from __future__ import annotations

import argparse
import math
import os
import stat
import sys
import time
from dataclasses import dataclass, replace
from pathlib import Path

from . import derive, stages
from .data import DataError, parse_pin
from .roots import root
from .spec import LAB, Library, SpecError

SCHEMA = 'worldlab.curved-air/1'
STAGE = 'curved-air'
RECORD, LEDGER, UPPER_AIR = 'record.json', 'ledger.json', 'upper_air'
TOOLS = LAB.parent / 'python'
EVIDENCE = ('A runnable calculation on one clear, cloudless, aerosol-free global-mean column over ground of albedo '
            '0.1, without refraction and without empirical check: the upper air of one-dimensional radiative-'
            'convective and photochemical equilibrium at fixed ground temperatures, the line-by-line optics of the '
            'column from 360 nm to 5 um and from 1 to 3000 cm-1, the spherical sky model\'s multiple scattering '
            'below 1250 nm and the direct beam above, and the infrared traced through isothermal shells. It states '
            'nothing measured about the world.')
# The reference tools along the chain, whose bytes set the product.
MODULES = ('climate/gcm/twilight.py', 'climate/gcm/plasim_shortwave.py', 'climate/gcm/levels.py',
           'illumination/sky/solved_optics.py', 'illumination/sky/solved_transport.py', 'illumination/sky/solver.py',
           'illumination/sky/solved_checks.py', 'illumination/sky/solved_sky.py',
           'illumination/sky/solved_reference.py',
           'illumination/sky/colour_matching.py', 'illumination/sky/atmospheres.py',
           'illumination/surface_light/model.py', 'illumination/cloud_light/model.py',
           'atmosphere/middle_atmosphere/run.py', 'atmosphere/middle_atmosphere/equilibrium.py',
           'atmosphere/middle_atmosphere/chemistry.py', 'atmosphere/middle_atmosphere/photolysis.py',
           'atmosphere/radiative_convective/optics.py', 'atmosphere/radiative_convective/spectroscopy.py',
           'atmosphere/radiative_convective/shortwave.py', 'atmosphere/radiative_convective/longwave.py',
           'atmosphere/radiative_convective/ck.py', 'atmosphere/radiative_convective/climate.py',
           'atmosphere/radiative_convective/thermodynamics.py', 'atmosphere/radiative_convective/gas_tables.py',
           'shared/constants.py', 'shared/external_inputs.py')
# Their records of the outside files they read, and the products in the tree that the chain reads whole.
RECORDS = ('atmosphere/radiative_convective/inputs.json', 'atmosphere/middle_atmosphere/inputs.json',
           'atmosphere/middle_atmosphere/results/middle_atmosphere.json', 'shared/constants.json',
           'protection/spectra/shield_transmission.json', 'protection/transmission/results/uv_transmission.json')
EARTH_GRAVITY = 9.80665                        # m/s2, the standard value the mixing's scale is formed against
STORED_STEP_K, STORED_AT_K = 10.0, 288.0       # the cases' ground temperatures: 288 K and every 10 K from it
STORED_SPAN_K = (268.0, 308.0)                 # the span the middle atmosphere's cases were solved over in Terluna
SUN, FILTER = 'sun', 'titania_stack'           # the tools' sunlight (surface_light/model.py, SUNLIGHTS['design'])
MOON_PREFIX = 'moon'                           # the column names to which the sky's fine optics give that sunlight
AIR_TOLERANCE = 1.0e-4                         # mole fraction: the scenario's dry air against the tools' recipe
TOOLS_CO2_PPM = 400.0                          # the CO2 of the tools' own columns and cases, whose names state none
CASE_FIELDS = ('planet', 'dry_pressure_pa', 'shield', 'n2o_ppb', 'kzz_scale', 'surface_temperature_k')
MINUTES = ('by the build of the Open Moon\'s on 10 December 2026 on six threads, 92 s for each upper-air case, '
           '52 s for the optics, 854 s for the sky\'s scattering and 120 s for the ledger '
           '(lab/validation/curved_air_table.json, costs)')


@dataclass(frozen=True)
class Plan:
    """What a ledger is computed on: the lab's world and scenario by name, the ground temperature, the builder's
    column, and the upper-air cases with their weights, each read in the tools' tree or solved by the lab."""
    world: str
    scenario: str
    ts_k: float
    column: object                             # illumination.surface_light.model.Column
    cases: tuple                               # (equilibrium.Case, weight, 'tree' | 'solve')

    @property
    def to_solve(self) -> tuple:
        return tuple(case for case, _, where in self.cases if where == 'solve')


def _tools():
    """The reference tools the plan forms its column and cases with. They load with the first call, since they read
    the tools' constants and the middle atmosphere's results."""
    from atmosphere.middle_atmosphere import equilibrium as eq
    from atmosphere.radiative_convective import thermodynamics as th
    from illumination.surface_light import model as surface
    return eq, th, surface


def mixing_scale(gravity_m_s2: float) -> float:
    """The factor on Earth's eddy diffusion in a world's upper air: (g_Earth / g)^2, the same mixing time per scale
    height, to two significant figures, the precision of that argument. The Moon's is 36, the value of the cases
    the tools' tree holds."""
    scale = (EARTH_GRAVITY / gravity_m_s2) ** 2
    return float(f'{scale:.2g}')


def stored_temperatures(ts_k: float) -> tuple:
    """The stored ground temperatures that bracket a ledger's, with their weights, linear in temperature: one where
    the ledger's temperature is a stored one."""
    lo = STORED_AT_K + STORED_STEP_K * math.floor((ts_k - STORED_AT_K) / STORED_STEP_K + 1e-9)
    w = (ts_k - lo) / STORED_STEP_K
    if abs(w) < 1e-9:
        return ((lo, 1.0),)
    return ((lo, 1.0 - w), (lo + STORED_STEP_K, w))


def plan(world: dict, scenario: dict, ts_k: float | None = None) -> Plan:
    """The plan of a scenario's ledger at a ground temperature, the scenario's reference temperature where none is
    given. Refused with its reason where the tools' sunlight or air differs from the scenario's."""
    eq, th, surface = _tools()
    where = scenario['id']
    ts_k = float(derive.reference_temperature_k(scenario) if ts_k is None else ts_k)
    if not STORED_SPAN_K[0] <= ts_k <= STORED_SPAN_K[1]:
        raise SpecError(f'{where}: a ledger at {ts_k:g} K lies beyond the upper-air cases\' span of '
                        f'{STORED_SPAN_K[0]:g} to {STORED_SPAN_K[1]:g} K, the range the solver was run over')
    if world.get('star', {}).get('id') != SUN:
        raise SpecError(f'{world["id"]}: the ledger\'s sunlight is the Sun\'s, where the world\'s star is '
                        f'{world.get("star", {}).get("id")!r} (lab/design/curved_air.md, "Another world")')
    pin = scenario.get('sunlight', {}).get('filter')
    shield = parse_pin(pin).entry if isinstance(pin, str) and pin not in ('none', 'unchosen') else 'none'
    if shield != FILTER:
        raise SpecError(f'{where}: the ledger\'s sunlight passes the titania stack, where the scenario\'s filter is '
                        f'{pin!r} (lab/design/curved_air.md, "Another world")')
    if not world['id'].startswith(MOON_PREFIX):
        raise SpecError(f'{world["id"]}: the sky model\'s fine optics give the stack\'s sunlight to a column whose '
                        f'name starts with {MOON_PREFIX!r} and unfiltered sunlight to every other (solved_optics.py, '
                        'fine_optics), so a world of another name waits for the sunlight as an input of the tools')
    air = scenario['air']
    fractions = derive.mole_fractions(scenario)
    pressure, co2 = float(air['surface_pressure_pa']), float(air['co2_ppm'])
    recipe = th.earthlike_air(pressure, co2).fractions
    apart = {gas: fractions[gas] - recipe[gas] for gas in recipe if abs(fractions[gas] - recipe[gas]) > AIR_TOLERANCE}
    if apart:
        raise SpecError(f'{where}: the tools build air of Earth\'s oxygen pressure and argon share, from which the '
                        f'scenario\'s mole fractions stand off by {apart}')
    body = th.Planet(world['id'], float(world['body']['radius_m']), float(world['body']['gm_m3_s2']))
    base = f'{world["id"]}_{pressure / 101325.0:.1f}atm' + ('' if co2 == TOOLS_CO2_PPM else f'_co2_{co2:g}')
    kzz = mixing_scale(body.surface_gravity)
    day = derive.solar_day_days(world)
    cases = []
    for stored_k, weight in stored_temperatures(ts_k):
        name = f'{base}_{shield}' + ('' if stored_k == STORED_AT_K else f'_ts{stored_k:g}')
        case = eq.Case(name, body, pressure, shield=shield, co2_ppm=co2, surface_temperature_k=stored_k,
                       kzz_scale=kzz, **({} if day is None else dict(day_days=float(day))))
        cases.append((case, float(weight), 'tree' if _tree_holds(case, surface) else 'solve'))
    column = surface.Column(f'{base}_ts{ts_k:g}', body, pressure, ts_k,
                            tuple((case.name, weight) for case, weight, _ in cases), co2_ppm=co2)
    return Plan(world['id'], where, ts_k, column, tuple(cases))


def _tree_holds(case, surface) -> bool:
    """Whether the tools' tree holds the case under its name. The tree's cases were solved from the runner's own
    definitions (middle_atmosphere/run.py, cases), so the plan reads one only where its case equals that
    definition in every field, the planet's radius and GM and the CO2 among them, and the case's summary states
    the same planet, pressure, filter, mixing and ground temperature. A case of the tree's name that differs is
    refused, since the name would then read two airs."""
    if not surface.in_the_tree(case.name):
        return False
    from atmosphere.middle_atmosphere import run as runner
    defined = runner.cases().get(case.name)
    summary = stages.read_json(surface.MIDDLE / 'cases' / f'{case.name}.json')
    mine = dict(planet=case.planet.name, dry_pressure_pa=case.dry_pressure_pa, shield=case.shield,
                n2o_ppb=case.n2o_ppb, kzz_scale=case.kzz_scale, surface_temperature_k=case.surface_temperature_k)
    apart = {k: (summary.get(k), mine[k]) for k in CASE_FIELDS if summary.get(k) != mine[k]}
    if defined != case or apart:
        raise SpecError(f'{case.name}: the tree holds a case of that name solved from another definition '
                        f'({apart or defined}), where the plan\'s is {case}')
    return True


def read_set(p: Plan) -> dict:
    """The values the product takes from the world, the scenario and the study, by name."""
    column = p.column
    return dict(world=p.world, scenario=p.scenario, ground_temperature_k=p.ts_k,
                planet=dict(radius_m=column.planet.radius_m, gm_m3_s2=column.planet.gm_m3_s2),
                air=dict(dry_pressure_pa=column.dry_pressure_pa, co2_ppm=column.co2_ppm),
                column=column.name,
                upper_air=[dict(case=case.name, weight=weight, source=where, shield=case.shield,
                                kzz_scale=case.kzz_scale, n2o_ppb=case.n2o_ppb, h2_ppm=case.h2_ppm,
                                surface_temperature_k=case.surface_temperature_k,
                                surface_albedo=case.surface_albedo, day_days=case.day_days,
                                top_pressure_pa=case.top_pressure_pa, layers=case.layers)
                           for case, weight, where in p.cases])


def gather(p: Plan) -> dict:
    """What the product's key hashes. Every file is one the repository holds."""
    _, _, surface = _tools()
    held = [surface.MIDDLE / folder / f'{case.name}.{ext}' for case, _, where in p.cases if where == 'tree'
            for folder, ext in (('profiles', 'csv'), ('cases', 'json'))]
    return dict(schema=SCHEMA,
                producer=stages.producer([TOOLS / m for m in MODULES]),
                inputs=stages.producer([*(TOOLS / r for r in RECORDS), *held]),
                read_set=read_set(p), environment=stages.environment_class())


def key(p: Plan) -> str:
    return stages.key(gather(p))


def folder(store: Path, k: str) -> Path:
    return Path(store) / 'products' / STAGE / k[:16]


def cache(store: Path) -> Path:
    """The folder of the ledger's caches in the store: a column's optics by key and the sky's batches."""
    return Path(store) / 'caches' / STAGE


def checked(target: Path, k: str | None = None) -> Path:
    """A product found in the store, once its record names the key and each file it names holds its sha256."""
    target = Path(target)
    path = target / RECORD
    if not path.is_file():
        raise DataError(f'{target}: no record of a curved-air ledger')
    record = stages.read_json(path)
    if record.get('schema') != SCHEMA:
        raise DataError(f'{target}: its record is of schema {record.get("schema")!r}, where this code reads '
                        f'{SCHEMA!r}')
    if k is not None and record.get('key') != k:
        raise DataError(f'{target}: its record names key {record.get("key")}, where its inputs give {k}')
    for name, stated in record['files'].items():
        file = target / name
        if not file.is_file() or stages.sha256_file(file) != stated['sha256']:
            raise DataError(f'{target}: {name} is absent or differs from its record')
    return target


def find(store: Path, world: dict, scenario: dict, ts_k: float | None = None) -> Path:
    """The folder of the product that this code, these records and this plan give. A product the store lacks is
    refused with the command that builds it."""
    p = plan(world, scenario, ts_k)
    k = key(p)
    target = folder(store, k)
    if not (target / RECORD).is_file():
        raise DataError(f'the store holds no curved-air ledger under the key {k[:16]} that this code gives for '
                        f'{p.scenario} at {p.ts_k:g} K ({target}); `python -m worldlab.curved_air build {p.scenario} '
                        f'--ts {p.ts_k:g}` computes it, {MINUTES}')
    return checked(target, k)


def ledger(store: Path, world: dict, scenario: dict, run: dict, *, slant_ts_k: float | None,
           ts_k: float | None = None, mode: str = 'full'):
    """The curved air's terms for a run of the scenario, as the lab's writer takes them (exoplasim.Ledger): the
    store's product laid on the run's level set (twilight.levels_ledger), its terms in `mode` (twilight.table_terms;
    'full' holds the shells' widening in each layer's sunlight and escape), and the two slant factors, for the
    water's path and for well-mixed gases. A caller states whose slant factors the run takes, since a run's
    shortwave calibration is fitted with the factors of one column and holds for those: `slant_ts_k` names that
    column's ground temperature (slant_factors), or None for the product's own column. The Open Moon's shortwave
    calibration was fitted with the factors of the column at 294.9 K, so a caller forming its cases names 294.9
    while the table stands at 301.0 K."""
    from climate.gcm import twilight as tw
    from . import exoplasim as ex
    level_set = derive.levels(run, world, scenario)
    target = find(store, world, scenario, ts_k)
    laid = tw.levels_ledger(target / LEDGER, level_set['half_levels'], f'{level_set["count"]}-levels')
    if slant_ts_k is None:
        product = stages.read_json(target / LEDGER)
        slants = {name: tuple(float(product[block][k]) for k in 'abc')
                  for name, block in (('slant', 'magnification'), ('slant_air', 'magnification_air'))}
    else:
        slants = slant_factors(store, world, scenario, slant_ts_k)
    return ex.Ledger(**tw.table_terms(laid, mode), **slants)


def slant_factors(store: Path | None, world: dict, scenario: dict, ts_k: float | None = None) -> dict:
    """The two slant factors of a scenario's column at a ground temperature, each as (a, b, c) of
    (mu + a) / (mu^2 + b mu + c): `slant` along the water's path and `slant_air` for well-mixed gases, formed as
    the ledger forms them (twilight.magnification) from the column's water and air by height, and stated to six
    figures as a ledger's product states them. They take the column alone, with no line optics, so a column whose
    cases the tools' tree holds needs no product; a column on a case the lab solved reads that case from its
    product in `store`."""
    import numpy as np
    from climate.gcm import twilight as tw
    _, _, surface = _tools()
    p = plan(world, scenario, ts_k)
    if p.to_solve:
        if store is None:
            raise DataError(f'the column of {p.scenario} at {p.ts_k:g} K stands on a case the lab solves, which its '
                            'product in the store holds, and the store is unset')
        register(p, find(store, world, scenario, p.ts_k) / UPPER_AIR)
    col, air, _, _ = surface.build(p.column)
    edges = p.column.planet.radius_m + np.asarray(col['z_m'], float)
    mass = col['layer_mass_kg_m2']
    water = mass * tw.water_fraction(col['layer_x_h2o'], air.molar_mass)
    dz = np.diff(edges)
    return {name: tuple(tw.rounded(tw.magnification(edges, density / dz))[k] for k in 'abc')
            for name, density in (('slant', water), ('slant_air', mass))}


# Two tables set beside each other, by the rules of lab/validation/curved_air_table_rules.json (`compared`,
# `tolerances`): the bounds T1 to T9 of the table and C1 to C4 of an upper-air case, as numbers.
TOLERANCES = dict(escape_term_w_m2=0.02, escape_sum_w_m2=0.02, sunlight_term_w_m2=0.02, sunlight_sum_w_m2=0.02,
                  net_w_m2=0.02, shape_share=0.005, temperature_k=0.2, slant_share=0.01, covered_share=0.001,
                  case_temperature_k=0.2, case_tropopause_share=0.01, case_tropopause_k=0.2, case_water_share=0.05,
                  case_flux_w_m2=0.05)
SLANT_MU = (0.0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0)


def slant_factor(coefficients, mu):
    """(mu + a) / (mu^2 + b mu + c), the slant factor patch 07 forms from a ledger's three coefficients."""
    a, b, c = coefficients
    return (mu + a) / (mu * mu + b * mu + c)


def table_differences(mine: Path, theirs: Path, half_levels, *, mode: str = 'full') -> dict:
    """Two ledgers' tables on one level set, term by term, `mine` less `theirs`: each ledger's product laid on
    `half_levels` and read in `mode`. The sunlight's terms as global means, W/m2, at the sunlight `theirs` covers;
    the escape as patch 07 would apply `mine` at the temperatures `theirs` is stated at; their net; each sunlight
    term's largest difference over the elevations as a share of its largest value; the stated temperatures; the
    slant factors at SLANT_MU; the two covered sunlights; and the sha256 of twilight.dat as the lab's writer forms
    it from each. `within` holds each tolerance of TOLERANCES that the table meets."""
    import hashlib
    import numpy as np
    from climate.gcm import twilight as tw
    from . import exoplasim as ex
    sides = {}
    for name, path in (('mine', Path(mine)), ('theirs', Path(theirs))):
        product = stages.read_json(path)
        terms = tw.table_terms(tw.levels_ledger(path, half_levels, 'compared'), mode)
        slants = {kind: tuple(float(product[block][k]) for k in 'abc')
                  for kind, block in (('slant', 'magnification'), ('slant_air', 'magnification_air'))}
        text = ex.twilight_table(ex.Ledger(**terms, **slants), len(terms['layers']))
        sides[name] = dict(terms=terms, slants=slants, covered=float(product['sunlight']['covered_w_m2']),
                           sha256=hashlib.sha256(text.encode()).hexdigest(), ledger_sha256=stages.sha256_file(path),
                           channels={k: product['channels'][k] for k in ('count', 'solved', 'batches')},
                           continued=len(product['channels'].get('continued_orders', [])))
    a, b = sides['mine'], sides['theirs']
    if a['terms']['elevation_deg'] != b['terms']['elevation_deg']:
        raise DataError('the two tables stand on other solar elevations, so their terms are read apart')
    grid = np.radians(a['terms']['elevation_deg'])
    sun = b['covered']
    fields = lambda t: np.vstack([t['ground'], *t['layers']])                 # the ground, then the layers, top first
    fa, fb = fields(a['terms']), fields(b['terms'])
    mean = lambda f: sun / 4.0 * tw.sphere_share(f.T, grid)
    ga, gb = mean(fa), mean(fb)
    shape = np.abs(fa - fb).max(1) / np.abs(fb).max(1)
    la, lb = np.array(a['terms']['escape_w_m2']), np.array(b['terms']['escape_w_m2'])
    ta, tb = np.array(a['terms']['escape_temperature_k']), np.array(b['terms']['escape_temperature_k'])
    applied = la * (tb / ta) ** 4 - lb
    mu = np.array(SLANT_MU)
    slant = {kind: dict(mine=list(slant_factor(a['slants'][kind], mu)),
                        theirs=list(slant_factor(b['slants'][kind], mu)),
                        coefficients=dict(mine=list(a['slants'][kind]), theirs=list(b['slants'][kind])))
             for kind in ('slant', 'slant_air')}
    for kind in slant:
        slant[kind]['relative'] = list(np.array(slant[kind]['mine']) / np.array(slant[kind]['theirs']) - 1.0)
    out = dict(
        mode=mode, half_levels=[float(x) for x in half_levels], elevations=len(grid), sunlight_at_the_beam_w_m2=sun,
        rows=['ground', *(f'layer {k + 1}' for k in range(len(a['terms']['layers'])))],
        sunlight=dict(mine_w_m2=list(ga), theirs_w_m2=list(gb), difference_w_m2=list(ga - gb),
                      sum=dict(mine=float(ga.sum()), theirs=float(gb.sum()), difference=float((ga - gb).sum())),
                      shape_share=list(shape)),
        escape=dict(rows=[*(f'layer {k + 1}' for k in range(la.size - 1)), 'ground'],
                    mine_w_m2=list(la), theirs_w_m2=list(lb), plain_difference_w_m2=list(la - lb),
                    mine_k=list(ta), theirs_k=list(tb), temperature_difference_k=list(ta - tb),
                    as_applied_w_m2=list(applied),
                    sum=dict(mine=float(la.sum()), theirs=float(lb.sum()), as_applied=float(applied.sum()))),
        net_w_m2=float((ga - gb).sum() - applied.sum()),
        slant=slant,
        covered_sunlight_w_m2=dict(mine=a['covered'], theirs=b['covered'], relative=a['covered'] / b['covered'] - 1.0),
        channels=dict(mine=dict(a['channels'], continued=a['continued']),
                      theirs=dict(b['channels'], continued=b['continued'])),
        twilight_dat_sha256=dict(mine=a['sha256'], theirs=b['sha256']),
        ledger_sha256=dict(mine=a['ledger_sha256'], theirs=b['ledger_sha256']))
    t = TOLERANCES
    largest = lambda x: float(np.abs(np.asarray(x, float)).max())
    out['largest'] = dict(
        escape_term_w_m2=largest(applied), escape_sum_w_m2=abs(float(applied.sum())),
        sunlight_term_w_m2=largest(ga - gb), sunlight_sum_w_m2=abs(float((ga - gb).sum())),
        net_w_m2=abs(out['net_w_m2']), shape_share=largest(shape), temperature_k=largest(ta - tb),
        slant_share=max(largest(slant[kind]['relative']) for kind in slant),
        covered_share=abs(out['covered_sunlight_w_m2']['relative']))
    out['within'] = {name: bool(value <= t[name]) for name, value in out['largest'].items()}
    return out


def case_differences(mine: Path, theirs: Path, name: str, their_name: str | None = None) -> dict:
    """Two solves of an upper-air case, `mine` less `theirs`, each a folder that holds `profiles/<name>.csv` and
    `cases/<name>.json`: the temperature at each level above the tropopause, the tropopause, the water above it
    and the summary's fluxes, with what TOLERANCES holds of them."""
    import csv
    import numpy as np
    sides = {}
    for side, (root_, case) in (('mine', (Path(mine), name)), ('theirs', (Path(theirs), their_name or name))):
        rows = list(csv.DictReader((root_ / 'profiles' / f'{case}.csv').read_text().splitlines()))
        sides[side] = dict(p=np.array([float(r['p_pa']) for r in rows]), t=np.array([float(r['t_k']) for r in rows]),
                           summary=stages.read_json(root_ / 'cases' / f'{case}.json'))
    a, b = sides['mine'], sides['theirs']
    if a['p'].size != b['p'].size or float(np.abs(a['p'] / b['p'] - 1.0).max()) > 1e-3:
        raise DataError('the two cases stand on other levels, so their temperatures are read apart')
    above = b['p'] < b['summary']['tropopause_pa']
    dt = a['t'] - b['t']
    worst = int(np.abs(np.where(above, dt, 0.0)).argmax())
    largest = float(np.abs(dt[above]).max())
    get = lambda key: (float(a['summary'][key]), float(b['summary'][key]))
    out = dict(levels=int(a['p'].size), levels_above_the_tropopause=int(above.sum()),
               temperature=dict(largest_difference_k=largest, at_pa=float(b['p'][worst]) if largest > 0.0 else None,
                                mean_difference_k=float(dt[above].mean()),
                                largest_below_the_tropopause_k=float(np.abs(dt[~above]).max())),
               summary={key: dict(mine=get(key)[0], theirs=get(key)[1], difference=get(key)[0] - get(key)[1])
                        for key in ('tropopause_pa', 'tropopause_k', 'stratospheric_h2o', 'olr', 'asr', 'net_toa',
                                    't_100pa', 't_1pa', 't_top', 'outer_iterations', 'seconds')})
    s, t = out['summary'], TOLERANCES
    out['largest'] = dict(
        case_temperature_k=out['temperature']['largest_difference_k'],
        case_tropopause_share=abs(s['tropopause_pa']['difference'] / s['tropopause_pa']['theirs']),
        case_tropopause_k=abs(s['tropopause_k']['difference']),
        case_water_share=abs(s['stratospheric_h2o']['difference'] / s['stratospheric_h2o']['theirs']),
        case_flux_w_m2=max(abs(s['olr']['difference']), abs(s['asr']['difference'])))
    out['within'] = {key: bool(value <= t[key]) for key, value in out['largest'].items()}
    return out


def register(p: Plan, upper_air: Path) -> None:
    """Names the plan's solved cases to the column builder, from a product's `upper_air` folder, and the column to
    the sky model's register."""
    from climate.gcm import twilight as tw
    _, _, surface = _tools()
    for case in p.to_solve:
        surface.register_stored_case(case.name, upper_air / 'profiles' / f'{case.name}.csv',
                                     upper_air / 'cases' / f'{case.name}.json')
    tw.registered(p.column)


def solve_case(case, out: Path, *, store: Path, processes: int, log=print) -> dict:
    """One upper-air case, solved by the middle atmosphere's solver on the lab's gas tables and written as the
    tools' runner writes a case (run.py): its profile table under `profiles/` and its summary under `cases/`. A case
    already there is kept. A layer beyond the tables' range stops the solve."""
    from atmosphere.middle_atmosphere import equilibrium as eq, fetch_inputs, run as runner
    from atmosphere.radiative_convective import fetch_inputs as line_inputs, gas_tables as gt
    from . import gas_tables
    summary_path = out / 'cases' / f'{case.name}.json'
    if summary_path.is_file() and (out / 'profiles' / f'{case.name}.csv').is_file():
        return stages.read_json(summary_path)
    for restore in (fetch_inputs.restore, line_inputs.restore):
        if restore()['status'] != 'PASS':
            raise DataError('the upper air\'s inputs are absent or changed: the middle atmosphere\'s cross-sections '
                            'and the line model\'s files, each restored and checked by its fetch_inputs')
    tables = gas_tables.find(store, nodes='every')
    eq.SW_CONFIG = replace(eq.optics.SHORTWAVE, processes=processes)
    solver = eq.Solver(tables=gt.load(tables))
    solver.lw = gt.Longwave(solver.lw.tables, beyond='refuse')         # the same tables, each layer held to their range
    for sub in ('profiles', 'cases'):
        (out / sub).mkdir(parents=True, exist_ok=True)
    start = time.time()
    result = solver.solve(case)
    summary = dict(runner.summarise(result, time.time() - start),
                   gas_tables=stages.read_json(tables / gt.RECORD)['key'], co2_ppm=case.co2_ppm)
    runner._write_csv(out / 'profiles' / f'{case.name}.csv', runner.profile_rows(result, solver))
    stages.write_json(summary_path, summary)
    log(f'{case.name}: tropopause {summary["tropopause_k"]:.1f} K at {summary["tropopause_pa"]:.0f} Pa, '
        f'net flux at the top {summary["net_toa"]:.1f} W/m2, {summary["seconds"]:.0f} s')
    return summary


def build(store: Path, world: dict, scenario: dict, ts_k: float | None = None, *, processes: int = 6,
          log=print) -> Path:
    """Compute and file the product, on `processes` processes for the line optics and as many threads for the sky's
    solver. The work stands in a partial folder beside the product's, so that a build stopped midway resumes from
    the cases it holds; the optics and the sky's batches are cached in the store (`cache`), each by its own key, so
    that it resumes from those too. Returns the product's folder."""
    os.environ.setdefault('NUMBA_NUM_THREADS', str(processes))
    from climate.gcm import twilight as tw
    store = Path(store)
    p = plan(world, scenario, ts_k)
    gathered = gather(p)
    k = stages.key(gathered)
    target = folder(store, k)
    if (target / RECORD).is_file():
        register(p, target / UPPER_AIR)
        return checked(target, k)
    partial = target.parent / f'.{target.name}.partial'
    partial.mkdir(parents=True, exist_ok=True)
    os.environ[tw.CACHE_VARIABLE] = str(cache(store))
    tw.PROCESSES = processes
    seconds, start = {}, time.time()

    def lap(name):
        nonlocal start
        seconds[name], start = round(time.time() - start, 1), time.time()

    solved = {case.name: solve_case(case, partial / UPPER_AIR, store=store, processes=processes, log=log)
              for case in p.to_solve}
    lap('upper_air')
    register(p, partial / UPPER_AIR)
    tw.near_infrared_optics(p.column)
    tw.longwave_optics(p.column)
    fine, _ = tw.fine_inputs(p.column)
    channels = tw.channels(fine)
    del fine
    lap('optics')
    tw.sky_batches(channels, solve=True, column=p.column)
    del channels
    lap('sky')
    product = tw.ledger(p.column)
    lap('ledger')
    stages.write_json(partial / LEDGER, product)
    names = [LEDGER, *(f'{UPPER_AIR}/{sub}/{case.name}.{ext}' for case in p.to_solve
                       for sub, ext in (('profiles', 'csv'), ('cases', 'json')))]
    lw = product['longwave']
    record = stages.header(
        SCHEMA, k, producer_=gathered['producer'], inputs=gathered['inputs'], read_set=gathered['read_set'],
        evidence=EVIDENCE, environment_class=gathered['environment'], filed_by=stages.producer([Path(__file__)]),
        files={name: dict(sha256=stages.sha256_file(partial / name), bytes=(partial / name).stat().st_size)
               for name in names},
        upstream=dict(gas_tables=sorted({s['gas_tables'] for s in solved.values()})),
        seconds=dict(seconds, processes=processes),
        solver=_solver_versions(),
        summary=dict(curved_escape_w_m2=lw['cone_w_m2'] + lw['curved_w_m2'],            # the ground's share within
                     outgoing_infrared_w_m2=lw['olr_w_m2'],
                     curved_light_w_m2=product['gcm_term']['global_mean_w_m2'],
                     channels=product['channels']['count'], solved_channels=product['channels']['solved']))
    stages.write_json(partial / RECORD, record)
    for path in sorted(partial.rglob('*'), reverse=True):
        path.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH | (stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH
                                                               if path.is_dir() else 0))
    partial.chmod(stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)
    os.replace(partial, target)
    target.chmod(stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)
    register(p, target / UPPER_AIR)                # the cases' files stand in the product from here on
    return checked(target, k)


def _solver_versions() -> dict:
    """The versions of the sky solver's compiler, which the header's environment leaves out."""
    import llvmlite
    import numba
    return dict(numba=numba.__version__, llvmlite=llvmlite.__version__, threads=numba.get_num_threads())


def show(store: Path | None, world: dict, scenario: dict, ts_k: float | None = None) -> dict:
    """The plan, the key this code gives it, and whether the store holds the product."""
    p = plan(world, scenario, ts_k)
    k = key(p)
    target = folder(store, k) if store is not None else None
    return dict(key=k, scenario=p.scenario, ground_temperature_k=p.ts_k, column=p.column.name,
                cases=[dict(case=case.name, weight=weight, source=where) for case, weight, where in p.cases],
                folder=target, stands=bool(target is not None and (target / RECORD).is_file()), price=MINUTES)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="The curved-air ledger of a scenario, a product of the lab's store.")
    parser.add_argument('task', choices=('show', 'build'))
    parser.add_argument('scenario', help='a scenario of the lab, as moon/open-moon')
    parser.add_argument('--ts', type=float, help="the ledger's ground temperature, K (default: the scenario's "
                                                 'reference temperature)')
    parser.add_argument('--processes', type=int, default=6)
    args = parser.parse_args(argv)
    library = Library()
    scenario = library.scenario(args.scenario)
    world = library.world(scenario['world'])
    store = root('store', allow_empty=True)
    try:
        if args.task == 'build':
            if store is None:
                raise DataError('the store is unset (lab/local.example.toml)')
            print(build(store, world, scenario, args.ts, processes=args.processes))
            return 0
        for name, value in show(store, world, scenario, args.ts).items():
            print(f'{name}: {value}')
    except (DataError, SpecError) as error:
        print(f'refused: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
