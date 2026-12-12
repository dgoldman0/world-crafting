"""Diagnostic in-cloud condensate in the 15-layer Open Moon radiation experiment."""
from dataclasses import dataclass

import numpy as np

from .open_moon_optics import frozen_fraction

_TEMPERATURE = np.arange(160., 316., 5.)
_COVER = np.arange(6)*.2
_SHAPE = len(_TEMPERATURE), len(_COVER)


def _finite(x, *, lower=0., upper=np.inf):
    a = np.asarray(x, dtype=float)
    if np.any(~np.isfinite(a) | (a < lower) | (a > upper)):
        raise ValueError("Physical input outside range")
    return a


def parcel_loss(temperature_k, specific_humidity, pressure_pa, dp_pa, gas_constant):
    """Water fraction available over one layer of dilute saturated ascent, scaled by q/qs."""
    t, q, p, dp, rd = np.broadcast_arrays(
        _finite(temperature_k, lower=100., upper=400.), _finite(specific_humidity, upper=1.),
        _finite(pressure_pa), _finite(dp_pa), _finite(gas_constant))
    if np.any((p == 0.) | (dp == 0.) | (rd == 0.)):
        raise ValueError("Positive pressure, thickness and gas constant required")
    rv = 461.5
    fraction = frozen_fraction(t)
    latent = 2.5e6 + 3.34e5*fraction
    liquid = 611.2*np.exp(2.5e6/rv*(1./273.16 - 1./t))
    ice = 611.2*np.exp(2.834e6/rv*(1./273.16 - 1./t))
    e = np.minimum((1.-fraction)*liquid + fraction*ice, .5*p)
    epsilon = rd/rv
    qs = epsilon*e/(p-(1.-epsilon)*e)
    slope = (rd + latent*qs/t)/(1004. + latent**2*qs/(rv*t*t))
    lift = qs*np.maximum(0., latent/(rv*t)*slope - 1.)*dp/p
    return lift*np.minimum(q/qs, 1.)


def _kernel(grid, width):
    return np.exp(-.5*((grid[:, None]-grid)/width)**2)


@dataclass(frozen=True)
class Retention:
    """Fraction of the parcel source retained after dilution, fallout and export."""
    fraction: np.ndarray

    def __post_init__(self):
        a = _finite(self.fraction, upper=1.).copy()
        if a.shape != _SHAPE:
            raise ValueError("Expected a 32 by 6 grid of fractions")
        a.flags.writeable = False
        object.__setattr__(self, 'fraction', a)

    @classmethod
    def fit(cls, temperature_k, cover, potential_g_m2, mask_fraction, mean_path_g_m2):
        """Fit to observed path per grid area and available path per cloudy area.

        Interpolated cover locates bins. In training only, the area of the union of
        cloudy subcolumns in the layer weights the potential in the denominator.
        """
        t, c, potential, area, path = np.broadcast_arrays(
            _finite(temperature_k, lower=100., upper=400.), _finite(cover, upper=1.),
            _finite(potential_g_m2), _finite(mask_fraction, upper=1.), _finite(mean_path_g_m2))
        use = c > 0.
        if not np.any(use & (area*potential > 0.)):
            raise ValueError("No cloudy training area with a positive source")
        if np.any((area == 0.) & (path > 0.)):
            raise ValueError("Positive path outside the cloud mask")
        i = np.clip(np.rint((t[use]-160.)/5.), 0., 31.).astype(int)
        index = i*6 + np.rint(5*c[use]).astype(int)
        kt, kc = _kernel(_TEMPERATURE, 5.), _kernel(_COVER, .14)

        def smooth(values):
            totals = np.bincount(index, weights=values[use], minlength=32*6)
            return kt @ totals.reshape(_SHAPE) @ kc

        return cls(np.minimum(smooth(path)/np.maximum(smooth(area*potential), 1.e-150), 1.))

    def predict(self, temperature_k, cover, potential, *, extend_clear=False):
        """In-cloud amount, in the supplied units of potential. Clear layers contribute zero.

        For a separate mask experiment, extend_clear evaluates the zero-cover bin
        when an externally measured cloud occurs away from the layer midpoint.
        """
        t, c, source = np.broadcast_arrays(
            _finite(temperature_k, lower=100., upper=400.), _finite(cover, upper=1.), _finite(potential))
        x, y = np.clip((t-160.)/5., 0., 31.), 5.*c
        i, j = np.minimum(30, x.astype(int)), np.minimum(4, y.astype(int))
        u, v = x-i, y-j
        f = self.fraction
        low = (1.-v)*f[i, j] + v*f[i, j+1]
        high = (1.-v)*f[i+1, j] + v*f[i+1, j+1]
        amount = source*((1.-u)*low + u*high)
        return amount if extend_clear else np.where(c > 0., amount, 0.)

    def control(self, particles, *, diagnose):
        """Format cloud_column.dat with two moments for the combined frozen population."""
        m = _finite(particles.moments)
        if m.shape != (31, 23, 5):
            raise ValueError("Expected the 31 by 23 particle table")
        moments = np.stack([m[..., 1:3].sum(-1), m[..., 3:].sum(-1)], axis=-1)
        if np.any(moments <= 0.):
            raise ValueError("Frozen mass and inverse-radius moment must both be positive")
        rows = [f"1 {2 if diagnose else 1}"]
        for table in (self.fraction, moments.reshape(-1, 2)):
            rows.extend(" ".join(format(x, ".17g") for x in row) for row in table)
        return "\n".join(rows) + "\n"
