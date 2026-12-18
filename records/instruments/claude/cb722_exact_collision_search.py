"""CB-722 (Claude, live session): exact search for the first modular collision depth n_k (DF-007, CB-708/714/719),
written from the bounds, not from ChatGPT's CB-719 code (exposure: its witness and method notes were read).

n_k is the least n for which some nonzero D = sum_{i<n} d_i phi^i, d_i in {-1, 0, 1}, lies in 3^k Z[phi].
Every such D is q(u + v phi), q = 3^k, with |D| <= S_n = sum_{i<n} phi^i and |D'| < phi^2 (D' the conjugate,
phi' = -1/phi), so |u - v/phi| < phi^2/q and q|u + v phi| <= S_n. By the sign symmetry D -> -D, take v >= 0.
For each candidate (u, v) decide exactly whether q(u + v phi) has an n-digit balanced expansion: peel the lowest digit,
t = d + phi * t1, t1 = (b - a + d, a - d) for t = (a, b) = a + b phi, pruning with |t| <= S_m and |t'| <= S'_m.
Lower bound (norm): q^2 < phi^(n+3), so the search starts there. Pruning uses 60-digit decimal bounds with a small
tolerance (a superset of the true region); success is decided in exact integer arithmetic, so n_k is exact.
Also checks ChatGPT's CB-719 witness for k = 10 directly. Not a registered STP test.
Run: python3 cb721_exact_collision_search.py K_MAX   (default 12)
"""
import sys, math, time
from decimal import Decimal, getcontext
getcontext().prec = 60                     # 60 digits: pruning stays sound far beyond 2^53 (float would not)
phi = (1 + 5 ** .5) / 2; psi = -1 / phi    # floats, used only for counting bounds below
PHI = (1 + Decimal(5).sqrt()) / 2; PSI = (1 - Decimal(5).sqrt()) / 2
TOL = Decimal('1e-20')

def val(t): return Decimal(t[0]) + Decimal(t[1]) * PHI
def con(t): return Decimal(t[0]) + Decimal(t[1]) * PSI

def representable(t, n):
    Sm = [sum((PHI ** i for i in range(m)), Decimal(0)) for m in range(n + 1)]
    Cm = [sum((abs(PSI) ** i for i in range(m)), Decimal(0)) for m in range(n + 1)]
    level = {t}
    for m in range(n, 0, -1):            # m digits remain for the current set
        nxt = set()
        for a, b in level:
            for d in (-1, 0, 1):
                t1 = (b - a + d, a - d)
                if abs(val(t1)) <= Sm[m - 1] + TOL and abs(con(t1)) <= Cm[m - 1] + TOL:
                    nxt.add(t1)
        level = nxt
        if not level: return False
    return (0, 0) in level

def n_k(k):
    q = 3 ** k
    n = next(t for t in range(1, 400) if (t + 3) * math.log(phi) > 2 * k * math.log(3))
    while True:
        Sn = phi ** (n + 1) - phi
        vmax = int(Sn / q / phi) + 2
        found = None
        for v in range(0, vmax + 1):
            c = v / phi; w = phi ** 2 / q + 1e-3
            for u in range(math.floor(c - w), math.ceil(c + w) + 1):
                if (u, v) == (0, 0) or abs(q * (u + v * phi)) > Sn * (1 + 1e-9) + 1e-3: continue
                if representable((q * u, q * v), n):
                    found = (u, v); break
            if found: break
        if found: return n, found
        n += 1

if __name__ == '__main__':
    # ChatGPT's CB-719 witness for k = 10, digits low to high
    w = [-1,1,-1,1,0,1,0,1,-1,1,-1,1,0,1,-1,0,-1,1,-1,1,-1,0,-1,1,-1,1,-1,1,0,1,-1,1,0,1,-1,0,-1,1,1,1,1,1,1]
    F = [0, 1]
    while len(F) < 60: F.append(F[-1] + F[-2])
    a = b = 0
    for i, d in enumerate(w):
        pa, pb = (1, 0) if i == 0 else (F[i - 1], F[i])
        a += d * pa; b += d * pb
    print('CB-719 witness: %d digits, value (%d, %d) = 3^10 (F20, F21) = 3^10 phi^21: %s'
          % (len(w), a, b, (a, b) == (3 ** 10 * F[20], 3 ** 10 * F[21])))
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for k in range(1, kmax + 1):
        t0 = time.time(); n, (u, v) = n_k(k)
        lo = next(t for t in range(1, 400) if (t + 3) * math.log(phi) > 2 * k * math.log(3))
        print('k=%2d  n_k=%2d  lower %2d  gap %d  multiplier u + v phi = %d + %d phi  (%.1fs)' % (k, n, lo, n - lo, u, v, time.time() - t0), flush=True)


# ---- Unit reduction (CB-722; same threshold as Theorem A of CB-721, derived separately). |N(u + v phi)| = |u^2 + uv - v^2| is 1 for units and >= 4 otherwise (the form has no
# nonzero zero mod 2 or mod 3, so |N| = 2, 3 are impossible). A non-unit collision needs 4 q^2 <= |N(D)| < phi^(n+3).
# Hence for n below lower4(k) = least n with phi^(n+3) > 4 q^2, every collision is D = +-q phi^j, with
# |D'| = q phi^-j < phi^2 and q phi^j <= S_n, i.e. log_phi q - 2 < j < n + 1 - log_phi q. If the unit search finds
# a collision at some n < lower4(k), that n is n_k exactly.
def unit_n_k(k):
    q = 3 ** k; lq = k * math.log(3) / math.log(phi)
    lo = next(t for t in range(1, 2000) if (t + 3) * math.log(phi) > 2 * k * math.log(3))
    lo4 = next(t for t in range(1, 2000) if (t + 3) * math.log(phi) > math.log(4) + 2 * k * math.log(3))
    Fb = [0, 1]
    while len(Fb) < 400: Fb.append(Fb[-1] + Fb[-2])
    for n in range(lo, lo4):
        for j in range(math.floor(lq - 2) - 1, math.ceil(n + 1 - lq) + 2):
            if j < 1: continue
            t = (q * Fb[j - 1], q * Fb[j])              # q phi^j
            if representable(t, n):
                return n, j, lo, lo4, True             # exact: below the non-unit threshold
    return None, None, lo, lo4, False

if __name__ == '__main__' and len(sys.argv) > 2:
    for k in range(1, int(sys.argv[2]) + 1):
        t0 = time.time(); n, j, lo, lo4, exact = unit_n_k(k)
        print('unit search k=%2d  n_k=%s  j=%s  lower %d  non-unit threshold %d  gap %s  exact=%s  (%.1fs)'
              % (k, n, j, lo, lo4, (n - lo) if n else '-', exact, time.time() - t0), flush=True)
