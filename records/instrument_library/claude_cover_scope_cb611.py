"""CB-611 — Claude. Scope extension for ΩCOVER (CB-545); the preserved CB-545 file is not edited.

The CB-545 snapshot covers ledger-linked files and three records subtrees. In the CB-610 review, 31 changed
documents fell outside it: the public site sources, docs/, ai/, the papers register and README, workflows and
builder tools. This successor adds to any CB-545 inventory:
  (a) every path changed between --since and --ref (a reviewer's previous reading point), and
  (b) the public surfaces: site/pages/, docs/, ai/, records/papers/, tools/ and .github/workflows/.
Audit is unchanged: use omega_cover_cb545.py --inventory on the extended inventory.

  python3 -I records/instrument_library/claude_cover_scope_cb611.py --selftest
  python3 -I records/instrument_library/claude_cover_scope_cb611.py --inventory INV.json --since b3469e4 [--ref HEAD] > EXT.json
Python 3 stdlib only.
"""
import argparse, json, subprocess, sys
from pathlib import Path

PUBLIC = ('site/pages/', 'docs/', 'ai/', 'records/papers/', 'tools/', '.github/workflows/')


def tree(root, ref):
    raw = subprocess.check_output(['git', '-C', root, 'ls-tree', '-r', '-z', ref])
    out = {}
    for line in raw.split(b'\0'):
        if line:
            meta, path = line.split(b'\t', 1)
            _, kind, blob = meta.decode().split()
            if kind == 'blob':
                out[path.decode()] = blob
    return out


def changed(root, since, ref):
    raw = subprocess.check_output(['git', '-C', root, 'diff', '--name-only', '-z', since, ref])
    return {p.decode() for p in raw.split(b'\0') if p}


def extend(inventory, tree_map, changed_paths):
    """Return a new inventory: original documents (blobs re-read at ref), plus changed and public paths present at ref."""
    have = {d['path'] for d in inventory['documents']}
    add = {p for p in changed_paths if p in tree_map} | {p for p in tree_map if p.startswith(PUBLIC)}
    docs = [dict(path=p, blob=tree_map[p]) for p in sorted((have | add) & tree_map.keys())]
    gone = sorted(have - tree_map.keys())
    unresolved = list(inventory.get('unresolved', [])) + ['missing:' + p for p in gone]
    return dict(documents=docs, unresolved=unresolved,
                scope=dict(base=len(have), added=len(add - have), public_prefixes=list(PUBLIC)))


def selftest():
    T = {'records/x.md': 'a' * 40, 'site/pages/index.html': 'b' * 40, 'misc/y.txt': 'c' * 40, 'docs/V.md': 'd' * 40}
    inv = dict(documents=[dict(path='records/x.md', blob='0' * 40)], unresolved=['CB-1'])
    e = extend(inv, T, {'misc/y.txt', 'deleted.md'})
    paths = [d['path'] for d in e['documents']]
    assert paths == ['docs/V.md', 'misc/y.txt', 'records/x.md', 'site/pages/index.html'], paths
    assert e['documents'][2]['blob'] == 'a' * 40                      # blobs come from ref, not the old inventory
    assert e['unresolved'] == ['CB-1']                                 # deleted changed paths are not invented
    assert extend(dict(documents=[dict(path='gone.md', blob='1' * 40)]), T, set())['unresolved'] == ['missing:gone.md']
    assert e['scope'] == dict(base=1, added=3, public_prefixes=list(PUBLIC))
    print('PASS: 5 scope controls')


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--selftest', action='store_true'); a.add_argument('--inventory'); a.add_argument('--since')
    a.add_argument('--ref', default='HEAD'); a.add_argument('--root', default='.')
    a = a.parse_args()
    if a.selftest:
        selftest(); sys.exit()
    inv = json.loads(Path(a.inventory).read_text())
    print(json.dumps(extend(inv, tree(a.root, a.ref), changed(a.root, a.since, a.ref)), indent=2))
