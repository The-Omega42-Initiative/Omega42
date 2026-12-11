// CB-388 ChatGPT. Run node omega_aor_ternary_cb388.js. Adaptive digit queries and ternary projective code; symbol errors, not arbitrary binary noise.
function run(){
 const rows=[[1,0],[0,1],[1,1],[1,2]],mod=(x,m)=>((x%m)+m)%m,word=(a,b)=>rows.map(([u,v])=>mod(u*a+v*b,3)),words=Array.from({length:9},(_,i)=>word(Math.floor(i/3),i%3)),dist=(a,b)=>a.reduce((s,v,i)=>s+ +(v!==b[i]),0);let checks=0,check=(v,m)=>{if(!v)throw Error(m);checks++};
 let dmin=4;for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){dmin=Math.min(dmin,dist(words[i],words[j]));check(dist(words[i],words[j])===3,"distance")}
 function decode(w){let candidates=words.map((c,i)=>({i,d:dist(c,w)})).filter(x=>x.d<=1);return candidates.length===1?candidates[0].i:-1}
 let doubles={rejected:0,miscorrected:0};for(let i=0;i<9;i++){check(decode(words[i])===i,"clean");for(let p=0;p<4;p++)for(let e=1;e<=2;e++){let w=words[i].slice();w[p]=(w[p]+e)%3;check(decode(w)===i,"one error")}for(let p=0;p<4;p++)for(let q=p+1;q<4;q++)for(let e=1;e<3;e++)for(let f=1;f<3;f++){let w=words[i].slice();w[p]=(w[p]+e)%3;w[q]=(w[q]+f)%3;let z=decode(w);check(z!==i,"double not corrected");doubles[z<0?"rejected":"miscorrected"]++}for(let p=0;p<4;p++)for(let q=p+1;q<4;q++){let candidates=words.filter(w=>w.every((v,j)=>j===p||j===q||v===words[i][j]));check(candidates.length===1,"two erasures")}}
 let out=[];for(let k=1;k<=5;k++){let m=3**k,hist={},sum=0,robustSum=0,worst=0,robustWorst=0;for(let a=0;a<m;a++)for(let b=0;b<m;b++){let A=0,B=0,cost=0,robust=0,Ar=0,Br=0;for(let j=0;j<k;j++){let q=3**j,M=3*q;let d=Math.floor(a/q)%3,e=Math.floor(b/q)%3;cost+= (d===0?1:2)+(e===0?1:2);A+=q*d;B+=q*e;
 let obs=rows.map(([u,v])=>mod((mod(u*a+v*b,M)-mod(u*Ar+v*Br,M))/q,3));check(obs.every(Number.isInteger),"carry");check(obs.join(",")===word(d,e).join(","),"digit code");robust+=obs.reduce((s,x)=>s+(x===0?1:2),0);let p=(a+b+j)%4;obs[p]=(obs[p]+1+(a+j)%2)%3;let z=decode(obs);check(z>=0,"decode");Ar+=q*Math.floor(z/3);Br+=q*(z%3)}
 check(A===a&&B===b&&Ar===a&&Br===b,"state");hist[cost]=(hist[cost]||0)+1;sum+=cost;robustSum+=robust;worst=Math.max(worst,cost);robustWorst=Math.max(robustWorst,robust)}
 check(worst===4*k,"worst");check(3*sum===10*k*m*m,"mean");check(3*robustSum===20*k*m*m,"robust mean");out.push({k,m,states:m*m,hist,worst,mean:sum/(m*m),robustWorst,robustMean:robustSum/(m*m)})}
 return {checks,dmin,doubles,out};
}
console.log(JSON.stringify(run(),null,2));
