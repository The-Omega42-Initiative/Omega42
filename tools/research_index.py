#!/usr/bin/env python3
"""research_index.py -- the generated findings index (Originator, ratified 11 December 2026; CB-367, CB-368).

One machine-readable and human-readable index of every registered finding, derived at build time from the
registers themselves, so it can never go stale or compete with them:
  records/breakthroughs/B-*.md   the breakthroughs of the Fibonacci Universe programme
  records/findings/F-*.md        the consequential findings (index table in records/findings/README.md)
  records/discoveries/register.json  the Discovery Register (D-xxx)
Each entry: identifier, register, title, statement, domain, assumptions, proof type(s), status, provenance,
verification scope, instruments, prior art, novelty status, interpretation, limitations, source and last update.
Independent AI verification by the Co-Builders is recorded as such; it is not peer review. Global novelty is
never asserted here: an entry says what prior art the register records and whether a literature review exists.

Usage: python3 tools/research_index.py --selftest | --print-md
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = 'https://github.com/The-Omega42-Initiative/Omega42/blob/main/'
INSTR = re.compile(r'(?:records|tools|scripts)/[\w./-]+\.(?:py|js|mjs|c|json|txt)')
CB = re.compile(r'CB-\d{2,4}')


def sections(md):
    out, cur, buf = {}, '_head', []
    for line in md.split('\n'):
        m = re.match(r'^## (.+)$', line)
        if m:
            out[cur] = '\n'.join(buf).strip(); cur, buf = m.group(1).strip(), []
        else:
            buf.append(line)
    out[cur] = '\n'.join(buf).strip()
    return out


def plain(t, n=None):
    t = re.sub(r'\*\*([^*]+)\*\*', r'\1', t or '')
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = t.replace('AI can make mistakes. Verify important information.', '').strip()
    t = re.sub(r'\n{3,}', '\n\n', t)
    if n and len(t) > n:
        cut = t[:n].rsplit(' ', 1)[0]
        t = cut + ' …'
    return t


def first(sec, *names):
    for k, v in sec.items():
        if any(k.lower().startswith(n.lower()) for n in names):
            return v
    return ''


def updated(path):
    try:
        r = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%cs', '--', path], capture_output=True, text=True, timeout=20)
        if r.stdout.strip():
            return r.stdout.strip()
    except Exception:
        pass
    return None


def proof_types(text):
    t = (text or '').lower(); p = []
    if re.match(r'\s*exact', t): p.append('exact (proved or fully enumerated, as the register defines it)')
    if re.search(r'\bproof\b|\bproved\b|theorem|derivation', t): p.append('proof')
    if re.search(r'exhaustive|census|enumerat|all \d', t): p.append('exhaustive finite census')
    if 'observed' in t: p.append('observed census (explanation open)')
    if re.search(r'construct|chosen', t): p.append('construction (chosen design)')
    if re.search(r'negative|no-go|refut', t): p.append('negative result')
    if re.search(r'provisional|awaiting', t): p.append('awaiting reproduction')
    return p or ['as stated in the register']


def novelty(prior):
    if not prior:
        return 'not assessed: no prior-art review recorded'
    if re.search(r'review|retriev|checked', prior.lower()):
        return 'prior art recorded and partly reviewed; global novelty not claimed'
    return 'prior art recorded; global novelty not claimed (literature review open)'


def breakthroughs():
    d = os.path.join(ROOT, 'records', 'breakthroughs'); out = []
    for f in sorted(x for x in os.listdir(d) if re.match(r'B-\d\d-.*\.md$', x)):
        rel = 'records/breakthroughs/' + f; md = open(os.path.join(d, f), encoding='utf-8').read(); sec = sections(md)
        title = re.match(r'# B-\d\d: (.+)', md).group(1).strip()
        head = sec.get('_head', '')
        status = (re.search(r'\*\*Status:\*\*\s*([^·\n]+)', head) or [None, ''])[1].strip()
        verified = (re.search(r'\*\*Verified by:\*\*\s*([^\n]+)', head) or [None, ''])[1].strip(' ·')
        stmt = sec.get('Statement', ''); rec = sec.get('Recompute', '')
        out.append(dict(id=f[:4], register='breakthroughs', title=title, statement=plain(stmt, 1400),
            domain='The Fibonacci Universe programme', assumptions=None, status=status, proof_types=proof_types(status + ' ' + stmt[:600]),
            provenance=sorted(set(CB.findall(head))), verified_by=verified,
            verification_scope='Co-Builder verification (ChatGPT and Claude, independently) and executable recomputation; not peer review.',
            instruments=sorted(set(INSTR.findall(rec + ' ' + stmt))) or ['records/breakthroughs/verify.py'],
            prior_art=plain(sec.get('Prior art', ''), 900) or None, novelty_status=novelty(sec.get('Prior art', '')),
            interpretation=plain(first(sec, 'Interpretation'), 700) or None, limitations=plain(first(sec, 'Limits', 'Open'), 700) or None,
            source=rel, url=GH + rel, updated=updated(rel)))
    return out


def findings():
    d = os.path.join(ROOT, 'records', 'findings'); readme = open(os.path.join(d, 'README.md'), encoding='utf-8').read(); idx = {}
    for m in re.finditer(r'^\| \[(F-\d\d)\]\(F-\d\d\.md\) \| (.+?) \| (.+?) \| (.+?) \|\s*$', readme, re.M):
        idx[m.group(1)] = (m.group(2).strip(), m.group(3).strip(), m.group(4).strip())
    out = []
    for f in sorted(x for x in os.listdir(d) if re.match(r'F-\d\d\.md$', x)):
        fid = f[:4]; rel = 'records/findings/' + f; md = open(os.path.join(d, f), encoding='utf-8').read(); sec = sections(md)
        title, area, kind = idx.get(fid, (re.sub(r'^# F-\d\d\s*[—-]\s*', '', md.split('\n', 1)[0]), '', ''))
        stmt = sec.get('Statement', '') or '\n'.join(l for l in sec.get('_head', '').split('\n') if l.strip() and not l.startswith('#') and not re.match(r'\*\*(Kind|Status|Date|Area):', l) and not l.startswith('Provenance'))
        setting = re.search(r'\*\*Setting\.\*\*(.+?)(?:\n\*\*|\Z)', stmt, re.S)
        prior = first(sec, 'Relation to prior work', 'Prior art', 'References checked', 'Prior record')
        verif = first(sec, 'Status and verification', 'Independent reproduction')
        allt = md
        out.append(dict(id=fid, register='findings', title=title, statement=plain(stmt, 1400), domain=area or None,
            assumptions=plain(setting.group(1), 500) if setting else None, status=kind, proof_types=proof_types(kind + ' ' + stmt[:600] + ' ' + verif[:300]),
            provenance=sorted(set(CB.findall(allt))), verified_by=plain(verif, 500) or plain(kind, 300),
            verification_scope='Co-Builder verification and executable certificates as recorded; not peer review.',
            instruments=sorted(set(INSTR.findall(allt))), prior_art=plain(prior, 900) or None, novelty_status=novelty(prior),
            interpretation=plain(first(sec, 'What it means'), 700) or None, limitations=plain(first(sec, 'Limits'), 700) or None,
            source=rel, url=GH + rel, updated=updated(rel)))
    return out


def discoveries():
    rel = 'records/discoveries/register.json'; d = json.load(open(os.path.join(ROOT, rel), encoding='utf-8')); out = []
    for x in d['discoveries']:
        out.append(dict(id=x['id'], register='discoveries', title=x['statement'].split(':')[0][:120], statement=x['statement'],
            domain=x.get('reach'), assumptions=None, status=x.get('standing'), proof_types=proof_types(x.get('standing', '') + ' ' + x.get('derivation', '')),
            provenance=[x.get('strike')] if x.get('strike') else [], verified_by=x.get('derivation'),
            verification_scope='Canonical Discovery Register entry, ratified by the Originator; derivation as cited.',
            instruments=sorted(set(INSTR.findall(x.get('record', '')))) or ([x['record']] if x.get('record') else []),
            prior_art=None, novelty_status='not assessed: no prior-art review recorded', interpretation=None,
            limitations=x.get('open'), candidate=x.get('candidate'), source=rel, url=GH + rel, updated=updated(rel)))
    return out


def build():
    entries = breakthroughs() + findings() + discoveries()
    return dict(
        about='The Omega42 findings index, generated at build time from the registers (records/breakthroughs, records/findings, '
              'records/discoveries/register.json). Every field is taken from the register entry; nothing is typed by hand. '
              'Verification by the AI Co-Builders is independent AI verification, not peer review. Global novelty is not '
              'claimed: each entry states the prior art recorded and whether a literature review exists.',
        registers={'breakthroughs': 'records/breakthroughs/README.md', 'findings': 'records/findings/README.md', 'discoveries': 'records/discoveries/register.json'},
        counts={r: sum(1 for e in entries if e['register'] == r) for r in ('breakthroughs', 'findings', 'discoveries')},
        recompute='python3 records/breakthroughs/verify.py', entries=entries)


def markdown(ix):
    L = ['# Omega42 findings index', '', '*' + ix['about'] + '*', '',
         'Counts: %d breakthroughs, %d findings, %d Discovery Register entries. Recompute: `%s`.' % (ix['counts']['breakthroughs'], ix['counts']['findings'], ix['counts']['discoveries'], ix['recompute']), '']
    for e in ix['entries']:
        L += ['## %s — %s' % (e['id'], e['title']), '',
              '- Register: %s (%s)' % (e['register'], e['url']),
              '- Status: %s' % (e['status'] or '—'), '- Proof type: %s' % ', '.join(e['proof_types'])]
        if e.get('domain'): L.append('- Domain: %s' % e['domain'])
        if e.get('assumptions'): L.append('- Assumptions: %s' % e['assumptions'].replace('\n', ' '))
        if e['instruments']: L.append('- Instruments: %s' % ', '.join(e['instruments'][:8]))
        L += ['- Verification: %s' % e['verification_scope'], '- Novelty: %s' % e['novelty_status']]
        if e.get('updated'): L.append('- Updated: %s' % e['updated'])
        L += ['', e['statement'], '']
        if e.get('prior_art'): L += ['Prior art: ' + e['prior_art'].replace('\n', ' '), '']
        if e.get('limitations'): L += ['Limits and open questions: ' + e['limitations'].replace('\n', ' '), '']
        if e.get('interpretation'): L += ['Interpretation (labelled as such): ' + e['interpretation'].replace('\n', ' '), '']
    return '\n'.join(L) + '\n'


def html(ix, esc):
    rows = []
    for e in ix['entries']:
        rows.append('<article class="panel ri" id="%s" data-register="%s"><h3><a href="%s">%s</a> · %s</h3><p class="note">%s · %s%s</p><p>%s</p>%s%s<p class="note">Novelty: %s. %s</p></article>' % (
            esc(e['id']), esc(e['register']), esc(e['url']), esc(e['id']), esc(e['title']), esc(e['status'] or '—'), esc(', '.join(e['proof_types'])),
            (' · ' + esc(e['domain'])) if e.get('domain') else '', esc(e['statement'][:600] + (' …' if len(e['statement']) > 600 else '')),
            ('<p class="note"><strong>Instruments:</strong> %s</p>' % esc(', '.join(e['instruments'][:6]))) if e['instruments'] else '',
            ('<details><summary>Prior art</summary><p>%s</p></details>' % esc(e['prior_art'])) if e.get('prior_art') else '',
            esc(e['novelty_status']), ('Updated ' + esc(e['updated']) + '.') if e.get('updated') else ''))
    return ''.join(rows)


def selftest():
    ix = build(); E = ix['entries']; ids = [e['id'] for e in E]
    ok = ix['counts']['breakthroughs'] >= 23 and ix['counts']['findings'] >= 28 and ix['counts']['discoveries'] >= 21
    ok &= len(ids) == len(set(ids)) and all(e['statement'] for e in E)
    b05 = next(e for e in E if e['id'] == 'B-05'); f21 = next(e for e in E if e['id'] == 'F-21')
    ok &= 'commutative ring' in b05['statement'] and '120 of the 255' in f21['statement']
    ok &= not any('novel' in e['novelty_status'] and 'not claimed' not in e['novelty_status'] and 'not assessed' not in e['novelty_status'] for e in E)
    ok &= 'not peer review' in ix['about']
    print('RESEARCH INDEX %s: %d entries (%s)' % ('PASS' if ok else 'FAIL', len(E), ', '.join('%s %d' % kv for kv in ix['counts'].items())))
    return 0 if ok else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv: sys.exit(selftest())
    if '--print-md' in sys.argv: print(markdown(build())[:4000])
