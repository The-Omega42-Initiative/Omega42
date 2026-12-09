// CB-249 synthetic daily publication selection and evidence-withdrawal controls.
function dailyLab(){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error(m);checks++};const cp=x=>JSON.parse(JSON.stringify(x)),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 // Synthetic metadata only. A real approval must be authenticated by an authorized service.
 const problems=[{id:"OBS-001",version:1,title:"Observation and uncertainty"},{id:"UNI-001",version:1,title:"Mathematical bridges for unification"},{id:"NEW-001",version:1,title:"New research question"}];
 const records=[
 {id:"S1",problem:"OBS-001",version:1,revision:1,date:"2026-12-07",review:"APPROVED",visibility:"PUBLIC",evidence:"FINITE_VERIFIED",answer:"Three states fit the exact observations.",speculation:"A different observation might distinguish the states.",sources:["E1"]},
 {id:"S2",problem:"OBS-001",version:1,revision:2,date:"2026-12-08",review:"APPROVED",visibility:"PUBLIC",evidence:"FINITE_VERIFIED",answer:"The three states have distinct phase-five predictions.",speculation:"A similar observation design might help other models.",sources:["E1","E2"]},
 {id:"S3",problem:"OBS-001",version:1,revision:3,date:"2026-12-09",review:"PENDING",visibility:"PUBLIC",evidence:"UNVERIFIED",answer:"Unreviewed draft",speculation:"Unverified",sources:["E3"]},
 {id:"S4",problem:"UNI-001",version:1,revision:1,date:"2026-12-08",review:"APPROVED",visibility:"PUBLIC",evidence:"OPEN",answer:"No demonstrated physical unification.",speculation:"Explore native gauge models.",sources:["E4"]},
 {id:"PRIVATE",problem:"OBS-001",version:1,revision:4,date:"2026-12-09",review:"APPROVED",visibility:"PRIVATE",evidence:"UNVERIFIED",answer:"Synthetic private marker",speculation:"Not public",sources:["P"]},
 {id:"FUTURE",problem:"UNI-001",version:1,revision:2,date:"2026-12-10",review:"APPROVED",visibility:"PUBLIC",evidence:"OPEN",answer:"Future dated",speculation:"Not yet",sources:["E4"]},
 {id:"OLD",problem:"OBS-001",version:0,revision:20,date:"2026-12-09",review:"APPROVED",visibility:"PUBLIC",evidence:"FINITE_VERIFIED",answer:"Obsolete model",speculation:"Old",sources:["E1"]}
 ];
 function edition(day,items,events){let ids=new Set(),slots=new Set();for(let s of items){if(ids.has(s.id))throw Error("duplicate id");ids.add(s.id);let k=[s.problem,s.version,s.revision].join(":");if(slots.has(k))throw Error("revision conflict");slots.add(k)}
 let revoked=new Set(events.filter(e=>e.date<=day&&e.authorized&&e.kind==="WITHDRAW_EVIDENCE").map(e=>e.source));
 return {day,problems:problems.map(p=>{let eligible=items.filter(s=>s.problem===p.id&&s.version===p.version&&s.date<=day&&s.visibility==="PUBLIC"&&s.review==="APPROVED").sort((a,b)=>b.revision-a.revision);
 let latest=eligible[0];if(!latest)return {...p,status:"NO_REVIEWED_SYNTHESIS"};
 // Do not silently fall back to an older potentially invalidated answer.
 if(latest.sources.some(x=>revoked.has(x)))return {...p,status:"REVIEW_REQUIRED",lastReviewed:latest.id,reviewDate:latest.date};
 return {...p,status:latest.date===day?"UPDATED":"UNCHANGED",synthesis:latest.id,reviewDate:latest.date,evidence:latest.evidence,answer:latest.answer,speculation:latest.speculation,sources:latest.sources.slice()}})}}
 const day="2026-12-09",a=edition(day,records,[]);ck(a.problems[0].synthesis==="S2"&&a.problems[0].status==="UNCHANGED","latest reviewed");ck(a.problems[1].evidence==="OPEN","open remains open");ck(a.problems[2].status==="NO_REVIEWED_SYNTHESIS","empty");ck(!JSON.stringify(a).includes("Synthetic private marker")&&!JSON.stringify(a).includes("Unreviewed draft"),"exclude");ck(eq(edition(day,records.slice().reverse(),[]),a),"order independence");ck(edition("2026-12-08",records,[]).problems[0].status==="UPDATED","date");ck(edition("2026-12-10",records,[]).problems[1].synthesis==="FUTURE","future");let w=[{kind:"WITHDRAW_EVIDENCE",source:"E2",date:day,authorized:true}];let b=edition(day,records,w);ck(b.problems[0].status==="REVIEW_REQUIRED"&&!b.problems[0].answer,"withdrawal");ck(b.problems[1].synthesis==="S4","unaffected");ck(eq(edition(day,records,[{...w[0],authorized:false}]),a),"unauthorized");
 const restored={...records[1],id:"S5",revision:5,date:day,answer:"Rechecked from replacement evidence.",sources:["E1","E5"]};let c=edition(day,[...records,restored],w);ck(c.problems[0].synthesis==="S5"&&c.problems[0].status==="UPDATED","reviewed repair");ck(eq(edition(day,records,[]),a),"snapshot retained");
 for(let extra of [records[0],{...records[0],id:"conflict"}]){let ok=false;try{edition(day,[...records,extra],[])}catch(e){ok=true}ck(ok,"conflict")}
 // A public comment is a review lead, not a mathematical certification.
 let comments=Array.from({length:100},(_,i)=>({id:"C"+i,synthesis:"S2",text:"Synthetic disagreement",kind:"COMMENT"}));ck(eq(edition(day,records,comments),a),"comments do not alter verdict");
 return {checks,initial:a,withdrawal:b,repair:c,commentCount:comments.length}
}
console.log(JSON.stringify(dailyLab(),null,2));
