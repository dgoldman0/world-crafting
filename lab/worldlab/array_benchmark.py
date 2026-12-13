"""Terluna's fixed-case benchmark of the orbital shield array's flexible core, stated as a lab case and compared
with its record.

Terluna's runner (research/studies/solar_shield_array/flexible_benchmark.py at 0800daaf) built ten structural
products of one support case and ran 24 fixed cases of 2-622 s on them, one tile or three near 20,000 km from the
Moon's centre under lunar point gravity, a fixed Sun and the annulus film's light pressure; its record is
results/flexible_benchmark.json beside it, its method flexible_coupling.md. The runner and its records stay in
Terluna. Here the cases are stated from the declared inputs that record holds, the support is rebuilt with the
ported engineering/array_support.py and the products with engineering/array_flexible.py, and the cases run on the
ported protection/dynamics core with the annulus film's own coefficients, read from protection/spectra/annulus_film.json
through protection/spectra/film_optics.py. Each case follows the rules of Terluna's `execute_case`: the initial
modal bump, the 1.5 degree shingle and small spin, the circular orbit's target, the trim controller, the 25 receivers
and the nine shape probes; `period_case` follows `period_configuration`. RULES states the comparison, fixed before
the cases first ran here; `compare` applies it, and lab/validation/flexible_benchmark.json records a full run.

    PYTHONPATH=lab:python python -m worldlab.array_benchmark --products lab --out run_lab.json
    PYTHONPATH=lab:python python -m worldlab.array_benchmark --products recorded --out run_recorded.json
    PYTHONPATH=lab:python python -m worldlab.array_benchmark --compare run_lab.json run_recorded.json

The first two read Terluna's records in place through the `terluna` root (lab/local.toml); the 24 cases take about
two minutes on one thread. The third writes the validation record from the runs.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np

from .roots import root
from .spec import LAB

# Terluna's records, read in place at 0800daaf.
TERLUNA_COMMIT = '0800daaf67103a2d0286d6404579732cf716be60'
STUDY = 'research/studies/solar_shield_array'
RECORD = f'{STUDY}/results/flexible_benchmark.json'
MODELS = f'{STUDY}/results/flexible_models.json'
SUPPORTS = f'{STUDY}/results/support_comparison.json'
TILE_DESIGN = f'{STUDY}/results/tile_design.json'
SHA256 = {RECORD: 'c9569810e206440cd1fcb5c487cadce6d7bbc3ad243a527147d1fbcdac44cb70',
          MODELS: 'dbeda4127c5d9b4986001a253a8f9856b53bc43a219a9c2839633605c4e030f7',
          SUPPORTS: 'a6259f31014833e30a44860453d7d88a6fb9b4d52f81fade14425cfc55b2681d',
          TILE_DESIGN: '2f7681a958381494e9e0d1917154cd842589476120a60155366fc211db0d2d76'}
VALIDATION = LAB / 'validation' / 'flexible_benchmark.json'

# The declared inputs. The support case loaded_10000_0.05_0.01 of support_comparison.json: a 10 km tile with 5% edge
# retreat and 100 m boom depth, M55J compression members and Kevlar 49 cables (support_materials.json's values), at
# the tension, pressure and acceleration that study sized it for, with the member rules of its support_case.
SUPPORT_CASE_ID = 'loaded_10000_0.05_0.01'
SIDE_M = 10000.
SUPPORT = dict(
    side_m=SIDE_M, tension_N_m=5.035378738919914, edge_retreat_m=0.05 * SIDE_M,
    compression=dict(density_kg_m3=1666.0, youngs_modulus_Pa=274e9, admissible_stress_Pa=445e6),
    cable=dict(density_kg_m3=1440.0, youngs_modulus_Pa=112.4e9, admissible_stress_Pa=750e6),
    boom_depth_m=0.01 * SIDE_M, bay_m=SIDE_M / 200, chord_radius_m=SIDE_M / 5000, hub_side_m=SIDE_M / 10,
    allowable_anchor_retreat_m=SIDE_M / 2000, allowable_lateral_deflection_m=SIDE_M / 2000,
    membrane_normal_pressure_Pa=3.4174353262307895e-06, structural_acceleration_m_s2=0.00016055287531742215,
    tip_transverse_force_N=0., tip_moment_N_m=0.)
# tile_design.json's annulus_reference: its film, substrate and trim masses give the sheet, its avionics the hub's
# equipment; its momentum screen's radius and the service lattice's pitch place the tiles.
DESIGN = dict(film_areal_mass_kg_m2=0.010211188096789173, substrate_areal_mass_kg_m2=0.001,
              trim_area_fraction=0.25, trim_hardware_areal_mass_kg_m2=0.002, avionics_and_sensors_kg=5000.0)
RADIUS_M = 20000000.0
PITCH_M = (8500.0, 9286.456)
FILM = dict(titania_um=0.1, silica_um=4.0, coated=True)   # the row of annulus_film.json with the film's mass

BASE = dict(mesh_divisions=8, retained_modes=6, source_rings=0, max_step_s=10., output_step_s=5., duration_s=60.,
            tiles=1, gravity=True, photons=True, controller='none', rtol=2e-8,
            absolute_tolerance_profile='dimensioned_v1', method='DOP853', integration_wall_budget_s=300.)
CHANGES = [
    ('reference', {}),
    ('mesh12', dict(mesh_divisions=12)),
    ('mesh16', dict(mesh_divisions=16)),
    ('modes12', dict(mesh_divisions=12, retained_modes=12)),
    ('modes20', dict(mesh_divisions=12, retained_modes=20)),
    ('modes40', dict(mesh_divisions=12, retained_modes=40)),
    ('modes80', dict(mesh_divisions=12, retained_modes=80)),
    ('modes170', dict(mesh_divisions=12, retained_modes=170)),
    ('full_mesh8', dict(mesh_divisions=8, retained_modes=82)),
    ('full_mesh16', dict(mesh_divisions=16, retained_modes=290)),
    ('full_mesh16_step', dict(mesh_divisions=16, retained_modes=290, max_step_s=.5)),
    ('step5', dict(max_step_s=5.)),
    ('step2_5', dict(max_step_s=2.5)),
    ('source7', dict(source_rings=1)),
    ('source19', dict(source_rings=2)),
    ('cost1', dict(duration_s=30., max_step_s=5.)),
    ('cost3', dict(duration_s=30., max_step_s=5., tiles=3)),
    ('solver_rk45', dict(duration_s=30., max_step_s=5., method='RK45')),
    ('solver_radau', dict(duration_s=30., max_step_s=5., method='Radau')),
    ('tolerance_scalar', dict(duration_s=2., max_step_s=1., output_step_s=1.,
                              absolute_tolerance_profile='legacy_scalar_1e-9')),
    ('tolerance_dimensioned', dict(duration_s=2., max_step_s=1., output_step_s=1.)),
    ('unforced_energy', dict(gravity=False, photons=False)),
    ('bounded_photon_trim', dict(controller='photon_trim_pd')),
    ('lowest_mode_period', dict(period_probe=True))]
CASES = [dict(BASE, **changes, id=name) for name, changes in CHANGES]
ABSOLUTE_TOLERANCES = dict(position_m=1e-5, velocity_m_s=1e-8, quaternion=1e-11, angular_velocity_rad_s=1e-13,
                           modal_peak_displacement_m=1e-7, modal_peak_velocity_m_s=1e-9,
                           wheel_momentum_N_m_s=1e-4, work_J=1e-3, angular_impulse_N_m_s=.01)
OBSERVABLES = ('last_position_m', 'last_velocity_m_s', 'last_corner_positions_m', 'last_shape_probe_displacements_m',
               'last_total_photon_force_N')
# Rule 3's and rule 4's tolerances by observable: (absolute, relative to the record's largest norm).
TIGHT = dict(last_position_m=(1e-6, 0.), last_velocity_m_s=(1e-9, 0.), last_corner_positions_m=(1e-6, 0.),
             last_shape_probe_displacements_m=(1e-10, 0.), last_total_photon_force_N=(0., 1e-9),
             maximum_sampled_slope=(0., 1e-8), maximum_sampled_deformation_m=(0., 1e-8))
LOOSE = dict(last_position_m=(4., 0.), last_velocity_m_s=(1e-4, 0.), last_corner_positions_m=(4., 0.),
             last_shape_probe_displacements_m=(1e-6, 0.), last_total_photon_force_N=(0., 1e-6),
             maximum_sampled_slope=(0., 1e-6), maximum_sampled_deformation_m=(0., 1e-6))
SAMPLED_TOLERANCE = 1e-12
TRIM_TOLERANCE = 1e-6
DRIFT_LIMIT = 1e-14
DEGENERATE_GAP = 1e-8
SPAN_LIMIT = 1e-6
STRUCTURE_TOLERANCE = 1e-12
SPECTRUM_TOLERANCE = 1e-9
DERIVED_TOLERANCE_M = 1e-9

RULES = """# The flexible benchmark's comparison: rules fixed 2026-11-29 08:12 EST, before any case ran in the lab

The lab states Terluna's 24 fixed cases and ten structural products from the declared inputs of Terluna's record
(research/studies/solar_shield_array/results/flexible_benchmark.json at 0800daaf, sha256 c9569810...cb70), rebuilds the
support and the products with the ported engineering/array_support.py and array_flexible.py, runs the cases with the
ported protection/dynamics core on the annulus film's coefficients from protection/spectra/annulus_film.json, and
compares each result with the record by these rules.

1. The support. Each number of the rebuilt support equals the same number of the row loaded_10000_0.05_0.01 of
Terluna's support_comparison.json within 1e-12 of its magnitude, the numbers of an array within 1e-12 of the array's
largest magnitude; strings, booleans and integers are equal.

2. The structural products. Nodes and nodal masses agree with Terluna's flexible_models.json within 1e-12 of each
array's largest magnitude, the subtracted mass centre within 1e-12 of the tile's side, triangles and corner indices
are equal, each squared frequency agrees within 1e-9 of itself, and the metadata's areas, masses, tension,
compliances, inertias and inertia error within 1e-9 of themselves; the eigen-residual checks are rounding values and
are reported. The retained modes span Terluna's retained space when
the sine of the largest principal angle between the two spaces, in the mass inner product, is at most 1e-6. Where the
last retained squared frequency and the next lie within 1e-8 of each other, the product keeps one vector of a
degenerate pair, the one the eigensolver returns, and its space is reported and judged under rule 5.

3. A case reproduces the record when it reaches its requested end with the record's stop reason, its pressure agrees
with the record's within 1e-15 of itself, its source count, count of samples and count of right-hand sides equal the
record's, and its terminal observables
differ from the record's by at most: 1e-6 m in the centre's and the corners' positions, 1e-9 m/s in the centre's
velocity, 1e-10 m in the shape probes, 1e-9 of the total photon force's magnitude, 1e-8 of the largest sampled slope
and of the largest sampled deformation, 1e-12 in each sampled receiver coverage and transmission, and 1e-6 of the
bounded trim's largest sampled residuals.

4. A case lies within the integrator's tolerances when its count of right-hand sides differs or an observable exceeds
rule 3 and each terminal observable differs by at most ten times the integrator's own tolerance for it: 4 m in
positions, 1e-4 m/s in velocity, 1e-6 m in the shape probes, 1e-6 of the photon force and of the sampled slope and
deformation, with rule 3's tolerances on coverage and the trim's residuals. Beyond rule 4 a case differs from the
record.

5. Each case runs twice, on the lab's rebuilt product and on Terluna's recorded product from flexible_models.json
(sha256 dbeda412...30f7), read in place. A case passes when both runs meet rule 3 or rule 4. A case on a product
whose cut keeps one vector of a degenerate pair (rule 2) passes when its run on the recorded product meets rule 3 or
rule 4, and its run on the lab's product is reported with its differences and that cause.

6. The record's derived comparisons, the mesh, mode, step, source and solver sequences, the resolution assessment
against the complete bases, the tolerance pilot's differences and the counts of the one- and three-tile costs, are
recomputed from the lab's runs on the recorded products and match when each recomputed difference lies within 1e-9 m
of the record's, photon forces within 1e-9 of their magnitude, and each verdict of the declared probe criterion is the
record's; the same comparisons on the lab's products are reported.

7. In each run the drift of energy less work and of angular momentum less impulse stays within 1e-14 of the initial
totals, five times the largest drift fraction the record holds (2.0e-15).

8. Timings are reported beside the record's, with the machine's load, and carry no tolerance.

Each difference past rule 3 is given a cause, tested where a test is cheap: the library versions by a run in Terluna's
research-drive environment optics (Python 3.13.7, NumPy 2.3.3, SciPy 1.16.2, the versions of the record's run), the
product by the run on the recorded product, and the step sequence by the count of right-hand sides.
"""


def digest(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def terluna_file(path: str) -> Path:
    """A Terluna record, read in place, of the bytes this module was stated from; raises where it is absent or
    changed."""
    base = root('terluna')
    if base is None:
        raise FileNotFoundError("Terluna's checkout is unset (lab/local.example.toml, root 'terluna')")
    target = base / path
    if not target.is_file():
        raise FileNotFoundError(f'{target} is absent')
    if digest(target) != SHA256[path]:
        raise ValueError(f'{target} differs from the file at {TERLUNA_COMMIT[:8]} this benchmark was stated from')
    return target


def support() -> dict:
    """The support of case loaded_10000_0.05_0.01, rebuilt from its declared inputs."""
    from engineering.array_support import scalloped_support
    from engineering.array_tile import Material
    s = SUPPORT
    value = scalloped_support(s['side_m'], s['tension_N_m'], s['edge_retreat_m'], Material(**s['compression']),
                              Material(**s['cable']), boom_depth_m=s['boom_depth_m'], bay_m=s['bay_m'],
                              chord_radius_m=s['chord_radius_m'], hub_side_m=s['hub_side_m'],
                              allowable_anchor_retreat_m=s['allowable_anchor_retreat_m'],
                              allowable_lateral_deflection_m=s['allowable_lateral_deflection_m'],
                              membrane_normal_pressure_Pa=s['membrane_normal_pressure_Pa'],
                              structural_acceleration_m_s2=s['structural_acceleration_m_s2'],
                              tip_transverse_force_N=s['tip_transverse_force_N'], tip_moment_N_m=s['tip_moment_N_m'])
    return json.loads(json.dumps(value, default=_plain))


def _plain(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f'{type(value)} has no JSON form')


def reference() -> dict:
    """The fixed reference of Terluna's select_reference, from the declared inputs and the ported film product."""
    from protection.spectra import film_optics
    optics = film_optics.film(**FILM)
    film_row = [row for row in film_optics.product()['films'] if all(row[k] == v for k, v in FILM.items())][0]
    if not math.isclose(film_row['areal_mass_g_m2'] / 1000, DESIGN['film_areal_mass_kg_m2'], rel_tol=1e-12):
        raise ValueError("The film row's mass differs from the design's film")
    sigma = (DESIGN['film_areal_mass_kg_m2'] + DESIGN['substrate_areal_mass_kg_m2']
             + DESIGN['trim_area_fraction'] * DESIGN['trim_hardware_areal_mass_kg_m2'])
    return dict(support=support(), support_case_id=SUPPORT_CASE_ID, sheet_areal_mass_kg_m2=sigma, optics=optics,
                hub_equipment_mass_kg=DESIGN['avionics_and_sensors_kg'], radius_m=RADIUS_M, pitch_m=PITCH_M,
                side_m=SIDE_M, trim_area_fraction=DESIGN['trim_area_fraction'])


def model_key(case: dict) -> str:
    return f"mesh{case['mesh_divisions']}_modes{case['retained_modes']}"


def structural_product(ref: dict, mesh_divisions: int, retained_modes: int) -> dict:
    """The terluna.engineering.array-flexible/1 product of Terluna's export_model, built by the ported core."""
    from engineering.array_flexible import model_from_support
    from protection.dynamics.flexible_fleet import canonical_hash
    model = model_from_support(ref['support'], ref['sheet_areal_mass_kg_m2'], mesh_divisions=mesh_divisions,
                               retained_modes=retained_modes, hub_equipment_mass_kg=ref['hub_equipment_mass_kg'])
    masses = np.asarray(model.nodal_masses_kg)
    centre = np.average(model.nodes_m, axis=0, weights=masses)
    geometry = ref['support']
    payload = dict(nodes_m=(np.asarray(model.nodes_m) - centre).tolist(), triangles=np.asarray(model.triangles).tolist(),
                   nodal_masses_kg=masses.tolist(), modes=np.asarray(model.modes).tolist(),
                   omega_squared_s2=np.asarray(model.omega_squared_s2).tolist(),
                   absorptivity=ref['optics'].absorptance, reflectivity=ref['optics'].reflectance, damping_ratio=0.,
                   envelope_margin_m=math.sqrt(geometry['half_depth_m'] ** 2
                                               + 2 * ((geometry['outside_span_m'] - ref['side_m']) / 2) ** 2),
                   metadata=dict(model.metadata, centre_subtracted_m=centre.tolist(),
                                 corner_indices=np.asarray(model.corner_indices).tolist(),
                                 membrane_node_count=model.membrane_node_count,
                                 source_support_case_id=ref['support_case_id'],
                                 material_catalogue_qualification='none; preserved conditional material assumptions',
                                 whole_spacecraft_budget_closed=False))
    payload = json.loads(json.dumps(payload, default=_plain))
    python = Path(__file__).resolve().parents[2] / 'python'
    producer = {name: digest(python / name) for name in ('engineering/array_flexible.py',
                                                          'engineering/array_support.py')}
    producer['lab/worldlab/array_benchmark.py'] = digest(Path(__file__))
    return dict(schema='terluna.engineering.array-flexible/1', model=payload, model_sha256=canonical_hash(payload),
                producer_hashes=producer,
                input_hashes={'python/protection/spectra/annulus_film.json': digest(python / 'protection/spectra/annulus_film.json')},
                evidence='Explicit numerical reduced-model input, built by the lab from declared inputs; '
                         'no empirical material or hardware validation.')


def recorded_products() -> dict:
    return json.loads(terluna_file(MODELS).read_text())['models']


def _bump(payload: dict, side_m: float, amplitude_m: float = .01) -> np.ndarray:
    """Terluna's initial_modal_bump: one smooth asymmetric displacement projected on the retained modes."""
    nodes, modes = np.asarray(payload['nodes_m']), np.asarray(payload['modes'])
    masses = np.asarray(payload['nodal_masses_kg'])
    distance = ((nodes[:, 0] - .15 * side_m) ** 2 + (nodes[:, 1] + .1 * side_m) ** 2) / (side_m / 5) ** 2
    bump = amplitude_m * np.exp(-distance)       # Terluna's order of products, which sets the coordinates' last bits
    return modes[:, 2, :].T @ (masses * bump)


def _probes(payload: dict, side_m: float):
    """Terluna's probe_interpolation: nine body-plane points, each on the first triangle that holds it."""
    probes = np.array([[x, y] for x in (-.25 * side_m, 0., .25 * side_m) for y in (-.25 * side_m, 0., .25 * side_m)])
    nodes, triangles = np.asarray(payload['nodes_m']), np.asarray(payload['triangles'])
    vertices = nodes[triangles, :2]
    first, second = vertices[:, 1] - vertices[:, 0], vertices[:, 2] - vertices[:, 0]
    determinant = first[:, 0] * second[:, 1] - first[:, 1] * second[:, 0]
    indices, weights = [], []
    for probe in probes:
        delta = probe - vertices[:, 0]
        u = (delta[:, 0] * second[:, 1] - delta[:, 1] * second[:, 0]) / determinant
        v = (first[:, 0] * delta[:, 1] - first[:, 1] * delta[:, 0]) / determinant
        found = np.flatnonzero((u >= -1e-10) & (v >= -1e-10) & (u + v <= 1 + 1e-10))
        if not len(found):
            raise ValueError('A shape probe lies outside the membrane mesh')
        index = found[0]
        indices.append(triangles[index])
        weights.append([1 - u[index] - v[index], u[index], v[index]])
    return probes, np.asarray(indices), np.asarray(weights)


def _target(t: float, index: float, case: dict, ref: dict):
    """Terluna's target_centre: a circular orbit about the Moon at the tile's radius, or rest without gravity."""
    from shared import constants as K
    radius = ref['radius_m'] + (index - (case['tiles'] - 1) / 2) * ref['pitch_m'][0]
    if case['gravity']:
        rate = math.sqrt(K.MOON_GM / radius ** 3)
        return (np.array([radius * math.cos(rate * t), radius * math.sin(rate * t), 0.]),
                np.array([-radius * rate * math.sin(rate * t), radius * rate * math.cos(rate * t), 0.]))
    return np.array([radius, 0., 0.]), np.zeros(3)


def _absolute_tolerances(bodies) -> np.ndarray:
    values = ABSOLUTE_TOLERANCES
    vectors = []
    for body in bodies:
        mode_max = np.max(np.linalg.norm(body.modes, axis=1), axis=0)
        vectors.append(np.r_[np.full(3, values['position_m']), np.full(3, values['velocity_m_s']),
                             np.full(4, values['quaternion']), np.full(3, values['angular_velocity_rad_s']),
                             values['modal_peak_displacement_m'] / mode_max,
                             values['modal_peak_velocity_m_s'] / mode_max,
                             np.full(3, values['wheel_momentum_N_m_s']), values['work_J'],
                             np.full(3, values['angular_impulse_N_m_s'])])
    return np.concatenate(vectors)


def period_case(case: dict, product: dict, reference_run: dict) -> dict:
    """Terluna's period_configuration: one lowest-mode period, its step a hundredth of it or a twelfth of the fastest
    retained period, capped at 1,000 s where the measured cost per right-hand side prices it above 300 s."""
    frequencies = np.sqrt(product['model']['omega_squared_s2'])
    period = 2 * math.pi / float(frequencies.min())
    maximum_step = min(period / 100, 2 * math.pi / float(frequencies.max()) / 12)
    cost = reference_run['integration_wall_s'] / max(reference_run['rhs_evaluations'], 1)
    estimate = (12 * math.ceil(period / maximum_step) + 50) * cost
    duration = min(period, 1000.) if estimate > 300 else period
    return dict(case, duration_s=duration, max_step_s=min(maximum_step, duration / 100), output_step_s=duration / 100,
                lowest_mode_period_s=period, full_period_wall_estimate_s=estimate,
                period_cost_cap_applied=estimate > 300)


class BudgetExceeded(RuntimeError):
    pass


def run_case(case: dict, product: dict, ref: dict) -> dict:
    """One fixed case on one structural product, by the rules of Terluna's execute_case; returns its observables."""
    from shared import constants as K
    from protection.dynamics.flexible_fleet import Body, Fleet, rotation
    from protection.dynamics.flexible_optics import receiver_rays, solar_disk_quadrature
    started, cpu = time.perf_counter(), time.process_time()
    payload, side, optics = product['model'], ref['side_m'], ref['optics']
    trimmed = case['controller'] == 'photon_trim_pd'
    options = dict(optics.body_options(), envelope_margin_m=payload['envelope_margin_m'],
                   trim_max_reflectivity=(min(1 - optics.absorptance, optics.reflectance + .1) if trimmed else None),
                   trim_fraction=ref['trim_area_fraction'])
    bodies = [Body.from_product(product, **options) for _ in range(case['tiles'])]
    directions, weights = solar_disk_quadrature([0., 0., 1.], math.asin(K.SUN_RADIUS / K.AU), rings=case['source_rings'])
    pressure = K.SOLAR_CONSTANT / K.SPEED_OF_LIGHT / float(weights @ directions[:, 2]) if case['photons'] else 0.
    shingle = math.radians(1.5)
    quaternion = np.array([math.cos(shingle / 2), 0., math.sin(shingle / 2), 0.])
    target_frame = rotation(quaternion)
    q = _bump(payload, side)
    initial = []
    for index in range(case['tiles']):
        position, velocity = _target(0., index, case, ref)
        initial.append(dict(position_m=position, velocity_m_s=velocity, quaternion_wxyz=quaternion,
                            omega_rad_s=[1e-5, -.5e-5, .25e-5], q=q))
    inertia = np.asarray(payload['metadata']['nodal_reference_inertia_kg_m2'])
    area = ref['support']['geometry']['retained_area_m2']
    nominal = np.array([0., 0., -pressure * area * (optics.absorptance + 2 * optics.reflectance)])

    def controller(t, index, state):
        target_position, target_velocity = _target(t, index, case, ref)
        acceleration = 1.05 * nominal / bodies[index].mass_kg
        target_position = target_position + .5 * acceleration * t * t
        target_velocity = target_velocity + acceleration * t
        force = bodies[index].mass_kg * (acceleration + 1e-4 * (target_position - state['position_m'])
                                         + .02 * (target_velocity - state['velocity_m_s']))
        error = target_frame.T @ rotation(state['quaternion_wxyz'])
        angle = .5 * np.array([error[2, 1] - error[1, 2], error[0, 2] - error[2, 0], error[1, 0] - error[0, 1]])
        return dict(force_world_N=force, torque_body_N_m=-inertia @ (1e-7 * angle + 1e-4 * state['omega_rad_s']))

    fleet = Fleet(bodies, source_directions=directions, source_weights=weights, pressure_Pa=pressure,
                  gravitational_parameter_m3_s2=K.MOON_GM if case['gravity'] else 0.,
                  controller=controller if trimmed else None, self_shadow=True)
    y0 = fleet.initial_state(initial)
    atol = (np.full(len(y0), 1e-9) if case['absolute_tolerance_profile'] == 'legacy_scalar_1e-9'
            else _absolute_tolerances(bodies))
    integrate_start = time.perf_counter()
    original = fleet.rhs

    def bounded(t, y):
        if time.perf_counter() - integrate_start > case['integration_wall_budget_s']:
            raise BudgetExceeded(f"{case['id']}: the right-hand sides passed the case's wall budget")
        return original(t, y)
    fleet.rhs = bounded
    solution = fleet.integrate(y0, case['duration_s'], output_step_s=case['output_step_s'],
                               max_step_s=case['max_step_s'], rtol=case['rtol'], atol=atol, method=case['method'])
    integration_wall = time.perf_counter() - integrate_start
    probes, probe_nodes, probe_weights = _probes(payload, side)
    corners = np.asarray(payload['metadata']['corner_indices'])
    extent = .4 * side + (case['tiles'] - 1) / 2 * ref['pitch_m'][0]
    receivers = np.array([[x, y, -side] for x in np.linspace(-extent, extent, 5)
                          for y in np.linspace(-.4 * side, .4 * side, 5)])
    diagnostics, sampled, history = [], [], []
    for t, y in zip(solution.t, solution.y.T):
        evaluation, diagnostic = fleet.evaluate(t, y), fleet.diagnostics(t, y)
        diagnostics.append(diagnostic)
        centre, _ = _target(t, (case['tiles'] - 1) / 2, case, ref)
        receiver = centre + receivers
        coverage = receiver_rays(evaluation['meshes'], np.repeat(receiver, len(directions), axis=0),
                                 np.tile(directions, (len(receiver), 1)))
        covered = coverage['geometric_covered'].reshape(len(receiver), len(directions))
        transmission = coverage['energy_transmittance'].reshape(len(receiver), len(directions))
        controls = evaluation['controls']
        sampled.append(dict(time_s=float(t), minimum_coverage=float(np.min(covered @ weights)),
                            mean_coverage=float(np.mean(covered @ weights)),
                            maximum_transmission=float(np.max(transmission @ weights)),
                            force_residual_N=max(float(np.linalg.norm(c['force_residual_N'])) for c in controls),
                            torque_residual_N_m=max(float(np.linalg.norm(c['torque_residual_N_m'])) for c in controls)))
        shape = [np.einsum('pi,pij->pj', probe_weights, (local - body.nodes_m)[probe_nodes])
                 for body, local in zip(bodies, evaluation['local'])]
        history.append(dict(last_position_m=[s['position_m'].tolist() for s in evaluation['states']],
                            last_velocity_m_s=[s['velocity_m_s'].tolist() for s in evaluation['states']],
                            last_corner_positions_m=[w[corners].tolist() for w in evaluation['world']],
                            last_shape_probe_displacements_m=np.asarray(shape).tolist(),
                            last_total_photon_force_N=evaluation['photon_result']['total_force'].tolist()))
    energy = np.array([d['energy_minus_work_J'] for d in diagnostics])
    momentum = np.array([d['angular_minus_impulse_N_m_s'] for d in diagnostics])
    return dict(id=case['id'], configuration=case, model_key=model_key(case), model_sha256=product['model_sha256'],
                completed=bool(solution['completed_duration']), stop_reason=solution['stop_reason'],
                last_sampled_time_s=float(solution.t[-1]), pressure_Pa=pressure, source_count=len(directions),
                rhs_evaluations=int(solution.nfev), counted_rhs_evaluations=int(solution['rhs_calls']),
                returned_samples=len(solution.t), integration_wall_s=integration_wall,
                total_case_wall_s=time.perf_counter() - started, process_cpu_s=time.process_time() - cpu,
                maximum_sampled_slope=max(d['max_slope'] for d in diagnostics),
                maximum_sampled_deformation_m=max(d['max_deformation_m'] for d in diagnostics),
                energy_drift_fraction=float(np.max(np.abs(energy - energy[0]))) / max(abs(energy[0]), 1e-300),
                momentum_drift_fraction=(float(np.max(np.linalg.norm(momentum - momentum[0], axis=1)))
                                         / max(float(np.linalg.norm(momentum[0])), 1e-300)),
                sampled=sampled, initial_observables=history[0], observables=history[-1])


def run(products: str = 'lab', ids=None, *, verbose: bool = False) -> dict:
    """Build or read the products and run the cases (all, or those named), in the record's order."""
    started, cpu = time.perf_counter(), time.process_time()
    ref = reference()
    plan = [case for case in CASES if ids is None or case['id'] in ids or case['id'] == 'reference']
    recorded = recorded_products() if products == 'recorded' else None
    built, build_wall = {}, {}
    runs = []
    for case in plan:
        key = model_key(case)
        if key not in built:
            before = time.perf_counter()
            built[key] = (recorded[key] if recorded is not None
                          else structural_product(ref, case['mesh_divisions'], case['retained_modes']))
            build_wall[key] = time.perf_counter() - before
        if case.get('period_probe'):
            case = period_case(case, built[key], next(r for r in runs if r['id'] == 'reference'))
        if verbose:
            print(f"{case['id']} ...", file=sys.stderr, flush=True)
        try:
            row = run_case(case, built[key], ref)
        except (BudgetExceeded, ValueError, RuntimeError, np.linalg.LinAlgError, FloatingPointError) as error:
            row = dict(id=case['id'], configuration=case, model_key=key, completed=False,
                       failure=f'{type(error).__name__}: {error}')
        runs.append(row)
    runs = [row for row in runs if ids is None or row['id'] in ids]
    return dict(products=products, environment=environment(), runs=runs,
                products_built={key: dict(model_sha256=value['model_sha256'], wall_s=build_wall[key])
                                for key, value in built.items()},
                total_wall_s=time.perf_counter() - started, total_process_cpu_s=time.process_time() - cpu,
                peak_process_rss_MiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024,
                load_average=list(_load()))


def environment() -> dict:
    import scipy
    return dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
                executable=sys.executable, machine=platform.processor() or platform.machine())


def _load():
    try:
        import os
        return os.getloadavg()
    except OSError:
        return ()


# The comparison.

def _within(difference: float, scale: float, tolerance) -> bool:
    absolute, relative = tolerance
    return difference <= absolute + relative * scale


def difference(first, second) -> dict:
    """Terluna's difference_metrics for one observable: the largest norm of the vector differences, and the second's
    largest norm."""
    a, b = np.asarray(first, float), np.asarray(second, float)
    if a.shape != b.shape:
        raise ValueError('Incomparable observables')
    return dict(difference=float(np.max(np.linalg.norm((a - b).reshape(-1, a.shape[-1]), axis=1))),
                scale=float(np.max(np.linalg.norm(b.reshape(-1, b.shape[-1]), axis=1))))


def compare_case(lab: dict, record: dict) -> dict:
    """Rules 3, 4 and 7 for one run against its case in Terluna's record."""
    if not lab.get('completed'):
        return dict(id=lab['id'], verdict='differs', cause=lab.get('failure', 'the run stopped short'))
    observables = {}
    tight, loose = True, True
    for name in OBSERVABLES:
        d = difference(lab['observables'][name], record['observables'][name])
        d.update(reproduced=_within(d['difference'], d['scale'], TIGHT[name]),
                 within_integrator=_within(d['difference'], d['scale'], LOOSE[name]))
        tight &= d['reproduced']; loose &= d['within_integrator']
        observables[name] = d
    for name, recorded in (('maximum_sampled_slope', record['maximum_sampled_slope']),
                           ('maximum_sampled_deformation_m', record['maximum_sampled_deformation_m'])):
        d = dict(difference=abs(lab[name] - recorded), scale=abs(recorded))
        d.update(reproduced=_within(d['difference'], d['scale'], TIGHT[name]),
                 within_integrator=_within(d['difference'], d['scale'], LOOSE[name]))
        tight &= d['reproduced']; loose &= d['within_integrator']
        observables[name] = d
    history = record['sampled_history']
    exact = dict(completed=lab['completed'] == record['integration_reached_requested_end'],
                 stop_reason=lab['stop_reason'] == record['stop_reason'],
                 pressure=math.isclose(lab['pressure_Pa'], record['pressure_Pa'], rel_tol=1e-15, abs_tol=0.),
                 source_count=lab['source_count'] == record['source_count'],
                 samples=len(lab['sampled']) == len(history))
    sampled = dict(coverage_difference=None, trim_force_difference=None, trim_torque_difference=None)
    if exact['samples']:
        sampled['coverage_difference'] = max(max(abs(a['minimum_coverage'] - b['minimum_receiver_source_coverage_fraction']),
                                                 abs(a['mean_coverage'] - b['mean_receiver_source_coverage_fraction']),
                                                 abs(a['maximum_transmission'] - b['maximum_receiver_bolometric_transmission']))
                                             for a, b in zip(lab['sampled'], history))
        force = (max(s['force_residual_N'] for s in lab['sampled']),
                 max(s['maximum_force_request_residual_N'] for s in history))
        torque = (max(s['torque_residual_N_m'] for s in lab['sampled']),
                  max(s['maximum_torque_request_residual_N_m'] for s in history))
        sampled['trim_force_N'] = force
        sampled['trim_torque_N_m'] = torque
        sampled['trim_force_difference'] = abs(force[0] - force[1])
        sampled['trim_torque_difference'] = abs(torque[0] - torque[1])
        sampled_ok = (sampled['coverage_difference'] <= SAMPLED_TOLERANCE
                      and sampled['trim_force_difference'] <= TRIM_TOLERANCE * force[1]
                      and sampled['trim_torque_difference'] <= TRIM_TOLERANCE * torque[1])
    else:
        sampled_ok = False
    rhs = dict(lab=lab['rhs_evaluations'], record=record['resources']['rhs_evaluations'])
    drift = dict(energy=lab['energy_drift_fraction'], momentum=lab['momentum_drift_fraction'],
                 within=max(lab['energy_drift_fraction'], lab['momentum_drift_fraction']) <= DRIFT_LIMIT)
    base = all(exact.values()) and sampled_ok and drift['within']
    if base and tight and rhs['lab'] == rhs['record']:
        verdict = 'reproduced'
    elif base and loose:
        verdict = 'within_integrator_tolerance'
    else:
        verdict = 'differs'
    return dict(id=lab['id'], verdict=verdict, exact=exact, rhs_evaluations=rhs, observables=observables,
                sampled=sampled, drift=drift,
                wall_s=dict(lab=lab['integration_wall_s'], record=record['resources']['integration_wall_s']))


def _leaves(first, second, path=''):
    """Pairs of numbers, arrays and other leaves of two JSON trees, with a list of structural mismatches."""
    if isinstance(first, dict):
        if set(first) != set(second):
            yield path, 'keys', sorted(set(first) ^ set(second))
        for key in first:
            if key in second:
                yield from _leaves(first[key], second[key], f'{path}.{key}' if path else key)
    elif isinstance(first, list) and first and all(isinstance(x, (int, float)) and not isinstance(x, bool)
                                                   for x in np.ravel(np.asarray(first, dtype=object))):
        yield path, 'array', (np.asarray(first, float), np.asarray(second, float))
    elif isinstance(first, list):
        if len(first) != len(second):
            yield path, 'length', (len(first), len(second))
        for index, (a, b) in enumerate(zip(first, second)):
            yield from _leaves(a, b, f'{path}[{index}]')
    elif isinstance(first, float) and not isinstance(second, bool):
        yield path, 'number', (first, second)
    else:
        yield path, 'value', (first, second)


def compare_support(rebuilt: dict, recorded: dict) -> dict:
    """Rule 1."""
    worst, mismatches = 0., []
    for path, kind, value in _leaves(rebuilt, recorded):
        if kind == 'array':
            a, b = value
            if a.shape != b.shape:
                mismatches.append(path); continue
            scale = float(np.max(np.abs(b))) or 1.
            error = float(np.max(np.abs(a - b))) / scale
        elif kind == 'number':
            a, b = value
            error = abs(a - b) / (abs(b) or 1.)
        elif kind == 'value':
            if value[0] != value[1]:
                mismatches.append(path)
            continue
        else:
            mismatches.append(path); continue
        worst = max(worst, error)
    return dict(largest_relative_difference=worst, mismatches=mismatches,
                holds=not mismatches and worst <= STRUCTURE_TOLERANCE)


def compare_product(lab: dict, recorded: dict) -> dict:
    """Rule 2 for one product against Terluna's recorded product of the same key."""
    a, b = lab['model'], recorded['model']

    def relative(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        return float(np.max(np.abs(x - y)) / (np.max(np.abs(y)) or 1.))
    nodes, masses = relative(a['nodes_m'], b['nodes_m']), relative(a['nodal_masses_kg'], b['nodal_masses_kg'])
    w_lab, w_rec = np.asarray(a['omega_squared_s2']), np.asarray(b['omega_squared_s2'])
    spectrum = float(np.max(np.abs(w_lab - w_rec) / np.abs(w_rec)))
    m = np.asarray(b['nodal_masses_kg'])
    phi_lab, phi_rec = np.asarray(a['modes'])[:, 2, :], np.asarray(b['modes'])[:, 2, :]
    cosines = np.linalg.svd(phi_rec.T @ (m[:, None] * phi_lab), compute_uv=False)
    span = float(math.sqrt(max(0., 1 - float(np.min(cosines)) ** 2)))
    keys = ('membrane_tension_N_m', 'cable_tension_N', 'exact_membrane_area_m2', 'polygon_membrane_area_m2',
            'area_relative_error', 'membrane_mass_kg', 'edge_cable_mass_kg', 'radial_boom_mass_kg',
            'hub_structure_mass_kg', 'hub_equipment_mass_kg', 'nodal_reference_inertia_kg_m2',
            'distributed_support_and_sheet_reference_inertia_kg_m2', 'nodal_inertia_relative_frobenius_error',
            'boom_tip_compliance_m_N', 'hub_member_tip_compliance_m_N', 'hub_twist_stiffness_N_m')
    metadata = max(relative(a['metadata'][k], b['metadata'][k]) for k in keys)
    # The nodal mass centre's offset is a rounding value, judged against the tile's side.
    centre = float(np.max(np.abs(np.asarray(a['metadata']['centre_subtracted_m'])
                                 - np.asarray(b['metadata']['centre_subtracted_m'])))) / SIDE_M
    gap = None
    if len(w_rec) < len(b['nodes_m']) - 3:
        full = structural_spectrum(lab, recorded)
        gap = full
    exact = (a['triangles'] == b['triangles'] and a['metadata']['corner_indices'] == b['metadata']['corner_indices']
             and a['metadata']['membrane_node_count'] == b['metadata']['membrane_node_count'])
    split = gap is not None and gap < DEGENERATE_GAP
    holds = (exact and nodes <= STRUCTURE_TOLERANCE and masses <= STRUCTURE_TOLERANCE and centre <= STRUCTURE_TOLERANCE
             and spectrum <= SPECTRUM_TOLERANCE and metadata <= SPECTRUM_TOLERANCE and (span <= SPAN_LIMIT or split))
    return dict(nodes=nodes, nodal_masses=masses, squared_frequencies=spectrum, metadata=metadata, mass_centre=centre,
                largest_principal_angle_sine=span, relative_gap_at_cut=gap, cut_splits_degenerate_pair=split,
                triangles_and_corners_equal=exact, model_sha256_equal=lab['model_sha256'] == recorded['model_sha256'],
                eigen_checks=dict(lab=a['metadata']['checks'], record=b['metadata']['checks']), holds=holds)


_FULL_SPECTRA = {}


def structural_spectrum(lab: dict, recorded: dict) -> float:
    """The relative gap between the last retained squared frequency and the next, from the complete basis of the
    same mesh in Terluna's recorded products."""
    divisions = lab['model']['metadata']['mesh_divisions']
    if divisions not in _FULL_SPECTRA:
        full = {8: 'mesh8_modes82', 12: 'mesh12_modes170', 16: 'mesh16_modes290'}[divisions]
        _FULL_SPECTRA[divisions] = np.asarray(recorded_products()[full]['model']['omega_squared_s2'])
    w = _FULL_SPECTRA[divisions]
    k = len(lab['model']['omega_squared_s2'])
    return float((w[k] - w[k - 1]) / w[k])


SEQUENCES = dict(mesh=['reference', 'mesh12', 'mesh16'], retained_modes=['mesh12', 'modes12', 'modes20'],
                 extended_retained_modes=['modes20', 'modes40', 'modes80', 'modes170'],
                 complete_basis_mesh=['full_mesh8', 'modes170', 'full_mesh16'],
                 complete_basis_time=['full_mesh16', 'full_mesh16_step'],
                 maximum_step=['reference', 'step5', 'step2_5'], solar_source=['reference', 'source7', 'source19'])
RESOLUTION = [(name, 'modes170') for name in ('mesh12', 'modes12', 'modes20', 'modes40', 'modes80', 'modes170')] + [
    ('full_mesh8', 'modes170'), ('modes170', 'full_mesh16'), ('full_mesh16', 'full_mesh16_step')]


def derived(runs: dict) -> dict:
    """The record's derived differences, recomputed from runs keyed by case: each sequence's adjacent pairs, the
    resolution assessment's probe differences and verdicts, the solvers' and the tolerance pilot's differences."""
    pairs = {}
    for name, sequence in SEQUENCES.items():
        for first, second in zip(sequence, sequence[1:]):
            pairs[f'{name}:{first}-{second}'] = {k: difference(runs[first]['observables'][k],
                                                               runs[second]['observables'][k]) for k in OBSERVABLES}
    for first in ('solver_rk45', 'solver_radau'):
        pairs[f'solver:{first}-cost1'] = {k: difference(runs[first]['observables'][k], runs['cost1']['observables'][k])
                                          for k in OBSERVABLES}
    pairs['tolerance:tolerance_scalar-tolerance_dimensioned'] = {
        k: difference(runs['tolerance_scalar']['observables'][k], runs['tolerance_dimensioned']['observables'][k])
        for k in OBSERVABLES}
    resolution = {}
    for first, second in RESOLUTION:
        d = difference(runs[first]['observables']['last_shape_probe_displacements_m'],
                       runs[second]['observables']['last_shape_probe_displacements_m'])
        tolerance = 1e-4 + .01 * d['scale']
        resolution[f'{first}-{second}'] = dict(d, criterion_m=tolerance, meets=d['difference'] <= tolerance)
    return dict(pairs=pairs, resolution=resolution,
                rhs=dict(cost1=runs['cost1']['rhs_evaluations'], cost3=runs['cost3']['rhs_evaluations'],
                         tolerance_scalar=runs['tolerance_scalar']['rhs_evaluations'],
                         tolerance_dimensioned=runs['tolerance_dimensioned']['rhs_evaluations']))


def record_derived(record: dict) -> dict:
    """The same quantities as Terluna's record states them."""
    by_id = {row['id']: row for row in record['cases']}
    as_runs = {key: dict(observables=row['observables'], rhs_evaluations=row['resources']['rhs_evaluations'])
               for key, row in by_id.items()}
    return derived(as_runs)


def compare_derived(lab: dict, terluna: dict) -> dict:
    """Rule 6."""
    worst, worst_force, mismatched = 0., 0., []
    for key, observables in terluna['pairs'].items():
        for name, value in observables.items():
            gap = abs(lab['pairs'][key][name]['difference'] - value['difference'])
            if name == 'last_total_photon_force_N':
                worst_force = max(worst_force, gap / (value['scale'] or 1.))
            else:
                worst = max(worst, gap)
    for key, value in terluna['resolution'].items():
        worst = max(worst, abs(lab['resolution'][key]['difference'] - value['difference']))
        if lab['resolution'][key]['meets'] != value['meets']:
            mismatched.append(key)
    rhs = {k: (lab['rhs'][k], terluna['rhs'][k]) for k in terluna['rhs']}
    return dict(largest_difference_m=worst, largest_force_difference=worst_force, verdicts_differ=mismatched,
                rhs=rhs, holds=(worst <= DERIVED_TOLERANCE_M and worst_force <= 1e-9 and not mismatched
                                and all(a == b for a, b in rhs.values())))


def compare(lab_run: dict, recorded_run: dict, *, controls=()) -> dict:
    """The validation record: rules 1 to 8 applied to a run on the lab's products and one on the recorded products."""
    record = json.loads(terluna_file(RECORD).read_text())
    by_id = {row['id']: row for row in record['cases']}
    ref = reference()
    supports = json.loads(terluna_file(SUPPORTS).read_text())
    recorded_support = [row for row in supports['command_loaded_supports'] if row['id'] == SUPPORT_CASE_ID][0]['support']
    recorded = recorded_products()
    products = {}
    for key in sorted({model_key(case) for case in CASES}):
        divisions, modes = (int(x) for x in key.replace('mesh', '').split('_modes'))
        products[key] = compare_product(structural_product(ref, divisions, modes), recorded[key])
    results = dict(support=compare_support(ref['support'], recorded_support), products=products, cases={})
    for run, name in ((lab_run, 'lab_products'), (recorded_run, 'recorded_products')):
        for row in run['runs']:
            results['cases'].setdefault(row['id'], {})[name] = compare_case(row, by_id[row['id']])
    for key, row in results['cases'].items():
        split = products[model_key(by_id[key]['configuration'])]['cut_splits_degenerate_pair']
        on_recorded = row['recorded_products']['verdict'] != 'differs'
        on_lab = row['lab_products']['verdict'] != 'differs'
        row['verdict'] = 'PASS' if on_recorded and (on_lab or split) else 'FAIL'
        if split:
            row['note'] = ('the product keeps one vector of a degenerate pair at its cut (rule 2); judged on the '
                           'recorded product, the lab product reported')
    terluna_derived = record_derived(record)
    results['derived'] = dict(
        recorded_products=compare_derived(derived({r['id']: r for r in recorded_run['runs']}), terluna_derived),
        lab_products=compare_derived(derived({r['id']: r for r in lab_run['runs']}), terluna_derived),
        lab_products_resolution=derived({r['id']: r for r in lab_run['runs']})['resolution'],
        record_resolution=terluna_derived['resolution'])
    results['timing'] = dict(record_total_wall_s=record['resources']['total_wall_s'],
                             lab_products_total_wall_s=lab_run['total_wall_s'],
                             recorded_products_total_wall_s=recorded_run['total_wall_s'],
                             load_average=dict(lab_products=lab_run['load_average'],
                                               recorded_products=recorded_run['load_average']))
    results['controls'] = [dict(environment=c['environment'], products=c['products'],
                                products_bit_identical=_bit_identical(c, recorded),
                                cases={row['id']: compare_case(row, by_id[row['id']])['verdict'] for row in c['runs']},
                                derived=compare_derived(derived({r['id']: r for r in c['runs']}), terluna_derived))
                           for c in controls]
    return results


def _bit_identical(run: dict, recorded: dict) -> dict:
    """For each product a run built, whether its model hash is the recorded product's, the bytes of its model."""
    return {key: value['model_sha256'] == recorded[key]['model_sha256'] for key, value in run['products_built'].items()}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--products', choices=('lab', 'recorded'), help='run the cases on these products')
    parser.add_argument('--case', action='append', help='run only these cases (and the reference)')
    parser.add_argument('--out', type=Path, help="the run's JSON")
    parser.add_argument('--compare', nargs=2, type=Path, metavar=('LAB_RUN', 'RECORDED_RUN'),
                        help='apply the rules to two runs')
    parser.add_argument('--control', action='append', type=Path, default=[], help='a run in another environment')
    parser.add_argument('--record', type=Path, default=VALIDATION, help='the validation record to write')
    parser.add_argument('--notes', type=Path, help="a JSON object of the record's account (made_by, evidence, "
                                                   'findings, history), merged into the record')
    args = parser.parse_args(argv)
    if args.products:
        result = run(args.products, args.case, verbose=True)
        text = json.dumps(result, separators=(',', ':'), default=_plain) + '\n'
        if args.out:
            args.out.write_text(text)
        else:
            sys.stdout.write(text)
        return 0
    if args.compare:
        lab_run, recorded_run = (json.loads(p.read_text()) for p in args.compare)
        controls = [json.loads(p.read_text()) for p in args.control]
        results = compare(lab_run, recorded_run, controls=controls)
        print(json.dumps({k: v['verdict'] for k, v in results['cases'].items()}, indent=1))
        recorded = recorded_products()
        record = dict(
            schema='worldlab.validation/0',
            check="Terluna's fixed-case benchmark of the array's flexible core (flexible_benchmark.json at 0800daaf), "
                  "stated as a lab case and run on the ported core",
            made=datetime.date.today().isoformat())
        record.update(json.loads(args.notes.read_text()) if args.notes else {})
        record.update(rules=RULES, results=results, runs={
            name: dict(environment=run_['environment'], products=run_['products'],
                       products_bit_identical=_bit_identical(run_, recorded) if run_['products'] == 'lab' else None,
                       total_wall_s=run_['total_wall_s'], total_process_cpu_s=run_['total_process_cpu_s'],
                       peak_process_rss_MiB=run_['peak_process_rss_MiB'], load_average=run_['load_average'])
            for name, run_ in (('lab_products', lab_run), ('recorded_products', recorded_run),
                               *((f'control_{c["products"]}_products', c) for c in controls))})
        args.record.write_text(json.dumps(record, indent=1, default=_plain) + '\n')
        return 0
    parser.error('give --products or --compare')
    return 2


if __name__ == '__main__':
    sys.exit(main())
