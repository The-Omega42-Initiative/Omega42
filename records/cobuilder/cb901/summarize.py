"""CB-901: summary of adaptive.txt. For each method: geometric mean and worst case, over the 15 cells, of its median error
divided by the per-cell best fixed method; REC abstentions count as missing (excluded from its averages, listed)."""
import re, math
rows = []
for line in open('adaptive.txt'):
    m = re.match(r'(S\d .+?)\s+p = ([\d.]+)\s+(.*?)\s+\|', line)
    if not m: continue
    vals = dict(re.findall(r'(LIN|SPL|VP|REC|OMP|ADAPT|ORACLE)\s+([\d.]+|-)', m.group(3)))
    rows.append((m.group(1).strip(), float(m.group(2)), {k: (float(v) if v != '-' else None) for k, v in vals.items()}))
fixed = ['LIN', 'SPL', 'VP', 'REC', 'OMP']
out = {}
for meth in fixed + ['ADAPT', 'ORACLE']:
    ratios = []
    for s, p, v in rows:
        best = min(v[k] for k in fixed if v[k] is not None)
        if v[meth] is not None: ratios.append(v[meth] / best)
    out[meth] = (len(ratios), math.exp(sum(math.log(r) for r in ratios) / len(ratios)), max(ratios))
    print('%-6s cells %2d  geometric mean vs best fixed %.2f  worst %.2f' % (meth, *out[meth]))
wins = sum(1 for s, p, v in rows if v['ADAPT'] <= min(v[k] for k in fixed if v[k] is not None) * 1.10)
print('ADAPT within 10 %% of the best fixed method in %d of %d cells' % (wins, len(rows)))
ok = out['ADAPT'][2] < min(out[m][2] for m in fixed)
print('PASS' if ok else 'FAIL', 'the selector has a smaller worst case than every fixed method')
