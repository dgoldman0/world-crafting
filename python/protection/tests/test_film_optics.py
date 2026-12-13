"""The films' own coefficients: read from the ported film products and carried into the flexible optics' faces."""
from dataclasses import fields
import hashlib
import json
from math import cos, radians, sin

import numpy as np
import pytest

from protection.dynamics.flexible_fleet import Body
from protection.dynamics.flexible_optics import MeshTile, photon_forces
from protection.spectra import film_optics as fo

# annulus_film.json's window_stack.bolometric and its 0.1 um titania on 4 um silica, coated, the second the optics
# of Terluna's flexible benchmark (flexible_benchmark.json, fixed_reference.optical_fractions).
WINDOW = (0.046876416694031996, 0.044873004939909034, 0.9082505783660589)
ANNULUS = (0.054211816675733285, 0.030246047547967763, 0.915542135776299)


def test_the_window_stack_is_the_products_row():
    stack = fo.window_stack()
    assert (stack.reflectance, stack.absorptance, stack.transmittance) == WINDOW
    assert stack.pressure_coefficient == pytest.approx(fo.product()['window_stack']['pressure_coefficient'], rel=1e-15)
    assert stack.basis == fo.PRODUCT_BASIS


def test_a_reflecting_dimmer_gives_the_constraints_reviews_drive_and_steering():
    dimmed = fo.with_dimmer(fo.window_stack(), share=fo.TERLUNA_DIMMER_SHARE, form=fo.TERLUNA_REVIEW_DIMMER_FORM)
    taken = 0.05 * WINDOW[2]
    assert round(100 * taken, 2) == 4.54                                   # 4.54% of the sunlight
    assert dimmed.reflectance == pytest.approx(WINDOW[0] + taken, rel=1e-15)
    assert dimmed.absorptance == WINDOW[1]
    assert dimmed.transmittance == pytest.approx(0.95 * WINDOW[2], rel=1e-15)
    # Finding 1: the eccentricity drive goes as 2(R + A), 0.274 against the convention's 0.276, and the side force
    # that steers a plane as 2R, 0.185.
    assert round(2 * (dimmed.reflectance + dimmed.absorptance), 3) == 0.274
    assert round(2 * dimmed.reflectance, 3) == 0.185
    assert round(2 * (1 - 1173.25 / 1361), 3) == 0.276


def test_an_absorbing_dimmer_adds_its_share_to_the_absorptance():
    dimmed = fo.with_dimmer(fo.window_stack(), share=0.05, form='absorbed')
    assert dimmed.reflectance == WINDOW[0]
    assert dimmed.absorptance == pytest.approx(WINDOW[1] + 0.05 * WINDOW[2], rel=1e-15)
    assert dimmed.pressure_coefficient == pytest.approx(2 * WINDOW[0] + WINDOW[1] + 0.05 * WINDOW[2], rel=1e-15)
    for form in fo.DIMMER_FORMS:
        none = fo.with_dimmer(fo.window_stack(), share=0., form=form)
        assert (none.reflectance, none.absorptance, none.transmittance) == WINDOW


def test_the_annulus_row_is_the_benchmarks_and_agrees_with_glow_below_2500_nm():
    film = fo.film(0.1, 4.0, True)
    assert (film.reflectance, film.absorptance, film.transmittance) == ANNULUS
    # glow.json's solar_absorptance.within_0p1_2500_nm, the same film on the same spectrum, 5.5e-7 lower: the
    # product's weighted() stops short of the 2,500 nm sample, which glow's trapezoid includes.
    assert film.absorptance == pytest.approx(0.0302455, abs=1e-6)
    assert fo.film(1.0, 10.0, True) == fo.FilmOptics(*WINDOW, fo.PRODUCT_BASIS,
                                                     'annulus_film.json films: 1.0 um titania, 10.0 um silica, coated')


def test_the_glow_basis_gives_the_constraints_reviews_annulus_figures():
    annulus = fo.glow_film('annulus')
    assert (round(100 * annulus.reflectance, 2), round(100 * annulus.absorptance, 2)) == (5.79, 3.03)
    assert round(2 * annulus.reflectance, 3) == 0.116                    # the review's steering coefficient
    assert round(2 * (annulus.reflectance + annulus.absorptance), 4) == 0.1765   # and its drive
    window = fo.glow_film('window')
    assert window.reflectance - WINDOW[0] == pytest.approx(0.00354, abs=1e-5)
    assert annulus.reflectance - ANNULUS[0] == pytest.approx(0.00368, abs=1e-5)
    assert annulus.transmittance == pytest.approx(1 - 0.0578919 - 0.0303365, rel=1e-15)


def _terluna_glow():
    from worldlab.roots import root
    terluna = root('terluna')
    if terluna is None or not (terluna / fo.GLOW_PATH).is_file():
        pytest.skip("Terluna's checkout is unset (lab/local.example.toml) or lacks glow.json")
    data = (terluna / fo.GLOW_PATH).read_bytes()
    if hashlib.sha256(data).hexdigest() != fo.GLOW_SHA256:
        pytest.skip("Terluna's glow.json differs from the file at 0800daaf that TERLUNA_GLOW_FILMS records")
    return json.loads(data)


def test_the_glow_constants_are_terlunas_record():
    glow = _terluna_glow()
    films = glow['results']['films']
    for ring, values in fo.TERLUNA_GLOW_FILMS.items():
        assert films[ring]['reflectance']['solar_outer'] == values['reflectance']
        assert films[ring]['solar_absorptance']['normal_outer_face'] == values['absorptance']
        assert (films[ring]['titania_um'], films[ring]['silica_um']) == (values['titania_um'], values['silica_um'])
    # The glow read the same film product that this folder holds.
    assert glow['inputs']['protection/spectra/annulus_film.json'] == hashlib.sha256(fo.PRODUCT.read_bytes()).hexdigest()


def _square(tilt_deg):
    """Two triangles of a 2 m square in the x-y plane, turned by the tilt about y."""
    t = radians(tilt_deg)
    turn = np.array([[cos(t), 0., sin(t)], [0., 1., 0.], [-sin(t), 0., cos(t)]])
    vertices = np.array([[-1., -1., 0.], [1., -1., 0.], [1., 1., 0.], [-1., 1., 0.]]) @ turn.T
    return vertices, np.array([[0, 1, 2], [0, 2, 3]])


@pytest.mark.parametrize('optics', [fo.window_stack(), fo.film(0.1, 4.0, True), fo.glow_film('annulus'),
                                    fo.with_dimmer(fo.window_stack(), share=0.05, form='reflected'),
                                    fo.with_dimmer(fo.window_stack(), share=0.05, form='absorbed')],
                         ids=['window', 'annulus', 'annulus_glow', 'window_reflecting_dimmer',
                              'window_absorbing_dimmer'])
def test_the_coefficients_push_the_faces_of_the_flexible_optics(optics):
    pressure, area = 4.54e-6, 4.
    options = optics.body_options()
    assert set(options) <= {f.name for f in fields(Body)}
    vertices, triangles = _square(0.)
    tile = MeshTile(vertices, triangles, options['absorptivity'], options['reflectivity'], optics.transmittance)
    flat = photon_forces([tile], [[0., 0., 1.]], [1.], pressure)['total_force']
    np.testing.assert_allclose(flat, [0., 0., -pressure * area * optics.pressure_coefficient], rtol=1e-14, atol=1e-25)
    # Tilted by 20 degrees, absorbed light pushes along the sunlight and reflected light along the normal: the force
    # across the sunlight is 2R cos^2 sin of the tilt, from the reflected light alone.
    t = radians(20.)
    vertices, triangles = _square(20.)
    tile = MeshTile(vertices, triangles, options['absorptivity'], options['reflectivity'], optics.transmittance)
    tilted = photon_forces([tile], [[0., 0., 1.]], [1.], pressure)['total_force']
    r, a = optics.reflectance, optics.absorptance
    expected = pressure * area * np.array([-2 * r * cos(t) ** 2 * sin(t), 0., -cos(t) * (a + 2 * r * cos(t) ** 2)])
    np.testing.assert_allclose(tilted, expected, rtol=1e-13, atol=1e-25)


def test_the_reader_refuses_what_the_records_lack():
    with pytest.raises(ValueError, match='reflects or absorbs'):
        fo.with_dimmer(fo.window_stack(), share=0.05, form='collected')
    with pytest.raises(ValueError, match='share in'):
        fo.with_dimmer(fo.window_stack(), share=1.5, form='reflected')
    with pytest.raises(ValueError, match='no single film'):
        fo.film(0.1, 3.0, True)
    with pytest.raises(ValueError, match='records the films'):
        fo.glow_film('edge')
    with pytest.raises(ValueError, match='sum to one'):
        fo.FilmOptics(0.1, 0.1, 0.7, 'test', 'test')
    with pytest.raises(ValueError, match=r'in \[0, 1\]'):
        fo.FilmOptics(-0.1, 0.1, 1.0, 'test', 'test')
