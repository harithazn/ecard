// ---------- Banana Creek 2: the lists above become the game. What is cut moves behind its table: a name still finds it, a list never shows it ----------
const CUT = { items: {}, tables: 0 };
{
  const G2 = {}, KEEP = new Set(), miss = [], idOf = n => slug(n.replace(';', '')), stay = (id, why) => { if (ITEMS[id]) KEEP.add(id); else miss.push(why + ' ' + id); };
  const seasonal = (it, seas, where) => { it.src = it.src.replace(/ in (any season|(?:Spring|Summer|Autumn|Winter)(?:, (?:Spring|Summer|Autumn|Winter))*)/, '') + where; };
  // crops
  const oldC = { ...CROPS };
  for (const k in CROPS) delete CROPS[k];
  for (const [n, seas, days, re, cost, sell, d] of CROP2) {
    const id = idOf(n), c = oldC[id]; if (!c) { miss.push('crop ' + id); continue; } const it = ITEMS[id], seed = ITEMS[c.seed], wonder = +cost >= 1500, src = wonder ? 'x' : 's', req = id === 'stormberry' ? 'storm' : id === 'moonfruit' ? undefined : undefined;
    const from = wonder ? 'Seeds: festival booths, the place where lost things go, and old maps' : 'Seeds: Auntie Rosie\'s store';
    CROPS[id] = { ...c, seas, days: +days, re: +re, cost: +cost, sell: ECON.crop(+sell, +days, +cost), src, req, rank: wonder ? 'Mythic' : c.rank };
    Object.assign(it, { p: CROPS[id].sell, d, src: `Grow it in ${seasonNames(seas)}. ${from}`, rank: CROPS[id].rank, e: it.cat === 'flower' ? 0 : Math.round(8 + Math.pow(+sell, .82) * .5) });
    Object.assign(seed, { p: Math.max(1, Math.round(+cost / 2.2)), src: from, d: `Plant in ${seasonNames(seas)}. Ripe in ${days} days${+re ? `, then again every ${re} days` : ''}.${req ? ' ' + REQ[req][0] : ''}` });
    stay(id, 'crop'); stay(c.seed, 'seed'); if (it.jam) stay(it.jam, 'jam'); if (it.juice) stay(it.juice, 'juice'); if (it.oil) stay(it.oil, 'essence');
  }
  // fruit trees
  const oldT = { ...TREES }; for (const k in TREES) delete TREES[k];
  for (const [n, seas, d] of TREE2) { const id = idOf(n), t = oldT[id]; if (!t) { miss.push('tree ' + id); continue; } TREES[id] = { ...t, seas, src: 's' }; Object.assign(ITEMS[id], { d, src: `Fruit tree, bears in ${seasonNames(seas)}. Saplings: Auntie Rosie's store` }); Object.assign(ITEMS[t.sapling], { src: 'Saplings: Auntie Rosie\'s store', d: `Needs clear ground around it. Bears fruit in ${seasonNames(seas)} after 20 days.` }); stay(id, 'tree'); stay(t.sapling, 'sapling'); stay(ITEMS[id].jam, 'jam'); stay(ITEMS[id].juice, 'juice'); }
  // fish. Two are new pictures, the rest get new water, new seasons and a line of their own
  const WATERS = { r: 'the creek and the forest river', o: 'the sea off Sundown Beach', m: 'the mangrove', c: 'the pools of Echo Caves', w: 'the winter sea, from the boat house' }, whenT = t => t === 'a' ? 'at any hour' : t === 'd' ? 'by day' : 'after dark';
  const oldF = { ...FISH }; for (const k in FISH) delete FISH[k];
  const fish2 = ([n, loc, seas, time, diff, price, c1, c2, body, d], legend) => { const id = idOf(n), had = ITEMS[id], p = ECON.fish(+price, loc === 'w' ? 'o' : loc), src = `Fishing: ${WATERS[loc]}, ${whenT(time)}, ${seasonNames(seas)}`; if (!had) item(n, 'fish', p, ['fish', c1, c2, body], d, {}); Object.assign(ITEMS[id], { p, d, src, e: Math.round(10 + p * .06), art: had ? had.art : ITEMS[id].art }); if (legend) ITEMS[id].legend = 1; FISH[id] = { id, loc, seas, time, diff: +diff, trap: ['crab', 'clam', 'shrimp'].includes(body) }; if (legend) FISH[id].legend = 1; stay(id, 'fish'); };
  FISH2.forEach(r => fish2(r)); LEGEND2.forEach(r => fish2(r, 1));
  fish2(['Salmon', 'w', 'H', 'a', 4, 190, 'e88a6a', '8a9ab0', 'slim', 'Swims a thousand miles to come home. Bala takes off his hat when the first ones arrive.']);
  ITEMS.drowned_king_crab.n = 'King Crab'; fish2(['Drowned King Crab', 'w', 'H', 'a', 7, 520, 'c8442a', 'f8b080', 'crab', 'As wide as your arms. It takes two people to lift the pot and one to be brave.']);
  // bugs and wild things
  const oldB = { ...BUGS }; for (const k in BUGS) delete BUGS[k]; const HOMES2 = { highland: 'mountain', padang: 'jungle', coral: 'beach', ember: 'mountain', mist: 'jungle', caves: 'mountain', bandar: 'village', stilt: 'mangrove' };
  for (const [n, seas] of BUG2) { const id = idOf(n), b = oldB[id]; if (!b) { miss.push('bug ' + id); continue; } BUGS[id] = { ...b, seas, map: HOMES2[b.map] || b.map }; const m = MAPNAMES[BUGS[id].map]; ITEMS[id].src = `Catch with a net: ${m}, ${b.time === 'n' ? 'night' : b.time === 'd' ? 'day' : 'any time'}, ${seasonNames(seas)}`; stay(id, 'bug'); }
  const oldW = { ...FORAGE }; for (const k in FORAGE) delete FORAGE[k];
  for (const [n, maps, seas, d] of WILD2) { const id = idOf(n), w = oldW[id]; if (!w) { miss.push('wild ' + id); continue; } FORAGE[id] = { ...w, maps: maps.split(','), seas }; Object.assign(ITEMS[id], { d, src: `Forage: ${maps.split(',').map(m => MAPNAMES[m]).join(', ')} in ${seasonNames(seas)}` }); stay(id, 'wild'); }
  // ---- things that are new
  const nu = (n, cat, p, art, d, ex) => { const it = item(n, cat, p, art, d, ex); KEEP.add(it.id); return it; };
  nu('Water Wood', 'material', 14, ['wood', '6a4a3a', '9a7a5a'], 'The only wood that does not rot in the sea. Boats, crab pots and boat houses are made of it. If you take a tree, plant one.', { src: 'Trees in the mangrove' });
  nu('Miracle Fruit', 'special', 1, ['round', 'f8d850', '9a7af0'], 'It hums. Eat it, and you will never be as tired again. Or hold it against something that takes time. Or against a broken house. The magic ends with spring.', { noSell: 1, src: 'The Thunder Tree, once each spring' });
  nu('Old Coin', 'treasure', 3, ['coin', 'a88a4a', '6a5a3a'], 'Nobody takes these any more. Well, nobody up here.', { src: 'The mud of the creek, in summer when the water is low' });
  nu('Burnt Loaf', 'artisan', 2, ['loaf', '3a2a20', '6a4a30'], 'Black on the outside. Somebody burned it on purpose.', { e: 5, src: 'A window sill, on some autumn evenings' });
  nu('Snowdrop', 'forage', 92, ['daisy', 'ffffff', '8ac06a'], 'It pushes up through the snow all by itself. Nobody told it to wait for spring.', { src: 'Forage: under heaps of snow, and on the far bank north of the farm, in Winter' }); FORAGE.snowdrop = { id: 'snowdrop', maps: ['snow'], seas: 'H' };
  nu('Winterberry', 'forage', 46, ['berry', 'd8323a', '4a8a4a'], 'Sour until the first frost. After that the birds will fight you for it.', { e: 16, src: `Forage: ${['farm', 'village', 'jungle', 'mountain'].map(m => MAPNAMES[m]).join(', ')} in Winter` }); FORAGE.winterberry = { id: 'winterberry', maps: ['farm', 'village', 'jungle', 'mountain'], seas: 'H' };
  nu('Nells Loaf', 'artisan', 2, ['loaf', 'c8843a', 'f8dca0'], 'Still warm. It is not for you. You know who it is for.', { noSell: 1, src: 'Nell' }).n = 'Nell\'s Loaf';
  nu('Three Day Rice', 'artisan', 120, ['jar', 'f4ecd8', '8a5a3a'], 'Tapai. Rice, sugar, a pinch of something, and three days alone in the dark. The old rule: never make it in a bad mood. It will know.', { e: 70, src: 'Ferment Barrel with Rice' });
  nu('Finns Drawing', 'treasure', 1, ['scroll', 'f8f0d8', 'e8703a'], 'You and Finn, with lanterns. Your head is very big. So is your smile.', { noSell: 1, src: 'Finn, on Halloween' }).n = 'Finn\'s Drawing';
  nu('Halloween Sweets', 'dish', 20, ['bag', 'e87a2a', '6a3a8a'], 'Half of them. He counted twice, so that it was fair.', { e: 45, src: 'Finn, on Halloween' });
  nu('Muddy Tin Box', 'treasure', 1, ['chest', '6a7a7a', '8a6a4a'], 'It rattles. The lid has a name scratched into it: DAD.', { noSell: 1, src: 'The mud of the creek' });
  nu('Heavy Old Key', 'treasure', 1, ['key', '4a4a55', '8a8a9a'], 'Cold, even in your pocket. It came with a letter that you would rather not read again.', { noSell: 1, src: 'The donkey, in autumn' });
  nu('Letters for Bala', 'treasure', 1, ['scroll', 'f0e4c8', '4a6a9a'], 'Tied with a piece of net. They are not for you, and nobody else can bring them.', { noSell: 1, src: 'The people on the rig' });
  nu('Mended Net', 'treasure', 1, ['scroll', 'c8b890', '6a8aa0'], 'Finer than any net in the shop.', { src: 'Captain Bala' }); KEEP.delete('mended_net'); delete ITEMS.mended_net;
  for (const c in KEEPS) for (const n of KEEPS[c].split(',')) { const base = n.replace(';', ''), a = slug(base), b = a + '_relic', alt = slug(base.replace(' and ', ' And ')); stay(c === 'artifact' && ITEMS[b] && ITEMS[a] && ITEMS[a].cat !== 'artifact' ? b : ITEMS[a] ? a : alt, c); }
  for (const g of Object.keys(GEMS)) if (KEEP.has(g) && ITEMS['cut_' + g]) KEEP.add('cut_' + g);
  for (const i of Object.values(ITEMS)) if (['furniture', 'fixture'].includes(i.cat)) KEEP.add(i.id);
  // ---- what things are made of now
  const parse2 = s => s.split(',').map(q => { const [a, b] = q.split('*'); return [a, +b || 1]; });
  for (const c of CHAINS) if (MERGED[c.m]) { c.way = c.m; c.m = MERGED[c.m]; }
  for (const l of CHAIN2.split(';')) { const [out, need] = l.split(':'), c = CHAINS.find(c => c.out === out); if (!c) { miss.push('chain ' + out); continue; } c.need = parse2(need); ITEMS[out].src = `${ITEMS[c.m].n}: ${c.need.map(([i, q]) => (q > 1 ? q + ' ' : '') + ingName(i)).join(', ')}`; }
  for (const l of CRAFT2.split(';')) { const [out, need] = l.split(':'); if (CRAFTS[out]) CRAFTS[out].mats = parse2(need); else miss.push('craft ' + out); }
  addChain('clay_oven', 'potato_crisps', [['potato', 2], ['cooking_oil', 1]], 2, 2); addChain('rice_mill', 'starmetal_ore', [['starfall_pumpkin', 1]], 8, 4).way = 'stone_crusher'; addChain('ferment_barrel', 'soy_sauce', [['soybean', 1]], 2, 20);
  // ---- dishes
  const oldD = { ...DISHES }; for (const k in DISHES) delete DISHES[k];
  for (const [n, ings, buff, from, d, more] of DISH2) {
    const old = oldD[n] || oldD[slug(n)], art = more && more.split(','), fresh = !old; let id;
    if (fresh) { const [shape, a, b, nm] = art; defDish([nm || n, ings, shape, a, b, buff, from]); id = slug(nm || n); }
    else { id = old.id; const was = ITEMS[id], a = was.art; delete ITEMS[id]; defDish([was.n, ings, a[0].replace('dish_', ''), a[1], a[2], buff, from]); const made = ITEMS[slug(was.n)]; if (slug(was.n) !== id) { delete ITEMS[made.id]; const q = DISHES[made.id]; delete DISHES[made.id]; made.id = q.id = id; ITEMS[id] = made; DISHES[id] = q; } if (more) ITEMS[id].n = more; }
    ITEMS[id].d = d; KEEP.add(id);
  }
  DISHES.bubur_lambuk.many = 5;
  for (const l of NAMES2.split(';')) { const [id, n] = l.split(':'); if (ITEMS[id]) ITEMS[id].n = n; else miss.push('name ' + id); }
  // ---- what the merged machines say about themselves
  for (const [id, d] of Object.entries({ clay_furnace: 'Melts 5 ore with 1 coal. It also burns wood to charcoal, casts glass, and joins two metals into a better one.', rice_mill: 'Grinds what you give it: grain and coconut, stone and shells, flowers and roots for dye.', sawmill_bench: 'Wood into planks, beams and paper. Then planks into furniture, for a fraction of the shop price.', clay_oven: 'Bread, pastry and cakes that keep. It also roasts coffee, tea and cacao.', cordial_press: 'Fruit into bottled cordial, nuts and seeds into oil, sugarcane into sugar.', ferment_barrel: 'Beans into tofu and tempeh. Beans, small fish and prawns into sauces.', apothecary_table: 'Wild plants, spices and monster drops into remedies, and flowers into essence.', tailors_table: 'Cloth, thread and dye into fine clothing. It also makes batik: cloth patterned with hot wax and dye.', basic_fertilizer: 'Much better chance of fine crops.', palm_bomb: 'Clears a circle of rock.' })) ITEMS[id].d = d;
  const learn = (id, unlock, p) => { CRAFTS[id].unlock = unlock; const [k, l] = unlock.split(':'); ITEMS[id].src = `Crafting, ${SKILLS[k]} level ${l}`; if (p) ITEMS[id].p = p; }; learn('cordial_press', 'farming:3'); learn('jamu_tonic', 'foraging:1', 60); learn('basic_fertilizer', 'farming:1', 4);
  const OLDWORDS = [[/Charcoal Kiln|Alloy Crucible|Clay Furnace/g, 'Furnace'], [/Stone Crusher|Pigment Mortar|Rice Mill/g, 'Mill'], [/Cabinet Bench|Sawmill Bench/g, 'Woodwork Bench'], [/Roaster|Clay Oven/g, 'Oven'], [/Sugar Boiler|Cordial Press/g, 'Press'], [/Bean Vat/g, 'Ferment Barrel'], [/Essence Still/g, 'Apothecary Table'], [/(Batik )?Dye Table|Tailors Table/g, 'Tailor\'s Table']];
  for (const i of Object.values(ITEMS)) for (const k of ['src', 'd']) if (i[k]) for (const [re, to] of OLDWORDS) i[k] = i[k].replace(re, to);
  // ---- and now the cut
  const proto = (T, keep) => { const P = {}; for (const k of Object.keys(T)) if (!keep(k)) { Object.defineProperty(P, k, { value: T[k], enumerable: false, writable: true, configurable: true }); delete T[k]; } Object.setPrototypeOf(T, P); return P; };
  for (const i of Object.values(ITEMS)) if (i.cat === 'tool' && i.art[3] <= 6) KEEP.add(i.id);
  for (const k of ['palm_sugar', 'coconut_cordial']) KEEP.delete(k); // no machine here makes them: sugarcane gives sugar, and coconut gives oil
  CUT.items = proto(ITEMS, k => KEEP.has(k));
  for (const [T, old] of [[CROPS, oldC], [TREES, oldT], [FISH, oldF], [BUGS, oldB], [FORAGE, oldW], [DISHES, oldD]]) { const P = {}; for (const k in old) if (!Object.hasOwn(T, k)) Object.defineProperty(P, k, { value: old[k], enumerable: false, writable: true, configurable: true }); Object.setPrototypeOf(T, P); }
  for (const T of [GEMS, ARTIFACTS, CRAFTS, MACHINES, WEAPONS, HATS, CHARMS, BOOTS, DROPS, BOOKS]) proto(T, k => Object.hasOwn(ITEMS, k));
  const ok2 = ([w]) => w[0] === '@' ? Object.keys(ITEMS).some(i => isWild(w, i)) : Object.hasOwn(ITEMS, w);
  for (let i = CHAINS.length - 1; i >= 0; i--) { const c = CHAINS[i]; if (Object.hasOwn(ITEMS, c.out) && !c.need.every(ok2)) miss.push(`chain ${c.out} needs ${c.need.filter(q => !ok2(q)).map(q => q[0])}`); if (!Object.hasOwn(ITEMS, c.out) || !Object.hasOwn(ITEMS, c.m) || !c.need.every(ok2)) CHAINS.splice(i, 1); }
  for (const m in CHAINFOR) delete CHAINFOR[m]; for (const c of CHAINS) (CHAINFOR[c.m] = CHAINFOR[c.m] || []).push(c);
  for (const c of Object.values(CRAFTS)) if (!c.mats.every(ok2)) miss.push(`craft ${c.id} needs ${c.mats.filter(q => !ok2(q)).map(q => q[0])}`);
  for (const d of Object.values(DISHES)) if (!d.ings.every(ok2)) miss.push(`dish ${d.id} needs ${d.ings.filter(q => !ok2(q)).map(q => q[0])}`);
  if (miss.length) console.error('two: ' + miss.join('; '));
}
const inTwo = id => Object.hasOwn(ITEMS, id);
// fewer machines, each with more to do: the Press also makes oil, the Mill also makes flour and coconut milk, the Crock also makes kaya, the Barrel also makes soy sauce and three day rice
{ const plain = process; process = (m, id) => {
  const H = 60, D = 1200, o = (out, mins, n = 1, use = 1) => ({ out, mins, n, use }), T = { cordial_press: { coconut: o('coconut_oil', 3 * H), sunflower: o('cooking_oil', 3 * H, 2), peanut: o('cooking_oil', 3 * H) }, rice_mill: { rice: o('milled_rice', 2 * H), milled_rice: o('rice_flour', H), coconut: o('coconut_milk', H) }, sugar_boiler: { sugarcane: o('sugar', 4 * H, 2) }, bean_vat: { soybean: o('tofu', 8 * H), tofu: o('tempeh', D) }, ferment_barrel: { rice: o('three_day_rice', 3 * D) } }[m];
  const r = T && T[id] || (m === 'preserves_crock' && isWild('@egg', id) ? o('kaya_spread', 3 * H) : plain(m, id)); return r && (r.out[0] === '?' || inTwo(r.out)) ? r : null; }; }
// a machine also does the work of the ones that went into it
{ const plain = process; process = (m, id) => { let r = plain(m, id); if (r) return r; for (const w in MERGED) if (MERGED[w] === m && (r = plain(w, id))) return { ...r, way: w }; return null; }; }
