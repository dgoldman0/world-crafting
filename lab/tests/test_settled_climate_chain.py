"""The settled-climate chain (lab/tools/settled_climate_chain.py): its criterion, what follows each year, its gates,
the chain's code and the comparison of the two runs' folders, against lab/validation/settled_climate_rules.json."""
import importlib.util
import json

import pytest

from worldlab.spec import LAB

spec = importlib.util.spec_from_file_location('settled_climate_chain', LAB / 'tools' / 'settled_climate_chain.py')
chain = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chain)
RULES = json.loads((LAB / 'validation' / 'settled_climate_rules.json').read_text())


def approach(level, distance, tau, years, first=11):
    """Yearly values that approach a level from a distance at one e-folding time."""
    return [level + distance * 2.718281828459045 ** (-(year - first) / tau) for year in range(first, first + years)]


def test_the_trend_is_the_least_squares_slope_for_each_year():
    assert chain.trend([1.0, 3.0, 5.0, 7.0]) == pytest.approx(2.0)
    assert chain.trend([4.0, 4.0, 4.0]) == 0.0
    assert chain.trend([0.0, 1.0, 0.0, 1.0, 0.0]) == pytest.approx(0.0)


def test_the_criterion_takes_both_trends_within_their_bounds_over_the_last_twenty_years():
    level = [290.0] * 20
    steady = chain.criterion([300.0] * 5 + level, [-9.0] * 5 + [-0.4] * 20)
    assert steady['settled'] and steady['years'] == 20 and steady['surface_mean_k'] == pytest.approx(290.0)
    assert steady['net_flux_mean_w_m2'] == pytest.approx(-0.4)          # a net flux away from zero is no bar
    cooling = chain.criterion([290.0 - 0.006 * i for i in range(20)], [-0.4] * 20)
    assert not cooling['settled'] and cooling['surface_trend_k_a_year'] == pytest.approx(-0.006)
    assert chain.criterion([290.0 - 0.004 * i for i in range(20)], [-0.4 + 0.019 * i for i in range(20)])['settled']
    assert not chain.criterion(level, [-0.4 + 0.021 * i for i in range(20)])['settled']
    with pytest.raises(ValueError):
        chain.criterion(level[:19], [-0.4] * 19)


def test_the_bounds_and_the_years_are_those_of_the_rules():
    text = RULES['settled']['criterion'] + RULES['settled']['tested'] + RULES['settled']['the_ceiling']
    assert (chain.WINDOW, chain.FIRST_TEST, chain.LAST_YEAR, chain.FIRST_YEAR) == (20, 30, 160, 11)
    assert 'at most 0.005 K a year' in text and chain.BOUND_K == 0.005
    assert 'at most 0.02 W/m2 a year' in text and chain.BOUND_W == 0.02
    assert 'from year 30 on' in text and 'year 160' in text
    assert set(RULES['the_chain']['exit_codes']) - {'overall'} == {str(code) for code in chain.MEANINGS}
    assert [line[1:] for line in RULES['integrity']['lines_of_the_factors']] == list(chain.FACTOR_LINES)
    for value in (chain.RESTART_SHA, chain.EXECUTABLE_SHA, chain.REDUCER_SHA, chain.FACTORS_SHA, chain.EARLIER_BUILD, chain.PREPARED_SHA):
        assert value in json.dumps(RULES)
    runs, gates = RULES['the_runs'], RULES['the_chain']['gates']
    assert f'-np {chain.PROCESSES}`' in runs['segments'] and f'timeout -s TERM {chain.SEGMENT_LIMIT_S} ' in runs['segments']
    assert f'{chain.YEAR_STEPS:,} steps' in runs['segments'] and f'the {chain.INPUTS} input files' in runs['nofactors_dyn']
    assert f'less than {chain.FREE_GB:.0f} GB' in gates and f'would pass {chain.LOAD_CEILING:.0f}' in gates
    assert 'for an hour at most' in gates and chain.LONGEST_WAIT_S == 3600.0


def test_a_year_before_the_first_test_goes_on_untested_and_a_level_run_settles_at_the_first_test():
    surface, flux = [288.0] * 20, [-0.3] * 20
    assert chain.after_year(29, surface[:19], flux[:19]) == ('on', None)
    assert chain.after_year(29, surface, flux) == ('on', None)                  # a full window before year 30 waits as well
    what, tested = chain.after_year(30, surface, flux)
    assert what == 'settled' and tested['settled']
    assert chain.after_year(35, [288.0] * 19, [-0.3] * 19) == ('on', None)      # a window short of its years is left untested


def test_a_cooling_run_goes_on_until_its_trend_falls_within_the_bound():
    surface = approach(284.6, 10.1, 17.4, 150)
    flux = [0.38 * (t - 284.6) for t in surface]
    ends = [year for year in range(30, 161) if chain.after_year(year, surface[:year - 10], flux[:year - 10])[0] == 'settled']
    assert chain.after_year(60, surface[:50], flux[:50])[0] == 'on'
    assert ends[0] == 104                                               # the own line's course, by the rules near year 103
    fast = approach(293.0, 1.69, 2.9, 150)
    fast_flux = [2.27 * (t - 293.0) for t in fast]
    assert chain.after_year(33, fast[:23], fast_flux[:23])[0] == 'on'   # the window still holds the fast years of the approach
    assert chain.after_year(40, fast[:30], fast_flux[:30])[0] == 'settled'


def test_the_ceiling_ends_an_unsettled_run_and_a_run_settled_in_its_last_year_counts_as_settled():
    drifting = [290.0 - 0.01 * i for i in range(150)]
    what, tested = chain.after_year(160, drifting, [-1.0] * 150)
    assert what == 'ceiling' and not tested['settled']
    assert chain.after_year(159, drifting[:149], [-1.0] * 149)[0] == 'on'
    assert chain.after_year(160, [290.0] * 150, [-1.0] * 150)[0] == 'settled'
    assert chain.after_year(15, [290.0, 289.0, 288.5, 288.2, 288.1], [-3.0] * 5, window=3, first_test=13, last_year=15)[0] == 'ceiling'


def test_a_stop_file_and_a_short_disk_end_the_chain_before_a_year():
    assert chain.gate(500.0, False, 2) is None
    assert chain.gate(500.0, True, 2) == 2
    assert chain.gate(100.5, False, 2) == 3                              # two runs' year would leave less than 100 GB
    assert chain.gate(100.5, False, 1) is None
    assert chain.gate(99.0, True, 1) == 2


def test_the_chain_takes_the_larger_of_the_two_runs_codes():
    assert chain.overall([0, 0]) == 0
    assert chain.overall([0, 1]) == 1
    assert chain.overall([4, 0]) == 4
    assert chain.overall(iter([2, 2])) == 2


def test_the_two_folders_differ_by_the_six_lines_of_the_factors():
    first = ' &radmod_nl\n NTWLZERO = 1\n /END\n'
    second = ' &radmod_nl\n NTWLZERO = 1\n' + ''.join(line + '\n' for line in chain.FACTOR_LINES) + ' /END\n'
    assert chain.lines_changed(first, second) == ([], list(chain.FACTOR_LINES))
    assert chain.lines_changed(second, first) == (list(chain.FACTOR_LINES), [])
    gone, added = chain.lines_changed(first, second.replace('NTWLZERO = 1', 'NTWLZERO = 0'))
    assert gone == [' NTWLZERO = 1'] and ' NTWLZERO = 0' in added


def reading(surface, flux, finite=True, snow=0):
    """A year's readings as the driver's reducer gives them, with stand-in values."""
    return dict(surface_k=surface, net_flux_w_m2=flux, finite=finite, snow_depth=dict(cells=snow), sea_ice_cover=dict(cells=0))


def test_a_level_run_ends_settled_at_year_30_and_a_field_that_is_no_number_ends_its_run_alone(tmp_path):
    work = tmp_path / 'agents' / 'settled_climate'
    work.mkdir(parents=True)
    made = chain.Chain(work, smoke=False, resume=False)
    made.history = [dict(year=10, surface_k=294.694, net_flux_w_m2=-3.831)]     # year 10 enters the first row's cooling alone
    for year in range(11, 30):
        made.finished('nofactors_dyn', year, reading(288.0, -0.4, snow=2 if year >= 14 else 0), 120.0)
        made.finished('factors_dyn', year, reading(300.0 - year, -5.0), 120.0)
    assert made.active() == list(chain.RUNS) and made.runs['nofactors_dyn']['last_test'] is None
    assert made.runs['nofactors_dyn']['rows'][0]['cooling_from_the_year_before_k'] == pytest.approx(6.694)
    assert made.runs['nofactors_dyn']['first_year_with_snow'] == 14 and made.runs['factors_dyn']['first_year_with_snow'] is None
    made.finished('nofactors_dyn', 30, reading(288.0, -0.4), 120.0)
    made.finished('factors_dyn', 30, reading(float('nan'), -5.0, finite=False), 120.0)
    first, second = made.runs['nofactors_dyn'], made.runs['factors_dyn']
    assert first['ended']['code'] == 0 and first['ended']['why'] == 'the sample is years 11 to 30' and first['last_test']['settled']
    assert second['ended']['code'] == 4 and second['last_test'] is None
    assert (work / 'nofactors_dyn.exit').read_text() == '0\n' and (work / 'factors_dyn.exit').read_text() == '4\n'
    assert made.active() == [] and chain.overall(run['ended']['code'] for run in made.runs.values()) == 4


def test_a_cooling_run_goes_on_past_year_30_while_the_other_has_ended(tmp_path):
    work = tmp_path / 'agents' / 'settled_climate'
    work.mkdir(parents=True)
    made = chain.Chain(work, smoke=False, resume=False)
    made.history = [dict(year=10, surface_k=294.694, net_flux_w_m2=-3.831)]
    for year in range(11, 32):
        made.finished('factors_dyn', year, reading(290.0 - 0.1 * year, -2.0), 120.0)
    assert made.active() == list(chain.RUNS) and made.runs['factors_dyn']['next_year'] == 32
    assert made.runs['factors_dyn']['last_test']['year'] == 31 and not made.runs['factors_dyn']['last_test']['settled']
    assert made.runs['factors_dyn']['last_test']['surface_trend_k_a_year'] == pytest.approx(-0.1)


def test_a_start_in_a_folder_that_holds_a_status_is_refused_and_unknown_arguments_too(tmp_path):
    (tmp_path / 'status.json').write_text('{}')
    assert chain.main([str(tmp_path)]) == 6
    assert (tmp_path / 'status.json').read_text() == '{}' and sorted(p.name for p in tmp_path.iterdir()) == ['status.json']
    assert chain.main([str(tmp_path / 'new'), '--resum']) == 6 and chain.main([]) == 6
    assert sorted(p.name for p in tmp_path.iterdir()) == ['status.json']
