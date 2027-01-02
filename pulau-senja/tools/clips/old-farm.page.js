// Runs in the page, inside the game: the farm of somebody who has played for years. Everything in it is a thing the player can really own and put there.
// The animals stay on their side of the flowers.
// oldFarm(crop): the field of fifty lies under the house, x 13 to 17, y 18 to 27
const FX = 13, FY = 18;
const oldFarm = (crop, season, d, t) => {
  closeUI(1); queue.length = 0; Object.assign(S.two, { wind: 1, dinner: 1, bala: 2, bakers: 1 }); S.seen.fetch = S.seen.ringTip = S.flags.ringTip = S.flags.fixtures = S.town.old = 1;
  S.houseLv = 4; S.season = season; S.day = d; S.days = 112 * 3 + season * 28 + d; S.time = t; S.weather = 'sun'; S.energy = maxEN(); for (const k in MAPS) delete MAPS[k];
  S.blds = [['barn', 23, 21, 3, ['cow', 'cow', 'buffalo', 'sheep', 'sheep', 'goat']], ['coop', 22, 30, 3, ['chicken', 'chicken', 'chicken', 'duck', 'duck', 'rabbit']], ['pond', 13, 37, 2, []], ['silo', 3, 14, 1, []]].map(([k, x, y, lv, an]) => ({ k, x, y, lv, an: an.map((a, i) => ({ k: a, n: a + i, h: 9, love: 900, pet: 1 })) }));
  enterMap('farm', 15, 29, 0); const O = objs(), So = soil(), put = (id, x, y, more) => setSpan(O, x, y, { t: 'p', id, ...more }), X0 = 2, X1 = 33, Y0 = 12, Y1 = 42;
  for (const L of [O, So]) for (const k in L) { const [x, y] = k.split(',').map(Number); if (x >= X0 && x <= X1 && y >= 7 && y <= Y1) delete L[k]; }
  MAP.props = (MAP.props || []).filter(p => { const go = p.tx >= X0 && p.tx <= X1 && p.ty >= Y0 && p.ty <= Y1 && p.k !== 'bin'; if (go) for (let i = 0; i < 3; i++) MAP.solidSet.delete(K(p.tx + i, p.ty)); return !go; });
  const plant = (c, x, y) => { delete O[K(x, y)]; So[K(x, y)] = { c, g: CROPS[c].days, w: 1, u: 1 }; };
  // the field, a stone path round it, a fence round that, lamps on the corners
  for (let y = FY; y < FY + 10; y++) for (let x = FX; x < FX + 5; x++) plant(crop, x, y);
  for (let x = FX - 1; x < FX + 6; x++) for (const y of [FY - 1, FY + 10]) put('garden_path', x, y, { st: 1 }); for (let y = FY; y < FY + 10; y++) for (const x of [FX - 1, FX + 5]) put('garden_path', x, y, { st: 1 });
  for (let x = FX - 2; x < FX + 7; x++) for (const y of [FY - 2, FY + 12]) put(x === FX + 2 ? 'garden_gate' : 'fence', x, y, { st: 2 }); for (let y = FY - 1; y < FY + 12; y++) for (const x of [FX - 2, FX + 6]) put('fence', x, y, { st: 2 });
  for (const [x, y] of [[FX - 2, FY - 2], [FX + 6, FY - 2], [FX - 2, FY + 12], [FX + 6, FY + 12]]) put('fx_lamp', x, y);
  put('scarecrow', FX - 1, FY - 1); put('scarecrow', FX + 5, FY - 1);
  // from the door to the gate, and on to the animals
  const way = (x, y) => put('garden_path', x, y, { st: 1 }); for (let y = 12; y < 15; y++) way(FX, y); for (let x = FX + 1; x < 29; x++) way(x, 14); way(FX + 2, 15); way(FX + 2, FY + 11); for (let y = FY + 13; y < FY + 16; y++) way(FX + 2, y);
  put('fx_crate', 10, 13); put('fx_cart', 21, 23); put('fx_hay', 21, 25); put('fx_hay', 22, 27); put('fx_hay', 28, 24);
  for (const [id, x] of [['ageing_cask', 18], ['ageing_cask', 19], ['preserves_crock', 20], ['preserves_crock', 21], ['cordial_press', 22], ['cheese_churn', 23], ['clay_oven', 24], ['loom', 25]]) put(id, x, 13, { st: 1 });
  // the orchard, bees and two long flower beds
  for (const [id, x, y] of [['mango', 8, 20], ['mandarin', 5, 22], ['lychee', 8, 25], ['starfruit', 5, 27], ['mandarin', 8, 30], ['mango', 5, 32]]) O[K(x, y)] = { t: 'ftree', id, g: 200, fr: 3 };
  for (const y of [18, 21, 24, 27]) put('beehive_box', FX - 4, y + 1); for (let y = FY - 1; y < FY + 12; y++) for (const x of [FX - 3, FX + 7]) plant(y % 6 < 3 ? 'cosmos' : 'tulip', x, y);
  put('drone_station', 21, 17, { fuel: 30, water: DRONE.tank }); put('stone_lantern', FX - 1, 13); put('stone_lantern', FX + 4, 15); put('stone_lantern', FX + 1, FY + 14); put('stone_lantern', FX + 3, FY + 14); put('bamboo_torch', 9, 14);
  for (let y = 35; y < 39; y++) for (let x = 0; x < 6; x++) { plant('cabbage', 5 + x, y); plant('rice', 20 + x, y); }
  S.found[crop] = S.found[crop] || 1; spawnAnimals(); { const plain = update; if (!window.herded) update = dt => { plain(dt); if (MAP && MAP.id === 'farm') for (const a of animals) { const left = (/cow|buffalo|goat|sheep/.test(a.d.k) ? 24 : 21.5) * 16; if (a.x < left) { a.x = left; a.vx = Math.abs(a.vx || 0); a.dir = 1; } } }; window.herded = 1; } refreshLights(); S.equip.hat = 'straw_farmer_hat'; lookN++;
};
// the flowers are thirsty again, so the drone has something to do
const thirsty = () => { const So = soil(); for (const k in So) if (/cosmos|tulip|cabbage/.test(So[k].c)) So[k].w = 0; };
