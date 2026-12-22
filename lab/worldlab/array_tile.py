"""A tile described by its parts, sized until its loads and its mass agree.

A definition names what a designer chooses: the film and its carrier, patches along the edges whose reflectance can be
switched, the booms and cables that spread the sheet, the spinning rims that turn it, and the allowances they are drawn
to. `Setting` says where the tile flies: its orbit, the light, its neighbours' spacing and the rolls it has to make.
`size` works out the rest. The rolls and the light load the sheet; the load sets the tension that keeps the sag; the
tension sets the booms; the mass and its spread set the turning effort, which sets the rims and their power; and those
add mass. The round repeats until the mass settles.

The patches rest half switched, so that they can add light's push or take it away. Facing edges switched apart turn the
tile, all edges switched together shape its ring, and at rest they dim the light the film passes by half their gain.

The support is python/engineering/array_support.py's square of film on curved cable edges, four booms and a hub, built of
tubes whose walls are thick enough not to crumple. The booms may taper toward the corners, which is where tiles pass each
other closest. Ballast at the hub sets how far light stretches a tile's ring, and barely makes the tile harder to turn.
Each part names a material from lab/arrays/materials.json, and the report lists the parts that rest on assumed values.
Left open: wrinkles and creases, joints, unfolding, heat bending, vibration under the switching patches, ageing, and
the strength of the mounts.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
import json
import math
from pathlib import Path

import numpy as np

from engineering.array_support import SupportInfeasible, scalloped_support, wall_modulus
from engineering.array_tile import Material, membrane_coefficient
from shared.constants import SPEED_OF_LIGHT
from .array_energy import fields, number
from .array_film import Film, film, films_ahead
from .array_roll import around, shake, turning

MATERIALS = Path(__file__).resolve().parents[1]/'arrays/materials.json'
STEP_FACTOR = 2.               # an undamped sheet overshoots a sudden load by this
ROUNDS = 80


class TileFails(ValueError):
    """The parts cannot carry their own loads at these dimensions."""


@lru_cache(maxsize=1)
def materials():
    data = json.loads(MATERIALS.read_text())
    if data.get('schema') != 'worldlab.array-materials/1':
        raise ValueError('unsupported material table')
    return data['materials']


def _material(name, role):
    row = materials().get(name)
    if row is None or row['role'] != role:
        raise ValueError(f'{name!r} is no {role} material of the table')
    return Material(*(float(row[k]) for k in ('density_kg_m3', 'youngs_modulus_Pa', 'admissible_stress_Pa')))


@lru_cache(maxsize=None)
def tube_wall(name):
    """What the wall of a tube of this material crumples by, Pa."""
    row = materials()[name]
    if 'wall' not in row:
        raise ValueError(f'{name!r} states no wall, so no tube can be made of it')
    return wall_modulus(row['youngs_modulus_Pa'], *(row['wall'][k] for k in ('round_Pa', 'shear_Pa', 'poisson')))


@dataclass(frozen=True)
class Setting:
    """Where a tile flies and what its place asks of it."""
    gm: float
    radius_m: float
    flux_w_m2: float
    pitch_m: float                                     # between tiles along a ring
    row_m: float                                       # between rings at the sunward crossing
    shingle_deg: float
    rolls: tuple = field(default_factory=tuple)        # every extreme roll the tile has to be able to make

    @property
    def rate(self):
        return math.sqrt(self.gm/self.radius_m**3)


@dataclass
class Tile:
    name: str
    spec: dict
    film: Film
    mass_kg: dict
    film_area_m2: float
    clear_m: float                                     # side of the square that film fills without a gap
    half_depth_m: float                                # from the sheet to the furthest hardware on either side
    tip_half_depth_m: float                            # the same at the tile's corners, where its booms end
    inertia_kg_m2: tuple                               # about an axis in the sheet, about its normal
    loads: dict
    effort: dict
    support: dict
    assumed: list

    @property
    def total_kg(self):
        return sum(self.mass_kg.values())

    @property
    def loading_kg_m2(self):
        return self.total_kg/self.film_area_m2

    def along_across(self, setting):
        """How many times the film's length covers the spacing along a ring and between rings."""
        side = math.sqrt(self.film_area_m2)
        return side/setting.pitch_m, side/setting.row_m

    def case(self, mesh_divisions=8, retained_modes=6):
        """The support and tile entries that worldlab.array builds this same tile from, for its flexible flights."""
        spec, parts, area = self.spec, self.mass_kg, self.film_area_m2
        push, pull = (materials()[spec['support'][k]] for k in ('booms', 'cables'))
        keep = ('density_kg_m3', 'youngs_modulus_Pa', 'admissible_stress_Pa')
        support = dict(self.loads['support'], compression={k: push[k] for k in keep}, cable={k: pull[k] for k in keep})
        layers = {k: spec['film'][k] for k in ('titania_um', 'silica_um', 'coated')}
        window = layers == dict(titania_um=1., silica_um=10., coated=True)
        tile = dict(support=self.name, film=dict(catalogue='window') if window else dict(catalogue='annulus', **layers),
                    substrate_kg_m2=parts['carrier']/area, trim_hardware_kg_m2=parts['switched patches']/area,
                    hub_equipment_kg=self.total_kg-self.support['mass_kg']
                    - sum(parts[k] for k in ('film', 'carrier', 'switched patches')),
                    mesh_divisions=mesh_divisions, retained_modes=retained_modes)
        tile['dimmer'] = dict(share=spec['patches']['share']*spec['patches']['gain']/2, form='reflected')
        return {self.name: support}, {self.name: tile}


def _read(spec):
    fields(spec, ('side_m', 'film', 'carrier', 'patches', 'support', 'store', 'power', 'avionics_kg', 'growth'),
           ('job', 'ballast_kg'))
    fields(spec['film'], ('titania_um', 'silica_um', 'coated'))
    fields(spec['carrier'], ('material', 'kg_m2'))
    fields(spec['patches'], ('share', 'gain', 'kg_m2', 'switch_J_m2', 'switches_per_orbit'))
    fields(spec['support'], ('booms', 'cables', 'depth_m', 'bay_m', 'chord_radius_m', 'hub_m', 'edge_retreat_m',
                             'sag_m', 'give_m'), ('taper',))
    fields(spec['store'], ('rim', 'radius_m', 'rim_speed_m_s', 'mount_share', 'reserve'))
    fields(spec['power'], ('housekeeping_W', 'round_trip', 'cells_W_kg', 'converters_W_kg', 'battery_J_kg'))
    for part in ('carrier', 'patches', 'support', 'store', 'power'):
        for k, v in spec[part].items():
            if not isinstance(v, str):
                number(v, f'{part} {k}', positive=k != 'housekeeping_W')
    for k in ('side_m', 'avionics_kg', 'growth', 'ballast_kg'):
        number(spec.get(k, 0.), k, positive=k == 'side_m')
    if (max(spec['patches']['share'], spec['patches']['gain'], spec['power']['round_trip']) > 1
            or spec['store']['reserve'] < 1):
        raise ValueError('shares stop at 1 and a reserve starts there')
    return spec


def brightness(own, roll, setting, along, across):
    """What reaches the sheet round the orbit, as a share of full light meeting it square on: the square of the
    slant's cosine, less what the films ahead take. One power of the cosine is the light caught, the other the push
    along the normal."""
    u = around()
    slant = np.abs(np.cos(u)*np.cos(roll.free(u)))
    ahead = films_ahead(np.cos(u), along, across)
    return slant**2*(own.sunlight@(own.passed[:, None]**ahead))


def size(name, spec, setting):
    """The tile of this definition in this place."""
    spec = _read(spec)
    s, store, power, patch = (spec[k] for k in ('support', 'store', 'power', 'patches'))
    own = film(spec['film']).patched(patch['share']*patch['gain']/2)
    side, growth = float(spec['side_m']), 1+spec['growth']
    push, pull = _material(s['booms'], 'push'), _material(s['cables'], 'pull')
    carrier, rim = _material(spec['carrier']['material'], 'sheet'), _material(store['rim'], 'rim')
    pressure, rate = setting.flux_w_m2/SPEED_OF_LIGHT, setting.rate
    reflected, absorbed = (float(x) for x in own.shares())
    sheet = own.kg_m2+growth*(spec['carrier']['kg_m2']+patch['share']*patch['kg_m2'])
    shaken = max((shake(r, side, rate) for r in setting.rolls), default=0.)
    # The sheet bends under sunlight square on and its own inertia; the booms take the same shaking.
    load = STEP_FACTOR*(pressure*(2*reflected+absorbed)+sheet*shaken)
    tension = membrane_coefficient()*load*side**2/s['sag_m']
    built = dict(side_m=side, tension_N_m=tension, edge_retreat_m=s['edge_retreat_m'], boom_depth_m=s['depth_m'],
                 bay_m=s['bay_m'], chord_radius_m=s['chord_radius_m'], hub_side_m=s['hub_m'],
                 allowable_anchor_retreat_m=s['give_m'], allowable_lateral_deflection_m=s['give_m'],
                 membrane_normal_pressure_Pa=load, structural_acceleration_m_s2=STEP_FACTOR*shaken,
                 boom_taper=s.get('taper', 1.), tube_wall_modulus_Pa=tube_wall(s['booms']))
    dimensions = {k: v for k, v in built.items() if k not in ('side_m', 'tension_N_m', 'edge_retreat_m')}
    try:
        support = scalloped_support(side, tension, s['edge_retreat_m'], push, pull, **dimensions)
    except SupportInfeasible as error:
        raise TileFails(f'{name}: {error}') from error
    area = support['geometry']['retained_area_m2']
    clear = support['geometry']['guaranteed_centred_square_side_m']
    along, across = math.sqrt(area)/setting.pitch_m, math.sqrt(area)/setting.row_m
    # Patches lie in strips along the four edges. Two facing strips, one switched on, turn the sheet.
    strip = patch['share']*area/4
    lever = (clear-strip/clear)/2
    grip = 2*pressure*patch['gain']*strip*lever
    spread = support['geometry']['membrane_area_inertia_per_mass_m2']
    parts = {'film': own.kg_m2*area, 'carrier': growth*spec['carrier']['kg_m2']*area,
             'switched patches': growth*patch['share']*patch['kg_m2']*area, 'booms and hub': growth*support['mass_kg'],
             'avionics': growth*spec['avionics_kg'], 'ballast': float(spec.get('ballast_kg', 0.)), 'spinning rims': 0.,
             'power': 0.}
    in_sheet, about_normal = (sheet*area*spread[k][k]+growth*float(support['inertia_kg_m2'][k][k]) for k in (0, 2))
    hub_gyration = (s['hub_m']/2)**2
    for _ in range(ROUNDS):
        hub = sum(parts[k] for k in ('spinning rims', 'power', 'avionics', 'ballast'))
        inertia = in_sheet+hub*hub_gyration/2, about_normal+hub*hub_gyration
        turns = [turning(r, *inertia, rate, trim=grip*brightness(own, r, setting, along, across)) for r in setting.rolls]
        worst = {k: max((t[k] or 0. for t in turns), default=0.) for k in ('drift_N_m_s', 'store_N_m_s', 'torque_N_m',
                                                                           'trim_share')}
        capacity = store['reserve']*worst['store_N_m_s']
        rims = 3*capacity/(store['radius_m']*store['rim_speed_m_s'])*(1+store['mount_share'])
        spin = store['rim_speed_m_s']/store['radius_m']
        peak = worst['torque_N_m']*spin
        swing = capacity*spin/2
        period = 2*np.pi/rate
        switching = patch['share']*area*patch['switch_J_m2']*patch['switches_per_orbit']/period
        steady = power['housekeeping_W']+(1-power['round_trip'])*2*swing/period+switching
        supply = steady/power['cells_W_kg']+peak/power['converters_W_kg']+swing/power['battery_J_kg']
        new = {'spinning rims': growth*rims, 'power': growth*supply}
        change = sum(abs(new[k]-parts[k]) for k in new)
        parts.update(new)
        if change < 1e-9*sum(parts.values()):
            break
    else:
        raise TileFails(f'{name}: the rims and the mass they add grow without end')
    # Steady torque about the ring's pole: gravity on the leaning plate, and the push missing from the edge that lies
    # under the next tile, by day on one edge and by night on the other. They are added; their signs may differ.
    shingle, u = math.radians(setting.shingle_deg), around()
    lean = 3*rate**2*(inertia[1]-inertia[0])*math.sin(shingle)*math.cos(shingle)
    behind = [float(x) for x in own.shares(1.)]
    lost = 2*(reflected-behind[0])+absorbed-behind[1]
    lap = max(math.sqrt(area)-setting.pitch_m, 0.)
    missing = pressure*lost*lap*math.sqrt(area)*(math.sqrt(area)-lap)/2*float(np.mean(np.cos(u)**2))
    light = min((float(np.mean(brightness(own, r, setting, along, across))) for r in setting.rolls), default=.4)
    stress = tension/(spec['carrier']['kg_m2']/carrier.density_kg_m3)
    effort = dict(worst, capacity_N_m_s=capacity, grip_N_m=grip, pitch_torque_N_m=lean+missing,
                  pitch_share=(lean+missing)/(grip*light), rim_stress_share=rim.density_kg_m3*store['rim_speed_m_s']**2
                  / rim.admissible_stress_Pa, peak_W=peak, steady_W=steady)
    walls = [support[m][f'{part}_thin_wall_ratio'] for m in ('radial_boom', 'hub_member') for part in ('chord', 'post')]
    loads = dict(support=built, tension_N_m=tension, load_Pa=load, shake_m_s2=shaken,
                 carrier_stress_share=stress/carrier.admissible_stress_Pa,
                 sheet_period_s=math.sqrt(2)*side*math.sqrt(sheet/tension),
                 wall_over_radius=max(walls), thinnest_wall_over_radius=min(walls))
    named = dict(booms=s['booms'], cables=s['cables'], carrier=spec['carrier']['material'], rims=store['rim'])
    assumed = sorted(f'{part} ({m})' for part, m in named.items() if materials()[m]['evidence'] == 'assumed')
    half_depth = max(support['half_depth_m'], store['radius_m'])
    return Tile(name, spec, own, parts, area, clear, half_depth, support.get('tip_half_depth_m', support['half_depth_m']),
                inertia, loads, effort, support, assumed+['switched patches', 'power supply'])
