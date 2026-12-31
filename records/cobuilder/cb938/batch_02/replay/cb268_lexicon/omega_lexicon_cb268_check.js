'use strict';
const fs=require('node:fs');const assert=require('node:assert/strict');
const [idx,lex,glo]=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));
let checks=0;const ck=x=>{assert.ok(x);checks++};const norm=s=>s.trim().toLowerCase();const seen=new Set();let matched=0;
ck(idx.entries.length===100);
for(const e of idx.entries){const x=lex.entries.find(x=>x.n===e.lexicon_n);ck(!!x);ck(!seen.has(e.id));seen.add(e.id);ck(x.term===e.term&&x.status===e.source_status&&x.field===e.field);const g=glo.general.find(x=>norm(x.term)===norm(e.term));ck((g?.id||null)===e.ordinary_glossary_id);matched+=Number(!!g);}
ck(matched===9);console.log(JSON.stringify({checks,matched,entries:seen.size}));