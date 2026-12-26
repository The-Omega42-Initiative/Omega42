"""CB-911: which pages of the built website carry their content only through JavaScript (external-access category 4).

    python3 records/cobuilder/cb911/js_dependency_audit.py SITE_DIR REPO_ROOT > records/cobuilder/cb911/js_dependency_audit.txt
An AI retrieval tool that does not run scripts reads the HTML as served. For every page this counts the words of text in
<main> with every <script> and <style> removed, and lists the pages under a threshold of 120 words. It then tests the
Discovery Gallery directly: whether the text of each exhibit (site/assets/gallery.json, resolved through the headline
register) appears in the static HTML. Standard library only.
"""
import glob, html, json, os, re, sys
SITE, ROOT = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(glob.glob(os.path.join(SITE, '*.html'))):
    t = open(f, encoding='utf-8').read()
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
    m = re.search(r'<main[^>]*>(.*?)</main>', body, re.S)
    words = len(html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1) if m else body)).split())
    js = [s for s in re.findall(r'<script[^>]*src="([^"]+)"', t) if not s.endswith(('site.js', 'omega-visuals.js'))]
    rows.append((words, os.path.basename(f), js))
low = [r for r in rows if r[0] < 120]
print('JS DEPENDENCY AUDIT: %d pages; %d under 120 words of text without scripts' % (len(rows), len(low)))
for w, n, js in low:
    print('  %5d  %-44s %s' % (w, n, ', '.join(js) or '(no page script)'))
static = open(os.path.join(SITE, 'gallery.html'), encoding='utf-8').read()
static = re.sub(r'<script[^>]*>.*?</script>', ' ', static, flags=re.S)
g = json.load(open(os.path.join(ROOT, 'site', 'assets', 'gallery.json'), encoding='utf-8'))
E = g['exhibits'] if isinstance(g, dict) else g
found = sum(1 for e in E if str(e.get('value', ''))[:40] and str(e.get('value', ''))[:40] in static)
print('DISCOVERY GALLERY: %d exhibits; %d with their text in the static HTML (the rest are rendered by gallery.js)' % (len(E), found))
for k in ('index.html', 'for-ai.html', 'tome.html', 'research-index.html', 'gallery.html', 'mathematical-atlas.html'):
    r = [x for x in rows if x[1] == k]
    if r:
        print('  key page %-24s %6d words without scripts' % (k, r[0][0]))
