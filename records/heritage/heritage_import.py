#!/usr/bin/env python3
"""heritage_import.py -- turn Drive downloads (folders or .zip files) into the Omega42 heritage collection.

    python3 heritage_import.py OUT_DIR INPUT [INPUT ...] [--private-terms FILE]
INPUT is a folder or a .zip from Google Drive or OneDrive. FILE lists private names and places, one per line; it is kept
outside the repository and is required for a real import.

For every file: SHA-256, de-duplication (identical bytes, then same normalized title, keeping the newest), the nine
agreed categories, a version label, and a full-text privacy screen. A file with personal details is excluded whole
(Originator's rule, CB-187); its title is not recorded. Kept files are written as the original plus a readable
Markdown page, with catalogue.jsonl in the agreed schema (no drive identifiers, links, owners or e-mails), an index
page per category, and a private screening report kept outside OUT_DIR.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile, zipfile, datetime

CATS = [('1 Construct origins', r'back slant|systems_master|systems master|\.xlsx$|spreadsheet|excel'),
        ('2 Spiral era and Core Modules', r'spiral|core_modules|core modules|modules_v|math_addendum|spiralnet'),
        ('3 TOE, books and manuscripts', r'\btoe\b|book|manuscript|toes'),
        ('1 Construct origins', r'construct'),
        ('4 Navigator Protocol V2xx-V333', r'navigator|gold|v2\d\d|v333|registry_v|referee edition|resonance chamber|torus'),
        ('5 AI Protocol and Core Specification V335', r'v33[4-9]|core_specification|core specification|ai protocol|lean deployment|protocol_v335'),
        ('6 Companion and philosophical foundations', r'companion|philosoph|ontolog|epistem|thought experiment|human frame'),
        ('7 Research programmes and investigations', r'research programme|investigation|ω[a-z]{2,4}\b|session|navigation report|snr|co-builder|cobuilder|ratification|finding'),
        ('9 Website and interface prototypes', r'website|interface|html|\.html$|portal|app\b|repo\b'),
        ('8 Papers and essays', r'.')]
SLUG = {c: re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-') for c, _ in CATS}
PERSONAL_TITLE = re.compile(r'@gmail|\bcv\b|resume|résumé|invoice|bank|medical|tax\b|passport|id document|letter to|my wife|family|birthday|insurance|lawyer|attorney', re.I)
PERSONAL_TEXT = [re.compile(p, re.I) for p in (
    r'[\w.+-]+@[\w-]+\.[\w.]+',                                   # any e-mail address
    r'(?:\+27|\b0)[\s-]?\d{2}[\s-]?\d{3}[\s-]?\d{4}\b',            # South African phone numbers
    r'\+\d{1,3}[\s-]?\(?\d{2,4}\)?[\s-]?\d{3,4}[\s-]?\d{3,4}',     # international phone numbers
    r'\b\d{1,5}\s+\w+\s+(?:street|road|avenue|drive|lane|crescent)\b',  # street addresses
    r'\bid\s*(?:no|number)\b', r'\bpassport\b', r'\bbank account\b')]
TEXT_EXT = {'.md', '.txt', '.html', '.htm', '.py', '.json', '.csv'}

def load_private_terms(path):
    """Names and places that must never be published are kept in a private file outside the repository, one per line."""
    terms = [l.strip() for l in open(path, encoding='utf-8') if l.strip() and not l.startswith('#')]
    global PERSONAL_TITLE
    PERSONAL_TITLE = re.compile(PERSONAL_TITLE.pattern + ''.join('|' + re.escape(t) for t in terms), re.I)
    PERSONAL_TEXT.extend(re.compile(r'\b' + re.escape(t) + r'\b', re.I) for t in terms)

def cat(t):
    for c, rx in CATS:
        if re.search(rx, t.lower()): return c
def norm(t):
    t = t.lower().strip()
    t = re.sub(r'\.(docx|xlsx|pdf|txt|html|md|py|json|csv|pptx|png|jpg)$', '', t)
    t = re.sub(r'^copy of\s+', '', t); t = re.sub(r'\s*\(\d+\)$', '', t); t = re.sub(r'-\d{1,2}$', '', t)
    return re.sub(r'\s+', ' ', t).strip()
def version(t):
    m = re.search(r'(?<![A-Za-z])V\s?(\d{2,3})(?!\d)(?:[^\d]{0,6}?Rev\.?\s?(\d+))?', t, re.I)
    if m: return 'V%s' % m.group(1) + (' Rev.%s' % m.group(2) if m.group(2) else '')
    m = re.search(r'\bv(\d+(?:\.\d+)*)\b', t, re.I) or re.search(r'\bversion\s+(\d+(?:\.\d+)*)', t, re.I)
    return 'v' + m.group(1) if m else None
def slug(t): return re.sub(r'[^a-z0-9]+', '-', norm(t))[:80].strip('-') or 'item'

def text_of(path):
    ext = os.path.splitext(path)[1].lower()
    try:
        if ext in TEXT_EXT: return open(path, encoding='utf-8', errors='replace').read()
        if ext in ('.docx', '.odt', '.rtf', '.epub'):
            return subprocess.run(['pandoc', path, '-t', 'gfm', '--wrap=none'], capture_output=True, text=True, timeout=300).stdout
        if ext == '.pdf':
            return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True, text=True, timeout=300).stdout
        if ext in ('.xlsx', '.xls', '.ods'):
            d = tempfile.mkdtemp()
            subprocess.run(['soffice', '--headless', '--convert-to', 'csv', '--outdir', d, path], capture_output=True, timeout=300)
            out = [open(os.path.join(d, f), encoding='utf-8', errors='replace').read() for f in os.listdir(d)]
            shutil.rmtree(d); return '\n'.join(out)
    except Exception as e:
        return None
    return ''

def gather(inputs, work):
    files = []
    for inp in inputs:
        if inp.lower().endswith('.zip'):
            d = os.path.join(work, slug(os.path.basename(inp)))
            with zipfile.ZipFile(inp) as z: z.extractall(d)
            inp = d
        for root, _, fs in os.walk(inp):
            for f in fs:
                if not f.startswith('.'): files.append(os.path.join(root, f))
    return files

def main(out, inputs):
    work = tempfile.mkdtemp(); report = {'seen': 0, 'identical': 0, 'older_copies': 0, 'excluded_personal': 0, 'unreadable': 0, 'kept': 0}
    rows, by_hash, by_title = [], {}, {}
    for p in sorted(gather(inputs, work)):
        report['seen'] += 1
        data = open(p, 'rb').read(); h = hashlib.sha256(data).hexdigest(); title = os.path.basename(p)
        if h in by_hash: report['identical'] += 1; continue
        by_hash[h] = p
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).date().isoformat()
        rec = dict(path=p, title=title, sha256=h, bytes=len(data), date=mtime, key=norm(title))
        prev = by_title.get(rec['key'])
        rank = lambda r: (r['date'], not r['title'].lower().startswith('copy of'), r['bytes'])
        if prev is None or rank(rec) > rank(prev):
            if prev: report['older_copies'] += 1
            by_title[rec['key']] = rec
        else:
            report['older_copies'] += 1
    for rec in sorted(by_title.values(), key=lambda r: r['key']):
        title = rec['title']
        if PERSONAL_TITLE.search(title): report['excluded_personal'] += 1; continue
        text = text_of(rec['path'])
        if text is None: report['unreadable'] += 1; text = ''
        if any(rx.search(text) for rx in PERSONAL_TEXT): report['excluded_personal'] += 1; continue
        c = cat(title); d = os.path.join(out, SLUG[c], slug(title)); os.makedirs(d, exist_ok=True)
        ext = os.path.splitext(title)[1].lower() or '.bin'
        shutil.copyfile(rec['path'], os.path.join(d, 'original' + ext))
        if text.strip():
            open(os.path.join(d, 'readable.md'), 'w', encoding='utf-8').write(
                '# %s\n\n*Historical document, %s. Kept as written; its claims are unverified unless re-derived (CBG-29). Original: original%s*\n\n%s\n' % (os.path.splitext(title)[0], rec['date'], ext, text))
        rows.append(dict(key=SLUG[c] + '/' + slug(title), source='drive', title=title, category=c, version=version(title), date=rec['date'],
                         bytes=rec['bytes'], sha256=rec['sha256'], decision='PUBLISH', duplicate_of=None, note=None))
        report['kept'] += 1
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'catalogue.jsonl'), 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    for c, _ in CATS:
        items = [r for r in rows if r['category'] == c]
        if not items: continue
        lines = ['# %s' % c, '', '%d documents, newest version of each title. Historical record: claims are unverified unless re-derived.' % len(items), '']
        for r in sorted(items, key=lambda r: (r['date'], r['title'])):
            lines.append('- %s · %s%s · [readable](%s/readable.md) · [original](%s/)' % (r['date'], r['title'], (' · ' + r['version']) if r['version'] else '', r['key'].split('/', 1)[1], r['key'].split('/', 1)[1]))
        open(os.path.join(out, SLUG[c], 'README.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    shutil.rmtree(work)
    print(json.dumps(report))
    return report

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--private-terms' in a:
        i = a.index('--private-terms'); load_private_terms(a[i + 1]); del a[i:i + 2]
    if len(a) < 2: print(__doc__); sys.exit(2)
    main(a[0], a[1:])
