"""Hold the compiled flights of an array against the NumPy ones: how far they part, and how fast they fly.

    PYTHONPATH=lab:python python lab/tools/compare_flights.py --threads 16 --out flights.json

The rings are drawn over the Open Moon design's radii, leans, rolls and patch settings, with both of its films, under
the pinned ephemeris. A few dozen are flown by NumPy too. The thousands of the timed flights are held against the
processor's in double precision, which comes first. Speeds count years of rings flown and measured, by the faster of two
flights, and by NumPy over a tenth of the days. NumPy flies many rings at once far better than few, so every speed
belongs to its number of rings. Speeds mean little while other work uses the same device, so the record says how busy
the graphics processor was before.

A flight's resting eccentricity comes from the best of 105 rates of circling. Where two rates fit a ring equally well,
single precision may pick the neighbour, which moves that ring's eccentricities by a few thousandths at most.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import platform
import time

import numpy as np

from worldlab.array_design import read, sky
from worldlab.array_dynamics import DAY, Launch, Rings, fly, measure
from worldlab.array_flights import Flights, Missing, library, version

DESIGN = Path(__file__).resolve().parents[1]/'arrays/open_moon_design.json'
VERSIONS = [('cpu', 8), ('cpu', 4), ('gpu', 8), ('gpu', 4)]


def scene(case, count, seed=1):
    """Rings with settings drawn over what the design uses."""
    draw = np.random.default_rng(seed)
    kind, lean = draw.integers(0, len(case.tiles), count), draw.uniform(3, 26, count)*draw.choice([-1, 1], count)
    limit, nodes = case.plan['steering_limit'], case.plan['flown_nodes_m']
    return Rings(case.world['gm_m3_s2'], case.world['radius_m'], case.pushes,
                 np.array([t.loading_kg_m2 for t in case.tiles])[kind], lean, kind=kind,
                 service_deg=case.plan['service_deg'], shingle_deg=np.degrees(case.shingle[kind]),
                 day_patches=draw.uniform(-.8, 0, count), night_patches=draw.uniform(0, .8, count),
                 **case.steer.at(draw.uniform(-limit, limit, count))), draw.uniform(nodes[0], nodes[-1], count)


def apart(one, other):
    """How far two sets of measurements part: the middle ring and the worst."""
    off = {k: np.abs(one[k]-other[k]) for k in one}
    return {k: dict(median=float(np.median(x)), largest=float(x.max())) for k, x in off.items()}


def busy():
    """How busy the graphics processors are, percent."""
    return [int(p.read_text()) for p in Path('/sys/class/drm').glob('card*/device/gpu_busy_percent')]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--threads', type=int, default=1, help='threads of the processor')
    p.add_argument('--compared', type=int, default=48, help='rings flown by NumPy too')
    p.add_argument('--timed', type=int, nargs='*', default=[600, 10000, 40000], help='rings of the timed flights')
    p.add_argument('--days', type=float, help='length of the flights; the design\'s year by default')
    p.add_argument('--out', type=Path)
    args = p.parse_args(argv)
    case = read(json.loads(DESIGN.read_text()))
    case.world['sky']['days'] = args.days or case.world['sky']['days']
    air = sky(case.world, case.world['sky']['starts'][0])
    years = float(air.times[-1])/DAY/365.25
    rings, node = scene(case, args.compared)
    start = Launch(node, .045).state(air, rings)
    before = time.perf_counter()
    path = fly(air, rings, *start)
    speed = {str(args.compared): args.compared*years/(time.perf_counter()-before)}
    own = measure(air, rings.gm, *path)
    world = dict(case.world, sky=dict(case.world['sky'], days=case.world['sky']['days']/10))
    short = sky(world, world['sky']['starts'][0])
    for count in args.timed:
        many, far = scene(case, count)
        launch = Launch(far, .045).state(short, many)
        before = time.perf_counter()
        fly(short, many, *launch)
        speed[str(count)] = count*float(short.times[-1])/DAY/365.25/(time.perf_counter()-before)
    report = dict(machine=platform.node(), start=case.world['sky']['starts'][0], days=float(air.times[-1])/DAY,
                  step_s=air.step, threads=args.threads, gpu_busy_percent=busy(),
                  numpy=dict(rings=args.compared, ring_years_per_s=speed), versions=[])
    print('NumPy:', ', '.join(f'{v:,.0f} ring-years/s for {k} rings' for k, v in speed.items()))
    exact = {}
    for device, real_bytes in VERSIONS:
        try:
            library(device, real_bytes)
        except Missing as reason:
            print(f'{device}, {real_bytes} bytes: {reason}')
            continue
        compiled = Flights(device, real_bytes, args.threads)
        found = compiled.measure(air, rings, *start)
        off = np.linalg.norm(compiled.fly(air, rings, *start)[1][-1]-path[1][-1], axis=0)
        row = dict(device=device, real_bytes=real_bytes, compiler=version(device), from_numpy=apart(own, found),
                   place_off_at_the_end_m=dict(median=float(np.median(off)), largest=float(off.max())),
                   from_double={}, ring_years_per_s={})
        for count in args.timed:
            many, far = scene(case, count)
            launch = Launch(far, .045).state(air, many)
            taken = []
            for _ in range(2):
                before = time.perf_counter()
                found = compiled.measure(air, many, *launch)
                taken.append(time.perf_counter()-before)
            row['ring_years_per_s'][str(count)] = count*years/min(taken)
            row['from_double'][str(count)] = apart(exact.setdefault(count, found), found)
        report['versions'].append(row)
        print(f'{device}, {real_bytes} bytes:', ', '.join(f'{v:,.0f} ring-years/s for {k} rings'
                                                          for k, v in row['ring_years_per_s'].items()))
        held = {'NumPy': row['from_numpy'], **{f'double, {k} rings': x for k, x in row['from_double'].items()}}
        for name, off in held.items():
            print(f'    from {name}:', ', '.join(f"{k} {off[k]['median']:.1e} (largest {off[k]['largest']:.1e})" for k in
                                                 ('turning_deg_per_day', 'spiral_m_per_day', 'eccentricity')), flush=True)
    if args.out:
        with args.out.open('x') as out:
            out.write(json.dumps(report, indent=1)+'\n')


if __name__ == '__main__':
    main()
