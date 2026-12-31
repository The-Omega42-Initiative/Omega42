"""CB-939: independent check of ChatGPT's scoped-target count (papers_voice/target_check.py).
Two first-coordinate readings at steps i, j of the Fibonacci law mod 9 (all ordered pairs of steps 0..23, all 81
reading pairs): count the consistent cases where the full state is ambiguous but the state mod 3 is determined."""
from itertools import product
from collections import defaultdict
def first(a, b, t):
    for _ in range(t): a, b = b, (a + b) % 9
    return a
S = list(product(range(9), repeat=2))
tab = {(x, t): first(*x, t) for x in S for t in range(24)}
cases = amb_state = coarse_det = inconsistent = 0
for i, j in product(range(24), repeat=2):
    fib = defaultdict(list)
    for x in S: fib[tab[x, i], tab[x, j]].append(x)
    for r in product(range(9), repeat=2):
        cases += 1; c = fib.get(r, [])
        if not c: inconsistent += 1; continue
        if len(c) > 1:
            amb_state += 1
            if len({(a % 3, b % 3) for a, b in c}) == 1: coarse_det += 1
print('cases', cases, 'inconsistent', inconsistent, 'full state ambiguous', amb_state, 'of those, state mod 3 determined', coarse_det)
# the worked example: readings 2 at step 0 and 1 at step 4
c = [x for x in S if tab[x, 0] == 2 and tab[x, 4] == 1]
print('example', c, 'mod 3', {(a % 3, b % 3) for a, b in c}, 'N^2 mod 9', sorted(((a*a + a*b - b*b) ** 2) % 9 for a, b in c),
      'step 5 separates', len({tab[x, 5] for x in c}) == len(c), 'step 8 separates', len({tab[x, 8] for x in c}))
