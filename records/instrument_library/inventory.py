#!/usr/bin/env python3
"""inventory.py -- the Instrument Library's inventory (Originator directive, 10 December 2026).

Every instrument is preserved here unchanged, for later consolidation into one universal instrument. INVENTORY.json
pins each file by SHA-256 with its author, Co-Builder record, language and run command. --check fails if a listed file
changed, vanished, or a new file was added without an entry. Changing a preserved file is not allowed; a new version is a
new file with a new record number.

    python3 records/instrument_library/inventory.py --build   # add entries for new files (existing entries never change)
    python3 records/instrument_library/inventory.py --check   # CI
"""
import hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
INV = os.path.join(HERE, 'INVENTORY.json')
SKIP = {'README.md', 'INVENTORY.json', 'inventory.py', 'UNIVERSAL_INSTRUMENT.md'}
RUN = {'.js': 'node {f}', '.py': 'python3 {f}', '.c': 'gcc -O3 -o /tmp/i {f} && /tmp/i'}

def entry(f):
    b = open(os.path.join(HERE, f), 'rb').read()
    ext = os.path.splitext(f)[1]
    cb = re.search(r'cb[-_]?(\d{3})', f, re.I)
    kind = 'instrument' if ext in RUN else 'record' if ext in ('.json', '.md') else 'other'
    return {'file': f, 'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b),
            'author': 'Claude' if f.startswith('claude_') else 'ChatGPT',
            'record': 'CB-%s' % cb.group(1) if cb else None, 'kind': kind,
            'run': RUN[ext].format(f=f) if ext in RUN else None}

def files():
    return sorted(f for f in os.listdir(HERE) if f not in SKIP and not f.startswith('.') and os.path.isfile(os.path.join(HERE, f)))

def load():
    return json.load(open(INV, encoding='utf-8')) if os.path.exists(INV) else {'entries': []}

if __name__ == '__main__':
    inv = load(); known = {e['file']: e for e in inv['entries']}
    if '--build' in sys.argv:
        for f in files():
            if f not in known: known[f] = entry(f)
        inv['entries'] = [known[f] for f in sorted(known)]
        inv['note'] = ('Pinned inventory of the Instrument Library. Entries are never rewritten; a changed instrument is '
                       'preserved as a new file. Instruments and their result records come from the Co-Builder mailbox '
                       '(records/instruments/preservation/ on the branch cobuilder/mailbox-2).')
        json.dump(inv, open(INV, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); open(INV, 'a').write('\n')
        print('INSTRUMENT LIBRARY: %d entries' % len(inv['entries']))
    else:
        bad = []
        for f in files():
            if f not in known: bad.append('unlisted: ' + f)
            elif entry(f)['sha256'] != known[f]['sha256']: bad.append('changed: ' + f)
        for f in known:
            if not os.path.exists(os.path.join(HERE, f)): bad.append('missing: ' + f)
        if bad:
            print('\n'.join(bad)); print('INSTRUMENT LIBRARY: FAIL'); sys.exit(1)
        n = sum(e['kind'] == 'instrument' for e in known.values())
        print('INSTRUMENT LIBRARY: PASS (%d files, %d instruments, all pinned)' % (len(known), n))
