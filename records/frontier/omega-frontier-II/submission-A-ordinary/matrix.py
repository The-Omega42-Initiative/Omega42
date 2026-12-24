"""matrix.py -- Challenge 1 classification matrix for the 20 systems (p in {3,5,7,11}, beta in 0..4, c = 1).
Columns: arithmetic invariants (deductive), exhaustive censuses (census20/), and the instrument's resonance verdict:
the family-free propagator (gcp.py, exact at every depth) is run to depth 12 with a cap; a bounded explicit set means
every depth is reachable deductively, a growing one flags a resonant family."""
import os, gcp
def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)
def ord_mod(trace, det, p):
    """smallest n with M^n = I for the companion matrix of x^2 - trace x + det over F_p (None if none <= 2p+2)"""
    M = [[0, (-det) % p], [1, trace % p]]; A = [[1, 0], [0, 1]]
    for n in range(1, 2 * p * p + 3):
        A = [[sum(A[i][l] * M[l][j] for l in range(2)) % p for j in range(2)] for i in range(2)]
        if A == [[1, 0], [0, 1]]: return n
    return None
def census_row(p, beta):
    out = []
    for k in range(1, 7):
        f = 'census20/p%d_b%d_k%d.txt' % (p, beta, k)
        if os.path.exists(f) and os.path.getsize(f): out.append(int(open(f).readline().split()[5]))
    return out
SPLIT = {1: 'split', -1: 'inert', 0: 'ramified'}
rows = []
print('| p | beta | p divides beta | beta^2+4 | fixed-point J order mod p (0,0) / (-beta,-beta) | 2-cycle trace 2-beta^2, J order mod p | exact 2-cycle resonance | orbit counts k=1.. | explicit set k=4, 6, Kmax (family-free; Kmax 12/10/8/6) | class |')
print('|---|---|---|---|---|---|---|---|---|---|')
for p in (3, 5, 7, 11):
    for beta in range(5):
        disc = SPLIT[legendre(beta * beta + 4, p)]
        o0 = ord_mod(beta, -1, p); o1 = ord_mod(-beta, -1, p)
        o2 = ord_mod(2 - beta * beta, 1, p)
        exact = {0: 'degenerate (2-cycle = fixed points)', 1: 'order 6 over Z (Sigma, twelve-family)', 2: '-I + nilpotent over Z (four-family)'}.get(beta, 'none (trace 2-beta^2 not in {-2,-1,0,1,2})' if beta >= 3 else '')
        if beta == 0: exact = 'beta = 0: 2-cycle collapses onto the fixed point (0,0), whose J = [[0,1],[1,0]] has J^2 = I over Z (period-2 resonance)'
        S = gcp.System(p, beta, 1); Kmax = {3: 12, 5: 10, 7: 8, 11: 6}[p]
        try:
            h = gcp.propagate(S, 2, Kmax, [], cap=(20000 if p < 11 else 2000)); sizes = [h[k][1] for k in (4, 6, Kmax)]
            cls = 'non-resonant: bounded explicit set' if sizes[-1] == sizes[-2] else 'growing explicit set'
        except gcp.CapExceeded as e:
            sizes = ['cap@%d' % e.args[0]]; cls = 'resonant (explicit set passes cap)'
        rows.append((p, beta, cls))
        print('| %d | %d | %s | %s | %s / %s | %d, %s | %s | %s | %s | %s |' % (p, beta, 'yes' if beta % p == 0 else 'no', disc, o0, o1,
              (2 - beta * beta) % p, o2, exact, ', '.join(map(str, census_row(p, beta))), sizes, cls))
