"""ΩCOMPLETION measurement profile v0.2 — reference implementation (CB-893).
A small library: a frozen frame (finite hypothesis class, observation map, reference subset), the information
resolution in trits, the outcome class, the reference gain against a law-learning class, a coverage interval with
deduplication, and a structural spectrum of relational tests for 2x2 integer laws. Pure Python, exact arithmetic.
"""
import math, itertools
from fractions import Fraction as Fr

def trits(N, n):
    """information resolution log_3(N/n) of reducing N admissible hypotheses to n (n >= 1)"""
    return math.log(N / n, 3)

class Frame:
    """frozen frame: hypotheses H (hashable), observe(h, i) -> i-th observation, predict(h) -> completion target"""
    def __init__(self, name, H, observe, predict):
        self.name, self.H, self.observe, self.predict = name, list(H), observe, predict
    def fibre(self, obs, within=None):
        pool = self.H if within is None else within
        return [h for h in pool if all(self.observe(h, i) == v for i, v in obs)]
    def outcome(self, F):
        if not F: return 'contradiction'
        return 'unique' if len({self.predict(h) for h in F}) == 1 else 'multiple'
    def profile(self, obs, reference=None):
        pool = self.H if reference is None else [h for h in self.H if reference(h)]
        F = self.fibre(obs, pool)
        return {'hypotheses': len(pool), 'admissible': len(F), 'trits': trits(len(pool), max(len(F), 1)) if F else None,
                'remaining_trits': math.log(len(F), 3) if F else None, 'outcome': self.outcome(F)}
    def observations_needed(self, truth, schedule, reference=None):
        """least number of scheduled observations of the true hypothesis after which the outcome is unique"""
        pool = self.H if reference is None else [h for h in self.H if reference(h)]
        obs = []
        for n, i in enumerate(schedule, 1):
            obs.append((i, self.observe(truth, i)))
            pool = [h for h in pool if self.observe(h, i) == obs[-1][1]]
            if self.outcome(pool) == 'unique': return n, pool
        return None, pool

def coverage(constraints, dedupe=True):
    """constraints: list of (key, status) with status in {'V', 'D', 'U'}; equal keys are one constraint when dedupe"""
    seen = {}
    for key, st in constraints:
        if dedupe and key in seen: continue
        seen[key if dedupe else (key, len(seen))] = st
    n = len(seen)
    if n == 0: return None
    V = sum(1 for s in seen.values() if s == 'V') / n; D = sum(1 for s in seen.values() if s == 'D') / n
    U = 1 - V - D
    return {'interval': (V, V + U), 'contradicted': D, 'tested': V + D, 'n': n}

def v3(n):
    if n == 0: return math.inf
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c

def spectrum(M):
    """structural spectrum of a 2x2 integer law M against the Fibonacci reference: each test verified (V) or contradicted (D)"""
    (a, b), (c, d) = M; tr, det = a + d, a * d - b * c; disc = tr * tr - 4 * det
    def sqfree(n):
        n = abs(n); f = 1; p = 2
        while p * p <= n:
            while n % (p * p) == 0: n //= p * p
            p += 1
        return n
    def order_mod(m):
        X = [[1, 0], [0, 1]]; k = 0
        while True:
            X = [[(X[i][0] * M[0][j] + X[i][1] * M[1][j]) % m for j in range(2)] for i in range(2)]; k += 1
            if X == [[1, 0], [0, 1]] or k > 10 ** 4: return k
    tests = {}
    tests['class of A (trace 1, det -1)'] = 'V' if (tr, det) == (1, -1) else 'D'
    tests['class of a power of A (char poly of A^n)'] = 'V' if any((tr, det) == (fib_l(n), (-1) ** n) for n in range(1, 13)) else 'D'
    tests['field Q(sqrt 5) (discriminant 5 x square)'] = 'V' if disc != 0 and sqfree(disc) == 5 else 'D'
    tests['unit (det +-1)'] = 'V' if det in (1, -1) else 'D'
    tests['3 inert (char poly irreducible mod 3)'] = 'V' if all((x * x - tr * x + det) % 3 for x in range(3)) else 'D'
    tests['3-adic period divides 8 3^(k-1) (k = 2)'] = 'V' if math.gcd(9, det) == 1 and 24 % order_mod(9) == 0 else 'D'
    return tests

def fib_l(n):
    """Lucas number L_n = trace of A^n"""
    a, b = 2, 1
    for _ in range(n): a, b = b, a + b
    return a
