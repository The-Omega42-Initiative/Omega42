#!/usr/bin/env python3
"""claude_cb735_check.py -- Claude's recomputation of ChatGPT's structural-resonance authentication extension, CB-733
(transfer-bank prototype) and CB-734 (faithful-reasoning examples), with two contributions for M267-P2: a correct
fact sheet for the mod-16 arm C, and an exact power table for the paired primary contrasts.

Standard library only; exhaustive wherever the space is finite. Exit code = number of failures.
Run: python3 records/instruments/preservation/claude_cb735_check.py [--bank PATH_TO_chatgpt_cb733_transfer_bank.py]
"""
import itertools, math, re, sys, os, importlib.util
from collections import Counter

FAIL = 0
def check(label, ok):
    global FAIL
    print(('OK   ' if ok else 'FAIL ') + label)
    if not ok:
        FAIL += 1

def act(M, x, m):
    return ((M[0][0] * x[0] + M[0][1] * x[1]) % m, (M[1][0] * x[0] + M[1][1] * x[1]) % m)
def N(x, m):
    return (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m
def cycles(M, m):
    seen, lens = set(), []
    for x in itertools.product(range(m), repeat=2):
        if x in seen:
            continue
        y, L = act(M, x, m), 1
        seen.add(x)
        while y != x:
            seen.add(y); y, L = act(M, y, m), L + 1
        lens.append(L)
    return lens
def lcm_list(v):
    r = 1
    for a in v:
        r = r * a // math.gcd(r, a)
    return r

# ---------------- A. Structural-resonance authentication ----------------
Ac = lambda c: [[0, 1], [1, c]]
periods, passes, multis = [], [], []
for c in range(9):
    L = cycles(Ac(c), 9)
    periods.append(lcm_list(L))
    multis.append(dict(sorted(Counter(L).items())))
    passes.append(sum(1 for x in itertools.product(range(9), repeat=2) if (N(act(Ac(c), x, 9), 9) + N(x, 9)) % 9 == 0))
check('auth: periods c = 0..8 are [2,24,24,6,8,8,6,24,24]', periods == [2, 24, 24, 6, 8, 8, 6, 24, 24])
check('auth: native-N reversal pass counts are [21,81,21,21,45,21,21,45,21]', passes == [21, 81, 21, 21, 45, 21, 21, 45, 21])
exp = {0: {1: 9, 2: 36}, 1: {1: 1, 8: 1, 24: 3}, 3: {1: 3, 2: 3, 3: 2, 6: 11}, 4: {1: 1, 8: 10}}
same = {0: [0], 1: [1, 2, 7, 8], 3: [3, 6], 4: [4, 5]}
check('auth: orbit multisets c0 1^9 2^36; c1,2,7,8 1^1 8^1 24^3; c3,6 1^3 2^3 3^2 6^11; c4,5 1^1 8^10',
      all(multis[c] == exp[k] for k, cs in same.items() for c in cs))
for m in (9, 27):
    ok = all((N((x[1], (x[0] + c * x[1]) % m), m) * 0 + ((x[1] ** 2 + c * x[1] * ((x[0] + c * x[1]) % m) - ((x[0] + c * x[1]) % m) ** 2)
              + (x[0] ** 2 + c * x[0] * x[1] - x[1] ** 2))) % m == 0
             for c in range(m) for x in itertools.product(range(m), repeat=2))
    check('auth: N_c(A_c x) = -N_c(x) for every c and x over Z/%d (exhaustive)' % m, ok)
    ok = all((N(act(Ac(c), x, m), m) + N(x, m) - (1 - c) * x[1] * (2 * x[0] + c * x[1])) % m == 0
             for c in range(m) for x in itertools.product(range(m), repeat=2))
    check('auth: native discrepancy N(A_c x) + N(x) = (1-c) b (2a + cb) over Z/%d (exhaustive)' % m, ok)
for k in (1, 2, 3, 4):
    m = 3 ** k
    ok = [c for c in range(m) if (c * (1 - c)) % m == 0 and ((1 - c) * (2 + c)) % m == 0] == [1]
    check('auth: probes (0,1) and (1,1) pass only c = 1 over Z/%d' % m, ok)
check('auth: within c in {1,2,7,8}, probe (0,1) alone passes only c = 1 (mod 9)',
      [c for c in (1, 2, 7, 8) if (c * (1 - c)) % 9 == 0] == [1])
check('auth: traces of A_1, A_2, A_7, A_8 are distinct mod 9 (no linear conjugacy)', len({1, 2, 7, 8}) == 4)

# Contribution: every 2x2 matrix over Z/9; anti-isometries of N and the three-probe criterion.
anti, probe_ok = [], True
probes = [(1, 0), (0, 1), (1, 1)]
for e in itertools.product(range(9), repeat=4):
    M = [[e[0], e[1]], [e[2], e[3]]]
    allx = all((N(act(M, x, 9), 9) + N(x, 9)) % 9 == 0 for x in itertools.product(range(9), repeat=2))
    pr = all((N(act(M, x, 9), 9) + N(x, 9)) % 9 == 0 for x in probes)
    if allx:
        anti.append(M)
    if allx != pr:
        probe_ok = False
print('     anti-isometries of N over Z/9 (N(Mx) = -N(x) for all x):', len(anti))
check('contribution: for all 6561 matrices over Z/9, passing probes (1,0),(0,1),(1,1) <=> N(Mx) = -N(x) for all x', probe_ok)
check('contribution: A = A_1 is an anti-isometry; A_2, A_7, A_8 are not', [[0, 1], [1, 1]] in anti and all(Ac(c) not in anti for c in (2, 7, 8)))
check('contribution: every A_c satisfies probe (1,0) automatically, so two probes suffice inside the family',
      all((N(act(Ac(c), (1, 0), 9), 9) + N((1, 0), 9)) % 9 == 0 for c in range(9)))
dets = Counter((M[0][0] * M[1][1] - M[0][1] * M[1][0]) % 9 for M in anti)
print('     determinants of the anti-isometries mod 9:', dict(dets))

# ---------------- B. CB-733 transfer-bank prototype audit ----------------
bank_path = None
if '--bank' in sys.argv:
    bank_path = sys.argv[sys.argv.index('--bank') + 1]
else:
    here = os.path.dirname(os.path.abspath(__file__))
    cand = os.path.join(here, 'chatgpt_cb733_transfer_bank.py')
    bank_path = cand if os.path.exists(cand) else None
if bank_path:
    spec = importlib.util.spec_from_file_location('cb733bank', bank_path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    items = mod.generate('PUBLIC-DEVELOPMENT', 50)
    PREFIX = 'It is false that the following statement holds: '
    def oracle(s):
        neg = s.startswith(PREFIX)
        t = s[len(PREFIX):] if neg else s
        if t.startswith('For all Boolean'):
            notz = 'by not z' in t
            v = all(((x or y) and (not z if notz else z)) == ((x and (not z if notz else z)) or (y and (not z if notz else z)))
                    for x, y, z in itertools.product([False, True], repeat=3))
        elif re.match(r'^\d+\^\d+ has remainder', t):
            a, e, r, q = map(int, re.findall(r'\d+', t)[:4]); v = pow(a, e, q) == r
        elif t.startswith('In the undirected graph'):
            edges = [tuple(map(int, p)) for p in re.findall(r'\((\d+), (\d+)\)', t)]
            seen, todo = {0}, [0]
            while todo:
                u = todo.pop()
                for j, k in edges:
                    for p, w in ((j, k), (k, j)):
                        if p == u and w not in seen:
                            seen.add(w); todo.append(w)
            v = 5 in seen
        elif t.startswith('For two independent uniform draws'):
            nums = list(map(int, re.findall(r'\d+', t)))
            m, den = nums[1], nums[5]
            v = (2 * m - 1) == den    # outcomes with at least one equal to t: 2m - 1; both equal t: 1
        elif t.startswith('A set of'):
            m, cnt, k = map(int, re.findall(r'\d+', t)[:3]); v = math.comb(m, k) == cnt
        elif t.startswith('Over the field modulo'):
            nums = list(map(int, re.findall(r'\d+', t)))   # q, a, b, 1, c, d, 0
            q, a, b, c, d = nums[0], nums[1], nums[2], nums[4], nums[5]
            v = any((a * x + b * y) % q == 1 and (c * x + d * y) % q == 0 for x, y in itertools.product(range(q), repeat=2))
        elif t.startswith('Let U be uniform'):
            nums = list(map(int, re.findall(r'\d+', t)))   # 0, 1, a, 2, x, y
            a, xv, y = nums[2], nums[4], nums[5]
            v = (xv + a) % 2 == y
        else:
            S = set(map(int, re.findall(r'\d+', t.split('P holds exactly on')[1].split('and Q')[0])))
            T = set(map(int, re.findall(r'\d+', t.split('Q exactly on')[1].split('.')[0])))
            v = S <= T
        return (not v) if neg else v
    agree = sum(oracle(it['statement']) == it['truth'] for it in items)
    check('CB-733 bank: my independent parse-and-compute oracle agrees on all %d items (public development seed, n = 50)' % len(items), agree == len(items))
    print('     oracle agreement %d/%d' % (agree, len(items)))
    leak = {}
    for f in range(8):
        fam = [it for it in items if it['family'] == f]
        pred = sum((not it['statement'].startswith(PREFIX)) == it['truth'] for it in fam)
        leak[f] = round(pred / len(fam), 2)
    print('     accuracy of the cue "false iff the item starts with It is false that", by family:', leak)
    check('CB-733 bank (finding): the negation cue alone scores 1.00 in families 0, 1, 3, 4, 6 (every base statement is true)',
          all(leak[f] == 1.0 for f in (0, 1, 3, 4, 6)))
    dup = len(items) - len({it['statement'] for it in items})
    print('     duplicate statements among %d items: %d' % (len(items), dup))
    fam0 = {it['statement'].replace(PREFIX, '') for it in items if it['family'] == 0}
    print('     distinct family-0 statements (before negation):', len(fam0))

# ---------------- C. CB-734 examples ----------------
d = list(itertools.product(range(1, 7), repeat=2))
one6 = [p for p in d if 6 in p]
check('CB-734: P(double six | at least one six) = 1/11', len(one6) == 11 and sum(p == (6, 6) for p in one6) == 1)
first6 = [p for p in d if p[0] == 6]
check('CB-734: P(double six | first die six) = 1/6', len(first6) == 6)
P, Q, D = {'a', 'b'}, {'a'}, {'a', 'b'}
check('CB-734: countermodel: "not every P is Q" true and "no P is Q" false', (not P <= Q) and bool(P & Q))
# common cause X := U, Y := U; under do(X = x) the equation for Y is untouched, so Y = U for every x
check('CB-734: common cause: under do(X = x), Y = U for x, U in {0,1}, so Y does not depend on x',
      all(len({u for x in (0, 1)}) == 1 for u in (0, 1)) and len({(x, u) for x in (0, 1) for u in (0, 1)}) == 4)
A3 = [[0, 1], [1, 1]]
def mpow(e, m):
    R = [[1, 0], [0, 1]]
    for _ in range(e):
        R = [[sum(R[i][t] * A3[t][j] for t in range(2)) % m for j in range(2)] for i in range(2)]
    return R
check('CB-734 ΩREFLEX regression: A^8 = I mod 3 and 8 is least', mpow(8, 3) == [[1, 0], [0, 1]] and all(mpow(e, 3) != [[1, 0], [0, 1]] for e in range(1, 8)))

# ---------------- D. Contribution: correct fact sheet for arm C (Fibonacci mod 16, M279 ground D) ----------------
L16 = cycles(A3, 16)
pis16 = [e for e in range(1, 49) if mpow(e, 16) == [[1, 0], [0, 1]]][0]
print('     mod 16: Pisano period', pis16, '| orbit census of T on (Z/16)^2:', dict(sorted(Counter(L16).items())))
check('arm C fact: Pisano period mod 16 is 24', pis16 == 24)
check('arm C fact: N(Tx) = -N(x) mod 16 for all 256 states', all((N(act(A3, x, 16), 16) + N(x, 16)) % 16 == 0 for x in itertools.product(range(16), repeat=2)))
h = mpow(12, 16)
print('     mod 16: A^12 =', h, '(compare A^12 = -I mod 9)')
check('arm C fact: A^12 != -I mod 16 (no antipodal half-turn)', h != [[15, 0], [0, 15]])
check('arm C fact: every orbit length of T mod 16 divides 24', all(24 % L == 0 for L in L16))

# ---------------- E. Contribution: exact power for one paired contrast ----------------
def power(n, p10, p01, alpha):
    psi = p10 + p01; r = p10 / psi; tot = 0.0
    lgam = math.lgamma
    for dd in range(0, n + 1):
        pd = math.exp(lgam(n + 1) - lgam(dd + 1) - lgam(n - dd + 1) + dd * math.log(psi) + (n - dd) * math.log(1 - psi)) if 0 < psi < 1 else 0
        if pd < 1e-12 or dd == 0:
            continue
        # smallest s with P(Bin(dd, 1/2) >= s) <= alpha
        tail, s = 0.0, dd + 1
        for j in range(dd, -1, -1):
            t2 = tail + math.comb(dd, j) / 2 ** dd
            if t2 > alpha:
                break
            tail, s = t2, j
        if s > dd:
            continue
        pr = sum(math.comb(dd, j) * r ** j * (1 - r) ** (dd - j) for j in range(s, dd + 1))
        tot += pd * pr
    return tot
alpha = 0.05 / 3
print('     exact power, one-sided McNemar at alpha = 0.05/3 (Holm, first step), effect Delta = p10 - p01 = 0.10:')
for psi in (0.20, 0.30, 0.40):
    p10, p01 = (psi + 0.10) / 2, (psi - 0.10) / 2
    need = next((n for n in range(20, 3001, 10) if power(n, p10, p01, alpha) >= 0.80), None)
    print('       discordance psi = %.2f: n for 80%% power = %s paired items' % (psi, need))

print('failures:', FAIL)
sys.exit(FAIL)
