"""Bounded Fibonacci investigator. Tick j refers to the jth transition's output."""
from itertools import accumulate
from math import prod
from functools import lru_cache
U = (1, 2, 4, 5, 7, 8)

def mul(x, y):
    return x * y % 9

def prefix(law):
    return tuple(accumulate(law, mul))

def invert(p):
    return tuple((b * pow(a, -1, 9) % 9 for a, b in zip((1,) + p, p)))

def native(seed, n):
    a, b = seed
    for j in range(n):
        a, b = (b, (a + b) % 9)
        yield a

def reference(j):
    a, b = (2, 5)
    for phase in range(24):
        val = list(native((a, b), j))[-1]
        if val == 1:
            return (a, b)
        a, b = (b, (a + b) % 9)
    raise ValueError('reference unavailable')

@lru_cache(128)
def ref(j):
    return reference(j)

def pool(seed, readings):
    return [tuple((p for p in U if mul(x, p) == y)) for x, y in zip(native(seed, len(readings)), readings)]

def restricted(n):
    return tuple((prefix(tuple((u if i < c else -u % 9 for i in range(n)))) for c in [n] + list(range(2, n, 2)) for u in U))

@lru_cache(128)
def split(S):
    if len(S) == 1:
        return (0, None)
    choices = []
    for i, col in enumerate(zip(*S)):
        if len(set(col)) < 2:
            continue
        cost = 1 + max((split(tuple((p for p in S if p[i] == v)))[0] for v in sorted(set(col))))
        choices.append((cost, i))
    return min(choices)

def investigate(seed, readings, ask=None, budget=9, scope='units', faults=0):
    if len(seed) != 2 or not readings or scope not in ('switch', 'units') or (not all((type(x) == int and 0 <= x <= 8 for x in [*seed, *readings]))) or (type(budget) != int) or (budget < 0) or (faults not in (0, 1)):
        raise ValueError('invalid input')
    cells = pool(seed, readings)
    n = len(cells)
    log = dict(scope=scope, seed=seed, passive=readings, queries=[], faults=faults)

    def end(status, **extras):
        return dict(log, status=status, **extras)
    if not all(cells):
        return end('inconsistent', tick=cells.index(()) + 1)
    S = tuple((p for p in restricted(n) if all((x in c for x, c in zip(p, cells)))))

    def update():
        layer = 'constant' if any((len(set(invert(p))) == 1 for p in S)) else 'switch' if S else 'other'
        if log.get('layers', [])[-1:] != [layer]:
            log.setdefault('layers', []).append(layer)
    update()
    log.update(switch_fits=len(S), unit_fits=prod(map(len, cells)))
    if scope == 'switch' and (not S):
        return end('outside switch family')
    while True:
        if scope == 'switch':
            if len(S) == 1:
                return end('identified', law=invert(S[0]))
            _, i = split(S)
            pair = (S[0], next(z for z in S if z[i]!=S[0][i]))
        else:
            if all((len(c) == 1 for c in cells)):
                return end('identified', law=invert(tuple((c[0] for c in cells))))
            i = next((i for i, c in enumerate(cells) if len(c) > 1))
            p = tuple((c[0] for c in cells))
            pair = (p, p[:i] + (cells[i][1],) + p[i + 1:])
        rivals = list(map(invert, pair))
        if ask is None:
            return end('passive ambiguity', rivals=rivals, next_tick=i + 1, next_seed=ref(i + 1))
        t = i + 1
        seed2 = ref(t)
        answers = []
        while True:
            if len(log['queries']) >= budget:
                return end('budget exhausted', next_tick=t, next_seed=seed2, **({} if answers else {'rivals': rivals}))
            y = ask(seed2, t)
            if type(y) != int or not 0 <= y < 9:
                raise ValueError('bad response')
            log['queries'].append([t, seed2, y])
            answers.append(y)
            if not faults:
                break
            if len(answers) == 2:
                if answers[0] == answers[1]:
                    break
                faults = 0
        if len(answers) == 3:
            if answers[2] not in answers[:2]:
                return end('inconsistent', tick=t)
        if y not in cells[i]:
            return end('inconsistent', tick=t)
        cells[i] = (y,)
        S = tuple((p for p in S if p[i] == y))
        update()
        if scope == 'switch' and (not S):
            return end('outside switch family')
'Four consecutive canonical starts, same unknown transition schedule.'
from collections import Counter
from functools import lru_cache

@lru_cache(32)
def design(m, n):
    if type(m) != int or m < 3 or n < 1:
        raise ValueError
    v = m
    while v % 3 == 0:
        v //= 3
    if v != 1:
        raise ValueError
    w = [2 % m, 5 % m]
    while len(w) < n + 4:
        w.append(sum(w[-2:]) % m)
    return tuple((tuple((w[i + j] for i in range(4))) for j in range(1, n + 1)))

def recover(rows, m=9):
    if len(rows) != 4 or len(set(map(len, rows))) != 1 or any((type(x) != int or x < 0 or x >= m for row in rows for x in row)):
        raise ValueError('four complete residue records required')
    suspect = set()
    p = 1
    law = []
    for col, c in zip(zip(*rows), design(m, len(rows[0]))):
        votes = [y * pow(a, -1, m) % m for y, a in zip(col, c) if a % 3]
        v, n = Counter(votes).most_common(1)[0]
        if n < 2 or not v % 3:
            return None
        suspect.update((i for i, (y, a) in enumerate(zip(col, c)) if v * a % m != y))
        if len(suspect) > 1:
            return None
        law.append(v * pow(p, -1, m) % m)
        p = v
    return (tuple(law), sorted(suspect))
'Finite, complete, deterministic tables. Each string is one column.'
import sys
from functools import lru_cache

def plan(y, *cols):
    if len(cols) != 5 or not y or any((len(c) != len(y) or not set(c) <= set('012') for c in cols)):
        raise ValueError('expected five full ternary columns')
    names = 'ABCDE'

    def split(S, k):
        return {d: tuple((i for i in S if cols[k][i] == d)) for d in sorted({cols[k][i] for i in S})}

    @lru_cache(None)
    def solve(S, K, budget):
        Y = {y[i] for i in S}
        if len(Y) == 1:
            return next(iter(Y))
        if budget == 0:
            return None
        ok = {}
        for k in K:
            groups = split(S, k)
            if len(groups) < 2:
                continue
            children = {d: solve(g, tuple((t for t in K if t != k)), budget - 1) for d, g in groups.items()}
            if None not in children.values():
                ok[names[k]] = children
        return ok or None
    for limit, label in [(4, 'P'), (5, 'I')]:
        moves = solve(tuple(range(len(y))), tuple(range(limit)), 2)
        if isinstance(moves, str):
            return ('KNOWN', moves)
        if moves:
            return (label, moves)
    return ('N', {})
