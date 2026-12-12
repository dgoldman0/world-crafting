"""An independent particle size estimate for the offline Open Moon radiation trials."""

import numpy as np


def frozen_fraction(temperature_k):
    """Complement of the source liquid fraction in IFS cycle 48r1, part IV, equation 7.6."""
    t = np.asarray(temperature_k, dtype=float)
    if not np.isfinite(t).all() or np.any(t <= 0):
        raise ValueError("Temperature must be positive and finite")
    return 1. - np.clip((t-250.16)/23., 0., 1.)**2


def ice_radius_um(temperature_k, ice_g_m3):
    """Japan Meteorological Agency (2025), chapter 3, equation 3.2.34, after Sun (2001).

    In the equal-path construction each ice patch has the layer's in-cloud
    condensate concentration. The radiation calculation skips ice-free patches.
    """
    t, water = np.broadcast_arrays(np.asarray(temperature_k, float), np.asarray(ice_g_m3, float))
    if not (np.isfinite(t).all() and np.isfinite(water).all() and np.all(t > 0) and np.all(water >= 0)):
        raise ValueError("Expected positive temperature and nonnegative ice water content")
    f = 1.2351 + .0105*(t - 273.15)
    a = 45.8966 * water**.2214
    b = .7957 * water**.2535
    return np.clip(.838167*f*(a+b*(t-83.15)), 13., 130.)
