"""Read the optional ExoPlaSim falling-water streams, one interval at a time.

Profiles run from top to ground (level, latitude, longitude). Water rates
are mm of liquid equivalent per 86,400 s. Each rate is a mean of the model
step fluxes, with the local column mass evaluated before averaging.
"""
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
import struct

import numpy as np

_HEADER = struct.Struct('<8s7id')
_DAY = 86400.


@dataclass
class FallInterval:
    first_step: int
    steps: int
    seconds_per_step: float
    sigma: np.ndarray
    height_m: np.ndarray
    rain_formed: np.ndarray
    snow_formed: np.ndarray
    melted: np.ndarray
    frozen: np.ndarray
    evaporated: np.ndarray
    sublimated: np.ndarray
    rain_out: np.ndarray
    snow_out: np.ndarray
    vanished: np.ndarray
    vanished_step_fraction: np.ndarray

    @property
    def surface(self):
        """Total water crossing the lowest interface, including snow."""
        return self.rain_out[-1] + self.snow_out[-1]

    def residuals(self):
        """Largest absolute water imbalance over the grid in mm per 24 h."""
        def layer(source, change, loss, outgoing):
            balance = source + change - loss - outgoing
            balance[1:] += outgoing[:-1]
            return float(np.abs(balance).max())

        net = self.melted - self.frozen
        combined = (self.rain_formed + self.snow_formed - self.evaporated - self.sublimated).sum(axis=0)
        return dict(liquid=layer(self.rain_formed, net, self.evaporated, self.rain_out),
                    solid=layer(self.snow_formed, -net, self.sublimated, self.snow_out),
                    column=float(np.abs(combined - self.surface).max()))


def _heights(sigma, scale):
    # Hydrostatic thickness between full levels, trapezoidal in log pressure.
    # The integral is linear in scale height, so interval means commute with it.
    z = np.empty_like(scale)
    z[-1] = -scale[-1] * np.log(sigma[-1])
    z[:-1] = .5 * (scale[1:] + scale[:-1]) * np.diff(np.log(sigma))[:, None, None]
    return np.cumsum(z[::-1], axis=0)[::-1]


def _read(stream, size):
    data = stream.read(size)
    if len(data) != size:
        raise ValueError(f'{stream.name}: truncated falling-water stream')
    return data


def intervals(folder, *, expected_steps, atol=1.e-9):
    """Yield checked means from a complete run, including a shorter final block.

    Pass the number of actual precipitation calls. Checking every rank against
    that independent count catches losses of whole blocks. The last dimension
    varies fastest on disk. Each rank owns contiguous rows from north to south.
    The tolerance is absolute, in mm per 24 h, for the double precision build.
    """
    if not isinstance(expected_steps, int) or expected_steps <= 0 or not np.isfinite(atol) or atol < 0:
        raise ValueError('invalid step count or tolerance')
    folder = Path(folder)
    with ExitStack() as stack:
        def stream(i):
            return stack.enter_context((folder/f'fall_{i}.bin').open('rb'))

        first = stream(0)
        header = _HEADER.unpack(_read(first, _HEADER.size))
        magic, nx, ny, nz, nr, rank, period, start, dt = header
        if (magic != b'WCFALL01' or min(nx, ny, nz, nr, period) < 1 or rank != 0 or ny % nr
                or not np.isfinite(dt) or dt <= 0):
            raise ValueError('invalid falling-water header')
        if len(list(folder.glob('fall_*.bin'))) != nr:
            raise ValueError('incomplete or mixed process set')
        sigma = np.frombuffer(_read(first, 8*nz), '<f8')
        if not (0 < sigma[0] and sigma[-1] < 1 and np.all(np.diff(sigma) > 0)):
            raise ValueError('invalid vertical grid')
        ranks = [first]
        for i in range(1, nr):
            f = stream(i)
            if (_HEADER.unpack(_read(f, _HEADER.size)) != (*header[:5], i, period, start, dt)
                    or _read(f, 8*nz) != sigma.tobytes()):
                raise ValueError('inconsistent grids, clocks or rank numbers')
            ranks.append(f)

        rows = ny // nr
        for offset in range(0, expected_steps, period):
            steps = min(period, expected_steps-offset)
            fields = np.empty((9*nz+2, ny, nx))
            for i, f in enumerate(ranks):
                if struct.unpack('<i', _read(f, 4))[0] != steps:
                    raise ValueError('unexpected interval length')
                data = np.frombuffer(_read(f, 8*(9*nz+2)*rows*nx), '<f8')
                fields[:, i*rows:(i+1)*rows] = data.reshape(-1, rows, nx)
            if not np.isfinite(fields).all() or fields.min() < 0:
                raise ValueError('nonfinite or negative falling-water field')
            profiles = fields[:-2].reshape(9, nz, ny, nx)
            if np.any(profiles[-1] <= 0):
                raise ValueError('invalid scale height')
            block = FallInterval(start+offset, steps, dt, sigma, _heights(sigma, profiles[-1]),
                                 *(profiles[:8] * _DAY), fields[-2] * _DAY, fields[-1])
            count = block.vanished_step_fraction * steps
            all_dry = np.rint(count) == steps
            losses = (block.evaporated + block.sublimated).sum(axis=0)
            if (np.any(count > steps) or np.any(abs(count-np.rint(count)) > 1.e-7)
                    or np.any((count == 0) != (block.vanished == 0))
                    or np.any(block.vanished > losses + atol)
                    or np.any(all_dry & ((block.surface > 0) | (abs(block.vanished-losses) > atol)))):
                raise ValueError('invalid mass or counts on steps with zero arrival')
            if max(block.residuals().values()) > atol:
                raise ValueError('falling-water budget out of balance')
            yield block
        if any(f.read(1) for f in ranks):
            raise ValueError('extra falling-water records')
