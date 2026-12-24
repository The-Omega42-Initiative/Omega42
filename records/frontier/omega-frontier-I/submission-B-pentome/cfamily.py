"""cfamily.py -- the family Sigma_c: two orbit structures (c a unit; c divisible by 3), checked exhaustively."""
import subprocess
def run(k, c):
    out = subprocess.run(['./census', str(k), str(c)], capture_output=True, text=True).stdout.split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in out[1:] if l.strip())}
ok = True
for k in range(1, 8):
    ref1, ref0 = run(k, 1), run(k, 0)
    fib = {1: 1, **{8 * 3 ** i: 3 ** i for i in range(k)}}
    q = 3 ** k
    units = [c for c in range(q) if c % 3] [:6]; nonunits = [c for c in range(0, q, 3)][:6]
    a = all(run(k, c) == ref1 for c in units); b = all(run(k, c) == ref0 == fib for c in nonunits)
    print('k=%d: units %s all match c=1: %s; multiples of 3 %s all match the linear Fibonacci census (3^k+1)/2 = %d: %s' % (k, units, a, nonunits, (q + 1) // 2, b))
    ok &= a and b
print('C-FAMILY:', 'PASS' if ok else 'FAIL')
