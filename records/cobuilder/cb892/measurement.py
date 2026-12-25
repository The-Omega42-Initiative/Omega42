"""CB-892: ΩCOMPLETION as a measurement — recompute ChatGPT ΩCOMPLETION III (9d7bb477) and IV (9c07ad5a), and refine.
Q1 (D, ChatGPT III) B = J A J^-1 = -A^-1, AB = BA = -I, the phase-extended map has F^4 = id, and E(x,0) = |x|^2,
   E(x,1) = |A^-1 x|^2 is conserved (exact rationals).
Q2 (D) the same holds for ANY invertible M alternated with -M^-1: the boundedness and E come from the alternation
   undoing the law (net step -I), not from the Fibonacci structure.
Q3 (D, X) alternating A with an integer C of its own class (trace 1, det -1): CA has det 1 and integer trace, so it is
   elliptic only for trace -1, 0 or 1, of exact orders 3, 4, 6 (crystallographic restriction); CA = -I only for C = -A^-1.
   Census for entries in [-12, 12]: the trace of CA is never 0 or 1 mod 5 (only 2, 3, 4 occur), so every elliptic
   alternation within the class has trace -1 and order exactly 3. (Mod 5 both matrices are 3I + nilpotent; a proof that
   the trace avoids 0 and 1 mod 5 for every pair is open.)
Q4 (D) an elliptic product M has a positive definite Q with M^T Q M = Q; the phase energies E_0 = x^T Q x,
   E_1 = x^T A^-T Q A^-1 x are conserved along the alternation: a genuine quadratic invariant, of which ChatGPT's E is the
   case Q = I, M = -I.
Q5 (D) the native complement: on the r = 4 pair vacuum (CB-876) the two steps are A and J_s = [[0, 1], [1, -3]], an
   alternation produced by the dynamics itself, not imposed; A J_s... the product has order 3, J_s has characteristic
   polynomial x^2 + 3x - 1 (discriminant 13, outside the Fibonacci class), and the product has a positive invariant form.
Q6 (D, ChatGPT IV D2) two readings of the second coordinate at gap d have determinant +-F_d; the fibre has 3^min(k, v3(F_d))
   states; at k = 2 the gaps 1, 4, 12 give resolution 100 %, 75 %, 50 % (exhaustive, k = 1..4, d = 1..24).
Q7 (X, refinement) reference gain: for the 80 nonzero Fibonacci sequences mod 9, observations needed before the
   continuation is determined: 2 under the reference law; under law learning (x(t+2) = p x(t+1) + q x(t), p, q unknown,
   6561 hypotheses) the number is reported, with the information resolution at each step.
Q8 (D) invariance: the information resolution of an observation set is unchanged when states and observations are
   transported by any P in GL_2(Z/9) (100 random P).
"""
import itertools, random, math
from fractions import Fraction as Fr
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
def mm(X, Y): return [[X[i][0] * Y[0][j] + X[i][1] * Y[1][j] for j in range(2)] for i in range(2)]
def mv(X, v): return (X[0][0] * v[0] + X[0][1] * v[1], X[1][0] * v[0] + X[1][1] * v[1])
def inv(X):
    d = Fr(X[0][0] * X[1][1] - X[0][1] * X[1][0]); return [[X[1][1] / d, -X[0][1] / d], [-X[1][0] / d, X[0][0] / d]]
def neg(X): return [[-v for v in r] for r in X]
def nrm(v): return v[0] ** 2 + v[1] ** 2
A = [[0, 1], [1, 1]]; J = [[0, -1], [1, 0]]; Ai = inv(A); B = neg(Ai)
R = random.Random(892); ok = mm(mm(J, A), inv(J)) == B and mm(A, B) == [[-1, 0], [0, -1]] == mm(B, A)
for _ in range(50):
    x = (Fr(R.randint(-9, 9)), Fr(R.randint(-9, 9))); p = 0; E0 = nrm(x); y = x
    for t in range(8):
        y = mv(A, y) if p == 0 else mv(B, y); p ^= 1
        ok &= (nrm(y) if p == 0 else nrm(mv(Ai, y))) == E0
    ok &= y == x
check('Q1 B = JAJ^-1 = -A^-1; AB = BA = -I; F^4 = id; E conserved (exact)', ok)
ok = True
for _ in range(50):
    M = [[Fr(R.randint(-5, 5)) for _ in range(2)] for _ in range(2)]
    if M[0][0] * M[1][1] - M[0][1] * M[1][0] == 0: continue
    Mi = inv(M); Bm = neg(Mi); x = (Fr(R.randint(-9, 9)), Fr(R.randint(-9, 9))); y = x; p = 0; E0 = nrm(x)
    for t in range(4):
        y = mv(M, y) if p == 0 else mv(Bm, y); p ^= 1
        ok &= (nrm(y) if p == 0 else nrm(mv(Mi, y))) == E0
    ok &= y == x
check('Q2 any invertible M alternated with -M^-1 is bounded with the same kind of E (the law is undone)', ok)
cls = []; orders = {}; res5 = set()
for a, b, c, d in itertools.product(range(-12, 13), repeat=4):
    if a + d == 1 and a * d - b * c == -1:
        C = [[a, b], [c, d]]; P = mm(C, A); tr = P[0][0] + P[1][1]; res5.add(tr % 5)
        cls.append((C, tr))
        if abs(tr) < 2:
            X = [[1, 0], [0, 1]]; n = 0
            while True:
                X = mm(X, P); n += 1
                if X == [[1, 0], [0, 1]] or n > 12: break
            orders.setdefault(tr, set()).add(n)
minusI = [C for C, tr in cls if mm(C, A) == [[-1, 0], [0, -1]]]
ok = orders == {-1: {3}} and minusI == [B] and res5 == {2, 3, 4}
check('Q3 integer alternations within the class: every elliptic one has trace -1 and order 3; traces mod 5 in {2, 3, 4}; CA = -I only for C = -A^-1', ok,
      '%d class members; elliptic traces and orders %s; members with elliptic product %d; traces mod 5 %s' % (len(cls), {k: sorted(v) for k, v in orders.items()}, sum(1 for _, t in cls if abs(t) < 2), sorted(res5)))
import sympy as sp
def inv_form(M):
    q11, q12, q22 = sp.symbols('q11 q12 q22'); Q = sp.Matrix([[q11, q12], [q12, q22]]); Ms = sp.Matrix(M)
    sol = sp.solve(list(Ms.T * Q * Ms - Q), [q11, q12, q22], dict=True)[0]
    Qs = Q.subs(sol); free = list(Qs.free_symbols)
    Qs = Qs.subs({f: 1 for f in free}); return Qs
ok = True; ex = None
for C, tr in cls:
    if tr in (-1, 0, 1):
        P = mm(C, A); Q = inv_form(P)
        pd = Q[0, 0] > 0 and Q.det() > 0
        if not pd: Q = -Q; pd = Q[0, 0] > 0 and Q.det() > 0
        ok &= pd
        Ai_s = sp.Matrix(Ai); Q1 = Ai_s.T * Q * Ai_s
        for _ in range(5):
            x = sp.Matrix([R.randint(-5, 5), R.randint(-5, 5)]); y = x; p = 0; E0 = (x.T * Q * x)[0]
            for t in range(12):
                y = (sp.Matrix(A) * y) if p == 0 else (sp.Matrix(C) * y); p ^= 1
                E = (y.T * (Q if p == 0 else Q1) * y)[0]; ok &= sp.simplify(E - E0) == 0
        if ex is None: ex = (C, tr, Q.tolist())
check('Q4 every elliptic alternation has a positive definite invariant form and conserved phase energies', ok, 'example C = %s, trace %d, Q = %s' % ex if ex else '')
Js = [[0, 1], [1, -3]]; P = mm(Js, A)
X = [[1, 0], [0, 1]]
for _ in range(3): X = mm(X, P)
Q = inv_form(P); Q = Q if Q[0, 0] > 0 else -Q
ok = X == [[1, 0], [0, 1]] and Js[0][0] + Js[1][1] == -3 and Js[0][0] * Js[1][1] - Js[0][1] * Js[1][0] == -1 and Q[0, 0] > 0 and Q.det() > 0
check('Q5 native complement J_s = [[0, 1], [1, -3]] (from the pair vacuum): product order 3; char poly x^2 + 3x - 1; positive invariant form', ok, 'Q = %s' % Q.tolist())
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
ok = True; tab = {}
for k in range(1, 5):
    m = 3 ** k; pts = list(itertools.product(range(m), repeat=2))
    def bt(x, t):
        y = x
        for _ in range(t): y = (y[1], (y[0] + y[1]) % m)
        return y[1]
    for d in range(1, 25):
        fibre = sum(1 for x in pts if bt(x, 0) == 0 and bt(x, d) == 0)
        v = 0; f = fib(d)
        while f % 3 == 0 and v < k: f //= 3; v += 1
        ok &= fibre == 3 ** min(k, v)
        if k == 2 and d in (1, 4, 12): tab[d] = (fibre, round(100 * (2 * k - math.log(fibre, 3)) / (2 * k)))
check('Q6 two readings at gap d: fibre 3^min(k, v3(F_d)); at k = 2 gaps 1, 4, 12 give 1, 3, 9 states and resolution 100, 75, 50 %', ok and tab == {1: (1, 100), 4: (3, 75), 12: (9, 50)}, str(tab))
m = 9
def gen(p, q, x0, x1, n):
    s = [x0, x1]
    while len(s) < n: s.append((p * s[-1] + q * s[-2]) % m)
    return s[:n]
H = [(p, q, x0, x1) for p, q, x0, x1 in itertools.product(range(m), repeat=4)]
seqs = {h: gen(*h, 30) for h in H}
need = []; res_curve = []
for x0, x1 in itertools.product(range(m), repeat=2):
    if (x0, x1) == (0, 0): continue
    true = gen(1, 1, x0, x1, 30)
    for n in range(2, 18):
        cons = [h for h in H if seqs[h][:n] == true[:n]]
        if len({tuple(seqs[h][n:n + 12]) for h in cons}) == 1: need.append(n); break
    if (x0, x1) == (0, 1):
        for n in range(1, 8): res_curve.append((n, round(math.log(len(H) / sum(1 for h in H if seqs[h][:n] == true[:n]), 3), 2)))
mean_need = sum(need) / len(need)
ok = len(need) == 80 and min(need) >= 3
check('Q7 reference gain on native sequences mod 9: reference needs 2 observations; law learning needs the counts listed', ok,
      'law learning: min %d, mean %.2f, max %d observations (distribution %s); resolution (ternary units of 8) after n readings of 0, 1, 1, 2, ...: %s' % (min(need), mean_need, max(need), {v: need.count(v) for v in sorted(set(need))}, res_curve))
ok = True
for _ in range(100):
    while True:
        P = [[R.randrange(9) for _ in range(2)] for _ in range(2)]
        if (P[0][0] * P[1][1] - P[0][1] * P[1][0]) % 3: break
    pts = list(itertools.product(range(9), repeat=2))
    c = (R.randrange(9), R.randrange(9))
    f0 = sum(1 for x in pts if (c[0] * x[0] + c[1] * x[1]) % 9 == 0)
    # transported observation c' = c P^-1 on states x' = P x
    det = (P[0][0] * P[1][1] - P[0][1] * P[1][0]) % 9; di = pow(det, -1, 9)
    Pi = [[(P[1][1] * di) % 9, (-P[0][1] * di) % 9], [(-P[1][0] * di) % 9, (P[0][0] * di) % 9]]
    c2 = ((c[0] * Pi[0][0] + c[1] * Pi[1][0]) % 9, (c[0] * Pi[0][1] + c[1] * Pi[1][1]) % 9)
    f1 = sum(1 for x in pts if (c2[0] * x[0] + c2[1] * x[1]) % 9 == 0)
    ok &= f0 == f1
check('Q8 information resolution invariant under transport by GL_2(Z/9) (100 random changes of coordinates)', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
