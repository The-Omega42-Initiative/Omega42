#!/usr/bin/env python3
"""external_access_check.py -- the external accessibility qualification of a public release (ChatGPT's website source audit of
26 December 2026, 44777764; CB-905). It fetches the public routes an outside AI or person uses, unauthenticated and with no
cookies, and checks each against the repository at the commit being qualified.

    python3 site/test/external_access_check.py [BASE_URL]          the report; exit 1 if a DIRECT route fails
    python3 site/test/external_access_check.py --selftest          the checks against a local build (no network)

Routes, each reported DIRECT (the public website) or REPOSITORY (the versioned source, the fallback):
  homepage, AI Discovery Portal (for-ai.html), llms.txt (plain text), the discovery index (assets/discoveries.json, parsed),
  the Core Specification and Companion downloads (protocol/*.docx, SHA-256 against records/release_documents_SHA256.txt),
  PenTOME (assets/Omega42-Unified-PenTOME.md, SHA-256 against the repository file), and the repository raw fallback for llms.txt.
What this does not test: whether a particular AI product's browsing tool can reach the site. That is a property of the tool,
and its receipt is recorded separately (the clean-session Navigator test). A receipt distinguishes the AI's own retrieval,
retrieval through the repository, and text supplied by its user.
Standard library only.
"""
import hashlib, json, os, re, sys, time, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'https://the-omega42-initiative.github.io/Omega42/'
RAW = 'https://raw.githubusercontent.com/The-Omega42-Initiative/Omega42/main/'
UA = 'Omega42-external-access-check/1 (+https://github.com/The-Omega42-Initiative/Omega42)'


def doc_hashes():
    out = {}
    for l in open(os.path.join(ROOT, 'records', 'release_documents_SHA256.txt'), encoding='utf-8'):
        m = re.match(r'([0-9a-f]{64})  docs/(\S+\.docx)$', l.strip())
        if m: out[m.group(2)] = m.group(1)
    return out


def routes(base):
    pen = hashlib.sha256(open(os.path.join(ROOT, 'site', 'assets', 'Omega42-Unified-PenTOME.md'), 'rb').read()).hexdigest()
    pkg = open(os.path.join(ROOT, 'site', 'assets', 'PenTOME-Evaluation-0.5-development.zip.sha256'), encoding='utf-8').read().split()[0]   # CB-915
    latest = open(os.path.join(ROOT, 'site', 'assets', 'PenTOME-Evaluation-0.5.9-development.zip.sha256'), encoding='utf-8').read().split()[0]   # CB-924; 0.5.7 CB-946
    navigator = open(os.path.join(ROOT, 'site', 'assets', 'Omega42-Navigator-Core-PenTOME-edition-1.2.zip.sha256'), encoding='utf-8').read().split()[0]   # Core and PenTOME, edition 1 (CB-946)
    R = [('DIRECT', 'homepage', base + 'index.html', lambda b, h: b'Omega42' in b or 'Ω42'.encode() in b),
         ('DIRECT', 'AI Discovery Portal', base + 'for-ai.html', lambda b, h: b'Interpreter' in b or b'Evaluator' in b),
         ('DIRECT', 'llms.txt (plain text)', base + 'llms.txt', lambda b, h: b'Omega42' in b and h.get('content-type', '').startswith('text/plain')),
         ('DIRECT', 'discovery index (JSON)', base + 'assets/discoveries.json', lambda b, h: bool(json.loads(b.decode('utf-8')))),
         ('DIRECT', 'PenTOME download (SHA-256)', base + 'assets/Omega42-Unified-PenTOME.md', lambda b, h: hashlib.sha256(b).hexdigest() == pen),
         ('DIRECT', 'PenTOME 0.5 package (SHA-256)', base + 'assets/PenTOME-Evaluation-0.5-development.zip', lambda b, h: hashlib.sha256(b).hexdigest() == pkg),
         ('DIRECT', 'PenTOME release page', base + 'pentome.html', lambda b, h: b'PenTOME-Evaluation-0.5.9-development.zip' in b),
         ('DIRECT', 'Navigator package edition 1.2 (SHA-256)', base + 'assets/Omega42-Navigator-Core-PenTOME-edition-1.2.zip', lambda b, h: hashlib.sha256(b).hexdigest() == navigator),
         ('DIRECT', 'PenTOME 0.5.9 package (SHA-256)', base + 'assets/PenTOME-Evaluation-0.5.9-development.zip', lambda b, h: hashlib.sha256(b).hexdigest() == latest)]
    for name, sha in sorted(doc_hashes().items()):
        R.append(('DIRECT', '%s (SHA-256)' % name, base + 'protocol/' + name, lambda b, h, s=sha: hashlib.sha256(b).hexdigest() == s))
    R.append(('REPOSITORY', 'llms.txt from the repository', RAW + 'llms.txt', lambda b, h: b'Omega42' in b))
    return R


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read()


def report(base):
    print('EXTERNAL ACCESS (release qualification, CB-905): %s at %s UTC' % (base, time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())))
    bad = 0
    for kind, name, url, ok in routes(base):
        try:
            st, hd, body = fetch(url); good = st == 200 and ok(body, hd); note = 'HTTP %d, %d bytes' % (st, len(body))
        except Exception as e:
            good, note = False, repr(e)[:120]
        bad += (not good) and kind == 'DIRECT'
        print('  %-4s %-10s %-34s %s' % ('PASS' if good else 'FAIL', kind, name, note))
    print('EXTERNAL ACCESS: %s' % ('PASS' if not bad else 'FAIL (%d direct route(s))' % bad))
    return not bad


def selftest():
    """The route list and its checks, without the network: every expected file exists in the repository and the hash lists parse."""
    P = []
    if len(doc_hashes()) != 2: P.append('records/release_documents_SHA256.txt does not list the two documents')
    names = [r[1] for r in routes(BASE)]
    for need in ('homepage', 'AI Discovery Portal', 'llms.txt (plain text)', 'discovery index (JSON)', 'PenTOME download (SHA-256)'):
        if need not in names: P.append('route missing: ' + need)
    for f in ('llms.txt', 'site/pages/index.html', 'site/pages/for-ai.html', 'site/assets/discoveries.json', 'site/assets/Omega42-Unified-PenTOME.md'):
        if not os.path.exists(os.path.join(ROOT, f)): P.append('file missing: ' + f)
    try: json.load(open(os.path.join(ROOT, 'site', 'assets', 'discoveries.json'), encoding='utf-8'))
    except Exception as e: P.append('discoveries.json does not parse: %r' % e)
    print('EXTERNAL ACCESS SELFTEST: %d routes | %s' % (len(names), 'PASS' if not P else 'FAIL ' + '; '.join(P)))
    return not P


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--selftest']: sys.exit(0 if selftest() else 1)
    sys.exit(0 if report(a[0] if a else BASE) else 1)
