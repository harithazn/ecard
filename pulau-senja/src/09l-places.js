// ---------- where a thing may stand. One rule for each kind, the same words in its description and in the refusal, and the basement under the house ----------
// Things that already stand somewhere else in an old save keep working there. The rule is only asked when something is set down
const BASEMENT = 'in:house:base'; WALLFIT.add('ladder'); FLATFIT.add('hatch');
const STANDS = { // zones, what the description says, what the refusal says
  fire: [['out'], 'Place it outdoors. It is too hot and smoky for a house.', 'Too much fire and smoke for indoors. Put it outside.'],
  out: [['out'], 'Place it outdoors.', 'That belongs outdoors.'],
  grow: [['out', 'glass'], 'Place it outdoors or in the greenhouse.', 'That belongs outdoors or in the greenhouse.'],
  base: [['base'], 'Place it in a basement, where it is cool and dark. The hatch in your house leads down to yours.', 'It has to rest somewhere cool and dark. Take it down the hatch in your house, to the basement.'],
  shade: [['base', 'out'], 'Place it outdoors or in a basement.', 'It likes damp. Try outdoors, or the basement.'],
  house: [['house'], 'Place it in your house.', 'That belongs in your house.'],
  home: [['house', 'base'], 'Place it in your house or basement.', 'That belongs in your house or basement.'],
  seat: [['house', 'base', 'farm'], 'Place it in your house, your basement or on your farm.', 'That belongs at home: in the house, the basement or on the farm.'],
  bench: [['house', 'base', 'glass', 'out'], 'Place it indoors or outdoors.', ''],
  torch: [['house', 'base', 'glass', 'out', 'cave'], 'Place it anywhere, even in a cave.', ''],
  camp: [['out', 'cave'], 'Place it outdoors or in a cave. Never indoors.', 'No open fires indoors. Put it outside.'],
};
const SPOTOF = { clay_furnace: 'fire', charcoal_kiln: 'fire', smokehouse: 'fire', alloy_crucible: 'fire', clay_oven: 'fire', sugar_boiler: 'fire', campfire: 'camp', bamboo_torch: 'torch', ageing_cask: 'base', ferment_barrel: 'base', cheese_churn: 'base', bean_vat: 'base', mushroom_log: 'shade',
  beehive_box: 'out', fish_trap: 'out', drying_rack: 'out', stone_crusher: 'out', sawmill_bench: 'out', recycler: 'out', stone_lantern: 'out', fence: 'out', garden_gate: 'out', garden_path: 'out', crystal_path: 'out', asphalt_road: 'out', storm_mast: 'out', cloud_jar: 'out', mini_shipping_box: 'out', twin_gate: 'out',
  scarecrow: 'grow', season_dome: 'grow', golem_farmhand: 'grow', chair: 'seat', table: 'house', cabinet: 'home' };
const spotRule = it => STANDS[SPOTOF[it.id] || (it.kind === 'sprinkler' ? 'grow' : it.cat === 'furniture' ? 'house' : 'bench')];
const zonesHere = () => MAP.dun ? ['cave'] : MAP.id === 'house' ? ['house'] : MAP.base ? ['base'] : MAP.id === 'greenhouse' ? ['glass'] : MAP.room || MAP.indoor ? [] : MAP.id === 'farm' ? ['out', 'farm'] : ['out'];
function spotNo(it, x, y) { // null when a thing may stand here
  if (MAP.dun) return spotRule(it)[0].includes('cave') ? null : 'Not in here. The cave shifts overnight.'; const Z = zonesHere(); if (!Z.length) return 'Not in somebody else\'s house.'; if (!spotRule(it)[0].some(z => Z.includes(z))) return spotRule(it)[2];
  const D = MAP.indoor && MAP.door; return D && D[0] === x && D[1] === y ? 'That would block the way out.' : null;
}
{ const plain = placeItem; placeItem = (x, y) => { const it = heldItem(), no = it && !it.fix && spotNo(it, x, y); if (no) { toast(no, it.id); sfx('no'); return; } return plain(x, y); }; }
for (const it of Object.values(ITEMS)) if (it.place) { if (!it.fix) it.d += ' ' + spotRule(it)[1]; else if (/^fx_(cart|hay)$/.test(it.id)) it.d += ' Decoration only. Place it on your farm.'; else if (it.id === 'fx_lamp') it.d += ' Place it on your farm.'; }

// ---- the same two questions for every piece in the home catalogue: where does it go, and what does it do
const WAREWORD = { Pandan: MEANS.Pandan, Kampung: MEANS.Kampung, Batik: MEANS.Batik, Wau: 'A wau is a big paper kite.' };
function wareNote(id) {
  const w = WARES[id], k = w.k, say = Object.keys(WAREWORD).filter(q => w.n.includes(q)).map(q => WAREWORD[q]);
  say.push(WALLWARE.has(k) ? 'Hangs on the back wall of your house.' : FLATWARE.has(k) ? 'Lies on the floor of your house. Other pieces can stand on it.' : TOPWARE.has(k) ? 'Stands on a table, a shelf or the floor of your house.' : 'Stands on the floor of your house.');
  const does = [LAMPWARE[k] ? 'You can light it and put it out.' : '', SEATWARE.has(k) ? 'You can sit on it.' : '', SURFACE[k] !== undefined ? 'You can stand one small thing on top.' : ''].filter(Boolean); return say.concat(does.length ? does : 'Decoration only.').join(' ');
}

// ---- the basement: under every house from the first day, and bigger with each house upgrade
function basementRoom() {
  const L = S.houseLv || 0, w = 13 + L * 2, h = 10 + L, m = new GMap(BASEMENT, w, h, G.VOID); m.rect(1, 1, w - 2, 3, G.HWALL).rect(1, 4, w - 2, h - 5, G.FLOOR); m.indoor = 1; m.base = 1; m.parent = 'farm'; m.title = 'Your Basement'; m.door = [2, 4]; m.decor = { wall: ['brick', '8a7468', '4a3c40'], floor: ['slab', '8a8078'] };
  m.blds.push({ k: 'fit', pk: 'ladder', o: {}, x: 2, y: 3, w: 1, d: 1, layer: 'wall', act: 'upstairs', lab: 'Go up' }); m.lights = []; for (let x = 5; x < w - 1; x += 5) m.lights.push([x, 3]); return m;
}
{ const plain = buildRoom; buildRoom = id => id === BASEMENT ? basementRoom() : plain(id); }
const goBelow = () => { sfx('door_heavy'); fade(() => { delete MAPS[BASEMENT]; enterMap(BASEMENT, ...getMap(BASEMENT).door, 0); }); }, goAbove = () => { sfx('door'); fade(() => { getHouse(); enterMap('house', 2, getMap('house').h - 3, 0); }); };
{ const plain = buildingAct; buildingAct = a => a === 'basement' ? goBelow() : a === 'upstairs' ? goAbove() : plain(a); }
{ const plain = enterMap; enterMap = function (id, x, y, d) { plain(id, x, y, d); if (MAP.base && solid(...tileP())) { const q = openNear(...tileP()) || MAP.door; P.x = q[0] * T + 8; P.y = q[1] * T + 12; } }; }
