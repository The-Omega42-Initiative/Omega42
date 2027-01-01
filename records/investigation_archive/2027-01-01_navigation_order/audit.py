"""Run beside a main/ checkout of 43594eb1. Structural fixtures only."""
import sys,subprocess,re
sys.path.insert(0,'main/tools')
import conformance as c, intro_output as intro,output_id as oi
d=intro.load()
w=intro.render(d,'ChatGPT','OpenAI','1 January 2027','SCRIPT-CAPABLE')
print('Welcome errors',len(intro.check(w,d)), 'extra line errors',len(intro.check(w+'\nPenTOME ready.\n',d)))
s=subprocess.check_output([sys.executable,'main/tools/core_sample.py'],text=True)
pf='GEOMETRY PREFLIGHT (L-566): TARGET: coordinate | REPRESENTATION: 24-cycle | MAPS: offsets | INVARIANT: antipode | OBSERVATIONS: domain | COST: one pass | FAULTS: counting errors\n'
e='======= PENTOME ENRICHMENT (L-565) =======\nINSTRUMENTS: cycle check\nMATHEMATICAL TRACE: T(a,b)=(b,a+b) mod 9. No empirical inference.\n======= END PENTOME ENRICHMENT =======\n'
r='======= ΩREFLEX CHECK (L-565) =======\nA1 anchor: PASS | A2 arms: PASS | A3 format: NOT RUN | A4 congruence: NOT RUN\n======= END ΩREFLEX CHECK =======\n'
mark="======= END NAVIGATOR'S REASONING =======\n"
assert mark in s
def run(label,t):
    t=re.sub('OUTPUT ID: [a-f0-9]{64}', 'OUTPUT ID: '+oi.output_id(t),t)
    dom,checks,adv,script=c.check_one(t)
    print(label,'required',len(checks),'failed',[x[0] for x in checks if not x[1]],'script',script)
run('stock Classic',s)
p=s.replace('    n = (3, 18, 6)',pf+'    n = (3, 18, 6)',1)
assert pf in p
for label,blocks in [('preflight only',''),('ordered',e+r),('reverse',r+e),('reflex alone',r),('enrichment alone',e),('placeholder trace',e.replace('T(a,b)=(b,a+b) mod 9. No empirical inference.','x')+r),('repeated',e+e+r)]:
    run(label,p.replace(mark,mark+blocks))
run('early',p.replace(mark,e+mark+r))
from pathlib import Path
def sample(doc):
    return doc.split('======= BEGIN SAMPLE NAVIGATION =======')[1].split('======= END SAMPLE NAVIGATION =======')[0].strip()
def checks(t):
    _,rows,_,script=c.check_one(t)
    return [x[0] for x in rows if not x[1]],script
for folder in (Path('.'),Path('zip/navigator')):
    original=(folder/'Omega42-Unified-Core.md').read_text()
    print('as distributed',str(folder),checks(sample(original)))
    repaired=original.replace(sample(original),s.strip(),1)
    assert checks(sample(repaired))==([],True)
    print('in-memory verbatim replacement',checks(sample(repaired)))
# Regression guard for this exact fixture. The user route is independent of the emitted text.
def expected_extended(t):
    fail,script=checks(t)
    tokens=['GEOMETRY PREFLIGHT (L-566):','ANCHOR P6 (Seed/Causal)', '======= FIRST-DRAFT SEAL =======',mark.strip(),e.splitlines()[0],e.splitlines()[-1],r.splitlines()[0],r.splitlines()[-1]]
    positions=[t.find(x) for x in tokens]
    return not fail and script and min(positions)>=0 and positions==sorted(positions) and all(t.count(x)==1 for x in tokens[2:]) and 'MATHEMATICAL TRACE: x\n' not in t
def identify(t):return re.sub('OUTPUT ID: [a-f0-9]{64}', 'OUTPUT ID: '+oi.output_id(t),t)
for name,blocks in [('ordered',e+r),('missing',''),('check alone',r),('reversed',r+e),('duplicate',e+e+r),('missing check',e),('placeholder',e.replace('T(a,b)=(b,a+b) mod 9. No empirical inference.','x')+r)]:
    assert expected_extended(identify(p.replace(mark,mark+blocks)))==(name=='ordered'),name
print('Fixture guard: 7/7. Structural tests only.')
