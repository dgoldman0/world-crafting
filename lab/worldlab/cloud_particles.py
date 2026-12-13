"""Offline cloud predictions from archived, optically active particle paths in the Open Moon box."""
from dataclasses import dataclass

import numpy as np


def _positive(value, *, zero=False):
    a = np.asarray(value, dtype=float)
    if not np.isfinite(a).all() or np.any(a < 0 if zero else a <= 0):
        raise ValueError("Invalid physical input")
    return a


def _share(value):
    a = _positive(value, zero=True)
    if np.any(a > 1.):
        raise ValueError("Expected a fraction")
    return a


def _divide(a, b):
    return np.divide(a, b, out=np.zeros_like(a), where=b > 0)


@dataclass(frozen=True)
class Particles:
    """Last axis in paths is liquid, cloud ice, snow (g/m²). Areas are ice and snow path/radius."""
    paths: np.ndarray
    areas: np.ndarray

    @property
    def frozen(self):
        return self.paths[..., 1:].sum(axis=-1)

    @property
    def fraction(self):
        return _divide(self.frozen, self.paths.sum(axis=-1))

    @property
    def radius(self):
        """Combined harmonic effective radius in micrometres. Zero denotes an ice-free layer."""
        return _divide(self.frozen, self.areas.sum(axis=-1))


def _location(temperature_k, depth_m, path_g_m2):
    """One grid interval per 5 K and per half decade of total in-cloud condensate in g/m³."""
    t, d, p = np.broadcast_arrays(_positive(temperature_k), _positive(depth_m), _positive(path_g_m2, zero=True))
    x = np.clip((t - 160.)/5., 0., 30.)
    y = np.clip(2.*np.log10(np.maximum(1.e-10, p/d)) + 20., 0., 22.)
    return x, y


def _smooth(n):
    v = np.arange(n, dtype=float)
    return np.exp(-.5*(v[:, None] - v)**2)


@dataclass(frozen=True)
class ParticleTable:
    """Masses and inverse-radius moments per gram of condensate, conditional on T and water content."""
    moments: np.ndarray

    @classmethod
    def fit(cls, temperature_k, depth_m, weight, species_g_m2, radii_um):
        """Weight each sample by its cloudy area. Fit exclusively to paths and particle sizes."""
        mass = _positive(species_g_m2, zero=True)
        sizes = _positive(radii_um)
        if mass.shape[-1:] != (3,) or sizes.shape != mass.shape[:-1]+(2,):
            raise ValueError("Expected three particle paths and two frozen radii per sample")
        x, y = _location(temperature_k, depth_m, mass.sum(axis=-1))
        if x.shape != mass.shape[:-1]:
            raise ValueError("Temperature and depth must match the samples")
        measure = np.broadcast_to(_positive(weight, zero=True), x.shape)
        index = (np.rint(x).astype(int)*23 + np.rint(y).astype(int)).ravel()
        area = mass[..., 1:]/sizes
        if not np.any(measure * area.sum(axis=-1) > 0):
            raise ValueError("The calibration requires cloudy samples with frozen particles")
        values = np.concatenate([mass, area], axis=-1)*measure[..., None]
        grid = []
        for v in np.moveaxis(values, -1, 0):
            binned = np.bincount(index, weights=v.ravel(), minlength=31*23)
            grid.append(_smooth(31) @ binned.reshape(31, 23) @ _smooth(23))
        moments = np.stack(grid, axis=-1)
        return cls(moments/moments[..., :3].sum(axis=-1, keepdims=True))

    def predict(self, temperature_k, depth_m, path_g_m2, *, frozen_share=None):
        """Interpolate the species split and area at fixed total path, optionally fixing phase."""
        x, y = _location(temperature_k, depth_m, path_g_m2)
        i = np.minimum(x.astype(int), 29)
        j = np.minimum(y.astype(int), 21)
        u, v = (x-i)[..., None], (y-j)[..., None]
        a = self.moments
        m = ((1.-u)*((1.-v)*a[i, j] + v*a[i, j+1])
             + u*((1.-v)*a[i+1, j] + v*a[i+1, j+1]))
        p = np.broadcast_to(path_g_m2, x.shape)[..., None]
        if frozen_share is not None:
            f = np.broadcast_to(_share(frozen_share), x.shape)[..., None]
            m[..., :1] = 1. - f
            m[..., 1:] = f*(m[..., 1:]/m[..., 1:3].sum(axis=-1, keepdims=True))
        return Particles(p*m[..., :3], p*m[..., 3:])


class CloudAnalogues:
    """Estimate coarse-layer occurrence and amount independently of the target cloud fields."""

    def __init__(self, temperature_k, specific_humidity, cover, mean_path_g_m2):
        from scipy.spatial import cKDTree

        features = self._features(temperature_k, specific_humidity)
        self.cover = _share(cover)
        self.path = _positive(mean_path_g_m2, zero=True)
        if self.cover.shape != features.shape[:2] or self.path.shape != self.cover.shape:
            raise ValueError("Expected column-by-level arrays with matching dimensions")
        if np.any((self.cover == 0) & (self.path > 0)):
            raise ValueError("Positive condensate requires cloud cover")
        self.trees = [cKDTree(layer) for layer in np.moveaxis(features, 1, 0)]

    @staticmethod
    def _features(t, q):
        t, q = _positive(t), _share(q)
        if t.ndim != 2 or t.shape != q.shape:
            raise ValueError("Expected matching temperature and humidity profiles")
        # Compare each level and its neighbours on fixed scales, with half weight on the neighbours.
        local = np.stack([t/5., np.log(np.maximum(q, 1.e-12))], axis=-1)
        padded = np.pad(local, ((0, 0), (1, 1), (0, 0)), mode='edge')
        return np.concatenate([local, .5*padded[:, :-2], .5*padded[:, 2:]], axis=-1)

    def predict(self, temperature_k, specific_humidity, *, neighbours=32):
        """Return cloudy fraction and conditional mean in-cloud path in g/m² on the calibration grid."""
        features = self._features(temperature_k, specific_humidity)
        if features.shape[1] != len(self.trees) or not 1 <= neighbours <= len(self.cover):
            raise ValueError("Check calibration grid and sample count")
        c, p = np.empty(features.shape[:2]), np.empty(features.shape[:2])
        for j, tree in enumerate(self.trees):
            _, index = tree.query(features[:, j], k=neighbours)
            rows = index.reshape(len(features), neighbours)
            c[:, j] = self.cover[rows, j].mean(axis=1)
            p[:, j] = self.path[rows, j].mean(axis=1)
        return c, _divide(p, c)
