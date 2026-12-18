"""CB-721 (Claude): exact search for the shortest balanced-digit multiple of q = 3^k in Z[phi].

n_k (CB-708/714/719) is the least length L of a nonzero D = sum_{i<L} d_i phi^i, d_i in {-1,0,1}, with D = q*gamma,
gamma in Z[phi]. This program finds L and ALL gamma (up to sign) that reach it. It was written from these
definitions alone, without reading chatgpt_cb719_balanced_multiple.js.

Method. Necessary conditions: |D| <= phi^(L+1) - phi and |D'| < phi^2 (geometric sums). They leave a thin strip of
candidates gamma = u + v*phi; every candidate in the strip is tested exactly by a breadth-first pass over remainders,
low digit first: (a, b) -> (b - a + d, a - d) is (x - d)/phi. Pruning uses deliberately loose bounds, so the test is
exact. The search starts at the proved lower bound 2*ceil(k*log_phi 3) - 3 (CB-721, Theorem A).
Run: python3 cb721_shortest_multiple.py K_MAX   (default 15; k = 18 takes about a minute)
"""
import sys, math

phi = (1 + 5 ** .5) / 2
F = [0, 1]
while len(F) < 400: F.append(F[-1] + F[-2])


def representable(a, b, L):
    S = {(a, b)}
    for j in range(L):
        m = L - j - 1
        rb = phi ** (m + 1) * (1 + 1e-6) + 1e-6
        cb = phi ** 2 + 1e-3
        T = set()
        for x, y in S:
            for d in (-1, 0, 1):
                na, nb = y - x + d, x - d
                if abs(na + nb * phi) <= rb and abs(na - nb / phi) <= cb:
                    T.add((na, nb))
        S = T
        if not S:
            return False
    return (0, 0) in S


def solutions(k, L):
    q = 3 ** k
    out = []
    vmax = int((phi ** (L + 1) / q + phi ** 2 / q) / 5 ** .5) + 2
    for v in range(0, vmax + 1):
        c = v / phi
        for u in range(math.floor(c - phi ** 2 / q) - 1, math.ceil(c + phi ** 2 / q) + 2):
            if (u, v) == (0, 0) or (v == 0 and u < 0):
                continue
            if abs(u - v / phi) >= phi ** 2 / q + 1e-9 or abs(u + v * phi) > phi ** (L + 1) / q + 1e-6:
                continue
            if representable(q * u, q * v, L):
                out.append((u, v))
    return out


def unit_power(u, v):
    for s in (1, -1):
        for j in range(1, 390):
            if (s * u, s * v) == (F[j - 1], F[j]):
                return s, j
    return None


if __name__ == '__main__':
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    x = math.log(3) / math.log(phi)
    for k in range(1, kmax + 1):
        lower = max(1, 2 * math.ceil(k * x) - 3)
        L = lower
        while not (sols := solutions(k, L)):
            L += 1
        print(f'k={k:2d}  n_k={L}  Theorem A bound={2 * math.ceil(k * x) - 3}  CB-708 norm bound={math.ceil(2 * k * x - 3)}'
              f'  minimal gamma={sols}  as +-phi^j: {[unit_power(u, v) for u, v in sols]}', flush=True)
