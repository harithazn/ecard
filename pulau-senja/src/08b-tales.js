// ---------- the storyteller: starts, times, rests and remembers every tale ----------
const TALES = {}, MAINTALES = [], CHAPTERS = [];
const NOWT = { night: () => S.time >= 1110, dusk: () => S.time >= 1080 && S.time < 1260, dawn: () => S.time < 540 }, WHENTXT = { night: 'after 6:30 pm', dusk: 'between 6 and 9 pm', dawn: 'before 9 am' };
function readTales(text, main) {
  let t = null, st = null, ch = -1; const words = s => s.trim() ? s.trim().split(/\s+/) : [], cut = s => s.split(' | ').map(x => x.trim());
  for (const raw of text.split('\n')) {
    const l = raw.trim(); if (!l) continue; const m = l[0], r = l.slice(l[1] === '=' ? 3 : 2);
    if (l.startsWith('==')) { CHAPTERS.push(r); ch++; } else if (m === '#') {
      const p = r.split('|').map(x => x.trim()), [id, title, who, rule] = main ? ['m' + MAINTALES.length, p[0], p[1], 'long'] : p; t = { id, title, who, steps: [], pay: [], mem: [], ch, main, cool: 120 };
      for (const w of words(rule || '')) { const [k, v] = w.split('='); if (v === undefined) { if (/^n\d+$/.test(k)) { t.kind = 'window'; t.days = +k.slice(1); } else if (['day', 'open', 'long'].includes(k)) { t.kind = k; if (k === 'day') t.days = 1; } else t[k] = 1; if (['funny', 'eerie', 'warm', 'tense', 'wonder'].includes(k)) t.mood = k; } else t[k] = /^\d+$/.test(v) ? +v : v; }
      if (who === 'mail' || who === 'spark') { t.via = who; t.who = null; } else t.via = t.knock ? 'knock' : 'talk'; TALES[id] = t; if (main) MAINTALES.push(t);
    } else if (m === 'o') t.open = r; else if (m === '&') t.back = r; else if (m === 'x') t.missed = r; else if (m === '$') t.pay = words(r); else if (m === '%') { const [who, line] = cut(r); t.mem.push([who, line]); } else if (m === '?') t.steps.push(st = { v: 'choose', goal: r, opts: [] });
    else if (m === '-') { const [label, say, fx] = cut(r); st.opts.push({ label, say, fx: words(fx || '') }); }
    else if (m === '>') {
      const [goal, act, say] = cut(r), [v, ...a] = words(act); st = { v, goal, say }; if (v === 'look') { st.at = a[0]; st.when = a[1]; } else if (v === 'hold') { st.item = a[0]; st.at = a[1]; st.when = a[2]; } else if (v === 'talk') st.who = a[0]; else if (v === 'bring') { st.mats = a[0].split(',').map(parseB); st.who = a[1]; } else if (v === 'wait') st.n = +a[0]; else if (v === 'reach') { st.dun = a[0]; st.n = +a[1]; } else if (v === 'be') { st.map = a[0]; [st.a, st.b] = a[1].split('-').map(Number); st.wet = a[2]; } else if (v === 'do') { [st.ev, st.key] = a[0].split(':'); st.n = +a[1]; st.map = a[2] && a[2].slice(1); } else console.error('tale verb', t.id, v); t.steps.push(st);
    } else console.error('tale line', l.slice(0, 60));
  }
}
readTales(ASKS2, 0); for (const id in TALES) TALES[id].fav = 1; // the long mystery and the happenings of the first game are not in this one
for (const id in FAVOURS) { const [what, ask, thanks] = FAVOURS[id], [i, n] = parseB(what); TALES['fav_' + id] = { id: 'fav_' + id, title: `A Favour for ${NPCS[id].n}`, who: id, via: 'talk', kind: 'open', fav: 1, open: ask, steps: [{ v: 'bring', goal: `Bring ${NPCS[id].n} ${n > 1 ? n + ' ' : ''}${ITEMS[i].n}`, mats: [[i, n]], who: id, say: thanks }], pay: [`${id}+150`, `g${Math.round(Math.min(1500, ITEMS[i].p * n * 1.3 + 40))}`], mem: [], ch: -1 }; }
// ---------- memory and calendar ----------
const realDay = () => Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5), PARTGAP = 7.5;
const story = () => S.tale || (S.tale = { on: [], log: {}, f: {}, rest: 3, quiet: 0, late: [], moods: [], born: realDay(), seen: realDay(), push: 0, main: 0, mainDay: 0, news: [], sparkDay: 0 });
function daysIn() { const q = story(); q.seen = Math.max(q.seen, realDay()); return q.seen - q.born + q.push; } // turning the clock back never takes anything away
const moon = () => MOONS[Math.floor(daysIn() / 30) % 12], tale = r => TALES[r.id], stepOf = r => tale(r).steps[r.st], livingTales = () => story().on.filter(r => r.on), offers = () => story().on.filter(r => !r.on);
const partWait = () => { const q = story(); return q.main >= MAINTALES.length ? null : Math.max(0, Math.ceil(q.main * PARTGAP) - daysIn()); };
const eve = n => { let d = S.day + n, s = S.season; if (d > DAYS) { d -= DAYS; s = (s + 1) % 4; } return FESTS.find(f => f.s === s && f.d === d); };
// ---------- starting ----------
function canStart(t) {
  const q = story(), L = q.log[t.id]; if (t.main || q.on.some(r => r.id === t.id)) return false; if (L && (L.done || !(t.again || t.kind === 'open'))) return false; if (L && S.days - L.last < (t.again ? 45 : 90)) return false;
  if (t.from && S.days < t.from || t.if && !q.f[t.if] || t.not && q.f[t.not] || t.s && !t.s.includes(SCODE[S.season]) || t.hearts && heartsN(4) < t.hearts) return false; if (t.if && S.days - q.f[t.if] < Math.min(t.cool, 60)) return false;
  if (t.wx && !(t.wx === 'wet' ? onStorm() : S.weather === t.wx)) return false; if (t.fav && (!S.npc[t.who].met || hearts(t.who) < 1)) return false; if (t.who && t.via === 'talk' && !S.npc[t.who].met) return false; return true;
}
function offer(t) { const q = story(), L = q.log[t.id], r = { id: t.id, on: 0, st: 0, n: 0, day: S.days, back: L ? 1 : 0 }; if (t.days) r.end = S.days + t.days - 1; q.on.push(r); if (t.via === 'talk') { if (!t.fav) q.news.push(['heard', t.id]); } else { r.on = t.via === 'spark' || t.rumour && t.via !== 'mail' ? 1 : 0; q.news.push([t.via, t.id]); } if (t.mood) q.moods = [t.mood, ...q.moods].slice(0, 2); if (t.rumour) { r.on = 1; } if (r.on) enter(r); hudDirty = 1; return r; }
function placeOf(at) { // 'village.hall', 'jungle.river' or just a map, where any reachable spot will do
  const [id, spot] = at.split('.'), m = getMap(id), b = spot && m.blds.find(b => b.act === spot); if (b) return [id, b.x + (b.door || 0), b.y + 1]; if (spot === 'wall') return [id, 5, 6]; if (spot === 'pier') { const c = SPOTS[id] && SPOTS[id].pier; if (c) return [id, ...c]; const o = m.blds.find(b => b.act === 'boat'); return [id, o.x + (o.door || 0), o.y + 1]; } if (spot) { const c = SPOTS[id][spot]; return [id, ...c]; }
  const o = objsOf(id); for (let i = 0; i < 900; i++) { const x = ri(3, m.w - 4), y = ri(4, m.h - 4), g = m.at(x, y); if (!SOLIDG.has(g) && !m.solidSet.has(K(x, y)) && !(o[K(x, y)] && o[K(x, y)].t !== 'forage') && g !== G.WATER && !(id === 'farm' && farmBld(x, y)) && reachable(m, x, y)) return [id, x, y]; } const e = m.exits[0]; return [id, clamp(e.x, 2, m.w - 3), clamp(e.y, 2, m.h - 3)];
}
function openSpot([id, x, y]) { const m = getMap(id), ok = (a, b) => a > 0 && b > 0 && a < m.w && b < m.h && !SOLIDG.has(m.at(a, b)) && !m.solidSet.has(K(a, b)) && m.at(a, b) !== G.WATER; for (let r = 0; r < 7; r++) for (let b = r; b >= -r; b--) for (let a = -r; a <= r; a++) if (Math.max(Math.abs(a), Math.abs(b)) === r && ok(x + a, y + b) && (m.indoor || reachable(m, x + a, y + b))) return [id, x + a, y + b]; return [id, x, y]; }
function enter(r) { const s = stepOf(r); r.n = 0; r.at = S.days; delete r.sp; if (s && s.at) r.sp = openSpot(placeOf(s.at)); hudDirty = 1; }
function accept(r) { r.on = 1; enter(r); sfx('quest'); }
// ---------- moving forward ----------
const speaker = r => { const s = stepOf(r), t = tale(r); return s && s.who || t.who; }, addFlag = f => { story().f[f] = S.days; };
function payOut(L) { const out = []; for (const w of L) { let m; if (w === 'end') continue; if ((m = /^g(\d+)$/.exec(w))) { earn(+m[1]); out.push(`${m[1]} coins`); } else if ((m = /^p(\d+)$/.exec(w))) { S.pearls += +m[1]; out.push(`${m[1]} Sea Pearl${m[1] > 1 ? 's' : ''}`); } else if ((m = /^en(\d+)$/.exec(w))) { heal(0, +m[1], 50); } else if ((m = /^f:(.+)$/.exec(w))) addFlag(m[1]); else if ((m = /^xp:(\w+)\+(\d+)$/.exec(w))) gainXP(m[1], +m[2]); else if ((m = /^i:(\w+)\*(\d+)$/.exec(w))) { give(m[1], +m[2], 0, 1); out.push(`${m[2] > 1 ? m[2] + ' ' : ''}${ITEMS[m[1]].n}`); } else if ((m = /^(\w+)\+(-?\d+)$/.exec(w)) && S.npc[m[1]]) befriend(m[1], +m[2]); } return out; }
function advance(r, say, who, opt) { // one step is finished
  const t = tale(r), over = opt && opt.fx.includes('end'); r.st++; const last = over || r.st >= t.steps.length; if (last) endTale(r, over); else { enter(r); sfx('ui'); }
  const got = last ? r.got : null; if (say) scene({ who, title: t.title, text: say, got, next: () => { if (!last) { const s = stepOf(r); if (s.v === 'choose') ask(r); } } }); else if (!last && stepOf(r).v === 'choose') ask(r); hudDirty = 1;
}
function endTale(r, over) { const q = story(), t = tale(r), L = q.log[t.id] || (q.log[t.id] = { done: 0, n: 0 }); q.on = q.on.filter(o => o !== r); L.done = 1; L.n++; L.last = S.days; r.got = over ? [] : payOut(t.pay); if (t.fav) S.favs[t.who] = 2; if (t.main) { q.main++; q.mainDay = S.days; q.rest = Math.max(q.rest, 2); } S.stats.tales = (S.stats.tales || 0) + 1; sfx(t.main ? 'secret' : 'quest'); }
function ask(r) { const s = stepOf(r), t = tale(r); scene({ who: t.who, title: t.title, text: s.goal, opts: s.opts.map(o => ({ t: o.label, fn: () => { r.pick = o.label; const L = story().log[t.id] || (story().log[t.id] = { done: 0, n: 0 }); L.pick = o.label; const got = payOut(o.fx); advance(r, o.say, t.who, o); if (got.length) toast(got.join(', ')); } })) }); }
function present(r) { // the opening, told once, with a real chance to say no
  const t = tale(r); r.told = 1; scene({ who: t.who, title: t.title, text: r.back && t.back || t.open, opts: r.on ? [{ t: 'Good to know', fn: () => { if (stepOf(r).v === 'choose') ask(r); } }] : t.main ? [{ t: 'I will look into it', fn: () => { accept(r); if (stepOf(r).v === 'choose') ask(r); } }, { t: 'Later', fn: () => { } }] : [{ t: t.steps[0].v === 'bring' ? 'I will bring it' : 'I will help', fn: () => { accept(r); if (stepOf(r).v === 'choose') ask(r); } }, { t: 'Let me think', fn: () => { } }, { t: 'Not this time', fn: () => leave(r) }] });
}
function leave(r, late) { const q = story(), t = tale(r), L = q.log[t.id] || (q.log[t.id] = { done: 0, n: 0 }); if (t.main) return; L.last = S.days; L.missed = (L.missed || 0) + 1; q.on = q.on.filter(o => o !== r); if (late && t.missed) q.news.push(['missed', t.id]); hudDirty = 1; }
const isMet = (s, ev, key, n) => { if (s.ev !== ev || s.map && s.map !== MAP.id) return false; return s.key === '*' || s.key === key || s.key[0] === '#' && ITEMS[key] && ITEMS[key].cat === s.key.slice(1); };
function tell(ev, key, n = 1) { // the game reports what just happened; tales listen
  if (!S || !playing) return; const q = story(); for (const r of livingTales()) { const s = stepOf(r); if (s.v === 'do' && isMet(s, ev, key, n)) { r.n += n; hudDirty = 1; if (r.n >= s.n) advance(r, s.say, speaker(r)); } else if (s.v === 'reach' && ev === 'floor' && key === s.dun && n >= s.n) advance(r, s.say, speaker(r)); }
  if (q.sparkDay && S.days - q.sparkDay < 3 || S.days < 4) return; for (const t of SPARKS) { const [e, k] = t.spark.split(':'); if (e === ev && (k === '*' || k === key) && canStart(t) && (!t.rare || chance(.08))) { q.sparkDay = S.days; q.rest = Math.max(q.rest, 1); q.late.push([S.days + 1, t.id]); return; } }
}
const SPARKS = Object.values(TALES).filter(t => t.spark);
const spotNow = () => { for (const r of livingTales()) { const s = stepOf(r), p = r.sp; if (p && s && p[0] === MAP.id && dist(p[1] * T + 8, p[2] * T + 8, P.x, P.y - 4) < 22) return r; } return null; };
function lookHere(r) { const s = stepOf(r); if (s.when && !NOWT[s.when]()) { toast(`Nothing yet. Come back ${WHENTXT[s.when]}.`); return; } if (s.item) { const h = held(); if (!h || h.id !== s.item) { toast(`Hold ${ITEMS[s.item].n} in your hand here.`, s.item); return; } useHeld(); } sfx('secret'); fx.burst(r.sp[1] * T + 8, r.sp[2] * T + 4, ['#ffd75a', '#fff'], 14, 2); advance(r, s.say, null); }
function taleTalk(id) { // returns true when a tale has something to say through this person
  const w = livingTales().find(r => { const s = stepOf(r); return s.who === id && (s.v === 'talk' || s.v === 'bring') || s.v === 'choose' && tale(r).who === id; });
  const o = offers().find(r => tale(r).via === 'talk' && tale(r).who === id); if (!w && !o) return false; const s = w && stepOf(w), full = s && s.v === 'bring' && s.mats.every(([i, n]) => countInv(i) >= n);
  if (s && s.v === 'choose') { ask(w); return true; } if (s && s.v === 'talk') { advance(w, s.say, id); return true; } if (full) { scene({ who: id, title: tale(w).title, text: s.goal + '.', opts: [{ t: 'Hand it over', fn: () => { if (!s.mats.every(([i, n]) => countInv(i) >= n)) return; s.mats.forEach(([i, n]) => takeFrom(S.inv, i, n)); sfx('gift'); advance(w, s.say, id); } }, { t: 'Not yet', fn: () => { } }] }); return true; }
  if (o) { present(o); return true; } return false;
}
const taleMark = id => { for (const r of story().on) { const t = tale(r); if (!r.on) { if (t.via === 'talk' && t.who === id) return '!'; continue; } const s = stepOf(r); if (s.v === 'talk' && s.who === id || s.v === 'choose' && t.who === id || s.v === 'bring' && s.who === id && s.mats.every(([i, n]) => countInv(i) >= n)) return '!'; } return ''; };
const memories = id => { const q = story(), out = []; for (const k in q.log) if (q.log[k].done) for (const [w, l] of TALES[k] ? TALES[k].mem : []) if (w === id) out.push(l); return out; };
function hintOf(r) { const s = stepOf(r); if (!r.on || !s) return ''; const bits = []; if (r.sp) { const [m, x, y] = r.sp, M = getMap(m), fx_ = x / M.w, fy = y / M.h, ns = fy < .36 ? 'north' : fy > .64 ? 'south' : '', ew = fx_ < .36 ? 'west' : fx_ > .64 ? 'east' : ''; bits.push(cap(MAPNAMES[m].replace(/^the /, '')) + (s.at.includes('.') ? '' : `, ${ns + ew ? 'the ' + ns + ew + ' side' : 'near the middle'}`)); } if (s.when) bits.push(WHENTXT[s.when]); if (s.v === 'do') bits.push(`${r.n} of ${s.n}`); if (s.v === 'be') bits.push(`${cap(MAPNAMES[s.map].replace(/^the /, ''))}, ${timeStr(s.a)} to ${timeStr(Math.min(s.b, 1439))}${s.wet ? ', in the rain' : ''}`); if (s.v === 'wait') { const d = r.at + s.n - S.days; bits.push(`${d} more day${d > 1 ? 's' : ''}`); } if (r.end !== undefined) bits.push(r.end <= S.days ? 'today only' : `${r.end - S.days + 1} days left`); return bits.join(' · '); }
let taleT = 0; function updateTales(dt) { taleT -= dt; if (taleT > 0 || uiOpen || warping) return; taleT = .5; for (const r of livingTales()) { const s = stepOf(r); if (s.v === 'be' && MAP.id === s.map && S.time >= s.a && S.time <= s.b && (!s.wet || onStorm())) { advance(r, s.say, null); return; } } }
// ---------- every dawn: decide whether today is a day for something ----------
const restRoll = t => chance(.12) ? ri(6, 8) : t.kind === 'day' || t.rumour ? ri(2, 5) : t.kind === 'window' ? ri(3, 6) : ri(3, 7);
function dawnTales() {
  const q = story(); q.news = []; let busy = 0; const eventDay = !!festToday();
  for (const r of [...q.on]) { const s = stepOf(r); if (r.end !== undefined && S.days > r.end) { leave(r, 1); continue; } if (r.on && s.v === 'wait' && S.days >= r.at + s.n) { advance(r, s.say, speaker(r)); busy = 1; } }
  const wide = q.on.filter(r => !tale(r).main).length;
  const part = MAINTALES[q.main]; if (part && !q.on.some(r => tale(r).main) && !eventDay && S.days >= 4 && S.days >= q.mainDay + 2 && (partWait() <= 0 || S.cheat.story)) { offer(part); q.rest = Math.max(q.rest, 2); busy = 1; }
  const due = q.late.find(l => l[0] <= S.days); if (due && !busy) { q.late = q.late.filter(l => l !== due); if (canStart(TALES[due[1]])) { offer(TALES[due[1]]); busy = 1; } }
  if (S.gold >= 3000 && !busy) { const t = SPARKS.find(t => t.spark.startsWith('rich') && canStart(t)); if (t && chance(.15)) { offer(t); busy = 1; } }
  if (!busy && !eventDay && !eve(1)) { if (q.rest > 0 && q.quiet < 8) q.rest--; else if (wide < 4) { const t = chooseTale(); if (t) { offer(t); q.rest = restRoll(t); busy = 1; } } }
  q.quiet = busy || eventDay ? 0 : q.quiet + 1; return q.news;
}
function chooseTale() { const q = story(), timed = q.on.some(r => r.end !== undefined), L = Object.values(TALES).filter(t => !t.spark && canStart(t) && !(timed && t.days)); if (!L.length) return null; const big = L.filter(t => !t.fav), src = big.length && (chance(.62) || L.length === big.length) ? big : L.filter(t => t.fav), w = src.map(t => (q.log[t.id] ? .35 : 1) * (q.moods[0] === t.mood ? .2 : q.moods[1] === t.mood ? .5 : 1) * (t.if ? 2.5 : 1) * (t.wx ? 4 : 1) * (t.s ? 1.6 : 1)); let v = Math.random() * w.reduce((a, b) => a + b, 0); for (let i = 0; i < src.length; i++) { v -= w[i]; if (v <= 0) return src[i]; } return src[src.length - 1]; }
const quietLine = () => QUIETLINES[(S.days * 7 + S.year) % QUIETLINES.length];
