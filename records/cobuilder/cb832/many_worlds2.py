#!/usr/bin/env python3
"""CB-832: which coupling data matter on three worlds (census mod 9): path (1,1) vs (1,2); triangle (1,1,1), (2,2,2), (1,1,2), (1,2,2);
triangle with one weak edge (1,1,3) versus the path (1,1); and the primes each creates."""
import sys
sys.argv = ['x']
src = open('many_worlds.py').read().split("graphs = {")[0]
exec(src)
cases = {'path 1,1': [(0, 1, 1), (1, 2, 1)], 'path 1,2': [(0, 1, 1), (1, 2, 2)],
         'tri 1,1,1': [(0, 1, 1), (1, 2, 1), (0, 2, 1)], 'tri 2,2,2': [(0, 1, 2), (1, 2, 2), (0, 2, 2)],
         'tri 1,1,2': [(0, 1, 1), (1, 2, 1), (0, 2, 2)], 'tri 1,2,2': [(0, 1, 1), (1, 2, 2), (0, 2, 2)],
         'tri 1,1,3': [(0, 1, 1), (1, 2, 1), (0, 2, 3)], 'tri 1,1,6': [(0, 1, 1), (1, 2, 1), (0, 2, 6)]}
C = {}
for name, E in cases.items():
    C[name] = census(3, E, 9); print(name, 'orbits', sum(C[name].values()), 'primes', primes(C[name]), flush=True)
print('path 1,1 == path 1,2:', C['path 1,1'] == C['path 1,2'])
print('tri 1,1,1 == tri 2,2,2:', C['tri 1,1,1'] == C['tri 2,2,2'], '| tri 1,1,1 == tri 1,1,2:', C['tri 1,1,1'] == C['tri 1,1,2'], '| tri 1,1,2 == tri 1,2,2:', C['tri 1,1,2'] == C['tri 1,2,2'])
print('tri 1,1,3 == path 1,1:', C['tri 1,1,3'] == C['path 1,1'], '| tri 1,1,3 == tri 1,1,6:', C['tri 1,1,3'] == C['tri 1,1,6'])
