"""beta_shift.py -- does the census depend on beta only through beta mod p (or mod p^2)? Exhaustive test, c = 1."""
import subprocess
def census(p, k, beta):
    out = subprocess.run(['./census', str(p), str(k), str(beta), '1'], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
for p, K in ((3, 6), (5, 4), (7, 4), (11, 3)):
    for beta in range(p):
        res = []
        for k in range(2, K + 1):
            b0 = census(p, k, beta)
            res.append(''.join('=' if census(p, k, beta + m * p) == b0 else 'x' for m in range(1, p)))
        print('p=%-2d beta=%-2d  beta+m*p (m=1..p-1) same census as beta, depths 2..%d: %s' % (p, beta, K, ' '.join(res)))
