"""Exact finite-model inference. These records do not test empirical correspondence."""
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


@lru_cache(None)
def _engine():
    path = Path(__file__).resolve().parent / 'engine' / 'pentome' / 'witness.py'
    if not path.is_file():  # Standalone copy without the optional engine
        return None
    spec = spec_from_file_location('pentome_witness', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.execute


_ALL = (1 << 81) - 1


@lru_cache(None)
def _masks(u, c, tick):
    """Bit 9*a+b belongs to the bucket for its true reading at tick."""
    # Scalars commute with A. Each transition FROM c onwards adds one minus.
    scale = pow(u, tick, 9) * (-1 if max(0, tick - c) % 2 else 1)
    # The rows of A^t modulo 9 repeat after 24 steps.
    p, r = 1, 0
    for _ in range(tick % 24):
        p, r = r, (p + r) % 9
    buckets = [0] * 10  # A visible 9, if supplied, never matches.
    for a in range(9):
        for b in range(9):
            buckets[scale * (p*a + r*b) % 9] |= 1 << (9*a + b)
    return tuple(buckets)


def _fits(u, c, readings, errors):
    # feasible[k] contains starts with at most k mismatches so far.
    feasible = [_ALL] * (errors + 1)
    for t, digit in readings:
        match = _masks(u, c, t)[digit]
        for k in range(errors, 0, -1):
            feasible[k] = (feasible[k] & match) | feasible[k-1]
        feasible[0] &= match
        if not feasible[-1]:
            break
    return feasible[-1]


def _check_fixed(U, readings, e, q, count, answer, first):
    """Check the projected answer against the independent fixed-law engine."""
    execute = _engine()
    if execute is None:
        return
    # No single claim for b across laws. Within a law x1=u*b is equivalent.
    if q == 'b' and count:
        groups = [([u], {'value': [1, (u * first) % 9]}) for u in U]
    elif q == 'u' or not count:
        groups = [(U, {'law': first if count else U[0]})]
    else:
        t = int(q[1:]) if q.startswith('x') else 0
        if q == 'c' or t > 10:
            groups = [(U, {'law': U[0]})]  # Count only
        else:
            groups = [(U, {'value': [t, first]})]
    total = 0
    rival = False
    for laws, claim in groups:
        result = execute({'op': 'witness', 'params': {
            'depth': 2, 'laws': laws, 'sensor': 'number', 'readings': readings,
            'errors': e, 'claim': claim}})
        if result['execution'] != 'EXECUTED':
            raise ValueError(result['error'])
        total += result['cases_that_fit']
        rival |= result['verdict'] in ('UNRESOLVED', 'EXCLUDED')
    if total != count:
        raise AssertionError('Fixed-law count discrepancy')
    if count and q != 'c' and (not q.startswith('x') or int(q[1:]) <= 10):
        if rival != (answer == 'OPEN'):
            raise AssertionError('Fixed-law projection discrepancy')


def solve(kind, U, C, e, R, q):
    records = [[[t, int(d)] for t, d in enumerate(row) if d != '.'] for row in R]
    count, first, multiple = 0, None, False
    for u in U:
        for c in C:
            if kind == 'T':
                x, y, z = (_fits(u, c, row, 0) for row in records)
                alive = (x & y) | (x & z) | (y & z)
            else:
                alive = _fits(u, c, records[0], e)
            count += alive.bit_count()
            if not alive or multiple:
                continue
            if q in ('u', 'c'):
                value = u if q == 'u' else c
                if first is None:
                    first = value
                multiple = first != value
            else:
                # For b use tick 1 with unit 1 and no change.
                buckets = (_masks(1, 10, 1) if q == 'b' else
                           _masks(u, c, 0 if q == 'a' else int(q[1:])))
                if first is None:
                    first = next(i for i, mask in enumerate(buckets) if alive & mask)
                multiple = bool(alive & ~buckets[first])
    answer = 'NONE' if not count else 'OPEN' if multiple else str(first)
    if kind == 'D' and U and '9' not in R[0]:
        _check_fixed(list(U), records[0], e, q, count, answer, first)
    return count, answer
