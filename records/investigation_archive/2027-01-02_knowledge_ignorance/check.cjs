const fs=require('fs'),vm=require('vm'),els={};
vm.runInNewContext(fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0]+
`for(let m=0;m<3;m++){
let max=0;el('mode').value=m;
for(id=0;id<2081;id++){
 start();while(!el('go').disabled){if(seen.length>=8||next==null||m==2&&next<=seen.at(-1))throw Error('invalid');step()}
 if(choices[0]!==id)throw Error('wrong');
 max=Math.max(max,seen.length)
}console.log(m,max);if(max!==[8,5,6][m])throw Error('budget')}`,{console,document:{getElementById:id=>els[id]??={value:2}}})
