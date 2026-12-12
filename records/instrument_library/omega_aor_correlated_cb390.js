// CB-390 exact common-source corruption and independent block verification. Run with Node.
function run(){
 const mod=x=>((x%3)+3)%3, X=Array.from({length:9},(_,i)=>[Math.floor(i/3),i%3]), rows=[[1,0],[0,1],[1,1],[1,2],[2,0],[0,2],[2,2],[2,1]], dot=(r,x)=>mod(r[0]*x[0]+r[1]*x[1]), add=(x,y)=>x.map((v,i)=>mod(v+y[i])), code=(x,ts)=>ts.map(t=>dot(rows[t],x)), eq=(x,y)=>x.join(",")===y.join(","), ts=[0,1,2,3,4,5], groups=[[0,1],[2,3],[4,5]], dec=(w,g)=>X.findIndex(x=>eq(code(x,g),w)), vote=xs=>xs.find(x=>xs.filter(y=>x===y).length>=2)??-1;
 let checks=0;function check(v,m){if(!v)throw Error(m);checks++}
 let global={wrongValid:0,singleAnchorDetected:0,twoAnchorsDetected:0},group={clean:0,single:0,twoCorrect:0,twoWrong:0,twoReject:0},partition={total:0,rankFull:0},counts=Array.from({length:4},()=>({correct:0,wrong:0,reject:0,early:0}));
 for(let i=0;i<9;i++){let x=X[i];for(let j=1;j<9;j++){let y=add(x,X[j]),w=code(y,ts);check(X.some(z=>eq(code(z,ts),w))&&!eq(x,y),"coherent corruption");global.wrongValid++;if(dot(rows[0],x)!==dot(rows[0],y))global.singleAnchorDetected++;if(!eq(code(x,[0,1]),code(y,[0,1])))global.twoAnchorsDetected++}}
 check(global.wrongValid===72&&global.singleAnchorDetected===54&&global.twoAnchorsDetected===72,"anchors");
 for(let i=0;i<9;i++)for(let a=0;a<9;a++)for(let b=0;b<9;b++)for(let c=0;c<9;c++){
 let zs=[a,b,c],h=zs.filter(j=>j!==i).length,ds=zs.map((j,g)=>dec(code(X[j],groups[g]),groups[g])),v=vote(ds);check(eq(ds,zs),"block inverse");
 if(h===0){check(v===i,"clean");group.clean++}if(h===1){check(v===i,"one source");group.single++}if(h===2)group[v===i?"twoCorrect":v===-1?"twoReject":"twoWrong"]++;
 if(i===0){counts[h][v===i?"correct":v===-1?"reject":"wrong"]++;if(a===b)counts[h].early++}
 }
 function matching(xs){if(!xs.length){return [[]]}let out=[];for(let i=1;i<xs.length;i++)for(let p of matching(xs.filter((_,j)=>j!==0&&j!==i)))out.push([[xs[0],xs[i]],...p]);return out}
 for(let p of matching(ts)){partition.total++;if(p.every(([a,b])=>mod(rows[a][0]*rows[b][1]-rows[a][1]*rows[b][0])!==0))partition.rankFull++}
 let probs=[.001,.01,.05,.1,.2].map(p=>{let r={p,correct:0,wrong:0,reject:0,expectedSources:3};for(let h=0;h<4;h++){let q=(p/8)**h*(1-p)**(3-h);for(let key of ["correct","wrong","reject"])r[key]+=counts[h][key]*q;r.expectedSources-=counts[h].early*q}check(Math.abs(r.correct-(1-3*p*p+2*p**3))<1e-12,"correct formula");check(Math.abs(r.wrong-(3*p*p/8-p**3/32))<1e-12,"wrong formula");check(Math.abs(r.expectedSources-(2+2*p-9*p*p/8))<1e-12,"cost formula");return r});
 return {checks,global,group,partition,counts,probs}
}
console.log(JSON.stringify(run(),null,2));
