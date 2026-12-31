"""Research receipt check for pinned 0.5.5 successful DISCOVER examples only."""
import json,hashlib,copy
def digest(x):
 return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
source={'engine':'pentome_candidate_v04.py','engine_blob':'83910e8f1b3b4cb8b21d90e762bb03d36d7848d5','engine_version':'0.4-development'}
def matches(request,response):
 try:
  body=copy.deepcopy(response)
  trace=body.pop('trace')
  if body.pop('engine')!=source or body['version']!='0.5-development':return False
  if body['execution']!='EXECUTED' or body['outcome']!='RELEASED' or body['verification']!='EXHAUSTIVE':return False
  body['version']=source['engine_version']
  return (trace['request_sha256']==digest(request) and body['request_sha256']==digest(request['params']) and trace['response_sha256']==digest(body))
 except (KeyError,TypeError,ValueError,AttributeError):return False
if __name__=='__main__':
 rows=json.load(open('bridge-receipts.json'))
 for i,row in enumerate(rows):
  x=row['request'];y=row['receipt']
  assert matches(x,y)
  assert not matches(x,rows[i-1]['receipt'])
  bad=copy.deepcopy(y);bad['stages'][1]['states_in_scope']+=1
  assert not matches(x,bad)
  assert not matches(x,{'execution':'EXECUTED','outcome':'RELEASED'})
  assert not matches(x,dict(y,version='other'))
 print(len(rows),'matched;',4*len(rows),'mismatches rejected')
