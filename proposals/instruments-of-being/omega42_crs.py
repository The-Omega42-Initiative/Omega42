"""Omega42 CRS prototype: paired, gold-labelled reasoning evaluation."""
import json, sys, unittest

def evaluate(rows):
    groups={k:[] for k in ('invariant','changing')}
    seen=set()
    for r in rows:
        if r['id'] in seen: raise ValueError('duplicate pair')
        seen.add(r['id'])
        g,h,a,b=(r[k] for k in ('gold_before','gold_after','answer_before','answer_after'))
        if not all(isinstance(x,str) and x.strip() for x in (g,h,a,b)): raise ValueError('nonempty labels required')
        kind='invariant' if g==h else 'changing'
        groups[kind].append((a==g and b==h,(a==b)==(g==h),a==g,b==h))
    if not all(groups.values()): raise ValueError('both perturbation classes required')
    out={}
    for k,v in groups.items():
        n=len(v);out[k]={'n':n,'paired_accuracy':sum(x[0] for x in v)/n,'transition_accuracy':sum(x[1] for x in v)/n,'answer_accuracy':sum(x[2]+x[3] for x in v)/(2*n)}
    out['balanced_paired_accuracy']=sum(v['paired_accuracy'] for v in out.values())/2
    return out

def sample(a,b,c,d):
    return [dict(id='i',gold_before='yes',gold_after='yes',answer_before=a,answer_after=b),dict(id='c',gold_before='yes',gold_after='unknown',answer_before=c,answer_after=d)]
class Tests(unittest.TestCase):
    def test_perfect(self): self.assertEqual(evaluate(sample('yes','yes','yes','unknown'))['balanced_paired_accuracy'],1)
    def test_constant(self): self.assertEqual(evaluate(sample('yes','yes','yes','yes'))['balanced_paired_accuracy'],.5)
    def test_wrong_flip(self):
        x=evaluate(sample('no','no','no','yes'));self.assertEqual(x['balanced_paired_accuracy'],0);self.assertEqual(x['changing']['transition_accuracy'],1)
    def test_missing(self):
        with self.assertRaises(ValueError): evaluate(sample('yes','yes','yes','unknown')[:1])
    def test_duplicate(self):
        r=sample('yes','yes','yes','unknown');r[1]['id']='i'
        with self.assertRaises(ValueError): evaluate(r)
if __name__=='__main__':
    if sys.argv[1:]==['--selftest']: unittest.main(argv=[sys.argv[0]])
    else:
        with open(sys.argv[1],encoding='utf8') as f: print(json.dumps(evaluate(json.load(f)),indent=2))
