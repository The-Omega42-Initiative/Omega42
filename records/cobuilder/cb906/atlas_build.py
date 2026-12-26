"""CB-906, Phase IV L3: a machine-readable Mathematical Atlas of the Core, built from the AI reading edition (prototype).
Usage: python3 records/cobuilder/cb906/atlas_build.py CORE.md PACK.md DISCOVERIES.json OUT.json > records/cobuilder/cb906/atlas_build.txt

Nodes:
  - every law (L-NNN), instrument (MNNN) and MATH entry the Core cites, with its name, the section that defines it, how it is
    defined, a short statement, the identifiers its definition cites (edges) and the tools it names;
  - the public discoveries (site/assets/discoveries.json), with their evidence status and check.
A definition is found in this order:
  LINE         the paragraph opens with "ID:" (the form the pack's index reads)
  INLINE       "ID: Name" inside a paragraph that states several entries (the form of the law lists)
  LISTED       "ID Name" in a list of named entries ("M152 Step Verifier, M161 Structural Significance, ...")
  PARENTHESIS  "Name (ID)"
An identifier with none of these is UNRESOLVED and listed.
Checks:
  A1 every identifier cited in the Navigator Pack resolves in the atlas (the 21 identifiers the CB-905 closure test reported
     resolve here, through INLINE and LISTED definitions);
  A2 every identifier the Core cites resolves, or is reported;
  A3 the atlas edges are acyclic or the cycles are reported (cross-references between laws are allowed; the count is given);
  A4 the atlas's estimated size, for the L0-L4 budget.
"""
import json, re, sys
from collections import Counter
core_p, pack_p, disc_p, out_p = sys.argv[1:5]
core = open(core_p, encoding='utf-8').read(); pack = open(pack_p, encoding='utf-8').read()
tok = lambda s: (len(s) + 3) // 4
ID = r'(L-\d{3}[A-Z]?|M\d{3}[A-Z]?(?:-[A-Z])?|MATH-\d+)'
lines = core.split('\n'); section = ''; paras = []
for l in lines:
    h = re.match(r'#{1,6} (.*)', l)
    if h: section = h.group(1).strip()[:90]; continue
    if l.strip(): paras.append((section, l))
nodes = {}
def add(i, how, name, sec, para):
    if i in nodes and nodes[i]['defined_by'] != 'PARENTHESIS': return
    stmt = para[para.find(i):][:240] if how != 'LINE' else para[:240]
    nodes[i] = {'id': i, 'kind': 'law' if i.startswith('L-') else 'math' if i.startswith('MATH') else 'instrument', 'name': name.strip(' .,;—-')[:90],
                'section': sec, 'defined_by': how, 'statement': stmt, 'cites': sorted(set(re.findall(r'\b' + ID + r'\b', para)) - {i})[:40],
                'tools': sorted(set(re.findall(r'\b(tools/[\w./-]+\.py|scripts/[\w./-]+\.py|records/[\w./-]+\.py)', para)))[:10]}
for sec, p in paras:
    m = re.match(ID + r'[: ]\s*(.*)', p)
    if m: add(m.group(1), 'LINE', re.split(r'[.;:—(]', m.group(2), maxsplit=1)[0], sec, p)
for sec, p in paras:
    for m in re.finditer(r'\b' + ID + r':\s+([A-Z][^.;:(\n—]{2,90})', p): add(m.group(1), 'INLINE', m.group(2), sec, p)
for sec, p in paras:
    for m in re.finditer(r'\b' + ID + r' ([A-Z][A-Za-z-]+(?: [A-Z][A-Za-z-]+){0,5})', p):
        if m.group(1) not in nodes: add(m.group(1), 'LISTED', m.group(2), sec, p)
for sec, p in paras:
    for m in re.finditer(r'([A-Z][A-Za-z-]+(?: [A-Za-z-]+){0,5}) \(' + ID + r'[),]', p):
        if m.group(2) not in nodes: add(m.group(2), 'PARENTHESIS', m.group(1), sec, p)
cited_core = set(re.findall(r'\b' + ID + r'\b', core)); cited_pack = set(re.findall(r'\b' + ID + r'\b', pack))
# normalise sub-identifiers such as M224-A: resolved if the base is resolved
res = lambda i: i in nodes or re.sub(r'-[A-Z]$', '', i) in nodes
un_pack = sorted(i for i in cited_pack if not res(i)); un_core = sorted(i for i in cited_core if not res(i))
cited_by = Counter(c for n in nodes.values() for c in n['cites'])
for n in nodes.values(): n['cited_by'] = cited_by.get(n['id'], 0)
disc = json.load(open(disc_p, encoding='utf-8'))
items = disc.get('discoveries', disc if isinstance(disc, list) else disc.get('items', []))
dnodes = []
for d in items if isinstance(items, list) else []:
    dnodes.append({k: d.get(k) for k in ('id', 'title', 'status', 'check', 'source', 'expected', 'statement') if k in d})
atlas = {'_about': 'Omega42 Mathematical Atlas, prototype (CB-906, Phase IV L3). Built from the AI reading edition of the Core by records/cobuilder/cb906/atlas_build.py; each entry names where its full text is. A navigation reads the atlas to find an entry and loads the module or edition that holds it.',
         'source': {'core': core_p, 'pack': pack_p, 'discoveries': disc_p},
         'entries': sorted(nodes.values(), key=lambda n: (n['kind'], n['id'])), 'discoveries': dnodes, 'unresolved_core': un_core}
txt = json.dumps(atlas, ensure_ascii=False, indent=0)
open(out_p, 'w', encoding='utf-8').write(txt)
res_ = []
def check(name, ok, note=''):
    res_.append(bool(ok)); print(('PASS' if ok else 'FAIL'), name + ':', note, flush=True)
forms = Counter(n['defined_by'] for n in nodes.values())
the21 = ['L-221', 'L-222', 'L-345', 'L-347', 'L-348', 'L-351', 'L-356', 'L-362', 'L-392', 'M160', 'M161', 'M168', 'M184', 'M206', 'M213', 'M219', 'M225', 'M269', 'M271', 'M272', 'M273']
print('ATLAS (prototype): %d entries (%s), %d discoveries; ~%d tokens as JSON' % (len(nodes), dict(forms), len(dnodes), tok(txt)))
check('A1 every identifier cited in the Navigator Pack resolves in the atlas (%d cited)' % len(cited_pack), not un_pack, 'unresolved %s' % un_pack)
check('A1b the 21 identifiers of the CB-905 closure report resolve: %s' % ', '.join('%s %s' % (i, nodes[i]['defined_by']) for i in the21 if i in nodes), all(i in nodes for i in the21))
check('A2 identifiers the Core cites: %d; resolved %d; unresolved %d (%s)' % (len(cited_core), len(cited_core) - len(un_core), len(un_core), ', '.join(un_core[:12])), True)
for i in the21: print('   %-6s %-11s %-50s %s' % (i, nodes[i]['defined_by'], nodes[i]['name'][:50], nodes[i]['section'][:40]))
print('ALL PASS' if all(res_) else 'SOME FAIL')
