#!/usr/bin/env python3
"""CB-700 (Claude): what does an observer gain by choosing its next reading? Three values over R = Z/3^k, at most one wrong reading.
Read a, b, c and the total t. If t = a + b + c, stop. Otherwise one error has already happened, so every later reading is correct:
use the mismatch s = t - (a + b + c) to find which of the four readings was wrong. Every state and every single error is tried."""
import itertools as it, random


class Run:
    """Answers readings of a fixed state; the reading with number `at` is wrong by `e`."""
    def __init__(s, x, m, at=None, e=0): s.x, s.m, s.at, s.e, s.n = x, m, at, e, 0
    def ask(s, f):
        v = f(s.x) % s.m; v = (v + s.e) % s.m if s.n == s.at else v; s.n += 1; return v


def observer(run, m, linear):
    a, b, c, t = (run.ask(f) for f in (lambda x: x[0], lambda x: x[1], lambda x: x[2], sum)); s = (t-a-b-c) % m
    if s == 0: return (a, b, c)
    cand = [((a+s) % m, b, c), (a, (b+s) % m, c), (a, b, (c+s) % m), (a, b, c)]
    if not linear:                                                 # a question with m free answers: "which candidate are you?"
        return cand[run.ask(lambda x: cand.index(tuple(x)) if tuple(x) in cand else 0)] if m > 3 else observer_rest(run, m, cand, s)
    return observer_rest(run, m, cand, s)


def observer_rest(run, m, cand, s):
    w = (1, 2, 3) if 3*s % m else (1, 2, 0); f = lambda x: sum(i*j for i, j in zip(w, x)); v = run.ask(f); left = [x for x in cand if f(x) % m == v]
    if len(left) == 1: return left[0]
    v = run.ask(lambda x: x[2]); left = [x for x in left if x[2] == v]; assert len(left) == 1; return left[0]


def play(m, linear, states):
    hist = {}; clean = set()
    for x in states:
        r = Run(x, m); assert observer(r, m, linear) == x; clean.add(r.n)
        for at in range(4):
            for e in range(1, m): r = Run(x, m, at, e); assert observer(r, m, linear) == x; hist[r.n] = hist.get(r.n, 0)+1
    tot = sum(hist.values()); return clean, {k: round(v/tot, 4) for k, v in sorted(hist.items())}, sum(k*v for k, v in hist.items())/tot


def greedy(weighted):
    """ChatGPT's CB-699 rule at depth 1: choose the row whose worst answer leaves the fewest candidates. Every record of answers is followed."""
    m = 3; S = list(it.product(range(m), repeat=3)); rows = [w for w in S if any(w) and next(v for v in w if v) == 1]
    size = (lambda C, left: sum(1 + (2*left if e == 0 else 0) for e in C.values())) if weighted else (lambda C, left: len(C))
    clean = []; worst = []
    def go(C, n, errors_made):                                     # C: state -> disagreements so far; errors_made: for the true state
        if len(C) == 1: (clean if C[next(iter(C))] == 0 else worst).append(n); return
        if n == 9: worst.append(99); return
        def after(w, y): return {x: e+(sum(i*j for i, j in zip(w, x)) % m != y) for x, e in C.items() if e+(sum(i*j for i, j in zip(w, x)) % m != y) <= 1}
        w = min(rows, key=lambda w: max(size(after(w, y), 5-n if n < 5 else 0) for y in range(m)))
        for y in range(m):
            D = after(w, y)
            if D: go(D, n+1, None)
    go({x: 0 for x in S}, 0, None); return sorted(set(clean)), sorted(set(worst))


if __name__ == "__main__":
    rng = random.Random(699)
    for k in (1, 2, 3):
        m = 3**k; S = list(it.product(range(m), repeat=3)) if k < 3 else [tuple(rng.randrange(m) for _ in range(3)) for _ in range(3000)]
        for linear in (True, False):
            c, h, mean = play(m, linear, S); print(f"modulo {m}, {'linear' if linear else 'free  '} readings, {len(S)} states: without error {sorted(c)}; with one error, share by number of readings {h}, mean {mean:.3f}")
    print("counting bound, readings needed for any observer, fixed or choosing:", {3**k: next(n for n in range(3, 9) if 27**k*(1+n*(3**k-1)) <= 3**(k*n)) for k in range(1, 7)})
    for k in (1, 2):                                               # two wrong readings among the first four
        m = 3**k; pas = sum(1 for i, j in it.combinations(range(4), 2) for e in range(1, m) for f in range(1, m) if (sum((-1 if p < 3 else 1)*v for p, v in ((i, e), (j, f)))) % m == 0)
        print(f"modulo {m}: two errors in the four readings pass unnoticed in {pas} of {6*(m-1)**2} cases = {pas/(6*(m-1)**2):.4f}")
    six = [[1, 1, 0], [0, 1, 1], [1, 0, 1], [1, 2, 1], [2, 1, 1], [1, 1, 2]]
    for m in (3, 9): assert min(sum(sum(g[j]*x[j] for j in range(3)) % m != 0 for g in six) for x in it.product(range(m), repeat=3) if any(x)) == 3
    print("six fixed readings of CB-697: distance 3, so used for detection only they notice every pair of errors")
    cl = lambda n: next(r for r in range(20) if 3**r >= n); ham = lambda N: next(N+r for r in range(1, 20) if (3**r-1)//2 >= N+r)
    print("N values: choosing, no error / choosing, worst / fixed linear:", {N: (N+1, N+1+cl(N+1), ham(N)) for N in (1, 3, 9, 27, 81)})
    print("rule of ChatGPT's CB-699, modulo 3: lengths without error / with one error:", greedy(False), "| same rule counting the errors still possible:", greedy(True))
