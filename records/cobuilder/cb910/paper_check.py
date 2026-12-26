"""CB-910: the mathematical statements of The Mathematical Conscience (aa82c7a8), recomputed.
P1 T(a, b) = (b, a + b) modulo 9: 81 states, five orbits, reversible with inverse (b - a, a)
P2 N(a, b) = a^2 + ab - b^2: N(T x) = -N(x), so N^2 is invariant (over Z for |a|, |b| <= 40 and modulo 9)
P3 x + y = 10, x >= 6, y >= 6 has no real solution, because x + y >= 12 (checked over integers 0..10 and by the bound)"""
res = []
def check(n, ok): res.append(ok); print(('PASS' if ok else 'FAIL'), n)
T = lambda s: (s[1], (s[0] + s[1]) % 9)
seen = set(); orbits = 0
for a in range(9):
    for b in range(9):
        if (a, b) in seen: continue
        orbits += 1; x = (a, b)
        while x not in seen: seen.add(x); x = T(x)
check('P1 81 states, %d orbits, inverse (b - a, a) undoes T' % orbits, len(seen) == 81 and orbits == 5 and all(((y[1] - y[0]) % 9, y[0]) == (a, b) for a in range(9) for b in range(9) for y in [T((a, b))]))
N = lambda a, b: a * a + a * b - b * b
check('P2 N(T x) = -N(x)', all(N(b, a + b) == -N(a, b) for a in range(-40, 41) for b in range(-40, 41)) and all((N(b, (a + b) % 9) + N(a, b)) % 9 == 0 for a in range(9) for b in range(9)))
check('P3 x + y = 10 with x, y >= 6 is infeasible (no integer solution in 0..10; and x + y >= 12 > 10 for every real solution)', not any(x + y == 10 and x >= 6 and y >= 6 for x in range(11) for y in range(11)) and 6 + 6 > 10)
print('ALL PASS' if all(res) else 'SOME FAIL')
