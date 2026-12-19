#!/usr/bin/env python3
"""CB-749: the global mixed-order optimum left open by Geometry XVII, solved exactly.

Geometry-first preflight (the amendment's seven declarations):
  target      decide S = {0,5,8,12,18} (anchor, Yang, 4D, Antipode, Yin) against every five-set
              that is not a translate of S (oriented authentication; translates are the same shape)
  representation  translation-invariant channels: R(t), t = 1..12, and triangle counts C(t,u)
  admissible maps translations of Z/24 (the channels are invariant under them)
  invariant   the channel signature of S
  access      any subset of the distinct channel functions, each read once
  cost        the number of channels read
  fault model one arbitrary error in one scalar channel -> required distance >= 3

Pool: C(t,u) and C(-t,u-t) are the same function (the triangle {0,t,u} seen from another vertex),
so the 253 offset pairs collapse to 85 distinct functions; with the 12 R(t) the pool has 97.
The ILP minimizes the number of channels subject to |Q & D(B)| >= 3 for every rival mask D(B).
Needs: pip install highspy (HiGHS). Run: python3 claude_cb749_global_optimum.py
"""
from itertools import combinations
import sys
import time
import numpy as np
import highspy

N = 24
S = (0, 5, 8, 12, 18)
ALL = list(combinations(range(N), 5))
TR = {tuple(sorted((x + k) % N for x in S)) for k in range(N)}

# indicator matrix of all five-sets, and the channel value vectors
ind = np.zeros((len(ALL), N), dtype=np.int8)
for i, s in enumerate(ALL):
    ind[i, list(s)] = 1


def shift(k):
    return np.roll(ind, -k, axis=1)  # column x holds 1_s(x+k)


chans, names, seen = [], [], {}
for t in range(1, 13):
    v = (ind * shift(t)).sum(1)
    chans.append(v); names.append("R%d" % t)
for t, u in combinations(range(1, N), 2):
    v = (ind * shift(t) * shift(u)).sum(1)
    key = v.tobytes()
    if key in seen:
        continue
    seen[key] = (t, u)
    chans.append(v); names.append("C%d,%d" % (t, u))
V = np.stack(chans, 1)
print("distinct channel functions:", V.shape[1], "(12 pair +", V.shape[1] - 12, "triangle)")

si = ALL.index(S)
rival = np.array([s not in TR for s in ALL])
D = (V[rival] != V[si])                      # mismatch masks
masks = np.unique(np.packbits(D, axis=1), axis=0)
M = np.unpackbits(masks, axis=1)[:, :V.shape[1]].astype(bool)
# drop masks that strictly contain another (their constraints are implied)
order = np.argsort(M.sum(1))
keep = []
for i in order:
    if not any((M[j] & M[i]).sum() == M[j].sum() for j in keep):
        keep.append(i)
Mm = M[keep]
print("rival masks:", len(M), "inclusion-minimal:", len(Mm))

h = highspy.Highs()
h.setOptionValue("output_flag", False)
n = V.shape[1]
inf = highspy.kHighsInf
for j in range(n):
    h.addVar(0, 1)
    h.changeColCost(j, 1)
h.changeColsIntegrality(n, np.arange(n, dtype=np.int32), np.array([highspy.HighsVarType.kInteger] * n))
for row in Mm:
    idx = np.nonzero(row)[0].astype(np.int32)
    h.addRow(3, inf, len(idx), idx, np.ones(len(idx)))
t0 = time.time()
h.run()
sol = np.array(h.getSolution().col_value) > 0.5
opt = int(sol.sum())
chosen = [names[j] for j in range(n) if sol[j]]
print("optimum channels:", opt, chosen, "(%.2fs)" % (time.time() - t0))

# certify the solution directly against every rival
dist = (V[rival][:, sol] != V[si][sol]).sum(1)
print("min distance over all", int(rival.sum()), "rivals:", int(dist.min()))
# certify optimality by proving opt-1 infeasible
h.addRow(-inf, opt - 1, n, np.arange(n, dtype=np.int32), np.ones(n))
h.run()
status = h.modelStatusToString(h.getModelStatus())
print("with at most", opt - 1, "channels:", status)
ok = dist.min() >= 3 and status == "Infeasible"
print("RESULT", "PASS" if ok else "FAIL", "global optimum =", opt, "versus 10 in the fixed 15-channel pool")
sys.exit(0 if ok else 1)
