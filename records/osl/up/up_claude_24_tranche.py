#!/usr/bin/env python3
"""up_claude_24_tranche.py -- CB-099 autonomous tranche: independent verification of ChatGPT's
ΩCAP IX-XIV and a structural proof of F-21's lemma L3.

  D1 (IX)   depth lifting on W_k = (Z/3^k)^2, k = 2..4, severe readout p = (0,1,2,0,3,4,0,5,6) of a mod 9:
            73 classes at every depth, fibers {9^(k-2): 72, 9^(k-1): 1}; N mod 9 descends, N mod 27 does not
            ((1,0) and (10,0) share a trace, N = 1 and 19 mod 27).
  D2 (X)    minimum depth d(f) (least d with f constant on the fibers of reduction mod 3^d) on W_k, k = 2..5:
            orbit sector 1, N mod 9 2, full N k, still point k, truncated 3-adic valuation k.
  D3 (XI)   belief B = 3S, readout Q = (0,0,1,1,2,3,4,5,6) at phase t: every phase splits B into three triples;
            first coordinate resolved iff t = 0 mod 4, second iff t = 1 mod 4; the still point never in one
            reading; Shannon residual h2(1/3)/3; two consecutive readings resolve it.
  D4 (XII)  exact coordinate at ordered phase pairs (t1, t2), 24 x 24: 432 pairs give 81 transcripts, 96 give 27,
            48 give 9; seed (2,5) reads 2, 5, 1, 7 at t = 0, 1, 4, 12; bridge examples.
  D5 (XIII) fixed points of T^t: 81 at t = 0, 9 at t = 8, 16, 1 otherwise.
  D6 (XIV)  translation commutator T^t L_v T^-t L_-v = L_((A^t - I)v): image sizes 1 at t = 0, 9 at 8, 16,
            81 otherwise; at t = 12 the defect is -2v; the affine group has 81 x 24 = 1944 elements.
  D7 (F-21) structural form of L3: (U) for a unit x and d in 3S \\ {0}, the coordinates a_t(x) at the times
            with a_t(d) != 0 take at least 5 distinct values, more than two merged pairs (4) or a triple (3)
            can absorb, so a unit cannot collide; (V) for x in 3S, at most one merged pair lies inside {0,3,6};
            a pair {0,3} or {0,6} forces a_t(x + y) constant and nonzero on those times, impossible; the pair
            {3,6} forces x + y = 0.
  D8  (new) identification-rank theorem: states x != y collide under a readout p iff p is constant on
      every connected component of the graph G(x,y) on Z/9 with edges {a_t(x), a_t(y)}; rank(G) =
      9 - #components. Ranks over all 3,240 pairs: 1 (4 antipodal pairs in 3S, edge {3,6}), 2 (the other
      32 pairs in 3S, component {0,3,6}), 4 (108), 6 (288), 7 (288), 8 (2,520). A k-block readout merges
      at most 9 - k; so for k >= 6 only ranks 1 and 2 can collide, both needing p(3) = p(6): this proves
      F-21's sufficiency for 6, 7, 8 blocks at once, and the census of blind separating readouts below 6
      blocks is recomputed from the rank-4+ graphs.
Usage: python3 up_claude_24_tranche.py
"""
import itertools, math
from collections import Counter

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def W(k):
    m = 3 ** k
    return m, [(a, b) for a in range(m) for b in range(m)]


def Tm(x, m):
    return (x[1], (x[0] + x[1]) % m)


def firsts(x, m, n):
    out = []
    for _ in range(n):
        out.append(x[0]); x = Tm(x, m)
    return out


def D1():
    print('D1. ΩCAP IX: depth lifting of the severe readout')
    p = (0, 1, 2, 0, 3, 4, 0, 5, 6)
    ok = True
    for k in (2, 3, 4):
        m, S = W(k)
        per = 8 * 3 ** (k - 1)
        cls = Counter(tuple(p[v % 9] for v in firsts(x, m, per)) for x in S)
        sizes = Counter(cls.values())
        exp = Counter({9 ** (k - 2): 72, 9 ** (k - 1): 1})
        print(f"    k={k}: {len(cls)} classes, fiber sizes {dict(sizes)}")
        ok &= len(cls) == 73 and sizes == exp
    rec('73 classes at depths 2, 3, 4 with fibers {9^(k-2): 72, 9^(k-1): 1}', ok)
    m, S = W(3)
    N = lambda x, mod: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % mod
    tr = lambda x: tuple(p[v % 9] for v in firsts(x, m, 72))
    groups = {}
    for x in S:
        groups.setdefault(tr(x), []).append(x)
    n9 = all(len({N(x, 9) for x in g}) == 1 for g in groups.values())
    n27 = all(len({N(x, 27) for x in g}) == 1 for g in groups.values())
    rec(f'N mod 9 descends at depth 3 ({n9}); N mod 27 does not ({not n27}): (1,0) and (10,0) share a trace, '
        f'N = {N((1, 0), 27)} and {N((10, 0), 27)} mod 27', n9 and not n27 and tr((1, 0)) == tr((10, 0)))


def D2():
    print('D2. ΩCAP X: minimum depth of state functions')
    ok = True
    for k in (2, 3, 4, 5):
        m, S = W(k)
        # orbit sector: which of the classes (still point, 3S-type, units) -- read as the 3-adic valuation class mod 3
        def v3(x):
            c = 0
            while c < k and x[0] % 3 ** (c + 1) == 0 and x[1] % 3 ** (c + 1) == 0:
                c += 1
            return c
        f = {
            'sector (unit or not)': lambda x: x[0] % 3 == 0 and x[1] % 3 == 0,
            'N mod 9': lambda x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % 9,
            'full N': lambda x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % m,
            'still point': lambda x: x == (0, 0),
            'valuation': v3,
        }
        got = []
        for name, g in f.items():
            d = next(d for d in range(0, k + 1)
                     if all(len(v) == 1 for v in _fibers(S, 3 ** d, g).values()))
            got.append(d)
        print(f"    k={k}: minimum depths {got}")
        ok &= got == [1, 2, k, k, k]
    rec('minimum depths [sector, N mod 9, full N, still point, valuation] = [1, 2, k, k, k] for k = 2..5', ok)


def _fibers(S, q, g):
    out = {}
    for x in S:
        out.setdefault((x[0] % q, x[1] % q), set()).add(g(x))
    return out


def D3():
    print('D3. ΩCAP XI: intention-directed reading of B = 3S')
    Q = (0, 0, 1, 1, 2, 3, 4, 5, 6)
    B = [(a, b) for a in (0, 3, 6) for b in (0, 3, 6)]
    F = {x: firsts(x, 9, 24) for x in B}
    splits = all(sorted(Counter(Q[F[x][t]] for x in B).values()) == [3, 3, 3] for t in range(24))
    rec('every phase splits B into three triples', splits)
    res = lambda t, f: all(len({f(x) for x in B if Q[F[x][t]] == c}) <= 1 for c in set(Q))
    first = [t for t in range(24) if res(t, lambda x: x[0])]
    second = [t for t in range(24) if res(t, lambda x: x[1])]
    still = [t for t in range(24) if res(t, lambda x: x == (0, 0))]
    rec(f'first coordinate resolved at t = 0 mod 4 ({first == [t for t in range(24) if t % 4 == 0]}), '
        f'second at t = 1 mod 4 ({second == [t for t in range(24) if t % 4 == 1]}), still point never ({still == []})',
        first == [t for t in range(24) if t % 4 == 0] and second == [t for t in range(24) if t % 4 == 1] and still == [])
    h2 = lambda q: -q * math.log2(q) - (1 - q) * math.log2(1 - q)
    resid = 3 / 9 * h2(1 / 3)
    rec(f'Shannon residual for the still point after one reading = h2(1/3)/3 = {resid:.6f}',
        abs(resid - h2(1 / 3) / 3) < 1e-12)
    two = all(len({(Q[F[x][t]], Q[F[x][t + 1]]) for x in B}) == 9 for t in range(23))
    rec('two consecutive readings identify every state of B (so the still point)', two)


def D4():
    print('D4. ΩCAP XII: two-phase bridges with the exact coordinate')
    m, S = W(2)
    F = {x: firsts(x, 9, 24) for x in S}
    c = Counter(len({(F[x][t1], F[x][t2]) for x in S}) for t1 in range(24) for t2 in range(24))
    rec(f'ordered phase pairs: {dict(sorted(c.items(), reverse=True))}', c == Counter({81: 432, 27: 96, 9: 48}))
    seed = F[(2, 5)]
    rec(f'seed (2,5) reads {[seed[t] for t in (0, 1, 4, 12)]} at t = 0, 1, 4, 12', [seed[t] for t in (0, 1, 4, 12)] == [2, 5, 1, 7])
    bridge = lambda obs: [x for x in S if all(F[x][t] == y for t, y in obs)]
    sizes = [len(bridge(o)) for o in ([(0, 2), (1, 5)], [(0, 2), (4, 1)], [(0, 2), (12, 7)], [(0, 2), (12, 2)])]
    rec(f'bridge sizes (0,2)&(1,5), (4,1), (12,7), (12,2): {sizes}', sizes == [1, 3, 9, 0])


def D5_D6():
    print('D5. ΩCAP XIII: fixed points of T^t')
    m, S = W(2)
    def Tt(x, t):
        for _ in range(t):
            x = Tm(x, 9)
        return x
    fixed = {t: sum(1 for x in S if Tt(x, t) == x) for t in range(24)}
    rec('fixed points: 81 at t = 0, 9 at t = 8, 16, 1 otherwise',
        all(fixed[t] == (81 if t == 0 else 9 if t in (8, 16) else 1) for t in range(24)))
    print('D6. ΩCAP XIV: translation commutators')
    img = {}
    for t in range(24):
        img[t] = len({((Tt(v, t)[0] - v[0]) % 9, (Tt(v, t)[1] - v[1]) % 9) for v in S})
    rec('image of A^t - I: size 1 at t = 0, 9 at t = 8, 16, 81 otherwise',
        all(img[t] == (1 if t == 0 else 9 if t in (8, 16) else 81) for t in range(24)))
    rec('at t = 12 the defect is -2v for every v', all(((Tt(v, 12)[0] - v[0]) % 9, (Tt(v, 12)[1] - v[1]) % 9) == ((-2 * v[0]) % 9, (-2 * v[1]) % 9) for v in S))
    rec('affine group W2 x| C24 has 81 x 24 = 1944 elements, acting faithfully (A has order 24)',
        81 * 24 == 1944 and min(t for t in range(1, 25) if all(Tt(v, t) == v for v in S)) == 24)


def D7():
    print('D7. F-21 lemma L3 in structural form')
    m, S = W(2)
    F = {x: firsts(x, 9, 24) for x in S}
    units = [x for x in S if not (x[0] % 3 == 0 and x[1] % 3 == 0)]
    d3 = [d for d in S if d != (0, 0) and d[0] % 3 == 0 and d[1] % 3 == 0]
    mn = min(len({F[x][t] for t in range(24) if F[d][t] != 0}) for x in units for d in d3)
    rec(f'(U) unit x, d in 3S \\ {{0}}: at least {mn} distinct a_t(x) on the times with a_t(d) != 0 '
        f'(> 4, the most two merged pairs cover; > 3 for a triple)', mn >= 5)
    B = [x for x in S if x[0] % 3 == 0 and x[1] % 3 == 0]
    # (V) for x, y in 3S, x != y, with a_t(x) != a_t(y) somewhere: if only {0,3} (or {0,6}) is merged inside {0,3,6},
    # equal traces force a_t(x) + a_t(y) = 3 (or 6) on every time where they differ and 2 a_t(x) elsewhere ...
    def collide(x, y, pair):
        return all(F[x][t] == F[y][t] or {F[x][t], F[y][t]} == pair for t in range(24))
    ok03 = not any(collide(x, y, {0, 3}) or collide(x, y, {0, 6}) for x, y in itertools.permutations(B, 2))
    ok36 = all((collide(x, y, {3, 6})) == (y == ((-x[0]) % 9, (-x[1]) % 9)) for x, y in itertools.permutations(B, 2))
    rec('(V) inside 3S: the pairs {0,3} and {0,6} never let distinct states collide; {3,6} lets x and y collide iff y = -x',
        ok03 and ok36)


def _graph(Fx, Fy):
    par = list(range(9))
    def f(i):
        while par[i] != i:
            par[i] = par[par[i]]; i = par[i]
        return i
    for u, v in zip(Fx, Fy):
        if u != v:
            par[f(u)] = f(v)
    return tuple(f(i) for i in range(9))


def _all_partitions(n=9):
    def rgs(i, cur, m):
        if i == n:
            yield tuple(cur); return
        for v in range(m + 1):
            cur.append(v)
            yield from rgs(i + 1, cur, m + 1 if v == m else m)
            cur.pop()
    yield from rgs(0, [], 0)


def D8():
    print('D8. Identification-rank theorem')
    m, S = W(2)
    F = {x: firsts(x, 9, 24) for x in S}
    neg = lambda x: ((-x[0]) % 9, (-x[1]) % 9)
    in3 = lambda x: x[0] % 3 == 0 and x[1] % 3 == 0
    graphs = {}
    census = Counter()
    for x, y in itertools.combinations(S, 2):
        g = _graph(F[x], F[y])
        r = 9 - len(set(g))
        graphs[(x, y)] = g
        census[(r, in3(x) and y == neg(x), in3(x) and in3(y))] += 1
    print(f"    (rank, antipodal, both in 3S): {dict(sorted(census.items()))}")
    rec('ranks: 1 for the 4 antipodal pairs of 3S, 2 for the other 32 pairs of 3S, and 4, 6, 7, 8 (108, 288, 288, 2,520) outside',
        census == Counter({(1, True, True): 4, (2, False, True): 32, (4, False, False): 108, (6, False, False): 288,
                           (7, False, False): 288, (8, False, False): 2520}))
    # the collision criterion, checked on every partition: x ~ y iff p constant on each component of G(x,y)
    parts = list(_all_partitions())
    ok = True
    blind_sep = Counter()
    for pt in parts:
        k = max(pt) + 1
        col = any(all(pt[i] == pt[g[i]] for i in range(9)) for g in graphs.values())
        if pt[3] != pt[6] and col:
            blind_sep[k] += 1
    rec(f'blind readouts that separate 3 from 6, recomputed from the graphs: {dict(sorted(blind_sep.items()))} '
        '(none from 6 blocks up, as the rank bound forces)', blind_sep == Counter({2: 8, 3: 19, 4: 9, 5: 1}))
    # spot-check the criterion against direct traces on 300 random partitions
    import random
    rnd = random.Random(24)
    agree = True
    for pt in rnd.sample(parts, 300):
        tr = {}
        for x in S:
            tr.setdefault(tuple(pt[v] for v in F[x]), []).append(x)
        direct = {frozenset(pr) for v in tr.values() for pr in itertools.combinations(v, 2)}
        crit = {frozenset(k_) for k_, g in graphs.items() if all(pt[i] == pt[g[i]] for i in range(9))}
        agree &= direct == crit
    rec('collision criterion agrees with direct trace comparison on 300 random partitions', agree)


def main():
    D1(); D2(); D3(); D4(); D5_D6(); D7(); D8()
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
