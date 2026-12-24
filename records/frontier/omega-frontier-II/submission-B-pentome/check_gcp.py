import sys, os, gcp, resonance as R
def ex(tag, k):
    f = 'c%s%d.txt' % (tag, k)
    if not os.path.exists(f) or os.path.getsize(f) == 0: return None
    lines = open(f).read().split('\n')
    return {int(a): int(b) for a, b in (l.split() for l in lines[1:] if l.strip())}
cases = {'A': (gcp.System(3, 2, 1), [R.famA()], 2), 'B': (gcp.System(3, 3, 1), [], 2),
         'C': (gcp.System(5, 1, 1), [R.famC()], 2), 'D': (gcp.System(7, 1, 1), [R.famD()], 2)}
for tag in sys.argv[1:]:
    S, res, k0 = cases[tag]
    K = {'A': 9, 'B': 9, 'C': 6, 'D': 5}[tag]
    h = gcp.propagate(S, k0, K, res)
    for k in range(k0, K + 1):
        c, nexp = h[k]; c = {L: n for L, n in c.items() if n}
        e = ex(tag, k)
        print('%s k=%d orbits %d explicit %d  exhaustive %s  match %s' % (tag, k, sum(c.values()), nexp, sum(e.values()) if e else '-', (c == e) if e else '-'))
        if e and c != e:
            diff = {L: (c.get(L), e.get(L)) for L in set(c) | set(e) if c.get(L) != e.get(L)}
            print('    diff', dict(sorted(diff.items())[:12]))
