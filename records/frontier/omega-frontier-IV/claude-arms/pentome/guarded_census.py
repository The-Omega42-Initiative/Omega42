"""guarded_census.py -- the ONLY entry point to census. Rule 1 guard (stricter than the rule):
refuses (p, c) with c = p^j equal to a listed (p, c) whenever beta == listed beta mod p^k at the requested depth k,
and whenever beta == listed beta mod p^K. Linear (c = 0) censuses are never orbit data of H_{beta,c} with c != 0,
but we also refuse the linear census at a guarded (p, beta mod p^k) to keep the audit trail simple."""
import json, subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = json.load(open(os.path.join(HERE, 'cases.json')))
def guarded(p, beta, k):
    for cs in CASES:
        if cs['p'] != p: continue
        if (beta - cs['beta']) % p**k == 0 or (beta - cs['beta']) % p**cs['K'] == 0:
            return True
    return False
def census(p, beta, c, k):
    if guarded(p, beta, k):
        raise SystemExit('REFUSED (Rule 1 guard): p=%d beta=%d k=%d' % (p, beta, k))
    m = p**k
    out = subprocess.run([os.path.join(HERE, 'census'), str(m), str(beta % m), str(c % m)], capture_output=True, text=True).stdout
    return {int(l.split()[0]): int(l.split()[1]) for l in out.split('\n') if l.strip()}
def first_diff(p, beta, j, K):
    """returns (first differing depth or None, details)"""
    for k in range(2, K+1):
        if k <= j: continue  # c = p^j == 0 mod p^k: identical maps
        N, L = census(p, beta, p**j, k), census(p, beta, 0, k)
        if N != L: return k, (N, L)
    return None, None
if __name__ == '__main__':
    p, beta, j, K = map(int, sys.argv[1:5])
    d, det = first_diff(p, beta, j, K)
    print(p, beta, j, K, 'EQUAL' if d is None else 'DIFFERS at %d' % d)
