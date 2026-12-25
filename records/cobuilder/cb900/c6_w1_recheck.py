"""CB-900 C6: ChatGPT's point on CB-899 W1 (4ecb5724): a spread below one degree does not imply a unique rounded prediction.
Recompute the set of rounded predictions over the fibre."""
import math
from omegacompletion import Frame
PV, PE = 224.701, 365.256; S = 1 / (1 / PV - 1 / PE); step = (360 * S / PE) % 360
lon = [(k * step) % 360 for k in range(5)]
Hs = [round(x * 0.01, 2) for x in range(20000, 23000)]
F = Frame('Venus conjunctions', Hs, lambda h, i: round((i * h) % 360, 0), lambda h: round((3 * h) % 360, 0))
fib = F.fibre([(i, round(lon[i], 0)) for i in (0, 1, 2, 4)])
rounded = sorted({round((3 * h) % 360) for h in fib}); exact = sorted({(3 * h) % 360 for h in fib})
print('fibre %d hypotheses; predictions %.2f to %.2f deg; rounded predictions %s; true %.2f' % (len(fib), exact[0], exact[-1], rounded, lon[3]))
ok = len(rounded) >= 1 and exact[0] - 0.5 <= lon[3] <= exact[-1] + 0.5
print('PASS' if ok else 'FAIL', 'C6: CB-899 W1 outcome is %s' % ('unique to the nearest degree' if len(rounded) == 1 else 'an interval: %d rounded values' % len(rounded)))
