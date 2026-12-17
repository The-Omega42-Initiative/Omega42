#!/usr/bin/env python3
"""DF-006: who keeps a voice decides whether a group can forget.

Model: n people on a connected network, each holding a number modulo 9. At every step each
person's new number is the sum of the numbers held by the people they are joined to, plus
their own number if they keep their own voice (a self-loop). The step is the matrix
M = A + D over Z/9: A the adjacency matrix of the network, D = diag(0 or 1) the voices.
The group never forgets when M is invertible, that is when det M is not 0 modulo 3.
For two people with exactly one voice, M is the Omega42 law T(a, b) = (b, a + b).

Computed while exploring; not a registered STP test. Run: python3 records/frontier/df_006.py
(networks of 2 to 6 people, under a second); add 7 to include all networks of seven (a minute or two).
"""
import sys
from itertools import product


def matrix(n, mask, voices, pairs):
    M = [[0] * n for _ in range(n)]
    for b, (i, j) in enumerate(pairs):
        if mask >> b & 1:
            M[i][j] = M[j][i] = 1
    for i in range(n):
        M[i][i] = voices >> i & 1
    return M


def det3(M):
    """Determinant modulo 3, by elimination."""
    M = [[x % 3 for x in r] for r in M]
    n, d = len(M), 1
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c]), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d = d * M[c][c] % 3
        for r in range(c + 1, n):
            if M[r][c]:
                f = M[r][c] * M[c][c] % 3          # the inverse of 1 is 1 and of 2 is 2
                M[r] = [(x - f * y) % 3 for x, y in zip(M[r], M[c])]
    return d % 3


def connected(n, mask, pairs):
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1 and u in (i, j):
                w = j if u == i else i
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
    return len(seen) == n


def classes(n, pairs):
    """Connected networks up to relabelling: (representative, number of labelled copies)."""
    index = {p: b for b, p in enumerate(pairs)}
    swaps = []
    for t in range(n - 1):
        s = {t: t + 1, t + 1: t}
        swaps.append([index[tuple(sorted((s.get(i, i), s.get(j, j))))] for i, j in pairs])
    seen, out = bytearray(1 << len(pairs)), []
    for m in range(1 << len(pairs)):
        if seen[m]:
            continue
        seen[m], orbit, k = 1, [m], 0
        while k < len(orbit):
            for s in swaps:
                w = 0
                for b, to in enumerate(s):
                    if orbit[k] >> b & 1:
                        w |= 1 << to
                if not seen[w]:
                    seen[w] = 1
                    orbit.append(w)
            k += 1
        if connected(n, m, pairs):
            out.append((m, len(orbit)))
    return out


def step(M, v):
    return tuple(sum(a * x for a, x in zip(r, v)) % 9 for r in M)


def loops(M, n):
    """Loop lengths of an invertible step on the 9^n states, as {length: number of loops}."""
    seen, out = set(), {}
    for v in product(range(9), repeat=n):
        if v in seen:
            continue
        k, w = 0, v
        while w not in seen:
            seen.add(w)
            w, k = step(M, w), k + 1
        out[k] = out.get(k, 0) + 1
    return dict(sorted(out.items(), reverse=True))


def image(M, n):
    return {step(M, v) for v in product(range(9), repeat=n)}


if __name__ == "__main__":
    print("PAIRS (one connection, 81 states)")
    for voices, name in ((0, "no voice"), (2, "one voice"), (3, "both voices")):
        M = matrix(2, 1, voices, [(0, 1)])
        im = image(M, 2)
        if det3(M):
            print(f"  {name}: M = {M}; never forgets; loops {loops(M, 2)}")
        else:
            agree = all(a == b for a, b in im)
            print(f"  {name}: M = {M}; forgets; {len(im)} of 81 states remain after one step; all agree: {agree}")

    print("ALL CONNECTED NETWORKS")
    for n in range(2, 8 if "7" in sys.argv[1:] else 7):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        shapes = labelled = good = 0
        worst, best, everyone, nobody = 1 << n, 0, 0, 0
        for m, copies in classes(n, pairs):
            ok = [v for v in range(1 << n) if det3(matrix(n, m, v, pairs))]
            assert ok, "counterexample: a network that forgets for every choice of voices"
            shapes += 1
            labelled += copies
            good += len(ok) * copies
            everyone += ((1 << n) - 1 in ok)
            nobody += (0 in ok)
            best = max(best, len(ok))
            if len(ok) < worst:
                worst, at = len(ok), []
            if len(ok) == worst:
                at.append(m)
            if m == (1 << len(pairs)) - 1:
                one_at_most = all(bin(v).count("1") <= 1 for v in ok)
        print(f"  n = {n}: {shapes} shapes ({labelled} labelled); safe choices per network from {worst} to {best} "
              f"of {1 << n}; the minimum only in the complete network: {at == [(1 << len(pairs)) - 1]}; "
              f"there, safe needs at most one voice: {one_at_most}; share of all choices {good / (labelled << n):.4f}; "
              f"safe with every voice: {everyone}; safe with no voice: {nobody}; networks with no safe choice: 0")

    print("THREE PEOPLE (729 states)")
    for mask, name in ((3, "a line (person 1 in the middle)"), (7, "a triangle")):
        pairs = [(0, 1), (0, 2), (1, 2)]
        for voices in range(8):
            M = matrix(3, mask, voices, pairs)
            who = [i + 1 for i in range(3) if voices >> i & 1]
            if det3(M):
                print(f"  {name}, voices {who}: never forgets; longest loop {max(loops(M, 3))}")
            else:
                print(f"  {name}, voices {who}: forgets; {len(image(M, 3))} of 729 states remain after one step")
