"""Construct the same structural products for the historical and configurable arrays."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_support(spec):
    from engineering.array_support import scalloped_support
    from engineering.array_tile import Material
    params = dict(spec)
    compression = Material(**params.pop('compression'))
    cable = Material(**params.pop('cable'))
    value = scalloped_support(compression_material=compression, cable_material=cable, **params)
    return json.loads(json.dumps(value, default=_plain))


def _plain(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f'{type(value)} has no JSON form')


def structural_product(ref: dict, mesh_divisions: int, retained_modes: int, *, input_hashes=None) -> dict:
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
    producer['lab/worldlab/array_structure.py'] = digest(Path(__file__))
    if input_hashes is None:
        producer['lab/worldlab/array_benchmark.py'] = digest(Path(__file__).with_name('array_benchmark.py'))
        input_hashes = {'python/protection/spectra/annulus_film.json': digest(python / 'protection/spectra/annulus_film.json')}
    return dict(schema='terluna.engineering.array-flexible/1', model=payload, model_sha256=canonical_hash(payload),
                producer_hashes=producer,
                input_hashes=input_hashes,
                evidence='Explicit numerical reduced-model input, built by the lab from declared inputs; '
                         'no empirical material or hardware validation.')
