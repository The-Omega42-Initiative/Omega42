const elements={},fs=require('fs');
require('vm').runInNewContext(fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0]+
`for(let i=0;i<=9;i++)for(let b=-1;b<4;b++)for(let t=1;t<=9;t++){
el('change').value=i;el('tick').value=t;el('bad').value=b;draw();
let z=simulate(i,b);
if(z.law.some((x,j)=>x!==(j+1===i?8:1))||String(z.suspect)!==(b===-1?'':String(b))||el('board').innerHTML.includes('undefined'))throw Error('failure')
}`,{document:{getElementById:id=>elements[id]??={value:'1'}}})
console.log('450 control combinations checked with DOM stand-in')
