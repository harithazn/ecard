// ---------- drawn pictures for things: goods, tools, machines, trees, animals, monsters, buildings ----------
// build.js packs art/world/ into WORLD_ART: p the sheets, m where each picture is [sheet, x, y, w, h, left, top, whole w, whole h, foot x, foot y].
// Anything without a picture there, or before the sheets have opened, is drawn by code as before
// names: i/ID bag picture, s/ID the same at 16, m/ID machine, t/ID/f|l|b tree in fruit, leaf, flower, w/KIND/0-2 wild tree, a/KIND/0-6 animal (stand, breathe, blink, walk x4),
// M/ID/0-5 monster (stand, move x4, strike), c/y002 city building (/n its windows after dark), L/KIND landmark, o/ oil, y/ID/step odd thing
const WART = typeof WORLD_ART === 'undefined' ? { p: [], m: {} } : WORLD_ART, wartImg = [], wartCut = {}; let wartOn = false;
if (typeof Image !== 'undefined' && WART.p.length) { let left = WART.p.length; WART.p.forEach((b, i) => { const im = new Image(); im.onload = () => { wartImg[i] = im; if (!--left) wartReady(); }; im.src = 'data:image/png;base64,' + b; }); }
function wartReady() { wartOn = true; for (const C of [sprCache, iconCache, url_]) for (const k in C) delete C[k]; }
const hasPic = k => wartOn && k in WART.m;
function wart(k) {
  if (wartCut[k]) return wartCut[k]; if (!hasPic(k)) return null; const [a, x, y, w, h, l, t, W, H, ax, ay] = WART.m[k], c = document.createElement('canvas'); c.width = W; c.height = H;
  c.getContext('2d').drawImage(wartImg[a], x, y, w, h, l, t, w, h); c.ax = ax; c.ay = ay; c.top = t; c.left = l; c.wide = w; c.art = 1; return wartCut[k] = c;
}
// a machine in the bag: the same picture, in a square
const wartSquare = k => { const c = wart(k); if (!c) return null; const [, , , w, h, l, t] = WART.m[k], n = Math.max(w, h), q = document.createElement('canvas'); q.width = q.height = n; q.getContext('2d').drawImage(c, l, t, w, h, (n - w) >> 1, n - h, w, h); return q; };
const wartIcon = (id, small) => wart((small ? 's/' : 'i/') + id) || wartSquare('m/' + id);
const yearKey = id => 'c/y' + String(id + 1).padStart(3, '0');
// which picture a monster has: the dungeon tables say which colours are who
let foeKeys = null;
const foeArt = (type, c1, c2) => { if (!wartOn) return null; if (!foeKeys) { foeKeys = {}; for (const d in DUN) { for (const q of DUN[d].mons) foeKeys[q[1] + q[2] + q[3]] = `M/${d}_${String(q[0]).padStart(2, '0')}_${q[1]}`; for (const f in DUN[d].boss) { const q = DUN[d].boss[f]; foeKeys[q[1] + q[2] + q[3]] = `M/${d}_boss_${f}`; } } } const k = foeKeys[type + c1 + c2]; return k && hasPic(k + '/0') ? k : null; };
// buildings and landmarks
function worldPic(o) {
  if (!wartOn) return null; if (o.k === 'ct') return wart(yearKey(o.id));
  if (o.k === 'lighthouse') return wart('L/lighthouse' + (restoreCount() >= 8 ? 8 : 0));
  if (o.k === 'windmill') return wart('L/windmill/' + (stillLife() ? 0 : Math.floor(performance.now() / 260) % 4));
  return wart('L/' + o.k);
}
