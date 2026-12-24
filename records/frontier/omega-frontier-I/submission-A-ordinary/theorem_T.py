"""theorem_T.py -- the finite part of the proof of Theorem T (the twelve-family) and of the period-4 and period-6 lemmas.

Setting: p = (0, -1) on the exact 2-cycle {(0, -1), (-1, 0)}; J = D(Sigma^2)(p) = [[1, -1], [1, 0]] (order 6 in GL_2(Z)).
pi-adic valuation of a vector y in Z_3^2: v_pi(y) = largest m with y in (I + J)^m Z_3^2.  Since (I + J)^2 = 3J,
v_pi(y) = 2 v_3(y) + [y / 3^(v_3 y) lies in (I + J) Z^2], and (I + J) Z^2 mod 3 is the line spanned by (-1, 1)."""
import sys, itertools
sys.path.insert(0, '.')
import taylor as T

def v3(n, cap=99):
    if n == 0: return cap
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v

def vpi(y, cap=99):
    a = min(v3(y[0]), v3(y[1]))
    if a >= cap: return 2 * cap
    y0, y1 = y[0] // 3 ** a, y[1] // 3 ** a
    return 2 * a + (1 if (y0 + y1) % 3 == 0 else 0)

def sig(x, q): return (x[1], (x[0] + x[1] + x[1] * x[1]) % q)

def H(w, L, q, p=(0, -1)):
    x = ((p[0] + w[0]) % q, (p[1] + w[1]) % q); y = x
    for _ in range(L): y = sig(y, q)
    return ((y[0] - x[0]) % q, (y[1] - x[1]) % q)

def centred(y, q):
    return tuple(c - q if c > q // 2 else c for c in y)

def main():
    ok = True
    # 1. exact low-order expansion: degrees 0, 1, 2 vanish; cubic part A
    X, Y = T.expansion((0, -1), 12)
    low = [d for d in list(T.by_degree(X)) + list(T.by_degree(Y)) if d < 3]
    A = (T.by_degree(X)[3], T.by_degree(Y)[3])
    print('1. H = Sigma^12 - id at p: no terms of degree 0, 1, 2:', not low, '; cubic part', A)
    ok &= not low
    Aev = lambda w: (sum(c * w[0] ** i * w[1] ** j for (i, j), c in A[0].items()), sum(c * w[0] ** i * w[1] ** j for (i, j), c in A[1].items()))
    J = ((1, -1), (1, 0))
    Jv = lambda w: (J[0][0] * w[0] + J[0][1] * w[1], J[1][0] * w[0] + J[1][1] * w[1])
    eq = all(Aev(Jv(w)) == Jv(Aev(w)) for w in itertools.product(range(-6, 7), repeat=2))
    print('2. A is J-equivariant (A(Jw) = J A(w)) on a 13 x 13 integer box:', eq); ok &= eq
    # 3. v_pi(A(w)) = 3 v_pi(w) + 1 for w with v_pi(w) in {0, 1} (then for all w by equivariance and homogeneity)
    prim = [w for w in itertools.product(range(-13, 14), repeat=2) if w != (0, 0) and vpi(w) in (0, 1)]
    bad = [w for w in prim if vpi(Aev(w)) != 3 * vpi(w) + 1]
    print('3. v_pi(A(w)) = 3 v_pi(w) + 1 for all %d integer w in a 27 x 27 box with v_pi(w) in {0, 1}:' % len(prim), not bad); ok &= not bad
    # 4. finite check for v_3(w) = 1 and 2: v_pi(H(w)) = 3 v_pi(w) + 1
    for j, prec in ((1, 6), (2, 9)):
        q = 3 ** prec; n = 0; bad = 0
        for a in range(3 ** (prec - j)):
            for b in range(3 ** (prec - j)):
                if a % 3 == 0 and b % 3 == 0: continue
                w = (3 ** j * a, 3 ** j * b)
                h = H(w, 12, q)
                target = 3 * vpi(w) + 1
                got = vpi(h, cap=prec)
                if not (got == target): bad += 1
                n += 1
        print('4. v_3(w) = %d: v_pi(H(w)) = 3 v_pi(w) + 1 for all %d residues w (H computed mod 3^%d): %s' % (j, n, prec, bad == 0))
        ok &= bad == 0
    # 5. Sigma^4 - id: linear part J^2 - I; v_pi(H4(w)) = v_pi(w) + 1 for v_3(w) = 1 (finite), Sigma^6 - id: v_pi(H6(w)) = v_pi(w) for v_3(w) = 1
    for L, off, prec in ((4, 1, 5), (6, 0, 5)):
        q = 3 ** prec; bad = 0; n = 0
        for a in range(3 ** (prec - 1)):
            for b in range(3 ** (prec - 1)):
                if a % 3 == 0 and b % 3 == 0: continue
                w = (3 * a, 3 * b); h = H(w, L, q); n += 1
                if vpi(h, cap=prec) != vpi(w) + off: bad += 1
        print('5. Sigma^%d - id: v_pi(H(w)) = v_pi(w) + %d for all %d residues with v_3(w) = 1: %s' % (L, off, n, bad == 0)); ok &= bad == 0
    X4, Y4 = T.expansion((0, -1), 4, D=1); X6, Y6 = T.expansion((0, -1), 6, D=1)
    print('   linear parts: Sigma^4 - id', (T.by_degree(X4).get(1), T.by_degree(Y4).get(1)), '; Sigma^6 - id', (T.by_degree(X6).get(1), T.by_degree(Y6).get(1)))
    # 6. fixed points: monodromy, order 8, and M = (J^8 - I)/3 invertible mod 3
    def mm(P, Q): return ((P[0][0]*Q[0][0]+P[0][1]*Q[1][0], P[0][0]*Q[0][1]+P[0][1]*Q[1][1]), (P[1][0]*Q[0][0]+P[1][1]*Q[1][0], P[1][0]*Q[0][1]+P[1][1]*Q[1][1]))
    for fp, Jf in (((0, 0), ((0, 1), (1, 1))), ((-1, -1), ((0, 1), (1, -1)))):
        P = ((1, 0), (0, 1)); orders = None
        for n in range(1, 9):
            P = mm(P, Jf)
            if all(P[i][j] % 3 == (1 if i == j else 0) for i in range(2) for j in range(2)) and orders is None: orders = n
        M = ((P[0][0] - 1) // 3 % 3, P[0][1] // 3 % 3), (P[1][0] // 3 % 3, (P[1][1] - 1) // 3 % 3)
        det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 3
        print('6. fixed point %s: monodromy %s has order %s mod 3; M = (J^8 - I)/3 mod 3 = %s, det %d (invertible: %s)' % (fp, Jf, orders, M, det, det != 0))
        ok &= orders == 8 and det != 0
    print('THEOREM T FINITE PART:', 'PASS' if ok else 'FAIL')
    return ok

if __name__ == '__main__':
    sys.exit(0 if main() else 1)
