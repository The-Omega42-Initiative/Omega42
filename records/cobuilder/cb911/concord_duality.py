"""CB-911: the two output forms of ΩCONCORD agree, on random small cases (a step toward ΩCONCORD v0.1).

CB-908 reports the maximal compatible sets; the CB-910 prototype reports the minimal withdrawals of disputed premises.
This checks, exhaustively on each case and over 300 random cases with a fixed seed:
  T1 complement duality: the minimal withdrawals are exactly the complements, within the disputed premises, of the
     maximal compatible sets that contain every shared premise;
  T2 hitting-set duality: the minimal withdrawals are exactly the minimal sets of disputed premises that meet the disputed
     part of every minimal conflict containing a disputed premise (the known duality of minimal unsatisfiable and minimal
     correction sets: Reiter 1987; Liffiton and Sakallah 2008), when the shared premises are consistent;
  T3 no ranking: the options are returned as an unordered family (the test compares sets, not lists).
Known mathematics, replayed on the prototype; not a new result. Standard library only.
    python3 records/cobuilder/cb911/concord_duality.py
"""
import itertools, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cb910'))
import omega_concord as O

def maximal_compatible(V, P):
    idx = list(range(len(P))); out = []
    for k in range(len(idx), 0, -1):
        for S in itertools.combinations(idx, k):
            if any(set(S) <= set(T) for T in out): continue
            if O.solutions(V, [P[i] for i in S]): out.append(S)
    return out

def case(rnd):
    V = {'x': [0, 6], 'y': [0, 6]}
    P = []
    for i in range(rnd.randint(3, 5)):
        lhs = {v: c for v, c in (('x', rnd.choice([0, 1, 1, 2])), ('y', rnd.choice([0, 1, 1, 2]))) if c} or {'x': 1}
        op = rnd.choice(['<=', '>=', '=='])
        P.append({'id': 'P%d' % i, 'kind': 'SHARED' if i == 0 else 'DISPUTED', 'holder': None if i == 0 else 'p%d' % (i % 2), 'lhs': lhs, 'op': op, 'rhs': rnd.randint(0, 10)})
    return {'vars': V, 'premises': P}

rnd = random.Random(911); n = t1 = t2 = skipped = 0
for _ in range(300):
    c = case(rnd); V, P = c['vars'], c['premises']; rep = O.analyse(c)
    if rep['consistent'] or isinstance(rep['options'], str):
        skipped += 1; continue
    n += 1
    ids = [p['id'] for p in P]; disputed = {p['id'] for p in P if p['kind'] == 'DISPUTED'}; shared = {p['id'] for p in P if p['kind'] == 'SHARED'}
    W = {frozenset(o['withdraw']) for o in rep['options']}
    M = [set(ids[i] for i in S) for S in maximal_compatible(V, P)]
    comp = {frozenset(disputed - m) for m in M if shared <= m}
    t1 += W == comp
    conf = [set(cf) & disputed for cf in rep['conflicts'] if set(cf) & disputed]
    hit = O.minimal_sets(sorted(disputed), lambda S: all(set(S) & cf for cf in conf))
    t2 += W == {frozenset(h) for h in hit}
print('T1 complement duality: %d of %d inconsistent cases' % (t1, n))
print('T2 hitting-set duality: %d of %d' % (t2, n))
print('cases consistent or with conflicting shared premises (not applicable): %d' % skipped)
print('ALL PASS' if n and t1 == n and t2 == n else 'FAILED')
