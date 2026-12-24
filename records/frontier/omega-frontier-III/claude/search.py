"""search.py -- OmegaFRONTIER III, step 1: test the c-collapse conjecture census(F_{beta,c}) = census(F_{beta,0}) for
v(c) > v(beta), over many (p, beta), and record e0 = v(L^o - eps I), o = least e with L^e = eps I mod p (eps = +-1),
L = [[0,1],[1,beta]]: the arithmetic quantity the twist heuristic says controls the collapse."""
import subprocess, sys
def census(p, k, beta, c):
    out = subprocess.run(['./census', str(p), str(k), str(beta), str(c)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
def mm(A, B, q): return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % q for j in range(2)] for i in range(2)]
def e0(p, beta, M=8):
    q = p ** M; L = [[0, 1], [1, beta % q]]; P = [[1, 0], [0, 1]]
    for e in range(1, 4 * p * p):
        P = mm(P, L, q)
        for eps in (1, -1):
            D = [[(P[i][j] - eps * (i == j)) % q for j in range(2)] for i in range(2)]
            if all(x % p == 0 for r in D for x in r):
                v = min(next(t for t in range(M + 1) if x % p ** (t + 1)) if x else M for r in D for x in r)
                return e, eps, v
    return None
def v(p, n):
    if n == 0: return 99
    r = 0
    while n % p == 0: n //= p; r += 1
    return r
if __name__ == '__main__':
    fails = []
    for p, K, bmax in ((3, 5, 27), (5, 4, 25), (7, 3, 49), (11, 3, 30), (13, 2, 169)):
        for beta in range(1, bmax):
            s = v(p, beta)
            for j in range(s + 1, s + 3):
                c = p ** j
                for k in range(2, K + 1):
                    if j >= k: continue
                    if census(p, k, beta, c) != census(p, k, beta, 0):
                        fails.append((p, beta, j, k, e0(p, beta))); break
        print('p=%d done; failures so far %d' % (p, len(fails)), flush=True)
    for f in fails: print('COUNTEREXAMPLE p=%d beta=%d c=p^%d first differs at depth %d; (o, eps, e0) = %s' % f)
    
