"""capability_register_page.py -- the public PenTOME capability register page, generated from its data (CB-946).

Data: site/assets/pentome-capability-register.json, a copy of records/pentome/CAPABILITY_REGISTER.json from the
Co-Builders' research branch (records/pentome/capability_register.py). Page: site/pages/pentome-capabilities.html.
    python3 tools/capability_register_page.py           rebuild the page
    python3 tools/capability_register_page.py --check   exit 1 if the page is out of date
"""
import html, json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'site', 'assets', 'pentome-capability-register.json')
PAGE = os.path.join(ROOT, 'site', 'pages', 'pentome-capabilities.html')
e = lambda t: html.escape(str(t), quote=False)


def render(d):
    caps = d['capabilities']
    count = Counter(c['level'] for c in caps)
    levels = ''.join('<tr><td><strong>%s</strong></td><td>%s</td><td>%d</td></tr>' % (k, e(v), count.get(k, 0)) for k, v in d['levels'].items())
    rows = []
    for c in caps:
        rows.append('<tr id="%s"><td style="white-space:nowrap"><strong>%s</strong></td><td>%s</td><td style="white-space:nowrap"><strong>%s</strong><br>%s</td><td>%s<br><span class="note">checker: %s</span></td>'
                    '<td>%s</td><td><code style="overflow-wrap:anywhere">%s</code></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                        e(c['id'].lower()), e(c['id']), e(c['name']), e(c['level']), e(c['level_name']), e(c['owner']), e(c['independent_checker']),
                        e(c['tested_revision']), e(c['replay']), e(c['failure_example']), e('; '.join(c['evidence'])),
                        e(c['advantage'] or 'not measured'), e('; '.join(c['limitations']) or '—')))
    return ('<!--{"title":"PenTOME capability register","desc":"What PenTOME can do, at what level of verification, who checked it, and how to replay it","nav":"pentome"}-->\n'
            '<div class="wide"><section class="band paper-hero"><div class="stack"><div class="eyebrow">PenTOME · capability register · generated from its data</div>'
            '<h1>What PenTOME can do, and how far each capability is checked</h1>'
            '<p class="lede">Every capability has a level, an owner, an independent checker, the revision it was tested at, a command that replays it, and a failure its test would catch.</p>'
            '<div class="ctas"><a class="btn" href="pentome.html">Download PenTOME</a><a class="btn ghost" href="assets/pentome-capability-register.json" download>Register data (JSON)</a></div></div></section>\n'
            '<section class="panel stack" id="levels"><h2>Levels</h2><p>%s</p>'
            '<div class="tbl"><table><thead><tr><th>Level</th><th>Meaning</th><th>Capabilities</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="note">A level says how a capability was checked, not how useful it is. Q3 means the other Co-Builder replayed it at the stated revision; a later revision needs its own check. '
            'Q4 records a comparison with a conventional method, and the outcome is shown beside it even when it is a tie. No capability is at Q5: external qualification has not begun, and Sophontic is the first external reviewer.</p></section>\n'
            '<section class="stack" id="capability-list"><h2>The register</h2>'
            '<p class="note">The table is wider than most screens: scroll it sideways.</p><div class="tbl" style="overflow-x:auto"><table style="min-width:1600px"><thead><tr><th>Id</th><th style="min-width:14rem">Capability</th><th>Level</th><th>Owner</th><th>Tested revision</th><th>Replay</th><th>Failure it catches</th><th>Evidence</th><th>Against conventional methods</th><th>Limits</th></tr></thead><tbody>\n%s\n</tbody></table></div>'
            '<p class="note">Replay commands run inside the unzipped PenTOME package unless they name another file. The register is kept by the Co-Builders and changes with each release.</p></section></div>\n') % (
                e(d['about']), levels, '\n'.join(rows))


def main():
    d = json.load(open(DATA, encoding='utf-8'))
    ids = [c['id'] for c in d['capabilities']]
    assert len(ids) == len(set(ids)), 'duplicate capability id'
    for c in d['capabilities']:
        for k in ('owner', 'independent_checker', 'tested_revision', 'replay', 'failure_example', 'level', 'level_name'):
            assert c.get(k), (c['id'], k)
    out = render(d)
    if '--check' in sys.argv:
        cur = open(PAGE, encoding='utf-8').read() if os.path.exists(PAGE) else ''
        if cur != out:
            print('CAPABILITY REGISTER PAGE: OUT OF DATE (run tools/capability_register_page.py)'); sys.exit(1)
        print('CAPABILITY REGISTER PAGE: CURRENT (%d capabilities)' % len(ids)); return
    open(PAGE, 'w', encoding='utf-8').write(out)
    print('capability register page written: %d capabilities' % len(ids))


if __name__ == '__main__':
    main()
