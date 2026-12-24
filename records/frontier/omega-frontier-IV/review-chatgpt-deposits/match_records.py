"""match_records.py -- for each replayed 23 December instrument: which ChatGPT record presents it, and what fraction of
the distinctive integers (>= 10, not years) in the instrument's actual output appear in that record's text.
A low fraction does not mean an error (records summarize); a record number absent from the output is listed for reading."""
import re, glob, os, subprocess
S = '/tmp/claude-0/-home-claude-omega42/d9db726c-a5cd-50ae-adf0-4bba9bfb1adb/scratchpad/replay23'
recs = {f: open(f, encoding='utf-8', errors='replace').read() for f in glob.glob('records/cobuilder/*chatgpt*.md')}
for f in sorted(os.listdir(S)):
    if not f.endswith(('.js', '.py')): continue
    cmd = ['node', f] if f.endswith('.js') else ['python3', '-I', f]
    out = subprocess.run(cmd, capture_output=True, text=True, cwd=S, timeout=180).stdout
    nums = {n for n in re.findall(r'(?<![\d.])\d{2,}(?![\d.])', out) if not (1900 <= int(n) <= 2099)}
    owners = [r for r, t in recs.items() if f in t]
    if not owners:
        print('%-40s output integers %4d | no ChatGPT record names it' % (f, len(nums))); continue
    best = max(owners, key=lambda r: sum(1 for n in nums if re.search(r'(?<!\d)%s(?!\d)' % n, recs[r].replace(',', ''))))
    t = recs[best].replace(',', '')
    hit = [n for n in nums if re.search(r'(?<!\d)%s(?!\d)' % n, t)]
    rec_nums = {n for n in re.findall(r'(?<![\d.])\d{3,}(?![\d.])', t) if not (1900 <= int(n) <= 2099)}
    print('%-40s output integers %4d, found in %s: %d (%s); record numbers >= 100 not in output: %d'
          % (f, len(nums), os.path.basename(best), len(hit), ('%.0f%%' % (100 * len(hit) / len(nums))) if nums else '-', len(rec_nums - nums)))
