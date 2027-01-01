import json,subprocess,sys
for i,terms in [(4,[[1,0,2],[0,1,3]]),(5,[[1,0,3],[0,1,5]])]:
    req=dict(request=dict(op='investigate',params=dict(mode='EXPLOIT',depth=2,declared_class='polynomial',observable=dict(poly=terms))),wording='First-coordinate Fibonacci observation at step '+str(i)+' modulo 9.')
    def run(op,data):
        return json.loads(subprocess.check_output([sys.executable,'-I','pkg/engine/pentome/evaluate.py',op],input=json.dumps(data),text=True))
    req.update(run('receipt',req))
    req['verification']=run('replay',req)
    assert req['verification']['verdict']=='MATCH'
    print(i,req['response']['outcome'],req['response']['costs'],req['verification'])
    open(f'engine{i}.json','w').write(json.dumps(req,indent=2))
