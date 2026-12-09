"""CB-241: independent Python reader and amortized fixed-scope research session."""
import hashlib
import itertools
import json
import sys
from copy import deepcopy

VERSION = "omega42.osm.min-sum/1"
MAX = 2**53 - 1

def require(ok, message):
    if not ok:
        raise ValueError(message)

def canonical(x):
    # Restricted mathematical payload: integer numbers, ASCII keys, lists.
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")

def digest(x):
    return hashlib.sha256(canonical(x)).hexdigest()

def load(path):
    def pairs(items):
        d = {}
        for k, v in items:
            require(k not in d, "duplicate key")
            d[k] = v
        return d
    with open(path, "rb") as f:
        raw = f.read(8_000_001)
    require(len(raw) <= 8_000_000, "file budget")
    return json.loads(raw, object_pairs_hook=pairs)

def compile_model(m):
    require(type(m) is dict and set(m) == {"n", "order", "factors"}, "model schema")
    n, order, fs = m["n"], m["order"], m["factors"]
    require(type(n) is int and 1 <= n <= 128 and type(order) is list
            and all(type(x) is int for x in order) and sorted(order) == list(range(n)), "order")
    require(type(fs) is list and len(fs) <= 1024, "factor count")
    scopes, values = [], []
    for f in fs:
        require(type(f) is dict and set(f) == {"scope", "values"}, "factor schema")
        s, v = f["scope"], f["values"]
        require(type(s) is list and len(s) <= 8 and all(type(x) is int and 0 <= x < n for x in s)
                and len(set(s)) == len(s), "scope")
        require(type(v) is list and len(v) == 3**len(s)
                and all(type(x) is int and abs(x) <= MAX for x in v), "values")
        scopes.append(tuple(s))
        values.append(v[:])
    require(sum(max(map(abs, v)) for v in values) <= MAX, "overflow bound")
    rank = {x: k for k, x in enumerate(order)}
    owners = [min(map(rank.get, s)) if s else -1 for s in scopes]
    F = len(fs)
    inputs = [[] for _ in order]
    roots, schedule = [], []
    for i, k in enumerate(owners):
        if k >= 0:
            inputs[k].append(i)
        else:
            roots.append(i)
    for k, x in enumerate(order):
        ids = inputs[k]
        s = tuple(sorted(set().union(*(set(scopes[i]) for i in ids)) - {x}))
        require(len(s) <= 8, "width budget")
        p = min(map(rank.get, s)) if s else -1
        scopes.append(s)
        schedule.append((x, tuple(ids), s, p))
        if p < 0:
            roots.append(F+k)
        else:
            inputs[p].append(F+k)
    return scopes, values, owners, schedule, roots

def idx(scope, state):
    return sum(state[x]*3**j for j, x in enumerate(scope))

def evaluate(x, ids, scope, scopes, values):
    out, args = [], []
    for z in range(3**len(scope)):
        state = {v: z//3**j % 3 for j, v in enumerate(scope)}
        costs = []
        for a in range(3):
            state[x] = a
            costs.append(sum(values[i][idx(scopes[i], state)] for i in ids))
        v, a = min((v, a) for a, v in enumerate(costs))
        out.append(v)
        args.append(a)
    return {"values": out, "args": args}, 3*len(out)

def finish(m, compiled, tables, values):
    scopes, _, _, schedule, roots = compiled
    a = [0]*m["n"]
    for k in reversed(range(m["n"])):
        x, _, s, _ = schedule[k]
        a[x] = tables[k]["args"][idx(s, a)]
    e = sum(values[i][0] for i in roots)
    require(e == sum(f["values"][idx(f["scope"], a)] for f in m["factors"]), "witness energy")
    return e, a

def verify(packet, expected):
    require(type(packet) is dict and packet.get("schema") == VERSION, "version")
    require(set(packet) <= {"schema","model","tables","energy","witness","work","importValidationWork"}, "packet keys")
    require(canonical(packet.get("model")) == canonical(expected), "expected model")
    c = compile_model(expected)
    scopes, values, _, schedule, _ = c
    tables = packet.get("tables")
    require(type(tables) is list and len(tables) == expected["n"], "table count")
    work = 0
    for k, (x, ids, s, _) in enumerate(schedule):
        t, w = evaluate(x, ids, s, scopes, values)
        require(canonical(tables[k]) == canonical(t), "invalid table")
        values.append(t["values"])
        work += w
    e, a = finish(expected, c, tables, values)
    require(type(packet.get("energy")) is int and packet["energy"] == e
            and canonical(packet.get("witness")) == canonical(a), "invalid result")
    return work

def fresh(m):
    c = compile_model(m)
    scopes, values, _, schedule, _ = c
    tables, work = [], 0
    for x, ids, s, _ in schedule:
        t, w = evaluate(x, ids, s, scopes, values)
        tables.append(t)
        values.append(t["values"])
        work += w
    e, a = finish(m, c, tables, values)
    return {"schema": VERSION, "model": deepcopy(m), "tables": tables, "energy": e, "witness": a, "work": work}

class Session:
    def __init__(self, packet, expected):
        self.import_work = verify(packet, expected)
        self._p = deepcopy(packet)
    def export(self):
        return deepcopy(self._p)
    def update(self, changes):
        p = self.export()
        m = p["model"]
        seen = set()
        for i, v in changes:
            require(type(i) is int and 0 <= i < len(m["factors"]) and i not in seen, "update id")
            seen.add(i)
            m["factors"][i]["values"] = deepcopy(v)
        c = compile_model(m)
        scopes, values, owners, schedule, _ = c
        F = len(values)
        values.extend(t["values"] for t in p["tables"])
        dirty = {owners[i] for i in seen if owners[i] >= 0
                 and m["factors"][i]["values"] != self._p["model"]["factors"][i]["values"]}
        work = 0
        for k, (x, ids, s, parent) in enumerate(schedule):
            if k not in dirty:
                continue
            t, w = evaluate(x, ids, s, scopes, values)
            if parent >= 0 and t["values"] != values[F+k]:
                dirty.add(parent)
            values[F+k] = t["values"]
            p["tables"][k] = t
            work += w
        p["energy"], p["witness"] = finish(m, c, p["tables"], values)
        p["work"] = work
        self._p = p
        return work

def test(packet, expected):
    import random
    initial = verify(packet, expected)
    s = Session(packet, expected)
    rng = random.Random(42)
    inc = full = 0
    milestones = []
    for j in range(24):
        m = s.export()["model"]
        i = rng.randrange(len(m["factors"]))
        v = m["factors"][i]["values"][:]
        v[rng.randrange(len(v))] += 1
        inc += s.update([(i,v)])
        p = s.export()
        q = fresh(p["model"])
        full += q["work"]
        require((p["energy"],p["witness"],p["tables"]) == (q["energy"],q["witness"],q["tables"]), "fresh")
        brute = min(sum(f["values"][idx(f["scope"], a)] for f in p["model"]["factors"])
                    for a in itertools.product(range(3), repeat=m["n"]))
        require(brute == p["energy"], "brute")
        milestones.append([j+1, initial+inc, full])
    before = digest(s.export())
    try:
        s.update([(0,[0]),(0,[1])])
    except ValueError:
        pass
    else:
        raise ValueError("transaction not rejected")
    require(digest(s.export()) == before, "transaction mutation")
    require(s.update([(0,s.export()["model"]["factors"][0]["values"])]) == 0, "no-op")
    require(digest({"b":1,"a":2}) == digest({"a":2,"b":1}), "canonical keys")
    return {"import":initial,"incremental":inc,"fresh":full,"milestones":milestones,
            "first_break_even":next((j for j,a,b in milestones if a<b),None),
            "model_sha256":digest(expected),"packet_sha256":digest(packet)}

if __name__ == "__main__":
    require(len(sys.argv) == 3, "usage: reader.py PACKET EXPECTED_MODEL")
    p, m = load(sys.argv[1]), load(sys.argv[2])
    print(json.dumps(test(p,m), sort_keys=True))
