#!/usr/bin/env python3
"""claude_cb800_omega_spectrum.py -- CB-800: OmegaSPECTRUM (hybrid transform), the two-variable Kempner form,
repeated perturbations, OmegaANCHOR.  Standard library only; exact integer arithmetic except where stated (reals).

Native law T(a, b) = (b, a + b) mod 3^k; a state (a, b) is a + b*phi in R = GR(3^k, 2) = Z/3^k[phi]/(phi^2 - phi - 1),
and T is multiplication by phi (CPG-01, CB-710).  L = 8 * 3^(k-1) is the order of phi.

usage: python3 claude_cb800_omega_spectrum.py        (prints every check; exit 0 iff all pass)
"""
import math, random, sys
from fractions import Fraction
from math import comb, factorial, gcd

random.seed(800)
RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok)))
    print('  [%s] %s%s' % ('PASS' if ok else 'FAIL', name, (' -- ' + detail) if detail else ''))


def v3(n, cap):
    if n == 0:
        return cap
    v = 0
    while n % 3 == 0:
        n //= 3; v += 1
    return v


# ---------------------------------------------------------------- Galois ring GR(3^k, 2)
class GR:
    def __init__(s, k):
        s.k, s.q = k, 3 ** k

    def mul(s, x, y):
        a, b = x; c, d = y
        return ((a * c + b * d) % s.q, (a * d + b * c + b * d) % s.q)

    def add(s, x, y):
        return ((x[0] + y[0]) % s.q, (x[1] + y[1]) % s.q)

    def sub(s, x, y):
        return ((x[0] - y[0]) % s.q, (x[1] - y[1]) % s.q)

    def scal(s, c, x):
        return (c * x[0] % s.q, c * x[1] % s.q)

    def pw(s, x, e):
        r = (1, 0)
        while e:
            if e & 1: r = s.mul(r, x)
            x = s.mul(x, x); e >>= 1
        return r

    def val(s, x):
        return min(v3(x[0], s.k), v3(x[1], s.k))


PHI = (0, 1)


def crt(r, u, M):
    """t mod 8*M with t = r mod 8, t = u mod M (M a power of 3)"""
    for t in range(r, 8 * M, 8):
        if t % M == u:
            return t


def split(R):
    """phi = tau * psi: tau = phi^e (e = 1 mod 8, e = 0 mod 3^(k-1)) of order 8, psi = phi^f (f = 0 mod 8, f = 1 mod 3^(k-1))"""
    M = 3 ** (R.k - 1)
    e, f = crt(1, 0, M), crt(0, 1, M)
    return R.pw(PHI, e), R.pw(PHI, f), e, f


def newton(seq, R):
    """forward differences: c_n = Delta^n seq (0); exact over any commutative ring"""
    cur, out = list(seq), []
    for _ in range(len(seq)):
        out.append(cur[0])
        cur = [R.sub(cur[i + 1], cur[i]) for i in range(len(cur) - 1)]
    return out


def unnewton(c, n_pts, R):
    return [(sum(comb(u, n) * c[n][0] for n in range(min(len(c), u + 1))) % R.q,
             sum(comb(u, n) * c[n][1] for n in range(min(len(c), u + 1))) % R.q) for u in range(n_pts)]


def forward(s, R, tau):
    """OmegaSPECTRUM: s is a list of L elements of R.  H[chi][n] = Delta^n G_chi (0), G_chi(u) = 8^-1 sum_r tau^(-chi r) s(crt(r, u))"""
    M = 3 ** (R.k - 1)
    inv8 = pow(8, -1, R.q)
    taui = R.pw(tau, 7)
    H = []
    for chi in range(8):
        G = []
        for u in range(M):
            acc = (0, 0)
            for r in range(8):
                acc = R.add(acc, R.mul(R.pw(taui, chi * r), s[crt(r, u, M)]))
            G.append(R.scal(inv8, acc))
        H.append(newton(G, R))
    return H


def inverse(H, R, tau):
    M = 3 ** (R.k - 1)
    G = [unnewton(H[chi], M, R) for chi in range(8)]
    s = [None] * (8 * M)
    for r in range(8):
        for u in range(M):
            acc = (0, 0)
            for chi in range(8):
                acc = R.add(acc, R.mul(R.pw(tau, chi * r), G[chi][u]))
            s[crt(r, u, M)] = acc
    return s


def evaluate(H, t, R, tau, nmax=None):
    """random access: s(t) from the coefficients, using only n < nmax"""
    M = 3 ** (R.k - 1)
    r, u = t % 8, t % M
    acc = (0, 0)
    for chi in range(8):
        for n in range(min(nmax or M, u + 1)):
            if H[chi][n] != (0, 0):
                acc = R.add(acc, R.mul(R.pw(tau, chi * r), R.scal(comb(u, n), H[chi][n])))
    return acc


def orbit_values(R, x0, f):
    L = 8 * 3 ** (R.k - 1)
    x, out = x0, []
    for _ in range(L):
        out.append((f(x) % R.q, 0))
        x = R.mul(PHI, x)
    return out


def rand_poly(deg, q):
    return {(i, j): random.randrange(q) for i in range(deg + 1) for j in range(deg + 1 - i)}


def ev_poly(P, x, q):
    a, b = x
    return sum(c * pow(a, i, q) * pow(b, j, q) for (i, j), c in P.items()) % q


def nonzero(H):
    return sum(1 for row in H for c in row if c != (0, 0))


def section_spectrum():
    print('\n== OmegaSPECTRUM: characters on the 8-part, Newton expansion on the 3-part ==')
    for k in (2, 3, 4):
        R = GR(k); M = 3 ** (k - 1); L = 8 * M
        tau, psi, e, f = split(R)
        ordtau = next(n for n in range(1, 9) if R.pw(tau, n) == (1, 0))
        check('k=%d: tau = phi^%d has order 8 and psi = phi^%d = 1 mod 3; tau*psi = phi' % (k, e, f),
              ordtau == 8 and psi[0] % 3 == 1 and psi[1] % 3 == 0 and R.mul(tau, psi) == PHI)
        # 8-part orthogonality: tau^d - 1 is a unit for d not 0 mod 8
        check('k=%d: tau^d - 1 is a unit for d = 1..7 (8-part inversion is legitimate)' % k,
              all(R.val(R.sub(R.pw(tau, d), (1, 0))) == 0 for d in range(1, 8)))
        # forward/inverse on random GR-valued sequences
        ok = True
        for _ in range(3):
            s = [(random.randrange(R.q), random.randrange(R.q)) for _ in range(L)]
            ok &= inverse(forward(s, R, tau), R, tau) == s
        check('k=%d: inverse(forward(s)) = s on 3 random sequences of length %d' % (k, L), ok)
        ok = True
        for _ in range(2):
            H = [[(random.randrange(R.q), random.randrange(R.q)) for _ in range(M)] for _ in range(8)]
            ok &= forward(inverse(H, R, tau), R, tau) == H
        check('k=%d: forward(inverse(H)) = H on random coefficient arrays: the transform is a bijection R^L -> R^L (uniqueness)' % k, ok)
    # sparsity of polynomial observables (k = 4, L = 216)
    k = 4; R = GR(k); M = 27; L = 216
    tau, psi, _, _ = split(R)
    x0 = (1, 0)
    H = forward([R.mul(R.pw(PHI, t), x0) for t in range(L)], R, tau)
    nz = [(chi, n) for chi in range(8) for n in range(M) if H[chi][n] != (0, 0)]
    vals = [R.val(H[chi][n]) for chi, n in nz]
    check('k=4: the state sequence phi^t x0 has %d nonzero coefficients of %d: one character, Newton terms n < k, with 3-adic valuation n' % (len(nz), L),
          {c for c, _ in nz} == {1} and max(n for _, n in nz) < k and all(vals[i] >= nz[i][1] for i in range(len(nz))), str(nz))
    worst = 0; worst_deg = 0
    for deg in (1, 2, 3, 5, 8, 13):
        for _ in range(4):
            P = rand_poly(deg, R.q)
            x0 = (random.randrange(1, R.q), random.randrange(R.q))
            if x0[0] % 3 == 0 and x0[1] % 3 == 0:
                x0 = (1, x0[1])
            Hs = forward(orbit_values(R, x0, lambda x: ev_poly(P, x, R.q)), R, tau)
            beyond = sum(1 for chi in range(8) for n in range(k, M) if Hs[chi][n] != (0, 0))
            low = all(R.val(Hs[chi][n]) >= n for chi in range(8) for n in range(k))
            worst = max(worst, beyond); worst_deg = max(worst_deg, deg)
            if beyond or not low:
                break
    check('k=4: 24 random polynomial observables of degree 1 to 13 on primitive orbits: every Newton coefficient with n >= k vanishes, and c_n has valuation >= n',
          worst == 0 and low, 'cost <= 8k = 32 of 216 coefficients')
    # negative control: a non-polynomial observable
    Hi = forward([((1 if t == 5 else 0), 0) for t in range(L)], R, tau)
    beyond = sum(1 for chi in range(8) for n in range(k, M) if Hi[chi][n] != (0, 0))
    check('k=4 negative control: an indicator of one phase is no polynomial and has %d nonzero coefficients with n >= k' % beyond, beyond > 0)
    # random access from the truncated representation
    P = rand_poly(6, R.q); x0 = (2, 7)
    s = orbit_values(R, x0, lambda x: ev_poly(P, x, R.q))
    Hs = forward(s, R, tau)
    check('k=4: random access s(t) from the n < k coefficients alone equals the orbit value at all 216 phases',
          all(evaluate(Hs, t, R, tau, nmax=k) == s[t] for t in range(L)))
    # representation cost in trits
    trits = sum(2 * (k - R.val(c)) for row in Hs for c in row if c != (0, 0))
    print('     representation cost of this degree-6 observable: %d nonzero GR coefficients, %d trits, against %d trits raw (216 values x 4 trits)'
          % (nonzero(Hs), trits, L * k))
    # cross-depth compatibility
    print('  cross-depth compatibility:')
    for k in (2, 3):
        Rk, Rk1 = GR(k), GR(k + 1)
        tk, _, _, _ = split(Rk); tk1, _, _, _ = split(Rk1)
        check('k=%d -> %d: the Teichmueller element of depth k+1 reduces to that of depth k' % (k, k + 1),
              (tk1[0] % Rk.q, tk1[1] % Rk.q) == tk)
        P = rand_poly(5, Rk1.q); x0 = (1, 4)
        s1 = orbit_values(Rk1, x0, lambda x: ev_poly(P, x, Rk1.q))
        s0 = orbit_values(Rk, (x0[0] % Rk.q, x0[1] % Rk.q), lambda x: ev_poly(P, x, Rk.q))
        H1 = forward(s1, Rk1, tk1); H0 = forward(s0, Rk, tk)
        M0 = 3 ** (k - 1)
        agree = all((H1[chi][n][0] % Rk.q, H1[chi][n][1] % Rk.q) == H0[chi][n] for chi in range(8) for n in range(M0))
        check('k=%d -> %d: the coefficients n < 3^(k-1) of the depth-(k+1) transform reduce to the depth-k transform (prefix stability)' % (k, k + 1), agree)
        hi = [(H1[chi][n][0] % Rk.q, H1[chi][n][1] % Rk.q) for chi in range(8) for n in range(M0, 3 * M0)]
        check('k=%d -> %d: the reduced higher coefficients n >= 3^(k-1) vanish mod 3^k (n >= k+1 > k)' % (k, k + 1), all(c == (0, 0) for c in hi))


# ---------------------------------------------------------------- two-variable Kempner form
def section_kempner():
    print('\n== Two-variable canonical form: products of falling factorials (x)_i (y)_j ==')
    q = 9
    ff = lambda x, i: math.prod(x - m for m in range(i))
    # triangularity on the grid 0..5 x 0..5
    tri = all(ff(a, i) * ff(b, j) == 0 for i in range(6) for j in range(6) for a in range(6) for b in range(6) if a < i or b < j)
    diag = all(ff(i, i) * ff(j, j) == factorial(i) * factorial(j) for i in range(6) for j in range(6))
    check('(x)_i (y)_j vanishes at every grid point (a, b) with a < i or b < j and equals i! j! at (i, j): triangular', tri and diag)
    bounds = {(i, j): q // gcd(q, factorial(i) * factorial(j)) for i in range(6) for j in range(6)}
    count = math.prod(bounds.values())
    check('over Z/9 the bounds 9/gcd(9, i! j!) multiply to 3^36 = %d' % 3 ** 36, count == 3 ** 36)
    # uniqueness: 400 random pairs of distinct bounded coefficient arrays give distinct functions
    pts = [(a, b) for a in range(q) for b in range(q)]
    def func(c):
        return tuple(sum(c[ij] * ff(a, ij[0]) * ff(b, ij[1]) for ij in c) % q for a, b in pts)
    ok = True
    for _ in range(200):
        c1 = {ij: random.randrange(B) for ij, B in bounds.items()}
        c2 = dict(c1); ij = random.choice([ij for ij in bounds if bounds[ij] > 1]); c2[ij] = (c2[ij] + 1) % bounds[ij]
        ok &= func(c1) != func(c2)
    check('200 random pairs of bounded falling-factorial arrays differing in one coefficient give different functions', ok)
    # monomials.  Pre-registered expectation (wrong, kept as a finding): "the monomials with the same bounds are not
    # canonical".  The enumeration below refuted it; the Stirling argument explains why.
    import itertools
    b1 = [q // gcd(q, factorial(i)) for i in range(6)]
    mono = set()
    for c in itertools.product(*[range(B) for B in b1]):
        mono.add(tuple(sum(c[i] * pow(x, i, q) for i in range(6)) % q for x in range(q)))
    check('1-D over Z/9: the monomial arrays with the same bounds 9/gcd(9, i!) reach %d distinct functions of 19,683: also canonical' % len(mono),
          len(mono) == 3 ** 9)
    check('the monomial design is not triangular: x^i is nonzero at x = 1..i-1, so the triangular argument does not apply to it directly',
          all(pow(x, i) != 0 for i in range(2, 6) for x in range(1, i)))
    def stirling2(n, kk):
        return sum((-1) ** (kk - j) * comb(kk, j) * j ** n for j in range(kk + 1)) // factorial(kk)
    unitri = all(sum(stirling2(i, j) * ff(x, j) for j in range(i + 1)) == x ** i for i in range(8) for x in range(-3, 10)) \
        and all(stirling2(i, i) == 1 for i in range(8))
    check('transfer: x^i = sum_j S(i, j) (x)_j with S(i, i) = 1 (unitriangular), so x^i y^j = (x)_i (y)_j + lower terms', unitri)
    def mfunc(c):
        return tuple(sum(c[ij] * pow(a, ij[0], q) * pow(b, ij[1], q) for ij in c) % q for a, b in pts)
    ok = True
    for _ in range(200):
        c1 = {ij: random.randrange(B) for ij, B in bounds.items()}
        c2 = dict(c1); ij = random.choice([ij for ij in bounds if bounds[ij] > 1]); c2[ij] = (c2[ij] + 1) % bounds[ij]
        ok &= mfunc(c1) != mfunc(c2)
    check('2-D over Z/9: 200 random pairs of bounded monomial arrays differing in one coefficient give different functions', ok)
    fe = tuple(3 * pow(x, 3, q) % q for x in range(q)); fx = tuple(3 * x % q for x in range(q))
    check('the bounds carry the uniqueness in both bases: 3x^3 = 3x mod 9, and the coefficient 3 at x^3 is outside its bound 9/gcd(9, 6) = 3', fe == fx)


# ---------------------------------------------------------------- repeated perturbations
def section_perturb():
    print('\n== Repeated perturbations e_(t+1) = A e_t + eta_t ==')
    k = 6; q = 3 ** k
    A = lambda e: (e[1] % q, (e[0] + e[1]) % q)
    val = lambda e: min(v3(e[0], k), v3(e[1], k))
    held, tight = True, 0
    for trial in range(400):
        v0, ve = random.randrange(k), random.randrange(k)
        e = ((3 ** v0) * random.choice([1, 2, 4, 5]) % q, random.randrange(q) * 3 ** v0 % q)
        lo = min(val(e), k)
        bound = lo
        for t in range(300):
            eta = (random.randrange(q) * 3 ** ve % q, random.randrange(q) * 3 ** ve % q)
            bound = min(bound, val(eta))
            e = tuple((x + y) % q for x, y in zip(A(e), eta))
            held &= val(e) >= bound
        tight += val(e) == bound
    check('Z/3^6: 400 runs x 300 steps of random noise: v(e_t) >= min(v(e_0), min_s v(eta_s)) at every step (ultrametric bound)', held)
    print('     the bound is attained at step 300 in %d of 400 runs (cancellation can make it strict)' % tight)
    # no noise: exact isometry
    e = (9, 3); vs = set()
    for t in range(1000):
        vs.add(val(e)); e = A(e)
    check('no noise: the 3-adic size of e_t is constant (A is an isometry, det -1)', vs == {1})
    # reals
    phi = (1 + 5 ** 0.5) / 2
    e = (1e-9, 1e-9 * phi); eta = 1e-12
    for t in range(40):
        e = (e[1] + eta, e[0] + e[1] + eta * phi)
    growth = math.hypot(*e) / (1e-9 * math.hypot(1, phi))
    check('reals: the same recurrence amplifies along the eigenvector by phi^t: after 40 steps x%.3g (phi^40 = %.3g)' % (growth, phi ** 40),
          abs(math.log(growth) / 40 - math.log(phi)) < 1e-3)
    # non-unimodular integer recurrence
    C = lambda e: (e[1] % q, (3 * e[0] + e[1]) % q)  # det -3
    held = True
    for _ in range(200):
        e = (random.randrange(q), random.randrange(q)); b = val(e)
        for t in range(50):
            eta = (random.randrange(q) * 3, random.randrange(q) * 3)
            b = min(b, val(eta)); e = tuple((x + y) % q for x, y in zip(C(e), eta)); held &= val(e) >= b
    check('integer companion C = [[0,1],[3,1]] (det -3): the ultrametric bound still holds (integral matrices never expand 3-adically)', held)
    img = {(a, b) for a in range(27) for b in range(27)}
    sizes = []
    for t in range(4):
        sizes.append(len(img)); img = {(b % 27, (3 * a + b) % 27) for a, b in img}
    check('but C loses information: |C^t (Z/27)^2| = %s, not injective, so errors and signal can both vanish' % sizes, sizes[1] < sizes[0])
    # rational backward recurrence expands
    e = (Fraction(3 ** 5), Fraction(0)); vs = []
    for t in range(4):
        a, b = e
        e = ((b - a) / 3, a)          # C^-1 (x, y) = ((y - x)/3, x)
        num = e[0].numerator if e[0] else e[1].numerator
        vs.append(min(v3(abs(x.numerator), 99) - v3(x.denominator, 99) for x in e if x != 0))
    check('running C backward needs division by 3: the 3-adic size of a perturbation 3^5 grows: valuations %s' % vs, vs == sorted(vs, reverse=True) and vs[-1] < 5)


# ---------------------------------------------------------------- OmegaANCHOR
def section_anchor():
    print('\n== OmegaANCHOR: when is a fresh observation needed? ==')
    phi = (1 + 5 ** 0.5) / 2
    # 3-adic exact law: requirement p trits correct; accumulated noise never exceeds the largest single perturbation
    k = 5; q = 3 ** k
    def needs_anchor_3adic(v0, veta, p):
        return min(v0, veta) < p
    rows = []
    for v0, veta, p in [(4, 4, 3), (4, 2, 3), (1, 5, 3)]:
        e = (3 ** v0, 0); ok = True; b = v0
        for t in range(500):
            eta = (random.randrange(q) * 3 ** veta % q, 0)
            e = (e[1] % q, (e[0] + e[1]) % q); e = ((e[0] + eta[0]) % q, e[1]); b = min(b, v3(eta[0], k))
            ok &= min(v3(e[0], k), v3(e[1], k)) >= b
        rows.append((v0, veta, p, needs_anchor_3adic(v0, veta, p), ok))
    check('3-adic rule: anchoring depends only on min(v(e_0), v(eta)) against the required precision p, never on the horizon',
          [r[3] for r in rows] == [False, True, True] and all(r[4] for r in rows),
          '; '.join('v0=%d v_eta=%d p=%d -> %s' % (a, b, c, 'anchor' if d else 'no anchor') for a, b, c, d, _ in rows))
    # reals: worst-case growth bound and the anchor interval
    def interval(e0, eta, target):
        m, err = 0, e0
        while True:
            nxt = phi * err + eta
            if nxt > target: return m
            err = nxt; m += 1
    for e0, eta, tgt in [(1e-9, 0, 1e-3), (1e-9, 1e-9, 1e-3), (1e-6, 1e-6, 1e-3)]:
        m = interval(e0, eta, tgt)
        # attain the worst case: everything aligned with the eigenvector of phi
        u = (1 / math.hypot(1, phi), phi / math.hypot(1, phi))
        e = (e0 * u[0], e0 * u[1]); ok = True
        for t in range(m):
            e = (e[1] + eta * u[0], e[0] + e[1] + eta * u[1])
        reached = math.hypot(*e)
        e2 = (e[1] + eta * u[0], e[0] + e[1] + eta * u[1])
        check('reals: e0=%g, eta=%g, target %g: re-anchor every %d steps; the aligned worst case stays below target at %d and exceeds it at %d'
              % (e0, eta, tgt, m, m, m + 1), reached <= tgt * (1 + 1e-9) and math.hypot(*e2) > tgt)
    # Lipschitz propagation (observation theorem): error eps * distance, spacing 2*floor(target/eps)+1
    eps, tgt, p = 0.01, 0.05, 216
    r = int(tgt / eps); spacing = 2 * r + 1; m = -(-p // spacing)
    worst = eps * ((-(-p // m)) // 2)
    check('Lipschitz (OmegaPROPAGATE observation theorem): eps=%g, target %g on a cycle of 216: %d observations, worst error eps*floor(ceil(p/m)/2) = %g'
          % (eps, tgt, m, worst), worst <= tgt + 1e-12)


if __name__ == '__main__':
    section_spectrum(); section_kempner(); section_perturb(); section_anchor()
    n = sum(ok for _, ok in RESULTS)
    print('\nCB-800 OmegaSPECTRUM / Kempner / perturbation / ANCHOR: %d/%d' % (n, len(RESULTS)))
    sys.exit(0 if n == len(RESULTS) else 1)
