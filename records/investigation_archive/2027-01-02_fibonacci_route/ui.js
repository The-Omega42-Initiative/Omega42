const assert=require('node:assert/strict');
const ui={};
global.Option=class {constructor(label,value){this.label=label;this.value=value}};
global.document={createElement:(tag)=>({tag}),getElementById:(k)=>ui[k]??={style:{},options:[],children:[],add(o){this.options.push(o)},append(x){this.children.push(x)},replaceChildren(){this.children=[]}}};
const source=require('fs').readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0];
eval(source);
assert.equal(ui.case.options.length,24);
assert.equal(ui.result.children[0].textContent,'Open · 3 possible answers');
ui.toggle.onclick();assert.equal(ui.result.children[0].textContent,'Fixed · 6');
for(let i=0;i<24;i++){
 ui.case.selectedIndex=i;ui.case.onchange();
 const key=require('./key'+(i<12?1:2)+'.json')[i%12];
 for(let v of key.slice(-2)){
    assert.ok(ui.result.children[0].textContent.startsWith(v==='NONE'?'No world fits':v==='OPEN'?'Open':'Fixed · '+v));
    ui.toggle.onclick();
 }
}
console.log('All 24 case changes and 48 rendered verdicts checked using a DOM stand-in.');
