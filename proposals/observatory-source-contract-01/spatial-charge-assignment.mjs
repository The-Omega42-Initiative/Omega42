export function spatialChargeAssignment(){
const S=[0,1,2,4,5,7,8,10,11],Q=[[8,14,16,10,19,20,26,24,15],[1,18,20,23,8,17,16,7,4],[1,2,11,17,12,9,0,2,5],[23,14,11,10,0,18,21,3,4]];
const vec=n=>[n%3,Math.floor(n/3)%3,Math.floor(n/9)],sub=(a,b)=>a.map((x,i)=>(x-b[i]+3)%3),key=a=>a.join(','),h=new Map(),selected=[];let checks=0;
for(let c=0;c<4;c++)for(let r=0;r<9;r++)for(let s=0;s<9;s++){const k=sub(vec(Q[c][r]),vec(Q[c][s])),d=S[r]-S[s];if(d===k.filter(Boolean).length+1&&d>=2){const id=key(k),n=h.get(id)||0;h.set(id,n+1);if(n<2)selected.push({c,r:S[r],s:S[s],k,d});}for(let t=0;t<9;t++){const l=sub(vec(Q[c][s]),vec(Q[c][t])),m=sub(vec(Q[c][r]),vec(Q[c][t]));if(k.some((x,i)=>(x+l[i])%3!==m[i]))throw Error('composition');checks++;}}
if(h.size!==26||[...h.values()].some(n=>n<2)||selected.length!==52)throw Error('coverage');
return {schema:'omega42.spatial.charge.v1',Q,encoding:'a+3b+9c',histogram:Object.fromEntries(h),selected,compositionChecks:checks,rank:selected.length,boundary:'Explicit witness found by heuristic search; not unique or canonically derived; no polarization rotation covariance.'};
}