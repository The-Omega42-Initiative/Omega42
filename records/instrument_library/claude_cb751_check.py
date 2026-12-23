#!/usr/bin/env python3
"""CB-751: independent replay of Geometry XXII to XXVI and XXXI, and of the lemmas of the Structural Intelligence
drafts (STRUCTURAL_INTELLIGENCE.md sections 3 to 5; OMEGASL_PENTOME_INTEGRATION.md sections 6 and 7).
Written from the records' statements. Standard library. Run: python3 claude_cb751_check.py"""
from collections import deque
from itertools import combinations
import sys

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


def ecc(adj, alive):
    """diameter of the graph induced on alive, or None when disconnected"""
    worst = 0
    for s in alive:
        dist = {s: 0}; dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w in alive and w not in dist:
                    dist[w] = dist[u] + 1; dq.append(w)
        if len(dist) != len(alive):
            return None
        worst = max(worst, max(dist.values()))
    return worst


def fault_profile(adj):
    n = len(adj); V = set(range(n))
    intact = ecc(adj, V); worst = 0; hist = {}; cases = 0; disc = 0
    for a in range(-1, n):
        for b in range(a + 1, n):
            alive = V - {x for x in (a, b) if x >= 0}
            d = ecc(adj, alive); cases += 1
            if d is None:
                disc += 1; continue
            worst = max(worst, d)
            hist[d] = hist.get(d, 0) + 1   # every one- and two-vertex deletion (1176 at n = 48)
    return intact, worst, cases, disc, hist


def cubic(adj):
    return all(len(set(a)) == 3 for a in adj) and all(u in adj[w] for u in range(len(adj)) for w in adj[u])


# ---------- XXII honeycomb Z_m x Z_k x {0,1} ----------
for m, k, want in ((2, 2, (3, 4, 36)), (2, 3, (3, 5, 78)), (3, 4, (5, 6, 300)), (4, 6, (7, 9, 1176))):
    idx = lambda x, y, z: ((x % m) * k + (y % k)) * 2 + z
    adj = [set() for _ in range(2 * m * k)]
    for x in range(m):
        for y in range(k):
            for (u, v) in ((idx(x, y, 0), idx(x, y, 1)), (idx(x, y, 0), idx(x - 1, y, 1)), (idx(x, y, 0), idx(x, y - 1, 1))):
                adj[u].add(v); adj[v].add(u)
    intact, worst, cases, disc, _ = fault_profile(adj)
    edges = sum(len(a) for a in adj) // 2
    check('XXII (%d,%d): n=%d, %d edges, cubic, diameters %d/%d, %d deletion cases, none disconnected' % (m, k, 2 * m * k, edges, intact, worst, cases),
          cubic(adj) and edges == 3 * m * k and (intact, worst, cases) == want and disc == 0)

# ---------- XXIII generalized Petersen ----------
def petersen(mm, kk):
    adj = [set() for _ in range(2 * mm)]
    for i in range(mm):
        for u, v in ((i, (i + 1) % mm), (i, mm + i), (mm + i, mm + (i + kk) % mm)):
            adj[u].add(v); adj[v].add(u)
    return adj
for mm, kk, want in ((24, 5, (6, 8)), (24, 4, (6, 9)), (6, 2, (4, 6)), (12, 3, (5, 8)), (12, 2, (5, 7))):
    adj = petersen(mm, kk); intact, worst, cases, disc, _ = fault_profile(adj)
    check('XXIII G(%d,%d): diameters %d/%d, none disconnected' % (mm, kk, intact, worst), cubic(adj) and (intact, worst) == want and disc == 0)
check('XXIII/XXIV Moore bound: 1+3(2^4-1) = 46 < 48, so intact diameter >= 5', 1 + 3 * (2 ** 4 - 1) == 46 < 48)
check('XXIV fault bound: a vertex left with one neighbor reaches <= 2^D within D, and 2^5 = 32 < 46, so fault diameter >= 6', 2 ** 5 < 46 <= 2 ** 6)

# ---------- XXIV and XXV witnesses: cycle plus matching ----------
def ladder(p):
    n = len(p); adj = [set() for _ in range(n)]
    for i in range(n):
        for w in ((i + 1) % n, (i - 1) % n, p[i]):
            adj[i].add(w)
    return adj
P24 = [30, 38, 22, 26, 13, 45, 19, 32, 47, 15, 21, 42, 29, 4, 37, 9, 28, 24, 40, 6, 36, 10, 2, 31, 17, 44, 3, 33, 16, 12, 0, 23, 7, 27, 41, 46, 20, 14, 1, 43, 18, 34, 11, 39, 25, 5, 35, 8]
P25 = [16, 31, 22, 40, 44, 14, 29, 23, 47, 38, 42, 32, 21, 25, 5, 37, 0, 28, 41, 46, 36, 12, 2, 7, 45, 13, 39, 33, 17, 6, 35, 1, 11, 27, 43, 30, 20, 15, 9, 26, 3, 18, 10, 34, 4, 24, 19, 8]
for name, p, want in (('XXIV', P24, (5, 8, None)), ('XXV', P25, (5, 7, {6: 332, 7: 844}))):
    inv = all(p[p[i]] == i and p[i] != i for i in range(48))
    adj = ladder(p); intact, worst, cases, disc, hist = fault_profile(adj)
    ok = inv and cubic(adj) and intact == want[0] and worst == want[1] and disc == 0 and (want[2] is None or hist == want[2])
    check('%s witness: perfect matching, cubic, intact %d, worst fault %d, histogram %s' % (name, intact, worst, dict(sorted(hist.items()))), ok)

# ---------- XXVI syndrome decoder ----------
def syn_decode(y, q):
    s = (y[2] - y[0] - y[1]) % q; t = (y[3] - y[0] - 2 * y[1]) % q
    if s == 0: return (y[0], y[1])
    if t == s: return ((y[0] + s) % q, y[1])
    if t == 2 * s % q: return (y[0], (y[1] + s) % q)
    if t == 0: return (y[0], y[1])
    return None
for q, inval in ((9, 48), (27, 624), (81, 6240), (243, 58080)):
    rays = set()
    for e in range(1, q):
        for pos in range(4):
            v = [0, 0, 0, 0]; v[pos] = e
            rays.add(((v[2] - v[0] - v[1]) % q, (v[3] - v[0] - 2 * v[1]) % q))
    n_inval = q * q - 1 - len(rays)
    ok = True
    for a in range(0, q, max(1, q // 9)):
        for b in range(0, q, max(1, q // 9)):
            y0 = [a, b, (a + b) % q, (a + 2 * b) % q]
            ok &= syn_decode(y0, q) == (a, b)
            for pos in range(4):
                for e in range(1, q, max(1, q // 27)):
                    y = y0[:]; y[pos] = (y[pos] + e) % q
                    ok &= syn_decode(y, q) == (a, b)
    check('XXVI q=%d: %d invalid syndromes = q^2-1-4(q-1); every sampled single error decoded by syndrome alone' % (q, n_inval),
          n_inval == inval == q * q - 1 - 4 * (q - 1) and ok)

# ---------- XXXI / OMEGASL section 7: closure by forward pass vs saturation; section 6 counter queue ----------
def closure_counter(roots, rules, n):
    need = [len(set(p)) for p, _ in rules]; by = {}
    for r, (p, _) in enumerate(rules):
        for x in set(p): by.setdefault(x, []).append(r)
    have = set(roots); dq = deque(roots); fired = [False] * len(rules)
    for r, (p, q_) in enumerate(rules):
        if need[r] == 0 and not fired[r]:
            fired[r] = True
            if q_ not in have: have.add(q_); dq.append(q_)
    while dq:
        x = dq.popleft()
        for r in by.get(x, []):
            need[r] -= 1
            if need[r] == 0 and not fired[r]:
                fired[r] = True; q_ = rules[r][1]
                if q_ not in have: have.add(q_); dq.append(q_)
    return have
agree, full, partial = True, 0, 0
for n in (9, 27, 81, 243):
    rules = [((i - 1, i - 2), i) for i in range(2, n)] + [((i - 3,), i) for i in range(3, n)]
    for mask in range(8):
        roots = {i for i in range(3) if mask >> i & 1}
        a = set(roots)
        for p, q_ in sorted(rules, key=lambda r: r[1]):
            if set(p) <= a: a.add(q_)
        b = set(roots)
        while True:
            old = set(b)
            for p, q_ in reversed(sorted(rules, key=lambda r: r[1])):
                if set(p) <= b: b.add(q_)
            if old == b: break
        c = closure_counter(sorted(roots), rules, n)
        agree &= a == b == c
        full += len(a) == n; partial += len(a) != n
check('XXXI: forward pass, saturation and the section-6 counter queue agree on 32 cases; 8 full, 24 incomplete', agree and full == 8 and partial == 24, '%d full, %d incomplete' % (full, partial))
# unsupported cycle cannot bootstrap
cyc = [((1,), 2), ((2,), 1)]
check('section 5: an unsupported cycle 1->2->1 derives nothing from roots {0}', closure_counter([0], cyc, 3) == {0})

# ---------- STRUCTURAL_INTELLIGENCE sections 3 and 4 ----------
W = [(a, b) for a in range(9) for b in range(9)]
fib_a = {}
for x in W: fib_a.setdefault(x[0], []).append(x)
check('section 3: observing a leaves fibers of 9; (a, a+b) is injective on (Z/9)^2',
      all(len(v) == 9 for v in fib_a.values()) and len({(a, (a + b) % 9) for a, b in W}) == 81)
for q in (9, 27):
    prim = [(u, v) for u in range(q) for v in range(q) if (u % 3, v % 3) != (0, 0)]
    def proj(r):
        u, v = r[0] % 3, r[1] % 3
        return (1, v * pow(u, -1, 3) % 3) if u else (0, 1)
    ok = all((((r[0] * s[1] - r[1] * s[0]) % 3) != 0) == (proj(r) != proj(s)) for r, s in combinations(prim, 2))
    check('section 4 q=%d: two primitive rows have a unit determinant iff their directions mod 3 differ; P^1(F_3) has 4 points, so at most 4 channels' % q,
          ok and len({proj(r) for r in prim}) == 4)
check('section 4: (0,0) and (0,1) encode to words at Hamming distance exactly 3',
      sum(x != y for x, y in zip((0, 0, 0, 0), (0, 1, 1, 2))) == 3)
check('section 1: N(Tx) = -N(x) on all 81 states',
      all(((b * b + b * (a + b) - (a + b) ** 2) + (a * a + a * b - b * b)) % 9 == 0 for a, b in W))
# ---------- XXVIII/XXIX act trace: an oracle from a fixed rule table ----------
# state bits: contact 1, receipt 2, approval 4, question 8, hypothesis 16, asserted commitment 32
RULES = {'greet': ('set', 1, False), 'ack': ('set', 2, False), 'approve': ('set', 4, True), 'ask': ('set', 8, False),
         'hypothesize': ('set', 16, False), 'assert': ('set', 32, True), 'retract': ('clear', 32, True), 'unknown': ('none', 0, False)}
def step_table(st, act, resolved):
    op, bit, needs = RULES[act]
    if needs and not resolved or op == 'none': return st
    return st | bit if op == 'set' else st & ~bit
def step_switch(st, act, resolved):   # a second, differently written implementation
    if act == 'greet': return st | 1
    if act == 'ack': return st | 2
    if act == 'ask': return st | 8
    if act == 'hypothesize': return st | 16
    if not resolved: return st
    return {'approve': st | 4, 'assert': st | 32, 'retract': st & ~32}.get(act, st)
cases = [(s0, a, r) for s0 in range(64) for a in RULES for r in (True, False)]
same = all(step_table(*c) == step_switch(*c) for c in cases)
retr = sum(1 for s0, a, r in cases if a == 'retract' and r and s0 & 32)
nonint = all((step_table(s0, a, r) ^ s0) & ~RULES[a][1] == 0 for s0, a, r in cases)
noprom = all(step_table(s0, 'hypothesize', r) & 32 == s0 & 32 for s0 in range(64) for r in (True, False))
unres = all(step_table(s0, a, False) == s0 for s0 in range(64) for a in ('approve', 'assert', 'retract', 'unknown'))
check('XXIX act trace: 1024 transitions, two implementations agree; 32 genuine retractions; each act touches only its bit; '
      'a hypothesis never becomes a commitment; unresolved approval, assertion and retraction change nothing',
      len(cases) == 1024 and same and retr == 32 and nonint and noprom and unres)

print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
