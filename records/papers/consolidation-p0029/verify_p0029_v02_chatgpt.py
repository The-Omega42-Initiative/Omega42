"""verify_p0029_v02_chatgpt.py -- CB-820 addendum: independent checks of ChatGPT's P0029 v0.2 additions (e0a9f400).
§4.7: (a) multiplicity of exp(2 pi i m/L), L = 8 * 3^(k-1), equals M_k(m) = [m=0] + sum_r 3^r [3^(k-1-r) | m], counted directly
from the census as the number of cycles whose length l satisfies l*m = 0 mod L (each cycle contributes each l-th root once);
(b) sum M = 9^k; (c) commutant dimension sum M^2 = sum over ordered cycle pairs gcd(l_i, l_j) = (5*27^k + 8)/13, k = 1..6;
(d) ChatGPT's BigInt table k = 1..8 against the closed form. §4.8: units of Z[phi]/9 (72), orders of phi (24) and 2 (6),
<phi> meet <2> = {+-1}, generated group = all 72 units; joint orbits on W_2 of sizes 1, 8, 72."""
from math import gcd
from collections import Counter
def census(k):
    q = 3 ** k; seen = set(); L = Counter()
    for a in range(q):
        for b in range(q):
            if (a, b) in seen: continue
            x = (a, b); n = 0
            while x not in seen: seen.add(x); n += 1; x = (x[1], (x[0] + x[1]) % q)
            L[n] += 1
    return L
ok = {}
allA = allB = allC = True
for k in range(1, 7):
    cen = census(k); Lp = 8 * 3 ** (k - 1)
    lens = [l for l, c in cen.items() for _ in range(c)]
    def M_direct(m): return sum(1 for l in lens if (l * m) % Lp == 0)
    def M_formula(m): return (1 if m == 0 else 0) + sum(3 ** r for r in range(k) if m % 3 ** (k - 1 - r) == 0)
    allA &= all(M_direct(m) == M_formula(m) for m in range(Lp))
    allB &= sum(M_formula(m) for m in range(Lp)) == 9 ** k
    dim_gcd = sum(gcd(a, b) for a in lens for b in lens) if len(lens) < 5000 else None
    dim_M = sum(M_direct(m) ** 2 for m in range(Lp))
    allC &= dim_M == (5 * 27 ** k + 8) // 13 and (5 * 27 ** k + 8) % 13 == 0 and (dim_gcd is None or dim_gcd == dim_M)
ok['(a) M_k(m) formula equals direct root count, k = 1..6'] = allA
ok['(b) sum of multiplicities = 9^k'] = allB
ok['(c) commutant dimension = sum M^2 = gcd sum = (5*27^k+8)/13, k = 1..6'] = allC
table = {1: 11, 2: 281, 3: 7571, 4: 204401, 5: 5518811, 6: 149007881, 7: 4023212771, 8: 108626744801}
ok['(d) ChatGPT BigInt table k = 1..8 equals (5*27^k+8)/13'] = all((5 * 27 ** k + 8) // 13 == v for k, v in table.items())
q = 9
def mul(x, y):  # (a + b phi)(c + d phi), phi^2 = phi + 1
    a, b = x; c, d = y; return ((a * c + b * d) % q, (a * d + b * c + b * d) % q)
units = [(a, b) for a in range(9) for b in range(9) if (a * a + a * b - b * b) % 3 != 0]
def order(x):
    y = x; n = 1
    while y != (1, 0): y = mul(y, x); n += 1
    return n
phi, two = (0, 1), (2, 0)
P = set(); y = (1, 0)
for _ in range(24): P.add(y); y = mul(y, phi)
T = set(); y = (1, 0)
for _ in range(6): T.add(y); y = mul(y, two)
G = {mul(a, b) for a in P for b in T}
ok['§4.8 |units| = 72, ord phi = 24, ord 2 = 6, <phi> meet <2> = {+-1}, <phi, 2> = all units'] = (len(units) == 72 and order(phi) == 24 and order(two) == 6 and P & T == {(1, 0), (8, 0)} and G == set(units))
orb = Counter()
seen = set()
for a in range(9):
    for b in range(9):
        if (a, b) in seen: continue
        o = {mul((a, b), g) for g in G}; seen |= o; orb[len(o)] += 1
ok['§4.8 joint orbits on W_2: sizes 1, 8, 72'] = sorted(orb.elements()) == [1, 8, 72]
for k_, v in ok.items(): print('%-100s %s' % (k_, v))
