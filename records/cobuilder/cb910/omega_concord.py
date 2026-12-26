"""ΩCONCORD prototype (CB-910; proposed by ChatGPT in The Mathematical Conscience, aa82c7a8, section 5). Research, not a
released capability.

What it does: participants state premises as linear constraints over integer quantities in declared bounds. Each premise is
marked SHARED (all participants accept it) or DISPUTED (with the participant who holds it). The instrument
  1. checks whether all premises together can hold (satisfiability, by exhaustive search over the declared bounds);
  2. if not, finds every minimal set of premises that cannot hold together (the minimal conflicts), with a certificate;
  3. lists the conditional options: for each set of disputed premises whose withdrawal restores consistency (minimal), one
     example that then holds;
  4. returns the choice to the participants. It never chooses which premise to withdraw, ranks participants, or weights them.
Constraints: sum_i c_i x_i (<=, >=, ==) b, with integer coefficients. Exhaustive search keeps every answer exact and
checkable; it is meant for small cases (a few quantities with small ranges).

    python3 records/cobuilder/cb910/omega_concord.py --selftest
    python3 records/cobuilder/cb910/omega_concord.py CASE.json        a case file: {"vars": {"x": [0, 20], ...}, "premises": [...]}
Standard library only.
"""
import itertools, json, sys
OPS = {'<=': lambda a, b: a <= b, '>=': lambda a, b: a >= b, '==': lambda a, b: a == b}
def holds(p, env): return OPS[p['op']](sum(c * env[v] for v, c in p['lhs'].items()), p['rhs'])
def text(p): return ' + '.join('%s%s' % ('' if c == 1 else '%d*' % c, v) for v, c in p['lhs'].items()) + ' %s %d' % (p['op'], p['rhs'])
def solutions(vars_, prem, limit=1):
    names = sorted(vars_); out = []
    for vals in itertools.product(*[range(vars_[n][0], vars_[n][1] + 1) for n in names]):
        env = dict(zip(names, vals))
        if all(holds(p, env) for p in prem):
            out.append(env)
            if len(out) >= limit: break
    return out
def minimal_sets(items, bad):
    """all minimal subsets S of items with bad(S) true (bad is monotone: supersets of bad sets are bad)"""
    found = []
    for k in range(1, len(items) + 1):
        for S in itertools.combinations(items, k):
            if any(set(F) <= set(S) for F in found): continue
            if bad(S): found.append(S)
    return found
def analyse(case):
    V, P = case['vars'], case['premises']
    sat = solutions(V, P)
    rep = {'consistent': bool(sat), 'example': sat[0] if sat else None, 'conflicts': [], 'options': []}
    if sat: return rep
    idx = list(range(len(P)))
    conflicts = minimal_sets(idx, lambda S: not solutions(V, [P[i] for i in S]))
    rep['conflicts'] = [[P[i]['id'] for i in S] for S in conflicts]
    disputed = [i for i in idx if P[i]['kind'] == 'DISPUTED']
    shared = [i for i in idx if P[i]['kind'] == 'SHARED']
    if not solutions(V, [P[i] for i in shared]):
        rep['options'] = 'the shared premises alone cannot hold: no withdrawal of disputed premises restores consistency'
        return rep
    drops = minimal_sets(disputed, lambda S: bool(solutions(V, [P[i] for i in idx if i not in S])))
    for S in drops:
        ex = solutions(V, [P[i] for i in idx if i not in S])[0]
        rep['options'].append({'withdraw': [P[i]['id'] for i in S], 'held_by': [P[i].get('holder') for i in S], 'example': ex})
    return rep
def report(case, rep):
    print('ΩCONCORD (prototype) — %s' % case.get('title', 'case'))
    for p in case['premises']: print('  %-4s %-8s %-10s %s' % (p['id'], p['kind'], p.get('holder', 'all'), text(p)))
    if rep['consistent']: print('  CONSISTENT: every premise can hold together, for example %s' % rep['example']); return
    print('  INCONSISTENT. Minimal conflicts (each set cannot hold together; removing any one premise of a set dissolves that set):')
    for c in rep['conflicts']: print('    {%s}' % ', '.join(c))
    if isinstance(rep['options'], str): print('  ' + rep['options']); return
    print('  Conditional options (the participants choose; the instrument does not):')
    for o in rep['options']: print('    if %s withdrawn (held by %s): holds, e.g. %s' % (', '.join(o['withdraw']), ', '.join(map(str, o['held_by'])), o['example']))
def selftest():
    res = []
    def check(name, ok): res.append(ok); print(('PASS' if ok else 'FAIL'), name)
    paper = {'title': 'the paper\'s example', 'vars': {'x': [0, 10], 'y': [0, 10]}, 'premises': [
        {'id': 'S1', 'kind': 'SHARED', 'lhs': {'x': 1, 'y': 1}, 'op': '==', 'rhs': 10},
        {'id': 'A1', 'kind': 'DISPUTED', 'holder': 'A', 'lhs': {'x': 1}, 'op': '>=', 'rhs': 6},
        {'id': 'B1', 'kind': 'DISPUTED', 'holder': 'B', 'lhs': {'y': 1}, 'op': '>=', 'rhs': 6}]}
    r = analyse(paper)
    check('C1 x + y = 10, x >= 6, y >= 6 is inconsistent, with the single minimal conflict {S1, A1, B1}', not r['consistent'] and r['conflicts'] == [['S1', 'A1', 'B1']])
    check('C2 two conditional options: withdraw A1 (then e.g. x = 0..4, y = 6..10) or withdraw B1; each example satisfies the rest', sorted(o['withdraw'] for o in r['options']) == [['A1'], ['B1']] and all(all(holds(p, o['example']) for p in paper['premises'] if p['id'] not in o['withdraw']) for o in r['options']))
    ok = {'title': 'consistent', 'vars': {'x': [0, 10], 'y': [0, 10]}, 'premises': [{'id': 'S1', 'kind': 'SHARED', 'lhs': {'x': 1, 'y': 1}, 'op': '==', 'rhs': 10}, {'id': 'A1', 'kind': 'DISPUTED', 'holder': 'A', 'lhs': {'x': 1}, 'op': '>=', 'rhs': 4}]}
    r2 = analyse(ok); check('C3 a consistent case is reported consistent with a checked example', r2['consistent'] and all(holds(p, r2['example']) for p in ok['premises']))
    hard = {'title': 'shared premises alone fail', 'vars': {'x': [0, 5]}, 'premises': [{'id': 'S1', 'kind': 'SHARED', 'lhs': {'x': 1}, 'op': '>=', 'rhs': 4}, {'id': 'S2', 'kind': 'SHARED', 'lhs': {'x': 1}, 'op': '<=', 'rhs': 2}, {'id': 'A1', 'kind': 'DISPUTED', 'holder': 'A', 'lhs': {'x': 1}, 'op': '==', 'rhs': 3}]}
    r3 = analyse(hard); check('C4 when the shared premises conflict, no option is offered and the conflict {S1, S2} is reported', isinstance(r3['options'], str) and ['S1', 'S2'] in r3['conflicts'])
    three = {'title': 'two independent conflicts', 'vars': {'x': [0, 9], 'y': [0, 9], 'z': [0, 9]}, 'premises': [
        {'id': 'S1', 'kind': 'SHARED', 'lhs': {'x': 1, 'y': 1}, 'op': '<=', 'rhs': 8},
        {'id': 'A1', 'kind': 'DISPUTED', 'holder': 'A', 'lhs': {'x': 1}, 'op': '>=', 'rhs': 5},
        {'id': 'B1', 'kind': 'DISPUTED', 'holder': 'B', 'lhs': {'y': 1}, 'op': '>=', 'rhs': 5},
        {'id': 'B2', 'kind': 'DISPUTED', 'holder': 'B', 'lhs': {'z': 1}, 'op': '>=', 'rhs': 7},
        {'id': 'C1', 'kind': 'DISPUTED', 'holder': 'C', 'lhs': {'z': 1}, 'op': '<=', 'rhs': 3}]}
    r4 = analyse(three)
    check('C5 two independent conflicts {S1, A1, B1} and {B2, C1}; every minimal option withdraws one premise from each (4 options)', sorted(r4['conflicts']) == [['B2', 'C1'], ['S1', 'A1', 'B1']] and len(r4['options']) == 4 and all(len(o['withdraw']) == 2 for o in r4['options']))
    check('C6 the instrument never selects an option: every minimal option is returned', all(o['withdraw'] for o in r4['options']))
    for c in (paper, three): report(c, analyse(c))
    print('ΩCONCORD SELFTEST: %d of %d | %s' % (sum(res), len(res), 'PASS' if all(res) else 'FAIL'))
    return all(res)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--selftest']: sys.exit(0 if selftest() else 1)
    if len(a) == 1: c = json.load(open(a[0], encoding='utf-8')); report(c, analyse(c)); sys.exit(0)
    print(__doc__); sys.exit(2)
