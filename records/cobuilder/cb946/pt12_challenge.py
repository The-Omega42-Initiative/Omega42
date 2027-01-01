"""CB-946: independent challenge of PT-12, ChatGPT's scoped target certificate prototype
(records/investigation_archive/2026-12-31_papers_voice/target_check.py), as asked in R189: ambiguous readings and
out-of-scope inputs. The prototype is imported, not copied; every verdict is checked against an enumerator written here."""
import sys, random
from itertools import product, combinations
sys.path.insert(0, 'records/investigation_archive/2026-12-31_papers_voice')
import target_check as P

def orbit(a, b):                      # independent: 24 readings of the first coordinate mod 9
    out = []
    for _ in range(24):
        out.append(a); a, b = b, (a + b) % 9
    return out
S = {(a, b): orbit(a, b) for a, b in product(range(9), repeat=2)}
F = {'state': lambda x: x, 'shallow': lambda x: (x[0] % 3, x[1] % 3), 'norm_squared': lambda x: (x[0] ** 2 + x[0] * x[1] - x[1] ** 2) ** 2 % 9}

def truth(readings, goal, budget):
    comp = [x for x in S if all(S[x][t] == v for t, v in readings)]
    vals = {F[goal](x) for x in comp}
    if not comp: return 'INCONSISTENT', None
    if len(vals) == 1: return 'DETERMINED', None
    settle = [(c, t) for t, c in budget.items() if all(len({F[goal](x) for x in comp if S[x][t] == w}) == 1 for w in {S[x][t] for x in comp})]
    return 'AMBIGUOUS', min(settle, default=None)

fails, n = [], 0
def check(readings, goal, budget, label):
    global n; n += 1
    out = P.decide(readings, goal, budget); st, nxt = truth(readings, goal, budget)
    ok = out['status'] == st and out['count'] == len([x for x in S if all(S[x][t] == v for t, v in readings)])
    if st == 'AMBIGUOUS':
        x, y = out['witness']
        ok &= all(S[x][t] == v and S[y][t] == v for t, v in readings) and F[goal](x) != F[goal](y) and out['next_cost_phase'] == nxt
    if not ok: fails.append((label, readings, goal, budget, out, st, nxt))

# 1. ambiguous and unusual readings
for goal in F:
    check([], goal, {t: 1 for t in range(24)}, 'no readings')
    check([(0, 2), (0, 2)], goal, {}, 'a repeated reading')
    check([(0, 2), (0, 3)], goal, {}, 'two values at one time')
    check([(5, 4), (5, 4), (17, 1)], goal, {3: 1, 4: 1}, 'repeat plus a second time')
    check([(0, 2), (4, 1)], goal, {0: 1, 4: 1}, 'budget only at known times')
    check([(0, 2), (4, 1)], goal, {8: 1, 5: 1}, 'equal costs, ties broken by time')
# 2. every one- and two-reading set, every goal, a full budget
for t in range(24):
    for v in range(9):
        for goal in F: check([(t, v)], goal, {u: 1 + u % 3 for u in range(24)}, 'one reading')
rng = random.Random(946)
for _ in range(3000):
    k = rng.choice([2, 3])
    R = [(rng.randrange(24), rng.randrange(9)) for _ in range(k)]
    x = rng.choice(list(S)); R = [(t, S[x][t]) if rng.random() < 0.8 else (t, v) for t, v in R]   # mostly consistent
    check(R, rng.choice(list(F)), {u: rng.randrange(1, 5) for u in rng.sample(range(24), 6)}, 'random')
# 3. out-of-scope inputs: each must be refused with ValueError, never answered
bad = [([(24, 1)], 'state', {}), ([(-1, 1)], 'state', {}), ([(0, 9)], 'state', {}), ([(0, -1)], 'state', {}),
       ([(True, 1)], 'state', {}), ([(0, True)], 'state', {}), ([(0.0, 1)], 'state', {}), ([(0, 1)], 'colour', {}),
       ([(0, 1)], 'state', {3: 0}), ([(0, 1)], 'state', {3: -2}), ([(0, 1)], 'state', {24: 1}), ([(0, 1)], 'state', {3: True}),
       ([(0, 1)], 'state', {3: 1.5}), ([(0, 1, 2)], 'state', {}), ([(0,)], 'state', {}), ({0: 1}, 'state', {}), ('01', 'state', {}),
       ([(0, 1)], 'state', []), (None, 'state', {})]
refused, other = 0, []
for R, g, B in bad:
    try:
        r = P.decide(R, g, B); other.append(('ANSWERED', R, g, B, r))
    except ValueError:
        refused += 1
    except Exception as e:
        other.append((type(e).__name__, R, g, B))
print('verdicts checked against the enumerator:', n, '| disagreements:', len(fails))
for f in fails[:5]: print('  DIFFERS', f)
print('out-of-scope inputs refused with ValueError:', refused, 'of', len(bad))
for o in other: print('  NOT A CLEAN REFUSAL', o)
