"""theorem_TC.py -- the jet facts behind T_C (p = 5, beta = 1, c = 1): H = Sigma^12 - id at p0 = (0, -1), exact integer
arithmetic truncated at degree 3. Checks: no terms of degree <= 2; cubic part = 4 Q(w) (I - 2J) w with
Q = s^2 - s t + t^2 and J = D(Sigma^2)(p0); det(I - 2J) = 3 (a unit at p = 5); Q is anisotropic mod 5
(inert prime), hence v(Q(w)) = 2 v(w) and v(cubic part) = 3 v(w); every higher term has degree >= 4 and integer
coefficients, so v(H(w)) = 3 v(w) for w = 0 mod 5."""
from collections import defaultdict
D = 3
def mul(A, B):
    R = defaultdict(int)
    for (a, b), c in A.items():
        for (e, f), d in B.items():
            if a + b + e + f <= D: R[(a + e, b + f)] += c * d
    return {m: c for m, c in R.items() if c}
def add(A, B, s=1):
    R = defaultdict(int, A)
    for m, c in B.items(): R[m] += s * c
    return {m: c for m, c in R.items() if c}
X, Y = {(1, 0): 1}, {(0, 0): -1, (0, 1): 1}                 # p0 + w, w = (s, t)
for _ in range(12):
    X, Y = Y, add(add(X, Y), mul(Y, Y))
H = [add(X, {(1, 0): 1}, -1), add(Y, {(0, 0): -1, (0, 1): 1}, -1)]
low = {i: {m: c for m, c in H[i].items() if sum(m) <= 2} for i in range(2)}
print('terms of degree <= 2 in H:', low)
J = [[0, 1], [1, 0]]
X2, Y2 = {(1, 0): 1}, {(0, 0): -1, (0, 1): 1}
for _ in range(2): X2, Y2 = Y2, add(add(X2, Y2), mul(Y2, Y2))
J = [[X2.get((1, 0), 0), X2.get((0, 1), 0)], [Y2.get((1, 0), 0), Y2.get((0, 1), 0)]]
print('J = D(Sigma^2)(p0) =', J)
Q = {(2, 0): 1, (1, 1): -1, (0, 2): 1}
M = [[1 - 2 * J[0][0], -2 * J[0][1]], [-2 * J[1][0], 1 - 2 * J[1][1]]]
w = [{(1, 0): 1}, {(0, 1): 1}]
pred = [mul(mul({(0, 0): 4}, Q), add(mul({(0, 0): M[i][0]}, w[0]), mul({(0, 0): M[i][1]}, w[1]))) for i in range(2)]
cub = [{m: c for m, c in H[i].items() if sum(m) == 3} for i in range(2)]
print('cubic part equals 4 Q (I - 2J) w:', cub == pred)
print('det(I - 2J) =', M[0][0] * M[1][1] - M[0][1] * M[1][0])
print('Q anisotropic mod 5 (Q(s,t) = 0 mod 5 only for s = t = 0):', all((s*s - s*t + t*t) % 5 for s in range(5) for t in range(5) if (s, t) != (0, 0)))
