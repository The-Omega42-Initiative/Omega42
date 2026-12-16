const experiment = function experiment(){
let laws=[];for(let u=0;u<9;u++)if(u%3)for(let d=0;d<9;d++)laws.push([u,d]);
const seeds=[[2,5],[1,0],[0,1],[1,1]];
function seq([u,d],seed){let x=seed.slice();while(x.length<24)x.push((u*x.at(-2)+d*x.at(-1))%9);return x}
function test(S,L){let C=laws.map(l=>S.flatMap(s=>seq(l,s).slice(2,L+2)));let min=Infinity,h={};for(let i=0;i<C.length;i++)for(let j=i+1;j<C.length;j++){let d=C[i].reduce((s,x,t)=>s+(x!==C[j][t]),0);min=Math.min(min,d);h[d]=(h[d]||0)+1}return {seeds:S,L,observations:S.length*L,min,radius:Math.floor((min-1)/2),hist:h}}
return [test([seeds[0]],22),test([seeds[1],seeds[2]],11),test([seeds[1],seeds[2]],22),test([seeds[0],seeds[3]],11),test([seeds[1],seeds[2]],1)]
};
console.log(JSON.stringify(experiment(),null,2));
