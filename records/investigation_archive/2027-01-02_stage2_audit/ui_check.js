const fs=require('fs'),assert=require('node:assert/strict');
const obj=()=>({append(){},replaceChildren(){},value:''}),ui={mode:{value:'Manual note'}};
global.document={getElementById:k=>ui[k]??=obj(),createElement:obj};
eval(fs.readFileSync(process.argv[2],'utf8').split('<script>')[1].split('</script>')[0]);
assert.match(ui.count.textContent,/^63 matches/);ui.reset.onclick();assert.match(ui.count.textContent,/^1076 matches/);
ui.group.value='Paper';ui.group.oninput();assert.match(ui.count.textContent,/^121 matches/);
ui.q.value='P0124';ui.q.oninput();assert.match(ui.count.textContent,/^[1-9]/);console.log('Filter checks pass');
