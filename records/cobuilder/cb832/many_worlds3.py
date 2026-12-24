#!/usr/bin/env python3
"""CB-832: what identifies triangle couplings (census mod 9): (1,1,2), (2,2,4), (1,1,5), (1,1,8), (1,2,2), (4,4,8)."""
import sys
src = open('many_worlds.py').read().split("graphs = {")[0]
exec(src)
T = {c: census(3, [(0, 1, c[0]), (1, 2, c[1]), (0, 2, c[2])], 9) for c in [(1, 1, 2), (2, 2, 4), (1, 1, 5), (1, 1, 8), (1, 2, 2), (4, 4, 8), (1, 1, 1), (1, 1, 4), (1, 1, 7)]}
keys = list(T)
for a in keys: print(a, 'orbits', sum(T[a].values()), 'same census as:', [b for b in keys if b != a and T[b] == T[a]])
