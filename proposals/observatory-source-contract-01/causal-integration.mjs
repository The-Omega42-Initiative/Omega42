export function causalIntegration(){
const q=27,add=(a,b)=>[0,1,2].reduce((s,i)=>s+((Math.floor(a/3**i)+Math.floor(b/3**i))%3)*3**i,0),T=([u,v])=>[v,add(u,v)],advance=(x,n)=>{while(n--)x=T(x);return x};
const profiles=[];let checks=0;
for(let n=0;n<=8;n++){const influence=[[0,0],[0,0]];for(let u=0;u<q;u++)for(let v=0;v<q;v++)for(let d=1;d<q;d++){const y=advance([u,v],n);for(let j=0;j<2;j++){const z=advance(j===0?[add(u,d),v]:[u,add(v,d)],n);for(let i=0;i<2;i++){influence[i][j]+=Number(y[i]!==z[i]);checks++}}}profiles.push(influence.map(r=>r.map(c=>c/(729*26))))}
const cuts={both:0,cutUtoV:0,cutVtoU:0};for(let u=0;u<q;u++)for(let v=0;v<q;v++){const y=T([u,v]);cuts.both+=Number(y[0]===0&&y[1]===v);cuts.cutUtoV+=Number(y[1]===v);cuts.cutVtoU+=Number(y[0]===0)}
return {checks,profiles,cutAgreement:cuts,states:729,boundary:'Coordinate interventions and zero-clamped cuts are selected; no IIT or physical causal claim.'};
}