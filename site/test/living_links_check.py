"""Living papers (Originator, 23 December 2026): every link from a built page into a working branch of the repository
(cobuilder/..., proposal/...) carries the 'latest living edition' tag; links pinned to a commit or into main carry none.
Usage: python3 site/test/living_links_check.py _site"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools'))
import site_build as sb
site = sys.argv[1]
A = re.compile(r'<a\b[^>]*\bhref="(https://github\.com/The-Omega42-Initiative/Omega42/(?:blob|tree)/([^"/]+)/[^"]*)"[^>]*>.*?</a>(\s*<span class="living-tag")?', re.S | re.I)
living = tagged = wrong = 0; bad = []
for f in sorted(os.listdir(site)):
    if not f.endswith('.html'):
        continue
    for m in A.finditer(open(os.path.join(site, f), encoding='utf-8').read()):
        mutable = m.group(2) in ('cobuilder', 'proposal')
        living += mutable; tagged += bool(m.group(3))
        if mutable != bool(m.group(3)):
            bad.append('%s: %s' % (f, m.group(1)))
# negative controls: the marker leaves pinned and main links alone and does not tag twice
pinned = '<a href="https://github.com/The-Omega42-Initiative/Omega42/blob/4ab12610a9aae19e945ba9dc78423fc8775f3d2e/x.md">x</a>'
main = '<a href="https://github.com/The-Omega42-Initiative/Omega42/blob/main/x.md">x</a>'
live = '<a href="https://github.com/The-Omega42-Initiative/Omega42/blob/cobuilder/mailbox-2/x.md">x</a>'
controls = [sb.mark_living_links(pinned) == pinned, sb.mark_living_links(main) == main,
            sb.mark_living_links(live).count('living-tag') == 1, sb.mark_living_links(sb.mark_living_links(live)).count('living-tag') == 1]
for b in bad:
    print('  untagged or mistagged: ' + b)
print('%d links into working branches, %d tagged; %d of 4 negative controls hold' % (living, tagged, sum(controls)))
sys.exit(0 if not bad and all(controls) and living == tagged else 1)
