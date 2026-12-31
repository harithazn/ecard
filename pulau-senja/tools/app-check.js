// The page as the Windows and the Android app run it, with a stand-in for the part outside the page: node tools/app-check.js [windows|android|browser]
const { open } = require('./lab'), fs = require('fs'), os = require('os'), path = require('path'), kind = process.argv[2] || 'windows', phone = kind === 'android'; let bad = 0;
const ok = (n, v, x = '') => { console.log((v ? 'ok   ' : 'FAIL ') + n, x); if (!v) bad++; };
const outside = `{const F=window.FILES=window.DISK||{},L=window.LOG=[],keep=()=>{};window.BananaApp={kind:()=>'${kind}',get:k=>k in F?F[k]:null,put:(k,v)=>{if(typeof v!=='string')throw Error('text only');F[k]=v;keep();return true},del:k=>{delete F[k];keep()},full:on=>L.push('full '+on),quit:()=>L.push('quit'),insets:()=>'44,0,21,0',copy:t=>L.push(['copy',t]),saveFile:(n,t)=>L.push(['file',n,t])};}`;
(async () => {
  const app = kind !== 'browser', g = await open({ seed: 5, before: app ? outside : '', ...(phone ? { w: 844, h: 390, touch: true } : {}) }), { p, E } = g, wait = t => p.waitForTimeout(t), log = () => p.evaluate(() => window.LOG), press = async t => { await p.locator('button', { hasText: t }).first().click(); await wait(250); };
  if (app) ok('the title can close the game', await E("[...document.querySelectorAll('#title button')].some(b=>b.textContent==='Close the game')")); else ok('a browser has no Close button', !(await E("[...document.querySelectorAll('#title button')].some(b=>b.textContent==='Close the game')")));
  if (kind === 'windows') ok('it starts in full screen', (await log()).includes('full true'));
  await g.fresh(); await E('S.gold=4321;P.x+=1;0');
  if (app) {
    ok('Back asks if you want a break', await E('bananaBack()') === 'stay' && await E("uiOpen&&/Take a break/.test($('#panel').textContent)")); await wait(300); await p.screenshot({ path: path.join(os.tmpdir(), `app-${kind}-menu.png`) });
    ok('it can close the game', await E("[...document.querySelectorAll('#panel button')].some(b=>b.textContent==='Close the game')")); await E('bananaBack()'); await wait(200); ok('Back again goes on playing', !(await E('uiOpen')));
    await E('bananaLeave()'); ok('leaving writes the farm to a file', JSON.parse(await p.evaluate(() => FILES.creek2_slot_1)).gold === 4321); ok('nothing stays in the browser part', await p.evaluate(() => Object.keys(localStorage).length) === 0);
    await E('S.gold=5;newDay(1);saveGame(1)'); ok("yesterday's farm is kept too", JSON.parse(await p.evaluate(() => FILES.creek2_back_1)).gold === 4321); await E('S.gold=4321;saveGame(1)');
  }
  // a copy to a file, and back
  await E("openMenu('options')"); await wait(200); if (app) ok('the options can save and close', await E("[...document.querySelectorAll('#panel button')].some(b=>b.textContent==='Save and close the game')")); let text, name;
  if (phone) { await press('Save a copy to a file'); await wait(400); [, name, text] = (await log()).find(x => x[0] === 'file'); } else { const [d] = await Promise.all([p.waitForEvent('download'), press('Save a copy to a file')]); name = d.suggestedFilename(); text = fs.readFileSync(await d.path(), 'utf8'); }
  ok('the farm goes into a file', text.startsWith('BC2.') && /^Banana Creek 2 - Test - year 1 .*\.txt$/.test(name), name + ' ' + Math.round(text.length / 1024) + ' KB');
  const f = path.join(os.tmpdir(), 'farm-copy-' + kind + '.txt'); fs.writeFileSync(f, text); await E('S.gold=1;0');
  { const [c] = await Promise.all([p.waitForEvent('filechooser'), press('Open a copy')]); await c.setFiles(f); await wait(500); await press('Load it'); await wait(900); } ok('and comes back from it', await E('S.gold') === 4321);
  await E("closeUI(1);queue.length=0;closeUI(1);openMenu('options')"); await wait(200); await press('Copy a save code'); await wait(300); ok('the save code is in the box', (await p.inputValue('#panel textarea')).startsWith('BC2.')); if (phone) ok('and on the clipboard', (await log()).some(x => x[0] === 'copy'));
  await p.fill('#panel textarea', 'hello', { timeout: 25000 }); await press('Load this code'); ok('nonsense is turned away', /not a Banana Creek farm/.test(await p.textContent('#toasts')));
  const old = await E('encodeSave(S)'); await E('closeUI(1);saveGame(1);showTitle()'); await wait(300); await press('Bring a farm here'); await p.fill('#panel textarea', old, { timeout: 25000 }); await p.screenshot({ path: path.join(os.tmpdir(), `app-${kind}-bring.png`) }); await press('Load the code'); await wait(400);
  ok('a code from an older version lands in place 2', await E('loadSlot(2)&&loadSlot(2).gold') === 4321); await p.screenshot({ path: path.join(os.tmpdir(), `app-${kind}-title.png`) });
  if (app) {
    { const disk = await p.evaluate(() => JSON.stringify(FILES)); await p.addInitScript(`Object.assign(window.FILES,${disk})`); } await p.reload(); await wait(900); /* the files are held here: an init script that touches localStorage or sessionStorage on a file:// page makes that page see an empty store (19 of 65 reloads, 0 of 77 without it), so never do that in a check */ if (process.env.SHOW) console.log(await p.evaluate(() => Object.entries(FILES).map(([k, v]) => k + ' ' + v.length + ' ' + v.slice(0, 60)))); ok('both farms are there after a restart', await E('[1,2].every(i=>loadSlot(i)&&loadSlot(i).gold===4321)')); ok('Back on the title leaves', await E('bananaBack()') === 'quit');
    if (kind === 'windows') { await p.keyboard.press('F11'); ok('F11 leaves full screen', (await log()).pop() === 'full false'); await p.keyboard.press('Alt+Enter'); ok('Alt and Enter goes back', (await log()).pop() === 'full true'); }
    if (phone) { ok('the notch is kept free', await E("getComputedStyle(document.documentElement).getPropertyValue('--sl')") === '44px'); await E('beginGame(upgradeSave(loadSlot(1)))'); await wait(900); await E('closeUI(1);queue.length=0;closeUI(1);0'); await wait(300); ok('nothing sits under the notch', await E("[...document.querySelectorAll('#hud > *,#stick')].every(e=>{const r=e.getBoundingClientRect();return !r.width||getComputedStyle(e).position!=='absolute'&&0||r.x>=44})")); await p.screenshot({ path: path.join(os.tmpdir(), 'app-android-play.png') }); await E('showTitle()'); await wait(300); }
    await press('Close the game'); ok('Close leaves', (await log()).pop() === 'quit');
  }
  ok('no errors, no internet', !g.errs.length && !g.net.length, [...g.errs, ...g.net].slice(0, 3)); await g.close(); console.log(bad ? 'FAIL ' + bad : 'PASS');
})().catch(e => { console.log('FAIL ' + e.message); process.exit(1); });
