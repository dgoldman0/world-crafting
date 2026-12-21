"""Comparative roll and sail loading estimates, separate from the propagated flight."""
from __future__ import annotations

import math
import numpy as np

from shared.constants import SPEED_OF_LIGHT
from .array_energy import fields, number


def _fade(distance, ramp):
    return .5 - .5*np.cos(np.pi*np.clip(distance/ramp, 0., 1.))


def _roll(u, roll, service, ramp):
    """The roll at each angle from the sunward crossing, all in radians: none within the service arc or at the
    nodes, opposite signs on the day and night arcs, cosine ramps between."""
    a = np.abs(u)
    return roll*(_fade(a-np.pi/2, ramp) - _fade(a-service, ramp)*_fade(np.pi/2-a, ramp))


def roll_law(u, roll_deg, service_half_angle_deg, ramp_deg):
    """The checked roll law, its settings in degrees (`_roll`)."""
    roll, service, ramp = (math.radians(number(v, k)) for k, v in
                           dict(roll_deg=roll_deg, service_half_angle_deg=service_half_angle_deg, ramp_deg=ramp_deg).items())
    if roll > math.pi/2 or ramp <= 0 or service+2*ramp > math.pi/2:
        raise ValueError('roll angle or service ramp outside the orbit\'s geometry')
    return _roll(u, roll, service, ramp)


def _orbit(film, roll, service, ramp, samples, *, steering):
    """Mean eccentricity drive and plane rotation, in units of pressure/(loading*speed).

    Circular orbit in xy, parallel rays from +x, radial normal rolled around
    the velocity. Positive roll takes the normal toward -z. Opposite signs
    on the day and night arcs. The steering test rolls on the outgoing half.
    """
    u = ((np.arange(samples) + .5) / samples * 2 - 1) * np.pi
    c, s = np.cos(u), np.sin(u)
    chi = _roll(u, roll, service, ramp)
    if steering:
        chi *= (u > 0)*_fade(np.pi-np.abs(u), ramp)
    nx = c*np.cos(chi)
    absorbed = film.absorptance*np.abs(nx)
    reflected = 2*film.reflectance*np.abs(nx)*nx
    fr = -absorbed*c - reflected*np.cos(chi)
    ft = absorbed*s
    fn = reflected*np.sin(chi)
    # d e / dt = (2 f_t r_hat - f_r t_hat)/v. Plane turn = f_n r_hat/v.
    return float(np.mean(2*ft*s-fr*c)), np.mean([fn*c, fn*s], axis=1)


def loading_screen(case, types, gm, flux):
    """Compare equal eccentricity drive at one reference orbit with prescribed roll."""
    fields(case, ('window', 'annulus', 'radius_m', 'roll_deg', 'service_half_angle_deg',
                  'ramp_deg', 'steering_roll_deg'), ('required_turn_deg_per_day',))
    window, annulus = case['window'], case['annulus']
    if window == annulus or any(k not in types for k in (window, annulus)):
        raise ValueError('loading screen needs distinct window and annulus tile types')
    radius = number(case['radius_m'], 'radius_m', positive=True)
    roll, service, ramp, steer = [math.radians(number(case[k], k)) for k in
                                  ('roll_deg', 'service_half_angle_deg', 'ramp_deg', 'steering_roll_deg')]
    if max(roll, steer) > math.pi/2 or ramp <= 0 or service+2*ramp > math.pi/2:
        raise ValueError('roll angles or service ramps outside the comparison geometry')
    rows = {}
    for key in (window, annulus):
        tile = types[key]
        film, sigma = tile.film, tile.loading
        acceleration = flux / SPEED_OF_LIGHT / sigma
        rate = acceleration / math.sqrt(gm/radius)
        def estimates(n):
            drive, _ = _orbit(film, roll, service, ramp, n, steering=False)
            _, turn = _orbit(film, steer, service, ramp, n, steering=True)
            return drive, math.degrees(float(np.linalg.norm(turn))*rate)*86400
        coarse_drive, coarse_turn = estimates(2048)
        drive, reach = estimates(4096)
        row = dict(loading_kg_m2=sigma, drive_coefficient=drive, eccentricity_rate_s=drive*rate,
                   normal_acceleration_m_s2=film.pressure_coefficient*acceleration,
                   peak_side_acceleration_m_s2=4*film.reflectance*acceleration/(3*math.sqrt(3)),
                   steering_turn_deg_per_day=reach,
                   refinement_delta=dict(drive_coefficient=abs(drive-coarse_drive),
                                         steering_turn_deg_per_day=abs(reach-coarse_turn)))
        if 'required_turn_deg_per_day' in case:
            demand = number(case['required_turn_deg_per_day'], 'required_turn_deg_per_day')
            row['turn_margin_deg_per_day'] = reach - demand
        rows[key] = row
    w, a = rows[window], rows[annulus]
    allowance = (w['loading_kg_m2'] * a['drive_coefficient'] / w['drive_coefficient']
                 if w['drive_coefficient'] > 0 else None)
    return dict(tiles=rows, matched_annulus_kg_m2=allowance,
                annulus_difference_kg_m2=None if allowance is None else a['loading_kg_m2'] - allowance,
                assumptions='Circular unshadowed comparison at the initial irradiance, stellar direction in '
                            'the orbit plane. Prescribed symmetric roll for drive and one-sided roll for '
                            'steering. Plane turn is a magnitude. Flight uses the separate initial states.')
