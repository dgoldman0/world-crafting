"""How a tile rolls round its orbit, the side its neighbours leave free, and what the roll asks of the tile.

A tile's normal starts radial, leans along the motion by the shingle angle and rolls about the direction of motion.
Rings of one side of a stack lie further out the further they lean, so a tile may roll its normal away from the stack's
middle, by day and by night: any angle opens the gap. The other way, a roll closes on the next ring. A ring that stands
above the middle by day stands below it by night, so the free side turns over at the nodes. A roll is written here with
the free side positive. In the axes of a ring leaning toward the star the normal is cos(chi) radial - sin(chi) pole, and
`angle` gives chi.

Three rolls may add. `night_deg` is one slow roll over the far half. `day_deg` is one over each part of the sunward half
outside the service arc. `night_back` is a small roll of the far half toward the crowded side: it is given as the share
of the ring-to-ring height by which it closes the gap, so the closing never exceeds that share anywhere on the orbit.
All three stop at the nodes, where rings of every lean cross.

The turning effort follows from the tile's angular momentum in axes fixed in space. Gravity turns a rolled plate, and
over an orbit part of that turning adds up in one direction; light has to take it out. The rest swings back and forth
in the spinning store.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np

from engineering.array_support import normal_acceleration_coefficients
from .array_energy import fields, number

STEPS = 1440
NIGHT_BACK_FADE = .3           # cos of the angle from the node's side below which the back roll fades out


def around(steps=STEPS):
    """Angles from the sunward crossing along the motion, at the middle of equal steps."""
    return 2*np.pi*(np.arange(steps)+.5)/steps - np.pi


def free_roll(u, night_rad, day_rad, night_back, service_rad):
    """The roll toward the free side, radians, at angles from the sunward crossing. The settings may be arrays."""
    u = np.abs(u)
    c = np.abs(np.cos(u))
    rise = np.clip((u-service_rad)/(np.pi/2-service_rad), 0., 1.)
    back = np.arcsin(night_back*c**2/(c**3+NIGHT_BACK_FADE**3))
    return np.where(u > np.pi/2, night_rad*c**2-back, day_rad*np.sin(np.pi*rise)**2)


@dataclass(frozen=True)
class Roll:
    service_deg: float = 25.
    night_deg: float = 0.
    day_deg: float = 0.
    night_back: float = 0.

    def __post_init__(self):
        if number(self.service_deg, 'service_deg') >= 80:
            raise ValueError('the service arc leaves no room for a roll')
        if max(number(self.night_deg, 'night_deg'), number(self.day_deg, 'day_deg')) > 90:
            raise ValueError('a roll stops at 90 degrees')
        if number(self.night_back, 'night_back') > .3:
            raise ValueError('night_back is a small share of the height between rings')

    @classmethod
    def read(cls, spec):
        fields(spec, (), ('service_deg', 'night_deg', 'day_deg', 'night_back'))
        return cls(**spec)

    def free(self, u):
        """The roll toward the free side, radians: the normal leans away from the stack's middle."""
        return free_roll(np.asarray(u, float), math.radians(self.night_deg), math.radians(self.day_deg), self.night_back,
                         math.radians(self.service_deg))

    def angle(self, u, lean_sign=1.):
        """chi for a ring leaning toward (+1) or away from (-1) the star's side of the stack."""
        return lean_sign*np.where(np.cos(u) > 0, 1., -1.)*self.free(u)


def closest(u, free, radial_m, height_m, side_m, shingle_rad):
    """The least distance between a tile's plane and those of the next ring out or in on its side of the stack, for any
    slip along the track. `radial_m` and `height_m` part the two rings at the sunward crossing. The planes are parallel;
    the shingle lets a slip of up to a side bring them closer."""
    lift = np.abs(np.cos(u))*height_m*np.sin(free)
    return (radial_m*np.cos(free)+lift)*math.cos(shingle_rad) - side_m*math.sin(shingle_rad)


def frames(u, chi):
    """Radial, along, pole, and the tile's normal, in axes fixed in space with the sunward crossing along x."""
    c, s, o = np.cos(u), np.sin(u), 0*u
    radial, along, pole = np.stack([c, s, o], -1), np.stack([-s, c, o], -1), np.stack([o, o, o+1], -1)
    return radial, along, pole, np.cos(chi)[:, None]*radial - np.sin(chi)[:, None]*pole


def turning(roll, transverse_kg_m2, normal_kg_m2, rate_rad_s, trim=None):
    """What one orbit of the roll asks of a tile with these moments of inertia.

    `drift_N_m_s` is the angular momentum gravity leaves in the tile each orbit, which light has to remove. With `trim`,
    the largest torque light can give about the direction of motion at each step (N m), `trim_share` is the part of it
    this takes, and `store_N_m_s` the most the spinning store holds at once, from its best starting value; without trim
    the removal is taken as steady. `torque_N_m` is the largest torque on the store."""
    u = around()
    dt = 2*np.pi/STEPS/rate_rad_s
    slope = lambda x: (np.roll(x, -1, 0)-np.roll(x, 1, 0))/(2*dt)
    chi = roll.angle(u)
    radial, along, pole, normal = frames(u, chi)
    spin = rate_rad_s*pole + slope(chi)[:, None]*along
    extra = normal_kg_m2-transverse_kg_m2
    body = transverse_kg_m2*spin + extra*np.sum(normal*spin, -1)[:, None]*normal
    gravity = 3*rate_rad_s**2*extra*np.sum(normal*radial, -1)[:, None]*np.cross(radial, normal)
    drift = gravity.sum(0)*dt
    size = float(np.linalg.norm(drift))
    share = None
    if size == 0:
        relief = 0*gravity
    elif trim is None:
        relief = np.broadcast_to(drift/(STEPS*dt), gravity.shape)
    else:
        lever = along@(drift/size)
        work = float(np.sum(trim*lever**2)*dt)
        if work <= 0:
            raise ValueError('light gives no torque to unload the store')
        relief = (size/work*trim*lever)[:, None]*along
        share = float(size/work*np.abs(lever)[trim > 0].max())
        relief = relief + (drift-relief.sum(0)*dt)/(STEPS*dt)      # the part across the drift, zero for an even roll
    held = np.cumsum(gravity-relief, 0)*dt - body
    held = held-(held.max(0)+held.min(0))/2
    return dict(drift_N_m_s=size, mean_unloading_N_m=size/(STEPS*dt), trim_share=share,
                store_N_m_s=float(np.linalg.norm(held, axis=1).max()),
                torque_N_m=float(np.linalg.norm(slope(body)-gravity, axis=1).max()),
                spin_rad_s=float(np.linalg.norm(spin, axis=1).max()))


def shake(roll, side_m, rate_rad_s):
    """The largest acceleration across a square tile's plane, at its corners, from its roll, its orbit and gravity's
    change over its width, m/s2."""
    u = around()
    dt = 2*np.pi/STEPS/rate_rad_s
    slope = lambda x: (np.roll(x, -1, 0)-np.roll(x, 1, 0))/(2*dt)
    chi = roll.angle(u)
    spin = np.stack([slope(chi), rate_rad_s*np.cos(chi), -rate_rad_s*np.sin(chi)], -1)     # along, across, normal
    radial = np.stack([0*u, np.sin(chi), np.cos(chi)], -1)
    c = normal_acceleration_coefficients(spin, slope(spin), radial, rate_rad_s**2)
    return float(np.abs(c).sum(-1).max())*side_m/2
