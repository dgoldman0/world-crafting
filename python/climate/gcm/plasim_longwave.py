"""PlaSim's clear-sky longwave off line, for many columns at once, with the terms the lab's patch series adds to it.

`lwr` repeats the arithmetic of the routine of that name in radmod.f90 (ExoPlaSim 3.4.2 under the lab's series, read
in the build of key 61b9513f, lines 2338 to 2681; sha256 3a90be4f...a87f): Sasamori's (1968) broadband absorptivities
of water vapour with the continuum term 1 - exp(-TH2OC u), carbon dioxide with the water overlap of Boer et al.
(1984), ozone, each on the absorber path between two levels scaled by pressure, and each layer's effective emission
between its half levels. Arrays hold the columns first and the levels from the top, as PlaSim's do. The copy holds
the clear sky alone, the pass whose fluxes PlaSim writes as codes 102, 104 and 107.

The switches of the lab's runs enter as follows.

| Switch | Where it enters |
|---|---|
| `NO3` | 0 leaves ozone out; 1 takes `ozone`, mko3's synthetic profile from each column's temperatures, latitude and step; 2, ozone from a file, is refused by `Settings.from_run` |
| `TH2OC` | the continuum's coefficient; at 0 or below, `lwr` leaves the term out, as the routine does |
| `NPBROADEN` | 1 scales the paths with the column's own surface pressure, 0 with 1,011 hPa |
| `IRTOPDAY`, `IRTOPNIGHT` (patch 06) | the downward flux at the top of the air, by day and by night |
| `TPOFMT` | the factor on each layer's own transmissivity in its effective emission |
| `NTWILW` (patch 07) | the curved air's escape, `escape` with the last two rows of `twilight.dat`; under a clear sky each term passes whole, so `NTWLCLEAR` (patch 15) changes nothing here |
| `NGASBANDS` (patch 08) | enters the shortwave routine alone; `lwr` takes nothing from it |
| `NLWCORR` (patch 09) | the correction by height, `escape` with the rows of `lwcorr.dat` that `correction_rows` picks by the land share |
| `NLWCEXP` (patch 27) | the exponent of T / T_ref in the correction by height, an integer from 0 to 4: 4, the default, scales each row with its layer's temperature to the fourth power, and 0 holds the rows fixed; the curved air's escape keeps its fourth power |

`land` is PlaSim's land share `dls`, which landmod.f90 sets to 1 where the mask exceeds 0.5 and to 0 elsewhere, so
sea ice takes the sea's emissivity, 0.98, and the sea's row of the correction.

`Settings.from_run` reads a run folder's namelists and tables, and `clear_sky` returns the net flux as the run's
clear-sky pass forms it. The readers of a run's output are in longwave_state.py, the reference column in
longwave_reference.py and the fit of `lwcorr.dat` in longwave_fit.py.

Brought from Terluna's climate/gcm/plasim_longwave.py at 186b294 (python/provenance.json) and rewritten for the lab
on 2026-12-05 from the copy that the lab's readings of 3 and 5 December checked against two runs
(lab/validation/earth_clear_sky_infrared.json, lunar_longwave_layout.json). Against Terluna's module the copy takes
many columns at once, holds ozone, the top's flux and the pressure switch, and returns fluxes, where Terluna's
returned one column's heating. Terluna's trial exponents on the absorber paths and its second continuum (pexp, texp,
TH2OE), which PlaSim itself lacks, stay in Terluna with its fit of TH2OC, and its `validate`, which read the model's
heating diagnostic from netCDF year files, gives way to the test against the clear-sky codes in longwave_state.py.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

SBK = 5.67e-8                                 # radmod.f90, line 18
ZERO = 1.0e-6                                 # lwr's bound on a transmissivity
EPS_SEA = 0.98                                # lwr's emissivity of sea and sea ice; land's is 1
O3_DENSITY, CO2_DENSITY = 2.14, 1.9635        # kg/m3 at STP (lwr's and mko3's parameters)
CO2_MASS_OVER_AIR = 0.0440098 / 0.0289644     # lwr's zpv2pm
UNBROADENED_PA = 101100.0                     # the surface pressure lwr takes with NPBROADEN 0
SIDEREAL_YEAR_S = 31558149.0                  # PlaSim's own (p_exo.f90), where a planet_namelist states none
# The defaults of radmod's namelist (radmod.f90 and plasimmod.f90), which a run's radmod_namelist overrides.
RADMOD_DEFAULTS = dict(CO2=360.0, TH2OC=0.024, TPOFMT=1.0, NO3=1, NPBROADEN=1, NLWR=1, IRTOPDAY=0.0, IRTOPNIGHT=0.0,
                       NTWILW=0, NTWLCLEAR=0, NGASBANDS=0, NLWCORR=0, NLWCEXP=4, A0O3=0.25, A1O3=0.11, ACO3=0.08,
                       BO3=20000.0, CO3=5000.0, TOFFO3=0.25, O3SCALE=1.0)
SWITCHES = ('NO3', 'NPBROADEN', 'NTWILW', 'NTWLCLEAR', 'NGASBANDS', 'NLWCORR')
FOURTH_POWER = 4                              # the exponent of T / T_ref in twilight_lw, and lw_correction's default
EXPONENTS = (0, 1, 2, 3, 4)                   # the values of NLWCEXP that patch 27 lets a run state


@dataclass(frozen=True)
class OzoneProfile:
    """mko3's parameters (radmod_namelist: A0O3, A1O3, ACO3, BO3, CO3, TOFFO3, O3SCALE): the column's amount in cm
    at STP, a0 + a1 |sin(latitude)| + ac sin(latitude) cos(2 pi (year's share - toff)), laid out in height about b
    with the scale c, m, and multiplied by `scale`."""
    a0: float = 0.25
    a1: float = 0.11
    ac: float = 0.08
    b: float = 20000.0
    c: float = 5000.0
    toff: float = 0.25
    scale: float = 1.0


def layers(half_levels) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """A level set's full levels, its interfaces with the top's 0 first, and its layers' depths in sigma, from the
    half levels as PlaSim states them: the top layer's base first and the ground's 1 last."""
    half = np.asarray(half_levels, float)
    if half.ndim != 1 or half.size < 2 or half[-1] != 1.0 or np.any(np.diff(np.r_[0.0, half]) <= 0.0):
        raise ValueError(f"half levels rise from above 0 to the ground's 1, where these are {half.tolist()}")
    edges = np.r_[0.0, half]
    return 0.5 * (edges[:-1] + edges[1:]), edges, edges[1:] - edges[:-1]


def ozone(t, sin_latitude, step, half_levels, *, gravity: float, gas_constant: float, steps_per_year: int,
          profile: OzoneProfile = OzoneProfile()) -> np.ndarray:
    """mko3's synthetic ozone (NO3 1): each layer's amount in cm at STP, (columns, levels), from the columns'
    temperatures, the sine of their latitude and the model's step count, whose share of `steps_per_year` sets the
    season. The heights of the half levels follow from the temperatures below them, as mko3 sums them."""
    t = np.asarray(t, float)
    _, edges, _ = layers(half_levels)
    n = t.shape[1]
    if edges.size != n + 1:
        raise ValueError(f'the temperatures hold {n} levels, where the half levels bound {edges.size - 1}')
    if steps_per_year < 1:
        raise ValueError(f"mko3 takes the season from the steps of the model's year, where they are {steps_per_year}")
    sin_latitude = np.broadcast_to(np.asarray(sin_latitude, float), t.shape[:1])
    day = (np.asarray(step) % steps_per_year) / float(steps_per_year)
    column = profile.a0 + profile.a1 * np.abs(sin_latitude) \
        + profile.ac * sin_latitude * np.cos(2.0 * np.pi * (day - profile.toff))
    floor = np.exp(-profile.b / profile.c)
    left = column.copy()
    height = np.zeros_like(column)
    amount = np.zeros_like(t)
    for j in range(n - 1, 0, -1):                             # Fortran's jlev = j + 1, from NLEV down to 2
        height = height - t[:, j] * gas_constant / gravity * np.log(edges[j] / edges[j + 1])
        layer = -(column + column * floor) / (1.0 + np.exp((height - profile.b) / profile.c)) + left
        amount[:, j] = layer
        left = left - layer
    amount[:, 0] = left
    return amount * profile.scale


def lwr(t, ts, q, ps, land, half_levels, *, gravity: float, co2_ppmv: float, th2oc: float, ozone_cm=None,
        pressure_broadening: bool = True, top_down=0.0, tpofmt: float = 1.0) -> dict:
    """The clear-sky longwave of lwr for columns: `t` (columns, levels) and specific humidity `q` on the full levels
    from the top, `ts` the surface temperature, `ps` the surface pressure, Pa, `land` the land share, `ozone_cm`
    each layer's ozone in cm at STP (`ozone`), `top_down` the downward flux at the top of the air, W/m2. Returns the
    net flux, positive downward, at each layer's top and at the ground, (columns, levels + 1), with its upward and
    downward parts, the ground's emissivity and the transmissivity from each layer's top to the ground."""
    sigma, edges, dsig = layers(half_levels)
    t, q = np.asarray(t, float), np.asarray(q, float)
    ts, ps, land = (np.asarray(v, float) for v in (ts, ps, land))
    if t.ndim != 2 or sigma.size != t.shape[1] or q.shape != t.shape \
            or not ts.shape == ps.shape == land.shape == t.shape[:1]:
        raise ValueError(f'the columns hold {t.shape} temperatures, {q.shape} humidities and {ts.shape}, {ps.shape} '
                         f'and {land.shape} surface values, where the level set holds {sigma.size} levels')
    ncol, n = t.shape
    o3_cm = np.zeros_like(t) if ozone_cm is None else np.asarray(ozone_cm, float)
    # a) absorber amounts of each layer, scaled by pressure: water in g/cm2, ozone and CO2 in cm at STP
    ps2 = ps * ps if pressure_broadening else np.full(ncol, UNBROADENED_PA ** 2)
    zsfac = (sigma * dsig / gravity / 100000.0)[None, :] * ps2[:, None]
    zq = 0.1 * zsfac * q
    # zfo3 * zsfac * dqo3, with dqo3 = amount * ga / (zfo3 * dsigma * ps) as mko3 forms it
    zqo3 = o3_cm * sigma[None, :] * (ps2 / ps)[:, None] / 100000.0
    zqco2 = (100.0 / CO2_DENSITY) * CO2_MASS_OVER_AIR * 1.0e-6 * zsfac * co2_ppmv
    # b) sigma T^4 on the full levels (0 to n - 1) and the surface (n), and on the half level above each
    st4 = SBK * np.concatenate([t, ts[:, None]], axis=1) ** 4
    st4h = np.empty_like(st4)
    st4h[:, 0] = st4[:, 0] - (st4[:, 0] - st4[:, 1]) * sigma[0] / (sigma[0] - sigma[1])
    for j in range(1, n):                                     # Fortran's jlev = j + 1, jlem = j
        st4h[:, j] = (st4[:, j] * (sigma[j - 1] - edges[j]) + st4[:, j - 1] * (edges[j] - sigma[j])) \
            / (sigma[j - 1] - sigma[j])
    monotone = (st4[:, n - 1] - st4h[:, n - 1]) * (st4[:, n - 1] - st4[:, n]) > 0.0
    st4h[:, n] = np.where(monotone, st4[:, n], st4[:, n - 1] + (st4[:, n - 1] - st4[:, n - 2]) * (1.0 - sigma[n - 1])
                          / (sigma[n - 1] - sigma[n - 2]))
    zao30 = 0.209 * 7.0e-5 ** 0.436
    zco20 = 0.0676 * 0.01022 ** 0.421
    zh2o0a = 0.846 * 3.59e-5 ** 0.243
    zh2o0 = 0.832 * 0.0286 ** 0.26
    zao3c = 0.209 * (0.01 + 7.0e-5) ** 0.436 - zao30 - 0.0212 * np.log10(0.01)
    zaco2c = 0.0676 * 1.01022 ** 0.421 - zco20
    zah2oc = 0.846 * (0.01 + 3.59e-5) ** 0.243 - zh2o0a - 0.24 * np.log10(0.02)
    zth2oc = 1.0 - (0.832 * (2.0 + 0.0286) ** 0.26 - zh2o0) + 0.1196 * np.log(2.0 - 0.6931)

    def clear(wv, o3, co2):
        with np.errstate(invalid='ignore', divide='ignore'):
            ah2o = np.where(wv <= 0.01, 0.846 * (wv + 3.59e-5) ** 0.243 - zh2o0a, 0.24 * np.log10(wv + 0.01) + zah2oc)
            if th2oc > 0.0:
                ah2o = np.minimum(ah2o + (1.0 - np.exp(-th2oc * wv)), 1.0)
            aco2 = np.where(co2 <= 1.0, 0.0676 * (co2 + 0.01022) ** 0.421 - zco20,
                            0.0546 * np.log10(np.maximum(co2, 1e-30)) + zaco2c)
            th2o = np.where(wv <= 2.0, 1.0 - (0.832 * (wv + 0.0286) ** 0.26 - zh2o0),
                            np.maximum(0.0, zth2oc - 0.1196 * np.log(np.maximum(wv - 0.6931, 1e-30))))
            ao3 = np.where(o3 <= 0.01, 0.209 * (o3 + 7.0e-5) ** 0.436 - zao30,
                           0.0212 * np.log10(np.maximum(o3, 1e-30)) + zao3c)
        return np.minimum(1.0 - ZERO, np.maximum(ZERO, 1.0 - ah2o - ao3 - aco2 * th2o))

    eps = land + EPS_SEA * (1.0 - land)
    zbd = np.zeros((ncol, n + 1))                             # 0 the space above, 1 to n the layers
    zbd[:, 0] = top_down
    zbu = np.zeros((ncol, n + 2))                             # 1 to n the layers, n + 1 the surface
    zbu[:, n + 1] = eps * st4[:, n]
    dftu = np.zeros((ncol, n + 1))                            # 0 to n - 1 the layers' tops, n the ground
    dftd = np.zeros((ncol, n + 1))
    tausf = np.zeros((ncol, n))
    for jl in range(n):                                       # Fortran's jlev = jl + 1
        tau = np.zeros((ncol, n))
        wv, o3, co2 = np.zeros(ncol), np.zeros(ncol), np.zeros(ncol)
        for j2 in range(jl, n):
            wv, o3, co2 = wv + zq[:, j2], o3 + zqo3[:, j2], co2 + zqco2[:, j2]
            tau[:, j2] = clear(wv, o3, co2)
        if jl == 0:
            tau0 = np.full(ncol, 1.0 - ZERO)
            for j2 in range(n):
                tau0 = np.minimum(1.0 - ZERO, np.maximum(ZERO, tau[:, j2] / tau0 * tpofmt))
                full, above, below = st4[:, j2], st4h[:, j2], st4h[:, j2 + 1]
                extreme = (full - above) * (full - below) > 0.0
                with np.errstate(invalid='ignore', divide='ignore'):
                    sloped = (below - tau0 * above) / (1.0 - tau0) - (above - below) / np.log(tau0)
                zbd[:, j2 + 1] = np.where(extreme, 0.5 * full + 0.25 * (above + below), sloped)
                zbu[:, j2 + 1] = np.where(extreme, zbd[:, j2 + 1], above + below - zbd[:, j2 + 1])
                tau0 = tau[:, j2]
        dftu[:, jl] -= zbu[:, jl + 1]
        dftd[:, jl] += zbd[:, jl]
        zbdl = zbd[:, jl] - zbd[:, jl + 1]
        for j2 in range(jl, n):
            dftu[:, jl] -= (zbu[:, j2 + 2] - zbu[:, j2 + 1]) * tau[:, j2]
            dftd[:, j2 + 1] += zbdl * tau[:, j2]
        tausf[:, jl] = tau[:, n - 1]
    dftu[:, n] -= zbu[:, n + 1]
    dftd[:, n] += zbd[:, n]
    # the surface's reflected share joins the upward flux at each layer's top and stays out of the ground's own
    # net flux (defect log A16)
    reflected = (1.0 - eps) * dftd[:, n]
    dftu[:, :n] -= tausf * reflected[:, None]
    return dict(net=dftu + dftd, up=dftu, down=dftd, emissivity=eps, to_ground=tausf)


def exponent_of(value) -> int:
    """An exponent of T / T_ref as patch 27 reads NLWCEXP, an integer from 0 to 4; anything else is refused."""
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, np.integer)) or int(value) not in EXPONENTS:
        raise ValueError(f'the exponent of T / T_ref is an integer from {EXPONENTS[0]} to {EXPONENTS[-1]}, as patch 27 '
                         f'reads NLWCEXP, where it is {value!r}')
    return int(value)


def table_exponent(table: dict, exponent: int | None = None) -> int:
    """The exponent a correction table is applied with: the one stated; else the table's own, which a fit's
    calibration holds as `exponent`; else 4, patch 09's form, as for the three rows of a lwcorr.dat."""
    return exponent_of(table.get('exponent', FOURTH_POWER) if exponent is None else exponent)


def escape(t, ts, coefficient, temperature, exponent: int = FOURTH_POWER) -> np.ndarray:
    """Each layer's and the ground's extra escape to space, W/m2, (columns, levels + 1), the top layer first and the
    ground last: its coefficient times (T / T_ref)^n with the layer's own temperature and the surface's. With the
    exponent n at 4, where none is stated, this is the form twilight_lw holds and lw_correction's default; the
    correction takes the n of NLWCEXP (patch 27), and at 0 each term is its coefficient at every temperature.
    `coefficient` is one row or a row for each column."""
    exponent = exponent_of(exponent)
    temps = np.concatenate([np.asarray(t, float), np.asarray(ts, float)[:, None]], axis=1)
    temperature = np.asarray(temperature, float)
    coefficient = np.asarray(coefficient, float)
    if temperature.shape != temps.shape[1:] or coefficient.shape[-1] != temps.shape[1]:
        raise ValueError(f'an escape holds {temps.shape[1] - 1} layers and the ground, where its rows hold '
                         f'{coefficient.shape[-1]} coefficients and {temperature.size} temperatures')
    return np.broadcast_to(coefficient, temps.shape) * (temps / temperature) ** exponent


def with_escape(net, terms) -> np.ndarray:
    """A net flux (columns, levels + 1; positive downward, the layers' tops from the top, the ground last) with an
    escape taken from it as twilight_lw and lw_correction take it: the ground's term leaves the net flux at the
    ground, and each layer's joins the sum on the way up and leaves the net flux at that layer's top."""
    terms = np.asarray(terms, float)
    return np.asarray(net, float) - np.cumsum(terms[:, ::-1], axis=1)[:, ::-1]


def correction_rows(land, table: dict) -> np.ndarray:
    """The correction's coefficients for each column, (columns, levels + 1), as lw_correction mixes the two rows by
    the land share: the land's row where it is 1 and the sea's where it is 0, sea ice included."""
    land = np.asarray(land, float)[:, None]
    return land * np.asarray(table['land'], float)[None, :] + (1.0 - land) * np.asarray(table['sea'], float)[None, :]


def namelist(path) -> dict:
    """A namelist file's entries, names in capitals, values as the text states them."""
    out = {}
    for line in Path(path).read_text().splitlines():
        if '=' in line:
            name, value = line.split('=', 1)
            out[name.strip().upper()] = value.strip().rstrip(',').strip()
    return out


def table_rows(path, count: int, width: int) -> list[np.ndarray]:
    """The last `count` rows of numbers of a table file, each of `width` values: twilight.dat's two escape rows,
    lwcorr.dat's three."""
    lines = [line for line in Path(path).read_text().split('\n') if line.strip()]
    rows = [np.array(line.split(), float) for line in lines[-count:]]
    if len(rows) != count or any(row.size != width for row in rows):
        raise ValueError(f'{path}: its last {count} rows hold {[row.size for row in rows]} values, where the layers '
                         f'and the ground take {width} a row')
    return rows


@dataclass(frozen=True)
class Settings:
    """What the copy takes from a run: the planet's gravity and gas constant, the gases, the switches of the table
    above, the steps of the model's year, the two tables' rows where the run reads them, and the exponent under
    which the run applies the correction's rows."""
    gravity: float
    gas_constant: float
    co2_ppmv: float
    th2oc: float
    ozone: bool = False
    ozone_profile: OzoneProfile = OzoneProfile()
    pressure_broadening: bool = True
    top_day: float = 0.0
    top_night: float = 0.0
    tpofmt: float = 1.0
    steps_per_year: int = 0
    curved_air: dict | None = None            # twilight.dat's escape: {'w_m2': row, 'temperature_k': row}
    correction: dict | None = None            # lwcorr.dat: {'land': row, 'sea': row, 'temperature_k': row}
    correction_exponent: int = FOURTH_POWER   # NLWCEXP: the exponent of T / T_ref in the correction's terms
    switches: dict = field(default_factory=dict)

    @classmethod
    def from_run(cls, folder, levels: int) -> 'Settings':
        """From a run folder's planet_namelist, radmod_namelist and plasim_namelist, with twilight.dat where NTWILW
        is 1 and lwcorr.dat where NLWCORR is 1, for a model of `levels` levels. NLWCEXP is 4 where the folder states
        none, and a value that patch 27 would stop the run on is refused."""
        folder = Path(folder)
        planet, plasim = namelist(folder / 'planet_namelist'), namelist(folder / 'plasim_namelist')
        rad = {**RADMOD_DEFAULTS, **namelist(folder / 'radmod_namelist')}
        for name in ('GA', 'GASCON'):
            if name not in planet:
                raise ValueError(f'{folder}: planet_namelist states no {name}, which the copy takes from the run')
        number = lambda name: float(str(rad[name]).lower().replace('d', 'e'))                # noqa: E731
        switch = lambda name: int(number(name))                                               # noqa: E731
        if switch('NLWR') != 1:
            raise ValueError(f'{folder}: NLWR is {rad["NLWR"]}, so the run computes no longwave for the copy to repeat')
        if switch('NO3') not in (0, 1):
            raise ValueError(f"{folder}: NO3 is {rad['NO3']}; the copy holds a run without ozone (0) or with mko3's "
                             'own profile (1), and ozone read from a file stays outside it')
        mpstep = float(plasim.get('MPSTEP', 0.0))
        if not mpstep > 0.0:
            raise ValueError(f'{folder}: plasim_namelist states no MPSTEP, from which the steps of a year follow')
        year_s = float(planet.get('SIDEREAL_YEAR', SIDEREAL_YEAR_S))
        try:
            exponent = exponent_of(int(str(rad['NLWCEXP'])))
        except ValueError:
            raise ValueError(f'{folder}: NLWCEXP is {rad["NLWCEXP"]}, where patch 27 reads an integer from '
                             f'{EXPONENTS[0]} to {EXPONENTS[-1]}') from None
        curved = correction = None
        if switch('NTWILW') == 1:
            w, temp = table_rows(folder / 'twilight.dat', 2, levels + 1)
            curved = dict(w_m2=w, temperature_k=temp)
        if switch('NLWCORR') == 1:
            land, sea, temp = table_rows(folder / 'lwcorr.dat', 3, levels + 1)
            correction = dict(land=land, sea=sea, temperature_k=temp)
        return cls(gravity=float(planet['GA']), gas_constant=float(planet['GASCON']), co2_ppmv=number('CO2'),
                   th2oc=number('TH2OC'), ozone=switch('NO3') == 1,
                   ozone_profile=OzoneProfile(a0=number('A0O3'), a1=number('A1O3'), ac=number('ACO3'),
                                              b=number('BO3'), c=number('CO3'), toff=number('TOFFO3'),
                                              scale=number('O3SCALE')),
                   pressure_broadening=switch('NPBROADEN') == 1, top_day=number('IRTOPDAY'),
                   top_night=number('IRTOPNIGHT'), tpofmt=number('TPOFMT'),
                   steps_per_year=int(round(year_s / (mpstep * 60.0))), curved_air=curved, correction=correction,
                   correction_exponent=exponent, switches={name: switch(name) for name in SWITCHES})


def clear_sky(state: dict, half_levels, settings: Settings, *, curved_air: bool = True,
              correction: dict | bool | None = True, exponent: int | None = None) -> dict:
    """lwr's clear-sky pass on a state (longwave_state.py: `t`, `ts`, `q`, `ps`, `land`, with `sin_latitude` and
    `step` where the run holds ozone and `sun_up` where it takes a flux at the top): the routine's own fluxes as
    `plain`, and `net` with the curved air's escape and the correction as the run adds them. `correction` True
    takes the run's own table, a table takes that one, and None or False leaves the correction out; `curved_air`
    False leaves the curved air's escape out. The correction's rows scale as (T / T_ref)^n: the run's own table
    with the run's exponent (`settings.correction_exponent`), a table given in its place with its own where it
    states one and with 4 otherwise (`table_exponent`), and either with `exponent` where one is stated."""
    t, ts = np.asarray(state['t'], float), np.asarray(state['ts'], float)
    o3 = None
    if settings.ozone:
        o3 = ozone(t, state['sin_latitude'], state['step'], half_levels, gravity=settings.gravity,
                   gas_constant=settings.gas_constant, steps_per_year=settings.steps_per_year,
                   profile=settings.ozone_profile)
    top = 0.0
    if settings.top_day != 0.0 or settings.top_night != 0.0:
        top = np.where(np.asarray(state['sun_up'], bool), settings.top_day, settings.top_night)
    out = lwr(t, ts, state['q'], state['ps'], state['land'], half_levels, gravity=settings.gravity,
              co2_ppmv=settings.co2_ppmv, th2oc=settings.th2oc, ozone_cm=o3,
              pressure_broadening=settings.pressure_broadening, top_down=top, tpofmt=settings.tpofmt)
    net = out['net']
    if curved_air and settings.curved_air is not None:
        net = with_escape(net, escape(t, ts, settings.curved_air['w_m2'], settings.curved_air['temperature_k']))
    table = settings.correction if correction is True else (correction or None)
    if table is not None:
        if exponent is None and correction is True:
            exponent = settings.correction_exponent
        net = with_escape(net, escape(t, ts, correction_rows(state['land'], table), table['temperature_k'],
                                      table_exponent(table, exponent)))
    return dict(plain=out['net'], net=net, down=out['down'], up=out['up'], emissivity=out['emissivity'],
                ozone_cm=o3)
