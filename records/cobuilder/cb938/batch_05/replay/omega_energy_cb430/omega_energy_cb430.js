// Normalized idealized resonator response, not physical electrical efficiency.
const phi=(1+Math.sqrt(5))/2;
const lo=10, hi=lo*phi**4,Q=5,N=10001;
const designs={single:Array(5).fill(Math.sqrt(lo*hi)),fibonacci:Array.from({length:5},(_,i)=>lo*phi**i),linear:Array.from({length:5},(_,i)=>lo+(hi-lo)*i/4),logarithmic:Array.from({length:5},(_,i)=>lo*(hi/lo)**(i/4))};
function response(f,fs){return fs.reduce((s,f0)=>s+1/(1+Q**2*(f/f0-f0/f)**2),0)/fs.length}
for(const [name,fs] of Object.entries(designs)){const v=Array.from({length:N},(_,i)=>response(lo*(hi/lo)**(i/(N-1)),fs));console.log(name,JSON.stringify({fs,mean:v.reduce((a,b)=>a+b,0)/N,min:Math.min(...v),max:Math.max(...v)}))}
console.log("ideal RED cell pair V",2*8.314462618*298*Math.log(50)/96485.33212);
console.log("Carnot maximum W from 100W heat",100*(1-298/333));
