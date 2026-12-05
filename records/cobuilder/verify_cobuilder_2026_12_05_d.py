#!/usr/bin/env python3
"""CBX-1 check, 5 December 2026 (fourth set): ChatGPT's inquiry explorer census
(mailbox 7983683, proposal/living-theory-website 1f60f79), and two staged
OmegaQI experiments approved by the Originator (ESC): uniqueness controls and
gauge-quotient observability. Uses omega_qi.py (same folder). Standard library only.

Run: python3 records/cobuilder/verify_cobuilder_2026_12_05_d.py
"""
import os
import sys
from itertools import product
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from omega_qi import space, fib_step, partition, history_profile, observable, refines  # noqa: E402

R = []


def check(tag, cond, note=""):
    R.append((tag, bool(cond), note))


m, W, T = 9, space(9), fib_step(9)
N = lambda x: (x[0] * x[0] + x[0] * x[1] - x[1] * x[1]) % 9
readouts = {
    "coordinate": lambda x: x[0],
    "sum": lambda x: (x[0] + x[1]) % 9,
    "constant": lambda x: 0,
    "squared norm": lambda x: (N(x) ** 2) % 9,
    "first coordinate mod 7": lambda x: x[0] % 7,
}
expected = {
    "coordinate": [9, 81, 81, 81, 81],
    "sum": [9, 81, 81, 81, 81],
    "constant": [1, 1, 1, 1, 1],
    "squared norm": [4, 4, 4, 4, 4],
    "first coordinate mod 7": [7, 49, 73, 77, 81],
}
for name, Q in readouts.items():
    got = [len(partition(Q, W, n, T)) for n in (1, 2, 3, 4, 24)]
    check(f"C census {name}: distinct histories at n = 1,2,3,4,24 are {expected[name]}", got == expected[name], str(got))
counts, depth, final = history_profile(readouts["first coordinate mod 7"], W, T)
check("C mod-7 readout: 80 classes at n = 5, full reconstruction first at n = 6", (depth, final) == (6, 81) and counts == [7, 49, 73, 77, 80, 81], f"{counts}")

# Uniqueness controls: which invertible step maps make the first coordinate observable?
total = qualify = 0
for p, q, r, s in product(range(9), repeat=4):
    if gcd((p * s - q * r) % 9, 9) != 1:
        continue
    total += 1
    step = lambda x, p=p, q=q, r=r, s=s: ((p * x[0] + q * x[1]) % 9, (r * x[0] + s * x[1]) % 9)
    if observable(lambda x: x[0], W, step):
        qualify += 1
check("U invertible maps mod 9 under which the first coordinate is observable (any history length): 2916 of 3888",
      (total, qualify) == (3888, 2916), f"{qualify} of {total}")

# Gauge quotient: gauge x -> -x commutes with T. Quotient classes {x, -x}: 41.
gauge = [frozenset({x, ((-x[0]) % 9, (-x[1]) % 9)}) for x in W]
quot = list(set(gauge))
check("G quotient W/{+1,-1} has 41 classes", len(quot) == 41)
gi = {
    "a^2": lambda x: (x[0] * x[0]) % 9,
    "min(a, -a)": lambda x: min(x[0], (-x[0]) % 9),
    "squared norm": lambda x: (N(x) ** 2) % 9,
}
res = {}
for name, Q in gi.items():
    invariant = all(Q(x) == Q(((-x[0]) % 9, (-x[1]) % 9)) for x in W)
    c, d, f = history_profile(Q, W, T)
    res[name] = (invariant, d, f, observable(Q, W, T, target=quot))
check("G every listed readout is gauge invariant", all(v[0] for v in res.values()))
check("G no gauge-invariant readout separates more than the 41 quotient classes",
      all(v[2] <= 41 for v in res.values()))
check("G min(a, -a) reconstructs the quotient exactly (41 classes)", res["min(a, -a)"][2] == 41 and res["min(a, -a)"][3], str(res["min(a, -a)"]))
check("G a^2 stops at 37 classes and does not reconstruct the quotient", res["a^2"][1:] == (3, 37, False), str(res["a^2"]))
check("G squared norm does not (4 classes)", res["squared norm"][2] == 4 and not res["squared norm"][3])

if __name__ == "__main__":
    for tag, ok, note in R:
        print(("PASS " if ok else "FAIL ") + tag + (f"  [{note}]" if note else ""))
    print("gauge readouts (invariant, depth, classes, quotient observable):", res)
    p = sum(ok for _, ok, _ in R)
    print(f"{p}/{len(R)} PASS")
    sys.exit(0 if p == len(R) else 1)
