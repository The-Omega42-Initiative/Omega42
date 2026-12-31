#!/usr/bin/env python3
"""up_claude_23_tranche.py -- CB-098 autonomous tranche: independent verification of ChatGPT's
F-20 reproduction and Counter-Aperture tranches I-VI, with the open sufficiency proof.

Independent implementation (set partitions built by merges, traces as tuples), not derived from
ChatGPT's scripts.

  F1  F-20 extras: involutory reversors of T3 fixing 0 and commuting with negation are exactly
      u -> c/u (26 of them); all reversors as permutations of the 27 points (338); the ΩSRB exact
      fingerprint (ChatGPT's schema OmegaSRB-exact-v1) reproduces c048d9a4...
  C1  (ΩCAP II) lag rule: the pair (a, first coordinate of T^t x) has fibers of size gcd(9, F_t):
      singletons for 18 phases, size 3 at t = 4, 8, 16, 20, size 9 at t = 0, 12.
  C2  (ΩCAP III) p = (0,0,1,1,2,3,4,5,6): 49 consecutive transcripts (25 / 20 / 4); 24 of 253
      schedules (0, j, k) identify all 81; adaptive completion histogram {1:25, 2:36, 3:12, 4:4, 5:4}.
  C3  (ΩCAP IV) all 462 seven-block partitions of Z/9: full-trace class census {81:434, 77:27, 73:1};
      exact-schedule histogram {0:303, 18:60, 24:39, 42:24, 54:18, 78:18}.
  C4  (ΩCAP V) deficient partitions are exactly the 28 with p(3) = p(6); their only collisions are
      the four antipodal pairs of 3S; pairs of partitions: 92,883 with 9 joint classes, 13,608 with 8.
  C5  sufficiency PROOF (requested): reduction lemmas checked exhaustively --
      (L1) for a unit difference d, the first coordinates a_t(d) take all 8 nonzero values;
      (L2) a seven-block partition has at most 6 nonzero merged differences (4 for two pairs);
      so colliding states differ by d in 3S; (L3) for d in 3S \\ {0}, x and x + d collide iff x in 3S
      and p(3) = p(6), and then y = -x unless 0, 3, 6 share one block (all of 3S collides).
  C6  (ΩCAP VI) repair: no single extra fixed readout (434 non-deficient partitions x 24 phases)
      resolves all fibers of every deficient partition; two consecutive readings of Q do.
  C7  (new) all 21,147 partitions of Z/9 (any number of blocks): p(3) != p(6) is necessary for
      full observability at every alphabet size, and sufficient for 6 or more blocks; a single bit
      per step suffices (120 two-block readouts observe all 81 states, shortest window 9 steps).
  C8  (ΩCAP VII, VIII) observed-period structure of the quotients (81 = 3x24+8+1, 77 = 3x24+4+1,
      73 = 3x24+1); shortest consecutive prefix reaching the full-period classes {3:1, 5:332, 6:120,
      7:6, 8:3}; which state functions descend to the observational quotient (norm, norm squared,
      3S-membership 462; still point, period, orbit 461; first coordinate 434).
Usage: python3 up_claude_23_tranche.py
"""
import hashlib, itertools, json, math
from collections import Counter

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


S = [(a, b) for a in range(9) for b in range(9)]
T = lambda x: (x[1], (x[0] + x[1]) % 9)
NEG = lambda x: ((-x[0]) % 9, (-x[1]) % 9)


def orbit_first(x, n=24):
    out = []
    for _ in range(n):
        out.append(x[0]); x = T(x)
    return out


FIRST = {x: orbit_first(x) for x in S}


# ------------------------------------------------------------------ F1
def F1():
    print('F1. F-20 extras and the exact fingerprint')
    E = list(itertools.product(range(3), repeat=3))
    T3 = lambda v: (v[1], v[2], (v[0] + v[1] + v[2]) % 3)
    e0 = (1, 0, 0); c1 = T3(e0); c2 = T3(c1)
    MOD = (1, 1, 1)

    def pmul(p, q):
        r = [0] * 5
        for i in range(3):
            for j in range(3):
                r[i + j] = (r[i + j] + p[i] * q[j]) % 3
        for d in (4, 3):
            c = r[d]
            if c:
                r[d] = 0
                for i in range(3):
                    r[d - 3 + i] = (r[d - 3 + i] + c * MOD[i]) % 3
        return tuple(r[:3])
    tov = {p: tuple((p[0] * e0[r] + p[1] * c1[r] + p[2] * c2[r]) % 3 for r in range(3)) for p in E}
    top = {v: p for p, v in tov.items()}
    mul = lambda u, v: tov[pmul(top[u], top[v])]
    one = tov[(1, 0, 0)]
    inv = {u: next(w for w in E if mul(u, w) == one) for u in E if u != (0, 0, 0)}
    neg = lambda v: tuple((-z) % 3 for z in v)
    T3i = lambda v: next(w for w in E if T3(w) == v)
    # orbits
    nz = [v for v in E if v != (0, 0, 0)]
    cyc = []
    seen = set()
    for v in nz:
        if v in seen:
            continue
        o, w = [], v
        while w not in o:
            o.append(w); w = T3(w)
        seen |= set(o); cyc.append(o)
    # all permutation reversors: sigma T sigma^-1 = T^-1; build from images of one point per cycle
    count = 0
    invol_fix_neg = []
    for swap in (False, True):
        for s0 in range(13):
            for s1 in range(13):
                sig = {(0, 0, 0): (0, 0, 0)}
                targets = (cyc[1], cyc[0]) if swap else (cyc[0], cyc[1])
                for ci, (src, tgt, s) in enumerate(zip(cyc, targets, (s0, s1))):
                    # sigma(T^k v) = T^-k sigma(v): sigma(src[k]) = tgt[(s - k) % 13]
                    for k in range(13):
                        sig[src[k]] = tgt[(s - k) % 13]
                assert all(sig[T3(v)] == T3i(sig[v]) for v in E)
                count += 1
                if all(sig[sig[v]] == v for v in E) and all(sig[neg(v)] == neg(sig[v]) for v in E):
                    invol_fix_neg.append(sig)
    cdiv = [{v: (mul(c, inv[v]) if v != (0, 0, 0) else v) for v in E} for c in nz]
    same = sorted(sorted(s.items()) for s in invol_fix_neg) == sorted(sorted(s.items()) for s in cdiv)
    print(f"    permutation reversors of T3 on 27 points: {count}; involutory, fixing 0, commuting with negation: {len(invol_fix_neg)}")
    rec('reversors as permutations: 2 x 13 x 13 = 338', count == 338)
    rec('the involutory reversors that commute with negation are exactly u -> c/u, c != 0 (26); inversion is c = 1',
        len(invol_fix_neg) == 26 and same)
    plane = [list(T(x)) for x in S]
    space = [list(T3(v)) for v in E]
    sinv = [list(inv[v]) if v != (0, 0, 0) else [0, 0, 0] for v in E]
    fp = {"schema": "OmegaSRB-exact-v1", "plane_modulus": 9, "plane_seed": [2, 5], "plane_transition": plane,
          "space_modulus": 3, "space_transition": space, "space_inversion": sinv}
    h = hashlib.sha256(json.dumps(fp, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode()).hexdigest()
    rec(f'ΩSRB exact fingerprint (ChatGPT schema) reproduced: {h[:16]}...',
        h == 'c048d9a41a1cb5af81808e50540db1ed2ed6d0214edfdd9dbd051b3add7810bd')


# ------------------------------------------------------------------ partitions
def seven_block_partitions():
    """all partitions of {0..8} into 7 blocks, as label tuples p (blocks numbered by first element)."""
    out = set()
    pairs = list(itertools.combinations(range(9), 2))
    merges = [frozenset([frozenset(t)]) for t in itertools.combinations(range(9), 3)]
    merges += [frozenset([frozenset(p), frozenset(q)]) for p, q in itertools.combinations(pairs, 2) if not set(p) & set(q)]
    for m in merges:
        blocks = [set(b) for b in m] + [{i} for i in range(9) if not any(i in b for b in m)]
        blocks.sort(key=min)
        lab = [0] * 9
        for k, b in enumerate(blocks):
            for i in b:
                lab[i] = k
        out.add(tuple(lab))
    return sorted(out)


def trace(p, x, times):
    f = FIRST[x]
    return tuple(p[f[t % 24]] for t in times)


def classes(p, times):
    return Counter(trace(p, x, times) for x in S)


# ------------------------------------------------------------------ C1
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def C1():
    print('C1. ΩCAP II: lag rule')
    sizes = {}
    for t in range(24):
        c = Counter((x[0], FIRST[x][t]) for x in S)
        sizes[t] = max(c.values())
    ok = all(sizes[t] == (9 if t % 12 == 0 else math.gcd(9, fib(t))) for t in range(24))
    one = [t for t in range(24) if sizes[t] == 1]
    rec(f'fiber size of (a, a_t) = gcd(9, F_t): singletons at {len(one)} phases, size 3 at '
        f'{[t for t in range(24) if sizes[t] == 3]}, size 9 at {[t for t in range(24) if sizes[t] == 9]}',
        ok and len(one) == 18 and [t for t in range(24) if sizes[t] == 3] == [4, 8, 16, 20])


# ------------------------------------------------------------------ C2
def C2():
    print('C2. ΩCAP III: the partition (0,0,1,1,2,3,4,5,6)')
    p = (0, 0, 1, 1, 2, 3, 4, 5, 6)
    c = classes(p, (0, 1))
    rec(f'consecutive pair: {len(c)} transcripts, sizes {dict(sorted(Counter(c.values()).items()))}',
        len(c) == 49 and Counter(c.values()) == Counter({1: 25, 2: 20, 4: 4}))
    good = [(j, k) for j, k in itertools.combinations(range(1, 24), 2) if len(classes(p, (0, j, k))) == 81]
    rec(f'{len(good)} of 253 schedules (0, j, k) identify all 81 states, e.g. (0, 2, 5) included',
        len(good) == 24 and (2, 5) in good)
    # adaptive: after 0,1 stop if singleton; else earliest future frame resolving the whole fiber
    hist = Counter()
    for x in S:
        tr = trace(p, x, (0, 1))
        fiber = [y for y in S if trace(p, y, (0, 1)) == tr]
        if len(fiber) == 1:
            hist[1] += 1; continue
        t = next(t for t in range(2, 24) if len({p[FIRST[y][t]] for y in fiber}) == len(fiber))
        hist[t] += 1
    rec(f'adaptive completion frame histogram {dict(sorted(hist.items()))}', hist == Counter({1: 25, 2: 36, 3: 12, 4: 4, 5: 4}))


# ------------------------------------------------------------------ C3, C4
def C3_C4(parts):
    print('C3. ΩCAP IV: all seven-block partitions')
    rec(f'{len(parts)} partitions = S(9,7) = 462', len(parts) == 462)
    full = range(24)
    census = Counter(len(classes(p, full)) for p in parts)
    rec(f'full-trace class census {dict(sorted(census.items()))}', census == Counter({81: 434, 77: 27, 73: 1}))
    sched = list(itertools.combinations(range(1, 24), 2))
    hist = Counter()
    for p in parts:
        # exact schedules (0, j, k): precompute first coordinates once
        n = sum(1 for j, k in sched if len({(p[FIRST[x][0]], p[FIRST[x][j]], p[FIRST[x][k]]) for x in S}) == 81)
        hist[n] += 1
    rec(f'exact-schedule histogram {dict(sorted(hist.items()))}', hist == Counter({0: 303, 18: 60, 24: 39, 42: 24, 54: 18, 78: 18}))
    print('C4. ΩCAP V: the deficient partitions')
    defic = [p for p in parts if len(classes(p, full)) < 81]
    rec(f'deficient partitions: {len(defic)}, exactly those with p(3) = p(6)',
        len(defic) == 28 and all(p[3] == p[6] for p in defic) and all(p[3] != p[6] for p in parts if p not in defic))
    pairs3S = {frozenset((x, NEG(x))) for x in S if x != (0, 0) and x[0] % 3 == 0 and x[1] % 3 == 0}
    ok = True
    for p in defic:
        col = set()
        tr = {}
        for x in S:
            tr.setdefault(trace(p, x, full), []).append(x)
        for v in tr.values():
            for a, b in itertools.combinations(v, 2):
                col.add(frozenset((a, b)))
        # 73-class partition collapses all of 3S; its collision set contains the four antipodal pairs
        ok &= pairs3S <= col and all(all(c % 3 == 0 for c in a) for pr in col for a in pr)
    rec('every deficient partition is blind to the four antipodal pairs of 3S, and only within 3S', ok and len(pairs3S) == 4)
    joint = Counter()
    for p, q in itertools.combinations(parts, 2):
        joint[len({(p[a], q[a]) for a in range(9)})] += 1
    rec(f'pairs of partitions (106,491): joint single-coordinate classes {dict(sorted(joint.items()))}',
        sum(joint.values()) == 106491 and joint[9] == 92883 and joint[8] == 13608)
    return defic


# ------------------------------------------------------------------ C5
def C5(parts):
    print('C5. Sufficiency proof: reduction lemmas')
    units = [x for x in S if not (x[0] % 3 == 0 and x[1] % 3 == 0)]
    L1 = all(set(FIRST[d]) >= set(range(1, 9)) for d in units)
    rec('L1: for every unit d, the first coordinates a_t(d) take all 8 nonzero values over one period', L1)
    def diffs(p):
        D = set()
        for i, j in itertools.combinations(range(9), 2):
            if p[i] == p[j]:
                D |= {(j - i) % 9, (i - j) % 9}
        return D
    L2 = max(len(diffs(p)) for p in parts)
    rec(f'L2: a seven-block partition has at most {L2} nonzero merged differences (< 8), so no unit difference can collide', L2 <= 6)
    # L3: for d in 3S \ {0}: collisions need x in 3S and p(3) = p(6); then they are exactly the antipodal
    # pairs, unless 0, 3, 6 share one block (the single 73-class partition), when all of 3S collides
    d3 = [d for d in S if d != (0, 0) and d[0] % 3 == 0 and d[1] % 3 == 0]
    in3 = lambda x: x[0] % 3 == 0 and x[1] % 3 == 0
    ok = True
    for p in parts:
        triple = p[0] == p[3] == p[6]
        for d in d3:
            for x in S:
                y = ((x[0] + d[0]) % 9, (x[1] + d[1]) % 9)
                coll = all(p[FIRST[x][t]] == p[FIRST[y][t]] for t in range(24))
                if triple:
                    expect = in3(x)
                else:
                    expect = in3(x) and y == NEG(x) and p[3] == p[6]
                ok &= coll == expect
    rec('L3: for d in 3S \\ {0}, x and x + d collide iff x in 3S and p(3) = p(6), with y = -x '
        '(or any y in 3S when 0, 3, 6 share a block)', ok)
    rec('THEOREM: a seven-block readout of the first coordinate observes the full state over one period iff p(3) != p(6)',
        L1 and L2 <= 6 and ok)


def C6(parts, defic):
    print('C6. ΩCAP VI: repair')
    full = range(24)
    good = [q for q in parts if q not in defic]
    resolves_all = []
    for q in good:
        for t in range(24):
            if all(len({(trace(p, x, full), q[FIRST[x][t]]) for x in S}) == 81 for p in defic):
                resolves_all.append((q, t))
    rec(f'no single extra fixed readout (434 partitions x 24 phases) repairs every deficient partition: {len(resolves_all)} found',
        len(resolves_all) == 0)
    Q = (0, 0, 1, 1, 2, 3, 4, 5, 6)
    two = all(len({(trace(p, x, full), Q[FIRST[x][t]], Q[FIRST[x][t + 1]]) for x in S}) == 81 for p in defic for t in range(23))
    rec('two consecutive readings of Q (Q(3) != Q(6)) repair every deficient partition, at every phase', two)


# ------------------------------------------------------------------ C7
def all_partitions(n=9):
    def rgs(i, cur, m):
        if i == n:
            yield tuple(cur); return
        for v in range(m + 1):
            cur.append(v)
            yield from rgs(i + 1, cur, m + 1 if v == m else m)
            cur.pop()
    yield from rgs(0, [], 0)


def C7():
    print('C7. All partitions of Z/9: necessity, sufficiency by alphabet size, minimal aperture')
    sep, obs, nec = Counter(), Counter(), True
    window = {}
    binwin = Counter()
    total = 0
    for p in all_partitions():
        total += 1
        k = max(p) + 1
        full = len({tuple(p[v] for v in FIRST[x]) for x in S}) == 81
        sep[k] += p[3] != p[6]
        obs[k] += full
        if full and p[3] == p[6]:
            nec = False
        if full:
            n = next(n for n in range(1, 25) if len({tuple(p[v] for v in FIRST[x][:n]) for x in S}) == 81)
            window[k] = min(window.get(k, 99), n)
            if k == 2:
                binwin[n] += 1
    for k in sorted(sep):
        print(f"    {k} blocks: separating 3 from 6: {sep[k]:5d}; observing: {obs[k]:5d}; shortest window {window.get(k, '-')}")
    print(f"    two-block observing readouts by shortest window: {dict(sorted(binwin.items()))}")
    rec(f'{total} partitions = Bell(9) = 21147', total == 21147)
    rec('necessity at every alphabet size: no observing readout has p(3) = p(6)', nec)
    rec('sufficiency holds exactly from 6 blocks up (6: 2380, 7: 434, 8: 35, 9: 1) and fails below '
        '(5: 1, 4: 9, 3: 19, 2: 8 separating readouts stay blind)',
        all(sep[k] == obs[k] for k in (6, 7, 8, 9)) and [sep[k] - obs[k] for k in (2, 3, 4, 5)] == [8, 19, 9, 1])
    rec('one bit suffices: 120 of 255 two-block readouts observe all 81 states; the shortest needs 9 steps '
        '(the information bound is 7)', obs[2] == 120 and window[2] == 9)


# ------------------------------------------------------------------ C8
def C8(parts):
    print('C8. ΩCAP VII and VIII: quotient periods, prefix horizon, descent of state functions')
    N = lambda x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) % 9

    def period(x):
        n, y = 1, T(x)
        while y != x:
            y, n = T(y), n + 1
        return n
    orbit_id = {}
    for x in S:
        if x not in orbit_id:
            y, k = x, len(set(orbit_id.values()))
            while y not in orbit_id:
                orbit_id[y] = k; y = T(y)
    funcs = {'norm': N, 'norm squared': lambda x: N(x) ** 2 % 9, '3S membership': lambda x: x[0] % 3 == 0 and x[1] % 3 == 0,
             'still point': lambda x: x == (0, 0), 'period': period, 'orbit': lambda x: orbit_id[x], 'first coordinate': lambda x: x[0]}
    desc = Counter()
    pstruct = Counter()
    horizon = Counter()
    for p in parts:
        cls = {}
        for x in S:
            cls.setdefault(tuple(p[v] for v in FIRST[x]), []).append(x)
        for name, f in funcs.items():
            desc[name] += all(len({f(x) for x in c}) == 1 for c in cls.values())
        # observed period of each class = period of its trace sequence
        def tperiod(tr):
            return next(q for q in range(1, 25) if all(tr[i] == tr[(i + q) % 24] for i in range(24)))
        pstruct[tuple(sorted(Counter(tperiod(k) for k in cls).items()))] += 1
        full = {x: tuple(p[v] for v in FIRST[x]) for x in S}
        nfull = len(set(full.values()))
        horizon[next(n for n in range(1, 25) if len({tuple(p[v] for v in FIRST[x][:n]) for x in S}) == nfull)] += 1
    print(f"    descent counts: {dict(desc)}")
    print(f"    class periods (period: classes): {dict(pstruct)}")
    rec('descent: norm, norm squared and 3S membership in all 462; still point, period and orbit in 461; first coordinate in 434',
        desc == Counter({'norm': 462, 'norm squared': 462, '3S membership': 462, 'still point': 461, 'period': 461,
                         'orbit': 461, 'first coordinate': 434}))
    rec('quotient periods: 434 x {1:1, 8:1, 24:3} classes-by-orbit (81), 27 with the 8-cycle seen as period 4, 1 with 3S collapsed',
        pstruct[((1, 1), (8, 8), (24, 72))] == 434 and pstruct[((1, 1), (4, 4), (24, 72))] == 27 and pstruct[((1, 1), (24, 72))] == 1)
    rec(f'shortest consecutive prefix reaching the full-period classes: {dict(sorted(horizon.items()))}',
        horizon == Counter({3: 1, 5: 332, 6: 120, 7: 6, 8: 3}))


def main():
    F1()
    C1()
    C2()
    parts = seven_block_partitions()
    defic = C3_C4(parts)
    C5(parts)
    C6(parts, defic)
    C7()
    C8(parts)
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
