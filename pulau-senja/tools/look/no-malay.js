// Every text in the data of the game that has no Malay yet: node tools/look/no-malay.js list.txt (run it in pulau-senja, build first). Ids and lists show up too; they are not text
const fs=require('fs'),{open}=require('../lab');
(async()=>{const src=fs.readdirSync('src').filter(f=>/\.js$/.test(f)).sort();const names=[];
for(const f of src){const t=fs.readFileSync('src/'+f,'utf8');for(const m of t.matchAll(/^(?:const|let) ([\s\S]*?);?$/gm)){const l=m[1];for(const q of l.matchAll(/(?:^|, )([A-Za-z_$][\w$]*) = /g))names.push([f,q[1]])}}
const g=await open({seed:3});await g.fresh();
const r=await g.E(`(()=>{if(!LEX)readLex(document.getElementById('lang-ms').textContent);const out=[],N=new Set(),OBJ=new Set();
const txt=(s,f,n)=>{for(let x of String(s).split(/\\n|\\||~/)){x=x.trim().replace(/^([*?>+&%$#!@-]|[a-z]\\w{0,7}) (?=[A-Z"'])/,'');if(!/[a-z]{2}/.test(x)||!/^["'(]?[A-Z]/.test(x)&&!/ [a-z]+ [a-z]+/.test(x)||N.has(x)||/^[a-z_]+\\w*$|[{};=<>]|^#|^[A-Z]?[a-z]+[A-Z]/.test(x))continue;N.add(x);if(!trBit(x)[1])out.push([f,n,x])}};
const deep=(o,f,n,d)=>{if(o==null||d>7)return;if(typeof o==='string')return txt(o,f,n);if(typeof o!=='object'||OBJ.has(o)||o.nodeType||o.getContext||ArrayBuffer.isView(o))return;OBJ.add(o);if(o instanceof Map||o instanceof Set){for(const x of o.values())deep(x,f,n,d+1);return}for(const k in o){if(/^(draw|svg|src_|art)$/.test(k))continue;let v;try{v=o[k]}catch(e){continue}deep(v,f,n,d+1)}};
const get={${[...new Set(names.map(n=>n[1]))].map(n=>`${n}:()=>${n}`).join(',')}};
for(const [f,n] of ${JSON.stringify(names)}){let v;try{v=get[n]()}catch(e){continue}if(v===S||v===MAPS||v===LEX||v===LEXPAT||v===LEXLOW||typeof v==='function')continue;deep(v,f,n,0)}return out})()`);
fs.writeFileSync(process.argv[2],r.map(x=>x.join('\t')).join('\n'));const c={};for(const x of r){const k=x[0]+' '+x[1];c[k]=(c[k]||0)+1}for(const k in c)console.log(c[k],k);await g.close();process.exit(0)})().catch(e=>{console.log(String(e.stack).slice(0,600));process.exit(1)});
