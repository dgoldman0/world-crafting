"""Rings flown and measured by compiled code, on the processor's threads or on the graphics processor.

`Flights` gives the answers of array_dynamics.carry, fly and measure, which stay the reference. One Fortran
file, array_flights.F90, serves both devices in both precisions. The processor's version takes gfortran, and the
graphics processor's AMD's Fortran compiler, amdflang. Where the installed ROCm lacks the compiler's library for the
graphics processor (libompdevice.a), the root `gpu-library` names the folder that holds it (lab/local.example.toml).

A build is made at the first call and kept in build/, under a name made from the source, the compiler and its flags.
"""
from __future__ import annotations

from dataclasses import dataclass
import ctypes
from functools import lru_cache
import hashlib
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile

import numpy as np

from .array_dynamics import DAY, fits
from .array_film import GRID
from .array_roll import NIGHT_BACK_FADE
from .roots import root
from .spec import LAB

SOURCE = Path(__file__).with_suffix('.F90')
LENGTH, TIME = 1e7, 1e4        # the units of the compiled code, in m and s
CHUNK = 1000                   # steps of one launch on the graphics processor, which other work there waits for
READINGS = 9                   # numbers a flight comes down to, as array_flights.F90 has them
BATCH = 40000                  # rings flown together; a year of daily states takes 350 MB in single precision
REALS = {4: np.float32, 8: np.float64}


class CannotFly(RuntimeError):
    """The compiled flights asked for cannot be had."""


class Missing(CannotFly):
    """This machine lacks a compiler, a library or a graphics processor that the flights asked for."""


def _said(*command):
    """What a program prints, or None where the machine lacks it or it fails."""
    path = shutil.which(command[0])
    if path is None:
        return None
    done = subprocess.run([path, *command[1:]], capture_output=True, text=True, timeout=60)
    return done.stdout if done.returncode == 0 else None


def _command(device, real_bytes):
    """The compiler's name and flags for one version of the flights."""
    common = ['-cpp', '-O3', '-fopenmp', '-fPIC', '-shared', f'-DREAL_BYTES={real_bytes}']
    if device == 'cpu':
        return ['gfortran', *common, '-march=native', '-std=f2018']
    compiler = shutil.which('amdflang')
    if compiler is None:
        raise Missing('flights on the graphics processor take amdflang, AMD\'s Fortran compiler')
    found = _said(str(Path(compiler).resolve().with_name('offload-arch'))) or ''
    names = [line.strip() for line in found.splitlines() if line.startswith('gfx')]
    if not names:
        raise Missing('this machine shows no graphics processor of AMD\'s')
    library = root('gpu-library')
    return ['amdflang', *common, '-DON_GPU', f'--offload-arch={names[0]}',
            *(['-Xoffload-linker', f'-L{library}'] if library else [])]


def version(device):
    """The compiler's own words on its version, one line, or None where the machine lacks it."""
    said = _said({'cpu': 'gfortran', 'gpu': 'amdflang'}[device], '--version')
    return said and said.splitlines()[0]


@lru_cache(maxsize=None)
def library(device, real_bytes, folder=LAB.parent/'build'):
    """The compiled flights, built where the folder lacks this source under this compiler, flags and machine."""
    command = _command(device, real_bytes)
    compiler = version(device)
    if compiler is None:
        raise Missing(f'flights on the {device} take {command[0]}')
    made_of = [SOURCE.read_text(), compiler, *command, platform.node()]
    target = Path(folder)/f"array-flights-{hashlib.sha256(chr(0).join(made_of).encode()).hexdigest()[:16]}.so"
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target.parent) as work:
            made = Path(work)/'flights.so'
            done = subprocess.run([*command, str(SOURCE), '-o', str(made)], cwd=work, capture_output=True, text=True,
                                  timeout=600)
            if done.returncode and '-lompdevice' in done.stderr:
                raise Missing('amdflang finds no libompdevice.a, its library for the graphics processor: set gpu-library '
                              'in lab/local.toml to the folder that holds it (lab/README.md, "The graphics processor")')
            if done.returncode:
                raise CannotFly(f'{command[0]} failed on {SOURCE.name}:\n{done.stderr[-3000:]}')
            os.replace(made, target)                   # whole or absent, whoever else builds it
    if device == 'gpu':                                # stop where the graphics processor fails, never fly on without it
        os.environ['OMP_TARGET_OFFLOAD'] = 'MANDATORY'
    loaded = ctypes.CDLL(str(target))
    if loaded.flies_on_gpu() != (device == 'gpu'):
        raise CannotFly(f'the flights built for the {device} run elsewhere')
    call = loaded.fly_rings
    real = np.ctypeslib.ndpointer(REALS[real_bytes], flags='C')
    whole = np.ctypeslib.ndpointer(np.int32, flags='C')
    call.argtypes = [real, *[ctypes.c_int]*13, real, real, real, whole, whole, *[real]*11]
    call.restype = ctypes.c_int
    return call


@dataclass(frozen=True)
class Flights:
    """Where and how rings are flown: on the 'cpu', with so many threads, or the 'gpu', in reals of 8 or 4 bytes."""
    device: str = 'cpu'
    real_bytes: int = 8
    threads: int = 1

    def __post_init__(self):
        if self.device not in ('cpu', 'gpu') or self.real_bytes not in REALS or self.threads < 1:
            raise ValueError("rings fly on the 'cpu' or the 'gpu', in reals of 8 or 4 bytes, with at least one thread")

    def carry(self, sky, rings, q, v, start=0, steps=None, keep=None):
        """As array_dynamics.carry."""
        _, path, _, state = self._run(sky, rings, q, v, keep, start=start, steps=steps)
        place, speed = (state[:, i]+state[:, i+1] for i in (0, 2))
        return path[:, :3]*LENGTH, path[:, 3:]*(LENGTH/TIME), place.T*LENGTH, speed.T*(LENGTH/TIME)

    def fly(self, sky, rings, q, v, keep=None):
        """As array_dynamics.fly."""
        kept, path, _, _ = self._run(sky, rings, q, v, keep)
        return kept, path[:, :3]*LENGTH, path[:, 3:]*(LENGTH/TIME)

    def measure(self, sky, rings, q, v, keep=None):
        """As array_dynamics.measure of the same flight, without its path."""
        node, lean, turning, spiral, e, sideways, loose, astray, leaning = self._run(sky, rings, q, v, keep, read=True)[2]
        return dict(node_m=node*LENGTH, lean_deg=np.degrees(lean), leaning_deg_per_year=365.25*np.degrees(leaning),
                    turning_deg_per_day=np.degrees(turning), spiral_m_per_day=spiral*LENGTH, eccentricity=e,
                    sideways=sideways, loose=loose, loose_sideways=astray, swing=np.hypot(loose, astray))

    def _run(self, sky, rings, q, v, keep, read=False, start=0, steps=None):
        real, count = REALS[self.real_bytes], len(rings.lean)
        if np.shape(q) != (3, count) or np.shape(v) != (3, count):
            raise ValueError('a flight starts from three coordinates and three speeds for every ring')
        flat = lambda x: np.ascontiguousarray(x, real)
        pull = TIME**2/LENGTH**3
        whole, start = (len(sky.times)-1)//2, np.broadcast_to(np.asarray(start, np.int32), count)
        steps = whole-int(start.max()) if steps is None else steps
        if start.min() < 0 or start.max()+steps > whole:
            raise ValueError('a flight stays within its sky')
        keep = keep or max(1, round(DAY/sky.step))
        kept = 2*np.arange(0, steps, keep)
        world = flat([rings.gm*pull, rings.radius/LENGTH, sky.star_radius/LENGTH, sky.pressure*pull, sky.step/TIME,
                      NIGHT_BACK_FADE])
        air = flat(np.stack([sky.star, *(path for _, path in sky.bodies)], 1)/LENGTH)
        pulls = flat([gm*pull for gm, _ in sky.bodies])
        push = flat(rings.push.transpose(0, 2, 1))
        ring = np.stack([rings.loading, rings.side, rings.night, rings.day, rings.back, np.full(count, rings.service),
                         rings.shingle, rings.steeper, rings.more_roll, rings.more_patches], 1)
        none = np.zeros((len(kept), 3))
        toward, along, weight, wave = fits(sky, kept) if read else (none, none, none[:, 0], none[:, :1]+0j)
        parts = lambda z: np.stack([z.real, z.imag], -1)
        sums = [flat(x) for x in (toward, along, sky.star[kept]/LENGTH, weight, parts(wave), parts(wave.mean(0)))]
        q, v = np.asarray(q, float).T/LENGTH, np.asarray(v, float).T*(TIME/LENGTH)
        state = np.stack([q, 0*q, v, 0*v], 1)                         # each with what rounding takes from it on the way
        call = library(self.device, self.real_bytes)
        paths, found, last = [], np.empty((count, READINGS), real), np.empty_like(state)
        for first in range(0, count, BATCH):
            part = slice(first, first+BATCH)
            size = len(ring[part])
            path, own = np.empty((len(kept), 6, size), real), np.full((size, READINGS), np.nan, real)
            there = np.array(state[part], real, order='C')
            whole_numbers = [np.ascontiguousarray(x[part], np.int32) for x in (rings.kind+1, start)]
            if call(world, size, len(push), GRID, len(pulls), whole, steps, keep, len(kept), len(rings.patches),
                    wave.shape[1] if read else 0, int(not read), CHUNK, self.threads, air, pulls, push, *whole_numbers,
                    flat(ring[part]), flat(rings.patches[:, part].transpose(1, 0, 2)), *sums, there, path, own):
                raise ValueError(f'the compiled code has no room for {wave.shape[1]} rates of circling')
            found[part], last[part] = own, there
            if not read:
                paths.append(path)
        return kept, None if read else np.concatenate(paths, 2).astype(float), found.T.astype(float), last
