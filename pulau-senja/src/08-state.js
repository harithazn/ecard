// ---------- game state ----------
let S = null;
// what only this game remembers: how far each of its own stories is
const newTwo = () => ({ wind: 0, house: 0, won: 0, bala: 0, gus: 0, bake: 0, bakers: 0, fest: {}, cloth: {}, votes: {}, ate: {}, gave: 0, donkey: 0, cone: {}, cones: {}, dishes: {}, wish: [], box: Array(20).fill(null), snow: null }), MUSN = 120;
const DIFF = { easy: { n: 'Relaxed', hp: .7, dmg: .55, sell: 1.1, en: .7, d: 'Work tires you less, monsters are gentler, goods sell for a little more.' }, normal: { n: 'Classic', hp: 1, dmg: 1, sell: 1, en: 1, d: 'The way the village was meant to be.' }, hard: { n: 'Seasoned', hp: 1.35, dmg: 1.4, sell: .92, en: 1.2, d: 'Tougher monsters, tired arms and thinner profits. For people who plan.' } };
const memStore = {}; // fallback when the browser blocks storage for local files
const OPT = Object.assign({ zoom: 0, dayLen: 1, stick: 1, flash: 1, scenes: 1, fxFull: 1, seenHelp: 0 }, JSON.parse(lsGet('creek2_opts') || '{}'));
const saveOpts = () => lsSet('creek2_opts', JSON.stringify(OPT));
// the apps keep every save as a real file on the device; a browser keeps it in its own storage
function lsGet(k) { if (APP) { const v = APP.get(k); return v == null ? null : String(v); } try { const v = localStorage.getItem(k); return v === null ? (memStoreGet(k)) : v; } catch (e) { return memStoreGet(k); } }
function memStoreGet(k) { return memStore[k] || null; }
function lsSet(k, v) { if (APP) return !!APP.put(k, v); try { localStorage.setItem(k, v); return true; } catch (e) { memStore[k] = v; return false; } }
function lsDel(k) { if (APP) { APP.del(k); return; } try { localStorage.removeItem(k); } catch (e) { /* storage unavailable */ } delete memStore[k]; }
// the new mayor is always a boy: older saves with a dress, a tudung or a long style get the closest thing he can wear
const BOYHAIR = { bob: 'bowl', fringe: 'bowl', waves: 'curly', long: 'mullet2', flow: 'mullet2', halfup: 'topknot2', pony: 'topknot2', longpony: 'topknot2', bun: 'topknot2', lowbun: 'topknot2', buns: 'topknot2', twin: 'messy', braids: 'dreads', sidebraid: 'dreads' };
function boyLook(L) { if (!L) return L; if (BOYHAIR[L.hs]) L.hs = BOYHAIR[L.hs]; if (L.out === 'kebaya') L.out = 'batik'; L.f = 0; L.dress = 0; L.scarf = ''; L.flower = ''; return L; }
function newState(o) {
  const s = {
    v: 1, slot: o.slot, name: o.name || 'Friend', farm: o.farm || 'Granny Joy\'s Farm', look: boyLook(o.look), diff: o.diff || 'normal', day: 1, season: 0, year: 1, days: 1, time: 360, weather: 'sun', tomorrow: 'sun', gold: 500, inv: Array(24).fill(null), sel: 0, energy: 100, hp: 100, water: 40,
    map: 'farm', x: 13 * T, y: 13 * T, dir: 0, houseLv: 0, maps: {}, blds: [], npc: {}, skills: {}, prof: {}, stats: {}, found: {}, museum: [], cooked: [], crafted: [], recipes: [], shipped: {}, restore: {}, deep: { caves: 0, temple: 0, volcano: 0 }, bosses: {}, seen: { farm: 1 }, flags: {}, city: { y: 0, q: null }, favs: {}, made: {}, mkt: {}, story: 0, ship: [], mail: [],
    pearls: 0, perks: {}, buffs: [], equip: { hat: null, charm1: null, charm2: null, boots: null }, tide: { n: 0, last: '', done: 0 }, hunt: null, board: [], ach: {}, cheat: {}, cheated: 0, spouse: null, love: null, pet: o.pet || 'cat', petName: o.petName || 'Kopi', petLove: 0, petDay: 0, feed: 0, animalId: 1, playSec: 0, town: newTown(), asks: [], helped: {}, storyV: 2, two: newTwo(),
  };
  s.plan = newPlan(); for (const k in SKILLS) s.skills[k] = 0; for (const k in NPCS) s.npc[k] = { p: 0, met: 0, wk: 0, gift: 0, talk: 0, sc: 0 };
  Object.keys(DISHES).filter(d => DISHES[d].from === 'start').forEach(d => s.recipes.push(d));
  return s;
}
const objsOf = id => id === 'dun' ? MAP.objs : (S.maps[id] || (S.maps[id] = { objs: {}, soil: {} })).objs;
const underRoof = id => id === 'house' || id === 'greenhouse' || id.startsWith('in:'); // rain, wind and birds stay out of these
const objs = () => MAP.dun || MAP.room ? MAP.objs : objsOf(MAP.id), soil = () => MAP.dun || MAP.room ? MAP.soil : S.maps[MAP.id].soil;
const abs = () => S.days * 1440 + S.time;
// ---------- saving ----------
function saveGame(quiet) {
  if (!S) return false; if (dropsOf === S) stashDrops(); const c = Object.assign({}, S); if (MAP && !MAP.dun && MAP.id === S.map && typeof P !== 'undefined' && Number.isFinite(P.x)) { c.x = P.x; c.y = P.y; c.dir = P.dir; } // where you stand now, even while a window is open
  if (MAP && MAP.dun) { const h = DUN[MAP.dun].home; c.map = h[0]; c.x = h[1] * T + 8; c.y = (h[2] + 1) * T; }
  if (typeof lift !== 'undefined' && lift) [c.map, c.x, c.y, c.dir] = lift.back;
  const text = JSON.stringify(c), old = loadSlot(S.slot, 1); if (old && old.days !== c.days) { try { if (APP) APP.put('creek2_back_' + S.slot, JSON.stringify(old)); else localStorage.setItem('creek2_back_' + S.slot, JSON.stringify(old)); } catch (e) { /* no room for a second copy, the farm itself comes first */ } } // yesterday's farm, kept beside today's
  const ok = lsSet('creek2_slot_' + S.slot, text); if (!quiet) toast(ok ? 'Game saved.' : APP ? 'The save could not be written. Is the disk full?' : 'This browser blocks saving for local files. Use "Save to a file" in Options.', 'book_save'); return ok;
}
const readSave = k => { try { const s = JSON.parse(lsGet(k)); return s && s.look && Array.isArray(s.inv) && s.days > 0 && s.npc && s.maps ? s : null; } catch (e) { return null; } };
const loadSlot = (slot, only) => { const s = readSave('creek2_slot_' + slot); if (s || only) return s; const b = lsGet('creek2_slot_' + slot) && readSave('creek2_back_' + slot); if (b) b.rescued = 1; return b || null; }; // a damaged farm comes back as it was the day before
function upgradeSave(s) { delete s.rescued; if (!s.town) s.town = { ...newTown(), old: 1 }; if (!s.storyV) { s.story = storyMoved(s.story || 0); s.storyV = 2; } const d = newState({ slot: s.slot, look: s.look }); for (const k in d) if (s[k] === undefined) s[k] = d[k]; for (const k in NPCS) if (!s.npc[k]) s.npc[k] = d.npc[k]; for (const k in d.skills) if (s.skills[k] === undefined) s.skills[k] = 0; s.inv = s.inv.map(i => i && ITEMS[i.id] ? i : null); s.ship = s.ship.filter(i => ITEMS[i.id]); return tidySave(s); }
// a farm may know things that this game does not: a mod was taken out, or the file was changed by hand. They go, and everything else stays
function tidySave(s) {
  const ok = i => !!ITEMS[i], few = (L, f) => (Array.isArray(L) ? L : []).filter(f), box = L => L.map(q => q && ok(q.id) ? q : null); for (const k of ['gold', 'pearls', 'energy', 'hp']) if (!Number.isFinite(s[k])) s[k] = k === 'hp' || k === 'energy' ? 100 : 0; if (s.gold < 0) s.gold = 0;
  for (const k in s.equip) if (s.equip[k] && !ok(s.equip[k])) s.equip[k] = null; s.recipes = few(s.recipes, i => DISHES[i]); s.museum = few(s.museum, ok); s.cooked = few(s.cooked, i => DISHES[i]); s.crafted = few(s.crafted, ok); s.board = few(s.board, b => b && ok(b.id) && NPCS[b.who]); s.asks = few(s.asks, a => a && NPCS[a.who] && (!a.id || ok(a.id))); if (s.over) s.over = few(s.over, o => o && ok(o.id));
  s.mail = few(s.mail, m => m).map(m => m.i ? { ...m, i: m.i.filter(([i]) => ok(i)) } : m); s.blds = few(s.blds, b => b && BUILDS[b.k]); for (const b of s.blds) if (b.an) b.an = b.an.filter(a => a && ANIMALS[a.k]); if (s.spouse && !NPCS[s.spouse]) s.spouse = null;
  for (const m in s.maps) { const { objs: O = {}, soil: Q = {} } = s.maps[m] || {}; for (const k in O) { const o = O[k]; if (!o || o.id && !ok(o.id)) { delete O[k]; continue; } if (Array.isArray(o.inv)) o.inv = box(o.inv); if (o.job && !ok(o.job.out)) delete o.job; if (o.fish && !ok(o.fish)) delete o.fish; } for (const k in Q) if (Q[k] && Q[k].c && !CROPS[Q[k].c]) delete Q[k]; }
  return s;
}
// a farm as text: packed small when the browser can, plain when it cannot. Both kinds, and codes from older versions, can be read
const encodeSave = s => btoa(unescape(encodeURIComponent(JSON.stringify(s)))), decodeSave = t => JSON.parse(decodeURIComponent(escape(atob(t.trim()))));
const squeeze = async (bytes, S_) => new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(S_)).arrayBuffer());
async function packSave(s) { try { const b = await squeeze(new TextEncoder().encode(JSON.stringify(s)), new CompressionStream('deflate')); let t = ''; for (let i = 0; i < b.length; i += 8192) t += String.fromCharCode(...b.subarray(i, i + 8192)); return 'BC2.' + btoa(t); } catch (e) { return encodeSave(s); } }
async function unpackSave(t) { t = String(t).replace(/\s+/g, ''); const s = t.startsWith('BC2.') ? JSON.parse(new TextDecoder().decode(await squeeze(Uint8Array.from(atob(t.slice(4)), c => c.charCodeAt(0)), new DecompressionStream('deflate')))) : decodeSave(t); if (!s.inv || !s.look || !(s.days > 0)) throw Error('not a farm'); return s; }
// ---------- effects ----------
let effCache = null; const dirtyEff = () => { effCache = null; };
function ef(k) {
  if (!effCache) { const e = {}, add = (a, m = 1) => { for (const q in a) e[q] = (e[q] || 0) + a[q] * m; }; for (const q of Object.values(S.equip)) if (q && ITEMS[q]) add(ITEMS[q].eff); for (const b of S.buffs) add({ [b.k]: b.v }); for (const k in S.know || {}) e[k] = 1; add(moon().eff); const p = S.perks, n = p.naga || 0;
    add({ nrg: (p.vigor || 0) * 20, hp: (p.blood || 0) * 20, spd: (p.swift || 0) * 4, far: (p.green || 0) + n * 2, fsh: (p.tide || 0) + n * 2, min: (p.stone || 0) + n * 2, for: n * 2, atk: (p.claw || 0) * 6, def: (p.hide || 0) * 3, lck: p.fortune || 0, gold: (p.trade || 0) * 3, xp: (p.scholar || 0) * 8, frn: (p.heart || 0) * 15, mag: p.reach || 0, reg: p.regen || 0 });
    if (S.flags.trophy) add({ hp: 50, nrg: 50 }); if (S.flags.library) add({ xp: 25 }); if (prof('guard')) add({ hp: 40 }); if (prof('fight')) add({ atk: 10 }); if (prof('brute')) add({ atk: 15 }); if (prof('scout')) add({ crit: 8 }); if (prof('goldfield')) add({ far: 3 }); effCache = e; }
  return effCache[k] || 0;
}
const prof = k => { for (const s in PROF) for (let i = 0; i < 6; i++) if (PROF[s][i][2] === k) return S.prof[s + [5, 10, 15][i >> 1]] === i % 2; return false; };
const lvlOf = xp => { let l = 0; while (l < 20 && xp >= XPT[l + 1]) l++; return l; };
const lvl = sk => lvlOf(S.skills[sk]); const skb = sk => lvl(sk) + ef({ farming: 'far', foraging: 'for', mining: 'min', fishing: 'fsh', combat: 'none', cooking: 'none' }[sk]);
const maxHP = () => 100 + lvl('combat') * 8 + ef('hp'); let maxEN = () => 100 + Math.floor((lvl('farming') + lvl('foraging') + lvl('mining') + lvl('fishing') + lvl('cooking')) * 2.4) + ef('nrg');
const luck = () => S ? ef('lck') + (S.dayLuck || 0) + (S.cheat.luck ? 10 : 0) : 0;
function gainXP(sk, n) { const a = lvl(sk); S.skills[sk] += n * (1 + ef('xp') / 100); const b = lvl(sk); if (b > a) { sfx('level'); toast(`${SKILLS[sk]} level ${b}!`, 'book_' + sk); fx.text(P.x, P.y - 30, SKILLS[sk] + ' up!', '#ffe07a'); const nw = Object.values(CRAFTS).filter(c => c.unlock === sk + ':' + b); if (nw.length) toast('New to craft: ' + nw.map(c => ITEMS[c.id].n).join(', '), nw[0].id); if ([5, 10, 15].includes(b)) S.pendProf = (S.pendProf || []).concat(sk + b); dirtyEff(); } }
// ---------- inventory ----------
const QN = ['', 'Good', 'Fine', 'Perfect'], QM = [1, 1.25, 1.5, 2];
const stackMax = it => ['tool', 'weapon', 'hat', 'charm', 'boots'].includes(it.cat) ? 1 : 999;
function note(id) { if (!S.found[id]) { S.found[id] = 0; } S.found[id]++; }
function addTo(arr, id, n, q = 0) { const it = ITEMS[id], mx = stackMax(it); if (mx > 1) for (const s of arr) if (s && s.id === id && (s.q || 0) === q && s.n < mx) { const k = Math.min(n, mx - s.n); s.n += k; n -= k; if (!n) return 0; } for (let i = 0; i < arr.length && n > 0; i++) if (!arr[i]) { const k = Math.min(n, mx); arr[i] = { id, n: k, q }; n -= k; } return n; }
const hasRoom = d => S.inv.some(s => !s || s.id === d.id && (s.q || 0) === (d.q || 0) && s.n < stackMax(ITEMS[d.id]));
function give(id, n = 1, q = 0, quiet, keep) { // what does not fit goes to spill(), unless the caller keeps it and uses the number returned
  if (!ITEMS[id]) { console.warn('no item', id); return 0; } if (id === 'sea_pearl_shard') { S.shards = (S.shards || 0) + n; note(id); while (S.shards >= 4) { S.shards -= 4; S.pearls++; toast('Four shards became a Sea Pearl!', 'white_pearl'); } if (!quiet) toast('Sea Pearl Shard', id); return 0; } const first = !S.found[id]; note(id); tell('got', id, n); S.stats['got_' + id] = (S.stats['got_' + id] || 0) + n; const left = addTo(S.inv, id, n, q); if (!quiet && n - left > 0) { pickupPop(id, n - left, q); if (first && !['tool'].includes(ITEMS[id].cat)) fx.text(P.x, P.y - 34, 'New!', '#fff2a8'); } if (left > 0 && !keep) { if (typeof spill === 'function') spill(id, left, q); else dropItem(P.x, P.y, id, left, q); } return left; }
const countInv = (id, arr = S.inv) => arr.reduce((a, s) => a + (s && isWild(id, s.id) ? s.n : 0), 0);
function chests() { const r = []; for (const m in S.maps) for (const o of Object.values(S.maps[m].objs)) if (o.t === 'p' && o.inv && ITEMS[o.id].kind === 'chest') r.push(o.inv); return r; }
const countAll = id => countInv(id) + chests().reduce((a, c) => a + countInv(id, c), 0);
function takeFrom(arr, id, n) { const idx = arr.map((s, i) => i).filter(i => arr[i] && isWild(id, arr[i].id)).sort((a, b) => ITEMS[arr[a].id].p * QM[arr[a].q || 0] - ITEMS[arr[b].id].p * QM[arr[b].q || 0]); for (const i of idx) { const k = Math.min(n, arr[i].n); arr[i].n -= k; n -= k; if (!arr[i].n) arr[i] = null; if (!n) break; } return n; }
// one look through the bag and every chest, for a page that asks about hundreds of things at once
function bagTally() { const M = {}, W = {}; for (const a of [S.inv, ...chests()]) for (const s of a) if (s) M[s.id] = (M[s.id] || 0) + s.n; return id => id[0] !== '@' ? M[id] || 0 : W[id] !== undefined ? W[id] : (W[id] = Object.keys(M).reduce((t, i) => t + (isWild(id, i) ? M[i] : 0), 0)); }
function takeAll(id, n) { n = takeFrom(S.inv, id, n); for (const c of chests()) if (n) n = takeFrom(c, id, n); return n; }
const held = () => S.inv[S.sel]; const heldItem = () => held() ? ITEMS[held().id] : null;
function useHeld(n = 1) { const h = held(); if (!h) return; h.n -= n; if (h.n <= 0) S.inv[S.sel] = null; hudDirty = 1; }
const bestTool = t => S.inv.filter(s => s && ITEMS[s.id].tool === t).map(s => ITEMS[s.id]).sort((a, b) => b.tier - a.tier)[0];
const bestWeapon = () => { const h = heldItem(); if (h && h.cat === 'weapon') return h; return S.inv.filter(s => s && ITEMS[s.id].cat === 'weapon').map(s => ITEMS[s.id]).sort((a, b) => weaponTier(b) - weaponTier(a))[0]; };
function sellPrice(id, q = 0) { const it = ITEMS[id]; if (it.noSell) return 0; let m = 1 + ef('gold') / 100; if (it.clean && S.flags.pact_green) m += .33; const c = it.cat; if (it.crop && prof('growsell')) m += .1; if (c === 'artisan' && prof('artisan')) m += .25; if (c === 'animal' && prof('keepsell')) m += .25; if (c === 'fish' && prof('fishsell')) m += .25; if (c === 'gem' && prof('gemsell')) m += .3; if (id.endsWith('_bar') && prof('barsell')) m += .5; if (c === 'bug' && prof('bugsell')) m += 1; if (c === 'dish' && prof('dishsell')) m += .3; return Math.max(1, Math.floor(it.p * QM[q] * m * DIFF[S.diff].sell * (TWEAK.sellMult || 1))); }
const shipValue = (id, q, n) => { if (S.sealed === S.days) return sellPrice(id, q) * n; const v = sellPrice(id, q) * n; return Math.max(n, Math.floor(v * marketRate((((S.mkt || {})[id] || 0) + v / 2) / (ef('bulk') ? 2 : 1)))); }; // half of this load counts against its own price
function pay(n) { if (S.cheat.free) return true; if (S.gold < n) { toast('Not enough coins.', 'lucky_coin'); sfx('no'); return false; } S.gold -= n; S.stats.spent = (S.stats.spent || 0) + n; hudDirty = 1; sfx('coin'); return true; }
function earn(n) { S.gold += n; S.stats.earned = (S.stats.earned || 0) + n; hudDirty = 1; }
function useEnergy(n) { if (S.cheat.energy) return true; S.energy -= n * DIFF[S.diff].en * (TWEAK.energyMult || 1); hudDirty = 1; if (S.energy <= 0) { if (!S.tired) { S.tired = 1; toast('You are worn out. Eat something or go to bed.', 'coconut_water'); } if (S.energy < -20) { knockOut('You collapsed from exhaustion.'); return false; } } return true; }
function heal(h, e, over = 0) { S.hp = Math.min(maxHP(), S.hp + h); S.energy = Math.max(S.energy, Math.min(maxEN() + over, S.energy + e)); if (S.energy > 5) S.tired = 0; hudDirty = 1; }
function eat(slot) {
  const s = S.inv[slot]; if (!s) return; const it = ITEMS[s.id]; if (!it.e && !it.heal) { toast('That is not food.'); return; }
  const m = (1 + (s.q || 0) * .3) * (prof('portion') ? 1.25 : 1), e = it.heal ? it.heal * .6 : it.e * m, h = it.heal || it.e * m * .55; heal(h, e, it.cat === 'dish' && ef('feast') ? 50 : 0);
  if (it.buff) { const k = it.buff.slice(0, 3), v = +it.buff.slice(3) + (prof('spice') ? (k === 'nrg' ? 10 : 1) : 0), val = { spd: v * 4, atk: v * 5, def: v * 3, nrg: v }[k] || v; S.buffs = S.buffs.filter(b => b.k !== k); S.buffs.push({ k, v: val, t: 420 * (prof('simmer') ? 2 : 1), id: it.id }); dirtyEff(); toast(`${BUFFNAMES[k]} boosted.`, it.id); }
  if (it.cat === 'dish' && chance(ef('leftover') / 100)) toast('There was enough for a second plate.', it.id); else s.n--; if (!s.n) S.inv[slot] = null; sfx(eatSound(it)); fx.text(P.x, P.y - 28, `+${Math.round(e)}`, '#ffe07a'); S.stats.eaten = (S.stats.eaten || 0) + 1; hudDirty = 1;
}
// ---------- social ----------
const HEART = 250, hearts = id => Math.min(10, Math.floor(S.npc[id].p / HEART)), heartsN = n => Object.keys(NPCS).filter(i => hearts(i) >= n).length;
function befriend(id, n, heard) { if (n > 0 && ef('greet') && !heard && S.npc[id].gd !== S.days) n *= 2; S.npc[id].gd = S.days; if (n > 0 && ef('gossip') && !heard) { const o = Object.keys(S.npc).filter(q => q !== id && S.npc[q].met); if (o.length) befriend(pick(o), n * .3, 1); } const a = hearts(id); S.npc[id].p = clamp(S.npc[id].p + n * (n > 0 ? 1 + ef('frn') / 100 : 1), 0, HEART * 10); const b = hearts(id); if (b > a) { toast(`${NPCS[id].n}: ${b} ${b > 1 ? 'hearts' : 'heart'}`, 'friendship_beads'); for (const d of Object.values(DISHES)) { const [w, h] = d.from.split(':'); if (w === id && b >= +h && !S.recipes.includes(d.id)) { S.recipes.push(d.id); S.mail.push({ t: NPCS[id].n, x: `I wrote down my recipe for ${ITEMS[d.id].n}. Cook it with a friend.`, i: [[d.id, 1]] }); } } if (id === 'budi' && b >= 6 && !S.flags.bell) { S.flags.bell = 1; S.mail.push({ t: 'Benny', x: 'Minister has a daughter. She likes you. Ring this bell outdoors and she will carry you.', i: [['buffalo_bell', 1]] }); } if (b >= 9 && NPCS[id].marry && !S.flags.pendant && S.love && S.love.who === id) { S.flags.pendant = 1; S.mail.push({ t: 'Captain Bala', x: 'I can tell when somebody is in love. It is the walking into poles. Come see me about a Shell Pendant.', i: [] }); } } }
const GIFTPTS = { 2: 80, 1: 45, 0: 20, '-1': -20, '-2': -60 }; // before the giver's quality, birthday and repeat are counted
function giftWorth(id, it, q = 0, bday) { const pts = GIFTPTS[giftTaste(id, it)], had = (S.npc[id].had || {})[it] || 0; return pts < 0 ? pts : pts * (bday ? 4 : 1) * (1 + q * .12) * [1, .8, .6, .4][Math.min(3, had)]; } // the same thing again means a little less each time; it fades with the season
const bond = id => { const d = S.npc[id].p - (S.npc[id].wp === undefined ? S.npc[id].p : S.npc[id].wp); return d > 25 ? 'Growing closer' : d < -5 ? 'A little hurt lately' : 'Steady'; };
function giftTaste(id, it) { return ef('beloved') ? Math.max(1, tasteOf(id, it)) : tasteOf(id, it); }
function tasteOf(id, it) { const n = NPCS[id]; if (n.love.includes(it)) return 2; if ((HATES[id] || []).includes(it)) return -2; const c = ITEMS[it].cat; if (n.dis.includes(c) || c === 'trash') return -1; if (n.like.includes(c)) return 1; if (it.endsWith('_garland')) return 1; return 0; } // 2 loved, 1 liked, 0 neutral, -1 disliked, -2 hated
// ---------- comfort, animals, totals ----------
const animalsAll = () => S.blds.flatMap(b => b.an || []);
// each kind of piece counts once; a house where the finishes match feels like one home
const comfort = () => { const L = homeObjs().filter(o => ITEMS[o.id].comfort), kinds = [...new Set(L.map(o => o.id))], f = {}; for (const o of L) if (o.st !== undefined) f[curFinish(o)] = (f[curFinish(o)] || 0) + 1; const match = L.length > 3 ? Math.max(0, ...Object.values(f)) / L.length : 0; return Math.round(kinds.reduce((a, k) => a + ITEMS[k].comfort, 0) * (1 + .75 * Math.max(0, match - .3) / .7)); };
function harmony() {
  const all = Object.values(ITEMS).filter(i => !i.modded && !i.fix), r = [['Items discovered', all.filter(i => S.found[i.id]).length, all.length], ...(S.town.old ? [] : [['Banana Creek rebuilt', rebuiltCount(), SITEN]]), ['People helped', Object.keys(NPCS).filter(i => i !== 'teo' && ((S.helped || {})[i] || S.spouse === i)).length, Object.keys(NPCS).length - 1], ['Festivals visited', Object.keys(S.two.fest).length, FESTS.length], ['Story chapters', Math.min(S.story, STORY.length - 1), STORY.length - 1], ['Best friends (8 hearts)', heartsN(8), Object.keys(NPCS).length], ['Dungeon floors', S.deep.caves, 100], ['Skill levels', Object.keys(SKILLS).reduce((a, k) => a + lvl(k), 0), 120], ['Dishes cooked', S.cooked.length, Object.keys(DISHES).length], ['Things crafted', S.crafted.length, Object.keys(CRAFTS).length], ['Workshop goods made', Object.keys(S.made || {}).length, new Set(CHAINS.map(c => c.out)).size], ['Museum shelves', Math.min(MUSN, S.museum.length), MUSN], ['Pearl blessings', Object.values(S.perks).reduce((a, b) => a + b, 0), PERKS.reduce((a, p) => a + p[3], 0)]];
  return { rows: r, total: Math.floor(r.reduce((a, [, x, y]) => a + Math.min(1, x / y), 0) / r.length * 100) };
}
const TWEAK = {};
