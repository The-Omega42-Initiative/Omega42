#!/usr/bin/env python3
"""register_consult.py -- consult every register before a result is called unregistered (CB-800).

Sources consulted, in order:
  MF     records/math/results.json (mathematical register; id, statement, derivation)
  CORE   docs/Omega42_Core_Specification_*.docx (paragraphs)
  COMP   docs/Omega42_Companion_Document_*.docx (paragraphs)
  LEX    records/lexicon/lexicon.json and records/glossary/glossary.json (entries)
  PAPER  docs/OMEGA42_MATHEMATICAL_PAPER.md and the drafts named in records/papers/register.json (paragraphs)
  ALIAS  records/omegaweb/identifier_aliases.json (authoritative and other uses of an identifier)

A result's fingerprint is its identifiers (UH-01, SME-01, MF-207, ...) and its distinctive numbers
(three or more digits after removing thousands separators, years 1900-2099 excluded).
Hit strengths, per source unit (one register entry or one paragraph):
  ID+NUM   an identifier and at least one distinctive number of the result occur together
  NUMERIC  at least two distinctive numbers of the result occur together
  ID-ONLY  an identifier occurs with none of the result's numbers (sense unconfirmed: the same identifier
           can carry a different sense in another record; see ALIAS)
  WEAK     the result has one distinctive number and it occurs (listed, never counted)
Verdicts:
  REGISTERED-CANDIDATE  some ID+NUM or NUMERIC hit in register text proper: a reviewer confirms the sense
                        before the result is treated as registered (inventory, not verification)
  ARCHIVED-ELSEWHERE    strong hits only inside records the Core or Companion embeds (L-493 self-containment):
                        another record states the result; an association, not a registration
Embedded copies of the result's own source record are excluded and listed as self_copies (CORE-EMBED and
COMP-EMBED units: one paragraph per embedded file, marked '# ===== path BEGIN =====').
  ID-ONLY               only ID-ONLY or WEAK hits
  UNREGISTERED          no hit in any source
The tool reports; it never changes the ledger or the itemization.

usage: register_consult.py consult "TEXT" | itemization FILE [--all] | selftest
"""
import glob, json, os, re, sys, zipfile

EMBED_RX = re.compile(r'# ===== (\S+) BEGIN =====')
ID_RX = re.compile(r'\b(?:MF|CB|UH|SME|NGC|UP|CCX|CPC|CPG|CA|L|M|R|O|CIG|CTA|MULTIVERSE|SL|OPI)-\d+[A-Z]?\b')
NUM_RX = re.compile(r'(?<![\w.])\d{1,3}(?:,\d{3})+(?![\w])|(?<![\w.,])\d{3,}(?![\w])')


def numbers(text):
    out = set()
    for m in NUM_RX.findall(ID_RX.sub(' ', text)):
        v = m.replace(',', '')
        if len(v) >= 3 and not (len(v) == 4 and 1900 <= int(v) <= 2099):
            out.add(v)
    return out


def identifiers(text):
    return set(ID_RX.findall(text))


def fingerprint(text, extra_ids=()):
    ids = identifiers(text) | {i for i in extra_ids if ID_RX.fullmatch(i)}
    return ids, numbers(text)


def _docx_paras(path):
    x = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    paras = (re.sub(r'<[^>]+>', '', p) for p in re.findall(r'<w:p[ >].*?</w:p>', x, re.S))
    return [p for p in paras if p.strip()]


def _md_paras(path):
    return [p for p in re.split(r'\n\s*\n', open(path, encoding='utf-8').read()) if p.strip()]


def load_sources(repo='.'):
    j = lambda *p: os.path.join(repo, *p)
    src = {}
    r = json.load(open(j('records', 'math', 'results.json'), encoding='utf-8'))['results']
    src['MF'] = [(x['id'], ' '.join(str(x.get(k, '')) for k in ('id', 'statement', 'derivation', 'check', 'domain'))) for x in r]
    for tag, pat in (('CORE', 'Omega42_Core_Specification_*.docx'), ('COMP', 'Omega42_Companion_Document_*.docx')):
        fs = sorted(glob.glob(j('docs', pat)))
        units, emb = [], []
        for f in fs:
            for i, p in enumerate(_docx_paras(f)):
                m = EMBED_RX.search(p)
                (emb if m else units).append(('%s para %d%s' % (os.path.basename(f), i + 1, (' embeds ' + m.group(1)) if m else ''), p))
        src[tag], src[tag + '-EMBED'] = units, emb
    lex = []
    le = json.load(open(j('records', 'lexicon', 'lexicon.json'), encoding='utf-8'))['entries']
    for i, e in enumerate(le if isinstance(le, list) else le.values()):
        lex.append(('lexicon entry %s' % (e.get('id') or e.get('term') or i) if isinstance(e, dict) else 'lexicon %d' % i,
                    json.dumps(e, ensure_ascii=False)))
    g = json.load(open(j('records', 'glossary', 'glossary.json'), encoding='utf-8'))
    for k in ('general', 'protocol'):
        v = g.get(k, [])
        for i, e in enumerate(v if isinstance(v, list) else v.items()):
            lex.append(('glossary %s %d' % (k, i), json.dumps(e, ensure_ascii=False)))
    src['LEX'] = lex
    pap = [('OMEGA42_MATHEMATICAL_PAPER.md para %d' % (i + 1), p) for i, p in enumerate(_md_paras(j('docs', 'OMEGA42_MATHEMATICAL_PAPER.md')))]
    for p in json.load(open(j('records', 'papers', 'register.json'), encoding='utf-8'))['papers']:
        f = j('records', 'papers', p['path']) if not os.path.exists(j(p['path'])) else j(p['path'])
        if os.path.exists(f):
            pap += [('%s para %d' % (p['id'], i + 1), t) for i, t in enumerate(_md_paras(f))]
    src['PAPER'] = pap
    al = json.load(open(j('records', 'omegaweb', 'identifier_aliases.json'), encoding='utf-8'))['items']
    src['ALIAS'] = [('alias %s' % a['identifier'], json.dumps(a, ensure_ascii=False)) for a in al]
    return src


def consult(text, sources, extra_ids=(), source_record=None):
    ids, nums = fingerprint(text, extra_ids)
    hits, self_copies = [], []
    own = os.path.basename(source_record) if source_record else None
    for tag, units in sources.items():
        for loc, body in units:
            if own and tag.endswith('-EMBED') and os.path.basename(loc.split(' embeds ')[-1]) == own:
                self_copies.append(loc)
                continue
            bi = {i for i in ids if re.search(r'\b%s\b' % re.escape(i), body)}
            bn = nums & numbers(body) if nums else set()
            if bi and bn:
                s = 'ID+NUM'
            elif len(bn) >= 2:
                s = 'NUMERIC'
            elif bi:
                s = 'ID-ONLY'
            elif bn and len(nums) == 1:
                s = 'WEAK'
            else:
                continue
            hits.append({'source': tag, 'unit': loc, 'strength': s, 'ids': sorted(bi), 'numbers': sorted(bn, key=int),
                         'excerpt': body[:240]})
    strong = [h for h in hits if h['strength'] in ('ID+NUM', 'NUMERIC')]
    native = [h for h in strong if not h['source'].endswith('-EMBED')]
    verdict = ('REGISTERED-CANDIDATE' if native else 'ARCHIVED-ELSEWHERE' if strong else
               'ID-ONLY' if hits else 'UNREGISTERED')
    order = {'ID+NUM': 0, 'NUMERIC': 1, 'ID-ONLY': 2, 'WEAK': 3}
    hits.sort(key=lambda h: (order[h['strength']], -len(h['numbers']), h['source']))
    hits.sort(key=lambda h: (order[h['strength']] > 1, h['source'].endswith('-EMBED'), order[h['strength']], -len(h['numbers'])))
    return {'verdict': verdict, 'ids': sorted(ids), 'numbers': sorted(nums, key=int), 'hits': hits, 'self_copies': self_copies}


def selftest():
    S = {'MF': [('MF-1', 'MF-1 six phases separate the 59,049 states of W_5')],
         'CORE': [('p1', 'the tower has 870 orbits mod 144 and 861 of length 24')],
         'LEX': [('l1', 'UH-01 digit sums')], 'COMP': [], 'PAPER': [], 'ALIAS': []}
    c = [
        ('thousands separator read as one number', numbers('59,049 states') == {'59049'}),
        ('years excluded', numbers('in 2026 there were 702') == {'702'}),
        ('digits inside an identifier are not numbers', numbers('UP-109 and MF-207 at 870') == {'870'}),
        ('two shared numbers give NUMERIC', consult('870 orbits, 861 of length 24', S)['hits'][0]['strength'] == 'NUMERIC'),
        ('identifier with a number gives ID+NUM', consult('MF-1: 59049 states', S)['hits'][0]['strength'] == 'ID+NUM'),
        ('identifier alone is ID-ONLY, never registered', consult('UH-01 holds for m | 9', S)['verdict'] == 'ID-ONLY'),
        ('one shared number alone is WEAK, never registered', consult('only 870 here', S)['verdict'] == 'ID-ONLY'),
        ('an embedded record counts as ARCHIVED-ELSEWHERE, not registered',
         consult('870 orbits, 861 long', dict(S, CORE=[], **{'COMP-EMBED': [('x embeds r.md', '# ===== r.md BEGIN ===== 870 and 861')]}),
                 source_record='q.md')['verdict'] == 'ARCHIVED-ELSEWHERE'),
        ('the source record embedded in the Companion is a self copy, not evidence',
         consult('only 324 and 243', dict(S, **{'COMP-EMBED': [('x embeds r.md', '# ===== r.md BEGIN ===== 324 and 243')]}),
                 source_record='records/cobuilder/r.md')['verdict'] == 'UNREGISTERED'),
        ('the self copy is found by its full embedded path',
         consult('only 324 and 243', dict(S, **{'COMP-EMBED': [('c.docx para 9 embeds records/cobuilder/r.md', '324 and 243')]}),
                 source_record='records/cobuilder/r.md')['self_copies'] == ['c.docx para 9 embeds records/cobuilder/r.md']),
        ('negative control: nothing shared is UNREGISTERED', consult('A^324 = -I mod 243', S)['verdict'] == 'UNREGISTERED'),
        ('negative control: a number shared in a different unit does not combine', consult('870 and 59049', S)['verdict'] == 'UNREGISTERED'),
    ]
    for n, ok in c:
        print('  [%s] %s' % ('PASS' if ok else 'FAIL', n))
    print('register_consult selftest %d/%d' % (sum(ok for _, ok in c), len(c)))
    return all(ok for _, ok in c)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['selftest']:
        sys.exit(0 if selftest() else 1)
    if a[:1] == ['consult']:
        print(json.dumps(consult(a[1], load_sources()), indent=1, ensure_ascii=False)); sys.exit(0)
    if a[:1] == ['itemization']:
        src = load_sources()
        d = json.load(open(a[1], encoding='utf-8'))
        rows = []
        for r in d['records']:
            for x in r['results']:
                if '--all' not in a and x.get('coverage') != 'new result':
                    continue
                c = consult(x['result'], src, x.get('identifiers', []), source_record=r['path'])
                rows.append({'record': r['path'], 'registered_as': x.get('registered_as'), 'coverage': x.get('coverage'),
                             'result': x['result'], 'verdict': c['verdict'], 'self_copies': c['self_copies'], 'top': c['hits'][:3]})
        print(json.dumps(rows, indent=1, ensure_ascii=False)); sys.exit(0)
    print(__doc__); sys.exit(2)
