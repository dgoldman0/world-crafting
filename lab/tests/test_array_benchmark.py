"""Terluna's flexible benchmark stated as a lab case (worldlab.array_benchmark): its cases and inputs against Terluna's
record, a structural product and two cases run on the ported core, and the validation record of the full run."""
import json

import pytest

from worldlab import array_benchmark as ab
from worldlab.roots import root


def _terluna(path):
    """A Terluna record read in place, or a skip where the checkout is unset or its file differs from 0800daaf's."""
    if root('terluna') is None:
        pytest.skip("Terluna's checkout is unset (lab/local.example.toml, root 'terluna')")
    try:
        return json.loads(ab.terluna_file(path).read_text())
    except (FileNotFoundError, ValueError) as error:
        pytest.skip(str(error))


def test_the_cases_are_terlunas_plan():
    plan = _terluna(ab.RECORD)['case_plan']
    assert [case['id'] for case in plan] == [case['id'] for case in ab.CASES]
    derived = {'max_step_s', 'output_step_s', 'duration_s', 'lowest_mode_period_s', 'requested_period_fraction',
               'full_period_wall_estimate_s', 'period_cost_cap_applied', 'period_cost_rule'}
    for theirs, ours in zip(plan, ab.CASES):
        keys = set(theirs) - (derived if theirs.get('period_probe') else set())
        assert {k: theirs[k] for k in keys} == {k: ours[k] for k in keys}


def test_the_declared_inputs_are_terlunas():
    record = _terluna(ab.RECORD)['fixed_reference']
    tile = _terluna(ab.TILE_DESIGN)
    design = tile['hardware']['variants']['annulus_reference']
    for key, value in ab.DESIGN.items():
        assert design['design'][key] == value, key
    assert design['design']['side_m'] == ab.SIDE_M
    assert design['assembled_momentum_screen']['radius_m'] == ab.RADIUS_M
    assert tuple(tile['fleet_service']['ideal_service_lattice']['pitch_m']) == ab.PITCH_M
    row = [r for r in _terluna(ab.SUPPORTS)['command_loaded_supports'] if r['id'] == ab.SUPPORT_CASE_ID][0]
    assert (row['tension_N_m'], row['pressure_for_support_Pa'], row['structural_acceleration_m_s2']) == (
        ab.SUPPORT['tension_N_m'], ab.SUPPORT['membrane_normal_pressure_Pa'], ab.SUPPORT['structural_acceleration_m_s2'])
    reference = ab.reference()
    assert reference['sheet_areal_mass_kg_m2'] == record['sheet_areal_mass_kg_m2']
    assert reference['hub_equipment_mass_kg'] == record['hub_equipment_mass_kg']
    assert (reference['optics'].reflectance, reference['optics'].absorptance, reference['optics'].transmittance) == (
        record['optical_fractions']['R'], record['optical_fractions']['A'], record['optical_fractions']['T'])
    assert reference['support_case_id'] == record['support_case_id']


def test_the_support_rebuilds_terlunas_to_the_bit():
    row = [r for r in _terluna(ab.SUPPORTS)['command_loaded_supports'] if r['id'] == ab.SUPPORT_CASE_ID][0]
    result = ab.compare_support(ab.support(), row['support'])
    assert result['holds'] and result['largest_relative_difference'] == 0.


def test_the_reference_product_and_two_cases_meet_the_rules():
    record = {row['id']: row for row in _terluna(ab.RECORD)['cases']}
    recorded = ab.recorded_products()
    reference = ab.reference()
    product = ab.structural_product(reference, 8, 6)
    comparison = ab.compare_product(product, recorded['mesh8_modes6'])
    assert comparison['holds'] and not comparison['cut_splits_degenerate_pair']
    for case_id in ('reference', 'tolerance_dimensioned'):
        case = next(case for case in ab.CASES if case['id'] == case_id)
        on_recorded = ab.compare_case(ab.run_case(case, recorded['mesh8_modes6'], reference), record[case_id])
        assert on_recorded['verdict'] == 'reproduced', on_recorded
        on_lab = ab.compare_case(ab.run_case(case, product, reference), record[case_id])
        assert on_lab['verdict'] in ('reproduced', 'within_integrator_tolerance'), on_lab


def test_a_case_runs_on_a_lab_product_without_terlunas_records():
    reference = ab.reference()
    product = ab.structural_product(reference, 8, 6)
    case = next(case for case in ab.CASES if case['id'] == 'tolerance_dimensioned')
    row = ab.run_case(case, product, reference)
    assert row['completed'] and row['stop_reason'] == 'completed'
    assert max(row['energy_drift_fraction'], row['momentum_drift_fraction']) <= ab.DRIFT_LIMIT
    probe = ab.period_case(next(c for c in ab.CASES if c['id'] == 'lowest_mode_period'), product,
                           dict(integration_wall_s=0.5, rhs_evaluations=182))
    assert probe['duration_s'] == pytest.approx(621.7414650099748, rel=1e-12) and not probe['period_cost_cap_applied']


def test_the_validation_record_states_the_rules_and_every_case():
    record = json.loads(ab.VALIDATION.read_text())
    assert record['rules'] == ab.RULES
    assert set(record['results']['cases']) == {case['id'] for case in ab.CASES}
    assert all(row['verdict'] == 'PASS' for row in record['results']['cases'].values())
    assert record['results']['support']['holds']
