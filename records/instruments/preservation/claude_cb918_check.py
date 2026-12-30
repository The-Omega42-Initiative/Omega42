"""CB-918 (scheduled CBX-1 run, 30 December 2026): independent recomputation.

Part A: ChatGPT's Adinkra recovery (078c5606..a13b5097, the archive record
records/investigation_archive/2026-12-30_adinkra_rosetta.md), written from the
definitions in that record, not from records/cobuilder/omega_adinkra.py.
Part B: the CB-912 reconciliation items taken in this run (CB-030, CB-123,
CB-756, CB-016, CB-498, CB-516).
Part C: ChatGPT's historical Adinkra package (ea00acb2, the archive record
records/investigation_archive/2026-12-30_adinkra_historical_package.md).

Standard library only. Exhaustive where the space is finite.
Run: python3 records/instruments/preservation/claude_cb918_check.py
"""
import math
import subprocess
from itertools import product

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))


def matmul(X, Y, m):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) % m for j in range(2)] for i in range(2)]


def matpow(X, e, m):
    R = [[1, 0], [0, 1]]
    while e:
        if e & 1:
            R = matmul(R, X, m)
        X = matmul(X, X, m)
        e >>= 1
    return R


A = [[0, 1], [1, 1]]  # the law: (a, b) -> (b, a + b)
MODULI = (3, 9, 27, 81)


def law(x, m):
    return (x[1], (x[0] + x[1]) % m)


def neg(x, m):
    return tuple((-a) % m for a in x)


def order(m):
    I = [[1, 0], [0, 1]]
    e, P = 1, [row[:] for row in A]
    while P != I:
        P = matmul(P, A, m)
        e += 1
    return e


# ---------------------------------------------------------------- Part A
print("Part A: Adinkra recovery (ChatGPT 078c5606..a13b5097)")

# A1: the native half period.
check("A1 A^12 = -I mod 9", matpow(A, 12, 9) == [[8, 0], [0, 8]])
for m in MODULI:
    P = order(m)
    check(f"A1 m={m}: order {P}, A^(P/2) = -I", P % 2 == 0 and matpow(A, P // 2, m) == [[m - 1, 0], [0, m - 1]], f"P={P}")

# A2: nonzero antipodes have no fixed point (m odd), so pairs {x, -x} are of size 2.
for m in MODULI:
    X = [x for x in product(range(m), repeat=2) if x != (0, 0)]
    check(f"A2 m={m}: x != -x for all {len(X)} nonzero x", all(neg(x, m) != x for x in X))


def make_s(m, flips=frozenset()):
    """An odd sign s(-x) = -s(x): lexicographic convention, optionally flipped on chosen pairs."""
    def s(x):
        y = neg(x, m)
        rep = min(x, y)
        base = 1 if x == rep else -1
        return -base if rep in flips else base
    return s


def Q(i, v, m, s):
    x, g, z = v
    if i == 0:
        return (x, 1 - g, z)
    return (neg(x, m), 1 - g, z * s(x) * (-1) ** g)


def identities(m, s):
    X = [x for x in product(range(m), repeat=2) if x != (0, 0)]
    checks = 0
    ok = True
    for x in X:
        for g in (0, 1):
            v = (x, g, 1)
            for i in (0, 1):
                ok &= Q(i, Q(i, v, m, s), m, s) == v
                checks += 1
            a = Q(0, Q(1, v, m, s), m, s)
            c = Q(1, Q(0, v, m, s), m, s)
            ok &= a[:2] == c[:2] and a[2] == -c[2]
            checks += 1
    return ok, 2 * len(X), checks


def components(m):
    X = [x for x in product(range(m), repeat=2) if x != (0, 0)]
    seen, comps = set(), 0
    for x in X:
        for g in (0, 1):
            if (x, g) in seen:
                continue
            comps += 1
            stack = [(x, g)]
            while stack:
                u = stack.pop()
                if u in seen:
                    continue
                seen.add(u)
                stack += [(u[0], 1 - u[1]), (neg(u[0], m), 1 - u[1])]
    return comps


expected = {3: (16, 48, 4), 9: (160, 480, 40), 27: (1456, 4368, 364), 81: (13120, 39360, 3280)}
total = 0
for m in MODULI:
    ok, n, chk = identities(m, make_s(m))
    c = components(m)
    total += n
    check(f"A3 m={m}: Q_i^2 = I and Q1Q2 = -Q2Q1 on every state; n, checks, components", ok and (n, chk, c) == expected[m], f"{n}, {chk}, {c}")
check("A3 total graded states 14752", total == 14752, str(total))

# A4: the identities hold for every odd sign; an even sign breaks Q2^2 = I.
m = 3
pairs = sorted({min(x, neg(x, m)) for x in product(range(m), repeat=2) if x != (0, 0)})
allok = True
for bits in product((0, 1), repeat=len(pairs)):
    flips = frozenset(p for p, b in zip(pairs, bits) if b)
    allok &= identities(m, make_s(m, flips))[0]
check("A4 m=3: all 2^4 = 16 odd sign conventions satisfy the identities", allok)
for m in (9, 27):
    # the identities are local to one antipodal pair, so flipping each pair alone covers every convention
    reps = sorted({min(x, neg(x, m)) for x in product(range(m), repeat=2) if x != (0, 0)})
    ok = all(identities(m, make_s(m, frozenset([p])))[0] for p in reps[:: max(1, len(reps) // 12)])
    check(f"A4 m={m}: sampled single-pair flips keep the identities (locality)", ok)


def even_s(x):
    return 1


v = ((1, 0), 0, 1)
w = Q(1, Q(1, v, 3, even_s), 3, even_s)
check("A4 an even sign (s(-x) = s(x)) gives Q2^2 = -I, so oddness is necessary", w == ((1, 0), 0, -1), str(w))

# A5: the signed square and its parity check.
for m in MODULI:
    s = make_s(m)
    ok = True
    for x in [x for x in product(range(m), repeat=2) if x != (0, 0)]:
        v = (x, 0, 1)
        for i in (0, 1, 0, 1):
            v = Q(i, v, m, s)
        ok &= v == (x, 0, -1)
    check(f"A5 m={m}: alternating walk Q1 Q2 Q1 Q2 around each square returns with sign -1", ok)

census = [0] * 5
odd_detected = even_pass = 0
for mask in range(16):
    k = bin(mask).count("1")
    census[k] += 1
    product_sign = -1 * (-1) ** k
    detected = product_sign != -1
    odd_detected += detected and k % 2 == 1
    even_pass += (not detected) and k % 2 == 0
check("A5 16 fault masks, census [1,4,6,4,1], 8 odd detected, 8 even pass", census == [1, 4, 6, 4, 1] and odd_detected == 8 and even_pass == 8)
edge_signs = []
s3 = make_s(3)
v = ((1, 0), 0, 1)
for i in (0, 1, 0, 1):
    w = Q(i, v, 3, s3)
    edge_signs.append(w[2] * v[2])
    v = w
syndromes = set()
for e in range(4):
    flipped = [(-sg if j == e else sg) for j, sg in enumerate(edge_signs)]
    syndromes.add(math.prod(flipped))
check("A6 the four single flips give one and the same syndrome (+1), so one parity bit locates nothing",
      math.prod(edge_signs) == -1 and syndromes == {1}, f"edges {edge_signs}")

# A7: a regular bipartite graph of degree d >= 1 has |U| = |V| (d|U| = |E| = d|V|), hence an even vertex count.
check("A7 |Z/m^2| = m^2 is odd for m = 3^k, so it carries no regular bipartite graph of degree >= 1",
      all((m * m) % 2 == 1 for m in MODULI))

# A8: the graded recurrence (2026-12-07_chatgpt_graded_recurrence.md), replayed and extended.
ok_even = ok_antipode = True
for m in MODULI:
    seen = set()
    for x0 in product(range(m), repeat=2):
        if x0 == (0, 0) or x0 in seen:
            continue
        orbit, x = [], x0
        while x not in seen:
            seen.add(x)
            orbit.append(x)
            x = law(x, m)
        L = len(orbit)
        ok_even &= L % 2 == 0
        ok_antipode &= all(orbit[(t + L // 2) % L] == neg(orbit[t], m) for t in range(L))
check("A8 every nonzero orbit at m = 3, 9, 27, 81 has even length L", ok_even)
check("A8 the phase shift by L/2 is the native antipode: A^(L/2) x = -x on every orbit", ok_antipode)

# A9 (contribution): the native law and the lexicographic Q2 do not commute.
for m in (3, 9):
    s = make_s(m)
    bad = sum(1 for x in product(range(m), repeat=2) if x != (0, 0) and s(law(x, m)) != s(x))
    check(f"A9 m={m}: s(Ax) != s(x) on {bad} of {m*m-1} states, so T x id does not commute with lexicographic Q2", bad > 0, str(bad))

# ---------------------------------------------------------------- Part B
print("Part B: CB-912 reconciliation items")

# CB-030: N^12 = -I on all 81 states, N^24 = I, only (0,0) fixed by N^12.
S81 = list(product(range(9), repeat=2))


def step(x, k, m=9):
    for _ in range(k):
        x = law(x, m)
    return x


check("B1 CB-030: N^12 = -I on all 81 states", all(step(x, 12) == neg(x, 9) for x in S81))
check("B1 CB-030: N^24 = I on all 81 states", all(step(x, 24) == x for x in S81))
check("B1 CB-030: only (0,0) is fixed by N^12", [x for x in S81 if step(x, 12) == x] == [(0, 0)])

# CB-123: S1 to S7.
orb, x = [], (2, 5)
while True:
    orb.append(x)
    x = law(x, 9)
    if x == (2, 5):
        break
check("B2 CB-123 S1: (2,5) has period 24", len(orb) == 24)
check("B2 CB-123 S2: step 12 of (2,5) is (7,4)", orb[12] == (7, 4))
hist, seen = {}, set()
for x0 in S81:
    if x0 in seen:
        continue
    L, x = 0, x0
    while x not in seen:
        seen.add(x)
        L += 1
        x = law(x, 9)
    hist[L] = hist.get(L, 0) + 1
check("B2 CB-123 S3: orbit histogram {1:1, 8:1, 24:3}", hist == {1: 1, 8: 1, 24: 3}, str(hist))
check("B2 CB-123 S4: the false period 12 fails", orb[12] != (2, 5))


def N(a, b):
    return a * a + a * b - b * b


check("B2 CB-123 S5: N(b, a+b) = -N(a, b) on a 21 x 21 grid (degree-2 identity)",
      all(N(b, a + b) == -N(a, b) for a in range(-10, 11) for b in range(-10, 11)))
inv = {}
for m in (2, 3, 9, 27, 81):
    pts = list(product(range(m), repeat=2))
    inv[m] = all(N(*law(p, m)) % m == N(*p) % m for p in pts)
    sq = all((N(*law(p, m)) ** 2) % m == (N(*p) ** 2) % m for p in pts)
    check(f"B2 CB-123 S6: N^2 invariant mod {m}", sq)
check("B2 CB-123 S7 (corrected scope): N invariant mod 2, not invariant mod 3, 9, 27, 81",
      inv[2] and not any(inv[m] for m in (3, 9, 27, 81)), str(inv))

# CB-756: odd-channel weight B^2/(A^2+B^2), and the corrected JS expression equals it.
for g, want in ((4, 0.324438), (8, 0.453330)):
    x = math.sqrt(10 + math.sqrt(36 + g ** 4))
    a, b = 1 / math.sqrt(x * x - 16), 1 / math.sqrt(x * x - 4)
    direct = b * b / (a * a + b * b)
    w = (g * a) ** 2
    js = w * x * b ** 3 / (x * a ** 3 + w * x * b ** 3)
    check(f"B3 CB-756 g={g}: B^2/(A^2+B^2) = {direct:.6f}, equal to the corrected JS expression, identity g^2AB = 1",
          abs(direct - want) < 5e-7 and abs(js - direct) < 1e-12 and abs(g * g * a * b - 1) < 1e-12)


# Main-branch content (optional: needs origin/main in the clone).
def show(path, ref="origin/main"):
    try:
        return subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout
    except Exception:
        return None


def ls(ref="origin/main"):
    try:
        return subprocess.run(["git", "ls-tree", "-r", "--name-only", ref], capture_output=True, text=True, check=True).stdout.split("\n")
    except Exception:
        return None


comp = show("ai/Omega42_Companion_V335_Rev451.md")
core = show("ai/Omega42_Core_V335_Rev451.md")
files = ls()
if comp is None or core is None or files is None:
    print("SKIP B4-B7: origin/main is not available in this clone")
else:
    check("B4 CB-030 on main: the Companion carries 'Twelve steps turn every state of the whole family into its negative'",
          "Twelve steps turn every state of the whole family into its negative" in comp)
    check("B4 CB-030 on main: the uncorrected phrase 'applies as identity' is absent from ai/ and the homepage",
          all("applies as identity" not in (show(p) or "") for p in files if p.startswith(("ai/", "site/pages/index")) and p.endswith((".md", ".html"))))
    check("B4 CB-756: antipodal_localisation.js is not on main (correction lives on the mailbox)",
          "records/instruments/preservation/antipodal_localisation.js" not in files)
    ap = show("site/pages/aperture.html") or ""
    check("B5 CB-016 on main: site/pages/aperture.html names the six machine positions",
          all(w in ap for w in ("Navigator", "Generator", "Critic", "Synthesizer", "Arbiter", "Formal Developer")))
    check("B6 CB-516 on main: records/papers README, TEMPLATE, register and site/pages/paper-register.html present",
          all(p in files for p in ("records/papers/README.md", "records/papers/TEMPLATE.md", "records/papers/register.json", "site/pages/paper-register.html")))
    check("B6 CB-516: no paper-harvest field in the Core output assembly (term 'harvest' only in the energy sections)",
          all("energy" in ln.lower() or "harvesting" in ln.lower() and "ambient" in ln.lower() for ln in core.split("\n") if "harvest" in ln.lower()))
    check("B7 CB-498: SR-CAS-DX consolidated record absent from ai/ and tools/ on main",
          all("SR-CAS-DX" not in (show(p) or "") for p in files if p.startswith(("ai/", "tools/")) and p.endswith((".md", ".py"))))

# ---------------------------------------------------------------- Part C
print("Part C: historical Adinkra package (ChatGPT ea00acb2..ceb5b33d)")

# C1: connected standard chromotopologies have 2^(N - dim C) vertices, C doubly even.
# Doubly even codes of length 8: search every subspace spanned by doubly even words.
def wt(v):
    return bin(v).count("1")


de_words = [v for v in range(1, 256) if wt(v) % 4 == 0]


def span(gens):
    S = {0}
    for g in gens:
        S |= {s ^ g for s in S}
    return S


dims, frontier, seen_codes = {0}, [frozenset([0])], {frozenset([0])}
while frontier:
    nxt = []
    for C in frontier:
        for w in de_words:
            if w in C:
                continue
            D = frozenset(span(list(C) + [w]))
            if D in seen_codes or not all(wt(x) % 4 == 0 for x in D):
                continue
            seen_codes.add(D)
            dims.add(len(D).bit_length() - 1)
            nxt.append(D)
    frontier = nxt
sizes8 = sorted(2 ** (8 - k) for k in dims)
check("C1 N=8: doubly even code dimensions 0..4, so connected vertex counts 16, 32, 64, 128, 256",
      sorted(dims) == [0, 1, 2, 3, 4] and sizes8 == [16, 32, 64, 128, 256], f"{len(seen_codes)} codes, sizes {sizes8}")
check("C1 27, 26, 81, 702 are not powers of 2, so none is one connected standard chromotopology",
      all(n & (n - 1) for n in (27, 26, 81, 702)))
check("C1 26 and 702 are even, 27 and 81 odd (parity alone excludes only the odd ones from a bipartite union)",
      [n % 2 for n in (26, 702, 27, 81)] == [0, 0, 1, 1])
check("C1 78 - 26 = 52 and 44256 = 48 + 480 + 4368 + 39360", 78 - 26 == 52 and 48 + 480 + 4368 + 39360 == 44256)

# C2: E6 (Bourbaki: chain 1-3-4-5-6, node 2 on node 4). alpha_i in the fundamental-weight basis is row i of the Cartan matrix.
edges = {(1, 3), (3, 4), (4, 5), (5, 6), (2, 4)}
adj = {i: {j for e in edges for j in e if i in e and j != i} for i in range(1, 7)}
cartan = {i: {j: (2 if i == j else (-1 if j in adj[i] else 0)) for j in range(1, 7)} for i in range(1, 7)}
rows_ok = all(sum(cartan[i].values()) == 2 - len(adj[i]) for i in range(1, 7))
leaves = [i for i in range(1, 7) if len(adj[i]) == 1]
check("C2 E6: the coefficient sum of alpha_i in the omega basis is 2 - deg(i); a leaf gives 1",
      rows_ok and leaves == [1, 2, 6] and all(sum(cartan[i].values()) == 1 for i in leaves))
start = tuple(1 if j == 1 else 0 for j in range(1, 7))
orbit_w, stack = {start}, [start]
while stack:
    lam = stack.pop()
    for i in range(1, 7):
        c = lam[i - 1]
        mu = tuple(lam[j - 1] - c * cartan[i][j] for j in range(1, 7))
        if mu not in orbit_w:
            orbit_w.add(mu)
            stack.append(mu)
heights = sorted({sum(l) % 9 for l in orbit_w})
check("C2 the Weyl orbit of omega_1 has 27 weights and its height mod 9 is not constant",
      len(orbit_w) == 27 and len(heights) > 1, f"heights mod 9: {heights}")
check("C2 s_1(omega_1) = omega_1 - alpha_1 lowers the height by 1",
      sum(tuple(start[j - 1] - cartan[1][j] for j in range(1, 7))) == sum(start) - 1)

# C3: depth projection and a depth-compatible odd sign on primitive points.
def primitive(x):
    return any(a % 3 for a in x)


def s_prim(x):
    for a in x:
        if a % 3:
            return 1 if a % 3 == 1 else -1
    raise ValueError("not primitive")


for k in (1, 2, 3, 4):
    m = 3 ** k
    P = [x for x in product(range(m), repeat=2) if primitive(x)]
    check(f"C3 m={m}: {len(P)} primitive points = 8 * 9^(k-1); the proposed sign is odd on them",
          len(P) == 8 * 9 ** (k - 1) and all(s_prim(neg(x, m)) == -s_prim(x) for x in P))
for k in (1, 2, 3):
    m, M = 3 ** k, 3 ** (k + 1)
    up = [x for x in product(range(M), repeat=2) if x != (0, 0)]
    to_zero = sum(1 for x in up if x[0] % m == 0 and x[1] % m == 0)
    prim = [x for x in up if primitive(x)]
    red = lambda x: (x[0] % m, x[1] % m)
    ok = all(primitive(red(x)) and s_prim(red(x)) == s_prim(x) and red(neg(x, M)) == neg(red(x), m) for x in prim)
    lexs, lexS = make_s(m), make_s(M)
    lex_bad = sum(1 for x in prim if lexS(x) != lexs(red(x)))
    check(f"C3 {M}->{m}: {to_zero} nonzero points reduce to zero; on primitive points reduction keeps the antipode and the proposed sign",
          to_zero == 8 and ok)
    check(f"C3 {M}->{m}: the lexicographic sign is not depth compatible ({lex_bad} of {len(prim)} primitive points disagree)", lex_bad > 0, str(lex_bad))

failed = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS)} checks, {len(failed)} failed")
raise SystemExit(1 if failed else 0)
