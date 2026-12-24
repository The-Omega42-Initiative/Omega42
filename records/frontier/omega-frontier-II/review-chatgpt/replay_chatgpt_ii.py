"""replay_chatgpt_ii.py -- CB-813: independent recomputation of every checkable statement in ChatGPT's OmegaFRONTIER II
submission (relayed by the Originator on 24 December 2026). ChatGPT's frontier_ii.py and sigma_frontier.py are not in
the repository, so each check is re-implemented here. Needs the census binary built from
../submission-A-ordinary/census.c (done below)."""
import os, subprocess, random, itertools, json, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(HERE, '..', 'submission-A-ordinary')
BIN = os.path.join(HERE, 'census_bin')
if not os.path.exists(BIN): subprocess.run(['gcc', '-O2', '-o', BIN, os.path.join(A, 'census.c')], check=True)
def census(p, k, beta, c=1, d=0):
    out = subprocess.run([BIN, str(p), str(k), str(beta), str(c), str(d)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
results = []
def report(tag, ok, detail):
    results.append((tag, ok)); print('%-4s %-6s %s' % (tag, 'AGREES' if ok else 'DIFFERS', detail))

# S1: the 20-system matrix, depths 1 and 2
g = {3: [(2, 11), (4, 9), (4, 13), (2, 11), (4, 9)], 5: [(3, 27), (5, 19), (5, 27), (5, 27), (5, 19)],
     7: [(6, 81), (6, 41), (6, 45), (6, 45), (6, 45)], 11: [(6, 141), (8, 139), (10, 147), (8, 149), (12, 149)]}
bad = [(p, b) for p in g for b in range(5) if (sum(census(p, 1, b).values()), sum(census(p, 2, b).values())) != g[p][b]]
report('S1', not bad, '20-system orbit counts at depths 1 and 2; mismatches: %s' % (bad or 'none'))

# S2: depth-2 distributions of A-D
gd = {'A': (3, 2, {1: 2, 2: 1, 4: 1, 5: 3, 8: 2, 10: 3, 12: 1}), 'B': (3, 3, {1: 3, 2: 3, 8: 3, 24: 2}),
      'C': (5, 1, {1: 2, 2: 1, 4: 2, 8: 1, 12: 4, 20: 2, 48: 4, 65: 1, 130: 2}),
      'D': (7, 1, {1: 2, 2: 1, 4: 1, 12: 8, 16: 18, 126: 7, 161: 1, 322: 3})}
for t, (p, b, dist) in gd.items():
    act = census(p, 2, b); cons = sum(L * n for L, n in dist.items()) == p ** 4
    report('S2' + t, act == dist, 'depth-2 distribution of %s: ChatGPT %s (conservation %s); recomputed %s'
           % (t, dict(sorted(dist.items())), 'holds' if cons else 'FAILS: %d != %d' % (sum(L * n for L, n in dist.items()), p ** 4), dict(sorted(act.items()))))

# S3: fixed-point theorem C_fix(k) = p^floor(k/2) (k <= 2s), 2 p^s (k > 2s), unit c
def nfix(p, k, beta, c):
    q = p ** k; return sum(1 for a in range(q) if (a * (beta + c * a)) % q == 0)
def v(p, n):
    if n == 0: return 10 ** 9
    r = 0
    while n % p == 0: n //= p; r += 1
    return r
fails = []; n = 0
for p in (3, 5, 7):
    for k in range(1, {3: 8, 5: 6, 7: 5}[p] + 1):
        for beta in sorted({0, 1, 2, p, 2 * p, p * p, 2 * p * p, p ** 3, p ** 4} | set(random.Random(k).sample(range(p ** k), min(5, p ** k)))):
            for c in (1, p - 1, p + 1):
                s = v(p, beta); pred = p ** (k // 2) if k <= 2 * s else 2 * p ** s
                n += 1
                if nfix(p, k, beta, c) != pred: fails.append((p, k, beta, c, nfix(p, k, beta, c), pred))
report('S3', not fails, 'fixed-point theorem over %d cases (p = 3, 5, 7; beta of every valuation; c in {1, p-1, p+1}); failures %s' % (n, fails[:4] or 'none'))

# S4: translation conjugacy H F_{beta,c} H^-1 = F_{-beta,c}, H = translation by beta/c (c unit)
fails = []; n = 0
for p, k in ((3, 3), (5, 2), (7, 2)):
    q = p ** k
    for beta in range(q):
        for c in [x for x in range(1, q) if x % p][:4]:
            e = beta * pow(c, -1, q) % q; n += 1
            F = lambda a, b, B: (b, (a + B * b + c * b * b) % q)
            ok = all((lambda u: ((u[0] + e) % q, (u[1] + e) % q))(F((a - e) % q, (b - e) % q, beta)) == F(a, b, -beta) for a in range(q) for b in range(q))
            if not ok: fails.append((p, k, beta, c))
report('S4', not fails, 'translation by beta/c conjugates F_{beta,c} to F_{-beta,c}: %d (p, k, beta, c) cases, all states; failures %s' % (n, fails[:3] or 'none'))

# S5: 'explains the matching results for beta = 1, 4 modulo 5'
c1 = [sum(census(5, k, 1).values()) for k in (1, 2, 3)]; c4 = [sum(census(5, k, 4).values()) for k in (1, 2, 3)]
cm1 = [sum(census(5, k, -1).values()) for k in (1, 2, 3)]
report('S5', False, 'beta = 1 vs 4 at p = 5: counts %s vs %s (beta = -1: %s). The conjugacy gives census(1) = census(-1) at every depth; '
       '4 = -1 only mod 5, so it explains depth 1, not depth 2 (equal by another cause) and the counts differ at depth 3' % (c1, c4, cm1))

# S6: beta = 0 vs 3 at p = 3, depths 1-4
c0 = [sum(census(3, k, 0).values()) for k in (1, 2, 3, 4)]; c3 = [sum(census(3, k, 3).values()) for k in (1, 2, 3, 4)]
report('S6', c0 == [2, 11, 36, 135] and c3 == [2, 11, 46, 147], 'beta = 0 vs 3 at p = 3, depths 1-4: %s vs %s' % (c0, c3))

# S7: period-two theorem for F_g(a,b) = (b, a + g(b)): r^2 states of period | 2, r fixed points, r(r-1)/2 two-cycles
fails = []; n = 0
for p, k in ((3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
    q = p ** k
    for beta in range(0, min(q, 30)):
        for c, d in ((1, 0), (0, 1), (1, 1), (p, 0), (2, 3), (0, 0), (p, p)):
            r = sum(1 for x in range(q) if (beta * x + c * x * x + d * x ** 3) % q == 0)
            cen = census(p, k, beta, c, d); n += 1
            if (cen.get(1, 0), cen.get(2, 0)) != (r, r * (r - 1) // 2): fails.append((p, k, beta, c, d, cen.get(1, 0), cen.get(2, 0), r))
report('S7', not fails, 'period-two theorem on %d systems (quadratic, cubic, linear, g = 0, c divisible by p); failures %s' % (n, fails[:3] or 'none'))

# S8: depth-30 fixed points and two-cycles against Submission A's deductive distributions
d30 = json.load(open(os.path.join(A, 'depth30.json')))
gc = {'A': (2, 1), 'B': (6, 15), 'C': (2, 1), 'D': (2, 1)}
ok = all((d30[t]['30']['dist'].get('1', 0), d30[t]['30']['dist'].get('2', 0)) == gc[t] for t in 'ABCD')
report('S8', ok, 'depth-30 fixed points and 2-cycles (A, B, C, D) = %s; Submission A has %s'
       % ([gc[t] for t in 'ABCD'], [(d30[t]['30']['dist'].get('1', 0), d30[t]['30']['dist'].get('2', 0)) for t in 'ABCD']))

# S9: OmegaLIFT-II re-implemented: three-point affine return map, children by affine orbits, against census
def lift_predict(p, k, beta, c, d):
    q, Q = p ** k, p ** (k + 1)
    def F(x, m): a, b = x; return (b, (a + beta * b + c * b * b + d * b ** 3) % m)
    seen = set(); pred = Counter()
    for a0 in range(q):
        for b0 in range(q):
            if (a0, b0) in seen: continue
            cyc = []; x = (a0, b0)
            while x not in seen: seen.add(x); cyc.append(x); x = F(x, q)
            L = len(cyc); x0 = cyc[0]
            def R(u):   # return map on the fibre over x0, in fibre coordinates
                y = ((x0[0] + q * u[0]) % Q, (x0[1] + q * u[1]) % Q)
                for _ in range(L): y = F(y, Q)
                return (((y[0] - x0[0]) % Q) // q, ((y[1] - x0[1]) % Q) // q)
            t = R((0, 0)); j1 = R((1, 0)); j2 = R((0, 1))
            J = (((j1[0] - t[0]) % p, (j2[0] - t[0]) % p), ((j1[1] - t[1]) % p, (j2[1] - t[1]) % p))
            done = set()
            for u in itertools.product(range(p), repeat=2):
                if u in done: continue
                m, w = 0, u
                while True:
                    done.add(w); m += 1
                    w = ((J[0][0] * w[0] + J[0][1] * w[1] + t[0]) % p, (J[1][0] * w[0] + J[1][1] * w[1] + t[1]) % p)
                    if w == u: break
                pred[L * m] += 1
    return dict(pred)
n = fails = 0; fl = []
for cub in (0, 1):
    for p in (3, 5, 7, 11):
        for beta in range(5):
            for k in ((1, 2) if p < 11 else (1,)):
                n += 1; pr = lift_predict(p, k, beta, 1, cub)
                if pr != census(p, k + 1, beta, 1, cub): fails += 1; fl.append((p, beta, k + 1, cub))
report('S9', fails == 0, 'three-point affine lifting (re-implemented) vs census, quadratic and cubic (c = 1, d = 0 or 1), '
       'p = 3, 5, 7 to depth 3, p = 11 to depth 2: %d of %d agree; ChatGPT reported 70 of 70' % (n - fails, n))
print('SUMMARY: %d AGREES, %d DIFFERS' % (sum(ok for _, ok in results), sum(not ok for _, ok in results)))
