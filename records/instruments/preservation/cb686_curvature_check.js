const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),prod=a=>a.reduce((s,x)=>s*x,1),om=(k,t)=>Math.acos(Math.cos(t)*(prod(k.map(Math.cos))+prod(k.map(Math.sin))));
let worst=0;
for(let t of [.3,.9,1.4]){let h=1e-4,H=[];for(let i=0;i<3;i++){let row=[];for(let j=0;j<3;j++){let f=(a,b)=>om([0,1,2].map(l=>h*(a*(l===i)+b*(l===j))),t);row.push((f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/(4*h*h));}H.push(row)}console.log({t,H,expected:1/Math.tan(t)});for(let i=0;i<3;i++)for(let j=0;j<3;j++)worst=Math.max(worst,Math.abs(H[i][j]-(i===j?1/Math.tan(t):0)));}
console.log({worst});if(worst>1e-5)throw Error('curvature');