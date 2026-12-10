#!/usr/bin/env python3
"""CB-339 (Claude, 10 December 2026): examination and extension of CB-335 to CB-338, and the CB-332 scope correction.

Standard library only. Exact integer arithmetic.

  A  CB-335, the observation census. For questions S drawn from the seven nonzero linear questions on three bits
     (the Fano plane), the code distance is d(S) = |S| - max over lines L of |S n L|: the answers that a
     nonzero hidden difference leaves unchanged are exactly a line. Census of d over all 127 selections, and the
     same law on four bits (PG(3,2): 15 questions, hyperplanes of 7) over all 32,767 selections.
  B  CB-336, the frustrated loop. Brute force against the closed form (cost 0 and 2 optima if the loop parity is
     even; otherwise the least weight and 2 x (number of edges of least weight)). Extension: frustration is a Z2
     holonomy; on a planar grid the least violation count is a minimum T-join of the frustrated faces (with the
     outer face), checked by brute force on every sign pattern of a 3x3 grid.
  C  CB-332 correction. P(M) = (1 - (1 - 2p)^M)/2 stays at or below 1/2 for every M exactly when p <= 1/2; at
     depth 1 (p = 8/9) an odd number of encounters exceeds 1/2 (M = 1: 8/9; M = 3: 0.735).
  D  CB-338, the mathematical trace, extended from arithmetic to instruments: a claim may cite an instrument
     pinned by SHA-256, a command and an expected output; the checker verifies the pin, runs it and compares.

    python3 claude_tome_qualification_cb339.py [--repo PATH]   (D needs the repository; skipped without it)
"""
import itertools, json, os, random, subprocess, sys, hashlib
from fractions import Fraction

checks = 0
def ck(c, msg):
    global checks
    if not c:
        print('FAIL:', msg); sys.exit(1)
    checks += 1

# ---------------------------------------------------------------- A: the Fano formula for the code distance
def census(nbits):
    pts = list(range(1, 2**nbits))
    dot = lambda q, x: bin(q & x).count('1') % 2
    hyper = [frozenset(q for q in pts if dot(q, x) == 0) for x in pts]   # for each hidden difference x, the unchanged answers
    out = {}
    for r in range(1, len(pts) + 1):
        for S in itertools.combinations(pts, r):
            s = set(S)
            d_brute = min(sum(dot(q, x) for q in S) for x in pts)
            d_form = len(S) - max(len(s & H) for H in hyper)
            ck(d_brute == d_form, 'A d(S) = |S| - max |S n H|')
            out.setdefault(r, {}).setdefault(d_form, 0)
            out[r][d_form] += 1
    return out
F3 = census(3)
table3 = {r: (sum(v for d, v in c.items()), sum(v for d, v in c.items() if d >= 1), sum(v for d, v in c.items() if d >= 3)) for r, c in F3.items()}
ck(table3 == {1: (7, 0, 0), 2: (21, 0, 0), 3: (35, 28, 0), 4: (35, 35, 0), 5: (21, 21, 0), 6: (7, 7, 7), 7: (1, 1, 1)}, 'A reproduces the CB-335 table')
ck(all(c.get(1, 0) + c.get(0, 0) + c.get(2, 0) + c.get(3, 0) + c.get(4, 0) == sum(c.values()) for c in F3.values()), 'A distances 0..4')
F4 = census(4)
first_correct4 = min(r for r, c in F4.items() if any(d >= 3 for d in c))
ck(first_correct4 == 7, 'A four hidden bits need seven questions to correct one error (Hamming [7,4,3])')
detect3 = {r: sum(v for d, v in c.items() if d >= 2) for r, c in F3.items()}

# ---------------------------------------------------------------- B: the frustrated loop, and frustration as holonomy
rng = random.Random(339)
for _ in range(300):
    n = rng.randint(3, 10)
    w = [rng.randint(1, 4) for _ in range(n)]; s = [rng.randint(0, 1) for _ in range(n)]   # s = 1: neighbours should differ
    best, cnt = None, 0
    for x in range(2**n):
        bits = [(x >> i) & 1 for i in range(n)]
        cost = sum(w[i] for i in range(n) if (bits[i] ^ bits[(i + 1) % n]) != s[i])
        if best is None or cost < best: best, cnt = cost, 1
        elif cost == best: cnt += 1
    if sum(s) % 2 == 0: ck(best == 0 and cnt == 2, 'B unfrustrated loop: cost 0, two optima')
    else: ck(best == min(w) and cnt == 2 * w.count(min(w)), 'B frustrated loop: least weight, 2 x its multiplicity')
# planar 3x3 grid of spins: violated edges form a T-join of the frustrated faces (outer face included)
V = [(i, j) for i in range(3) for j in range(3)]
E = [((i, j), (i, j + 1)) for i in range(3) for j in range(2)] + [((i, j), (i + 1, j)) for i in range(2) for j in range(3)]
faces = [(i, j) for i in range(2) for j in range(2)]
def face_edges(f):
    i, j = f
    return [((i, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j)), ((i, j + 1), (i + 1, j + 1))]
def dual_of(e):   # the faces on either side of an edge; 'out' for the outer face
    (a, b), (c, d) = e
    if a == c:   # horizontal edge in row a, between columns b, b+1
        return [(a - 1, b) if a - 1 >= 0 else 'out', (a, b) if a <= 1 else 'out']
    return [(a, b - 1) if b - 1 >= 0 else 'out', (a, b) if b <= 1 else 'out']
dual = {e: dual_of(e) for e in E}
nodes = faces + ['out']
def dist(u, v):   # dual shortest path by BFS
    adj = {x: set() for x in nodes}
    for e, (p, q) in dual.items(): adj[p].add(q); adj[q].add(p)
    seen, fr, k = {u}, [u], 0
    while fr:
        if v in fr: return k
        nx = []
        for x in fr:
            for y in adj[x]:
                if y not in seen: seen.add(y); nx.append(y)
        fr = nx; k += 1
def min_matching(T):
    if not T: return 0
    a, rest = T[0], T[1:]
    return min(dist(a, b) + min_matching([c for c in rest if c != b]) for b in rest)
for signs in itertools.product((0, 1), repeat=len(E)):
    sg = dict(zip(E, signs))
    frus = [f for f in faces if sum(sg[e] for e in face_edges(f)) % 2]
    T = frus + (['out'] if len(frus) % 2 else [])
    best = min(sum(1 for e in E if ((x >> V.index(e[0])) & 1) ^ ((x >> V.index(e[1])) & 1) != sg[e]) for x in range(2**9))
    ck(best == min_matching(T), 'B least violations = minimum T-join of the frustrated faces')

# ---------------------------------------------------------------- C: the CB-332 bound, with its scope
P = lambda p, M: (1 - (1 - 2 * p)**M) / 2
ck(P(Fraction(8, 9), 1) == Fraction(8, 9) and P(Fraction(8, 9), 3) > Fraction(1, 2), 'C depth 1: an odd number of encounters exceeds 1/2')
ck(all(P(Fraction(8, 9**k), M) <= Fraction(1, 2) for k in range(2, 5) for M in range(1, 60)), 'C depth >= 2: never above 1/2')
ck(all((P(Fraction(a, 20), M) <= Fraction(1, 2)) == (a <= 10 or M % 2 == 0) for a in range(21) for M in range(1, 12)), 'C P <= 1/2 for all M exactly when p <= 1/2 (odd M otherwise)')

# ---------------------------------------------------------------- D: instrument evidence for a mathematical trace
def audit_instrument_claim(repo, node, inventory):
    p = os.path.join(repo, node['path'])
    if not os.path.exists(p): return 'missing instrument'
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if sha != node['sha256']: return 'pin mismatch'
    if inventory is not None and node['path'] in inventory and inventory[node['path']] != sha: return 'inventory mismatch'
    r = subprocess.run(node['command'], cwd=repo, shell=False, capture_output=True, text=True, timeout=300)
    if r.returncode != 0: return 'run failed'
    return 'ok' if node['expect'] in r.stdout else 'output differs'
D = 'skipped (no --repo)'
if '--repo' in sys.argv:
    repo = sys.argv[sys.argv.index('--repo') + 1]
    ref = 'scripts/canonical_reference.py'
    sha_ref = hashlib.sha256(open(os.path.join(repo, ref), 'rb').read()).hexdigest()
    good = {'path': ref, 'sha256': sha_ref, 'command': [sys.executable, ref, 'Can anything ever fully know itself?'], 'expect': 'anchor=P7(9)'}
    ck(audit_instrument_claim(repo, good, None) == 'ok', 'D a pinned instrument claim replays')
    ck(audit_instrument_claim(repo, dict(good, sha256='0' * 64), None) == 'pin mismatch', 'D a wrong pin is rejected')
    ck(audit_instrument_claim(repo, dict(good, expect='anchor=P1(1)'), None) == 'output differs', 'D a wrong recorded result is rejected')
    ck(audit_instrument_claim(repo, dict(good, path='scripts/absent.py'), None) == 'missing instrument', 'D a missing instrument is rejected')
    D = 'instrument evidence: replay, pin, result and presence controls passed'

print(json.dumps({'checks': checks,
                  'A_fano_distance_census_3bits': {r: dict(sorted(c.items())) for r, c in F3.items()},
                  'A_detect_one_error_3bits': detect3, 'A_least_questions_to_correct_one_error_4bits': first_correct4,
                  'C_depth1': {'M=1': '8/9', 'M=3': float(P(Fraction(8, 9), 3))}, 'D': D}, indent=1))
print('CB-339 PASS (%d checks)' % checks)
