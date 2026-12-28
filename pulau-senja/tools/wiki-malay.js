// The Malay words of the wiki. The game translates what it knows (lang/ms/*.txt); lang/wiki-ms.txt holds what only the wiki says.
// malay(W) gives one line for each different text of the book, in the order of tools/wiki/page/words.js. 0 means "the same as in English".
const fs = require('fs'), path = require('path'), { open } = require('./lab'), ROOT = path.join(__dirname, '..');
const eachText = new Function(fs.readFileSync(path.join(__dirname, 'wiki/page/words.js'), 'utf8') + ';return eachText')();
const texts = W => { const at = new Map(); eachText(JSON.parse(JSON.stringify(W)), s => { if (!at.has(s)) at.set(s, at.size); return s; }); return [...at.keys()]; };
const lines = () => fs.readFileSync(path.join(ROOT, 'lang/wiki-ms.txt'), 'utf8').split(/\r?\n/).filter(l => l && l[0] !== '#').map(l => { const q = l.split('\t'); if (q.length !== 2 || !q[1]) throw Error('lang/wiki-ms.txt: ' + l); return q.map(s => s.replace(/\\n/g, '\n')); });
async function malay(W) {
  const L = texts(W), g = await open({ seed: 5, scenes: 0, w: 640, h: 360 }); g.p.setDefaultTimeout(200000); await g.fresh();
  await g.p.evaluate(([add]) => window.__(`(add => { const small = s => s.toLowerCase(); LANG = 'en'; const own = add.map(([a, b]) => /\\{\\d+\\}/.test(a) ? '~' + a.replace(/\\n/g, '\\\\n') + '\\t' + b.replace(/\\n/g, '\\\\n') : lexKey(a) + '\\t' + b.replace(/\\n/g, '\\\\n') + (a.length < 60 && !/[.!?]/.test(a) ? '\\t' + lexKey(small(a)) : ''));
    readLex(document.getElementById('lang-ms').textContent + '\\n' + own.join('\\n')); LANG = 'ms';
    // a text that is put together from two others: the pattern, then what goes round the parts
    const RULES = [[/^(Day|Page) (\\d+)$/, (w, n) => [[w === 'Day' ? 'Hari ' : 'Halaman ', ], [n]]], [/^Chapter (\\d+), ([\\s\\S]+?)(\\.?)$/, (n, t, e) => [['Bab ' + n + ', '], t, [e]]], [/^The second time: ([\\s\\S]+)$/, t => [['Kali kedua: '], t]],
      [/^Only if you chose "([^\\u27e6]+)" in ([^"]+), or you chose "([^\\u27e6]+)" in ([^"]+)\\.$/, (a, b, c, d) => [['Hanya kalau awak pilih "'], a, ['" dalam '], b, [', atau awak pilih "'], c, ['" dalam '], d, ['.']]],
      [/^Only if you chose "([^\\u27e6]+)" in ([^"]+), or you finished ([^"]+)\\.$/, (a, b, c) => [['Hanya kalau awak pilih "'], a, ['" dalam '], b, [', atau awak dah siapkan '], c, ['.']]],
      [/^Only if you chose "([^\\u27e6]+)" in ([^"]+)\\.$/, (a, b) => [['Hanya kalau awak pilih "'], a, ['" dalam '], b, ['.']]]];
    const quote = s => s.replace(/^"([\\s\\S]*)"$/, '$1'), one = s => { for (const [re, put] of RULES) { const m = re.exec(s); if (!m) continue; let ok = 1; const t = put(...m.slice(1)).map(x => { if (typeof x !== 'string') return x[0]; const r = one(x); ok &= r[1]; return quote(r[0]); }).join(''); if (ok) return [t, 1]; } return trBit(s); };
    const up = (en, t) => /^[A-Z]/.test(en) && /^[a-z]/.test(t) ? big1(t) : t;
    window.__ms = s => { const T = [], bare = s.replace(/\\{\\{[^}]*\\}\\}|\\[\\[[^\\]]*\\]\\]/g, m => { T.push(m); return '\\u27e6' + (T.length - 1) + '\\u27e7'; }); let ok = 1; const r = one(bare); ok &= r[1];
      const out = up(bare, r[0]).replace(/\\u27e6(\\d+)\\u27e7/g, (_, i) => T[i].replace(/^(\\[\\[[a-z0-9-]+\\|)([^\\]]*)\\]\\]$/, (_, a, l) => { const q = one(l); ok &= q[1]; return a + up(l, q[0]) + ']]'; })); return [out, ok]; }; })(${JSON.stringify(add)})`), [lines()]);
  const out = [], miss = []; for (let i = 0; i < L.length; i += 1500) { const part = L.slice(i, i + 1500), r = await g.p.evaluate(L => L.map(window.__ms), part); r.forEach(([t, ok], j) => { out.push(t === part[j] ? 0 : t); if (!ok) miss.push(part[j]); }); }
  await g.close(); return { words: out, miss };
}
module.exports = { malay, texts, eachText, lines };
