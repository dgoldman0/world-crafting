"""Regenerate basin geometry from lab terrain and a specified climate frame and mask."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from worldlab import geography, seas
from worldlab.roots import root
from worldlab.spec import Library


def generate(frame, mask, destination):
    library = Library()
    world = library.world('moon')
    scenario = library.scenario('moon/open-moon')
    heights = geography.heights(world, library, store=root('store'))
    flooded = geography.water(world, scenario, heights, library, store=root('store'))
    depth = np.maximum(flooded.level_m - heights.height_m, 0.)
    lake = flooded.lake_level_m - heights.height_m.flat[flooded.lake_cell]
    if lake.min() < -.001:
        raise ValueError('lake level more than a millimetre below bed')
    depth.flat[flooded.lake_cell] = np.maximum(lake, 0.)

    rotation = np.array(json.loads(frame.read_text())['elastic_frame']['rotation_today_to_turned'])
    land = np.loadtxt(mask, skiprows=1).reshape(32, 64)
    if not np.isin(land, [0., 1.]).all():
        raise ValueError('expected a binary atmosphere mask')
    grid = seas.project(depth, flooded.sea, rotation, land == 0.)
    identities = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (frame, mask)}
    record = dict(heights=heights.record, water=flooded.record, inputs=identities,
                  negative_lakes=int((lake < 0).sum()), minimum_lake_m=float(lake.min()),
                  water_cells=int((land == 0.).sum()), components=int(grid['basin'].max()))
    destination.mkdir(parents=True)
    np.savez(destination/'map.npz', **grid)
    (destination/'geometry.json').write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frame', type=Path)
    parser.add_argument('mask', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    generate(args.frame, args.mask, args.destination)
