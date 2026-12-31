// photographs rooms: node tools/look/rooms.js OUTPREFIX roomid… (in:village:store). env HOUR=11, UI=1 keeps the bars, W, H. About 8 s a room: at most 4 in one go
const { open } = require('../lab'), W = +process.env.W || 1000, H = +process.env.H || 640, HOUR = +process.env.HOUR || 11;
(async () => {
  const L = process.argv.slice(3), g = await open({ w: W, h: H, scenes: 0 }); await g.fresh();
  await g.E("S.two.wind=1;S.town.old=1;S.two.bala=3;OPT.todo=0;for(const m in MAPS)delete MAPS[m];for(const k in S.npc){S.npc[k].met=1;S.npc[k].p=1500}S.days=3;0");
  if (!process.env.UI) await g.p.addStyleTag({ content: 'body>*:not(canvas):not(#game):not(#wrap),#hud,#bar,#toasts,.hud{visibility:hidden!important}' });
  for (const id of L) { const [map, x, y] = id.split('@'); await g.E(`closeUI(1);queue.length=0;S.time=${HOUR * 60};{const m=getMap('${map}');enterMap('${map}',${x || 'm.door?m.door[0]:m.w>>1'},${y || 'Math.max(5,(m.door?m.door[1]:m.h)-3)'},3);}0`); await g.p.waitForTimeout(700); await g.p.screenshot({ path: process.argv[2] + map.replace(/:/g, '_') + '.png' }); }
  console.log(g.errs); await g.close();
})();
