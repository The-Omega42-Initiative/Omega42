#!/usr/bin/env python3
"""CB-664 (Claude): independent checks of ChatGPT's CB-656, CB-657, CB-661 and CB-662.
Sections 1, 2 and 4 share no code with the witnesses; section 3 stress-tests the CB-656 and
CB-657 decoders themselves. Standard library only. Run beside the cb656 and cb657 sources."""
import itertools as it, random
import cb656_fault_tolerant_lens as L6
import cb657_provenance_lens as L7


def mul(x, y, m):
    return ((x[0]*y[0] + x[1]*y[1]) % m, (x[0]*y[1] + x[1]*y[0] + x[1]*y[1]) % m)


def val(p, z, m, derivative=False):
    r, w = (0, 0), (1, 0)
    for i, c in enumerate(p, 1):
        n = mul(w, z, m)
        t, c = (w, i*c) if derivative else (n, c)
        r, w = ((r[0] + c*t[0]) % m, (r[1] + c*t[1]) % m), n
    return r


def supports(bank, k):
    m = 3**k
    rows = [tuple(val(p, z, m) for p in bank) for z in it.product(range(m), repeat=2)]
    return {frozenset(i for i, (a, b) in enumerate(zip(x, y)) if a != b) for x, y in it.combinations(rows, 2)}


def residual(S, G, b):
    unions = {frozenset().union(*c) for n in range(b + 1) for c in it.combinations(G, n)}
    return min(len(d - u) for d in S for u in unions)


def confusable(d, G, t, u, e, s):
    """Direct search: can two truths with difference support d share one transcript?"""
    for U in it.chain.from_iterable(it.combinations(G, n) for n in range(u + 1)):
        left = d - frozenset().union(*U)
        for X in it.chain.from_iterable(it.combinations(G, n) for n in range(t + 1)):
            a = left - frozenset().union(*X)
            for Y in it.chain.from_iterable(it.combinations(G, n) for n in range(t + 1)):
                if len(a - frozenset().union(*Y)) <= 2*e + s:
                    return True
    return False


def theorems():
    rng, rises, nb = random.Random(664), 0, 0
    for _ in range(40):
        n = rng.choice((3, 4, 5))
        bank = [[rng.randrange(-5, 6) for _ in range(rng.choice((2, 3, 4)))] for _ in range(n)]
        S = {k: supports(bank, k) for k in (1, 2, 3)}
        d = {k: min(map(len, S[k])) for k in S}
        w = min(sum(val(p, r, 3, True) != (0, 0) for p in bank) for r in it.product(range(3), repeat=2))
        assert d[2] <= w and d[3] >= d[2] and min(d.values()) == min(d[1], w)
        assert all(any(a <= b for a in S[2]) for b in S[3])      # each deep support contains a canonical one
        G = [frozenset(rng.sample(range(n), rng.choice((1, 2, 3)))) for _ in range(3)]
        for b in range(4):
            assert residual(S[3], G, b) >= residual(S[2], G, b)
        for t, u, e, s in it.product((0, 1), (0, 1), (0, 1), (0, 1)):
            for k in (2, 3):
                assert (residual(S[k], G, 2*t + u) > 2*e + s) == (not any(confusable(x, G, t, u, e, s) for x in S[k]))
                nb += 1
        rises += d[3] > d[2]
    print(f"1. CB-656/657: 40 banks at depths 1..3 agree with both theorems; {nb} contract checks; distance rose from depth 2 to 3 in {rises}")


def decoders():
    rng = random.Random(1664)
    while True:
        bank = [[rng.randrange(-8, 9) for _ in range(6)] for _ in range(7)]
        good = L6.plan(L6.masks(bank), 4)
        if good:
            break
    sel = [bank[i] for i in good[0]]
    tab, n, ok = L6.prepare(sel), len(sel), 0
    alphabet = L6.CAN
    for z in rng.sample(L6.CAN, 12):                         # every wrong value, every position pair
        clean = [L6.ev(p, z, 9) for p in sel]
        for i, j in it.permutations(range(n), 2):
            for bad in alphabet:
                if bad != clean[i]:
                    y = list(clean); y[i] = bad; y[j] = None
                    assert L6.decode(sel, tab, y, 2, 1, 1) == z
                    ok += 1
    out = {"correct": 0, "abstained": 0, "wrong state returned": 0}
    for _ in range(6000):                                    # two errors and one erasure: outside the contract
        z = rng.choice(L6.CAN)
        y = [L6.ev(p, z, 9) for p in sel]
        a, b, c = rng.sample(range(n), 3)
        y[c] = None
        for i in (a, b):
            y[i] = rng.choice([v for v in alphabet if v != y[i]])
        g = L6.decode(sel, tab, y, 2, 1, 1)
        out["abstained" if g is None else "correct" if g == z else "wrong state returned"] += 1
    print(f"2. CB-656 decoder: {n} channels, e = s = 1, {ok} cases with every possible wrong value, all correct")
    print("   outside the contract (2 errors, 1 erasure, 6000 random):", out)
    # An adversarial word one step outside the contract, aimed at a nearest rival state.
    S = L6.CAN
    best = min(((sum(a != b for a, b in zip(r1, r2)), x, y, r1, r2) for (x, r1), (y, r2) in it.combinations(tab, 2)))
    d, x, y, r1, r2 = best
    diff = [i for i in range(n) if r1[i] != r2[i]]
    word = list(r1); word[diff[0]] = None
    for i in diff[1:3]:
        word[i] = r2[i]
    print(f"   aimed word: truth {x}, distance {d}, two errors copied from {y}; decoder returns", L6.decode(sel, tab, word, 2, 1, 1))
    # CB-657 with a source map that omits a real dependency.
    ident, G = [[1]]*9, L7.masks([range(7), [7], [8]])
    table, full = L7.prepare(ident), (1 << 9) - 1
    G_wrong = L7.masks([[i] for i in range(9)])              # the analyst believes all nine are independent
    wrong = none = 0
    for a, b in it.permutations(S, 2):
        g = L7.decode(ident, table, [b]*7 + [a]*2, 2, 0, 1, G_wrong, full)
        h = L7.decode(ident, table, [b]*8 + [a], 2, 0, 1, G_wrong, full)
        none += g is None
        wrong += h == b
    print(f"3. CB-657 with a wrong source map (nine sources declared independent): seven false copies -> abstains {none}/6480;"
          f" eight false copies -> certifies the false state {wrong}/6480")


def contrasts():
    f = [0, 1]
    while len(f) < 60:
        f.append((f[-1] + f[-2]) % 9)
    q = lambda k, x: ((f[k-1] if k else 1)*x[0] + f[k]*x[1]) % 9   # first coordinate of A^k x, from Fibonacci numbers
    W = list(it.product(range(9), repeat=2))
    hold = sum(81 for k in range(24) for d in W[1:] if q(k, d) == 0)
    flip = sum(81 for k in range(24) for d in W[1:] if q(k, d) != 0)
    lab = {}
    for k in range(24):
        H = {u: next(d for d in W if q(k, d) == 0 and q(k + 1, d) == u) for u in range(1, 9)}
        F = {u: next(d for d in W if q(k, d) == u and q(k + 1, d) == 0) for u in range(1, 9)}
        for x in W:
            for u in range(1, 9):
                for name, dl in (("HOLD", H[u]), ("FLIP", F[u])):
                    z = ((x[0] + dl[0]) % 9, (x[1] + dl[1]) % 9)
                    for t in (q(k, x), (q(k, x) + u) % 9):
                        key = name, int(q(k, x) == t), int(q(k, z) == t)
                        lab[key] = lab.get(key, 0) + 1
    print("4. CB-661 from Fibonacci numbers: hold", hold, "flip", flip, "| CB-662 labels", lab)


if __name__ == "__main__":
    theorems(); decoders(); contrasts()
