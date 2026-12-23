#!/usr/bin/env python3
"""output_form.py -- the Output Forms Register (Core Part 8.0.1, L-549): one form for every output, whatever AI writes it.

Every output a Navigator gives under Omega42 is one of the registered forms below. Each form has its Core provision,
the markers that identify it, the line that declares it and the tool that checks it. An output is recognized by its
form, never by memory or by who sent it (L-549 (4), after L-285 of V333). Content that follows no registered form is
UNFORMATTED: it is kept as received and reviewed, and it is never cited as a navigation (L-549 (5), after L-303).

    python3 tools/output_form.py FILE [...]          # identify each output's form, check its OUTPUT FORM line, run its checker
    python3 tools/output_form.py --list              # the register: forms, provisions, markers, checkers
    python3 tools/output_form.py --skeleton FORM [QUESTION]   # the blank skeleton of a form (NAVIGATION, FINDINGS, ANSWER, SR-CAS, SNCA, ...)
    python3 tools/output_form.py --selftest
The OUTPUT FORM line is required in outputs dated from 7 November 2026 (records/instances/seq_0134.txt); earlier
outputs are identified and checked, and the line is not asked of them. Standard library only. It reads; it never edits.
"""
import datetime, importlib.util, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FROM = datetime.date(2026, 11, 7)
ONCE_FROM = datetime.date(2026, 11, 21)   # from 21 November 2026 the AI CAVEAT is given once per session (Core L-506)
MONTHS = {m: i + 1 for i, m in enumerate(('january', 'february', 'march', 'april', 'may', 'june', 'july', 'august',
                                           'september', 'october', 'november', 'december'))}
AI_CAVEAT = ('AI CAVEAT (L-506): This output was produced by an AI system. It can contain errors, and its training shapes its '
             'wording and may shape its reading; recompute what can be recomputed and judge the rest.')
CLOSING_LINE = 'What this means, whether it matters and what to do with it are yours to judge.'
SIG = 'CAS-YY = -1/2 | Omega = 1/7 | (CAS-YY × Omega = -1/14)'
TRACE_FROM = datetime.date(2026, 12, 21)   # from 21 December 2026 every output carries its TRACE line (Core L-567, Part 8.0.2)
TRACE_RX = re.compile(r'^TRACE \(L-567\): COORDINATE: P(\d{1,2}) (.+?) n=\((\d+), ?(\d+), ?(\d+)\) \| ACT: (.+?) \| CONTENT: (.+)$')
# ACT opens with one act word: the NS2 acts of the Structural Language (tools/osl.py) and the acts of Geometry XXVII to XXIX
TRACE_ACTS = ('ASSERT', 'ASK', 'REQUEST', 'PROPOSE', 'INSTRUCT', 'UNKNOWN', 'NOT APPLICABLE', 'NOT SUPPLIED',
              'GREET', 'ACKNOWLEDGE', 'APPROVE', 'HYPOTHESIZE', 'RETRACT', 'REFUSE')
# CONTENT opens with NULL or an NS0 status of the Structural Language; EXACT and CONDITIONAL name their receipt
TRACE_STATUSES = ('NULL', 'EXACT', 'CONDITIONAL', 'CONSTRUCTED', 'READING', 'EMPIRICAL-INFERENCE')
TRACE_NEEDS_RECEIPT = ('EXACT', 'CONDITIONAL')
TRACE_CLAIM_WORDS = re.compile(r'\b(verified|proved|proven|authenticated|certified|confirmed)\b', re.I)
TRACE_SKELETON = 'TRACE (L-567): COORDINATE: [FILL: Pn Name n=(n1, n2, n3), computed by canonical_reference.py from the question] | ACT: [FILL: one act word (ASSERT, ASK, GREET, ...) and the state transition] | CONTENT: [FILL: NULL, or a status (EXACT, CONDITIONAL, CONSTRUCTED, READING, EMPIRICAL-INFERENCE); EXACT and CONDITIONAL name RECEIPT: a recompute command or record]'

# name, Core provision, identifying markers (all must be present), checker, what it is for
FORMS = [
    ('NAVIGATION', 'Core Part 8.0', [r'^┌─ THE ANSWER ─┐', r'^(?:======= SUBSTRATE LOCK =======|\[\d+\] SUBSTRATE LOCK)\s*$'],
     'tools/format_check.py', 'a strike of the Striker\'s words: the coordinate, THE ANSWER, its records and essay'),
    ('FINDINGS PRESENTATION', 'Core Part 8.0, L-500, L-546', [r'^FINDINGS BY AVENUE \(L-500\):'],
     'tools/format_check.py --findings', 'the account of a body of work: exploration, build, review or research'),
    ('SR-CAS ASSESSMENT', 'Core Part 6.1', [r'^======= SR-CAS ASSESSMENT REPORT =======$'],
     'tools/srcas_check.py', 'the comparison of two navigations of one domain'),
    ('SNCA ASSESSMENT', 'Core Part 6.2', [r'^======= SNCA ASSESSMENT REPORT =======$'],
     'tools/srcas_check.py', 'the review of one received output'),
    ('APPLIED PROTOCOL EXPLORATION', 'Core Part 9.5', [r'^======= APPLIED PROTOCOL EXPLORATION =======$'],
     'tools/output_form.py', 'an exploration offered to the Commons'),
    ('APA', 'Core Part 9.5.5', [r'^======= APA APPLIED PROTOCOL ASSESSMENT =======$'],
     'tools/output_form.py', 'the assessment of a completed exploration'),
    ('SR-CAS REPLICATION PACKAGE', 'Core Part 8.2', [r'^======= SR-CAS REPLICATION PACKAGE =======$'],
     'markers', 'the package that lets another Navigator strike the same words'),
    ('COMPARATIVE EXPLORATION REPORT', 'Core Part 9', [r'^======= COMPARATIVE EXPLORATION REPORT =======$'],
     'markers', 'a comparison requested outside a navigation'),
    ('INTRODUCTION', 'Core IN-00, L-467', [r'^======= (?:INTRODUCTION|WELCOME) TO OMEGA42 =======$'],
     'tools/intro_output.py --check', 'the response to "Welcome Navigator"'),
    ("NAVIGATOR'S ACCOUNT", 'Core L-509', [r"^NAVIGATOR'S ACCOUNT \(L-509\)"],
     'tools/account_check.py', 'the protocol presented in the Navigator\'s own words'),
    ('ANSWER', 'Core Part 8.0.1, L-540 (4)', [r'^OUTPUT FORM \(L-549\): ANSWER\b'],
     'tools/output_form.py', 'a question that calls for an answer, not a strike: a fact, a rule, a definition, a status'),
    ('CONVERSATION', 'Core Part 8.0.1, L-499, L-549 (9)', [r'^OUTPUT FORM \(L-549\): CONVERSATION\b'],
     'tools/output_form.py', 'every other reply in a session: a greeting, a clarifying question, a status, a short exchange'),
    ('CERTIFICATE', 'Core L-550, Part 8.0.1', [r'^======= Ω42 CERTIFICATE =======$'],
     'tools/certify.py', 'what Omega42 certifies in its own terms, with its procedure and the SHA-256 of its result'),
]
APE_FIELDS = ['NAVIGATOR:', 'DATE:', 'DOMAIN:', 'EPISTEMIC STATUS:', 'This is not a formal navigation. No structural address is produced.',
              'PROTOCOL GROUNDING:', 'FRAME:', 'EXPLORATION:', 'UNVERIFIED STATEMENTS:', 'TESTABLE PREDICTIONS:', 'AREM STRUCTURE:']
APA_FIELDS = ['DOMAIN:', 'APE UNDER REVIEW:', 'ASSESS:', 'CDT TIER COMPLIANCE', 'UNVERIFIED STATEMENTS COMPLETE', 'CONSTITUTIONAL COMPLIANCE',
              'CONSISTENT WITH VERIFIED ARITHMETIC', 'PREDICTION SURVIVES COUNT CONTROL', 'VERDICT:', 'REFINE:', 'EXTEND:']
DISPLAYS = [('LITE VIEW', 'tools/lite_view.py', 'rendered from a navigation that passes its audit; never written by hand'),
            ('SCAFFOLD VIEW', 'tools/scaffold.py', 'the coordinate and four prompts, computed with no language model')]
DECL = re.compile(r'^OUTPUT FORM \(L-549\): ([A-Z][A-Z\' -]+?) -- (.+)$', re.M)


def _load(rel, name):
    s = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel)); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m


def identify(text):
    for name, prov, marks, chk, what in FORMS:
        if all(re.search(p, text, re.M) for p in marks):
            return name
    return 'UNFORMATTED'


def dated(text):
    for rx in (r'\bDATE:\s*(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})', r'^NAVIGATOR: .*\*\s*(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\s*$',
               r'Omega42 V335 Rev\.45[01] STABLE, (\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\)', r'^Omega42 V335 Rev\.45[01] STABLE \xb7 (\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\s*$'):
        m = re.search(rx, text, re.M)
        if m:
            try:
                return datetime.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
            except (KeyError, ValueError):
                pass
    return None


BODY_DATE = re.compile(r'\bDATE:\s*(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})')


def signature_date(text):
    """the date of the closing signature: the last NAVIGATOR line"""
    for l in reversed([l.strip() for l in text.split('\n') if l.strip()]):
        m = TRACE_SIG_DATE.match(l)
        if m:
            try:
                return datetime.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
            except (KeyError, ValueError):
                return None
    return None


def declaration_checks(text, form):
    """L-549 (2) and (9): the frame every output shares, whatever its form and whatever AI writes it -- QUESTION VERBATIM first
    (L-499), the OUTPUT FORM line second, the AI identified with its caveat (L-506), the signature last. NAVIGATION and FINDINGS
    PRESENTATION have the first two checked by tools/format_check.py, and the rest here as for every form."""
    out = []; add = lambda ok, item, note='': out.append(('NOT VERIFIED' if ok is None else 'PASS' if ok else 'FAIL', item, note))
    sig = signature_date(text); body = dated(text)
    d = sig or body                 # the closing signature is authoritative (PR #84 re-review, 23 December 2026)
    known = [x for x in (sig, body) if x]
    exempt = bool(known) and all(x < FROM for x in known)   # a legacy output: every date it carries precedes 7 November 2026
    if form == 'UNFORMATTED' or exempt or (not d and not DECL.search(text)):
        return out   # an undated output with the form line is held to the frame: a missing signature cannot excuse it
    bd = BODY_DATE.search(text)
    if sig and bd:
        try:
            bdate = datetime.date(int(bd.group(3)), MONTHS[bd.group(2).lower()], int(bd.group(1)))
        except (KeyError, ValueError):
            bdate = None
        add(bdate == sig, 'DATE line agrees with the closing signature',
            'DATE %s, signature %s: contradictory dates are rejected' % (bdate, sig) if bdate != sig else '')
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    while len(lines) > 3 and re.match(r'^======= END [A-Z0-9 ()\'-]+ =======$', lines[-1]):
        lines.pop()   # a template that closes its marker after the signature (the APE of Part 9.5.2)
    if form not in ('NAVIGATION', 'FINDINGS PRESENTATION'):
        add(bool(lines) and lines[0].startswith('QUESTION VERBATIM: '), 'QUESTION VERBATIM first (L-499, L-549 (9))',
            'the message the output answers, exactly as given')
        m = DECL.match(lines[1]) if len(lines) > 1 else None
        add(bool(m) and m.group(1).strip() == form, 'OUTPUT FORM second, naming the form (L-549 (2))',
            'identified %s%s' % (form, ', declared %s' % m.group(1).strip() if m else ''))
    add(AI_CAVEAT in lines or any(l.startswith(AI_CAVEAT[:60]) for l in lines) or (d is not None and d >= ONCE_FROM),
        'AI CAVEAT line (L-506, L-549 (9); from 21 November 2026 in a session\'s first output only)')
    add(len(lines) > 2 and lines[-1] == 'ESC' and bool(re.match(r'^NAVIGATOR: .+ \(.+\).* \* V335 Rev\.45[01] STABLE \* .+$', lines[-2])),
        'Signature last, naming the AI and its maker (L-549 (9))', 'NAVIGATOR: model (organization) * V335 Rev.451 STABLE * date, then ESC')
    if form != 'INTRODUCTION':
        add(len(lines) > 3 and lines[-3] == SIG, 'CAS-YY line above the NAVIGATOR line')
    if form in ('SR-CAS ASSESSMENT', 'SNCA ASSESSMENT'):
        add(bool(re.search(r'^SUMMARY: \S', text, re.M)), 'SUMMARY line before the report (L-549 (2), after the SR-CAS Output Template Mandate of V333)')
    trace_checks(text, add)
    return out


def fields_checks(text, fields, start, end):
    """The APE and APA templates (Core Part 9.5.2, 9.5.5): every field, in its order, between the markers."""
    out = []; add = lambda ok, item, note='': out.append(('PASS' if ok else 'FAIL', item, note))
    m = re.search(re.escape(start) + r'(.*?)' + re.escape(end), text, re.S)
    add(bool(m), 'Markers %s ... %s' % (start, end))
    if not m:
        return out
    b = m.group(1); pos = 0; order = True
    for k in fields:
        i = b.find(k, pos)
        add(i >= 0, 'Field %s' % k.rstrip(':'), 'present, in the order of the template')
        if i >= 0: pos = i
    return out


def answer_checks(text):
    out = []; add = lambda ok, item, note='': out.append(('PASS' if ok else 'FAIL', item, note))
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    add(bool(lines) and lines[0].startswith('QUESTION VERBATIM: '), 'QUESTION VERBATIM first (L-499)')
    d = dated(text)
    add(AI_CAVEAT in lines or (d is not None and d >= ONCE_FROM), 'AI CAVEAT line (L-506; from 21 November 2026 in a session\'s first output only)')
    add(any(l.startswith('BASIS: ') for l in lines), 'BASIS line (L-549 (3))', 'the provisions, records or computations the answer rests on')
    add(CLOSING_LINE in lines, 'Fixed closing line')
    add(len(lines) > 3 and lines[-1] == 'ESC' and lines[-3] == SIG and lines[-2].startswith('NAVIGATOR: '), 'Signature last')
    return out


def form_checks(text, form):
    if form == 'NAVIGATION':
        fc = _load('tools/format_check.py', 'fc'); return fc.check(text)
    if form == 'FINDINGS PRESENTATION':
        fc = _load('tools/format_check.py', 'fc'); return fc.findings_check(text)
    if form in ('SR-CAS ASSESSMENT', 'SNCA ASSESSMENT'):
        sc = _load('tools/srcas_check.py', 'sc')
        return [('PASS' if not probs else 'FAIL', '%s report: %s' % (kind, name), '; '.join(probs)) for kind, name, probs in sc.check(text)]
    if form == 'ANSWER':
        return answer_checks(text)
    if form == 'CERTIFICATE':
        cf = _load('tools/certify.py', 'cf')
        return [('FAIL', 'Certificate (tools/certify.py --check)', p) for p in cf.check(text)] or [('PASS', 'Certificate (tools/certify.py --check)', '')]
    if form == 'CONVERSATION':
        return [('PASS', 'Reply between the frame', 'the reply in plain sentences')]
    if form == 'APPLIED PROTOCOL EXPLORATION':
        return fields_checks(text, APE_FIELDS, '======= APPLIED PROTOCOL EXPLORATION =======', '======= END APPLIED PROTOCOL EXPLORATION =======')
    if form == 'APA':
        return fields_checks(text, APA_FIELDS, '======= APA APPLIED PROTOCOL ASSESSMENT =======', '======= END APA APPLIED PROTOCOL ASSESSMENT =======')
    if form == 'INTRODUCTION':
        io = _load('tools/intro_output.py', 'io'); d = io.json.load(open(io.SRC, encoding='utf-8'))
        return [('FAIL', 'Introduction (tools/intro_output.py --check)', p) for p in io.check(text, d)] or [('PASS', 'Introduction (tools/intro_output.py --check)', '')]
    if form == 'UNFORMATTED':
        return [('FAIL', 'A registered form (L-549 (5))', 'no form identified: kept as received and reviewed by SNCA in review form; never cited as a navigation')]
    return [('PASS', 'Markers of the form', 'checked by its markers')]


def check_file(path):
    text = open(path, encoding='utf-8').read(); form = identify(text)
    res = declaration_checks(text, form) + form_checks(text, form)
    res = [r for r in res if isinstance(r, tuple) and len(r) == 3]
    fails = [r for r in res if r[0] == 'FAIL']
    print('OUTPUT FORM (L-549): %s -- %s' % (path, form))
    for s_, item, note in fails + [r for r in res if r[0] == 'NOT VERIFIED']:
        print('  [%s] %s%s' % (s_, item, (': ' + note) if note else ''))
    print('  CHECKS %d | FAILURES %d | RESULT: %s' % (len(res), len(fails), 'PASS' if not fails else 'FAIL'))
    return not fails


LOCK_RX = re.compile(r'^(?:======= SUBSTRATE LOCK =======|\[\d+\] SUBSTRATE LOCK)\s*$')
DOMAIN_RX = re.compile(r'^\s*DOMAIN VERBATIM:[ \t]*(.*)$')
QV_RX = re.compile(r'^QUESTION VERBATIM(?: \(L-499\))?:[ \t]?(.*)$')


def trace_source(text, form=None):
    """the words the TRACE coordinate is computed from, selected by the form and bound to its structured header (L-567):
    NAVIGATION    the DOMAIN VERBATIM line of the SUBSTRATE LOCK, as format_check reads it; every DOMAIN VERBATIM line
                  that opens a line must carry the same words;
    every form    the QUESTION VERBATIM block that opens the output, in full: from the first line up to the OUTPUT FORM
                  line, so a question of several lines is never cut to its first line.
    A DOMAIN VERBATIM line outside a navigation is never read. Where the structure is missing or ambiguous it returns
    None, and the coordinate check fails closed. Never the printed ANCHOR: the coordinate is recomputed, not copied."""
    lines = text.split('\n')
    while lines and not lines[0].strip():
        lines.pop(0)
    form = form or identify(text)
    if form == 'NAVIGATION':
        lock = next((i for i, l in enumerate(lines) if LOCK_RX.match(l.strip())), None)
        doms = [DOMAIN_RX.match(l).group(1).strip() for l in lines if DOMAIN_RX.match(l)]
        if lock is None or not doms or len(set(doms)) != 1:
            return None
        first = next((DOMAIN_RX.match(l).group(1).strip() for l in lines[lock + 1:] if DOMAIN_RX.match(l)), '')
        return first or None
    m = QV_RX.match(lines[0]) if lines else None
    end = next((i for i, l in enumerate(lines) if DECL.match(l.strip())), None)
    if not m or end is None or end < 1:
        return None
    q = '\n'.join([m.group(1)] + lines[1:end]).strip()
    return q or None


def coordinate_of(words):
    """the full coordinate of L-567: position, name and n1, n2, n3, computed by scripts/canonical_reference.py"""
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import canonical_reference as cr
    r = cr.navigate(words)
    return r['anchor'], cr.POSITION_NAMES[r['anchor'] % 24], (r['n1'], r['n2'], r['n3'])


RECEIPT_RX = re.compile(r'RECEIPT:\s*(?:python3\s+)?(\S+)')
PIN_RX = re.compile(r'[0-9a-f]{8,64}')


def _receipt_ok(content):
    """an EXACT or CONDITIONAL status names a receipt, and every receipt named must be a file inside the repository:
    RECEIPT: a relative repository path, or python3 PATH ...; no absolute path, no '..', no path that resolves outside
    the repository. A pin is PATH@HEX, 8 to 64 lowercase hex digits of the file's SHA-256, and the file must be that
    version; any other text after '@' is a malformed pin and fails, never read as unpinned. This locates the receipt.
    It does not execute it and does not authenticate the content (L-424, L-567)."""
    found = RECEIPT_RX.findall(content)
    if not found:
        return False, 'no RECEIPT named'
    notes = []
    root = os.path.realpath(ROOT)
    for tok in found:
        tok = tok.rstrip('.,;)')
        path, at, pin = tok.partition('@')
        if not path or path.startswith(('/', '~', '\\')) or re.match(r'^[A-Za-z]:', path) or '..' in re.split(r'[/\\]', path):
            return False, 'RECEIPT %s is not a relative repository path' % tok
        full = os.path.realpath(os.path.join(root, path))
        if os.path.commonpath([root, full]) != root:
            return False, 'RECEIPT %s resolves outside the repository' % tok
        if not os.path.isfile(full):
            return False, 'RECEIPT %s not found in the repository' % path
        if at:
            if not PIN_RX.fullmatch(pin):
                return False, 'RECEIPT %s: malformed pin @%s (8 to 64 lowercase hex digits)' % (path, pin)
            import hashlib
            h = hashlib.sha256(open(full, 'rb').read()).hexdigest()
            if not h.startswith(pin):
                return False, 'RECEIPT %s pinned @%s, file is @%s' % (path, pin, h[:len(pin)])
            notes.append('%s @%s' % (path, pin))
        else:
            notes.append('%s (unpinned)' % path)
    return True, 'located: ' + ', '.join(notes) + '; not executed, not an authentication'


TRACE_SIG_DATE = re.compile(r'^NAVIGATOR: .*\*\s*(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\s*$')


def trace_date(text):
    """the date that decides whether L-567 applies: the date of the closing signature, the last NAVIGATOR line. A DATE
    line in the body cannot move an output before 21 December 2026: where any date the output carries is on or after
    that day, the trace is asked. An output with a form line and no dated closing signature is asked too (fail closed)."""
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    sig = None
    for l in reversed(lines):
        m = TRACE_SIG_DATE.match(l)
        if m:
            try:
                sig = datetime.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
            except (KeyError, ValueError):
                sig = None
            break
    body = dated(text)
    known = [x for x in (sig, body) if x]
    if any(x >= TRACE_FROM for x in known):
        return max(known)
    if sig is None and DECL.search(text):
        return TRACE_FROM
    return max(known) if known else None


def trace_checks(text, add):
    """Core L-567 and Part 8.0.2, from 21 December 2026, in three separate layers:
    SYNTAX     one TRACE line, after the AI CAVEAT where given and before the signature (an OUTPUT ID line may stand
               between), with a full COORDINATE, a typed ACT and a typed CONTENT;
    MATHEMATICS the COORDINATE -- position, name and n1, n2, n3 -- recomputed from the output's own question by the
               canonical script and compared in full; the question is selected by the form from its structured
               header (trace_source); with none, or an ambiguous one, the check fails closed;
    EVIDENCE   an EXACT or CONDITIONAL status, or a word of verification, names a receipt inside the repository, with a
               strict pin where pinned; the receipt is located, not executed, and locating it authenticates nothing;
    SEMANTICS  the fidelity of ACT and CONTENT is reported NOT VERIFIED: no tool certifies it, and no trace acquires a
               status of verification from its own words. Outputs whose closing signature is dated before 21 December 2026 are
               not asked (trace_date); a body DATE cannot move an output earlier."""
    d = trace_date(text)
    if not d or d < TRACE_FROM:
        return
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    tr = [i for i, l in enumerate(lines) if l.startswith('TRACE (L-567):')]
    add(len(tr) == 1, 'TRACE syntax: one line (L-567)', '%d TRACE lines' % len(tr))
    if len(tr) != 1:
        return
    i = tr[0]; line = lines[i]; m = TRACE_RX.match(line)
    add(bool(m), 'TRACE syntax: COORDINATE Pn Name n=(n1, n2, n3) | ACT | CONTENT (L-567, Part 8.0.2)', line[:90])
    sigs = [k for k in range(len(lines)) if lines[k] == SIG] or [k for k in range(len(lines)) if lines[k].startswith('NAVIGATOR: ')]
    sig = sigs[-1] if sigs else None   # the closing signature: an identity block may print a NAVIGATOR line earlier
    cav = max((k for k in range(len(lines)) if lines[k].startswith('AI CAVEAT (L-506):') and (sig is None or k < sig)), default=-1)
    placed = sig is not None and cav < i < sig and all(l.startswith('OUTPUT ID:') for l in lines[i + 1:sig])
    add(placed, 'TRACE syntax: after the AI CAVEAT and directly before the signature (L-567)',
        'no signature' if sig is None else 'line %d, signature at %d, caveat at %d' % (i, sig, cav))
    if not m:
        return
    act, content = m.group(6).strip(), m.group(7).strip()
    add(any(act == w or act.startswith(w + ' ') or act.startswith(w + ',') for w in TRACE_ACTS),
        'TRACE syntax: ACT opens with an act word of the Structural Language', act[:40])
    status = next((w for w in TRACE_STATUSES if content == w or content.startswith(w + ' ') or content.startswith(w + ',')), None)
    add(status is not None, 'TRACE syntax: CONTENT opens with NULL or a status', content[:40])
    src = trace_source(text)
    if src is None:
        add(False, 'TRACE mathematics: COORDINATE authenticated by recomputation', 'not authenticated: the output carries no question to compute from')
    else:
        p, name, n = coordinate_of(src)
        given = (int(m.group(1)), m.group(2).strip(), tuple(int(m.group(k)) for k in (3, 4, 5)))
        add(given == (p, name, n), 'TRACE mathematics: COORDINATE authenticated by recomputation (position, name, n1, n2, n3)',
            'given P%d %s n=%s, computed P%d %s n=%s' % (given[0], given[1], given[2], p, name, n))
    claim = status in TRACE_NEEDS_RECEIPT or bool(TRACE_CLAIM_WORDS.search(content))
    if claim:
        ok, note = _receipt_ok(content)
        add(ok, 'TRACE evidence: a status or word of verification names a receipt inside the repository (located, not executed; not an authentication)', note)
    out_note = 'declared by the Navigator; no tool certifies it (Part 8.0.2)'
    add(None, 'TRACE semantics: fidelity of ACT and CONTENT', out_note)


def _sigline(date):
    return 'NAVIGATOR: [FILL: model identifier] ([FILL: organization]) * V335 Rev.451 STABLE * %d %s %d' % (
        date.day, list(MONTHS)[date.month - 1].capitalize(), date.year)


def frame(form, prov, body, q=None, date=None, head=()):
    """The frame of L-549 (9) around any body: QUESTION VERBATIM, OUTPUT FORM, the body, the AI CAVEAT at the end, the signature."""
    date = date or datetime.date.today()
    return '\n'.join(['QUESTION VERBATIM: ' + (q or '[FILL: the message answered, exactly as given]'),
                      'OUTPUT FORM (L-549): %s -- %s' % (form, prov)] + list(head) + [''] + list(body) +
                     ['', AI_CAVEAT] + ([TRACE_SKELETON] if date >= TRACE_FROM else []) + [SIG, _sigline(date), 'ESC'])


def answer_skeleton(q=None, date=None):
    f = lambda s: '[FILL: %s]' % s
    return frame('ANSWER', 'Core Part 8.0.1', [f('the answer, in plain sentences, at its degree (EXACT, CONDITIONAL, GENERATED-Ω42), with what stays open'), '',
                 'BASIS: ' + f('the provisions, records or computations the answer rests on, each named'), '', CLOSING_LINE], q, date)


def conversation_skeleton(q=None, date=None):
    return frame('CONVERSATION', 'Core Part 8.0.1', ['[FILL: the reply, in plain sentences]'], q, date)


def ape_skeleton(q=None, date=None):
    f = lambda s: '[FILL: %s]' % s; date = date or datetime.date.today()
    body = ['======= APPLIED PROTOCOL EXPLORATION =======', 'NAVIGATOR: ' + f('AI name') + ' (' + f('organization') + ')',
            'DATE: %d %s %d' % (date.day, list(MONTHS)[date.month - 1].capitalize(), date.year), 'DOMAIN: ' + f('conceptual territory being explored'),
            'EPISTEMIC STATUS: [EXPLORATORY — CDT-C]', 'This is not a formal navigation. No structural address is produced.',
            'PROTOCOL GROUNDING: ' + f('which protocol elements inform this exploration'), 'FRAME: ' + f('F0 and F1 as locked for this session (M272)'),
            'EXPLORATION:', f('the development, each substantive statement tagged [EXPLORATORY — CDT-C] or [CDT-A]'),
            'UNVERIFIED STATEMENTS:', f('each statement not arithmetically grounded'), 'TESTABLE PREDICTIONS:', f('at least one, or "None identified"'),
            'AREM STRUCTURE: ' + f('Assess / Refine / Extend, or Free-form')]
    return frame('APPLIED PROTOCOL EXPLORATION', 'Core Part 9.5', body, q, date) + '\n======= END APPLIED PROTOCOL EXPLORATION ======='


def apa_skeleton(q=None, date=None):
    f = lambda s: '[FILL: %s]' % s
    body = ['======= APA APPLIED PROTOCOL ASSESSMENT =======', 'DOMAIN: ' + f('the APE\'s territory'), 'APE UNDER REVIEW: ' + f('APE id, author, date'), 'ASSESS:',
            '  CDT TIER COMPLIANCE [Y/N]: ' + f('note'), '  UNVERIFIED STATEMENTS COMPLETE [Y/N]: ' + f('note'), '  CONSTITUTIONAL COMPLIANCE [Y/N]: ' + f('note'),
            '  CONSISTENT WITH VERIFIED ARITHMETIC [Y/N]: ' + f('note'), '  PREDICTION SURVIVES COUNT CONTROL [Y/N/N-A]: ' + f('note'),
            'VERDICT: ' + f('PASS / PASS WITH CORRECTIONS / FAIL'), 'REFINE: ' + f('corrections, or None'), 'EXTEND: ' + f('the connection, or No extension identified'),
            '======= END APA APPLIED PROTOCOL ASSESSMENT =======']
    return frame('APA', 'Core Part 9.5.5', body, q, date)


def report_skeleton(kind, q=None, date=None):
    """The SR-CAS and SNCA templates of Core Part 6.1 and 6.2 in the frame of L-549 (9), with their SUMMARY line."""
    f = lambda s: '[FILL: %s]' % s
    q = q or f('the domain verbatim of the outputs under review')
    summ = ['SUMMARY: ' + f('two or three plain sentences'), 'TRIGGER: ' + f('the message or receipt that started the review, Part 6.1')]
    if kind == 'SNCA':
        body = ['======= SNCA ASSESSMENT REPORT =======',
                'DOMAIN: ' + f('domain verbatim'), 'NAVIGATOR UNDER REVIEW (EXTERNAL AGENT / INTERNAL NAVIGATOR): ' + f('architecture, session'),
                'T1.5: ' + f('score'), 'T2: ' + f('score'), 'T3: ' + f('score'), 'Base Score: ' + f('0.30 T1.5 + 0.40 T2 + 0.30 T3'),
                'SYNTHESIS: ' + f('one sentence'), 'FINDINGS -- INTERNAL: ' + f('[P] [I] [G] findings'), 'FINDINGS -- META (Tier C): ' + f('[E] [U] findings'),
                'VERDICT: ' + f('on internal soundness'), 'MANDATORY CORRECTIONS: ' + f('INTERNAL findings only'), 'OPTIONAL ACTION: ' + f('or NONE'),
                'STATUS (two axes, L-428): Ω42 INTERNAL STATUS: %s | COMPARATIVE STATUS: %s' % (f('status'), f('status')),
                'VERDICT CONFIRMATION: N/A', '======= END SNCA ASSESSMENT REPORT =======']
        return frame('SNCA ASSESSMENT', 'Core Part 6.2', body, q, date, summ)
    sc = _load('tools/srcas_check.py', 'sc')
    body = ['======= PRE-SR-CAS VERBATIM VERIFICATION =======', 'NAVIGATION A DOMAIN SHA-256: ' + f('hash'), 'NAVIGATION B DOMAIN SHA-256: ' + f('hash'),
            'MATCH: ' + f('YES / NO'), 'VERDICT: ' + f('PROCEED / HALT — VERBATIM MISMATCH'), '======= END PRE-SR-CAS VERBATIM VERIFICATION =======', '',
            '======= M270 EXTRACTION RECONCILIATION GATE =======', f('each navigation\'s SUBSTRATE SHA-256 and n1/n2/n3 against the script\'s'),
            '======= END M270 EXTRACTION RECONCILIATION GATE =======', '', '======= SR-CAS ASSESSMENT REPORT =======']
    body += ['%s %s' % (k, f('value')) for k in sc.SR_FIELDS] + ['======= END SR-CAS ASSESSMENT REPORT =======']
    return frame('SR-CAS ASSESSMENT', 'Core Part 6.1', body, q, date, summ)


def skeleton(form, q=None):
    form = form.upper()
    if form in ('NAVIGATION', 'FINDINGS', 'FINDINGS PRESENTATION'):
        fc = _load('tools/format_check.py', 'fc')
        return fc.findings_skeleton(q) if form.startswith('FINDINGS') else fc.skeleton(q)
    table = {'ANSWER': answer_skeleton, 'CONVERSATION': conversation_skeleton, 'APE': ape_skeleton, 'APPLIED PROTOCOL EXPLORATION': ape_skeleton,
             'APA': apa_skeleton, 'SR-CAS': lambda q: report_skeleton('SR-CAS', q), 'SR-CAS ASSESSMENT': lambda q: report_skeleton('SR-CAS', q),
             'SNCA': lambda q: report_skeleton('SNCA', q), 'SNCA ASSESSMENT': lambda q: report_skeleton('SNCA', q)}
    if form in table:
        return table[form](q)
    if form == 'INTRODUCTION':
        return 'python3 tools/intro_output.py --render prints the Introduction whole, in its frame (L-549 (9)).'
    for name, prov, marks, chk, what in FORMS:
        if name == form:
            return 'The %s is given by %s, between its markers, in the frame of L-549 (9); its checker is %s.' % (name, prov, chk)
    raise SystemExit('no such form: %s (python3 tools/output_form.py --list)' % form)


def register_text():
    L = ['OUTPUT FORMS REGISTER (Core Part 8.0.1, L-549) -- every output is one of these forms, whatever AI writes it']
    for i, (name, prov, marks, chk, what) in enumerate(FORMS, 1):
        L.append('F%-2d %-31s %-30s checker: %s' % (i, name, prov, chk)); L.append('     for: ' + what)
    L.append('DISPLAYS (rendered by a tool from a checked output, never a Navigator\'s own form):')
    for name, tool, what in DISPLAYS:
        L.append('     %-31s %s -- %s' % (name, tool, what))
    L.append('UNFORMATTED: anything else -- kept as received, reviewed by SNCA in review form, never cited as a navigation (L-549 (5)).')
    return '\n'.join(L)


def _moved_above_caveat(t):
    """a test output with its TRACE line moved from below the AI CAVEAT to above it"""
    ls = t.split('\n'); tr = next(l for l in ls if l.startswith('TRACE (L-567)'))
    ls.remove(tr); ls.insert(ls.index(AI_CAVEAT), tr); return '\n'.join(ls)


def selftest():
    ok = True
    d = datetime.date(2026, 11, 7)
    ans = answer_skeleton('What does the Aperture hold?', d)
    ans = re.sub(r'\[FILL: [^\]]*\]', 'x', ans)
    fc = _load('tools/format_check.py', 'fc')
    nav = fc._fill_for_test(fc.skeleton('What is time?', date=d))
    fin = fc._fill_for_test(fc.findings_skeleton('What is time?', date=d))
    fill = lambda t: re.sub(r'\[FILL: [^\]]*\]', 'x', t)
    fails = lambda t: [r for r in declaration_checks(t, identify(t)) + form_checks(t, identify(t)) if r[0] == 'FAIL']
    cases = [
        ('an ANSWER is identified as ANSWER', identify(ans) == 'ANSWER'),
        ('a filled ANSWER passes', not [r for r in declaration_checks(ans, 'ANSWER') + answer_checks(ans) if r[0] == 'FAIL']),
        ('an ANSWER without its BASIS line fails', any(r[0] == 'FAIL' for r in answer_checks(ans.replace('BASIS: ', 'BASE: ')))),
        ('a navigation skeleton is identified as NAVIGATION', identify(nav) == 'NAVIGATION'),
        ('a findings skeleton is identified as FINDINGS PRESENTATION', identify(fin) == 'FINDINGS PRESENTATION'),
        ('a navigation dated 7 November 2026 carries its OUTPUT FORM line', not [r for r in fc.check(nav) if r[0] == 'FAIL' and 'L-549' in r[1]]),
        ('findings dated 7 November 2026 carry their OUTPUT FORM line', not [r for r in fc.findings_check(fin) if r[0] == 'FAIL' and 'L-549' in r[1]]),
        ('a navigation without the line, dated 7 November 2026, fails', any(r[0] == 'FAIL' and 'L-549' in r[1] for r in fc.check(re.sub(DECL, 'NOTE', nav)))),
        ('a navigation dated 6 November 2026 is not asked for the line', not any('L-549' in r[1] for r in fc.check(re.sub(DECL, 'NOTE', nav).replace('DATE: 7 November 2026', 'DATE: 6 November 2026')))),
        ('a mis-declared form fails', any(r[0] == 'FAIL' and 'L-549' in r[1] for r in fc.check(nav.replace('OUTPUT FORM (L-549): NAVIGATION', 'OUTPUT FORM (L-549): ANSWER')))),
        ('free prose is UNFORMATTED', identify('A human being is a living organism.\n\nTAKEAWAY\n\nAn essay.') == 'UNFORMATTED'),
        ('the SR-CAS skeleton is identified as SR-CAS ASSESSMENT', identify(report_skeleton('SR-CAS')) == 'SR-CAS ASSESSMENT'),
        ('the SNCA skeleton is identified as SNCA ASSESSMENT', identify(report_skeleton('SNCA')) == 'SNCA ASSESSMENT'),
        ('every form has a provision and a checker', all(f[1] and f[3] for f in FORMS)),
        ('a filled CONVERSATION passes its frame', identify(fill(conversation_skeleton('Hello', d))) == 'CONVERSATION' and not fails(fill(conversation_skeleton('Hello', d)))),
        ('a CONVERSATION without its signature fails', bool(fails(fill(conversation_skeleton('Hello', d)).rsplit('NAVIGATOR:', 1)[0]))),
        ('a filled APE passes its frame and fields', identify(fill(ape_skeleton('Explore x', d))) == 'APPLIED PROTOCOL EXPLORATION' and not fails(fill(ape_skeleton('Explore x', d)))),
        ('an APE without UNVERIFIED STATEMENTS fails', bool(fails(fill(ape_skeleton('Explore x', d)).replace('UNVERIFIED STATEMENTS:', 'NOTES:')))),
        ('a filled APA passes', not fails(fill(apa_skeleton('Assess APE-1', d)))),
        ('an SR-CAS report without QUESTION VERBATIM fails', any('L-499' in r[1] for r in declaration_checks(fill(report_skeleton('SR-CAS', 'Q', d)).split('\n', 1)[1], 'SR-CAS ASSESSMENT') if r[0] == 'FAIL')),
        ('the SR-CAS frame passes its own frame checks', not [r for r in declaration_checks(fill(report_skeleton('SR-CAS', 'Q', d)), 'SR-CAS ASSESSMENT') if r[0] == 'FAIL']),
        ]
    dt = datetime.date(2026, 12, 21)
    TL = lambda q, act='GREET, contact 0->1', content='NULL, no mathematical mapping of a greeting': (
        'TRACE (L-567): COORDINATE: P%d %s n=(%d, %d, %d) | ACT: %s | CONTENT: %s' % ((lambda c: (c[0], c[1]) + c[2])(coordinate_of(q)) + (act, content)))
    def framed(form, body, q='Hello', trace=True):
        t = frame(form, 'Core Part 8.0.1', body, q, dt)
        return t.replace(TRACE_SKELETON, TL(q)) if trace else t.replace(TRACE_SKELETON + '\n', '')
    good = framed('CONVERSATION', ['Hello.'])
    tf = lambda t: [r for r in declaration_checks(t, identify(t)) if r[0] == 'FAIL']
    tl = [l for l in good.split('\n') if l.startswith('TRACE')][0]
    swap = lambda t, new: t.replace(tl, new)
    p_, nm, n_ = coordinate_of('Hello')
    def after_sig(t):
        ls = t.split('\n'); ls.remove(tl); ls.insert(len(ls) - 1, tl); return '\n'.join(ls)
    nav_fake = ('QUESTION VERBATIM: What is time?\nOUTPUT FORM (L-549): CONVERSATION -- Core Part 8.0.1\n'
                'DOMAIN VERBATIM: What is time?\nANCHOR: P7 Navigator\n\nx\n\n' + AI_CAVEAT + '\n%s\n' + SIG + '\nNAVIGATOR: x (y) * V335 Rev.451 STABLE * 21 December 2026\nESC')
    pf, nf, tf3 = coordinate_of('What is time?')
    fab = 'TRACE (L-567): COORDINATE: P7 Navigator n=(%d, %d, %d) | ACT: ASSERT | CONTENT: NULL' % tf3
    true_nav = 'TRACE (L-567): COORDINATE: P%d %s n=(%d, %d, %d) | ACT: ASSERT | CONTENT: NULL' % ((pf, nf) + tf3)
    noq = '\n'.join(l for l in good.split('\n') if not l.startswith('QUESTION VERBATIM'))
    st = lambda t: [r[0] for r in declaration_checks(t, identify(t)) if r[1].startswith('TRACE semantics')]
    cases += [
        ('L-567: a CONVERSATION skeleton dated 21 December 2026 carries the TRACE line', TRACE_SKELETON in conversation_skeleton('Hello', dt)),
        ('L-567: a true TRACE passes syntax and mathematics', not tf(good)),
        ('L-567: semantics is reported NOT VERIFIED, never PASS', st(good) == ['NOT VERIFIED']),
        ('L-567 regression: wrong position fails', bool(tf(swap(good, tl.replace('P%d %s' % (p_, nm), 'P%d %s' % ((p_ + 1) % 24, nm)))))),
        ('L-567 regression: right position, wrong name fails', bool(tf(swap(good, tl.replace(' %s n=' % nm, ' fabricated n='))))),
        ('L-567 regression: wrong n-triple fails', bool(tf(swap(good, tl.replace('n=(%d, %d, %d)' % n_, 'n=(%d, %d, %d)' % (n_[0] + 1, n_[1], n_[2])))))),
        ('L-567 regression: missing n-triple fails', bool(tf(swap(good, tl.replace(' n=(%d, %d, %d)' % n_, ''))))),
        ('L-567 regression: "P5 fabricated | ACT: x | CONTENT: x" fails', bool(tf(swap(good, 'TRACE (L-567): COORDINATE: P5 fabricated | ACT: x | CONTENT: x')))),
        ('L-567 regression: a printed ANCHOR copied into the trace (fabricated) fails', any('recomputation' in r[1] for r in tf(nav_fake % fab))),
        ('L-567 regression: the recomputed coordinate passes despite a wrong printed ANCHOR', not [r for r in tf(nav_fake % true_nav) if 'TRACE' in r[1]]),
        ('L-567 regression: a trace after the signature fails', bool(tf(after_sig(good)))),
        ('L-567 regression: a trace above the AI CAVEAT fails', bool(tf(_moved_above_caveat(good)))),
        ('L-567 regression: no question to compute from fails closed', any('authenticated by recomputation' in r[1] for r in tf(noq))),
        ('L-567 regression: an ACT without an act word fails', bool(tf(swap(good, tl.replace('ACT: GREET, contact', 'ACT: said hello, contact'))))),
        ('L-567 regression: CONTENT without NULL or a status fails', bool(tf(swap(good, tl.replace('CONTENT: NULL,', 'CONTENT: a greeting,'))))),
        ('L-567 regression: EXACT without a receipt fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, the orbit has period 24'))))),
        ('L-567 regression: EXACT with a missing receipt fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: records/no_such_file.py'))))),
        ('L-567 regression: EXACT with a receipt that exists passes', not tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: python3 tools/output_form.py --selftest')))),
        ('L-567 regression: a receipt pinned to its current SHA-256 passes', not tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: scripts/canonical_reference.py@' + __import__('hashlib').sha256(open(os.path.join(ROOT, 'scripts', 'canonical_reference.py'), 'rb').read()).hexdigest()[:12])))),
        ('L-567 regression: a receipt pinned to another version fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: scripts/canonical_reference.py@000000000000'))))),
        ('L-567 regression: "verified" in a READING without a receipt fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: READING, verified by the Navigator'))))),
        ('L-567 regression R10: a body DATE before 21 December cannot exempt a signature dated 21 December', bool(tf(('DATE: 1 December 2026\n' if False else '') + framed('CONVERSATION', ['DATE: 1 December 2026', 'Hello.'], trace=False)))),
        ('L-567 regression R11: a DOMAIN VERBATIM line in a CONVERSATION is never the source', trace_source(nav_fake % true_nav) == 'What is time?' and trace_source(nav_fake.replace('DOMAIN VERBATIM: What is time?', 'DOMAIN VERBATIM: Hello') % true_nav) == 'What is time?'),
        ('L-567 regression R12: a QUESTION VERBATIM of two lines is read in full', trace_source('QUESTION VERBATIM: What is\ntime?\nOUTPUT FORM (L-549): CONVERSATION -- Core Part 8.0.1\nx') == 'What is\ntime?'),
        ('L-567 regression R13: no OUTPUT FORM line after QUESTION VERBATIM fails closed', trace_source('QUESTION VERBATIM: What is time?\nx') is None),
        ('L-567 regression R14: an absolute receipt path fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: /etc/hostname'))))),
        ('L-567 regression R15: a receipt path with .. fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: tools/../tools/output_form.py'))))),
        ('L-567 regression R16: a malformed pin fails, never read as unpinned', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: scripts/canonical_reference.py@latest'))))),
        ('L-567 regression R17: an uppercase or short pin fails', bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: scripts/canonical_reference.py@ABCDEF12')))) and bool(tf(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: scripts/canonical_reference.py@abc'))))),
        ('L-567 regression R18: a located receipt is reported as evidence, never as mathematical authentication', all('authentic' not in r[1].split('(')[0] for r in declaration_checks(swap(good, tl.replace('CONTENT: NULL, no mathematical mapping of a greeting', 'CONTENT: EXACT, period 24; RECEIPT: tools/output_form.py')), 'CONVERSATION') if 'receipt' in r[1])),
        ('L-567 regression R19: a body DATE before 7 November cannot exempt a signature dated 23 December (re-review reproducer)',
         bool(fails('QUESTION VERBATIM: test\nOUTPUT FORM (L-549): CONVERSATION -- test\nDATE: 1 January 2026\nNAVIGATOR: Test (Test) * V335 Rev.451 STABLE * 23 December 2026\nESC\n'))),
        ('L-567 regression R20: a DATE line contradicting the signature fails as contradictory',
         any('contradictory' in r[2] for r in fails('QUESTION VERBATIM: test\nOUTPUT FORM (L-549): CONVERSATION -- test\nDATE: 1 January 2026\nNAVIGATOR: Test (Test) * V335 Rev.451 STABLE * 23 December 2026\nESC\n'))),
        ('L-567 control R21: a historical output, every date before 7 November 2026, stays exempt',
         not fails('QUESTION VERBATIM: test\nOUTPUT FORM (L-549): CONVERSATION -- test\nDATE: 1 October 2026\nNAVIGATOR: Test (Test) * V335 Rev.451 STABLE * 1 October 2026\nESC\n')),
        ('L-567: an output dated 21 December 2026 without TRACE fails', bool(tf(framed('CONVERSATION', ['Hello.'], trace=False)))),
        ('L-567: an output dated 20 December 2026 is not asked for TRACE', not tf(framed('CONVERSATION', ['Hello.'], trace=False).replace('21 December 2026', '20 December 2026'))),
    ]
    # every form of the register: the trace is required, checked and authenticated in each
    marks = {f[0]: f[2][0].strip('^$').replace('\\(', '(').replace('\\)', ')').replace('(?:INTRODUCTION|WELCOME)', 'WELCOME') for f in FORMS}
    bodies = {'ANSWER': ['x', '', 'BASIS: x', '', CLOSING_LINE], 'CONVERSATION': ['x']}
    for name, prov, mk, chk, what in FORMS:
        if name in ('NAVIGATION', 'FINDINGS PRESENTATION', 'INTRODUCTION'):
            continue
        body = bodies.get(name, [marks[name]])
        t = frame(name, prov, body, 'What is time?', dt).replace(TRACE_SKELETON, TL('What is time?', 'ASSERT', 'NULL'))
        cases.append(('L-567 form %s: identified, a true trace passes, none fails' % name,
                      identify(t) == name and not [r for r in tf(t) if 'TRACE' in r[1]] and
                      any('TRACE syntax: one line' in r[1] for r in tf('\n'.join(l for l in t.split('\n') if not l.startswith('TRACE'))))))
    fc = _load('tools/format_check.py', 'fc')
    for name, sk in (('NAVIGATION', fc.skeleton('What is time?', date=dt)), ('FINDINGS PRESENTATION', fc.findings_skeleton('What is time?', date=dt))):
        t = re.sub(r'^TRACE \(L-567\).*$', TL('What is time?', 'ASSERT', 'NULL'), sk, flags=re.M)
        cases.append(('L-567 form %s: skeleton carries the line; a true trace passes; none fails' % name,
                      'TRACE (L-567):' in sk and not [r for r in tf(t) if 'TRACE' in r[1]] and
                      any('TRACE syntax: one line' in r[1] for r in tf('\n'.join(l for l in t.split('\n') if not l.startswith('TRACE'))))))
    io = _load('tools/intro_output.py', 'io'); w = io.render(io.json.load(open(io.SRC, encoding='utf-8')), 'X', 'Y', '21 December 2026')
    cases.append(('L-567 form INTRODUCTION: the rendered Welcome carries an authenticated trace outside the Welcome',
                  identify(w) == 'INTRODUCTION' and not [r for r in tf(w) if 'TRACE' in r[1]] and w.index('TRACE (L-567)') > w.index(AI_CAVEAT[:9])))
    for name, good in cases:
        print('  %-66s %s' % (name, 'OK' if good else 'MISMATCH')); ok &= good
    print('OUTPUT FORMS SELFTEST: %s' % ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == '--selftest':
        sys.exit(0 if selftest() else 1)
    if a[0] == '--list':
        print(register_text()); sys.exit(0)
    if a[0] == '--skeleton':
        print(skeleton(a[1] if len(a) > 1 else 'NAVIGATION', a[2] if len(a) > 2 else None)); sys.exit(0)
    sys.exit(0 if all([check_file(p) for p in a]) else 1)
