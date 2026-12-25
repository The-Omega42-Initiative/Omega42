// CB-873 W8: the OmegaSL interchange prototype v0.1 accepts an unknown GEOMETRY key and drops it
// without a loss report (its specification, section 4, asks for rejection or an explicit extension namespace).
const fs = require('fs'), path = require('path');
const src = fs.readFileSync(path.join(__dirname, '../../osl/interchange_prototype_v01.js'), 'utf8').replace('console.log(test());', '');
const execute = new Function(src + '; return execute;')();
const plain = execute({version: 1, act: 'REQUEST', domain: 'Z9^2', state: [2, 5], ops: ['N', 'X']});
const enriched = execute({version: 1, act: 'REQUEST', domain: 'Z9^2', state: [2, 5], ops: ['N', 'X'],
  GEOMETRY: {lift: [[2, 5], [1, 0]], window: 'W1'}});
const same = JSON.stringify(plain) === JSON.stringify(enriched);
console.log((same && enriched.status === 'COMPUTED' && !('loss' in enriched)) ? 'PASS' : 'FAIL',
  'W8 extra GEOMETRY key accepted and dropped silently:', JSON.stringify(plain), JSON.stringify(enriched));
