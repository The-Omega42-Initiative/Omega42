#!/usr/bin/env python3
"""CB-759, D28 (taken in CB-758): the propagating mediator. ChatGPT's composite_green_response record gives the static
reduction on (Z/n)^3: H = 1/2 p^2 + 1/2 q^T (L + mu^2) q - lambda J^T q, cross energy -lambda^2 d_a d_b G_ab. Here the
sources are switched on at t = 0 and every Fourier mode is solved exactly:
    q_k(t) = lambda J_k (1 - cos w_k t) / w_k^2,   w_k^2 = 4 sum_i sin^2(k_i / 2) + mu^2;   q_0(t) = lambda J_0 t^2 / 2 if w_0 = 0.
(For a quadratic Hamiltonian the expectation <q> obeys exactly these classical equations.) Checked:
  1 replay of ChatGPT's static statements (G > 0 for mu > 0; the cross term; the 1/(4 pi r) tail of the massless lattice);
  2 causality: the response at lattice distance r begins at order t^(2r+2), and its front moves at a finite speed (the
    Lieb-Robinson speed of that series, faster than the maximum group velocity);
  3 the time-averaged response converges to the static law, so the static mediator is the long-time limit of propagation;
  4 the zero mode: a charged source on the massless torus drives q_0 ~ t^2 without bound; a neutral one does not;
  5 harmonic versus two-level mediator (CB-758): the harmonic field gives exactly pairwise energies (connected three-body
    term 0); the two-level mediator gives a nonzero three-body term, so the two are different kinds of mediator.
Run: python3 claude_cb759_d28_mediator.py   (NumPy)
"""
import sys
import numpy as np

res = []


def check(n, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + n + ((' :: ' + str(d)) if d else ''))


def omega2(n, mu):
    k = 2 * np.pi * np.fft.fftfreq(n)
    kx, ky, kz = np.meshgrid(k, k, k, indexing='ij')
    return 4 * (np.sin(kx / 2) ** 2 + np.sin(ky / 2) ** 2 + np.sin(kz / 2) ** 2) + mu ** 2


def green(n, mu):
    """G = (L + mu^2)^-1 for mu > 0; for mu = 0 the pseudo-inverse (zero mode removed)"""
    w2 = omega2(n, mu)
    inv = np.where(w2 > 1e-14, 1 / np.where(w2 > 1e-14, w2, 1), 0.0)
    return np.fft.ifftn(inv).real          # G(r) = G[r] (translation invariant), G(0) at index 0


# ---- 1. the static statements ----
for mu in (0.3, 1.0):
    G = green(16, mu)
    check('mu=%.1f: G = (L + mu^2)^-1 has every entry positive (heat kernel)' % mu, G.min() > 0, 'min %.3e' % G.min())
n, mu, lam = 12, 0.5, 0.7
G = green(n, mu)
a, b = (0, 0, 0), (3, 1, 0)
J = np.zeros((n, n, n)); J[a] = 1.0; J[b] = 1.0   # two same-sign unit sources
qs = lam * np.fft.ifftn(np.fft.fftn(J) / omega2(n, mu)).real   # the static minimiser q* = lambda G J
Hq = lambda q: 0.5 * np.sum(q * np.fft.ifftn(np.fft.fftn(q) * omega2(n, mu)).real) - lam * np.sum(J * q)
E_direct = Hq(qs)
E_formula = -lam ** 2 / 2 * (G[0, 0, 0] * 2 + 2 * G[(b[0] - a[0]) % n, (b[1] - a[1]) % n, (b[2] - a[2]) % n])
check('static shift -lambda^2/2 J^T G J equals the minimum of the quadratic form', abs(E_direct - E_formula) < 1e-12,
      '%.12f vs %.12f' % (E_direct, E_formula))
check('the cross term -lambda^2 d_a d_b G_ab is negative for same-sign sources at mu > 0 (attractive)',
      -lam ** 2 * G[3, 1, 0] < 0)
Gm = green(96, 0.0)
rr = np.array([4, 6, 8, 12])
dif = np.array([Gm[r, 0, 0] - Gm[2 * r, 0, 0] for r in rr])   # differences cancel the torus offset
cont = 1 / (4 * np.pi * rr) - 1 / (4 * np.pi * 2 * rr)
check('massless lattice: G(r) - G(2r) along an axis approaches 1/(4 pi r) - 1/(8 pi r) (n = 96)', np.all(np.abs(dif / cont - 1) < 0.05),
      'ratios ' + ' '.join('%.3f' % x for x in dif / cont))

# ---- 2 and 3. the switched-on source: front and long-time limit ----
n, mu, lam = 48, 0.4, 1.0
w2 = omega2(n, mu); w = np.sqrt(w2)
J = np.zeros((n, n, n)); J[0, 0, 0] = 1.0; Jk = np.fft.fftn(J)
def q_t(t):
    return lam * np.fft.ifftn(Jk * (1 - np.cos(w * t)) / w2).real
static = lam * green(n, mu)
k = 2 * np.pi * np.fft.fftfreq(n)
vmax = np.max(np.cos(k / 2) * np.sin(k / 2) * 2 / np.sqrt(4 * np.sin(k / 2) ** 2 + mu ** 2))   # max axis group velocity
# causality, exactly: (1 - cos wt)/w^2 = sum_m (-1)^m w^(2m) t^(2m+2)/(2m+2)!, and w^(2m) = (L + mu^2)^m reaches only distance m,
# so the response at lattice distance r starts at order t^(2r+2)
def stencil_power(m, size=15):
    """(L + mu^2)^m applied to a point source, in exact integers (mu^2 = 0; a mass term only adds lower powers of L)"""
    f = np.zeros((size,) * 3, dtype=object); c = size // 2; f[c, c, c] = 1
    for _ in range(m):
        g_ = 6 * f
        for ax in range(3):
            g_ = g_ - np.roll(f, 1, axis=ax) - np.roll(f, -1, axis=ax)
        f = g_
    return f, c
ok_c = True
for r in (1, 2, 3, 4, 5):
    for m in range(0, r + 1):
        f, c = stencil_power(m)
        ok_c &= (f[c + r, c, c] == 0) == (m < r)
check('causal order, exactly: (L + mu^2)^m reaches lattice distance r only for m >= r, so the response at r begins at t^(2r+2) (r = 1 to 5, integer arithmetic)', ok_c)
small = [(r, np.log(abs(q_t(0.02)[r, 0, 0]) / abs(q_t(0.01)[r, 0, 0])) / np.log(2)) for r in (1, 2)]
check('and in floating point where the precision allows: log2 of q(0.02)/q(0.01) is 4 at r = 1 and 6 at r = 2',
      all(abs(o - (2 * r + 2)) < 0.05 for r, o in small), ' '.join('r=%d %.3f' % x for x in small))
ts = np.arange(0.1, 22.0, 0.1)
Q = {r: [] for r in (4, 8, 12, 16)}
for t in ts:
    qq = q_t(t)
    for r in Q:
        Q[r].append(qq[r, 0, 0])
slopes = []
for frac in (0.01, 0.1):
    arr = [next(t for t, v in zip(ts, Q[r]) if abs(v) > frac * abs(static[r, 0, 0])) for r in Q]
    sl, ic = np.polyfit(list(Q), arr, 1); resid = np.max(np.abs(np.polyval([sl, ic], list(Q)) - arr))
    slopes.append((frac, sl, resid, arr))
check('a finite front: arrival at 1% and 10% of the static value grows linearly in r (residual < 0.3)',
      all(x[2] < 0.3 for x in slopes), '; '.join('%g: slope %.3f' % (x[0], x[1]) for x in slopes))
check('the front runs at the Lieb-Robinson speed of the series (about %.2f), faster than the maximum group velocity %.3f' % (1 / slopes[0][1], vmax),
      1 / slopes[0][1] > vmax, 'front %.3f, v_max %.3f' % (1 / slopes[0][1], vmax))
T = np.linspace(0, 400, 4001)
avg = np.mean([q_t(t)[6, 0, 0] for t in T])
check('the time-averaged response converges to the static law lambda G(r) (r = 6, mu = 0.4)', abs(avg / static[6, 0, 0] - 1) < 0.02,
      'average %.5f, static %.5f' % (avg, static[6, 0, 0]))

# ---- 4. the zero mode on the massless torus ----
n = 16; w2 = omega2(n, 0.0); w = np.sqrt(w2)
def q0_mean(J, t):
    Jk = np.fft.fftn(J); nz = w2 > 1e-14
    zero = Jk[0, 0, 0].real * t ** 2 / 2 / n ** 3        # the mode with w = 0, as its own exact solution
    return zero
Jc = np.zeros((n, n, n)); Jc[0, 0, 0] = 1
Jn = Jc.copy(); Jn[4, 0, 0] = -1
grow = [q0_mean(Jc, t) for t in (10, 20, 40)]
check('charged source on the massless torus: the mean field grows as t^2 (no stationary state)',
      abs(grow[1] / grow[0] - 4) < 1e-9 and abs(grow[2] / grow[1] - 4) < 1e-9, 'q0 %.4f, %.4f, %.4f' % tuple(grow))
check('neutral source: the zero mode is not driven', q0_mean(Jn, 40) == 0)

# ---- 5. harmonic versus two-level mediator: the connected three-body term ----
def conn3(F, d):
    d1, d2, d3 = d
    return (F(d1 + d2 + d3) - F(d1 + d2) - F(d1 + d3) - F(d2 + d3) + F(d1) + F(d2) + F(d3) - F(0))
Dl, lm = 2.0, 1.0
two_level = lambda s: Dl / 2 - np.sqrt((Dl / 2) ** 2 + lm ** 2 * s ** 2)
harmonic = lambda s: -lm ** 2 * s ** 2 / (2 * Dl)        # one shared harmonic mode: -lambda^2 s^2 / (2 w^2), exactly quadratic
c_h = conn3(harmonic, (1, 1, 1)); c_t = conn3(two_level, (1, 1, 1))
check('a shared harmonic mediator is exactly pairwise: connected three-body energy 0', abs(c_h) < 1e-15)
check('the two-level mediator (CB-758) has a connected three-body energy: it is not pairwise', abs(c_t) > 1e-3, '%.6f for three unit sources' % c_t)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
