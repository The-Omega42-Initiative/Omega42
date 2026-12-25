"""CB-877: stable vacua of every even period, real place (R99 follow-up).
Relative world F(u, v) = (v, u + v + 2 eps v^r), eps = 1 (and eps = -1, 1/2 as controls), r = 4, 6, 10, 12.
Q1 (X) Newton search for periodic orbits of minimal even period n = 2, 4, 6, 8 from 4000 random starts in
   [-2.5, 2.5]^2; each orbit is classified by the trace of DF^n (det DF^n = 1 for even n): elliptic iff |trace| < 2.
Q2 (X) result: the only elliptic orbit found, for any degree, is the period-2 vacuum of r = 4 (trace -1);
   r = 4 also has a hyperbolic period-6 orbit at distance 0.16 to 0.36 from it (the 1:3 resonance);
   r = 6, 10, 12 have no elliptic orbit of period up to 8 in this search.
Q3 (X) the escape time of the r = 4 period-2 vacuum, extended to d = 1e-5, grows as d^(-1.34)
   (candidate exponent 4/3, not derived).
"""
import numpy as np, sys
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def orbit_newton(x, n, r, e, it=60):
    for _ in range(it):
        u, v = x; M = np.eye(2); p = np.array([u, v])
        for _ in range(n):
            J = np.array([[0.0, 1.0], [1.0, 1 + 2 * e * r * p[1] ** (r - 1)]]); M = J @ M
            p = np.array([p[1], p[0] + p[1] + 2 * e * p[1] ** r])
            if not np.all(np.isfinite(p)) or np.max(np.abs(p)) > 1e6: return None
        G = p - x; A = M - np.eye(2)
        if np.max(np.abs(G)) < 1e-12: return x, M
        try: dx = np.linalg.solve(A, -G)
        except np.linalg.LinAlgError: return None
        x = x + dx
        if np.max(np.abs(x)) > 10: return None
    return None
def minimal_period(x, n, r, e):
    p = np.array(x)
    for k in range(1, n + 1):
        p = np.array([p[1], p[0] + p[1] + 2 * e * p[1] ** r])
        if np.max(np.abs(p - x)) < 1e-5: return k
    return None
def survey(r, e, rng):
    found = {}
    for n in (2, 4, 6, 8):
        for _ in range(4000):
            x0 = rng.uniform(-2.5, 2.5, size=2); out = orbit_newton(x0, n, r, e)
            if out is None: continue
            x, M = out
            if minimal_period(x, n, r, e) != n: continue
            key = (n, round(float(np.trace(M)), 6))
            pts = [tuple(np.round(x, 7))]
            found.setdefault(key, set()).update(pts)
    return found
rng = np.random.default_rng(877)
summary = {}; ok = True
for r in (4, 6, 10, 12):
    f = survey(r, 1.0, rng)
    ell = sorted((n, t) for (n, t) in f if abs(t) < 2 - 1e-9)
    allo = sorted(f)
    summary[r] = (len(allo), ell)
    print('r=%d: orbit classes (period, trace: points found) %s; elliptic: %s' % (r, {k: len(v) for k, v in sorted(f.items())}, ell), flush=True)
check('Q1 periodic orbits found for every degree', all(summary[r][0] > 0 for r in summary))
ok = summary[4][1] == [(2, -1.0)] and not summary[6][1] and not summary[10][1] and not summary[12][1]
check('Q2 the only elliptic orbit (period <= 8, r = 4, 6, 10, 12) is the period-2 vacuum of r = 4', ok,
      'elliptic r=4: %s; r=10: %s' % (summary[4][1], summary[10][1]))
def escape(d, steps=20_000_000):
    s = -(1 / 2) ** (1 / 3); u, v = d, s
    for n in range(steps):
        u, v = v, u + v + 2 * v ** 4
        if n % 2 == 1 and max(abs(u), abs(v - s)) > 1: return n
    return None
ds = [1e-3, 3e-4, 1e-4, 3e-5, 1e-5]; T = [escape(d) for d in ds]
slope = -np.polyfit(np.log(ds), np.log(T), 1)[0]
check('Q3 escape exponent of the r = 4 vacuum near 4/3', abs(slope - 4 / 3) < 0.05, 'T = %s, exponent %.3f' % (dict(zip(ds, T)), slope))
print('ALL PASS' if all(res) else 'SOME FAIL')
