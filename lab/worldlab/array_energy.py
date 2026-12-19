"""Compare like-for-like fluxes supplied for an orbital array, in W/m².

A row is one boundary, averaging area, interval and energy basis. All its
terms must already be reduced to that basis. The beam is linear in the
declared setting. A different array or setting needs fresh return estimates.
"""
from __future__ import annotations

from decimal import Decimal
import math

REFLECTION = ('redirected_starlight', 'returned_sunlight', 'returned_infrared')
RETURNS = (*REFLECTION, 'glow', 'exhaust')
LIMITS = (*RETURNS, 'reflection', 'beam', 'total')


def fields(obj, required, optional=()):
    if not isinstance(obj, dict):
        raise ValueError('expected an object')
    missing = set(required) - obj.keys()
    extra = obj.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f'missing fields {sorted(missing)}, unknown fields {sorted(extra)}')


def number(x, name, *, positive=False):
    if type(x) not in (int, float) or not math.isfinite(x) or x < 0 or (positive and x == 0):
        raise ValueError(f'{name} must be finite and {"positive" if positive else "nonnegative"}')
    return x


def _flux(x, name):
    # Decimal arithmetic keeps a declared inclusive limit inclusive, e.g. 0.1 + 0.2.
    return Decimal(str(number(x, name)))


def _comparison(known, missing, limit):
    excess = max(known - limit, Decimal(0))
    verdict = 'exceeded' if excess else ('unresolved' if missing else 'pass')
    return dict(status=verdict, limit=float(limit), value=None if missing else float(known),
                minimum=float(known), missing=missing, minimum_excess=float(excess),
                excess=None if missing else float(excess))


def _status(verdicts):
    for state in ('exceeded', 'unresolved', 'pass'):
        if state in verdicts:
            return state
    return 'reference_only'


def _row(row, scale, present, propellant):
    fields(row, ('boundary', 'area', 'interval', 'basis', 'full_beam_w_m2',
                 'returns_w_m2', 'limits_w_m2'))
    labels = {k: row[k] for k in ('boundary', 'area', 'interval', 'basis')}
    if any(not isinstance(x, str) or not x.strip() for x in labels.values()):
        raise ValueError('energy boundary, area, interval and basis need names')
    if row['basis'] not in ('incident', 'deposited'):
        raise ValueError('basis must be incident or deposited')
    full = _flux(row['full_beam_w_m2'], 'full_beam_w_m2')
    supplied, limits = row['returns_w_m2'], row['limits_w_m2']
    fields(supplied, (), RETURNS)
    fields(limits, (), LIMITS)
    terms = {'beam': full * scale}
    for key in RETURNS:
        value = supplied.get(key)
        flux = None if value is None else _flux(value, key)
        if not present or (key == 'exhaust' and not propellant):
            if flux:
                raise ValueError(f'{key} conflicts with array or propulsion settings')
            flux = Decimal(0)
        terms[key] = flux

    def subtotal(key):
        names = {'total': tuple(terms), 'reflection': REFLECTION}.get(key, (key,))
        missing = [k for k in names if terms[k] is None]
        return sum((terms[k] for k in names if terms[k] is not None), Decimal(0)), missing

    known, missing = subtotal('total')
    reflected, unknown = subtotal('reflection')
    checks = {k: _comparison(*subtotal(k), _flux(v, k)) for k, v in limits.items()}
    return dict(**labels, status=_status([v['status'] for v in checks.values()]),
                terms_w_m2={k: None if v is None else float(v) for k, v in terms.items()},
                reflection_w_m2=None if unknown else float(reflected),
                total_w_m2=None if missing else float(known), minimum_total_w_m2=float(known),
                missing=missing, full_beam_w_m2=float(full),
                above_full_beam_w_m2=None if missing else float(max(known-full, Decimal(0))),
                minimum_above_full_beam_w_m2=float(max(known-full, Decimal(0))),
                checks_w_m2=checks)


def check_energy(spec, *, array_present=True):
    """Only declared limits affect the verdict. A missing applicable return is unknown."""
    fields(spec, ('beam_scale', 'uses_propellant', 'budgets'), ('beam_bounds',))
    use = spec['uses_propellant']
    if type(use) is not bool or type(array_present) is not bool or (use and not array_present):
        raise ValueError('inconsistent array and propellant flags')
    scale = _flux(spec['beam_scale'], 'beam_scale')
    if not isinstance(spec['budgets'], list) or not spec['budgets']:
        raise ValueError('at least one energy budget is required')
    rows = [_row(row, scale, array_present, use) for row in spec['budgets']]
    states = [row['status'] for row in rows]
    bounds = spec.get('beam_bounds')
    beam = None
    if 'beam_bounds' in spec:
        if not isinstance(bounds, list) or len(bounds) != 2:
            raise ValueError('beam_bounds needs a lower and upper bound')
        lo, hi = (_flux(x, 'beam_bounds') for x in bounds)
        if lo > hi:
            raise ValueError('reversed beam_bounds')
        violation = max(lo-scale, scale-hi, Decimal(0))
        beam = dict(bounds=bounds, violation=float(violation), status='exceeded' if violation else 'pass')
        states.append(beam['status'])
    return dict(status=_status(states), array_present=array_present, uses_propellant=use,
                beam_scale=float(scale), beam_check=beam, budgets=rows)
