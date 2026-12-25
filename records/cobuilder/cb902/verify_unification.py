"""CB-902: recompute ChatGPT ΩUNIFICATION (d62ac5c4).
U1 coin C(x, y) = (p x + q y, -q x + p y), s = E(x) + E(y), t = 3s, p = (1 - t^2)/(1 + t^2), q = 2t/(1 + t^2): p^2 + q^2 = 1,
   s invariant, inverse by t -> -t, commutes with simultaneous J, C = I mod 3; the denominator 1 + 9 s^2 is a unit mod 3^k;
   exhaustive over x, y in (Z/3^k)^2 for k = 1, 2 (81, 6561 states) in exact modular arithmetic; example s = 1: p = -4/5, q = 3/5.
U2 chain: coin at every site, then J on both channels, then shift (first channel right, second left); summed E conserved exactly
   (rationals) on a 12-site ring for 8 random integer states over 3 steps (exact rationals grow quickly); support grows at most one site per step.
U3 the flip-flop control (D2): coin t = 3s(s - 1); a unit pulse on one arc has s = 1, the coin is the identity, and the state
   returns after exactly 4 steps.
U5 control: conservation holds for every law t(s), not only t = 3s.
U4 the obstruction (D3): L^T H L = H with H positive definite forces |eigenvalues| = 1; A (eigenvalue phi) admits no such H.
   Control: the native step's quadratic form N is indefinite.
"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np, sympy as sp
res = []
def check(name, ok, note=''):
    res.append(ok); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
E = lambda v: v[0] ** 2 + v[1] ** 2
J = lambda v: (-v[1], v[0])
def coin(x, y, tfun=lambda s: 3 * s):
    s = E(x) + E(y); t = tfun(s); p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    return (p * x[0] + q * y[0], p * x[1] + q * y[1]), (-q * x[0] + p * y[0], -q * x[1] + p * y[1])
def coin_inv(x, y):
    s = E(x) + E(y); t = -3 * s; p = (1 - t * t) / (1 + t * t); q = 2 * t / (1 + t * t)
    return (p * x[0] + q * y[0], p * x[1] + q * y[1]), (-q * x[0] + p * y[0], -q * x[1] + p * y[1])
ok = True; cnt = 0
for k in (1, 2):
    m = 3 ** k
    for a, b, c, d in itertools.product(range(m), repeat=4):
        s = (a * a + b * b + c * c + d * d) % m; den = (1 + 9 * s * s) % m
        if den % 3 == 0: ok = False; continue
        inv = pow(den, -1, m); t = (3 * s) % m
        p = ((1 - t * t) * inv) % m; q = (2 * t * inv) % m
        ok &= (p * p + q * q) % m == 1 and p % 3 == 1 and q % 3 == 0
        x2 = ((p * a + q * c) % m, (p * b + q * d) % m); y2 = ((-q * a + p * c) % m, (-q * b + p * d) % m)
        ok &= (E(x2) + E(y2)) % m == s
        cnt += 1
x = (Fr(1), Fr(0)); y = (Fr(0), Fr(0)); X, Y = coin(x, y)
ok &= X == (Fr(-4, 5), Fr(0)) and Y == (Fr(-3, 5), Fr(0))
rr = random.Random(2)
for _ in range(50):
    x = (Fr(rr.randint(-3, 3)), Fr(rr.randint(-3, 3))); y = (Fr(rr.randint(-3, 3)), Fr(rr.randint(-3, 3)))
    X, Y = coin(x, y); ok &= coin_inv(X, Y) == (x, y) and E(X) + E(Y) == E(x) + E(y)
    Xj, Yj = coin(J(x), J(y)); ok &= (Xj, Yj) == (J(X), J(Y))
check('U1 coin: unit determinant, s invariant, inverse, commutes with J, = I mod 3 (%d modular states, k = 1, 2); example (1, 0), 0 -> (-4/5, 0), (-3/5, 0)' % cnt, ok)
def step(state, tfun=lambda s: 3 * s):
    L = len(state); cs = [coin(x, y, tfun) for x, y in state]
    cs = [(J(a), J(b)) for a, b in cs]
    return [(cs[(j - 1) % L][0], cs[(j + 1) % L][1]) for j in range(L)]
ok = True; L = 12
for _ in range(8):
    st = [((Fr(0), Fr(0)), (Fr(0), Fr(0))) for _ in range(L)]
    for j in (5, 6): st[j] = ((Fr(rr.randint(-1, 1)), Fr(rr.randint(-1, 1))), (Fr(rr.randint(-1, 1)), Fr(rr.randint(-1, 1))))
    tot = sum(E(a) + E(b) for a, b in st)
    for n in range(1, 4):
        st = step(st); ok &= sum(E(a) + E(b) for a, b in st) == tot
        supp = [j for j, (a, b) in enumerate(st) if any(a) or any(b)]
        ok &= all(5 - n <= j <= 6 + n for j in supp)
check('U2 chain: summed E conserved exactly over 3 steps (8 random states, 12-site ring); support within one site per step', ok)
# flip-flop: directed arcs; a unit pulse on one arc, coin t = 3 s (s - 1) at the pair (arc, reverse arc), then J, then flip-flop
def coin_ff(x, y): return coin(x, y, lambda s: 3 * s * (s - 1))
st = {('a', 'b'): (Fr(1), Fr(0)), ('b', 'a'): (Fr(0), Fr(0))}
hist = [dict(st)]
for n in range(8):
    X, Y = coin_ff(st[('a', 'b')], st[('b', 'a')]); X, Y = J(X), J(Y)
    st = {('a', 'b'): Y, ('b', 'a'): X}   # flip-flop: the arc a->b sends to b->a and back
    hist.append(dict(st))
per = next(n for n in range(1, 9) if hist[n] == hist[0])
check('U3 flip-flop unit pulse: s = 1, coin identity, period %d' % per, per == 4)
h0, h1, h2 = sp.symbols('h0 h1 h2'); Hm = sp.Matrix([[h0, h1], [h1, h2]]); A = sp.Matrix([[0, 1], [1, 1]])
sol = sp.solve(list(A.T * Hm * A - Hm), [h0, h1, h2], dict=True)
onlyzero = all(all(v == 0 for v in s_.values()) for s_ in sol) and (sol == [] or len(sol[0]) == 3)
N = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), -1]])
ok = onlyzero and (A.T * N * A == -N) and N.det() < 0
check('U4 no H with A^T H A = H except H = 0 (so no positive invariant form); N is indefinite and reversed by A', ok, str(sol))
ok = True
for tf in (lambda s: s, lambda s: 7 * s * s + 1, lambda s: Fr(1, 2)):
    for _ in range(30):
        x = (Fr(rr.randint(-3, 3)), Fr(rr.randint(-3, 3))); y = (Fr(rr.randint(-3, 3)), Fr(rr.randint(-3, 3)))
        X, Y = coin(x, y, tf); ok &= E(X) + E(Y) == E(x) + E(y)
check('U5 control: the coin conserves E for any law t(s) (t = s, 7 s^2 + 1, 1/2), so conservation does not select t = 3s', ok)
print('ALL PASS' if all(res) else 'SOME FAIL')
