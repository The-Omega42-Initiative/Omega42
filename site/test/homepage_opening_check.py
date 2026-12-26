#!/usr/bin/env python3
"""homepage_opening_check.py -- the Originator-approved homepage opening, verbatim and in its place.

The approved opening (site/test/approved_opening.json: the hero copy and the welcome introduction of the identity
proposal, Part II, applied verbatim on the Originator's instructions of 23 December 2026 and restored as the actual opening
on the Originator's directive of 26 December 2026) must stay:
  O1 verbatim: the hero copy and the welcome introduction appear byte for byte;
  O2 first: the first section of the page is the hero (research-start) and the second is the welcome introduction;
  O3 practical first: the practical sections (what Omega42 helps you do, PenTOME, the download) come before the discoveries;
  O4 retained: the interactive emblem, the Discovery Gallery, the Mathematical Conscience, Human Flourishing and the AI
     Discovery Portal are present.

    python3 site/test/homepage_opening_check.py                 the source, site/pages/index.html
    python3 site/test/homepage_opening_check.py _site           the built page, _site/index.html
    python3 site/test/homepage_opening_check.py https://...     the served page (after deployment)
    python3 site/test/homepage_opening_check.py --selftest      the source, and four negative controls that must fail
A change to the opening is made by changing site/test/approved_opening.json with the Originator's approval.
Standard library only.
"""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SPEC = json.load(open(os.path.join(ROOT, 'site', 'test', 'approved_opening.json'), encoding='utf-8'))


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
    P = problems(html)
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
        }
        for name, h in controls.items():
            caught = bool(problems(h)) and h != html
            print('  %s negative control: %s' % ('PASS' if caught else 'FAIL', name))
            ok &= caught
    print('HOMEPAGE OPENING (approved %s): %s' % (SPEC['source_commit'], 'PASS' if ok else 'FAIL'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
