"""Tests of the reader of the state a run's clear-sky longwave met (climate/gcm/longwave_state.py), on raw output
written here as PlaSim writes it: the synthesis of its spectral fields, the two rules on the held humidity (defect
log A10), with the record after as the place of the field renewed nearest a record's step (C30), the surface
temperature from code 107, the states' layout, the copy's test and each refusal."""
import struct

import numpy as np
import pytest

from climate.gcm import levels as sets
from climate.gcm import longwave_state as ls
from climate.gcm import plasim_longwave as pl

NLAT, NLON, NTRU, NLEV = 8, 16, 5, 3
HALF = np.array([0.3, 0.7, 1.0])
MODES = [(m, n) for m in range(NTRU + 1) for n in range(m, NTRU + 1)]
SYNTH = ls.Synthesis(NLAT, NLON, NTRU)
MU = SYNTH.mu
LAM = 2.0 * np.pi * np.arange(NLON) / NLON
W = ls.gaussian_weights(NLAT, NLON)
MASK = (np.arange(NLAT * NLON) % 3 == 0).astype(float).reshape(NLAT, NLON)      # a third of the grid is land
SETTINGS = pl.Settings(gravity=9.80665, gas_constant=287.04, co2_ppmv=400.0, th2oc=0.024, steps_per_year=17532)


def spectral(**modes):
    """A raw spectral record with the named coefficients, 'm_n' = complex, the others zero."""
    out = np.zeros(2 * len(MODES))
    for name, z in modes.items():
        k = MODES.index(tuple(int(x) for x in name.split('_')))
        out[2 * k], out[2 * k + 1] = complex(z).real, complex(z).imag
    return out


def rec(body: bytes) -> bytes:
    return struct.pack('<i', len(body)) + body + struct.pack('<i', len(body))


def field_record(code, level, step, values) -> bytes:
    values = np.asarray(values, '<f4').ravel()
    size = (values.size, 1) if values.size == 2 * len(MODES) else (NLON, NLAT)
    return rec(struct.pack('<8i', code, level, 0, 0, size[0], size[1], step, 12)) + rec(values.tobytes())


def state_of(step):
    """A state that moves with the step: temperatures with a wave, a surface pressure with a zonal slope."""
    t = [spectral(**{'0_0': 220.0 + 30.0 * k + 0.01 * step, '1_1': 2.0 + 0.5j, '0_2': -3.0}) for k in range(NLEV)]
    lnps = spectral(**{'0_0': np.log(100000.0), '0_1': 0.02, '2_3': 0.01j})
    return t, lnps


def humidity_of(step):
    return [spectral(**{'0_0': 0.002 * (k + 1) * (1.0 + 0.001 * step), '0_1': 0.0005 * (k + 1)}) for k in range(NLEV)]


def held(step, start, nstpw):
    """The held humidity as a step leaves it: the field renewed at the last step, this one included, whose own count
    divides by nstpw, and zeros before the segment's first renewal, the restart leaving the field out."""
    renewed = step - (start + step) % nstpw
    return np.array(humidity_of(renewed)) if renewed >= 0 else np.zeros((NLEV, 2 * len(MODES)))


def record_humidity(steps, i, start, nstpw):
    """The humidity of record i of a mean output as PlaSim writes it (defect log A10 and C30): outaccu adds the held
    field after each step's physics, outsp writes the mean ahead of its own step's outaccu and outreset follows that
    step, so the record holds the steps after the record before it and before its own header step."""
    before = steps[i - 1] if i else -1
    return np.mean([held(s, start, nstpw) for s in range(before + 1, steps[i])], axis=0)


def output(path, steps, *, start, nstpw, settings=SETTINGS, snapshots=False, fluxes=True, table=HALF):
    """A raw output of the given header steps. In a snapshot the humidity is the field renewed where the model's own
    step count divides by nstpw, zeros before the segment's first renewal; in a record of the mean output it is the
    mean of that held field over the record's steps (`record_humidity`). With `fluxes` the clear-sky codes hold the
    copy's own fluxes on the state the reader is to return, so that the copy's test reads zero."""
    blocks = [rec(struct.pack('<8i', 333, 0, 0, 0, NLON, NLAT, table.size, 0)) + rec(np.asarray(table, '<f4').tobytes())]
    steps = list(steps)
    for i, h in enumerate(steps):
        t, lnps = state_of(h)
        q = held(h, start, nstpw) if snapshots else record_humidity(steps, i, start, nstpw)
        ts = 280.0 + 10.0 * MASK + 0.001 * h
        land = MASK.reshape(-1)
        up = -(land + pl.EPS_SEA * (1.0 - land)) * pl.SBK * ts.reshape(-1) ** 4
        if settings.correction is not None:
            c = settings.correction
            up -= (land * c['land'][-1] + (1.0 - land) * c['sea'][-1]) * (ts.reshape(-1) / c['temperature_k'][-1]) ** 4
        net_top, net_ground = np.zeros(NLAT * NLON), np.zeros(NLAT * NLON)
        if fluxes:
            if snapshots:
                tg, qg, psg = (SYNTH.grid(np.array(v)) for v in (t, q, lnps))
            else:                                             # the state the record rule estimates at this step
                t2, lnps2 = state_of(steps[min(i + 1, len(steps) - 1)])
                q2 = record_humidity(steps, min(i + 1, len(steps) - 1), start, nstpw)     # the record after
                tg = 0.5 * (SYNTH.grid(np.array(t)) + SYNTH.grid(np.array(t2)))
                psg = np.log(0.5 * (np.exp(SYNTH.grid(lnps)) + np.exp(SYNTH.grid(lnps2))))
                qg = SYNTH.grid(np.array(q2))
            flat = dict(t=np.moveaxis(tg, 0, -1).reshape(-1, NLEV), q=np.maximum(np.moveaxis(qg, 0, -1).reshape(-1, NLEV), 0.0),
                        ps=np.exp(psg).reshape(-1), ts=ts.astype('<f4').astype(float).reshape(-1), land=land,
                        sin_latitude=np.repeat(MU, NLON), step=np.full(land.size, start + h))
            flat['ts'] = ls.surface_temperature(up.astype('<f4').astype(float), land, settings)
            net = pl.clear_sky(flat, table, settings)['net']
            net_top, net_ground = net[:, 0], net[:, -1]
        body = b''.join(field_record(130, k + 1, h, t[k]) + field_record(133, k + 1, h, q[k]) for k in range(NLEV))
        body += field_record(152, 0, h, lnps)
        for code, values in ((102, net_ground), (104, net_top), (107, up), (172, MASK), (318, MU[:, None] * np.ones(NLON)),
                             (230, 20.0 + MASK)):
            body += field_record(code, 0, h, values)
        body += b''.join(field_record(162, k + 1, h, 0.1 * k * MASK) for k in range(NLEV))
        blocks.append(body)
    path.write_bytes(b''.join(blocks))
    return path


def run_folder(tmp_path, nstpw, extra=''):
    folder = tmp_path / 'run'
    folder.mkdir(exist_ok=True)
    sigh = ','.join(repr(float(x)) for x in HALF)
    (folder / 'plasim_namelist').write_text(f' &plasim_nl\n NSTPW = {nstpw}\n MPSTEP = 30.0\n NEQSIG = -1\n SIGH = {sigh}\n{extra} /END\n')
    return folder


def test_the_truncation_follows_from_a_spectral_fields_size():
    assert ls.truncation(506) == 21 and ls.truncation(42) == 5
    with pytest.raises(ValueError, match='no triangular truncation'):
        ls.truncation(500)


def test_plasims_coefficients_give_the_fields_they_stand_for():
    cos_lat = np.sqrt(1.0 - MU ** 2)
    assert np.allclose(SYNTH.grid(spectral(**{'0_0': 250.0})), 250.0)
    assert np.allclose(SYNTH.grid(spectral(**{'0_1': 1.0 / np.sqrt(3.0)})), MU[:, None] * np.ones(NLON))
    assert np.allclose(SYNTH.grid(spectral(**{'1_1': 1.0 / np.sqrt(6.0)})), cos_lat[:, None] * np.cos(LAM)[None, :])
    assert np.allclose(SYNTH.grid(spectral(**{'1_1': -1.0j / np.sqrt(6.0)})), cos_lat[:, None] * np.sin(LAM)[None, :])
    for name, mean_square in (('0_4', 1.0), ('3_5', 2.0), ('5_5', 2.0)):       # ECHAM's scaling: unit mean square
        f = SYNTH.grid(spectral(**{name: 1.0}))
        assert np.isclose((W * f ** 2).sum(), mean_square) and np.isclose((W * f).sum(), 0.0, atol=1e-12)
    stack = SYNTH.grid(np.array([[spectral(**{'0_0': 1.0}), spectral(**{'0_1': 2.0})]]))
    assert stack.shape == (1, 2, NLAT, NLON)
    with pytest.raises(ValueError, match='holds 42 numbers'):
        SYNTH.grid(np.zeros(40))
    with pytest.raises(ValueError, match='resolves no triangular truncation'):
        ls.Synthesis(4, 8, 5)


def test_the_held_humiditys_age_follows_the_models_own_step_count():
    # the Earth control: segments start on a multiple of 48, records end at header steps 48 k - 1
    assert ls.renewal_age(np.array([0, 1, 47, 48, 95]), 17520 * 5, 48).tolist() == [0, 1, 47, 0, 47]
    # the Open Moon's hourly rerun: the start stands 4 past a multiple of 143
    start = 143 * 3432 + 4
    assert ls.renewal_age(np.array([137, 139, 141, 143, 282, 283, 425]), start, 143).tolist() == [-1, 0, 2, 4, 0, 1, 0]
    with pytest.raises(ValueError, match='NSTPW is a count'):
        ls.renewal_age(1, 0, 0)


def test_the_snapshot_rule_keeps_the_snapshots_of_a_renewal_and_refuses_a_run_without_one():
    start, steps = 143 * 3432 + 4, np.arange(1, 17160, 2)
    keep = ls.own_step(steps, start, 143)
    assert steps[keep].tolist() == [139 + 286 * m for m in range(60)]
    assert ls.own_step(steps, start, 143, within=2).sum() == 180          # with those one and two steps after
    with pytest.raises(ValueError, match='no snapshot holds a humidity renewed within 0 steps'):
        ls.own_step(steps, 0, 144)                                         # renewals on even steps, snapshots on odd


def test_the_record_rule_takes_the_nearest_renewal_and_refuses_a_run_whose_renewals_lie_far():
    """The field renewed nearest a record's step stands in the record after, whichever side of the step the renewal
    lies on (defect log C30): `source` is 1 for each record taken."""
    earth = 48 * np.arange(1, 6) - 1
    source, distance = ls.nearest_renewal(earth, 17520 * 5, 48)
    assert source.tolist() == [1] * 5 and distance.tolist() == [1] * 5     # the Earth control: one step on
    source, distance = ls.nearest_renewal(earth, 17520 * 5 + 1, 48)
    assert source.tolist() == [1] * 5 and distance.tolist() == [0] * 5     # renewed at the record's own step
    moon = 143 * np.arange(1, 4) - 1
    with pytest.raises(ValueError, match='nearest renewal lies 3 to 3 steps away'):
        ls.nearest_renewal(moon, 143 * 3432 + 4, 143)
    source, distance = ls.nearest_renewal(moon, 143 * 3432 + 4, 143, within=3)
    assert source.tolist() == [1, 1, 1] and distance.tolist() == [3, 3, 3]  # an Open Moon segment: 3 steps before
    source, distance = ls.nearest_renewal(np.array([9, 19]), 5, 10, within=10)
    assert source.tolist() == [1, 1] and distance.tolist() == [4, 4]
    # a short first record whose last renewal lies before the segment takes the renewal after it; PlaSim's own
    # first record spans NSTPW steps less one, so its last renewal lies inside the segment
    source, distance = ls.nearest_renewal(np.array([2, 12]), 5, 10, within=10)
    assert source.tolist() == [1, 1] and distance.tolist() == [3, 3]


def test_the_surface_temperature_comes_back_from_code_107_with_the_grounds_terms():
    land, ts = np.array([1.0, 0.0, 0.0]), np.array([290.0, 300.0, 271.0])
    eps = land + pl.EPS_SEA * (1.0 - land)
    assert np.allclose(ls.surface_temperature(-eps * pl.SBK * ts ** 4, land, SETTINGS), ts)
    curved = dict(w_m2=np.r_[np.zeros(3), 0.03], temperature_k=np.full(4, 301.0))
    table = dict(land=np.r_[np.zeros(3), -3.0], sea=np.r_[np.zeros(3), 7.0], temperature_k=np.full(4, 288.0))
    both = pl.Settings(gravity=1.62, gas_constant=288.0, co2_ppmv=400.0, th2oc=0.004, curved_air=curved, correction=table)
    up = -(eps * pl.SBK * ts ** 4 + 0.03 * (ts / 301.0) ** 4 + np.array([-3.0, 7.0, 7.0]) * (ts / 288.0) ** 4)
    assert np.allclose(ls.surface_temperature(up, land, both), ts)
    assert np.allclose(ls.surface_temperature(np.array([5.0]), np.array([1.0]), SETTINGS), 0.0)


@pytest.mark.parametrize('exponent', pl.EXPONENTS)
def test_the_surface_temperature_comes_back_under_each_exponent_of_the_correction(exponent):
    """Code 107 holds the correction's ground term as the run applied it, the coefficient times (T / T_ref)^n, so
    the reader returns the surface temperature under the run's exponent: at 0 the term is the coefficient itself."""
    land, ts = np.array([1.0, 0.0, 0.0]), np.array([290.0, 300.0, 271.0])
    eps = land + pl.EPS_SEA * (1.0 - land)
    curved = dict(w_m2=np.r_[np.zeros(3), 0.03], temperature_k=np.full(4, 301.0))
    table = dict(land=np.r_[np.zeros(3), -3.0], sea=np.r_[np.zeros(3), 7.0], temperature_k=np.full(4, 288.0))
    run = pl.Settings(gravity=1.62, gas_constant=288.0, co2_ppmv=400.0, th2oc=0.004, curved_air=curved, correction=table,
                      correction_exponent=exponent)
    up = -(eps * pl.SBK * ts ** 4 + 0.03 * (ts / 301.0) ** 4 + np.array([-3.0, 7.0, 7.0]) * (ts / 288.0) ** exponent)
    assert np.allclose(ls.surface_temperature(up, land, run), ts, rtol=0.0, atol=1e-9)
    if exponent != 4:                                         # read as a fourth power, the term misplaces the surface
        as_fourth = pl.Settings(gravity=1.62, gas_constant=288.0, co2_ppmv=400.0, th2oc=0.004, curved_air=curved,
                                correction=table)
        assert np.abs(ls.surface_temperature(up, land, as_fourth) - ts).max() > 1e-3


def test_a_grounds_term_too_large_for_the_iteration_and_an_exponent_outside_the_patchs_are_refused():
    table = dict(land=np.r_[np.zeros(3), -5000.0], sea=np.zeros(4), temperature_k=np.full(4, 100.0))
    run = lambda n: pl.Settings(gravity=1.62, gas_constant=288.0, co2_ppmv=400.0, th2oc=0.004, correction=table,   # noqa: E731
                                correction_exponent=n)
    with pytest.raises(ValueError, match='fails to settle'):
        ls.surface_temperature(np.array([-400.0]), np.array([1.0]), run(3))
    for bad in (5, -1, 2.5, True):
        with pytest.raises(ValueError, match='an integer from 0 to 4'):
            ls.surface_temperature(np.array([-400.0]), np.array([1.0]), run(bad))
    # a column whose code 107 holds no number comes back without one, under 0 as under 4, beside the others
    mild = dict(land=np.r_[np.zeros(3), 2.0], sea=np.zeros(4), temperature_k=np.full(4, 290.0))
    for n in (0, 2, 4):
        s = pl.Settings(gravity=1.62, gas_constant=288.0, co2_ppmv=400.0, th2oc=0.004, correction=mild,
                        correction_exponent=n)
        up = -(pl.SBK * 290.0 ** 4 + 2.0)
        found = ls.surface_temperature(np.array([up, np.nan]), np.array([1.0, 1.0]), s)
        assert np.isclose(found[0], 290.0) and np.isnan(found[1])


def test_the_half_levels_come_from_the_namelist_or_the_released_set_and_match_the_outputs_table(tmp_path):
    folder = run_folder(tmp_path, 6)
    output(folder / 'plasim_output', [5, 11], start=0, nstpw=6, fluxes=False)
    assert np.array_equal(ls.half_levels(folder), HALF)
    output(folder / 'other', [5, 11], start=0, nstpw=6, fluxes=False, table=np.array([0.3, 0.71, 1.0]))
    with pytest.raises(ValueError, match="differs from the namelist's set"):
        ls.half_levels(folder, folder / 'other')
    (folder / 'plasim_namelist').write_text(' &plasim_nl\n NSTPW = 6\n NEQSIG = 0\n /END\n')
    released = sets.plasim_half(10)
    output(folder / 'ten', [5], start=0, nstpw=6, fluxes=False, table=released)
    assert np.array_equal(ls.half_levels(folder, folder / 'ten'), released)


def test_snapshots_of_a_renewal_give_the_state_of_their_own_step(tmp_path):
    folder, start, nstpw = run_folder(tmp_path, 7), 7 * 100 + 4, 7
    steps = list(range(1, 40, 2))                               # renewals at header steps 3, 10, 17, 24, 31, 38
    output(folder / 'plasim_snapshot', steps, start=start, nstpw=nstpw, snapshots=True)
    layout = ls.snapshot_layout(folder / 'plasim_snapshot')
    assert (layout['first'], layout['stride'], layout['count']) == (1, 2, 20)
    states = ls.snapshot_states(folder, settings=SETTINGS, start_step=start)
    assert states['records'] == 3 and np.unique(states['header_step']).tolist() == [3, 17, 31]
    assert states['rule'] == 'snapshot' and np.all(states['humidity_age'] == 0)
    assert states['t'].shape == (3 * NLAT * NLON, NLEV) and states['grid'] == (NLAT, NLON)
    first = slice(0, NLAT * NLON)
    t, lnps = state_of(3)
    assert np.allclose(states['t'][first], np.moveaxis(SYNTH.grid(np.array(t)), 0, -1).reshape(-1, NLEV), atol=2e-5)
    assert np.allclose(states['ps'][first], np.exp(SYNTH.grid(lnps)).reshape(-1), rtol=1e-6)
    q = np.moveaxis(SYNTH.grid(np.array(humidity_of(3))), 0, -1).reshape(-1, NLEV)
    assert np.allclose(states['q'][first], np.maximum(q, 0.0), atol=1e-9) and np.all(states['q'] >= 0.0)
    assert np.array_equal(states['land'][first], MASK.reshape(-1))
    assert np.allclose(states['ts'][first], (280.0 + 10.0 * MASK + 0.003).reshape(-1), atol=1e-4)
    assert np.array_equal(states['step'][first], np.full(NLAT * NLON, start + 3))
    assert np.allclose(states['sin_latitude'][first], np.repeat(MU, NLON)) and states['row'][NLON] == 1
    assert np.isclose(states['weight'][first].sum(), 1.0) and np.all(states['sun_up'][first] == (np.repeat(MU, NLON) > 0))
    assert np.allclose(states['cloud_most'][first], 0.2 * MASK.reshape(-1)) and np.allclose(states['vapour_column'][first], 20 + MASK.reshape(-1))
    # the copy's test reads zero on fluxes the copy itself wrote for these states
    test = ls.against_the_records(states, HALF, SETTINGS)
    assert test['all']['columns'] == 3 * NLAT * NLON and test['land']['columns'] + test['sea']['columns'] == 3 * NLAT * NLON
    for group in test.values():
        for where in ('top', 'ground'):
            assert abs(group[where]['records_less_copy']) < 1e-4 and group[where]['rms'] < 2e-4
    one = ls.snapshot_states(folder, settings=SETTINGS, start_step=start, steps=[17])
    assert one['records'] == 1 and np.allclose(one['t'], states['t'][NLAT * NLON:2 * NLAT * NLON])


def test_the_snapshot_reader_refuses_what_the_rule_excludes(tmp_path):
    folder, start, nstpw = run_folder(tmp_path, 7), 7 * 100 + 4, 7
    output(folder / 'plasim_snapshot', range(1, 40, 2), start=start, nstpw=nstpw, snapshots=True, fluxes=False)
    with pytest.raises(ValueError, match=r'header steps \[5\] hold a humidity older than 0 steps'):
        ls.snapshot_states(folder, settings=SETTINGS, start_step=start, steps=[5])
    # a start two steps off places the renewals at header steps 1, 8, 15, ...: the file's field stays there
    with pytest.raises(ValueError, match='equals the snapshot before'):
        ls.snapshot_states(folder, settings=SETTINGS, start_step=start + 2, steps=[15])
    with pytest.raises(ValueError, match='holds no snapshot at header step 4'):
        ls.read_snapshots(folder / 'plasim_snapshot', [4], [130])
    with pytest.raises(ValueError, match='holds no record of code 999'):
        ls.read_snapshots(folder / 'plasim_snapshot', [3], [999])
    even = run_folder(tmp_path / 'even', 8) if (tmp_path / 'even').mkdir() is None else None
    output(even / 'plasim_snapshot', range(1, 40, 2), start=0, nstpw=8, snapshots=True, fluxes=False)
    with pytest.raises(ValueError, match='no snapshot holds a humidity renewed'):
        ls.snapshot_states(even, settings=SETTINGS, start_step=0)
    (even / 'not_output').write_bytes(rec(struct.pack('<8i', 1, 0, 0, 0, 0, 0, 0, 0)))
    with pytest.raises(ValueError, match='opens with the header of code 333'):
        ls.snapshot_layout(even / 'not_output')


def test_a_humidity_that_changes_between_renewals_is_refused(tmp_path):
    folder = run_folder(tmp_path, 14)
    # written with renewals every 7 steps, read as a run whose namelist states 14
    output(folder / 'plasim_snapshot', range(0, 60, 7), start=0, nstpw=7, snapshots=True, fluxes=False)
    with pytest.raises(ValueError, match='changes again by header step'):
        ls.snapshot_states(folder, settings=SETTINGS, start_step=0)


def test_records_give_the_state_estimated_at_their_last_step(tmp_path):
    folder, start, nstpw = run_folder(tmp_path, 6), 600, 6
    steps = [5, 11, 17, 23, 29]
    path = output(folder / 'MOST.00001', steps, start=start, nstpw=nstpw)
    states = ls.record_states(path, folder, settings=SETTINGS, start_step=start)
    assert states['rule'] == 'record' and states['records'] == 4 and np.unique(states['record']).tolist() == [0, 1, 2, 3]
    assert np.all(states['humidity_from_next']) and np.all(states['humidity_distance'] == 1)
    first = slice(0, NLAT * NLON)
    t_here, t_next = (np.moveaxis(SYNTH.grid(np.array(state_of(h)[0])), 0, -1).reshape(-1, NLEV) for h in (5, 11))
    assert np.allclose(states['t'][first], 0.5 * (t_here + t_next), atol=2e-5)
    q_next = np.moveaxis(SYNTH.grid(np.array(humidity_of(6))), 0, -1).reshape(-1, NLEV)      # renewed at header 6
    assert np.allclose(states['q'][first], q_next, atol=1e-9)
    assert np.array_equal(states['step'][first], np.full(NLAT * NLON, start + 5))
    test = ls.against_the_records(states, HALF, SETTINGS)
    assert abs(test['all']['top']['records_less_copy']) < 1e-4 and test['all']['ground']['rms'] < 2e-4
    two = ls.record_states(path, folder, settings=SETTINGS, start_step=start, records=[1, 3])
    assert two['records'] == 2 and np.allclose(two['t'][first], states['t'][NLAT * NLON:2 * NLAT * NLON])


def test_a_record_takes_the_humidity_renewed_nearest_its_step_from_the_record_after(tmp_path):
    """Defect C30. PlaSim adds the held humidity to a record's mean at every step ahead of the write (A10), so in an
    Open Moon run the field renewed 3 steps before a record's step fills 139 of the 142 steps of the record after,
    and 3 steps of the record itself. The reader takes the record after."""
    nstpw, start = 143, 143 * 3432 + 4
    folder = run_folder(tmp_path, nstpw)
    steps = [143 * k - 1 for k in range(1, 5)]                    # renewals at header steps 139, 282, 425 and 568
    path = output(folder / 'MOST.00001', steps, start=start, nstpw=nstpw)
    with pytest.raises(ValueError, match='nearest renewal lies 3 to 3 steps away'):
        ls.record_states(path, folder, settings=SETTINGS, start_step=start)
    states = ls.record_states(path, folder, settings=SETTINGS, start_step=start, within=3)
    assert states['records'] == 3 and np.all(states['humidity_distance'] == 3)
    assert np.all(states['humidity_from_next']), "the reader takes each record's own humidity"
    first = slice(0, NLAT * NLON)
    grid = lambda step: np.moveaxis(SYNTH.grid(np.array(humidity_of(step))), 0, -1).reshape(-1, NLEV)   # noqa: E731
    assert np.allclose(states['q'][first], (139 * grid(139) + 3 * grid(282)) / 142, atol=1e-9)
    assert np.abs(states['q'][first] - 3 * grid(139) / 142).max() > 1e-4     # the first record's own 3 parts in 142
    test = ls.against_the_records(states, HALF, SETTINGS)
    assert abs(test['all']['top']['records_less_copy']) < 1e-4 and test['all']['top']['rms'] < 2e-4


def test_the_earth_controls_records_keep_the_record_after_one_step_on(tmp_path):
    """The Earth control's segments start on a multiple of NSTPW, so a renewal falls one step after each record's
    step and the record after holds that field at each of its 47 steps. The reader's default took the record after
    there before defect C30 was fixed and takes it since: this test passes on the reader of either side of the fix."""
    nstpw, start = 48, 17520 * 5
    folder = run_folder(tmp_path, nstpw)
    path = output(folder / 'MOST.00006', [48 * k - 1 for k in range(1, 4)], start=start, nstpw=nstpw)
    states = ls.record_states(path, folder, settings=SETTINGS, start_step=start)
    assert states['records'] == 2 and np.all(states['humidity_from_next']) and np.all(states['humidity_distance'] == 1)
    first = slice(0, NLAT * NLON)
    q_48 = np.moveaxis(SYNTH.grid(np.array(humidity_of(48))), 0, -1).reshape(-1, NLEV)
    assert np.allclose(states['q'][first], q_48, atol=1e-9)        # the field renewed at header step 48, alone
    test = ls.against_the_records(states, HALF, SETTINGS)
    assert abs(test['all']['top']['records_less_copy']) < 1e-4 and test['all']['top']['rms'] < 2e-4


def test_the_record_reader_refuses_what_the_rule_excludes(tmp_path):
    folder = run_folder(tmp_path, 6)
    path = output(folder / 'MOST.00001', [5, 11, 17], start=603, nstpw=6, fluxes=False)
    with pytest.raises(ValueError, match='nearest renewal lies 2 to 2 steps away'):
        ls.record_states(path, folder, settings=SETTINGS, start_step=603)
    assert ls.record_states(path, folder, settings=SETTINGS, start_step=603, within=2)['records'] == 2
    with pytest.raises(ValueError, match=r'records \[2\] hold no humidity'):
        ls.record_states(path, folder, settings=SETTINGS, start_step=600, records=[2])
    single = output(folder / 'MOST.00002', [5], start=600, nstpw=6, fluxes=False)
    with pytest.raises(ValueError, match='a state takes a record and the next'):
        ls.record_states(single, folder, settings=SETTINGS, start_step=600)


def test_the_restarts_step_count_starts_a_segment(tmp_path):
    sets.write_records(tmp_path / 'restart', [('nstep', struct.pack('<i', 490780))])
    assert ls.start_step(tmp_path / 'restart') == 490780 and 490780 % 143 == 4
