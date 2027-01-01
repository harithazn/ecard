// The Malay version. node tools/lang-check.js words|pc|phone
// words: every line in the code and every name put together while the game runs has Malay, and the lists themselves are sound
// pc, phone: opens the pages in Malay, looks for English left over and for text that runs out of its box, then switches back
const fs = require('fs'), path = require('path'), { open } = require('./lab'), ROOT = path.join(__dirname, '..'), kind = process.argv[2] || 'words';
let bad = 0; const ok = (what, good, more) => { if (!good) bad++; console.log((good ? 'ok   ' : 'FAIL ') + what + (good || more === undefined ? '' : ': ' + (typeof more === 'string' ? more : JSON.stringify(more)).slice(0, 700))); };
const lists = () => fs.readdirSync(ROOT + '/lang/ms').filter(f => f.endsWith('.txt')).flatMap(f => fs.readFileSync(`${ROOT}/lang/ms/${f}`, 'utf8').split('\n').map((l, i) => [l, `${f}:${i + 1}`])).filter(l => l[0].trim());
// words that sit in the code but are never shown
const INSIDE = new Set(['splash', 'ice', 'ween', 'donkey', 'bird', 'worm', 'quad', 'wool', 'contest', 'scramble', 'lantern', 'market']);

async function words() {
  const L = lists(), holes = s => [...new Set(s.match(/\{\d+\}/g) || [])].sort().join();
  ok(`${L.length} lines, each English, a tab, then Malay`, L.every(([l]) => l.split('\t').length === 2 && l.split('\t')[0]), L.filter(([l]) => l.split('\t').length !== 2).slice(0, 5));
  const extra = L.filter(([l]) => { const [a, b] = l.split('\t'), A = holes(a).split(','); return holes(b || '').split(',').some(x => x && !A.includes(x)); });
  ok('no Malay line asks for a blank that the English does not have', !extra.length, extra.slice(0, 5));
  ok('no long dash in the Malay', !L.some(([l]) => /[\u2013\u2014]/.test(l)), L.filter(([l]) => /[\u2013\u2014]/.test(l)).slice(0, 5));
  const g = await open({ seed: 4, scenes: 0 }); await g.fresh();
  const code = []; for (const f of fs.readdirSync(ROOT + '/src').filter(f => f.endsWith('.js') && !/^(11[abc]|01c|05|10|04|14x)/.test(f)).sort()) {
    const re = /'((?:[^'\\\n]|\\.)*)'|"((?:[^"\\\n]|\\.)*)"|`((?:[^`\\]|\\[\s\S])*)`/g, t = fs.readFileSync(`${ROOT}/src/${f}`, 'utf8'); let m;
    while (m = re.exec(t)) for (let p of (m[1] ?? m[2] ?? m[3]).replace(/\\n/g, '\n').replace(/\\(['`])/g, '$1').split(/[\n|~]/)) { p = p.trim().replace(/^(?:[>+*?&%$#!@-]|\d+|[a-z]\w{0,7}) (?=[A-Z"'(.])/, ''); if (/^[A-Z"'(]/.test(p) && /[A-Za-z]{2}.* .*[a-z]{2}/.test(p) && !/\$\{|=>|[{};=<>_]|\w\.\w+\(|px|var\(/.test(p)) code.push([p, f]); } }
  await g.E(`(LEX || readLex(document.getElementById('lang-ms').textContent), 1)`);
  const lost = await g.E(`(${JSON.stringify(code)}).filter(x => !trBit(x[0])[1])`), real = lost.filter(([p]) => !/of Senja|Gunung Api|^\((pointer|prefers)|^X but stronger|^"Ooh"|^(?:[^.,]+,(?! )){2}/.test(p)); // old names that 03h-names.js replaces, questions to the browser, lists of names in the data, and the middle of a line that is said as a whole
  ok(`${code.length} lines in the code have Malay`, real.length <= 0, real); if (process.env.OUT) fs.writeFileSync(process.env.OUT, real.map(x => x.join('\t')).join('\n'));
  const names = await g.E(`(() => { const N = new Set(), a = (...x) => x.forEach(v => typeof v === 'string' && v && N.add(v)), deep = (o, d = 0) => { if (d > 7 || !o || typeof o === 'string') return; for (const k in o) { const v = o[k]; if (typeof v === 'string') { if (/^(n|name|d|t|title|text|say|clue|job|use|pay|tell|old|sells|role|blurb|note|desc|src|h|w|l|gift|yes|done|l1|ask|thanks|s)$/.test(k)) v.split(/[|\\n]/).forEach(q => a(q.trim())); } else if (typeof v === 'object') deep(v, d + 1); } };
    for (const R of RANGES) for (const n of [...Object.values(WARES).map(w => w.n), ...PAPERS.map(p => p[1]), ...FLOORS.map(p => p[1])]) a(R[0] + ' ' + n);
    for (const id in MAPNAMES) a(MAPNAMES[id], placeName(id)); for (const A of Object.values(ANIMALS)) a(A.n, A.n.toLowerCase()); for (const n of Object.values(NPCS)) a(n.role); for (const B of Object.values(BUILDS)) a(B.n, B.n.toLowerCase());
    for (const i of Object.values(ITEMS)) a(i.n, i.d, i.src, i.n.toLowerCase()); [BUILDS, ANIMALS, REGIONS, SITES, CROPS, NPCS, FESTS, DUN, SKILLS].forEach(o => deep(o)); return [[...N].length, [...N].filter(s => !trBit(s)[1])]; })()`);
  const left = names[1].filter(n => !INSIDE.has(n)); ok(`${names[0]} names and notes have Malay`, !left.length, [left.length, ...left]);
  await g.close();
}

async function pages() {
  const phone = kind === 'phone', g = await open({ seed: 4, scenes: 0, w: phone ? 844 : 1280, h: phone ? 390 : 720, touch: phone ? 1 : 0 }), { E, p } = g, wait = t => p.waitForTimeout(t);
  const text = s => p.evaluate(s => [...document.querySelectorAll(s)].filter(e => e.offsetParent).map(e => e.textContent).join(' | '), s);
  await E('(drawTitle(), 1)'); ok('the title page starts in English', /New farm/.test(await text('button')), await text('button'));
  await p.locator('button', { hasText: 'Bahasa Melayu' }).first().click(); await wait(200);
  const t = await text('button'); ok('the button on the title page turns it to Malay', /Ladang baru/.test(t) && /English/.test(t) && !/New farm/.test(t), t);
  ok('the page says it is in Malay, for screen readers', await p.evaluate(() => document.documentElement.lang) === 'ms');
  await g.fresh(); const before = await E('JSON.stringify([S.name, S.farm, Object.keys(S).length])');
  await E(`(OPT.hands = 0, S.gold = 5e6, S.cheat.shops = 1, S.name = 'Water', S.farm = 'Old Creek', ownNames(S), Object.keys(ITEMS).filter((_, i) => i % 9 === 0).slice(0, 20).forEach(id => give(id, 3, 0, 1)), Object.keys(NPCS).forEach((id, i) => { S.npc[id].met = 1; S.npc[id].h = (i * 37) % 1000; }), Object.keys(ITEMS).forEach((id, i) => { if (i % 3) S.found[id] = 1; }), 1)`);
  ok('a name that you typed stays as you typed it', await E(`tr('Water') + tr('Old Creek')`) === 'WaterOld Creek', await E(`tr('Water') + tr('Old Creek')`));
  const probe = () => p.evaluate(() => { const out = [], P = document.querySelector('#panel .win'); if (!P) return ['no page'];
    for (const e of P.querySelectorAll('*')) { const c = getComputedStyle(e); if (c.display === 'none' || c.display === 'inline' || e.clientWidth < 2 || !e.offsetParent || /auto|scroll/.test(c.overflowX)) continue; if (e.clientWidth && e.scrollWidth > e.clientWidth + 1 && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) out.push(`${e.textContent.slice(0, 50)} ${e.scrollWidth}>${e.clientWidth}`); }
    const b = P.querySelector('.body'); if (b && b.scrollWidth > b.clientWidth + 1) out.push(`the page ${b.scrollWidth}>${b.clientWidth}`); return [...new Set(out)].slice(0, 5); });
  const tabs = await E('TABS.map(t => t[0])'), wide = [], shut = [];
  const go = [...tabs.map(t => `openMenu('${t}')`), ...['store', 'smith', 'carpenter', 'clinic', 'cafe'].map(s => `openShop('${s}')`), 'openForge()', 'openCarpenter()', 'openHall()', 'openBoard()', 'openMuseum()', 'openPearls()', 'openTide()', `openBarber('barber')`, 'openTown()', 'openShopDays()', 'openCuts()', 'openPlan()', 'openHelp()', 'openCooking()', 'openShipping()', 'openLessons()', 'openOre()', 'openMoves()', 'openHome()', 'openHalls()',
    `S.mail=[{t:NPCS.siti.n,x:'The first green in living memory.',i:[['mango',2]]}];openMail()`, `openProf('farming5')`, `showCatch('red_snapper',1,1,1)`, `S.hunt={map:'beach',x:20,y:20,tier:1};openHunt()`, ...['mango', 'kangkung', 'hoe_3', 'laksa', 'ruby', 'bluefin_tuna'].map(i => `openSheet('${i}')`), ...['harun', 'siti', 'mei', 'bala'].map(i => `talkTo('${i}')`)];
  await E('(trMiss.clear(), 1)');
  for (const c of go) { const r = await E(`(() => { try { closeUI(1); queue.length = 0; closeUI(1); ${c}; return 1; } catch (e) { return String(e.message).slice(0, 80); } })()`); await wait(110); const o = await probe(); if (r !== 1 || o[0] === 'no page') shut.push(c + ' ' + r); else if (o.length) wide.push(c + ': ' + o.join(', ')); }
  ok(`${go.length} pages open`, !shut.length, shut); ok('all the words fit in their boxes', !wide.length, wide);
  const scenes = await E(`(() => { closeUI(1); let n = 0; for (const f of [() => introShots(), ...[0, 1, 2, 3].map(i => () => seasonShots(i)), ...Object.keys(SITES).map(k => () => rebuiltShots(k))]) for (const s of f()) for (const k of ['t', 'text', 'say', 'x']) if (typeof s[k] === 'string') { n++; tr(s[k]); } return n; })()`);
  const miss = (await E(`(() => { const M = new Set([...LEX.values()].flatMap(v => [v, ...v.split(/(?<=[.!?]) |: |, /)]).map(v => v.toLowerCase().replace(/[.]$/, ''))); return [...trMiss].filter(m => !m.toLowerCase().replace(/[.]$/, '').split(/(?<=[.!?]) |: |, /).every(b => M.has(b.replace(/[.]$/, ''))) && !LEXPAT.some(p => p.out.replace(/\\{\\d+\\}|[^A-Za-z]/g, '').length > 11 && p.out.split(/\\{\\d+\\}/).every(b => m.includes(b)))); })()`)).filter(m => !/^(page|win)$/.test(m)); ok(`no English is left on them, or in the ${scenes} lines of the cut scenes`, !miss.length, miss);
  // the round button that shows the next deed
  if (phone) { const big = await E(`(() => { const s = document.querySelector('#actB span'), r = s.parentElement.clientWidth, o = []; for (const w of ['Cook', 'Harvest', 'Leave', 'Open', 'Pet', 'Pick fruit', 'Pick up', 'Reach in', 'Rummage', 'Shake', 'Talk', 'Collect', 'Check', 'Load', 'Clear it', 'Look', 'Help', 'Chop', 'Mine', 'Cut', 'Dig', 'Water', 'Plant', 'Place', 'Till', 'Cast', 'Attack', 'Let go!', 'Need sickle', 'Sit', ...Object.values(FURNACT), ...Object.values(DEVACT)]) { s.textContent = trDo(w); if (s.scrollWidth > r - 10 || s.offsetHeight > 58) o.push(s.textContent); } return o; })()`); ok('every deed fits on the round button', !big.length, big); }
  // and back
  await E(`(closeUI(1), openMenu('options'), 1)`); await wait(150); await p.locator('#panel button', { hasText: /^English$/ }).first().click(); await wait(250);
  const back = await text('#panel button, #panel h2, #panel h3'); ok('Options turns it back to English at once', /Language/.test(back) && !/Bahasa(?! Melayu)|Tetapan|Bunyi/.test(back), back);
  ok('the bars are in English again', /Health/.test(await p.evaluate(() => document.body.textContent)) && !/Kesihatan/.test(await p.evaluate(() => document.querySelector('#hud, body').innerText)));
  ok('the choice is kept with the settings, not in the farm', await E(`OPT.lang === 'en' && S.lang === undefined`) && before.length > 0);
  const strange = await E(`Object.values(S.inv).filter(Boolean).filter(i => i.id && !ITEMS[i.id]).length`); ok('nothing in the bag changed its id', strange === 0, strange);
  ok('no errors, and nothing from the internet', !g.errs.length && !g.net.length, [g.errs, g.net]); await g.close();
}
(kind === 'words' ? words() : pages()).then(() => { console.log(bad ? `${bad} FAIL` : `PASS lang ${kind}`); process.exit(bad ? 1 : 0); }).catch(e => { console.log('FAIL', String(e.stack).slice(0, 700)); process.exit(1); });
