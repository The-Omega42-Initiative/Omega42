"""resonance.py -- the resonant families of the four target systems, as closed forms (theorems in the write-up)."""
from math import ceil

def cdiv(a, b): return -(-a // b)

class Fam:
    def __init__(s, p, L, orbit, count, persist, leave_fn):
        s.p, s.L, s.orbit, s._count, s._persist, s._leave = p, L, orbit, count, persist, leave_fn
    def in_family(s, x, k):
        return any((x[0] - o[0]) % s.p == 0 and (x[1] - o[1]) % s.p == 0 for o in s.orbit)
    def count(s, k): return s._count(k)
    def leave(s, k): return s._leave(k)

# A: p = 3, beta = 2: one-dimensional resonance of the 2-cycle {(0,-2), (-2,0)}, monodromy -I + N exactly
def famA():
    e = lambda k: k - cdiv(k, 3)
    c4 = lambda k: (3 ** e(k) - 1) // 2
    leave = lambda k: [(12, 3 * c4(k) - (c4(k + 1) - 1) // 3)]
    return Fam(3, 4, [(0, -2), (-2, 0)], c4, None, leave)

# C: p = 5, beta = 1 (Sigma): order-6 resonance at the 2-cycle {(0,-1), (-1,0)}, inert prime
def famC():
    m = lambda k: max(1, cdiv(k, 3))
    c12 = lambda k: (5 ** (2 * (k - m(k))) - 1) // 6
    i12 = lambda k: (5 ** (2 * (k - m(k + 1))) - 1) // 6
    leave = lambda k: [(60, 5 * (c12(k) - i12(k)))]
    return Fam(5, 12, [(0, -1), (-1, 0)], c12, i12, leave)

# D: p = 7, beta = 1 (Sigma): order-6 resonance at the 2-cycle, split prime; resonant Newton polygon
def nD(k, thr):
    p = 7; tot = 0
    for a in range(1, k + 1):
        for b in range(1, k + 1):
            na = (p - 1) * p ** (k - a - 1) if a < k else 1
            nb = (p - 1) * p ** (k - b - 1) if b < k else 1
            if min(2 * a + b, 5 * b) >= thr and min(a + 2 * b, 5 * a) >= thr: tot += na * nb
    return tot
def famD():
    c12 = lambda k: (nD(k, k) - 1) // 6
    i12 = lambda k: (nD(k, k + 1) - 1) // 6
    leave = lambda k: [(84, 7 * (c12(k) - i12(k)))]
    return Fam(7, 12, [(0, -1), (-1, 0)], c12, i12, leave)
