"""CB512: phase mixing, observation fibers and finite-grid recurrence.
Free transport model, not nonlinear self-consistent Vlasov-Poisson solver.
"""
import math, cmath, json
from fractions import Fraction
from collections import Counter
import pentome_trace_cb509 as T
def fib_orbit(a,b,n=24):
    out=[]
    for _ in range(n):
        out.append((a,b));a,b=b,(a+b)%9
    return out
# Exact canonical observation partition from the installed CB400 engine.
req={"operation":"observe.channelCensus","input":{"m":9,"set":[0,2,3,4]}}
trace=T.create(req,{"subproblem":"Finite reversible observation fibers","assumptions":["Canonical mod9 recurrence","Binary first coordinate aperture"],"alternatives":["Full state observation"],"limitations":["Not a physical plasma model"]})
assert T.verify(trace,True)["replay"]=="MATCH"
print("OBSERVATION",json.dumps(trace["response"]["native_response"]))
# Exact phase reversal on a finite velocity grid: roots of unity on equally spaced velocities.
for N in (32,64,128):
    dv=12/N;k=.5;period=2*math.pi/(k*dv)
    vs=[(j-(N-1)/2)*dv for j in range(N)]
    w=[math.exp(-v*v/2) for v in vs];w=[x/sum(w) for x in w]
    def obs(t):return sum(a*cmath.exp(-1j*k*v*t) for a,v in zip(w,vs))
    assert abs(abs(obs(period))-1)<1e-12
    assert abs(obs(period/2))<1e-12
    print("GRID",N,period,abs(obs(period/2)),abs(obs(period)))
# Echo toy model: two free-transport modes and instantaneous multiplication at tau.
# product exp(i*k2*x)*conj(exp(i*k1*(x-v*tau))) evolves at k3=k2-k1.
k1,k2,tau=2,5,6
k3=k2-k1;te=Fraction(k2*tau,k3)
assert k1*tau-k3*(te-tau)==0
print("ECHO",k1,k2,tau,k3,str(te))
# Continuous Gaussian phase mixing and Hermite projection: Poisson occupation.
for t in (0,2,4,8,12):
    a=.5*t;mu=a*a
    p8=math.exp(-mu)*sum(mu**j/math.factorial(j) for j in range(9))
    print("MIX",t,math.exp(-mu/2),p8,math.sqrt(1+2*mu))
# Time reversal and antipode on all states.
for a in range(9):
    for b in range(9):
        x,y=a,b
        for _ in range(12):x,y=y,(x+y)%9
        assert (x,y)==((-a)%9,(-b)%9)
        for _ in range(12):x,y=y,(x+y)%9
        assert (x,y)==(a,b)
print("CB512 PASS: all 81 antipodes and closures; finite aperture trace replay; three grid recurrences; echo algebra")
open("CB512_TRACE.json","w").write(json.dumps(trace,indent=2)+"\n")
