"""Batch 07 independent checks of administrative counts (CB587, CB588, CB592, CB593,
CB594, CB595, CB633). Reads git blobs/commits read-only; standard library only.
Run from the repository root: python3 -I records/cobuilder/cb938/batch_07/b07_admin_records_check.py
"""
import json, re, subprocess, collections, html.parser

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, check=True).stdout

def blob_json(b):
    return json.loads(git("cat-file", "-p", b))

def u16(s):
    return len(s.encode("utf-16-le")) // 2

out = {}

# CB587: ledger entry counts at three blobs
for name, b, stated in [("main", "e70bb8173be597926f27fa6fd9241fb73adc6274", 167),
                        ("legacy", "d268157e9f813d29baa1675c7045c848fa4de9f8", 68),
                        ("active", "bfcb20d0ec7bc5cdd45246f911d24c6f30722d14", 574)]:
    out[f"CB587 {name} ledger entries"] = (stated, len(blob_json(b)["items"]))

# CB588: active ledger 587 entries and status census
L = blob_json("d1b42522ef5af919f639891cdd06765d05179438")["items"]
c = collections.Counter(x["status"] for x in L)
main6 = ["PROPOSED", "RATIFIED", "DONE", "AGREED", "INTEGRATED", "VERIFIED"]
out["CB588 ledger entries"] = (587, len(L))
out["CB588 status census"] = ("PROPOSED337 RATIFIED90 DONE65 AGREED45 INTEGRATED22 VERIFIED20 other8",
                              " ".join(f"{k}{c[k]}" for k in main6) + f" other{sum(v for k, v in c.items() if k not in main6)}")
H = git("cat-file", "-p", "53047f09d729d4aff69491915be0acfe61967cf2").decode("utf-8")
out["CB588 handover characters (code points / UTF-16)"] = (235376, f"{len(H)} / {u16(H)}")
out["CB588 handover headings (lines starting #)"] = (219, sum(1 for l in H.split("\n") if l.startswith("#")))
R = json.load(open("records/cobuilder/verification/recovery-index-cb588.json"))
ids = [e["id"] for band in R["queue"] for e in band["entries"]]
out["CB588 recovery index sources / ledger IDs"] = ("17 / 587", f"{len(R['sources'])} / {len(set(ids))} (rows {len(ids)}; same as ledger IDs: {set(ids) == set(x['id'] for x in L)})")

# CB592: homepage id multiset and section order at commit b39c229
class IdP(html.parser.HTMLParser):
    def __init__(s):
        super().__init__(); s.ids = []; s.sec = []; s.tags = collections.Counter(); s.href = 0
    def handle_starttag(s, t, a):
        a = dict(a); s.tags[t] += 1
        if "id" in a: s.ids.append(a["id"])
        if t == "section" and "id" in a: s.sec.append(a["id"])
        if "href" in a: s.href += 1
def parse(txt):
    p = IdP(); p.feed(txt); return p
new = parse(git("show", "b39c229:site/pages/index.html").decode())
old = parse(git("show", "b39c229~1:site/pages/index.html").decode())
cn, co = collections.Counter(new.ids), collections.Counter(old.ids)
out["CB592 id occurrences old/new"] = ("66 / 67 (added practical-utility)", f"{sum(co.values())} / {sum(cn.values())}, added {dict(cn - co)}, removed {dict(co - cn)}")
out["CB592 first seven section ids"] = ("research-start, practical-utility, welcome, paper-journey, common-architecture, operational-thought-experiment, origin-story",
                                       ", ".join(new.sec[:7]))
out["CB592 duplicate ids retained"] = ("duplicate welcome", {k: v for k, v in cn.items() if v > 1})

# CB593: reference closure census recomputed from the per-paper rows (own DFS)
C = json.load(open("records/cobuilder/verification/paper-reference-census-cb593.json"))
rows = {r["id"]: r for r in C["rows"]}
blob_ok = all(u16(git("cat-file", "-p", r["blob"]).decode("utf-8")) == r["chars"] for r in C["rows"])
def closure(p):
    seen, st = set(), [p]
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st.extend(rows[x]["refs"])
    return seen
tot = sum(r["chars"] for r in rows.values())
edges = sum(len(set(r["refs"])) for r in rows.values())
agg = sum(sum(rows[y]["chars"] for y in closure(p)) for p in rows)
out["CB593 papers / total UTF-16 units (blob lengths match rows)"] = ("17 / 149535", f"{len(rows)} / {tot} ({blob_ok})")
out["CB593 directed reference edges"] = (37, edges)
out["CB593 aggregate closure vs full corpus"] = ("843896 vs 2542095, 66.8031%", f"{agg} vs {tot*len(rows)}, {100*(1-agg/(tot*len(rows))):.4f}%")
for p, st in [("P0009", "7/50514"), ("P0016", "11/108477"), ("P0017", "12/121703")]:
    cl = closure(p); out[f"CB593 closure {p}"] = (st, f"{len(cl)}/{sum(rows[y]['chars'] for y in cl)}")
mut = [(a, b) for a in rows for b in rows[a]["refs"] if a in rows[b]["refs"] and a < b]
out["CB593 mutual cycles"] = ("P0010/P0011", mut)

# CB594: deferred candidates against ledger blob
D = json.load(open("records/cobuilder/verification/deferred-topic-candidates-cb594.json"))
L4 = blob_json(D["ledger_blob"])["items"]
pat = re.compile(r"defer|pending|open research|outstanding|unresolved|next priority", re.I)
hits = [x["id"] for x in L4 if pat.search((x.get("claim") or "") + " " + (x.get("note") or ""))]
out["CB594 ledger entries / candidates"] = ("593 / 232", f"{len(L4)} / rows {len(D['rows'])}; own regex on the ledger text and note fields {len(hits)}; row IDs equal own hits: {set(hits) == set(r['id'] for r in D['rows'])}")

# CB595: register counts
P = json.load(open("records/cobuilder/verification/repository-priority-register-cb595.json"))
ag = collections.Counter(x["recorded_status"] for x in P["agenda"])
out["CB595 open/agenda/avenues/held"] = ("33/44/29/2", f"{len(P['open'])}/{len(P['agenda'])}/{len(P['avenues'])}/{len(P['held'])}")
out["CB595 agenda statuses"] = ("22 OPEN,7 STARTED,4 READY,10 HELD,1 DONE", dict(ag))
out["CB595 avenue ids sequential 1..29"] = ("1-29", [a.get("id", a.get("rank")) for a in P["avenues"]][:3] + ["..."])

# CB633: main tree 0dac795e site source checks
T = "0dac795e"
idx = git("show", f"{T}:site/pages/index.html").decode()
pi = parse(idx)
out["CB633 index chars / section / h1-h3 / href"] = ("75864 / 37 / 44 / 170",
    f"{len(idx)} (UTF-16 {u16(idx)}) / {pi.tags['section']} / {pi.tags['h1']+pi.tags['h2']+pi.tags['h3']} / {idx.count('href=')}")
sub = git("show", f"{T}:site/pages/submit.html").decode().split("\n")
out["CB633 submit.html line 121 sends title query"] = ("first 80 chars of question in title parameter", sub[120].strip()[:200])
dups = {}
for pg in ["index", "tome", "submit", "community", "research-center", "evaluate", "learn", "for-ai", "faq"]:
    p = parse(git("show", f"{T}:site/pages/{pg}.html").decode())
    d = [k for k, v in collections.Counter(p.ids).items() if v > 1]
    if d: dups[pg] = d
out["CB633 duplicate ids in nine pages"] = (0, dups)

for k, v in out.items():
    print(f"{k}\n   stated: {v[0]}\n   recomputed: {v[1]}")
