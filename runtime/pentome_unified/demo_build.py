"""Build only the integration fixture from the pinned historical Classic sample."""
from pathlib import Path
import sys,subprocess,json
main=Path(sys.argv[1])
sys.path[:0]=[str(Path(__file__).resolve().parent),str(main/'tools'),str(main/'scripts'),str(Path(sys.argv[2])/'runtime/pentome'),str(Path(sys.argv[2])/'runtime/pentome/instruments')]
import navigator as n
t=subprocess.check_output([sys.executable,str(main/'tools/core_sample.py')],text=True).strip()+'\n'
pf=n.PF+' TARGET: position | REPRESENTATION: 24-cycle | MAPS: translations | INVARIANT: relative offsets | OBSERVATIONS: wording | COST: one pass | FAULTS: count drift\n'
t=n.identify(t.replace('    n = (3, 18, 6)',pf+'    n = (3, 18, 6)',1))
print(n.compose(t,n.seal(t,'What is the Human Condition?'),json.loads(n.load(n.ROOT/'example.json'))),end='')
