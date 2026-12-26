#!/usr/bin/env python3
"""static_content_check.py -- essential information is in the HTML as served, without JavaScript (progressive enhancement;
the Originator's directive of 26 December 2026; CB-912).

    python3 site/test/static_content_check.py _site
  S1 the Discovery Gallery: every exhibit's title and statement (assets/gallery.json, resolved through
     assets/discoveries.json) is in gallery.html with every <script> removed;
  S2 the homepage: the approved opening (site/test/approved_opening.json) and every headline discovery title are in
     index.html without scripts;
  S3 key pages carry their text without scripts: index, for-ai, tome, gallery, research-index, discovery-edition and
     fibonacci each have at least 300 words in <main>.
  S4 the list of pages under 120 words without scripts is printed for review (information, not a failure: some pages are
     interactive instruments by design).
Standard library only.
"""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = sys.argv[1] if len(sys.argv) > 1 else '_site'


def static(name):
    t = open(os.path.join(SITE, name), encoding='utf-8').read()
    return re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)


def words(t):
    m = re.search(r'<main[^>]*>(.*?)</main>', t, re.S)
    return len(html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1) if m else t)).split())


P = []
dsc = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'site', 'assets', 'discoveries.json'), encoding='utf-8'))['discoveries']}
gal = json.load(open(os.path.join(ROOT, 'site', 'assets', 'gallery.json'), encoding='utf-8'))['exhibits']
g = html.unescape(static('gallery.html'))
for e in gal:
    h = dsc.get(e['ref'])
    for part in ((h['title'], h['statement']) if h else (e['title'], e['statement'])):
        if part not in g:
            P.append('S1 gallery exhibit %s: text not in the static HTML: %s' % (e['ref'], part[:60]))
home = static('index.html')
spec = json.load(open(os.path.join(ROOT, 'site', 'test', 'approved_opening.json'), encoding='utf-8'))
for k in ('hero_copy_html', 'welcome_intro_html'):
    if spec[k] not in home:
        P.append('S2 homepage: %s not in the static HTML' % k)
hu = html.unescape(re.sub(r'<[^>]+>', ' ', home))
for i, x in dsc.items():
    t = re.sub(r'\s+', ' ', x['title'].replace('->', '→').replace('*', '·'))
    if re.sub(r'[\^()]', '', t)[:30] not in re.sub(r'[\^()]', '', re.sub(r'\s+', ' ', hu)):
        P.append('S2 homepage: discovery %s title not in the static HTML' % i)
for k in ('index', 'for-ai', 'tome', 'gallery', 'research-index', 'discovery-edition', 'fibonacci'):
    n = words(static(k + '.html'))
    if n < 300:
        P.append('S3 %s.html has %d words without scripts' % (k, n))
low = sorted((words(static(os.path.basename(f))), os.path.basename(f)) for f in glob.glob(os.path.join(SITE, '*.html')))
low = [x for x in low if x[0] < 120]
for p in P:
    print('  FAIL ' + p)
print('  INFO S4 %d pages under 120 words without scripts: %s' % (len(low), ', '.join(n for w, n in low)))
print('STATIC CONTENT (progressive enhancement): %d gallery exhibits, %d headline discoveries | %s' % (len(gal), len(dsc), 'FAIL' if P else 'PASS'))
sys.exit(1 if P else 0)
