"""CB-938: triage of the ChatGPT investigations without a verdict, by content type.
Reuses the grouping of cb934/backlog_census.py. Types:
  COMPUTATIONAL  states finite counts or executed checks that can be recomputed
  ADMINISTRATIVE opening, closing, notice, index or coordination text only
  INTERPRETIVE   philosophy, programme or design text with no finite statement to recompute
Output: cb938/triage.json (each investigation with its files, date, type and the evidence words found)."""
import json, os, re, subprocess, collections, glob
src = open('records/cobuilder/cb934/backlog_census.py', encoding='utf-8').read()
pre = src.split("# A. ledger items")[0]
mid = src.split("# B. ChatGPT mailbox-2 records grouped into investigations and series")[1].split("B = collections.Counter()")[0]
exec(pre); exec(mid)
COMP = re.compile(r'(exhaustiv|enumerat|census|executed|exact js|actual js|python|sympy|numpy|\bjs\b|zero failures|zero discrepanc|\b\d{3,}\b.*(states|cases|checks|matrices|words|configurations|pairs|seeds|edges)|\bpass(ed)?\b|theorem|proof|lemma)', re.I)
ADMIN = re.compile(r'^(#\s*)?(opening|closure|closing|notice|index|acknowledg|consultation)\b', re.I)
rows = []
for k, v in inv.items():
    if any(x['derived'] for x in v): continue
    text = '\n'.join(open(x['file'], encoding='utf-8', errors='ignore').read() for x in v)
    body = text.strip()
    hits = sorted({m.group(0).lower()[:20] for m in COMP.finditer(text)})
    if all(ADMIN.match(open(x['file'], encoding='utf-8', errors='ignore').read().strip()) or len(open(x['file'], errors='ignore').read()) < 600 for x in v) and not re.search(r'\b\d{3,}\b', text):
        t = 'ADMINISTRATIVE'
    elif hits and re.search(r'\b\d+\b', text):
        t = 'COMPUTATIONAL'
    else:
        t = 'INTERPRETIVE'
    rows.append({'investigation': k, 'series': series(k), 'date': min(x['date'] for x in v), 'files': [x['file'] for x in v],
                 'commits': [x['commit'] for x in v], 'cited': any(x['cited'] for x in v), 'bytes': len(text), 'type': t, 'evidence': hits[:8]})
rows.sort(key=lambda r: (r['date'], r['investigation']))
json.dump(rows, open('records/cobuilder/cb938/triage.json', 'w'), indent=1, ensure_ascii=False)
c = collections.Counter(r['type'] for r in rows); print(len(rows), dict(c))
print('bytes by type', {t: sum(r['bytes'] for r in rows if r['type'] == t) for t in c})
print(collections.Counter((r['date'], r['type']) for r in rows if r['type'] == 'COMPUTATIONAL').most_common(30))
