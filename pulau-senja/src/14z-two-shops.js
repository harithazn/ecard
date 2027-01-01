// ---------- Banana Creek 2: the shops. Each one sells what no other shop has, and does one thing besides selling. The words are in 03y-two-shoplines.js ----------
for (const k of ['noodle', 'sushi', 'teahouse', 'floatshop', 'lodge', 'market', 'jewel', 'perfume', 'library', 'lab', 'cshop', 'eshop', 'camp', 'nightseeds']) delete SHOPS[k];
for (const c of Object.values(CROPS)) if (c.kind === 'L' && c.src === 's') c.src = 'f'; // flowers come from Jasmine
for (const it of Object.values(ITEMS)) { if (it.cat === 'weapon' && /^Adventurers/.test(it.src || '')) it.src = 'Mei Lin\'s forge'; if (it.cat === 'boots') it.src = 'Talia\'s weaving house and dungeon chests'; if (it.d) it.d = it.d.replace(/Greenveil Jungle/g, 'Greenveil Forest'); if (it.src) it.src = it.src.replace(/Greenveil Jungle/g, 'Greenveil Forest'); }
const BAKES = /cake|tart|pie$|pavlova|brittle|candy|jelly|custard|bahulu|floss|bread|fritters|toast|sweets|pudding|loaf|roti/, DRINKISH = /tea$|coffee|soda|cooler|chocolate$|coconut_water/, dishOK = i => inTwo(i) && ITEMS[i].p < 900 && !['morning_loaf', 'halloween_sweets', 'feast_of_banana_creek', 'cloud_floss'].includes(i);
const RAVITEACH = tutored.filter(d => inTwo(d.id) && !BAKES.test(d.id)), BONNIETEACH = tutored.filter(d => inTwo(d.id) && BAKES.test(d.id)), teach2 = L => L.filter(d => !S.recipes.includes(d.id)).sort((a, b) => a.cost - b.cost).slice(0, 4).map(d => ({ id: d.id, g: recipeFee(d.id), recipe: 1 }));
tutorOf = id => RAVITEACH.some(d => d.id === id) ? 'cafe' : BONNIETEACH.some(d => d.id === id) ? 'bakery' : null;
// What food costs in the village. To take away: a bit more than it sells for with every skill there is, so nobody gets rich by carrying it to the crate. At Ravi's counter: what it is worth, once a day.
const round5 = n => Math.max(5, Math.round(n / 5) * 5), mealPrice = id => round5(ITEMS[id].p * 1.6), platePrice = id => round5(ITEMS[id].p), meals = ids => ids.map(id => ({ id, g: mealPrice(id) })), CHEAPMEAL = 300;
const cheapFirst = (salt, n, L) => { const a = rollDay(salt + 'c', 1, L.filter(i => ITEMS[i].p < CHEAPMEAL)); return [...a, ...rollDay(salt, n - a.length, L.filter(i => !a.includes(i)))]; }; // every day there is something for a thin purse
const raviToday = () => [...cheapFirst('cafe', 4, Object.keys(DISHES).filter(i => dishOK(i) && !BAKES.test(i) && !DRINKISH.test(i))), ...rollDay('cafe2', 2, Object.keys(DISHES).filter(i => dishOK(i) && DRINKISH.test(i)))];
const deepNow = () => Math.max(1, S.deep.caves || 1), weaponsNow = () => Object.values(ITEMS).filter(i => i.cat === 'weapon' && i.src === 'Mei Lin\'s forge' && i.tier <= 1 + deepNow() / 12).map(i => i.id);
Object.assign(SHOPS, {
  cafe: ['ravi', 'Ravi\'s Kitchen', () => [['Today', meals(raviToday())], ['Recipes', teach2(RAVITEACH)]]],
  bakery: ['rosnah', 'Bonnie\'s Cakes', () => [['Today', meals(cheapFirst('bakery', 5, Object.keys(DISHES).filter(i => dishOK(i) && BAKES.test(i))))], ['Recipes', teach2(BONNIETEACH)]]],
  clinic: ['anjali', 'Clinic', () => [['Medicine', goods(['jamu_tonic', 'royal_jamu', 'ginger_tea'])]]],
  dewi: ['dewi', 'Talia\'s Weaving House', () => [['Hats', goods(Object.values(ITEMS).filter(i => i.cat === 'hat' && i.src.startsWith('Talia')).map(i => i.id), 1).sort((a, b) => a.g - b.g)], ['Boots', goods(['trail_boots', 'reef_shoes', 'miners_boots'].filter((b, i) => deepNow() >= i * 12), 1)], ['Cloth', goods(['cotton', 'thread_spool', 'wool_bundle'])]]],
  ore: ['mei', 'Mei Lin\'s shelves', () => [['Ore', goods(['coal', 'copper_ore', 'iron_ore', 'tin_ore'].filter((x, i) => i !== 2 || deepNow() >= 15)).map(q => ({ ...q, g: Math.round(q.g * 1.6) }))], ['Weapons', goods(weaponsNow(), 1)], ['For the caves', goods(['bamboo_torch', 'palm_bomb'])]]],
  flowers: ['melur', 'Jasmine\'s flowers', () => [['Seeds', goods(seedsOf('f'))], ['Cut this morning', goods(rollDay('melur', 3, Object.values(CROPS).filter(c => c.kind === 'L' && c.src === 'f').map(c => c.id)), 3)]]],
  bench: ['tukang', 'Old Cog\'s bench', () => [['It nearly works', cogDeal()], ['Parts', goods(['gear', 'copper_wire', 'circuit', 'glass_sand', 'storm_cell'])]]],
  teo: ['teo', 'Teo\'s cart', () => [['Today only', [...shelf('teo', 2), ...curios('teo', 6, ['artifact', 'gem', 'material', 'artisan', 'drop'], 9000)]]]],
});
SHOPHOURS.push('flowers', 'bench'); for (const k in TENTGOODS) if (!SHOPS[k]) delete TENTGOODS[k];
for (const k of ['cafe', 'bakery', 'dewi', 'clinic']) { const plain = SHOPS[k][2]; SHOPS[k][2] = () => { const L = plain(); return ruined(k) ? L.map(([n, g]) => [n, TENTGOODS[k].includes(n) ? g : g.filter(q => TENTGOODS[k].includes(q.id))]).filter(s => s[1].length) : L; }; }
// ---- Old Cog: one machine a week for half of what is in it
const hashInt = (a, n) => Math.floor(mulberry(strSeed('cog' + a))() * n);
function cogDeal() { if (S.two.cog === Math.floor(S.days / 7)) return []; const L = Object.keys(CRAFTS).filter(i => inTwo(i) && MACHINES[i] && CRAFTS[i].mats.length); const id = L[hashInt(Math.floor(S.days / 7), L.length)]; if (!id) return []; const g = Math.round(CRAFTS[id].mats.reduce((a, [i, n]) => a + (ITEMS[i] ? buyPrice(i) : 20) * n, 0) * .5 / 10) * 10; return [{ id, g: Math.max(120, g), lim: 1, cog: 1 }]; }
// ---- what stands at the bottom of each window
const footSay = t => h('span', { class: 'mut' }, t), noTent = (k, L) => ruined(k) ? [null] : L;
const SHOPFOOT = {
  cafe: () => noTent('cafe', [footSay('Works twice as long'), btn('Eat here', () => openCounter(), 'main', S.two.ate === S.days)]),
  bakery: () => noTent('bakery', [btn('A cake for somebody', () => openCake(), 'main')]),
  clinic: () => [btn('Swap plants', () => openSwap(), 'main')],
  flowers: () => [btn('Ask Jasmine', () => askJasmine(), 'main', S.two.petal === S.days), btn('Garland, 5 flowers', () => threadGarland(), '', flowersIn() < 5)],
  bench: () => [],
  teo: () => [btn('Under the cloth', () => openCloth(), 'main')],
};
// ---- Ravi: eat it at the counter. It works twice as long, and he watches
function openCounter() {
  const eatNow = id => { if (S.two.ate === S.days || !pay(platePrice(id))) return; S.two.ate = S.days; const had = S.buffs.map(b => b.k); S.inv.push({ id, n: 1, q: 1 }); const at = S.inv.length - 1; eat(at); S.inv.splice(at, 1); for (const b of S.buffs) if (b.id === id) b.t *= 2; S.time += 20; befriend('ravi', 15); S.stats.counter = (S.stats.counter || 0) + 1; closeUI(1); scene({ who: 'ravi', title: 'At the counter', text: `${pick(RAVISEES)}\n${ITEMS[id].n}. ${ITEMS[id].d}` }); hudDirty = 1; };
  panel({ title: 'At the counter', cls: 'shop', head: h('span', { class: 'purse' }, coin(S.gold)), body: h('div', { class: 'stock' }, raviToday().filter(i => ITEMS[i].e).map(id => h('article', null, ico(id, 40), h('div', null, h('b', null, ITEMS[id].n), facts(foodFacts(ITEMS[id], 1))), h('div', { class: 'buy' }, coin(platePrice(id)), btn('Eat', () => eatNow(id), 'main', S.gold < platePrice(id) && !S.cheat.free))))), foot: btn('Back', () => openShop('cafe', 0, 1)) });
}
// ---- Bonnie: a cake with a name on it
const CAKEFEE = 400, bdayIn = id => ((NPCS[id].b[0] * DAYS + NPCS[id].b[1] - (S.season * DAYS + S.day)) % (4 * DAYS) + 4 * DAYS) % (4 * DAYS);
function openCake() {
  const c = S.two.cake, wk = Math.floor(S.days / 7), busy = c && (!c.done || c.wk === wk), L = Object.keys(NPCS).filter(id => S.npc[id] && S.npc[id].met && CAKEFOR[id]).sort((a, b) => bdayIn(a) - bdayIn(b));
  const order = id => { if (busy || !pay(CAKEFEE)) return; S.two.cake = { id, d: S.days, wk }; sfx('buy'); befriend('rosnah', 10); closeUI(1); scene({ who: 'rosnah', title: `A cake for ${id === 'rosnah' ? 'Bonnie' : NPCS[id].n}`, text: `She writes the name down and looks at the ceiling for a moment. She already knows what will be on top.\n${CAKEFOR[id][0]}` }); };
  panel({ title: 'A cake for somebody', cls: 'shop', head: h('span', { class: 'purse' }, coin(S.gold)), body: [busy ? h('p', null, CAKESAY.busy) : null, L.length ? h('div', { class: 'stock' }, L.map(id => { const d = bdayIn(id); return h('article', null, h('div', null, h('b', null, NPCS[id].n), facts([fact('cake', d === 0 ? 'Today' : d === 1 ? 'Tomorrow' : d < 15 ? inDaysN(d) : `${SEASONS[NPCS[id].b[0]]} ${NPCS[id].b[1]}`, 'Birthday')])), h('div', { class: 'buy' }, coin(CAKEFEE), btn('Order', () => order(id), d === 1 ? 'main' : '', busy || S.gold < CAKEFEE && !S.cheat.free))); })) : empty('Meet people first.')], foot: btn('Back', () => openShop('bakery', 0, 1)) });
}
TWODAWN.push(() => { const c = S.two.cake; if (!c || c.done || c.d >= S.days) return; c.done = 1; const b = S.bdayToday === c.id || bdayIn(c.id) === 0, n = S.two.caked = S.two.caked || {}, again = n[c.id] || 0; n[c.id] = again + 1; befriend(c.id, (b ? 220 : 90) * (again ? .6 : 1), 1); S.mail.push({ t: NPCS[c.id].n, x: `${b ? CAKESAY.bday : ''}${CAKEFOR[c.id][1]}` }); });
// ---- Dr. Anjali: four wild plants for one bottle
const SEATHING = /shell|driftwood|starfish|coral|cowrie|resin|rattan|vine/, wildCount = () => S.inv.reduce((a, s) => a + (s && FORAGE[s.id] && !SEATHING.test(s.id) ? s.n : 0), 0);
function openSwap(keep) {
  const n = wildCount(), swap = id => { if (wildCount() < 4) return; if (!hasRoom({ id })) { toast('Your bag is full.'); return; } for (let k = 0; k < 4; k++) { const s = S.inv.filter(s => s && FORAGE[s.id] && !SEATHING.test(s.id)).sort((a, b) => ITEMS[a.id].p - ITEMS[b.id].p)[0]; if (--s.n < 1) S.inv[S.inv.indexOf(s)] = null; } give(id, 1); befriend('anjali', 8); sfx('harvest'); hudDirty = 1; openSwap(1); };
  panel({ title: 'Swap wild plants', cls: 'shop', keep, body: [h('p', null, `Wild plants: ${n}`), h('div', { class: 'stock' }, ['jamu_tonic', 'royal_jamu'].filter(i => i !== 'royal_jamu' || hearts('anjali') >= 4).map(id => h('article', null, ico(id, 40), h('div', null, h('b', null, ITEMS[id].n), shopLine(ITEMS[id])), h('div', { class: 'buy' }, footSay('4 plants'), btn('Swap', () => swap(id), 'main', n < 4)))))], foot: btn('Back', () => openShop('clinic', 0, 1)) });
}
// ---- Jasmine: one flower, and she tells you what somebody loves
function askJasmine() {
  const s = S.inv.filter(s => s && ITEMS[s.id].cat === 'flower').sort((a, b) => ITEMS[a.id].p - ITEMS[b.id].p)[0]; if (S.two.petal === S.days) return; closeUI(1); if (!s) { scene({ who: 'melur', title: 'Jasmine', text: JASMINEASK }); return; }
  const L = []; for (const id in NPCS) if (S.npc[id] && S.npc[id].met && id !== 'melur') for (const i of NPCS[id].love) if (inTwo(i) && ((S.npc[id].kn || {})[i] !== 2)) L.push([id, i]); if (!L.length) { scene({ who: 'melur', title: 'Jasmine', text: 'She thinks about it. "No," she says. "You know everything that I know. Now you are a florist."' }); return; }
  const near = L.filter(q => bdayIn(q[0]) < 15), [id, i] = pick(near.length ? near : L), fl = ITEMS[s.id].n.toLowerCase(); takeFrom(S.inv, s.id, 1); S.two.petal = S.days; const q = S.npc[id]; q.kn = q.kn || {}; q.kn[i] = 2; befriend('melur', 20); sfx('gift'); hudDirty = 1; closeUI(1);
  scene({ who: 'melur', title: 'Jasmine', text: `${pick(JASMINEKNOWS).replace(/#/g, fl)}\n${NPCS[id].n} loves ${ITEMS[i].n}.` });
}
// five flowers, any five, and she threads a garland. It is how you ask somebody to walk out with you, at eight hearts
item('Flower Garland', 'artisan', 260, ['garland', 'f06a8a', 'ffd75a'], 'Five flowers on one thread. Jasmine ties it twice, for luck. Whoever you give it to will know what it means.', { src: 'Jasmine threads one for five flowers', noSell: 1 });
const flowersIn = () => S.inv.reduce((a, s) => a + (s && ITEMS[s.id].cat === 'flower' ? s.n : 0), 0);
function threadGarland() {
  if (flowersIn() < 5) return; let left = 5; for (const s of S.inv.filter(s => s && ITEMS[s.id].cat === 'flower').sort((a, b) => ITEMS[a.id].p - ITEMS[b.id].p)) { const n = Math.min(left, s.n), id = s.id; if (!n) break; left -= n; takeFrom(S.inv, id, n); }
  closeUI(1); give('flower_garland', 1); sfx('gift'); hudDirty = 1; scene({ who: 'melur', title: 'Jasmine', text: pick(JASMINETHREAD) });
}
// ---- Teo: the cloth, and the goose who looks first
function clothToday() { let c = S.two.cloth; if (!c || c.d !== S.days) { const L = Object.values(ITEMS).filter(i => ['artifact', 'gem', 'artisan', 'material', 'drop', 'charm', 'treasure', 'trash', 'forage'].includes(i.cat) && !i.modded && !i.noSell && i.p >= 5 && i.p < 6000 && !['finns_drawing', 'muddy_tin_box', 'heavy_old_key', 'letters_for_bala', 'buffalo_bell', 'shell_pendant', 'old_coin'].includes(i.id)), good = chance(.46), G = L.filter(i => good ? i.p > 420 : i.p <= 300), it = pick(G.length ? G : L), right = chance(.8); c = S.two.cloth = { d: S.days, id: it.id, honk: (it.p > 420) === right ? 1 : 0 }; } return c; }
function openCloth() { const c = clothToday(); closeUI(1); if (c.got) { scene({ who: 'teo', title: 'Teo\'s cart', text: TEOCLOTH.gone }); return; }
  scene({ who: 'teo', title: 'Under the cloth', text: `${TEOCLOTH.ask}\n${c.honk ? TEOCLOTH.honk : TEOCLOTH.quiet}\n${TEOCLOTH.rule}`, opts: [{ t: 'Buy it, 600 coins', fn: () => { if (!hasRoom({ id: c.id })) { toast('Your bag is full.'); return; } if (!pay(600)) return; c.got = 1; give(c.id, 1); sfx(ITEMS[c.id].p > 420 ? 'win' : 'giftbad'); hudDirty = 1; later(() => scene({ who: 'teo', title: ITEMS[c.id].n, got: [ITEMS[c.id].n], text: `${ITEMS[c.id].d}\n${ITEMS[c.id].p > 420 ? TEOCLOTH.good : TEOCLOTH.bad}` })); } }, { t: 'Leave it there', fn: () => openShop('teo') }] }); }
// ---- Nora: the reading room. Every few finds on show, one more book
function openReading(keep) {
  const n = S.museum.length, L = Object.values(BOOKS).filter(b => inTwo(b.id)), knows = b => (S.know || {})[ITEMS[b.id].know];
  const read = b => { if (S.time > 1200) { toast('Nora is turning off the lamps. Come back earlier.'); return; } S.time += 120; readBook(ITEMS[b.id]); befriend('nurul', 15); openReading(1); };
  panel({ title: 'Reading room', cls: 'shop', keep, body: [h('div', { class: 'stock' }, L.map((b, i) => { const at = 4 + i * 6, open = n >= at; return h('article', { class: open ? '' : 'out' }, ico(b.id, 40), h('div', null, h('b', null, ITEMS[b.id].n), h('p', null, open ? brief(ITEMS[b.id]) : `${at - n} more find${at - n > 1 ? 's' : ''} on show`)), h('div', { class: 'buy' }, knows(b) ? footSay('Learned') : btn('Read, 2 hours', () => read(b), 'main', !open))); }))], foot: btn('Back', () => openMuseum()) });
}
// ---- Jasmine and Old Cog sell where they stand
{ const plain = loveButtons; loveButtons = id => { const L = [].concat(plain(id) || []), hr = S.time / 60, open = hr >= 8 && hr < 20, go = k => { closeUI(1); openShop(k); }; if (id === 'melur' && open) L.unshift(btn('See the flowers', () => go('flowers'))); if (id === 'tukang' && open) L.unshift(btn('See the bench', () => go('bench'))); return L; }; }
// ---- the glasshouse: you mend it yourself, on the spot
const GLASSNEED = [['glass_pane', 12], ['iron_bar', 6], ['wood', 60]], GLASSFEE = 5000;
{ const plain = buildingAct; buildingAct = a => { if (a !== 'greenhouse' || !S || !S.two || S.flags.greenhouse) return plain(a);
  panel({ title: 'The glasshouse', cls: 'small', body: [h('p', null, GLASSSAY[1]), need(GLASSNEED), h('p', { class: 'facts' }, coin(GLASSFEE))], foot: [btn('Mend it', () => { if (!hasAll(GLASSNEED) || !pay(GLASSFEE)) return; takeMats(GLASSNEED); S.flags.greenhouse = 1; for (const q in sprCache) if (q.startsWith('bldglass')) delete sprCache[q]; delete MAPS.farm; if (MAP.id === 'farm') MAP = getMap('farm'); closeUI(1); sfx('win'); shake = 4; scene({ title: 'The glasshouse', text: GLASSSAY[2] }); hudDirty = 1; }, 'main', !hasAll(GLASSNEED) || S.gold < GLASSFEE && !S.cheat.free), btn('Not now', () => closeUI())] }); }; }
// ---- the four hats and charms with a job of their own
{ const plain = cropQuality; cropQuality = f => { const q = plain(f); return ef('finecrop') ? Math.min(3, q + 1) : q; }; }
{ const plain = castRod; castRod = (tool, pull) => { const r = plain(tool, pull); if (fishing && fishing.st === 'wait' && ef('quickbite')) fishing.t *= .5; return r; }; }
{ const plain = knockOut; knockOut = msg => { if (S.two && MAP && MAP.dun === 'caves' && ef('homeward')) S.two.fell = MAP.floor; return plain(msg); }; }
// ---- a thing that was cut from this game never reaches the bag: the nearest thing of its kind comes in its place
const standIn = id => { if (inTwo(id) || !ITEMS[id]) return id; if (SAMEAS[id]) return SAMEAS[id]; const it = ITEMS[id], L = Object.values(ITEMS).filter(i => i.cat === it.cat && !i.noSell); return L.length ? L.reduce((a, b) => Math.abs(b.p - it.p) < Math.abs(a.p - it.p) ? b : a).id : 'stone'; };
{ const plain = give; give = (id, n, q, quiet, keep) => plain(standIn(id), n, q, quiet, keep); }
{ const plain = dropItem; dropItem = (x, y, id, n, q) => plain(x, y, standIn(id), n, q); }
{ const plain = chestLoot; chestLoot = tier => { const L = plain(tier); for (const q of L) q[0] = standIn(q[0]); return L; }; }
SHOPDEX = null;
// a quail laid a plain egg and a peafowl gave a ball of wool: neither had a reason to be here. Farms that have one keep it
{ const hide = {}; for (const k of ['quail', 'peafowl']) { Object.defineProperty(hide, k, { value: ANIMALS[k] }); delete ANIMALS[k]; } Object.setPrototypeOf(ANIMALS, hide); BUILDS.coop.d_ = 'Home for hens, ducks, rabbits and silkworms.'; }
// names and lines that still spoke about the places of the first game
for (const [k, n] of [['seat', 'Woven Stool'], ['chair', 'Kitchen Chair'], ['waukite', 'Moon Kite'], ['bartop', 'Long Bar'], ['snowglobe', 'Snow Globe']]) WARES[k].n = n;
RANGES.find(r => r[0] === 'Jungle')[0] = 'Forest';
Object.assign(WILD.hardtree, JSON.parse(JSON.stringify(WILD.hardtree).replace(/Jungle/g, 'Forest').replace(/jungle/g, 'forest')));
BOTTLES[BOTTLES.findIndex(t => /Mist Isle/.test(t))] = 'I threw this from a ship in the fog. If it reaches you, the fog has holes.';
