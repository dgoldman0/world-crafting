"""Patch 26 of models/exoplasim/patches, the cold cloud's factors (notes/exoplasim.md), read from the series' sources,
and the arithmetic of its two infrared statements set beside Terluna's product of the factors.

From the sources alone: the patch touches radmod.f90 and no other file; it declares a factor on the water path and
one on the crystals' radius for every level, each 1 by default, reads them through a statement of radmod_nl of its
own and broadcasts them once; the two routines of the ice optics multiply the level's factors into the radius and the
water path they take, the shortwave's path before its cap, and are the earlier source otherwise; a factor that is
no positive radius or a negative water stops the run as it reads its namelist. The patch removes four lines, the
four statements it restates with their factors.

Terluna's product (climate/results/gcm/cold_cloud_A28R_301k_s0897.json) states each top layer's water path and
radius in its run, the grey emissivity those give, and the emissivity under its factors. The patched longwave
statement, written here in Python, returns both from the product's own numbers, which ties the statement's form to
what the product's first-order estimate assumed. The runs are in lab/tests/test_cold_cloud_factors.py.

The lab's own file."""
import json
import math
import re

import pytest

PATCH = '26-cold-cloud-factors.patch'
STATEMENTS = {   # the four statements before the patch and after it
    'zre = ice_radius(dt(jhor,jlev))': 'zre = ice_radius(dt(jhor,jlev))*zicerf(jlev)',
    'zwp = min(1000.,1000.*dql(jhor,jlev)*dp(jhor)/ga*dsigma(jlev))':
        'zwp = min(1000.,1000.*dql(jhor,jlev)*dp(jhor)/ga*dsigma(jlev)*zicewf(jlev))',
    'zwp = 1000.*dql(jhor,jlev)*dp(jhor)/ga*dsigma(jlev)': 'zwp = 1000.*dql(jhor,jlev)*dp(jhor)/ga*dsigma(jlev)*zicewf(jlev)',
    'ztaucc(jhor) = 1.-dcc(jhor,jlev)*(1.-exp(-1.66*(0.005+1./ice_radius(dt(jhor,jlev)))*zwp))':
        'ztaucc(jhor) = 1.-dcc(jhor,jlev)*(1.-exp(-1.66*(0.005+1./(ice_radius(dt(jhor,jlev))*zicerf(jlev)))*zwp))',
}


def _code(line: str) -> str:
    """A source line without its comment and trailing blanks."""
    return line.split('!')[0].rstrip()


def _between(text: str, start: str, end: str) -> str:
    return text[text.index(start):text.index(end, text.index(start))]


def test_patch_26_declares_reads_and_broadcasts_a_factor_of_one_on_every_level(series_sources):
    assert all(len(line) <= 132 for line in series_sources.added(PATCH))
    radmod = series_sources.source('radmod.f90', PATCH)
    assert re.findall(r'real :: zicewf\(NLEV\) = ([0-9.]+)', radmod) == ['1.0']
    assert re.findall(r'real :: zicerf\(NLEV\) = ([0-9.]+)', radmod) == ['1.0']
    statements = [_code(x).replace(' ', '') for x in re.findall(r'^ *namelist/radmod_nl/(.*)$', radmod, flags=re.M)]
    assert statements.count('zicewf,zicerf') == 1 and len(statements) == 3     # PlaSim's, patch 25's and this one
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    own = lambda text: _between(text, '      namelist/radmod_nl/ndcycle', '      namelist/radmod_nl/precyears')
    assert own(radmod) == own(earlier)
    assert len(re.findall(r'call mpbcrn\(zicewf,NLEV\)', radmod)) == 1
    assert len(re.findall(r'call mpbcrn\(zicerf,NLEV\)', radmod)) == 1
    # A water factor below 0 or a radius factor at or below 0 stops the run on the root, as it reads the namelist.
    radini = _between(radmod, '      subroutine radini', '      end subroutine radini')
    codes = [_code(line).strip() for line in radini.splitlines() if _code(line).strip()]
    k = codes.index('if (minval(zicewf) < 0.0 .or. minval(zicerf) <= 0.0) then')
    assert codes[k + 1] == "call mpabort('radmod_nl: ZICEWF is 0 or more, ZICERF more than 0')" and codes[k + 2] == 'endif'
    assert len('radmod_nl: ZICEWF is 0 or more, ZICERF more than 0') <= 60      # what mpabort's line holds of a message
    assert radini.index('read(11,radmod_nl)') < radini.index('minval(zicewf)') < radini.index('call mpbcrn(zicewf,NLEV)')
    # The patch touches radmod.f90 alone.
    before = series_sources.before(PATCH)
    for name in ('plasim.f90', 'plasimmod.f90', 'rainmod.f90', 'fluxmod.f90', 'outmod.f90'):
        assert series_sources.source(name, PATCH) == series_sources.source(name, before), name


def test_the_ice_optics_take_the_levels_factors_and_are_the_earlier_source_otherwise(series_sources):
    """Each of the four statements stands once with its factor where the source before the patch holds it once
    without, in the routine it belongs to; the patch removes those four lines and no other; and the factors appear in
    no statement of the series besides these, their declaration, their namelist, their check and their broadcast, so
    PlaSim's cloud water, cover and rain are untouched."""
    radmod = series_sources.source('radmod.f90', PATCH)
    earlier = series_sources.source('radmod.f90', series_sources.before(PATCH))
    codes = [_code(line).strip() for line in radmod.splitlines()]
    before = [_code(line).strip() for line in earlier.splitlines()]
    for old, new in STATEMENTS.items():
        assert codes.count(new) == 1 and codes.count(old) == 0 and before.count(old) == 1, old
    removed = [_code(line[1:]).strip() for line in (series_sources.folder / PATCH).read_text().splitlines()
               if line.startswith('-') and not line.startswith('---')]
    assert sorted(removed) == sorted(STATEMENTS)
    sw = _between(radmod, '      subroutine ice_cloud_sw', '      end subroutine ice_cloud_sw')
    lw = _between(radmod, '      subroutine ice_cloud_lw', '      end subroutine ice_cloud_lw')
    assert list(STATEMENTS.values())[0] in sw and list(STATEMENTS.values())[1] in sw
    assert list(STATEMENTS.values())[2] in lw and list(STATEMENTS.values())[3] in lw
    uses = [line for name in ('radmod.f90', 'rainmod.f90', 'fluxmod.f90', 'plasim.f90', 'plasimmod.f90', 'outmod.f90')
            for line in series_sources.source(name, PATCH).splitlines()
            if re.search(r'\bzice[wr]f\b', _code(line))]
    assert len(uses) == 2 + 1 + 1 + 2 + 4       # declared, named, checked, broadcast, and the four statements
    # Both routines run only with the ice optics on, and only for cloud colder than ticeopt.
    assert 'if (niceopt == 1) call ice_cloud_sw' in radmod and 'if (niceopt == 1 .and. clgray <= 0.) call ice_cloud_lw' in radmod
    assert 'dt(jhor,jlev) >= ticeopt) cycle' in sw and 'if (dt(jhor,jlev) >= ticeopt) cycle' in lw


def _emissivity(water_g_m2: float, radius_um: float, water_factor: float = 1.0, radius_factor: float = 1.0) -> float:
    """The patched ice_cloud_lw for a layer under full cover: 1 - exp(-1.66 (0.005 + 1/(r f_r)) W f_w)."""
    zwp = water_g_m2 * water_factor
    return 1.0 - math.exp(-1.66 * (0.005 + 1.0 / (radius_um * radius_factor)) * zwp)


def test_the_longwave_statement_returns_terlunas_products_emissivities():
    """For each of the top three layers Terluna's product states the run's water path and radius, their emissivity,
    its two factors and the emissivity under them. The patched statement gives the first with factors of 1 and the
    second with the product's factors, to nine places: the factors scale the path and the radius where the product's
    first-order estimate took them to act."""
    from worldlab.roots import root
    terluna = root('terluna')
    path = None if terluna is None else terluna / 'climate' / 'results' / 'gcm' / 'cold_cloud_A28R_301k_s0897.json'
    if path is None or not path.is_file():
        pytest.skip("Terluna's product of the cold cloud's factors is absent")
    product = json.loads(path.read_text())
    layers = sorted(product['layers'], key=lambda row: row['layer'])
    first = product['first_order']
    assert [row['layer'] for row in layers] == [1, 2, 3] and len(first['layers']) == 3
    for row, effect, water, radius in zip(layers, first['layers'], first['water_scale'], first['radius_scale']):
        assert (water, radius) == (row['factors']['water'], row['factors']['radius'])
        assert effect['radius_um'] == row['gcm_radius_um']
        plain = _emissivity(row['gcm_water_g_m2'], row['gcm_radius_um'])
        scaled = _emissivity(row['gcm_water_g_m2'], row['gcm_radius_um'], water, radius)
        assert plain == pytest.approx(effect['emissivity'], abs=1e-9), row['layer']
        assert scaled == pytest.approx(effect['scaled_emissivity'], abs=1e-9), row['layer']
        assert scaled > plain
