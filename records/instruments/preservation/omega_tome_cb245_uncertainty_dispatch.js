// CB-245 exact worst-case adaptive and fixed query design, one total symbol error.
function lab(){
 const m=x=>(x%9+9)%9, rows=[[1,0],[0,1]];for(let i=2;i<24;i++)rows.push(rows[i-1].map((v,j)=>m(v+rows[i-2][j])));
 let checks=0;const ck=(b,msg)=>{if(!b)throw Error(msg);checks++};
 const X=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]), code=X.map(x=>rows.map(r=>m(r[0]*x[0]+r[1]*x[1]))),available=rows.map((_,i)=>i).filter(i=>i!==0&&i!==4);
 function initial(a,b){return X.map((_,i)=>[i,1-+(code[i][0]!==a)-+(code[i][4]!==b)]).filter(x=>x[1]>=0)}
 function step(s,p,v){return s.map(([i,e])=>[i,e-+(code[i][p]!==v)]).filter(x=>x[1]>=0)}
 function done(s,target){return new Set(s.map(([i])=>target==="state"?i:X[i][1])).size<=1}
 function fixed(s,ps,target){for(let j=0;j<s.length;j++)for(let k=0;k<j;k++){let [a,e]=s[j],[b,f]=s[k];if(target==="b"&&X[a][1]===X[b][1])continue;let d=ps.reduce((z,p)=>z+ +(code[a][p]!==code[b][p]),0);if(d<=e+f)return false}return true}
 function comb(a,k,start=0,p=[]){if(!k)return [p];let o=[];for(let i=start;i<=a.length-k;i++)o.push(...comb(a,k-1,i+1,[...p,a[i]]));return o}
 function plan(s,ps,d,target,memo){if(done(s,target))return {leaf:true};if(!d)return null;let key=target+"|"+d+"|"+ps.join(",")+"|"+s.map(x=>x.join(":")).join(",");if(memo.has(key))return memo.get(key);
 const options=ps.map(p=>{let children=Array.from({length:9},(_,v)=>step(s,p,v));return {p,children,score:Math.max(...children.map(c=>new Set(c.map(([i])=>target==="state"?i:X[i][1])).size))}}).sort((a,b)=>a.score-b.score||a.p-b.p);
 for(let {p,children} of options){let next=ps.filter(v=>v!==p),branches=[],ok=true;for(let v=0;v<9;v++){let c=children[v];if(!c.length){branches.push(null);continue}let q=plan(c,next,d-1,target,memo);if(!q){ok=false;break}branches.push(q)}if(ok){let res={p,branches};memo.set(key,res);return res}}
 memo.set(key,null);return null}
 function audit(s,tree,target,used=[]){if(tree.leaf){ck(done(s,target),"leaf");return 0}ck(!used.includes(tree.p),"repeat");let d=0;for(let v=0;v<9;v++){let c=step(s,tree.p,v);ck(!!tree.branches[v]===!!c.length,"branch");if(c.length)d=Math.max(d,1+audit(c,tree.branches[v],target,[...used,tree.p]))}return d}
 let summary=[],results=[];
 for(let target of ["b","state"]){let counts={};for(let a=0;a<9;a++)for(let b=0;b<9;b++){let s=initial(a,b),f=null,t=null,depth=0;for(let d=0;d<=4;d++){if(!f){let c=comb(available,d).find(p=>fixed(s,p,target));if(c)f=c}if(!t){let q=plan(s,available,d,target,new Map());if(q){t=q;depth=d;ck(audit(s,q,target)===d,"depth")}}if(f&&t)break}ck(!!f&&!!t,"bounded solve");ck(depth<=f.length,"adaptive bound");let key=depth+"/"+f.length;counts[key]=(counts[key]||0)+1;if(a===2&&b===1)results.push({target,a,b,size:s.length,adaptive:depth,fixed:f,first:t.p,branches:t.branches.map((q,i)=>q?{value:i,next:q.leaf?null:q.p}:null).filter(Boolean)});}
 summary.push({target,counts})}
 return {checks,summary,results}
}
console.log(JSON.stringify(lab(),null,2));
