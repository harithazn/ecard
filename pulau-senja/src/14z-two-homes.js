// ---------- Banana Creek 2: every home looks like the people in it, and each has one thing that you can do nowhere else. The words are in 03y-two-homelines.js ----------
// In a plan: say = what you read when you look at it, go = what it does when you use it, lab = the word on the button
const sayAt = k => ({ say: HOMESAY[k] });
Object.assign(PLANS, {
  // Elder Henry likes order. Wick is afraid of the dark
  home1: { s: [17, 12], a: '8a5230', b: 'd8942a', wall: ['dado', 'f0e4c4', '5a7a5a'], floor: ['plank', 'b8743c'], go(f, r) {
    f('cot', 1, 5, { b: 'f0b040', ...sayAt('wickbed') }); for (const [x, y] of [[3, 5], [1, 7], [3, 8]]) f('lantern', x, y, sayAt('wicklamp')); f('candelabra', 4, 4, sayAt('wicklamp')); f('fairylights', 1, 3); f('window', 5, 3);
    f('bigpaint', 8, 3, { go: 'wall1', lab: 'Look' }); f('hearth', 8, 4 + 1, { hide: 1 }); f('console', 8, 4, { go: 'wall1', lab: 'Look' }); f('gclock', 12, 4, sayAt('henryclock')); f('bookcase', 13, 4, sayAt('oldpapers')); f('cot', 14, 5, { b: '3a5a7a', ...sayAt('henrybed') });
    f('desk', 13, 8, sayAt('oldpapers')); f('wingchair', 15, 8, { b: '5a7a5a' }); f('roundtable', 7, 7); f('stool', 6, 7); f('stool', 9, 7); f('arclamp', 1, 10, sayAt('wicklamp')); f('stove', 5, 10, { hide: 1 }); f('rug', 7, 9, { b: '5a7a5a' }); f('planter', 15, 10); f('shoerack', 10, 10, sayAt('step')); f('mat', 8, 10); r.at(5, 7); r.at(10, 8); } },
  // Ada and Old Cog: half workshop, half laboratory
  home2: { s: [17, 12], a: '7a5a3a', b: '3a7a9a', wall: ['metal', 'b8a888', '6a5a4a'], floor: ['plank', 'a87444'], go(f, r) {
    f('engine', 1, 4, { go: 'nearly', lab: 'Put something in' }); f('toolrack', 5, 3); f('barrel', 4, 4, { v: 1 }); f('chalk', 8, 3, sayAt('adachalk')); f('ladder', 11, 3, sayAt('attic')); f('window', 13, 3, { v: 1 }); f('lab', 12, 4 + 1, sayAt('adalab')); f('telescope', 15, 5);
    f('workbench', 1, 7); f('tyres', 4, 7); f('crates', 1, 10); f('cot', 3, 10, { b: '8a6a3a', ...sayAt('cogbed') }); f('roundtable', 8, 7, { b: '3a7a9a' }); f('stool', 7, 7); f('stool', 10, 7); f('globe', 15, 8); f('trainset', 11, 10); f('bookcase', 15, 10); f('patchrug', 6, 9); f('mat', 8, 10); r.at(6, 6); r.at(12, 7); } },
  // Jasmine and Lani: flowers on one side, jars on the other
  home3: { s: [15, 12], a: 'a86a5a', b: 'e86a9a', wall: ['stripe', 'fce4ec', 'f4b8cc'], floor: ['plank', 'd09a6a'], go(f, r) {
    f('flowerbox', 1, 4, sayAt('petals')); f('hangfern', 3, 3); f('window', 4, 3, { v: 1 }); f('canopy', 1, 8, { b: 'e86a9a', ...sayAt('pinkbed') }); f('orchid', 4, 8); f('vanity', 1, 10, { hide: 1 }); f('flowerbox', 1, 10, sayAt('petals')); f('bigvase', 3, 10, { b: 'e86a9a' });
    f('china', 7, 4, { b: '4a9aa8', go: 'jars', lab: 'Open a jar' }); f('china', 9, 4, { b: '4a9aa8', go: 'jars', lab: 'Open a jar' }); f('guitar', 11, 3); f('gramophone', 13, 4, sayAt('gramo')); f('cot', 12, 7, { b: '4a9aa8', ...sayAt('lanibed') }); f('coffee', 6, 7); f('beanbag', 5, 7, { b: 'f0b0c8' }); f('beanbag', 8, 7, { b: '8ac8d0' }); f('roundrug', 9, 9, { b: 'e86a9a' }); f('stove', 12, 10); f('mat', 7, 10); r.at(5, 9); r.at(9, 7); } },
  // Hana, Kai, and Teo on Fridays
  home4: { s: [17, 12], a: '9a6a3a', b: '2f9ab0', wall: ['bamboo', 'f0d890', '3ab0b8'], floor: ['plank', 'd8b078'], go(f, r) {
    f('case', 1, 4, { go: 'flying', lab: 'Hana\'s book', ic: ['blue_morpho'] }); f('case', 2, 4, { go: 'flying', lab: 'Hana\'s book', ic: ['atlas_moth'] }); f('case', 3, 4, { go: 'flying', lab: 'Hana\'s book', ic: ['firefly'] }); f('window', 5, 3); f('desk', 1, 7, { go: 'flying', lab: 'Hana\'s book' }); f('cot', 1, 10, { b: '5a9a4a', ...sayAt('hanabed') }); f('monstera', 3, 10);
    f('hammock', 7, 5, { b: '2f9ab0', ...sayAt('hammock') }); f('surfrack', 11, 4, { b: 'f07a4a', ...sayAt('board') }); f('surfrack', 12, 4, { b: '2f9ab0', ...sayAt('board') }); f('stove', 14, 4, sayAt('noplates')); f('dining', 6, 8, { cloth: 1, b: '2f9ab0', ic: ['coconut'] }); f('seat', 5, 8); f('seat', 8, 8); f('trunk', 13, 8, sayAt('teotrunk')); f('petbed', 15, 8, { b: 'f4ead0', ...sayAt('goosebed') }); f('futon', 14, 10, { b: 'd8584a' }); f('starrug', 10, 9, { b: 'f0c060' }); f('mat', 8, 10); r.at(4, 7); r.at(9, 7); r.at(12, 9); } },
  // Gus. The rest of the house belongs to eleven cats
  home5: { s: [15, 11], a: '7a5a4a', b: '6a7a5a', wall: ['paper', 'e0d4b8', '8a7a5a'], floor: ['plank', '9a6a44'], go(f, r) {
    f('stove', 1, 4); f('hatpegs', 3, 3, sayAt('guscap')); f('window', 6, 3); f('oldmap', 9, 3); f('fridge', 3, 4, { b: 'e0d8c0' }); f('bookcase', 12, 4); f('wallshelf', 11, 3, { hide: 1 }); f('case', 13, 4, { ic: ['red_snapper'], ...sayAt('fish') }); f('sofa', 6, 6, { b: '8a6a5a', ...sayAt('guspost') }); f('wingchair', 4, 7, { b: '4a5a4a', ...sayAt('guschair') }); f('wingchair', 10, 7, { b: 'b8603a', ...sayAt('catchair') });
    f('cot', 1, 9, { b: '5a6a7a' }); f('petbed', 5, 9, { b: 'c8603a' }); f('petbed', 11, 9, { b: '4a7a8a' }); f('basket', 13, 9); f('bigrug', 5, 9, { b: '8a4a3a', hide: 1 }); f('mat', 7, 9); r.at(4, 8); r.at(9, 8); } },
  // Benny, Old Arthur, and Minister
  home6: { s: [19, 12], a: '8a5a30', b: 'b8482a', wall: ['log', 'b07a44', '6a4020'], floor: ['plank', 'b07c48'], go(f, r) {
    f('sacks', 1, 4); f('sacks', 2, 4); f('barrel', 3, 4); f('window', 4, 3); f('hearth', 7, 4); f('paddles', 11, 3, { hide: 1 }); f('trophy', 6, 3); f('dining', 2, 7, { cloth: 1, b: 'b8482a', ic: ['sweet_corn', 'egg'], go: 'porridge', lab: 'Breakfast' }); f('seat', 1, 7); f('seat', 4, 7); f('sacks', 1, 9, sayAt('bennybed')); f('sacks', 2, 9, sayAt('bennybed')); f('sacks', 1, 10, sayAt('bennybed')); f('crates', 3, 10);
    f('stove', 11, 4); f('window', 14, 3, { v: 1 }); f('umbrellas', 17, 4, sayAt('broom')); f('futon', 16, 7, { b: '6a7a8a', ...sayAt('arthurbed') }); f('lowtable', 13, 7); f('zabuton', 12, 7); f('bonsai', 15, 10, sayAt('bonsai')); f('runner', 12, 9, { b: '6a7a8a', say: SWEPTSAY }); f('gclock', 17, 10); f('mat', 9, 10); r.at(5, 9); r.at(12, 8); r.at(14, 9); } },
  // Elder Marlin. The sea comes in through the floor, and he is pleased about it
  home7: { s: [15, 12], a: '6a7a6a', b: '3a7a8a', wall: ['plank', 'a8bcb0', '4a6a6a'], floor: ['plank', '9a8864'], go(f, r) {
    f('paddles', 1, 3, sayAt('oars')); f('window', 4, 3); f('oldmap', 7, 3, sayAt('tidemap')); f('net', 11, 3); f('goods', 1, 4, { ic: ['conch_shell', 'cowrie_shell', 'oyster'], ...sayAt('shells') }); f('stove', 4, 4); f('hammock', 9, 4 + 1, { b: '3a7a8a', ...sayAt('marlinbed') }); f('pole', 13, 6, { go: 'notches', lab: 'Look' }); f('pole', 6, 5, { go: 'notches', lab: 'Look' }); f('barrel', 1, 7); f('lowtable', 1, 10); f('zabuton', 3, 10); f('lantern', 13, 10); f('mat', 7, 10); r.at(4, 7); r.at(3, 9); } },
});
const HOLE7 = [7, 6, 4, 2]; // where the sea is in his floor
{ const plain = getMap; getMap = id => { const had = !!MAPS[id], m = plain(id); if (had || !m || !m.room || !/^home[1-7]$/.test(m.room)) return m;
  for (const b of m.blds) if (b.k === 'fit' && b.o) { if (b.o.go) { b.act = b.o.go; b.lab = b.o.lab; delete b.look; } else if (b.o.say) b.look = b.o.say; }
  if (m.room === 'home7') { m.rect(...HOLE7, G.WATER); m.fish = 'm'; } if (m.room === 'home6') m.bld({ k: 'minister', x: 7, y: 7, w: 3, d: 1, act: 'minister', name: 'Minister', lab: 'Stroke' }); m.lights = m.lights || []; return m; }; }
// ---- Elder Henry's wall: every house as the wind left it, and as it is now
function openWall() {
  const pic = k => { const c = two(k); if (!c) return null; const s = c.hi || c, v = h('canvas', { width: s.width, height: s.height, class: 'px wallpic', 'aria-hidden': 'true' }); v.getContext('2d').drawImage(s, 0, 0); return v; }, L = Object.keys(SITES), up = L.filter(k => !ruined(k)).length;
  panel({ title: 'The wall', cls: 'shop', body: [h('p', null, up === L.length ? 'All of them stand again. There is one empty nail left. "For whatever comes next," says Elder Henry.' : 'He has a photograph of every house, the morning after the wind. When one stands again, he hangs a new one next to it.'), h('p', null, h('b', null, `${up} of ${L.length} stand again.`)), h('div', { class: 'wallgrid' }, L.map(k => h('figure', { class: ruined(k) ? 'wait' : '' }, h('div', null, pic('b/' + k + '!0'), ruined(k) ? null : pic('b/' + k)), h('figcaption', null, SITES[k].name))))], foot: btn('Close', () => closeUI(), 'main') });
}
// ---- the machine that nearly works: one thing a day in, another thing of about the same worth out
const NEARLYCATS = new Set(['crop', 'fruit', 'forage', 'fish', 'material', 'gem', 'ore', 'bar', 'bug', 'flower', 'artisan', 'animal', 'spice', 'veg', 'grain', 'drop']), nearlyOK = it => !!it && inTwo(it.id) && !it.noSell && it.p >= 8 && it.p <= 1500 && !it.legend && !(FISH[it.id] && FISH[it.id].legend) && !it.place && !it.req && NEARLYCATS.has(it.cat);
function nearlyOut(id) { const p = ITEMS[id].p, all = Object.keys(ITEMS).filter(i => i !== id && nearlyOK(ITEMS[i])); for (const r of [.25, .5, 1]) { const L = all.filter(i => Math.abs(ITEMS[i].p - p) <= p * r + 4); if (L.length > 4) return pick(L); } return 'stone'; }
function openNearly() {
  const used = S.two.nearly === S.days, L = S.inv.map((s, i) => [s, i]).filter(([s]) => s && nearlyOK(ITEMS[s.id]));
  const feed = i => { const s = S.inv[i]; if (!s || S.two.nearly === S.days) return; const out = nearlyOut(s.id), was = ITEMS[s.id].n; S.two.nearly = S.days; if (--s.n < 1) S.inv[i] = null; closeUI(1); sfx('mon_golem' in SOUND ? 'mon_golem' : 'craft'); scene({ who: 'tukang', title: 'It nearly works', text: `${pick(NEARLYSAY)}\n${was} went in. ${ITEMS[out].n} came out.\n${pick(NEARLYADA)}`, got: [ITEMS[out].n] }); give(out, 1, s.q || 0); S.stats.nearly = (S.stats.nearly || 0) + 1; hudDirty = 1; };
  panel({ title: 'The machine that nearly works', cls: 'shop', body: [h('p', null, 'One thing goes in, once a day. Another thing comes out that is worth about the same. Nobody knows which.'), used ? h('p', { class: 'mut' }, 'It is still hot from today. Tomorrow.') : L.length ? h('div', { class: 'slots' }, L.map(([s, i]) => { const b = slotBtn(s, { k: 'nr' + i }); b.onclick = () => feed(i); return b; })) : empty('You have nothing with you that it likes. It eats crops, fish, stones, flowers and bugs.')], foot: btn('Close', () => closeUI(), 'main') });
}
// ---- Lani's jars: the music of every place where you have been
const LANIJARS = [['village', () => 1], ['beach', () => S.seen.beach], ['jungle', () => S.seen.jungle], ['mountain', () => S.seen.mountain], ['mangrove', () => S.seen.mangrove], ['caves', () => (S.deep || {}).caves > 0], ['night', () => 1], ['bloom', () => 1], ['sun', () => S.days > 28], ['monsoon', () => S.days > 5], ['harvest', () => S.days > 56], ['festival', () => S.days > 14], ['rainsong', () => S.days > 25]]; let jarOn = '';
function openJars() {
  const open_ = LANIJARS.filter(([k, ok]) => SONGS[k] && ok()), shut = LANIJARS.length - open_.length, play = k => { jarOn = jarOn === k ? '' : k; setTune(jarOn); again(); }, home = k => { S.homeSong = S.homeSong === k ? '' : k; sfx('ui'); toast(S.homeSong ? `${SONGS[k].n} plays in your house now.` : 'Your house is quiet again.', 'music_box' in ITEMS ? 'music_box' : null); again(); };
  const again = () => openJars(); panel({ title: 'Sounds in jars', cls: 'shop', keep: 1, body: [h('p', null, 'You open the lid, and the place where she caught it is in the room. Take one home, and it plays in your house.'), h('div', { class: 'stock' }, open_.map(([k]) => h('article', null, h('div', null, h('b', null, SONGS[k].n), h('p', null, JARLINES[k])), h('div', { class: 'buy' }, btn(jarOn === k ? 'Close the lid' : 'Listen', () => play(k), jarOn === k ? 'main' : ''), btn(S.homeSong === k ? 'Bring it back' : 'Take it home', () => home(k)))))), shut ? h('p', { class: 'mut' }, `${shut} more jar${shut > 1 ? 's have' : ' has'} no label yet. Go somewhere, and she writes it.`) : null], foot: btn('Close', () => closeUI(), 'main') });
}
{ const plain = enterMap; enterMap = function (...a) { if (jarOn) { jarOn = ''; setTune(''); } return plain.apply(this, a); }; }
// ---- Hana's book: what flies today, where, and what you have not met yet
function openFlying() {
  const sc = SCODE[S.season], L = Object.values(BUGS).filter(b => inTwo(b.id) && b.seas.includes(sc) && MAPDEFS[b.map]).sort((a, b) => !!S.found[a.id] - !!S.found[b.id] || a.map.localeCompare(b.map)), n = L.filter(b => S.found[b.id]).length;
  panel({ title: `What flies in ${SEASONS[S.season].toLowerCase()}`, cls: 'shop', body: [h('p', null, FLYSAY), h('p', null, h('b', null, `You have met ${n} of ${L.length}.`)), h('div', { class: 'stock' }, L.map(b => h('article', null, ico(b.id, 32), h('div', null, h('b', null, ITEMS[b.id].n), h('p', null, `${cap(placeName(b.map))}, ${b.time === 'n' ? 'after dark' : b.time === 'd' ? 'by day' : 'day and night'}.`)), h('div', { class: 'buy' }, h('span', { class: S.found[b.id] ? 'mut' : '' }, S.found[b.id] ? 'Met' : 'Not yet')))))], foot: btn('Close', () => closeUI(), 'main') });
}
// ---- eleven cats
const CATSPOTS = [[6.35, 6.45, 'catsit', 12], [7.6, 6.5, 'catnap', 12], [10, 7.45, 'catsit', 12], [5, 8.9, 'catnap', 0], [11, 8.9, 'catnap', 0], [2.6, 7.2, 'catsit', 0], [8.6, 8.2, 'cat', 0], [12.4, 6.2, 'catsit', 0], [1.6, 7.7, 'catnap', 0], [9.4, 4.9, 'cat', 0], [12.6, 8.1, 'cat', 0]], catDay = () => S.two.cats && S.two.cats.d === S.days ? S.two.cats : (S.two.cats = { d: S.days, L: [] });
const catNear = () => { let b = null; CATSPOTS.forEach(([x, y], i) => { const d = dist(x * T + 8, y * T, P.x, P.y - 2); if (d < 26 && !catDay().L.includes(i) && (!b || d < b[0])) b = [d, i]; }); return b; };
function strokeCat(i) {
  const q = catDay(); q.L.push(i); sfx('mon_cat' in SOUND ? 'mon_cat' : 'heart'); const [x, y] = CATSPOTS[i]; fx.burst(x * T + 8, y * T - 12, '#f08aa0', 5); toast(`${CATNAMES[i]} ${CATSTROKE[(i + S.days) % CATSTROKE.length]}`); if (q.L.length < 11) return;
  const id = pick(['sardine', 'anchovy', 'old_coin', 'worm_bait', 'prawn', 'river_quartz', 'wool_bundle', 'feather', 'amber_drop'].filter(inTwo)); later(() => { give(id, 1); befriend('kasim', 25); sfx('win'); scene({ who: 'kasim', title: 'Eleven cats', text: `${CATALL}\n${npcs.some(n => n.id === 'kasim') ? GUSSEES : ''}`.trim(), got: [ITEMS[id].n] }); });
}
festDraw.push((put, g) => { if (!MAP || MAP.room !== 'home5') return; CATSPOTS.forEach(([x, y, pose, up], i) => { const X = x * T + 8, Y = y * T; put(Y + (up || 0) + 3, () => { const c = catPic(i, catStand(i, clock), pose); if (!c) return; if (!up) shadow(X, Y, 9); g.save(); g.translate(half(X - camX), half(Y - camY)); if (i & 1) g.scale(-1, 1); g.drawImage(c, -c.ax, -c.ay); g.restore(); }); }); });
{ const plain = interactInfo; interactInfo = (...a) => { if (MAP && MAP.room === 'home5' && !uiOpen && !fishing) { const c = catNear(); if (c) return { label: 'Stroke', p: 1, fn: () => strokeCat(c[1]) }; } return plain(...a); }; }
// ---- Minister, who is allowed inside
festDraw.push((put, g) => { if (!MAP || MAP.room !== 'home6') return; const X = 8.5 * T + 4, Y = 7 * T + 13, c = beastPic('buff', { vx: 0, vy: 0, sd: 3 }); if (c) put(Y, () => { shadow(X, Y, 22); g.drawImage(c, half(X - (c.ax === undefined ? c.width / 2 : c.ax) - camX), half(Y - (c.ay === undefined ? c.height : c.ay) - camY)); }); });
{ const plain = houseSprite; const none = mk(1, 1); houseSprite = o => o && o.k === 'minister' ? none : plain(o); }
function strokeMinister() { sfx('mon_cow' in SOUND ? 'mon_cow' : 'heart'); toast(pick(MINISTERSAY)); if (S.two.minis === S.days) return; S.two.minis = S.days; befriend('budi', 15); fx.burst(8.5 * T, 6 * T, '#f08aa0', 6); }
function eatPorridge() {
  if (S.time >= 600) { toast('Breakfast is over at ten. The bowls are already clean. That was Old Arthur.', 'sweet_corn'); return; } if (S.two.porr === S.days) { toast('One bowl each. Minister is counting.', 'sweet_corn'); return; }
  S.two.porr = S.days; S.energy = maxEN(); S.buffs = S.buffs.filter(b => b.k !== 'spd'); S.buffs.push({ k: 'spd', v: 8, t: 480, id: 'sweet_corn' }); hudDirty = 1; sfx('eat'); befriend('budi', 10); scene({ who: 'budi', title: 'Breakfast', text: `${PORRIDGE[S.days % PORRIDGE.length]}\nFull energy, and your legs are quick for eight hours.` });
}
// ---- Elder Marlin's posts, and the hole in the floor
let holeSaid = 0;
TWOTICKS.push(() => { if (MAP && MAP.room === 'home7' && holeSaid !== S.days && dist(P.x, P.y, 9 * T, 8 * T) < 34) { holeSaid = S.days; toast(HOLESAY, 'oyster'); } return false; });
{ const plain = castRod; castRod = (tool, pull) => { const r = plain(tool, pull); if (fishing && fishing.st === 'wait' && MAP.room === 'home7') fishing.t *= .7; return r; }; }
{ const plain = buildingAct; buildingAct = a => {
  if (a === 'wall1') return openWall(); if (a === 'nearly') return openNearly(); if (a === 'jars') return openJars(); if (a === 'flying') return openFlying(); if (a === 'minister') return strokeMinister(); if (a === 'porridge') return eatPorridge();
  if (a === 'notches') return scene({ title: 'The posts of the house', text: NOTCHSAY.join('\n') }); return plain(a); }; }
