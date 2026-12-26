#!/usr/bin/env python3
"""gallery_check.py -- the Discovery Gallery (gallery.html, assets/gallery.json, assets/gallery.js; CB-906) agrees with its sources.
  - every exhibit names a headline discovery of assets/discoveries.json or a check of site/py/fibonacci_lineage.py;
  - an exhibit naming a headline discovery carries no title, statement or status of its own (the page reads them from the register);
  - a lineage exhibit has a status from the register's vocabulary, and its check passes;
  - every kind is one of the five declared kinds;
  - the observation experiment: nine answers to "is the first number odd?" leave exactly one starting state for each of the 81
    (the same arithmetic as gallery.js, recomputed here), and gallery.js under Node agrees when Node is present.
Standard library only."""
import json, os, re, subprocess, sys, shutil
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
g = json.load(open(os.path.join(R, 'site', 'assets', 'gallery.json'), encoding='utf-8'))
d = json.load(open(os.path.join(R, 'site', 'assets', 'discoveries.json'), encoding='utf-8'))
ids = {x['id'] for x in d['discoveries']}; vocab = set(d['status_vocabulary'])
lin = subprocess.run([sys.executable, os.path.join(R, 'site', 'py', 'fibonacci_lineage.py')], capture_output=True, text=True).stdout
passed = set(re.findall(r'^PASS (L\d+)', lin, re.M))
P = []
for e in g['exhibits']:
    r = e['ref']
    if r in ids:
        if any(k in e for k in ('title', 'statement', 'status')): P.append('%s repeats a field the register holds' % r)
    elif re.fullmatch(r'L\d+', r):
        if r not in passed: P.append('%s: lineage check missing or failing' % r)
        if e.get('status') not in vocab: P.append('%s: status %r not in the vocabulary' % (r, e.get('status')))
        if not e.get('title') or not e.get('statement'): P.append('%s: title or statement missing' % r)
    else: P.append('%s: unknown reference' % r)
    if e.get('kind') not in g['kinds']: P.append('%s: kind %r' % (r, e.get('kind')))
T = lambda s: (s[1], (s[0] + s[1]) % 9)
def answers(s, n):
    out, x = [], s
    for _ in range(n): out.append(int(x[0] in (1, 3, 5, 7))); x = T(x)
    return tuple(out)
words = {(a, b): answers((a, b), 9) for a in range(9) for b in range(9)}
if len(set(words.values())) != 81: P.append('nine answers do not identify every state')
if len({w[:8] for w in words.values()}) == 81: P.append('eight answers already identify every state (the page says nine is the fewest)')
node = shutil.which('node')
if node:
    js = "const g=require(%r);let ok=true;for(let a=0;a<9;a++)for(let b=0;b<9;b++){const w=g.answers([a,b],9);if(g.consistent(w).length!==1)ok=false;}console.log(ok?'NODE OK':'NODE FAIL')" % os.path.join(R, 'site', 'assets', 'gallery.js')
    out = subprocess.run([node, '-e', js], capture_output=True, text=True).stdout.strip()
    if out != 'NODE OK': P.append('gallery.js under Node: %r' % out)
print('DISCOVERY GALLERY: %d exhibits, %d from the headline register, %d from the lineage | %s' % (len(g['exhibits']), sum(e['ref'] in ids for e in g['exhibits']), sum(e['ref'] not in ids for e in g['exhibits']), 'PASS' if not P else 'FAIL'))
for p in P: print('  ' + p)
sys.exit(1 if P else 0)
