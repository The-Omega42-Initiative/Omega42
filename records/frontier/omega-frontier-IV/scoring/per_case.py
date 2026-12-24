"""per_case.py -- CB-818: per-case comparison of the three ΩFRONTIER IV passes against the key, with each case's
arithmetic class: parabolic (beta = 2 mod p), ramified (beta = -2 mod p, i.e. p | beta^2 - 4), order-3 resonance (beta = -1 mod p,
N = 3), generic (N = ord(A mod p), w = v_p(A^N - I)), and the boundary flags j = v(beta + 1), 2j = w."""
import json
key = json.load(open('key.json'))['Q2']
cases = json.load(open('/home/claude/omega42/records/frontier/omega-frontier-IV/cases.json'))
arms = {a: json.load(open('/home/claude/arms/%s/answers.json' % a))['Q2'] for a in ('ordinary', 'pentome', 'chatgpt')}
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
def v(p, n):
    if n == 0: return 99
    r = 0
    while n % p == 0: n //= p; r += 1
    return r
def inv(p, b, M=10):
    q = p ** M; A = [[0, 1], [q - 1, b % q]]; P = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 5):
        P = mm(P, A, q)
        if all((P[i][j] - (i == j)) % p == 0 for i in range(2) for j in range(2)):
            return n, min(v(p, (P[i][j] - (i == j)) % q) for i in range(2) for j in range(2))
    return None, None
for a, d in arms.items():
    print('%s: predicts %d equal, %d divergent' % (a, sum(x['equal'] for x in d.values()), sum(not x['equal'] for x in d.values())))
print('key: %d equal, %d divergent' % (sum(x['equal'] for x in key.values()), sum(not x['equal'] for x in key.values())))
print()
print('| case | p | beta | j | class | truth | ORDINARY | PENTOME | ChatGPT |')
print('|---|---|---|---|---|---|---|---|---|')
for c in cases:
    p, b, j = c['p'], c['beta'], c['j']; cid = c['id']
    cls = []
    if (b - 2) % p == 0: cls.append('parabolic v(b-2)=%d' % v(p, b - 2))
    if (b + 2) % p == 0: cls.append('ramified v(b+2)=%d' % v(p, b + 2))
    if (b + 1) % p == 0: cls.append('order-3 v(b+1)=%d%s' % (v(p, b + 1), ' BOUNDARY j=v' if j == v(p, b + 1) else ''))
    if not cls:
        N, w = inv(p, b); cls.append('generic N=%s w=%s%s' % (N, w if w < 10 else 'exact', ' BOUNDARY 2j=w' if w == 2 * j else ''))
    t = key[cid]; truth = 'eq' if t['equal'] else 'diff@%d' % t['first_depth']
    def show(x):
        s = 'eq' if x['equal'] else 'diff@%s' % x['first_depth']
        ok = (x['equal'] == t['equal']) and (t['equal'] or x['first_depth'] == t['first_depth'])
        return '%s (%.2f)%s' % (s, x['confidence'], '' if ok else ' **MISS**')
    print('| %s | %d | %d | %d | %s | %s | %s | %s | %s |' % (cid, p, b, j, '; '.join(cls), truth, show(arms['ordinary'][cid]), show(arms['pentome'][cid]), show(arms['chatgpt'][cid])))
