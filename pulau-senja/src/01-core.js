'use strict';
// ---------- helpers shared by every module ----------
const TAU = Math.PI * 2, T = 16;
const clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const lerp = (a, b, t) => a + (b - a) * t;
const rnd = (a = 1, b) => b === undefined ? Math.random() * a : a + Math.random() * (b - a);
const ri = (a, b) => Math.floor(rnd(a, b + 1));
const pick = a => a[Math.floor(Math.random() * a.length)];
const chance = p => Math.random() < p;
const dist = (ax, ay, bx, by) => Math.hypot(ax - bx, ay - by);
const slug = n => n.toLowerCase().replace(/['’.]/g, '').replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '');
const cap = s => s[0].toUpperCase() + s.slice(1);
const K = (x, y) => x + ',' + y;
const unK = k => { const i = k.indexOf(','); return [+k.slice(0, i), +k.slice(i + 1)]; };
const fmt = n => Math.floor(n).toLocaleString('en-US');
function mulberry(a) {
  return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
function strSeed(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; }
function hash2(x, y, s = 0) { let h = Math.imul(x, 374761393) + Math.imul(y, 668265263) + Math.imul(s, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; }
function vnoise(x, y, s = 0) {
  const x0 = Math.floor(x), y0 = Math.floor(y), fx = x - x0, fy = y - y0, u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy);
  return lerp(lerp(hash2(x0, y0, s), hash2(x0 + 1, y0, s), u), lerp(hash2(x0, y0 + 1, s), hash2(x0 + 1, y0 + 1, s), u), v);
}
const SEASONS = ['Spring', 'Summer', 'Autumn', 'Winter'], SCODE = 'BSMH', DAYS = 28;
const WEEK = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
const timeStr = m => { m = Math.floor(m / 10) * 10; let h = Math.floor(m / 60) % 24; const mm = String(m % 60).padStart(2, '0'); return (h % 12 || 12) + ':' + mm + (h < 12 ? ' am' : ' pm'); };
const seasonNames = c => c === 'BSMH' ? 'any season' : [...c].map(k => SEASONS[SCODE.indexOf(k)]).join(', ');
const MAPNAMES = { farm: 'your farm', village: 'Banana Creek', beach: 'Sundown Beach', jungle: 'Greenveil Jungle', mountain: 'Highridge', mangrove: 'the Mangrove', coral: 'Coral Isle', ember: 'Ember Isle', mist: 'Mist Isle', house: 'Farmhouse', greenhouse: 'Glasshouse' };
const DUNNAMES = { caves: 'Echo Caves', temple: 'the Sunken Temple', volcano: 'Mount Ember' };
