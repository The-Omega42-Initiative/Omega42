"""Audit generated Omega42 HTML. Usage: python3 audit_site.py BUILD_DIRECTORY.
Standard library only. Reports unresolved local links and fragments; no network.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import sys

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.duplicates=[]; self.links=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get("id"):
            if a["id"] in self.ids: self.duplicates.append(a["id"])
            self.ids.add(a["id"])
        for key in ("href","src"):
            if a.get(key): self.links.append(a[key])

def audit(root):
    root=root.resolve(); pages={}; errors=[]
    for p in root.rglob("*.html"):
        parser=Page(); parser.feed(p.read_text(encoding="utf-8")); pages[p]=parser
    if not pages: return ["No generated HTML found"]
    for p, page in pages.items():
        for i in page.duplicates: errors.append(f"{p}: duplicate id {i}")
        for link in page.links:
            u=urlsplit(link)
            if u.scheme or u.netloc: continue
            if "{{" in link: errors.append(f"{p}: unresolved template {link}"); continue
            target=(p.parent/unquote(u.path)).resolve() if u.path else p
            if u.path.startswith("/"): target=(root/unquote(u.path.lstrip("/"))).resolve()
            if not target.is_relative_to(root): errors.append(f"{p}: outside audit root {link}"); continue
            if target.is_dir(): target=target/"index.html"
            if not target.exists(): errors.append(f"{p}: missing {link}")
            elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
                errors.append(f"{p}: missing fragment {link}")
    return errors

if __name__=="__main__":
    errors=audit(Path(sys.argv[1]))
    print("\n".join(errors) if errors else "PASS: local links and IDs")
    sys.exit(bool(errors))
