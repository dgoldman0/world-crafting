"""Build a small orbital array, screen the supplied energy budgets and sample a flight.

    PYTHONPATH=lab:python python -m worldlab.array lab/arrays/open_moon.json
"""
from __future__ import annotations

import argparse
from contextlib import closing, contextmanager, nullcontext
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import platform

import numpy as np
import scipy

from protection.dynamics.ephemeris import Ephemeris
from protection.dynamics.flexible_environment import sphere_occlusion
from protection.dynamics.flexible_fleet import Fleet, canonical_hash
from protection.dynamics.flexible_optics import receiver_rays
from .array_energy import check_energy, fields, number
from .array_environment import Environment, label, vector
from .array_hardware import build_types, members
from .array_loading import loading_screen
from .array_rings import fleet_heat, tie_budget
from .array_structure import _plain, digest


def _producers():
    root = Path(__file__).resolve().parents[2]
    names = ['lab/worldlab/array' + suffix + '.py' for suffix in
             ('', '_energy', '_environment', '_loading', '_rings', '_structure', '_hardware')]
    names += ['python/engineering/array_' + name + '.py' for name in ('flexible', 'support', 'tile')]
    names += ['python/protection/dynamics/' + name + '.py' for name in
              ('ephemeris', 'flexible_environment', 'flexible_fleet', 'flexible_optics')]
    names += ['python/shared/constants.json', 'python/shared/constants.py',
              'python/protection/spectra/film_optics.py']
    return {name: digest(root/name) for name in names}


def _receivers(target):
    fields(target, ('radius_m', 'receivers_m', 'max_transmission', 'min_clearance_m'))
    radius = number(target['radius_m'], 'target radius_m', positive=True)
    number(target['min_clearance_m'], 'min_clearance_m')
    if number(target['max_transmission'], 'max_transmission') > 1:
        raise ValueError('max_transmission must be a fraction')
    if not isinstance(target['receivers_m'], list) or not target['receivers_m']:
        raise ValueError('supply at least one receiver')
    points = np.array([vector(p, 'receiver') for p in target['receivers_m']])
    if (np.linalg.norm(points, axis=1) > radius).any():
        raise ValueError('receiver outside target radius')
    return points


def _sample(fleet, receivers, env, t, y):
    """Separate the array's ray transmission from occultation by other bodies."""
    df = env.at(t)
    rays, weights = df['directions'], df['weights']
    evaluation = fleet.evaluate(t, y)
    diagnostics = fleet.diagnostics(t, y)
    trace = receiver_rays(evaluation['meshes'], np.repeat(receivers, len(rays), axis=0),
                          np.tile(rays, (len(receivers), 1)))
    through = trace['energy_transmittance'].reshape(len(receivers), -1)
    coverage = trace['geometric_covered'].reshape(through.shape)
    # Receiver probes form an abstract target volume, including points within
    # the reference body. An eclipse by another body is distinct from array cover.
    blockers = [p for p in df['occluders'] if p['name'] != env.origin]
    visible = sphere_occlusion(receivers, rays, blockers)
    controls = evaluation['controls']
    return dict(time_s=float(t), irradiance_w_m2=df['irradiance_w_m2'],
                coverage=np.clip(coverage @ weights, 0., 1.).tolist(),
                transmission=np.clip(through @ weights, 0., 1.).tolist(),
                unocculted_source_fraction=(visible @ weights).tolist(),
                transmission_with_eclipses=((through*visible) @ weights).tolist(),
                clearance_lower_bound_m=diagnostics['clearance_lower_bound_m'],
                maximum_slope=diagnostics['max_slope'], max_deformation_m=diagnostics['max_deformation_m'],
                wheel_utilization=diagnostics['wheel_utilization'],
                total_photon_force_N=evaluation['photon_result']['total_force'].tolist(),
                position_m=[s['position_m'].tolist() for s in evaluation['states']],
                velocity_m_s=[s['velocity_m_s'].tolist() for s in evaluation['states']],
                force_residual_N=[float(np.linalg.norm(c['force_residual_N'])) for c in controls],
                torque_residual_N_m=[float(np.linalg.norm(c['torque_residual_N_m'])) for c in controls])


@dataclass
class BuiltArray:
    environment: Environment
    types: dict
    fleet: Fleet
    initial: np.ndarray
    receivers: np.ndarray
    report: dict

    def analyse(self):
        """Evaluate the entire requested interval or retain the available partial trajectory."""
        spec = self.report['scenario']
        params = dict(spec['numerics'])
        del params['source_rings']
        sol = self.fleet.integrate(self.initial, **params)
        rows = [_sample(self.fleet, self.receivers, self.environment, t, y)
                for t, y in zip(sol.t, sol.y.T)]
        worst, time, index = max((value, r['time_s'], i) for r in rows
                                 for i, value in enumerate(r['transmission']))
        gap = min((r['clearance_lower_bound_m'] for r in rows
                   if r['clearance_lower_bound_m'] is not None), default=None)
        target = spec['target']
        clearance = ('single_member' if gap is None else 'resolved_at_samples'
                      if gap > 0 and gap >= target['min_clearance_m'] else 'unresolved')
        return dict(self.report, flight=dict(
            completed=bool(sol.completed_duration), reason=sol.stop_reason, end_s=rows[-1]['time_s'],
            worst_transmission=worst, time_s=time, receiver=index,
            sampled_transmission_excess=max(0., worst-target['max_transmission']),
            transmission_status='exceeded' if worst > target['max_transmission'] else (
                'within_at_samples' if sol.completed_duration else 'unresolved'),
            minimum_clearance_lower_bound_m=gap, clearance=clearance, samples=rows,
            scope='Sampled broadband rays and mesh envelope bounds. Gaps between samples, ultraviolet '
                  'protection, continuous clearance and hardware feasibility remain unverified.'))


@contextmanager
def build(spec, *, max_members=32):
    """Keep any pinned ephemeris open while the caller examines or flies the array."""
    fields(spec, ('schema', 'id', 'environment', 'target', 'array', 'numerics', 'energy'), ('fleet',))
    spec = deepcopy(spec)
    if spec['schema'] != 'worldlab.orbital-array/1':
        raise ValueError('unsupported array schema')
    label(spec['id'], 'scenario')
    settings = spec['numerics']
    fields(settings, ('source_rings', 'duration_s', 'output_step_s', 'max_step_s', 'rtol', 'atol'))
    for key in ('duration_s', 'output_step_s', 'max_step_s', 'rtol', 'atol'):
        number(settings[key], key, positive=True)
    receivers = _receivers(spec['target'])
    declared = check_energy(spec['energy']) if 'fleet' not in spec else None
    array, world = spec['array'], spec['environment']
    if not isinstance(world, dict) or not isinstance(world.get('bodies'), dict):
        raise ValueError('environment needs a bodies mapping')
    epoch = datetime.fromisoformat(world['epoch_tdb'])
    if epoch.tzinfo is not None:
        raise ValueError('epoch_tdb must be an unzoned TDB calendar date')
    native = any('de440s' in body['state'] for body in world['bodies'].values())
    if native and world['frame'] != 'ICRF':
        raise ValueError('use ICRF for DE440s')
    with closing(Ephemeris(epoch=world['epoch_tdb'])) if native else nullcontext() as eph:
        env = Environment(world, settings['duration_s'], settings['source_rings'], ephemeris=eph)
        initial_flux = env.at(0.)['irradiance_w_m2']
        env.at(env.duration)
        types = build_types(array, env.spectrum)
        fleet_report = (fleet_heat(spec['fleet'], types, initial_flux, env.radii[env.origin])
                        if 'fleet' in spec else None)
        energy = declared or check_energy(tie_budget(spec['energy'], fleet_report))
        ids, bodies, states, requests = zip(*members(array['groups'], types, env, max_members))
        fleet = Fleet(bodies, controller=lambda t, i, state: requests[i], **env.fleet_options())
        y0 = fleet.initial_state(states)
        inputs = dict(scenario=canonical_hash(spec), environment=canonical_hash(world),
                      sources=_producers(), kernel=eph.manifest['sha256'] if eph else None,
                      models={k: v.product['model_sha256'] for k, v in types.items()},
                      numpy=np.__version__, scipy=scipy.__version__, python=platform.python_version())
        report = dict(schema='worldlab.array-analysis/1', scenario=spec, inputs=inputs,
                      key=canonical_hash(inputs), members=list(ids),
                      tiles={k: v.summary for k, v in types.items()},
                      fleet_mass_kg=sum(b.mass_kg for b in bodies), energy=energy,
                      energy_source=('Beam and glow agree with the fleet of tiles, other returns as declared'
                                     if fleet_report else
                                     'Declared scenario fluxes, unchecked against the tiles'),
                      fleet=fleet_report,
                      flight=None)
        if 'loading' in array:
            if array['loading']['radius_m'] <= env.radii[env.origin]:
                raise ValueError('loading comparison orbit inside origin body')
            report['loading'] = loading_screen(array['loading'], types, env.gm, initial_flux)
        yield BuiltArray(env, types, fleet, y0, receivers, report)


def _unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError(f'duplicate field {k}')
        result[k] = v
    return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('scenario', type=Path)
    p.add_argument('--build-only', action='store_true', help='check hardware and budgets, omit propagation')
    p.add_argument('--max-members', type=int, default=32, help='local evaluation size guard')
    p.add_argument('--out', type=Path, help='new report file, default stdout')
    args = p.parse_args(argv)
    try:
        scenario = json.loads(args.scenario.read_text(), object_pairs_hook=_unique)
        with build(scenario, max_members=args.max_members) as case:
            result = case.report if args.build_only else case.analyse()
            text = json.dumps(result, indent=2, allow_nan=False, default=_plain)
        if args.out:
            with args.out.open('x') as output:
                output.write(text + '\n')
        else:
            print(text)
        flight = result['flight']
        if flight and not flight['completed']:
            return 3
        verdicts = [result['energy']['status']]
        if flight:
            verdicts += [flight['transmission_status'], flight['clearance']]
        return 1 if {'exceeded', 'unresolved'} & set(verdicts) else 0
    except (ValueError, TypeError, KeyError, OSError, ArithmeticError) as e:
        p.error(str(e))


if __name__ == '__main__':
    raise SystemExit(main())
