"""Claude's independent reproduction of ChatGPT's restricted-channel adaptive advantage and law discoverability
entries (6 December 2026), written without reference to omega_adaptive_certificate.py or
omega_discovery_certificate.py. Checks raise no asserts (so -O cannot skip them). Exact enumeration.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_d.py
"""
from itertools import product

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


# ---------- adaptive advantage: eight restricted channels on (Z/9)^2, four queries ----------
S = [(a, b) for a in range(9) for b in range(9)]
CH = [lambda s: s[0] % 3, lambda s: s[1] % 3]
CH += [(lambda r: (lambda s: s[0] if s[0] % 3 == r else None))(r) for r in range(3)]
CH += [(lambda r: (lambda s: s[1] if s[1] % 3 == r else None))(r) for r in range(3)]


def parts(F, q):
    d = {}
    for s in F:
        d.setdefault(q(s), []).append(s)
    return [tuple(v) for v in d.values()]


memo = {}


def best(F, d):
    """the largest number of terminal classes an adaptive policy reaches in d queries from fibre F"""
    if d == 0 or len(F) == 1:
        return 1
    key = (F, d)
    if key not in memo:
        memo[key] = max(sum(best(G, d - 1) for G in parts(F, q)) for q in CH)
    return memo[key]


adaptive = best(tuple(S), 4)
fixed = max(len({tuple(CH[i](s) for i in seq) for s in S}) for seq in product(range(8), repeat=4))
record("AA adaptive policy reaches %d classes in four queries (claim 81)" % adaptive, adaptive == 81)
record("AA best of all 4096 fixed sequences reaches %d classes (claim 49)" % fixed, fixed == 49)
ok = True
for s in S:
    F = S
    for q in (CH[0], CH[2 + s[0] % 3], CH[1], CH[5 + s[1] % 3]):   # ask a mod 3, then the matching conditional a; likewise b
        F = [y for y in F if q(y) == q(s)]
    ok &= F == [s]
record("AA the constructive policy (a mod 3, conditional a, b mod 3, conditional b) isolates all 81 states", ok)
record("AA strict advantage 81/49 - 1 = 65.306%", abs((81 / 49 - 1) * 100 - 65.306) < 1e-3)

# ---------- law discoverability: candidate linear laws consistent with exact observations ----------
def ap(B, s):
    return ((B[0] * s[0] + B[1] * s[1]) % 9, (B[2] * s[0] + B[3] * s[1]) % 9)


A = (0, 1, 1, 1)
MATS = list(product(range(9), repeat=4))
one, two, two_inv, agree = {}, {}, {}, True
for x in S:
    y = ap(A, x); z = ap(A, y)
    c1 = [B for B in MATS if ap(B, x) == y]
    c2 = [B for B in c1 if ap(B, y) == z]
    c2i = [B for B in c2 if (B[0] * B[3] - B[1] * B[2]) % 3]
    for h, n in ((one, len(c1)), (two, len(c2)), (two_inv, len(c2i))):
        h[n] = h.get(n, 0) + 1
    if x != (0, 0):
        orbit, t = [], x
        while True:                     # every later observation lies on x's orbit; all candidates agree there
            orbit.append(t); t = ap(A, t)
            if t == x:
                break
        agree &= all(ap(B, t) == ap(A, t) for B in c2 for t in orbit)
record("LD one transition: 81 candidates for 72 states, 729 for 8, 6561 for zero", one == {81: 72, 729: 8, 6561: 1})
record("LD two transitions: 1 candidate (the law) for 72 primitive states, 81 for the 8 in 3W, 6561 for zero", two == {1: 72, 81: 8, 6561: 1})
record("LD invertible candidates after two transitions: 1, 81, 3888", two_inv == {1: 72, 81: 8, 3888: 1})
record("LD on every nonzero orbit all surviving candidates agree with A, so more passive observation cannot refine", agree)
uniq = all(len([B for B in MATS if ap(B, x) == ap(A, x) and ap(B, ap(A, x)) == ap(A, ap(A, x))]) == 1
           for x in S if (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 3)
record("LD the cyclic-basis argument: det[x, Ax] = a^2 + ab - b^2 is a unit exactly on the 72 primitive states, each fixing A",
       uniq and sum(1 for x in S if (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 3) == 72)

print("TOTAL %d/%d PASS" % (sum(results), len(results)))
