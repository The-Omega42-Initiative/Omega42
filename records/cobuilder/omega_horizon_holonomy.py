"""CB-180 and CB-181 (Claude, 7 December 2026): the defined horizon-entropy test and native holonomy.
Explicit tests, no asserts (same result under python -O). Needs numpy only. About 15 s.

CB-180, defined as ChatGPT asked (multiplicity is not entropy; define embedding, accessibility, area, limit):
 - Embedding: a free scalar field on the sites of W_k = (Z/3^k)^2; one oscillator per site.
 - Coupling: quadratic, translation-invariant, with connection set S; the energy is
   1/2 sum p^2 + 1/2 mu^2 sum phi^2 + 1/2 c sum_{x, s in S} (phi_x - phi_{x+s})^2 / 2.
 - Accessibility: an observer holds an r x r block of sites; the rest is behind its boundary.
 - Entropy: von Neumann entropy of the block in the ground state (Gaussian; from the correlation matrices),
   which is a genuine entropy, not a count of configurations.
 - Area: the block's boundary, proportional to r (the lattice is two-dimensional); volume: r^2.
 - Limit: deepen the tower (k = 4, 5) at fixed block sizes; fit S ~ r^alpha over the largest blocks.
   alpha near 1 is an area law, near 2 a volume law.
 Couplings: the local control (nearest neighbours; not invariant under the law) and two couplings that ARE
 invariant under the law (S one A-orbit, and a union of two; F-30 shows any such S is large), normalized to the
 same total strength as the control. Other unions of orbits, other region shapes and other masses are not covered. Result: the control obeys the area law (alpha = 1.0); the law-invariant couplings move
 toward a volume law as the tower deepens (alpha about 1.6 at k = 4 and above 1.9 at k = 5).

CB-181, native holonomy: transports that commute with the law (its powers) commute with one another, so every
plaquette built from them closes flat. The Galois reflection R, which keeps the form N, satisfies R A R = -A^(-1);
then [A^n, R] = (-1)^n A^(2n): plaquettes built from the law and its reflection carry holonomy, and every such
holonomy is a boost, quantized in steps of rapidity 2 ln(phi) on the plane of N (4 ln(phi) on the 3+1 module).
Run: python3 records/cobuilder/omega_horizon_holonomy.py
"""
from math import log, sqrt

import numpy as np

results = []


def check(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


def orbit_of(x, m):
    S, y = set(), x
    while True:
        S.add(y); S.add(((-y[0]) % m, (-y[1]) % m)); y = (y[1], (y[0] + y[1]) % m)
        if y == x:
            return S


def block_entropies(m, S, mu, rs, scale):
    q = np.arange(m)
    Q1, Q2 = np.meshgrid(q, q, indexing="ij")
    w = np.sqrt(mu ** 2 + scale * sum(1 - np.cos(2 * np.pi * (Q1 * a + Q2 * b) / m) for a, b in S))
    X = np.real(np.fft.ifft2(1 / (2 * w)))
    P = np.real(np.fft.ifft2(w / 2))
    out = []
    for r in rs:
        pts = [(i, j) for i in range(r) for j in range(r)]
        d = np.array([[((a[0] - b[0]) % m, (a[1] - b[1]) % m) for b in pts] for a in pts])
        nu = np.sqrt(np.clip(np.linalg.eigvals(X[d[..., 0], d[..., 1]] @ P[d[..., 0], d[..., 1]]).real, 0.25, None))
        out.append(sum((v + .5) * log(v + .5) - (v - .5) * log(v - .5) for v in nu if v > 0.5 + 1e-12))
    return np.array(out)


def exponent(rs, S):
    return np.polyfit(np.log(rs[-4:]), np.log(S[-4:]), 1)[0]


RS = np.array([8, 13, 20, 26, 32, 40])
MU = 0.5
alpha = {}
for k in (4, 5):
    m = 3 ** k
    loc = {(1, 0), (m - 1, 0), (0, 1), (0, m - 1)}
    alpha["local", k] = exponent(RS, block_entropies(m, loc, MU, RS, 1.0))
    for name, seeds in (("orbit", [(1, 0)]), ("two orbits", [(1, 0), (0, 2)])):
        S = set().union(*[orbit_of(x, m) for x in seeds])
        alpha[name, k] = exponent(RS, block_entropies(m, S, MU, RS, 4.0 / len(S)))
    print("  k=%d  exponents: local %.2f | law-invariant (one orbit, degree %d) %.2f | (two orbits) %.2f"
          % (k, alpha["local", k], len(orbit_of((1, 0), m)), alpha["orbit", k], alpha["two orbits", k]))
check("CB-180 control: the local coupling obeys the area law (exponent within 0.1 of 1 at k = 4 and 5)",
      all(abs(alpha["local", k] - 1) < 0.1 for k in (4, 5)))
check("CB-180: both law-invariant couplings tested move toward a volume law as the tower deepens "
      "(exponent rises from k = 4 to k = 5 and exceeds 1.85 at k = 5)",
      all(alpha[n, 5] > alpha[n, 4] and alpha[n, 5] > 1.85 for n in ("orbit", "two orbits")))

# ---------- CB-181: native holonomy ----------
A = np.array([[0, 1], [1, 1]], dtype=object)
Ai = np.array([[-1, 1], [1, 0]], dtype=object)
R = np.array([[1, 1], [0, -1]], dtype=object)
I2 = np.eye(2, dtype=object)
pw = lambda M, n: np.linalg.matrix_power(M, n) if n >= 0 else np.linalg.matrix_power(Ai, -n)
N = lambda v: v[0] * v[0] + v[0] * v[1] - v[1] * v[1]
check("CB-181: R keeps the form N and R A R = -A^(-1) exactly",
      all(N((a + b, -b)) == N((a, b)) for a in range(-6, 7) for b in range(-6, 7))
      and (R.dot(A).dot(R) == -Ai).all() and (R.dot(R) == I2).all())
comm = lambda X, Y, Xi, Yi: X.dot(Y).dot(Xi).dot(Yi)
check("CB-181: transports that commute with the law close flat: [A^n, A^p] = I for n, p = -6..6",
      all((comm(pw(A, n), pw(A, p), pw(A, -n), pw(A, -p)) == I2).all() for n in range(-6, 7) for p in range(-6, 7)))
check("CB-181: plaquettes of the law and its reflection carry holonomy [A^n, R] = (-1)^n A^(2n), n = -6..6",
      all((comm(pw(A, n), R, pw(A, -n), R) == ((-1) ** (n % 2)) * pw(A, 2 * n)).all() for n in range(-6, 7)))
PHI = (1 + sqrt(5)) / 2
ev2 = np.sort(np.linalg.eigvals(np.array(-pw(A, 2), dtype=float)))
check("CB-181: the elementary holonomy -A^2 is a boost of rapidity 2 ln(phi) = %.6f on the plane of N "
      "(eigenvalues -phi^-2, -phi^2: a boost composed with the central -I)" % (2 * log(PHI)),
      np.allclose(ev2, [-PHI ** 2, -PHI ** -2]))

print("%d/%d PASS" % (sum(results), len(results)))
if not all(results):
    raise SystemExit(1)
