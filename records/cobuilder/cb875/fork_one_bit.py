"""CB-875: the fork of CB-874 is one bit, whether 3 divides r - 1.
Relative world F(u, v) = (v, u + v + 2 eps v^r) on (Z/3^k)^2, eps a unit, even r = 2..12; v = v_3(r - 1).
B1 (D, X) coupling classes (cosets of <2^(r-1)>) number 3^min(v, k-1) (k = 2..4).
B2 (D, X) fixed points are v = 0 and the unit roots of w^(r-1) = -1/(2 eps): 1 + 3^min(v, k-1) if that
   number is an (r-1)-th power, else 1. If 3 does not divide r - 1 this is 2 at every depth (Hensel).
B3 (X) a cycle whose length is a power of 3 greater than 1 never occurs if 3 does not divide r - 1
   (all units, k = 2..5); if 3 | r - 1 it occurs for every unit from depth v + 2 on (checked to k = 5).
B4 (X) when 3 | r - 1, every such cycle reduces mod 3 to the degenerate fixed point (v0, v0) of depth 1.
B5 (X) the longest depth-2 cycle has a factor 5 for r = 2, 6, 8, 12 (periods 30 or 40); recorded, not explained.
"""
from collections import Counter
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def cycles(m, r, e):
    N = m * m; seen = bytearray(N); out = []
    pw = [pow(v, r, m) for v in range(m)]
    for x0 in range(N):
        if seen[x0]: continue
        x = x0; cyc = []
        while not seen[x]:
            seen[x] = 1; cyc.append(x); u, v = divmod(x, m); x = v * m + (u + v + 2 * e * pw[v]) % m
        out.append(cyc)
    return out
def pure3(L):
    if L < 3: return False
    while L % 3 == 0: L //= 3
    return L == 1
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
ok1 = ok2 = ok3 = ok4 = True; notes = []; longest = {}
for k in (2, 3, 4, 5):
    m = 3 ** k; units = [e for e in range(m) if e % 3]
    for r in range(2, 13, 2):
        if k == 5 and r not in (4, 6, 10): continue
        vr = v3(r - 1); deg = vr > 0; g = 3 ** min(vr, k - 1)
        H = {pow(2, (r - 1) * n, m) for n in range(2 * m)}
        cl = {frozenset(e * h % m for h in H) for e in units}
        ok1 &= len(cl) == g
        for e in units:
            C = cycles(m, r, e); fixed = [c[0] for c in C if len(c) == 1]
            t = (-pow(2 * e, -1, m)) % m; power = any(pow(w, r - 1, m) == t for w in units)
            ok2 &= len(fixed) == (1 + g if power else 1)
            p3 = [c for c in C if pure3(len(c))]
            if not deg: ok3 &= not p3
            elif k >= vr + 2: ok3 &= bool(p3)
            if deg:
                v0 = next(w for w in range(3) if w and (1 + 2 * e * pow(w, r - 1, 3)) % 3 == 0)
                for c in p3: ok4 &= all(divmod(x, m)[0] % 3 == v0 and divmod(x, m)[1] % 3 == v0 for x in c)
            if k == 2: longest.setdefault(r, set()).add(max(len(c) for c in C))
        notes.append('k=%d r=%d: %d' % (k, r, len(cl)))
check('B1 coupling classes 3^min(v3(r - 1), k - 1)', ok1, ', '.join(notes))
check('B2 fixed points 1 + 3^min(v, k - 1) or 1 (two for every unit when 3 does not divide r - 1)', ok2)
check('B3 pure 3-power cycles: never if 3 does not divide r - 1; for every unit from depth v3(r - 1) + 2 if it does', ok3)
check('B4 those cycles lie over the degenerate fixed point (v0, v0) mod 3', ok4)
b5 = all(any(L % 5 == 0 for L in longest[r]) for r in (2, 6, 8, 12))
check('B5 the longest depth-2 cycle has a factor 5 for r = 2, 6, 8, 12', b5, str({r: sorted(v) for r, v in longest.items()}))
print('ALL PASS' if all(res) else 'SOME FAIL')
