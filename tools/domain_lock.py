#!/usr/bin/env python3
"""domain_lock.py -- the strike boundary and the shared frozen input of a multi-Navigator run (CBG-36; CB-374, CB-375).

The Levinthal comparison of 11 December 2026 halted on all three pairs because three Navigators struck three different
texts from one message: one struck the question, one the question with the request sentences, one quoted nothing.
This tool separates, before anyone navigates, the DOMAIN (the question, which is struck) from the REQUEST (what the
Striker asks the Navigator to do with it, carried on the REQUEST line of L-502 and never counted), and prints:

    the DOMAIN VERBATIM, its DOMAIN SHA-256 and the REQUEST          (--split, the default)
    the RESEARCH HEADER every output must open with (CBG-36 R3)     (--header)
    the SR-CAS Replication Package for every Navigator (L-415)      (--srp)

    python3 tools/domain_lock.py MESSAGE_FILE [--split | --header | --srp] [--instruments "M127, ..."]
    python3 tools/domain_lock.py --selftest

Boundary rule. Where the message marks the domain between the lines <<<DOMAIN and DOMAIN>>>, the marked text is the
domain and everything else is the request. Otherwise the request is the trailing run of sentences addressed to the
Navigator (a request to navigate, to use instruments, readings, levels or values, or an imperative such as Use,
Explore, Include, Please); the domain is everything before it. A message in which request sentences stand before
domain sentences is reported AMBIGUOUS and must be marked by hand. The rule decides the input; it reads no meaning.
Standard library and the reference script.
"""
import importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod


CR = _load('cr', 'scripts/canonical_reference.py')

REQUEST_RX = re.compile(
    r"\b(?:navigator|navigate|navigation|instruments?|transduction|companion readings?|levels? deep|maximum depth|"
    r"math(?:ematical)? values|actual math|omega ?42 protocol|formal requirements|please)\b", re.I)
IMPERATIVE_RX = re.compile(r"^(?:please\b|use\b|explore\b|include\b|navigate\b|apply\b|give\b|show\b|all mathematical\b|"
                           r"can (?:the|you)\b.*\bplease\b|let us\b)", re.I)


def sentences(text):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"(\[])', text.strip())
    return [p for p in parts if p.strip()]


def is_request(s):
    return bool(IMPERATIVE_RX.search(s.strip())) or bool(REQUEST_RX.search(s) and re.search(r'\b(?:please|use|explore|include|must)\b', s, re.I))


def split(message):
    m = re.search(r'<<<DOMAIN\s*\n(.*?)\n\s*DOMAIN>>>', message, re.S)
    if m:
        req = (message[:m.start()] + ' ' + message[m.end():]).strip()
        return m.group(1).strip(), re.sub(r'\s+', ' ', req), 'MARKED'
    sents = sentences(message)
    flags = [is_request(s) for s in sents]
    k = len(sents)
    while k > 0 and flags[k - 1]:
        k -= 1
    status = 'AMBIGUOUS' if any(flags[:k]) else ('NO REQUEST' if k == len(sents) else 'SPLIT')
    domain_sents, req_sents = sents[:k], sents[k:]
    # keep the domain exactly as written: cut the message at the start of the first request sentence
    if req_sents:
        cut = message.find(req_sents[0].strip()[:40])
        domain = message[:cut].strip() if cut > 0 else ' '.join(domain_sents)
    else:
        domain = message.strip()
    return domain, ' '.join(req_sents), status


def header(domain, request):
    r = CR.navigate(domain)
    return '\n'.join([
        'QUESTION VERBATIM: ' + re.sub(r'\s+', ' ', domain),
        'REQUEST (L-502): ' + (request or 'none'),
        'DOMAIN SHA-256: %s | SCRIPT SHA-256: %s' % (CR.domain_sha256(domain), CR.script_sha256()),
        'SUBSTRATE SHA-256: %s | n = (%d, %d, %d) | r = (%d, %d, %d) | ANCHOR P%d %s (value %d) | ARMS Yang P%d, Yin P%d, 4D P%d, Antipode P%d'
        % (CR.substrate_sha256(r['content']), r['n1'], r['n2'], r['n3'], r['r1'], r['r2'], r['r3'], r['anchor'],
           r['anchor_name'], r['anchor_value'], r['yang_i'], r['yin_i'], r['fourd_i'], r['antipode_i']),
        'HEADER (CBG-36): an output of any length that reports a navigation of this domain opens with these lines, so that '
        'tools/srcas_run.py can verify it; a value it did not execute is written NOT COMPUTED (L-456).'])


def selftest():
    q = open(os.path.join(ROOT, 'records/srcas/levinthal_2026-12-11/domain.txt'), encoding='utf-8').read().strip()
    req = ('Can the Omega 42 Navigator please navigate and find a structural but rich explanation/synthesized solution to '
           'the problem. Use all relevant transduction methods. Explore the matter to its maximum depth (At least 3 levels '
           'deep) using all RELEVANT instruments and include all companion readings. All Mathematical problems MUST include '
           'actual math values.')
    good = '001d4f25130253cda3ff74e2ce9f87485f38aa2ba2f7b4dd78fa3f021b0dde50'
    cases = []
    d, r, st = split(q + '\n\n' + req)
    cases.append(('Levinthal message: request split off, domain hash of the question alone', st == 'SPLIT' and CR.domain_sha256(d) == good))
    d, r, st = split(q + ' ' + req)
    cases.append(('the same message on one line (as one Navigator received it) splits the same way', CR.domain_sha256(d) == good))
    d, r, st = split('Please read this.\n<<<DOMAIN\nWhat is time?\nDOMAIN>>>\nUse every instrument.')
    cases.append(('marked domain wins', d == 'What is time?' and st == 'MARKED' and 'instrument' in r))
    d, r, st = split('What is time?')
    cases.append(('a question with no request is struck whole', d == 'What is time?' and st == 'NO REQUEST'))
    d, r, st = split('Please navigate this. What is time? Why does it pass?')
    cases.append(('a request before the question is AMBIGUOUS, never guessed', st == 'AMBIGUOUS'))
    cases.append(('the header carries the coordinate of record', 'ANCHOR P5 Law' in header(q, req) and good in header(q, req)))
    ok = all(c for _, c in cases)
    for name, c in cases:
        print('  %s %s' % (name, 'OK' if c else 'FAIL'))
    print('DOMAIN LOCK SELFTEST: %s' % ('PASS' if ok else 'FAIL'))
    return ok


def main(a):
    if not a or a[0] == '--selftest':
        sys.exit(0 if selftest() else 1)
    text = open(a[0], encoding='utf-8').read()
    d, r, st = split(text)
    if '--header' in a:
        print(header(d, r))
    elif '--srp' in a:
        SB = _load('sb', 'tools/srp_build.py')
        ins = a[a.index('--instruments') + 1] if '--instruments' in a else None
        print('REQUEST (L-502): ' + (r or 'none'))
        sys.stdout.write(SB.build(d, ins))
    else:
        print('BOUNDARY: %s' % st)
        print('DOMAIN VERBATIM: ' + re.sub(r'\s+', ' ', d))
        print('DOMAIN SHA-256: ' + CR.domain_sha256(d))
        print('REQUEST (L-502): ' + (r or 'none'))
        if st == 'AMBIGUOUS':
            print('ACTION: mark the domain between <<<DOMAIN and DOMAIN>>> and run again; no Navigator strikes an ambiguous message.')
            sys.exit(2)


if __name__ == '__main__':
    main(sys.argv[1:])
