// ---------- drawn people: pictures made by hand for some of the townspeople ----------
// build.js packs art/npc/ID/ into NPC_ART. Anybody without pictures there, or whose pictures have not opened yet, is drawn by code as before
// a person: p portrait sheet, r names of its rows (three columns: rest, talk, blink), s sheets { main, wide } as [picture, cell w, cell h, foot x, foot y], a animations as [sheet, frames, ms, loop, still, dir, when]
const ARTP = typeof NPC_ART === 'undefined' ? {} : NPC_ART, artImg = {}, artCut = {};
if (typeof Image !== 'undefined') for (const id in ARTP) { const A = ARTP[id], want = { p: A.p, ...Object.fromEntries(Object.entries(A.s).map(([k, v]) => [k, v[0]])) }; let left = Object.keys(want).length; const got = {}; for (const k in want) { const im = new Image(); im.onload = () => { got[k] = im; if (!--left) artImg[id] = got; }; im.src = 'data:image/png;base64,' + want[k]; } }
const artOf = id => artImg[id] ? ARTP[id] : null;
function artCell(id, sheet, i) { const k = id + sheet + i; if (artCut[k]) return artCut[k]; const [, w, h, ax, ay] = ARTP[id].s[sheet], c = document.createElement('canvas'); c.width = w; c.height = h; c.getContext('2d').drawImage(artImg[id][sheet], i % 8 * w, (i / 8 | 0) * h, w, h, 0, 0, w, h); c.ax = ax; c.ay = ay; return artCut[k] = c; }
const hasBody = id => !!(artOf(id) && ARTP[id].s.main);
const ARTWALK = ['walk_down', 'walk_left', 'walk_right', 'walk_up'];
function artBody(id, dir, fr) { const A = artOf(id); if (!A || !A.s.main) return null; const a = A.a[ARTWALK[dir]]; return artCell(id, a[0], a[1][fr % a[1].length]); }
// which frame of an animation shows after t seconds; -1 when a one-off is over
function artFrame(a, t) { const all = a[2].reduce((x, y) => x + y, 0) / 1000; if (t >= all) { if (!a[3]) return -1; t %= all; } t *= 1000; let i = 0; while (i < a[2].length - 1 && t >= a[2][i]) t -= a[2][i++]; return a[1][i]; }
function artFace(id, mood, col = 0) { const A = artOf(id); if (!A) return null; const r = A.r.indexOf(mood || 'calm'), row = r < 0 ? A.r.indexOf(mood === 'fond' ? 'happy' : 'calm') : r, k = id + 'p' + row + '.' + col; if (artCut[k]) return artCut[k]; const c = document.createElement('canvas'); c.width = c.height = 80; c.getContext('2d').drawImage(artImg[id].p, col * 80, row * 80, 80, 80, 0, 0, 80, 80); return artCut[k] = c; }
