// CB-411 exhaustive sparse observation schedule synthesis; fixed native law and phase alignment.
function study(){
 // Construct observation schedules on native 24-cycle, distance by nonzero differences.
 // A schedule is a subset of phase indices; evaluate minimum Hamming distance.
 const words=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++){if(!a&&!b)continue;let x=a,y=b,w=0;for(let t=0;t<24;t++){if(x)w|=1<<t;[x,y]=[y,(x+y)%9]}words.push(w)}
 const masks=[...new Set(words)],pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const score=s=>Math.min(...masks.map(w=>pop(s&w)));
 const rows=[];for(let n=2;n<=8;n++){let best=0,count=0,examined=0,example=null,consecutive=score((1<<n)-1);function rec(start,left,s,p){if(!left){examined++;const d=score(s);if(d>best){best=d;count=1;example=p.slice()}else if(d===best)count++;return}for(let i=start;i<=24-left;i++){p.push(i);rec(i+1,left-1,s|(1<<i),p);p.pop()}}rec(0,n,0,[]);rows.push({n,best,count,examined,example,consecutive,bound:n-Math.ceil(n/4)})}
 if(rows.some(r=>r.best!==r.bound))throw Error(JSON.stringify(rows));
 // hypotheses: balanced counts mod4 necessary/sufficient for optimality? primitive zeros subset of mod4 class.
 let mismatch=0;for(let n=2;n<=8;n++){function rec(start,left,s,c){if(!left){if((score(s)===n-Math.max(...c))===false)mismatch++;return}for(let i=start;i<=24-left;i++){c[i%4]++;rec(i+1,left-1,s|(1<<i),c);c[i%4]--}}rec(0,n,0,[0,0,0,0])}
 if(mismatch)throw Error("residue formula");
 return {distinctNonzeroSupportMasks:masks.length,rows,total:rows.reduce((s,r)=>s+r.examined,0),residueFormulaMismatches:mismatch}
}
console.log(JSON.stringify(study(),null,2));
