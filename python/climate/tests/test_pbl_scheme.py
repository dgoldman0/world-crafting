"""PlaSim's vertical diffusion as a Python copy and the nonlocal boundary layer beneath it (climate/gcm/pbl_scheme.py,
the copy of patch 24 of models/exoplasim/patches): the copy keeps what PlaSim's routine keeps; the scheme's depth,
velocity scales, countergradient and entrainment fluxes follow their sources' forms in free convection, with shear
and in stable air; in neutral air its profile is kappa u* z (1 - z/h)^2; above its depth the diffusivities are
PlaSim's own; the column keeps its heat, water and momentum, with each of the scheme's two parts on or off; on one
column in sigma the depth goes as 1/g, the velocity scales keep their values and the diffusivity goes as 1/g; and
the copy gives the numbers Terluna's module gives.

Brought from Terluna's climate/tests/test_pbl_scheme.py at 0800daaf (python/provenance.json), with the lab's tests of
the two switches, of gravity and of Terluna's numbers; the dry adjustment's test stays in Terluna with its copy."""
import math

import numpy as np
import pytest

from climate.gcm import pbl_scheme as ps
from climate.gcm import surface_gust as sg
from climate.tests.test_surface_gust import (EARTH, G_MOON, HALF15, LUNAR, PIN_HALF, PIN_Q, PIN_THETA, PIN_U, PIN_V,
                                             pinned_column)

C = dict(ga=G_MOON, gascon=287.05, acpd=1004.6, rdbrv=287.05 / 461.51, ADV=0.8608)
AKAP = C['gascon'] / C['acpd']
HALF = HALF15
SIGMA = ps.full_sigma(HALF)
PS = 121500.0
DSIG = np.diff(np.r_[0.0, HALF])


def column(zi=4000.0, theta=300.0, lapse=1.0e-3, q_bl=0.012, q_scale=3000.0, wind=(8.0, 3.0), noise=0.0, seed=0):
    """A lunar column on the fifteen levels: a mixed layer zi deep under a stable layer (potential temperature rising
    lapse K/m), its vapour q_bl falling above with scale q_scale, the wind falling linearly from the top."""
    rng = np.random.default_rng(seed)
    z = -C['gascon'] * 285.0 / G_MOON * np.log(SIGMA)
    th = np.where(z < zi, theta, theta + lapse * (z - zi)) + rng.normal(0.0, noise, z.size)
    t = th * SIGMA ** AKAP
    q = np.where(z < zi, q_bl, q_bl * np.exp(-(z - zi) / q_scale))
    u = np.linspace(wind[0], wind[1], z.size)
    return t, q, u, np.zeros_like(u)


def kinematic(shf, lhf, rho=1.4):
    return dict(wth0=shf / (rho * C['acpd']), wq0=lhf / (rho * 2.5e6))


def scheme(t, q, u, v, s, ustar, c=C, dtime=3600.0, **parts):
    km, kh, to_z = ps.local_coefficients(t, q, u, v, SIGMA, HALF, dtime, c)
    return ps.nonlocal_column(t, q, u, v, SIGMA, HALF, s['wth0'], s['wq0'], ustar, km, kh, to_z, dtime, c, **parts), km, kh


def test_the_constants_are_the_gusts_five_and_six_more_and_the_length_stretches_by_the_gravities():
    assert {k: ps.PARAMETERS[k] for k in sg.PARAMETERS} == sg.PARAMETERS
    assert {k: v for k, v in ps.PARAMETERS.items() if k not in sg.PARAMETERS} == dict(
        a_countergradient=7.2, beta_h=15.0, beta_s=5.0, ricr_stable=0.3, a_entrain=0.15, c_entrain_ustar=5.0)
    assert set(ps.FORTRAN_NAMES) == set(ps.PARAMETERS)
    # Holtslag and Boville's a and b from their d = 10: a = 0.85^2 d, b = 0.85 d
    assert ps.PARAMETERS['a_countergradient'] == pytest.approx(0.85 ** 2 * 10.0, abs=0.03)
    assert ps.PARAMETERS['b_excess'] == pytest.approx(0.85 * 10.0)
    assert ps.LAMBDA_EARTH_M == 160.0 and ps.WIND_FLOOR == 1.0 and ps.STABILITY == 5.0
    assert ps.stretched_length(G_MOON) == pytest.approx(160.0 * 9.80665 / G_MOON) == pytest.approx(966.04, abs=0.01)
    assert ps.stretched_length(9.80665) == pytest.approx(160.0)


def test_in_neutral_air_vdiffs_diffusivity_is_the_mixing_length_squared_times_the_shear():
    t, q, u, v = column(zi=1.0e6, q_bl=0.0)                         # one potential temperature, no vapour
    km, kh, to_z = ps.local_coefficients(t, q, u, v, SIGMA, HALF, 3600.0, C)
    for k in range(SIGMA.size - 1):
        zz = -C['gascon'] * 250.0 / G_MOON * math.log(HALF[k])
        for lam, kk in ((160.0, km[k]), (160.0 * math.sqrt(7.5), kh[k])):
            l_mix = lam * 0.4 * zz / (lam + 0.4 * zz)
            shear = max(1.0, abs(u[k] - u[k + 1])) / (SIGMA[k + 1] - SIGMA[k]) * to_z[k]
            kin = l_mix ** 2 * shear
            assert kk == pytest.approx(3600.0 * kin * to_z[k] ** 2 / (SIGMA[k + 1] - SIGMA[k]), rel=1e-12)


@pytest.mark.parametrize('parts', [dict(), dict(countergradient=False), dict(entrainment=False),
                                   dict(countergradient=False, entrainment=False)])
@pytest.mark.parametrize('surface', [None, kinematic(8.0, 100.0), kinematic(-15.0, 0.0), kinematic(0.0, 0.0)])
def test_the_diffusion_keeps_the_columns_heat_water_and_momentum(surface, parts):
    t, q, u, v = column(noise=0.2, seed=1)
    if surface is not None:
        surface = dict(surface, ustar=0.1)
    r = ps.vdiff(t, q, u, v, SIGMA, HALF, 3600.0, C, lamm=ps.stretched_length(G_MOON), surface=surface, **parts)
    for x, scale in ((r['dqdt'], np.abs(r['dqdt']).sum()), (r['dtdt_diffusion'], np.abs(r['dtdt_diffusion']).sum()),
                     (r['dudt'], np.abs(r['dudt']).sum())):
        assert abs(np.sum(DSIG * x)) <= 1e-12 * max(scale * DSIG.max(), 1e-300)
    # the dissipation's heating is the kinetic energy the column loses, no more
    mass = PS * DSIG / G_MOON
    ke_loss = -np.sum(mass * ((u + 3600.0 * r['dudt']) ** 2 - u ** 2) / 2.0) / 3600.0
    heat = np.sum(mass * C['acpd'] * (1.0 + C['ADV'] * q) * r['dtdt_dissipation'])
    assert heat == pytest.approx(ke_loss, rel=1e-9)


def test_in_free_convection_the_velocity_scale_and_prandtl_number_reach_their_limits():
    t, q, u, v = column()
    p, _, _ = scheme(t, q, u, v, kinematic(10.0, 100.0), 0.0)
    assert p['unstable'] and p['wm'] == pytest.approx(0.6 ** (1.0 / 3.0) * p['wstar'], rel=1e-12)
    assert p['pr'] == pytest.approx(0.1 * 0.4 * 7.2 / 0.6 ** (1.0 / 3.0), rel=1e-12)   # a k eps w*/w_m alone
    # w* from the buoyancy flux and the depth
    assert p['wstar'] ** 3 == pytest.approx(p['buoyancy'] * p['h'], rel=1e-12)
    # the depth lies at the mixed layer's top, between the levels bracketing 4 km, raised by the thermals' excess
    zf = p['z_full']
    assert 3500.0 < p['h'] < 6500.0 and p['excess'] > 0.0
    # the profile's diffusivity: k w z (1 - z/h)^2 inside h, nothing above
    inside = p['z_half'] < p['h']
    z = p['z_half'][inside]
    assert np.allclose(p['km_profile'][inside], 0.4 * p['wm'] * z * (1.0 - z / p['h']) ** 2, rtol=1e-12)
    assert np.allclose(p['kh_profile'][inside], p['km_profile'][inside] / p['pr'], rtol=1e-12)
    assert not np.any(p['km_profile'][~inside])
    assert zf[-1] < p['h']


def test_with_shear_the_scales_follow_u_star_and_the_prandtl_number_rises_toward_one():
    t, q, u, v = column()
    s = kinematic(10.0, 100.0)
    calm, _, _ = scheme(t, q, u, v, s, 0.0)
    windy, _, _ = scheme(t, q, u, v, s, 0.5)
    assert windy['wm'] ** 3 == pytest.approx(0.5 ** 3 + 0.6 * windy['wstar'] ** 3, rel=1e-12)
    assert calm['pr'] < windy['pr'] < 1.0 + 0.1 * 0.4 * 7.2


def test_the_countergradient_and_entrainment_fluxes_carry_heat_up_inside_h_and_down_at_its_top():
    t, q, u, v = column()
    p, _, _ = scheme(t, q, u, v, kinematic(10.0, 100.0), 0.1)
    inside = p['z_half'] < p['h']
    assert np.all(p['flux_countergradient_t'][inside] > 0.0) and np.all(p['flux_countergradient_q'][inside] > 0.0)
    assert not np.any(p['flux_countergradient_t'][~inside])
    ja = p['inversion_interface']
    zf = p['z_full']
    assert zf[ja] > p['h'] >= zf[ja + 1]                          # the interface between the levels bracketing h
    ft = p['flux_entrainment_t']
    # at h the virtual flux is -0.15 times the surface buoyancy flux (and 0.75 theta_v u*^3 / (g h) more)
    th = t / SIGMA ** AKAP
    thv = th * (1.0 + (1.0 / C['rdbrv'] - 1.0) * q)
    flux_thv = -p['entrainment_velocity'] * (thv[ja] - thv[ja + 1])
    expect = -0.15 * p['wthv0'] - 0.15 * 5.0 * 0.1 ** 3 * thv[-1] / (G_MOON * p['h'])
    assert flux_thv == pytest.approx(expect, rel=1e-12)
    assert ft[ja] < 0.0 and not np.any(ft[:ja])                    # down at the inversion, none above
    below = np.arange(ja + 1, SIGMA.size - 1)
    assert np.allclose(ft[below], ft[ja] * (p['z_half'][below] / p['h']) ** 3, rtol=1e-12)
    assert p['flux_entrainment_q'][ja] > 0.0                       # moist air out of the mixed layer
    # the explicit increments: the air above h cools, the mixed layer warms, and the sums of sigma times T and q stay
    dt_inc, dq_inc = p['dt_explicit'], p['dq_explicit']
    assert dt_inc[ja] < 0.0 and abs(np.sum(DSIG * dt_inc)) < 1e-13 and abs(np.sum(DSIG * dq_inc)) < 1e-17


def test_each_switch_takes_its_flux_off_and_leaves_the_depth_the_scales_and_the_diffusivities():
    t, q, u, v = column()
    s = kinematic(10.0, 100.0)
    whole, _, _ = scheme(t, q, u, v, s, 0.1)
    no_cg, _, _ = scheme(t, q, u, v, s, 0.1, countergradient=False)
    no_en, _, _ = scheme(t, q, u, v, s, 0.1, entrainment=False)
    for part in (no_cg, no_en):
        for k in ('h', 'wstar', 'wm', 'pr', 'excess'):
            assert part[k] == whole[k]
        assert np.array_equal(part['km'], whole['km']) and np.array_equal(part['kh'], whole['kh'])
    assert not np.any(no_cg['flux_countergradient_t']) and not np.any(no_cg['flux_countergradient_q'])
    assert np.array_equal(no_cg['flux_entrainment_t'], whole['flux_entrainment_t'])
    assert not np.any(no_en['flux_entrainment_t']) and not np.any(no_en['flux_entrainment_q'])
    assert no_en['inversion_interface'] is None and no_en['entrainment_velocity'] == 0.0
    assert np.array_equal(no_en['flux_countergradient_q'], whole['flux_countergradient_q'])
    # with both off the scheme is its profile alone: no explicit step
    bare, _, _ = scheme(t, q, u, v, s, 0.1, countergradient=False, entrainment=False)
    assert not np.any(bare['dt_explicit']) and not np.any(bare['dq_explicit'])
    assert np.any(whole['dt_explicit']) and np.array_equal(bare['kh'], whole['kh'])


def test_in_stable_air_the_scheme_has_no_excess_countergradient_or_entrainment():
    t, q, u, v = column(zi=0.0, lapse=3.0e-3)
    s = kinematic(-20.0, 0.0)
    p, km, _ = scheme(t, q, u, v, s, 0.3)
    assert not p['unstable'] and p['excess'] == 0.0 and p['pr'] == 1.0
    assert not np.any(p['dt_explicit']) and not np.any(p['dq_explicit'])
    assert np.array_equal(p['km_profile'], p['kh_profile'])
    calm, km, _ = scheme(t, q, u, v, s, 0.0)
    assert not np.any(calm['km_profile']) and np.array_equal(calm['km'], km)


def test_in_neutral_air_the_profile_is_karman_u_star_z_times_one_less_z_over_h_squared():
    """No surface buoyancy flux over a dry layer of one potential temperature 4 km deep: the velocity scale is u* at
    every height, heat's diffusivity is momentum's, and the depth is where the bulk number reaches CAM3's 0.3, in the
    stable air above the layer."""
    t, q, u, v = column(zi=4000.0, lapse=3.0e-3, q_bl=0.0)
    n, _, _ = scheme(t, q, u, v, dict(wth0=0.0, wq0=0.0), 0.3)
    assert not n['unstable'] and n['buoyancy'] == 0.0
    inside = n['z_half'] < n['h']
    z = n['z_half'][inside]
    assert inside.sum() >= 3 and 4000.0 < n['h'] < 6000.0
    assert np.allclose(n['km_profile'][inside], 0.4 * 0.3 * z * (1.0 - z / n['h']) ** 2, rtol=1e-12)
    assert np.array_equal(n['kh_profile'], n['km_profile'])
    # the depth by the rule itself, with the stable critical number
    th = t / SIGMA ** AKAP
    thv = th * (1.0 + (1.0 / C['rdbrv'] - 1.0) * q)
    assert n['h'] == sg.bulk_depth(u, v, thv, n['z_full'], thv[-1], 0.3, 0.3, G_MOON, 100.0)


def test_above_the_depth_the_diffusivities_are_plasims_own_and_inside_it_at_least_those():
    t, q, u, v = column()
    for ustar, s in ((0.1, kinematic(10.0, 100.0)), (0.3, kinematic(-20.0, 0.0)), (0.3, dict(wth0=0.0, wq0=0.0))):
        p, km, kh = scheme(t, q, u, v, s, ustar)
        inside = p['z_half'] < p['h']
        assert np.array_equal(p['km'][~inside], km[~inside]) and np.array_equal(p['kh'][~inside], kh[~inside])
        assert np.all(p['kh'][inside] >= kh[inside]) and np.all(p['km'][inside] >= km[inside])
    p, km, kh = scheme(t, q, u, v, kinematic(10.0, 100.0), 0.1)
    assert np.any(p['kh'] > kh)
    # and with the scheme the air above h takes vdiff's own tendencies but for the entrainment's level
    s = dict(kinematic(10.0, 100.0), ustar=0.1)
    local = ps.vdiff(t, q, u, v, SIGMA, HALF, 3600.0, C)
    bare = ps.vdiff(t, q, u, v, SIGMA, HALF, 3600.0, C, surface=s, countergradient=False, entrainment=False)
    top = int(np.flatnonzero(~(bare['pbl']['z_half'] < bare['pbl']['h']))[-1])   # the highest interface inside h is top + 1
    assert top >= 2 and np.allclose(bare['dqdt'][:top - 1], local['dqdt'][:top - 1], rtol=1e-6, atol=1e-18)


def test_a_profile_the_explicit_step_would_leave_negative_keeps_its_vapour():
    t, q, u, v = column(q_bl=1.0e-9, q_scale=1.0e9)
    p, _, _ = scheme(t, q, u, v, kinematic(10.0, 300.0), 0.1)
    assert p['vapour_kept'] and not np.any(p['dq_explicit']) and np.any(p['dt_explicit'])


def test_on_one_column_in_sigma_the_depth_goes_as_one_over_gravity_and_the_scales_keep_their_values():
    """Heights go as 1/g on a column given in sigma and the buoyancy as g, so the bulk number, the excess and the
    depth's place among the levels stay; w*, w_m, Pr, the entrainment velocity's flux and every sigma-form profile
    diffusivity times g stay, and the kinematic profile goes as 1/g."""
    t, q, u, v = column()
    s = kinematic(10.0, 100.0)
    for ustar in (0.0, 0.2):
        here, _, _ = scheme(t, q, u, v, s, ustar)
        other = dict(C, ga=9.80665)
        there, _, _ = scheme(t, q, u, v, s, ustar, c=other)
        assert there['h'] * other['ga'] == pytest.approx(here['h'] * C['ga'], rel=1e-12)
        for k in ('wstar', 'wm', 'pr', 'excess'):
            assert there[k] == pytest.approx(here[k], rel=1e-12)
        assert np.array_equal(there['inside'], here['inside'])
        assert there['inversion_interface'] == here['inversion_interface']
        inside = here['inside']
        assert np.allclose(there['kh_profile'][inside] * other['ga'], here['kh_profile'][inside] * C['ga'], rtol=1e-12)
        # the entrainment's flux of theta_v at h, -0.15 (theta_v/g)(w*^3 + 5 u*^3)/h, keeps its value: g h stays
        assert there['entrainment_flux_thv'] == pytest.approx(here['entrainment_flux_thv'], rel=1e-12)
        # in sigma form the profile's diffusivity goes as g: dtime K (g sigma/(R T))^2 / dsigma
        assert np.allclose(there['kh_profile'][inside] * there['fac'][inside] / other['ga'],
                           here['kh_profile'][inside] * here['fac'][inside] / C['ga'], rtol=1e-12)


def test_the_python_copy_gives_terlunas_numbers():
    """Terluna's pbl_scheme.py at 0800daaf, run on the gust's written-out column on 2026-11-30, gave these; over its
    own tests' 24 columns at both mixing lengths the copy here gave its every number bit for bit that day
    (PROVENANCE.md)."""
    pins = {'moon': (LUNAR, 121590.0, 12276.086716646378, 0.9358915861743418, 0.7898961396055101, 0.6970380776920384,
                     0.13681445208204793, 0.0006928159716753586, 2.4498322045409906e-05, 1.6220892734188065e-07,
                     4.840816720272158e-05),
            'earth': (EARTH, 101325.0, 2049.5292530597685, 0.9981571638554125, 0.842348400111993, 0.6858226985170114,
                      0.154855680083196, 0.0008363963239259952, 5.108469234388004e-05, 6.042743223361199e-07,
                      0.00022432512698260926)}
    for c, ps_pa, h, wstar, wm, pr, excess, we, sum_t, sum_q, sum_u in pins.values():
        x = pinned_column(c, ps_pa)
        sigma = ps.full_sigma(PIN_HALF)
        t = PIN_THETA * sigma ** (c['gascon'] / c['acpd'])
        s = ps.surface_from_plasim(x['dshfl'], x['devap'], x['dust3'], 302.5, ps_pa, PIN_Q[-1], c)
        r = ps.vdiff(t, PIN_Q, PIN_U, PIN_V, sigma, PIN_HALF, 3600.0, c, surface=s)
        p = r['pbl']
        got = (p['h'], p['wstar'], p['wm'], p['pr'], p['excess'], p['entrainment_velocity'], np.abs(r['dtdt']).sum(),
               np.abs(r['dqdt']).sum(), np.abs(r['dudt']).sum())
        assert got == pytest.approx((h, wstar, wm, pr, excess, we, sum_t, sum_q, sum_u), rel=1e-12)
        assert p['inversion_interface'] == 2 and p['unstable'] and not p['vapour_kept']
        assert np.array_equal(ps.info(p), [p['h'], p['wstar'], p['wm'], p['pr'], p['excess'], p['entrainment_velocity'],
                                           1.0, 0.0, 3.0, p['buoyancy'], p['ustar'], p['h_first']])


def test_full_levels_lie_midway_in_sigma_and_heights_follow_the_hypsometric_relation():
    assert np.allclose(SIGMA, 0.5 * (np.r_[0.0, HALF[:-1]] + HALF))
    t = np.full(SIGMA.size, 280.0)
    zf, zh = ps.heights(t, np.zeros(SIGMA.size), SIGMA, HALF, G_MOON, C['gascon'], C['rdbrv'])
    assert np.allclose(zh[:-1], C['gascon'] * 280.0 / G_MOON * np.log(1.0 / HALF[:-1])) and zh[-1] == 0.0
    assert np.allclose(zf, C['gascon'] * 280.0 / G_MOON * np.log(1.0 / SIGMA))
