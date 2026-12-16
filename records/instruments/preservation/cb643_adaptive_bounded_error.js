const experiment = function experiment(){
const X=Array.from({length:81},(_,i)=>[i/9|0,i%9]),m=x=>(x%9+9)%9,sq=([a,b])=>9*m(a*a+b*b)+m(2*a*b+b*b);
const q=[([a,b])=>a,([a,b])=>b,([a,b])=>m(a+b),([a,b])=>m(a+2*b),sq,([a,b])=>sq([m(a+1),b])];
const names=["a","b","a+b","a+2b","square","shifted square"];
const pred=X.map(x=>q.map(f=>f(x)));
const alph=q.map((_,j)=>[...new Set(pred.map(x=>x[j]))]);
let reports=[];
for(const e of [1,2]){
let N=e===1?4:7,schedule=Array.from({length:N},(_,i)=>i%4),cases=0,depths={},wrong=0,early=0;
for(let truth=0;truth<81;truth++){
const base=schedule.map(j=>pred[truth][j]);
function visit(pos,left,received){if(pos===N){cases++;let b=Array(81).fill(0),d=0;for(let t=0;t<N;t++){d++;for(let i=0;i<81;i++)b[i]+=Number(pred[i][schedule[t]]!==received[t]);let live=b.map((v,i)=>v<=e?i:-1).filter(i=>i>=0);if(live.length===1){if(live[0]!==truth)wrong++;break}if(t===N-1)wrong++}depths[d]=(depths[d]||0)+1;return}
visit(pos+1,left,[...received,base[pos]]);if(left)for(let y=0;y<9;y++)if(y!==base[pos])visit(pos+1,left-1,[...received,y])}
visit(0,e,[]);
}
reports.push({e,N,cases,depths,wrong,mean:Object.entries(depths).reduce((s,[d,c])=>s+Number(d)*c,0)/cases});
}
// true geometry switch: square observation, if primitive its sign suffices, otherwise acquire shifted square. no errors; compare fixed pair.
let hist={},wrong=0;
for(let i=0;i<81;i++){let a=pred[i][4],live=X.map((_,j)=>j).filter(j=>pred[j][4]===a),kind=a===0?"shifted square":"orientation";let f=kind==="orientation"?([a,b])=>a%3||b%3:q[5];let survivors=live.filter(j=>f(X[j])===f(X[i]));if(survivors.length!==1||survivors[0]!==i)wrong++;hist[kind]=(hist[kind]||0)+1}
return {reports,switch:{hist,wrong}}
};
console.log(JSON.stringify(experiment(),null,2));
