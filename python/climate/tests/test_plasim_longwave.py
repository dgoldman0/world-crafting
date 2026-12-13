"""Tests of the off-line copy of PlaSim's clear-sky longwave (climate/gcm/plasim_longwave.py) on columns built here:
the level set, the terms the lab's patches add, ozone, the switches and the reader of a run folder's settings. The
copy's test against stored columns of two runs is in test_longwave_fixture.py.

Brought from Terluna's climate/tests/test_plasim_longwave.py at 186b294 (python/provenance.json): its three tests are
kept in the copy's new terms, fluxes of many columns, and the others are the lab's."""
import numpy as np
import pytest

from climate.gcm import plasim_longwave as pl

HALF = np.array([0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7651, 0.8816, 0.9666, 1.0])
T = np.linspace(215.0, 292.0, 10)[None, :]
Q = np.geomspace(2e-6, 0.012, 10)[None, :]
TS, PS = np.array([296.0]), np.array([121590.0])
LAND, SEA = np.array([1.0]), np.array([0.0])
MOON = dict(gravity=1.6242, co2_ppmv=400.0, th2oc=0.004)


def column(land=LAND, **kw):
    return pl.lwr(T, TS, Q, PS, land, HALF, **{**MOON, **kw})


def test_a_level_set_gives_its_full_levels_and_depths():
    sigma, edges, depth = pl.layers(HALF)
    assert np.allclose(sigma, [0.0383, 0.1191, 0.21085, 0.31685, 0.4368, 0.5668, 0.69935, 0.82335, 0.9241, 0.9833])
    assert edges[0] == 0.0 and np.isclose(depth.sum(), 1.0) and np.allclose(sigma, edges[:-1] + depth / 2)


@pytest.mark.parametrize('half', ([0.2, 0.5, 0.9], [0.5, 0.4, 1.0], [0.0, 0.5, 1.0], [1.0]))
def test_half_levels_that_fail_to_rise_to_the_ground_are_refused(half):
    with pytest.raises(ValueError, match='half levels rise'):
        pl.layers(half)


def test_an_isothermal_column_over_a_black_surface_sends_the_surfaces_emission_to_space():
    out = pl.lwr(np.full((1, 10), 280.0), np.array([280.0]), Q, PS, LAND, HALF, **MOON)
    assert np.isclose(-out['net'][0, 0], pl.SBK * 280.0 ** 4, rtol=1e-12)
    assert np.isclose(out['up'][0, -1], -pl.SBK * 280.0 ** 4)


def test_many_columns_come_out_as_each_alone():
    t = np.vstack([T, T + 7.0, T - 11.0])
    q = np.vstack([Q, 0.4 * Q, 2.0 * Q])
    ts, ps, land = np.array([296.0, 301.0, 280.0]), np.array([121590.0, 98000.0, 125000.0]), np.array([1.0, 0.0, 0.0])
    together = pl.lwr(t, ts, q, ps, land, HALF, **MOON)['net']
    for k in range(3):
        alone = pl.lwr(t[k:k + 1], ts[k:k + 1], q[k:k + 1], ps[k:k + 1], land[k:k + 1], HALF, **MOON)['net']
        assert np.array_equal(together[k:k + 1], alone)


def test_columns_of_another_shape_than_the_level_set_are_refused():
    with pytest.raises(ValueError, match='level set holds 10 levels'):
        pl.lwr(T[:, :9], TS, Q[:, :9], PS, LAND, HALF, **MOON)
    with pytest.raises(ValueError, match='surface values'):
        pl.lwr(T, np.array([296.0, 297.0]), Q, PS, LAND, HALF, **MOON)


def test_a_layers_correction_takes_its_escape_from_that_layer_and_gives_it_to_space():
    tref = np.append(T[0], TS[0])
    zero = dict(land=np.zeros(11), sea=np.zeros(11), temperature_k=tref)
    one = dict(land=np.where(np.arange(11) == 8, 5.0, 0.0), sea=np.zeros(11), temperature_k=tref)
    plain = column()['net']
    with_zero = pl.with_escape(plain, pl.escape(T, TS, pl.correction_rows(LAND, zero), tref))
    with_one = pl.with_escape(plain, pl.escape(T, TS, pl.correction_rows(LAND, one), tref))
    assert np.array_equal(with_zero, plain)
    convergence = lambda net: net[0, :-1] - net[0, 1:]                 # noqa: E731
    lost = convergence(plain) - convergence(with_one)                  # W/m2 each layer gave up
    assert np.isclose(lost[8], 5.0) and np.allclose(np.delete(lost, 8), 0.0, atol=1e-9)
    assert np.isclose(plain[0, 0] - with_one[0, 0], 5.0) and np.isclose(with_one[0, -1], plain[0, -1])


def test_the_grounds_term_leaves_the_ground_and_reaches_the_top():
    tref = np.append(T[0], TS[0])
    table = dict(land=np.where(np.arange(11) == 10, 3.0, 0.0), sea=np.zeros(11), temperature_k=tref)
    plain = column()['net']
    net = pl.with_escape(plain, pl.escape(T, TS, pl.correction_rows(LAND, table), tref))
    assert np.allclose(plain - net, 3.0)                               # every level above carries it upward


def test_the_sea_and_sea_ice_take_the_seas_row_and_a_share_mixes_the_two():
    table = dict(land=np.full(11, 2.0), sea=np.full(11, 1.0), temperature_k=np.append(T[0], TS[0]))
    assert np.array_equal(pl.correction_rows(np.array([1.0, 0.0, 0.25]), table)[:, 0], [2.0, 1.0, 1.25])
    over_sea = column(SEA)                                             # sea ice enters as a land share of 0
    net = pl.with_escape(over_sea['net'], pl.escape(T, TS, pl.correction_rows(SEA, table), table['temperature_k']))
    assert np.isclose(over_sea['net'][0, 0] - net[0, 0], 11.0) and over_sea['emissivity'][0] == pl.EPS_SEA


def test_an_escape_scales_with_the_fourth_power_of_each_layers_temperature():
    tref = np.append(T[0], TS[0])
    terms = pl.escape(1.1 * T, 0.9 * TS, np.full(11, 4.0), tref)
    assert np.allclose(terms[0, :10], 4.0 * 1.1 ** 4) and np.isclose(terms[0, 10], 4.0 * 0.9 ** 4)
    with pytest.raises(ValueError, match='10 layers and the ground'):
        pl.escape(T, TS, np.full(10, 4.0), tref)
    assert np.array_equal(pl.escape(1.1 * T, 0.9 * TS, np.full(11, 4.0), tref, 4), terms)       # 4 where unstated


def test_an_escape_takes_the_exponent_of_patch_27_and_holds_its_rows_fixed_at_zero():
    tref = np.append(T[0], TS[0])
    row = np.linspace(-6.0, 9.0, 11)
    for n in pl.EXPONENTS:
        terms = pl.escape(1.1 * T, 0.9 * TS, row, tref, n)
        assert np.allclose(terms[0, :10], row[:10] * 1.1 ** n) and np.isclose(terms[0, 10], row[10] * 0.9 ** n)
    # at 0 each term is its coefficient whatever the temperatures, the reference's among them
    fixed = pl.escape(np.vstack([T, T + 40.0]), np.array([296.0, 230.0]), row, 0.5 * tref, 0)
    assert np.array_equal(fixed, np.vstack([row, row]))
    plain = column()['net']
    table = dict(land=row, sea=np.zeros(11), temperature_k=0.9 * tref)
    held = pl.with_escape(plain, pl.escape(T, TS, pl.correction_rows(LAND, table), table['temperature_k'], 0))
    scaled = pl.with_escape(plain, pl.escape(T, TS, pl.correction_rows(LAND, table), table['temperature_k']))
    assert np.isclose(plain[0, 0] - held[0, 0], row.sum())             # the rows' sum leaves at the top
    assert np.isclose(plain[0, 0] - scaled[0, 0], row.sum() / 0.9 ** 4)
    for bad in (5, -1, 2.0, 0.5, True, None, '4'):
        with pytest.raises(ValueError, match='an integer from 0 to 4'):
            pl.escape(T, TS, row, tref, bad)
    assert pl.exponent_of(np.int64(3)) == 3 and pl.EXPONENTS == (0, 1, 2, 3, 4) and pl.FOURTH_POWER == 4


def test_the_reflected_infrared_stays_with_the_sea_and_leaves_the_air_above():
    land, sea = column(LAND), column(SEA)
    reflected = (1.0 - pl.EPS_SEA) * sea['down'][0, -1]
    assert np.isclose(land['down'][0, -1], sea['down'][0, -1])
    # the sea emits 2% less and keeps the whole downward flux; each level above carries the reflected share upward
    assert np.isclose(sea['up'][0, -1], pl.EPS_SEA * land['up'][0, -1])
    assert np.isclose(sea['up'][0, 9] - land['up'][0, 9],
                      sea['to_ground'][0, 9] * (0.02 * pl.SBK * TS[0] ** 4 - reflected))


def test_mko3s_ozone_sums_to_its_column_and_lowers_the_outgoing_infrared():
    kw = dict(gravity=9.80665, gas_constant=287.04, steps_per_year=17532)
    amount = pl.ozone(np.vstack([T, T]), np.array([0.5, -0.5]), np.array([0, 0]), HALF, **kw)
    column_cm = 0.25 + 0.11 * 0.5 + 0.08 * np.array([0.5, -0.5]) * np.cos(2.0 * np.pi * (0.0 - 0.25))
    assert np.allclose(amount.sum(axis=1), column_cm) and np.all(amount > 0.0)
    assert np.all(np.diff(amount, axis=1) < 0.0)                       # the top layer holds the most of it
    half_year = pl.ozone(T, np.array([0.5]), np.array([17532 // 4]), HALF, **kw)
    assert np.isclose(half_year.sum(), 0.25 + 0.055 + 0.04)            # the season's term at its peak
    assert np.allclose(pl.ozone(T, np.array([0.5]), np.array([0]), HALF, profile=pl.OzoneProfile(scale=2.0), **kw),
                       2.0 * amount[:1])
    earth = dict(gravity=9.80665, co2_ppmv=400.0, th2oc=0.024)
    ps = np.array([101325.0])
    bare = pl.lwr(T, TS, Q, ps, LAND, HALF, **earth)['net'][0, 0]
    with_ozone = pl.lwr(T, TS, Q, ps, LAND, HALF, ozone_cm=amount[:1], **earth)['net'][0, 0]
    assert 1.0 < with_ozone - bare < 15.0                              # ozone holds back a few W/m2 of the outgoing


def test_ozone_refuses_another_count_of_levels_and_a_year_without_steps():
    kw = dict(gravity=9.80665, gas_constant=287.04)
    with pytest.raises(ValueError, match='half levels bound 10'):
        pl.ozone(T[:, :9], np.array([0.0]), np.array([0]), HALF, steps_per_year=17532, **kw)
    with pytest.raises(ValueError, match="steps of the model's year"):
        pl.ozone(T, np.array([0.0]), np.array([0]), HALF, steps_per_year=0, **kw)


def test_the_continuum_the_pressure_switch_and_the_tops_flux_enter_as_the_routine_takes_them():
    base = column()
    assert -column(th2oc=0.0)['net'][0, 0] > -base['net'][0, 0] > -column(th2oc=0.024)['net'][0, 0]
    at_reference = pl.lwr(T, TS, Q, np.array([pl.UNBROADENED_PA]), LAND, HALF, **MOON)['net']
    unbroadened = pl.lwr(T, TS, Q, np.array([pl.UNBROADENED_PA]), LAND, HALF, pressure_broadening=False, **MOON)['net']
    assert np.allclose(at_reference, unbroadened, rtol=1e-12)
    assert not np.allclose(column(pressure_broadening=False)['net'], base['net'])
    lit = column(top_down=10.0)
    assert np.isclose(lit['down'][0, 0] - base['down'][0, 0], 10.0)
    assert 0.0 < lit['down'][0, -1] - base['down'][0, -1] < 10.0       # part of it reaches the ground
    assert not np.allclose(column(tpofmt=0.9)['net'], base['net'])


def write_run(folder, radmod='', planet=' GA = 1.6242\n GASCON = 288.37\n SIDEREAL_YEAR = 31558149.5\n',
              plasim=' MPSTEP = 30.0\n'):
    folder.mkdir()
    (folder / 'planet_namelist').write_text(f' &planet_nl\n{planet} /END\n')
    (folder / 'plasim_namelist').write_text(f' &plasim_nl\n{plasim} /END\n')
    (folder / 'radmod_namelist').write_text(f' &radmod_nl\n{radmod} /END\n')
    return folder


def test_a_run_folders_settings_reach_the_copy(tmp_path):
    run = write_run(tmp_path / 'run', ' CO2 = 400.0\n TH2OC = 0.004\n NO3 = 0\n NTWILW = 1\n NLWCORR = 1\n NGASBANDS = 1\n'
                    ' IRTOPDAY = 2.5\n')
    rows = lambda *values: ''.join(' '.join(f'{v:.6e}' for v in np.full(11, x)) + '\n' for x in values)   # noqa: E731
    (run / 'twilight.dat').write_text('1\n0.0 ' + ' '.join(['0.0'] * 11) + '\n' + rows(1.5, 280.0))
    (run / 'lwcorr.dat').write_text(rows(2.0, 1.0, 290.0))
    s = pl.Settings.from_run(run, 10)
    assert (s.gravity, s.gas_constant, s.co2_ppmv, s.th2oc, s.ozone) == (1.6242, 288.37, 400.0, 0.004, False)
    assert s.steps_per_year == 17532 and s.top_day == 2.5 and s.top_night == 0.0 and s.tpofmt == 1.0
    assert s.switches == dict(NO3=0, NPBROADEN=1, NTWILW=1, NTWLCLEAR=0, NGASBANDS=1, NLWCORR=1)
    state = dict(t=T, ts=TS, q=Q, ps=PS, land=SEA, sun_up=np.array([True]))
    out = pl.clear_sky(state, HALF, s)
    plain = pl.lwr(T, TS, Q, PS, SEA, HALF, top_down=2.5, **MOON)['net']
    assert np.array_equal(out['plain'], plain)
    scale = (np.append(T[0], TS[0]) / 280.0) ** 4
    both = (1.5 * scale).sum() + (1.0 * (np.append(T[0], TS[0]) / 290.0) ** 4).sum()
    assert np.isclose(plain[0, 0] - out['net'][0, 0], both)
    alone = pl.clear_sky(state, HALF, s, correction=None)['net']
    assert np.isclose(plain[0, 0] - alone[0, 0], (1.5 * scale).sum())
    other = dict(land=np.zeros(11), sea=np.full(11, 3.0), temperature_k=np.append(T[0], TS[0]))
    swapped = pl.clear_sky(state, HALF, s, curved_air=False, correction=other)['net']
    assert np.isclose(plain[0, 0] - swapped[0, 0], 33.0)
    night = pl.clear_sky(dict(state, sun_up=np.array([False])), HALF, s, curved_air=False, correction=None)
    assert np.array_equal(night['net'], pl.lwr(T, TS, Q, PS, SEA, HALF, **MOON)['net'])
    # the folder states no NLWCEXP, so the run's rows scale with the fourth power, as an exponent of 4 states it
    assert s.correction_exponent == 4
    assert np.array_equal(pl.clear_sky(state, HALF, s, exponent=4)['net'], out['net'])
    assert np.array_equal(pl.clear_sky(state, HALF, s, curved_air=False, correction=other, exponent=4)['net'], swapped)


def test_a_run_folders_exponent_reaches_the_copys_correction_and_leaves_the_curved_airs_escape(tmp_path):
    """NLWCEXP (patch 27) in radmod_namelist: the copy applies the run's own table with the run's exponent; a
    table given in its place with its own exponent where it states one, as a fit's calibration does, and with the
    fourth power otherwise; either with an exponent that is stated. The curved air's escape keeps its fourth
    power."""
    radmod = ' CO2 = 400.0\n TH2OC = 0.004\n NO3 = 0\n NTWILW = 1\n NLWCORR = 1\n NLWCEXP = 0\n'
    run = write_run(tmp_path / 'run', radmod)
    rows = lambda *values: ''.join(' '.join(f'{v:.6e}' for v in np.full(11, x)) + '\n' for x in values)   # noqa: E731
    (run / 'twilight.dat').write_text('1\n0.0 ' + ' '.join(['0.0'] * 11) + '\n' + rows(1.5, 280.0))
    (run / 'lwcorr.dat').write_text(rows(2.0, 1.0, 290.0))
    s = pl.Settings.from_run(run, 10)
    assert s.correction_exponent == 0 and s.switches['NLWCORR'] == 1 and 'NLWCEXP' not in s.switches
    state = dict(t=T, ts=TS, q=Q, ps=PS, land=SEA)
    plain = pl.lwr(T, TS, Q, PS, SEA, HALF, **MOON)['net']
    temps = np.append(T[0], TS[0])
    curved = (1.5 * (temps / 280.0) ** 4).sum()
    out = pl.clear_sky(state, HALF, s)
    assert np.isclose(plain[0, 0] - out['net'][0, 0], curved + 11 * 1.0)             # the sea's row, held fixed
    assert np.isclose(plain[0, -1] - out['net'][0, -1], 1.5 * (TS[0] / 280.0) ** 4 + 1.0)
    as_fourth = pl.clear_sky(state, HALF, s, exponent=4)['net']
    assert np.isclose(plain[0, 0] - as_fourth[0, 0], curved + (1.0 * (temps / 290.0) ** 4).sum())
    other = dict(land=np.zeros(11), sea=np.full(11, 3.0), temperature_k=0.5 * temps)
    given = lambda table, **kw: plain[0, 0] - pl.clear_sky(state, HALF, s, curved_air=False, correction=table,   # noqa: E731
                                                           **kw)['net'][0, 0]
    assert np.isclose(given(other), 33.0 * 16.0)                       # three rows alone: patch 09's fourth power
    assert np.isclose(given(dict(other, exponent=0)), 33.0)            # a calibration fitted with its rows held fixed
    assert np.isclose(given(dict(other, exponent=0), exponent=2), 33.0 * 4.0) and np.isclose(given(other, exponent=0), 33.0)
    assert pl.table_exponent(other) == 4 and pl.table_exponent(dict(other, exponent=1)) == 1
    assert pl.table_exponent(dict(other, exponent=1), 3) == 3
    with pytest.raises(ValueError, match='an integer from 0 to 4'):
        pl.table_exponent(dict(other, exponent=7))
    for n in (1, 2, 3, 4):
        folder = write_run(tmp_path / f'run{n}', f' NLWCEXP = {n}\n')
        assert pl.Settings.from_run(folder, 10).correction_exponent == n


def test_a_run_without_stated_switches_takes_radmods_defaults(tmp_path):
    s = pl.Settings.from_run(write_run(tmp_path / 'run'), 10)
    assert (s.co2_ppmv, s.th2oc, s.ozone, s.pressure_broadening) == (360.0, 0.024, True, True)
    assert s.curved_air is None and s.correction is None and s.ozone_profile == pl.OzoneProfile()
    assert s.correction_exponent == 4 and pl.RADMOD_DEFAULTS['NLWCEXP'] == 4       # patch 27's default, patch 09's form
    state = dict(t=T, ts=TS, q=Q, ps=PS, land=LAND, sin_latitude=np.array([0.3]), step=np.array([4000]))
    o3 = pl.ozone(T, 0.3, 4000, HALF, gravity=1.6242, gas_constant=288.37, steps_per_year=17532)
    assert np.array_equal(pl.clear_sky(state, HALF, s)['ozone_cm'], o3)


@pytest.mark.parametrize('radmod, planet, plasim, message', (
    (' NO3 = 2\n', None, None, 'ozone read from a file'),
    (' NLWR = 0\n', None, None, 'computes no longwave'),
    ('', ' GASCON = 288.37\n', None, 'states no GA'),
    ('', None, ' NSTPW = 48\n', 'states no MPSTEP'),
    (' NLWCEXP = 5\n', None, None, 'NLWCEXP is 5, where patch 27 reads an integer from 0 to 4'),
    (' NLWCEXP = -1\n', None, None, 'NLWCEXP is -1'),
    (' NLWCEXP = 2.0\n', None, None, 'NLWCEXP is 2.0'),
))
def test_settings_the_copy_lacks_are_refused(tmp_path, radmod, planet, plasim, message):
    kw = {k: v for k, v in (('planet', planet), ('plasim', plasim)) if v is not None}
    with pytest.raises(ValueError, match=message):
        pl.Settings.from_run(write_run(tmp_path / 'run', radmod, **kw), 10)


def test_a_table_of_another_width_than_the_level_set_is_refused(tmp_path):
    run = write_run(tmp_path / 'run', ' NLWCORR = 1\n')
    (run / 'lwcorr.dat').write_text('1.0 2.0\n1.0 2.0\n280.0 290.0\n')
    with pytest.raises(ValueError, match='take 11 a row'):
        pl.Settings.from_run(run, 10)
