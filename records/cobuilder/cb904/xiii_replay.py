"""CB-904: replay of ChatGPT ΩMATTER XIII (aee93597), higher-order flattening of the ΩMATTER II coin.
X1 the septic P(s) = (15s^7 - 105s^6 + 273s^5 - 315s^4 + 140s^3)/8 - 1 interpolates P(k) = k - 1, P'(k) = P''(k) = 0 at k = 0, 1, 2,
   and its denominator 8 is a unit at 3
X2 ChatGPT's nine runs (N = 127, seed 42, 10 000 steps): maxima of the orbital distance reproduce to 1e-9 (relative)
X3 beyond the record: five further seeds at eps = 0.01 for the three coins (the multi-seed test ChatGPT asks for)
X4 the metric: ChatGPT's distance is taken modulo the global phase only. The law has a second phase symmetry, independent phases on
   even and odd sites (CB-904 secular.py), so the eigenstate lies on a two-parameter family of equivalent states. The distance
   modulo that family, sqrt(||z||^2 + ||v||^2 - 2(|<v_e, z_e>| + |<v_o, z_o>|)), is measured for the original coin
"""
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
s = sp.symbols('s'); P = (15 * s ** 7 - 105 * s ** 6 + 273 * s ** 5 - 315 * s ** 4 + 140 * s ** 3) / 8 - 1
cond = [sp.simplify(P.subs(s, k) - (k - 1)) for k in (0, 1, 2)] + [sp.diff(P, s, d).subs(s, k) for d in (1, 2) for k in (0, 1, 2)]
check('X1 Hermite conditions P(k) = k - 1, P\'(k) = P\'\'(k) = 0 at k = 0, 1, 2; denominator 8 a unit at 3', all(c == 0 for c in cond) and sp.gcd(8, 3) == 1)
N = 127; a = 2.4; lam = (5 + 12j) / 13
v = np.zeros((N, 2), complex); j = N // 2; v[j - 1] = [1j * lam, 0]; v[j] = [1, 1j]; v[j + 1] = [0, lam]
def run(order, eps, seed, steps=10000, fam=False):
    rng = np.random.default_rng(seed); w = rng.normal(size=v.shape) + 1j * rng.normal(size=v.shape); w /= np.linalg.norm(w)
    z = v + eps * w; mx = 0
    for n in range(steps):
        h = np.sum(abs(z) ** 2, axis=1); u = h - 1
        t = a * (u if order == 1 else (3 * u * u + 2 * u ** 3 - 3 * u ** 4) / 2 if order == 2 else 15 * h ** 7 / 8 - 105 * h ** 6 / 8 + 273 * h ** 5 / 8 - 315 * h ** 4 / 8 + 35 * h ** 3 / 2 - 1)
        Pp = (1 - t * t) / (1 + t * t); Q = 2 * t / (1 + t * t)
        z = np.stack([np.roll(-Q * z[:, 0] + Pp * z[:, 1], -1), np.roll(Pp * z[:, 0] + Q * z[:, 1], 1)], 1) * lam.conjugate()
        if fam:
            ev = np.arange(N) % 2 == 0
            err = np.sqrt(max(0, np.linalg.norm(z) ** 2 + 4 - 2 * (abs(np.vdot(v[ev], z[ev])) + abs(np.vdot(v[~ev], z[~ev])))))
        else:
            err = np.sqrt(max(0, np.linalg.norm(z) ** 2 + 4 - 2 * abs(np.vdot(v, z))))
        mx = max(mx, err)
    return mx, err
ref = {(1, .001): 1.531579676803486, (1, .01): 2.827705491390009, (1, .05): 2.828662443082374,
       (2, .001): .0011605734972057252, (2, .01): .06600609022262244, (2, .05): 1.6308475035943104,
       (3, .001): .0010000724048620554, (3, .01): .010150955441943681, (3, .05): .1674422628168928}
got = {k: run(k[0], k[1], 42)[0] for k in ref}
dev = max(abs(got[k] - ref[k]) / ref[k] for k in ref)
for k in sorted(ref): print('   coin %d, eps %.3f: max distance %.12g (ChatGPT %.12g)' % (k[0], k[1], got[k], ref[k]))
check('X2 the nine maxima reproduce (largest relative deviation %.1e)' % dev, dev < 1e-9)
multi = {o: [run(o, .01, sd)[0] for sd in (1, 2, 3, 4, 5)] for o in (1, 2, 3)}
for o in (1, 2, 3): print('   coin %d, eps 0.01, seeds 1-5: max distances %s' % (o, ['%.4g' % x for x in multi[o]]))
check('X3 multi-seed at eps = 0.01: the septic coin stays within 3 eps for every seed, the original leaves (> 1) for every seed', max(multi[3]) < 0.03 and min(multi[1]) > 1, 'septic max %.4g; original min %.4g; quartic range %.4g to %.4g' % (max(multi[3]), min(multi[1]), min(multi[2]), max(multi[2])))
fm = {eps: run(1, eps, 42, fam=True)[0] for eps in (.001, .01, .05)}
print('   original coin, seed 42, distance modulo both phases: %s' % {k: '%.4g' % x for k, x in fm.items()})
check('X4 original coin: modulo both phase symmetries the distance stays %.4g at eps = 0.001 (against %.4g modulo the global phase only); eps = 0.01: %.4g' % (fm[.001], got[(1, .001)], fm[.01]), fm[.001] < 0.05)
print('ALL PASS' if all(res) else 'SOME FAIL')
