"""The state that a run's clear-sky longwave met at one step, read from PlaSim's raw output, and the off-line copy's
test against the run's own clear-sky fluxes.

    from climate.gcm import longwave_state as ls, plasim_longwave as pl
    half = ls.half_levels(run)                                      # the run's level set, in doubles
    settings = pl.Settings.from_run(run, half.size)
    states = ls.snapshot_states(run, settings=settings, start_step=ls.start_step(run / 'plasim_restart'))
    ls.against_the_records(states, half, settings)                  # the copy less codes 104 and 102

What the output holds (outmod.f90, plasim.f90 and radmod.f90 of ExoPlaSim 3.4.2 under the lab's series, read in the
build of key 61b9513f). The clear-sky codes 101 to 107 are single steps: code 104 the net infrared at the top, code
102 at the ground, and code 107 the ground's upward infrared, the emissivity times sigma T^4 plus the ground's terms
of the curved air's escape and of the correction, from which the surface temperature of the step follows: in closed
form where the correction's term scales with T^4, as the curved air's does, and by iteration under another exponent
of the run's (NLWCEXP, patch 27). The
temperature (code 130) and the logarithm of the surface pressure (152) are spectral fields, means over the interval
in the mean output and the step's own in a snapshot. The header's seventh integer is the model's step count less its
count at the segment's start, so a step's own count is the start's plus the header's.

The humidity (code 133) is a held field (defect log A10): PlaSim recomputes it where the model's own step count
divides by NSTPW and writes the same field until the next renewal, and the restart leaves it out. `renewal_age`
gives the steps since the renewal from the start's step count, and two rules follow from it.

- **Snapshots** (`snapshot_states`). A snapshot whose age is 0 holds the humidity of its own step beside the
  temperature, the surface pressure and the clear-sky fluxes of that step, so its state is the one the radiation
  met. The reader takes those snapshots, checks on the file that the field changes there and stays to the next
  snapshot, and refuses a run that offers none. In the Open Moon's hourly rerun 60 of 8,580 snapshots qualify, and
  two steps after a renewal the copy already stands 1.8 W/m2 root mean square from code 104
  (lab/validation/lunar_longwave_layout.json).
- **Records of the mean output** (`record_states`). A record's clear-sky codes belong to its last step, while its
  spectral fields are means: `outaccu` adds each field after a step's physics, `outsp` writes the sums ahead of its
  own step's `outaccu`, and `outreset` follows that step, so a record holds the NSTPW - 1 steps before its header
  step. The state at that step is therefore an estimate: the temperature and the surface pressure are the mean of
  the record and the next, the two intervals about the step, and the humidity is the field renewed nearest the
  step, read from the record after (defect log C30). Where the step lies `a` steps past a renewal, the record after
  holds that renewal's field at NSTPW - 1 - a of its steps and the next renewal's, NSTPW - a steps past the step,
  at its last `a`, while the record itself holds the first of the two at `a` steps alone. The reader takes a record
  where the nearer of the two renewals lies within `within` steps, 1 by default, and refuses a run where none does.
  In the Earth control's runs, whose segments start on a multiple of NSTPW, a renewal falls one step after the
  fluxes and the record after holds its field at each of its 47 steps: the copy returns code 104 within 0.01 W/m2
  in the mean and 1.26 W/m2 root mean square (lab/validation/earth_clear_sky_infrared.json). In the Open Moon's
  runs, whose segments start 4 steps past a multiple of 143, a renewal falls 3 steps before the fluxes and the
  record after holds its field at 139 of its 142 steps: with it the copy returns code 104 within 0.09 W/m2 in the
  mean and 1.3 to 2.6 W/m2 root mean square in the forty years of four runs, where each record's own field, which
  holds that renewal at 3 steps, left 0.60 to 0.70 W/m2 (lab/validation/clear_sky_response.json).

The spectral fields pass to the Gaussian grid through `to_grid`, the lab's synthesis of PlaSim's coefficients as
writesp scales them; the humidity is floored at zero there. The lab's own module, written on 2026-12-05 from the
scripts of the readings behind the two records named above, which read the same fields through ExoPlaSim's pyburn.
"""
from __future__ import annotations

import math
import struct
from pathlib import Path

import numpy as np

from climate.gcm import levels as sets
from climate.gcm import plasim_column as pc
from climate.gcm import plasim_longwave as pl
from climate.gcm.precession import restart_step

TEMPERATURE, HUMIDITY, LOG_PRESSURE = 130, 133, 152            # spectral fields
CLEAR_GROUND, CLEAR_TOP, CLEAR_GROUND_UP = 102, 104, 107        # the clear-sky pass's infrared, positive downward
CLOUD, LAND, SUN, VAPOUR = 162, 172, 318, 230                   # cover by level, the mask, cos(zenith), the column
GRID_CODES = (CLEAR_GROUND, CLEAR_TOP, CLEAR_GROUND_UP, LAND)
SAME_TABLE = 1e-6                                               # the output states its half levels in single precision
SURFACE_STEPS, SURFACE_WITHIN_K = 60, 1e-10                     # the iteration of `surface_temperature`: its most
                                                                # steps, and the change at which it has settled


def start_step(restart) -> int:
    """The model's step count at the start of the segment that read `restart`; a cold start stands at 0 unless its
    namelist states N_START_STEP."""
    return restart_step(restart)


def truncation(count: int) -> int:
    """The triangular truncation whose spectral field holds `count` numbers, (T + 1)(T + 2)."""
    t = int(round((math.sqrt(1.0 + 4.0 * count) - 3.0) / 2.0))
    if (t + 1) * (t + 2) != count or t < 1:
        raise ValueError(f'a spectral field of {count} numbers belongs to no triangular truncation')
    return t


class Synthesis:
    """PlaSim's spectral fields on the Gaussian grid, rows from the north, the first longitude at 0. A raw record
    holds, for each zonal wavenumber m from 0 and each degree n from m, a real and an imaginary part, scaled by
    writesp to ECHAM's convention: the polynomials have a mean square of 1 over the sphere and carry no factor
    (-1)^m, so the first coefficient is the field's global mean."""

    def __init__(self, nlat: int, nlon: int, ntru: int):
        from scipy.special import assoc_legendre_p_all
        if nlat < ntru + 1 or nlon <= 2 * ntru:
            raise ValueError(f'a grid of {nlat} x {nlon} resolves no triangular truncation T{ntru}')
        nodes = np.polynomial.legendre.leggauss(nlat)[0]
        self.mu = np.sort(nodes)[::-1]
        p = np.asarray(assoc_legendre_p_all(ntru, ntru, self.mu, norm=True))[0][:, :ntru + 1, :]     # (n, m, lat)
        sign = np.where(np.arange(ntru + 1) % 2 == 0, 1.0, -1.0)
        self.p = math.sqrt(2.0) * p * sign[None, :, None]
        self.nlat, self.nlon, self.ntru = nlat, nlon, ntru
        self.m, self.n = np.array([(m, n) for m in range(ntru + 1) for n in range(m, ntru + 1)]).T

    def grid(self, field) -> np.ndarray:
        """The field (..., lat, lon) of raw spectral records (..., (T + 1)(T + 2))."""
        field = np.asarray(field, float)
        if field.shape[-1] != 2 * self.m.size:
            raise ValueError(f'a field of T{self.ntru} holds {2 * self.m.size} numbers, where this one holds '
                             f'{field.shape[-1]}')
        z = field[..., 0::2] + 1j * field[..., 1::2]
        fourier = np.zeros(field.shape[:-1] + (self.nlat, self.nlon // 2 + 1), complex)
        for k in range(self.m.size):
            fourier[..., self.m[k]] += z[..., k, None] * self.p[self.n[k], self.m[k]]
        return np.fft.irfft(fourier * self.nlon, n=self.nlon, axis=-1)


def gaussian_weights(nlat: int, nlon: int) -> np.ndarray:
    """The Gaussian grid's area weights, (lat, lon), the northernmost row first, summing to 1."""
    order = np.argsort(-np.polynomial.legendre.leggauss(nlat)[0])
    w = np.polynomial.legendre.leggauss(nlat)[1][order][:, None] * np.ones((1, nlon))
    return w / w.sum()


def renewal_age(header_step, start: int, nstpw: int) -> np.ndarray:
    """The steps since the held humidity's renewal at a header step: the model's own count, the start's plus the
    header's, modulo NSTPW. Where the renewal would lie before the segment's start the age is -1: the restart
    leaves the field out, so the segment's output before its first renewal holds no humidity."""
    if nstpw < 1:
        raise ValueError(f'NSTPW is a count of steps from 1 up, where it is {nstpw}')
    header = np.asarray(header_step)
    age = (start + header) % nstpw
    return np.where(header - age >= 0, age, -1)


def own_step(header_steps, start: int, nstpw: int, within: int = 0) -> np.ndarray:
    """Which snapshots hold a humidity renewed within `within` steps before them, 0 for their own step; a run whose
    snapshots offer none is refused."""
    age = renewal_age(header_steps, start, nstpw)
    keep = (age >= 0) & (age <= within)
    if not keep.any():
        ages = np.unique(age[age >= 0])
        raise ValueError(f'no snapshot holds a humidity renewed within {within} steps of its own step: with the '
                         f"segment starting at step {start} and NSTPW {nstpw} the snapshots' humidity is "
                         f'{ages.min() if ages.size else "never"} to {ages.max() if ages.size else "never"} steps old')
    return keep


def nearest_renewal(header_steps, start: int, nstpw: int, within: int = 1) -> tuple[np.ndarray, np.ndarray]:
    """For each record of the mean output, the renewal of the held humidity nearest its step: where its field
    stands, 1 for the record after, and its distance from the record's step in steps, counted back to the renewal
    before the step (`renewal_age`) or on to the one after it, whichever is less. The record after is the place on
    either side of the step (the module's second rule; defect log C30): a record holds the mean of the NSTPW - 1
    steps before its header step, so the renewal `a` steps before a record's step fills NSTPW - 1 - a steps of the
    record after and `a` steps of the record itself, and the renewal after the step fills the steps of the record
    after that follow it. Records whose nearest renewal lies beyond `within` steps get -1, and a run with none
    inside is refused."""
    header = np.asarray(header_steps)
    before = renewal_age(header, start, nstpw)
    after = nstpw - (start + header) % nstpw
    distance = np.where((before < 0) | (after < before), after, before)
    source = np.where(distance <= within, 1, -1)
    if not (source >= 0).any():
        raise ValueError(f'no record holds a humidity renewed within {within} steps of its step: with the segment '
                         f'starting at step {start} and NSTPW {nstpw} the nearest renewal lies {distance.min()} to '
                         f'{distance.max()} steps away; a rerun with snapshots gives the step\'s own')
    return source, distance


def half_levels(folder, output=None) -> np.ndarray:
    """The run's half levels in the model's doubles: SIGH of its plasim_namelist where it runs on a generated set
    (NEQSIG -1), otherwise the released model's own for the count that its output states. They are checked against
    the table the output opens with."""
    folder = Path(folder)
    raw = pc.iter_records(Path(output) if output else folder / 'plasim_output')
    first, table = next(raw), next(raw)
    written = np.frombuffer(table, '<f4')[:struct.unpack('<8i', first)[6]].astype(float)
    plasim = pl.namelist(folder / 'plasim_namelist')
    if plasim.get('NEQSIG', '0').strip() == '-1':
        half = np.array([float(x) for x in plasim['SIGH'].replace(',', ' ').split()])
    else:
        half = sets.plasim_half(written.size)
    if half.shape != written.shape or np.abs(half - written).max() > SAME_TABLE:
        raise ValueError(f"{folder}: the output's table of half levels differs from the namelist's set: "
                         f'{written.tolist()} against {half.tolist()}')
    return half


def snapshot_layout(path) -> dict:
    """How a snapshot file is laid out: the offset of its first snapshot, the bytes one snapshot holds, the first
    snapshot's header step, the stride between snapshots in steps, and their count. PlaSim writes the same records
    at every snapshot, so each snapshot stands at its own offset."""
    path = Path(path)
    size = path.stat().st_size
    with open(path, 'rb') as f:
        def body():
            head = f.read(4)
            if len(head) < 4:
                return None
            n = struct.unpack('<i', head)[0]
            data = f.read(n)
            f.read(4)
            return data
        first = body()
        if first is None or len(first) != 32 or struct.unpack('<8i', first)[0] != 333:
            raise ValueError(f'{path}: a raw output opens with the header of code 333')
        body()
        offset = f.tell()
        steps, starts = [], []
        while len(steps) < 3:
            at = f.tell()
            head = body()
            if head is None:
                break
            step = struct.unpack('<8i', head)[6]
            if not steps or step != steps[-1]:
                steps.append(step)
                starts.append(at)
            body()
    if len(steps) < 2:
        return dict(offset=offset, block=size - offset, first=steps[0] if steps else None, stride=None, count=len(steps))
    block = starts[1] - starts[0]
    count = (size - offset) / block
    if count != int(count):
        raise ValueError(f'{path}: {size - offset} bytes of snapshots hold no whole number of {block}-byte snapshots')
    return dict(offset=offset, block=block, first=steps[0], stride=steps[1] - steps[0], count=int(count))


def read_snapshots(path, steps, codes, layout: dict | None = None) -> dict:
    """The snapshots at the given header steps, read each at its own offset: for each code its fields as
    plasim_column.read_output gives them, (snapshots, levels, points) or (snapshots, points), with the steps."""
    layout = layout or snapshot_layout(path)
    found = {c: [] for c in codes}
    steps = [int(s) for s in steps]
    with open(path, 'rb') as f:
        for h in steps:
            index = (h - layout['first']) / layout['stride'] if layout['stride'] else 0.0
            if index != int(index) or not 0 <= index < layout['count']:
                raise ValueError(f'{path} holds no snapshot at header step {h}: its snapshots stand at '
                                 f'{layout["first"]} and every {layout["stride"]} steps after, {layout["count"]} of them')
            f.seek(layout['offset'] + int(index) * layout['block'])
            block, at, by_code = f.read(layout['block']), 0, {c: {} for c in codes}
            while at < len(block):
                n = struct.unpack_from('<i', block, at)[0]
                head = struct.unpack('<8i', block[at + 4:at + 4 + n])
                at += n + 8
                m = struct.unpack_from('<i', block, at)[0]
                if head[6] != h:
                    raise ValueError(f'{path}: the snapshot read for step {h} holds a record of step {head[6]}')
                if head[0] in by_code:
                    by_code[head[0]][head[1]] = np.frombuffer(block, '<f4', count=m // 4, offset=at + 4).astype(float)
                at += m + 8
            for c in codes:
                if not by_code[c]:
                    raise ValueError(f'{path}: the snapshot at step {h} holds no record of code {c}')
                levels = sorted(by_code[c])
                field = np.array([by_code[c][lv] for lv in levels])
                found[c].append(field[0] if levels == [0] else field)
    return {c: dict(steps=np.array(steps), field=np.array(found[c])) for c in codes}


def surface_temperature(ground_up, land, settings: pl.Settings) -> np.ndarray:
    """The surface temperature lwr took at a step, from code 107, the ground's upward infrared, negative upward:
    the emissivity times sigma T^4 with, where the run adds them, the ground's term of the curved air's escape, a
    coefficient times (T / T_ref)^4, and of the correction, a coefficient times (T / T_ref)^n. With the run's
    exponent n at 4 the temperature follows in closed form. Under another exponent it solves
    a T^4 + c (T / T_ref)^n = the upward infrared, by iteration from the closed form without the correction's term:
    one step is exact at n = 0, where the term is c at every temperature, and each further step shortens the
    distance by about n/4 of the term's share of the upward infrared."""
    land = np.asarray(land, float)
    per_t4 = (land + pl.EPS_SEA * (1.0 - land)) * pl.SBK
    if settings.curved_air is not None:
        per_t4 = per_t4 + settings.curved_air['w_m2'][-1] / settings.curved_air['temperature_k'][-1] ** 4
    up = np.maximum(-np.asarray(ground_up, float), 0.0)
    if settings.correction is None:
        return (up / per_t4) ** 0.25
    c, n = settings.correction, pl.exponent_of(settings.correction_exponent)
    ground, reference = land * c['land'][-1] + (1.0 - land) * c['sea'][-1], c['temperature_k'][-1]
    if n == pl.FOURTH_POWER:
        per_t4 = per_t4 + ground / reference ** 4
        return (up / per_t4) ** 0.25
    found = (up / per_t4) ** 0.25
    for _ in range(SURFACE_STEPS):
        last, found = found, (np.maximum(up - ground * (found / reference) ** n, 0.0) / per_t4) ** 0.25
        if not np.any(np.abs(found - last) > SURFACE_WITHIN_K):       # a column without a number stays as at 4
            return found
    raise ValueError(f"the surface temperature fails to settle within {SURFACE_STEPS} steps under the correction's "
                     f"ground term of up to {float(np.abs(ground).max()):g} W/m2 at the exponent {n}")


def _grid_sizes(codes: dict) -> tuple[int, int, int]:
    """The grid and the truncation from the fields' sizes: 2 N longitudes on N latitudes, and T from the spectral
    count."""
    points, count = codes[CLEAR_TOP]['field'].shape[-1], codes[TEMPERATURE]['field'].shape[-1]
    nlat = int(round(math.sqrt(points / 2.0)))
    if 2 * nlat * nlat != points:
        raise ValueError(f'a grid field of {points} points is no Gaussian grid of N latitudes and 2 N longitudes')
    return nlat, 2 * nlat, truncation(count)


def _columns(codes: dict, t, q, ps, take, steps, settings: pl.Settings, start: int, extra: dict) -> dict:
    """The states of the records `take` as columns: every grid point of each, by record, then by row from the
    north, then by longitude."""
    nlat, nlon, _ = _grid_sizes(codes)
    count, n = int(np.size(take)), t.shape[1]
    grid = lambda c: codes[c]['field'][take].reshape(count, nlat * nlon)             # noqa: E731
    mask = codes[LAND]['field'][take].reshape(count, nlat * nlon)
    land = (mask > 0.5).astype(float)
    ts = surface_temperature(grid(CLEAR_GROUND_UP), land, settings)
    flat = lambda f: np.moveaxis(f, 1, -1).reshape(-1, n) if f.ndim == 4 else f.reshape(-1)   # noqa: E731
    lat = pc.gaussian_latitudes(nlat)
    row = np.broadcast_to(np.arange(nlat)[None, :, None], (count, nlat, nlon)).reshape(-1)
    out = dict(t=flat(t), q=flat(np.maximum(q, 0.0)), ps=flat(ps), ts=ts.reshape(-1), land=land.reshape(-1),
               row=row, longitude_index=np.broadcast_to(np.arange(nlon)[None, None, :], (count, nlat, nlon)).reshape(-1),
               latitude=lat[row], sin_latitude=np.sin(np.radians(lat[row])),
               header_step=np.repeat(np.asarray(steps), nlat * nlon), step=start + np.repeat(np.asarray(steps), nlat * nlon),
               weight=np.broadcast_to(gaussian_weights(nlat, nlon)[None], (count, nlat, nlon)).reshape(-1),
               clear_top=grid(CLEAR_TOP).reshape(-1), clear_ground=grid(CLEAR_GROUND).reshape(-1),
               grid=(nlat, nlon), records=count)
    if SUN in codes:
        out['sun_up'] = grid(SUN).reshape(-1) > 0.0
    if CLOUD in codes:
        cloud = codes[CLOUD]['field'][take]
        out['cloud_most'] = cloud.max(axis=1).reshape(-1)
    if VAPOUR in codes:
        out['vapour_column'] = grid(VAPOUR).reshape(-1)
    out.update(extra)
    return out


def _wanted(settings: pl.Settings, optional) -> list[int]:
    codes = [TEMPERATURE, HUMIDITY, LOG_PRESSURE, *GRID_CODES]
    if settings.top_day != 0.0 or settings.top_night != 0.0:
        codes.append(SUN)
    return codes + [c for c in optional if c not in codes]


def snapshot_states(folder, *, settings: pl.Settings, start_step: int, steps=None, within: int = 0,
                    snapshot: str = 'plasim_snapshot', optional=(CLOUD, SUN, VAPOUR)) -> dict:
    """The states of a run's snapshots whose humidity belongs to their own step (the module's first rule), as
    columns for plasim_longwave.clear_sky, with the run's clear-sky fluxes of the same step. `steps` narrows the
    choice to header steps among those that qualify. Before any state is read, the first chosen snapshot's humidity
    is set against its neighbours' on the file: it differs from the snapshot before and equals the one after, or
    the start's step count is another than the one given."""
    folder = Path(folder)
    path = folder / snapshot
    nstpw = int(float(pl.namelist(folder / 'plasim_namelist')['NSTPW']))
    layout = snapshot_layout(path)
    if not layout['stride']:
        raise ValueError(f'{path} holds {layout["count"]} snapshot, where the rule sets a snapshot beside its neighbours')
    every = layout['first'] + layout['stride'] * np.arange(layout['count'])
    keep = own_step(every, start_step, nstpw, within)
    chosen = every[keep]
    if steps is not None:
        asked = np.asarray(steps)
        if not np.isin(asked, chosen).all():
            raise ValueError(f'the snapshots at header steps {asked[~np.isin(asked, chosen)].tolist()} hold a humidity '
                             f'older than {within} steps, or lie outside the file')
        chosen = asked
    if within == 0:
        _check_renewal(path, layout, int(chosen[0]), nstpw)
    codes = read_snapshots(path, chosen, _wanted(settings, optional), layout)
    nlat, nlon, ntru = _grid_sizes(codes)
    synth = Synthesis(nlat, nlon, ntru)
    t, q = synth.grid(codes[TEMPERATURE]['field']), synth.grid(codes[HUMIDITY]['field'])
    ps = np.exp(synth.grid(codes[LOG_PRESSURE]['field']))
    return _columns(codes, t, q, ps, np.arange(chosen.size), chosen, settings, start_step,
                    dict(rule='snapshot', humidity_age=renewal_age(chosen, start_step, nstpw).repeat(nlat * nlon),
                         snapshots_in_file=int(layout['count']), stride=int(layout['stride']), nstpw=nstpw))


def _check_renewal(path, layout: dict, step: int, nstpw: int) -> None:
    stride = layout['stride']
    around = [s for s in (step - stride, step, step + stride)
              if layout['first'] <= s <= layout['first'] + stride * (layout['count'] - 1)]
    fields = read_snapshots(path, around, [HUMIDITY], layout)[HUMIDITY]['field']
    at = around.index(step)
    if at > 0 and np.array_equal(fields[at], fields[at - 1]):
        raise ValueError(f'{path}: the humidity at header step {step} equals the snapshot before, where the start\'s '
                         'step count places a renewal there; the segment started at another step than the one given')
    if at + 1 < len(around) and stride < nstpw and not np.array_equal(fields[at], fields[at + 1]):
        raise ValueError(f'{path}: the humidity changes again by header step {step + stride}, {stride} steps after a '
                         f'renewal that NSTPW {nstpw} places {nstpw} steps apart')


def record_states(path, folder, *, settings: pl.Settings, start_step: int, within: int = 1, records=None,
                  optional=(CLOUD, SUN, VAPOUR)) -> dict:
    """The estimated states at the last steps of a mean output's records (the module's second rule), as columns for
    plasim_longwave.clear_sky, with the run's clear-sky fluxes of those steps. Every record but the file's last has
    the next record beside it, whose humidity the state takes; `records` narrows the choice to indices among those
    that qualify. `humidity_distance` gives the steps between each record's step and the renewal taken, and
    `humidity_from_next` is true throughout, kept for the readers of earlier states."""
    folder = Path(folder)
    nstpw = int(float(pl.namelist(folder / 'plasim_namelist')['NSTPW']))
    codes = pc.read_output(path, _wanted(settings, optional))
    steps = codes[CLEAR_TOP]['steps']
    if steps.size < 2:
        raise ValueError(f'{path} holds {steps.size} record, where a state takes a record and the next')
    source, distance = nearest_renewal(steps[:-1], start_step, nstpw, within)
    take = np.nonzero(source >= 0)[0]
    if records is not None:
        asked = np.asarray(records)
        if not np.isin(asked, take).all():
            raise ValueError(f'the records {asked[~np.isin(asked, take)].tolist()} hold no humidity renewed within '
                             f'{within} steps of their step, or have no record after them')
        take = asked
    nlat, nlon, ntru = _grid_sizes(codes)
    synth = Synthesis(nlat, nlon, ntru)
    need = np.unique(np.r_[take, take + 1])
    at = {int(k): i for i, k in enumerate(need)}
    here, after = np.array([at[int(k)] for k in take]), np.array([at[int(k) + 1] for k in take])
    t = synth.grid(codes[TEMPERATURE]['field'][need])
    q = synth.grid(codes[HUMIDITY]['field'][need])
    ps = np.exp(synth.grid(codes[LOG_PRESSURE]['field'][need]))
    return _columns(codes, 0.5 * (t[here] + t[after]), q[after], 0.5 * (ps[here] + ps[after]), take, steps[take],
                    settings, start_step,
                    dict(rule='record', humidity_distance=distance[take].repeat(nlat * nlon),
                         humidity_from_next=(source[take] == 1).repeat(nlat * nlon), record=np.repeat(take, nlat * nlon),
                         records_in_file=int(steps.size), nstpw=nstpw))


def against_the_records(states: dict, half, settings: pl.Settings) -> dict:
    """The copy's test: plasim_longwave.clear_sky on the states, with the run's own additions, less the run's
    clear-sky net infrared at the top (code 104) and at the ground (code 102), W/m2: plain and area-weighted means,
    the root mean square and the largest difference by column, for every column, over land and over sea."""
    net = pl.clear_sky(states, half, settings)['net']
    top, ground = states['clear_top'] - net[:, 0], states['clear_ground'] - net[:, -1]
    out = {}
    for name, sel in (('all', np.ones(top.size, bool)), ('land', states['land'] > 0.5), ('sea', states['land'] <= 0.5)):
        if not sel.any():
            continue
        w = states['weight'][sel] / states['weight'][sel].sum()
        row = dict(columns=int(sel.sum()))
        for where, records, diff in (('top', states['clear_top'], top), ('ground', states['clear_ground'], ground)):
            row[where] = dict(records=float(records[sel].mean()), copy=float((records - diff)[sel].mean()),
                              records_less_copy=float(diff[sel].mean()),
                              records_less_copy_area_weighted=float((diff[sel] * w).sum()),
                              rms=float(np.sqrt((diff[sel] ** 2).mean())), largest=float(np.abs(diff[sel]).max()))
        out[name] = row
    return out
