"""The reader of CM1's boxes in radiative-convective equilibrium (worldlab.cm1_rce_read) on a run made for the tests:
the fields' files by their control file, the window's readings against their arithmetic, the equilibrium criterion,
the Earth side's check, the bands' heating, and the constants against the rules' record."""
import json
import struct

import numpy as np
import pytest

from worldlab import cm1_rce_read as reader
from worldlab.spec import LAB

NZ, NX, NY = 8, 4, 4
ZW = np.arange(NZ + 1) * 2000.0                                         # eight levels of 2 km; zd at 13 km
T = np.array([300.0, 280.0, 260.0, 240.0, 215.0, 205.0, 200.0, 200.0])  # the cold layers: levels 4 and 5
RHO = np.array([1.0, 0.8, 0.6, 0.45, 0.33, 0.24, 0.17, 0.12])
QV = np.array([0.015, 0.008, 0.003, 0.001, 2e-4, 3e-5, 1e-6, 1e-6])
PRS = RHO * reader.RD * T * (1.0 + QV / reader.EPS)                     # so that the dry density is RHO
CLI = np.array([0, 0, 0, 0, 2e-5, 1e-5, 0, 0.0])
PLI = np.array([0, 0, 0, 4e-5, 1e-5, 0, 0, 0.0])
CLW = np.array([0, 1e-4, 0, 0, 0, 0, 0, 0.0])
SHARE = np.array([0, 0.05, 0, 0, 0.5, 0.3, 0, 0.0])
LWTEN = np.array([0, 0, 0, 0, -2.0e-5, 0, 0, 0.0])
RAIN_W = 74.4                                                           # closes the energy: -82.4 + 8 + 74.4
SCALARS = dict(lwupt=240.0, lwuptc=265.0, swupt=60.0, swuptc=40.0, swdnt=409.6, lwdnt=0.0, lwdnb=390.0, lwupb=458.0,
               swdnb=280.0, swupb=20.0, lwdnbc=386.0, lwupbc=458.0, swdnbc=300.0, swupbc=22.0,
               prate=RAIN_W / reader.LV, pwat=0.05, hfx=8.0, qfx=RAIN_W / reader.LV, psfc=float(PRS[0]) * 1.01)
PROFILES = dict(t=T, prs=PRS, rho=RHO, qv=QV, cli=CLI, pli=PLI, clw=CLW, qtotfrac=SHARE, qicefrac=SHARE * 0.9,
                cldfra=SHARE * 1.2, rh=np.full(NZ, 0.6), rhi=np.full(NZ, 0.9), lwten=LWTEN, lwtenc=LWTEN * 0.25,
                swten=np.zeros(NZ), swtenc=np.zeros(NZ), effi=np.full(NZ, 40.0))


def _run(tmp_path, *, records=20, every=1800.0, change=None):
    """A run's folder as the reader takes it: `records` domain means every `every` seconds after the first, each the
    constants above, or what `change(k, scalars, profiles)` makes of them for record k; fields every hour."""
    run = tmp_path / 'run'
    run.mkdir(parents=True)
    np.savetxt(run / 'input_grid_z', ZW, fmt='%.3f')
    (run / 'namelist.template').write_text(f' &param1\n tapfrq = 3600.0,\n /\n &param3\n zd = 13000.0,\n /\n'
                                           f' &param14\n diagfrq = {every},\n /\n')
    (run / 'run.json').write_text(json.dumps(dict(segments=[dict(end_s=records * every)])))
    zdef = f'zdef {NZ} levels\n' + ' '.join(f'{z / 1000.0:.6f}' for z in 0.5 * (ZW[1:] + ZW[:-1])) + '\n'
    names = ['mtime', *SCALARS, 'rain'] + list(PROFILES)
    (run / 'cm1out_diag_s.ctl').write_text(
        zdef + f'tdef 1 linear 00Z01JAN2000 1hr\nvars {len(names)}\n'
        + ''.join(f'{n} {NZ if n in PROFILES else 0} 99 x\n' for n in names) + 'endvars\n')
    for k in range(records + 1):
        s, p = dict(SCALARS), {n: v.copy() for n, v in PROFILES.items()}
        s['rain'] = k * every * s['prate'] / 10.0                       # CM1's accumulated rain, cm
        if change is not None:
            change(k, s, p)
        values = [k * every, *s.values(), *np.concatenate(list(p.values()))]
        (run / f'cm1out_diag_{k + 1:06d}_s.dat').write_bytes(struct.pack(f'<{len(values)}f', *values))
    # The fields: cloud ice in half the columns of level 4 and in another quarter of level 5; vapour in two halves.
    variables = [('pwat', 0), ('th', NZ), ('prs', NZ), ('qv', NZ), ('qc', NZ), ('qi', NZ), ('qs', NZ), ('qg', NZ)]
    (run / 'cm1out_s.ctl').write_text(
        f'xdef {NX} linear 0.5 1.0\nydef {NY} linear 0.5 1.0\n' + zdef + f'tdef 1 linear 00Z01JAN2000 1hr\n'
        f'vars {len(variables)}\n' + ''.join(f'{n} {lev} 99 x\n' for n, lev in variables) + 'endvars\n')
    column = np.arange(NX * NY).reshape(NY, NX)
    cube = lambda profile: np.broadcast_to(np.asarray(profile, float)[:, None, None], (NZ, NY, NX)).copy()
    qi = cube(np.zeros(NZ))
    qi[4][column < 8], qi[5][column >= 12] = 3.0e-5, 5.0e-6
    made = dict(pwat=np.where(column < 8, 40.0, 60.0), th=cube(T * (reader.P00 / PRS) ** (reader.RD / reader.CP)),
                prs=cube(PRS), qv=cube(QV), qc=cube(np.zeros(NZ)), qi=qi, qs=cube(np.zeros(NZ)), qg=cube(np.zeros(NZ)))
    for k in range(int(records * every // 3600.0) + 1):
        (run / f'cm1out_t{k + 1:06d}_s.dat').write_bytes(
            b''.join(np.asarray(made[n], '<f4').tobytes() for n, _ in variables))
    return run


def test_the_fields_come_back_by_the_control_files_order_and_levels(tmp_path):
    run = _run(tmp_path)
    ctl = reader.field_control(run / 'cm1out_s.ctl')
    assert (ctl['nx'], ctl['ny'], len(ctl['z_km'])) == (NX, NY, NZ) and ctl['variables'][0] == ('pwat', 0)
    f = reader.fields(run / 'cm1out_t000002_s.dat', ctl, ('pwat', 'qi', 'prs'))
    assert f['pwat'].shape == (NY, NX) and f['qi'].shape == (NZ, NY, NX)
    assert f['pwat'][0, 0] == 40.0 and f['pwat'][3, 3] == 60.0 and np.allclose(f['prs'][:, 2, 1], PRS, rtol=1e-6)
    assert f['qi'][4].mean() == pytest.approx(1.5e-5) and f['qi'][5].mean() == pytest.approx(1.25e-6)
    with pytest.raises(ValueError, match="holds no \\['qx'\\]"):
        reader.fields(run / 'cm1out_t000002_s.dat', ctl, ('qx',))
    lay = reader.layout(run)
    assert (lay['diagnostics_s'], lay['output_s'], lay['damping_base_m'], lay['reached_s']) == (1800.0, 3600.0, 13000.0,
                                                                                               36000.0)


def test_a_steady_windows_readings_follow_their_arithmetic_and_count_as_in_equilibrium(tmp_path):
    found = reader.readings(_run(tmp_path), records=20, full=True)
    v = found['values']
    assert found['window'] == dict(start_s=0.0, end_s=36000.0, records=20, days=20 * 1800.0 / 86400.0)
    assert found['cold_layers'] == dict(from_m=9000.0, to_m=13000.0, levels=2) and found['peak']['level'] == 4
    assert (v['longwave_cloud_effect_w_m2'], v['shortwave_cloud_effect_w_m2'], v['net_cloud_effect_w_m2']) == \
        pytest.approx((25.0, -20.0, 5.0))
    assert v['surface_cloud_effect_w_m2'] == pytest.approx(192.0 - 206.0)
    assert (v['surface_longwave_cloud_effect_w_m2'], v['surface_shortwave_cloud_effect_w_m2']) == pytest.approx((4.0, -18.0))
    assert v['evaporation_w_m2'] == pytest.approx(RAIN_W, rel=1e-6)            # CM1's qfx is a flux of mass
    assert v['evaporation_mm_day'] == pytest.approx(v['rain_mm_day'], rel=1e-6)
    assert v['atmosphere_cloud_effect_w_m2'] == pytest.approx(19.0)
    assert v['atmosphere_radiative_heating_w_m2'] == pytest.approx(109.6 - 192.0, rel=1e-5)
    assert v['flux_residual_w_m2'] == pytest.approx(0.0, abs=1e-3) and v['water_residual_w_m2'] == pytest.approx(0.0, abs=1e-3)
    assert v['rain_mm_day'] == pytest.approx(RAIN_W / 2.501e6 * 86400.0, rel=1e-5)                 # 2.57 mm/day
    assert v['rain_sampled_mm_day'] == pytest.approx(v['rain_mm_day'], rel=1e-5)
    assert v['storage_under_the_cloud_top_w_m2'] == pytest.approx(0.0, abs=1e-6) and v['column_storage_w_m2'] == pytest.approx(0.0, abs=1e-6)
    levels = (RHO * 2000.0 * (reader.CV + reader.CVV * QV) * LWTEN).sum()            # the model's own levels' heating
    assert v['heating_of_the_levels_w_m2'] == pytest.approx(levels, rel=1e-5)
    assert v['layers_above_the_top_w_m2'] == pytest.approx(109.6 - 192.0 - levels, rel=1e-5)
    assert found['cloud_top']['level'] == 5 and found['cloud_top']['height_m'] == 11000.0
    assert v['precipitable_water_kg_m2'] == pytest.approx(50.0, rel=1e-6)
    mass = RHO * (1.0 + QV) * 2000.0
    assert v['cold_cloud_ice_g_m2'] == pytest.approx(1000.0 * (CLI * mass)[4:6].sum(), rel=1e-5)      # 18.0 g/m2
    assert v['cold_snow_and_graupel_g_m2'] == pytest.approx(1000.0 * (PLI * mass)[4:6].sum(), rel=1e-5)
    assert v['cold_ice_path_g_m2'] == pytest.approx(24.6, abs=0.05)
    assert v['warm_condensate_g_m2'] == pytest.approx(1000.0 * ((CLW + PLI) * mass)[:4].sum(), rel=1e-5)
    assert v['mean_temperature_k'] == pytest.approx((T * mass)[:6].sum() / mass[:6].sum(), rel=1e-6)
    assert (v['peak_cloudy_share'], v['peak_temperature_k'], v['warm_peak_cloudy_share']) == pytest.approx((0.5, 215.0, 0.05))
    assert all(abs(x) < 1e-3 for x in found['standard_error'].values()) and all(abs(x) < 1e-3 for x in found['drift'].values())
    assert found['equilibrium']['counts'] and found['equilibrium']['failing'] == []
    assert set(found['equilibrium']['parts']) == set(reader.CRITERION)
    # The fields: half the columns cloudy at level 4, a quarter at level 5; ice paths of 19.8 and 2.4 g/m2.
    c = found['columns']
    assert c['files'] == 10 and c['ice_species'] == ['qi', 'qs', 'qg']
    assert (c['peak_share'], c['peak_level'], c['peak_temperature_k']) == pytest.approx((0.5, 4, 215.0))
    assert c['share_weighted_temperature_k'] == pytest.approx((0.5 * 215.0 + 0.25 * 205.0) / 0.75)   # 211.67 K
    assert c['share_by_level'][5] == pytest.approx(0.25) and c['share_by_level'][3] == 0.0
    assert c['columns_over_g_m2']['cold_layers'] == pytest.approx({'0.1': 0.75, '1.0': 0.75, '10.0': 0.5})
    assert c['precipitable_water_spread']['mean'] == pytest.approx(0.2)
    # The bands: a tendency at constant volume in W/m2, and the column's sum against the fluxes' difference.
    cold = found['bands']['cold_layers']
    watts = RHO[4] * 2000.0 * (reader.CV + reader.CVV * QV[4]) * -2.0e-5
    assert cold['levels'] == 2 and cold['whole_sky']['longwave_w_m2'] == pytest.approx(watts, rel=1e-5)
    assert cold['cloud']['longwave_w_m2'] == pytest.approx(0.75 * watts, rel=1e-5)
    assert cold['whole_sky']['longwave_k_day'] == pytest.approx(-2.0e-5 * 86400.0 * mass[4] / mass[4:6].sum(), rel=1e-5)
    assert found['closure_w_m2']['whole_sky_longwave'] == pytest.approx(watts - (0.0 - 240.0 - 390.0 + 458.0), rel=1e-5)
    assert found['closure_w_m2']['cloud_longwave'] == pytest.approx(0.75 * watts - (25.0 - 4.0), rel=1e-5)
    assert found['closure_w_m2']['cloud_shortwave'] == pytest.approx(0.0 - (-20.0 + 18.0), abs=1e-4)
    assert found['cloud_top'] == dict(level=5, cloudy=True, height_m=11000.0, pressure_hpa=pytest.approx(PRS[5] / 100.0, rel=1e-6),
                                      temperature_k=pytest.approx(205.0))
    layers = reader.plasim_layers(PRS, SCALARS['psfc'])
    assert len(layers) == 5 and not any((a & b).any() for a, b in zip(layers[:-1], layers[1:]))
    assert found['profiles']['effi'] == [40.0] * NZ and 'vti' not in found['profiles'] and 'qifrac' not in found['profiles']


@pytest.mark.parametrize('change, failing', [
    (lambda k, s, p: s.update(pwat=0.05 * (1.03 if k > 10 else 1.0)), ['energy_w_m2', 'precipitable_water']),
    (lambda k, s, p: p.update(t=T + 0.002 * k), ['energy_w_m2']),
    (lambda k, s, p: s.update(pwat=0.05 * (1.0 - 0.0004 * k)), ['energy_w_m2']),
    (lambda k, s, p: s.update(qfx=(RAIN_W + 4.0) / reader.LV), ['water_w_m2']),
    (lambda k, s, p: p.update(t=T + (0.6 if k > 10 else 0.0)), ['energy_w_m2', 'mean_temperature_k', 'peak_temperature_k']),
    (lambda k, s, p: s.update(lwupt=240.0 - (3.0 if k > 10 else 0.0)), ['longwave_cloud_effect_w_m2']),
    (lambda k, s, p: p.update(cli=CLI * (1.3 if k > 10 else 1.0), qtotfrac=SHARE + (0.1 if k > 10 else 0.0)),
     ['cold_ice_path', 'peak_cloudy_share']),
    (lambda k, s, p: p.update(cli=CLI * 0.0, pli=PLI * 0.0), ['cold_ice_path']),
])
def test_a_residual_or_a_drift_beyond_its_bound_leaves_the_run_short_of_equilibrium(tmp_path, change, failing):
    found = reader.gate(_run(tmp_path, change=change), records=20)
    assert not found['equilibrium']['counts'] and found['equilibrium']['failing'] == failing
    assert 'earth_check' not in found and 'columns' not in found


def test_the_storage_reads_the_air_under_the_cloud_top_and_the_flux_residual_is_reported_alone(tmp_path):
    """The amendment of 10 December 2026: a warming of 0.002 K a record of the whole column is read as the heat
    capacity of the levels up to the cloud's top, level 5, times that trend, and as the whole column's beside it; a
    trend above the cloud's top alone leaves the criterion's storage at zero; and a residual by the fluxes of 5 W/m2
    with a steady air leaves the run in equilibrium."""
    capacity = RHO * 2000.0 * (reader.CP + reader.CPV * QV)
    rate = 0.002 / 1800.0
    found = reader.gate(_run(tmp_path / 'a', change=lambda k, s, p: p.update(t=T + 0.002 * k)), records=20)
    v = found['values']
    assert v['storage_under_the_cloud_top_w_m2'] == pytest.approx(capacity[:6].sum() * rate, rel=1e-4)    # 7.7 W/m2
    assert v['column_storage_w_m2'] == pytest.approx(capacity.sum() * rate, rel=1e-4)
    assert found['equilibrium']['parts']['energy_w_m2']['value'] == pytest.approx(v['storage_under_the_cloud_top_w_m2'])
    above = np.where(np.arange(NZ) > 5, 1.0, 0.0)
    aloft = reader.gate(_run(tmp_path / 'b', change=lambda k, s, p: p.update(t=T - 0.05 * k * above)), records=20)
    assert aloft['values']['storage_under_the_cloud_top_w_m2'] == pytest.approx(0.0, abs=1e-6)
    assert aloft['values']['column_storage_w_m2'] == pytest.approx(-capacity[6:].sum() * 0.05 / 1800.0, rel=1e-3)
    assert aloft['equilibrium']['counts']
    lowest = np.where(np.arange(NZ) == 0, 1.0, 0.0)                                    # a trend in one level alone
    low = reader.gate(_run(tmp_path / 'e', change=lambda k, s, p: p.update(t=T + 0.002 * k * lowest)), records=20)
    assert low['values']['storage_under_the_cloud_top_w_m2'] == pytest.approx(capacity[0] * rate, rel=1e-4)
    clear = reader.readings(_run(tmp_path / 'f', change=lambda k, s, p: p.update(qtotfrac=SHARE * 0.01)), records=20,
                            with_columns=False)
    assert clear['cloud_top'] == dict(level=5, cloudy=False, height_m=11000.0)           # the Rayleigh layer's base
    drying = reader.gate(_run(tmp_path / 'c', change=lambda k, s, p: s.update(pwat=0.05 * (1.0 - 0.0004 * k))), records=20)
    assert drying['values']['storage_under_the_cloud_top_w_m2'] == pytest.approx(-reader.LV * 50.0 * 0.0004 / 1800.0, rel=1e-4)
    flux = reader.gate(_run(tmp_path / 'd', change=lambda k, s, p: s.update(hfx=13.0)), records=20)
    assert flux['values']['flux_residual_w_m2'] == pytest.approx(5.0, abs=1e-3) and flux['equilibrium']['counts']
    assert flux['amended'] == '2026-12-10'


def test_the_rain_is_the_accumulated_rain_and_the_sampled_rate_stays_reported(tmp_path):
    """Sampled rates of twice the mean on every other record leave the accumulated rain, the water's residual and
    the check's rain where the accumulation puts them."""
    def spiky(k, s, p):
        s.update(prate=SCALARS['prate'] * (2.0 if k % 2 else 0.0), rain=k * 1800.0 * SCALARS['prate'] / 10.0)
    found = reader.gate(_run(tmp_path, change=spiky), check=True, records=20)
    v = found['values']
    assert v['rain_mm_day'] == pytest.approx(RAIN_W / reader.LV * 86400.0, rel=1e-5)
    assert v['rain_sampled_mm_day'] == pytest.approx(v['rain_mm_day'], rel=1e-5)        # ten spikes of twice the mean
    assert v['water_residual_w_m2'] == pytest.approx(0.0, abs=1e-3) and found['equilibrium']['counts']
    assert found['earth_check']['parts']['rain_mm_day']['value'] == pytest.approx(v['rain_mm_day'])
    wet = reader.gate(_run(tmp_path / 'wet', change=lambda k, s, p: s.update(rain=k * 1800.0 * 1.2 * SCALARS['prate'] / 10.0)),
                      check=True, records=20)
    base = RAIN_W / reader.LV * 86400.0
    assert wet['values']['rain_mm_day'] == pytest.approx(1.2 * base, rel=1e-5)
    assert wet['values']['rain_sampled_mm_day'] == pytest.approx(base, rel=1e-5)
    assert wet['earth_check']['parts']['rain_mm_day']['value'] == pytest.approx(1.2 * base, rel=1e-5)
    assert wet['values']['water_residual_w_m2'] == pytest.approx(-0.2 * RAIN_W, rel=1e-4)
    assert wet['equilibrium']['failing'] == ['water_w_m2']
    # The accumulation is differenced from the record before the window, which a window from the first record lacks.
    with pytest.raises(ValueError, match="the record before the window's first"):
        reader.gate(_run(tmp_path / 'short', records=19), records=20)


def test_a_window_may_end_before_the_runs_end(tmp_path):
    run = _run(tmp_path, records=40, change=lambda k, s, p: s.update(pwat=0.05 + 0.0001 * max(k - 20, 0)))
    early, late = reader.gate(run, records=20, end_s=36000.0), reader.gate(run, records=20)
    assert early['window'] == dict(start_s=0.0, end_s=36000.0, records=20, days=20 * 1800.0 / 86400.0)
    assert early['equilibrium']['counts'] and late['window']['end_s'] == 72000.0
    assert late['equilibrium']['failing'] == ['energy_w_m2', 'precipitable_water']
    with pytest.raises(ValueError, match='ends past'):
        reader.gate(run, records=20, end_s=80000.0)


def test_the_earth_sides_check_passes_within_the_six_ranges_and_names_what_misses(tmp_path):
    found = reader.gate(_run(tmp_path / 'a'), check=True, records=20)
    assert found['earth_check']['passes'] and found['earth_check']['missing'] == []
    assert found['earth_check']['parts']['peak_share_intercomparison'] == dict(value=0.5, within=[0.35, 0.75], passes=True)
    assert found['earth_check']['reported']['share_weighted_temperature_k'] == pytest.approx(211.667, abs=1e-3)
    bright = reader.gate(_run(tmp_path / 'b', change=lambda k, s, p: s.update(swupt=80.0)), check=True, records=20)
    assert not bright['earth_check']['passes'] and bright['earth_check']['missing'] == ['shortwave_cloud_effect_w_m2']


def test_a_window_the_run_has_yet_to_fill_is_refused(tmp_path):
    run = _run(tmp_path)
    with pytest.raises(ValueError, match='where the run holds 21'):
        reader.readings(run, records=30)
    with pytest.raises(ValueError, match='an even multiple of 5'):
        reader.readings(run, records=15)


def test_the_readers_constants_are_the_rules():
    rules = json.loads((LAB / 'validation' / 'cold_cloud_rce_rules.json').read_text())
    assert [[low, high] for _, low, high in reader.EARTH_CHECK] == [v['within'] for v in
                                                                    rules['earth_check']['passes'].values()]
    assert '480 records on either side' in rules['window']['rule'] and reader.WINDOW_RECORDS == 480
    assert '0, 0.0766, 0.1616, 0.2601, 0.3752 and 0.5008' in rules['readings']['ice_path']
    eq = rules['equilibrium']
    assert 'within 3 W/m2 of zero' in eq['energy'] and 'within 3 W/m2 of zero' in eq['water']
    assert list(eq['drift']["between the window's two halves"].values()) == [
        'within 1%', 'within 0.15 K', 'within 0.5 K', 'within 2 W/m2', 'within 10%', 'within 0.05']
    assert reader.CRITERION == dict(energy_w_m2=3.0, water_w_m2=3.0, precipitable_water=0.01, mean_temperature_k=0.15,
                                    peak_temperature_k=0.5, longwave_cloud_effect_w_m2=2.0,
                                    shortwave_cloud_effect_w_m2=2.0, cold_ice_path=0.10, peak_cloudy_share=0.05)
    assert reader.COLD_K == 235.15 and '235.15 K' in rules['readings']['cold_layers']
    # The amendment of 10 December 2026 keeps each first text beside its amended text and the bounds as they were.
    amendment = rules['amendments'][0]
    assert amendment['date'] == reader.AMENDED and amendment['energy']['first_text'] == eq['energy']
    assert 'within 3 W/m2 of zero' in amendment['energy']['amended_text'] and 'accumulated rain' in amendment['water']['amended_text']
    assert amendment['check']['text'].startswith('unchanged')
