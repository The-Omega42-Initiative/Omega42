"""CB-224: audit the pinned diagnostic artifact; not a release approval."""
import hashlib
import html
import io
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

ARCHIVE = 'c36ae57a81166051ba1144568bdcc25b074681ded0f86672af5215c0b8864132'
DOC = 'docs/Omega42_Companion_Document_V335_Rev451_STABLE.docx'
FILES = {
    DOC: 'b7702c05c6ee787144e1e88c32579e203d68a3ad0d777704e430ce2b3918bb36',
    'BASELINE.txt': '29b79bdf68e7b526b8c462b770370fc8a7665698e574fbef23f32320e1ec7066',
    'records/release_documents_SHA256.txt': '8f69395bb541e4d635b509aeb5082fe0fafcb2d0e244612cc0de6a6561d0c2ed',
    'SHA256SUMS': '5c383b771090458c56764a0e566101bb179c4b66efe478baee0455551519b458',
}
TARGETS = {
    'site/assets/Omega42-TOME-Navigator-Set.md': '792029c60a2d3753a3344b0650574308843933c9',
    'site/assets/omega42-tome-navigator.md': '04538f40dfabf1ca82e7820632c78b2986fc4157',
    'tools/build/navigator_downloads.py': '94f8e50c7ca2c3c17fe41a88314b677c91360f91',
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def audit(path):
    raw = Path(path).read_bytes()
    need(sha(raw) == ARCHIVE, 'archive pin')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        need(len(z.namelist()) == len(FILES) and set(z.namelist()) == set(FILES), 'inventory')
        need(z.testzip() is None, 'archive CRC')
        for name, expected in FILES.items():
            need(sha(z.read(name)) == expected, name)
        need(z.read('BASELINE.txt') == b'f6be2cc9c9f2e95c31e7461f3306e790df2fc455\n', 'baseline')
        sums = dict((p, h) for h, p in (line.split('  ', 1) for line in z.read('SHA256SUMS').decode().splitlines()))
        for p in (DOC, 'records/release_documents_SHA256.txt'):
            need(sums[p] == FILES[p], 'manifest '+p)
        with zipfile.ZipFile(io.BytesIO(z.read(DOC))) as d:
            need(d.testzip() is None, 'document CRC')
            for p in d.namelist():
                if p.endswith(('.xml', '.rels')):
                    ElementTree.fromstring(d.read(p))
            xml = d.read('word/document.xml').decode('utf-8')
    seen = set()
    for paragraph in re.findall(r'<w:p[ >].*?</w:p>', xml, re.S):
        lines, cur = [], ''
        for m in re.finditer(r'<w:t(?: [^>]*)?>(.*?)</w:t>|<w:br/>', paragraph, re.S):
            if m.group() == '<w:br/>':
                lines.append(cur); cur = ''
            else:
                cur += html.unescape(m.group(1))
        lines.append(cur)
        for p, expected in TARGETS.items():
            if lines[0] != '# ===== '+p+' BEGIN =====':
                continue
            need(p not in seen, 'duplicate target')
            end = '# ===== '+p+' END ====='
            need(lines[-1] in (end, end+' (no final newline)'), 'end marker')
            b = ('\n'.join(lines[1:-1])+('' if lines[-1] != end else '\n')).encode()
            need(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest() == expected, 'Git blob '+p)
            need(sha(b) == sums[p], 'manifest '+p)
            seen.add(p)
    need(seen == set(TARGETS), 'target inventory')
    print('CB224 ARTIFACT PASS: 4 files; ZIP/XML integrity; 3 pinned embedded blocks')


if __name__ == '__main__':
    audit(sys.argv[1])
