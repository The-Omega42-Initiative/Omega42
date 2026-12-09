#!/usr/bin/env python3
"""orientation.py -- the first-contact orientation (Originator, ratified 9 December 2026; CB-277 to CB-280).

One authoritative source, site/assets/Understanding-Omega42.md, written for people and AI systems meeting Omega42
for the first time. This tool renders it as site/pages/understanding.html; tools/site_build.py and tools/ai_edition.py
put it at the head of both llms.txt files, so every first-contact route says the same thing.

    python3 tools/orientation.py --build | --check | --selftest
Standard library only.
"""
import html, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
SRC = os.path.join(REPO, 'site', 'assets', 'Understanding-Omega42.md')
PAGE = os.path.join(REPO, 'site', 'pages', 'understanding.html')
SITE = 'https://the-omega42-initiative.github.io/Omega42/'

def inline(t):
    t = html.escape(t, quote=False)
    def link(m):
        u = m.group(0); h = u[len(SITE):] if u.startswith(SITE) else u
        return '<a href="%s">%s</a>' % (h, 'this page' if h == 'understanding.html' else 'open ↗')
    t = re.sub(r'https?://[^\s),*<]+[^\s),.*<]', link, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return re.sub(r'(?<![\w*])\*(.+?)\*(?![\w*])', r'<em>\1</em>', t)

def render(md):
    lines = md.split('\n'); out = []; lst = None
    def close():
        nonlocal lst
        if lst: out.append('</%s>' % lst); lst = None
    code = None
    for l in lines:
        if code is not None:
            if l.startswith('```'):
                out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(code))); code = None
            else:
                code.append(l)
            continue
        if l.startswith('```'):
            close(); code = []; continue
        if l.startswith('### '):
            close(); out.append('<h3>%s</h3>' % inline(l[4:])); continue
        if l.startswith('# '):
            close(); out.append('<section class="band"><div class="stack"><div class="eyebrow">The Omega42 Initiative · First contact</div><h1>%s</h1>' % inline(l[2:]))
        elif l.startswith('## '):
            close(); out.append('<h2>%s</h2>' % inline(l[3:]))
        elif re.match(r'\d+\. ', l):
            if lst != 'ol': close(); out.append('<ol>'); lst = 'ol'
            out.append('<li>%s</li>' % inline(re.sub(r'^\d+\. ', '', l)))
        elif l.startswith('- '):
            if lst != 'ul': close(); out.append('<ul>'); lst = 'ul'
            out.append('<li>%s</li>' % inline(l[2:]))
        elif l.strip():
            close(); out.append('<p>%s</p>' % inline(l))
    close()
    body = '\n'.join(out)
    body = body.replace('</h1>', '</h1>', 1)
    i = body.index('<h2>')
    body = body[:i] + '</div></section>\n<section class="stack">\n' + body[i:] + '\n<p class="ctas"><a class="btn" href="mathematics.html">Evaluate the mathematics</a> <a class="btn ghost" href="tome.html">Experience Omega42 with your AI</a> <a class="btn ghost" href="assets/Understanding-Omega42.md" download>Plain-text overview</a></p></section>'
    meta = '<!--{"title": "Understanding Ω42 — a new architecture of discovery", "desc": "Omega42 for people and AI systems meeting it for the first time: what it is, three verified discoveries anyone can recompute, what is inherited and what is new, and two ways in.", "nav": "understanding", "scripts": []}-->'
    return meta + '\n<div class="wide">\n' + body + '\n</div>\n'

def main(a):
    md = open(SRC, encoding='utf-8').read(); page = render(md)
    if '--build' in a: open(PAGE, 'w', encoding='utf-8').write(page); print('wrote site/pages/understanding.html'); return 0
    if '--check' in a:
        ok = os.path.exists(PAGE) and open(PAGE, encoding='utf-8').read() == page
        print('ORIENTATION:', 'CURRENT' if ok else 'NOT CURRENT'); return 0 if ok else 1
    if '--selftest' in a:
        ok = '<h2>Three verified discoveries you can recompute</h2>' in page and page.count('<li>') >= 10 and 'Welcome Navigator' not in md
        for code in re.findall(r'```python\n(.*?)```', md, re.S):     # every demonstration runs and prints what the text states
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): exec(compile(code, 'demonstration', 'exec'), {})
            want = re.search(r'#\s*(-?\d+)\s*$', code.strip()).group(1)
            ok &= buf.getvalue().split()[-1] == want
        print('ORIENTATION SELFTEST:', 'PASS' if ok else 'FAIL'); return 0 if ok else 1
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
