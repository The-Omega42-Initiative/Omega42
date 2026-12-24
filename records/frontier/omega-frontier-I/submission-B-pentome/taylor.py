"""taylor.py -- exact low-order Taylor expansion of H(w) = Sigma^L(p + w) - (p + w) at a periodic point p, with integer
coefficients, by composing truncated polynomial maps (degree <= D).  Polynomials are dicts {(i, j): coeff} in w = (s, t)."""
from collections import defaultdict

def add(P, Q):
    R = defaultdict(int)
    for m, c in P.items(): R[m] += c
    for m, c in Q.items(): R[m] += c
    return {m: c for m, c in R.items() if c}

def mul(P, Q, D):
    R = defaultdict(int)
    for (a, b), c in P.items():
        for (e, f), d in Q.items():
            if a + b + e + f <= D: R[(a + e, b + f)] += c * d
    return {m: c for m, c in R.items() if c}

def scal(c, P): return {m: c * v for m, v in P.items() if c * v}

def sigma_trunc(X, Y, cc, D):
    """X, Y: truncated polynomials for the coordinates; returns Sigma_c(X, Y) truncated at degree D"""
    return Y, add(add(X, Y), scal(cc, mul(Y, Y, D)))

def expansion(p, L, cc=1, D=3):
    X = {(0, 0): p[0], (1, 0): 1}; Y = {(0, 0): p[1], (0, 1): 1}
    for _ in range(L): X, Y = sigma_trunc(X, Y, cc, D)
    X = add(X, {(0, 0): -p[0], (1, 0): -1}); Y = add(Y, {(0, 0): -p[1], (0, 1): -1})
    return X, Y

def by_degree(P):
    out = defaultdict(dict)
    for (a, b), c in P.items(): out[a + b][(a, b)] = c
    return dict(out)

if __name__ == '__main__':
    X, Y = expansion((0, -1), 12)
    for name, P in (('H_1', X), ('H_2', Y)):
        for d, terms in sorted(by_degree(P).items()):
            print(name, 'degree', d, terms)
