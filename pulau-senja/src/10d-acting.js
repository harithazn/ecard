// ---------- what drawn people do with their bodies: sitting, working, small habits, joy ----------
const stillLife = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
const ONLYAT = { kai: { wax_board: 'beach', crab_five: 'beach' }, aiman: { dig: 'beach' } }, SEATS = ['seat', 'zabuton', 'bench', 'sofa', 'loveseat', 'stool'];
const seatOf = n => { if (n.path && n.path.length || !MAP.id.startsWith('in:')) return null; const x = n.x / T | 0, y = (n.y - 2) / T | 0; if (n.seatK === K(x, y)) return n.seatAt; n.seatK = K(x, y); n.seatAt = null; if (MAP.keeper === n.id) return null; for (const [dx, dy] of [[0, 0], [1, 0], [-1, 0], [0, -1]]) { const X = x + dx, Y = y + dy, b = MAP.blds.find(b => b.k === 'fit' && SEATS.includes(b.pk) && Y === b.y && X >= b.x && X < b.x + (b.w || 1)); if (!b || npcs.some(o => o !== n && o.seatAt && o.seatAt[0] === X && o.seatAt[1] === Y)) continue; const table = d => MAP.blds.some(q => q.k === 'fit' && /dining|lowtable|table|desk/.test(q.pk) && q.y === Y && X + d >= q.x && X + d < q.x + (q.w || 1)); return n.seatAt = [X, Y, table(1) ? 'sit_right' : table(-1) ? 'sit_left' : 'sit_down']; } return null; };
function doAct(n, name, long = 0) { const A = artOf(n.id), a = A && A.a[name]; if (!a) return; n.act = { a, t: clock, long }; if (a[5] >= 0) n.dir = a[5]; }
const lanternNight = () => { const f = festToday(); return f && f.t === 'lantern' && S.time >= 1020 && MAP.id === 'village'; };
// the frame somebody is in, or null for plain standing and walking
function poseOf(n) {
  const A = artOf(n.id); if (!hasBody(n.id)) return null; if (n.path && n.path.length && !n.stop) { n.act = null; return null; } const q = n.act;
  if (q) { const t = clock - q.t, i = stillLife() ? t < 1.4 ? q.a[4] : -1 : q.a[3] && t > q.long ? -1 : artFrame(q.a, t); if (i >= 0) return { c: artCell(n.id, q.a[0], i) }; n.act = null; }
  const at = seatOf(n); if (at && A.a[at[2]]) return { c: artCell(n.id, A.a[at[2]][0], A.a[at[2]][1][0]), x: at[0] * T + 8, y: at[1] * T + T + 1 };
  if (S.spouse === n.id && love().day === S.days && MAP.id === 'village') { const w = A.a['wed_' + ['down', 'left', 'right', 'up'][n.dir]]; if (w) return { c: artCell(n.id, w[0], w[1][0]) }; }
  if (lanternNight() && A.a.lantern && n.dir === 0) { const a = A.a.lantern; return { c: artCell(n.id, a[0], stillLife() ? a[4] : artFrame(a, clock)) }; } return null;
}
// what this person might do now, left to themselves: a small habit most of the time, their work where they work
function habits(n) {
  const A = artOf(n.id), w = livesIn().work[n.id], here = w ? w[0] === MAP.id : NPCS[n.id].s[0][1] === MAP.id, sc = S.npc[n.id].sc || 0, out = [];
  for (const k in A.a) { const at = (ONLYAT[n.id] || {})[k], when = A.a[k][6]; if (at && at !== MAP.id) continue; const p = when === 'idle' && !k.startsWith('walk') ? k === 'fidget' ? 2 : 3 : when === 'working' ? here || at ? 5 : 0 : when === 'scene_4' ? sc & 1 : when === 'scene_8' ? sc & 2 ? 1 : 0 : 0; for (let i = 0; i < p; i++) out.push(k); }
  return out;
}
{ const plain = updateNPCs; updateNPCs = dt => { plain(dt); if (stillLife()) return; for (const n of npcs) { if (!hasBody(n.id)) continue; if (n.next) { doAct(n, n.next); n.next = 0; continue; } if (n.act) { n.w = Math.max(n.w, .6); continue; } if (n.path && n.path.length || n.stop > 0 || n.seatAt || lanternNight()) continue; n.idle = (n.idle === undefined ? rnd(1, 5) : n.idle) - dt; if (n.idle > 0) continue; n.idle = rnd(3, 8); const h = habits(n); if (h.length) doAct(n, pick(h), rnd(2.4, 4.6)); } }; }
