#!/usr/bin/env python3
"""CB-655 (Claude): independent checks of ChatGPT's CB-645, CB-647, CB-649, CB-651, CB-653 and CB-654.
Shares no code with the witnesses. Standard library only. Run: python3 claude_cb655_check.py
Ring: R_k = Z[phi]/3^k with phi^2 = phi + 1; a state a + b*phi is the pair (a, b)."""
import itertools as it, random
from functools import lru_cache


def mul(x, y, m):
    return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)


def val(p, z, m):                      # p: integer coefficients of z^1, z^2, ...
    r, w = (0, 0), (1, 0)
    for c in p:
        w = mul(w, z, m)
        r = ((r[0] + c*w[0]) % m, (r[1] + c*w[1]) % m)
    return r


def der(p, z, m):
    r, w = (0, 0), (1, 0)
    for i, c in enumerate(p, 1):
        r = ((r[0] + i*c*w[0]) % m, (r[1] + i*c*w[1]) % m)
        w = mul(w, z, m)
    return r


def states(m):
    return list(it.product(range(m), repeat=2))


def injective(bank, k):
    m, seen = 3**k, set()
    for z in states(m):
        t = tuple(val(p, z, m) for p in bank)
        if t in seen:
            return False
        seen.add(t)
    return True


def cond_A(bank):
    return injective(bank, 1)


def cond_B(bank):
    return all(any(der(p, z, 3) != (0, 0) for p in bank) for z in states(3))


def cb653():
    B = [[7,-3,7,0,6,4],[6,5,-3,6,8,8],[-5,-1,0,4,-2,-5],[8,-2,8,4,-5,1],[2,4,7,2,0,-5],[-6,0,-8,-5,-1,-3],[-1,7,4,3,-2,-1]]
    W = (4091, 3733, 704, 8088, 2622, 12562)
    v = [sum(w*B[i][j] for i, w in enumerate(W)) for j in range(6)]
    print("CB-653 integer identity W.B =", v, "; first entry modulo 3 =", v[0] % 3)
    u = [sum(w*B[i][j] for i, w in zip((0,1,2,4,6), (5,1,6,6,4))) % 9 for j in range(6)]
    print("CB-653 five-probe identity modulo 9 =", u)


def cb654():
    rng = random.Random(20261217)
    table, second, third, example = {}, 0, 0, None
    for t in range(6000):
        n = rng.choice((1, 1, 2, 2, 3))
        bank = [[rng.randrange(-4, 5) for _ in range(rng.choice((2, 3, 4)))] for _ in range(n)]
        a, b, i2 = cond_A(bank), cond_B(bank), injective(bank, 2)
        i3 = injective(bank, 3) if (i2 or a or b) and t % 4 == 0 else None
        table[a, b, i2] = table.get((a, b, i2), 0) + 1
        assert not (a and b) or (i2 and i3 is not False), bank          # sufficiency
        assert b or not i2, bank                                       # necessity of B from depth 2
        if i2 and i3 is not None:
            second += 1
            assert i3, bank                                            # depth 2 settles depth 3
        if i3 and not i2:
            third += 1
        if i2 and not a and example is None:
            example = bank
    print("CB-654 (A, B, injective at depth 2): count", {k: table[k] for k in sorted(table)})
    print("CB-654 banks injective at depth 2 and checked at depth 3:", second, "all injective;",
          "injective at 3 but not at 2:", third)
    print("CB-654 bank injective at depth 2 although residues collide (A fails):", example,
          "| depths 1..4:", [injective(example, k) for k in (1, 2, 3, 4)] if example else None)


def channels(k):
    m, S = 3**k, states(3**k)
    sq = lambda z: mul(z, z, m)
    orient = lambda z: z[0] % 3 or z[1] % 3
    return S, [(3, [sq(z) for z in S]), (3, [sq(((z[0]+1) % m, z[1])) for z in S]), (1, [orient(z) for z in S])]


def optimum(k, e, s, cap):
    """Least worst-case cost of identifying the state with at most e wrong symbols and s erasures."""
    S, ch = channels(k)
    need = {}
    for x in range(len(S)):
        for y in range(x):
            need[y, x] = min((c for c, f in ch if f[x] != f[y]), default=10**9)

    def bound(live):                    # a pair x, y needs r_x + r_y + 1 separating readings
        return max((need[x, y]*(r + q + 1) for (x, r), (y, q) in it.combinations(live, 2)), default=0)

    @lru_cache(None)
    def can(live, s, budget):
        if len(live) == 1:
            return True
        if bound(live) + s*min(c for c, _ in ch) > budget or budget <= 0:
            return False
        for c, f in ch:
            if c > budget:
                continue
            if s and not can(live, s - 1, budget - c):
                continue
            ok = True
            for y in {f[x] for x, _ in live} | {None}:
                nxt = tuple((x, r - (f[x] != y)) for x, r in live if r - (f[x] != y) >= 0)
                if nxt == live:
                    ok = False; break
                if nxt and not can(nxt, s, budget - c):
                    ok = False; break
            if ok:
                return True
        return False
    start = tuple((x, e) for x in range(len(S)))
    return next((b for b in range(1, cap + 1) if can(start, s, b)), None)


def pairs():
    for k in range(2, 7):
        m = 3**k
        sq = lambda z: mul(z, z, m)
        Q0, Q1 = sq, lambda z: sq(((z[0]+1) % m, z[1]))
        O = lambda z: z[0] % 3 or z[1] % 3
        p, q = ((0, 0), (0, m//3)), ((0, 1), (m - 2, m - 1))
        assert [f(p[0]) != f(p[1]) for f in (Q0, Q1, O)] == [False, True, False]
        assert [f(q[0]) != f(q[1]) for f in (Q0, Q1, O)] == [True, False, False]
    print("CB-647/649/651 exclusive pairs: only Q1 separates the first, only Q0 the second, at k = 2..6")


if __name__ == "__main__":
    cb653(); cb654(); pairs()
    for k, e, s in ((1, 1, 0), (2, 0, 0), (2, 1, 0), (2, 0, 1), (2, 1, 1), (2, 0, 2)):
        got = optimum(k, e, s, 6*e + 3*s + 6)
        print(f"adaptive optimum k={k} e={e} s={s}: {got} (formula 6e+3s+4 = {6*e+3*s+4})", flush=True)
