"""leave_lemma_A.py -- closes the leave lemma for system A (p = 3, beta = 2, c = 1).
For x near the 2-cycle (x = p_i mod 3) put w = H4(x) = F^4(x) - x and A = DH4(x). Integral Taylor expansion gives
F^12(x) - x = (3I + 3A + A^2) w + E with v(E) >= 2 v(w). Since A = DH4(p0) = -2N mod 3 with N^2 = 0, A^2 = 0 mod 3, so
3I + 3A + A^2 = 3 M with M = I + A + A^2/3. If det M is a unit mod 3 for every such x, then v(F^12(x) - x) = 1 + v(w)
whenever v(w) >= 2. A family 4-cycle at depth k >= 2 whose child x' leaves the 4-family has v(H4(x')) = k exactly,
hence F^12(x') != x' mod 3^(k+2): the child 12-cycle has t != 0 with J = I mod 3, i.e. it is of type G (Lemma G).
M mod 3 depends on A mod 9, hence on x mod 9: a finite check. det M vanishes on the classes with u = s - t != 0 mod 9
(w = x - p_i = 3y with y0 != y1 mod 3); family points never lie there: by T_A every depth-k (k >= 2) family point has
H1 = 0 mod 9, hence u = g(v) = -v^2 + ... = 0 mod 9, i.e. y0 = y1 mod 3, and a child x' = x + 3^k y' (k >= 2) keeps x mod 9.
For the second point of the 2-cycle the same holds by applying F^2 (an isometry exchanging the two neighborhoods).
So the check is required on the classes y0 = y1 mod 3 only."""
def F(x, q): a, b = x; return (b % q, (a + 2 * b + b * b) % q)
def DF(x): return [[0, 1], [1, 2 + 2 * x[1]]]
def mm(X, Y, q): return [[sum(X[i][l] * Y[l][j] for l in range(2)) % q for j in range(2)] for i in range(2)]
q = 81
ok = True; n = 0
for p0 in ((0, -2), (-2, 0)):
    for y0 in range(3):
        for y1 in range(3):
            x = ((p0[0] + 3 * y0) % q, (p0[1] + 3 * y1) % q)
            D = [[1, 0], [0, 1]]; z = x
            for _ in range(4): D = mm(DF(z), D, q); z = F(z, q)
            A = [[(D[i][j] - (i == j)) % q for j in range(2)] for i in range(2)]   # DH4 = D(F^4) - I
            A2 = mm(A, A, q)
            assert all(A2[i][j] % 3 == 0 for i in range(2) for j in range(2))
            M = [[((i == j) + A[i][j] + A2[i][j] // 3) % 3 for j in range(2)] for i in range(2)]
            det = (M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 3
            fam = (y0 - y1) % 3 == 0
            n += fam; ok &= (det != 0) or not fam
            A0 = [[A[i][j] % 3 for j in range(2)] for i in range(2)]
            print('x = %s: y = (%d,%d) %s: A mod 3 = %s, M mod 3 = %s, det M = %d mod 3' % (x, y0, y1, 'family class' if fam else 'not a family class', A0, M, det))
print('det M is a unit mod 3 at all %d family residue classes mod 9 (y0 = y1 mod 3) near the 2-cycle: %s' % (n, ok))
