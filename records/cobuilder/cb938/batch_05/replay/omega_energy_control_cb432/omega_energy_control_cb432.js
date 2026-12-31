// Deterministic dimensionless screening, not a physical energy simulation.
const seq=[];let a=2,b=5;for(let k=0;k<24;k++){seq.push(a===0?9:a);[a,b]=[b,(a+b)%9]}
const phi=(1+Math.sqrt(5))/2,fs=Array.from({length:9},(_,i)=>10*phi**(i/2)),Q=5,N=2400;
const response=(f,i)=>1/(1+Q*Q*(f/fs[i]-fs[i]/f)**2);
const profiles={sweep:Array.from({length:N},(_,t)=>10*phi**(4*(0.5+0.5*Math.sin(2*Math.PI*t/173)))),steps:Array.from({length:N},(_,t)=>fs[Math.floor(t/53)%9]),mixed:Array.from({length:N},(_,t)=>10*phi**(4*(0.5+0.3*Math.sin(t*.071)+0.2*Math.sin(t*.019))))};
for(const [name,p] of Object.entries(profiles)){const rows={};for(const mode of ["fixed","roundrobin","omega","adaptive","oracle"]){let prev=4,sum=0,switches=0;for(let t=0;t<N;t++){let i=mode==="fixed"?4:mode==="roundrobin"?t%9:mode==="omega"?seq[t%24]-1:fs.map((_,i)=>i).reduce((best,i)=>response(mode==="oracle"?p[t]:p[Math.max(0,t-1)],i)>response(mode==="oracle"?p[t]:p[Math.max(0,t-1)],best)?i:best,0);sum+=response(p[t],i);if(t&&i!==prev)switches++;prev=i}rows[mode]={gross:sum/N,switches,net:sum/N-.01*switches/N-(mode==="adaptive"?.005:0)}}console.log(name,JSON.stringify(rows))}
