"""DF-007 (Daily Frontier, Historical revival of DF-001): the reachable futures of a learned move, over the integers.

Model: the Omega42 law with a learned move, v(t+1) = T v(t) + c(t), T(a, b) = (b, a + b), where at each step the
system adds nothing or the one move u it has learned. Over the integers Z^2 the map (a, b) -> a + b*phi sends T to
multiplication by phi (phi^2 = phi + 1), so the states reachable at exactly step n are T^n x + u_phi * V_n, where
V_n = { sum_{i<n} e_i phi^i : e_i in {0, 1} } and u_phi = a + b*phi for u = (a, b).

Theorem (DF-007): |V_n| = F(n+3) - 1 for every n >= 0, so every nonzero integer move u reaches exactly F(n+3) - 1
states at step n, from any start. The proof rests on the stacking property P(n): every element of V_n not in
V_{n-1} exceeds S_{n-1} = sum_{i<n-1} phi^i. This script checks every step of that proof exactly (no floating point),
checks the count for many moves, and computes where the count first breaks modulo 3^k.

Computed while exploring; not a registered STP test.
"""
import itertools

F = [0, 1]
while len(F) < 80:
    F.append(F[-1] + F[-2])


def phipow(k):
    """phi^k = F(k-1) + F(k) phi, as the integer pair (F(k-1), F(k)); phi^0 = (1, 0)."""
    return (1, 0) if k == 0 else (F[k - 1], F[k])


def sign(z):
    """Exact sign of x + y*phi = (2x + y + y*sqrt5)/2."""
    x, y = z
    p, q = 2 * x + y, y                      # sign of p + q*sqrt5
    if p >= 0 and q >= 0:
        return (p > 0 or q > 0) and 1 or 0
    if p <= 0 and q <= 0:
        return -1
    s = p * p - 5 * q * q                     # opposite signs: compare |p| with |q| sqrt5
    if s == 0:
        return 0
    return (1 if p > 0 else -1) if s > 0 else (1 if q > 0 else -1)


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def build(N):
    V = [{(0, 0)}]
    for n in range(1, N + 1):
        p = phipow(n - 1)
        V.append(V[-1] | {(a + p[0], b + p[1]) for a, b in V[-1]})
    return V


def S(m):
    """S_m = sum_{i<m} phi^i as an integer pair."""
    a = b = 0
    for i in range(m):
        p = phipow(i)
        a, b = a + p[0], b + p[1]
    return (a, b)


def reach_int(x, u, n):
    T = lambda v: (v[1], v[0] + v[1])
    R = {x}
    for _ in range(n):
        R = {T(v) for v in R} | {(T(v)[0] + u[0], T(v)[1] + u[1]) for v in R}
    return len(R)


def reach_mod(x, u, n, m):
    T = lambda v: (v[1] % m, (v[0] + v[1]) % m)
    R = {x}
    for _ in range(n):
        R = {T(v) for v in R} | {((T(v)[0] + u[0]) % m, (T(v)[1] + u[1]) % m) for v in R}
    return len(R)


if __name__ == '__main__':
    N = 24
    V = build(N)
    counts = [len(V[n]) for n in range(N + 1)]
    print('|V_n|, n = 0..%d:' % N, counts)
    print('equals F(n+3) - 1 for every n checked:', all(counts[n] == F[n + 3] - 1 for n in range(N + 1)))

    # The proof, step by step, checked exactly.
    PN = 18
    stack = all(all(sign(sub(z, S(n - 1))) > 0 for z in V[n] - V[n - 1]) for n in range(1, PN + 1))
    print('P(n) stacking: every new value exceeds S_{n-1}, n = 1..%d:' % PN, stack)
    split = all(V[n - 1] == {z for z in V[n] if sign(sub(S(n - 1), z)) >= 0} for n in range(1, PN + 1))
    print('V_{n-1} is exactly the part of V_n at or below S_{n-1}, n = 1..%d:' % PN, split)
    ident = all(S(n - 1) == tuple(a + b for a, b in zip(phipow(n - 1), S(n - 3))) for n in range(3, PN + 1))
    print('S_{n-1} = phi^(n-1) + S_{n-3}, n = 3..%d:' % PN, ident)
    overlap = all({w for w in V[n - 1] if (w[0] + phipow(n - 1)[0], w[1] + phipow(n - 1)[1]) in V[n - 1]} == V[n - 3]
                  for n in range(3, PN + 1))
    print('overlap {w in V_{n-1}: phi^(n-1) + w in V_{n-1}} = V_{n-3}, n = 3..%d:' % PN, overlap)
    rec = all(counts[n] == 2 * counts[n - 1] - counts[n - 3] for n in range(3, N + 1))
    print('recurrence |V_n| = 2|V_{n-1}| - |V_{n-3}|, n = 3..%d:' % N, rec)

    # Every nonzero integer move gives the same count, from any start.
    moves = [u for u in itertools.product(range(-3, 4), repeat=2) if u != (0, 0)]
    ok = all(reach_int((2, 5), u, n) == F[n + 3] - 1 for u in moves for n in range(1, 13))
    print('all %d nonzero moves with entries -3..3, start (2, 5), n = 1..12: count F(n+3) - 1:' % len(moves), ok)
    ok2 = all(reach_int(x, (1, 2), 10) == F[13] - 1 for x in [(0, 0), (7, -4), (100, 3)])
    print('move (1, 2) from three other starts, n = 10:', ok2)

    # Modulo 3^k: where the integer count first breaks, and the eventual size.
    print('modulo 3^k, move (0, 1), start (2, 5):')
    first_break = []
    for k in range(1, 6):
        m = 3 ** k
        T = lambda v: (v[1] % m, (v[0] + v[1]) % m)
        R, seq = {(2, 5)}, []
        while len(R) < m * m:
            R = {T(v) for v in R} | {(T(v)[0] % m, (T(v)[1] + 1) % m) for v in R}
            seq.append(len(R))
        n = next(t for t in range(1, len(seq) + 1) if seq[t - 1] != F[t + 3] - 1)
        c, settle = seq[n - 1], len(seq)
        first_break.append(n)
        print('  3^%d = %3d: first step below F(n+3) - 1: %d (count %d, integers %d); all %d states from step %d'
              % (k, m, n, c, F[n + 3] - 1, m * m, settle))
    # The first break n_k, to k = 7, against the two bounds of the theorem:
    # lower: a collision is a nonzero D = sum d_i phi^i (d_i in {-1,0,1}, i < n) divisible by 3^k in Z[phi], so
    #        9^k <= |N(D)| = |D||D'| < phi^(n+1) * phi^2, i.e. phi^(n+3) > 9^k;
    # upper: pigeonhole, a collision is forced once F(n+3) - 1 > 9^k.
    import math
    for k in range(6, 8):
        m = 3 ** k
        T = lambda v: (v[1] % m, (v[0] + v[1]) % m)
        R, n = {(2, 5)}, 0
        while True:
            n += 1
            R = {T(v) for v in R} | {(T(v)[0] % m, (T(v)[1] + 1) % m) for v in R}
            if len(R) != F[n + 3] - 1:
                break
        first_break.append(n)
    lower = [next(n for n in range(1, 99) if (n + 3) * math.log((1 + 5 ** .5) / 2) > k * math.log(9)) for k in range(1, 8)]
    upper = [next(n for n in range(1, 99) if F[n + 3] - 1 > 9 ** k) for k in range(1, 8)]
    print('first break steps n_k, k = 1..7:', first_break)
    print('lower bound (phi^(n+3) > 9^k):    ', lower)
    print('upper bound (F(n+3) - 1 > 9^k):   ', upper)
    print('lower <= n_k <= upper for every k:', all(l <= b <= u for l, b, u in zip(lower, first_break, upper)))
    print('n_k / k, k = 1..7:', [round(b / k, 3) for k, b in enumerate(first_break, 1)],
          ' limit log 9 / log phi = %.4f' % (math.log(9) / math.log((1 + 5 ** .5) / 2)))
    print('modulo 9, move (0, 1), n = 1..12:', [reach_mod((2, 5), (0, 1), n, 9) for n in range(1, 13)])
    print('modulo 9, move (0, 3), n = 1..12:', [reach_mod((2, 5), (0, 3), n, 9) for n in range(1, 13)])
    print('integers, any nonzero move, n = 1..12:', [F[n + 3] - 1 for n in range(1, 13)])

    # Reverse lens: the integer law already merges histories (phi^0 + phi^1 = phi^2).
    print('histories 0-1-1 and 1-0-0 give the same value:', tuple(a + b for a, b in zip(phipow(0), phipow(1))) == phipow(2))
    print('n = 24: %d histories, %d states, fraction %.6f; log2|V_n|/n = %.4f; limit log2(phi) = %.4f bits per choice'
          % (2 ** N, counts[N], counts[N] / 2 ** N, math.log2(counts[N]) / N, math.log2((1 + 5 ** .5) / 2)))
