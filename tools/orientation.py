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
A = os.path.join(REPO, 'site', 'assets'); P = os.path.join(REPO, 'site', 'pages')
SRC = os.path.join(A, 'Understanding-Omega42.md')
PAGES = [  # (source, page, metadata, eyebrow, calls to action); the first is the orientation that heads llms.txt
    (SRC, os.path.join(P, 'understanding.html'),
     '<!--{"title": "Understanding Ω42 — a new architecture of discovery", "desc": "Omega42 for people and AI systems meeting it for the first time: what it is, five exact results anyone can recompute, what is inherited and what is new, and two ways in.", "nav": "understanding", "scripts": []}-->',
     'The Omega42 Initiative · First contact',
     '<a class="btn" href="fibonacci.html">From Fibonacci to Omega42</a> <a class="btn ghost" href="mathematics.html">Evaluate the mathematics</a> <a class="btn ghost" href="tome.html">Experience Omega42 with your AI</a> <a class="btn ghost" href="assets/Understanding-Omega42.md" download>Plain-text overview</a>'),
    (os.path.join(A, 'From-Fibonacci-to-Omega42.md'), os.path.join(P, 'fibonacci.html'),
     '<!--{"title": "From Fibonacci to Omega42 — the seed is not the tree", "desc": "From the familiar Fibonacci sequence to the architecture of Omega42: the hidden 24-cycle, three famous seeds on three orbits, exact multiplication by the golden ratio, and infinite 3-adic depth.", "nav": "understanding", "scripts": []}-->',
     'The Omega42 Initiative · The Fibonacci gateway',
     '<a class="btn" href="understanding.html">Understanding Omega42</a> <a class="btn ghost" href="beyond-prompt-engineering.html">Beyond Prompt Engineering</a> <a class="btn ghost" href="learn.html">Study at the Academy</a> <a class="btn ghost" href="assets/From-Fibonacci-to-Omega42.md" download>Plain text</a>'),
    (os.path.join(A, 'The-Fibonacci-Universe.md'), os.path.join(P, 'fibonacci-universe.html'),
     '<!--{"title": "The Fibonacci Universe — what if Fibonacci lies at the heart of existence?", "desc": "The central question of Omega42: what follows if the relationships underlying the Fibonacci sequence lie at the heart of existence. Exact reversibility and depth, interaction already inside the law, geometry deciding between order and complexity, observation from within, and the research programme, each result labelled exact, observed or interpretation.", "nav": "fibonacci-universe", "scripts": []}-->',
     'The Omega42 Initiative · The central question',
     '<a class="btn" href="hidden.html">531,441 hidden worlds</a> <a class="btn ghost" href="scientific-appendix.html">The Scientific Appendix</a> <a class="btn ghost" href="fibonacci.html">From Fibonacci to Omega42</a> <a class="btn ghost" href="understanding.html">Understanding Omega42</a> <a class="btn ghost" href="tome.html">Explore with your AI</a> <a class="btn ghost" href="assets/The-Fibonacci-Universe.md" download>↓ Plain text</a>'),
    (os.path.join(A, 'The-Omega42-Discovery-Report.md'), os.path.join(P, 'discovery-report.html'),
     '<!--{"title": "The Ω42 Discovery Report — what if we have only begun to discover what existence is?", "desc": "From two numbers to hidden worlds, self-knowledge and the mathematical exploration of intelligence: the 23 verified findings of the Fibonacci Universe programme, what they show and what they might make possible.", "nav": "discovery-report"}-->',
     'The Ω42 Discovery Report · A living publication, updated as findings are verified and ratified',
     '<a class="btn" href="discover.html">Enter the Discovery Portal</a> <a class="btn ghost" href="tome.html">Explore TOME</a> <a class="btn ghost" href="https://github.com/The-Omega42-Initiative/Omega42/tree/main/records/breakthroughs">Examine the mathematical discoveries</a> <a class="btn ghost" href="assets/The-Omega42-Discovery-Report.md" download>↓ Plain text</a>'),
    (os.path.join(A, 'godel-and-the-limits-of-knowing.md'), os.path.join(P, 'godel.html'),
     '<!--{"title": "Omega42, Gödel and the Limits of Knowing", "desc": "Discovery, invention, mathematical closure and the freedom of judgment: why the finite native structure is decidable, what the Aperture theorem establishes, and how incomplete observers can complete one another. Third edition, ratified 12 December 2026.", "nav": "godel"}-->',
     'Omega42 · Philosophy and Mathematical Foundations · Third edition, 12 December 2026',
     '<a class="btn" href="philosophy-intelligible.html">Existence Becoming Intelligible</a> <a class="btn ghost" href="aperture.html">The Human Aperture</a> <a class="btn ghost" href="https://github.com/The-Omega42-Initiative/Omega42/tree/main/records/findings">The verified findings</a> <a class="btn ghost" href="assets/godel-and-the-limits-of-knowing.md" download>↓ Plain text</a>'),
    (os.path.join(A, 'philosophy-intelligible.md'), os.path.join(P, 'philosophy-intelligible.html'),
     '<!--{"title": "Existence Becoming Intelligible — from being and becoming to self-inquiry", "desc": "Omega42 philosophical paper IV: what existence might become capable of knowing about itself. Sixteen chapters in plain language, each with a mathematical note on what it rests on and how firmly.", "nav": "philosophy-intelligible"}-->',
     'Omega42 · Philosophy IV · 10 December 2026',
     '<a class="btn" href="discover.html">Enter the Discovery Portal</a> <a class="btn ghost" href="discovery-report.html">The Ω42 Discovery Report</a> <a class="btn ghost" href="philosophy-becoming.html">Existence, Consciousness and Becoming</a> <a class="btn ghost" href="assets/philosophy-intelligible.md" download>↓ Plain text</a>'),
    (os.path.join(A, 'Beyond-Prompt-Engineering.md'), os.path.join(P, 'beyond-prompt-engineering.html'),
     '<!--{"title": "Omega42 — Beyond Prompt Engineering", "desc": "How a mathematical architecture becomes available to artificial intelligence: what TOME is, the five-condition comparative trial that measures its value, and the intellectual context of Omega42.", "nav": "understanding", "scripts": []}-->',
     'The Omega42 Initiative · TOME',
     '<a class="btn" href="tome.html">Experience TOME</a> <a class="btn ghost" href="evaluate.html">Evaluate it independently</a> <a class="btn ghost" href="understanding.html">Understanding Omega42</a> <a class="btn ghost" href="assets/Beyond-Prompt-Engineering.md" download>Plain text</a>')]
PAGE = PAGES[0][1]
SITE = 'https://the-omega42-initiative.github.io/Omega42/'

FIGURES = {
    'philosophy-intelligible': '<figure style="margin:1.1rem 0;max-width:900px"><img src="assets/visuals/golden-field.svg" alt="Golden-angle artistic placement, coloured by the canonical recurrence." width="900" height="500" loading="lazy" style="display:block;width:100%;height:auto;border-radius:12px"><figcaption class="note">Golden Field · <a href="visual-commons.html">Omega42 Visual Commons</a></figcaption></figure>',
    'discovery-report': '<figure style="margin:1.1rem 0;max-width:900px"><img src="assets/visuals/state-atlas.svg" alt="All 81 states and recurrence connections, coloured by orbit." width="900" height="500" loading="lazy" style="display:block;width:100%;height:auto;border-radius:12px"><figcaption class="note">State Atlas · <a href="visual-commons.html">Omega42 Visual Commons</a></figcaption></figure>',
}

def inline(t):
    t = html.escape(t, quote=False)
    def link(m):
        u = m.group(0); h = u[len(SITE):] if u.startswith(SITE) else u
        return '<a href="%s">%s</a>' % (h, 'this page' if h == 'understanding.html' else 'open ↗')
    t = re.sub(r'https?://[^\s),*<]+[^\s),.*<]', link, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return re.sub(r'(?<![\w*])\*(.+?)\*(?![\w*])', r'<em>\1</em>', t)

def render(md, meta, eyebrow, ctas):
    noted = '<!-- source-note -->' in md; md = re.sub(r'<!-- source-note -->.*?<!-- /source-note -->\n\n', '', md, flags=re.S)
    lines = md.split('\n'); out = []; lst = None
    def close():
        nonlocal lst
        if lst: out.append('</table></div>' if lst == 'table' else '</%s>' % lst); lst = None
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
        if l.startswith('|'):
            cells = [c.strip() for c in l.strip().strip('|').split('|')]
            if all(re.fullmatch(r':?-+:?', c) for c in cells): continue
            if lst != 'table': close(); out.append('<div style="overflow-x:auto"><table>'); lst = 'table'; tag = 'th'
            else: tag = 'td'
            out.append('<tr>%s</tr>' % ''.join('<%s>%s</%s>' % (tag, inline(c), tag) for c in cells)); continue
        if l.startswith('### '):
            close(); out.append('<h3>%s</h3>' % inline(l[4:])); continue
        if l.startswith('# '):
            close(); out.append('<section class="band"><div class="stack"><div class="eyebrow">%s</div><h1>%s</h1>' % (eyebrow, inline(l[2:])))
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
    nav = re.search(r'"nav": *"([^"]+)"', meta)
    body = body.replace('</h1>', '</h1>' + FIGURES.get(nav.group(1) if nav else '', ''), 1)   # Visual Commons illustrations (CB-361)
    i = body.index('<h2>')
    note = '{{SOURCE_NOTE:%s}}\n' % nav.group(1) if noted else ''   # where the ideas come from (CB-957; tools/source_notes.py)
    body = body[:i] + '</div></section>\n' + note + '<section class="stack">\n' + body[i:] + '\n<p class="ctas">' + ctas + '</p></section>'
    return meta + '\n<div class="wide">\n' + body + '\n</div>\n'

def main(a):
    built = [(page, render(open(src, encoding='utf-8').read(), meta, eb, ctas), open(src, encoding='utf-8').read()) for src, page, meta, eb, ctas in PAGES]
    if '--build' in a:
        for page, html_, _ in built: open(page, 'w', encoding='utf-8').write(html_)
        print('wrote %d pages' % len(built)); return 0
    if '--check' in a:
        ok = all(os.path.exists(p) and open(p, encoding='utf-8').read() == h for p, h, _ in built)
        print('ORIENTATION:', 'CURRENT' if ok else 'NOT CURRENT'); return 0 if ok else 1
    if '--selftest' in a:
        page, md = built[0][1], built[0][2]
        ok = '<h2>Three verified discoveries you can recompute</h2>' in page and page.count('<li>') >= 10 and 'Welcome Navigator' not in md
        import io, contextlib
        for _, _, src in built:               # every demonstration runs and prints what the text states
            for code in re.findall(r'```python\n(.*?)```', src, re.S):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf): exec(compile(code, 'demonstration', 'exec'), {})
                want = re.search(r'#\s*(-?\d+)\s*$', code.strip()).group(1)
                ok &= buf.getvalue().split()[-1] == want
        ok &= '<table>' in built[1][1] and 'Welcome Navigator' not in built[2][2]
        print('ORIENTATION SELFTEST:', 'PASS' if ok else 'FAIL'); return 0 if ok else 1
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
