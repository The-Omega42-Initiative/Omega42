"""Living papers (Originator, 23 December 2026): every published paper card names its reviewed, published and latest
living editions and its development history; every pinned reviewed edition is well formed and, where the repository
history is present, its blob is exactly the paper at its commit. Usage: python3 site/test/paper_editions_check.py _site"""
import json, os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import paper_catalogue as pc
site = sys.argv[1]
rows = json.load(open(os.path.join(site, 'api', 'papers.json'), encoding='utf-8'))['papers']
html = open(os.path.join(site, 'research-center.html'), encoding='utf-8').read()
bad = [r['id'] for r in rows if not all(k in r.get('editions', {}) for k in ('published', 'living', 'history'))]
cards = html.count('<dt>Reviewed edition</dt>'), html.count('<dt>Latest living edition</dt>'), html.count('<dt>Development history</dt>')
pinned = [r for r in rows if 'reviewed' in r['editions']]
hist = []
for r in pinned:
    ed = r['editions']['reviewed']
    p = subprocess.run(['git', '-C', ROOT, 'rev-parse', '%s:%s' % (ed['commit'], ed['path'])], capture_output=True, text=True)
    hist.append((r['id'], None if p.returncode else p.stdout.strip() == ed['blob']))
# negative controls
P = {'id': 'OMEGA42-P9999', 'path': 'drafts/x.md'}
data = b'text\n'
good = dict(P, reviewed_edition={'commit': 'a' * 40, 'blob': pc.git_blob(data), 'path': 'records/papers/drafts/x.md', 'review': 'CB-1', 'receipt': 'records/cobuilder/r.md', 'receipt_commit': 'b' * 40})
def refused(p):
    try:
        pc.editions(p, data); return False
    except ValueError:
        return True
controls = [pc.editions(good, data)['reviewed']['same_as_published'] is True,
            pc.editions(good, b'changed\n')['reviewed']['same_as_published'] is False,
            refused(dict(P, reviewed_edition=dict(good['reviewed_edition'], commit='latest'))),
            refused(dict(P, reviewed_edition=dict(good['reviewed_edition'], review='reviewed'))),
            refused(dict(P, reviewed_edition={k: v for k, v in good['reviewed_edition'].items() if k != 'receipt_commit'}))]
for b in bad:
    print('  no editions: ' + b)
for i, ok in hist:
    print('  %s reviewed edition: %s' % (i, 'blob matches its commit' if ok else 'NOT RUN (history not present)' if ok is None else 'BLOB DOES NOT MATCH'))
print('%d papers, %d cards with all edition rows, %d reviewed editions pinned; %d of 5 negative controls hold' % (len(rows), min(cards), len(pinned), sum(controls)))
sys.exit(0 if not bad and min(cards) == len(rows) and all(controls) and all(ok is not False for _, ok in hist) else 1)
