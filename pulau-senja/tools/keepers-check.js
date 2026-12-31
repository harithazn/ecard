// Shop owners behind their own counters, one conversation in one window, a pet with its own things to do, and lists that stay where you left them. Run: node tools/keepers-check.js [p|s]
const { open } = require('./lab'), v = process.argv[2] || '';
(async () => {
  const g = await open(v === 'p' ? { w: 844, h: 390, touch: 1, seed: 4 } : v === 's' ? { w: 420, h: 800, seed: 4 } : { seed: 4 }), { E, p } = g; await g.fresh(); let bad = 0; const wait = ms => p.waitForTimeout(ms), ok = (n, c, x = '') => { if (!c) bad++; console.log(c ? 'ok  ' : 'FAIL', n, x); }, shut = () => E('closeUI(1);queue.length=0;closeUI(1);0');
  if (!v) {
    ok('the welcome dinner closes the shops at 5:30', await E("S.time=1049;!shopAway('store') && (++S.time, !!shopAway('store'))"));
    await E("S.two.wind=1;S.two.bala=1;S.days=S.day=8;S.time=600;0");
    const week = await E(`(()=>{
      const misses = [], work = Object.entries(livesIn().work).filter(([,w])=>SHOPHOURS.includes(w[1]));
      for (const [id,[room,act]] of work) {
        const [start,end] = shopHours(act);
        for (S.days=8;S.days<15;S.days++) {
          if (shutToday(act)) continue;
          for (S.time=start*60;S.time<end*60;S.time+=20) {
            if (shopAway(act) || npcPlan(id)?.[0]!==room) misses.push([id,S.days,S.time]);
          }
        }
        S.days=8;
        for (const t of [start*60,1050,end*60-1]) {
          S.time=t;
          const m=getMap(room);
          enterMap(room,...m.door,3);
          if (!m.post || !npcs.some(n=>n.id===id && dist(n.x,n.y,m.post[0]*T+8,m.post[1]*T+12)<20)
              || m.blds.some(b=>b.k==='folk'&&(!b.cond||b.cond()))) misses.push([id,room,t]);
        }
      }
      return [work.length,misses];
    })()`);
    ok('owners on duty all week and behind their own counters on entry',week[0]===9&&!week[1].length,JSON.stringify(week).slice(0,350));
    ok('a married owner works then comes home', await E(`S.spouse='mei';S.time=1000;const a=npcPlan('mei')[0];S.time=1300;const b=npcPlan('mei')[0];S.spouse=null;a+' '+b`) === 'in:village:smith house');
    ok('a date closes the shop early', await E(`(()=>{S.time=1100;love().who='mei';love().date={day:S.days,at:Object.keys(DATES)[0]};const r=/^Closed early/.test(shopAway('smith'))&&!npcPlan('mei')[0].startsWith('in:');love().who=null;love().date=null;return r})()`));
    ok('the festival notice matches the gathering, including at the beach', await E(`S.time=700;FESTS.every(f=>{
      S.season=f.s;S.day=f.d;
      return ['store','fishshop'].every(a=>f.t==='donkey' ? !shopAway(a) : shopAway(a).includes(f.n) && npcPlan(keeperOf(a))?.[0]===FESTAT[f.t]);
    })`));
    ok('the vote closes shops at noon',await E("S.town.old=0;S.season=3;S.day=DAYS;S.time=719;!shopAway('store') && (++S.time, !!shopAway('store'))"));
    ok('one relief clerk while Bala is away, even on repeat visits',await E(`S.town.old=1;S.day=8;S.time=600;
      [[0,0],[3,2],[0,1]].every(([season,bala])=>{
        S.season=season;S.two.bala=bala;
        const room='in:beach:fishshop',m=getMap(room);
        enterMap(room,...m.door,3);
        const relief=m.blds.filter(b=>b.k==='folk'&&(!b.cond||b.cond())).length;
        return relief===Number(!bala||season===3) && relief+npcs.filter(n=>n.id==='bala').length===1;
      })`));
    await p.screenshot({path:require('os').tmpdir() + '/bala-counter.png'});
    await g.fresh();
    // the pet
    await E("enterMap('farm',30,30,0);S.time=600;S.petDay=S.days-1;petObj.x=P.x-120;petObj.y=P.y;0"); const far = () => E('petObj&&dist(petObj.x,petObj.y,P.x,P.y)'); await wait(1500); const near = await far(); ok('before it is petted it comes to you', near < 115, near); await E('S.petDay=S.days;petObj.x=P.x-120;petObj.y=P.y;petObj.vx=petObj.vy=0;0'); await wait(2500); const stay = await far(); ok('after that it goes its own way', stay > 85, stay);
  }
  // a home comes with one storage box, once, also in an old farm that is full of furniture
  if (!v) { const boxes = "Object.values(S.maps.house.objs).filter(o=>o.t==='p'&&o.id==='storage_chest').length", go = "(()=>{getHouse();enterMap('house',...getMap('house').door,3);return 0})()"; await E(go); ok('the house has a storage box', await E(boxes) === 1); await p.waitForTimeout(500); await p.screenshot({ path: require('os').tmpdir() + '/box.png' }); await E("(()=>{const k=Object.keys(objs()).find(k=>objs()[k].id==='storage_chest'),[x,y]=unK(k);const s=DV.findIndex(([a,b])=>!solid(x-a,y-b));P.x=(x-DV[s][0])*T+8;P.y=(y-DV[s][1])*T+12;P.dir=s;mouse.aim=0;return 0})()"); ok('and it opens', await E("(()=>{const i=interactInfo();if(!i)return '';i.fn();const r=uiOpen&&$('#panel h2').textContent;closeUI(1);return r})()") === 'Storage Chest'); await E("Object.keys(objs()).forEach(k=>delete objs()[k]);0"); await E(go); ok('only once', await E(boxes) === 0);
    for (const lv of [0, 2, 4]) { await E(`S.houseLv=${lv};delete S.flags.homeBox;S.maps.house.objs={};0`); await E(go); ok(`also in house ${lv}, and the door can still be reached`, await E(boxes) === 1 && await E("!!findPath(...MAP.door,MAP.blds.find(b=>b.k==='kitchen').x+1,5)")); } await E('S.houseLv=0;S.maps.house.objs={};0'); await shut(); }
  // one conversation, one window
  await E("S.two.wind=1;S.days=S.day=8;S.time=600;enterMap('village',10,19,0);S.board=[];S.asks=[];story().on=[];S.npc.siti.met=1;S.npc.siti.p=0;S.npc.siti.sc=3;0"); await shut(); await E("talkTo('siti');0"); await wait(200); const said = [], win = []; for (let i = 0; i < 9; i++) { said.push(await E("$('#panel .words').textContent")); const b = await E("$('[data-k=chat]').textContent"); win.push(b); if (b !== 'OK') break; await p.locator('[data-k=chat]').click(); await wait(60); }
  ok('OK brings the next line in the same window', said.length > 2 && new Set(said).size === said.length, said.length + ' lines'); ok('and the last one says goodbye', win.pop() === 'Goodbye'); if (!v) { await E("talkTo('siti');0"); for (let i = 0; i < said.length - 1; i++) await p.keyboard.press('Enter'); ok('Enter works as OK', await E("$('[data-k=chat]').textContent") === 'Goodbye'); } await p.locator('[data-k=chat]').click(); ok('and then the window is gone', !await E('uiOpen'));
  await E("const r=offer(TALES[Object.keys(TALES).find(k=>TALES[k].via==='talk'&&TALES[k].who&&TALES[k].fav)]);window.who=tale(r).who;npcs=[{id:who,x:P.x,y:P.y+14,dir:0,fr:0,ft:0,path:null,w:9}];talkTo(who);0"); await wait(200); let steps = 0; while (await E('uiOpen') && !await E("!!$('[data-k=chat]')") && steps++ < 8) { await p.locator('#panel footer .btn').first().click(); await wait(200); } ok('after a story the chat goes on by itself', await E("!!$('[data-k=chat]')"), steps + ' presses'); await shut();
  await E("npcs=[{id:'siti',x:P.x,y:P.y+14,dir:0,fr:0,ft:0,path:null,w:9}];offer(TALES[Object.keys(TALES).find(k=>TALES[k].via==='talk'&&TALES[k].who==='siti')]);talkTo('siti');0"); await wait(150); await p.locator('#panel .x').click(); await wait(200); ok('the cross still ends it at once', !await E('uiOpen')); await shut();
  // the to do box folds away and comes back
  await E("OPT.todo=1;saveOpts();hudDirty=1;0"); await wait(200); const box = () => E("(()=>{const g=$('#goal').getBoundingClientRect(),t=$('#goal .th').getBoundingClientRect();return [Math.round(g.height),Math.round(t.height),Math.round(t.width),$('#goal .th').getAttribute('aria-expanded'),uiOpen?1:0]})()"), open_ = await box(); await p.screenshot({ path: require('os').tmpdir() + `/todo_${v || 'pc'}_open.png` }); await p.locator('#goal .th').click(); await wait(200); const fold = await box(); await p.screenshot({ path: require('os').tmpdir() + `/todo_${v || 'pc'}_fold.png` }); ok('the to do box folds down to its title', fold[0] < 52 && fold[0] < open_[0] - 20 && fold[1] >= 44 && fold[2] >= 44 && fold[3] === 'false' && !fold[4], open_ + ' > ' + fold); ok('and that is remembered', await E("JSON.parse(lsGet('creek2_opts')).todo") === 0);
  await p.locator('#goal .th').click(); await wait(200); ok('and opens again', (await box())[0] === open_[0]); await p.locator('#goalL').click(); await wait(200); ok('the list itself opens the journal', await E("uiOpen&&menuTab==='journal'")); await shut();
  // lists and what they are about
  await E("Object.keys(ITEMS).slice(0,900).forEach(k=>S.found[k]=1);Object.keys(NPCS).forEach(k=>S.npc[k].met=1);UI.col='veg';S.recipes=Object.keys(DISHES).slice(0,120);S.inv=S.inv.concat(Array(60-S.inv.length).fill(null)).map((s,i)=>s||{id:Object.keys(ITEMS)[i*7+3],n:3,q:0});0");
  for (const [n, o, sel] of [['bag', "openMenu('bag')", '[data-k^=s]'], ['craft', "openMenu('craft')", '[data-k^=c]:not([data-k^=chip])'], ['found', "openMenu('collection')", '[data-k^=f]'], ['people', "openMenu('people')", '[data-k^=p]'], ['kitchen', 'openCooking()', '[data-k^=d]'], ['developer box', "openCrate('veg')", '[data-k^=v]']]) {
    await E(o + ';0'); await wait(150); await E("$('.panes .l').scrollTop=99999;0"); await wait(60); const top = await E("$('.panes .l').scrollTop"); await p.locator('.panes .l ' + sel).last().click(); await wait(150);
    const r = await E("(()=>{const l=$('.panes .l'),r=$('.panes .r'),w=$('#panel .win').getBoundingClientRect(),h=(r.querySelector('h3')||r).getBoundingClientRect(),b=r.getBoundingClientRect(),a=l.getBoundingClientRect();return {l:l.scrollTop,r:r.scrollTop,head:h.top>=b.top-1&&h.bottom<=b.bottom+1,inside:b.bottom<=w.bottom+1&&a.bottom<=w.bottom+1,ha:a.height,hb:b.height,side:l.scrollWidth-l.clientWidth+r.scrollWidth-r.clientWidth,body:$('#panel .body').scrollTop}})()");
    ok(`${n}: the list stays and the name of the thing is in sight`, Math.abs(r.l - top) < 2 && r.head && !r.r && !r.body && r.inside && r.ha > 90 && r.hb > 90 && r.side < 1, `${Math.round(top)} ${JSON.stringify(r)}`); await p.screenshot({ path: require('os').tmpdir() + `/pane_${v || 'pc'}_${n.replace(/ /g, '')}.png` }); await shut(); }
  g.errs.slice(0, 6).forEach(e => console.log('ERROR', e)); console.log(bad || g.errs.length ? 'FAIL' : 'PASS'); await g.close(); process.exitCode = bad || g.errs.length ? 1 : 0;
})();
