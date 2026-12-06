"""Tests of the fit of the longwave correction by height (climate/gcm/longwave_fit.py) on errors built here: the
errors' closure, the formula's return of a known table and its removal of each mean error, the two treatments of
the ground, the weights, the exponent of T / T_ref from rows held fixed to patch 09's fourth power, the residuals
by half and by band, the table's text, the product and each refusal; on a stand-in for the gas tables' kernel, a
pass on a named product, its report against the tables' range, its refusal of a sample beyond it and the override.
The reference pass on the tool's own table runs where that table stands in the tool's cache."""
import json

import numpy as np
import pytest

from atmosphere.radiative_convective import ck, gas_tables as gt, thermodynamics as td
from atmosphere.tests import gas_tables_standin as standin
from climate.gcm import longwave_fit as lf
from climate.gcm import longwave_reference as lr
from climate.gcm import plasim_longwave as pl

HALF = np.array([0.1, 0.3, 0.6, 0.85, 1.0])
N = HALF.size
RNG = np.random.default_rng(7)
COLUMNS = 240
LAND = (np.arange(COLUMNS) % 3 == 0).astype(float)
WEIGHT = 0.5 + RNG.random(COLUMNS)
LAT = np.linspace(-88.0, 88.0, COLUMNS)
TEMPS = np.array([200.0, 225.0, 250.0, 270.0, 285.0, 290.0])[None, :] + 12.0 * RNG.standard_normal((COLUMNS, N + 1))
TRUE = dict(land=[1.5, 6.0, -2.0, -5.0, -1.0, -3.0], sea=[2.0, 8.0, -1.0, -6.0, -12.0, 7.0])
SETTINGS = pl.Settings(gravity=9.80665, gas_constant=287.04, co2_ppmv=400.0, th2oc=0.024, steps_per_year=17532,
                       switches=dict(NO3=0, NLWCORR=0))
WORLD = lr.World(gravity=9.80665, air=td.earthlike_air(101325.0, 400.0))
needs_table = pytest.mark.skipif(not lr.table_present(), reason="the correlated-k table is absent from the reference "
                                 "tool's cache; lab/validation/longwave_fit_tool.json states what building it takes")


def reference_temperatures():
    return ((TEMPS * WEIGHT[:, None]).sum(axis=0) / WEIGHT.sum()).round(3)


def exact_errors():
    table = dict(TRUE, temperature_k=reference_temperatures())
    return lf.applied(TEMPS, LAND, table), table


def test_a_columns_errors_sum_to_the_difference_at_the_top():
    copy, ref = RNG.random((4, N + 1)) * 100.0, RNG.random((4, N + 1)) * 100.0
    err = lf.errors(-copy, -ref)
    assert err.shape == (4, N + 1) and np.allclose(err.sum(axis=1), -(copy - ref)[:, 0])
    assert np.allclose(err[:, -1], -(copy - ref)[:, -1]) and np.allclose(err[:, 2], -(copy - ref)[:, 2] + (copy - ref)[:, 3])
    with pytest.raises(ValueError, match='where the reference holds'):
        lf.errors(copy, ref[:, :-1])


def test_the_fit_returns_a_table_whose_terms_made_the_errors():
    err, table = exact_errors()
    found = lf.fit(err, TEMPS, LAND, WEIGHT)
    assert found['land'] == TRUE['land'] and found['sea'] == TRUE['sea']
    assert np.array_equal(found['temperature_k'], table['temperature_k'])
    assert np.allclose(lf.residual(err, TEMPS, LAND, found), 0.0, atol=1e-12)


def test_the_fit_removes_each_mean_error_over_land_and_over_sea():
    err = exact_errors()[0] + 4.0 * RNG.standard_normal((COLUMNS, N + 1)) + np.linspace(-3.0, 3.0, COLUMNS)[:, None]
    table = lf.fit(err, TEMPS, LAND, WEIGHT)
    left = lf.means(lf.with_top(lf.residual(err, TEMPS, LAND, table)), LAND, WEIGHT, LAT)
    assert np.abs(left['land']).max() < 2e-4 and np.abs(left['sea']).max() < 2e-4      # the rounding to four places
    assert np.abs(left['90S-60S']).max() > 1.0                                         # a pattern by latitude stays
    before, after = lf.rms(err, LAND, WEIGHT), lf.rms(lf.residual(err, TEMPS, LAND, table), LAND, WEIGHT)
    assert np.all(np.array(after['all']) < np.array(before['all']))
    # each term is the weighted mean error over the weighted mean of (T / T_ref)^4
    sea = LAND <= 0.5
    scale = (TEMPS[sea, 1] / table['temperature_k'][1]) ** 4
    by_hand = (WEIGHT[sea] * err[sea, 1]).sum() / (WEIGHT[sea] * scale).sum()
    assert table['sea'][1] == round(by_hand, 4)
    unweighted = lf.fit(err, TEMPS, LAND, np.ones(COLUMNS))
    assert unweighted['sea'][1] != table['sea'][1]


@pytest.mark.parametrize('exponent', pl.EXPONENTS)
def test_under_each_exponent_the_fit_returns_the_table_whose_terms_made_the_errors(exponent):
    table = dict(TRUE, temperature_k=reference_temperatures())
    err = lf.applied(TEMPS, LAND, table, exponent)
    found = lf.fit(err, TEMPS, LAND, WEIGHT, exponent=exponent)
    assert found['land'] == TRUE['land'] and found['sea'] == TRUE['sea']
    assert np.array_equal(found['temperature_k'], table['temperature_k'])
    assert np.allclose(lf.residual(err, TEMPS, LAND, found, exponent=exponent), 0.0, atol=1e-12)
    # the same rows applied under another exponent leave errors: in the worst layer more than 0.3 W/m2 of root
    # mean square for each unit between the two exponents
    for other in set(pl.EXPONENTS) - {exponent}:
        left = lf.rms(lf.residual(err, TEMPS, LAND, found, exponent=other), LAND, WEIGHT)['all']
        assert max(left) > 0.3 * abs(exponent - other)
    # each term is the weighted mean error over the weighted mean of (T / T_ref)^n, and removes that mean error
    noisy = err + 4.0 * np.random.default_rng(11).standard_normal(err.shape)
    fitted = lf.fit(noisy, TEMPS, LAND, WEIGHT, exponent=exponent)
    sea = LAND <= 0.5
    scale = (TEMPS[sea, 1] / fitted['temperature_k'][1]) ** exponent
    assert fitted['sea'][1] == round((WEIGHT[sea] * noisy[sea, 1]).sum() / (WEIGHT[sea] * scale).sum(), 4)
    means = lf.means(lf.with_top(lf.residual(noisy, TEMPS, LAND, fitted, exponent=exponent)), LAND, WEIGHT, LAT)
    assert np.abs(means['land']).max() < 2e-4 and np.abs(means['sea']).max() < 2e-4


def test_the_exponent_is_four_where_none_is_stated():
    err = exact_errors()[0] + 2.0 * np.random.default_rng(3).standard_normal((COLUMNS, N + 1))
    unstated, stated = lf.fit(err, TEMPS, LAND, WEIGHT), lf.fit(err, TEMPS, LAND, WEIGHT, exponent=4)
    assert unstated == stated and 'exponent' not in stated            # the table's three rows, as lwcorr.dat holds them
    assert np.array_equal(lf.applied(TEMPS, LAND, stated), lf.applied(TEMPS, LAND, stated, 4))
    assert np.array_equal(lf.residual(err, TEMPS, LAND, stated), lf.residual(err, TEMPS, LAND, stated, exponent=4))
    # a table that states its own exponent, as a product's calibration does, is applied with it unless one is stated
    fixed = dict(lf.fit(err, TEMPS, LAND, WEIGHT, exponent=0), exponent=0)
    assert np.array_equal(lf.applied(TEMPS, LAND, fixed), lf.applied(TEMPS, LAND, fixed, 0))
    assert np.array_equal(lf.residual(err, TEMPS, LAND, fixed), lf.residual(err, TEMPS, LAND, fixed, exponent=0))
    assert not np.allclose(lf.applied(TEMPS, LAND, fixed), lf.applied(TEMPS, LAND, fixed, 4))
    assert np.array_equal(lf.applied(TEMPS, LAND, dict(stated, exponent=4)), lf.applied(TEMPS, LAND, stated))
    for bad in (5, -1, 0.0, 2.5, True, None):
        with pytest.raises(ValueError, match='an integer from 0 to 4'):
            lf.fit(err, TEMPS, LAND, WEIGHT, exponent=bad)
        if bad is not None:                                        # unstated, `applied` takes the table's own or 4
            with pytest.raises(ValueError, match='an integer from 0 to 4'):
                lf.applied(TEMPS, LAND, stated, bad)


def test_rows_held_fixed_are_the_mean_errors_and_add_the_same_at_every_temperature():
    err = exact_errors()[0] + 4.0 * np.random.default_rng(5).standard_normal((COLUMNS, N + 1))
    table, fourth = lf.fit(err, TEMPS, LAND, WEIGHT, exponent=0), lf.fit(err, TEMPS, LAND, WEIGHT)
    for name, sel in (('land', LAND > 0.5), ('sea', LAND <= 0.5)):
        mean = (WEIGHT[sel, None] * err[sel]).sum(axis=0) / WEIGHT[sel].sum()
        assert table[name] == mean.round(4).tolist() and table[name] != fourth[name]
        added = lf.applied(TEMPS, LAND, table, 0)[sel]
        assert np.array_equal(added, np.tile(table[name], (sel.sum(), 1)))        # the row itself on every column
    assert table['temperature_k'] == fourth['temperature_k']       # stated in lwcorr.dat, where the model divides by them
    colder = TEMPS - 40.0
    assert np.array_equal(lf.applied(colder, LAND, table, 0), lf.applied(TEMPS, LAND, table, 0))
    assert not np.allclose(lf.applied(colder, LAND, fourth), lf.applied(TEMPS, LAND, fourth))
    # on a state 40 K colder the fixed rows leave the errors' own change, and the scaled rows their change besides
    assert np.array_equal(lf.residual(err, colder, LAND, table, exponent=0), lf.residual(err, TEMPS, LAND, table, exponent=0))
    lowest = lf.fit(err, TEMPS, LAND, WEIGHT, ground='lowest', exponent=0)
    assert lowest['sea'][-1] == 0.0 and np.isclose(lowest['sea'][-2], table['sea'][-2] + table['sea'][-1], atol=1e-4)


def test_without_its_term_the_grounds_error_joins_the_lowest_layers():
    err, _ = exact_errors()
    own, lowest = lf.fit(err, TEMPS, LAND, WEIGHT), lf.fit(err, TEMPS, LAND, WEIGHT, ground='lowest')
    assert lowest['land'][-1] == 0.0 and lowest['sea'][-1] == 0.0 and lowest['sea'][:N - 1] == own['sea'][:N - 1]
    assert own['temperature_k'] == lowest['temperature_k']
    for name, sel in (('land', LAND > 0.5), ('sea', LAND <= 0.5)):
        w = WEIGHT[sel] / WEIGHT[sel].sum()
        top = lambda table: (lf.applied(TEMPS, LAND, table)[sel].sum(axis=1) * w).sum()        # noqa: E731
        # both tables send the same infrared to space, the mean error at the top
        assert np.isclose(top(own), (err[sel].sum(axis=1) * w).sum(), atol=2e-3)
        assert np.isclose(top(lowest), top(own), atol=2e-3)
        ground = lambda table: (lf.applied(TEMPS, LAND, table)[sel, -1] * w).sum()             # noqa: E731
        assert ground(lowest) == 0.0 and np.isclose(ground(own), (err[sel, -1] * w).sum(), atol=1e-3)
    # over sea the lowest layer's -12 and the ground's +7 leave -5 for the layer
    assert np.isclose(lowest['sea'][N - 1], -12.0 + 7.0, atol=0.1)
    left = lf.residual(err, TEMPS, LAND, lowest, ground='lowest')
    assert np.all(left[:, -1] == 0.0) and np.abs(lf.means(left, LAND, WEIGHT, LAT)['sea']).max() < 2e-4


@pytest.mark.parametrize('change, message', (
    (dict(ground='top'), "fitted as one of"),
    (dict(land=np.ones(COLUMNS)), 'no column over sea'),
    (dict(land=np.zeros(COLUMNS)), 'no column over land'),
    (dict(weight=np.ones(3)), 'a weight for each'),
    (dict(temps=np.zeros((COLUMNS, N + 1))), 'temperatures above 0 K'),
))
def test_a_sample_the_fit_cannot_take_is_refused(change, message):
    err, _ = exact_errors()
    kw = dict(err=err, temps=TEMPS, land=LAND, weight=WEIGHT)
    ground = change.pop('ground', 'own')
    kw.update(change)
    with pytest.raises(ValueError, match=message):
        lf.fit(kw['err'], kw['temps'], kw['land'], kw['weight'], ground=ground)
    with pytest.raises(ValueError, match='finite errors'):
        lf.fit(np.full_like(err, np.nan), TEMPS, LAND, WEIGHT)


def test_the_table_is_written_as_patch_09_reads_it(tmp_path):
    _, table = exact_errors()
    table = dict(table, temperature_k=[float(x) for x in table['temperature_k']])
    text = lf.table_text(table)
    lines = text.splitlines()
    assert len(lines) == 3 and text.endswith('\n') and lines[0].split()[0] == '1.500000e+00'
    assert [len(line.split()) for line in lines] == [N + 1] * 3
    (tmp_path / 'lwcorr.dat').write_text(text)
    land, sea, temp = pl.table_rows(tmp_path / 'lwcorr.dat', 3, N + 1)
    assert np.allclose(land, table['land']) and np.allclose(sea, table['sea']) and np.allclose(temp, table['temperature_k'])


def test_the_bands_cover_the_sphere_by_thirty_degrees():
    names = list(lf.bands(LAT))
    assert names == ['90S-60S', '60S-30S', '30S-0', '0-30N', '30N-60N', '60N-90N']
    assert sum(sel.sum() for sel in lf.bands(LAT).values()) == COLUMNS
    assert list(lf.means(np.ones((COLUMNS, 2)), LAND, WEIGHT, np.full(COLUMNS, 10.0))) == ['all', 'land', 'sea', '0-30N']


def states(records=4):
    """A sample of `records` steps of COLUMNS // records columns each, with the fields the fit and its record read."""
    per = COLUMNS // records
    step = np.repeat(1000 + 286 * np.arange(records), per)
    sigma = pl.layers(HALF)[0]
    t = TEMPS[:, :N]
    return dict(t=t, ts=TEMPS[:, N], q=0.01 * sigma[None, :] ** 3 * np.ones((COLUMNS, 1)), ps=np.full(COLUMNS, 101325.0),
                land=LAND, weight=WEIGHT, latitude=LAT, sin_latitude=np.sin(np.radians(LAT)), step=step,
                cloud_most=np.where(np.arange(COLUMNS) % 2 == 0, 0.0, 0.5), rule='snapshot', records=records,
                grid=(1, per))


def test_the_columns_are_chosen_by_position_and_by_cloud():
    s = states()
    assert lf.select(s).sum() == COLUMNS and lf.select(s, every=59).sum() == 5
    assert lf.select(s, 'cloud_free').sum() == COLUMNS // 2
    sub = lf.subset(s, lf.select(s, 'cloud_free', 3))
    assert sub['t'].shape == (COLUMNS // 6, N) and sub['rule'] == 'snapshot' and sub['grid'] == s['grid']
    both = lf.join([s, s])
    assert both['ts'].size == 2 * COLUMNS and both['records'] == 8 and both['rule'] == 'snapshot'
    with pytest.raises(ValueError, match="'all' or 'cloud_free'"):
        lf.select(s, 'night')
    with pytest.raises(ValueError, match='hold no cloud cover'):
        lf.select({k: v for k, v in s.items() if k != 'cloud_most'}, 'cloud_free')
    with pytest.raises(ValueError, match='leaves no column'):
        lf.select(dict(s, cloud_most=np.ones(COLUMNS)), 'cloud_free')


def test_the_held_out_halves_alternate_by_step():
    s = states(records=6)
    a = lf.halves(s)
    assert np.unique(s['step'][a]).tolist() == [1000, 1572, 2144] and a.sum() == COLUMNS // 2


@pytest.mark.parametrize('ground', lf.GROUND)
def test_the_product_records_the_table_its_state_and_its_residuals(tmp_path, ground):
    s = states()
    plain = pl.clear_sky(s, HALF, SETTINGS, curved_air=False, correction=None)['plain']
    err, table = exact_errors()
    net = plain.copy()                                          # a reference whose distance from the copy is `err`
    net[:, -1] = plain[:, -1] - err[:, -1]
    for k in range(N - 1, -1, -1):
        net[:, k] = net[:, k + 1] + (plain[:, k] - plain[:, k + 1]) - err[:, k]
    assert np.allclose(lf.errors(plain, net), err)
    passed = dict(net=net, layout='power', sublayers=8, identity=dict(table_key='0123456789abcdef'), seconds=1.0,
                  seconds_a_column_a_process=0.05, processes=1)
    made = lf.product(s, HALF, SETTINGS, WORLD, passed, ground=ground, source=dict(run='synthetic'))
    assert made['schema'] == lf.SCHEMA and made['form']['ground'] == ground
    assert made['calibration']['exponent'] == 4 and made['form']['exponent'] == 4          # where none is stated
    assert '(T / T_ref)^4;' in made['form']['term'] and 'leaves unstated' in made['form']['exponent_note']
    assert made['fitted_on']['switches']['NLWCEXP'] == 4                                     # the fitted run's own
    assert made == lf.product(s, HALF, SETTINGS, WORLD, passed, ground=ground, source=dict(run='synthetic'), exponent=4)
    assert sorted(made['producer']['code_sha256']) == ['longwave_fit.py', 'longwave_reference.py', 'longwave_state.py',
                                                       'plasim_longwave.py']
    assert all(len(v) == 64 for v in made['producer']['code_sha256'].values())
    cal = made['calibration']
    assert cal['half_levels'] == HALF.tolist() and len(cal['land']) == len(cal['sea']) == len(cal['temperature_k']) == N + 1
    if ground == 'own':
        assert cal['land'] == TRUE['land'] and cal['sea'] == TRUE['sea']
    else:
        assert cal['sea'][-1] == 0.0 and cal['sea'][:N - 1] == TRUE['sea'][:N - 1]
    assert made['lwcorr_dat']['text'] == lf.table_text(cal) and len(made['lwcorr_dat']['sha256']) == 64
    assert made['order'][-2:] == ['ground', 'top (sum)'] and len(made['order']) == N + 2
    assert np.abs(made['residual']['mean']['land']).max() < 1e-3 and np.abs(made['residual']['mean']['sea']).max() < 1e-3
    fitted = made['fitted_on']
    assert fitted['run'] == 'synthetic' and fitted['columns'] == COLUMNS and fitted['records'] == 4
    assert fitted['over_land'] == COLUMNS // 3 and fitted['levels'] == N and fitted['half_levels'] == HALF.tolist()
    assert fitted['surface_temperature_k']['lowest'] <= fitted['surface_temperature_k']['mean'] <= fitted['surface_temperature_k']['highest']
    assert fitted['gravity_m_s2'] == 9.80665 and fitted['switches']['TH2OC'] == 0.024
    assert np.isclose(sum(fitted['dry_air']['mole_fractions'].values()), 1.0)
    assert made['reference']['table_key'] == '0123456789abcdef' and made['layout']['sublayers_a_layer'] == 8
    assert made['held_out']['records'] == dict(a=2, b=2)
    # a table of one half holds on the other; with 'lowest' the joined error follows two temperatures, which the
    # one scale of the lowest layer's term leaves by 0.15 W/m2
    assert np.abs(made['held_out']['on_half_b_of_half_a_table']['sea']).max() < (0.05 if ground == 'own' else 0.3)
    top = made['at_the_top']['sea']
    assert np.isclose(top['outgoing_copy'] + top['the_table_adds'], top['outgoing_reference'], atol=2e-3)
    assert (top['the_table_takes_from_the_ground'] == 0.0) == (ground == 'lowest')
    hashes = lf.write(made, tmp_path / 'out', f'lwcorr_{ground}')
    assert json.loads((tmp_path / 'out' / f'lwcorr_{ground}.json').read_text())['calibration'] == cal
    assert (tmp_path / 'out' / f'lwcorr_{ground}.dat').read_text() == made['lwcorr_dat']['text']
    assert hashes[f'lwcorr_{ground}.dat'] == made['lwcorr_dat']['sha256']


@pytest.mark.parametrize('exponent', (0, 2))
def test_a_product_of_another_exponent_states_it_and_fits_every_table_under_it(exponent):
    s = states()
    plain = pl.clear_sky(s, HALF, SETTINGS, curved_air=False, correction=None)['plain']
    table = dict(TRUE, temperature_k=reference_temperatures())
    err = lf.applied(TEMPS, LAND, table, exponent)              # errors that a table of this exponent removes
    net = plain.copy()
    net[:, -1] = plain[:, -1] - err[:, -1]
    for k in range(N - 1, -1, -1):
        net[:, k] = net[:, k + 1] + (plain[:, k] - plain[:, k + 1]) - err[:, k]
    passed = dict(net=net, layout='power', sublayers=8, identity=dict(table_key='0123456789abcdef'), seconds=1.0,
                  seconds_a_column_a_process=0.05, processes=1)
    ran = pl.Settings(gravity=9.80665, gas_constant=287.04, co2_ppmv=400.0, th2oc=0.024, steps_per_year=17532,
                      switches=dict(NO3=0, NLWCORR=0), correction_exponent=3)
    made = lf.product(s, HALF, ran, WORLD, passed, exponent=exponent)
    cal = made['calibration']
    assert cal['exponent'] == exponent == made['form']['exponent'] and f'(T / T_ref)^{exponent};' in made['form']['term']
    assert f'NLWCEXP = {exponent}' in made['form']['exponent_note']
    assert ('as it stands' in made['form']['exponent_note']) == (exponent == 0)
    assert cal['land'] == TRUE['land'] and cal['sea'] == TRUE['sea']
    assert np.abs(made['residual']['mean']['land']).max() < 1e-3 and np.abs(made['residual']['mean']['sea']).max() < 1e-3
    assert np.abs(made['residual']['rms_by_column']['all']).max() < 1e-3
    assert np.abs(lf.residual(err, TEMPS, LAND, cal)).max() < 1e-3      # the calibration, applied as it was fitted
    assert np.abs(made['held_out']['on_half_b_of_half_a_table']['sea']).max() < 0.05
    top = made['at_the_top']['sea']
    assert np.isclose(top['outgoing_copy'] + top['the_table_adds'], top['outgoing_reference'], atol=2e-3)
    if exponent == 0:                                           # the rows held fixed add their sum on every column
        assert np.isclose(top['the_table_adds'], sum(TRUE['sea']), atol=1e-3)
        assert np.allclose(top['applied_by_layer_and_ground'], TRUE['sea'], atol=1e-3)
    # the table's text keeps patch 09's three rows, and the exponent the fitted run ran under stands apart
    assert made['lwcorr_dat']['text'] == lf.table_text(cal) and len(made['lwcorr_dat']['text'].splitlines()) == 3
    assert made['fitted_on']['switches']['NLWCEXP'] == 3
    fourth = lf.product(s, HALF, ran, WORLD, passed)
    assert fourth['calibration']['land'] != cal['land'] and np.abs(fourth['residual']['rms_by_column']['all']).max() > 0.1
    with pytest.raises(ValueError, match='an integer from 0 to 4'):
        lf.product(s, HALF, ran, WORLD, passed, exponent=5)


def test_a_sample_of_one_step_has_no_held_out_half_and_is_refused():
    s = lf.subset(states(), np.arange(COLUMNS) < 60)
    passed = dict(net=np.zeros((60, N + 1)), layout='power', sublayers=8, identity={}, seconds=1.0,
                  seconds_a_column_a_process=0.05, processes=1)
    with pytest.raises(ValueError, match='two records or snapshots or more, where this one holds 1'):
        lf.product(s, HALF, SETTINGS, WORLD, passed)


def test_a_run_folders_inputs_are_hashed(tmp_path):
    for name, text in (('radmod_namelist', 'a'), ('planet_namelist', 'b'), ('lwcorr.dat', 'c'), ('plasim_output', 'd')):
        (tmp_path / name).write_text(text)
    found = lf.run_inputs(tmp_path, files=('plasim_output',))
    assert list(found) == ['lwcorr.dat', 'planet_namelist', 'radmod_namelist', 'plasim_output']
    assert found['radmod_namelist'] == 'ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb'


def test_a_products_source_states_each_output_file_and_restart_with_its_hash(tmp_path):
    run, elsewhere = tmp_path / 'run', tmp_path / 'elsewhere'
    run.mkdir()
    elsewhere.mkdir()
    for path, text in ((run / 'radmod_namelist', 'a'), (run / 'plasim_snapshot', 'd'), (elsewhere / 'plasim_restart', 'b')):
        path.write_text(text)
    source = lf.source_record(run, ['plasim_snapshot'], [str(elsewhere / 'plasim_restart')], [4290576], 'all', 1)
    assert source['run'] == 'run' and source['files'] == ['plasim_snapshot'] and source['restarts'] == ['plasim_restart']
    assert source['start_steps'] == [4290576] and source['columns_chosen'] == 'all' and source['every'] == 1
    assert source['inputs_sha256'] == {
        'radmod_namelist': 'ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb',
        'plasim_snapshot': '18ac3e7343f016890c510e93f935261169d9e3f565436429830faf0934f4f8e4',
        'plasim_restart': '3e23e8160039594a33894f6564e1b1348bbd7a0088d42c4acb73eeaed59c009d'}


def test_the_command_line_takes_a_restart_for_each_file(tmp_path, capsys):
    with pytest.raises(SystemExit):
        lf.main([str(tmp_path), '--records', 'MOST.00006', 'MOST.00007', '--restart', 'MOST_REST.00005',
                 '--dry-pressure', '101325', '--out', str(tmp_path / 'out')])
    assert 'each file takes the restart it started from' in capsys.readouterr().err
    with pytest.raises(SystemExit):                              # a snapshot file or records, one of the two
        lf.main([str(tmp_path), '--restart', 'r', '--dry-pressure', '101325', '--out', str(tmp_path / 'out')])


def test_the_command_line_takes_the_exponent_and_refuses_one_outside_patch_27s_range(tmp_path, capsys, monkeypatch):
    seen = {}

    def product(states, half, settings, world, passed, **kw):
        seen.update(kw)
        return dict(calibration=dict(land=[], sea=[]), lwcorr_dat=dict(text=''))

    s = states()
    monkeypatch.setattr(lf, 'product', product)
    monkeypatch.setattr(lf.ls, 'half_levels', lambda run, output: HALF)
    monkeypatch.setattr(lf.pl.Settings, 'from_run', classmethod(lambda cls, run, levels: SETTINGS))
    monkeypatch.setattr(lf.ls, 'start_step', lambda restart: 1000)
    monkeypatch.setattr(lf.ls, 'snapshot_states', lambda run, **kw: s)
    monkeypatch.setattr(lf, 'reference_pass', lambda *a, **kw: {})
    monkeypatch.setattr(lf, 'source_record', lambda *a: {})
    common = [str(tmp_path), '--snapshot', 'plasim_snapshot', '--restart', 'r', '--dry-pressure', '101325',
              '--out', str(tmp_path / 'out'), '--ground', 'lowest']
    assert lf.main(common) == 0 and seen['exponent'] == 4 and seen['ground'] == 'lowest'
    assert sorted(path.name for path in (tmp_path / 'out').iterdir()) == ['lwcorr_lowest.dat', 'lwcorr_lowest.json']
    assert lf.main(common + ['--exponent', '0']) == 0 and seen['exponent'] == 0
    assert sorted(path.name for path in (tmp_path / 'out').iterdir()) == [       # each exponent's files of their own
        'lwcorr_lowest.dat', 'lwcorr_lowest.json', 'lwcorr_lowest_n0.dat', 'lwcorr_lowest_n0.json']
    for bad in ('5', '-1', '0.5'):
        with pytest.raises(SystemExit):
            lf.main(common + ['--exponent', bad])
        assert '--exponent' in capsys.readouterr().err


EIGHT = np.isin(np.arange(COLUMNS), [0, 1, 60, 61, 120, 121, 180, 181])       # land and sea at each of four steps


def _refusing(bounds):
    """A pass's work that refuses its columns, as a model on a product that leaves their nodes out refuses them."""
    raise gt.OutsideRange(dict(layers=1, outside=1, beyond=[], lacking=dict(layers=1, nodes=['H2O_p12_t06_x3'])))


def test_a_pass_reads_a_named_product_and_states_its_key_and_its_range(monkeypatch, tmp_path):
    """A pass on a product's folder, on one process and on two: the same fluxes, the product's key and digest in
    the reference's identity, and a report that counts the eight columns with none outside; the fit's product
    carries both."""
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    record = standin.filed(tmp_path / 'product', gt.declared('every'), 'every')
    s = lf.subset(states(), EIGHT)
    one = lf.reference_pass(s, HALF, WORLD, SETTINGS, tables=tmp_path / 'product', chunk=4)
    two = lf.reference_pass(s, HALF, WORLD, SETTINGS, tables=tmp_path / 'product', processes=2, chunk=2)
    assert one['net'].shape == (8, N + 1) and np.array_equal(one['net'], two['net']) and np.all(np.isfinite(one['net']))
    assert one['identity']['tables'] == dict(stage='gas-tables', key='a' * 64, table_key=standin.TABLE_KEY,
                                             content_sha256=record['content_sha256'], nodes=2268, rule='every')
    assert one['range'] == two['range'] == dict(stated=record['range'], policy='refuse', justification=None, columns=8,
                                                columns_outside=0, layers_outside=0, beyond=[], lacking=None)
    assert not (ck.CACHE / standin.TABLE_KEY).exists()                # the tool's own cache stays unread and unwritten
    clear = dict(columns=8, columns_outside=0, layers_outside=0, beyond=[], lacking=None)
    assert lf.range_scan(s, HALF, WORLD, SETTINGS, tables=tmp_path / 'product') == clear
    assert lf.range_scan(s, HALF, WORLD, SETTINGS, model=gt.Longwave.from_product(tmp_path / 'product')) == clear
    for both in (lf.range_scan, lf.reference_pass):               # the tables are named once, by folder or by model
        with pytest.raises(ValueError, match='where both are given'):
            both(s, HALF, WORLD, SETTINGS, tables=tmp_path / 'product', model=ck.CKLongwave(standin.tables()))
    alone = lr.reference(gt.Longwave.from_product(tmp_path / 'product'), WORLD, s['t'][3], s['ts'][3], s['q'][3],
                         s['ps'][3], s['land'][3], HALF)
    assert np.array_equal(one['net'][3], alone['net']) and alone['range'] is None
    made = lf.product(s, HALF, SETTINGS, WORLD, one)
    assert made['reference'] == one['identity'] and made['reference_range'] == one['range']
    assert json.loads(json.dumps(made))['reference_range']['stated']['temperature_k'] == [100.0, 375.0]


def test_a_sample_beyond_the_tables_range_is_refused_whole_and_held_only_with_a_justification(monkeypatch, tmp_path):
    """Two of eight columns hold a lowest layer at 400 K. The pass refuses the sample before any flux, with the
    count over the whole sample, which `range_scan` gives alone; `beyond='hold'` takes a justification, gives the
    fluxes the kernel's own class gives, and leaves the report and the justification in its result and in the
    fit's product."""
    standin.install(monkeypatch, tmp_path / 'cache' / 'ck')
    tables = standin.tables()
    s = lf.subset(states(), EIGHT)
    s['t'] = s['t'].copy()
    s['t'][[1, 5], -1] = 400.0
    with pytest.raises(gt.OutsideRange, match='the reference pass: .* in 2 of 8 columns') as refused:
        lf.reference_pass(s, HALF, WORLD, SETTINGS, model=ck.CKLongwave(tables))
    report = refused.value.report
    assert (report['columns'], report['columns_outside']) == (8, 2) and report['lacking'] is None
    (row,) = report['beyond']
    assert (row['quantity'], row['bound'], row['columns']) == ('temperature_k', 'upper', 2)
    assert row['layers'] == report['layers_outside'] and row['furthest'] > 375.0
    assert lf.range_scan(s, HALF, WORLD, SETTINGS) == lf.range_scan(s, HALF, WORLD, SETTINGS, processes=2) == report
    with pytest.raises(ValueError, match='states its justification'):
        lf.reference_pass(s, HALF, WORLD, SETTINGS, model=ck.CKLongwave(tables), beyond='hold', justification=' ')
    held = lf.reference_pass(s, HALF, WORLD, SETTINGS, model=ck.CKLongwave(tables), beyond='hold',
                             justification='a test of the override')
    assert held['range'] == dict(stated=gt.stated_range(), policy='hold', justification='a test of the override',
                                 **report)
    kernel = lr.reference(ck.CKLongwave(tables), WORLD, s['t'][1], s['ts'][1], s['q'][1], s['ps'][1], s['land'][1], HALF)
    assert np.array_equal(held['net'][1], kernel['net']) and kernel['range'] is not None
    made = lf.product(s, HALF, SETTINGS, WORLD, held)
    assert made['reference_range'] == held['range']
    assert made['reference']['tables']['source'].startswith("the reference tool's cache")
    # a model given with its own setting keeps it, and states why
    own = lf.reference_pass(s, HALF, WORLD, SETTINGS, model=gt.Longwave(tables, beyond='hold'),
                            justification="the model's own setting")
    assert own['range']['policy'] == 'hold' and np.array_equal(own['net'], held['net'])
    with pytest.raises(ValueError, match='states its justification'):
        lf.reference_pass(s, HALF, WORLD, SETTINGS, model=gt.Longwave(tables, beyond='hold'))
    # a product that holds a few nodes alone: the columns take others, and the override leaves the refusal standing
    few = gt.Longwave(standin.tables(gt.declared('every')[:40], product=True), beyond='hold')
    for processes in (1, 2):
        with pytest.raises(gt.OutsideRange, match='the product leaves out') as lacking:
            lf.reference_pass(s, HALF, WORLD, SETTINGS, model=few, justification='a test', processes=processes)
        assert lacking.value.report['lacking']['columns'] == 8
    with pytest.raises(gt.OutsideRange, match='the product leaves out'):          # a worker's own refusal crosses the pool
        lf._over(_refusing, 4, 2, 2)


def test_the_command_line_names_the_tables_and_the_override_to_the_pass(tmp_path, capsys, monkeypatch):
    """`--tables`, `--beyond-range` and `--justification` reach the reference pass as given, the refusal being
    the default, and a pass that held a bound's value is stated on the command's output."""
    seen = {}
    held = dict(columns=4, columns_outside=1, layers_outside=2, lacking=None, beyond=[dict(
        quantity='temperature_k', bound='upper', limit=375.0, layers=2, columns=1, furthest=380.0, by=5.0)])

    def reference_pass(states, half, world, settings, **kw):
        seen.update(kw)
        return dict(range=held if kw['beyond'] == 'hold' else dict(columns_outside=0))

    monkeypatch.setattr(lf, 'reference_pass', reference_pass)
    monkeypatch.setattr(lf, 'product', lambda *a, **kw: dict(calibration=dict(land=[], sea=[]), lwcorr_dat=dict(text='')))
    monkeypatch.setattr(lf.ls, 'half_levels', lambda run, output: HALF)
    monkeypatch.setattr(lf.pl.Settings, 'from_run', classmethod(lambda cls, run, levels: SETTINGS))
    monkeypatch.setattr(lf.ls, 'start_step', lambda restart: 1000)
    monkeypatch.setattr(lf.ls, 'snapshot_states', lambda run, **kw: states())
    monkeypatch.setattr(lf, 'source_record', lambda *a: {})
    common = [str(tmp_path), '--snapshot', 'plasim_snapshot', '--restart', 'r', '--dry-pressure', '101325',
              '--out', str(tmp_path / 'out'), '--ground', 'own', '--processes', '3']
    assert lf.main(common) == 0
    assert seen == dict(processes=3, tables=None, beyond='refuse', justification=None)
    assert 'held beyond the range' not in capsys.readouterr().out
    assert lf.main(common + ['--tables', 'STORE/products/gas-tables/0123456789abcdef', '--beyond-range', 'hold',
                             '--justification', 'a warm tail of the sample']) == 0
    assert seen == dict(processes=3, tables='STORE/products/gas-tables/0123456789abcdef', beyond='hold',
                        justification='a warm tail of the sample')
    assert 'held beyond the range: 2 layers in 1 of 4 columns' in capsys.readouterr().out
    with pytest.raises(SystemExit):
        lf.main(common + ['--beyond-range', 'warn'])


@needs_table
def test_the_reference_pass_gives_each_columns_fluxes_alone_and_on_several_processes():
    keep = np.isin(np.arange(COLUMNS), [0, 1, 60, 61, 120, 121, 180, 181])      # land and sea at each of four steps
    s = lf.subset(states(), keep)
    one = lf.reference_pass(s, HALF, WORLD, SETTINGS, chunk=4)
    two = lf.reference_pass(s, HALF, WORLD, SETTINGS, processes=2, chunk=2)
    assert one['net'].shape == (8, N + 1) and np.array_equal(one['net'], two['net'])
    assert np.allclose(-one['net'][:, 0], one['outgoing']) and len(one['identity']['table_key']) == 16
    alone = lr.reference(lr.ck.CKLongwave(), WORLD, s['t'][3], s['ts'][3], s['q'][3], s['ps'][3], s['land'][3], HALF)
    assert np.array_equal(one['net'][3], alone['net'])
    made = lf.product(s, HALF, SETTINGS, WORLD, one)
    assert np.abs(made['residual']['mean']['land']).max() < 1e-3 and made['reference'] == one['identity']
    assert one['identity']['tables']['source'].startswith("the reference tool's cache")
    assert one['range']['columns_outside'] == 0 and made['reference_range'] == one['range']
    fixed = lf.product(s, HALF, SETTINGS, WORLD, one, exponent=0)
    assert np.abs(fixed['residual']['mean']['land']).max() < 1e-3 and fixed['calibration']['exponent'] == 0
    assert fixed['error_before'] == made['error_before'] and fixed['calibration']['land'] != made['calibration']['land']
