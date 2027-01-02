// The witness of "What one mark cannot tell us": what one and two looks at the first mark leave open.
(function(){
const g=id=>document.getElementById('om-'+id);
let w,seen,forgot;
const pair=p=>'('+p[0]+', '+p[1]+')';
function begin(){w=[Math.floor(Math.random()*9),Math.floor(Math.random()*9)];seen=[];forgot=false;draw();}
function look(){if(seen.length<2)seen.push(w[seen.length]);draw();}
function draw(){
 const n=seen.length;let t;
 if(!n)t='Nothing seen yet. All 81 beginnings are possible.';
 else if(n===1)t='You see '+seen[0]+'. Nine beginnings are possible: '+[...Array(9).keys()].map(b=>pair([seen[0],b])).join(' ');
 else if(forgot)t='You keep '+seen[1]+' and have lost the first mark. Nine beginnings are possible again: '+[...Array(9).keys()].map(a=>pair([a,seen[1]])).join(' ');
 else t='You saw '+seen[0]+', then '+seen[1]+'. One beginning is possible: '+pair(seen)+'.';
 g('out').textContent=t;g('look').disabled=n===2;g('look').textContent=n?'Look again':'Look';g('forget').disabled=n<2||forgot;
}
g('look').onclick=look;g('forget').onclick=()=>{forgot=true;draw()};g('new').onclick=begin;begin();
})();
