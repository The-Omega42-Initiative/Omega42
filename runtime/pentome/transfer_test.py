"""transfer_test.py -- known cases and random agreement for transfer.py (CB-952). Standard library."""
import random, sys
from itertools import product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import transfer as T
n = 0
def need(ok, note):
    global n
    n += 1
    if not ok: raise SystemExit("FAIL " + note)
do = lambda **p: T.execute({"op": "transfer", "params": p})
S = list(product(range(9), repeat=2)); state = [9 * a + b for a, b in S]
need(do(kind="map", records=["%d,%d" % (a, (a + b) % 9) for a, b in S], facts=state)["verdict"] == "RECOVERABLE", "a and a+b recover all 81 states")
x = do(kind="map", records=[(a + b) % 9 for a, b in S], facts=[a for a, b in S]); i, j = x["conflict"]["states"]
need(x["verdict"] == "NOT RECOVERABLE" and sum(S[i]) % 9 == sum(S[j]) % 9 and S[i][0] != S[j][0], "the sum alone loses a, with a true conflict")
rng = random.Random(7)
for _ in range(400):
    k = rng.randint(1, 7); r = [rng.randrange(3) for _ in range(k)]; f = [rng.randrange(2) for _ in range(k)]
    need((do(kind="map", records=r, facts=f)["verdict"] == "RECOVERABLE") == any(all(d[a] == b for a, b in zip(r, f)) for d in product(range(2), repeat=3)), "agrees with a search over every decoder")
I, Z0, Z1 = [[1, 0], [0, 1]], [[1, 0], [0, 0]], [[0, 0], [0, 1]]
c = do(kind="channel", kraus=[I], P=Z0, Q=Z0); need(c["verdict"] == "ONE-WAY CERTAINTY" and c["probability_preserved_on_every_input"], "identity")
c = do(kind="channel", kraus=[[[1, 0], [0, 0]], [[0, 1], [0, 0]]], P=Z0, Q=Z0); need(c["verdict"] == "ONE-WAY CERTAINTY" and not c["probability_preserved_on_every_input"], "reset passes only the one-way test")
h = 2 ** -.5; b = [[h, 0, 0, h], [h, 0, 0, -h], [0, h, h, 0], [0, h, -h, 0]]; proj = lambda *v: [[sum(w[i] * w[j] for w in v) for j in range(4)] for i in range(4)]
bell = [proj(w) for w in b]; e = [[float(i == j) for j in range(4)] for i in range(4)]
c = do(kind="channel", kraus=bell, P=proj(e[0], e[3]), Q=proj(e[0], e[3])); need(c["verdict"] == "ONE-WAY CERTAINTY" and c["probability_preserved_on_every_input"], "a Bell readout keeps agreement")
c = do(kind="channel", kraus=bell, P=proj(e[0], e[1]), Q=proj(e[0], e[1])); need(c["verdict"] == "NOT TRANSFERRED", "a Bell readout loses one memory value")
for bad in (dict(kind="channel", kraus=[Z0], P=Z0, Q=Z0), dict(kind="channel", kraus=[I], P=[[1, 1], [0, 0]], Q=Z0), dict(kind="channel", kraus=[I], P=Z0, Q=[[1]]), dict(kind="map", records=[1], facts=[1, 2]),
            dict(kind="map", records=[], facts=[]), dict(kind="map", records=[True], facts=[1]), dict(kind="prose"), dict(kind="channel", kraus=[[[float("nan"), 0], [0, 1]]], P=Z0, Q=Z0)):
    need(do(**bad)["execution"] == "NOT COMPUTED", "refusal %r" % bad)
print("TRANSFER PASS %d checks" % n)
