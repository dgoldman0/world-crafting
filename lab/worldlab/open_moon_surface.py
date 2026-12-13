"""Fixed land maps for the two cool Open Moon continuations.

All reflectances refer to snow-free surfaces. The ground classes, terrestrial
analogues and limits of the transfer are described in open_moon_trials.md.
"""
import io
import re
import tarfile

import numpy as np

SOIL = ("andesitefine", "yellowsand", "yellowloam", "yellowloam", "yellowloam", "yellowloam")
SAMPLES = (*dict.fromkeys(SOIL), "basaltsolid", "USGSaspenforest")
REPRESENTATIVE = np.array([.028, .12, .331, .572, .802, 1.776])
SATURATION = np.array([0., 0., 0., .5, 1., 1.])


def spectrum_bands(wavelength, reflectance):
    """Integrate on the archive grid in micrometres under a 5772 K Planck spectrum."""
    w = np.asarray(wavelength, dtype=float)
    r = np.asarray(reflectance, dtype=float)
    if (w.ndim != 1 or w.size < 3 or w.shape != r.shape or not np.all(np.diff(w) > 0)
            or not np.all(np.isfinite(w)) or not np.all(np.isfinite(r))
            or not (0 < w[0] < .75 < w[-1]) or .75 not in w or r.min() < 0 or r.max() > 1):
        raise ValueError("Expected increasing wavelengths including 0.75 and fractional reflectance")
    flux = w**-5 / np.expm1(14387.7735383 / (w * 5772.))
    return np.array([np.trapezoid((flux*r)[use], w[use]) / np.trapezoid(flux[use], w[use])
                     for use in (w <= .75, w >= .75)])


def sample_bands(archive):
    """Read the five terrestrial analogues directly from the pinned ExoPlaSim archive."""
    root = "exoplasim-3.4.2/exoplasim/"
    with tarfile.open(archive) as tar:
        source = tar.extractfile(root + "surfacespecs.py").read().decode()
        grid = re.search(r"wvl = np.array\(\[(.*?)\]\)", source, re.S).group(1)
        w = np.fromstring(grid, sep=",")
        result = {}
        for name in SAMPLES:
            content = tar.extractfile(root + f"basespecs/{name}.npy").read()
            v = np.load(io.BytesIO(content), allow_pickle=False)
            result[name] = spectrum_bands(w, v * .01 if v.max() > 1.5 else v)
    return result


def cover_fractions():
    """Plant cover, tree share of plants and green share of herbs in the six climate classes."""
    a = REPRESENTATIVE
    plant = .02 + .98 / (1 + (.22/a)**2.2)
    plant[2] = (1/3 + .60)/2
    return plant, 1/(1 + (.6/a)**3), 1/(1 + (.35/a)**2)


def fixed_bands(classes, mare, bands, *, crust_ratio, saturation=SATURATION):
    """Mix two bands per land cell. Mare and saturation are fractions.

    The crust occupies 85% of gaps in arid and semi-arid cells. Its optical
    contrast is the only difference between the paired land experiments.
    """
    ids, frac, wet = np.asarray(classes), np.asarray(mare), np.asarray(saturation)
    if (ids.dtype.kind not in "iu" or ids.shape != frac.shape or np.any((ids < 0) | (ids > 5))
            or wet.shape != (6,) or not 0 <= crust_ratio <= 1
            or not np.all((frac >= 0) & (frac <= 1)) or not np.all((wet >= 0) & (wet <= 1))):
        raise ValueError("Invalid surface class or fraction")
    data = np.array([bands[name] for name in SAMPLES], dtype=float)
    if data.shape != (len(SAMPLES), 2) or not np.all((data >= 0) & (data <= 1)):
        raise ValueError("Expected fractional reflectances in two bands per sample")
    plant, trees, green = (v[:, None] for v in cover_fractions())
    grass = (1-green)*[.15, .35] + green*[.09, .30]
    canopy = trees*bands["USGSaspenforest"] + (1-trees)*grass
    highland = np.array([bands[name] for name in SOIL])
    bare = highland[ids] + frac[..., None]*(bands["basaltsolid"] - highland[ids])
    crust = .85*((ids == 1) | (ids == 2))
    ground = bare * ((1 - .5*wet[ids])*(1 - crust*(1-crust_ratio)))[..., None]
    return plant[ids]*canopy[ids] + (1-plant[ids])*ground
