# Independent recomputation of CB-242 output identifiers for the archived registry packets (CB-242..249).
import json, hashlib, glob, os, sys
def can(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def h(dom,x): return hashlib.sha256((dom+"\n"+can(x)).encode('utf-8')).hexdigest()
for f in sorted(glob.glob(sys.argv[1]+'/CB-*.json')):
    d=json.load(open(f)); r=d['record']
    ids={'output':'O42-O1-'+h('omega42/output/1',r),'content':'O42-C1-'+h('omega42/content/1',r['body']),
         'question':'O42-Q1-'+h('omega42/question/1',r['question']),
         'formal':None if r['formal_problem'] is None else 'O42-F1-'+h('omega42/formal/1',r['formal_problem'])}
    print(os.path.basename(f),'output id',ids['output'],'all ids match stored',ids==d['ids'],'parents',r.get('parents'))
print('sha256 abc',hashlib.sha256(b'abc').hexdigest()[:16],'empty',hashlib.sha256(b'').hexdigest()[:16])
