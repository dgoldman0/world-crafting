"""Declared energy caps are independent of the reference beam and the flight checks."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from worldlab.array_energy import check_energy


@pytest.fixture
def example():
    path = Path(__file__).parents[1] / 'arrays' / 'open_moon.json'
    return json.loads(path.read_text())['energy']


def test_at_limit_and_propellant_excess(example):
    report = check_energy(example)
    row = report['budgets'][0]
    assert report['beam_scale'] == .99 and row['status'] == 'pass'
    assert row['terms_w_m2']['beam'] == 99 and row['reflection_w_m2'] == .4
    assert row['total_w_m2'] == 100 and row['terms_w_m2']['exhaust'] == 0
    example['uses_propellant'] = True
    example['budgets'][0]['returns_w_m2']['exhaust'] = .2
    report = check_energy(example)
    assert report['status'] == 'exceeded'
    assert report['budgets'][0]['checks_w_m2']['total']['excess'] == .2
    assert report['beam_check']['status'] == 'pass'


@pytest.mark.parametrize('term', ['redirected_starlight', 'returned_sunlight', 'returned_infrared', 'glow'])
def test_individual_and_total_limits(example, term):
    row = example['budgets'][0]
    row['returns_w_m2'] = dict.fromkeys(row['returns_w_m2'], 0)
    row['returns_w_m2'][term] = 1.2
    row['limits_w_m2'].update({term: 1, 'reflection': 1})
    checks = check_energy(example)['budgets'][0]['checks_w_m2']
    assert checks[term]['excess'] == checks['total']['excess'] == .2
    assert checks['reflection']['excess'] == (0 if term == 'glow' else .2)


def test_unknown_never_closes_budget_and_known_excess_is_a_minimum(example):
    example['uses_propellant'] = True
    assert check_energy(example)['status'] == 'unresolved'
    row = example['budgets'][0]
    row['limits_w_m2']['total'] = 97.5
    report = check_energy(example)
    check = report['budgets'][0]['checks_w_m2']['total']
    assert check['status'] == 'exceeded' and check['missing'] == ['exhaust']
    assert check['minimum_excess'] == 2.5 and check['excess'] is check['value'] is None
    assert report['budgets'][0]['total_w_m2'] is None
    row['returns_w_m2']['returned_infrared'] = None
    row['limits_w_m2'] = {'reflection': 1, 'glow': .6}
    checks = check_energy(example)['budgets'][0]['checks_w_m2']
    assert checks['reflection']['status'] == 'unresolved' and checks['glow']['status'] == 'pass'


def test_reference_is_separate_from_any_declared_limit(example):
    del example['beam_bounds']
    row = example['budgets'][0]
    row['limits_w_m2'] = {}
    example['beam_scale'] = 1.02
    result = check_energy(example)
    assert result['status'] == 'reference_only'
    assert result['budgets'][0]['above_full_beam_w_m2'] == 3
    example['beam_bounds'] = [.8, 1]
    assert check_energy(example)['beam_check']['violation'] == .02
    example['beam_scale'] = .7
    assert check_energy(example)['beam_check']['violation'] == .1


def test_no_array_and_no_propellant(example):
    row = example['budgets'][0]
    with pytest.raises(ValueError):
        check_energy(example, array_present=False)
    row['returns_w_m2'] = {}
    assert check_energy(example, array_present=False)['budgets'][0]['total_w_m2'] == 99
    assert check_energy(example)['status'] == 'unresolved'
    row['returns_w_m2']['exhaust'] = 1
    with pytest.raises(ValueError):
        check_energy(example)


def test_night_limit_and_incident_comparison_are_independent(example):
    night = deepcopy(example['budgets'][0])
    night.update(area='night', basis='incident', full_beam_w_m2=0., limits_w_m2={'total': .9})
    example['budgets'].append(night)
    report = check_energy(example)
    assert [row['status'] for row in report['budgets']] == ['pass', 'exceeded']
    assert report['status'] == 'exceeded'
    assert report['budgets'][1]['checks_w_m2']['total']['excess'] == .1


@pytest.mark.parametrize('bad', [-.1, True, float('nan'), float('inf'), '0.1'])
def test_energy_inputs_are_finite_and_nonnegative(example, bad):
    example['budgets'][0]['returns_w_m2']['glow'] = bad
    with pytest.raises(ValueError):
        check_energy(example)


def test_unknown_limit_or_basis_cannot_be_silently_ignored(example):
    row = example['budgets'][0]
    row['limits_w_m2']['propellent'] = 0
    with pytest.raises(ValueError, match='propellent'):
        check_energy(example)
    row['basis'] = 'mixed'
    with pytest.raises(ValueError, match='basis'):
        check_energy(example)
