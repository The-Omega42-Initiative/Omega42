"""Claude's independent check of ChatGPT's proposals of 6 December 2026, third batch: the law-form theorem
(every quadratic form Q with Q(Ax) = -Q(x) is a scalar multiple of N), structural necessity (within
T_c(a,b) = (b, ca+b), universal sign reversal of N forces c = 1), TU.TRANSFER (a rival law agreeing modulo 3
and diverging above) and the learning lens (any two of the four F3 directions determine the state).
Written from the stated claims, exhaustive over the full state space; explicit tests, no asserts.
Run: python3 records/cobuilder/verify_cobuilder_2026_12_06_h.py
"""
from itertools import combinations, product

results = []


def record(label, ok):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + label)


# ---------- law form: all (u, v, w) mod m with Q(Ax) + Q(x) = 0 on every state ----------
for m in (2, 3, 9, 27):
    S = list(product(range(m), repeat=2))
    Q = lambda u, v, w, a, b: u * a * a + v * a * b + w * b * b
    sols = sorted((u, v, w) for u, v, w in product(range(m), repeat=3)
                  if all((Q(u, v, w, b, a + b) + Q(u, v, w, a, b)) % m == 0 for a, b in S))
    record("LAW FORM m=%d: the sign-reversing forms are exactly u*N (u, u, -u), %d of them, nonunit multiples included"
           % (m, len(sols)), sols == sorted((u, u, (-u) % m) for u in range(m)))
# the forms preserved (not reversed) by A: Q(Ax) = Q(x); a negative control on the classification method
m = 9
S = list(product(range(m), repeat=2))
inv = [(u, v, w) for u, v, w in product(range(m), repeat=3)
       if all((u * b * b + v * b * (a + b) + w * (a + b) ** 2 - (u * a * a + v * a * b + w * b * b)) % m == 0 for a, b in S)]
record("LAW FORM control m=9: the A-invariant forms are a different set (%d), so the test discriminates" % len(inv),
       set(inv) != {(u, u, (-u) % m) for u in range(m)})

# ---------- structural necessity: c with N(T_c x) = -N(x) for all x ----------
N = lambda a, b: a * a + a * b - b * b
for m in (3, 9, 27, 81):
    S = list(product(range(m), repeat=2))
    cs = [c for c in range(m) if all((N(b, c * a + b) + N(a, b)) % m == 0 for a, b in S)]
    record("NECESSITY m=%d: within T_c, only c = 1 reverses N on every state" % m, cs == [1])

# ---------- TU.TRANSFER: A = (b, a+b) against the rival (b, c a + b), c = 1 + 3^j ----------
ok = True
for j in (1, 2):
    c = 1 + 3 ** j
    for k in range(1, 5):
        m = 3 ** k
        S = list(product(range(m), repeat=2))
        agree = sum((a + b) % m == (c * a + b) % m for a, b in S)
        ok &= agree == (m * m if k <= j else m * m // 3 ** (k - j))
        ok &= len({(b, (c * a + b) % m) for a, b in S}) == m * m          # the rival is invertible
record("TU.TRANSFER: the rival with c = 1 + 3^j agrees everywhere up to depth j, then on a fraction 3^(j-k); invertible", ok)

# ---------- learning lens: any two of the four F3 directions determine the state ----------
rows = [(a, b, (a + b) % 3, (a + 2 * b) % 3) for a, b in product(range(3), repeat=2)]
record("LEARNING LENS: all six pairs of the four F3 directions separate the nine states; one direction gives 3 classes",
       all(len({(r[i], r[j]) for r in rows}) == 9 for i, j in combinations(range(4), 2))
       and all(len({r[i] for r in rows}) == 3 for i in range(4)))

print("%d/%d PASS" % (sum(results), len(results)))
if not all(results):
    raise SystemExit(1)
