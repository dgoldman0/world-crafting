"""The paper's figures, each drawn from an extract in paper/data/ (paper/figures/extract.py writes them).

    python3 paper/figures/figures.py            # from the repository root; writes paper/figures/fig*.pdf and .png
"""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, NullFormatter

from style import (AQUA, AXIS, BLUE, CONTEXT, FULL, HALF, INK, INK2, MUTED, ORANGE, RED, load, save)


def label(ax, x, y, text, **kw):
    kw.setdefault('color', INK2)
    kw.setdefault('fontsize', 7.5)
    ax.annotate(text, (x, y), **kw)


def fig_regimes():
    """Where found and constructed worlds sit against the ratios the models' Earth values depend on."""
    rows = load('worlds')['rows']
    fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 2.9), gridspec_kw=dict(wspace=0.32))
    offsets = {'Earth': (6, -9), 'Mars': (6, 2), 'Titan': (6, -3), 'Venus': (6, -3), 'Breathable Moon 1.2 atm': (7, -3),
               'Mars at 1 bar': (6, -3)}
    names_a = {'Breathable Moon 1.2 atm': 'Open Moon\n(1.2 and 1.0 atm)'}
    for r in rows:
        if r['kind'] == 'illustrative':          # Earth's bulk properties, longer solar days: right panel only
            b.scatter([r['solar_day_days']], [r['g_m_s2']], s=22, color='white', edgecolor=CONTEXT, linewidth=1.1, zorder=3)
            continue
        moon = r['name'].startswith('Breathable Moon')
        colour = BLUE if moon else CONTEXT
        size = 34 if moon else 26
        face = colour if (r['kind'] == 'found' or moon) else 'white'
        for ax, x, y in ((a, r['h_over_r'], r['column_mass_over_earth']), (b, r['solar_day_days'], r['g_m_s2'])):
            if ax is b and r['name'] == 'Mars at 1 bar':     # same day and gravity as present Mars, drawn filled there
                continue
            ax.scatter([x], [y], s=size, color=face, edgecolor=colour, linewidth=1.2, zorder=3)
        if r['name'] in offsets:
            dx, dy = offsets[r['name']]
            label(a, r['h_over_r'], r['column_mass_over_earth'], names_a.get(r['name'], r['name']), xytext=(dx, dy),
                  textcoords='offset points', ha='left', va='center' if moon else 'baseline', color=INK if moon else INK2)
        names_b = {'Breathable Moon 1.2 atm': 'Open Moon', 'Mars': 'Mars, present and at 1 bar'}
        if r['name'] in names_b or r['name'] in ('Earth', 'Titan', 'Venus'):
            if r['name'] == 'Venus':                 # below its point, clear of the 243-day planet's marker
                label(b, r['solar_day_days'], r['g_m_s2'], 'Venus', xytext=(0, -7), textcoords='offset points',
                      ha='center', va='top', color=INK2)
                continue
            label(b, r['solar_day_days'], r['g_m_s2'], names_b.get(r['name'], r['name']), xytext=(6, -3) if not moon else (-6, 5),
                  textcoords='offset points', ha='left' if not moon else 'right', color=INK if moon else INK2)
    earth = next(r for r in rows if r['name'] == 'Earth')
    a.axvline(earth['h_over_r'], color=AXIS, lw=0.8, zorder=1)
    a.axhline(1.0, color=AXIS, lw=0.8, zorder=1)
    label(a, earth['h_over_r'] * 1.08, 330, "PlaSim's horizon air mass of 35 holds here", ha='left', va='top', color=MUTED,
          fontsize=7)
    label(a, 0.19, 0.85, "Earth's column:\nthe broadband fits' range", ha='right', va='top', color=MUTED, fontsize=7)
    a.set(xscale='log', yscale='log', xlim=(8e-4, 0.25), ylim=(5e-3, 400),
          xlabel='Scale height over radius, H/R', ylabel="Mass per unit area, relative to Earth's")
    a.set_title('Geometry and column', pad=6)
    b.axvline(1.0, color=AXIS, lw=0.8, zorder=1)
    b.axhline(9.80665, color=AXIS, lw=0.8, zorder=1)
    label(b, 40.0, 9.80665, 'Earth parameters, longer days', xytext=(0, 7), textcoords='offset points', ha='center',
          va='bottom', color=INK2)
    label(b, 1.08, 1.0, "PlaSim's per-day\nformulas hold", ha='left', va='bottom', color=MUTED, fontsize=7)
    b.set(xscale='log', yscale='log', xlim=(0.5, 400), ylim=(0.9, 14),
          xlabel='Solar day (Earth days)', ylabel='Surface gravity (m s$^{-2}$)')
    b.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}'))
    b.yaxis.set_minor_formatter(NullFormatter())
    b.set_yticks([1, 2, 5, 10])
    b.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}'))
    b.set_title('Day and gravity', pad=6)
    save(fig, 'fig_regimes')


def fig_sun_clock():
    runs = load('sun_clock')['runs']
    old, new = runs['A28_dim5'], runs['A28_dim5_sun_test']
    fig, ax = plt.subplots(figsize=(HALF + 0.4, 2.3))
    ax.axhline(1.0, color=AXIS, lw=0.8, zorder=1)
    ax.plot(old['lon_deg'], old['relative'], color=ORANGE, zorder=3)
    ax.scatter(old['lon_deg'][::2], old['solang_relative'][::2], s=7, color='white', edgecolor=INK2, linewidth=0.6, zorder=4)
    ax.plot(new['lon_deg'], new['relative'], color=BLUE, zorder=3)
    i = int(np.argmax(old['relative']))
    label(ax, old['lon_deg'][i], old['relative'][i], "PlaSim's clock", xytext=(-6, 2), textcoords='offset points', ha='right')
    label(ax, 300, 1.012, 'synodic clock', ha='center', va='bottom')
    label(ax, 4, 1.115, "circles: PlaSim's\narithmetic alone", ha='left', va='center', color=MUTED, fontsize=7)
    ax.set(xlim=(0, 360), xticks=range(0, 361, 90), xlabel='Longitude (° E)', ylabel='Sunlight over its row mean')
    ax.set_title('Sunlight along the equator', pad=6)
    save(fig, 'fig_sun_clock')


def fig_slant():
    d = load('slant')
    el = np.asarray(d['elevation_deg'])
    fig, ax = plt.subplots(figsize=(HALF + 0.4, 2.3))
    flat = np.asarray([f if f < 1e299 else np.nan for f in d['flat']])
    keep = el >= 2.0
    ax.plot(el[keep], flat[keep], color=CONTEXT, zorder=2, label='flat column, 1/μ')
    ax.plot(el, d['plasim'], color=ORANGE, zorder=3, label="PlaSim's formula (Earth's)")
    ax.plot(el, d['moon_water'], color=BLUE, zorder=3, label='Moon, water vapour')
    ax.plot(el, d['moon_air'], color=AQUA, zorder=3, label='Moon, well-mixed air')
    for series in (d['plasim'], d['moon_water'], d['moon_air']):
        ax.annotate(f'{series[0]:.1f}', (el[0], series[0]), xytext=(3, 0), textcoords='offset points', ha='left', va='center',
                    color=INK2, fontsize=7, bbox=dict(boxstyle='square,pad=0.1', fc='white', ec='none'), zorder=6)
    ax.legend(loc='upper right', handlelength=1.4)
    ax.set(yscale='log', xlim=(0, 30), ylim=(0.9, 80), xlabel='Solar elevation (°)', ylabel='Slant path over vertical path')
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:g}'))
    ax.set_title('Low-Sun path stretch', pad=6)
    save(fig, 'fig_slant')


def fig_layers():
    rows = load('layers')['rows']
    rows = [r for r in rows if r['layer'] != 'Whole column']
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(HALF + 0.4, 2.6))
    for yi, r in zip(y, rows):
        lo, hi = min(r['line_by_line'], r['as_run'], r['with_bands']), max(r['line_by_line'], r['as_run'], r['with_bands'])
        ax.plot([lo, hi], [yi, yi], color=AXIS, lw=0.8, zorder=1)
    ax.scatter([r['as_run'] for r in rows], y, s=26, color=ORANGE, edgecolor='white', linewidth=1.0, zorder=3, label='PlaSim as run')
    ax.scatter([r['with_bands'] for r in rows], y, s=26, color=BLUE, edgecolor='white', linewidth=1.0, zorder=4,
               label='PlaSim with CO$_2$ and O$_2$')
    ax.scatter([r['line_by_line'] for r in rows], y, s=30, marker='D', color=INK, edgecolor='white', linewidth=1.0, zorder=5,
               label='line by line')
    ax.set_yticks(y, [r['layer'] for r in rows])
    ax.tick_params(axis='y', length=0)
    ax.set(xlabel='Absorbed sunlight (W m$^{-2}$)', xlim=(-0.5, 20))
    ax.grid(axis='y', visible=False)
    ax.legend(loc='upper right', handletextpad=0.2, borderaxespad=0.2)
    ax.set_title('Sunlight absorbed by GCM layer', pad=6)
    save(fig, 'fig_layers')


def fig_repairs():
    """Each repair's change to the global-mean surface temperature, coloured by its class, beside sensitivity and lab studies."""
    from matplotlib.patches import Patch
    rows = load('repairs')['rows']
    repairs = [r for r in rows if not r['kind'].startswith(('test', 'lab'))]
    tests = [r for r in rows if r['kind'].startswith('test')]
    labs = [r for r in rows if r['kind'].startswith('lab')]
    order = repairs + tests + labs
    y = np.arange(len(order))[::-1].astype(float)
    y[len(repairs):] -= 0.72                                         # gap before sensitivity tests
    y[len(repairs) + len(tests):] -= 0.72                            # gap before full-light lab studies
    face = {
        'general': BLUE,
        'method': AQUA,
        'calibration': ORANGE,
        'general with a calibration': BLUE,
        'test: calibration with a general repair': ORANGE,
        'test: setting': CONTEXT,
        'lab: cloud physics': BLUE,
        'lab: surface': CONTEXT,
        'lab: ocean': AQUA,
        'lab: ocean transient': 'white',
    }
    hatch = {
        'general with a calibration': ORANGE,
        'test: calibration with a general repair': BLUE,
        'lab: ocean transient': AQUA,
    }
    lo, hi = -8.6, 14.0
    fig, ax = plt.subplots(figsize=(FULL, 4.45))
    plt.rcParams['hatch.linewidth'] = 1.4
    for yi, r in zip(y, order):
        v = r['change_k']
        shown = max(v, lo)                                           # the first calibration runs off the scale
        transient = r['kind'] == 'lab: ocean transient'
        ax.barh(yi, shown, height=0.58, color=face[r['kind']], zorder=3,
                hatch='////' if r['kind'] in hatch else None,
                edgecolor=hatch.get(r['kind'], 'none'),
                linewidth=0.9 if transient else 0)
        if 'range_k' in r:
            rlo, rhi = r['range_k']
            ax.plot([rlo, rhi], [yi, yi], color=INK, lw=1.3, zorder=5)
            ax.plot([rlo, rlo], [yi - 0.14, yi + 0.14], color=INK, lw=1.0, zorder=5)
            ax.plot([rhi, rhi], [yi - 0.14, yi + 0.14], color=INK, lw=1.0, zorder=5)
            ax.annotate(f'+{rlo:.2f} to +{rhi:.2f} K', (rhi, yi), xytext=(4, 0),
                        textcoords='offset points', ha='left', va='center', color=INK2, fontsize=7)
            continue
        if shown != v:                                               # labelled inside the bar, which runs to the axis edge
            ax.annotate(f'{v:+.1f} K or more, off the scale'.replace('-', '−'), (lo, yi), xytext=(4, 0),
                        textcoords='offset points', ha='left', va='center', color=INK, fontsize=7)
            continue
        if transient:
            txt = f'{v:+.2f} K (transient)'.replace('-', '−')
        elif r['label'].startswith('Seawater vs fresh'):
            txt = f'{v:+.2f} K (+0.82 K in basin)'
        else:
            txt = f'{v:+.2f} K'.replace('-', '−')
        ax.annotate(txt, (v, yi), xytext=(4 if v >= 0 else -4, 0), textcoords='offset points',
                    ha='left' if v >= 0 else 'right', va='center', color=INK2, fontsize=7)
    ax.axvline(0, color=INK2, lw=0.8, zorder=4)
    names = [r['label'].replace('CO2 and O2', 'CO₂ and O₂').replace('Pole-Aitken', 'Pole–Aitken') for r in order]
    ax.set_yticks(y, names)
    ax.tick_params(axis='y', length=0)
    ax.grid(axis='y', visible=False)
    hdr_bbox = dict(boxstyle='square,pad=0.12', fc='white', ec='none')
    ax.text(lo, y[0] + 0.56, 'Repairs, in the order made', color=INK, fontsize=7.5, fontweight='bold',
            va='bottom', bbox=hdr_bbox, zorder=5)
    ax.text(lo, y[len(repairs)] + 0.56, 'Sensitivity tests', color=INK, fontsize=7.5, fontweight='bold',
            va='bottom', bbox=hdr_bbox, zorder=5)
    ax.text(lo, y[len(repairs) + len(tests)] + 0.56, 'Full-light lab studies (15-level, 1,800 s step)', color=INK,
            fontsize=7.5, fontweight='bold', va='bottom', bbox=hdr_bbox, zorder=5)
    handles = [
        Patch(facecolor=BLUE, label='General repair or cloud law'),
        Patch(facecolor=AQUA, label='Method or coupled seas'),
        Patch(facecolor='white', edgecolor=AQUA, hatch='////', linewidth=0.9, label='Transient ocean response'),
        Patch(facecolor=ORANGE, label='Calibration'),
        Patch(facecolor=BLUE, edgecolor=ORANGE, hatch='////', linewidth=0, label='Two classes in one step'),
        Patch(facecolor=CONTEXT, label='Setting or surface varied'),
    ]
    ax.legend(handles=handles, loc='upper right', fontsize=6.9, handlelength=1.4, borderaxespad=0.2)
    ax.set(xlim=(lo, hi), ylim=(y[-1] - 0.65, y[0] + 1.25), xlabel='Change in the global-mean surface temperature (K)')
    save(fig, 'fig_repairs')


def fig_coupled_seas():
    """Global surface temperature and deep-ocean heat uptake below 243 m across 20 years after MITgcm basin coupling."""
    d = load('coupled_seas')
    fc = d['fresh_circulating']
    fi = d['fresh_isolated']
    sc = d['saline_circulating']
    si = d['saline_isolated']
    slab_c = d['slab_phase_size_mean_c']

    fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 2.75), gridspec_kw=dict(wspace=0.32))

    # Left panel: global surface temperature
    a.axhline(slab_c, color=MUTED, lw=0.9, ls='--', zorder=1)
    a.plot([r['year_of_coupling'] for r in fi], [r['surface_c'] for r in fi],
           color=ORANGE, zorder=3)
    a.plot([r['year_of_coupling'] for r in fc], [r['surface_c'] for r in fc],
           color=BLUE, zorder=3)
    a.scatter([sc[-1]['year_of_coupling']], [sc[-1]['surface_c']], s=28, marker='D',
              color='white', edgecolor=INK, linewidth=1.1, zorder=5)
    a.scatter([si[-1]['year_of_coupling']], [si[-1]['surface_c']], s=28, marker='D',
              color='white', edgecolor=INK, linewidth=1.1, zorder=5)

    label(a, 20.2, slab_c + 0.14, f'50 m slab mean ({slab_c:.2f} °C)', ha='right', va='bottom',
          color=MUTED, fontsize=6.8)
    label(a, 20.2, 10.50, 'Isolated columns\n(all fresh)', ha='right', va='top',
          color=ORANGE, fontsize=7.0)
    label(a, 20.0, 7.62, 'Circulating basins\n(all fresh)', ha='right', va='center',
          color=BLUE, fontsize=7.0)
    label(a, 2.0, sc[-1]['surface_c'], 'Seawater yr 2:\n8.66 °C (basin)',
          xytext=(24, 18), textcoords='offset points', ha='left', va='center', color=INK2, fontsize=6.8,
          arrowprops=dict(arrowstyle='-', color=AXIS, lw=0.7, shrinkA=0, shrinkB=4))
    label(a, 2.0, si[-1]['surface_c'], 'Seawater yr 2:\n10.94 °C (isolated)',
          xytext=(10, -24), textcoords='offset points', ha='left', va='top', color=INK2, fontsize=6.7,
          arrowprops=dict(arrowstyle='-', color=AXIS, lw=0.7, shrinkA=0, shrinkB=4))

    a.set(xlim=(0.5, 20.8), ylim=(7.0, 11.75), xticks=[1, 5, 10, 15, 20],
          xlabel='Years after coupling (years 61–80)',
          ylabel='Global surface temperature (°C)')
    a.set_title('Surface temperature', pad=6)

    # Right panel: deep-ocean heat uptake below 243 m
    b.axhline(0.0, color=AXIS, lw=0.8, zorder=1)
    b.plot([r['year_of_coupling'] for r in fi], [r['deep_w_m2'] for r in fi],
           color=ORANGE, zorder=3)
    b.plot([r['year_of_coupling'] for r in fc], [r['deep_w_m2'] for r in fc],
           color=BLUE, zorder=3)
    b.scatter([sc[-1]['year_of_coupling']], [sc[-1]['deep_w_m2']], s=28, marker='D',
              color='white', edgecolor=INK, linewidth=1.1, zorder=5)
    b.scatter([si[-1]['year_of_coupling']], [si[-1]['deep_w_m2']], s=28, marker='D',
              color='white', edgecolor=INK, linewidth=1.1, zorder=5)

    label(b, 2.0, sc[-1]['deep_w_m2'], 'Seawater yr 2:\n+36.4 W m$^{-2}$',
          xytext=(30, 8), textcoords='offset points', ha='left', va='center', color=INK2, fontsize=6.8,
          arrowprops=dict(arrowstyle='-', color=AXIS, lw=0.7, shrinkA=0, shrinkB=4))
    label(b, 20.0, fc[-1]['deep_w_m2'], '+11.1 W m$^{-2}$ at yr 20\n(4.50→8.35 °C deep)',
          xytext=(-4, 28), textcoords='offset points', ha='right', va='bottom', color=BLUE, fontsize=6.9,
          arrowprops=dict(arrowstyle='-', color=AXIS, lw=0.7, shrinkA=0, shrinkB=3))
    label(b, 19.6, 2.8, 'Isolated columns (0.8–1.0 W m$^{-2}$)',
          ha='right', va='bottom', color=ORANGE, fontsize=6.9)

    b.set(xlim=(0.5, 20.8), ylim=(-2.0, 45.5), xticks=[1, 5, 10, 15, 20],
          xlabel='Years after coupling (years 61–80)',
          ylabel='Storage below 243 m (W m$^{-2}$)')
    b.set_title('Deep-ocean heat uptake', pad=6)
    save(fig, 'fig_coupled_seas')


def fig_gap():
    cases = load('gap45n')['cases']
    ctl, side = cases['ring_45n_corrected'], cases['ring_45n_corrected_sideways']
    names = [f"{L['km'][0]:.1f}–{L['km'][1]:.1f} km" for L in ctl]
    y = np.arange(len(ctl))
    fig, ax = plt.subplots(figsize=(HALF + 0.4, 2.3))
    for yi, c, s in zip(y, ctl, side):
        ax.plot([c['gcm_c'], c['ring_c']], [yi, yi], color=AXIS, lw=0.8, zorder=1)
    ax.scatter([c['gcm_c'] for c in ctl], y, s=30, marker='D', color=INK, edgecolor='white', linewidth=1.0, zorder=5, label='GCM')
    ax.scatter([c['ring_c'] for c in ctl], y, s=28, color=ORANGE, edgecolor='white', linewidth=1.0, zorder=3,
               label='CM1 ring')
    ax.scatter([s['ring_c'] for s in side], y, s=28, color=BLUE, edgecolor='white', linewidth=1.0, zorder=4,
               label="CM1 ring with the GCM's\ntransport across the circle")
    ax.set_yticks(y, names)
    ax.tick_params(axis='y', length=0)
    ax.grid(axis='y', visible=False)
    ax.set(xlabel='Layer-mean air temperature (°C)', xlim=(3, 28))
    ax.legend(loc='lower left', handletextpad=0.2)
    ax.set_title('CM1 and the GCM at 45° N', pad=6)
    save(fig, 'fig_gap')


if __name__ == '__main__':
    fig_regimes(); fig_sun_clock(); fig_slant(); fig_layers(); fig_repairs(); fig_coupled_seas(); fig_gap()
