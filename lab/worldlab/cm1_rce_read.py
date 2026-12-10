"""The reader of a CM1 box in radiative-convective equilibrium (worldlab.cm1_rce): the window of readings, the
equilibrium criterion, the Earth side's check against CM1's published intercomparison run, and the readings of the
cold cloud, as lab/validation/cold_cloud_rce_rules.json fixes them (lab/design/cold_cloud_step3.md, sections 6 and 7).

    PYTHONPATH=lab:python <env>/bin/python -m worldlab.cm1_rce_read <run folder> [--check] [--full] [--records N]
                                                                    [--end-day D]

What it reads. A run's folder in the store: the domain means CM1 writes every diagfrq seconds (cm1out_diag_NNNNNN_s.dat,
through worldlab.cm1_read), the fields in three dimensions it writes every tapfrq seconds (cm1out_tNNNNNN_s.dat with
the GrADS control file cm1out_s.ctl: each variable one record of nx x ny four-byte reals for a field of the surface,
or one a level, the variables one after another in the control file's order), the heights of the w levels
(input_grid_z), the case's namelist for the two intervals and the Rayleigh layer's base (zd), and the job wrapper's
record for the time the run has reached.

The window. The last WINDOW_RECORDS records of domain means a run reached, 60 days of a lunar run's 3 hours and 10
days of its twin's 30 minutes, in two halves and five blocks. A reading is the window's mean; its standard error is
the standard deviation of the five block means over the square root of 5; its drift is the second half's value less
the first's.

The quantities. A level's air holds rho (1 + qv) dz kg/m2, CM1's dry density with its vapour over the level's depth.
The cold layers are the levels from the lowest whose window-mean temperature lies below 235.15 K up to the Rayleigh
layer's base. The ice path sums CM1's mass fractions of cloud ice (cli) and of snow with graupel (pli) times that
mass. The cloud's effects are the clear sky's flux less the whole sky's, the infrared going up and the sunlight
going up at the top, and the net flux down at the surface under the whole sky less under the clear sky. The
atmosphere's energy residual is its net radiative heating, the net flux down at the top less that at the surface,
plus the surface's sensible heat flux (CM1's hfx, W/m2) plus the latent heat of the rain at 2.501e6 J/kg; the
water's is the latent heat of evaporation (CM1's qfx, a flux of mass in kg/m2/s whatever its label, times the same
latent heat) less that of the rain. CM1 writes its radiative tendencies at constant volume, so a layer's heating in
W/m2 is its dry mass times (cv + cvv qv) times the tendency. The column's sum of the cloud's heating is reported
against the cloud's effect at the top less that at the surface, which the rules hold within 1 W/m2; the whole sky's
sum is reported against the fluxes' difference too, where it falls short by what RRTMG's own layers above the
model's top absorb and emit, 5 to 9 W/m2 of infrared in the timing tests. From the fields in three dimensions come the intercomparison's cloudy share by level,
the share of columns whose cloud water with cloud ice exceeds the lesser of 1e-5 kg/kg and 1% of saturation over
liquid water; the share of columns whose ice path within a PlaSim layer exceeds 0.1, 1 and 10 g/m2; and the standard
deviation of precipitable water across columns over its mean, the measure of aggregation.

The amendment of 10 December 2026 (the rules' `amendments`; lab/validation/cold_cloud_rce_earth_stop.json). The first
Earth run showed that the residual by the fluxes holds terms that stand at zero storage: the heating of the layers
RRTMG adds above the model's top, the latent heat's bookkeeping, and the model's own handling of falling water. Since
then the criterion's energy part reads the storage it was meant to bound: the trend over the window of the mean
temperature of the air from the sea to the cloud's top, the highest level under the Rayleigh layer's base whose
cloudy share (qtotfrac) reaches 0.01, weighted by each level's heat capacity (cp + cpv qv) rho dz, times that air's
heat capacity, plus the latent heat of the precipitable water's trend. A window in which no level reaches that share
takes the air up to the Rayleigh layer's base, and its `cloud_top` says so. The residual by the fluxes stays a reported value, with the heating of the
model's own levels, the layers above the top as the difference, and the whole column's storage beside it. The rain
is the accumulated rain CM1 writes with the domain means (`rain`, cm), differenced over the window, in place of the
mean of the sampled rates, which stays reported; the water's residual and the check's rain take it. The fields give
the share-weighted mean temperature of the cold layers beside the temperature at the single level of the largest
share, which keeps the check's mark.

Evidence state. The reader is arithmetic on a model's output, pinned by lab/tests/test_cm1_rce_read.py on files made
for the tests; what it reads of a run is that run's, and validates no cloud.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

from . import cm1, cm1_read

WINDOW_RECORDS = 480
BLOCKS = 5
COLD_K = 235.15
LV = 2.501e6                                   # J/kg, CM1's latent heat of vaporization at 0 C (constants.F, lv1)
RD, RV, CP, CPV, P00 = 287.04, 461.5, 1005.7, 1870.0, 1.0e5       # CM1's constants (constants.F)
CV, CVV, EPS = CP - RD, CPV - RV, RD / RV
DAY_S = 86400.0
PLASIM_BOUNDS = (0.0, 0.0766, 0.1616, 0.2601, 0.3752, 0.5008)     # PlaSim's five upper layers, in the surface pressure
PATH_SHARES_G_M2 = (0.1, 1.0, 10.0)
# The equilibrium criterion (the rules' `equilibrium`): the residuals' bounds in W/m2, and the drifts' between the
# window's halves: relative for the precipitable water and the ice path, absolute for the rest.
AMENDED = '2026-12-10'                         # the energy part as storage, the rain from its accumulation
CRITERION = dict(energy_w_m2=3.0, water_w_m2=3.0, precipitable_water=0.01, mean_temperature_k=0.15,
                 peak_temperature_k=0.5, longwave_cloud_effect_w_m2=2.0, shortwave_cloud_effect_w_m2=2.0,
                 cold_ice_path=0.10, peak_cloudy_share=0.05)
# The Earth side's check (the rules' `earth_check.passes`): each quantity with the range it passes within.
EARTH_CHECK = (('peak_share_intercomparison', 0.35, 0.75), ('peak_temperature_k', 203.0, 220.0),
               ('cold_ice_path_g_m2', 15.0, 45.0), ('longwave_cloud_effect_w_m2', 18.0, 37.0),
               ('shortwave_cloud_effect_w_m2', -32.0, -13.0), ('rain_mm_day', 2.1, 3.4))
SCALARS = ('mtime', 'rain', 'lwupt', 'lwuptc', 'swupt', 'swuptc', 'swdnt', 'lwdnt', 'lwdnb', 'lwupb', 'swdnb', 'swupb',
           'lwdnbc', 'lwupbc', 'swdnbc', 'swupbc', 'prate', 'pwat', 'hfx', 'qfx', 'psfc')
PROFILES = ('t', 'prs', 'rho', 'qv', 'cli', 'pli', 'clw', 'qtotfrac', 'qicefrac', 'cldfra', 'rh', 'rhi', 'lwten',
            'lwtenc', 'swten', 'swtenc')
OPTIONAL = ('effi', 'effs', 'vti', 'vts', 'qcfrac', 'qifrac', 'qsfrac')   # the radii under RRTMG; the fall speeds
                                               # under Morrison alone; the shares of cloud water, cloud ice and snow
ICE_FIELDS = ('qi', 'qs', 'qg', 'qh', 'qhl')   # the ice species of the fields in three dimensions, where a scheme has them
FIELD_FILES = 'cm1out_t[0-9][0-9][0-9][0-9][0-9][0-9]_s.dat'
FIELD_NUMBER = re.compile(r'^cm1out_t(\d{6})_s\.dat$')            # file k holds time (k - 1) tapfrq
FIELD_CTL = 'cm1out_s.ctl'


# The files.

def field_control(path: Path) -> dict:
    """A control file of fields: the columns' counts, the levels' heights (km) and the variables with their levels."""
    text = Path(path).read_text()
    found = cm1_read.control(path)
    nx, ny = (int(re.search(rf'^{axis}def\s+(\d+)', text, flags=re.M | re.I).group(1)) for axis in 'xy')
    return dict(nx=nx, ny=ny, z_km=found['z_km'], variables=found['variables'])


def fields(path: Path, ctl: dict, names) -> dict:
    """The named variables of one file of fields: (ny, nx) for a field of the surface, (levels, ny, nx) otherwise."""
    n, at, out = ctl['nx'] * ctl['ny'], 0, {}
    for name, levels in ctl['variables']:
        if name in names:
            data = np.fromfile(path, dtype='<f4', count=max(levels, 1) * n, offset=4 * at * n).astype(float)
            if data.size != max(levels, 1) * n:
                raise ValueError(f'{path} ends before its {name}')
            out[name] = data.reshape((levels, ctl['ny'], ctl['nx']) if levels else (ctl['ny'], ctl['nx']))
        at += max(levels, 1)
    missing = [name for name in names if name not in out]
    if missing:
        raise ValueError(f'{path}: its control file holds no {missing}')
    return out


def layout(run: Path) -> dict:
    """What the reader takes of a run beside its output: the w levels' heights (m), the intervals of the domain means
    and of the fields (s), the Rayleigh layer's base (m) and the time the run has reached (s)."""
    run = Path(run)
    entries = cm1.entries_of(cm1_read.clock_file(run).read_text())
    return dict(zw=np.loadtxt(run / 'input_grid_z'), diagnostics_s=float(entries['param14']['diagfrq']),
                output_s=float(entries['param1']['tapfrq']), damping_base_m=float(entries['param3']['zd']),
                reached_s=cm1_read.reached_s(run))


# The window's quantities.

def saturation_over_liquid(p, t):
    """CM1's saturation mixing ratio over liquid water (rslf): Bolton's vapour pressure in eps e / (p - e)."""
    e = 611.2 * np.exp(17.67 * (t - 273.15) / (t - 29.65))
    return EPS * e / (p - e)


def _derive(m: dict, idx, lay: dict, ref: dict | None) -> dict:
    """The quantities of one set of records, from their mean: the fluxes' and water's scalars, and those of the cold
    layers and of the cold cloud's peak, which `ref`, the whole window's, places for a half or a block."""
    a = {k: v[idx].mean(axis=0) for k, v in m.items() if k != 'z_m'}
    zw = lay['zw']
    zh, dz = 0.5 * (zw[1:] + zw[:-1]), np.diff(zw)
    mass = a['rho'] * (1.0 + a['qv']) * dz
    below = zh < lay['damping_base_m']
    if ref is None:
        colder = np.flatnonzero((a['t'] < COLD_K) & below)
        if colder.size == 0:
            raise ValueError('no level under the Rayleigh layer is colder than 235.15 K')
        cold = below & (np.arange(zh.size) >= colder[0])
        peak = int(np.flatnonzero(cold)[np.argmax(a['qtotfrac'][cold])])
        cloudy = np.flatnonzero(below & (a['qtotfrac'] >= 0.01))
        under = np.arange(zh.size) <= (cloudy[-1] if cloudy.size else np.flatnonzero(below)[-1])
        has_cloud = bool(cloudy.size)
    else:
        cold, peak, under, has_cloud = ref['cold'], ref['peak'], ref['under'], ref['cloudy']
    # The storage: the trend of the mean temperature of the air under the cloud's top, by heat capacity, and of
    # the precipitable water; and the whole column's.
    seconds = m['mtime'][idx] - m['mtime'][idx].mean()
    trend = (lambda series: float(np.polyfit(seconds, series, 1)[0])) if idx.size > 1 else (lambda series: 0.0)
    capacity = m['rho'][idx] * dz * (CP + CPV * m['qv'][idx])                     # J/m2/K by record and level
    held = capacity * m['t'][idx]
    vapour_w = LV * 1000.0 * trend(m['pwat'][idx])
    storage_under = float(capacity[:, under].sum(axis=1).mean()) * trend(held[:, under].sum(axis=1)
                                                                         / capacity[:, under].sum(axis=1)) + vapour_w
    storage_column = float(capacity.sum(axis=1).mean()) * trend(held.sum(axis=1) / capacity.sum(axis=1)) + vapour_w
    if idx[0] == 0:
        raise ValueError("the accumulated rain takes the record before the window's first, which the run lacks")
    rain = float((m['rain'][idx[-1]] - m['rain'][idx[0] - 1]) * 10.0
                 / (m['mtime'][idx[-1]] - m['mtime'][idx[0] - 1]))                 # cm to kg/m2, over the span: kg/m2/s
    levels_heating = float((a['rho'] * dz * (CV + CVV * a['qv']) * (a['lwten'] + a['swten'])).sum())
    top = a['swdnt'] - a['swupt'] + a['lwdnt'] - a['lwupt']
    surface = a['swdnb'] - a['swupb'] + a['lwdnb'] - a['lwupb']
    surface_clear = a['swdnbc'] - a['swupbc'] + a['lwdnbc'] - a['lwupbc']
    lw, sw = a['lwuptc'] - a['lwupt'], a['swuptc'] - a['swupt']
    surface_lw = a['lwdnb'] - a['lwupb'] - a['lwdnbc'] + a['lwupbc']
    surface_sw = a['swdnb'] - a['swupb'] - a['swdnbc'] + a['swupbc']
    rain_w, sampled_w, evaporation_w = LV * rain, LV * a['prate'], LV * a['qfx']
    out = dict(
        outgoing_infrared_w_m2=a['lwupt'], outgoing_infrared_clear_w_m2=a['lwuptc'],
        reflected_sunlight_w_m2=a['swupt'], reflected_sunlight_clear_w_m2=a['swuptc'],
        sunlight_at_the_top_w_m2=a['swdnt'], longwave_cloud_effect_w_m2=lw, shortwave_cloud_effect_w_m2=sw,
        net_cloud_effect_w_m2=lw + sw, surface_cloud_effect_w_m2=surface - surface_clear,
        surface_longwave_cloud_effect_w_m2=surface_lw, surface_shortwave_cloud_effect_w_m2=surface_sw,
        atmosphere_cloud_effect_w_m2=lw + sw - (surface - surface_clear),
        atmosphere_radiative_heating_w_m2=top - surface, sensible_heat_w_m2=a['hfx'], evaporation_w_m2=evaporation_w,
        evaporation_mm_day=a['qfx'] * DAY_S, rain_mm_day=rain * DAY_S, rain_sampled_mm_day=a['prate'] * DAY_S,
        precipitable_water_kg_m2=1000.0 * a['pwat'],
        storage_under_the_cloud_top_w_m2=storage_under, column_storage_w_m2=storage_column,
        flux_residual_w_m2=top - surface + a['hfx'] + sampled_w, heating_of_the_levels_w_m2=levels_heating,
        layers_above_the_top_w_m2=top - surface - levels_heating, water_residual_w_m2=evaporation_w - rain_w,
        mean_temperature_k=float((a['t'] * mass)[below].sum() / mass[below].sum()),
        cold_cloud_ice_g_m2=1000.0 * float((a['cli'] * mass)[cold].sum()),
        cold_snow_and_graupel_g_m2=1000.0 * float((a['pli'] * mass)[cold].sum()),
        cold_mixing_ratio_mg_kg=1.0e6 * float(((a['cli'] + a['pli']) * mass)[cold].sum() / mass[cold].sum()),
        warm_condensate_g_m2=1000.0 * float(((a['cli'] + a['pli'] + a['clw']) * mass)[below & ~cold].sum()),
        warm_peak_cloudy_share=float(a['qtotfrac'][below & ~cold].max()) if (below & ~cold).any() else 0.0,
        peak_cloudy_share=float(a['qtotfrac'][cold].max()), peak_temperature_k=float(a['t'][peak]))
    out['cold_ice_path_g_m2'] = out['cold_cloud_ice_g_m2'] + out['cold_snow_and_graupel_g_m2']
    out = {k: float(v) for k, v in out.items()}
    if ref is None:
        out['_'] = dict(mean=a, mass=mass, zh=zh, dz=dz, below=below, ref=dict(cold=cold, peak=peak, under=under, cloudy=has_cloud))
    return out


def _band(a: dict, mass, dry, levels) -> dict:
    """One band of levels: its pressures, its mean temperature, its ice, its cloudy shares and humidity over ice, and
    the radiative heating of the whole sky, the clear sky and the cloud, in K/day and in W/m2."""
    if not levels.any():
        return dict(levels=0)
    w = mass[levels] / mass[levels].sum()
    out = dict(levels=int(levels.sum()), pressure_hpa=[float(a['prs'][levels].max() / 100.0),
                                                       float(a['prs'][levels].min() / 100.0)],
               temperature_k=float((a['t'][levels] * w).sum()),
               cloud_ice_g_m2=1000.0 * float((a['cli'] * mass)[levels].sum()),
               snow_and_graupel_g_m2=1000.0 * float((a['pli'] * mass)[levels].sum()),
               humidity_over_ice=float((a['rhi'][levels] * w).sum()))
    for name in ('qtotfrac', 'qicefrac', 'cldfra'):
        out[f'{name}_mean'], out[f'{name}_max'] = float((a[name][levels] * w).sum()), float(a[name][levels].max())
    heat = dry * (CV + CVV * a['qv'])                      # J/m2/K of a level at constant volume
    for sky, lw, sw in (('whole_sky', a['lwten'], a['swten']), ('clear_sky', a['lwtenc'], a['swtenc']),
                        ('cloud', a['lwten'] - a['lwtenc'], a['swten'] - a['swtenc'])):
        out[sky] = dict(longwave_k_day=DAY_S * float((lw[levels] * w).sum()),
                        shortwave_k_day=DAY_S * float((sw[levels] * w).sum()),
                        longwave_w_m2=float((heat * lw)[levels].sum()), shortwave_w_m2=float((heat * sw)[levels].sum()))
    return out


def plasim_layers(pressure, surface_pressure: float) -> list:
    """For each of PlaSim's five upper layers the levels whose pressure lies within it."""
    edges = np.asarray(PLASIM_BOUNDS) * surface_pressure
    return [(pressure > low) & (pressure <= high) for low, high in zip(edges[:-1], edges[1:])]


def columns(run: Path, lay: dict, window: tuple, whole: dict) -> dict:
    """From the fields in three dimensions written within the window: the intercomparison's cloudy share by level with
    its peak in the cold layers, the share of columns by ice path in each PlaSim layer and in the cold layers, and the
    spread of precipitable water across columns."""
    run = Path(run)
    ctl = field_control(run / FIELD_CTL)
    w = whole['_']
    ice_names = [n for n, _ in ctl['variables'] if n in ICE_FIELDS]
    files = [p for p in sorted(run.glob(FIELD_FILES))
             if window[0] + 1e-6 < (int(FIELD_NUMBER.match(p.name).group(1)) - 1) * lay['output_s'] <= window[1] + 1e-6]
    if not files:
        return dict(files=0)
    bands = plasim_layers(w['mean']['prs'], float(w['mean']['psfc'])) + [w['ref']['cold']]
    share = np.zeros(w['zh'].size)
    over = np.zeros((len(bands), len(PATH_SHARES_G_M2)))
    spread = []
    for path in files:
        f = fields(path, ctl, ('th', 'prs', 'qv', 'qc', 'pwat', *ice_names))
        t = f['th'] * (f['prs'] / P00) ** (RD / CP)
        cloud = f['qc'] + (f['qi'] if 'qi' in f else 0.0)
        share += (cloud > np.minimum(1.0e-5, 0.01 * saturation_over_liquid(f['prs'], t))).mean(axis=(1, 2))
        dry = f['prs'] / (RD * t * (1.0 + f['qv'] / EPS)) * w['dz'][:, None, None]
        ice = sum(f[n] for n in ice_names) * dry * 1000.0                               # g/m2 of each level
        for i, levels in enumerate(bands):
            path_ = ice[levels].sum(axis=0)
            over[i] += [(path_ > limit).mean() for limit in PATH_SHARES_G_M2]
        spread.append(float(f['pwat'].std() / f['pwat'].mean()))
    share, over = share / len(files), over / len(files)
    cold = w['ref']['cold']
    peak = int(np.flatnonzero(cold)[np.argmax(share[cold])])
    names = [f'plasim_layer_{i + 1}' for i in range(len(bands) - 1)] + ['cold_layers']
    return dict(files=len(files), ice_species=ice_names, share_by_level=[float(x) for x in share],
                peak_share=float(share[peak]), peak_level=peak, peak_height_m=float(w['zh'][peak]),
                peak_pressure_hpa=float(w['mean']['prs'][peak] / 100.0), peak_temperature_k=float(w['mean']['t'][peak]),
                share_weighted_temperature_k=float((share * w['mean']['t'])[cold].sum() / share[cold].sum())
                if share[cold].sum() > 0 else None,
                columns_over_g_m2={name: dict(zip((str(x) for x in PATH_SHARES_G_M2), (float(x) for x in row)))
                                   for name, row in zip(names, over)},
                precipitable_water_spread=dict(first=spread[0], last=spread[-1], mean=float(np.mean(spread))))


# The readings, the criterion and the check.

def readings(run: Path, *, records: int = WINDOW_RECORDS, with_columns: bool = True, full: bool = False,
             end_s: float | None = None) -> dict:
    """A run's readings over its window: each scalar with its standard error and its drift, the equilibrium criterion,
    the fields' shares where `with_columns`, and with `full` the bands and the profiles. The window ends at the time
    the run has reached, or at `end_s`, an earlier time."""
    run = Path(run)
    lay = layout(run)
    if lay['reached_s'] is None:
        raise ValueError(f'{run} holds no record of a run')
    present = [n for n, _ in cm1_read.control(run / cm1_read.DIAG_CTL)['variables']]
    m = cm1_read.domain_means(run, names=(*SCALARS, *PROFILES, *(n for n in OPTIONAL if n in present)))
    end, every = lay['reached_s'] if end_s is None else float(end_s), lay['diagnostics_s']
    if end > lay['reached_s'] + 1e-6:
        raise ValueError(f"{run}: a window to {end:.0f} s ends past the {lay['reached_s']:.0f} s the run has reached")
    start = end - records * every
    idx = np.flatnonzero((m['mtime'] > start + 1e-6) & (m['mtime'] <= end + 1e-6))
    if idx.size != records or records % 2 or records % BLOCKS:
        raise ValueError(f'{run}: the window takes {records} records of domain means, an even multiple of {BLOCKS}, to '
                         f'{end:.0f} s, where the run holds {idx.size}')
    whole = _derive(m, idx, lay, None)
    ref = whole['_']['ref']
    halves = [_derive(m, part, lay, ref) for part in np.split(idx, 2)]
    blocks = [_derive(m, part, lay, ref) for part in np.split(idx, BLOCKS)]
    names = [k for k in whole if k != '_']
    out = dict(run=run.name, window=dict(start_s=start, end_s=end, records=records, days=records * every / DAY_S),
               values={k: whole[k] for k in names},
               standard_error={k: float(np.std([b[k] for b in blocks], ddof=1) / math.sqrt(BLOCKS)) for k in names},
               drift={k: halves[1][k] - halves[0][k] for k in names},
               cold_layers=dict(from_m=float(whole['_']['zh'][ref['cold']][0]), to_m=float(lay['damping_base_m']),
                                levels=int(ref['cold'].sum())),
               cloud_top=dict(level=int(np.flatnonzero(ref['under'])[-1]), cloudy=ref['cloudy'],
                              height_m=float(whole['_']['zh'][np.flatnonzero(ref['under'])[-1]])),
               peak=dict(level=ref['peak'], height_m=float(whole['_']['zh'][ref['peak']]),
                         pressure_hpa=float(whole['_']['mean']['prs'][ref['peak']] / 100.0)))
    out['equilibrium'] = equilibrium(out)
    if with_columns:
        out['columns'] = columns(run, lay, (start, end), whole)
    if full:
        w = whole['_']
        a, mass = w['mean'], w['mass']
        dry = a['rho'] * w['dz']
        bands = plasim_layers(a['prs'], float(a['psfc']))
        out['bands'] = {**{f'plasim_layer_{i + 1}': _band(a, mass, dry, levels) for i, levels in enumerate(bands)},
                        'cold_layers': _band(a, mass, dry, ref['cold']),
                        'warm_layers': _band(a, mass, dry, w['below'] & ~ref['cold']),
                        'column': _band(a, mass, dry, np.ones(mass.size, bool))}
        col = out['bands']['column']
        v = out['values']
        out['closure_w_m2'] = dict(
            cloud_longwave=col['cloud']['longwave_w_m2'] - (v['longwave_cloud_effect_w_m2']
                                                            - v['surface_longwave_cloud_effect_w_m2']),
            cloud_shortwave=col['cloud']['shortwave_w_m2'] - (v['shortwave_cloud_effect_w_m2']
                                                              - v['surface_shortwave_cloud_effect_w_m2']),
            whole_sky_longwave=col['whole_sky']['longwave_w_m2'] - float(a['lwdnt'] - a['lwupt'] - a['lwdnb'] + a['lwupb']),
            whole_sky_shortwave=col['whole_sky']['shortwave_w_m2'] - float(a['swdnt'] - a['swupt'] - a['swdnb'] + a['swupb']),
            rule="the column's heating from the tendencies less the difference of the fluxes: the cloud's, which the "
                 "rules hold within 1 W/m2, and the whole sky's, which falls short by the layers RRTMG adds above "
                 "the model's top")
        top = out['cloud_top']['level']
        out['cloud_top'].update(pressure_hpa=float(a['prs'][top] / 100.0), temperature_k=float(a['t'][top]))
        out['profiles'] = dict(height_m=[float(x) for x in w['zh']],
                               **{k: [float(x) for x in a[k]] for k in (*PROFILES, *OPTIONAL) if k in a})
    return out


def equilibrium(found: dict) -> dict:
    """The rules' criterion on a window's readings, as amended on 10 December 2026: the storage of the air under the
    cloud's top, the water's residual on the accumulated rain and the seven drifts, each with its bound and whether it
    holds, and whether the run counts as in equilibrium. A window whose cold layers hold no ice states the ice path's
    drift as 1, which fails."""
    v, d = found['values'], found['drift']
    tests = dict(
        energy_w_m2=v['storage_under_the_cloud_top_w_m2'], water_w_m2=v['water_residual_w_m2'],
        precipitable_water=d['precipitable_water_kg_m2'] / v['precipitable_water_kg_m2'],
        mean_temperature_k=d['mean_temperature_k'], peak_temperature_k=d['peak_temperature_k'],
        longwave_cloud_effect_w_m2=d['longwave_cloud_effect_w_m2'],
        shortwave_cloud_effect_w_m2=d['shortwave_cloud_effect_w_m2'],
        cold_ice_path=d['cold_ice_path_g_m2'] / v['cold_ice_path_g_m2'] if v['cold_ice_path_g_m2'] > 0 else 1.0,
        peak_cloudy_share=d['peak_cloudy_share'])
    parts = {name: dict(value=float(value), bound=CRITERION[name], holds=bool(abs(value) <= CRITERION[name]))
             for name, value in tests.items()}
    return dict(counts=all(p['holds'] for p in parts.values()), parts=parts,
                failing=[name for name, p in parts.items() if not p['holds']])


def earth_check(found: dict) -> dict:
    """The Earth side's six quantities against the ranges they pass within; the check passes where all six do."""
    v, c = found['values'], found.get('columns') or {}
    if not c.get('files'):
        raise ValueError('the check takes the fields in three dimensions of the window, and the run holds none')
    values = dict(peak_share_intercomparison=c['peak_share'], peak_temperature_k=c['peak_temperature_k'],
                  cold_ice_path_g_m2=v['cold_ice_path_g_m2'],
                  longwave_cloud_effect_w_m2=v['longwave_cloud_effect_w_m2'],
                  shortwave_cloud_effect_w_m2=v['shortwave_cloud_effect_w_m2'], rain_mm_day=v['rain_mm_day'])
    parts = {name: dict(value=float(values[name]), within=[low, high], passes=bool(low <= values[name] <= high))
             for name, low, high in EARTH_CHECK}
    return dict(passes=all(p['passes'] for p in parts.values()), parts=parts,
                missing=[name for name, p in parts.items() if not p['passes']],
                reported=dict(share_weighted_temperature_k=c.get('share_weighted_temperature_k'),
                              note='beside the temperature at the single level of the largest share; it carries no '
                                   'mark'))


def gate(run: Path, *, check: bool = False, records: int = WINDOW_RECORDS, end_s: float | None = None) -> dict:
    """What a chain of runs asks of a run at its end: whether it counts as in equilibrium over its window, with the
    criterion's parts, and for the Earth side the check; the readings' scalars ride along."""
    found = readings(run, records=records, with_columns=check, end_s=end_s)
    out = dict(run=found['run'], window=found['window'], amended=AMENDED, equilibrium=found['equilibrium'],
               values=found['values'],
               drift=found['drift'], standard_error=found['standard_error'])
    if check:
        out['earth_check'] = earth_check(found)
        out['columns'] = {k: v for k, v in found['columns'].items() if k != 'share_by_level'}
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog='python -m worldlab.cm1_rce_read', description=__doc__.splitlines()[0])
    parser.add_argument('run', type=Path)
    parser.add_argument('--check', action='store_true', help="the Earth side's check against the intercomparison run")
    parser.add_argument('--full', action='store_true', help='every reading, with the bands and the profiles')
    parser.add_argument('--records', type=int, default=WINDOW_RECORDS, help='the window, in records of domain means')
    parser.add_argument('--end-day', type=float, help="the window's end, in days, where it lies before the run's")
    args = parser.parse_args(argv)
    end_s = None if args.end_day is None else args.end_day * DAY_S
    if args.full:
        found = readings(args.run, records=args.records, full=True, end_s=end_s)
        found['earth_check'] = earth_check(found) if args.check else None
    else:
        found = gate(args.run, check=args.check, records=args.records, end_s=end_s)
    print(json.dumps(found, indent=1, allow_nan=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
