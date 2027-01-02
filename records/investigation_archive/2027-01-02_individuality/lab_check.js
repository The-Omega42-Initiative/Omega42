const fs=require('fs'),assert=require('assert');
const s=fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0],items={};
global.Option=class {};
global.document={getElementById(k){return items[k]??={add(){}}}};
eval(s);
for(let [id,n] of [['seed',2],['next',1],['triple',3],['still',6],['reset',486]]){items[id].onclick();assert.equal(items.pairs.textContent,n)}
let hits=new Map(),visits=0;
for(const u of [1,2,4,5,7,8])for(let a=0;a<9;a++)for(let b=0;b<9;b++){
 let x=a,y=u*b%9,k='';
 for(let i=0;i<12;i++){k+=x>0&&x<5?'1':'0';[x,y]=[y,(u*y+u*u*x)%9]}
 hits.set(k,(hits.get(k)||0)+1);
}
assert.equal(hits.size,449);
for(const u of [1,2,4,5,7,8])for(let a=0;a<9;a++)for(let b=0;b<9;b++){
 items.a.value=a;items.b.value=b;items.u.value=u;items.n.value=12;items.a.onchange();
 const key=Array.from(items.bits.innerHTML.matchAll(/>([01])</g),v=>v[1]).join('');
 assert.equal(items.hist.textContent,1);assert.equal(items.pairs.textContent,hits.get(key));visits++;
}
console.log('PASS controls and',visits,'twelve-bit outputs,',hits.size,'records. DOM stand-in.');
