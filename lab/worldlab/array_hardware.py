"""Film selection, flexible tile construction and initial array geometry."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import math

import numpy as np
from scipy.spatial.transform import Rotation

from protection.dynamics.flexible_fleet import Body, canonical_hash
from protection.spectra import film_optics as films
from .array_energy import fields, number
from .array_environment import count, label, vector
from .array_structure import build_support, digest, structural_product


def _film(spec, spectrum):
    """Select mass and optical shares on the source spectrum or accept declared shares."""
    if not isinstance(spec, dict):
        raise ValueError('film must be an object')
    if spectrum == 'annulus_film.json':
        if spec.get('catalogue') == 'window':
            fields(spec, ('catalogue',))
            row = films.product()['window_stack']
            optics = films.window_stack()
        elif spec.get('catalogue') == 'annulus':
            fields(spec, ('catalogue', 'titania_um', 'silica_um', 'coated'))
            query = {k: spec[k] for k in ('titania_um', 'silica_um', 'coated')}
            if type(query['coated']) is not bool:
                raise ValueError('coated must be boolean')
            for name in ('titania_um', 'silica_um'):
                query[name] = float(number(query[name], name))
            optics = films.film(**query)
            row = next(r for r in films.product()['films'] if all(r[k] == v for k, v in query.items()))
        else:
            raise ValueError('select a window or annulus catalogue film')
        return optics, row['areal_mass_g_m2']/1000
    fields(spec, ('spectrum', 'source', 'reflectance', 'absorptance', 'transmittance', 'mass_kg_m2'))
    if spec['spectrum'] != spectrum:
        raise ValueError('film and star must have the same spectrum')
    shares = [number(spec[k], k) for k in ('reflectance', 'absorptance', 'transmittance')]
    return (films.FilmOptics(*shares, basis=spectrum, source=label(spec['source'], 'source')),
            number(spec['mass_kg_m2'], 'mass_kg_m2', positive=True))


@dataclass
class Tile:
    film: films.FilmOptics
    undimmed: films.FilmOptics
    product: dict
    body: Body
    summary: dict

    @property
    def loading(self):
        return self.summary['loading_kg_m2']


def build_tile(spec, supports, spectrum):
    fields(spec, ('support', 'film', 'substrate_kg_m2', 'trim_hardware_kg_m2', 'hub_equipment_kg',
                  'mesh_divisions', 'retained_modes'), ('dimmer', 'wheels', 'trim'))
    name = label(spec['support'], 'support')
    if name not in supports:
        raise ValueError(f'unknown support {name}')
    support = supports[name]
    undimmed, mass = _film(spec['film'], spectrum)
    film = undimmed
    if 'dimmer' in spec:
        dimmer = spec['dimmer']
        fields(dimmer, ('share', 'form'))
        number(dimmer['share'], 'share')
        film = films.with_dimmer(film, **dimmer)
    # The fleet reconstructs T as (1-A)-R. After the film's closure check,
    # express the opaque endpoint in that same order, including after dimming.
    if film.transmittance == 0 or film.reflectance > 1 - film.absorptance:
        film = replace(film, reflectance=1 - film.absorptance, transmittance=0.)
    # Keep the film, substrate and area-averaged trim in the benchmark's summation order.
    sheet = (mass + number(spec['substrate_kg_m2'], 'substrate_kg_m2')
             + number(spec['trim_hardware_kg_m2'], 'trim_hardware_kg_m2'))
    hub = float(number(spec['hub_equipment_kg'], 'hub_equipment_kg'))
    ref = dict(support=support, support_case_id=name, optics=film, sheet_areal_mass_kg_m2=sheet,
               side_m=support['geometry']['side_m'], hub_equipment_mass_kg=hub)
    hashes = dict(tile=canonical_hash(spec), support=canonical_hash(support))
    if spectrum == 'annulus_film.json':
        hashes['python/protection/spectra/annulus_film.json'] = digest(films.PRODUCT)
    product = structural_product(ref, count(spec['mesh_divisions'], 'mesh_divisions', 2),
                                 count(spec['retained_modes'], 'retained_modes'), input_hashes=hashes)
    options = {}
    if 'wheels' in spec:
        wheels = spec['wheels']
        fields(wheels, ('rotor_inertia_kg_m2', 'torque_limit_N_m', 'wheel_capacity_N_m_s'))
        options.update({key: vector(v, key) for key, v in wheels.items()})
    if 'trim' in spec:
        trim = spec['trim']
        fields(trim, ('trim_max_reflectivity', 'trim_fraction'))
        options.update({key: number(v, key) for key, v in trim.items()})
    body = Body.from_product(product, **options)
    meta = product['model']['metadata']
    nodal = np.asarray(meta['nodal_reference_inertia_kg_m2']) + body.extra_inertia
    distributed = np.asarray(meta['distributed_support_and_sheet_reference_inertia_kg_m2']) + body.extra_inertia
    # Columns give angular acceleration from three unit body torques, at rest.
    sensitivity = dict(nodal_kg_m2=nodal.tolist(), distributed_kg_m2=distributed.tolist(),
                       relative_error=float(np.linalg.norm(nodal-distributed)/np.linalg.norm(distributed)),
                       nodal_response_per_N_m=np.linalg.inv(nodal).tolist(),
                       distributed_response_per_N_m=np.linalg.inv(distributed).tolist())
    summary = dict(film=asdict(film), film_kg_m2=mass, sheet_kg_m2=sheet, hub_equipment_kg=hub,
                   support_kg=support['mass_kg'], thin_wall_screen=support['thin_wall_screen_passes'],
                   mass_kg=body.mass_kg, membrane_area_m2=meta['exact_membrane_area_m2'],
                   loading_kg_m2=body.mass_kg/meta['exact_membrane_area_m2'],
                   geometry_area_error=meta['area_relative_error'], inertia=sensitivity,
                   structural_sha256=product['model_sha256'], input_hashes=hashes,
                   retained_modes=body.k, unresolved=meta['unresolved'])
    return Tile(film, undimmed, product, body, summary)


def build_types(array, spectrum):
    fields(array, ('supports', 'tiles', 'groups'), ('loading',))
    if not isinstance(array['supports'], dict) or not isinstance(array['tiles'], dict):
        raise ValueError('supports and tiles must be mappings')
    supports = {}
    for name, spec in array['supports'].items():
        label(name, 'support')
        if not isinstance(spec, dict):
            raise ValueError('support must be an object')
        for key in ('compression', 'cable'):
            fields(spec[key], ('density_kg_m3', 'youngs_modulus_Pa', 'admissible_stress_Pa'))
            for k, v in spec[key].items():
                number(v, k, positive=True)
        for k, v in spec.items():
            if k not in ('compression', 'cable'):
                number(v, k)
        supports[name] = build_support(spec)
    return {label(name, 'tile'): build_tile(config, supports, spectrum)
            for name, config in array['tiles'].items()}


def _ring_states(ring, gm, n):
    """Circular initial states. Local x is along track, y normal to orbit and z radial."""
    fields(ring, ('radius_m', 'node_deg', 'inclination_deg', 'phase_deg', 'spacing_deg',
                  'shingle_deg', 'roll_deg'))
    radius = number(ring['radius_m'], 'radius_m', positive=True)
    node, inclination, phase = vector([ring[k] for k in ('node_deg', 'inclination_deg', 'phase_deg')], 'orbit')
    spacing, shingle, roll = vector([ring[k] for k in ('spacing_deg', 'shingle_deg', 'roll_deg')], 'attitude')
    rate = math.sqrt(gm/radius**3)
    plane = Rotation.from_euler('ZX', [node, inclination], degrees=True)
    tilt = Rotation.from_euler('XY', [roll, shingle], degrees=True)
    for i in range(n):
        frame = plane * Rotation.from_euler('z', phase+i*spacing, degrees=True)
        radial, tangent, normal = frame.as_matrix().T
        axes = Rotation.from_matrix(np.column_stack((tangent, normal, radial))) * tilt
        yield dict(position_m=radius*radial, velocity_m_s=radius*rate*tangent,
                   quaternion_wxyz=np.roll(axes.as_quat(), 1), omega_rad_s=axes.inv().apply(rate*normal))


def members(groups, types, environment, max_members):
    if not isinstance(groups, list) or not groups:
        raise ValueError('at least one group is required')
    remaining = count(max_members, 'max_members')
    names = set()
    for group in groups:
        fields(group, ('id', 'tile'), ('state', 'ring', 'count', 'control'))
        name = label(group['id'], 'group id')
        if name in names or label(group['tile'], 'tile') not in types:
            raise ValueError('duplicate group id or unknown tile')
        names.add(name)
        tile = types[group['tile']]
        n = count(group.get('count', 1), 'count')
        remaining -= n
        if remaining < 0:
            raise ValueError('array exceeds max_members for this evaluation')
        request = group.get('control', {})
        fields(request, (), ('force_world_N', 'torque_body_N_m'))
        control = {k: vector(v, k) for k, v in request.items()}
        if ('ring' in group) == ('state' in group):
            raise ValueError('give each group one ring or one state')
        if 'ring' in group:
            states = _ring_states(group['ring'], environment.gm, n)
        else:
            if n != 1:
                raise ValueError('a Cartesian initial state describes one tile')
            state = group['state']
            sizes = dict(position_m=3, velocity_m_s=3, quaternion_wxyz=4, omega_rad_s=3,
                         q=tile.body.k, qdot=tile.body.k, wheel_momentum_N_m_s=3)
            fields(state, ('position_m', 'velocity_m_s'), sizes)
            states = [{k: vector(v, k, sizes[k]) for k, v in state.items()}]
        for i, state in enumerate(states):
            if np.linalg.norm(state['position_m']) <= environment.radii[environment.origin] + tile.body.scale_m:
                raise ValueError('initial tile intersects the origin body envelope')
            yield dict(group=name, index=i, tile=group['tile']), tile.body, state, control
