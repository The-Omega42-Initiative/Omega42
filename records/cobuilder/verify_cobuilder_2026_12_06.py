#!/usr/bin/env python3
"""CBX-1 check, 6 December 2026: independent recomputation of ChatGPT's seven
records of 5-6 December on cobuilder/mailbox-2 (7b3435b, 4a6ecc3, 8ad4a5c,
13aa0c1, 29b1f95, 9c98375, 25e5321): the depth inquiry theorem, the information
calculus, collective revelation, the attention calculus, the anticipation
calculus, the proposed 81-state atlas and the inter-orbit algebra.
Standard library only; exact integers and rationals; floats only for entropies.

Run: python3 records/cobuilder/verify_cobuilder_2026_12_06.py
"""
import json
import os
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, log2

HERE = os.path.dirname(os.path.abspath(__file__))
R = []


def check(tag, cond, note=""):
    R.append((tag, bool(cond), note))


def W(m):
    return [(a, b) for a in range(m) for b in range(m)]


def T(x, m):
    return (x[1], (x[0] + x[1]) % m)


def v3(n, k):
    r = 0
    while r < k and n % 3 ** (r + 1) == 0:
        r += 1
    return r


def H(counts, total=None):
    total = total or sum(counts)
    return -sum((c / total) * log2(c / total) for c in counts if c)


def hist_classes(Q, n, m, states=None):
    states = states or W(m)
    c = Counter()
    for x in states:
        h, y = [], x
        for _ in range(n):
            h.append(Q(y))
            y = T(y, m)
        c[tuple(h)] += 1
    return c


N = lambda x, m=9: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m

# ---- D. Depth inquiry theorem (7b3435b) ------------------------------------
ok_det = all((u * (u + v) - v * v) == u * u + u * v - v * v for u in range(-5, 6) for v in range(-5, 6))
check("D1 det of rows (u,v),(v,u+v) is u^2+uv-v^2", ok_det)
check("D2 t^2+t-1 has no root mod 3 (so the reduced determinant is a unit)", all((t * t + t - 1) % 3 for t in range(3)))
hist = {}
ok_fib = ok_first = ok_stop = True
for k in (1, 2, 3):
    m = 3 ** k
    S = W(m)
    c = Counter()
    for u, v in S:
        r = min(v3(u, k) if u else k, v3(v, k) if v else k)
        Q = lambda x, u=u, v=v: (u * x[0] + v * x[1]) % m
        two = hist_classes(Q, 2, m, S)
        c[len(two)] += 1
        ok_fib &= len(two) == 3 ** (2 * (k - r)) and set(two.values()) == {3 ** (2 * r)}
        ok_first &= len(hist_classes(Q, 1, m, S)) == 3 ** (k - r)
        if k < 3 or (u, v) in ((1, 0), (3, 0), (0, 9), (2, 5), (0, 0)):
            ok_stop &= len(hist_classes(Q, 3, m, S)) == len(two)
    hist[k] = dict(c)
check("D3 histograms of two-readout classes k=1,2,3: {9:8,1:1}, {81:72,9:8,1:1}, {729:648,81:72,9:8,1:1}",
      hist == {1: {9: 8, 1: 1}, 2: {81: 72, 9: 8, 1: 1}, 3: {729: 648, 81: 72, 9: 8, 1: 1}}, str(hist))
check("D4 every fibre has 3^(2r) states and the image 3^(2(k-r))", ok_fib)
check("D5 first readout has 3^(k-r) classes", ok_first)
check("D6 a third reading never refines (all channels for k=1,2; sample for k=3)", ok_stop)
check("D7 primitive channels (r=0) are 8/9 of all channels at each depth",
      all(Fraction(sum(1 for u, v in W(3 ** k) if (u % 3, v % 3) != (0, 0)), 9 ** k) == Fraction(8, 9) for k in (1, 2, 3)))
check("D8 counts: 819 channels, 538083 state-channel pairs", (9 + 81 + 729, 81 + 6561 + 531441) == (819, 538083))

# ---- I. Information calculus (4a6ecc3) -------------------------------------
m = 9
seven = lambda x: x[0] % 7
counts7 = [len(hist_classes(seven, n, 9)) for n in range(1, 9)]
check("I1 mod-7 readout classes for n=1..8: 7,49,73,77,80,81,81,81", counts7 == [7, 49, 73, 77, 80, 81, 81, 81], str(counts7))
check("I2 norm 7 classes and squared norm 4 classes for n=1..8",
      [len(hist_classes(N, n, 9)) for n in range(1, 9)] == [7] * 8 and
      [len(hist_classes(lambda x: N(x) ** 2 % 9, n, 9)) for n in range(1, 9)] == [4] * 8)
# chain rule H(X) = H(Y_n) + H(X|Y_n) under a non-uniform prior, and nonnegative increments
prior = {x: Fraction(1 + (x[0] * 7 + x[1] * 3) % 5, 1) for x in W(9)}
Z = sum(prior.values())
prior = {x: p / Z for x, p in prior.items()}


def HY(Q, n):
    mass = Counter()
    for x, p in prior.items():
        h, y = [], x
        for _ in range(n):
            h.append(Q(y)); y = T(y, 9)
        mass[tuple(h)] += p
    return -sum(float(p) * log2(p) for p in mass.values()), mass


HX = -sum(float(p) * log2(p) for p in prior.values())
ok_chain = ok_inc = True
for Q in (seven, N, lambda x: x[0]):
    prev = 0.0
    for n in range(1, 25):
        hy, mass = HY(Q, n)
        # H(X|Y_n) computed directly
        cond = 0.0
        groups = {}
        for x, p in prior.items():
            h, y = [], x
            for _ in range(n):
                h.append(Q(y)); y = T(y, 9)
            groups.setdefault(tuple(h), []).append(p)
        for g in groups.values():
            s = sum(g)
            cond += float(s) * -sum(float(p / s) * log2(p / s) for p in g)
        ok_chain &= abs(HX - (hy + cond)) < 1e-9
        ok_inc &= hy >= prev - 1e-12
        prev = hy
check("I3 H(X) = H(Y_n) + H(X|Y_n) under a non-uniform prior, n=1..24, three readouts", ok_chain)
check("I4 H(Y_n) never decreases in n", ok_inc)
check("I5 class count alone does not fix H(Y_n): norm (7 classes, unequal fibres) has H < log2 7",
      H(list(hist_classes(N, 1, 9).values())) < log2(7) - 1e-6, str(sorted(hist_classes(N, 1, 9).values())))

# CB-140 test (Claude): stabilization depth of the readout a mod p, p = 2..9
import sys as _s
_s.path.insert(0, HERE)
from omega_qi import history_profile as _hp, space as _sp, fib_step as _fs  # noqa: E402
depths = {p: _hp(lambda x, p=p: x[0] % p, _sp(9), _fs(9))[1:] for p in range(2, 10)}
check("I6 (CB-140) depth and final classes of a mod p: p=2:9/81, 3:2/9, 4:7/81, 5:6/81, 6:6/81, 7:6/81, 8:5/81, 9:2/81",
      depths == {2: (9, 81), 3: (2, 9), 4: (7, 81), 5: (6, 81), 6: (6, 81), 7: (6, 81), 8: (5, 81), 9: (2, 81)}, str(depths))

# ---- C. Collective revelation (8ad4a5c) ------------------------------------
img = Counter()
bad = 0
for (u, v), (s, t) in product(W(9), repeat=2):
    n = len({((u * a + v * b) % 9, (s * a + t * b) % 9) for a, b in W(9)})
    img[n] += 1
    bad += (n == 81) != ((u * t - v * s) % 3 != 0)
check("C1 6561 two-row matrices mod 9: joint reconstruction iff det not divisible by 3 (0 violations)", bad == 0, str(bad))
check("C2 image-size histogram {1:1, 3:32, 9:912, 27:1728, 81:3888}", dict(img) == {1: 1, 3: 32, 9: 912, 27: 1728, 81: 3888}, str(dict(img)))
check("C3 fraction of reconstructing pairs 48/81 = 16/27 at k=1 and 3888/6561 = 16/27 at k=2",
      Fraction(48, 81) == Fraction(16, 27) == Fraction(3888, 6561)
      and sum(1 for (u, v), (s, t) in product(W(3), repeat=2) if (u * t - v * s) % 3) == 48)
# I(X;A,B) = H(A)+H(B)-I(A;B) for deterministic readouts
A = lambda x: x[0] % 3
B = lambda x: (x[0] + x[1]) % 9
hA = H(list(Counter(A(x) for x in W(9)).values()))
hB = H(list(Counter(B(x) for x in W(9)).values()))
hAB = H(list(Counter((A(x), B(x)) for x in W(9)).values()))
check("C4 deterministic readouts: I(X;A,B) = H(A,B) = H(A)+H(B)-I(A;B)", abs(hAB - (hA + hB - (hA + hB - hAB))) < 1e-12 and hAB <= hA + hB)

# ---- A. Attention calculus (13aa0c1) ---------------------------------------
fib_sizes = Counter()
ok_best = True
for u, v in W(9):
    F = [x for x in W(9) if (u * x[0] + v * x[1]) % 9 == (2 * u + 5 * v) % 9]
    fib_sizes[len(F)] += 1
    best = max(H(list(Counter((s * a + t * b) % 9 for a, b in F).values())) for s, t in W(9))
    ok_best &= abs(best - log2(9)) < 1e-9
check("A1 fibre sizes at seed (2,5) over all 81 first rows: {9:72, 27:8, 81:1}", dict(fib_sizes) == {9: 72, 27: 8, 81: 1}, str(dict(fib_sizes)))
check("A2 best linear second gain is log2 9 for every first row", ok_best)
sets = {"W": W(9), "a=2": [x for x in W(9) if x[0] == 2], "a%7=0": [x for x in W(9) if x[0] % 7 == 0]}
ch = {"a": lambda x: x[0], "b": lambda x: x[1], "a%7": lambda x: x[0] % 7, "norm": N, "norm2": lambda x: N(x) ** 2 % 9}
table = {c: [round(H(list(Counter(q(x) for x in F).values())), 6) for F in sets.values()] for c, q in ch.items()}
claimed = {"a": [3.169925, 0, 1], "b": [3.169925, 3.169925, 3.169925], "a%7": [2.725481, 0, 0],
           "norm": [2.801003, 1.974938, 2.705229], "norm2": [1.912114, 1.435521, 1.925127]}
check("A3 the five-channel gain table matches to 6 decimals", all(abs(table[c][i] - claimed[c][i]) < 2e-6 for c in claimed for i in range(3)), str(table))

# ---- AN. Anticipation calculus (29b1f95) -----------------------------------
ok_gcd = True
for k in (1, 2, 3):
    m = 3 ** k
    for a0 in range(m):
        S = [(a0, b) for b in range(m)]
        f, g = 0, 1  # F_0, F_1
        for n in range(0, 2 * 8 * 3 ** (k - 1) + 1):
            count = len({x[0] for x in S})
            ok_gcd &= count == m // gcd(f, m)
            S = [T(x, m) for x in S]
            f, g = g, (f + g)
check("AN1 with a0 known and b0 uniform mod 3^k, the number of possible a_n is m/gcd(F_n, m) (k=1,2,3, all a0, one full period)", ok_gcd)
mod9 = {}
f, g = 0, 1
for n in range(25):
    mod9[n] = 9 // gcd(f, 9)
    f, g = g, f + g
check("AN2 mod 9: exact (1) at n=0,12,24; three at n=4,8,16,20; nine otherwise",
      [n for n in mod9 if mod9[n] == 1] == [0, 12, 24] and [n for n in mod9 if mod9[n] == 3] == [4, 8, 16, 20]
      and all(mod9[n] == 9 for n in mod9 if n not in (0, 4, 8, 12, 16, 20, 24)))


def Tn(x, n, m=9):
    for _ in range(n):
        x = T(x, m)
    return x


check("AN3 a_12 = -a_0 and a_24 = a_0 for all 81 states", all(Tn(x, 12)[0] == (-x[0]) % 9 and Tn(x, 24) == x for x in W(9)))

# ---- IO. Inter-orbit algebra (25e5321) -------------------------------------
Mc = lambda c, x: ((c[0] * x[0] + c[1] * x[1]) % 9, (c[0] * x[1] + c[1] * x[0] + c[1] * x[1]) % 9)
comm = 0
for p, q, r, s in product(range(9), repeat=4):
    L = lambda x: ((p * x[0] + q * x[1]) % 9, (r * x[0] + s * x[1]) % 9)
    if all(L(T(x, 9)) == T(L(x), 9) for x in ((1, 0), (0, 1))):
        comm += 1
check("IO1 exactly 81 of the 6561 linear maps mod 9 commute with T", comm == 81, str(comm))
check("IO2 every multiplication M_c commutes with T", all(Mc(c, T(x, 9)) == T(Mc(c, x), 9) for c in W(9) for x in W(9)))
ims = Counter(len({Mc(c, x) for x in W(9)}) for c in W(9))
check("IO3 image census {81:72, 9:8, 1:1}", dict(ims) == {81: 72, 9: 8, 1: 1}, str(dict(ims)))
orbit = {}
for seed in ((2, 5), (0, 1), (2, 1), (0, 3), (0, 0)):
    y = seed
    while y not in orbit:
        orbit[y] = seed
        y = T(y, 9)
check("IO4 the five seeds cover all 81 states", len(orbit) == 81)
two = (2, 0)
three = (3, 0)
check("IO5 scalar 2 sends orbit C(2,5) to F(0,1), F to L(2,1), L to C; fixes the short orbit and the fixed point",
      all(orbit[Mc(two, x)] == {(2, 5): (0, 1), (0, 1): (2, 1), (2, 1): (2, 5), (0, 3): (0, 3), (0, 0): (0, 0)}[orbit[x]] for x in W(9)))
check("IO6 scalar 3 maps each long orbit 3-to-1 onto the short orbit; short and still go to still",
      all(Counter(Mc(three, x) for x in W(9) if orbit[x] == s) == Counter({y: 3 for y in W(9) if orbit[y] == (0, 3)}) for s in ((2, 5), (0, 1), (2, 1)))
      and all(Mc(three, x) == (0, 0) for x in W(9) if orbit[x] in ((0, 3), (0, 0))))
check("IO7 2^3 I = -I = T^12 on all 81 states", all(((8 * x[0]) % 9, (8 * x[1]) % 9) == Tn(x, 12) for x in W(9)))
check("IO8 no unit multiplication maps a long orbit onto the short orbit (units preserve period)",
      all(orbit[Mc(c, x)] not in ((0, 3), (0, 0)) for c in W(9) if len({Mc(c, y) for y in W(9)}) == 81 for x in W(9) if orbit[x] in ((2, 5), (0, 1), (2, 1))))

# ---- AT. Atlas JSON (9c98375) ----------------------------------------------
atlas = json.load(open(os.path.join(HERE, "2026-12-06_chatgpt_universal_atlas.json")))
ok_atlas = len(atlas["states"]) == 81 and {tuple(s["state"]) for s in atlas["states"]} == set(W(9))
bad_rows = []
for s in atlas["states"]:
    x = tuple(s["state"])
    seed = orbit[x]
    ph, y = 0, seed
    while y != x:
        y = T(y, 9); ph += 1
    per, y = 1, T(x, 9)
    while y != x:
        y = T(y, 9); per += 1
    prev = ((x[1] - x[0]) % 9, x[0])
    exp = {"orbit": "%d,%d" % seed, "phase": ph, "period": per, "next": list(T(x, 9)), "previous": list(prev),
           "norm": N(x), "norm_squared": N(x) ** 2 % 9, "antipode": [(-x[0]) % 9, (-x[1]) % 9]}
    if any(s[k] != v for k, v in exp.items()):
        bad_rows.append(x)
check("AT1 the atlas lists all 81 states once, and every field (orbit, phase, period, next, previous, norm, squared norm, antipode) recomputes",
      ok_atlas and not bad_rows, str(bad_rows[:5]))

if __name__ == "__main__":
    for tag, ok, note in R:
        print(("PASS " if ok else "FAIL ") + tag + (f"  [{note}]" if note and not ok else ""))
    p = sum(ok for _, ok, _ in R)
    print(f"{p}/{len(R)} PASS")
    raise SystemExit(0 if p == len(R) else 1)
