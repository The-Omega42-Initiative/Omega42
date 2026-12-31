# Independent counts: CB-268 lexicon/glossary at main 0d17681 and index matches; CB-267 curriculum outline.
import json, subprocess
def show(c,p): return json.loads(subprocess.run(['git','-C','/home/claude/omega42','show',c+':'+p],capture_output=True,text=True).stdout)
for c in ('365172b','0d17681'):
    lex=show(c,'records/lexicon/lexicon.json'); glo=show(c,'records/glossary/glossary.json')
    print(c,'lexicon entries',len(lex['entries']),'glossary sections',{k:len(v) for k,v in glo.items() if isinstance(v,list)})
lex=show('0d17681','records/lexicon/lexicon.json'); glo=show('0d17681','records/glossary/glossary.json')
idx=json.load(open('/home/claude/omega42/records/cobuilder/lexicon_of_existence_index_v01.json'))
E=idx['entries']; gen={g['term'].strip().lower() for g in glo['general']}
print('index entries',len(E),'distinct lexicon numbers',len({e['lexicon_n'] for e in E}),'exact general-glossary title matches',sum(e['term'].strip().lower() in gen for e in E),'remaining unindexed',len(lex['entries'])-len(E))
cur=json.load(open('/home/claude/omega42/records/cobuilder/academy_curriculum_v01.json'))
lv=cur['levels']; 
def lessons(l): return l.get('lessons',[]) if isinstance(l,dict) else []
print('levels',[ (l.get('id',l.get('name')),len(lessons(l))) for l in lv] if isinstance(lv,list) else list(lv.keys()))
