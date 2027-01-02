'use strict';
function inspectRecord(kind,reports,query,late){
  if(!['T','D','L'].includes(kind)||!Array.isArray(reports)||reports.length!==(kind==='T'?3:1)||!reports.every(z=>typeof z==='string'&&/^[0-8.]{10}$/.test(z))||!['u','c',...Array.from({length:10},(_,i)=>'x'+i)].includes(query))throw Error('Use ten marks (0–8 or .) per source. Testimony requires three sources separated by /.');
  if(late!==null && !/^x[0-9]=[0-8]$/.test(late))throw Error('Enter a trusted reading such as x5=2.');
  const fits=[],choices=new Map();
  let tested=0,failedReport=0,failedLate=0;
  for(const u of [1,2,4,5,7,8])for(const c of (kind==='D'?[10]:[2,4,6,8,10]))for(let a=0;a<9;a++)for(let b=0;b<9;b++){
    let x=a,y=b,marks='';tested++;
    for(let t=0;t<10;t++){marks+=x;const s=t<c?u:9-u;[x,y]=[(s*y)%9,(s*(x+y))%9]}
    const errors=reports.map(z=>Array.from(z).filter((v,t)=>v!=='.'&&v!==marks[t]).length);
    if(kind==='T'?errors.filter(d=>d===0).length<2:errors[0]>1){failedReport++;continue}
    if(late!==null&&marks[Number(late[1])]!==late[3]){failedLate++;continue}
    const value=query==='u'?String(u):query==='c'?String(c):marks[Number(query[1])];
    const example={tuple:[a,b,u,c],marks,errors,value};fits.push(example);
    if(!choices.has(value))choices.set(value,example)
  }
  return {tested,failedReport,failedLate,fits,examples:Array.from(choices.values()),verdict:choices.size===0?'NONE':choices.size>1?'OPEN':fits[0].value}
}
if(typeof module!=='undefined')module.exports=inspectRecord;
