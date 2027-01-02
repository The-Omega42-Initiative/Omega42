from pathlib import Path
import json,re,csv,hashlib,subprocess,zipfile
from lxml import html,etree
from collections import Counter
root=Path('public')
reg=json.load(open(root/'api/papers.json'))['papers']
P={v['path']:v for v in reg}
L={v['path']:v for v in json.load(open(root/'api/library.json'))['items']}
K={int(t.get('id').split('-')[1]):t.get('data-kind') for t in html.parse(str(root/'knowledge-atlas.html')).xpath("//article[@data-kind]")}
assert len(L)==502
def lines(s):
 return dict(line.split('|',1) for line in s.strip().splitlines())
manual=lines("""philosophy|Preserve the historical 14 movements. Add a current route from the 81-state partition to the distinction between belonging and personhood.
philosophy-journey|Keep the invitation as history. Mark the leap from a universe of pairs to human lives as interpretation.
philosophy-becoming|Section 12 adds a memory extension. Describe what stores a record and add P0124 before any lasting-memory inference. Section 14 asks an experiential question.
philosophy-understanding|Sections 3–5 need the known-law and trusted-clock assumptions. Route quantum representations to comparisons and section 9 to values.
philosophy-intelligible|Sections 6–9 use added memory, phase or feedback. Name the instrument and clock. Link P0124 and P0125, distinguishing temporary inference from permanent identification.
philosophy-omega42|Separate §IV stochastic convolution, §V uniform lifts and §IX learning algorithms into technical notes. Scope §VI to known-law, full numerical cycle with reliable time indices.
humanitas|Retain as an affirmative scenario. State continuity of consciousness as an additional premise before the musician analogy.
human-condition|Separate observations about the model from proposals about human purpose.
human-condition-flourishing|Worth and dignity are adopted values. Link the arithmetic result they illuminate without making them consequences of A.
art-of-optimal-living|Specify human ends, time budget and restoration floor as choices. Keep optimization in applied mathematics.
natural-order|State the imposed selection criteria alongside any uniqueness statement. New observer results concern inference under a given law family.
knowledge-atlas|113 entries form a dated snapshot. Add links for P0118–P0125 or explicitly offer the current register. Recompute graph counts on expansion.
pentome|Add CB-956 after the ten-task pilot. Distinguish 0.5.9 from the proposed PT-27 correction #122. Preserve historical release table.
scientific-appendix|Link to a separate mathematical methods index for proofs. Reserve the Scientific Appendix for empirical transfer and physical comparisons.
consciousness|Distinguish a reporting mechanism from experience. Two channels can be implemented by one device.
observers|Keep P0124 finite and fixed-depth hypotheses visible. Link the timing paper only after review.
3|Keep quantum information as comparison. Lead with which native states a restricted readout merges.
4|Separate prediction from a chosen information score. Specify the instrument and future coordinate.
5|Independent uniform starts and coupling are extra assumptions. Give native counts first.
6|Separate the Fourier representation and neural analogy from recurrence.
7|A basis choice changes the description. Put entropy conventions with technical methods.
13|Keep Kabbalistic symbolism in comparative philosophy with attribution.
14|State the added stimulus and witness map. Cross-link P0125 on pooled recovery.
15|Disclose inputs added to the native dynamics. A common endpoint alone cannot certify a unique history under external forcing.
16|A sign-invariant norm is a mathematical object. Subjective experience requires interpretation.
19|Separate Penrose and Construct extensions from the Fibonacci relation and its human reading.
30|Move category guidance to comparative philosophy. It describes a research method.
34|List rival class and selection hypotheses. A unique choice within that class does not establish unique ontology.
37|Add a trusted clock and calibration conditions. Distinguish offset ambiguity from ignorance of the law.
39|One experiencing subject is an additional thesis. State it after the orbit argument.
40|A rule identifying transfer with continued selfhood must be declared. Equal records do not decide the criterion.
41|Memory capacity requires a writing rule. Link P0124 on common returns and limits of permanence.
42|Distinguish equal present data from a witness to provenance. State soul continuity as a premise.
43|The collective and its sharing rules are added. Connect P0125 without inferring group consciousness.
44|Separate public announcements and divine awareness from what each coordinate reveals.
45|Keep finite recurrence, infinite depth and the added assumption of experience in separate paragraphs.
51|The Mentalist scenario adds a premise. List which observations survive without it.
52|Preserve the affirmative thought experiment. Let the reader enter it by choice after native results.
53|Move external AI methods to methodology. Link trial results before any claim of performance.
99|Label the Retrocausal Zone and afterlife as an imaginative scenario. Repetition does not establish personal survival.
101|State the clock modification and distinguish recurrence from a lasting record. Link P0124.
102|Allocation constraints and mediation values are external choices. Move general counting methods to applications.
103|Specify who chooses the criterion of improvement. Preserve the native example separately.
104|Retain the native seed orbit. Separate the metaphor of development from finite recurrence.
114|A trace helps inspect an inference. Its ethical force depends on adopted human values.
116|Separate purpose and restoration constraints from mathematical feasibility. Use the current version number.
119|Map the examples to named witnesses. Preserve the January snapshot and link the current atlas.
121|State the difference between a recorded mark and one inferred from a law under test.
122|Cross-reference the general memory lower bound and its reset assumptions in P0124.
123|Keep six-law ambiguity separate from selection uniqueness. Add the shared-clock proviso.
125|Add a timing caveat and link the new distance calculation after review. Hall’s theorem belongs in the proof notes.
111|§4 lists the modulus-27 periods. Supply a separate modulus-9 list including period 96, verified in the trust archive.
113|Annotate §1.2 with scoped multiplication checks through depth 5. Other claims retain their status.
124|Specify shift closure in §2, decoder assumptions in §3 and fixed or terminating finite readout in §8. The unbounded partial reader belongs in a separate extension.
118|Connect the shared-versus-pooled distinction to P0125. State that the public relay sees both reports.""")
tokens={'Native':r'Fibonacci|Pisano|81.state|24.cycle|mod(?:ulo)? 9|F-02|A\(a, ?b\)','Extension':r'adopted|assum(?:e|ption)|stipulat|postulat|hypothetical|added rule|construction|conditional on','Meaning':r'conscious|meaning of|soul|spiritual|ethic|purpose of|flourish|philosoph|divine|afterlife','Methods':r'Shannon|entropy|Hilbert|Fourier|Bayes|stochastic|probabilit|Markov|Hall.s|eigenvalue|topolog|group theory|Lagrange','Transfer':r'empiric|experimentally|physical world|biolog|brain|neuroscien|quantum|cosmolog|physics','Observer':r'observer|memory|witness|ignorance|reconstruct|recoverability|self.knowledge','Time':r'time arrow|arrow of time|clock|permanent|eternal|irreversib','AI':r'pilot|trial|reasoning|AI performance|outperform'}
R=[];sources={}
def read(p):
 if p.suffix=='.html':
    d=html.parse(str(p));title=d.xpath('string(//title)');t=(d.xpath('//main') or d.xpath('//body') or [d.getroot()])[0]
    for x in t.xpath('.//script|.//style|.//nav|.//footer'):x.drop_tree()
    return title,' '.join(t.itertext())
 if p.suffix=='.docx':
    with zipfile.ZipFile(p) as z:
        d=etree.fromstring(z.read('word/document.xml'),parser=etree.XMLParser(huge_tree=True))
        return p.stem,' '.join(d.xpath('//*[local-name()="t"]/text()'))
 if p.suffix=='.pdf':return p.stem,subprocess.check_output(['pdftotext',str(p),'-'],stderr=subprocess.DEVNULL).decode()
 s=p.read_text(errors='replace');return next((x.strip('# ') for x in s.splitlines() if x.startswith('# ')),p.stem),s
for path in sorted([p for p in root.rglob('*') if p.suffix in ('.html','.pdf','.md','.docx','.txt')]+[Path('main')/x for x in L]):
 published=path.parts[0]=='public';rel=str(path.relative_to(path.parts[0]));v=P.get(rel,L.get(rel,{}));i=v.get('id','');num=int(i[-4:]) if rel in P else 0
 title,s=read(path);s=' '.join(s.split());sources[rel]=s
 title=v.get('title',title)
 grp='Library' if not published else 'Paper' if num else 'Companion' if rel.startswith('companion-') else 'Page' if path.suffix=='.html' else 'Download'
 key=str(num) if num else path.stem if grp in ('Page','Download') else ''
 if path.stem=='the-art-of-optimal-living':key='art-of-optimal-living'
 note=manual.get(key)
 signals=[];ev=[]
 for tag,pat in tokens.items():
    match=re.search(pat,s,re.I)
    if match:
        signals.append(tag)
        if tag in ('Extension','Methods','Meaning'):ev.append(s[max(0,match.start()-32):match.end()+57])
 cat=v.get('category',v.get('area',''))
 if not note:
    if not s:note='Check the dynamic source or original manually.'
    elif 'Meaning' in signals and ('Methods' in signals or 'Transfer' in signals):note='Check whether the comparison supplies a premise. Separate it if it does.'
    elif 'Observer' in signals and 'Time' in signals:note='Check clock, memory and duration against P0124–P0125.'
    elif 'AI' in signals and 'PenTOME' in s:note='Check performance and version language against CB-956.'
    elif 'Meaning' in signals:note='Look for a premise or interpretation that needs its own label.'
    elif 'Transfer' in signals:note='Check the boundary between mathematical and empirical claims.'
    else:note='No targeted revision detected by this screen. Retain original date.'
 sha=hashlib.sha256(path.read_bytes()).hexdigest()
 if num:assert sha==v['sha256']
 R.append([grp,i,title[:180],rel,cat,'Manual note' if key in manual else 'Screen',K.get(num,''),', '.join(signals),note,' … '.join(ev)[:360],len(s),sha])
with open('inventory.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['Group','ID','Title','Path','Subject','Review','Atlas','Signals','Action','Context','Characters','SHA256']);w.writerows(R)
print(Counter(r[0] for r in R),Counter(r[5] for r in R),[r[3] for r in R if r[-2]<10][:20])
print('philosophy subject',[(r[1],r[2][:15]) for r in R if r[0]=='Paper' and r[4]=='philosophy' and r[5]=='Screen'])
