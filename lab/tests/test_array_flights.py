"""Compiled flights held against the NumPy ones they stand for, on the processor and, where the machine has one, on the
graphics processor."""
import numpy as np
import pytest

from worldlab import array_dynamics, array_flights
from worldlab.array_dynamics import DAY, Launch, Rings, Sky, carry, fly, measure
from worldlab.array_film import film, film_push
from worldlab.array_flights import CannotFly, Flights, Missing, library
from worldlab.array_stack import Steer, fly_kinds

GM, BODY = 4902800118000., 1737400.
LIGHT = dict(flux_w_m2=1361., flux_at_m=1.496e11, star_radius_m=6.957e8)
STAR = dict(gm=1.327e20, distance_m=1.496e11, period_s=365.25*DAY)
PLANET = dict(gm=3.986e14, distance_m=3.844e8, period_s=27.32*DAY, phase_deg=40.)
FILMS = [film_push(film(dict(titania_um=t, silica_um=s, coated=True)).patched(.045), 1.08, 1.11)
         for t, s in ((.1, 4.), (1., 10.))]
# How far a year in single precision may lie from double: about five times what it does.
SINGLE = dict(node_m=100., lean_deg=1e-4, leaning_deg_per_year=5e-4, turning_deg_per_day=3e-5, spiral_m_per_day=.6,
              eccentricity=5e-6, sideways=5e-6, loose=2e-5, loose_sideways=1e-5, swing=2e-5)


def ready(device, real_bytes):
    """The flights asked for, or a skip where this machine lacks the compiler or the device."""
    try:
        library(device, real_bytes)
    except Missing as reason:
        pytest.skip(str(reason))
    return Flights(device, real_bytes, threads=2)


def scene(days, step=2700.):
    """Rings of both films and sides, still and rolled either way, some crossing the shadow, their patches switched by the
    quarter and changing on the way, their nights steeper and their trims set."""
    sky = Sky.circles(days, step, star=STAR, bodies=[PLANET], **LIGHT)
    patches = np.random.default_rng(3).uniform(-.8, .8, (7, 6, 4))
    rings = Rings(GM, BODY, FILMS, [.055, .057, .05, .04, .055, .06], [2., -4., 12., -16., 9., 24.], kind=[1, 1, 0, 0, 1, 0],
                  night_deg=[0., 35., 20., 0., 0., 10.], day_deg=[0., 0., 0., 40., 15., 0.],
                  night_back=[0., 0., 0., .08, .03, 0.], shingle_deg=np.linspace(1.2, 1.7, 6),
                  steeper_deg=np.linspace(0., 1.5, 6), patches=patches)
    rings.more_roll, rings.more_patches = np.linspace(-.01, .01, 6), np.linspace(-.2, .2, 6)
    return sky, rings, Launch(np.linspace(1.76e7, 2e7, 6), .045).state(sky, rings)


@pytest.mark.parametrize('device', ['cpu', 'gpu'])
def test_double_precision_agrees_with_numpy_to_rounding(device):
    compiled, (sky, rings, start) = ready(device, 8), scene(40.)
    steps, q, v = fly(sky, rings, *start, keep=7)
    found = compiled.fly(sky, rings, *start, keep=7)
    assert np.array_equal(found[0], steps)
    assert np.abs(found[1]-q).max() < 1e-3 and np.abs(found[2]-v).max() < 1e-7
    own, there = measure(sky, GM, *fly(sky, rings, *start)), compiled.measure(sky, rings, *start)
    assert own.keys() == there.keys()
    for name, value in own.items():
        assert there[name] == pytest.approx(value, rel=1e-8, abs=1e-10), name


@pytest.mark.parametrize('device', ['cpu', 'gpu'])
def test_part_flights_start_where_they_are_told(device):
    compiled, (sky, rings, (q, v)) = ready(device, 8), scene(30.)
    start = np.array([0, 100, 37, 500, 700, 3])
    own, there = (one(sky, rings, q, v, start=start, steps=200, keep=30) for one in (carry, compiled.carry))
    for a, b, most in zip(own, there, (1e-3, 1e-7, 1e-3, 1e-7)):
        assert a.shape == b.shape and np.abs(a-b).max() < most
    whole = compiled.carry(sky, rings, q, v)[2:]
    for first in range(0, 960, 240):                                   # four flights, each on from the last
        *_, q, v = compiled.carry(sky, rings, q, v, start=first, steps=240)
    assert np.abs(q-whole[0]).max() < 1e-3 and np.abs(v-whole[1]).max() < 1e-7
    for one in (carry, compiled.carry):
        with pytest.raises(ValueError, match='within its sky'):
            one(sky, rings, q, v, start=start, steps=300)


@pytest.mark.parametrize('device', ['cpu', 'gpu'])
def test_single_precision_holds_through_a_year(device):
    compiled, exact, (sky, rings, start) = ready(device, 4), ready('cpu', 8), scene(365.)
    own, there = exact.measure(sky, rings, *start), compiled.measure(sky, rings, *start)
    for name, most in SINGLE.items():
        assert np.abs(there[name]-own[name]).max() < most, name


def test_rings_flown_in_batches_fly_as_in_one(monkeypatch):
    compiled, (sky, rings, start) = ready('cpu', 8), scene(10.)
    whole, path = compiled.measure(sky, rings, *start), compiled.fly(sky, rings, *start)
    monkeypatch.setattr(array_flights, 'BATCH', 4)
    parts = compiled.measure(sky, rings, *start)
    assert all(np.array_equal(whole[k], parts[k]) for k in whole)
    assert all(np.array_equal(a, b) for a, b in zip(path, compiled.fly(sky, rings, *start)))


@pytest.mark.parametrize('device', ['cpu', 'gpu'])
def test_a_flight_too_short_to_judge_gives_no_eccentricity(device):
    compiled, (sky, rings, start) = ready(device, 8), scene(3.)
    compiled.measure(sky, rings, *start)                               # leaves its numbers behind in memory
    with np.errstate(all='ignore'):
        own = measure(sky, GM, *fly(sky, rings, *start, keep=10**6))
    there = compiled.measure(sky, rings, *start, keep=10**6)
    for name in own:
        assert there[name] == pytest.approx(own[name], rel=1e-9, abs=1e-12, nan_ok=True), name
    assert np.isnan(there['eccentricity']).all()


def test_every_ring_brings_its_own_start():
    compiled, (sky, rings, (q, v)) = ready('cpu', 8), scene(1.)
    for wrong in ((q[:, :4], v), (q, v[:, :1]), (q.T, v.T)):
        with pytest.raises(ValueError, match='every ring'):
            compiled.fly(sky, rings, *wrong)


def test_flights_for_the_graphics_processor_run_nowhere_else(tmp_path, monkeypatch):
    ready('gpu', 4)
    command = array_flights._command
    monkeypatch.setattr(array_flights, '_command', lambda *a: [x for x in command(*a) if x != '-DON_GPU'])
    with pytest.raises(CannotFly, match='run elsewhere'):
        library.__wrapped__('gpu', 4, tmp_path)


def test_more_rates_than_there_is_room_for_are_refused(monkeypatch):
    compiled, (sky, rings, start) = ready('cpu', 8), scene(10.)
    monkeypatch.setattr(array_dynamics, 'RATES', np.linspace(.01, .05, 129))
    with pytest.raises(ValueError, match='129 rates'):
        compiled.measure(sky, rings, *start)


def test_the_flights_of_a_chart_can_be_compiled():
    sky, _, _ = scene(60., 5400.)
    ask = dict(service_deg=25., shingle_deg=1.5, leans_deg=(6., 14.))
    ready('cpu', 8)
    kinds, steer = [(FILMS[0], .055), (FILMS[1], .057)], Steer(dict(night_deg=35.), dict(day_deg=40., night_back=.08))
    own, there = (fly_kinds(sky, GM, BODY, kinds, steer, (1.8e7, 1.95e7), .045, by=by, **ask)
                  for by in (None, Flights('cpu')))
    assert there == pytest.approx(own, rel=1e-8)


def test_a_build_is_kept_until_its_source_changes(tmp_path, monkeypatch):
    ready('cpu', 8)
    build = library.__wrapped__
    build('cpu', 8, tmp_path)
    first, = tmp_path.iterdir()
    made = first.stat().st_mtime_ns
    build('cpu', 8, tmp_path)
    assert [p.stat().st_mtime_ns for p in tmp_path.iterdir()] == [made]
    changed = tmp_path/'source'/'changed.F90'
    changed.parent.mkdir()
    changed.write_text(array_flights.SOURCE.read_text()+'! another line\n')
    monkeypatch.setattr(array_flights, 'SOURCE', changed)
    build('cpu', 8, tmp_path)
    assert len(list(tmp_path.glob('*.so'))) == 2
    changed.write_text('module array_flights\n')
    with pytest.raises(CannotFly, match='gfortran failed on changed.F90') as broken:
        build('cpu', 8, tmp_path)
    assert not isinstance(broken.value, Missing)                       # else the tests above would skip a broken source
    assert len(list(tmp_path.glob('*.so'))) == 2


def test_what_cannot_fly_says_so(tmp_path, monkeypatch):
    for wrong in (dict(device='npu'), dict(real_bytes=2), dict(threads=0)):
        with pytest.raises(ValueError):
            Flights(**wrong)
    with pytest.raises(ValueError, match='film'):
        Rings(GM, BODY, FILMS, .05, [5., 6.], kind=[0, 2])
    with pytest.raises(ValueError):
        Rings(GM, BODY, FILMS, .05, [5., 6., 7.])                      # two films for three rings, and no word on whose
    assert Rings(GM, BODY, FILMS, .05, [5., 6.]).kind.tolist() == [0, 1]
    with pytest.raises(ValueError, match='quarter'):
        Rings(GM, BODY, FILMS, .05, [5., 6.], patches=np.zeros((3, 2, 2)))
    monkeypatch.setattr(array_flights.shutil, 'which', lambda name: None)
    for device, needs in (('cpu', 'gfortran'), ('gpu', 'amdflang')):
        with pytest.raises(Missing, match=needs):
            library.__wrapped__(device, 8, tmp_path)
