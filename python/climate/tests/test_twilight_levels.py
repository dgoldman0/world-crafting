"""Tests of the ledger's builder as the lab holds it (climate/gcm/twilight.py, from Terluna at 33652197 with the
lab's changes): the sharing of a ledger's terms among another level set's layers, the table's terms in its two
modes, the infrared of a column alone, the planet a product states and a column carries, the folder of the caches,
and a stored case kept outside the tree, on small cases that run anywhere. The tests of Terluna's own file stand in
test_twilight.py, and those of the lab's product in lab/tests/test_curved_air.py.
"""
import hashlib
import json
import shutil

import numpy as np
import pytest

from climate.gcm import curved_escape as ce
from climate.gcm import levels as lv
from climate.gcm import twilight as tw

# The Open Moon runs' fifteen levels, as their namelists state them.
OPEN_MOON_HALF = (0.0766, 0.1616, 0.2601, 0.3736, 0.5, 0.6336, 0.7379, 0.7981, 0.8382, 0.8717, 0.9066, 0.941, 0.9666,
                  0.9883, 1.0)
# A ledger's own layers, laid again from its six-figure shells, stand within these of its own, each bound two to
# three times the largest that the check of the tree's ledger and of a ledger on the 301.0 K column gave on the
# fifteen levels (levels_ledger, `check`): 0.000023 W/m2 for the infrared's rows, 0.0007 K for the layers'
# temperatures and, for the sunlight's terms, which are shares of the sunlight at the beam, 1.9 parts in 100,000 of
# the largest term.
LAID_W_M2, LAID_K, LAID_SHARE = 5.0e-5, 2.0e-3, 5.0e-5


@pytest.fixture
def no_cases_elsewhere(monkeypatch):
    from illumination.surface_light import model as surface
    monkeypatch.setattr(surface, 'STORED_ELSEWHERE', {})
    return surface


def test_a_stored_case_outside_the_tree_is_read_where_it_is_named(tmp_path, no_cases_elsewhere):
    from illumination.sky import solved_optics
    surface = no_cases_elsewhere
    name = 'moon_1.2atm_titania_stack_ts298'
    own = surface.stored_case(name)
    profile, case = tmp_path / 'a' / 'table.csv', tmp_path / 'b' / 'summary.json'
    for target, source in ((profile, surface.MIDDLE / 'profiles' / f'{name}.csv'),
                           (case, surface.MIDDLE / 'cases' / f'{name}.json')):
        target.parent.mkdir()
        shutil.copy(source, target)
    assert surface.in_the_tree(name) and not surface.in_the_tree('a_case_kept_elsewhere')
    with pytest.raises(FileNotFoundError):
        surface.stored_case('a_case_kept_elsewhere')
    surface.register_stored_case('a_case_kept_elsewhere', profile, case)
    table, summary, digest = surface.stored_case('a_case_kept_elsewhere')
    assert digest == own[2] and summary == own[1] and np.array_equal(table['t_k'], own[0]['t_k'])
    # a case the tree holds keeps the tree's own: naming other files for it is refused
    with pytest.raises(ValueError, match='stands in this tree'):
        surface.register_stored_case(name, case, profile)
    assert name not in surface.STORED_ELSEWHERE and surface.stored_case(name)[2] == own[2]
    # a column on the case kept elsewhere builds as the tree's own does, and the sky's optics hash its two files
    base = surface.COLUMNS[tw.WORLD]
    elsewhere = tw.replace(base, name='a_column', stored=(('a_case_kept_elsewhere', 1.0),))
    inside = tw.replace(base, name='a_column', stored=((name, 1.0),))
    there, here = surface.build(elsewhere), surface.build(inside)
    assert np.array_equal(there[0]['t_k'], here[0]['t_k']) and list(there[3].values()) == list(here[3].values())
    hashed = solved_optics.inputs(elsewhere)['files']
    full = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
    assert hashed['stored case a_case_kept_elsewhere, profiles'] == full(profile)
    assert hashed['stored case a_case_kept_elsewhere, summary'] == full(case)
    assert hashed['stored case a_case_kept_elsewhere, profiles'] == solved_optics.inputs(inside)['files'][
        f'atmosphere/middle_atmosphere/results/profiles/{name}.csv']
    assert all(key.startswith('stored case') is False for key in solved_optics.inputs(inside)['files'])


def test_a_column_carries_its_planet_and_its_air():
    """The column states the planet and the air its ledger is computed for: a column of another radius, pressure
    and CO2 gives PlaSim's clear sky that gravity and pressure, its upper-air case that CO2, and its product that
    planet, where the design column gives the Moon's."""
    from atmosphere.radiative_convective import thermodynamics as th
    from illumination.surface_light import model as surface
    design = tw.design_column()
    assert design.co2_ppm == 400.0 and design.case().co2_ppm == 400.0
    assert tw.world_of(design) == tw.world_of(tw.design_column(301.0)) == tw.WORLD
    assert tw.planet_of(design) == dict(name='moon', radius_m=th.MOON.radius_m, gm_m3_s2=th.MOON.gm_m3_s2,
                                        surface_gravity_m_s2=th.MOON.surface_gravity)
    col, air, _, _ = surface.build(design)
    own = tw.plasim_column(col, air.molar_mass, 0.1)
    assert own['ps'] == 121590.0 and own['gravity'] == pytest.approx(1.6242188765608128, rel=1e-15)
    other = tw.replace(design, name='another_world', planet=th.Planet('another', 3.0e6, 2.0e13),
                       dry_pressure_pa=90000.0, co2_ppm=1000.0)
    assert other.case().co2_ppm == 1000.0 and tw.world_of(other) == 'another_world'
    there = tw.plasim_column(col, air.molar_mass, 0.1, other)
    assert there['ps'] == 90000.0 and there['gravity'] == pytest.approx(2.0e13 / 9.0e12)
    assert tw.planet_of(other)['radius_m'] == 3.0e6


def test_the_caches_lie_where_the_variable_names_them(tmp_path, monkeypatch):
    from atmosphere.radiative_convective import optics
    from illumination.surface_light import model as surface
    monkeypatch.delenv(tw.CACHE_VARIABLE, raising=False)
    with pytest.raises(FileNotFoundError, match='CURVED_AIR_CACHE names none'):
        tw.cache_folder()
    monkeypatch.setenv(tw.CACHE_VARIABLE, str(tmp_path))
    assert tw.cache_folder() == tmp_path
    column = tw.design_column()
    col = surface.build(column)[0]
    for path in (tw.near_infrared_cache(column, col, optics.SHORTWAVE),
                 tw.longwave_cache(column, col, optics.LONGWAVE)):
        assert path.parent == tmp_path and path.name.startswith(f'{column.name}_') and path.suffix == '.npz'
    # another column's optics take another file, and a worker count leaves the file's name as it is
    warmer = surface.build(tw.replace(column, name='warmer', surface_temperature_k=296.0))[0]
    assert tw.longwave_cache(column, warmer, optics.LONGWAVE) != tw.longwave_cache(column, col, optics.LONGWAVE)
    assert tw.longwave_cache(column, col, tw.replace(optics.LONGWAVE, processes=3)) == tw.longwave_cache(
        column, col, optics.LONGWAVE)


def test_the_shells_share_out_among_another_sets_layers():
    p_edges = np.exp(np.linspace(np.log(124478.0), np.log(0.1), 101))
    rng = np.random.default_rng(3)
    shells = rng.random((100, 4))
    ten = tw.onto_gcm_layers(shells, p_edges)
    assert np.allclose(ten, tw.onto_gcm_layers(shells, p_edges, lv.plasim_half()), rtol=1e-12)   # the ten by default
    fifteen = tw.onto_gcm_layers(shells, p_edges, OPEN_MOON_HALF)
    assert fifteen.shape == (15, 4) and np.allclose(fifteen.sum(0), shells.sum(0))
    assert np.allclose(ten.sum(0), shells.sum(0))
    assert np.allclose(fifteen[:6], ten[:6]) and np.allclose(fifteen[6:].sum(0), ten[6:].sum(0))   # six shared whole
    assert np.allclose(fifteen, ce.onto_layers(shells, p_edges, OPEN_MOON_HALF))            # the reading's own sharing


@pytest.fixture(scope='module')
def ledger():
    """The ledger in the lab's tree, on the design column at 294.9 K."""
    return json.loads(tw.OUT.read_text())


def test_a_ledgers_terms_come_back_on_its_own_ten_levels(ledger):
    again = tw.terms_on_levels(ledger, lv.plasim_half())
    for block, key in (('gcm_term', 'layers'), ('gcm_term_cone', 'layers')):
        own = np.array(ledger[block][key])
        assert np.abs(np.array(again[block][key]) - own).max() < LAID_SHARE * np.abs(own).max()
    assert again['gcm_term']['ground'] == ledger['gcm_term']['ground']
    alone = tw.infrared_on_levels(ledger, lv.plasim_half())['gcm_layers']
    for key, bound in (('cone', LAID_W_M2), ('curved', LAID_W_M2), ('temperature_k', LAID_K)):
        own = np.array(ledger['longwave']['gcm_layers'][key])
        assert np.abs(np.array(again['longwave']['gcm_layers'][key]) - own).max() < bound
        assert np.array_equal(again['longwave']['gcm_layers'][key], alone[key])


def test_a_ledger_laid_on_fifteen_levels_keeps_its_sums_and_its_shared_layers(ledger):
    laid = tw.levels_ledger(tw.OUT, OPEN_MOON_HALF, 'open-moon-15')
    assert laid['schema'] == tw.LEVELS_SCHEMA and laid['ledger'] == 'twilight.json'
    assert laid['ledger_sha256'] == hashlib.sha256(tw.OUT.read_bytes()).hexdigest()[:16]
    assert laid['levels']['name'] == 'open-moon-15' and laid['levels']['half_levels'] == list(OPEN_MOON_HALF)
    assert laid['levels']['shared_with_the_ten'] == 6 and len(laid['longwave']['gcm_layers']['curved']) == 15
    check = laid['check']
    assert max(check[f'longwave_{k}_ten_levels_largest_difference'] for k in ('cone', 'curved')) < LAID_W_M2
    assert check['longwave_temperature_k_ten_levels_largest_difference'] < LAID_K
    for k in ('curved_light', 'cone'):
        assert check[f'{k}_ten_levels_largest_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
        assert check[f'{k}_shared_layers_largest_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
        assert check[f'{k}_split_layers_sum_difference'] < LAID_SHARE * check[f'{k}_ledger_largest']
    assert max(check[f'longwave_{k}_split_layers_sum_difference'] for k in ('cone', 'curved')) < LAID_W_M2
    lw = laid['longwave']
    assert lw['ground_curved_w_m2'] == ledger['longwave']['ground_curved_w_m2']
    assert sum(lw['gcm_layers']['curved']) == pytest.approx(sum(ledger['longwave']['shells']['curved']), rel=1e-5)
    assert np.array(laid['gcm_term']['layers']).shape == (15, len(ledger['gcm_term']['elevation_deg']))
    # a set that shares no layer with the ten is laid all the same
    apart = tw.levels_ledger(tw.OUT, [0.2, 0.45, 0.7, 1.0], 'four')
    assert apart['levels']['shared_with_the_ten'] == 0
    assert apart['check']['cone_shared_layers_largest_difference'] == 0.0
    # a generated set keeps its own doubles in the product, which the writer reads within 1e-9 of the run's
    generated = lv.generate(**lv.TERLUNA_OPEN_MOON_LEVELS)
    assert generated[0] != OPEN_MOON_HALF[0] and np.allclose(generated, OPEN_MOON_HALF, atol=1e-12)
    own = tw.levels_ledger(tw.OUT, generated, 'generated')
    assert own['levels']['half_levels'] == generated.tolist() and own['levels']['shared_with_the_ten'] == 6
    assert own['longwave'] == laid['longwave'] and tw.table_terms(own)['half_levels'] == tuple(generated.tolist())


def product(elevations=(0.0, 5.0), layers=3):
    """A small ledger's GCM terms: each layer's sunlight and cone by elevation, and its infrared."""
    rise = np.arange(1, layers + 1)[:, None] * (1.0 + np.arange(len(elevations)))[None, :]
    return dict(gcm_term=dict(elevation_deg=list(elevations), ground=[0.25] * len(elevations),
                              layers=(0.01 * rise).tolist()),
                gcm_term_cone=dict(layers=(0.001 * rise).tolist()),
                longwave=dict(ground_curved_w_m2=0.03, ground_temperature_k=301.0,
                              gcm_layers=dict(curved=[0.3, 1.0, 0.1][:layers], cone=[0.8, 3.9, 0.01][:layers],
                                              temperature_k=[166.0, 230.0, 298.0][:layers])))


def test_the_tables_terms_take_the_cone_in_full_mode_alone():
    curved, full = tw.table_terms(product(), 'curved'), tw.table_terms(product())
    assert curved['elevation_deg'] == full['elevation_deg'] == (0.0, 5.0)
    assert curved['ground'] == full['ground'] == (0.25, 0.25)
    assert curved['layers'] == ((0.01, 0.02), (0.02, 0.04), (0.03, 0.06))
    assert np.allclose(full['layers'], 1.1 * np.array(curved['layers']))
    assert curved['escape_w_m2'] == (0.3, 1.0, 0.1, 0.03)
    assert full['escape_w_m2'] == pytest.approx((1.1, 4.9, 0.11, 0.03))
    assert curved['escape_temperature_k'] == full['escape_temperature_k'] == (166.0, 230.0, 298.0, 301.0)
    assert curved['half_levels'] is None
    stated = tw.table_terms(dict(product(), levels=dict(half_levels=[0.3, 0.7, 1.0])))
    assert stated['half_levels'] == (0.3, 0.7, 1.0)
    with pytest.raises(ValueError, match="one of \\('curved', 'full'\\)"):
        tw.table_terms(product(), 'path')


def test_the_lab_writes_the_table_from_the_terms():
    from worldlab import exoplasim as ex
    terms = tw.table_terms(product())
    text = ex.twilight_table(ex.Ledger(slant=(0.0, 0.0, 0.0), slant_air=(0.0, 0.0, 0.0), **terms), 3)
    rows = text.splitlines()
    assert rows[0] == '2' and len(rows) == 5
    assert rows[1].split() == ['0.000000e+00', '2.500000e-01', '1.100000e-02', '2.200000e-02', '3.300000e-02']
    assert [float(x) for x in rows[3].split()] == pytest.approx([1.1, 4.9, 0.11, 0.03])
    assert rows[4].split()[-1] == '3.010000e+02'


def test_the_design_cases_table_is_returned_from_the_ledger_in_the_tree(ledger):
    """The ledger on the design column at 294.9 K, on its own ten levels and in full mode, written by the lab's
    writer, returns each number of the design case's table (models/exoplasim/design_case/A28_corrected_970) within
    a part in a million, the table's own seven figures; the curved mode gives other layers."""
    from worldlab import exoplasim as ex
    table = tw.ROOT.parent / 'models' / 'exoplasim' / 'design_case' / 'A28_corrected_970' / 'twilight.dat'
    written = {mode: ex.twilight_table(ex.Ledger(slant=(0.0, 0.0, 0.0), slant_air=(0.0, 0.0, 0.0),
                                                 **tw.table_terms(ledger, mode)), 10) for mode in tw.TABLE_MODES}
    numbers = lambda text: np.array([float(x) for x in text.split()])
    assert np.allclose(numbers(written['full']), numbers(table.read_text()), rtol=1e-6, atol=1e-12)
    assert numbers(written['curved']).size == numbers(written['full']).size
    assert np.abs(numbers(written['curved']) - numbers(written['full'])).max() > 0.1          # the cone's escape


def test_the_infrared_alone_holds_a_ledgers_infrared_for_a_column(monkeypatch):
    """On the design column, with a coarse grey spectrum in the line model's place: the product's form, the escape
    as the shells' infrared less the flat layers', and its laying on fifteen levels."""
    from atmosphere.radiative_convective import optics

    asked = []

    def grey(col, cfg):
        asked.append(cfg)
        nu = np.linspace(100.0, 1500.0, 141)
        column = np.asarray(col['layer_column_cm2']) * (0.2 + np.asarray(col['layer_x_h2o']) * 2.0e3)
        return nu, np.outer(column / column.sum() * 3.0, 1.0 + 0.5 * np.sin(nu / 90.0))

    monkeypatch.setattr(optics, 'optical_depth', grey)
    found = tw.infrared_terms(processes=1)
    assert found['column']['planet'] == tw.rounded(tw.planet_of(tw.design_column())) and found['world'] == tw.WORLD
    assert len(asked) == 1 and asked[0] == tw.replace(optics.LONGWAVE, processes=1)       # the line model's own grid
    assert found['schema'] == tw.INFRARED_SCHEMA != tw.SCHEMA and found['column_name'] == tw.WORLD
    source = found['column']['source']
    assert source['surface_temperature_k'] == 294.9 and set(source['stored_cases']) == set(source['stored_case_tables'])
    lw, shells = found['longwave'], found['shells_w_m2']
    assert len(shells['height_edges_km']) == len(shells['pressure_edges_pa']) == 101
    assert shells['height_edges_km'][0] == 0.0
    olr = lw['olr_w_m2']
    assert olr['sphere'] > olr['sphere_shallow'] > olr['flat'] > 0.0
    assert lw['cone_w_m2'] == pytest.approx(olr['sphere'] - olr['sphere_shallow'], rel=1e-4)
    assert lw['curved_w_m2'] == pytest.approx(olr['sphere_shallow'] - olr['flat'], rel=1e-4)
    by_shell = sum(lw['shells']['cone']) + sum(lw['shells']['curved']) + lw['ground_curved_w_m2']
    assert by_shell == pytest.approx(olr['sphere'] - olr['flat'], rel=1e-4)
    assert len(lw['gcm_layers']['curved']) == 10 and lw['ground_temperature_k'] == 294.9
    laid = tw.infrared_on_levels(found, OPEN_MOON_HALF)
    assert len(laid['gcm_layers']['cone']) == 15
    assert sum(laid['gcm_layers']['cone']) == pytest.approx(sum(lw['shells']['cone']), rel=1e-9)
    assert np.all(np.diff(laid['gcm_layers']['temperature_k'][2:]) >= -1e-9)                 # warmer toward the ground


def test_the_shells_temperatures_are_weighted_with_the_products_planet(ledger):
    """A layer's temperature is its shells' mean by their mass over the planet's gravity at their heights: a
    product that states a small planet weights its high shells more, and one that states none is the Moon's."""
    own = tw.infrared_on_levels(ledger, OPEN_MOON_HALF)['gcm_layers']
    stated = dict(ledger, column=dict(ledger['column'], planet=dict(radius_m=1737400.0)))
    again = tw.infrared_on_levels(stated, OPEN_MOON_HALF)['gcm_layers']
    assert all(np.array_equal(again[key], own[key]) for key in own)
    small = dict(ledger, column=dict(ledger['column'], planet=dict(radius_m=4.0e5)))
    other = tw.infrared_on_levels(small, OPEN_MOON_HALF)['gcm_layers']
    assert np.array_equal(other['cone'], own['cone']) and np.array_equal(other['curved'], own['curved'])
    moved = np.array(other['temperature_k']) - np.array(own['temperature_k'])
    assert np.abs(moved).max() > 0.1 and np.abs(moved[5:]).max() < np.abs(moved[:2]).max()
