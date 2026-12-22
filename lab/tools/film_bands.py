"""Write lab/arrays/film_bands.json: what each film of the array does to sunlight, colour by colour, from either face.

    PYTHONPATH=lab:python python lab/tools/film_bands.py

A film that stands behind another receives light the first has already filtered, so one share for the whole of sunlight
gives the wrong push and the wrong heat. This tabulates the reflected and the passed share of each band for titania on
silica at normal incidence, lit from the outer (titania) face and from the inner one. The recursion, the mixing rule,
the layers against reflection and the indices are those of python/protection/spectra/annulus_film.py, which rests on a
Terluna module outside the lab; the films' totals are checked against annulus_film.json in
lab/tests/test_array_tile.py.

Light below 210 nm, 0.02% of the whole, is taken as absorbed. Beyond 2,500 nm the tables end, as annulus_film.json's do.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SPECTRA = ROOT/'python/protection/spectra'
SOURCES = ROOT/'python/protection/sources'
OUT = ROOT/'lab/arrays/film_bands.json'
EDGES_NM = [210, 230, 250, 270, 290, 300, 310, 320, 330, 340, 350, 360, 370, 380, 390, 400, 420, 440, 460, 480, 500, 550,
            600, 650, 700, 750, 800, 900, 1000, 1100, 1200, 1400, 1600, 1800, 2000, 2250, 2500]
FILMS = [(.05, 2., True), (.05, 4., True), (.1, 2., True), (.1, 4., True), (.2, 4., True), (.1, 10., True),
         (.2, 10., True), (1., 10., True), (.1, 2., False), (.1, 4., False), (.2, 4., False), (1., 10., False)]


def recursion(wave_um, indices, thickness_um):
    """Reflected and passed shares of a stack of layers in vacuum at normal incidence."""
    n = [np.ones_like(wave_um, dtype=complex), *indices, np.ones_like(wave_um, dtype=complex)]
    r, t = (n[-2]-n[-1])/(n[-2]+n[-1]), 2*n[-2]/(n[-2]+n[-1])
    for j in range(len(indices)-1, -1, -1):
        phase = np.exp(2j*np.pi*n[j+1]*thickness_um[j]/wave_um)
        step, through = (n[j]-n[j+1])/(n[j]+n[j+1]), 2*n[j]/(n[j]+n[j+1])
        both = 1+step*r*phase**2
        t, r = through*t*phase/both, (step+r*phase**2)/both
    return np.abs(r)**2, np.abs(t)**2


def silica(wave_um):
    v = wave_um**2
    return np.sqrt(1+.6961663*v/(v-.0684043**2)+.4079426*v/(v-.1162414**2)+.8974794*v/(v-9.896161**2)).astype(complex)


def titania(wave_um):
    rows = [line.split() for line in (SOURCES/'TiO2_Siefke.yml').read_text().splitlines()]
    table = []
    for row in rows:
        if len(row) == 3:
            try:
                table.append([float(x) for x in row])
            except ValueError:
                pass
    w, n, k = np.array(table).T
    return np.interp(wave_um, w, n)+1j*np.interp(wave_um, w, k)


def half_mix(a, b):
    """Equal volumes of two materials, by the Lorentz-Lorenz rule."""
    mean = ((a*a-1)/(a*a+2)+(b*b-1)/(b*b+2))/2
    return np.sqrt((1+2*mean)/(1-mean))


def compute():
    wave = np.arange(210., 2500.+1e-9, .5)
    um = wave/1000
    table = np.loadtxt(SOURCES/'TSIS1_HSRS_stride100.csv', delimiter=',', skiprows=1)[:, :2].T
    sun = np.interp(wave, *table)
    product = json.loads((SPECTRA/'annulus_film.json').read_text())
    # Sunlight below 210 nm: the product's bands up to 200 nm, then the reference spectrum, level below its first point.
    short = np.arange(200., 210.+1e-9, .5)
    below = (sum(product['band_power_W_m2'][k] for k in ('xray_0.1_2.5', 'euv_2.5_121', 'lyman_alpha_121_122.5',
                                                         'fuv_122.5_175', '175_200'))
             + float(np.trapezoid(np.interp(short, *table), short)))
    whole = below+float(np.trapezoid(sun, wave))
    ar = json.loads((ROOT/'python/protection/results/results.json').read_text())['optics']['AR_layers_um']
    si, ti = silica(um), titania(um)
    porous, mixed = half_mix(np.ones_like(si), si), half_mix(si, ti)
    cells = [(wave >= lo) & (wave <= hi) for lo, hi in zip(EDGES_NM[:-1], EDGES_NM[1:])]
    power = np.array([np.trapezoid(sun[c], wave[c]) for c in cells])
    films = []
    for t_um, s_um, coated in FILMS:
        layers = [porous, si, mixed, ti, mixed, si, porous] if coated else [ti, si]
        depth = [ar[0], ar[1], ar[2], t_um, ar[3], s_um, ar[4]] if coated else [t_um, s_um]
        outer, through = recursion(um, layers, depth)
        inner, _ = recursion(um, layers[::-1], depth[::-1])
        row = next(r for r in product['films'] if (r['titania_um'], r['silica_um'], r['coated']) == (t_um, s_um, coated))
        share = lambda x: [round(float(np.trapezoid(x[c]*sun[c], wave[c])/p), 5) for c, p in zip(cells, power)]
        films.append(dict(titania_um=t_um, silica_um=s_um, coated=coated, kg_m2=row['areal_mass_g_m2']/1000,
                          reflected_outer=share(outer), reflected_inner=share(inner), passed=share(through)))
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    out = dict(schema='worldlab.film-bands/1', evidence=' '.join(__doc__.split('\n\n')[2].split()),
               reading_rule=('Weight each band by sunlight_share, whose rest up to 1 lies below 210 nm and is absorbed. '
                             'Light behind k like films is each band times passed**k. Shares are averages over a band, '
                             'at normal incidence.'),
               edges_nm=EDGES_NM, sunlight_share=[round(float(p/whole), 7) for p in power], films=films,
               inputs={p.name: digest(p) for p in (
                   SOURCES/'TiO2_Siefke.yml', SOURCES/'TSIS1_HSRS_stride100.csv', SPECTRA/'annulus_film.json',
                   ROOT/'python/protection/results/results.json')},
               producer=dict(file='lab/tools/film_bands.py', sha256=digest(Path(__file__))))
    return out


def main():
    out = compute()
    OUT.write_text(json.dumps(out).replace('}, {', '},\n{')+'\n')
    w = np.array(out['sunlight_share'])
    for f in out['films']:
        print(f['titania_um'], f['silica_um'], f['coated'], 'R %.5f T %.5f' % (w@f['reflected_outer'], w@f['passed']))


if __name__ == '__main__':
    main()
