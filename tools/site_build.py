#!/usr/bin/env python3
"""site_build.py -- builds the Ω42 portal (GitHub Pages) from site/ and the open record.

    python3 tools/site_build.py --out _site [--repo OWNER/REPO] [--branch BRANCH]
    python3 tools/site_build.py --selftest

Pages in site/pages/ are wrapped in site/layout.html; the record is published as JSON under api/; the protocol
documents are copied with plain-text renderings and hashes; llms.txt, robots.txt, sitemap.xml and feed.xml are
written. Standard library only."""
import datetime, hashlib, html, json, os, re, shutil, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records as R
import congruence as cg

SITE = os.path.join(ROOT, 'site')
# Six destinations, each a group with its own pages (the first page of a group is where its heading leads).
NAV = [('Begin', [('journey', 'The Omega42 journey'), ('fibonacci-universe', 'The Fibonacci Universe'), ('discover', 'The Discovery Portal'), ('intelligence-extended', 'Intelligence. Extended.'), ('discovery-report', 'The Ω42 Discovery Report'), ('hidden', '531,441 hidden worlds'), ('understanding', 'Understanding Omega42'), ('fibonacci', 'From Fibonacci to Omega42'), ('gallery', 'The Discovery Gallery'), ('explore', 'Discover Omega42'), ('learn', 'Learn Omega42: the Curriculum'), ('tome', 'TOME — extend your AI'), ('pentome', 'PenTOME — free download'), ('strike', 'Ask a question'), ('questions', 'World of Questions'), ('navigator-cases', '42 problems to investigate'), ('discovery-studio', 'Discovery Studio'), ('solve', 'Solve a problem'), ('search', 'Search knowledge'), ('faq', 'Frequently asked questions')]),
       ('Play', [('play', 'Play: games and oracles'), ('personal-navigator', 'The Personal Navigator'), ('echo', 'Echo of the Law (game)'), ('mirror-match', 'Mirror Match (game)')]), ('Philosophy', [('one-mark', 'What one mark cannot tell us'), ('philosophy-omega42', 'Being, Becoming, Flourishing'), ('sources', 'Where the ideas come from'), ('art-of-optimal-living', 'The Art of Optimal Living'), ('philosophy-intelligible', 'Existence Becoming Intelligible'), ('godel', 'Gödel and the Limits of Knowing'), ('philosophy-becoming', 'Existence, Consciousness and Becoming'), ('philosophy', 'The Philosophy of Being'), ('philosophy-journey', 'A philosophical journey'), ('being-human', 'The Art of Being Human'), ('consciousness', 'Consciousness'), ('aperture', 'The Human Aperture'), ('vision', 'The founding vision')]),
       ('Observatory', [('observatory', 'Universal Observatory'), ('open-mathematics', 'Open Mathematical Observatory'), ('mathematical-atlas', 'Mathematical Atlas'), ('sky', 'Celestial Observatory'), ('elements', 'Elemental Observatory'), ('mathematics', 'Mathematical foundations'), ('paper', 'Mathematical paper'), ('derivations', 'Derivations'), ('symbols', 'Symbols and geometry'), ('playground', 'Mathematical playground')]),
       ('Laboratory', [('construct-x', 'Construct X'), ('research-suite', 'Research Suite'), ('research-integration', 'Research integration'), ('adaptor-lab', 'Adaptor Laboratory'), ('workbench', 'OmegaSL Workbench'), ('intelligence', 'Structural Intelligence Services'), ('beyond-knowledge', 'Beyond Knowledge: AI and Unification'), ('integrity', 'Information Integrity'), ('units', 'Measurement converter'), ('geometria', 'GEOMETRIA: the Golden Torus')]),
       ('Atelier', [('creative', 'Harmonia and Atelier'), ('imagination', 'Scriptorium and Synesthesia'), ('seven-veils', 'The Seven Veils (game)'), ('arcana', 'Arcana: the Oracle of Possibilities'), ('worlds', 'Worlds and Affinity'), ('concordia', 'Concordia: common ground')]),
       ('Discoveries', [('research-index', 'Mathematical discoveries: the evidence'), ('discovery-register', 'Research and Discovery Register'), ('bulletin', 'Discovery Bulletin'), ('research-center', 'Research Center'), ('how-research-is-verified', 'How our research is verified'), ('mathematical-methods', 'Mathematical Methods'), ('scientific-appendix', 'The Scientific Appendix'), ('open-register', 'Open Research Register'), ('expert-desk', 'Expert Exploration Desk'), ('research', 'Research frontiers'), ('research-development', 'Research and development'), ('speculate', 'Speculative Foundations'), ('ambition', 'The Omega42 Ambition')]),
       ('Protocol', [('tome', 'TOME — Extended Core'), ('pentome', 'PenTOME releases'), ('pentome-capabilities', 'PenTOME capability register'), ('beyond-prompt-engineering', 'Beyond Prompt Engineering'), ('protocol', 'Core and Companion'), ('manual', 'Navigator Instruction Manual'), ('omegasl', 'OmegaSL Structural Language'), ('for-ai', 'For AI systems'), ('core-proposed', 'Proposed Core edition'), ('apps', 'Free and commercial editions')]),
       ('Library', [('library', 'Literature and discoveries'), ('knowledge-atlas', 'The knowledge atlas'), ('observers', 'The observer papers'), ('companion', 'Companion Explorer'), ('lexicon', 'Lexicon and Glossary'), ('collection', 'Archive collection'), ('catalogue', 'Catalogue'), ('innovation', 'Innovation Commons'), ('prior-art', 'Prior art and inventions'), ('history', 'History of releases'), ('record', 'The record')]),
       ('Community', [('community', 'Join the community'), ('forum', 'Forum (coming soon)'), ('submit', 'Submit a Discovery'), ('dispatch', 'Monthly Dispatch'), ('enroll', 'Enroll your AI (pilot)'), ('governance', 'Governance')])]


def nav_html(current):
    """The grouped main navigation; the group holding the current page is marked."""
    out = []
    for head, items in NAV:
        here = any(k == current for k, _ in items)
        links = ''.join('<a href="%s.html"%s>%s</a>' % (k, ' aria-current="page"' if k == current else '', t) for k, t in items)
        menu = '<div class="menu">%s</div>' % links if len(items) > 1 else ''
        out.append('<div class="grp%s"><a class="head" data-orbit="%s" href="%s.html">%s</a>%s</div>' % (' here' if here else '', html.escape(head), items[0][0], head, menu))
    return ''.join(out)


LEVELS = [(75, 'Fellow'), (30, 'Cartographer'), (10, 'Navigator-Partner'), (1, 'Striker'), (0, '—')]


def sha_file(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def docx_text(p):
    x = zipfile.ZipFile(p).read('word/document.xml').decode('utf-8')
    paras = re.findall(r'<w:p(?: [^>]*[^/>])?>.*?</w:p>|<w:p/>', x, re.S)
    return '\n'.join(html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>(.*?)</w:t>', q, re.S))) for q in paras) + '\n'


def register_json():
    rows = cg.load_register(); br = cg.base_rates()
    S = []
    for tag, d in rows:
        s = cg.sig(d)
        short = d.split(':')[0] if len(d) > 140 and ':' in d[:120] else (d if len(d) <= 140 else d[:137] + '…')
        S.append(dict(tag=tag, text=short, anchor=s['anchor'], name=R.cr.POSITION_NAMES[s['anchor']],
                      state=list(s['state']), voice=s['voice'], yang=s['yang']))
    lab = lambda e: '%s — %s' % (e['tag'], e['text'] if len(e['text']) < 70 else e['text'][:67] + '…')
    same = [[lab(a), lab(b)] for i, a in enumerate(S) for b in S[i + 1:] if a['state'] == b['state']]
    mir = [[lab(a), lab(b)] for i, a in enumerate(S) for b in S[i + 1:]
           if tuple(a['state']) == cg.neg(tuple(b['state'])) and tuple(a['state']) != (0, 0)]
    links = [[a['tag'], b['tag']] for a in S for b in S if a is not b and a['yang'] == b['anchor']]
    n = len(S); pairs = n * (n - 1) // 2
    return dict(domains=S, same_state=same, mirror=mir, links=links,
                expected=dict(same_state=pairs * br['state'], mirror=pairs * br['mirror'], links=n * (n - 1) * br['link']))


def level(points):
    return next(name for lim, name in LEVELS if points >= lim)


# Living papers (Originator, 23 December 2026): a link into a working branch (the mailbox or a proposal) follows research
# as it changes, so it is marked as the latest living edition and never passes for the reviewed text. A link pinned to a
# commit, or into main, is left as it is.
LIVING_RX = re.compile(r'(<a\b[^>]*\bhref="https://github\.com/The-Omega42-Initiative/Omega42/(?:blob|tree)/(?:cobuilder|proposal)/[^"]*"[^>]*>.*?</a>)(?!\s*<span class="living-tag")', re.S | re.I)
LIVING_TAG = (' <span class="living-tag" title="This link follows a working branch: its content changes as research continues, '
              'and it is not the reviewed edition. Reviewed editions are cited by commit.">latest living edition</span>')


def mark_living_links(page):
    return LIVING_RX.sub(lambda m: m.group(1) + LIVING_TAG, page)


def build(out, repo):
    cfg = json.load(open(os.path.join(SITE, 'config.json'), encoding='utf-8'))
    repo = repo or cfg['repo']
    owner, name = repo.split('/', 1)
    site_url = cfg.get('site_url') or 'https://%s.github.io/%s/' % (owner.lower(), name)
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'api')); os.makedirs(os.path.join(out, 'protocol')); os.makedirs(os.path.join(out, 'py'))
    shutil.copytree(os.path.join(SITE, 'assets'), os.path.join(out, 'assets'))
    shutil.copy(os.path.join(ROOT, 'scripts', 'canonical_reference.py'), os.path.join(out, 'py'))
    shutil.copy(os.path.join(SITE, 'py', 'strike.py'), os.path.join(out, 'py'))
    shutil.copy(os.path.join(SITE, 'py', 'verify_discoveries.py'), os.path.join(out, 'py')); shutil.copy(os.path.join(SITE, 'py', 'ai_challenges.py'), os.path.join(out, 'py')); [shutil.copy(os.path.join(SITE, 'py', n + '.py'), os.path.join(out, 'py', n + e)) for n in ('verify_discoveries', 'ai_challenges', 'three_six_nine', 'fibonacci_lineage') for e in ('.py', '.txt')]   # the homepage discoveries and the AI Discovery Ladder, reproducible (CB-824)
    shutil.copy(os.path.join(ROOT, 'tools', 'adaptor_rules.py'), os.path.join(out, 'py'))
    open(os.path.join(out, '.nojekyll'), 'w').close()

    # protocol
    docs = sorted(f for f in os.listdir(os.path.join(ROOT, 'docs')) if f.endswith('.docx'))
    version = re.sub(r'Rev(\d+)', r'Rev.\1', re.search(r'(V\d+_Rev\d+_[A-Z]+)', docs[0]).group(1).replace('_', ' '))
    files, rows = [], []
    for f in docs:
        src = os.path.join(ROOT, 'docs', f); shutil.copy(src, os.path.join(out, 'protocol', f))
        txt = f[:-5] + '.txt'; open(os.path.join(out, 'protocol', txt), 'w', encoding='utf-8').write(docx_text(src))
        label = 'Core Specification' if 'Core' in f else 'Companion Document'
        h = sha_file(src)
        files.append(dict(document=label, docx='protocol/' + f, text='protocol/' + txt, sha256=h, bytes=os.path.getsize(src)))
        rows.append('<tr><td>%s</td><td><a href="protocol/%s">.docx</a> <span class="note mono">%d KB</span></td><td><a href="protocol/%s">.txt</a> '
                    '<button class="btn ghost" type="button" data-copy-url="protocol/%s">Copy all</button></td><td class="num" title="%s">%s…</td></tr>'
                    % (label, f, os.path.getsize(src) // 1024, txt, txt, h, h[:16]))
    lite = {}   # the lighter editions (ai/) and the mathematical paper (docs/), served directly beside the .docx files
    for key, rel, label in (('PACK', ('ai', 'Omega42_Navigator_Pack.md'), 'Navigator Pack'), ('COMPACT', ('ai', 'Omega42_Companion_Compact.md'), 'Compact Companion'),
                            ('PAPER', ('docs', 'OMEGA42_MATHEMATICAL_PAPER.md'), 'Mathematical paper (Markdown)'), ('PAPERPDF', ('docs', 'OMEGA42_MATHEMATICAL_PAPER.pdf'), 'Mathematical paper (PDF)'),
                            ('RD', ('docs', 'RESEARCH_AND_DEVELOPMENT.md'), 'Research and Development Programme (Markdown)'),
                            ('MANUAL', ('docs', 'NAVIGATOR_MANUAL.md'), 'Navigator Instruction Manual (Markdown)'), ('MANUALPDF', ('docs', 'NAVIGATOR_MANUAL.pdf'), 'Navigator Instruction Manual (PDF)'),
                            ('MANUALDOCX', ('docs', 'manual', 'Omega42_Navigator_Manual.docx'), 'Navigator Instruction Manual (Word)'),
                            ('C336DOCX', ('docs', 'proposed', 'Omega42_Core_Specification_V336_Six_Layer_PROPOSED.docx'), 'Core Specification V336 six-layer edition, PROPOSED (Word)'),
                            ('C336PDF', ('docs', 'proposed', 'OMEGA42_CORE_V336_SIX_LAYER_PROPOSED.pdf'), 'Core Specification V336 six-layer edition, PROPOSED (PDF)'),
                            ('C336MD', ('docs', 'proposed', 'OMEGA42_CORE_V336_SIX_LAYER_PROPOSED.md'), 'Core Specification V336 six-layer edition, PROPOSED (Markdown)')):
        src = os.path.join(ROOT, *rel)
        if not os.path.exists(src): continue
        shutil.copy(src, os.path.join(out, 'protocol', rel[-1])); h = sha_file(src)
        lite[key] = dict(path='protocol/' + rel[-1], kb=os.path.getsize(src) // 1024, sha=h)
        rows.append('<tr><td>%s</td><td><a href="protocol/%s" download>%s</a> <span class="note mono">%d KB</span></td><td></td><td class="num" title="%s">%s…</td></tr>'
                    % (label, rel[-1], rel[-1].rsplit('.', 1)[1], os.path.getsize(src) // 1024, h, h[:16]))
    prop = [r for r in rows if 'V336 six-layer' in r]
    rows = [r for r in rows if 'V336 six-layer' not in r]
    ci = next((i for i, r in enumerate(rows) if '<td>Core' in r), 0)
    rows[ci + 1:ci + 1] = prop
    script_sha = re.search(r'SCRIPT SHA-256: ([0-9a-f]{64})', os.popen('%s %s --version' % (sys.executable, os.path.join(ROOT, 'scripts', 'canonical_reference.py'))).read())
    script_sha = script_sha.group(1) if script_sha else ''
    protocol = dict(version=version, files=files, reference_script=dict(path='py/canonical_reference.py', sha256=script_sha),
                    start='Attach both documents to a conversation with any AI and type: Welcome Navigator', repository='https://github.com/' + repo)

    # record
    items = [i for i in R.library() if not re.search(r'(?:^|/)records/(?:cobuilder|interactions|ambition)(?:/|$)', i.get('path', ''), re.I)]; areas = R.areas()
    import curator, aperture_audit as ap, dashboard
    for i in items:
        if i['area'] == 'open':
            fp = os.path.join(ROOT, i['path']); t = open(fp, encoding='utf-8', errors='replace').read() if os.path.exists(fp) else ''
            i['area'] = curator.classify(i['title'] + '\n' + (ap.the_answer(t) if '\u250c\u2500 THE ANSWER' in t else t[:4000]), areas)
    counts = {}
    for i in items: counts[i['area']] = counts.get(i['area'], 0) + 1
    for a in areas: a['count'] = counts.get(a['slug'], 0)
    contributors = R.contributors()
    for c in contributors: c['level'] = level(c['points'])
    api = {'protocol.json': protocol, 'library.json': dict(items=items, areas=[dict(slug=a['slug'], name=a['name']) for a in areas]),
           'register.json': register_json(), 'prior-art.json': R.ledger(), 'research-areas.json': areas,
           'contributors.json': contributors, 'professionals.json': R.professionals(),
           'dashboard.json': dict(figures=dashboard.figures(), rule='A display of the record, not an instrument (Core M283, L-495): each figure states what it counts and what it does not, and none is a count of validations or a guide to what to ask.')}
    # Construct X: the Knowledge Register (STP), the curator's catalogue and the Lab (a standalone page)
    import stp
    kreg = json.load(open(os.path.join(ROOT, 'records', 'stp', 'registry.json'), encoding='utf-8'))['entries']
    api['knowledge.json'] = dict(about='The Speculation Test Protocol register (records/stp/registry.json): criteria fixed before each run; failures kept.',
                                 entries=[dict(id=e['id'], hypothesis=e['hypothesis'], criterion=e['criterion'], blinding=e['blinding'],
                                               status=e['status'], evidence=stp.evidence(e)) for e in kreg.values()])
    cat = os.path.join(ROOT, 'records', 'curation', 'agent', 'catalogue.json')
    if os.path.exists(cat):
        c = json.load(open(cat, encoding='utf-8'))
        api['catalogue.json'] = dict(summary=c['summary'], threads=c['threads'], proposed_new_areas=c.get('proposed_new_areas', []),
                                     items=[{k: r[k] for k in ('id', 'kind', 'title', 'by', 'chamber', 'declared_area', 'proposed_area', 'reason', 'changed', 'disposition', 'path')} for r in c['items']])
    arc = os.path.join(ROOT, 'records', 'archive', 'drive_register.json')
    if os.path.exists(arc):
        api['archive.json'] = json.load(open(arc, encoding='utf-8'))   # the archive register (docs/ARCHIVE_POLICY.md)
    man = os.path.join(ROOT, 'records', 'releases', 'manifest.json')
    if os.path.exists(man):
        api['release.json'] = json.load(open(man, encoding='utf-8'))   # the release record (RELEASES.md)
    for k, rel in (('units.json', ('records', 'units', 'units.json')), ('glossary.json', ('records', 'glossary', 'glossary.json')), ('lexicon.json', ('records', 'lexicon', 'lexicon.json'))):
        fp = os.path.join(ROOT, *rel)   # the converter's unit table, the Glossary and the Lexicon, for the tools pages and for machines
        if os.path.exists(fp): api[k] = json.load(open(fp, encoding='utf-8'))
    os.makedirs(os.path.join(out, 'lab'), exist_ok=True)
    shutil.copy(os.path.join(SITE, 'construct_x_lab.html'), os.path.join(out, 'lab', 'index.html'))
    sys.path.insert(0, os.path.join(ROOT, 'tools')); import research_index as RI   # the generated findings index (CB-367, CB-368)
    rindex = RI.build(); api['research-index.json'] = rindex
    open(os.path.join(out, 'research-index.md'), 'w', encoding='utf-8').write(RI.markdown(rindex))
    for k, v in api.items():
        json.dump(v, open(os.path.join(out, 'api', k), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    # pages
    layout = open(os.path.join(SITE, 'layout.html'), encoding='utf-8').read()
    freg = json.load(open(os.path.join(ROOT, 'records', 'frontier', 'register.json'), encoding='utf-8'))
    fsubs = frontier_html(freg)
    json.dump(freg, open(os.path.join(out, 'api', 'frontier.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)   # the Daily Frontier register
    vision = md_html(open(os.path.join(ROOT, 'docs', 'VISION.md'), encoding='utf-8').read())
    subs_ri = {'{{RESEARCH_INDEX_BODY}}': RI.html(rindex, lambda x: html.escape(str(x), quote=True)),
               '{{RESEARCH_INDEX_COUNTS}}': '%d breakthroughs, %d findings and %d Discovery Register entries' % (rindex['counts']['breakthroughs'], rindex['counts']['findings'], rindex['counts']['discoveries'])}
    subs = dict(fsubs, **subs_ri, **questions_html(json.load(open(os.path.join(ROOT, 'records', 'questions', 'register.json'), encoding='utf-8'))))
    import paper_catalogue   # CB-540: the public paper catalogue, built from records/papers/register.json
    # Publication revision and build time on every page, in api/freshness.json and in llms.txt, so that a reader can
    # tell a stored copy from the live site (CB-825). The revision is the commit the site was built from.
    revision = os.environ.get('GITHUB_SHA') or ''
    if not revision:
        try: revision = __import__('subprocess').run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        except Exception: revision = ''
    revision = revision or 'unknown'
    built = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    subs['{{REVISION}}'], subs['{{REVISION_SHORT}}'], subs['{{BUILT}}'] = revision, revision[:8], built
    subs['{{RESEARCH_PAPERS}}'] = paper_catalogue.build(ROOT, out)
    # The observer papers in full on one page, from the registered drafts (CB-954)
    def reader(n):
        t = open(os.path.join(ROOT, 'records', 'papers', 'drafts', 'OMEGA42-P%04d.md' % n), encoding='utf-8').read().split('\n', 1)
        b = re.sub(r'\[([^\]\n]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', md_html(t[1]))
        b = re.sub(r' id="([^"]*)"', r' id="p%04d-\1"' % n, b)
        return '<details class="panel" id="p%04d"><summary><strong>%s</strong> · Ω42-P%04d</summary>%s<p><a href="papers/OMEGA42-P%04d.md">Source file (Markdown)</a></p></details>' % (n, html.escape(t[0].lstrip('# ')), n, b, n)
    import source_notes   # CB-957: where the ideas of a document come from
    subs['{{SOURCE_SECTIONS}}'], subs['{{SOURCE_DOCUMENTS}}'] = source_notes.sections(), source_notes.documents()
    for k in source_notes.DOC: subs['{{SOURCE_NOTE:%s}}' % k] = source_notes.panel(k)
    subs['{{OBSERVER_PAPERS}}'] = '\n'.join(reader(n) for n in range(120, 126))
    subs['{{REASONING_PAPERS}}'] = '\n'.join(reader(n) for n in (126, 127))   # CB-958
    # The headline discoveries with their evidence status, one source for the homepage cards and the AI Discovery Portal (CB-824)
    dsc = json.load(open(os.path.join(SITE, 'assets', 'discoveries.json'), encoding='utf-8'))
    _st = lambda x: x['status'].split(';')[0].lower().replace(' ', '-')
    _m = lambda t: re.sub(r'\^(\w+)', r'<span class="tx">^</span><sup>\1</sup>', re.sub(r'\^\(([^)]*)\)', r'<span class="tx">^(</span><sup>\1</sup><span class="tx">)</span>', html.escape(t).replace('-&gt;', '→').replace('*', '·')))   # plain-text maths to HTML
    subs['{{DISCOVERY_CARDS}}'] = ''.join('<article class="card disc-card"><div class="eyebrow">%s · <span class="disc-status st-%s">%s</span></div><h3>%s</h3><p>%s</p>%s</article>' % (
        html.escape(x['id']), _st(x), html.escape(x['status']), _m(x['title']), _m(x['statement']),
        ('<p class="note">Check %s: expected <code>%s</code></p>' % (html.escape(x['check']), html.escape(x['expected']))) if x['check'] else '<p class="note">%s</p>' % html.escape(x['source'])) for x in dsc['discoveries'])
    subs['{{DISCOVERY_TABLE}}'] = '<div class="tbl"><table><thead><tr><th>ID</th><th>Discovery</th><th>Evidence status</th><th>Check · expected output</th><th>Source</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(
        '<tr><td>%s</td><td><strong>%s.</strong> %s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (html.escape(x['id']), _m(x['title']), _m(x['statement']), html.escape(x['status']),
        ('<code>%s</code>: %s' % (html.escape(x['check']), html.escape(x['expected']))) if x['check'] else '—', html.escape(x['source'])) for x in dsc['discoveries'])
    subs['{{DISCOVERY_STATUS}}'] = ''.join('<li><strong>%s</strong>: %s</li>' % (html.escape(k), html.escape(v)) for k, v in dsc['status_vocabulary'].items())
    subs['{{DISCOVERY_NOTE}}'] = html.escape(dsc['verification_note'])
    # The Discovery Gallery written into the HTML at build time (CB-912, progressive enhancement): the same text gallery.js
    # renders, from the same two JSON files, so a reader or an AI that does not run scripts sees every exhibit.
    gal = json.load(open(os.path.join(SITE, 'assets', 'gallery.json'), encoding='utf-8'))
    _by = {x['id']: x for x in dsc['discoveries']}
    def _exhibit(i, e):
        h = _by.get(e['ref'])
        title, st, status = (h['title'], h['statement'], h['status']) if h else (e['title'], e['statement'], e['status'])
        check = ('py/verify_discoveries.py, check %s%s' % (h.get('check') or '-', ' (expects %s)' % h['expected'] if h.get('expected') else '')) if h else 'py/fibonacci_lineage.py, check ' + e['ref']
        return ('<div class="card stack"><div class="eyebrow">Exhibit %d · %s</div><h3>%s</h3><p><b>Why it matters.</b> %s</p><p>%s</p>'
                '<p class="note"><b>Status:</b> %s · <b>Reproduce:</b> <span class="mono">%s</span>%s · <a href="%s">read more</a></p></div>') % (
            i + 1, html.escape(e['kind']), html.escape(title), html.escape(e['value']), html.escape(st), html.escape(status), html.escape(check),
            (' · <b>Source:</b> ' + html.escape(h['source'])) if h and h.get('source') else '', html.escape(e['see'], quote=True))
    subs['{{GALLERY_EXHIBITS}}'] = ''.join(_exhibit(i, e) for i, e in enumerate(gal['exhibits']))
    subs['{{GALLERY_COUNT}}'] = str(len(gal['exhibits']))
    subs['{{PAPER_COUNT}}'] = str(len(json.load(open(os.path.join(ROOT, 'records', 'papers', 'register.json'), encoding='utf-8'))['papers']))
    open_items = json.load(open(os.path.join(ROOT, 'records', 'open', 'register.json'), encoding='utf-8'))['items']
    subs['{{OPEN_COUNT}}'] = str(len(open_items))
    bdir = os.path.join(ROOT, 'records', 'breakthroughs')   # the breakthrough register, counted rather than typed (CB-353)
    bids = sorted(int(f[2:4]) for f in os.listdir(bdir) if f.startswith('B-') and f[2:4].isdigit())
    subs['{{BREAKTHROUGH_LAST}}'] = 'B-%02d' % bids[-1]
    subs['{{BREAKTHROUGH_COUNT}}'] = str(len(set(bids)))
    subs['{{OPEN_BODY}}'] = ''.join('<article class="panel" id="%s"><h2>%s</h2><p>%s</p><dl>%s</dl></article>' % (html.escape(x['id'].lower(), quote=True), html.escape(x['id']), html.escape(x['item']), ''.join('<dt>%s</dt><dd>%s</dd>' % (html.escape(k.title()), html.escape(str(x.get(k, '')))) for k in ('needs','decider','closure','avenue','since'))) for x in open_items)
    regp = os.path.join(ROOT, 'records', 'math', 'results.json')   # the complete register, Part III of the paper's website edition
    if os.path.exists(regp):
        rr = json.load(open(regp, encoding='utf-8'))['results']; e = lambda x: html.escape(str(x or '—'))
        subs['{{REGISTER_COUNT}}'] = str(len(rr))
        subs['{{LATEST_MATH_BODY}}'] = ''.join('<article class="panel"><h3><a href="paper-register.html#%s">%s</a> · %s</h3><p>%s</p></article>' % (e(x['id'].lower()), e(x['id']), e(x['status']), e(x['statement'])) for x in reversed(rr[-6:]))
        subs['{{REGISTER_FULL}}'] = ''.join(
            '<article class="mf" id="%s"><h3><a href="#%s">%s</a> <span class="cbs s-%s">%s</span></h3><p class="mf-st">%s</p><dl>'
            '<dt>Derivation</dt><dd>%s</dd><dt>Domain</dt><dd>%s</dd><dt>Depends on</dt><dd>%s</dd><dt>Recompute</dt><dd><code>%s</code></dd>'
            '<dt>Does not follow</dt><dd>%s</dd></dl>{{BUILT_ON_%s}}</article>' % (x['id'].lower(), x['id'].lower(), e(x['id']), 'agreed' if x['status'] == 'EXACT' else 'proposed', e(x['status']),
            e(x['statement']), e(x.get('derivation')), e(x.get('domain')), e(x.get('depends')), e(x.get('tool')), e(x.get('does_not_follow')), x['id']) for x in rr)
    comp = os.path.join(ROOT, 'records', 'prior_art', 'innovation_commons.json')   # the Innovation Commons, traced question -> mathematics -> implementation
    built_on = {}
    if os.path.exists(comp):
        cm = json.load(open(comp, encoding='utf-8')); e = lambda x: html.escape(str(x))
        for x in cm['entries']:
            for f in x['foundation']: built_on.setdefault(f, []).append(x)
        subs['{{COMMONS_COUNT}}'] = str(len(cm['entries']))
        subs['{{COMMONS}}'] = ''.join(
            '<article class="inv" id="%s"><div class="inv-h"><span class="mono">%s</span> <span class="cbs s-%s">%s</span> <span class="note">%s</span></div><h3>%s</h3>'
            '<p class="inv-q" data-question="%s">%s</p><dl><dt>Mathematics</dt><dd>%s</dd><dt>Implementation</dt><dd><code>%s</code></dd><dt>Contributors</dt><dd>%s</dd></dl><p class="note">%s</p></article>' % (
                x['id'].lower(), x['id'], {'IMPLEMENTED': 'agreed', 'PROTOTYPE': 'recomputed', 'PROPOSED': 'proposed'}[x['status']], x['status'], e(x['kind']), e(x['title']),
                e(x['question']), e(x['question']), ', '.join('<a href="paper-register.html#%s">%s</a>' % (f.lower(), f) for f in x['foundation']) or 'the protocol itself',
                e(x['implementation']), e(x['by']), e(x['note'])) for x in cm['entries'])
        json.dump(cm, open(os.path.join(out, 'api', 'innovation.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    if '{{REGISTER_FULL}}' in subs:
        subs['{{REGISTER_FULL}}'] = re.sub(r'\{\{BUILT_ON_(MF-\d+)\}\}', lambda m: '<p class="note">Built on this: %s</p>' % ', '.join(
            '<a href="innovation.html#%s">%s %s</a>' % (x['id'].lower(), x['id'], html.escape(x['title'])) for x in built_on[m.group(1)]) if m.group(1) in built_on else '', subs['{{REGISTER_FULL}}'])
    paper = os.path.join(ROOT, 'docs', 'OMEGA42_MATHEMATICAL_PAPER.md')
    discoveries = json.load(open(os.path.join(ROOT, 'records', 'discoveries', 'register.json'), encoding='utf-8'))['discoveries']
    subs['{{CANON_DISCOVERY_COUNT}}'] = str(len(discoveries))
    subs['{{CANON_DISCOVERY_BODY}}'] = ''.join('<article class="panel" id="%s"><h3>%s — %s</h3><p>%s</p><dl>%s</dl></article>' % (html.escape(x['id'].lower(), quote=True), html.escape(x['id']), html.escape(x['standing']), html.escape(x['statement']), ''.join('<dt>%s</dt><dd>%s</dd>' % (html.escape(k.title()), html.escape(str(x.get(k, '')))) for k in ('derivation','record','changes','open','reach','candidate'))) for x in discoveries)
    # Internal correspondence is never rendered into the public site.
    subs['{{DREG_BODY}}'] = ''
    subs['{{DVER_BODY}}'] = ''
    omf = os.path.join(ROOT, 'records', 'osl', 'manifest.json')   # the unified OmegaSL instrument manifest
    if os.path.exists(omf):
        om = json.load(open(omf, encoding='utf-8'))['operations']; e = lambda x: html.escape(str(x))
        subs['{{OSL_MANIFEST}}'] = ''.join('<tr><td><code>%s</code></td><td>%s</td><td>%s</td><td class="note">%s</td><td>%s</td></tr>' % (e(o['op']), e(o['family']), e(o.get('type', '—')), e(o['source']), e(o['status'])) for o in om)
        subs['{{OSL_MANIFEST_COUNT}}'] = str(len(om))
    c3p = os.path.join(ROOT, 'docs', 'proposed', 'OMEGA42_CORE_V336_SIX_LAYER_PROPOSED.md')
    subs['{{C336_BODY}}'] = md_html(open(c3p, encoding='utf-8').read().split('\n', 1)[1]) if os.path.exists(c3p) else ''
    words = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen']
    ixp = open(os.path.join(ROOT, 'site', 'pages', 'journey.html'), encoding='utf-8').read()   # the instrument cards moved from the homepage to the journey page (CB-634)
    sec = re.search(r'id="instruments">(.*?)</section>', ixp, re.S)
    nins = sec.group(1).count('<a class="world"') if sec else 0   # the instrument count is read from the cards themselves
    subs['{{INSTRUMENT_COUNT}}'] = words[nins] if nins < len(words) else str(nins)
    subs['{{RELEASE_DATE}}'] = datetime.date.today().strftime('%-d %B %Y')   # the date this site was built and published
    mnp = os.path.join(ROOT, 'docs', 'NAVIGATOR_MANUAL.md')
    subs['{{MANUAL_BODY}}'] = md_html(open(mnp, encoding='utf-8').read().split('\n', 1)[1]) if os.path.exists(mnp) else ''
    rdp = os.path.join(ROOT, 'docs', 'RESEARCH_AND_DEVELOPMENT.md')
    subs['{{RD_BODY}}'] = md_html(open(rdp, encoding='utf-8').read().split('\n', 1)[1]) if os.path.exists(rdp) else ''
    subs.update({'{{PAPER}}': md_html(open(paper, encoding='utf-8').read().split('\n', 1)[1]) if os.path.exists(paper) else ''})
    for key, v in lite.items():
        subs.update({'{{%s_PATH}}' % key: v['path'], '{{%s_KB}}' % key: str(v['kb']), '{{%s_SHA}}' % key: v['sha']})
    subs.update({'{{VISION}}': vision,
            '{{REPO}}': repo, '{{VERSION}}': version, '{{BASE}}': '', '{{PROTOCOL_ROWS}}': '\n'.join(rows),
            '{{SCRIPT_SHA_SHORT}}': script_sha[:16],
            '{{CORE_DOCX}}': next(x['docx'] for x in files if x['document'] == 'Core Specification'),
            '{{COMP_DOCX}}': next(x['docx'] for x in files if x['document'] == 'Companion Document'),
            '{{CORE_KB}}': str(next(x['bytes'] for x in files if x['document'] == 'Core Specification') // 1024),
            '{{COMP_KB}}': str(next(x['bytes'] for x in files if x['document'] == 'Companion Document') // 1024), '{{NEWSLETTER_ACTION}}': cfg.get('newsletter', {}).get('form_action') or '#subscribe'})
    # Repository-only communications: never read or render internal records here.
    for key in ('CB_LEDGER', 'CB_COUNTS', 'CB_MESSAGES', 'CB_PROTOCOL', 'ARCHIVE_REPORT'):
        subs['{{%s}}' % key] = ''
    pages = []
    # the Companion Explorer: one page per Part, a contents page and a search index, from the Companion's Markdown (one source)
    cpath = os.path.join(ROOT, 'ai', 'Omega42_Companion_V335_Rev451.md')
    if os.path.exists(cpath):
        parts = companion_sections(cpath); index = []
        def render(title, desc, body, navkey, fname):
            pg = layout.replace('{{TITLE}}', html.escape(title)).replace('{{DESC}}', html.escape(desc)).replace('{{NAV}}', nav_html(navkey)) \
                       .replace('{{BODY}}', body).replace('{{SCRIPTS}}', '')
            for k, v in subs.items(): pg = pg.replace(k, v)
            open(os.path.join(out, fname), 'w', encoding='utf-8').write(pg); pages.append(fname)
        toc = []
        for i, (pslug, ptitle, ptags, subsecs) in enumerate(parts):
            fname = 'companion-%s.html' % pslug
            prev = '<a class="btn ghost" href="companion-%s.html">← %s</a>' % (parts[i - 1][0], html.escape(parts[i - 1][1][:40])) if i else ''
            nxt = '<a class="btn ghost" href="companion-%s.html">%s →</a>' % (parts[i + 1][0], html.escape(parts[i + 1][1][:40])) if i + 1 < len(parts) else ''
            chips = ''.join('<span class="chip">%s</span>' % html.escape(t) for t in ptags)
            secs, side = [], []
            for anchor, stitle, stags, lines in subsecs:
                if anchor != 'top':
                    side.append('<a href="#%s">%s</a>' % (anchor, html.escape(stitle[:70])))
                    secs.append('<section id="%s" class="csec"><h2><a class="anchor" href="#%s">§</a> %s %s</h2>%s</section>' % (
                        anchor, anchor, html.escape(stitle), ''.join('<span class="chip">%s</span>' % html.escape(t) for t in stags), companion_body(lines)))
                else:
                    secs.append('<section class="csec">%s</section>' % companion_body(lines))
                index.append(dict(f=fname, a='' if anchor == 'top' else anchor, p=ptitle[:80], t='' if anchor == 'top' else stitle[:120], x=' '.join(lines)))
            body = ('<div class="wide companion"><div class="crumbs mono"><a href="companion.html">Companion Explorer</a> · %s · %s</div>'
                    '<div class="cgrid"><aside class="ctoc">%s</aside><article class="col stack"><h1>%s</h1><div class="row">%s</div>%s'
                    '<div class="row" style="justify-content:space-between">%s%s</div></article></div></div>') % (
                html.escape(version), html.escape(ptitle[:60]), ''.join(side) or '<span class="note">No subsections</span>', html.escape(ptitle), chips, ''.join(secs), prev, nxt)
            render('%s · Omega42 Companion' % ptitle[:70], 'Omega42 Companion, %s: %s' % (version, ptitle), body, 'companion', fname)
            toc.append((pslug, ptitle, ptags, len(subsecs) - 1))
        subs['{{COMPANION_TOC}}'] = ''.join('<a class="ctoc-row" href="companion-%s.html"><span>%s</span><span class="note">%s%s</span></a>' % (
            p, html.escape(t), ' · '.join(html.escape(x) for x in tg[:1]), (' · %d sections' % n) if n else '') for p, t, tg, n in toc)
        subs['{{COMPANION_COUNT}}'] = str(len(toc))
        themes = [('Consciousness and mind', r'conscious|mind|aware|percept|observer|attention|self'), ('Existence and being', r'exist|being|ontolog|nothing|reality|universe|cosmos'),
                  ('Hidden mathematics', r'mathemat|theorem|orbit|spectr|algebra|geometr|number|tower|cycle|proof|lucas|fibonacci'),
                  ('Time, change and memory', r'time|memory|change|history|recurren|evolution'), ('Language, symbol and meaning', r'language|symbol|meaning|word|lexic|semant|narrat'),
                  ('Ethics, society and governance', r'ethic|moral|govern|society|law|justice|vot|economic|constitution'),
                  ('Science and the physical world', r'physic|quantum|biolog|chemi|scien|energy|life'), ('AI and the Navigator', r'\bai\b|artificial|navigat|machine|model|intelligen'),
                  ('Art, music and imagination', r'\barts?\b|music|creativ|imagin|aesthet|beauty|harmon')]
        atlas = []
        for name, rx in themes:
            hits = [(p_, t) for p_, t, tg, n in toc if re.search(rx, t, re.I)]
            if hits:
                atlas.append('<details class="atlas-theme"><summary><b>%s</b> <span class="note">%d parts</span></summary><div class="atlas-links">%s</div></details>' % (
                    name, len(hits), ''.join('<a href="companion-%s.html">%s</a>' % (p_, html.escape(t[:90])) for p_, t in hits)))
        subs['{{COMPANION_ATLAS}}'] = ''.join(atlas)
        json.dump(index, open(os.path.join(out, 'api', 'companion-search.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    subs.setdefault('{{COMPANION_ATLAS}}', '')
    # the Library collection: archive documents as HISTORICAL editions (records/library/register.json, library/)
    lpath = os.path.join(ROOT, 'records', 'library', 'register.json')
    if os.path.exists(lpath):
        lreg, cards = json.load(open(lpath, encoding='utf-8')), []
        for tr in lreg['tranches']:
            for e in tr['editions']:
                fname = 'library-%s-%s.html' % (tr['id'].lower(), e['id'].lower())
                md = open(os.path.join(ROOT, e['file']), encoding='utf-8').read()
                body = ('<div class="wide"><article class="col stack libed"><div class="crumbs mono"><a href="collection.html">The archive collection</a> · %s · %s</div>%s'
                        '<p class="note">Source of this page: <a href="https://github.com/{{REPO}}/blob/main/%s">%s</a> · recompute: <code>python3 %s</code></p></article></div>') % (
                    html.escape(tr['id']), html.escape(e['id']), md_html(md), html.escape(e['file']), html.escape(e['file']), html.escape(tr['script']))
                pg = layout.replace('{{TITLE}}', html.escape(e['title'][:80])).replace('{{DESC}}', html.escape('Library edition %s %s: %s (%s), historical, with recomputation.' % (tr['id'], e['id'], e['title'], e['dated']))) \
                           .replace('{{NAV}}', nav_html('collection')).replace('{{BODY}}', body).replace('{{SCRIPTS}}', '')
                for k, v in subs.items(): pg = pg.replace(k, v)
                open(os.path.join(out, fname), 'w', encoding='utf-8').write(pg); pages.append(fname)
                cards.append('<a class="door c-%s" href="%s"><span class="k">%s · %s · %s · %s</span><h3>%s</h3><p class="note">%s · text: %s · checks: %s</p><span class="go">Open the edition →</span></a>' % (
                    'violet' if e['source'] == 'Google Drive' else 'cyan', fname, html.escape(tr['id']), html.escape(e['id']), html.escape(e['source']), html.escape(e['dated']),
                    html.escape(e['title']), html.escape(e['by']), html.escape(e['text']), html.escape(e['checks'])))
        subs['{{LIBRARY_COLLECTION}}'] = ''.join(cards)
        subs['{{LIBRARY_QUEUE}}'] = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (html.escape(q['family']), html.escape(q['count']), html.escape(q['note'])) for q in lreg['queue'])
    for f in sorted(os.listdir(os.path.join(SITE, 'pages'))):
        src = open(os.path.join(SITE, 'pages', f), encoding='utf-8').read()
        m = re.match(r'<!--(\{.*?\})-->\n', src, re.S); meta = json.loads(m.group(1)); body = src[m.end():]
        nav = nav_html(os.path.splitext(f)[0])
        page = layout.replace('{{TITLE}}', html.escape(meta['title'])).replace('{{DESC}}', html.escape(meta['desc'])).replace('{{NAV}}', nav) \
                     .replace('{{BODY}}', body).replace('{{SCRIPTS}}', ''.join('<script src="assets/%s"></script>' % s for s in meta.get('scripts', [])))
        environments = {'observatory': 'observatory', 'open-mathematics': 'observatory', 'sky': 'observatory', 'elements': 'observatory', 'construct-x': 'laboratory', 'adaptor-lab': 'laboratory', 'workbench': 'laboratory', 'research-suite': 'laboratory', 'library': 'library', 'collection': 'library', 'catalogue': 'library', 'creative': 'atelier', 'imagination': 'atelier', 'philosophy-becoming': 'human', 'aperture': 'human', 'consciousness': 'human', 'being-human': 'human', 'research': 'frontier', 'ambition': 'frontier', 'research-development': 'frontier', 'tome': 'intelligence', 'intelligence': 'intelligence', 'discovery-studio': 'intelligence'}
        environment = environments.get(os.path.splitext(f)[0], 'genesis')
        page = page.replace('<body>', '<body data-environment="%s">' % environment, 1)
        for k, v in subs.items(): page = page.replace(k, v)
        page = mark_living_links(page)
        open(os.path.join(out, f), 'w', encoding='utf-8').write(page); pages.append(f)


    # for machines
    open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n' % site_url)
    open(os.path.join(out, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join('  <url><loc>%s%s</loc></url>\n' % (site_url, p) for p in pages if p != '404.html') + '</urlset>\n')
    # First contact (CB-277 to CB-280): the orientation comes first; evidence, then files from small to large; activation last.
    orient = open(os.path.join(ROOT, 'site', 'assets', 'Understanding-Omega42.md'), encoding='utf-8').read().strip()
    discoveries = open(os.path.join(ROOT, 'site', 'assets', 'Omega42-Discoveries.md'), encoding='utf-8').read().strip()   # concrete, checkable results first (CB-824)
    llms = [discoveries, '', '---', '', orient, '', '---', '', 'Version: %s' % version, '',
            '## Files, smallest first',
            '- [Reproducible discoveries with evidence status (JSON)](%sassets/discoveries.json); checks: %spy/verify_discoveries.py' % (site_url, site_url),
            '- [PenTOME, the executable reasoning mechanism: free download, releases, checksums and verification](%spentome.html); the Core and PenTOME as one package: %sassets/Omega42-Navigator-Core-PenTOME-edition-1.2.zip (open START-HERE.md, or attach Navigator-Light.md, about 130,000 tokens, or Navigator.md, about 400,000); engine package: %sassets/PenTOME-Evaluation-0.5.9-development.zip; capability register: %spentome-capabilities.html' % (site_url, site_url, site_url, site_url),
            '- [Reproducible challenges with solutions](%sassets/ai-challenges.md); [independent evaluation protocol](%sassets/ai-evaluation.md)' % (site_url, site_url),
            '- [The Discovery Edition, the public introduction](%sdiscovery-edition.html)' % site_url,
            '- [Understanding Omega42, this overview](%sassets/Understanding-Omega42.md)' % site_url,
            '- [The findings index, generated from the registers (Markdown)](%sresearch-index.md); JSON: %sapi/research-index.json' % (site_url, site_url),
            '- [The Fibonacci Universe, the central question](%sassets/The-Fibonacci-Universe.md)' % site_url,
            '- [From Fibonacci to Omega42, the seed is not the tree](%sassets/From-Fibonacci-to-Omega42.md)' % site_url,
            '- [Beyond Prompt Engineering, what TOME is and how its value is measured](%sassets/Beyond-Prompt-Engineering.md)' % site_url,
            '- [The Omega42 Curriculum, 42 lessons with computed answers](%sassets/Omega42-Curriculum.md)' % site_url,
            '- [TOME First Light, a light introduction](%sassets/omega42-tome-first-light.md)' % site_url,
            '- [Resident edition, one file for limited context](%sassets/Omega42-Resident-Edition.md)' % site_url,
            '', '## Protocol documents (the release of record)'] + ['- [%s](%s%s): SHA-256 %s; plain text: %s%s' % (f['document'], site_url, f['docx'], f['sha256'], site_url, f['text']) for f in files] + [
            '- [Reference script](%spy/canonical_reference.py): SCRIPT SHA-256 %s' % (site_url, script_sha), '',
            '## Record (JSON)'] + ['- %sapi/%s' % (site_url, k) for k in api] + ['',
            '## Submitting', '- Issue forms at https://github.com/%s/issues/new/choose ; rules for AI agents: https://github.com/%s/blob/main/AI_ACCESS.md' % (repo, repo),
            '- Received Navigator content is reviewed automatically (SNCA; SR-CAS where the domain is already in the record).', '',
            '## Navigator mode is the person\'s choice',
            '- Reading, explaining and checking Omega42 needs no activation. The Navigator documents (%stome.html) take effect only if a person attaches them to a conversation and types the activation phrase themselves.' % site_url, '',
            '## Licences', '- Text CC BY 4.0; code Apache-2.0; the name is a mark (TRADEMARK.md).']
    fresh_line = ('Published revision %s, built %s. Every page carries the same revision in its footer and in <meta name="omega42-revision">. '
                  'If a page you fetched shows an older revision, or none, it is a stored copy: fetch it again with ?rev=%s appended, '
                  'or compare with %sapi/freshness.json.' % (subs['{{REVISION}}'], subs['{{BUILT}}'], subs['{{REVISION_SHORT}}'], site_url))
    llms = [fresh_line, ''] + llms
    json.dump({'_about': 'Publication freshness of the Omega42 website (CB-825). A fetched page whose omega42-revision differs from this revision is a stored copy.',
               'revision': subs['{{REVISION}}'], 'revision_short': subs['{{REVISION_SHORT}}'], 'built_utc': subs['{{BUILT}}'], 'site_url': site_url,
               'cache_busting': 'append ?rev=%s to any page address to bypass a stored copy' % subs['{{REVISION_SHORT}}'],
               'principal_pages': ['index.html', 'for-ai.html', 'discovery-edition.html', 'llms.txt', 'tome.html', 'scientific-appendix.html', 'three-six-nine.html'],
               'markers': {'html_meta': 'omega42-revision, omega42-built', 'footer': 'Published revision', 'llms.txt': 'Published revision'}},
              open(os.path.join(out, 'api', 'freshness.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    open(os.path.join(out, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(llms) + '\n')
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    entries = ''.join('<entry><id>%s#%s</id><title>%s</title><updated>%sT00:00:00Z</updated><link href="https://github.com/%s/blob/main/%s"/>'
                      '<author><name>%s</name></author></entry>\n' % (site_url, html.escape(i['id']), html.escape('%s · %s' % (i['id'], i['title'])),
                      i['date'] or '2026-10-15', repo, html.escape(i['path']), html.escape(i['by'] or 'Ω42')) for i in items[:50])
    open(os.path.join(out, 'feed.xml'), 'w', encoding='utf-8').write(
        '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom"><title>Ω42 open record</title><id>%s</id><updated>%s</updated>'
        '<link href="%s"/>\n%s</feed>\n' % (site_url, now, site_url, entries))
    return dict(pages=pages, api=list(api), version=version)


def md_html(text):
    """A small Markdown subset (headings, paragraphs, lists, block quotes, bold, italic, inline code, tables, fenced code) for the public paper
    (docs/VISION.md) and the Library editions (library/)."""
    def inline(t):
        t = html.escape(t, quote=False)
        t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        return re.sub(r'(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])', r'<i>\1</i>', t)
    out, para, items, rows, code, quote = [], [], [], [], None, []
    def flush():
        if para: out.append('<p>%s</p>' % inline(' '.join(para))); para.clear()
        if quote:
            ps_, cur = [], []
            for q in quote + ['']:
                if q.strip(): cur.append(q.strip())
                elif cur: ps_.append(' '.join(cur)); cur = []
            out.append('<blockquote>%s</blockquote>' % ''.join('<p>%s</p>' % inline(x) for x in ps_)); quote.clear()
        if items:
            def lst(group):
                tag = 'ol' if group[0][1] else 'ul'
                return '<%s>%s</%s>' % (tag, ''.join(group_html(g) for g in group), tag)
            def group_html(g):
                return '<li>%s%s</li>' % (inline(g[2]), lst(g[3]) if g[3] else '')
            top = []
            for nested, ordered, txt in items:
                if nested and top: top[-1][3].append((True, ordered, txt, []))
                else: top.append((False, ordered, txt, []))
            out.append(lst(top)); items.clear()
        if rows:
            cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\|[\s:|-]+\|?$', r.strip())]
            head, body = cells[0], cells[1:]
            out.append('<div class="scroll"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                ''.join('<th>%s</th>' % inline(c) for c in head), ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in body)))
            rows.clear()
    for line in text.splitlines():
        if code is not None:
            if line.strip().startswith('```'): out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(code))); code = None
            else: code.append(line)
            continue
        if line.strip().startswith('```'): flush(); code = []; continue
        if line.lstrip().startswith('|'): (para or items) and flush(); rows.append(line); continue
        if rows: flush()
        m = re.match(r'(#{1,6}) (.*)', line)
        if m: flush(); lv = min(len(m.group(1)) + 1, 6); out.append('<h%d id="%s">%s</h%d>' % (lv, re.sub(r'[^a-z0-9]+', '-', m.group(2).lower()).strip('-')[:60], inline(m.group(2)), lv)); continue
        m = re.match(r'(\s*)(- |\d+\. |\* )', line)
        if m: (para and flush()); items.append((len(m.group(1)) >= 2, m.group(2)[0].isdigit(), line[m.end():])); continue
        if items and line.startswith('  ') and line.strip(): items[-1] = items[-1][:2] + (items[-1][2] + ' ' + line.strip(),); continue
        if line.startswith('>'): (para or items) and flush(); quote.append(line[1:].lstrip() if line[1:2] == ' ' or len(line) == 1 else line[1:]); continue
        if quote: flush()
        if line.strip() in ('---', '***'): flush(); out.append('<hr>'); continue
        if not line.strip(): flush(); continue
        para.append(line.strip())
    if code is not None: out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(code)))
    flush()
    return '\n'.join(out)


def companion_sections(path):
    """The Companion text before Appendix X, split into its Parts: [(slug, title, tags, [(anchor, title, tags, lines)])]."""
    text = open(path, encoding='utf-8').read()
    text = text[:text.find('\n### APPENDIX X')] if '\n### APPENDIX X' in text else text
    def tags_of(t):
        m = re.findall(r'\[([^\]]+)\]', t); return re.sub(r'\s*\[[^\]]+\]', '', t).strip(), m
    def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60] or 'section'
    parts, cur, sub = [], None, None
    for line in text.splitlines():
        m = re.match(r'### (.*)', line)
        if m:
            title, tags = tags_of(m.group(1))
            if not re.match(r'\d', title):
                sm = re.match(r'PART ([\d.]+)', title)
                cur = ('part-' + sm.group(1).replace('.', '-')) if sm else slug(title)
                parts.append([cur, title, tags, []]); sub = None
                parts[-1][3].append(['top', '', [], []]); continue
            nm = re.match(r'([\d.]+)', title)
            if parts: parts[-1][3].append(['s-' + nm.group(1).replace('.', '-').strip('-'), title, tags, []])
            continue
        if parts and line.strip() and line.strip() != '---': parts[-1][3][-1][3].append(line.strip())
    seen = set()
    for p in parts:
        while p[0] in seen: p[0] += '-b'
        seen.add(p[0])
    return parts


def companion_body(lines):
    out, items = [], []
    def flush():
        if items: out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)); items.clear()
    for l in lines:
        e = html.escape(l, quote=False).replace('{', '&#123;').replace('}', '&#125;')
        e = re.sub(r'\[((?:EXPLORATORY|CDT|PROTOCOL|REFERENCE|RESEARCH)[^\]]*)\]', r'<span class="chip">\1</span>', e)
        if re.match(r'[-*] ', l): items.append(e[2:]); continue
        flush()
        q = re.match(r'(Q\d+[a-z]?: .*)', e)
        out.append('<h3 class="q">%s</h3>' % q.group(1) if q and len(e) < 200 else '<p>%s</p>' % e)
    flush()
    return '\n'.join(out)


def questions_html(reg):
    """The World of Questions (records/questions/register.json): category cards for the home page, the full catalogue and cross-field questions."""
    from urllib.parse import urlencode
    E = lambda t: html.escape(t)
    ap = reg['approaches']; n = [0]
    def q(item, show=True):
        n[0] += 1; qid = 'wq-%d' % n[0]
        ask = 'strike.html#' + urlencode({'q': item['q'], 'mode': item['approach'], 'go': '0'})
        return ('<li%s><span id="%s" class="qt">%s</span><span class="qa"><span class="chip">%s</span><button class="mini" type="button" data-copy="#%s">Copy</button>'
                '<a class="mini" href="%s">Ask →</a></span></li>') % ('' if show else ' class="more"', qid, E(item['q']), E(ap[item['approach']]), qid, E(ask))
    home = ''.join('<div class="qcat %s"><a class="k" href="questions.html#%s">%s</a><p class="note">%s</p><ul class="qs">%s</ul>%s</div>' % (
        c['color'], E(c['id']), E(c['name']), E(c['scope']), ''.join(q(x) for x in c['featured'][:2]),
        '<a class="go" href="questions.html#%s">More questions →</a>' % E(c['id']) if c['featured'] else '<a class="go" href="strike.html">Ask anything →</a>') for c in reg['categories'])
    full = ''.join('<section class="qcat %s" id="%s"><h2>%s</h2><p class="note">%s</p><ul class="qs">%s</ul></section>' % (
        c['color'], E(c['id']), E(c['name']), E(c['scope']), ''.join(q(x) for x in c['featured']) or '<li><a class="mini" href="strike.html">Ask anything →</a></li>') for c in reg['categories'])
    cross = ''.join('<div class="qcat c-violet"><span class="k">%s</span><ul class="qs">%s</ul></div>' % (E(x['fields']), q(x)) for x in reg['cross'])
    return {'{{QUESTIONS_HOME}}': home, '{{QUESTIONS_ALL}}': full, '{{QUESTIONS_CROSS}}': cross, '{{QUESTIONS_PRINCIPLE}}': E(reg['principle'])}


def series_svg(series):
    """A small line chart of an announcement's computed series (the visual reveal); colours by series."""
    if not series: return ''
    W, H, P = 560, 220, 34; n = max(len(v) for _, v in series); top = max(max(v) for _, v in series)
    cols = ['#0b8fae', '#c2307f', '#6a3fe0', '#cf5f12']
    X = lambda i: P + i * (W - 2 * P) / (n - 1); Y = lambda y: H - P - y * (H - 2 * P) / top
    out = ['<svg class="reveal" viewBox="0 0 %d %d" role="img" aria-label="computed series">' % (W, H),
           '<line x1="%d" y1="%d" x2="%d" y2="%d" class="axis"/>' % (P, H - P, W - P, H - P)]
    for k, (label, v) in enumerate(series):
        c = cols[k % 4]
        out.append('<polyline fill="none" stroke="%s" stroke-width="2.5" points="%s"/>' % (c, ' '.join('%.1f,%.1f' % (X(i), Y(y)) for i, y in enumerate(v))))
        out += ['<circle cx="%.1f" cy="%.1f" r="3" fill="%s"/>' % (X(i), Y(y), c) for i, y in enumerate(v)]
        out.append('<text x="%d" y="%d" fill="%s">%s (ends at %d)</text>' % (P + 6, 18 + 16 * k, c, html.escape(label), v[-1]))
    out.append('<text x="%d" y="%d" class="axis-t">steps 1 to %d</text></svg>' % (W - P - 90, H - 10, n))
    return ''.join(out)


def universe_svg(reg):
    """The Discovery Universe: announcements, explorations, programmes and challenges as nodes; edges styled by relationship."""
    import math
    nodes = sorted({x for l in reg['links'] for x in l[:2]})
    kind = lambda n: n.split('-')[0]
    ring = {'DF': 0.0, 'EX': 1.0, 'FP': 0.55, 'GC': 0.55, 'XC': 1.0}
    col = {'DF': '#f3c45f', 'EX': '#c9a7ff', 'FP': '#8fe9ff', 'GC': '#ff8a3d', 'XC': '#9be37a'}
    W = H = 460; cx = cy = W / 2; pos = {}
    groups = {}
    for n in nodes: groups.setdefault(kind(n), []).append(n)
    inner = groups.get('DF', [])
    for i, n in enumerate(inner): t = 2 * math.pi * i / len(inner) - math.pi / 2; pos[n] = (cx + 60 * math.cos(t), cy + 60 * math.sin(t))
    mid = groups.get('FP', []) + groups.get('GC', [])
    for i, n in enumerate(mid): t = 2 * math.pi * i / len(mid) + 0.3; pos[n] = (cx + 135 * math.cos(t), cy + 135 * math.sin(t))
    outer = groups.get('EX', []) + groups.get('XC', [])
    for i, n in enumerate(outer): t = 2 * math.pi * i / len(outer) - 0.2; pos[n] = (cx + 200 * math.cos(t), cy + 200 * math.sin(t))
    dash = {'analogy': '3 5', 'formal mapping': '', 'derivation': '', 'program': '1 4', 'programme': '1 4'}
    width = {'analogy': 1.2, 'formal mapping': 2, 'derivation': 3.2, 'program': 1.2, 'programme': 1.2}
    out = ['<svg class="universe" viewBox="0 0 %d %d" role="img" aria-label="The Discovery Universe map">' % (W, H)]
    for a, b, t in reg['links']:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        out.append('<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f" stroke="#cfc9f2" stroke-opacity=".7" stroke-width="%s" stroke-dasharray="%s"><title>%s %s %s</title></line>' % (x1, y1, x2, y2, width[t], dash[t], a, t, b))
    for n in nodes:
        x, y = pos[n]; c = col[kind(n)]
        out.append('<g><circle cx="%.0f" cy="%.0f" r="%d" fill="%s" fill-opacity=".9"/><text x="%.0f" y="%.0f" text-anchor="middle">%s</text></g>' % (x, y, 15 if kind(n) == 'DF' else 11, c, x, y + (30 if kind(n) == 'DF' else 25), n))
    out.append('</svg>')
    return ''.join(out)


def frontier_html(reg):
    """The Discovery Bulletin (the public face of the Daily Frontier) and the Expert Exploration Desk, from records/frontier/register.json."""
    E = lambda t: html.escape(t)
    def card(d):
        status = ''.join('<span class="chip">%s</span>' % E(x) for x in d['status'])
        areas = ' · '.join(E(a) for a in d['areas'])
        comp = ('<h3>What was computed</h3><p>%s <span class="note">(recompute: <code>python3 %s</code>; <a href="https://github.com/{{REPO}}/blob/main/%s">the script</a>)</span></p>' % (E(d['computed']), E(d['script']), E(d['script']))) if d['computed'] else ''
        comp += ('<details class="assume"><summary>Model and assumptions</summary><ul>%s</ul></details>' % ''.join('<li>%s</li>' % E(a) for a in d.get('assumptions', []))) if d.get('assumptions') else ''
        return ('<article class="entry" id="%s"><div class="row"><span class="chip gold">%s</span><span class="chip cls">%s</span><span class="chip">method: %s</span>%s<span class="note">%s · %s</span></div>'
                '<h2>%s</h2><p class="lede"><b>What has emerged.</b> %s</p><p class="note"><b>Scope:</b> %s</p>%s'
                '<h3>Why it matters</h3><p>%s</p><h3>The discovery itself</h3><p>%s</p>%s<h3>Follow the implications</h3><p>%s</p>'
                '<h3>The frontier</h3><p>%s</p><blockquote class="fieldnote"><span class="k">Navigator\'s field note</span>%s</blockquote>'
                '<h3>Join the discovery</h3><p>%s</p><div class="actions"><a class="act" href="submit.html"><b>Extend this idea</b><span>Contribute</span></a>'
                '<a class="act" href="forum.html"><b>Challenge the reasoning</b><span>Critique</span></a><a class="act" href="speculate.html"><b>Connect it to another field</b><span>Explore</span></a></div>'
                '<p class="note">Evidence trail: status %s · related %s · Navigator: %s · %s</p></article>') % (
            E(d['id']), E(d['id']), E(d['class']), E(d['method']), status, E(d['date']), areas, E(d['headline']), E(d['emerged']), E(d.get('scope', '')), series_svg(d['series']),
            E(d['significance']), E(d['model']), comp, E(d['implications']), E(d['frontier']), E(d['field_note']), E(d['challenge']),
            E(', '.join(d['status'])), E(', '.join(d['related'])), E(d['navigator']), E(d['publication']))
    def kind(d):
        if not d.get('script'):
            return 'Speculative frontier', 'Open exploration'
        return 'Mathematical result', 'Computed' + (' · questions left open' if 'Open and unresolved' in d['status'] else '')
    feat = reg.get('featured', {})
    lead = next((d for d in reg['entries'] if d['id'] == feat.get('id')), reg['entries'][0])
    more = ''.join('<a class="door c-violet" href="bulletin.html#%s"><span class="k">%s · %s</span><h3>%s</h3><p class="note">Scope: %s</p><span class="go">Read the announcement →</span></a>' % (
        E(d['id']), E(kind(d)[0] + ' · ' + kind(d)[1]), E(d['id']), E(d['headline']), E(d.get('scope', ''))) for d in reg['entries'] if d is not lead)
    w = reg['weekly']
    weekly = ('<div class="eyebrow">Weekly event · %s · open %s to %s</div><h2>%s</h2><p><b>%s</b></p><p>%s</p><p class="note">%s</p>' % (
        E(w['id']), E(w['opens']), E(w['closes']), E(w['title']), E(w['question']), E('Starting point: ' + w['start']), E(w['recognition'])))
    c = ''.join('<tr><td class="num">%s</td><td>%s</td><td>%s</td></tr>' % (E(x['id']), E(x['challenge']), E(x['expertise'])) for x in reg['challenges'])
    return {'{{BULLETIN_ENTRIES}}': ''.join(card(d) for d in reg['entries']), '{{CHALLENGES}}': c, '{{WEEKLY}}': weekly, '{{UNIVERSE}}': universe_svg(reg),
            '{{BULLETIN_MORE}}': more, '{{LEAD_ID}}': E(lead['id']), '{{LEAD_CLASS}}': E(lead['class']), '{{LEAD_HEADLINE}}': E(lead['headline']),
            '{{LEAD_EMERGED}}': E(lead['emerged']), '{{LEAD_AREAS}}': E(' · '.join(lead['areas'])), '{{LEAD_WEEK}}': E(feat.get('week', 'just announced')),
            '{{LEAD_KIND}}': E(kind(lead)[0]), '{{LEAD_STATE}}': E(kind(lead)[1]), '{{LEAD_SCOPE}}': E(lead.get('scope', ''))}


def selftest():
    import tempfile
    ok = True
    def check(label, c):
        nonlocal ok; print('%-58s %s' % (label, 'PASS' if c else 'FAIL')); ok &= bool(c)
    out = tempfile.mkdtemp(prefix='o42site_')
    r = build(os.path.join(out, 's'), 'example/omega42')
    s = os.path.join(out, 's')
    check('every page is built and carries the layout', all('class="top"' in open(os.path.join(s, p), encoding='utf-8').read() for p in r['pages']))
    check('no template placeholder is left in any page', not any('{{' in open(os.path.join(s, p), encoding='utf-8').read() for p in r['pages']))
    check('links to forms point at the repository', 'github.com/example/omega42/issues/new?template=1-navigation.yml' in open(os.path.join(s, 'submit.html'), encoding='utf-8').read())
    pj = json.load(open(os.path.join(s, 'api', 'protocol.json')))
    check('protocol.json hashes equal the documents', all(f['sha256'] == sha_file(os.path.join(ROOT, 'docs', os.path.basename(f['docx']))) for f in pj['files']))
    check('the reference script is published unchanged', sha_file(os.path.join(s, 'py', 'canonical_reference.py')) == sha_file(os.path.join(ROOT, 'scripts', 'canonical_reference.py')))
    reg = json.load(open(os.path.join(s, 'api', 'register.json')))
    check('register.json carries the domains of records/congruence', len(reg['domains']) == len(cg.load_register()))
    check('llms.txt, robots.txt, sitemap.xml and feed.xml written', all(os.path.exists(os.path.join(s, f)) for f in ('llms.txt', 'robots.txt', 'sitemap.xml', 'feed.xml')))
    shutil.rmtree(out)
    print('SITE BUILD SELFTEST: %s' % ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--selftest']: sys.exit(0 if selftest() else 1)
    if '--out' not in a: print(__doc__); sys.exit(0)
    out = a[a.index('--out') + 1]; repo = a[a.index('--repo') + 1] if '--repo' in a else None
    branch = a[a.index('--branch') + 1] if '--branch' in a else 'main'
    r = build(out, repo)
    if branch != 'main':   # links into the repository follow the branch the site is built from
        for d, _, fs in os.walk(out):
            for f in fs:
                if f.endswith(('.html', '.xml', '.txt', '.js')):
                    fp = os.path.join(d, f); t = open(fp, encoding='utf-8').read()
                    u = t.replace('/blob/main/', '/blob/%s/' % branch).replace('/tree/main/', '/tree/%s/' % branch)
                    if u != t: open(fp, 'w', encoding='utf-8').write(u)
    print('built %d pages and %d data files into %s (%s)' % (len(r['pages']), len(r['api']), out, r['version']))
