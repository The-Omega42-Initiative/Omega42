#!/usr/bin/env python3
"""homepage_opening_check.py -- the Originator-approved homepage opening, verbatim and in its place.

The approved opening (site/test/approved_opening.json: the hero copy and the welcome introduction of the identity
proposal, Part II, applied verbatim on the Originator's instructions of 23 December 2026 and restored as the actual opening
on the Originator's directive of 26 December 2026) must stay:
  O1 verbatim: the hero copy and the welcome introduction appear byte for byte;
  O2 first: the first section of the page is the hero (research-start) and the second is the welcome introduction;
  O3 practical first: the practical sections (what Omega42 helps you do, PenTOME, the download) come before the discoveries;
  O4 retained: the interactive emblem, the Discovery Gallery, the Mathematical Conscience, Human Flourishing and the AI
     Discovery Portal are present;
  O5 unique identifiers: no id attribute occurs twice on the page (ChatGPT's review of PR #103);
  O6 not hidden: neither the hero nor the welcome introduction is inside <noscript>, <template> or a closed <details>,
     carries hidden, aria-hidden="true" or an inline display:none, visibility:hidden or opacity:0, or is the target of a
     rule in the page's own <style> blocks that hides it;
  O7 fixture integrity: the SHA-256 of the fixture's content (hero, introduction, section order, required sections) equals
     PINNED below and the content_sha256 of the fixture's latest approval entry, so the reference cannot change silently:
     changing it means changing all three, with the Originator's approval quoted in the new entry;
  O8 authorization (kept apart from integrity): the latest approval entry names a preserved historical approval receipt
     (site/test/approval_receipts/), whose SHA-256 equals the entry's receipt_sha256, which names the same content hash
     and quotes the approved headline. O7 says the fixture is unchanged; O8 says that content is the approved content.
The rendered layout (the opening on the first screen, no horizontal overflow, the hero and introduction visible) is checked
in a browser by site/test/homepage_layout_check.mjs.

    python3 site/test/homepage_opening_check.py                 the source, site/pages/index.html
    python3 site/test/homepage_opening_check.py _site           the built page, _site/index.html
    python3 site/test/homepage_opening_check.py https://...     the served page (after deployment)
    python3 site/test/homepage_opening_check.py --selftest      the source, and twelve negative controls that must fail
A change to the opening is made by changing site/test/approved_opening.json with the Originator's approval.
Standard library only.
"""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPEC = json.load(open(os.path.join(ROOT, 'site', 'test', 'approved_opening.json'), encoding='utf-8'))
PINNED = '83405c03cd058764247c4b89cbf3fe7754f91bd7d7fe610582fbeb6ae65938bd'
CONTENT_KEYS = ['hero_copy_html', 'welcome_intro_html', 'first_sections', 'practical_before', 'required']
HIDE = re.compile(r'display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0(?![.\d])', re.I)


def content_sha(spec):
    import hashlib
    return hashlib.sha256(json.dumps({k: spec[k] for k in CONTENT_KEYS}, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def fixture_problems(spec):
    h = content_sha(spec)
    out = []
    if h != PINNED:
        out.append('O7 the fixture content %s differs from the pinned %s' % (h[:12], PINNED[:12]))
    if not spec.get('approvals') or spec['approvals'][-1].get('content_sha256') != h:
        out.append('O7 the latest approval entry does not name the fixture content %s' % h[:12])
    return out + receipt_problems(spec, h)


def receipt_problems(spec, h, read=None):
    import hashlib
    a = (spec.get('approvals') or [{}])[-1]
    path = a.get('receipt')
    if not path:
        return ['O8 the latest approval entry names no approval receipt']
    try:
        raw = read(path) if read else open(os.path.join(ROOT, path), 'rb').read()
    except OSError:
        return ['O8 the approval receipt %s is missing' % path]
    out = []
    if hashlib.sha256(raw).hexdigest() != a.get('receipt_sha256'):
        out.append('O8 the approval receipt differs from the SHA-256 the approval entry records')
    text = raw.decode('utf-8')
    if h not in text:
        out.append('O8 the approval receipt does not name the content hash %s' % h[:12])
    if 'A new way to explore existence.' not in text or 'A new way for intelligence to discover.' not in text:
        out.append('O8 the approval receipt does not quote the approved headline')
    return out


def hidden_problems(html):
    out = []
    for name, frag in (('hero', SPEC['hero_copy_html']), ('welcome introduction', SPEC['welcome_intro_html'])):
        i = html.find(frag)
        if i < 0:
            continue
        before = html[:i]
        for tag in ('noscript', 'template'):
            if before.count('<' + tag) > before.count('</' + tag + '>'):
                out.append('O6 the %s is inside <%s>' % (name, tag))
        opened = [m for m in re.finditer(r'<details\b([^>]*)>', before)]
        if len(opened) > before.count('</details>') and not re.search(r'\bopen\b', opened[-1].group(1)):
            out.append('O6 the %s is inside a closed <details>' % name)
        sid = 'research-start' if name == 'hero' else 'welcome-intro'
        m = re.search(r'<section\b[^>]*\bid="%s"[^>]*>' % sid, html)
        tags = [m.group(0)] if m else []
        tags += re.findall(r'<[a-z]+\b[^>]*>', frag)[:1]
        for tg in tags:
            if re.search(r'\shidden(\s|>|=)|aria-hidden="true"', tg) or HIDE.search(' '.join(re.findall(r'style="([^"]*)"', tg))):
                out.append('O6 the %s carries a hiding attribute: %s' % (name, tg[:80]))
    for css in re.findall(r'<style[^>]*>(.*?)</style>', html, re.S):
        for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
            if HIDE.search(body) and re.search(r'#research-start|#welcome-intro|\.omega-hero-copy|\.omega-research-hero(?![-\w])', sel):
                out.append('O6 a page style hides the opening: %s' % sel.strip()[:80])
    return out


def section_ids(html):
    return re.findall(r'<section\b[^>]*\bid="([^"]+)"', html)


def problems(html):
    out = []
    for key in ('hero_copy_html', 'welcome_intro_html'):
        if SPEC[key] not in html:
            out.append('O1 not verbatim: %s' % key)
    ids = section_ids(html)
    if ids[:len(SPEC['first_sections'])] != SPEC['first_sections']:
        out.append('O2 opening sections are %s, expected %s' % (ids[:2], SPEC['first_sections']))
    pb = SPEC['practical_before']
    if pb['before'] not in ids:
        out.append('O3 missing section %s' % pb['before'])
    else:
        for s in pb['sections']:
            if s not in ids or ids.index(s) > ids.index(pb['before']):
                out.append('O3 %s does not precede %s' % (s, pb['before']))
    for r in SPEC['required']:
        if not re.search(r'\bid="%s"' % re.escape(r), html):
            out.append('O4 missing %s' % r)
    seen = {}
    for i in re.findall(r'\sid="([^"]+)"', re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S)):
        seen[i] = seen.get(i, 0) + 1
    for i, n in sorted(seen.items()):
        if n > 1:
            out.append('O5 the identifier %s occurs %d times' % (i, n))
    out += hidden_problems(html)
    return out


def move_after(html, sid, after):
    m = re.search(r'<section\b[^>]*\bid="%s".*?</section>' % sid, html, re.S)
    h = html[:m.start()] + html[m.end():]
    n = re.search(r'<section\b[^>]*\bid="%s".*?</section>' % after, h, re.S)
    return h[:n.end()] + m.group(0) + h[n.end():]


def load(arg):
    if arg is None:
        return open(os.path.join(ROOT, 'site', 'pages', 'index.html'), encoding='utf-8').read()
    if arg.startswith('http'):
        req = urllib.request.Request(arg.rstrip('/') + '/index.html' if not arg.endswith('.html') else arg,
                                     headers={'User-Agent': 'Omega42-homepage-opening-check/1'})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode('utf-8')
    return open(os.path.join(arg, 'index.html'), encoding='utf-8').read()


def main():
    args = sys.argv[1:]
    self = '--selftest' in args
    args = [a for a in args if a != '--selftest']
    html = load(args[0] if args else None)
    P = fixture_problems(SPEC) + problems(html)
    for p in P:
        print('  FAIL ' + p)
    ok = not P
    if self:
        intro = SPEC['welcome_intro_html']
        controls = {
            'one word changed': html.replace('Bring your curiosity.', 'Bring your interest.', 1),
            'opening moved below the discoveries': html.replace(intro, '', 1).replace('<section class="stack" id="discoveries"', intro + '<section class="stack" id="discoveries"', 1),
            'Discovery Gallery removed': html.replace('id="gallery-feature"', 'id="x-feature"', 1),
            'download moved below the discoveries': move_after(html, 'navigator-download', 'discoveries'),
            'duplicate identifier': html.replace('<section class="stack" id="discoveries"', '<div id="welcome-intro"></div><section class="stack" id="discoveries"', 1),
            'introduction inside <noscript>': html.replace(intro, '<noscript>' + intro + '</noscript>', 1),
            'introduction hidden by a page style': html.replace('</style>', '#welcome-intro{display:none}</style>', 1),
            'introduction with aria-hidden': html.replace('<section class="stack" id="welcome-intro">', '<section class="stack" id="welcome-intro" aria-hidden="true">', 1),
        }
        for name, h in controls.items():
            caught = bool(problems(h)) and h != html
            print('  %s negative control: %s' % ('PASS' if caught else 'FAIL', name))
            ok &= caught
        bad = dict(SPEC); bad['hero_copy_html'] = SPEC['hero_copy_html'].replace('explore', 'examine', 1)
        caught = bool(fixture_problems(bad))
        print('  %s negative control: fixture changed without approval' % ('PASS' if caught else 'FAIL'))
        ok &= caught
        h = content_sha(SPEC); rp = SPEC['approvals'][-1]['receipt']
        real = open(os.path.join(ROOT, rp), 'rb').read()
        for name, read in (('approval receipt edited', lambda p: real.replace(b'verbatim', b'loosely', 1)),
                           ('approval receipt removed', lambda p: (_ for _ in ()).throw(OSError(p)))):
            caught = bool(receipt_problems(SPEC, h, read))
            print('  %s negative control: %s' % ('PASS' if caught else 'FAIL', name))
            ok &= caught
        nore = dict(SPEC); nore['approvals'] = [dict(SPEC['approvals'][-1], receipt=None)]
        caught = bool(receipt_problems(nore, h))
        print('  %s negative control: approval without a receipt' % ('PASS' if caught else 'FAIL'))
        ok &= caught
    print('HOMEPAGE OPENING (approved %s): %s' % (SPEC['source_commit'], 'PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
