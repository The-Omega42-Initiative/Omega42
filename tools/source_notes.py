"""source_notes.py -- where the ideas of a document come from (CB-957).

Data: records/papers/sources_of_ideas.json. The site builder calls panel() and table() for the placeholders
{{SOURCE_NOTE:key}}, {{SOURCE_SECTIONS}} and {{SOURCE_DOCUMENTS}}; --write puts the same note at the head of each Markdown file.
    python3 tools/source_notes.py --write     write or refresh the notes in the Markdown files
    python3 tools/source_notes.py --check     exit 1 if a note is missing or out of date
"""
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'records', 'papers', 'sources_of_ideas.json'), encoding='utf-8'))
DOC = {d['key']: d for d in D['documents']}
e = lambda t: html.escape(t, quote=False)
A, Z = '<!-- source-note -->', '<!-- /source-note -->'
ROWS = (('added', 'Added to it'), ('methods', 'General methods used'), ('chosen', 'Chosen by people'))


def body(d):
    li = lambda xs: '<ul>%s</ul>' % ''.join('<li>%s</li>' % x for x in xs)
    nat = li('<strong>%s.</strong> %s <small>(%s)</small>' % (e(s), e(t), e(D['grades'][g])) for s, t, g in d['native'])
    return '<dl class="paper-status"><dt>From the Fibonacci world</dt><dd>%s</dd>%s</dl><p>%s</p>' % (
        nat, ''.join('<dt>%s</dt><dd>%s</dd>' % (n, li(map(e, d[k]))) for k, n in ROWS), e(d['later']))


def panel(key):
    d = DOC[key]
    return ('<section class="panel stack" id="source-note"><div class="eyebrow">Source note · added 2 January 2027 · the text below is unchanged</div>'
            '<h2>Where these ideas come from</h2>%s<p class="note"><a href="sources.html">How to read a source note</a></p></section>' % body(d))


def sections():
    return ''.join('<article class="card"><h3>%s</h3><p><strong>%s.</strong> %s</p><p><em>%s</em></p><p><a href="%s">Go there →</a></p></article>' % (
        e(s['name']), e(s['source']), e(s['rule']), e(s['example']), s['link']) for s in D['sections'])


def documents():
    return ''.join('<details class="panel" id="%s"><summary><strong>%s</strong></summary>%s<p><a href="%s">Read the document</a></p></details>' % (d['key'], e(d['title']), body(d), d['link']) for d in D['documents'])


def markdown(d):
    L = ['> **Source note, 2 January 2027. The text below is unchanged.**', '>', '> *From the Fibonacci world*']
    L += ['> - %s. %s (%s)' % (s, t, D['grades'][g]) for s, t, g in d['native']]
    for k, n in ROWS: L += ['>', '> *%s*' % n] + ['> - ' + x for x in d[k]]
    return '\n'.join([A] + L + ['>', '> ' + d['later'], Z])


def put(s, d):
    s = re.sub(re.escape(A) + '.*?' + re.escape(Z) + '\n\n', '', s, flags=re.S)
    h, sep, r = s.partition('\n')   # the note stands under the title
    return h + '\n\n' + markdown(d) + '\n\n' + r.lstrip('\n')


if __name__ == '__main__':
    bad = []
    for d in D['documents']:
        for f in d['files']:
            p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read(); n = put(s, d)
            if n != s:
                bad.append(f)
                if '--write' in sys.argv: open(p, 'w', encoding='utf-8').write(n)
    print('source notes: %d documents; %s' % (len(D['documents']), ('written: ' if '--write' in sys.argv else 'OUT OF DATE: ') + ', '.join(bad) if bad else 'up to date'))
    sys.exit(1 if bad and '--write' not in sys.argv else 0)
