from bridge import X,receipt as r
import strict_gateway as g
q=dict(op='investigate',params=dict(depth=2,mode='EXPLOIT',declared_class='polynomial',observable={'poly':[[1,0,1]]}))
s=g.execute(q)
rec=r.outer_receipt(q,s)
for field in ('trace','engine'):
    try: print(field,r.check(q,dict(s,**{field:None}),rec)['verdict'])
    except Exception as e: print(field,type(e).__name__)
for args in [(0,[4],2,False),(0,[],2,3),(-1,[],0,0)]:
    try:print(args,X.next_reading(*args))
    except ValueError:print(args,'REJECTED')
