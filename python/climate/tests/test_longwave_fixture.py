"""The off-line copy of PlaSim's clear-sky longwave on stored columns of two GCM runs (longwave_columns.json): six
columns of the Open Moon's hourly rerun on fifteen levels, with the curved air's escape and the correction of its
run, and six of the fixed-sea Earth run on the released ten, with ozone. The copy returns what it returned when the
fixture was made, and stands from each run's own clear-sky flux within the fixture's bounds."""
import json
from pathlib import Path

import numpy as np
import pytest

from climate.gcm import plasim_longwave as pl

FIXTURE = json.loads((Path(__file__).parent / 'longwave_columns.json').read_text())


def load(world):
    w = FIXTURE[world]
    s = w['settings']
    rows = lambda v: None if v is None else {k: np.array(r) for k, r in v.items()}      # noqa: E731
    settings = pl.Settings(gravity=s['gravity'], gas_constant=s['gas_constant'], co2_ppmv=s['co2_ppmv'],
                           th2oc=s['th2oc'], ozone=s['ozone'], steps_per_year=s['steps_per_year'],
                           curved_air=rows(s['curved_air']), correction=rows(s['correction']))
    cols = w['columns']
    state = {k: np.array([c[k] for c in cols]) for k in ('t', 'q', 'ps', 'ts', 'land', 'sin_latitude', 'step')}
    return w, settings, state, cols


@pytest.mark.parametrize('world, levels', (('open_moon', 15), ('earth', 10)))
def test_the_copy_returns_the_fluxes_it_gave_when_the_fixture_was_made(world, levels):
    w, settings, state, cols = load(world)
    assert len(w['half_levels']) == levels and state['t'].shape == (6, levels)
    assert sorted(c['land'] for c in cols) == [0.0, 0.0, 0.0, 1.0, 1.0, 1.0]
    out = pl.clear_sky(state, w['half_levels'], settings)
    assert np.allclose(out['net'], [c['copy']['net'] for c in cols], rtol=0.0, atol=1e-9)
    assert np.allclose(out['plain'], [c['copy']['plain'] for c in cols], rtol=0.0, atol=1e-9)


@pytest.mark.parametrize('world', ('open_moon', 'earth'))
def test_the_copy_stands_within_the_bounds_from_the_runs_own_clear_sky_fluxes(world):
    w, settings, state, cols = load(world)
    net = pl.clear_sky(state, w['half_levels'], settings)['net']
    bound = FIXTURE['bounds'][world]
    top = np.array([c['records']['net_top'] for c in cols]) - net[:, 0]
    ground = np.array([c['records']['net_ground'] for c in cols]) - net[:, -1]
    assert np.abs(top).max() <= bound['top'] and np.abs(ground).max() <= bound['ground']
    assert np.all(net[:, 0] < 0.0)                                     # each column sends infrared to space


def test_the_lunar_runs_additions_are_the_curved_airs_escape_and_its_correction():
    w, settings, state, cols = load('open_moon')
    assert settings.curved_air is not None and settings.correction is not None and not settings.ozone
    out = pl.clear_sky(state, w['half_levels'], settings)
    bare = pl.clear_sky(state, w['half_levels'], settings, curved_air=False, correction=None)
    assert np.array_equal(bare['net'], out['plain'])
    added = out['plain'][:, 0] - out['net'][:, 0]                      # W/m2 more to space than lwr alone sends
    curved = pl.escape(state['t'], state['ts'], settings.curved_air['w_m2'], settings.curved_air['temperature_k'])
    table = pl.escape(state['t'], state['ts'], pl.correction_rows(state['land'], settings.correction),
                      settings.correction['temperature_k'])
    assert np.allclose(added, curved.sum(axis=1) + table.sum(axis=1))
    assert np.all(curved.sum(axis=1) > 15.0) and np.all(table.sum(axis=1) < -8.0)     # +20.5 and -10.7 in the run's mean


def test_the_earth_columns_hold_ozone_that_lowers_the_warm_columns_outgoing_infrared():
    w, settings, state, cols = load('earth')
    assert settings.ozone and settings.curved_air is None and settings.correction is None
    out = pl.clear_sky(state, w['half_levels'], settings)
    assert np.allclose(out['ozone_cm'].sum(axis=1), 0.25 + 0.11 * np.abs(state['sin_latitude']) + 0.08 *
                       state['sin_latitude'] * np.cos(2 * np.pi * ((state['step'] % 17532) / 17532 - 0.25)))
    without = pl.lwr(state['t'], state['ts'], state['q'], state['ps'], state['land'], w['half_levels'],
                     gravity=settings.gravity, co2_ppmv=settings.co2_ppmv, th2oc=settings.th2oc)['net']
    held_back = out['net'][:, 0] - without[:, 0]                        # W/m2 that ozone keeps from space
    warm = state['ts'] > 290.0
    assert warm.sum() == 2 and np.all(held_back[warm] > 9.0) and np.all(held_back[warm] < 12.0)
    assert np.all(np.abs(held_back[~warm]) < 1.0)                      # polar columns, as cold below as aloft
