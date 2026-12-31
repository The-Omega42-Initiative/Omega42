"""CB591 check: amortized reuse arithmetic, V=765, R=468, F=765."""
V,R,F=765,468,765
for n in (1,2,3): print(n,"batches reuse",V+n*R,"fresh",n*F)
d=F-R; print("break-even n=floor(V/d)+1 =",V//d+1)
