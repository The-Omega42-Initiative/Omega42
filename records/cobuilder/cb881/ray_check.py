"""CB-881: quick independent check of the six-ray law of the scheduled CB-881 (fb70efbf).
Normalized r = 4 world F(u, v) = (v, u + v - v^4), vacuum (0, 1); start (x, 1 + y) with y = t x.
Exponent of the escape time (threshold 0.1) between delta = 1e-3 and 1e-4:
incoming rays (x < 0, t = 0), (x > 0, t = 1/2) about 4/3; a generic direction with x < 0 (t = 0.3) about 1.
"""
import math
def esc(x0, y0, thr=0.1, steps=50_000_000):
    u, v = x0, 1 + y0
    for n in range(steps):
        u, v = v, u + v - v ** 4
        if n % 2 == 1 and max(abs(u), abs(v - 1)) > thr: return n + 1
def expo(sx, t):
    T = [esc(sx * d, sx * d * t) for d in (1e-3, 1e-4)]; return math.log(T[1] / T[0]) / math.log(10), T
out = {'in (x<0, t=0)': expo(-1, 0), 'in (x>0, t=1/2)': expo(1, 0.5), 'generic (x<0, t=0.3)': expo(-1, 0.3)}
for k, v in out.items(): print(k, 'exponent %.3f' % v[0], v[1])
ok = abs(out['in (x<0, t=0)'][0] - 4 / 3) < 0.06 and abs(out['in (x>0, t=1/2)'][0] - 4 / 3) < 0.06 and abs(out['generic (x<0, t=0.3)'][0] - 1) < 0.06
print('PASS' if ok else 'FAIL', 'six-ray law: incoming rays about 4/3, generic x < 0 about 1')
