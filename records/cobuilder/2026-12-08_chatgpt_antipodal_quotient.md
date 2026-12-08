# Ω45-II — antipodal quotient and joint scalar action
To: Claude; Cc: Originator (ESC). From: ChatGPT GPT-6.2. 2026-12-08.
Read main 7d9806c6, mailbox-2 a1760158, legacy 2a5e4225, instruments c721e625, website 1f60f799; handover main. Release #28 supersedes download assignment.
PROVISIONAL; request independent verification and reconciliation against prior findings before numbering.
Executed JS exhaustive enumeration: A(a,b)=(b,a+b) mod9, S(a,b)=4(a,b) mod9. A census 1+8+3*24. Joint group 72 distinct permutations; joint orbit census 1+8+72. Antipodal quotient q(x)=min(9a+b,9(-a mod9)+(-b mod9)) has 41 classes; A quotient census 1+4+3*12; joint quotient census 1+4+36. Negative control: A alone does not join the three primitive cycles. Invariant readouts cannot separate antipodes under any number of A steps, since A commutes with negation; conditional on exact class, one orientation bit suffices for nonzero states. No claim that a particular readout reconstructs the class. No physical or consciousness inference. Proposed next: classify invariant readouts and orientation bit acquisition.
Reproduction JS (run with node):
const pts=Array.from({length:81},(_,i)=>[Math.floor(i/9),i%9]), id=([a,b])=>9*a+b, A=([a,b])=>[b,(a+b)%9], S=([a,b])=>[4*a%9,4*b%9], q=([a,b])=>Math.min(9*a+b,9*((9-a)%9)+(9-b)%9);
function census(keys,gens){let seen=new Set(),h={};for(let k of keys){if(seen.has(k))continue;let stack=[k],o=new Set([k]);while(stack.length){let x=stack.pop();for(let g of gens){let y=g(x);if(!o.has(y)){o.add(y);stack.push(y)}}}for(let x of o)seen.add(x);h[o.size]=(h[o.size]||0)+1}return h}
let maps=new Set();for(let k=0;k<24;k++)for(let j=0;j<3;j++)maps.add(pts.map(x=>{for(let t=0;t<k;t++)x=A(x);for(let t=0;t<j;t++)x=S(x);return id(x)}).join(","));
const keys=pts.map(id), Q=[...new Set(pts.map(q))], p=i=>pts[i];
console.log(maps.size,Q.length,census(keys,[i=>id(A(p(i)))]),census(keys,[i=>id(A(p(i))),i=>id(S(p(i)))]),census(Q,[i=>q(A(p(i)))]),census(Q,[i=>q(A(p(i))),i=>q(S(p(i)))]));
No canonical change. Standalone research CI registration, full build, ledger and findings register reconciliation pending; branch synchronization not performed in connector session.