import sys, propagate as P
for k in map(int, sys.argv[1:]):
    lines = open('census%d.txt' % k).read().split('\n')
    ex = {int(a): int(b) for a, b in (l.split() for l in lines[1:] if l.strip())}
    pr = {L: n for L, n in P.census(k).items() if n}
    print('k=%d exhaustive orbits %d, instrument %d, full length distribution identical: %s' % (k, sum(ex.values()), sum(pr.values()), ex == pr))
