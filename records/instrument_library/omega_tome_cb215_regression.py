"""CB-215 candidate regression: run on a checkout of proposal/tome-integrity-cb215.
No dependencies; does not publish or modify a checkout. No canonical certification.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def check(root):
    path = root / 'tools/build/navigator_downloads.py'
    spec = importlib.util.spec_from_file_location('navigator_downloads', path)
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    def read(p):
        return (root / p).read_bytes().decode('utf-8')
    new = b.build(read)
    need(all(read(p) == t for p,t in new.items()), 'candidate distribution out of date')
    need(b.build(lambda p: new[p] if p in new else read(p)) == new, 'non-idempotent build')
    old = read(b.TOME)
    layer = old[:old.index(b.PACK_HEADING)]
    def row(p, s):
        data = s.encode('utf-8')
        return p + ' | Git blob ' + hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    for p in b.MANIFEST:
        mutated = read(p) + '\nCB215 mutation\n'
        refreshed = b.refresh_tome_layer(layer, lambda q: mutated if q == p else read(q))
        need(row(p, mutated) in refreshed, 'stale fingerprint accepted: '+p)
        if p == b.SEED:
            need(refreshed.endswith(mutated.rstrip('\n') + '\n\n---\n'), 'stale Seed')
    try:
        b.refresh_tome_layer(layer.replace(b.MANIFEST_START,b.MANIFEST_START*2,1),read)
    except ValueError:
        pass
    else:
        raise RuntimeError('duplicate manifest marker accepted')
    code = old.split('```python\n',1)[1].split('\n```',1)[0]
    scope = {}
    exec(compile(code,'resident-adaptor','exec'),scope)
    need(scope['selftest']() == 'PASS', 'resident selftest failed')
    for a in range(9):
        for c in range(9):
            obs = [(0,a),(1,c)]
            need(scope['fiber'](list(range(9)),iter(obs)) == [(a,c)], 'reconstruction failed')
    need(scope['fiber'](list(range(9)),iter([(0,0),(0,1)])) == [], 'contradiction missed')
    print('CB215 PASS: four downloads current; idempotence; seven source mutations; 81 fibers; rejection controls')


if __name__ == '__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('repo',type=Path); check(ap.parse_args().repo)
