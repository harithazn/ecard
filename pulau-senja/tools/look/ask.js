// node ask.js "<any expression of the game>" [picture.png]: asks the running game something
const {open}=require('../lab.js');
(async()=>{const L=await open({w:900,h:420,seed:3});try{await L.fresh();const r=await L.E(process.argv[2]||'1');console.log(typeof r==='string'?r:JSON.stringify(r,null,1));if(process.argv[3])await L.p.screenshot({path:process.argv[3]});}catch(e){console.log('ERR',e.message)}console.log('ERRS',[...new Set(L.errs)].slice(0,14).join('\n').slice(0,3500));await L.close();})();
