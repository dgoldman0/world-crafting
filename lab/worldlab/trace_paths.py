"""Fit local methane and nitrous oxide increments for the warm, 15-layer Open Moon trial.

The spectral input is a set of black surface integrals of the difference in
transmission with the gases absent and present. Each profile has 120 paths
(i, j) in np.triu_indices(15) order and 71 source temperatures (50 to 400 K,
5 K spacing). The second integral is the derivative per ppm of methane.
Both use 22.598 ppm methane and 0.10 ppm nitrous oxide in dry air. Calibration
and numerical checks are specific to the weather and gas range of the trial.
"""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from .seas import GRAVITY

PIVOT = 22.598
METHANE = (22.59, 22.61)
KNOTS = np.arange(50., 401., 5.)
SOURCES = np.arange(140., 331.)
TOP, BOTTOM = np.triu_indices(15)
CROSS = np.triu_indices(3, 1)


def _profiles(temperature, humidity, pressure):
    t, q, p = (np.asarray(x, float) for x in (temperature, humidity, pressure))
    if (p.ndim != 1 or len(p) == 0 or t.shape != (len(p), 15) or q.shape != t.shape
            or any(not np.isfinite(x).all() for x in (t, q, p)) or np.any(p <= 0)
            or np.any(t < 140) or np.any(t > 330) or np.any(q >= 1)):
        raise ValueError('invalid warm trial profile')
    return t, np.maximum(0., q), p


def _features(ds, sigma, t, q, p):
    def paths(layer):
        sums = np.column_stack([np.zeros(len(p)), layer.cumsum(axis=1)])
        return sums[:, BOTTOM+1]-sums[:, TOP]

    water = q*ds*p[:, None]/GRAVITY
    mass = paths(water)
    # A 0.25 kg/m² offset regularises dry paths, including the top layer.
    denom = mass + .25
    mean_t = paths(t*ds)/paths(np.broadcast_to(ds, t.shape))
    return np.stack([np.log(denom), np.broadcast_to(p[:, None], mass.shape), mean_t,
                     paths(water*sigma)/denom, paths(water*q)/denom, paths(water*(t-270.))/denom,
                     t[:, BOTTOM]-t[:, TOP], mass/denom], axis=-1)


def _terms(x):
    # Intercept, eight centred inputs, then squares and cross-terms of the first three.
    x = np.clip(x, -4., 4.)
    return np.concatenate([np.ones_like(x[..., :1]), x, x[..., :3]**2,
                           x[..., CROSS[0]]*x[..., CROSS[1]]], axis=-1)


@dataclass(frozen=True)
class TraceFit:
    thickness: np.ndarray
    sigma: np.ndarray
    centre: np.ndarray
    scale: np.ndarray
    coef: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    curve: np.ndarray

    def __post_init__(self):
        fields = ((self.thickness, (15,)), (self.sigma, (15,)), (self.centre, (120, 8)),
                  (self.scale, (120, 8)), (self.coef, (120, 15, 3)), (self.lower, (120, 3)),
                  (self.upper, (120, 3)), (self.curve, (120, 5, len(SOURCES))))
        if any(a.shape != shape or not np.isfinite(a).all() for a, shape in fields):
            raise ValueError('incomplete path fit')
        _grid(self.thickness, self.sigma)
        if np.any(self.scale <= 0.) or np.any(self.lower > self.upper):
            raise ValueError('invalid score limits or scale')
        # Monotonicity and positivity at every corner imply both throughout
        # the box because the curve is affine in the scores and in methane.
        change = np.diff(self.curve, axis=2, prepend=0.)
        minimum = (change[:, 0] + np.minimum(change[:, 1:4]*self.lower[:, :, None],
                                             change[:, 1:4]*self.upper[:, :, None]).sum(1)
                   + np.minimum(change[:, 4]*(METHANE[0]-PIVOT), change[:, 4]*(METHANE[1]-PIVOT)))
        if np.any(minimum <= 0.):
            raise ValueError('source curves must be positive and increasing')

    def write(self, path: Path):
        """Write the little-endian stream read by the standalone trial module."""
        self.__post_init__()
        with path.open('xb') as out:
            def emit(x):
                np.asarray(x, dtype='<f8').tofile(out)

            out.write(b'WCPATH01')
            emit(self.thickness)
            emit(self.sigma)
            for k in range(120):
                for field in (self.centre[k], self.scale[k], self.coef[k].T,
                              self.lower[k], self.upper[k], self.curve[k].T):
                    emit(field)

    def increments(self, temperature, humidity, pressure, skin, transmission, methane):
        """Return the upward loss reduction and downward increase, both in W/m².

        Input order follows the climate model from top to surface. Use kelvin,
        kg/kg, Pa, kelvin, the cloud transmission of each layer and methane
        in ppm of dry air. Supply one methane concentration per batch.
        """
        t, q, p = _profiles(temperature, humidity, pressure)
        skin, tr = np.asarray(skin, float), np.asarray(transmission, float)
        if (skin.shape != p.shape or tr.shape != t.shape or not np.isfinite(skin).all()
                or np.any(skin < 140.) or np.any(skin > 330.) or not np.isfinite(tr).all()
                or np.any(tr < 0.) or np.any(tr > 1.) or not METHANE[0] <= methane <= METHANE[1]):
            raise ValueError('invalid surface temperature, cloud transmission or methane')
        features = _features(self.thickness, self.sigma, t, q, p)
        design = _terms((features-self.centre)*self.scale)
        score = np.clip(np.einsum('npc,pcr->npr', design, self.coef), self.lower, self.upper)
        temp = np.column_stack([t, skin])
        up, down = np.zeros_like(temp), np.zeros_like(temp)

        def emission(k, level):
            if level < 0:
                return 0.
            source = temp[:, level]
            low = np.minimum(329, source.astype(int))
            a = self.curve[k].T
            values = a[low-140] + (source-low)[:, None]*(a[low-139]-a[low-140])
            return values[:, 0] + (values[:, 1:4]*score[:, k]).sum(1) + (methane-PIVOT)*values[:, 4]

        for k, (i, j) in enumerate(zip(TOP, BOTTOM, strict=True)):
            mask = tr[:, i:j+1].prod(1)
            up[:, i] += mask*(emission(k, j+1)-emission(k, j))
            down[:, j+1] += mask*(emission(k, i)-emission(k, i-1))
        return up, down


def _grid(ds, sigma):
    half = ds.cumsum()
    if (ds.shape != (15,) or sigma.shape != (15,) or not np.isfinite(ds).all()
            or not np.isfinite(sigma).all() or abs(half[-1]-1.) > 1.e-10
            or np.any(sigma <= half-ds) or np.any(sigma >= half)):
        raise ValueError('invalid vertical grid')


def fit(half, sigma, temperature, humidity, pressure, spectra) -> TraceFit:
    """Calibrate from (profile, integral or derivative, path, source temperature).

    The fit uses three orthogonal variations in emission per path. A separate
    sample of profiles is needed to measure predictive errors before use.
    """
    t, q, p = _profiles(temperature, humidity, pressure)
    ds = np.diff(np.r_[0., np.asarray(half, float)])
    sigma = np.asarray(sigma, float)
    _grid(ds, sigma)
    spectra = np.asarray(spectra, float)
    if (len(t) < 16 or spectra.shape != (len(t), 2, 120, len(KNOTS))
            or not np.isfinite(spectra).all() or np.any(spectra < 0.)
            or np.any(np.diff(spectra[:, 0], axis=2) <= 0.)):
        raise ValueError('invalid spectral sample')
    table = spectra[:, 0].transpose(1, 0, 2)
    mean = table.mean(1)
    deviation = table-mean[:, None]
    # Equal relative weight per temperature from 140 through 325 K.
    u = np.linalg.svd(deviation[:, :, 18:56]/mean[:, None, 18:56], full_matrices=False)[0]
    scores = u[:, :, :3]*np.sqrt(len(t))
    modes = scores.transpose(0, 2, 1) @ deviation / len(t)
    curves = np.concatenate([mean[:, None], modes, spectra[:, 1].mean(0)[:, None]], axis=1)
    curve = CubicSpline(KNOTS, curves, axis=2)(SOURCES)
    low, high = scores.min(1), scores.max(1)
    margin = .2*(high-low)
    features = _features(ds, sigma, t, q, p)
    centre, scale = features.mean(0), 1./np.maximum(features.std(0), 1.e-9)
    design = _terms((features-centre)*scale).transpose(1, 0, 2)
    penalty = .1*np.eye(15)
    penalty[0, 0] = 0.
    transpose = design.transpose(0, 2, 1)
    coef = np.linalg.solve(transpose @ design + penalty, transpose @ scores)
    return TraceFit(ds, sigma, centre, scale, coef, low-margin, high+margin, curve)
