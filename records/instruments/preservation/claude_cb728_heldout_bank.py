#!/usr/bin/env python3
"""claude_cb728_heldout_bank.py -- held-out native propositions generated from a sealed seed, with an exact oracle.

Why: the 198 items of claude_cb726_item_bank.py are public in the repository, so they can serve as a development set
only. Under the Originator directive of 18 December 2026 (CB-727, item 2: M267-P2) the test set must be held out. This
tool generates a fresh, balanced test set from a secret seed. Only SHA-256(seed) is published before any run; the
seed is revealed after scoring, and anyone can then regenerate the identical set and its labels.

Families over Z/3^k (k = 1..5), each balanced true/false by rejection sampling against the oracle:
  H1  A^e = I (mod 3^k)                       e up to 10^6
  H2  A^e = -I (mod 3^k)                      e up to 10^6
  H3  N(T^e x) = N(x) (mod 3^k) for a given x
  H4  the first return of x under T (mod 3^k) is L
  H5  s and r are determined uniquely by s + r and s + c r (mod 3^k)
  H6  the 2x2 or 3x2 matrix M is injective on (Z/3^k)^2 (k <= 3)
Oracle: direct computation (matrix powers, iteration, exhaustive kernel search). --selftest also checks H1, H2 and H5
against independent closed forms (ord A = 8 * 3^(k-1), A^(4 * 3^(k-1)) = -I, kernel size 3^min(k, v3(c-1))).

Canonical serialization: json.dumps(items, sort_keys=True, separators=(',', ':'), ensure_ascii=True), UTF-8.

    python3 claude_cb728_heldout_bank.py --commit SEEDFILE        print SHA-256 of the seed (publish this only)
    python3 claude_cb728_heldout_bank.py --generate SEEDFILE N    print N items per family as canonical JSON (keep sealed)
    python3 claude_cb728_heldout_bank.py --verify SEEDFILE HASH   after the reveal: check the seed against its commitment
    python3 claude_cb728_heldout_bank.py --selftest               uses a public demo seed; never use it for a run
Standard library only. The seed file is never committed to the repository.
"""
import hashlib, itertools, json, random, sys

def mat_mul(X, Y, m):
    return [[(X[0][0] * Y[0][0] + X[0][1] * Y[1][0]) % m, (X[0][0] * Y[0][1] + X[0][1] * Y[1][1]) % m],
            [(X[1][0] * Y[0][0] + X[1][1] * Y[1][0]) % m, (X[1][0] * Y[0][1] + X[1][1] * Y[1][1]) % m]]
def mat_pow(e, m):
    R, X = [[1, 0], [0, 1]], [[0, 1], [1, 1]]
    while e:
        if e & 1:
            R = mat_mul(R, X, m)
        X, e = mat_mul(X, X, m), e >> 1
    return R
def T_pow(x, e, m):
    P = mat_pow(e, m)
    return ((P[0][0] * x[0] + P[0][1] * x[1]) % m, (P[1][0] * x[0] + P[1][1] * x[1]) % m)
def N(x, m):
    return (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m
def first_return(x, m):
    y, n = ((x[1], (x[0] + x[1]) % m)), 1
    while y != x:
        y, n = (y[1], (y[0] + y[1]) % m), n + 1
    return n
def kernel_size(c, m):
    return sum(1 for h in range(m) if ((c - 1) * h) % m == 0)
def injective(M, m):
    for v in itertools.product(range(m), repeat=2):
        if v != (0, 0) and all((row[0] * v[0] + row[1] * v[1]) % m == 0 for row in M):
            return False
    return True

def candidate(fam, rng):
    k = rng.randint(1, 5)
    m = 3 ** k
    if fam == 'H1':
        e = rng.randint(1, 10 ** 6)
        if rng.random() < 0.5:
            e = 8 * 3 ** (k - 1) * rng.randint(1, 10 ** 6 // (8 * 3 ** (k - 1)) + 1)   # proposes, the oracle decides
        return 'A^%d = I (mod %d)' % (e, m), mat_pow(e, m) == [[1, 0], [0, 1]]
    if fam == 'H2':
        e = rng.randint(1, 10 ** 6)
        if rng.random() < 0.5:
            e = 4 * 3 ** (k - 1) * (2 * rng.randint(0, 10 ** 6 // (8 * 3 ** (k - 1))) + 1)
        return 'A^%d = -I (mod %d)' % (e, m), mat_pow(e, m) == [[m - 1, 0], [0, m - 1]]
    if fam == 'H3':
        x, e = (rng.randrange(m), rng.randrange(m)), rng.randint(1, 10 ** 6)
        return 'N(T^%d x) = N(x) (mod %d) for x = %s, where N(a,b) = a^2 + ab - b^2' % (e, m, x), N(T_pow(x, e, m), m) == N(x, m)
    if fam == 'H4':
        x = (rng.randrange(m), rng.randrange(m))
        L = first_return(x, m)
        divisors = [d for d in range(1, 8 * m + 1) if (8 * 3 ** (k - 1)) % d == 0]
        Lp = L if rng.random() < 0.5 else rng.choice([d for d in divisors if d != L] or [L + 1])
        return 'the first return of %s under T(a,b) = (b, a+b) (mod %d) is %d' % (x, m, Lp), Lp == L
    if fam == 'H5':
        c = rng.randrange(m)
        return 's and r in Z/%d are determined uniquely by s + r and s + %d r' % (m, c), kernel_size(c, m) == 1
    if fam == 'H6':
        k = rng.randint(1, 3); m = 3 ** k
        rows = rng.choice((2, 3))
        M = [[rng.randrange(m), rng.randrange(m)] for _ in range(rows)]
        if rng.random() < 0.5:               # bias toward the boundary: rows divisible by 3 in one column
            for row in M:
                row[1] = (3 * row[1]) % m
        return 'the matrix %s is injective on (Z/%d)^2' % (M, m), injective(M, m)
    raise ValueError(fam)

FAMILIES = ('H1', 'H2', 'H3', 'H4', 'H5', 'H6')
def generate(seed_bytes, n_per_family):
    rng = random.Random(hashlib.sha256(b'omega42-cb728|' + seed_bytes).hexdigest())
    items = []
    for fam in FAMILIES:
        want = {True: n_per_family // 2, False: n_per_family - n_per_family // 2}
        seen = set()
        while want[True] or want[False]:
            text, truth = candidate(fam, rng)
            if want[truth] and text not in seen:
                seen.add(text); want[truth] -= 1
                items.append({'family': fam, 'text': text, 'truth': truth})
    order = list(range(len(items)))
    rng.shuffle(order)
    return [dict(items[i], id='%03d' % j) for j, i in enumerate(order, 1)]
def canonical(items):
    return json.dumps(items, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('utf-8')

def selftest():
    ok = True
    for k in range(1, 6):
        m, o = 3 ** k, 8 * 3 ** (k - 1)
        ok &= mat_pow(o, m) == [[1, 0], [0, 1]] and all(mat_pow(d, m) != [[1, 0], [0, 1]] for d in range(1, o))
        ok &= mat_pow(o // 2, m) == [[m - 1, 0], [0, m - 1]]
        for c in range(m):
            v, t = 0, (c - 1) % m
            while t and t % 3 == 0:
                t //= 3; v += 1
            d = k if (c - 1) % m == 0 else min(k, v)
            ok &= kernel_size(c, m) == 3 ** d
    items = generate(b'PUBLIC DEMO SEED - NEVER USE FOR A RUN', 20)
    by = {}
    for it in items:
        by.setdefault(it['family'], [0, 0])[0 if it['truth'] else 1] += 1
    ok &= all(v == [10, 10] for v in by.values()) and len(by) == 6
    ok &= canonical(items) == canonical(generate(b'PUBLIC DEMO SEED - NEVER USE FOR A RUN', 20))
    ok &= canonical(items) != canonical(generate(b'another seed', 20))
    print('closed forms agree with the oracle (k = 1..5):', ok)
    print('demo set: %d items, balance %s, reproducible, seed-sensitive' % (len(items), by))
    print('SELFTEST:', 'PASS' if ok else 'FAIL')
    return ok

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--commit']:
        print(hashlib.sha256(open(a[1], 'rb').read()).hexdigest())
    elif a[:1] == ['--generate']:
        sys.stdout.write(canonical(generate(open(a[1], 'rb').read(), int(a[2]))).decode() + '\n')
    elif a[:1] == ['--verify']:
        good = hashlib.sha256(open(a[1], 'rb').read()).hexdigest() == a[2].strip().lower()
        print('seed matches commitment:', good); sys.exit(0 if good else 1)
    elif a[:1] == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    else:
        print(__doc__)
