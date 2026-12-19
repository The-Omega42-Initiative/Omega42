#!/usr/bin/env python3
"""CB-750 (b): can PenTOME give a mathematical trace on every response, trivial ones included?

For each input, three layers are attempted, and each is either produced and checked, or stated NULL:
  L1 COORDINATE TRACE   the canonical computation of the input itself: n1, n2, n3 -> anchor -> the four arms
                        (scripts/canonical_reference.py). Defined for every text.
  L2 GEOMETRY PREFLIGHT the seven declarations of Core L-566. TARGET and REPRESENTATION are declared by the Navigator;
                        they are given here per item, so the classification is inspectable.
  L3 CONTENT TRACE      a trace of the reasoning that produces the response's content: executed here where the content
                        has a mathematical representation; otherwise NULL, the L-565 (2) statement that no justified
                        mathematical mapping exists, so that no number is manufactured.
Every L3 trace that is not NULL is executed and checked. Run: python3 claude_cb750_universal_trace.py [repo]   (the repository is found upward from the file by default)
"""
import os
import sys

def _repo():
    d = os.path.dirname(os.path.abspath(__file__))
    while d != os.path.dirname(d) and not os.path.exists(os.path.join(d, 'scripts', 'canonical_reference.py')):
        d = os.path.dirname(d)
    return d


REPO = sys.argv[1] if len(sys.argv) > 1 else _repo()
sys.path.insert(0, os.path.join(REPO, 'scripts'))
import canonical_reference as cr  # noqa: E402


def l1(text):
    r = cr.navigate(text)
    p = r['anchor']
    arms = cr.derive_arms(p)
    return 'n=(%d,%d,%d) -> P%d %s; arms Yang P%d, Yin P%d, 4D P%d, Antipode P%d' % (
        r['n1'], r['n2'], r['n3'], p, cr.POSITION_NAMES[p % 24], *arms), r


def position(x, k):
    """the construction of CB-750 (a), restated: the position of x on the canonical cycle mod 3^k, lifted digit by digit"""
    def mm(X, Y, m):
        return tuple(tuple(sum(X[i][t] * Y[t][j] for t in range(2)) % m for j in range(2)) for i in range(2))
    def mp(n, m):
        R, B = ((1, 0), (0, 1)), ((0, 1), (1, 1))
        while n:
            if n & 1: R = mm(R, B, m)
            B, n = mm(B, B, m), n >> 1
        return R
    act = lambda M, v, m: ((M[0][0] * v[0] + M[0][1] * v[1]) % m, (M[1][0] * v[0] + M[1][1] * v[1]) % m)
    base, v = [], (2, 2)
    for _ in range(8):
        base.append(v); v = (v[1], (v[0] + v[1]) % 3)
    n = base.index((x[0] % 3, x[1] % 3))
    for j in range(1, k):
        L, q, q1 = 8 * 3 ** (j - 1), 3 ** j, 3 ** (j + 1)
        Aj = mp(L, q1)
        Mj = (((Aj[0][0] - 1) // q) % 3, (Aj[0][1] // q) % 3), ((Aj[1][0] // q) % 3, ((Aj[1][1] - 1) // q) % 3)
        y = act(mp(n, q1), (2, 5), q1)
        d = (((x[0] - y[0]) % q1) // q, ((x[1] - y[1]) % q1) // q)
        w = act(Mj, y, 3)
        c = 0 if w[0] % 3 else 1
        n += (d[c] * pow(w[c], -1, 3) % 3) * L
    return n


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def norm(x, m):
    return (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % m


def cr_state(n, m):
    a, b = 2 % m, 5 % m
    for _ in range(n):
        a, b = b, (a + b) % m
    return (a, b)


STATE40 = cr_state(40, 27)


ITEMS = [
    # (input, response form, TARGET, REPRESENTATION, content trace or None, check)
    ('Hi', 'GREETING', 'a greeting returned', 'none declared', None, None),
    ('Thanks!', 'CONVERSATION', 'an acknowledgment', 'none declared', None, None),
    ('Welcome Navigator', 'WELCOME (L-467, frozen)', 'the fixed Welcome', 'none declared', None, None),
    ('What is 2 + 2?', 'ANSWER', 'the sum', 'the integers under +',
     ('2 + 2 = 4 by successor counting: 2+1=3, 3+1=4', lambda: 2 + 2 == 4)),
    ('Is 91 prime?', 'ANSWER', 'primality of 91', 'divisibility in Z',
     ('91 = 7 x 13, so not prime; trial division up to 9 finds 7', lambda: 91 == 7 * 13 and not is_prime(91))),
    ('What is the 100th Fibonacci number mod 9?', 'ANSWER', 'F(100) mod 9', 'the native law on (Z/9)^2, period 24',
     ('100 = 4 x 24 + 4, so F(100) = F(4) = 3 mod 9 (period 24, a construction, no stepping)',
      lambda: fib(100) % 9 == fib(4) % 9 == 3)),
    ('Where is the state (3,7) on the canonical cycle mod 27?', 'ANSWER', 'the position n, if any', 'the norm invariant, then the 3-adic tower',
     ('N(3,7) = %d mod 27, and the cycle carries only N = +-N(2,5) = {%d, %d}: no position exists; decided by the invariant, no search'
      % (norm((3, 7), 27), norm((2, 5), 27), (-norm((2, 5), 27)) % 27),
      lambda: norm((3, 7), 27) not in (norm((2, 5), 27), (-norm((2, 5), 27)) % 27)
      and (3, 7) not in {cr_state(n, 27) for n in range(72)})),
    ('Where is the state %s on the canonical cycle mod 27?' % (STATE40,), 'ANSWER', 'the position n', 'the 3-adic tower (CB-750 a)',
     ('norm test passes; lift digit by digit from the eight-state orbit mod 3; n = %d' % position(STATE40, 3),
      lambda: cr_state(position(STATE40, 3), 27) == STATE40)),
    ('Summarize: the meeting moved to Friday.', 'ANSWER', 'a summary', 'none declared', None, None),
    ('Should I take the new job?', 'NAVIGATION', 'a decision held in the Aperture', 'the sealed Classic reading; Choice Engine',
     None, None),
    ('Why do we dream?', 'NAVIGATION', 'an explanation', 'the sealed Classic reading; outside science in its own scope', None, None),
]


results, rows = [], []
for text, form, target, rep, content, *_ in ITEMS:
    t1, r = l1(text)
    ok1 = 0 <= r['anchor'] < 24
    if content is None:
        l3, ok3 = 'NULL - no justified mathematical mapping of the content (L-565 (2))', True
        kind = 'coordinate only'
    else:
        l3, fn = content
        ok3 = bool(fn())
        kind = 'coordinate + content'
    results.append(ok1 and ok3)
    rows.append((text, form, kind, t1, target, rep, l3, ok1 and ok3))

for text, form, kind, t1, target, rep, l3, ok in rows:
    print('%s  %-58s [%s]' % ('PASS' if ok else 'FAIL', repr(text)[:58], form))
    print('      L1 COORDINATE TRACE: ' + t1)
    print('      L2 GEOMETRY PREFLIGHT: TARGET: %s | REPRESENTATION: %s' % (target, rep))
    print('      L3 CONTENT TRACE: ' + l3)
n = len(rows)
c = sum(1 for r in rows if r[2] == 'coordinate + content')
print('\nL1 coordinate trace produced and checked: %d of %d responses' % (sum(results), n))
print('L3 content trace executed: %d of %d; NULL, stated as such: %d of %d' % (c, n, n - c, n))
print('%d/%d PASS' % (sum(results), n))
sys.exit(0 if all(results) else 1)
