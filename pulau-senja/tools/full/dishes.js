// Every dish: where the recipe comes from, cooked in the kitchen with the real buttons, eaten out of the bag with the real buttons, and what it does to you.
require('./kit')('dishes', async (g, { run }) => {
  await run(`QA.whole();QA.skilled(6);const D=Object.values(DISHES);
const how=d=>d.from==='start'?'known from the start':/:/.test(d.from||'')?'from '+NPCS[d.from.split(':')[0]].n+' at '+d.from.split(':')[1]+' hearts':RAVITEACH.includes(d)?'Ravi teaches it':BONNIETEACH.includes(d)?'Bonnie teaches it':'';
await QA.each(D,d=>{const it=ITEMS[d.id],e=[];let ok=1;const h0=how(d);if(!h0){ok=0;e.push('NOBODY TEACHES IT')}else e.push(h0);
 // learn it the way it is learned
 S.recipes=S.recipes.filter(i=>i!==d.id);if(/:/.test(d.from||'')){const [w,h]=d.from.split(':');S.npc[w].p=0;S.mail=[];for(let i=0;i<80&&!S.recipes.includes(d.id);i++){S.npc[w].gd=0;befriend(w,40)}if(!S.recipes.includes(d.id)){ok=0;e.push('NEVER COMES')}}else if(d.from!=='start'){const who=RAVITEACH.includes(d)?'cafe':'bakery';QA.reset();S.gold=1e6;const rows=()=>SHOPS[who][2]().flatMap(t=>t[1]).filter(q=>q.recipe);let k=0;while(!rows().some(q=>q.id===d.id)&&k++<80){const r=rows()[0];if(!r)break;S.recipes.push(r.id)}if(!rows().some(q=>q.id===d.id)){ok=0;e.push('NOT ON THE LIST OF '+who)}}
 S.recipes=[...new Set([...S.recipes,d.id])];
 // cook it
 QA.reset();enterMap('house',5,6,0);QA.bag(QA.real(d.ings));openCooking();const cell=QA.Q().querySelector('[data-k="d'+d.id+'"]');if(!cell){QA.add('dish',it.n,0,'not in the kitchen');return}cell.click();if(!QA.tap(new RegExp('^'+tr('Cook')+'$'))){QA.add('dish',it.n,0,'no button to cook');return}if(!countInv(d.id)){QA.add('dish',it.n,0,'nothing came out');return}if(QA.left()>countInv(d.id)&&!prof('left')){ok=0;e.push('something left over')}
 // eat it
 QA.reset();QA.bag([[d.id,1]]);S.hp=20;S.energy=10;S.buffs=[];openMenu('bag');const sl=QA.Q().querySelector('.slot:not(.empty),[data-k]');const b0=QA.btns().find(b=>/^(Eat|Makan|Drink|Minum)/.test(b.textContent.trim()));if(!b0){const s=[...QA.Q().querySelectorAll('button')].find(b=>b.querySelector('img,canvas')&&/slot/.test(b.className));if(s)s.click()}const b1=QA.btns().find(b=>/^(Eat|Makan|Drink|Minum)/.test(b.textContent.trim()));if(!b1){QA.add('dish',it.n,0,'no button to eat: '+QA.btns().map(b=>b.textContent).join('/').slice(0,200));return}b1.click();QA.tap(/^(Eat|Makan|Drink|Minum|Yes|Ya)/);if(countInv(d.id)){ok=0;e.push('STILL IN THE BAG')}
 const en=Math.round(S.energy-10),hp=Math.round(S.hp-20);e.push('energy +'+en+', health +'+hp+(S.buffs.length?', '+BUFFNAMES[S.buffs[0].k]+' +'+S.buffs[0].v:''));if(en<=0||hp<=0)ok=0;if(it.buff&&!S.buffs.length){ok=0;e.push('NO BOOST')}
 const sell=sellPrice(d.id,0);e.push('sells for '+sell);if(!(sell>0))ok=0;QA.add('dish',it.n,ok,e.join(', '))},d=>['dish',ITEMS[d.id].n]);
// dishes that no kitchen makes
await QA.each(Object.values(ITEMS).filter(i=>i.cat==='dish'&&!DISHES[i.id]),it=>{QA.reset();QA.bag([[it.id,1]]);S.hp=20;S.energy=10;eat(0);QA.add('dish',it.n,S.energy>10,'not cooked, '+it.src+'. Energy +'+Math.round(S.energy-10))});
`);
});
