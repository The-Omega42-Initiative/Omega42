# (saved copy of the one-liner used to produce m2_p17.txt)
import sys; sys.path.insert(0,'/home/claude/arms/ordinary')
from mval import mval
p=int(sys.argv[1]) if len(sys.argv)>1 else 17
print([b for b in range(p*p) if mval(b,p,3)[1]>=2 and b%p not in (0,1,2,p-2,p-1)])
