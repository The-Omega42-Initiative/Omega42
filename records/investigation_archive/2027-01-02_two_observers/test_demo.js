const assert=require("node:assert/strict"),fs=require('fs'),ui={};
global.document={getElementById(k){return ui[k]??={setAttribute(){}}}};
eval(fs.readFileSync('Omega42-The-Bit-Between-Us.html','utf8').split('<script>')[1].split('</script>')[0]);
for(let id of ['even','odd','none']){
 ui[id].onclick();assert(ui.out.textContent.includes((id==='none'?4:2)+' possible'));
 ui.bit.onclick();assert(ui.out.textContent.includes((id==='none'?2:1)+' possible'));
 console.log(ui.out.textContent)
}
