"""Compare answer computation only. Same inputs, exclude host, rendering and receipt costs."""
import sys,time,statistics
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import navigator as n
def bench():
    for m in (9,27,81):
        cases=[n.bridge.Question(m,a,x,t,3) for t in range(1,13) for a in range(min(m,10)) for x in range(m)]
        def old():return [n.bridge.solve(q)[0] for q in cases]
        def new():return [n.fast_pair.pair(q.m,q.a,q.time,q.reading,q.target)[0] for q in cases]
        if old()!=new():raise RuntimeError('mismatch')
        t={old:[],new:[]}
        for i in range(7):
            for fn in ((old,new) if i%2==0 else (new,old)):
                start=time.perf_counter()
                fn()
                t[fn].append(time.perf_counter()-start)
        a,b=[statistics.median(t[fn]) for fn in (old,new)]
        print('modulus %d, %d cases, median of 7 batches, prior %.3f ms, direct %.3f ms, %.2fx'%(m,len(cases),1000*a,1000*b,a/b))
if __name__=='__main__':bench()
