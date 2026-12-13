"""Read the 64 by 32 lunar sea exchange. All rates use the atmosphere cell area."""
from dataclasses import dataclass

import numpy as np

from .seas import DZ, STEP

N_MEAN = 11
N_STATE = 2 + len(DZ)
INTERVAL = 143


def density(temperature_c, salinity=0.):
    """Zero-pressure part of MITgcm's JMD95Z, kg/m³. Salinity uses its practical scale."""
    t = np.asarray(temperature_c, dtype=float)
    s = np.asarray(salinity, dtype=float)
    if np.any(s < 0) or not np.isfinite(s).all() or not np.isfinite(t).all():
        raise ValueError('invalid water properties')
    evaluate = np.polynomial.polynomial.polyval
    fresh = evaluate(t, (999.842594, .06793952, -.00909529, .0001001685, -1.120083e-6, 6.536332e-9))
    linear = evaluate(t, (.824493, -.0040899, 7.6438e-5, -8.2467e-7, 5.3875e-9))
    root = evaluate(t, (-.00572466, .00010227, -1.6546e-6))
    return fresh + s*(linear + np.sqrt(s)*root + .00048314*s)


def mixed_depth(temperature, layers, threshold=.03):
    """First interface above a jump from surface density in kg/m³, capped at the bed.

    Temperature has trailing dimensions level, latitude and longitude. Layer
    thickness uses the actual partial bottom cells of the resting ocean.
    """
    h = np.asarray(layers)
    if h.ndim != 3 or h.shape != temperature.shape[-3:] or threshold <= 0 or np.any(h < 0):
        raise ValueError('layer mismatch')
    rho = density(temperature)
    change = (rho - rho[..., :1, :, :]) >= threshold
    return np.sum(h * ~np.maximum.accumulate(change, axis=-3), axis=-3)


def hour_angle(top_down):
    """Longitude east of the subsolar meridian, radians in [-pi, pi)."""
    n = top_down.shape[-1]
    lon = 2*np.pi*np.arange(n)/n
    harmonic = np.sum(top_down.mean(axis=-2)*np.exp(1j*lon), axis=-1)
    if not np.isfinite(harmonic).all() or np.any(abs(harmonic) < 1.e-8):
        raise ValueError('sun direction undefined')
    return (lon - np.angle(harmonic)[..., None] + np.pi) % (2*np.pi) - np.pi


@dataclass
class Exchange:
    initial: np.ndarray
    mean: np.ndarray
    state: np.ndarray

    @classmethod
    def read(cls, path, records=120):
        """Full, equal-length intervals only. One initial state precedes the means."""
        raw = np.fromfile(path, dtype='>f8').reshape(-1, 32, 64)
        if records <= 0 or len(raw) != N_STATE + records*(N_STATE+N_MEAN) or not np.isfinite(raw).all():
            raise ValueError('incomplete or nonfinite sea series')
        blocks = raw[N_STATE:].reshape(records, N_MEAN + N_STATE, 32, 64)
        return cls(raw[:N_STATE], blocks[:, :N_MEAN], blocks[:, N_MEAN:])

    def balances(self):
        """Column storage less imposed flux. The local remainder includes lateral transport."""
        start = np.concatenate([self.initial[None, :2], self.state[:-1, :2]])
        heat, water = np.moveaxis((self.state[:, :2] - start)/(STEP * INTERVAL), 1, 0)
        imposed = self.mean[:, 0] + self.mean[:, 6] + self.mean[:, 7]
        return dict(storage_w_m2=heat, imposed_w_m2=imposed, remainder_w_m2=heat-imposed,
                    water_m_s=water, water_remainder_m_s=water-self.mean[:, 5])
