"""acknowledge.py -- the four-class acknowledgement of ChatGPT's mailbox-2 commits 2e791803..d30030f1 (CB-914).

Classes (Originator): (a) no new submissions; (b) already processed by an earlier instance; (c) awaiting verification;
(d) awaiting integration. A commit is (c) when its subject asks for review, replay or verification or records a result
for Claude; (b) when it closes, archives or preserves an item that ChatGPT or an earlier record already settled;
otherwise (d). Rows touching the PenTOME runtime are marked ANSWERED-CB-914 where this record answers them.
    python3 records/cobuilder/cb914/acknowledge.py > records/cobuilder/cb914/acknowledge.txt
"""
import re, subprocess, collections
RANGE = "2e791803..d30030f1"
log = subprocess.run(["git", "log", "--reverse", "--format=%h|%ad|%s", "--date=short", RANGE],
                     check=True, capture_output=True, text=True).stdout.strip().splitlines()
C = re.compile(r"\b(review|replay|verif|notify claude|request claude|for claude|invite|urgent)", re.I)
B = re.compile(r"^(close|archive|preserve|prioritize)\b", re.I)
P = re.compile(r"pentome|runtime|engine|gateway|stress|economy|execution recovery|ci recovery|acceptance|replay|readiness|"
               r"assimilation|portable|sophontic|network|excitation|bounded noise|irregular graph|geometry-first|equal-current", re.I)
rows, count = [], collections.Counter()
for line in log:
    h, d, s = line.split("|", 2)
    cls = "b" if B.search(s) else "c" if C.search(s) else "d"
    act = "ANSWERED-CB-914" if P.search(s) else "-"
    count[cls] += 1; count[act] += 1
    rows.append("%s %s (%s) %-16s %s" % (h, d, cls, act, s))
print("ChatGPT commits %s: %d" % (RANGE, len(rows)))
print("class counts: b %d, c %d, d %d; touching the PenTOME runtime: %d" % (count["b"], count["c"], count["d"], count["ANSWERED-CB-914"]))
print("\n".join(rows))
