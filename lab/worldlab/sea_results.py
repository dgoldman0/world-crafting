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


def mixed_depth(temperature, layers, threshold=.03, *, salinity=None):
    """First interface above a jump from surface density in kg/m³, capped at the bed.

    Temperature has trailing dimensions level, latitude and longitude. Layer
    thickness uses the actual partial bottom cells of the resting ocean.
    """
    h = np.asarray(layers)
    if h.ndim != 3 or h.shape != temperature.shape[-3:] or threshold <= 0 or np.any(h < 0):
        raise ValueError('layer mismatch')
    if salinity is not None and np.shape(salinity) != temperature.shape:
        raise ValueError('temperature and salinity mismatch')
    rho = density(temperature, 0. if salinity is None else salinity)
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

    def salinity(self, folder, start, saline):
        """Read the model's practical salinity and check the warm salt basin.

        The common ice code uses 0 °C. A salt cell with ice at any exchange,
        latent adjustment in any layer or a freezing surface is outside this
        comparison. In the absence of ice every adjustment is nonnegative,
        so a zero mean then implies zero adjustment on every step.
        """
        if (saline.shape != (32, 64) or saline.dtype != bool
                or not saline.any() or start < 0 or start % INTERVAL):
            raise ValueError('salinity mask or clock')
        if (np.any(self.initial[2, saline] <= 0) or np.any(self.state[:, 2, saline] <= 0)
                or np.any(self.mean[:, 7, saline] != 0) or np.any(self.mean[:, 10, saline] != 0)):
            raise ValueError('salt basin reached the freshwater freezing calculation')
        salt = np.empty_like(self.state[:, 2:])
        for i in range(len(salt)):
            step = start + (i+1)*INTERVAL
            raw = np.fromfile(folder/f'S.{step:010d}.data', '>f8')
            salt[i] = raw.reshape(len(DZ), 34, 64)[:, -2:0:-1, :]
        if not np.isfinite(salt).all() or np.any(salt < 0):
            raise ValueError('invalid salinity')
        if np.any(salt[:, :, ~saline] != 0):
            raise ValueError('salt escaped the selected basin')
        if np.any(salt[:, 0, saline] == 0):
            raise ValueError('missing surface salinity in the selected basin')
        return salt

    def salt_inventory(self, profiles, layers, area):
        """Area integral of practical salinity times volume at each record.

        Area weights select one basin. Resting thickness includes partial cells.
        Each rescaled layer takes its resting share of the current column volume
        per unit atmospheric area. The result uses the units of the area weights.
        """
        h, a = np.asarray(layers), np.asarray(area)
        if (profiles.shape != self.state[:, 2:].shape or h.shape != profiles.shape[1:]
                or a.shape != h.shape[1:] or not np.isfinite(h).all() or np.any(h < 0)
                or not np.isfinite(a).all() or np.any(a < 0) or not np.any(a > 0)):
            raise ValueError('invalid salt integration grid')
        wet = a > 0
        depth = h.sum(axis=0)[wet]
        volume = self.state[:, 1, wet]
        if np.any(depth <= 0) or np.any(volume <= 0):
            raise ValueError('salt inventory requires wet columns')
        return np.einsum('tkn,kn,tn,n->t', profiles[:, :, wet], h[:, wet]/depth, volume, a[wet])

    def balances(self):
        """Column storage less imposed flux. The local remainder includes lateral transport."""
        start = np.concatenate([self.initial[None, :2], self.state[:-1, :2]])
        heat, water = np.moveaxis((self.state[:, :2] - start)/(STEP * INTERVAL), 1, 0)
        imposed = self.mean[:, 0] + self.mean[:, 6] + self.mean[:, 7]
        return dict(storage_w_m2=heat, imposed_w_m2=imposed, remainder_w_m2=heat-imposed,
                    water_m_s=water, water_remainder_m_s=water-self.mean[:, 5])
