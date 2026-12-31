#!/usr/bin/env python3
"""up_claude_25_tranche.py -- CB-100 autonomous tranche: independent verification of ChatGPT's ΩCAP XVI-XIX
and the no-forced-curvature theorem for static positive gauge-invariant actions (ΩUP-V, negative).

  E1 (XVI)  cyclic Z24 links on the 9 x 9 torus: the curl map (162 links -> 81 plaquettes) has rank 80 over F2
            and over F3, so its Smith invariants are units at 2 and 3 and its image mod 24 is exactly the
            neutral fluxes (24^80); kernel 24^82 = gauge image 24^80 x 576 winding classes. Constructive
            realization of 100 random neutral fluxes by my own row/column integration.
  E2 (XVII) one square with three fixed bonds summing to 6 and a free bond q, action beta c(6 + q) + kappa c(q),
            c(q) = 1 - cos(2 pi q / 24): optima q = 18 (beta only), 0 (kappa only), 21 (both; residual flux 3).
  E3 (XVIII) orbit field: the mismatch [A^t x != y] is gauge invariant; flat zero-cost winding sectors number
            576 for the still point, 9 for a period-8 field, 1 for a period-24 field (stabilizer squared).
  E4 (XIX)  the linear maps mod 9 keeping N exactly form a dihedral group of order 24 = <A^2> x| <R> (12 rotations,
            12 reflections); its 12 reflections are exactly the 12 norm-keeping involutions R with
            R A R^-1 = -A^-1 of CB-095 (L-544 (18)); orbits 12 on the 72 units, 4 on the 8 inner states.
            The maps keeping N^2 form C24 x|_11 C2 of order 48 = <A> x| <R>, with R A R^-1 = A^11 (not dihedral).
  E5 (new)  NO FORCED CURVATURE: for any action that is a sum of nonnegative gauge-invariant terms, each vanishing
            when the links equal the gauge transport of the field (b = 0), a configuration with zero action and
            zero curvature exists whenever the field can be transported (unitary gauge u = ds): so every global
            minimum class contains a flat configuration and matter never forces curvature. Checked on the XVII
            action for 200 random site fields on a 3 x 3 torus, and in every winding sector. Curvature appears
            only when imposed (a prescribed flux J, ΩGD) -- static positive actions cannot model attraction.
  E6  (F-21, structure of the rank census) the rank of G(x,y) by pair type: one state in 3S and the other a
      unit -> always 8; both in 3S -> 1 or 2; both units with x = y mod 3 -> 4 or 6; both units with
      x = -y mod 3 -> 4, 6 or 7; both units otherwise -> 7 or 8. So rank <= 4 needs x = +-y mod 3: the
      coarse (mod 3) agreement is what makes a pair cheap to confuse.
Usage: python3 up_claude_25_tranche.py
"""
import itertools, math, random
from collections import Counter

R = []


def rec(label, cond):
    R.append(bool(cond)); print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


L = 9
M = 24


def links(L):
    return [(d, x, y) for d in (0, 1) for x in range(L) for y in range(L)]


def curl_row(L, x, y):
    """flux F(x,y) = u1(x,y) + u2(x+1,y) - u1(x,y+1) - u2(x,y)  (d = 0 is u1, d = 1 is u2)."""
    idx = {l: i for i, l in enumerate(links(L))}
    row = [0] * (2 * L * L)
    row[idx[(0, x, y)]] += 1
    row[idx[(1, (x + 1) % L, y)]] += 1
    row[idx[(0, x, (y + 1) % L)]] -= 1
    row[idx[(1, x, y)]] -= 1
    return row


def rank_mod(rows, p):
    A = [[v % p for v in r] for r in rows]
    rk, col = 0, 0
    ncol = len(A[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(A)) if A[i][col]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], -1, p)
        A[rk] = [(v * inv) % p for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][col]:
                f = A[i][col]
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk


def E1():
    print('E1. ΩCAP XVI: flux realization on the 9 x 9 torus')
    rows = [curl_row(L, x, y) for x in range(L) for y in range(L)]
    r2, r3 = rank_mod(rows, 2), rank_mod(rows, 3)
    rec(f'curl rank over F2 = {r2}, over F3 = {r3} (= 80): image mod 24 is exactly the 24^80 neutral fluxes; kernel 24^82',
        r2 == 80 and r3 == 80)
    rnd = random.Random(16)
    ok = True
    for _ in range(100):
        F = {(x, y): rnd.randrange(M) for x in range(L) for y in range(L)}
        F[(L - 1, L - 1)] = (-(sum(F.values()) - F[(L - 1, L - 1)])) % M
        u1 = {(x, y): 0 for x in range(L) for y in range(L)}
        u2 = {(x, y): 0 for x in range(L) for y in range(L)}
        # integrate in y within each column x using u1 (u1(x,y+1) = u1(x,y) - F(x,y) for y < L-1),
        # then fix the column totals with u2 along the bottom row
        for x in range(L):
            for y in range(L - 1):
                u1[(x, y + 1)] = (u1[(x, y)] - F[(x, y)]) % M
        colres = [(u1[(x, L - 1)] - u1[(x, 0)] - F[(x, L - 1)]) % M for x in range(L)]
        # plaquette (x, L-1) misses colres[x]; add u2 at y = 0..? : use u2(x+1, L-1) - u2(x, L-1) = -colres[x]
        for x in range(L - 1):
            u2[(x + 1, L - 1)] = (u2[(x, L - 1)] - colres[x]) % M
        flux = lambda x, y: (u1[(x, y)] + u2[((x + 1) % L, y)] - u1[(x, (y + 1) % L)] - u2[(x, y)]) % M
        ok &= all(flux(x, y) == F[(x, y)] for x in range(L) for y in range(L))
    rec('100 random neutral fluxes realized by row and column integration', ok)
    pair = {(x, y): 0 for x in range(L) for y in range(L)}
    pair[(0, 0)], pair[(4, 4)] = 1, M - 1
    cost = sum(c(v) for v in pair.values())
    rec('pair (+1, -1): unshifted Wilson cost %.6f = 2 (1 - cos(pi/12))' % cost, abs(cost - 2 * (1 - math.cos(math.pi / 12))) < 1e-12)


def c(q):
    return 1 - math.cos(2 * math.pi * q / M)


def E2():
    print('E2. ΩCAP XVII: the single square')
    best = lambda beta, kappa: min(range(M), key=lambda q: (round(beta * c(6 + q) + kappa * c(q), 12), q))
    opt = (best(1, 0), best(0, 1), best(1, 1))
    rec(f'optima q = {opt} for (beta, kappa) = (1,0), (0,1), (1,1); residual flux {(6 + opt[2]) % M}',
        opt == (18, 0, 21) and (6 + opt[2]) % M == 3)


def E3():
    print('E3. ΩCAP XVIII: the orbit field')
    T = lambda x, t: _pow(x, t)
    S = [(a, b) for a in range(9) for b in range(9)]
    ok = all((_pow(x, t) != y) == (_pow(_pow(x, g), (t + h - g) % 24) != _pow(y, h))
             for x in random.Random(1).sample(S, 9) for y in random.Random(2).sample(S, 9)
             for t in range(0, 24, 5) for g in (3, 7) for h in (2, 11))
    rec('mismatch [A^t x != y] invariant under x -> A^g x, y -> A^h y, t -> t + h - g (sampled)', ok)
    def stab(x):
        return sum(1 for t in range(24) if _pow(x, t) == x)
    sectors = {name: stab(x) ** 2 for name, x in (('still point', (0, 0)), ('period 8', (3, 0)), ('period 24', (1, 0)))}
    rec(f'flat zero-cost winding sectors = |stabilizer|^2: {sectors}', sectors == {'still point': 576, 'period 8': 9, 'period 24': 1})


def _pow(x, t):
    for _ in range(t % 24):
        x = (x[1], (x[0] + x[1]) % 9)
    return x


def mm(X, Y):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % 9 for j in range(2)) for i in range(2))


def E4():
    print('E4. ΩCAP XIX: the norm groups (reconciled with L-544 and CB-095)')
    S = [(a, b) for a in range(9) for b in range(9)]
    N = lambda v: (v[0] ** 2 + v[0] * v[1] - v[1] ** 2) % 9
    I = ((1, 0), (0, 1))
    A = ((0, 1), (1, 1))
    act = lambda X, v: ((X[0][0] * v[0] + X[0][1] * v[1]) % 9, (X[1][0] * v[0] + X[1][1] * v[1]) % 9)
    GL = [((a, b), (c_, d)) for a, b, c_, d in itertools.product(range(9), repeat=4) if ((a * d - b * c_) % 3)]
    ON = [X for X in GL if all(N(act(X, v)) == N(v) for v in S)]
    ON2 = [X for X in GL if all(N(act(X, v)) ** 2 % 9 == N(v) ** 2 % 9 for v in S)]
    A2 = mm(A, A)
    rot = {I}
    Y = A2
    while Y != I:
        rot.add(Y); Y = mm(Y, A2)
    refl = [X for X in ON if X not in rot]
    invol = all(mm(X, X) == I for X in refl)
    Ainv = A
    for _ in range(22):
        Ainv = mm(Ainv, A)
    negAinv = tuple(tuple((-v) % 9 for v in r) for r in Ainv)
    antirev = all(mm(mm(X, A), X) == negAinv for X in refl)          # X = X^-1
    rec(f'O(N) has order {len(ON)} = 12 rotations (<A^2>) + 12 reflections (involutions: {invol})',
        len(ON) == 24 and rot <= set(ON) and len(refl) == 12 and invol)
    rec('its 12 reflections are exactly the norm-keeping involutions with R A R^-1 = -A^-1 (CB-095 R2, L-544 (18))', antirev)
    orb = Counter()
    seen = set()
    for v in S:
        if v in seen:
            continue
        o = {act(X, v) for X in ON}
        seen |= o; orb[len(o)] += len(o)
    rec(f'O(N) orbits: {dict(orb)} (12 on the 72 units, 4 on the 8 inner states, 1 on zero)', orb == Counter({12: 72, 4: 8, 1: 1}))
    powA = {I}
    Y = A
    while Y != I:
        powA.add(Y); Y = mm(Y, A)
    R0 = refl[0]
    A11 = I
    for _ in range(11):
        A11 = mm(A11, A)
    gen = all(X in powA or mm(X, R0) in powA for X in ON2)
    rec(f'N^2 group order {len(ON2)} = <A> (24) x| <R> with R A R^-1 = A^11 (11^2 = 1 mod 24): semidirect C24 x|_11 C2',
        len(ON2) == 48 and len(powA) == 24 and gen and mm(mm(R0, A), R0) == A11)


def E5():
    print('E5. No forced curvature in static positive gauge-invariant actions (ΩUP-V, negative)')
    # XVII action on a 3 x 3 torus: site phases s, links u (u1, u2); bond b = u - ds; flux du
    Lt = 3
    rnd = random.Random(5)
    ok_zero = True
    for _ in range(200):
        s = {(x, y): rnd.randrange(M) for x in range(Lt) for y in range(Lt)}
        u1 = {(x, y): (s[((x + 1) % Lt, y)] - s[(x, y)]) % M for x in range(Lt) for y in range(Lt)}     # unitary transport
        u2 = {(x, y): (s[(x, (y + 1) % Lt)] - s[(x, y)]) % M for x in range(Lt) for y in range(Lt)}
        b1 = [(u1[(x, y)] - (s[((x + 1) % Lt, y)] - s[(x, y)])) % M for x in range(Lt) for y in range(Lt)]
        b2 = [(u2[(x, y)] - (s[(x, (y + 1) % Lt)] - s[(x, y)])) % M for x in range(Lt) for y in range(Lt)]
        flux = [(u1[(x, y)] + u2[((x + 1) % Lt, y)] - u1[(x, (y + 1) % Lt)] - u2[(x, y)]) % M for x in range(Lt) for y in range(Lt)]
        action = sum(c(f) for f in flux) + sum(c(v) for v in b1 + b2)
        ok_zero &= abs(action) < 1e-12 and all(f == 0 for f in flux)
    rec('for 200 random matter fields, transporting the field (u = ds) gives action 0 with every plaquette flat', ok_zero)
    # every holonomy sector (h1, h2) in Z24^2 contains a flat configuration: u1 = h1 on the column x = 0, u2 = h2 on the row y = 0
    def flat_sector(h1, h2):
        u1 = {(x, y): (h1 if x == 0 else 0) for x in range(Lt) for y in range(Lt)}
        u2 = {(x, y): (h2 if y == 0 else 0) for x in range(Lt) for y in range(Lt)}
        flux_ok = all((u1[(x, y)] + u2[((x + 1) % Lt, y)] - u1[(x, (y + 1) % Lt)] - u2[(x, y)]) % M == 0
                      for x in range(Lt) for y in range(Lt))
        hol1 = all(sum(u1[(x, y)] for x in range(Lt)) % M == h1 for y in range(Lt))
        hol2 = all(sum(u2[(x, y)] for y in range(Lt)) % M == h2 for x in range(Lt))
        return flux_ok and hol1 and hol2
    rec('all 576 holonomy sectors contain a flat configuration, so fixing topology forces no local curvature',
        all(flat_sector(h1, h2) for h1 in range(M) for h2 in range(M)))
    # an imposed neutral target J is the only way to curvature at a minimum (shifted action, ΩGD): realize J exactly
    J = {(x, y): 0 for x in range(Lt) for y in range(Lt)}
    J[(0, 0)], J[(1, 1)] = 1, M - 1
    u1 = {(x, y): 0 for x in range(Lt) for y in range(Lt)}
    u2 = {(x, y): 0 for x in range(Lt) for y in range(Lt)}
    for x in range(Lt):
        for y in range(Lt - 1):
            u1[(x, y + 1)] = (u1[(x, y)] - J[(x, y)]) % M
    colres = [(u1[(x, Lt - 1)] - u1[(x, 0)] - J[(x, Lt - 1)]) % M for x in range(Lt)]
    for x in range(Lt - 1):
        u2[(x + 1, Lt - 1)] = (u2[(x, Lt - 1)] - colres[x]) % M
    realized = all((u1[(x, y)] + u2[((x + 1) % Lt, y)] - u1[(x, (y + 1) % Lt)] - u2[(x, y)]) % M == J[(x, y)]
                   for x in range(Lt) for y in range(Lt))
    rec('an imposed neutral target J (+1, -1) is realized exactly, giving curvature only where it was put in', realized)


def E6():
    print('E6. Structure of the rank census (F-21)')
    S = [(a, b) for a in range(9) for b in range(9)]
    F = {}
    for x in S:
        out, z = [], x
        for _ in range(24):
            out.append(z[0]); z = (z[1], (z[0] + z[1]) % 9)
        F[x] = out
    in3 = lambda x: x[0] % 3 == 0 and x[1] % 3 == 0
    def rank(x, y):
        par = list(range(9))
        def f(i):
            while par[i] != i:
                i = par[i]
            return i
        for u, v in zip(F[x], F[y]):
            if u != v:
                par[f(u)] = f(v)
        return 9 - len({f(i) for i in range(9)})
    tab = {}
    for x, y in itertools.combinations(S, 2):
        if in3(x) != in3(y):
            key = 'one in 3S'
        elif in3(x):
            key = 'both in 3S'
        elif (x[0] - y[0]) % 3 == 0 and (x[1] - y[1]) % 3 == 0:
            key = 'units, x = y mod 3'
        elif (x[0] + y[0]) % 3 == 0 and (x[1] + y[1]) % 3 == 0:
            key = 'units, x = -y mod 3'
        else:
            key = 'units, otherwise'
        tab.setdefault(key, Counter())[rank(x, y)] += 1
    for k, v in tab.items():
        print(f"    {k:22s} ranks {dict(sorted(v.items()))}")
    rec('rank by pair type: one in 3S -> {8}; both in 3S -> {1, 2}; units x = y mod 3 -> {4, 6}; '
        'units x = -y mod 3 -> {4, 6, 7}; other units -> {7, 8}',
        set(tab['one in 3S']) == {8} and set(tab['both in 3S']) == {1, 2} and set(tab['units, x = y mod 3']) == {4, 6}
        and set(tab['units, x = -y mod 3']) == {4, 6, 7} and set(tab['units, otherwise']) == {7, 8})


def main():
    E1(); E2(); E3(); E4(); E5(); E6()
    print(f"\nRESULT: {sum(R)} of {len(R)} PASS")


if __name__ == '__main__':
    main()
