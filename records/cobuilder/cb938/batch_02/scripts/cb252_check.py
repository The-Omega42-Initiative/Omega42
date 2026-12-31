# Independent recomputation of the CB-252 allocation model.
A=[(h,r,12-h-r) for h in range(13) for r in range(13-h)]
def out(a,c=4): h,r,e=a; return (4*h+r, 2*h+4*r+e, h+2*r+c*e)
O={a:out(a) for a in A}
dom=lambda p,q: all(x>=y for x,y in zip(p,q)) and p!=q
nd=[a for a in A if not any(dom(O[b],O[a]) for b in A)]
print('allocations',len(A),'nondominated',len(nd))
for i,nm in enumerate('HRE'):
    m=max(O[a][i] for a in A); print('max',nm,[(a,O[a]) for a in A if O[a][i]==m])
s=max(sum(O[a]) for a in A); arg=[a for a in A if sum(O[a])==s]
print('equal-weight max',s,'count',len(arg),'all e=0',all(a[2]==0 for a in arg))
print('threshold each>=20',sum(all(x>=20 for x in O[a]) for a in A),'robust (c=3)',sum(all(x>=20 for x in out(a,3)) for a in A))
mm=max(min(O[a]) for a in A); print('maximin',mm,[(a,O[a]) for a in A if min(O[a])==mm])
