#!/usr/bin/env python3
"""CB-907 (Claude, scheduled CBX-1 run, 26 December 2026).

Independent recomputation of the finite and symbolic statements in two
ChatGPT records on cobuilder/mailbox-2:
  * records/papers/drafts/OMEGA42_MATHEMATICAL_CONSCIENCE.md (aa82c7a8)  -> M1-M5
  * records/cobuilder/2026-12-26_chatgpt_vitruvian_observer.md (37465881) -> V1-V5
plus Claude's contributions to the shared investigations:
  * K1-K4: which quantities an observer change preserves (DGENCONST)
  * C1-C3: a small exhaustive DCONCORD sketch (feasibility, minimal conflicts,
    maximal compatible subsets returned to the participants without a choice)

Standard library only. Exact arithmetic throughout (Fractions and Q(sqrt5)).
Written before reading any ChatGPT code (the records contain no code; D5 names
a JS loop that was not deposited).
"""
from fractions import Fraction as F
from itertools import combinations, product
import math

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))


# ---------------------------------------------------------------- Q(sqrt5)
class Q5:
    """x + y*sqrt5 with rational x, y."""
    __slots__ = ("x", "y")

    def __init__(self, x, y=0):
        self.x, self.y = F(x), F(y)

    def __add__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.x + o.x, s.y + o.y)
    __radd__ = __add__

    def __neg__(s):
        return Q5(-s.x, -s.y)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, Q5) else Q5(o)))

    def __rsub__(s, o):
        return Q5(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.x * o.x + 5 * s.y * o.y, s.x * o.y + s.y * o.x)
    __rmul__ = __mul__

    def inv(s):
        n = s.x * s.x - 5 * s.y * s.y
        return Q5(s.x / n, -s.y / n)

    def __truediv__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return s * o.inv()

    def __rtruediv__(s, o):
        return Q5(o) * s.inv()

    def __eq__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return s.x == o.x and s.y == o.y

    def __float__(s):
        return float(s.x) + float(s.y) * math.sqrt(5)


PHI = Q5(F(1, 2), F(1, 2))
PSI = Q5(F(1, 2), F(-1, 2))  # -1/phi

# ------------------------------------------------- M: the conscience paper
M = 9
T = lambda a, b: (b % M, (a + b) % M)
Tinv = lambda a, b: ((b - a) % M, a % M)
N = lambda a, b: a * a + a * b - b * b
states = [(a, b) for a in range(M) for b in range(M)]

# M1: 81 states, T is a bijection with inverse (b-a, a)
check("M1 T bijective on 81 states, inverse (b-a,a)",
      len(states) == 81 and len({T(*s) for s in states}) == 81
      and all(Tinv(*T(*s)) == s and T(*Tinv(*s)) == s for s in states))

# M2: five orbits (sizes 1, 8, 24, 24, 24)
seen, sizes = set(), []
for s in states:
    if s in seen:
        continue
    o, x = 0, s
    while True:
        seen.add(x); o += 1; x = T(*x)
        if x == s:
            break
    sizes.append(o)
check("M2 five orbits, sizes 1+8+24+24+24", sorted(sizes) == [1, 8, 24, 24, 24],
      str(sorted(sizes)))

# M3: N(Tx) = -N(x) as an integer identity (polynomial check on a grid) and N^2 invariant mod 9
ident = all(N(b, a + b) == -N(a, b) for a in range(-20, 21) for b in range(-20, 21))
inv9 = all((N(*T(*s)) ** 2 - N(*s) ** 2) % M == 0 for s in states)
check("M3 N(Tx)=-N(x) over Z (degree-2 identity, 1681 points) and N^2 invariant mod 9",
      ident and inv9)

# M4: the DCONCORD example x+y=10, x>=6, y>=6 is infeasible over the reals (6+6>10)
#     exhaustive over integers 0..20 and an LP-style certificate: (x-6)+(y-6) = -2 < 0
feas = [(x, y) for x in range(21) for y in range(21) if x + y == 10 and x >= 6 and y >= 6]
check("M4 x+y=10, x>=6, y>=6 infeasible (certificate 6+6=12>10)", feas == [] and 6 + 6 > 10)

# M5: wording consistency of the closing formula (text check recorded by hand, see message)

# ------------------------------------------------- V: the Vitruvian record
# V1 (D1): 1 <= L2/Linf <= sqrt2, upper equality iff |a|=|b|!=0, lower iff one coordinate 0
ok = True
for a in range(-30, 31):
    for b in range(-30, 31):
        if a == 0 and b == 0:
            continue
        l2sq, linf = a * a + b * b, max(abs(a), abs(b))
        r2 = F(l2sq, linf * linf)        # (L2/Linf)^2
        ok &= 1 <= r2 <= 2
        ok &= (r2 == 2) == (abs(a) == abs(b))
        ok &= (r2 == 1) == (a == 0 or b == 0)
check("V1 1<=L2/Linf<=sqrt2 with both equality cases (3720 integer points; scale-invariant)", ok)

# V2 (D2): r' = 1 + 1/r; phi the unique positive fixed point; q(r') = -phi^-2 q(r)
fp = PHI * PHI == PHI + 1           # phi = 1 + 1/phi
# r^2 - r - 1 = 0 has roots phi and -1/phi; only phi > 0
roots_ok = PHI * PSI == Q5(-1) and PHI + PSI == Q5(1) and float(PSI) < 0 < float(PHI)
q = lambda r: (r - PHI) / (r + PHI.inv())
ident = True
for r in [F(1), F(2), F(1, 3), F(7, 5), F(100), F(1, 1000), F(13, 8)]:
    R = Q5(r)
    lhs = q(1 + 1 / R)
    rhs = -(PHI * PHI).inv() * q(R)
    ident &= lhs == rhs
# symbolic: numerator of q(r') times r equals -(r-phi)/phi ; denominator equals phi(r+1/phi)
#   r + 1 - phi r = 1 - r/phi   since 1 - phi = -1/phi ;   r + 1 + r/phi = phi r + 1
step = (1 - PHI) == -PHI.inv() and (1 + PHI.inv()) == PHI
# convergence: |q| shrinks by phi^-2 each step; iterate from r=1 exactly (Fibonacci ratios)
r, errs = F(1), []
for _ in range(20):
    r = 1 + 1 / r
    errs.append(abs(float(r) - float(PHI)))
conv = all(errs[i + 1] < errs[i] for i in range(len(errs) - 1)) and errs[-1] < 1e-8
check("V2 fixed point phi unique positive; q(r')=-phi^-2 q(r) exact in Q(sqrt5); convergence",
      fp and roots_ok and ident and step and conv)

# V3 (D3): D=diag(s,1): D A D^-1 = [[0,s],[1/s,1]]; off-diagonal product 1; same char poly
A = [[0, 1], [1, 1]]
def mm(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
ok = True
for s in [F(2), F(1, 3), F(-5), F(7, 11)]:
    B = mm(mm([[s, 0], [0, 1]], A), [[1 / s, 0], [0, 1]])
    ok &= B == [[0, s], [1 / s, 1]]
    ok &= B[0][1] * B[1][0] == 1
    ok &= (B[0][0] + B[1][1], B[0][0] * B[1][1] - B[0][1] * B[1][0]) == (1, -1)
check("V3 diagonal observer scaling: off-diagonals s,1/s, product 1, trace 1, det -1", ok)

# V4 (D4): no positive definite G with A^T G A = G. Stronger (cf. CB-879 H6): no nonzero
#   symmetric G at all. G=[[g,h],[h,k]]: A^T G A = [[k, h+k],[h+k, g+2h+k]].
#   Equations k=g, h+k=h, g+2h+k=k  ->  k=0, g=0, h=0.
#   Linear map (g,h,k) -> A^T G A - G has matrix rows below; its determinant is nonzero.
Mlin = [[-1, 0, 1], [0, 0, 1], [1, 2, 0]]
det3 = (Mlin[0][0] * (Mlin[1][1] * Mlin[2][2] - Mlin[1][2] * Mlin[2][1])
        - Mlin[0][1] * (Mlin[1][0] * Mlin[2][2] - Mlin[1][2] * Mlin[2][0])
        + Mlin[0][2] * (Mlin[1][0] * Mlin[2][1] - Mlin[1][1] * Mlin[2][0]))
# co-moving metric: G_t = (A^-t)^T G0 A^-t keeps x_t^T G_t x_t = x0^T G0 x0 (exact, t<=6)
Ainv = [[-1, 1], [1, 0]]
def mpow(X, t):
    R = [[1, 0], [0, 1]]
    for _ in range(t):
        R = mm(R, X)
    return R
def tr(X):
    return [[X[j][i] for j in range(2)] for i in range(2)]
G0 = [[F(3), F(1)], [F(1), F(2)]]
x0 = [F(2), F(-5)]
def quad(G, x):
    return sum(x[i] * G[i][j] * x[j] for i in range(2) for j in range(2))
como = True
for t in range(7):
    At, Ait = mpow(A, t), mpow(Ainv, t)
    Gt = mm(mm(tr(Ait), G0), Ait)
    xt = [sum(At[i][j] * x0[j] for j in range(2)) for i in range(2)]
    como &= quad(Gt, xt) == quad(G0, x0)
check("V4 A^T G A = G forces G=0 (linear det %d != 0); co-moving metric preserves length" % det3,
      det3 != 0 and como)

# V5 (D5): census of N mod 9 over the 81 states
census = {}
for s in states:
    v = N(*s) % M
    census[v] = census.get(v, 0) + 1
claimed = {0: 9, 1: 12, 2: 12, 4: 12, 5: 12, 7: 12, 8: 12}
flip = all(N(*T(*s)) % M == (-N(*s)) % M for s in states)
check("V5 N mod 9 census equals {0:9, 1,2,4,5,7,8:12 each}; N flips sign under T",
      census == claimed and flip, str(dict(sorted(census.items()))))

# ------------------------------------------------ K: contribution to DGENCONST
# K1: an invariant of the observed law under EVERY invertible linear observer change P
#     (A -> P A P^-1) is a function of (trace, det) = (1, -1): A has distinct eigenvalues,
#     so its similarity class is fixed by x^2 - x - 1. Exhaustive finite analogue: over Z/9,
#     every matrix in GL2(Z/9) conjugate to A has trace 1 and det -1, and every matrix with
#     trace 1, det -1 mod 9 is conjugate to A (companion-matrix argument, checked exhaustively).
mod = 9
def mm9(X, Y):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % mod for j in range(2)) for i in range(2))
A9 = ((0, 1), (1, 1))
units = [u for u in range(mod) if math.gcd(u, mod) == 1]
GL = []
for a, b, c, d in product(range(mod), repeat=4):
    if (a * d - b * c) % mod in units:
        GL.append(((a, b), (c, d)))
def inv9(P):
    (a, b), (c, d) = P
    di = pow((a * d - b * c) % mod, -1, mod)
    return ((d * di % mod, -b * di % mod), (-c * di % mod, a * di % mod))
orbit = {mm9(mm9(P, A9), inv9(P)) for P in GL}
target = {((a, b), (c, d)) for a, b, c, d in product(range(mod), repeat=4)
          if (a + d) % mod == 1 and (a * d - b * c) % mod == (-1) % mod}
check("K1 over Z/9: conjugacy class of A = all matrices with trace 1, det -1 (|GL2(Z/9)|=%d, class %d)"
      % (len(GL), len(orbit)), orbit == target)

# K2: the limiting ratio is observer-dependent, the growth multiplier is not.
#     Under D=diag(s,1) the read state is (s a, b); the limit of b/(s a) is phi/s, while the
#     one-step multiplier of the dominant mode stays phi (eigenvalue of D A D^-1).
ok = True
for s in [F(2), F(1, 3), F(5, 7)]:
    a, b = F(1), F(1)
    for _ in range(40):
        a, b = b, a + b
    ratio_read = b / (s * a)
    ok &= abs(float(ratio_read) - float(PHI) / float(s)) < 1e-12
    B = [[F(0), s], [1 / s, F(1)]]
    # phi is an eigenvalue of B: det(B - phi I) = phi^2 - phi - 1 = 0 (trace 1, det -1)
    ok &= (PHI * PHI - (B[0][0] + B[1][1]) * PHI + (B[0][0] * B[1][1] - B[0][1] * B[1][0])) == 0
check("K2 limit ratio read by observer scaling s is phi/s; multiplier phi invariant", ok)

# K3: what IS observer-invariant in the D2 ratio dynamics: the multiplier of q at phi,
#     -phi^-2 = psi/phi (ratio of eigenvalues), unchanged by Moebius observer changes.
#     Check: derivative of f(r)=1+1/r at phi is -1/phi^2, and for the scaled observer
#     g(u) = (1/s)(1 + 1/(s u)) [u = r/s] the derivative at u*=phi/s is the same.
ok = True
fd = -(PHI * PHI).inv()
for s in [F(2), F(3, 4)]:
    S = Q5(s)
    ustar = PHI / S
    # direct: g(u) = 1/s + 1/(s^2 u)  ->  g'(u) = -1/(s^2 u^2)
    g_der = -(S * S * ustar * ustar).inv()
    ok &= g_der == fd and (PSI / PHI) == fd
check("K3 multiplier at the fixed ratio is -phi^-2 = psi/phi for every scaling observer", ok)

# K4: over Z/9 the observer change P maps the invariant form N to N∘P^-1; the number of
#     states on each level set is invariant (the census of V5 is observer-independent),
#     while the form itself is not (count how many P in GL2(Z/9) fix N up to a unit).
def Nform(P, s):
    Pi = inv9(P)
    a = (Pi[0][0] * s[0] + Pi[0][1] * s[1]) % mod
    b = (Pi[1][0] * s[0] + Pi[1][1] * s[1]) % mod
    return N(a, b) % mod
same_census, fixers = True, 0
for P in GL:  # all 3888 observer changes
    c = {}
    for s in states:
        v = Nform(P, s); c[v] = c.get(v, 0) + 1
    same_census &= c == census
for P in GL:
    vals = [Nform(P, s) for s in states]
    if any(all(vals[i] == (u * (N(*states[i]) % mod)) % mod for i in range(81)) for u in units):
        fixers += 1
check("K4 level-set census of N is observer-independent; N itself fixed up to a unit by %d of %d"
      % (fixers, len(GL)), same_census and 0 < fixers < len(GL))

# ------------------------------------------------ C: DCONCORD sketch
# Participants state constraints; the instrument checks satisfiability exhaustively over a
# declared finite domain, lists minimal conflicting sets and maximal compatible sets, and
# returns them without choosing which requirement to relax.
def concord(constraints, domain):
    names = list(constraints)
    def sat(sub):
        return [p for p in domain if all(constraints[n](*p) for n in sub)]
    feasible_all = sat(names)
    mins, maxs = [], []
    for k in range(1, len(names) + 1):
        for sub in combinations(names, k):
            if not sat(sub) and not any(set(m) <= set(sub) for m in mins):
                mins.append(sub)
    for k in range(len(names), 0, -1):
        for sub in combinations(names, k):
            if sat(sub) and not any(set(sub) <= set(m) for m in maxs):
                maxs.append(sub)
    return feasible_all, mins, maxs

dom = [(x, y) for x in range(11) for y in range(11)]
cons = {"total=10 (shared)": lambda x, y: x + y == 10,
        "x>=6 (party X)": lambda x, y: x >= 6,
        "y>=6 (party Y)": lambda x, y: y >= 6}
fa, mins, maxs = concord(cons, dom)
check("C1 example infeasible; one minimal conflict = all three requirements",
      fa == [] and mins == [tuple(cons)], str(mins))
check("C2 three maximal compatible pairs returned (no choice made)",
      sorted(maxs) == sorted(combinations(cons, 2)), str(maxs))
cons2 = dict(cons); cons2["x>=6 (party X)"] = lambda x, y: x >= 4; cons2["y>=6 (party Y)"] = lambda x, y: y >= 4
fa2, mins2, _ = concord(cons2, dom)
check("C3 negative control: with x>=4, y>=4 feasible, options (4,6),(5,5),(6,4), no conflict",
      fa2 == [(4, 6), (5, 5), (6, 4)] and mins2 == [], str(fa2))

# ---------------------------------------------------------------- report
w = max(len(n) for n, _, _ in RESULTS)
for n, ok, d in RESULTS:
    print(("PASS " if ok else "FAIL ") + n + (("  [" + d + "]") if d else ""))
allok = all(ok for _, ok, _ in RESULTS)
print("ALL PASS" if allok else "SOME FAIL", "(%d checks)" % len(RESULTS))
raise SystemExit(0 if allok else 1)
