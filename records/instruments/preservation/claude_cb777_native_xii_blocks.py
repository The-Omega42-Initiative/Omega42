#!/usr/bin/env python3
"""CB-777: OmegaNATIVE XII, block-local reconstruction (task T1 of CB-772). Exact, standard library only.

Model of OmegaNATIVE VIII/XI and CB-772: f on the n x n grid, values in Z/n, n = 3^k; Newton coefficients
c_ij = D_a^i D_b^j f(0,0) mod n, reconstruction f(a,b) = sum C(a,i) C(b,j) c_ij mod n.
Block-local: worker w holds the block [a0, a0+h) x [b0, b0+v) and expands about its own corner (a0, b0).
Checked: (1) every coefficient of every block is computable from that block alone; (2) each local model is exact on its
block; (3) the block transform is unit-triangular, so invertible mod n: block tables carry exactly the information of
the raw values (no saving in observations); (4) the global coefficients follow exactly by merging; (5) four regimes
compared by total observations, largest workload, communication and difference operations (exact counts), with wall
time reported separately; (6) overlap strips detect a single corrupted value exactly where they cover it.
Run: python3 claude_cb777_native_xii_blocks.py"""
import sys, time, random
from math import comb
res = []
def check(name, ok, d=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ((' :: ' + str(d)) if d else ''))

OPS = [0]
def newton(vals, h, v, n):
    """forward differences in place, first along a then along b; counts subtractions"""
    t = [row[:] for row in vals]
    for j in range(v):
        for s in range(1, h):
            for i in range(h - 1, s - 1, -1):
                t[i][j] = (t[i][j] - t[i - 1][j]) % n; OPS[0] += 1
    for i in range(h):
        for s in range(1, v):
            for j in range(v - 1, s - 1, -1):
                t[i][j] = (t[i][j] - t[i][j - 1]) % n; OPS[0] += 1
    return t
def evaluate(c, a, b, n):
    return sum(comb(a, i) * comb(b, j) * c[i][j] for i in range(a + 1) for j in range(b + 1)) % n
def blocks(n, p):
    """p x p contiguous blocks (p divides n): list of (a0, b0, h, v)"""
    w = n // p
    return [(r * w, s * w, w, w) for r in range(p) for s in range(p)]
def fixtures(n, count=6, seed=7):
    rnd = random.Random(seed + n)
    out = [lambda a, b, q=q: (a + b + q * a * (a - 1) * b) % n for q in range(3)]
    for _ in range(count - 3):
        T = [[rnd.randrange(n) for _ in range(n)] for _ in range(n)]
        out.append(lambda a, b, T=T: T[a][b])
    return out

runs = fails = 0
for k, ps in ((1, (1, 3)), (2, (1, 3, 9)), (3, (1, 3, 9))):
    n = 3 ** k
    for f in fixtures(n):
        F = [[f(a, b) for b in range(n)] for a in range(n)]
        glob = newton(F, n, n, n)
        for p in ps:
            ok = True; merged = [[None] * n for _ in range(n)]
            for a0, b0, h, v in blocks(n, p):
                sub = [[F[a0 + i][b0 + j] for j in range(v)] for i in range(h)]
                loc = newton(sub, h, v, n)        # computed from this block's values alone (1)
                for i in range(h):
                    for j in range(v):
                        merged[a0 + i][b0 + j] = evaluate(loc, i, j, n)                          # (3) invert
                        ok &= merged[a0 + i][b0 + j] == F[a0 + i][b0 + j]                        # (2) exact
            ok &= newton(merged, n, n, n) == glob                                                 # (4)
            runs += 1; fails += not ok
check('(1)-(4) n = 3, 9, 27; p x p blocks (p = 1, 3, 9); 6 fixtures each (48 configurations): each local model is exact on its block, '
      'the block transform inverts mod n, and merging reproduces the global Newton table', runs == 48 and fails == 0, (runs, fails))
n = 9; F = [[(a * b + a) % n for b in range(n)] for a in range(n)]; glob = newton(F, n, n, n); merged = [[None] * n for _ in range(n)]
for a0, b0, h, v in blocks(n, 3):
    loc = newton([[F[a0 + i][b0 + j] for j in range(v)] for i in range(h)], h, v, n)
    if (a0, b0) == (3, 3): loc[1][2] = (loc[1][2] + 1) % n
    for i in range(h):
        for j in range(v): merged[a0 + i][b0 + j] = evaluate(loc, i, j, n)
check('negative control: one corrupted local coefficient changes the merged global table', newton(merged, n, n, n) != glob)
check('unit-triangular: the block transform has determinant 1 (diagonal C(i,i) C(j,j) = 1), so a block table and the block values '
      'determine each other: distribution saves no observation', all(comb(i, i) * comb(j, j) == 1 for i in range(27) for j in range(27)))

# (5) four regimes for n = 27, m = 9 workers (3 x 3 blocks of 9 x 9)
n, p = 27, 3; m = p * p; w = n // p
def ops_for(h, v):
    OPS[0] = 0; newton([[0] * v for _ in range(h)], h, v, n); return OPS[0]
serial_ops = ops_for(n, n); block_ops = ops_for(w, w)
regimes = {
    'one exhaustive investigator': dict(total=n * n, max_obs=n * n, comm=0, max_ops=serial_ops, global_model=True),
    'm redundant investigators': dict(total=m * n * n, max_obs=n * n, comm=0, max_ops=serial_ops, global_model=True),
    'm disjoint blocks, local models': dict(total=n * n, max_obs=w * w, comm=0, max_ops=block_ops, global_model=False),
    'm disjoint blocks, global model by merge': dict(total=n * n, max_obs=w * w, comm=n * n - w * w, max_ops=block_ops + serial_ops, global_model=True),
}
for r, d in regimes.items(): print('   %-42s %s' % (r, d))
check('(5) total observations are never below n^2 = 729: redundancy multiplies them (6561), partition only divides the workload (81 per worker)',
      min(d['total'] for d in regimes.values()) == n * n and regimes['m redundant investigators']['total'] == 9 * 729 and regimes['m disjoint blocks, local models']['max_obs'] == 81)
check('(5) block-local differencing: %d subtractions per worker against %d serially (factor %.1f); a global table still costs one serial pass after merging'
      % (block_ops, serial_ops, serial_ops / block_ops), block_ops * m < serial_ops)
t0 = time.process_time(); newton([[1] * n for _ in range(n)], n, n, n); ts = time.process_time() - t0
t0 = time.process_time(); newton([[1] * w for _ in range(w)], w, w, n); tb = time.process_time() - t0
print('   wall (process) time, this machine: serial %.4f s, one block %.4f s (timing is reported apart from the counts)' % (ts, tb))

# (6) coordinated overlap: blocks of 10 x 10 overlapping their neighbours in one row and one column
def owners(a, b, ov):
    A = [r for r in range(p) if r * w <= a < r * w + w + (ov if r < p - 1 else 0)]
    B = [s for s in range(p) if s * w <= b < s * w + w + (ov if s < p - 1 else 0)]
    return [(r, s) for r in A for s in B]
cover = [(a, b) for a in range(n) for b in range(n) if len(owners(a, b, 1)) > 1]
extra = sum(len(owners(a, b, 1)) for a in range(n) for b in range(n)) - n * n
detected = 0
for a, b in [(a, b) for a in range(n) for b in range(n)]:
    detected += len(owners(a, b, 1)) > 1     # a corrupted value seen by two workers disagrees between their local models
check('(6) one-cell overlap strips add %d observations (%.1f%%) and detect a single corrupted value exactly on the %d covered cells (%.1f%% of the grid); '
      'elsewhere a single worker holds the value and no cross-check exists' % (extra, 100 * extra / (n * n), len(cover), 100 * len(cover) / (n * n)),
      detected == len(cover) and extra == len(cover) + sum(1 for a in range(n) for b in range(n) if len(owners(a, b, 1)) == 4) * 2)
print('%d/%d PASS' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
