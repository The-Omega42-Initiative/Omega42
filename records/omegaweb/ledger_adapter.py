#!/usr/bin/env python3
"""ledger_adapter.py -- the atomic ledger adapter of ΩWEB (RECONCILIATION_SCHEMA.md v1; Originator, 23 December 2026, item 6).

Three operations on records/cobuilder/ledger.json, the shared CBX-1 ledger:

  allocate   the next CB number, computed from every CB number already in use anywhere the Co-Builders write: the
             ledger itself AND every record filename (..._cbNNN_...) on both mailbox branches. A number that a record
             file already carries is never handed out again, even before its ledger row exists. (CB-773: two Claude
             sessions filed CB-771 in parallel, because allocation read the ledger only.)
  append     compare-and-swap: the caller states the ledger blob it read; if the ledger changed since, nothing is
             written and the caller re-reads and retries. A new row must be well formed and PROPOSED: provisional
             registration never promotes a status (no automatic promotion).
  DERIVED    a row of a review kind (review, replay, recompute, verification) or of an original-research kind
             (contribution, research, mathematics, finite, symbolic, survey, paper) must name a record whose text holds a
             DERIVED section (Originator, 23 December 2026): a table with columns Source revision | Quantity |
             Original value | Recompute | Recomputed value | Verdict, verdict AGREES or DIFFERS, the revision a commit
             id; or the line "DERIVED: NONE -- reason". The structure is enforced; the recomputation it records is the
             reviewer's and stays a separate, independent requirement. The row still enters as PROPOSED.
  detect     every record under records/cobuilder/ on both mailbox branches that no ledger row names in its evidence:
             a CANDIDATE for registration, with its repository/path/blob identity. Inventory is not verification;
             a candidate is not evidence that a ledger row is missing (grouped records, indirect references).
  consult    (CB-800) before a RESULT is called unregistered, consult the mathematical register, the Core, the
             Companion, the Lexicon and glossary, the published papers and the identifier aliases
             (records/omegaweb/register_consult.py). A REGISTERED-CANDIDATE or ARCHIVED-ELSEWHERE verdict blocks an
             'unregistered' label until a reader confirms or rejects the sense; UNREGISTERED from the tool is
             necessary, not sufficient (fingerprint recall is partial: see CB-800).

    python3 records/omegaweb/ledger_adapter.py allocate [--repo DIR]
    python3 records/omegaweb/ledger_adapter.py detect   [--repo DIR] [--json]
    python3 records/omegaweb/ledger_adapter.py consult  "RESULT TEXT"
    python3 records/omegaweb/ledger_adapter.py --selftest
Standard library and git only. The adapter never pushes: the branch push is the second compare-and-swap, and a
rejected push means re-read, re-apply, retry.
"""
import hashlib, json, os, re, subprocess, sys, tempfile

LEDGER = 'records/cobuilder/ledger.json'
BRANCHES = ('origin/cobuilder/mailbox', 'origin/cobuilder/mailbox-2')
NEW_STATUS = 'PROPOSED'
REQUIRED = ('id', 'by', 'kind', 'status', 'claim', 'evidence')
FILE_CB = re.compile(r'_cb(\d+)(?:[_.-]|$)', re.I)
LEDGER_CB = re.compile(r'^CB-(\d+)')
REVIEW_KINDS = ('review', 'replay', 'recompute', 'verification')
# original research (Originator, 23 December 2026): the investigator recomputes derived quantities before submission
RESEARCH_KINDS = ('contribution', 'research', 'mathematics', 'finite', 'symbolic', 'survey', 'paper')
DERIVED_KINDS = REVIEW_KINDS + RESEARCH_KINDS
DERIVED_COLS = ['source revision', 'quantity', 'original value', 'recompute', 'recomputed value', 'verdict']


class Conflict(Exception):
    """the ledger changed since it was read: re-read, re-apply, retry"""


def git(repo, *a):
    return subprocess.run(('git', '-C', repo) + a, capture_output=True, text=True, check=True).stdout


def blob_of(text):
    """git's blob id of a text, so a caller can compare with git rev-parse BRANCH:PATH"""
    b = text.encode('utf-8')
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def numbers_in_use(ledger, filenames):
    used = {int(m.group(1)) for x in ledger['items'] for m in [LEDGER_CB.match(x.get('id', ''))] if m}
    used |= {int(m.group(1)) for f in filenames for m in [FILE_CB.search(os.path.basename(f))] if m}
    return used


def allocate(ledger, filenames):
    return 'CB-%d' % (max(numbers_in_use(ledger, filenames) | {0}) + 1)


def problems(entry, ledger, filenames):
    out = ['missing field %s' % k for k in REQUIRED if not str(entry.get(k, '')).strip()]
    if entry.get('status') != NEW_STATUS:
        out.append('a new row is %s; it may not enter as %r (no automatic promotion)' % (NEW_STATUS, entry.get('status')))
    if any(x.get('id') == entry.get('id') for x in ledger['items']):
        out.append('%s is already a ledger row' % entry.get('id'))
    m = LEDGER_CB.match(entry.get('id', ''))
    if not m:
        out.append('id %r is not CB-n' % entry.get('id'))
    else:
        taken = [f for f in filenames if (lambda k: k and int(k.group(1)) == int(m.group(1)))(FILE_CB.search(os.path.basename(f)))]
        own = [f for f in taken if any(p.strip() and p.strip() in f for p in str(entry.get('evidence', '')).split(';'))]
        if taken and not own:
            out.append('%s is carried by another record file (%s): allocate a new number' % (entry['id'], taken[0]))
    return out


def derived_problems(md):
    """the DERIVED section of a review receipt: present, well formed, each row complete"""
    m = re.search(r'^#+\s*DERIVED\b[^\n]*\n(.*?)(?=^#+\s|\Z)', md, re.M | re.S)
    if not m:
        return ['the receipt has no DERIVED section']
    body = m.group(1)
    if re.search(r'^DERIVED:\s*NONE\s*--\s*\S', body, re.M):
        return []
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in body.splitlines() if l.strip().startswith('|')]
    if len(rows) < 3:
        return ['DERIVED has no table rows (or the line DERIVED: NONE -- reason)']
    head = [c.lower() for c in rows[0]]
    if head != DERIVED_COLS:
        return ['DERIVED columns are %s, expected %s' % (head, DERIVED_COLS)]
    out = []
    for r in rows[2:]:
        if len(r) != 6 or not all(r):
            out.append('DERIVED row incomplete: %s' % r); continue
        if not re.fullmatch(r'[0-9a-f]{7,40}', r[0]): out.append('DERIVED source revision %r is not a commit id' % r[0])
        if r[5] not in ('AGREES', 'DIFFERS'): out.append('DERIVED verdict %r is not AGREES or DIFFERS' % r[5])
    return out


def append(text, expected_blob, entry, filenames, record_text=None):
    """compare-and-swap on the ledger text: returns the new text, or raises Conflict / ValueError.
    record_text: the receipt (the first record named in evidence), required for review kinds (DERIVED)."""
    if blob_of(text) != expected_blob:
        raise Conflict('ledger blob is %s, expected %s' % (blob_of(text)[:12], expected_blob[:12]))
    ledger = json.loads(text)
    p = problems(entry, ledger, filenames)
    if entry.get('kind') in DERIVED_KINDS:
        p += ['a %s row needs its record text (DERIVED)' % entry['kind']] if record_text is None else derived_problems(record_text)
    if p:
        raise ValueError('; '.join(p))
    ledger['items'].append({k: entry[k] for k in ('id', 'by', 'kind', 'status', 'claim', 'evidence', 'note') if k in entry})
    return json.dumps(ledger, indent=2, ensure_ascii=False) + '\n'


def mailbox_files(repo, branches=BRANCHES):
    out = {}
    for b in branches:
        try:
            ls = git(repo, 'ls-tree', '-r', b, '--', 'records/cobuilder/')
        except subprocess.CalledProcessError:
            continue
        for line in ls.splitlines():
            meta, path = line.split('\t', 1)
            if path.endswith('.md') and '/proposals/' not in path:
                out.setdefault(path, []).append((b, meta.split()[2]))
    return out


def load_crosswalks(repo='.'):
    """explicit statuses from records/omegaweb/prenumbering_crosswalk_*.json (ADMINISTRATIVE, ASSOCIATED-BY-REFERENCE,
    REASSIGNED, REGISTERED-AS-GROUP): a record so statused is no longer an unexplained CANDIDATE"""
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(repo, 'records', 'omegaweb', 'prenumbering_crosswalk_*.json'))):
        for x in json.load(open(f, encoding='utf-8')).get('items', []):
            out[x['path']] = x
    return out


def detect(ledger, files, by_number=True, crosswalk=None):
    """CANDIDATES: records no ledger row names by path or file name, and (by_number) whose cbN is not a ledger row CB-N.
    A record associated only by its number is reported apart (ASSOCIATED-BY-NUMBER), never as verified."""
    named = ' '.join(str(x.get('evidence', '')) + ' ' + str(x.get('note', '')) for x in ledger['items'])
    rows = {int(m.group(1)) for x in ledger['items'] for m in [LEDGER_CB.match(x.get('id', ''))] if m}
    crosswalk = crosswalk or {}
    cands = []
    for path, seen in sorted(files.items()):
        base = os.path.basename(path)
        if base.isupper() or base.startswith(('README', 'PROTOCOL', 'LEDGER', 'CLAUDE_HANDOVER', 'CHATGPT_MASTER')):
            continue
        if path in named or base in named:
            continue
        if path in crosswalk:
            x = crosswalk[path]
            cands.append({'path': path, 'sightings': [{'branch': b, 'blob': h} for b, h in seen], 'status': x['status'],
                          'note': x.get('reason', '') + ' (crosswalk)'})
            continue
        k = FILE_CB.search(base)
        if by_number and k and int(k.group(1)) in rows:
            cands.append({'path': path, 'sightings': [{'branch': b, 'blob': h} for b, h in seen], 'status': 'ASSOCIATED-BY-NUMBER',
                          'note': 'ledger row CB-%s exists but does not name this path' % k.group(1)})
            continue
        cands.append({'path': path, 'sightings': [{'branch': b, 'blob': h} for b, h in seen], 'status': 'CANDIDATE',
                      'note': 'no ledger row names this path or carries its number; inventory, not verification'})
    return cands


def selftest():
    L = {'about': '', 'items': [{'id': 'CB-1', 'by': 'Claude', 'kind': 'x', 'status': 'AGREED', 'claim': 'c', 'evidence': 'a.md'},
                                {'id': 'CB-2', 'by': 'ChatGPT', 'kind': 'x', 'status': 'PROPOSED', 'claim': 'c', 'evidence': 'b.md'}]}
    files = ['records/cobuilder/2026-12-23_claude_cb3_x.md', 'records/cobuilder/2026-12-23_claude_cb004_y.md']
    t = json.dumps(L, indent=2) + '\n'; h = blob_of(t)
    good = {'id': 'CB-5', 'by': 'Claude', 'kind': 'instrument', 'status': 'PROPOSED', 'claim': 'c', 'evidence': 'records/cobuilder/z.md'}
    DGOOD = ('# r\n## DERIVED\n| Source revision | Quantity | Original value | Recompute | Recomputed value | Verdict |\n|---|---|---|---|---|---|\n'
             '| 88738d50 | opposite-winding total | 48 | sum of the matrix | 49 | DIFFERS |\n## Next\n')
    def raises(f, exc):
        try:
            f(); return False
        except exc:
            return True
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['git', 'init', '-q', d], check=True); os.makedirs(os.path.join(d, 'records/cobuilder'))
        open(os.path.join(d, LEDGER), 'w').write(t)
        git(d, 'add', '.'); git(d, '-c', 'user.name=t', '-c', 'user.email=t@t.invalid', 'commit', '-qm', 'x')
        repo_blob = git(d, 'rev-parse', 'HEAD:' + LEDGER).strip()
    cases = [
        ('the blob of the ledger text equals git\'s blob id', blob_of(t) == repo_blob),
        ('allocation skips numbers carried only by record files (CB-3, CB-004 -> CB-5)', allocate(L, files) == 'CB-5'),
        ('a well-formed PROPOSED row is appended', json.loads(append(t, h, good, files))['items'][-1]['id'] == 'CB-5'),
        ('negative: a stale blob is a conflict and writes nothing', raises(lambda: append(t, '0' * 40, good, files), Conflict)),
        ('negative: an id already in the ledger is refused', raises(lambda: append(t, h, dict(good, id='CB-2'), files), ValueError)),
        ('negative: an id carried by another record file is refused (the CB-771 case)', raises(lambda: append(t, h, dict(good, id='CB-3'), files), ValueError)),
        ('the record that carries its own number may register it', append(t, h, dict(good, id='CB-3', evidence='records/cobuilder/2026-12-23_claude_cb3_x.md'), files) is not None),
        ('negative: a new row entering as VERIFIED is refused (no automatic promotion)', raises(lambda: append(t, h, dict(good, status='VERIFIED'), files), ValueError)),
        ('negative: a row without evidence is refused', raises(lambda: append(t, h, dict(good, evidence=''), files), ValueError)),
        ('detection: unnamed records are CANDIDATES, named ones are not', [c['path'] for c in detect(L, {'a.md': [('m', 'h')], 'records/cobuilder/q.md': [('m', 'h')]})] == ['records/cobuilder/q.md']),
        ('DERIVED: a review row with a complete DERIVED table is appended', append(t, h, dict(good, kind='review'), files, DGOOD) is not None),
        ('DERIVED negative: a review row without its receipt text is refused', raises(lambda: append(t, h, dict(good, kind='review'), files), ValueError)),
        ('DERIVED negative: a receipt without a DERIVED section is refused', raises(lambda: append(t, h, dict(good, kind='review'), files, '# x'), ValueError)),
        ('DERIVED negative: a verdict other than AGREES or DIFFERS is refused', raises(lambda: append(t, h, dict(good, kind='review'), files, DGOOD.replace('| DIFFERS |', '| OK |')), ValueError)),
        ('DERIVED negative: a source revision that is not a commit id is refused', raises(lambda: append(t, h, dict(good, kind='review'), files, DGOOD.replace('88738d50', 'main')), ValueError)),
        ('DERIVED negative: an original contribution without a DERIVED section is refused', raises(lambda: append(t, h, dict(good, kind='contribution'), files, '# x'), ValueError)),
        ('DERIVED: the explicit line "DERIVED: NONE -- reason" is accepted; a non-review row needs no DERIVED', append(t, h, dict(good, kind='review'), files, '## DERIVED\nDERIVED: NONE -- no derived quantity in scope\n') is not None and append(t, h, good, files) is not None),
        ('detection: a crosswalk status replaces CANDIDATE', [x['status'] for x in detect(L, {'records/cobuilder/q.md': [('m', 'h')]}, crosswalk={'records/cobuilder/q.md': {'status': 'ADMINISTRATIVE', 'reason': 'r'}})] == ['ADMINISTRATIVE']),
        ('detection: a record carrying the number of a ledger row is ASSOCIATED-BY-NUMBER, not a CANDIDATE', [c['status'] for c in detect(L, {'records/cobuilder/2026-12-01_claude_cb2_q.md': [('m', 'h')]})] == ['ASSOCIATED-BY-NUMBER']),
    ]
    for n, ok in cases:
        print('%-84s %s' % (n, 'PASS' if ok else 'FAIL'))
    print('LEDGER ADAPTER SELFTEST: %d of %d' % (sum(ok for _, ok in cases), len(cases)))
    return all(ok for _, ok in cases)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--selftest']:
        sys.exit(0 if selftest() else 1)
    if a[:1] == ['consult']:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import register_consult
        print(json.dumps(register_consult.consult(a[1], register_consult.load_sources()), indent=1, ensure_ascii=False))
        sys.exit(0)
    repo = a[a.index('--repo') + 1] if '--repo' in a else '.'
    ledger = json.loads(git(repo, 'show', BRANCHES[1] + ':' + LEDGER))
    files = mailbox_files(repo)
    if a[:1] == ['allocate']:
        print(allocate(ledger, list(files))); sys.exit(0)
    if a[:1] == ['detect']:
        c = detect(ledger, files, crosswalk=load_crosswalks(repo))
        if '--json' in a:
            print(json.dumps(c, indent=1, ensure_ascii=False))
        else:
            by = {}
            for x in c:
                k = re.match(r'(\d{4}-\d{2}-\d{2})?_?([a-z]+)?', os.path.basename(x['path']))
                by.setdefault((k.group(2) or 'other'), []).append(x)
            cc = [x for x in c if x['status'] == 'CANDIDATE']
            other = {}
            for x in c:
                if x['status'] != 'CANDIDATE': other[x['status']] = other.get(x['status'], 0) + 1
            print('LEDGER DETECTION: %d records on %d branches, %d CANDIDATES; explained: %s (inventory, not verification)' % (
                len(files), len(BRANCHES), len(cc), ', '.join('%s %d' % kv for kv in sorted(other.items()))))
            by = {}
            for x in cc:
                k = re.match(r'(\d{4}-\d{2}-\d{2})?_?([a-z]+)?', os.path.basename(x['path']))
                by.setdefault((k.group(2) or 'other'), []).append(x)
            for k, v in sorted(by.items()):
                print('  %-10s %d' % (k, len(v)))
        sys.exit(0)
    print(__doc__); sys.exit(2)
