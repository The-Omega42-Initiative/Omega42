"""discriminate.py -- ΩFRONTIER IV follow-up: generalization of the two arms' stated criteria (generic class p >= 5,
beta not = 2, -2, -1 mod p) on fresh parameters chosen where the rules DISAGREE, plus controls where they agree.
ORDINARY (REPORT.md R3): differs iff t = 2j + v(2 beta + 1) < m, first at depth t + 1; t = m 'residue-dependent' (abstains).
PENTOME (REPORT.md Theorem 1, twist regime): differs iff 2j <= w (N >= 4), first at depth 2j + 1; N = 4 and 2j = w: differs iff p = 1 mod 4.
m and w are both v_p(A^N - I), N = ord(A mod p). Predictions are written and hashed before any census is run."""
import json, hashlib, subprocess, sys
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
def inv(p, beta, M=8):
    q = p ** M; A = [[0, 1], [q - 1, beta % q]]; P = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 5):
        P = mm(P, A, q)
        if all((P[i][j] - (i == j)) % p == 0 for i in range(2) for j in range(2)):
            D = [(P[i][j] - (i == j)) % q for i in range(2) for j in range(2)]
            return n, min(next(t for t in range(M) if x % p ** (t + 1)) if x else M for x in D)
def v(p, n):
    n = abs(n)
    if n == 0: return 99
    r = 0
    while n % p == 0: n //= p; r += 1
    return r
def ordinary(p, b, j, N, w):
    t = 2 * j + v(p, 2 * b + 1)
    if t < w: return ('DIFFERS', t + 1)
    if t == w: return ('ABSTAIN', None)
    return ('EQUAL', None)
def pentome(p, b, j, N, w):
    if N in (1, 3): return ('ABSTAIN', None)
    if 2 * j < w or (2 * j == w and (N != 4 or p % 4 == 1)): return ('DIFFERS', 2 * j + 1)
    return ('EQUAL', None)
depth = {5: 5, 7: 4, 11: 4, 13: 3}
if sys.argv[1:] == ['register']:
    cases = []
    for p in (5, 7, 11, 13):
        dis, agr = [], []
        for b in range(1, p ** 3):
            if b % p in (2, p - 2, p - 1): continue
            N, w = inv(p, b)
            if w < 2: continue
            for j in (1, 2):
                o, pt = ordinary(p, b, j, N, w), pentome(p, b, j, N, w)
                need = max(x[1] or 0 for x in (o, pt))
                if need > depth[p] or j >= depth[p]: continue
                row = dict(p=p, beta=b, j=j, N=N, w=w, v2b1=v(p, 2 * b + 1), ordinary=o, pentome=pt, K=depth[p])
                (dis if o[0] != pt[0] and 'ABSTAIN' not in (o[0], pt[0]) else agr).append(row)
        cases += dis[:8] + agr[:3]
    json.dump(cases, open('discriminate_cases.json', 'w'), indent=0)
    print(len(cases), 'registered;', sum(c['ordinary'][0] != c['pentome'][0] for c in cases), 'disagreements')
    print('SHA-256', hashlib.sha256(open('discriminate_cases.json', 'rb').read()).hexdigest())
else:
    cases = json.load(open('discriminate_cases.json'))
    def census(p, k, b, c):
        out = subprocess.run(['./census_symp', str(p), str(k), str(b), str(c)], capture_output=True, text=True).stdout.split('\n')
        return {int(a): int(x) for a, x in (l.split() for l in out[1:] if l.strip())}
    score = {'ordinary': [0, 0, 0], 'pentome': [0, 0, 0]}   # hits, misses, abstains
    for c in cases:
        p, b, j, K = c['p'], c['beta'], c['j'], c['K']
        fd = next((k for k in range(j + 1, K + 1) if census(p, k, b, p ** j) != census(p, k, b, 0)), None)
        truth = ('DIFFERS', fd) if fd else ('EQUAL', None)
        line = []
        for arm in ('ordinary', 'pentome'):
            pr = tuple(c[arm])
            if pr[0] == 'ABSTAIN': score[arm][2] += 1; line.append('%s abstain' % arm); continue
            ok = pr[0] == truth[0] and (pr[0] == 'EQUAL' or pr[1] == truth[1])
            score[arm][0 if ok else 1] += 1; line.append('%s %s' % (arm, 'HIT' if ok else 'MISS'))
        print('p=%-2d beta=%-5d j=%d N=%-2d w=%d v(2b+1)=%d | truth %-17s | ordinary %-17s pentome %-17s | %s' % (p, b, j, c['N'], c['w'], c['v2b1'], truth, tuple(c['ordinary']), tuple(c['pentome']), ', '.join(line)), flush=True)
    for arm, (h, m_, a) in score.items(): print('%s: %d hits, %d misses, %d abstentions' % (arm, h, m_, a))
