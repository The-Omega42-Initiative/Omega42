#!/usr/bin/env python3
"""up_claude_21_selfrev.py -- Omega42 mapped against itself and in reverse (CB-095).

  R1  round trip: T^t then T^-t is the identity on every state, for A on (Z/3^k)^2 (k <= 4) and
      T3 on F3^3, for every t in the period (baseline: exact, no loss).
  R2  plane law (recomputes Core L-544 (18)): over GL(2, Z/9), no R with R A R^-1 = A^-1; count of R
      with R A R^-1 = -A^-1 and of those that are involutions keeping the norm N.
  R3  space law: over all 3x3 matrices mod 3, the exponents e with T3 conjugate to T3^e (and to
      -T3^e) in GL(3,3); T3 has a unique fixed point, so any affine reversor would be linear.
  R4  arithmetic reversal of the space law: with F3^3 = F_27 through v = p(T3) e0, inversion
      iota(u) = u^-1 satisfies iota(T3 u) = T3^-1 iota(u) on all 26 nonzero points; lines kept.
  R5  self-map against the reverse: the graph of iota is invariant under T3 x T3^-1; each 13-cycle
      is iota-symmetric with exactly one iota-fixed point.
  R6  echo with a perturbation: forward t, add delta at 3-adic depth d, reverse t. The error
      A^-t delta keeps 3-adic valuation d for every t (A is a 3-adic isometry), while its real size
      grows like phi^t (the real completion is chaotic).
  R7  quantum Loschmidt echo of the cat map U_N (MF-186): F(t) = |<j| U^-t (K U)^t |j>|^2, averaged
      over basis states, K = diag(exp(2 pi i eps cos(2 pi j / N))); eps = 0 gives F = 1 exactly.
      Control: the integrable shift map.
  BASELINE  the canonical self-reversal baseline string and its SHA-256.

Usage: python3 up_claude_21_selfrev.py            (numpy)
"""
import hashlib, itertools, math
import numpy as np

R = []
BASE = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


def mm(X, Y, m):
    n = len(X)
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(n)) % m for j in range(n)) for i in range(n))


def mv(X, v, m):
    return tuple(sum(X[i][k] * v[k] for k in range(len(v))) % m for i in range(len(v)))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def mpow(X, e, m):
    Y = eye(len(X))
    for _ in range(e):
        Y = mm(Y, X, m)
    return Y


A = ((0, 1), (1, 1))
T3 = ((0, 1, 0), (0, 0, 1), (1, 1, 1))


def R1():
    print('R1. Round trip: forward t, then reverse t')
    ok = True
    for k in range(1, 5):
        m = 3 ** k
        per = 8 * 3 ** (k - 1)
        Ai = mpow(A, per - 1, m)
        for t in range(per + 1):
            F = mpow(A, t, m); B = mpow(Ai, t, m)
            ok &= mm(B, F, m) == eye(2)
    per3 = 13
    T3i = mpow(T3, per3 - 1, 3)
    for t in range(per3 + 1):
        ok &= mm(mpow(T3i, t, 3), mpow(T3, t, 3), 3) == eye(3)
    rec('T^-t T^t = I for A mod 3^k (k = 1..4) and T3 mod 3, every t in the period', ok)
    BASE.append('R1 round-trip exact')


def det2(X, m):
    return (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % m


def R2():
    print('R2. Plane law A mod 9: reversal')
    m = 9
    Ai = mpow(A, 23, m)
    negAi = tuple(tuple((-x) % m for x in r) for r in Ai)
    N = lambda v: (v[0] ** 2 + v[0] * v[1] - v[1] ** 2) % m
    rev = antirev = invol = 0
    for e in itertools.product(range(m), repeat=4):
        X = ((e[0], e[1]), (e[2], e[3]))
        if math.gcd(det2(X, m), 3) != 1:
            continue
        XA = mm(X, A, m)
        if XA == mm(Ai, X, m):
            rev += 1
        if XA == mm(negAi, X, m):
            antirev += 1
            if mm(X, X, m) == eye(2) and all(N(mv(X, v, m)) == N(v) for v in itertools.product(range(m), repeat=2)):
                invol += 1
    print(f"    R A = A^-1 R: {rev} solutions; R A = -A^-1 R: {antirev} solutions, of which {invol} are norm-keeping involutions")
    rec('A is not linearly conjugate to its inverse mod 9 (L-544 (18), recomputed)', rev == 0)
    rec('A is linearly conjugate to -A^-1 = A^11, by norm-keeping involutions among others (L-544 (18))', antirev > 0 and invol > 0)
    BASE.append(f'R2 plane: rev 0, antirev {antirev}, involutive-norm {invol}')


def R3():
    print('R3. Space law T3 mod 3: which powers is it conjugate to?')
    m = 3
    pw = {e: mpow(T3, e, m) for e in range(13)}
    neg = {e: tuple(tuple((-x) % m for x in r) for r in pw[e]) for e in range(13)}
    conj, aconj = set(), set()
    count_rev = 0
    for e9 in itertools.product(range(3), repeat=9):
        X = (e9[0:3], e9[3:6], e9[6:9])
        d = (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1]) - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
             + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0])) % 3
        if d == 0:
            continue
        XT = mm(X, T3, m)
        for e in range(13):
            if XT == mm(pw[e], X, m):
                conj.add(e)
                if e == 12:
                    count_rev += 1
            if XT == mm(neg[e], X, m):
                aconj.add(e)
    fixed = [v for v in itertools.product(range(3), repeat=3) if mv(T3, v, 3) == v]
    print(f"    T3 conjugate to T3^e for e in {sorted(conj)}; to -T3^e for e in {sorted(aconj)}; fixed points {fixed}")
    rec('T3 is conjugate in GL(3,3) only to T3, T3^3, T3^9 (its Frobenius conjugates)', conj == {1, 3, 9})
    rec('no linear reversor: T3 is not conjugate to T3^-1 = T3^12, nor to -T3^e for any e', count_rev == 0 and not aconj)
    rec('T3 has the single fixed point 0, so an affine reversor would be linear: no geometric reversor on AG(3,3)',
        fixed == [(0, 0, 0)])
    BASE.append(f'R3 space: conj {sorted(conj)}, anticonj {sorted(aconj)}')


# F_27 = F3[x]/(x^3 - x^2 - x - 1); T3 is multiplication by x through v = p(T3) e0
MOD = (1, 1, 1)                          # x^3 = 1 + x + x^2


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


ELEMS = list(itertools.product(range(3), repeat=3))


def pinv(p):
    for q in ELEMS:
        if pmul(p, q) == (1, 0, 0):
            return q
    raise ValueError


def field_maps():
    e0 = (1, 0, 0)
    cols = [e0, mv(T3, e0, 3), mv(T3, mv(T3, e0, 3), 3)]
    to_vec = {}
    for p in ELEMS:
        v = tuple(sum(p[i] * cols[i][r] for i in range(3)) % 3 for r in range(3))
        to_vec[p] = v
    to_poly = {v: p for p, v in to_vec.items()}
    return to_vec, to_poly


def R4_R5():
    print('R4. Arithmetic reversal of the space law (field inversion of F_27)')
    to_vec, to_poly = field_maps()
    x = (0, 1, 0)
    ok_mult = all(to_vec[pmul(x, p)] == mv(T3, to_vec[p], 3) for p in ELEMS)
    rec('F3^3 = F_27 with T3 acting as multiplication by x (through v = p(T3) e0)', ok_mult and len(to_poly) == 27)
    iota = {v: (to_vec[pinv(to_poly[v])] if v != (0, 0, 0) else v) for v in ELEMS}
    T3i = mpow(T3, 12, 3)
    rec('iota(T3 v) = T3^-1 iota(v) on all 27 points, and iota is an involution',
        all(iota[mv(T3, v, 3)] == mv(T3i, iota[v], 3) for v in ELEMS) and all(iota[iota[v]] == v for v in ELEMS))
    lines = set()
    for p, q in itertools.combinations(ELEMS, 2):
        d = tuple((q[i] - p[i]) % 3 for i in range(3))
        lines.add(frozenset(tuple((p[i] + t * d[i]) % 3 for i in range(3)) for t in range(3)))
    kept = sum(1 for L in lines if frozenset(iota[v] for v in L) in lines)
    through0 = sum(1 for L in lines if (0, 0, 0) in L)
    print(f"    lines of AG(3,3): {len(lines)}; carried to lines by iota: {kept} (the {through0} lines through 0 among them: "
          f"{sum(1 for L in lines if (0, 0, 0) in L and frozenset(iota[v] for v in L) in lines)})")
    rec('iota is not a collineation: it carries only some of the 117 lines to lines', 0 < kept < len(lines))
    BASE.append(f'R4 space-reversal arithmetic: lines kept {kept}/117')
    print('R5. The space law against its reverse: T3 x T3^-1 and the graph of iota')
    rec('graph {(v, iota v)} is invariant under T3 x T3^-1',
        all(iota[mv(T3, v, 3)] == mv(T3i, iota[v], 3) for v in ELEMS))
    orbits, seen = [], set()
    for v in ELEMS:
        if v in seen or v == (0, 0, 0):
            continue
        o, w = [], v
        while w not in o:
            o.append(w); w = mv(T3, w, 3)
        seen |= set(o); orbits.append(o)
    sym = [(len(o), set(iota[v] for v in o) == set(o), sum(1 for v in o if iota[v] == v)) for o in orbits]
    print(f"    orbits (length, iota-symmetric, iota-fixed points): {sym}")
    rec('each 13-cycle is iota-symmetric with exactly one iota-fixed point (u = 1 and u = -1)', sym == [(13, True, 1)] * 2)
    BASE.append('R5 symmetric orbits 2x13, one fixed point each')


def v3(n):
    if n == 0:
        return 99
    c = 0
    while n % 3 == 0:
        n //= 3; c += 1
    return c


def R6():
    print('R6. Echo of a perturbation: forward t, perturb at 3-adic depth d, reverse t (exact integers)')
    Ainv = ((-1, 1), (1, 0))
    rows = []
    ok = True
    for d in (1, 2, 3):
        delta = (3 ** d, 0)
        e = delta
        for t in range(0, 41):
            if t in (0, 10, 20, 40):
                rows.append((d, t, min(v3(e[0]), v3(e[1])), math.hypot(*e)))
            ok &= min(v3(e[0]), v3(e[1])) == d
            e = (Ainv[0][0] * e[0] + Ainv[0][1] * e[1], Ainv[1][0] * e[0] + Ainv[1][1] * e[1])
    for d, t, v, h in rows:
        print(f"    depth {d}, t = {t:2d}: 3-adic valuation of the error {v}, real size {h:.4g}")
    rec('3-adic size of the echo error is constant for every t (A is a 3-adic isometry): no butterfly effect 3-adically', ok)
    g = [r[3] for r in rows if r[0] == 1]
    rec(f'real size grows like phi^t: (|e_40|/|e_20|)^(1/20) = {(g[3] / g[2]) ** (1 / 20):.6f} vs phi = {(1 + 5 ** .5) / 2:.6f}',
        abs((g[3] / g[2]) ** (1 / 20) - (1 + 5 ** .5) / 2) < 1e-6)
    BASE.append('R6 echo: 3-adic constant, real growth phi')


def cat_unitary(N):
    w = np.exp(2j * np.pi / N); h = pow(2, -1, N)
    return np.array([[w ** ((j * j - j * k + k * k * h) % N) for k in range(N)] for j in range(N)]) / math.sqrt(N)


def R7():
    print('R7. Quantum Loschmidt echo of the cat map U_N')
    out = {}
    for N in (27, 81):
        U = cat_unitary(N)
        Sh = np.roll(np.eye(N), 1, axis=0)
        for name, W in (('cat', U), ('shift', Sh)):
            for eps in (0.0, 0.02, 0.1):
                K = np.diag(np.exp(2j * np.pi * eps * np.cos(2 * np.pi * np.arange(N) / N)))
                Wp = K @ W
                F = []
                Fw, Bw = np.eye(N, dtype=complex), np.eye(N, dtype=complex)
                for t in range(0, 13):
                    amp = np.einsum('ij,ij->j', Bw.conj(), Fw)          # <W^t j | Wp^t j>
                    F.append(float(np.mean(np.abs(amp) ** 2)))
                    Fw = Wp @ Fw; Bw = W @ Bw
                out[(N, name, eps)] = F
                print(f"    N={N:2d} {name:5s} eps={eps:4.2f}: F(t), t = 0..12: " + ' '.join(f'{x:.3f}' for x in F))
    rec('eps = 0: the echo is exactly 1 at every t (perfect reversal) for the cat map and the control',
        all(abs(x - 1) < 1e-9 for k, F in out.items() if k[2] == 0 for x in F))
    rec('eps = 0.1: the cat map loses echo fidelity faster than the integrable shift control (N = 81, t = 6)',
        out[(81, 'cat', 0.1)][6] < out[(81, 'shift', 0.1)][6])
    BASE.append('R7 echo: eps 0 exact; cat ' + ' '.join(f'{x:.3f}' for x in out[(81, 'cat', 0.1)][:7]))


def main():
    R1(); R2(); R3(); R4_R5(); R6(); R7()
    s = '\n'.join(BASE)
    print('\nOMEGA42 SELF-REVERSAL BASELINE (canonical lines):')
    for line in BASE:
        print('    ' + line)
    print(f'BASELINE SHA-256: {hashlib.sha256(s.encode()).hexdigest()}')
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
