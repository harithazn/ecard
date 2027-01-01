// The game is closed for real (the page goes away) at the worst moments, and opened again with the button on the title
module.exports = async ({ run, E, p, reopen, half }) => {
  let W = [
    ['in the middle of the night card', `S.time=1300;sleep();await QA.wait(120)`],
    ['in the dark between two places', `enterMap('farm',16,16,0);fade(()=>enterMap('village',52,33,0));await QA.wait(60)`],
    ['on floor 40 of the caves', `S.deep.caves=40;enterFloor('caves',40)`, `MAP.id!=='dun'`],
    ['in the fight with a boss', `S.deep.caves=25;enterFloor('caves',+Object.keys(DUN.caves.boss)[0]);S.hp=5;monsters.find(m=>m.boss).hp=10`],
    ['while somebody talks to you', `enterMap('village',52,33,0);await qaAll(null,1500);qaNPC('hana');talkTo('hana')`],
    ['in the middle of a film', `OPT.scenes=1;playCut('season',[{t:30,say:'x',draw(g){g.fillRect(0,0,9,9)}}],()=>{});await QA.wait(200)`],
    ['with a building in your arms', `const M=moveList()[0];if(M)startLift(M);await QA.wait(900)`],
    ['with a fish on the line', `enterMap('beach',44,28,0);S.sel=5;fishing={st:'bite',born:clock,x:P.x,y:P.y+40,t:99,tool:ITEMS.rod_2}`],
    ['in the small boat on high water', `enterMap('mangrove',24,24,0);S.time=1000;P.row=1`],
    ['far out on the sea', `S.two.bala=3;S.favs.bala=2;sea();enterMap('sea',41,35,0)`],
    ['on the oil rig', `S.two.bala=3;S.favs.bala=2;sea();enterMap('rig',26,31,0)`],
    ['on the morning of a festival, before the door', `qaDay(2,0,12);enterMap('village',52,33,0);await qaAll(null,1500)`, `festToday()&&S.festDone!==S.days`],
    ['in the middle of the Ice Cream Day', `qaDay(2,1,23);enterMap('village',52,33,0);S.time=700;await qaAll(null,1500)`, `!!festNow()`],
    ['on Halloween night, among the eleven ghosts', `qaDay(2,2,27);S.time=1260;enterMap('village',52,33,0);await qaAll(null,1500);startGhosts();for(let i=0;i<80&&!nightPlay;i++)await QA.wait(50);await QA.wait(400)`, `!festSt().ghost&&!nightPlay&&!!festToday()`],
    ['on the night off of the donkey, with the bag on your back', `qaDay(2,3,20);S.time=1380;enterMap('village',52,33,0);await qaAll(null,1500);startDonkey();for(let i=0;i<80&&!nightPlay;i++)await QA.wait(50);await QA.wait(400);closeUI(1)`, `!festSt().bag&&!nightPlay&&!!festToday()`],
    ['in the middle of the chase through the forest', `S.two.wind=1;enterMap('jungle',20,24,0);chase();for(let i=0;i<80&&!nightPlay;i++)await QA.wait(50);await QA.wait(400)`, `!nightPlay`],
    ['while you paint your own face and name', `openCreator(2);await QA.wait(50)`],
    ['with a full shop window open and a coin in the air', `enterMap('village',52,33,0);openShop('store');QA.btns()[0]&&0`],
    ['while the crew builds a house', `S.town.old=0;S.town.done={};siteGive;S.cheat.free=1;siteGive('home1');siteStart('home1');S.cheat.free=0`, `S.town.sites.home1&&S.town.sites.home1.due>0`],
    ['one second before two in the morning', `S.time=1559`],
  ];
  W = W.filter((_, i) => i % 2 === half); let n = 0; for (const [name, go, want] of W) {
    if (process.env.ONLY && !new RegExp(process.env.ONLY, 'i').test(name)) continue; if (n++) await run(`lsSet('creek2_slot_1',SNAP);await qaBack()`);
    const SNAP = await E('SNAP'); let was; try { was = await run(`${go};S.gold=4321;return {days:S.days,inv:JSON.stringify(S.inv),map:MAP.id+(MAP.floor||'')}`); } catch (e) { await run(`QA.add('closed','${name}',0,'** ${String(e).replace(/['`\n\\]/g, ' ').slice(0, 300)} **')`); continue; }
    await reopen(); const t = await E(`[...document.querySelectorAll('#title .save')].map(b=>b.textContent)[0]`); await p.evaluate(() => { const b = document.querySelector('#title .save'); b.click(); }); for (let i = 0; i < 40; i++) { await p.waitForTimeout(80); if (await E('playing&&!warping')) break; }
    const now = await E(`({days:S.days,gold:S.gold,inv:JSON.stringify(S.inv),map:MAP.id,at:tileP().join()})`), ok = now.gold === 4321 && Math.abs(now.days - was.days) <= 1 && now.inv === was.inv; const w = want ? await E(`!!(${want})`) : true;
    await run(`window.SNAP=${JSON.stringify(SNAP)};const e=await qaSane();QA.add('closed',${JSON.stringify(name)},${ok && w ? 1 : 0}&&!e.length,${JSON.stringify(`${was.map} before, ${now.map} ${now.at} after. ${String(t).slice(0, 70)}${ok ? '' : ' ** LOST: ' + [now.gold, now.days - was.days, now.inv === was.inv].join() + ' **'}${w ? '' : ' ** it does not go on **'}`)}+(e.length?' ** '+e.join(', ')+' **':''))`);
  }
};
