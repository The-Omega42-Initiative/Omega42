"""PenTOME 0.3 candidate: discoverable bounded execution and receipts."""
import hashlib,json,sys
import pentome_candidate_v02 as V
import pentome_cyclotomic as C
from pentome_candidate import integer
VERSION='0.3-candidate'
REGISTRY={
 'population':('Fibonacci counts and signatures',['depth'],'depth 0..100; type-0/type-1 counts'),
 'retrieve':('Exact affine geometry',['depth','index'],'depth 0..100; zero-based valid index'),
 'locate':('Compatible geometric addresses',['depth','point'],'closed box; optional radius and budget; incomplete results retain unexamined intervals'),
 'infer':('Stationary ratio reconstruction',['depth1','depth2'],'exact normalized area bags of size 2 and 5; fixed topology'),
 'inquire':('Finite codebook inquiry',['codes'],'binary strings; optional transcript and errors; global mismatch budget'),
 'residual':('Sparse anomaly reconstruction',['depth','values'],'known baseline; synthetic exact squared sums and signed leaf reads'),
 'weighted_inquire':('One-lie threshold inquiry',['depth','horizon'],'golden depth <=6; multi depth <=4; boolean transcript'),
 'graph':('Additive graph coherence',['vertices','modulus','edges'],'modular differences; optional single-edge repair'),
 'cyclotomic_retrieve':('Exact cyclotomic geometry',['depth','index'],'depth 0..100; integer coefficients in fifth-root ring'),
 'cyclotomic_orders':('Modular order witnesses',['depth'],'3-adic depth 1..100; prime-divisor witnesses'),
}
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def execute(request):
    try:
        if not isinstance(request,dict):raise ValueError('request object required')
        op=request['op'];p=request.get('params',{})
        if not isinstance(p,dict):raise ValueError('params object required')
        if len(canonical(request))>100000:raise ValueError('request exceeds 100000 encoded characters')
        if op=='registry':return {'version':VERSION,'execution':'EXECUTED','result':{k:{'purpose':v[0],'required':v[1],'contract':v[2]} for k,v in REGISTRY.items()}}
        if op not in REGISTRY:raise ValueError('unknown operation')
        if any(k not in p for k in REGISTRY[op][1]):raise ValueError('required parameter missing')
        if op=='cyclotomic_retrieve':r={'execution':'EXECUTED','result':C.retrieve(integer(p['depth'],0,100),p['index'])}
        elif op=='cyclotomic_orders':r={'execution':'EXECUTED','result':C.orders(integer(p['depth'],1,100))}
        else:r=V.execute(request)
        r['version']=VERSION;r['operation']=op
        # Hash JSON roundtrip to normalize integer object keys and tuples.
        r=json.loads(json.dumps(r));r['trace']={'request_sha256':digest(request),'response_sha256':digest(r),'contract':REGISTRY[op][2],'scope':'execution receipt, not independent proof'}
        return r
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,OverflowError,RecursionError) as e:return {'version':VERSION,'execution':'NOT COMPUTED','error':str(e)}
if __name__=='__main__':
    try:print(json.dumps(execute(json.load(sys.stdin))))
    except (ValueError,TypeError) as e:print(json.dumps({'execution':'NOT COMPUTED','error':str(e)}))
