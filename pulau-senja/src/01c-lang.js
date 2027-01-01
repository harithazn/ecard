// ---------- the words on the screen ----------
// The game is written in English. Every word on its way to the screen passes tr(), which looks it up in the list for the chosen language (lang/ms/*.txt).
// Rules and saves only ever see the English, so a farm can change language at any time.
let LANG = 'en', LEX = null, LEXLOW = null, LEXPAT = null; const trSeen = new Map(), trMiss = new Set(), trOwn = new Set([...'ABCDEFGHIJKLMNOPQRSTUVWXYZx', 'Escape', 'Shift', 'Enter']);
const lexKey = s => { let a = 2166136261; for (let i = 0; i < s.length; i++) a = Math.imul(a ^ s.charCodeAt(i), 16777619); return (a >>> 0).toString(36); };
function readLex(text) { // one line each: key, words, key in small letters. A line with ~ is a sentence with gaps, {0} {1}
  LEX = new Map(); LEXLOW = new Map(); LEXPAT = [];
  for (const line of text.split('\n')) { const p = line.replace(/\\n/g, '\n').split('\t'); if (p.length < 2) continue;
    if (line[0] === '~') { const en = p[0].slice(1), bits = en.split(/\{\d+\}/); LEXPAT.push({ weak: /^[A-Z][a-z]+ \{0\}$/.test(en), re: new RegExp('^' + bits.map(b => b.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('([\\s\\S]*?)') + '$'), ids: (en.match(/\{\d+\}/g) || []).map(x => +x.slice(1, -1)), out: p[1], key: bits.reduce((a, b) => b.length > a.length ? b : a, ''), long: en.includes('. '), w: bits.join('').replace(/[^A-Za-z]/g, '').length }); }
    else { LEX.set(p[0], p[1]); if (p[2]) LEXLOW.set(p[2], p[1]); } }
  LEXPAT.sort((a, b) => b.w - a.w);
}
const small1 = s => s.charAt(0).toLowerCase() + s.slice(1), big1 = s => s.charAt(0).toUpperCase() + s.slice(1), hasWord = s => /[A-Za-z]{2}/.test(s) || /^[A-Za-z]$/.test(s);
const DAYBIT = (h, ap) => { const H = h % 12 + (ap === 'pm' ? 12 : 0); return H < 1 ? 'malam' : H < 12 ? 'pagi' : H < 14 ? 'tengah hari' : H < 19 ? 'petang' : 'malam'; };
let THINGNAMES = null; const isThing = n => { if (!THINGNAMES || !THINGNAMES.size) THINGNAMES = new Set(typeof ITEMS === 'undefined' ? [] : Object.values(ITEMS).map(i => i.n)); return THINGNAMES.has(n); };
// [the words, are they all known]
function trBit(s, deep = 0) {
  if (!hasWord(s) || trOwn.has(s)) return [s, 1]; const hit = LEX.get(lexKey(s)); if (hit !== undefined) return [hit, 1];
  const out = /^(\s*)([\s\S]*?)(\s*)$/.exec(s); if (out[1] || out[3]) { const r = trBit(out[2], deep); return [out[1] + r[0] + out[3], r[1]]; }
  if (s.includes('\n')) { let ok = 1; return [s.split('\n').map(l => { const r = trBit(l, deep); ok &= r[1]; return r[0]; }).join('\n'), ok]; }
  const low = LEXLOW.get(lexKey(s.toLowerCase())); if (low !== undefined) return [s === s.toLowerCase() ? low.toLowerCase() : low, 1]; if (deep > 6) return [s, 0];
  let m = /^(\d{1,2})(:\d\d)? ?(am|pm)$/.exec(s); if (m) return [`${m[1]}${m[2] || ''} ${DAYBIT(+m[1], m[3])}`, 1];
  m = /^([\d,]+) of ([\d,]+)$/.exec(s); if (m) return [`${m[1]} ${LEX.get(lexKey('of')) || 'of'} ${m[2]}`, 1];
  m = /^(\d[\d,]*) (.+)$/.exec(s); if (m && isThing(m[2])) { const r = trBit(m[2], deep + 1); return [`${m[1]} ${r[0]}`, r[1]]; } // "2 Okra Seeds" are two bags, not seeds of two
  let best = null; for (const p of LEXPAT) { if (p.weak || !s.includes(p.key)) continue; const q = p.re.exec(s); if (!q || (p.w < 16 && !p.long && q.some((x, i) => i && /[.:!?] /.test(x.replace('Dr. ', ''))))) continue; let ok = 1; const got = {}; p.ids.forEach((id, i) => { const r = trBit(q[i + 1], deep + 1); got[id] = r[0]; ok &= r[1]; }); const say = p.out.replace(/\{(\d+)\}/g, (_, i) => got[i] === undefined ? '' : got[i]); if (ok) return [say, 1]; if (!best && p.w > 11) best = say; }
  const all = (L, by) => { let ok = 1; const o = L.map(x => { const r = trBit(x, deep + 1); ok &= r[1]; return r[0]; }); return ok ? [by(o), 1] : null; }; let r;
  if ((m = /^([+-]?[\d,.]+%?) (.+)$/.exec(s)) && (r = all([m[2]], o => `${m[1]} ${o[0]}`))) return r; if ((m = /^(.+?) (x[\d,]+|[+-]?[\d,.]+%?|\d+\/\d+)$/.exec(s)) && (r = all([m[1]], o => `${o[0]} ${m[2]}`))) return r;
  if ((m = /^([,.:;("'+-]+ ?)(.+)$/.exec(s)) && (r = all([m[2]], o => m[1] + o[0]))) return r; if ((m = /^(.+?)([.:,!?;)"'…]+)$/.exec(s)) && (r = all([m[1]], o => o[0] + m[2]))) return r;
  if ((m = /^("|\()([\s\S]+)("|\))$/.exec(s)) && (r = all([m[2]], o => m[1] + o[0] + m[3]))) return r;
  if ((m = s.match(/(?:\bDr\.|\.(?=[a-z])|[^.!?])+[.!?]+["')]?\s*|[^.!?]+$/g)) && m.length > 1 && (r = all(m.map(x => x.trim()), o => o.map((x, i) => /^[A-Z]/.test(m[i]) ? big1(x) : x).join(' ')))) return r;
  for (const [cut, put] of [[', ', ', '], [' and ', ' dan '], [' or ', ' atau '], [': ', ': '], [' (', ' ('], ['/', '/']]) if (s.includes(cut) && (r = all(s.split(cut), o => o.join(put)))) return r;
  for (const p of LEXPAT) if (p.weak && s.startsWith(p.key) && (r = all([s.slice(p.key.length)], o => p.out.replace('{0}', o[0])))) return r;
  if (s === s.toLowerCase() && deep < 6) { const T = s.replace(/(^| )[a-z]/g, c => c.toUpperCase()); if (T !== s && (r = all([T], o => o[0].toLowerCase()))) return r; }
  if (best) return [best, 0]; return [s, 0];
}
function tr(s) {
  if (LANG === 'en' || typeof s !== 'string' || !s) return s; const old = trSeen.get(s); if (old !== undefined) return old; const [w, ok] = trBit(s), t = /^[A-Z]/.test(s) && /^[a-z]/.test(w) ? big1(w) : w; if (!ok) trMiss.add(s); if (trSeen.size > 6000) trSeen.clear(); trSeen.set(s, t); return t;
}
// the days of the week have their own words: "Sun" is also a season
const WEEKWORDS = { ms: ['Ahd', 'Isn', 'Sel', 'Rab', 'Kha', 'Jum', 'Sab'] }; for (const k in WEEKWORDS) WEEKWORDS[k].forEach(w => trOwn.add(w));
const weekDay = () => (WEEKWORDS[LANG] || WEEK)[S.days % 7];
// what a button does. Some English words are a deed here and a thing elsewhere (Water, Cut, Harvest): the list keeps the deed under "do:"
const trDo = s => { const w = LANG === 'en' ? undefined : LEX.get(lexKey('do:' + s)); return w === undefined ? tr(s) : w; };
