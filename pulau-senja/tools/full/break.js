// A hundred and one ways in which the game could go wrong, each one really tried. After each: can you still walk, open the menu, save, and read that save again?
// node tools/full/break.js ROUND bag|time|body|world|save|close|hands   (ONLY=regex runs only some)
const fs = require('fs'), path = require('path');
require('./kit')('break', async (g, { run, round, part, E, p, reopen, helper }) => {
  for (const f of ['flow.page.js', 'people.page.js', 'stories.page.js', 'break.page.js']) await helper(fs.readFileSync(path.join(__dirname, f), 'utf8'));
  await run(`QA.only=${process.env.ONLY ? `/${process.env.ONLY}/i` : 'null'};qaBase(2,1,6);QA.bag([['hoe_2',1],['can_2',1],['axe_2',1],['pick_2',1],['sickle_2',1],['rod_2',1],['net_0',1]]);for(let i=0;i<90;i++){checkGoals();if(uiOpen)closeUI(1);queue.length=0}S.over=[];S.board=[];QA.bag([['hoe_2',1],['can_2',1],['axe_2',1],['pick_2',1],['sickle_2',1],['rod_2',1],['net_0',1]]);QA.hush();S.gold=5000;enterMap('farm',16,16,0);for(let i=0;i<60&&warping;i++)await QA.wait(20);qaSnap()`);
  const file = path.join(__dirname, `break.${part.replace(/\d$/, '')}.js`), m = require(file); await m({ g, run, round, E, p, reopen, helper, half: +part.slice(-1) || 0 });
});
