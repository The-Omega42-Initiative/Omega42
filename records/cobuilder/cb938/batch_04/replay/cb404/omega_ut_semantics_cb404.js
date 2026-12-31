// CB-404 controlled multilingual grammar; development fixtures, not blind evaluation.
function study(){
const forms=[
["all","All A are B","Every A is B","Alle A is B","Tous les A sont B"],
["some","Some A are B","At least one A is B","Sommige A is B","Certains A sont B"],
["none","No A are B","Every A is not B","Geen A is B","Aucun A n’est B"],
["notall","Not all A are B","At least one A is not B","Nie alle A is B nie","Tous les A ne sont pas nécessairement B"],
["reverse","All B are A","Every B is A","Alle B is A","Tous les B sont A"]
];
// French notall uses unambiguous existential phrasing instead of modal wording.
forms[3][4]="Au moins un A n’est pas B";
const norm=s=>s.normalize("NFC").toLowerCase().replace(/[’]/g,"'").trim().replace(/[.!?]+$/,"");
const rules=[
["all",/^(?:all|every) ([ab]) (?:are|is) ([ab])$/],
["some",/^(?:some|at least one) ([ab]) (?:are|is) ([ab])$/],
["none",/^no ([ab]) are ([ab])$/],
["none",/^every ([ab]) is not ([ab])$/],
["notall",/^not all ([ab]) are ([ab])$/],
["notall",/^at least one ([ab]) is not ([ab])$/],
["all",/^alle ([ab]) is ([ab])$/],
["some",/^sommige ([ab]) is ([ab])$/],
["none",/^geen ([ab]) is ([ab])$/],
["notall",/^nie alle ([ab]) is ([ab]) nie$/],
["all",/^tous les ([ab]) sont ([ab])$/],
["some",/^certains ([ab]) sont ([ab])$/],
["none",/^aucun ([ab]) n'est ([ab])$/],
["notall",/^au moins un ([ab]) n'est pas ([ab])$/]
];
function parse(s){for(const [q,r] of rules){const m=norm(s).match(r);if(m)return [q,m[1],m[2]]}return null}
function mask(f){if(!f)return null;const [q,a,b]=f;let m=0;for(let w=0;w<16;w++){const p=[0,1].map(i=>!!(w&(1<<(i+(a==="b"?2:0))))),r=[0,1].map(i=>!!(w&(1<<(i+(b==="b"?2:0)))));const yes=q==="all"?p.every((x,i)=>!x||r[i]):q==="some"?p.some((x,i)=>x&&r[i]):q==="none"?p.every((x,i)=>!x||!r[i]):p.some((x,i)=>x&&!r[i]);if(yes)m|=1<<w}return m}
const expected={all:62769,some:60576,none:4959,notall:2766,reverse:36015};
const rows=forms.flatMap(([k,...texts])=>texts.map(s=>({k,s,m:mask(parse(s)),expected:expected[k]})));
const unknown=["All A might be B","Not every A necessarily is B","A is usually B","Alle A behoort B te wees","Tous les A pourraient être B","All A are B unless C"];
let same=0,different=0,correctSame=0,correctDifferent=0,lexSame=0,lexDifferent=0;for(let i=0;i<rows.length;i++)for(let j=i+1;j<rows.length;j++){const a=rows[i],b=rows[j];if(a.k===b.k){same++;correctSame+=a.m===b.m;lexSame+=norm(a.s)===norm(b.s)}else{different++;correctDifferent+=a.m!==b.m;lexDifferent+=norm(a.s)!==norm(b.s)}}
const results={rows:rows.length,correct:rows.filter(r=>r.m===r.expected).length,same,different,correctSame,correctDifferent,lexSame,lexDifferent,abstentions:unknown.filter(s=>parse(s)===null).length,unknown:unknown.length,semanticClasses:new Set(rows.map(r=>r.m)).size,examples:rows};
if(results.correct!==20||correctSame!==same||correctDifferent!==different||results.abstentions!==6)throw Error("regression");
return results;
}
console.log(JSON.stringify(study(),null,2));
