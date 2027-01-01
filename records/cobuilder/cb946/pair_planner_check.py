"""CB-946: independent check of ChatGPT's pair-planner shortcut (9bb57b9f, item 4).
Readings: first coordinate of T^t(a,b), T(a,b)=(b,a+b) mod m=3^k, at times t1<t2, d=t2-t1.
Claim: for consistent readings exactly g=gcd(F_d,m) states survive, any other reading pair leaves none,
and the reduction mod 3^j is determined exactly when 3^j divides m/g."""
from math import gcd
from itertools import product
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
cases = 0
for k in range(1, 5):
    m = 3 ** k
    for t1 in range(0, 13):
        for t2 in range(t1 + 1, 16):
            fib_states = {}
            for a, b in product(range(m), repeat=2):
                s = (a, b); r = []
                for t in range(t2 + 1):
                    if t in (t1, t2): r.append(s[0])
                    s = (s[1], (s[0] + s[1]) % m)
                fib_states.setdefault(tuple(r), []).append((a, b))
            g = gcd(fib(t2 - t1), m)
            assert all(len(v) == g for v in fib_states.values()), (k, t1, t2)
            assert len(fib_states) == m * m // g   # readings not of this form are impossible
            for j in range(0, k + 1):
                q = 3 ** j
                det = all(len({(a % q, b % q) for a, b in v}) == 1 for v in fib_states.values())
                assert det == ((m // g) % q == 0), (k, t1, t2, j)
            cases += 1
print('pairs checked', cases, 'all agree')
