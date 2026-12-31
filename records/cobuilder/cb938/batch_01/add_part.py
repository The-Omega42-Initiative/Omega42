"""Write one verdict part: python3 add_part.py <index> < part.json ; then rerun the merge."""
import json, sys, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent
i = int(sys.argv[1]); v = json.loads(sys.stdin.read())
(H / 'parts' / ('%02d.json' % i)).write_text(json.dumps(v, indent=1, ensure_ascii=False))
subprocess.run([sys.executable, str(H / 'merge_verdicts.py')])
